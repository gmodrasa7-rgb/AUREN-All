"""Privacy-minimized computation trace atlas for AUREN-CGISA.

Accepts structural operation traces only. Tensor values, prompts, outputs,
file paths, provider names and arbitrary free text are intentionally excluded.
Trace observations create candidates; they never auto-promote executable code.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import sqlite3
import time
from collections import defaultdict
from typing import Any

from cgisa_reference_runtime import CGISAError

TRACE_SCHEMA_VERSION = 1
ALLOWED_ATTRS = {
    "axis", "axes", "dtype", "input_dtype", "output_dtype",
    "accumulator_dtype", "layout", "transpose_a", "transpose_b",
    "keepdims", "normalized_shape", "epsilon", "quantization",
    "rounding", "determinism", "shape", "strides",
}
MAX_OPERATIONS = 4096
MAX_TRACE_BYTES = 2_000_000


def _canonical(value: Any) -> bytes:
    try:
        return json.dumps(value, sort_keys=True, separators=(",", ":"),
                          ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise CGISAError(f"trace is not strict JSON: {exc}") from exc


def _digest(value: Any) -> str:
    return hashlib.sha256(_canonical(value)).hexdigest()


def _identifier(value: Any, field: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_.:-]{0,63}", value):
        raise CGISAError(f"{field} must be a bounded structural identifier")
    return value


def _opaque_token(value: Any, field: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{15,63}", value):
        raise CGISAError(f"{field} must be a 16..64 character opaque token")
    return value


def _safe_attr(value: Any, field: str = "attribute") -> None:
    if isinstance(value, bool) or value is None:
        return
    if isinstance(value, (int, float)):
        if isinstance(value, float) and not math.isfinite(value):
            raise CGISAError(f"{field} must be finite")
        return
    if isinstance(value, str):
        _identifier(value, field)
        return
    if isinstance(value, list):
        if len(value) > 256:
            raise CGISAError(f"{field} list is too long")
        for item in value:
            _safe_attr(item, field)
        return
    if isinstance(value, dict):
        if len(value) > 64:
            raise CGISAError(f"{field} object is too large")
        for key, item in value.items():
            _identifier(key, field + " key")
            _safe_attr(item, field)
        return
    raise CGISAError(f"{field} has an unsupported value type")


def normalize_trace(trace: dict[str, Any]) -> dict[str, Any]:
    """Validate and normalize an opaque structural trace; never accepts tensor values."""
    if not isinstance(trace, dict) or set(trace) != {
        "schema_version", "trace_id", "source_id", "operations"
    }:
        raise CGISAError("trace must contain only schema_version, trace_id, source_id, operations")
    if trace["schema_version"] != TRACE_SCHEMA_VERSION:
        raise CGISAError("unsupported trace schema version")
    for field in ("trace_id", "source_id"):
        value = trace[field]
        _opaque_token(value, field)
    operations = trace["operations"]
    if not isinstance(operations, list) or not operations or len(operations) > MAX_OPERATIONS:
        raise CGISAError("operations must be a non-empty bounded list")

    produced_refs: dict[str, str] = {}
    all_output_refs = []
    for index, op in enumerate(operations):
        if not isinstance(op, dict) or not isinstance(op.get("outputs"), list):
            raise CGISAError(f"operation {index} has invalid outputs")
        for operand in op["outputs"]:
            if not isinstance(operand, dict) or not isinstance(operand.get("ref"), str):
                raise CGISAError(f"operation {index} has invalid output reference")
            all_output_refs.append(operand["ref"])
    if len(all_output_refs) != len(set(all_output_refs)):
        raise CGISAError("SSA output references must be globally unique")

    normalized_ops = []
    next_value = 0
    for index, op in enumerate(operations):
        if not isinstance(op, dict) or set(op) != {
            "op", "version", "inputs", "outputs", "attrs"
        }:
            raise CGISAError(f"operation {index} has unknown or missing fields")
        op_id = op["op"]
        version = op["version"]
        if (not isinstance(op_id, str) or not re.fullmatch(r"cg\.[a-z0-9_.]+", op_id)
                or isinstance(version, bool) or not isinstance(version, int) or version < 1):
            raise CGISAError(f"operation {index} has invalid opcode or version")
        if not isinstance(op["inputs"], list) or not isinstance(op["outputs"], list):
            raise CGISAError(f"operation {index} inputs/outputs must be lists")
        if not isinstance(op["attrs"], dict) or set(op["attrs"]) - ALLOWED_ATTRS:
            raise CGISAError(f"operation {index} contains unapproved attributes")
        for key, value in op["attrs"].items():
            _identifier(key, "attribute key")
            _safe_attr(value, key)

        normalized_inputs = []
        for operand in op["inputs"]:
            if not isinstance(operand, dict) or set(operand) != {"ref", "dtype", "shape"}:
                raise CGISAError(f"operation {index} input must contain ref, dtype, shape only")
            ref, dtype, shape = operand["ref"], operand["dtype"], operand["shape"]
            _identifier(ref, "input ref")
            _identifier(dtype, "input dtype")
            if not isinstance(shape, list) or any(
                isinstance(dim, bool) or not isinstance(dim, int) and not isinstance(dim, str)
                for dim in shape
            ):
                raise CGISAError(f"operation {index} input shape is invalid")
            if any(isinstance(dim, int) and dim < -1 for dim in shape):
                raise CGISAError(f"operation {index} input shape contains a dimension below -1")
            for dim in shape:
                if isinstance(dim, str):
                    _identifier(dim, "symbolic dimension")
            if ref in produced_refs:
                value_ref = produced_refs[ref]
            else:
                if ref in all_output_refs:
                    raise CGISAError(f"operation {index} has a forward or cyclic SSA reference")
                if not re.fullmatch(r"arg[0-9]+", ref):
                    raise CGISAError(
                        f"operation {index} external inputs must use stable argN slots")
                value_ref = ref
            normalized_inputs.append({"ref": value_ref, "dtype": dtype, "shape": shape})

        normalized_outputs = []
        for operand in op["outputs"]:
            if not isinstance(operand, dict) or set(operand) != {"ref", "dtype", "shape"}:
                raise CGISAError(f"operation {index} output must contain ref, dtype, shape only")
            ref, dtype, shape = operand["ref"], operand["dtype"], operand["shape"]
            _identifier(ref, "output ref")
            if ref in produced_refs or re.fullmatch(r"arg[0-9]+", ref):
                raise CGISAError(f"operation {index} output ref is invalid or ambiguous")
            _identifier(dtype, "output dtype")
            if not isinstance(shape, list):
                raise CGISAError(f"operation {index} output shape is invalid")
            if any(isinstance(dim, bool) or not isinstance(dim, int) and not isinstance(dim, str) for dim in shape):
                raise CGISAError(f"operation {index} output shape is invalid")
            if any(isinstance(dim, int) and dim < -1 for dim in shape):
                raise CGISAError(f"operation {index} output shape contains a dimension below -1")
            for dim in shape:
                if isinstance(dim, str):
                    _identifier(dim, "symbolic dimension")
            value_ref = f"v{next_value}"
            next_value += 1
            produced_refs[ref] = value_ref
            normalized_outputs.append({"ref": value_ref, "dtype": dtype, "shape": shape})

        # Safe canonicalization: integer add/mul are commutative under their
        # declared integer type. Floating-point and unknown operations preserve order.
        if (op_id in {"cg.scalar.add", "cg.scalar.mul"}
                and len(normalized_inputs) == 2
                and normalized_inputs[0]["dtype"] == normalized_inputs[1]["dtype"]
                and normalized_inputs[0]["dtype"].startswith(("i", "u"))
                and normalized_inputs[0]["shape"] == normalized_inputs[1]["shape"] == []):
            normalized_inputs.sort(key=_canonical)

        normalized_ops.append({
            "op": op_id, "version": version,
            "inputs": normalized_inputs, "outputs": normalized_outputs,
            "attrs": op["attrs"],
        })
    normalized = {
        "schema_version": TRACE_SCHEMA_VERSION,
        "operations": normalized_ops,
    }
    if len(_canonical(normalized)) > MAX_TRACE_BYTES:
        raise CGISAError("normalized trace exceeds size limit")
    return normalized


class ComputationTraceAtlas:
    """SQLite store for privacy-minimized trace observations and candidate mining."""

    def __init__(self, path: str = ":memory:") -> None:
        self.db = sqlite3.connect(path, timeout=10.0)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.execute("PRAGMA busy_timeout=10000")
        if path != ":memory:":
            self.db.execute("PRAGMA journal_mode=WAL")
            self.db.execute("PRAGMA synchronous=FULL")
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS traces(
            trace_id TEXT PRIMARY KEY, source_id TEXT NOT NULL,
            trace_fingerprint TEXT NOT NULL, op_count INTEGER NOT NULL,
            ingested_at REAL NOT NULL
        );
        CREATE TABLE IF NOT EXISTS observed_ops(
            trace_id TEXT NOT NULL REFERENCES traces(trace_id) ON DELETE CASCADE,
            position INTEGER NOT NULL, op TEXT NOT NULL, version INTEGER NOT NULL,
            op_fingerprint TEXT NOT NULL, op_json TEXT NOT NULL,
            PRIMARY KEY(trace_id, position)
        );
        CREATE INDEX IF NOT EXISTS idx_observed_ops ON observed_ops(op,version);
        CREATE TABLE IF NOT EXISTS pattern_candidates(
            pattern_fingerprint TEXT PRIMARY KEY, ngram_size INTEGER NOT NULL,
            pattern_json TEXT NOT NULL, trace_count INTEGER NOT NULL,
            independent_sources INTEGER NOT NULL, status TEXT NOT NULL
                CHECK(status IN ('candidate','rejected','promoted')),
            updated_at REAL NOT NULL
        );
        """)
        self.db.commit()

    def close(self) -> None:
        self.db.close()

    def ingest(self, trace: dict[str, Any]) -> dict[str, Any]:
        normalized = normalize_trace(trace)
        trace_id, source_id = trace["trace_id"], trace["source_id"]
        trace_fp = _digest(normalized)
        now = time.time()
        try:
            self.db.execute("BEGIN IMMEDIATE")
            self.db.execute(
                "INSERT INTO traces VALUES(?,?,?,?,?)",
                (trace_id, source_id, trace_fp, len(normalized["operations"]), now))
            for position, op in enumerate(normalized["operations"]):
                self.db.execute(
                    "INSERT INTO observed_ops VALUES(?,?,?,?,?,?)",
                    (trace_id, position, op["op"], op["version"],
                     _digest(op), _canonical(op).decode("utf-8")))
            self.db.commit()
        except sqlite3.IntegrityError as exc:
            self.db.rollback()
            if "traces.trace_id" in str(exc):
                raise CGISAError("duplicate trace_id; duplicate observation rejected") from exc
            raise
        return {"status": "OBSERVED_NOT_VERIFIED", "trace_fingerprint": trace_fp,
                "operation_count": len(normalized["operations"])}

    def top_operations(self, limit: int = 50) -> list[dict[str, Any]]:
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 1000:
            raise CGISAError("limit must be an integer from 1 to 1000")
        rows = self.db.execute("""
            SELECT o.op,o.version,COUNT(*) AS occurrences,
                   COUNT(DISTINCT t.trace_id) AS traces,
                   COUNT(DISTINCT t.source_id) AS independent_sources
            FROM observed_ops o JOIN traces t USING(trace_id)
            GROUP BY o.op,o.version
            ORDER BY independent_sources DESC,traces DESC,occurrences DESC,o.op
            LIMIT ?
        """, (limit,)).fetchall()
        return [dict(row) for row in rows]

    def mine_ngrams(self, min_sources: int = 2, max_n: int = 4) -> list[dict[str, Any]]:
        if (isinstance(min_sources, bool) or not isinstance(min_sources, int)
                or min_sources < 2 or isinstance(max_n, bool)
                or not isinstance(max_n, int) or not 2 <= max_n <= 8):
            raise CGISAError("min_sources >= 2 and max_n in 2..8 are required")
        rows = self.db.execute("""
            SELECT t.trace_id,t.source_id,o.position,o.op_json
            FROM traces t JOIN observed_ops o USING(trace_id)
            ORDER BY t.trace_id,o.position
        """).fetchall()
        traces: dict[str, dict[str, Any]] = defaultdict(lambda: {"source": "", "trace_id": "", "ops": []})
        for row in rows:
            traces[row["trace_id"]]["source"] = row["source_id"]
            traces[row["trace_id"]]["trace_id"] = row["trace_id"]
            traces[row["trace_id"]]["ops"].append(json.loads(row["op_json"]))
        candidates: dict[str, dict[str, Any]] = {}
        for item in traces.values():
            ops = item["ops"]
            for n in range(2, min(max_n, len(ops)) + 1):
                for start in range(len(ops) - n + 1):
                    pattern = ops[start:start+n]
                    fp = _digest(pattern)
                    entry = candidates.setdefault(fp, {
                        "pattern": pattern, "traces": set(), "sources": set(), "n": n
                    })
                    entry["traces"].add(item["trace_id"])
                    entry["sources"].add(item["source"])
        result = []
        now = time.time()
        for fp, item in candidates.items():
            if len(item["sources"]) < min_sources:
                continue
            pattern_json = _canonical(item["pattern"]).decode("utf-8")
            self.db.execute("""
                INSERT INTO pattern_candidates VALUES(?,?,?,?,?,'candidate',?)
                ON CONFLICT(pattern_fingerprint) DO UPDATE SET
                    trace_count=excluded.trace_count,
                    independent_sources=excluded.independent_sources,
                    updated_at=excluded.updated_at
                WHERE pattern_candidates.status='candidate'
            """, (fp, item["n"], pattern_json, len(item["traces"]),
                  len(item["sources"]), now))
            result.append({
                "pattern_fingerprint": fp, "ngram_size": item["n"],
                "trace_count": len(item["traces"]),
                "independent_sources": len(item["sources"]),
                "status": "candidate",
            })
        self.db.commit()
        result.sort(key=lambda x: (-x["independent_sources"], -x["trace_count"],
                                   -x["ngram_size"], x["pattern_fingerprint"]))
        return result

    def candidate_program(self, pattern_fingerprint: str) -> dict[str, Any]:
        """Convert a mined pattern into a non-executable template proposal.

        Promotion remains a separate operation requiring known-answer vectors
        through ComputationAnswerAtlas.register_template().
        """
        row = self.db.execute(
            "SELECT pattern_json,status FROM pattern_candidates WHERE pattern_fingerprint=?",
            (pattern_fingerprint,)).fetchone()
        if row is None or row["status"] != "candidate":
            raise CGISAError("pattern is missing or not an unpromoted candidate")
        pattern = json.loads(row["pattern_json"])
        instructions = []
        produced = set()
        consumed = set()
        input_contracts: dict[str, dict[str, Any]] = {}
        output_contracts: dict[str, dict[str, Any]] = {}
        for index, op in enumerate(pattern):
            if op["op"] not in {"cg.scalar.add", "cg.scalar.sub", "cg.scalar.mul"}:
                raise CGISAError(f"candidate operation {index} is outside the checked integer-scalar subset")
            if len(op["outputs"]) != 1 or len(op["inputs"]) != 2 or op["attrs"]:
                raise CGISAError(f"candidate operation {index} has unsupported arity or attributes")
            inputs = [operand["ref"] for operand in op["inputs"]]
            output = op["outputs"][0]["ref"]
            all_operands = op["inputs"] + op["outputs"]
            for operand in all_operands:
                if operand["dtype"] not in {"i8", "i16", "i32", "i64", "u8", "u16", "u32", "u64"} or operand["shape"] != []:
                    raise CGISAError(f"candidate operation {index} is not scalar integer typed")
            if op["outputs"][0]["dtype"] != op["inputs"][0]["dtype"] or any(
                operand["dtype"] != op["inputs"][0]["dtype"] for operand in op["inputs"]
            ):
                raise CGISAError(f"candidate operation {index} has mixed integer dtypes")
            contract = {"dtype": op["inputs"][0]["dtype"], "shape": []}
            for operand in op["inputs"]:
                ref = operand["ref"]
                if ref not in produced and not re.fullmatch(r"arg[0-9]+", ref):
                    raise CGISAError(f"candidate operation {index} has unresolved input {ref}")
                if re.fullmatch(r"arg[0-9]+", ref):
                    prior = input_contracts.setdefault(ref, contract)
                    if prior != contract:
                        raise CGISAError(f"input {ref} has inconsistent type contracts")
                elif ref in output_contracts and output_contracts[ref] != contract:
                    raise CGISAError(f"intermediate value {ref} changes its type contract")
                consumed.add(ref)
            produced.add(output)
            output_contracts[output] = {"dtype": op["outputs"][0]["dtype"], "shape": []}
            instructions.append({"op": op["op"], "in": inputs, "out": output})
        outputs = sorted(produced - consumed)
        if not outputs:
            raise CGISAError("candidate has no externally visible output")
        return {
            "status": "PROPOSED_TEMPLATE_NOT_VERIFIED",
            "pattern_fingerprint": pattern_fingerprint,
            "program": {
                "instructions": instructions, "outputs": outputs,
                "contracts": {"inputs": input_contracts,
                              "outputs": {name: output_contracts[name] for name in outputs}},
            },
            "required_inputs": sorted(input_contracts),
            "promotion_gate": "known-answer vectors + IVS-0R independent review",
        }

    def candidate_queue(self, limit: int = 100) -> list[dict[str, Any]]:
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 1000:
            raise CGISAError("limit must be an integer from 1 to 1000")
        rows = self.db.execute("""
            SELECT pattern_fingerprint,ngram_size,trace_count,
                   independent_sources,status,pattern_json
            FROM pattern_candidates WHERE status='candidate'
            ORDER BY independent_sources DESC,trace_count DESC,ngram_size DESC
            LIMIT ?
        """, (limit,)).fetchall()
        return [dict(row) for row in rows]
