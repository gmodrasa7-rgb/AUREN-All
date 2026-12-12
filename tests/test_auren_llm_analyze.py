import json
import tempfile
import unittest
from pathlib import Path

from benchmarks.auren_llm_runner import append_jsonl, BenchmarkError
from benchmarks.auren_llm_analyze import (
    exact_mcnemar_p,
    load_verified_records,
    percentile,
    summarize,
    wilson_interval,
)


class LLMAnalyzerTests(unittest.TestCase):
    def test_wilson_and_percentile_boundaries(self):
        interval = wilson_interval(8, 10)
        self.assertLess(interval[0], 0.8)
        self.assertGreater(interval[1], 0.8)
        self.assertIsNone(wilson_interval(0, 0))
        self.assertEqual(percentile([1.0, 3.0, 2.0], 0.50), 2.0)
        self.assertEqual(percentile([1.0, 3.0, 2.0], 0.95), 3.0)
        self.assertIsNone(percentile([], 0.95))
        self.assertEqual(exact_mcnemar_p(0, 0), None)
        self.assertEqual(exact_mcnemar_p(1, 1), 1.0)

    def test_summarize_uses_task_level_pairs_not_attempt_count(self):
        rows = [
            ("A", "t1", "PASS", 1.0), ("A", "t1", "PASS", 1.2),
            ("A", "t2", "PASS", 2.0), ("A", "t3", "FAIL", 3.0),
            ("B", "t1", "FAIL", 1.1), ("B", "t2", "PASS", 2.1),
            ("B", "t3", "PASS", 3.1),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "ledger.jsonl"
            for model, task, result, latency in rows:
                append_jsonl(ledger, {
                    "model_id": model, "track": "reasoning_science",
                    "task_id": task, "result": result, "latency_ms": latency,
                    "tokens_per_second": 10.0, "input_tokens": 4,
                    "output_tokens": 2, "cost_usd": 0.0,
                })
            records = load_verified_records(ledger)
            report = summarize(records)
            self.assertEqual(len(report["groups"]), 2)
            a = next(row for row in report["groups"] if row["model_id"] == "A")
            self.assertEqual(a["attempts"], 4)
            self.assertEqual(a["distinct_tasks"], 3)
            self.assertEqual(a["pass"], 3)
            self.assertEqual(a["fail"], 1)
            self.assertIsNone(a["cost_per_correct_usd"])
            paired = report["paired_comparisons"][0]
            self.assertEqual(paired["paired_tasks"], 3)
            self.assertEqual(paired["a_wins"] + paired["b_wins"] + paired["ties"], 3)
            self.assertEqual(paired["mcnemar_exact_p_unadjusted"], 1.0)

    def test_analyzer_rejects_tampered_ledger(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "ledger.jsonl"
            append_jsonl(ledger, {
                "model_id": "A", "track": "korean", "task_id": "k1",
                "result": "PASS",
            })
            raw = ledger.read_bytes()
            ledger.write_bytes(raw.replace(b'"result":"PASS"', b'"result":"FAIL"', 1))
            with self.assertRaisesRegex(BenchmarkError, "ledger record hash mismatch"):
                load_verified_records(ledger)


if __name__ == "__main__":
    unittest.main()
