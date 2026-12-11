import tempfile
import unittest
from pathlib import Path

from auren_core import EventLedger, ValidationError


class EventLedgerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = Path(self.temp.name) / "events.sqlite"
        self.ledger = EventLedger(self.db)

    def tearDown(self):
        self.temp.cleanup()

    def event(self):
        return {
            "event_type": "research.evidence_added",
            "entity_ref": "study-001",
            "status": "observed",
            "evidence_refs": ["sha256:" + "a" * 64],
        }

    def test_append_and_verify(self):
        self.ledger.append(self.event())
        self.ledger.append({**self.event(), "entity_ref": "study-002"})
        result = self.ledger.verify()
        self.assertTrue(result.valid, result.errors)
        self.assertEqual(result.checked, 2)
        self.assertEqual(self.ledger.count(), 2)

    def test_rejects_free_text_and_unknown_fields(self):
        bad = {**self.event(), "notes": "private note"}
        with self.assertRaises(ValidationError):
            self.ledger.append(bad)

    def test_rejects_contact_data_in_identifier(self):
        bad = {**self.event(), "entity_ref": "person@example.com"}
        with self.assertRaises(ValidationError):
            self.ledger.append(bad)

    def test_rejects_untrusted_evidence_urls(self):
        bad = {**self.event(), "evidence_refs": ["https://example.com/?token=secret"]}
        with self.assertRaises(ValidationError):
            self.ledger.append(bad)

    def test_append_only_database_triggers(self):
        self.ledger.append(self.event())
        import sqlite3
        with sqlite3.connect(self.db) as conn:
            with self.assertRaises(sqlite3.IntegrityError):
                conn.execute("DELETE FROM auren_events")
            with self.assertRaises(sqlite3.IntegrityError):
                conn.execute("UPDATE auren_events SET status='failed'")

    def test_hash_chain_detects_tampering(self):
        self.ledger.append(self.event())
        import sqlite3
        with sqlite3.connect(self.db) as conn:
            conn.execute("DROP TRIGGER auren_events_no_update")
            conn.execute("UPDATE auren_events SET event_json='{}'")
        result = self.ledger.verify()
        self.assertFalse(result.valid)
        self.assertTrue(any("hash mismatch" in e or "invalid event" in e for e in result.errors))


if __name__ == "__main__":
    unittest.main()
