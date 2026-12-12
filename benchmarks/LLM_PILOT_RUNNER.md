# AUREN LLM Pilot Runner v0.1

## Safety model

- Offline-first: only plain-HTTP loopback endpoints (localhost, 127.0.0.1, ::1) are accepted.
- No hosted API adapter, external network endpoint, API key, paid inference, or cost estimation is implemented.
- The HTTP client bypasses configured proxies so loopback requests do not transit a proxy.
- Holdout data is excluded unless the operator explicitly supplies `--split holdout --allow-holdout`.
- Every attempt, including failures, is appended to a JSONL evidence ledger. Each record is chained to the previous SHA-256 record hash; the runner verifies the existing chain before appending. Provider response artifacts are stored separately and referenced by path and SHA-256.
- Use one writer per ledger file. Concurrent multi-process append coordination is not implemented.
- Prompts are hashed, not copied into the evidence ledger. The dataset remains local.
- Memory/VRAM and TTFT are null because this generic HTTP adapter does not measure them. Do not interpret null as zero.
- The initial grader is strict string exact-match only. Other graders require separately reviewed adapters and tests.
- The companion analyzer reports descriptive metrics and exploratory paired comparisons; its statistical limitations are explicit.

## Task JSONL format

One JSON object per line:

```json
{
  "task_id": "example-001",
  "track": "reasoning_science",
  "split": "development",
  "dataset_version": "auren-private-v1",
  "license": "CC0-1.0",
  "source_url": "https://example.org/immutable-source",
  "source_revision": "0123456789abcdef0123456789abcdef01234567",
  "source_file_path": "source-files/original-dataset.csv",
  "source_file_sha256": "<64-character SHA-256 of exact source file>",
  "license_url": "https://example.org/license-terms",
  "provenance_status": "APPROVED",
  "provenance_review": {
    "schema_version": "1.0.0",
    "review_id": "review-001",
    "reviewer_id": "reviewer-account",
    "reviewed_at": "2026-12-12T00:00:00Z",
    "decision": "APPROVED",
    "scope": ["rights", "source-integrity", "split-integrity", "answer-key"],
    "evidence_url": "https://example.org/review-evidence",
    "evidence_path": "review-evidence/review-001.md",
    "evidence_sha256": "<64-character SHA-256 of local evidence file>",
    "source_file_sha256": "<same as source_file_sha256 above>"
  },
  "prompt": "What is 6 times 7? Return only the integer.",
  "expected": "42",
  "grader": "exact_match"
}
```

Use unique task IDs. Record the dataset's actual license and version; do not label a dataset CC0 unless that is true. The source revision must be an immutable commit hash; `source_file_path` must identify the exact local source bytes beneath the task JSONL directory, and the runner recomputes the digest before any model call. APPROVED requires documented human review of dataset rights and split integrity; the runner validates the evidence fields but cannot perform legal review. See [the IVS-0R dataset provenance gate](../docs/IVS0R_LLM_DATASET_PROVENANCE_GATE_v1.md). Keep the sealed holdout file separate from development data and do not expose expected answers in prompts.

## Run with a local Ollama OpenAI-compatible endpoint

1. Start Ollama and make a model available locally.
2. Create a JSONL task file on the same computer.
3. Run:

```bash
python benchmarks/auren_llm_runner.py \
  --dataset benchmarks/my_tasks.jsonl \
  --model YOUR_LOCAL_MODEL_ID \
  --base-url http://127.0.0.1:11434 \
  --repeats 3 \
  --ledger runs/llm-evidence.jsonl \
  --artifacts runs/llm-artifacts
```

For an OpenAI-compatible local server on another local port, change only the loopback port. Remote IPs and hosted API URLs are rejected.

## Analyze a verified ledger\n\nRun the descriptive report (the analyzer verifies the hash chain before reading):\n\n```bash\npython benchmarks/auren_llm_analyze.py --ledger runs/llm-evidence.jsonl --output runs/summary.json\n```\n\nThe report groups results by model and track, reports attempt counts, pass/fail/error rates, Wilson intervals, p50/p95 latency, token throughput and cost fields. If multiple models used the same task IDs, it also reports exploratory task-level majority-vote exact McNemar comparisons. It does not rank models with a single composite score.\n\n## Evidence interpretation

- `PASS` / `FAIL`: exact-match result for the returned text.
- `ERROR`: execution or response failure; the failure class is retained.
- `cost_usd=0`: no hosted API was called; this is not a measured electricity or hardware cost.
- Missing usage, VRAM, RAM and TTFT values remain null.
- The ledger is append-only by this tool; its hash chain detects modification, deletion, insertion or reordering. Back it up independently before analysis. The chain is tamper-evident, not a signature or external timestamp attestation.
- A successful answer is not proof of a reusable reasoning process. Promotion to Answer Atlas/CGISA still requires independent oracle checks, unseen holdouts, counterexamples, and rollback evidence.

## Not yet implemented

- Provider adapters beyond local OpenAI-compatible HTTP.
- Streaming TTFT, GPU/CPU memory telemetry, power/thermal measurement.
- Multi-choice, numeric-tolerance, code sandbox, tool-agent and multimodal graders.
- Dataset download/registration and the full 200-item pilot corpus.
- Cross-model paired scheduling and statistical analysis report.

These are explicit gaps, not completed capabilities.
