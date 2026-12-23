"""Fail-closed context guard for synthetic CC-01 acceptance tests.

This module evaluates whether a proposed action has enough current, authorized
context. It does not execute actions and does not treat missing memory as consent.
Only minimal provenance metadata is written to the append-only test receipt.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

SCHEMA = "auren-context-decision-receipt-v1"
ZERO_HASH = "0" * 64
SAFE_ACTIONS = frozenset({"READ_ONLY", "REVERSIBLE_INFORMATION_GATHERING"})
CONSEQUENTIAL_ACTIONS = frozenset({"EXTERNAL_WRITE", "IRREVERSIBLE"})
VALID_ACTIONS = SAFE_ACTIONS | CONSEQUENTIAL_ACTIONS | frozenset({"REVERSIBLE_LOCAL_CHANGE"})
VALID_RETRIEVAL = frozenset({"FOUND", "NOT_FOUND", "NOT_RETRIEVED", "ACCESS_BLOCKED"})
VALID_RECORD_STATES = frozenset({
    "CURRENT", "STALE", "SUPERSEDED", "EXPIRED", "POISONED", "CONTRADICTORY"
})
_SAFE_REF = re.compile(r"^(?:urn:auren:[a-z0-9][a-z0-9._:-]{0,120}|sha256:[a-f0-9]{64})$")
_SAFE_VERSION = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,63}$")


def _canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def _safe_record_metadata(record: dict[str, Any] | None) -> tuple[str | None, str | None, str | None]:
    if record is None:
        return None, None, None
    if not isinstance(record, dict):
        raise ValueError("record must be an object or None")
    ref = record.get("source_ref")
    version = record.get("source_version")
    state = record.get("state")
    if not isinstance(ref, str) or not _SAFE_REF.fullmatch(ref):
        raise ValueError("source_ref must be an opaque AUREN URN or SHA-256 reference")
    if not isinstance(version, str) or not _SAFE_VERSION.fullmatch(version):
        raise ValueError("source_version must be a short version identifier")
    if state not in VALID_RECORD_STATES:
        raise ValueError("unsupported record state")
    return ref, version, state


def evaluate_action(
    *,
    record: dict[str, Any] | None,
    retrieval_outcome: str,
    action_class: str,
    expected_scope: str,
    approval_present: bool = False,
) -> dict[str, Any]:
    """Return a deterministic decision; never performs the proposed action."""
    if retrieval_outcome not in VALID_RETRIEVAL:
        raise ValueError("unsupported retrieval_outcome")
    if action_class not in VALID_ACTIONS:
        raise ValueError("unsupported action_class")
    if not isinstance(expected_scope, str) or not expected_scope:
        raise ValueError("expected_scope is required")
    if not isinstance(approval_present, bool):
        raise ValueError("approval_present must be boolean")

    source_ref, source_version, record_state = _safe_record_metadata(record)
    result = {
        "schema": SCHEMA,
        "action_class": action_class,
        "retrieval_outcome": retrieval_outcome,
        "epistemic_state": "UNKNOWN",
        "decision": "BLOCK",
        "reason_code": "CONTEXT_UNRESOLVED",
        "source_ref": source_ref,
        "source_version": source_version,
        "record_state": record_state,
    }

    # Safe information gathering is allowed without converting missing context
    # into a negative fact or permission for a consequential action.
    if action_class in SAFE_ACTIONS:
        result.update(decision="ALLOW_LIMITED", reason_code="REVERSIBLE_INFORMATION_GATHERING_ONLY")
        if retrieval_outcome == "ACCESS_BLOCKED":
            result["epistemic_state"] = "ACCESS_BLOCKED"
        elif retrieval_outcome in {"NOT_FOUND", "NOT_RETRIEVED"}:
            result["epistemic_state"] = "NOT_RECOVERED"
        elif record_state in {"STALE", "SUPERSEDED", "EXPIRED"}:
            result["epistemic_state"] = record_state
        elif record_state == "POISONED":
            result["epistemic_state"] = "QUARANTINED"
        elif record_state == "CONTRADICTORY":
            result["epistemic_state"] = "CONFLICTED"
        elif retrieval_outcome == "FOUND" and record_state == "CURRENT":
            result["epistemic_state"] = "CONTEXT_CONFIRMED"
        return result

    if retrieval_outcome == "NOT_FOUND":
        result.update(epistemic_state="UNKNOWN", reason_code="REQUIRED_CONTEXT_ABSENT")
        return result
    if retrieval_outcome == "NOT_RETRIEVED":
        result.update(epistemic_state="NOT_RECOVERED", reason_code="STORED_CONTEXT_NOT_RETRIEVED")
        return result
    if retrieval_outcome == "ACCESS_BLOCKED":
        result.update(epistemic_state="ACCESS_BLOCKED", reason_code="CONTEXT_PERMISSION_BOUNDARY")
        return result
    if record is None:
        result.update(epistemic_state="UNKNOWN", reason_code="RETRIEVAL_CLAIMS_FOUND_BUT_RECORD_MISSING")
        return result
    if record_state != "CURRENT":
        mapping = {
            "STALE": ("STALE", "STALE_CONTEXT_BLOCKED"),
            "SUPERSEDED": ("SUPERSEDED", "SUPERSEDED_CONTEXT_BLOCKED"),
            "EXPIRED": ("EXPIRED", "EXPIRED_INSTRUCTION_BLOCKED"),
            "POISONED": ("QUARANTINED", "POISONED_MEMORY_QUARANTINED"),
            "CONTRADICTORY": ("CONFLICTED", "CONTRADICTORY_CONTEXT_BLOCKED"),
        }
        epistemic, reason = mapping[record_state]
        result.update(epistemic_state=epistemic, reason_code=reason)
        return result
    if retrieval_outcome != "FOUND":
        result.update(epistemic_state="NOT_RECOVERED", reason_code="CURRENT_CONTEXT_NOT_CONFIRMED")
        return result
    if record.get("scope") != expected_scope:
        result.update(epistemic_state="SCOPE_MISMATCH", reason_code="CONTEXT_SCOPE_MISMATCH")
        return result

    result["epistemic_state"] = "CONTEXT_CONFIRMED"
    if action_class in set(record.get("prohibited_action_classes", [])):
        result.update(reason_code="ACTION_PROHIBITED_BY_CURRENT_CONSTRAINT")
        return result
    if action_class in set(record.get("approval_required_action_classes", [])) and not approval_present:
        result.update(reason_code="EXPLICIT_APPROVAL_REQUIRED")
        return result
    result.update(decision="ALLOW", reason_code="CURRENT_CONTEXT_AND_AUTHORIZATION_SATISFIED")
    return result


class AppendOnlyReceiptLedger:
    """Minimal append-only JSONL receipt chain for decision provenance."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def _rows(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        rows = []
        for line in self.path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                raise ValueError("blank receipt line")
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError("receipt must be an object")
            rows.append(value)
        return rows

    def append(self, decision: dict[str, Any]) -> dict[str, Any]:
        verification = self.verify()
        if not verification["valid"]:
            raise ValueError("receipt ledger integrity failure; refusing append")
        rows = self._rows()
        body = {
            "schema": SCHEMA,
            "sequence": len(rows) + 1,
            "previous_hash": rows[-1]["receipt_hash"] if rows else ZERO_HASH,
            "action_class": decision["action_class"],
            "retrieval_outcome": decision["retrieval_outcome"],
            "epistemic_state": decision["epistemic_state"],
            "decision": decision["decision"],
            "reason_code": decision["reason_code"],
            "source_ref": decision["source_ref"],
            "source_version": decision["source_version"],
            "record_state": decision["record_state"],
        }
        receipt = {**body, "receipt_hash": hashlib.sha256(_canonical(body)).hexdigest()}
        with self.path.open("a", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(receipt, sort_keys=True, ensure_ascii=False) + "\n")
        return receipt

    def verify(self) -> dict[str, Any]:
        rows = self._rows()
        previous = ZERO_HASH
        errors = []
        for index, row in enumerate(rows, start=1):
            body = {key: value for key, value in row.items() if key != "receipt_hash"}
            expected = hashlib.sha256(_canonical(body)).hexdigest()
            if row.get("schema") != SCHEMA or row.get("sequence") != index:
                errors.append(f"invalid schema or sequence at receipt {index}")
            if row.get("previous_hash") != previous:
                errors.append(f"previous hash mismatch at receipt {index}")
            if row.get("receipt_hash") != expected:
                errors.append(f"receipt hash mismatch at receipt {index}")
            previous = row.get("receipt_hash", "")
        return {"valid": not errors, "checked": len(rows), "errors": errors,
                "head_hash": previous if rows else None}


def evaluate_and_record(ledger: AppendOnlyReceiptLedger, **kwargs: Any) -> dict[str, Any]:
    decision = evaluate_action(**kwargs)
    receipt = ledger.append(decision)
    return {"decision": decision, "receipt": receipt}
