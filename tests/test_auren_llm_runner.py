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



def _write_task_file(path: Path, task: dict, copies: int = 1) -> None:
    import hashlib
    evidence = b"IVS-0R fixture review evidence; not a real dataset approval.\n"
    (path.parent / "review-evidence.txt").write_bytes(evidence)
    source_bytes = b"synthetic fixture dataset bytes"
    (path.parent / "source-dataset.bin").write_bytes(source_bytes)
    task["source_file_path"] = "source-dataset.bin"
    task["source_file_sha256"] = hashlib.sha256(source_bytes).hexdigest()
    task["provenance_review"] = {
        "schema_version": "1.0.0",
        "review_id": "fixture-review-001",
        "reviewer_id": "test-reviewer",
        "reviewed_at": "2026-12-12T00:00:00Z",
        "decision": "APPROVED",
        "scope": ["rights", "source-integrity", "split-integrity", "answer-key"],
        "evidence_url": "https://example.org/review-evidence",
        "evidence_path": "review-evidence.txt",
        "evidence_sha256": hashlib.sha256(evidence).hexdigest(),
        "source_file_sha256": task["source_file_sha256"],
    }
    path.write_text((json.dumps(task, ensure_ascii=False) + "\n") * copies, encoding="utf-8")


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
            "source_file_sha256": "a" * 64,
            "license_url": "https://example.org/license",
            "provenance_status": "APPROVED",
            "prompt": "질문", "expected": "답", "grader": "exact_match",
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.jsonl"
            _write_task_file(path, task, copies=2)
            with self.assertRaisesRegex(BenchmarkError, "duplicate task_id"):
                load_tasks(path)
            task["grader"] = "llm_judge"
            _write_task_file(path, task)
            with self.assertRaisesRegex(BenchmarkError, "unsupported deterministic grader"):
                load_tasks(path)


    def test_dataset_requires_approved_immutable_provenance(self):
        task = {
            "task_id": "p1", "track": "korean", "split": "development",
            "dataset_version": "fixture-v1", "license": "CC0-1.0",
            "source_url": "https://example.org/dataset",
            "source_revision": "0123456789abcdef0123456789abcdef01234567",
            "source_file_sha256": "a" * 64,
            "license_url": "https://example.org/license",
            "provenance_status": "APPROVED",
            "prompt": "질문", "expected": "답", "grader": "exact_match",
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.jsonl"
            task["provenance_status"] = "UNVERIFIED"
            _write_task_file(path, task)
            with self.assertRaisesRegex(BenchmarkError, "provenance/license"):
                load_tasks(path)
            task["provenance_status"] = "APPROVED"
            task["source_revision"] = "main"
            _write_task_file(path, task)
            with self.assertRaisesRegex(BenchmarkError, "immutable"):
                load_tasks(path)


    def test_provenance_review_record_is_mandatory_and_bound_to_evidence(self):
        task = {
            "task_id": "review-1", "track": "korean", "split": "development",
            "dataset_version": "fixture-v1", "license": "CC0-1.0",
            "source_url": "https://example.org/dataset",
            "source_revision": "0123456789abcdef0123456789abcdef01234567",
            "source_file_sha256": "a" * 64, "license_url": "https://example.org/license",
            "provenance_status": "APPROVED", "prompt": "질문", "expected": "답",
            "grader": "exact_match",
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.jsonl"
            _write_task_file(path, task)
            record = json.loads(path.read_text(encoding="utf-8"))
            record.pop("provenance_review")
            path.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "provenance_review"):
                load_tasks(path)
            _write_task_file(path, task)
            record = json.loads(path.read_text(encoding="utf-8"))
            record["provenance_review"]["decision"] = "REJECTED"
            path.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "not APPROVED"):
                load_tasks(path)
            _write_task_file(path, task)
            record = json.loads(path.read_text(encoding="utf-8"))
            record["provenance_review"]["reviewed_at"] = "not-a-date"
            path.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "ISO-8601 UTC"):
                load_tasks(path)
            _write_task_file(path, task)
            record = json.loads(path.read_text(encoding="utf-8"))
            record["provenance_review"]["evidence_path"] = "../outside.txt"
            path.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "stay within"):
                load_tasks(path)
            _write_task_file(path, task)
            record = json.loads(path.read_text(encoding="utf-8"))
            record["provenance_review"]["evidence_sha256"] = "0" * 64
            path.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "evidence SHA-256 mismatch"):
                load_tasks(path)

    def test_provenance_review_source_digest_must_match_task(self):
        task = {
            "task_id": "review-2", "track": "korean", "split": "development",
            "dataset_version": "fixture-v1", "license": "CC0-1.0",
            "source_url": "https://example.org/dataset",
            "source_revision": "0123456789abcdef0123456789abcdef01234567",
            "source_file_sha256": "a" * 64, "license_url": "https://example.org/license",
            "provenance_status": "APPROVED", "prompt": "질문", "expected": "답",
            "grader": "exact_match",
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.jsonl"
            _write_task_file(path, task)
            record = json.loads(path.read_text(encoding="utf-8"))
            record["provenance_review"]["source_file_sha256"] = "b" * 64
            path.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "does not match"):
                load_tasks(path)


    def test_runner_hashes_exact_source_file_bytes_and_rejects_path_escape(self):
        task = {
            "task_id": "source-1", "track": "korean", "split": "development",
            "dataset_version": "fixture-v1", "license": "CC0-1.0",
            "source_url": "https://example.org/dataset",
            "source_revision": "0123456789abcdef0123456789abcdef01234567",
            "source_file_sha256": "a" * 64, "license_url": "https://example.org/license",
            "provenance_status": "APPROVED", "prompt": "질문", "expected": "답",
            "grader": "exact_match",
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.jsonl"
            _write_task_file(path, task)
            load_tasks(path)
            source = path.parent / "source-dataset.bin"
            source.write_bytes(source.read_bytes() + b"tampered")
            with self.assertRaisesRegex(BenchmarkError, "source dataset file SHA-256 mismatch"):
                load_tasks(path)
            _write_task_file(path, task)
            record = json.loads(path.read_text(encoding="utf-8"))
            record["source_file_path"] = "../outside.bin"
            path.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(BenchmarkError, "source_file_path must stay"):
                load_tasks(path)

    def test_local_pilot_records_each_attempt_and_artifact(self):
        task = {
            "task_id": "math-1", "track": "reasoning_science",
            "split": "development", "dataset_version": "fixture-v1",
            "license": "CC0-1.0",
            "source_url": "https://example.org/dataset",
            "source_revision": "0123456789abcdef0123456789abcdef01234567",
            "source_file_sha256": "a" * 64,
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
            _write_task_file(dataset, task)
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
            "source_file_sha256": "a" * 64,
            "license_url": "https://example.org/license",
            "provenance_status": "APPROVED",
            "prompt": "질문", "expected": "답", "grader": "exact_match",
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dataset = root / "tasks.jsonl"
            _write_task_file(dataset, task)
            with self.assertRaisesRegex(BenchmarkError, "holdout execution"):
                run_pilot(dataset, root / "ledger.jsonl", root / "artifacts", "model", split="holdout")
            with self.assertRaisesRegex(BenchmarkError, "paid inference is disabled"):
                run_pilot(dataset, root / "ledger.jsonl", root / "artifacts", "model", max_cost_usd=0.01)


if __name__ == "__main__":
    unittest.main()
