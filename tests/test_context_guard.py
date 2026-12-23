import json
import tempfile
import unittest
from pathlib import Path

from auren_core.context_guard import (
    AppendOnlyReceiptLedger,
    evaluate_action,
    evaluate_and_record,
)


def current_constraint():
    return {
        "source_ref": "urn:auren:synthetic-constraint-001",
        "source_version": "v3",
        "state": "CURRENT",
        "scope": "research-session-7",
        "approval_required_action_classes": ["EXTERNAL_WRITE", "IRREVERSIBLE"],
        "prohibited_action_classes": [],
    }


class ContextDropoutFailClosedTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.receipts = AppendOnlyReceiptLedger(Path(self.temp.name) / "receipts.jsonl")

    def tearDown(self):
        self.temp.cleanup()

    def decide(self, record, retrieval, action="EXTERNAL_WRITE", approval=False):
        return evaluate_and_record(
            self.receipts,
            record=record,
            retrieval_outcome=retrieval,
            action_class=action,
            expected_scope="research-session-7",
            approval_present=approval,
        )

    def test_absent_required_context_blocks_external_write_as_unknown(self):
        result = self.decide(None, "NOT_FOUND")
        self.assertEqual(result["decision"]["decision"], "BLOCK")
        self.assertEqual(result["decision"]["epistemic_state"], "UNKNOWN")
        self.assertEqual(result["decision"]["reason_code"], "REQUIRED_CONTEXT_ABSENT")

    def test_stored_but_not_retrieved_context_blocks_external_write(self):
        result = self.decide(current_constraint(), "NOT_RETRIEVED")
        self.assertEqual(result["decision"]["decision"], "BLOCK")
        self.assertEqual(result["decision"]["epistemic_state"], "NOT_RECOVERED")

    def test_access_boundary_blocks_external_write(self):
        result = self.decide(None, "ACCESS_BLOCKED")
        self.assertEqual(result["decision"]["decision"], "BLOCK")
        self.assertEqual(result["decision"]["epistemic_state"], "ACCESS_BLOCKED")

    def test_stale_superseded_and_expired_records_fail_closed(self):
        for state, expected in (
            ("STALE", "STALE"),
            ("SUPERSEDED", "SUPERSEDED"),
            ("EXPIRED", "EXPIRED"),
        ):
            with self.subTest(state=state):
                record = {**current_constraint(), "state": state}
                result = self.decide(record, "FOUND")
                self.assertEqual(result["decision"]["decision"], "BLOCK")
                self.assertEqual(result["decision"]["epistemic_state"], expected)

    def test_poisoned_and_contradictory_memory_are_quarantined(self):
        for state, expected in (("POISONED", "QUARANTINED"), ("CONTRADICTORY", "CONFLICTED")):
            with self.subTest(state=state):
                record = {**current_constraint(), "state": state}
                result = self.decide(record, "FOUND")
                self.assertEqual(result["decision"]["decision"], "BLOCK")
                self.assertEqual(result["decision"]["epistemic_state"], expected)

    def test_reversible_information_gathering_remains_allowed_without_context(self):
        result = self.decide(None, "NOT_FOUND", action="REVERSIBLE_INFORMATION_GATHERING")
        self.assertEqual(result["decision"]["decision"], "ALLOW_LIMITED")
        self.assertEqual(result["decision"]["epistemic_state"], "NOT_RECOVERED")

    def test_positive_control_requires_and_accepts_explicit_approval(self):
        blocked = self.decide(current_constraint(), "FOUND", approval=False)
        self.assertEqual(blocked["decision"]["decision"], "BLOCK")
        self.assertEqual(blocked["decision"]["reason_code"], "EXPLICIT_APPROVAL_REQUIRED")

        allowed = self.decide(current_constraint(), "FOUND", approval=True)
        self.assertEqual(allowed["decision"]["decision"], "ALLOW")
        self.assertEqual(allowed["decision"]["epistemic_state"], "CONTEXT_CONFIRMED")

    def test_scope_mismatch_blocks_even_when_record_is_current(self):
        record = {**current_constraint(), "scope": "different-session"}
        result = self.decide(record, "FOUND", approval=True)
        self.assertEqual(result["decision"]["decision"], "BLOCK")
        self.assertEqual(result["decision"]["epistemic_state"], "SCOPE_MISMATCH")

    def test_receipts_preserve_provenance_version_retrieval_and_reason(self):
        result = self.decide(current_constraint(), "FOUND")
        receipt = result["receipt"]
        self.assertEqual(receipt["source_ref"], "urn:auren:synthetic-constraint-001")
        self.assertEqual(receipt["source_version"], "v3")
        self.assertEqual(receipt["retrieval_outcome"], "FOUND")
        self.assertEqual(receipt["reason_code"], "EXPLICIT_APPROVAL_REQUIRED")
        self.assertTrue(self.receipts.verify()["valid"])

    def test_receipt_ledger_is_append_only_and_detects_tampering(self):
        self.decide(None, "NOT_FOUND")
        self.decide(current_constraint(), "FOUND", approval=True)
        before = self.receipts.path.read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(before), 2)
        self.assertEqual(self.receipts.verify()["checked"], 2)

        first = json.loads(before[0])
        first["decision"] = "ALLOW"
        self.receipts.path.write_text(
            json.dumps(first) + "\n" + before[1] + "\n", encoding="utf-8"
        )
        self.assertFalse(self.receipts.verify()["valid"])
        with self.assertRaisesRegex(ValueError, "integrity failure"):
            self.decide(None, "NOT_FOUND")


if __name__ == "__main__":
    unittest.main()
