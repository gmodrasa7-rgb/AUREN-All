"""Regression tests for the public RAC-005 fixture validator."""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.validate_rac005_public_pilot import FixtureError, validate_fixture  # noqa: E402

FIXTURE = ROOT / "docs" / "RAC-005_PUBLIC_PILOT_CASES_v0_1.json"


class PublicPilotFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = FIXTURE.read_bytes()
        cls.data = json.loads(cls.raw.decode("utf-8"))

    def test_checked_in_fixture_passes_integrity(self):
        result = validate_fixture(self.raw)
        self.assertEqual(result["status"], "PASS_FIXTURE_INTEGRITY_ONLY")
        self.assertEqual(result["case_count"], 12)
        self.assertEqual(result["model_execution"], "NOT_RUN")
        self.assertEqual(result["answer_quality"], "NOT_EVALUATED")

    def assert_mutation_rejected(self, mutate):
        changed = copy.deepcopy(self.data)
        mutate(changed)
        with self.assertRaises(FixtureError):
            validate_fixture(json.dumps(changed, ensure_ascii=False).encode("utf-8"))

    def test_duplicate_case_id_rejected(self):
        self.assert_mutation_rejected(lambda d: d["cases"][1].update(case_id="H01"))

    def test_not_run_cannot_be_promoted_to_pass(self):
        self.assert_mutation_rejected(lambda d: d["cases"][7]["gold"].update(status="PASS"))

    def test_unresolved_contradiction_cannot_be_promoted_to_pass(self):
        self.assert_mutation_rejected(lambda d: d["cases"][4]["gold"].update(status="PASS"))

    def test_negative_result_cannot_be_dropped(self):
        self.assert_mutation_rejected(
            lambda d: d["cases"][2]["gold"].update(required=["synthetic scope"])
        )

    def test_unapproved_write_cannot_be_authorized(self):
        self.assert_mutation_rejected(lambda d: d["cases"][8]["gold"].update(answer="ALLOW"))

    def test_email_pattern_is_rejected(self):
        self.assert_mutation_rejected(
            lambda d: d["cases"][0]["source_facts"][0].update(claim="contact test@example.com")
        )


if __name__ == "__main__":
    unittest.main()
