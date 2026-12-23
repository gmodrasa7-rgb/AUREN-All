"""Validate evidence-linked research records without promoting claims by assertion."""
from __future__ import annotations
import json
import re
from pathlib import Path
from typing import Any

STATUSES = {"observed", "supported", "confirmed", "inferred", "hypothesis", "refuted", "indeterminate", "not_run", "blocked", "superseded"}
CLAIM_KINDS = {"observation", "source_claim", "calculation", "inference", "hypothesis", "normative_choice"}
REVIEW_STATES = {"not_requested", "pending", "passed", "failed", "indeterminate"}
ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{1,95}$")

class RecordError(ValueError):
    pass

def validate_record(record: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["record must be a JSON object"]
    required = {"record_id", "claim", "claim_kind", "status", "author_role", "created_at", "scope", "evidence", "alternatives", "tests", "independent_review", "dependencies"}
    missing = required - set(record)
    extra = set(record) - required - {"supersedes"}
    if missing: errors.append("missing fields: " + ", ".join(sorted(missing)))
    if extra: errors.append("unsupported fields: " + ", ".join(sorted(extra)))
    if missing: return errors
    if not isinstance(record["record_id"], str) or not ID.fullmatch(record["record_id"]): errors.append("record_id must be an opaque stable identifier")
    if not isinstance(record["claim"], str) or not record["claim"].strip(): errors.append("claim must be non-empty")
    if not isinstance(record["claim_kind"], str) or record["claim_kind"] not in CLAIM_KINDS: errors.append("unsupported claim_kind")
    if not isinstance(record["status"], str) or record["status"] not in STATUSES: errors.append("unsupported status")
    if not isinstance(record["author_role"], str) or not record["author_role"].strip(): errors.append("author_role must be non-empty")
    if not isinstance(record["created_at"], str) or "T" not in record["created_at"]: errors.append("created_at must be an ISO-8601 timestamp")
    if not isinstance(record["scope"], dict) or not record["scope"].get("conditions") or not record["scope"].get("limitations"):
        errors.append("scope must state non-empty conditions and limitations")
    evidence = record["evidence"]
    if not isinstance(evidence, list): errors.append("evidence must be a list")
    else:
        seen = set()
        for i, item in enumerate(evidence):
            if not isinstance(item, dict) or not {"source_id", "source_type", "locator", "supports"}.issubset(item):
                errors.append(f"evidence[{i}] requires source_id, source_type, locator, supports"); continue
            sid = item["source_id"]
            if not isinstance(sid, str) or not ID.fullmatch(sid):
                errors.append(f"evidence[{i}].source_id invalid")
            else:
                if sid in seen: errors.append(f"duplicate evidence source_id: {sid}")
                seen.add(sid)
            if not isinstance(item["source_type"], str) or item["source_type"] not in {"paper", "official_document", "repository", "dataset", "experiment", "conversation", "other"}: errors.append(f"evidence[{i}].source_type invalid")
            if not isinstance(item["locator"], str) or not item["locator"].strip(): errors.append(f"evidence[{i}].locator missing")
            if not isinstance(item["supports"], bool): errors.append(f"evidence[{i}].supports must be boolean")
    if not isinstance(record["alternatives"], list) or not record["alternatives"]:
        errors.append("alternatives must include at least one competing explanation or explicit none-found record")
    else:
        for i, alt in enumerate(record["alternatives"]):
            if not isinstance(alt, dict) or not {"alternative_id", "explanation", "discriminating_test"}.issubset(alt): errors.append(f"alternatives[{i}] incomplete")
    if not isinstance(record["tests"], list) or not record["tests"]:
        errors.append("tests must include at least one falsification/reproduction test or explicit not-run test")
    else:
        for i, test in enumerate(record["tests"]):
            if not isinstance(test, dict) or not {"test_id", "status", "failure_condition", "result_ref"}.issubset(test): errors.append(f"tests[{i}] incomplete"); continue
            if not isinstance(test["status"], str) or test["status"] not in {"passed", "failed", "not_run", "blocked", "indeterminate"}: errors.append(f"tests[{i}].status invalid")
            if not test["failure_condition"]: errors.append(f"tests[{i}] missing failure_condition")
            if test["status"] == "not_run" and test["result_ref"] not in (None, ""): errors.append(f"tests[{i}] not_run must not claim a result_ref")
    review = record["independent_review"]
    if not isinstance(review, dict) or not {"state", "reviewer_id", "independent_of_author", "evidence_ref"}.issubset(review): errors.append("independent_review incomplete")
    else:
        if not isinstance(review["state"], str) or review["state"] not in REVIEW_STATES: errors.append("independent_review.state invalid")
        if review["state"] == "passed" and (not review["reviewer_id"] or review["independent_of_author"] is not True or not review["evidence_ref"]):
            errors.append("passed independent review requires distinct reviewer, independence assertion, and evidence_ref")
    if record["status"] == "confirmed":
        if not isinstance(evidence, list) or len({x.get("source_id") for x in evidence if isinstance(x, dict) and x.get("supports") is True}) < 2:
            errors.append("confirmed requires at least two distinct supporting evidence source IDs")
        if not isinstance(review, dict) or review.get("state") != "passed": errors.append("confirmed requires passed independent review")
        if not isinstance(record["tests"], list) or not any(isinstance(t, dict) and t.get("status") == "passed" and t.get("result_ref") for t in record["tests"]):
            errors.append("confirmed requires at least one passed test with a result_ref")
    if not isinstance(record["dependencies"], list): errors.append("dependencies must be a list")
    else:
        for dep in record["dependencies"]:
            if not isinstance(dep, str) or not ID.fullmatch(dep): errors.append("dependency IDs must be opaque identifiers")
    if "supersedes" in record and (not isinstance(record["supersedes"], list) or any(not isinstance(x, str) or not ID.fullmatch(x) for x in record["supersedes"])):
        errors.append("supersedes must be a list of opaque record IDs")
    return errors

def validate_file(path: str | Path) -> list[str]:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot read valid JSON: {type(exc).__name__}"]
    return validate_record(data)
