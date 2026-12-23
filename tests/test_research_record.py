import unittest
from auren_core.research_record import validate_record

class ResearchRecordTests(unittest.TestCase):
    def base(self):
        return {
            "record_id": "claim-001", "claim": "A scoped testable claim.", "claim_kind": "hypothesis", "status": "hypothesis",
            "author_role": "synthesis", "created_at": "2026-12-23T21:00:00+09:00",
            "scope": {"conditions": ["fixture-v1"], "limitations": ["synthetic test only"]},
            "evidence": [{"source_id": "src-001", "source_type": "paper", "locator": "https://example.org/paper", "supports": True}],
            "alternatives": [{"alternative_id": "alt-001", "explanation": "A competing explanation.", "discriminating_test": "Run the counter-test."}],
            "tests": [{"test_id": "test-001", "status": "not_run", "failure_condition": "Counterexample exists.", "result_ref": None}],
            "independent_review": {"state": "pending", "reviewer_id": None, "independent_of_author": False, "evidence_ref": None},
            "dependencies": []
        }
    def test_hypothesis_record_valid(self): self.assertEqual(validate_record(self.base()), [])
    def test_confirmed_without_independent_review_rejected(self):
        r = self.base(); r["status"] = "confirmed"
        self.assertTrue(any("independent review" in e for e in validate_record(r)))
    def test_confirmed_requires_two_sources_and_test(self):
        r = self.base(); r["status"] = "confirmed"
        r["evidence"].append({"source_id":"src-002","source_type":"official_document","locator":"https://example.org/official","supports":True})
        r["independent_review"] = {"state":"passed","reviewer_id":"reviewer-2","independent_of_author":True,"evidence_ref":"review-001"}
        r["tests"] = [{"test_id":"test-001","status":"passed","failure_condition":"Counterexample exists.","result_ref":"result-001"}]
        self.assertEqual(validate_record(r), [])
    def test_not_run_cannot_claim_result(self):
        r = self.base(); r["tests"][0]["result_ref"] = "pretend-result"
        self.assertTrue(any("not_run" in e for e in validate_record(r)))
    def test_missing_competing_hypothesis_rejected(self):
        r = self.base(); r["alternatives"] = []
        self.assertTrue(any("alternatives" in e for e in validate_record(r)))

    def test_malformed_unhashable_fields_return_errors_not_exceptions(self):
        r = self.base()
        r["status"] = []
        r["claim_kind"] = {}
        r["evidence"][0]["source_id"] = []
        self.assertTrue(validate_record(r))

if __name__ == "__main__": unittest.main()
