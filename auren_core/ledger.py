"""Append-only, privacy-minimizing event ledger for AUREN.

The ledger intentionally stores structured operational metadata only. It does not
accept conversation text, names, contact details, health/financial records, or
arbitrary free-form payloads.
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

EVENT_TYPES = frozenset({
    "research.started", "research.evidence_added", "research.reviewed",
    "task.created", "task.blocked", "task.completed", "task.failed",
    "verification.passed", "verification.failed", "backup.verified",
})
STATUSES = frozenset({"observed", "confirmed", "inferred", "hypothesis",
                      "unverified", "refuted", "indeterminate", "blocked",
                      "passed", "failed", "completed"})
_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,95}$")
_SHA_RE = re.compile(r"^sha256:[a-f0-9]{64}$")
_URN_RE = re.compile(r"^urn:auren:[a-z0-9][a-z0-9._:-]{0,120}$")
_EMAIL_RE = re.compile(r"[^\s@]+@[^\s@]+\.[^\s@]+")
_PHONE_RE = re.compile(r"(?<!\d)(?:\+?\d[ .()-]?){8,15}(?!\d)")
_SECRET_RE = re.compile(r"(?i)(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,})")
_ALLOWED_KEYS = frozenset({"event_type", "entity_ref", "status", "evidence_refs"})


class ValidationError(ValueError):
    """Raised when an event violates the minimal, non-personal schema."""


@dataclass(frozen=True)
class LedgerVerification:
    valid: bool
    checked: int
    errors: tuple[str, ...]
    head_hash: str | None


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _safe_identifier(value: str, field: str) -> str:
    if not isinstance(value, str) or not _ID_RE.fullmatch(value):
        raise ValidationError(f"{field} must be a short opaque identifier")
    if _EMAIL_RE.search(value) or _PHONE_RE.search(value) or _SECRET_RE.search(value):
        raise ValidationError(f"{field} resembles personal or secret data")
    return value


def validate_event(event: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(event, dict):
        raise ValidationError("event must be an object")
    unknown = set(event) - _ALLOWED_KEYS
    missing = _ALLOWED_KEYS - set(event)
    if unknown:
        raise ValidationError("unsupported fields: " + ", ".join(sorted(unknown)))
    if missing:
        raise ValidationError("missing fields: " + ", ".join(sorted(missing)))
    event_type = event["event_type"]
    status = event["status"]
    if event_type not in EVENT_TYPES:
        raise ValidationError("unsupported event_type")
    if status not in STATUSES:
        raise ValidationError("unsupported status")
    entity_ref = _safe_identifier(event["entity_ref"], "entity_ref")
    refs = event["evidence_refs"]
    if not isinstance(refs, list) or len(refs) > 20:
        raise ValidationError("evidence_refs must be a list of at most 20 references")
    safe_refs = []
    for ref in refs:
        if not isinstance(ref, str) or not (_SHA_RE.fullmatch(ref) or _URN_RE.fullmatch(ref)):
            raise ValidationError("evidence references must be sha256 digests or AUREN URNs")
        safe_refs.append(ref)
    return {"event_type": event_type, "entity_ref": entity_ref,
            "status": status, "evidence_refs": sorted(set(safe_refs))}


class EventLedger:
    """SQLite event ledger with append-only rows and a verifiable SHA-256 chain."""

    def __init__(self, database: str | Path):
        self.database = str(database)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.database, timeout=10, isolation_level=None)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys=ON")
        conn.execute("PRAGMA busy_timeout=10000")
        return conn

    def _initialize(self) -> None:
        with self._connect() as conn:
            conn.execute("PRAGMA journal_mode=WAL")
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS auren_events (
                    seq INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_id TEXT NOT NULL UNIQUE,
                    created_at TEXT NOT NULL,
                    event_json TEXT NOT NULL,
                    previous_hash TEXT NOT NULL,
                    event_hash TEXT NOT NULL UNIQUE
                );
                CREATE TRIGGER IF NOT EXISTS auren_events_no_update
                BEFORE UPDATE ON auren_events BEGIN
                    SELECT RAISE(ABORT, 'append-only ledger');
                END;
                CREATE TRIGGER IF NOT EXISTS auren_events_no_delete
                BEFORE DELETE ON auren_events BEGIN
                    SELECT RAISE(ABORT, 'append-only ledger');
                END;
            """)

    def append(self, event: dict[str, Any]) -> str:
        clean = validate_event(event)
        event_id = str(uuid.uuid4())
        created_at = datetime.now(timezone.utc).isoformat(timespec="microseconds")
        event_json = _canonical(clean)
        with self._connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            row = conn.execute(
                "SELECT event_hash FROM auren_events ORDER BY seq DESC LIMIT 1"
            ).fetchone()
            previous_hash = row["event_hash"] if row else "0" * 64
            material = _canonical({
                "event_id": event_id, "created_at": created_at,
                "event": clean, "previous_hash": previous_hash,
            })
            event_hash = hashlib.sha256(material.encode("utf-8")).hexdigest()
            conn.execute(
                """INSERT INTO auren_events
                   (event_id, created_at, event_json, previous_hash, event_hash)
                   VALUES (?, ?, ?, ?, ?)""",
                (event_id, created_at, event_json, previous_hash, event_hash),
            )
        return event_id

    def verify(self) -> LedgerVerification:
        errors: list[str] = []
        checked = 0
        expected_previous = "0" * 64
        head_hash = None
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT seq, event_id, created_at, event_json, previous_hash, event_hash "
                "FROM auren_events ORDER BY seq"
            ).fetchall()
        for expected_seq, row in enumerate(rows, start=1):
            checked += 1
            if row["seq"] != expected_seq:
                errors.append(f"sequence gap at row {expected_seq}")
            if row["previous_hash"] != expected_previous:
                errors.append(f"previous hash mismatch at row {expected_seq}")
            try:
                event = json.loads(row["event_json"])
                clean = validate_event(event)
                if clean != event:
                    errors.append(f"non-canonical event at row {expected_seq}")
                material = _canonical({
                    "event_id": row["event_id"], "created_at": row["created_at"],
                    "event": clean, "previous_hash": row["previous_hash"],
                })
                calculated = hashlib.sha256(material.encode("utf-8")).hexdigest()
                if calculated != row["event_hash"]:
                    errors.append(f"event hash mismatch at row {expected_seq}")
            except (ValueError, TypeError, KeyError) as exc:
                errors.append(f"invalid event at row {expected_seq}: {type(exc).__name__}")
                calculated = row["event_hash"]
            expected_previous = row["event_hash"]
            head_hash = row["event_hash"]
        return LedgerVerification(not errors, checked, tuple(errors), head_hash)

    def count(self) -> int:
        with self._connect() as conn:
            return int(conn.execute("SELECT COUNT(*) FROM auren_events").fetchone()[0])
