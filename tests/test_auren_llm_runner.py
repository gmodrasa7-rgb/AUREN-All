import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from benchmarks.auren_llm_runner import (
    BenchmarkError,
    grade_exact_match,
    load_tasks,
    run_pilot,
    validate_local_endpoint,
    verify_ledger,
)


class LLMRunnerTests(unittest.TestCase):
    def test_only_loopback_http_endpoints_are_allowed(self):
        self.assertEqual(validate_local_endpoint("http://127.0.0.1:11434/"), "http://127.0.0.1:11434")
        self.assertEqual(validate_local_endpoint("http://localhost:8080"), "http://localhost:8080")
        for url in (
            "https://127.0.0.1:11434",
            "http://example.com",
            "http://localhost.evil.test",
            "http://user:pass@localhost:11434",
        ):
            with self.subTest(url=url), self.assertRaises(BenchmarkError):
                validate_local_endpoint(url)

    def test_exact_match_is_deterministic(self):
        self.assertEqual(grade_exact_match("42\n", "42")["status"], "PASS")
        self.assertEqual(grade_exact_match("forty two", "42")["status"], "FAIL")
        with self.assertRaises(BenchmarkError):
            grade_exact_match("42", 42)

    def test_dataset_rejects_duplicate_ids_and_bad_grader(self):
        task = {
            "task_id": "k1", "track": "korean", "split": "development",
            "dataset_version": "test-v1", "license": "CC0-1.0",
            "source_url": "https://example.org/dataset",
            "source_revision": "0123456789abcdef0123456789abcdef01234567",
            "source_file_sha256": "a".repeat(64),
            "license_url": "https://example.org/license",
            "provenance_status": "APPROVED",
            "prompt": "질문", "expected": "답", "grader": "exact_match",
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.jsonl"
            path.write_text(json.dumps(task, ensure_ascii=False) + "\n" +
                            json.dumps(task, ensure_ascii=False) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "duplicate task_id"):
                load_tasks(path)
            task["grader"] = "llm_judge"
            path.write_text(json.dumps(task, ensure_ascii=False) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "unsupported deterministic grader"):
                load_tasks(path)


    def test_dataset_requires_approved_immutable_provenance(self):
        task = {
            "task_id": "p1", "track": "korean", "split": "development",
            "dataset_version": "fixture-v1", "license": "CC0-1.0",
            "source_url": "https://example.org/dataset",
            "source_revision": "0123456789abcdef0123456789abcdef01234567",
            "source_file_sha256": "a".repeat(64),
            "license_url": "https://example.org/license",
            "provenance_status": "APPROVED",
            "prompt": "질문", "expected": "답", "grader": "exact_match",
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.jsonl"
            task["provenance_status"] = "UNVERIFIED"
            path.write_text(json.dumps(task, ensure_ascii=False) + "\\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "provenance/license"):
                load_tasks(path)
            task["provenance_status"] = "APPROVED"
            task["source_revision"] = "main"
            path.write_text(json.dumps(task, ensure_ascii=False) + "\\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "immutable"):
                load_tasks(path)

    def test_local_pilot_records_each_attempt_and_artifact(self):
        task = {
            "task_id": "math-1", "track": "reasoning_science",
            "split": "development", "dataset_version": "fixture-v1",
            "license": "CC0-1.0",
            "source_url": "https://example.org/dataset",
            "source_revision": "0123456789abcdef0123456789abcdef01234567",
            "source_file_sha256": "a".repeat(64),
            "license_url": "https://example.org/license",
            "provenance_status": "APPROVED",
            "prompt": "What is 6 times 7?",
            "expected": "42", "grader": "exact_match",
        }
        fake = {
            "body": {
                "model": "fixture-model",
                "choices": [{"message": {"content": "42"}}],
                "usage": {"prompt_tokens": 8, "completion_tokens": 1},
            },
            "text": "42", "latency_ms": 25.0, "raw_sha256": "a" * 64,
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dataset = root / "tasks.jsonl"
            dataset.write_text(json.dumps(task) + "\n", encoding="utf-8")
            ledger = root / "evidence.jsonl"
            with patch("benchmarks.auren_llm_runner.LocalOpenAICompatible.generate",
                       return_value=fake) as generate:
                rows = run_pilot(
                    dataset, ledger, root / "artifacts", "fixture-model",
                    repeats=2,
                )
            self.assertEqual(generate.call_count, 2)
            self.assertEqual(len(rows), 2)
            self.assertTrue(all(row["result"] == "PASS" for row in rows))
            self.assertTrue(all(row["cost_usd"] == 0.0 for row in rows))
            self.assertTrue(all(row["prompt_sha256"] for row in rows))
            self.assertTrue(all(Path(row["raw_output_ref"]).is_file() for row in rows))
            saved = [json.loads(line) for line in ledger.read_text().splitlines()]
            self.assertEqual(len(saved), 2)
            self.assertEqual(len({row["run_id"] for row in saved}), 2)
            self.assertEqual(verify_ledger(ledger), saved[-1]["ledger_record_sha256"])
            self.assertTrue(all(row["ledger_prev_sha256"] for row in saved))
            self.assertTrue(all(row["artifact_sha256"] for row in saved))
            # Altering any committed field must be detected before more writes.
            original = ledger.read_bytes()
            self.assertIn(b'"result":"PASS"', original)
            ledger.write_bytes(original.replace(b'"result":"PASS"', b'"result":"FAIL"', 1))
            with self.assertRaisesRegex(BenchmarkError, "ledger record hash mismatch"):
                verify_ledger(ledger)

    def test_holdout_and_paid_cost_guards(self):
        task = {
            "task_id": "hold-1", "track": "korean", "split": "holdout",
            "dataset_version": "test-v1", "license": "CC0-1.0",
            "source_url": "https://example.org/dataset",
            "source_revision": "0123456789abcdef0123456789abcdef01234567",
            "source_file_sha256": "a".repeat(64),
            "license_url": "https://example.org/license",
            "provenance_status": "APPROVED",
            "prompt": "질문", "expected": "답", "grader": "exact_match",
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dataset = root / "tasks.jsonl"
            dataset.write_text(json.dumps(task, ensure_ascii=False) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "holdout execution"):
                run_pilot(dataset, root / "ledger.jsonl", root / "artifacts", "model", split="holdout")
            with self.assertRaisesRegex(BenchmarkError, "paid inference is disabled"):
                run_pilot(dataset, root / "ledger.jsonl", root / "artifacts", "model", max_cost_usd=0.01)


if __name__ == "__main__":
    unittest.main()
