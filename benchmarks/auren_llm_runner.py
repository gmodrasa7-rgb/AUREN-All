"""Offline-first AUREN LLM pilot runner.

Only loopback OpenAI-compatible endpoints are accepted. This module never
contacts hosted model APIs, never estimates paid cost, and writes evidence
locally as append-only JSONL plus hashed response artifacts.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import os
import platform
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from typing import Any

RUNNER_VERSION = "0.1.0"
REQUIRED_TASK_FIELDS = {
    "task_id", "track", "split", "dataset_version", "license",
    "source_url", "source_revision", "source_file_path", "source_file_sha256",
    "license_url", "provenance_status", "provenance_review",
    "prompt", "expected", "grader",
}


class BenchmarkError(ValueError):
    pass


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(value: Any) -> bytes:
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True,
        separators=(",", ":"), allow_nan=False,
    ).encode("utf-8")


def validate_local_endpoint(base_url: str) -> str:
    parsed = urllib.parse.urlsplit(base_url)
    if parsed.scheme != "http" or parsed.hostname not in {
        "localhost", "127.0.0.1", "::1"
    }:
        raise BenchmarkError("only plain-HTTP loopback endpoints are permitted")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise BenchmarkError("endpoint credentials, query strings and fragments are forbidden")
    return base_url.rstrip("/")


def load_tasks(path: str | Path, split: str = "development") -> tuple[list[dict], str]:
    raw = Path(path).read_bytes()
    digest = sha256_bytes(raw)
    tasks: list[dict] = []
    seen: set[str] = set()
    for line_no, line in enumerate(raw.decode("utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            raise BenchmarkError(f"invalid JSONL at line {line_no}: {exc}") from exc
        missing = REQUIRED_TASK_FIELDS - set(item)
        if missing:
            raise BenchmarkError(f"line {line_no} missing fields: {sorted(missing)}")
        if not all(isinstance(item[k], str) and item[k].strip()
                   for k in ("task_id", "track", "split", "dataset_version", "license", "prompt")):
            raise BenchmarkError(f"line {line_no} has empty/non-string metadata")
        if item["provenance_status"] != "APPROVED":
            raise BenchmarkError("dataset provenance/license review is not APPROVED")
        source_revision = item["source_revision"]
        source_digest = item["source_file_sha256"]
        if (not isinstance(source_revision, str)
                or len(source_revision) not in (40, 64)
                or any(ch not in "0123456789abcdef" for ch in source_revision.lower())):
            raise BenchmarkError("source_revision must be an immutable 40/64-character hex commit")
        if (not isinstance(source_digest, str) or len(source_digest) != 64
                or any(ch not in "0123456789abcdef" for ch in source_digest.lower())):
            raise BenchmarkError("source_file_sha256 must be a 64-character SHA-256 digest")
        if (not isinstance(item["source_file_path"], str) or not item["source_file_path"].strip()):
            raise BenchmarkError("source_file_path must be a non-empty relative path")
        source_rel = Path(item["source_file_path"])
        if source_rel.is_absolute() or ".." in source_rel.parts:
            raise BenchmarkError("source_file_path must stay within dataset directory")
        source_file = Path(path).resolve().parent.joinpath(source_rel).resolve()
        dataset_root = Path(path).resolve().parent
        if not source_file.is_relative_to(dataset_root) or not source_file.is_file():
            raise BenchmarkError("source dataset file is missing or outside dataset directory")
        if sha256_bytes(source_file.read_bytes()) != source_digest.lower():
            raise BenchmarkError("source dataset file SHA-256 mismatch")
        for field in ("source_url", "license_url"):
            if not isinstance(item[field], str):
                raise BenchmarkError(f"{field} must be an HTTPS URL")
            parsed = urllib.parse.urlsplit(item[field])
            if parsed.scheme != "https" or not parsed.netloc:
                raise BenchmarkError(f"{field} must be an HTTPS URL")
        review = item["provenance_review"]
        if not isinstance(review, dict):
            raise BenchmarkError("provenance_review must be a structured review record")
        required_review = {
            "schema_version", "review_id", "reviewer_id", "reviewed_at",
            "decision", "scope", "evidence_url", "evidence_path",
            "evidence_sha256", "source_file_sha256",
        }
        if required_review - set(review):
            raise BenchmarkError(
                f"provenance_review missing fields: {sorted(required_review - set(review))}"
            )
        if review["schema_version"] != "1.0.0":
            raise BenchmarkError("unsupported provenance_review schema_version")
        for field in ("review_id", "reviewer_id", "reviewed_at", "decision",
                      "evidence_url", "evidence_path", "evidence_sha256",
                      "source_file_sha256"):
            if not isinstance(review[field], str) or not review[field].strip():
                raise BenchmarkError(f"provenance_review.{field} must be a non-empty string")
        if review["decision"] != "APPROVED":
            raise BenchmarkError("provenance review decision is not APPROVED")
        if (not isinstance(review["scope"], list) or not review["scope"]
                or any(not isinstance(v, str) or not v.strip() for v in review["scope"])):
            raise BenchmarkError("provenance_review.scope must be a non-empty string list")
        if review["source_file_sha256"].lower() != source_digest.lower():
            raise BenchmarkError("reviewed source digest does not match task source_file_sha256")
        try:
            reviewed_at = dt.datetime.fromisoformat(review["reviewed_at"].replace("Z", "+00:00"))
        except ValueError as exc:
            raise BenchmarkError("provenance_review.reviewed_at must be ISO-8601 UTC") from exc
        if reviewed_at.tzinfo is None or reviewed_at.utcoffset() != dt.timedelta(0):
            raise BenchmarkError("provenance_review.reviewed_at must include UTC timezone")
        if reviewed_at > dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=5):
            raise BenchmarkError("provenance_review.reviewed_at cannot be in the future")
        evidence_url = urllib.parse.urlsplit(review["evidence_url"])
        if evidence_url.scheme != "https" or not evidence_url.netloc:
            raise BenchmarkError("provenance_review.evidence_url must be HTTPS")
        evidence_rel = Path(review["evidence_path"])
        if evidence_rel.is_absolute() or ".." in evidence_rel.parts:
            raise BenchmarkError("provenance_review.evidence_path must stay within dataset directory")
        evidence_file = Path(path).resolve().parent.joinpath(evidence_rel).resolve()
        dataset_root = Path(path).resolve().parent
        if not evidence_file.is_relative_to(dataset_root) or not evidence_file.is_file():
            raise BenchmarkError("provenance review evidence file is missing or outside dataset directory")
        evidence_digest = review["evidence_sha256"]
        if (len(evidence_digest) != 64
                or any(ch not in "0123456789abcdef" for ch in evidence_digest.lower())):
            raise BenchmarkError("provenance_review.evidence_sha256 must be a SHA-256 digest")
        if sha256_bytes(evidence_file.read_bytes()) != evidence_digest.lower():
            raise BenchmarkError("provenance review evidence SHA-256 mismatch")
        if item["task_id"] in seen:
            raise BenchmarkError(f"duplicate task_id: {item['task_id']}")
        seen.add(item["task_id"])
        if item["grader"] != "exact_match":
            raise BenchmarkError(f"unsupported deterministic grader: {item['grader']}")
        if item["split"] == split:
            tasks.append(item)
    return tasks, digest


def grade_exact_match(actual: str, expected: Any) -> dict[str, Any]:
    if not isinstance(expected, str):
        raise BenchmarkError("exact_match expected value must be a string")
    passed = actual.strip() == expected.strip()
    return {"grader": "exact_match", "status": "PASS" if passed else "FAIL"}


class LocalOpenAICompatible:
    def __init__(self, base_url: str, model: str, timeout_s: float = 120.0):
        self.base_url = validate_local_endpoint(base_url)
        self.model = model
        self.timeout_s = timeout_s
        self.opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def generate(self, prompt: str, max_tokens: int, temperature: float) -> dict[str, Any]:
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
            "temperature": temperature,
        }
        request = urllib.request.Request(
            self.base_url + "/v1/chat/completions",
            data=canonical_json(payload),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        started = time.perf_counter()
        try:
            with self.opener.open(request, timeout=self.timeout_s) as response:
                raw = response.read()
        except urllib.error.URLError as exc:
            raise BenchmarkError(f"LOCAL_ENDPOINT_ERROR: {exc}") from exc
        elapsed_ms = (time.perf_counter() - started) * 1000.0
        try:
            body = json.loads(raw)
            text = body["choices"][0]["message"]["content"]
        except (json.JSONDecodeError, KeyError, IndexError, TypeError) as exc:
            raise BenchmarkError("INVALID_PROVIDER_RESPONSE") from exc
        if not isinstance(text, str):
            raise BenchmarkError("INVALID_PROVIDER_CONTENT")
        return {
            "body": body,
            "text": text,
            "latency_ms": elapsed_ms,
            "raw_sha256": sha256_bytes(raw),
        }


def verify_ledger(path: str | Path) -> str:
    """Verify the complete SHA-256 chain and return the last record hash."""
    ledger = Path(path)
    previous = "0" * 64
    if not ledger.exists():
        return previous
    for line_no, line in enumerate(ledger.read_bytes().splitlines(), 1):
        if not line:
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            raise BenchmarkError(f"ledger JSON corruption at line {line_no}") from exc
        claimed = record.pop("ledger_record_sha256", None)
        if record.get("ledger_prev_sha256") != previous:
            raise BenchmarkError(f"ledger chain break at line {line_no}")
        actual = sha256_bytes(canonical_json(record))
        if claimed != actual:
            raise BenchmarkError(f"ledger record hash mismatch at line {line_no}")
        previous = claimed
    return previous


def append_jsonl(path: Path, record: dict[str, Any]) -> dict[str, Any]:
    path.parent.mkdir(parents=True, exist_ok=True)
    sealed = dict(record)
    sealed["ledger_prev_sha256"] = verify_ledger(path)
    sealed["ledger_record_sha256"] = sha256_bytes(canonical_json(sealed))
    encoded = canonical_json(sealed) + b"\n"
    # Single-writer append; fsync makes each completed record durable.
    with path.open("ab") as stream:
        stream.write(encoded)
        stream.flush()
        os.fsync(stream.fileno())
    return sealed


def run_pilot(
    dataset: str | Path,
    ledger: str | Path,
    artifacts: str | Path,
    model: str,
    base_url: str = "http://127.0.0.1:11434",
    repeats: int = 1,
    split: str = "development",
    allow_holdout: bool = False,
    max_tokens: int = 512,
    temperature: float = 0.0,
    timeout_s: float = 120.0,
    max_cost_usd: float = 0.0,
) -> list[dict[str, Any]]:
    if max_cost_usd != 0:
        raise BenchmarkError("paid inference is disabled; max_cost_usd must be 0")
    if split == "holdout" and not allow_holdout:
        raise BenchmarkError("holdout execution requires --allow-holdout")
    if (isinstance(repeats, bool) or not isinstance(repeats, int) or repeats < 1
            or isinstance(max_tokens, bool) or not isinstance(max_tokens, int) or max_tokens < 1
            or not math.isfinite(float(timeout_s)) or timeout_s <= 0
            or not math.isfinite(float(temperature)) or not 0.0 <= temperature <= 2.0):
        raise BenchmarkError("repeats/max_tokens must be positive integers; timeout must be positive; temperature must be finite in [0,2]")
    if not isinstance(model, str) or not model.strip():
        raise BenchmarkError("model must be a non-empty identifier")
    tasks, dataset_sha = load_tasks(dataset, split=split)
    if not tasks:
        raise BenchmarkError(f"no tasks found for split: {split}")
    adapter = LocalOpenAICompatible(base_url, model, timeout_s)
    ledger_path, artifact_dir = Path(ledger), Path(artifacts)
    artifact_dir.mkdir(parents=True, exist_ok=True)
    runner_sha = sha256_bytes(Path(__file__).read_bytes())
    environment = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "runner_version": RUNNER_VERSION,
        "runner_sha256": runner_sha,
        "endpoint_kind": "loopback_openai_compatible",
    }
    env_sha = sha256_bytes(canonical_json(environment))
    records = []
    for task in tasks:
        for repeat_index in range(repeats):
            run_id = str(uuid.uuid4())
            prompt_sha = sha256_bytes(task["prompt"].encode("utf-8"))
            record: dict[str, Any] = {
                "schema_version": "1.0.0",
                "run_id": run_id,
                "task_id": task["task_id"],
                "track": task["track"],
                "split": task["split"],
                "dataset_version": task["dataset_version"],
                "dataset_sha256": dataset_sha,
                "license": task["license"],
                "model_id": model,
                "provider_or_runtime": "local_openai_compatible",
                "runtime_version": None,
                "prompt_sha256": prompt_sha,
                "tool_environment_digest": env_sha,
                "generation_parameters": {
                    "temperature": temperature,
                    "max_output_tokens": max_tokens,
                    "repeat_index": repeat_index,
                },
                "input_tokens": None,
                "output_tokens": None,
                "latency_ms": None,
                "time_to_first_token_ms": None,
                "tokens_per_second": None,
                "cost_usd": 0.0,
                "peak_vram_mb": None,
                "peak_ram_mb": None,
                "raw_output_ref": None,
                "raw_output_sha256": None,
                "tool_trace_ref": None,
                "grader_version": "exact_match-v1",
                "result": "ERROR",
                "failure_class": None,
                "verification_level": "LOCAL_RESPONSE_ONLY",
            }
            try:
                generated = adapter.generate(task["prompt"], max_tokens, temperature)
                body = generated["body"]
                usage = body.get("usage") or {}
                input_tokens = usage.get("prompt_tokens")
                output_tokens = usage.get("completion_tokens")
                record.update({
                    "input_tokens": input_tokens,
                    "output_tokens": output_tokens,
                    "latency_ms": round(generated["latency_ms"], 6),
                    "tokens_per_second": (
                        round(output_tokens / (generated["latency_ms"] / 1000.0), 4)
                        if isinstance(output_tokens, int) and generated["latency_ms"] > 0
                        else None
                    ),
                    "raw_output_sha256": generated["raw_sha256"],
                })
                verdict = grade_exact_match(generated["text"], task["expected"])
                artifact_name = f"{run_id}.json"
                artifact_path = artifact_dir / artifact_name
                artifact_bytes = canonical_json({
                    "response": body,
                    "response_text": generated["text"],
                    "grader": verdict,
                })
                artifact_path.write_bytes(artifact_bytes)
                record["raw_output_ref"] = str(artifact_path)
                record["artifact_sha256"] = sha256_bytes(artifact_bytes)
                record["result"] = verdict["status"]
            except Exception as exc:  # retain failures as first-class evidence
                record["failure_class"] = (
                    str(exc).split(":", 1)[0] if isinstance(exc, BenchmarkError)
                    else type(exc).__name__
                )
                record["error_summary"] = str(exc)[:500]
            records.append(append_jsonl(ledger_path, record))
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", required=True, help="JSONL task file")
    parser.add_argument("--ledger", default="runs/llm-evidence.jsonl")
    parser.add_argument("--artifacts", default="runs/artifacts")
    parser.add_argument("--model", required=True)
    parser.add_argument("--base-url", default="http://127.0.0.1:11434")
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--split", default="development")
    parser.add_argument("--allow-holdout", action="store_true")
    parser.add_argument("--max-tokens", type=int, default=512)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--timeout", type=float, default=120.0)
    parser.add_argument("--max-cost-usd", type=float, default=0.0)
    args = parser.parse_args()
    records = run_pilot(
        args.dataset, args.ledger, args.artifacts, args.model,
        base_url=args.base_url, repeats=args.repeats, split=args.split,
        allow_holdout=args.allow_holdout, max_tokens=args.max_tokens,
        temperature=args.temperature, timeout_s=args.timeout,
        max_cost_usd=args.max_cost_usd,
    )
    passed = sum(row["result"] == "PASS" for row in records)
    failed = sum(row["result"] == "FAIL" for row in records)
    errors = sum(row["result"] == "ERROR" for row in records)
    print(json.dumps({
        "runs": len(records), "pass": passed, "fail": failed, "error": errors,
        "ledger": args.ledger, "paid_inference": False,
    }, sort_keys=True))
    return 0 if errors == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
