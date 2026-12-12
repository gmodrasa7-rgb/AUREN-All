"""Verified computation answer atlas for AUREN-CGISA.

The atlas separates exact result memoization from reusable, parameterized
instruction programs. It stores JSON only (never pickle or executable source).
Only explicitly allow-listed pure reference operations may enter the result cache.
"""
from __future__ import annotations

import hashlib
import json
import math
import sqlite3
import time
from pathlib import Path
from typing import Any

from cgisa_reference_runtime import CGISAError, execute_instruction, execute_program, verify_compare

ATLAS_SCHEMA_VERSION = 2
REFERENCE_PROFILE = "auren-cgisa-reference-v1"
CACHEABLE_OPS = {
    "cg.scalar.add", "cg.scalar.sub", "cg.scalar.mul", "cg.scalar.div",
    "cg.tensor.matmul", "cg.tensor.softmax",
}


def _json_bytes(value: Any) -> bytes:
    try:
        text = json.dumps(value, sort_keys=True, separators=(",", ":"),
                          ensure_ascii=False, allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise CGISAError(f"value is not canonical JSON: {exc}") from exc
    return text.encode("utf-8")


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _compare(candidate: Any, expected: Any, abs_tol: float, rel_tol: float) -> dict[str, Any]:
    return verify_compare(candidate, expected, abs_tol=abs_tol, rel_tol=rel_tol)

def _independent_reference(opcode: str, args: list[Any], attrs: dict[str, Any] | None) -> Any:
    """Implementation-diverse oracle; intentionally does not call the runtime interpreter."""
    attrs = attrs or {}
    if opcode.startswith("cg.scalar."):
        if len(args) != 2:
            raise CGISAError("scalar oracle expects two operands")
        a, b = args
        if any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in (a, b)):
            raise CGISAError("oracle operands must be numeric and non-boolean")
        if opcode == "cg.scalar.add":
            return a + b
        if opcode == "cg.scalar.sub":
            return a - b
        if opcode == "cg.scalar.mul":
            return a * b
        if b == 0:
            raise CGISAError("division by zero")
        return a / b
    if opcode == "cg.tensor.matmul":
        a, b = args
        if not a or not b or any(len(row) != len(a[0]) for row in a):
            raise CGISAError("invalid left matrix")
        if any(len(row) != len(b[0]) for row in b) or len(a[0]) != len(b):
            raise CGISAError("invalid matrix dimensions")
        integer = all(isinstance(x, int) and not isinstance(x, bool)
                      for matrix in (a, b) for row in matrix for x in row)
        output = []
        for row in a:
            out_row = []
            for j in range(len(b[0])):
                products = [row[k] * b[k][j] for k in range(len(b))]
                out_row.append(sum(products) if integer else sum(float(x) for x in products))
            output.append(out_row)
        return output
    if opcode == "cg.tensor.softmax":
        xs = args[0]
        if not xs:
            raise CGISAError("softmax oracle expects a non-empty vector")
        peak = max(xs)
        exps = [math.exp(float(x) - float(peak)) for x in xs]
        denominator = sum(exps)
        return [x / denominator for x in exps]
    raise CGISAError("no independent oracle registered for opcode")


class ComputationAnswerAtlas:
    """SQLite-backed exact cache + caller-vector-checked reusable CGISA program templates."""

    def __init__(self, path: str | Path = ":memory:") -> None:
        self.path = str(path)
        self.db = sqlite3.connect(self.path, timeout=10.0)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.execute("PRAGMA busy_timeout=10000")
        if self.path != ":memory:":
            self.db.execute("PRAGMA journal_mode=WAL")
            self.db.execute("PRAGMA synchronous=FULL")
        self._create_schema()

    def close(self) -> None:
        self.db.close()

    def _create_schema(self) -> None:
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS atlas_meta(
            key TEXT PRIMARY KEY, value TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS result_cache(
            cache_key TEXT PRIMARY KEY,
            opcode TEXT NOT NULL,
            opcode_version INTEGER NOT NULL,
            profile TEXT NOT NULL,
            result_json TEXT NOT NULL,
            result_sha256 TEXT NOT NULL,
            verified INTEGER NOT NULL CHECK(verified=1),
            reference_id TEXT NOT NULL,
            verification_method TEXT NOT NULL,
            created_at REAL NOT NULL,
            expires_at REAL
        );
        CREATE INDEX IF NOT EXISTS idx_result_cache_opcode
            ON result_cache(opcode, opcode_version);
        CREATE TABLE IF NOT EXISTS process_templates(
            template_id TEXT PRIMARY KEY,
            version INTEGER NOT NULL,
            program_json TEXT NOT NULL,
            program_sha256 TEXT NOT NULL,
            verified INTEGER NOT NULL CHECK(verified=1),
            test_count INTEGER NOT NULL,
            created_at REAL NOT NULL
        );
        CREATE TABLE IF NOT EXISTS template_runs(
            run_id INTEGER PRIMARY KEY AUTOINCREMENT,
            template_id TEXT NOT NULL REFERENCES process_templates(template_id),
            success INTEGER NOT NULL CHECK(success IN (0,1)),
            latency_ms REAL NOT NULL CHECK(latency_ms >= 0),
            observed_at REAL NOT NULL,
            evidence_kind TEXT NOT NULL DEFAULT 'LEGACY_UNVERIFIED'
        );
        CREATE INDEX IF NOT EXISTS idx_template_runs_template
            ON template_runs(template_id);
        """)
        columns = {row["name"] for row in self.db.execute("PRAGMA table_info(template_runs)")}
        if "evidence_kind" not in columns:
            self.db.execute(
                "ALTER TABLE template_runs ADD COLUMN evidence_kind TEXT NOT NULL DEFAULT 'LEGACY_UNVERIFIED'"
            )
        row = self.db.execute(
            "SELECT value FROM atlas_meta WHERE key='schema_version'"
        ).fetchone()
        if row is None:
            self.db.execute(
                "INSERT INTO atlas_meta(key,value) VALUES('schema_version',?)",
                (str(ATLAS_SCHEMA_VERSION),))
        elif int(row["value"]) == 1:
            # Preserve historic rows but explicitly exclude them from measured rankings.
            self.db.execute(
                "UPDATE atlas_meta SET value=? WHERE key='schema_version'",
                (str(ATLAS_SCHEMA_VERSION),))
        elif int(row["value"]) != ATLAS_SCHEMA_VERSION:
            raise CGISAError("unsupported answer-atlas schema version")
        self.db.commit()

    @staticmethod
    def cache_key(opcode: str, args: list[Any], attrs: dict[str, Any] | None = None,
                  opcode_version: int = 1, profile: str = REFERENCE_PROFILE) -> str:
        if opcode not in CACHEABLE_OPS:
            raise CGISAError("opcode is not approved for exact result caching")
        if not isinstance(args, list):
            raise CGISAError("cache arguments must be a list")
        if attrs is not None and not isinstance(attrs, dict):
            raise CGISAError("cache attributes must be an object")
        if not isinstance(profile, str) or not profile:
            raise CGISAError("execution profile must be a non-empty string")
        if isinstance(opcode_version, bool) or not isinstance(opcode_version, int) or opcode_version < 1:
            raise CGISAError("opcode_version must be a positive integer")
        payload = {
            "atlas_schema": ATLAS_SCHEMA_VERSION,
            "opcode": opcode,
            "opcode_version": opcode_version,
            "profile": profile,
            "args": args,
            "attrs": attrs or {},
        }
        return _sha256(_json_bytes(payload))

    def get_result(self, opcode: str, args: list[Any], attrs: dict[str, Any] | None = None,
                   opcode_version: int = 1, profile: str = REFERENCE_PROFILE) -> Any | None:
        key = self.cache_key(opcode, args, attrs, opcode_version, profile)
        row = self.db.execute(
            "SELECT result_json,result_sha256,expires_at FROM result_cache WHERE cache_key=?",
            (key,)).fetchone()
        if row is None:
            return None
        if row["expires_at"] is not None and row["expires_at"] <= time.time():
            self.db.execute("DELETE FROM result_cache WHERE cache_key=?", (key,))
            self.db.commit()
            return None
        raw = row["result_json"].encode("utf-8")
        if _sha256(raw) != row["result_sha256"]:
            self.db.execute("DELETE FROM result_cache WHERE cache_key=?", (key,))
            self.db.commit()
            raise CGISAError("cached result integrity check failed; corrupt entry removed")
        return json.loads(row["result_json"])

    def put_result(self, opcode: str, args: list[Any], result: Any,
                   independent_reference: Any, reference_id: str,
                   verification_method: str, attrs: dict[str, Any] | None = None,
                   opcode_version: int = 1, profile: str = REFERENCE_PROFILE,
                   abs_tol: float = 0.0, rel_tol: float = 0.0,
                   ttl_seconds: float | None = None) -> dict[str, Any]:
        """Store only after comparison with an independently obtained reference."""
        if opcode not in CACHEABLE_OPS:
            raise CGISAError("side-effecting, stochastic, or unapproved opcode cannot be cached")
        if not isinstance(reference_id, str) or not reference_id.strip():
            raise CGISAError("reference_id is required for verification provenance")
        if not isinstance(verification_method, str) or not verification_method.strip():
            raise CGISAError("verification_method is required")
        # Do not trust caller-supplied labels or paired values as proof.
        # Recompute through a separate implementation and require both supplied
        # values to agree with that oracle. This is implementation diversity
        # within one trust domain, not a cryptographic third-party attestation.
        oracle = _independent_reference(opcode, args, attrs)
        supplied_verdict = _compare(independent_reference, oracle, abs_tol, rel_tol)
        verdict = _compare(result, oracle, abs_tol, rel_tol)
        if supplied_verdict["status"] != "PASS" or verdict["status"] != "PASS":
            raise CGISAError("result failed implementation-diverse oracle verification; cache write refused")
        if ttl_seconds is not None:
            if isinstance(ttl_seconds, bool) or not isinstance(ttl_seconds, (int, float)):
                raise CGISAError("ttl_seconds must be finite and positive")
            if not math.isfinite(float(ttl_seconds)) or ttl_seconds <= 0:
                raise CGISAError("ttl_seconds must be finite and positive")
        key = self.cache_key(opcode, args, attrs, opcode_version, profile)
        result_raw = _json_bytes(result)
        expires = time.time() + ttl_seconds if ttl_seconds is not None else None
        self.db.execute("""
            INSERT INTO result_cache(cache_key,opcode,opcode_version,profile,result_json,
                result_sha256,verified,reference_id,verification_method,created_at,expires_at)
            VALUES(?,?,?,?,?,?,1,?,?,?,?)
            ON CONFLICT(cache_key) DO UPDATE SET
                result_json=excluded.result_json,
                result_sha256=excluded.result_sha256,
                verified=1,reference_id=excluded.reference_id,
                verification_method=excluded.verification_method,
                created_at=excluded.created_at,expires_at=excluded.expires_at
        """, (key, opcode, opcode_version, profile, result_raw.decode("utf-8"),
              _sha256(result_raw), reference_id.strip(), verification_method.strip(),
              time.time(), expires))
        self.db.commit()
        return {"status": "STORED_ORACLE_CHECKED", "verification_level": "IMPLEMENTATION_DIVERSE_SAME_TRUST_DOMAIN",
                "cache_key": key, "verification": verdict,
                "provenance_note": "reference_id and verification_method are audit labels, not proof of external independence"}

    def compute(self, opcode: str, args: list[Any], attrs: dict[str, Any] | None = None,
                opcode_version: int = 1, profile: str = REFERENCE_PROFILE) -> dict[str, Any]:
        """Return a verified exact-cache hit or execute the reference operation."""
        cached = self.get_result(opcode, args, attrs, opcode_version, profile)
        if cached is not None:
            return {"result": cached, "source": "EXACT_CACHE"}
        result = execute_instruction(opcode, args, attrs)
        return {"result": result, "source": "REFERENCE_EXECUTION"}

    def invalidate(self, opcode: str | None = None,
                   opcode_version: int | None = None) -> int:
        clauses, values = [], []
        if opcode is not None:
            clauses.append("opcode=?")
            values.append(opcode)
        if opcode_version is not None:
            clauses.append("opcode_version=?")
            values.append(opcode_version)
        where = " WHERE " + " AND ".join(clauses) if clauses else ""
        cur = self.db.execute("DELETE FROM result_cache" + where, values)
        self.db.commit()
        return cur.rowcount

    @staticmethod
    def _validate_program(program: dict[str, Any], input_names: set[str] | None = None) -> None:
        if (not isinstance(program, dict)
                or set(program) - {"instructions", "outputs", "contracts"}
                or not isinstance(program.get("instructions"), list)):
            raise CGISAError("template must contain only an instruction list and outputs")
        allowed = CACHEABLE_OPS | {"cg.verify.compare"}
        defined = set(input_names or ())
        for index, ins in enumerate(program["instructions"]):
            if not isinstance(ins, dict):
                raise CGISAError(f"invalid instruction at index {index}")
            if "const" in ins:
                if set(ins) != {"const", "out"} or not isinstance(ins["out"], str) or not ins["out"]:
                    raise CGISAError(f"invalid constant at index {index}")
                if ins["out"] in defined:
                    raise CGISAError(f"SSA register redefinition at instruction {index}")
                _json_bytes(ins["const"])
                defined.add(ins["out"])
                continue
            if ins.get("op") not in allowed:
                raise CGISAError(f"template opcode not allow-listed at index {index}")
            if set(ins) - {"op", "in", "out", "attrs"}:
                raise CGISAError(f"unknown instruction fields at index {index}")
            if (not isinstance(ins.get("in"), list)
                    or any(not isinstance(name, str) or not name for name in ins["in"])
                    or not isinstance(ins.get("out"), str) or not ins["out"]):
                raise CGISAError(f"invalid instruction operands at index {index}")
            if not isinstance(ins.get("attrs", {}), dict):
                raise CGISAError(f"instruction attributes must be an object at index {index}")
            if ins["out"] in defined:
                raise CGISAError(f"SSA register redefinition at instruction {index}")
            missing = [name for name in ins["in"] if name not in defined]
            if missing:
                raise CGISAError(f"use-before-definition at instruction {index}: {missing}")
            _json_bytes(ins.get("attrs", {}))
            defined.add(ins["out"])
        outputs = program.get("outputs", [])
        if (not isinstance(outputs, list) or not outputs
                or any(not isinstance(name, str) or not name for name in outputs)
                or len(outputs) != len(set(outputs))):
            raise CGISAError("template outputs must be a unique non-empty list of register names")
        missing_outputs = [name for name in outputs if name not in defined]
        if missing_outputs:
            raise CGISAError(f"template outputs are undefined: {missing_outputs}")
        contracts = program.get("contracts", {})
        if not isinstance(contracts, dict) or set(contracts) - {"inputs", "outputs"}:
            raise CGISAError("template contracts must contain only inputs and outputs")
        if not set(contracts.get("outputs", {})) <= set(program.get("outputs", [])):
            raise CGISAError("output contracts must refer to declared program outputs")
        if ("inputs" in contracts and input_names is not None
                and set(contracts["inputs"]) != set(input_names)):
            raise CGISAError("input contracts must match the declared template inputs")
        for section in ("inputs", "outputs"):
            mapping = contracts.get(section, {})
            if not isinstance(mapping, dict):
                raise CGISAError(f"{section} contracts must be an object")
            for register, contract in mapping.items():
                if (not isinstance(register, str) or not register
                        or not isinstance(contract, dict)
                        or set(contract) != {"dtype", "shape"}):
                    raise CGISAError(f"invalid {section} contract")
                dtype, shape = contract["dtype"], contract["shape"]
                if (dtype not in {"i8", "i16", "i32", "i64", "u8", "u16", "u32", "u64"}
                        or shape != []):
                    raise CGISAError("reference template contracts currently support scalar integer dtypes only")
        _json_bytes(program)

    @staticmethod
    def _execute_template(program: dict[str, Any], inputs: dict[str, Any]) -> dict[str, Any]:
        contracts = program.get("contracts", {})
        input_contracts = contracts.get("inputs", {})
        if input_contracts and set(inputs) != set(input_contracts):
            raise CGISAError("template inputs do not match the declared contract registers")

        def check(value: Any, contract: dict[str, Any], label: str) -> None:
            dtype = contract["dtype"]
            if isinstance(value, bool) or not isinstance(value, int):
                raise CGISAError(f"{label} must be an integer for {dtype}")
            bits = int(dtype[1:])
            lower = 0 if dtype.startswith("u") else -(2 ** (bits - 1))
            upper = (2 ** bits - 1) if dtype.startswith("u") else (2 ** (bits - 1) - 1)
            if not lower <= value <= upper:
                raise CGISAError(f"{label} overflows declared {dtype} range")

        for register, contract in input_contracts.items():
            check(inputs[register], contract, register)
        result = execute_program(program, inputs)
        for register, contract in contracts.get("outputs", {}).items():
            check(result[register], contract, register)
        return result

    def register_template(self, template_id: str, version: int, program: dict[str, Any],
                          test_vectors: list[dict[str, Any]]) -> dict[str, Any]:
        """Register a template after caller-supplied known-answer vectors pass; this is not independent verification."""
        if not isinstance(template_id, str) or not template_id.strip():
            raise CGISAError("template_id must be a non-empty string")
        if isinstance(version, bool) or not isinstance(version, int) or version < 1:
            raise CGISAError("template version must be a positive integer")
        if not isinstance(test_vectors, list) or not test_vectors:
            raise CGISAError("at least one known-answer test vector is required")
        if any(not isinstance(v, dict) or not isinstance(v.get("inputs"), dict)
               for v in test_vectors):
            raise CGISAError("each test vector must provide an input object")
        input_names = set(test_vectors[0]["inputs"])
        if any(set(v["inputs"]) != input_names for v in test_vectors):
            raise CGISAError("all known-answer vectors must use the same input registers")
        self._validate_program(program, input_names)
        for index, vector in enumerate(test_vectors):
            if not isinstance(vector, dict) or not {"inputs", "expected"} <= set(vector):
                raise CGISAError(f"test vector {index} must include inputs and expected")
            if not isinstance(vector["inputs"], dict):
                raise CGISAError(f"test vector inputs at index {index} must be an object")
            if set(vector) - {"inputs", "expected", "abs_tol", "rel_tol"}:
                raise CGISAError(f"unknown test-vector fields at index {index}")
            actual = self._execute_template(program, vector.get("inputs", {}))
            verdict = _compare(actual, vector.get("expected"),
                               float(vector.get("abs_tol", 0.0)),
                               float(vector.get("rel_tol", 0.0)))
            if verdict["status"] != "PASS":
                raise CGISAError(f"template test vector {index} failed")
        raw = _json_bytes(program)
        digest = _sha256(raw)
        existing = self.db.execute(
            "SELECT version,program_sha256 FROM process_templates WHERE template_id=?",
            (template_id,)).fetchone()
        if existing is not None:
            if existing["version"] != version or existing["program_sha256"] != digest:
                raise CGISAError("template IDs are immutable; use a new ID for changed code/version")
            return {"status": "TEMPLATE_ALREADY_VECTOR_CHECKED", "verification_level": "CALLER_SUPPLIED_KNOWN_ANSWER_VECTORS_ONLY", "template_id": template_id,
                    "version": version, "test_count": self.db.execute(
                        "SELECT test_count FROM process_templates WHERE template_id=?",
                        (template_id,)).fetchone()["test_count"],
                    "program_sha256": digest}
        self.db.execute("""
            INSERT INTO process_templates(template_id,version,program_json,program_sha256,
                verified,test_count,created_at)
            VALUES(?,?,?,?,1,?,?)
        """, (template_id, version, raw.decode("utf-8"), digest,
              len(test_vectors), time.time()))
        self.db.commit()
        return {"status": "TEMPLATE_VECTOR_CHECKED", "verification_level": "CALLER_SUPPLIED_KNOWN_ANSWER_VECTORS_ONLY", "template_id": template_id,
                "version": version, "test_count": len(test_vectors),
                "program_sha256": digest}

    def run_template(self, template_id: str, inputs: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(inputs, dict):
            raise CGISAError("template inputs must be an object")
        _json_bytes(inputs)
        row = self.db.execute(
            "SELECT program_json,program_sha256,verified FROM process_templates WHERE template_id=?",
            (template_id,)).fetchone()
        if row is None or row["verified"] != 1:
            raise CGISAError("template missing or not verified")
        raw = row["program_json"].encode("utf-8")
        if _sha256(raw) != row["program_sha256"]:
            raise CGISAError("template integrity check failed")
        program = json.loads(row["program_json"])
        start = time.perf_counter()
        try:
            result = self._execute_template(program, inputs)
        except Exception:
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            self._record_measured_run(template_id, False, elapsed_ms)
            raise
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        self._record_measured_run(template_id, True, elapsed_ms)
        return {"result": result, "source": "KNOWN_ANSWER_VECTOR_CHECKED_TEMPLATE",
                "verification_level": "CALLER_SUPPLIED_KNOWN_ANSWER_VECTORS_ONLY",
                "template_id": template_id, "latency_ms": elapsed_ms}

    def _record_measured_run(self, template_id: str, success: bool, latency_ms: float) -> None:
        self.db.execute(
            """INSERT INTO template_runs(template_id,success,latency_ms,observed_at,evidence_kind)
               VALUES(?,?,?,?, 'MEASURED_EXECUTION')""",
            (template_id, int(success), latency_ms, time.time()))
        self.db.commit()

    def record_template_run(self, template_id: str, success: bool, latency_ms: float) -> None:
        raise CGISAError(
            "caller-supplied success/latency is not an execution receipt; use run_template()"
        )

    def rank_templates(self) -> list[dict[str, Any]]:
        """Rank vector-checked templates by measured execution completion, reuse and latency."""
        rows = self.db.execute("""
            SELECT t.template_id,t.version,t.test_count,COUNT(r.run_id) AS uses,
                   SUM(r.success) AS successes,
                   AVG(r.success) AS success_rate,AVG(r.latency_ms) AS mean_latency,
                   MIN(r.latency_ms) AS best_latency
            FROM process_templates t LEFT JOIN template_runs r
              ON r.template_id=t.template_id AND r.evidence_kind='MEASURED_EXECUTION'
            WHERE t.verified=1 GROUP BY t.template_id,t.version,t.test_count
        """).fetchall()
        items = []
        z = 1.96  # two-sided 95% Wilson score lower bound
        for row in rows:
            n = row["uses"]
            p = row["success_rate"]
            if n:
                denominator = 1.0 + (z * z / n)
                center = p + (z * z / (2.0 * n))
                margin = z * math.sqrt((p * (1.0 - p) / n) + (z * z / (4.0 * n * n)))
                wilson_lower = max(0.0, (center - margin) / denominator)
            else:
                wilson_lower = None
            items.append({
                "template_id": row["template_id"], "version": row["version"],
                "verification_vectors": row["test_count"], "uses": row["uses"],
                "successes": row["successes"] or 0,
                "success_rate": row["success_rate"],
                "execution_success_rate": row["success_rate"],
                "ranking_metric": "execution_completed_without_exception",
                "wilson_lower_95": wilson_lower,
                "mean_latency_ms": row["mean_latency"],
                "best_latency_ms": row["best_latency"],
            })
        items.sort(key=lambda x: (
            -(x["wilson_lower_95"] if x["wilson_lower_95"] is not None else -1.0),
            -(x["success_rate"] if x["success_rate"] is not None else -1.0),
            -x["uses"],
            x["mean_latency_ms"] if x["mean_latency_ms"] is not None else float("inf"),
            x["template_id"],
        ))
        return items
