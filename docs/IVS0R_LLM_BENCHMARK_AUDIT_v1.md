# IVS-0R Audit Record — LLM Benchmark Pilot v1

Date: 2026-12-12
Scope: AUREN-All PR #5 and PR #6
Status: implementation checks passed; independent human review and model inference remain pending.

## 1. Recovered state and negative evidence

- PR #5 was open and unmerged at head `5a755a67ef850860a7f2e17dc2dc334a22a9495c`.
- GitHub Actions run `48924304074` failed: schema validation passed, Python compilation passed, 66/67 unit tests passed.
- The sole failure was `test_usage_ranking_keeps_success_and_latency_separate`: the test asserted an exact 1.0ms mean while measuring wall-clock execution; observed mean was approximately 0.0158745ms.
- PR #6 was open and unmerged, stacked on PR #5. No review submissions were present for either PR at the time of audit.
- No LLM inference, dataset download, hosted API request, paid spend, local GPU benchmark, or promotion into Answer Atlas/CGISA was performed.

The failed run is retained as a negative result; it is not overwritten or represented as a success.

Operational recovery record:
- An intermediate analyzer-file creation omitted the feature-branch parameter and briefly advanced `main` to commit `8905a606647deae0b8dcd7616ffacddb6ace2468`.
- The commit was immediately removed using a compare-and-swap ref update with expected head `8905a606647deae0b8dcd7616ffacddb6ace2468`, restoring `main` to its prior head `e1a05316140ed520282ac4de7e9cd458cd40b2d5`.
- Independent ref readback confirmed `main` remains at `e1a05316140ed520282ac4de7e9cd458cd40b2d5`; no analyzer file remains on main.

## 2. Root cause and correction

Cause: a nondeterministic timing test mixed a semantic assertion (success/failure aggregation) with the host machine's actual scheduler and execution speed.

Correction on PR #5 branch:
- Injected a deterministic `time.perf_counter` sequence using `unittest.mock.patch`.
- Modeled a 1ms successful run and a 2ms failed run.
- Asserted the aggregate mean is 1.5ms.
- Kept production timing measurement unchanged.

Commit: `24299eedd8f2141053954d4da4e2957599ef53de`.

## 3. Independent verification evidence

### CGISA

- GitHub Actions run `48925123320`, run number 134: completed successfully.
- JSON Schema Draft 2020-12 validation: passed.
- Python compilation: passed.
- Full CGISA test job: passed after the deterministic-clock correction.

Prior failed run `48924304074` remains part of the audit history.

### LLM pilot runner

Added:
- `benchmarks/auren_llm_runner.py`
- `benchmarks/auren_llm_analyze.py`
- `benchmarks/LLM_PILOT_RUNNER.md`
- `tests/test_auren_llm_runner.py`
- `tests/test_auren_llm_analyze.py`
- `.github/workflows/llm-benchmark-tests.yml`

GitHub Actions:
- Run `48925180311`, run number 1: passed before hash-chain hardening.
- Run `48925203835`, run number 3: passed before hash-chain hardening.
- Run `48925315677`, run number 8: failed; first hash-chain implementation encoded the JSONL delimiter as literal backslash-n, joining records into invalid JSON.
- Run `48925360647`, run number 12: append encoding was fixed; the tamper-test fixture produced malformed JSON instead of the intended hash mismatch.
- Correction: the tamper test now mutates a byte in a valid record.
- Run `48925405212`, run number 16: passed after both corrections; compile and runner tests succeeded.
- PR #6 synchronized PR #5's correction with merge commit `d664d3fa03392c0bcbcc846d2b724bb89d22a519`; PR #5 head `24299eedd8f2141053954d4da4e2957599ef53de` is an ancestor of PR #6.
- Added `benchmarks/auren_llm_analyze.py` and its tests for hash-verified summaries, Wilson intervals, latency percentiles and exploratory task-level paired McNemar analysis.
- Run `48925608828`, run number 23: passed; compile plus all 8 runner/analyzer tests succeeded.

Runner tests cover loopback-only endpoint policy, paid-cost guard, holdout opt-in, deterministic exact-match scoring, duplicate task rejection, repeated-attempt ledger entries, response artifact references, and hash-chain tamper detection. Analyzer tests cover descriptive statistics, task-level paired comparisons, and rejection of tampered ledgers.
## 4. Runner safety and evidence semantics

- HTTP calls are restricted to localhost, 127.0.0.1, or ::1 over plain HTTP.
- Proxy use is disabled for the local HTTP client.
- Hosted endpoints, paid API use, and nonzero cost budgets are rejected.
- Holdout execution requires explicit opt-in.
- Every attempt is appended to JSONL, including execution errors.
- Each ledger record includes the previous record hash and its own SHA-256; the complete chain is verified before append. Tampering, deletion, insertion or reordering is detected. This is tamper-evidence, not a signature or external timestamp attestation.
- One writer per ledger is required; concurrent writer coordination is not implemented.
- Prompt, dataset and runner environment hashes are recorded.
- Raw response artifacts are stored separately and referenced from the ledger with both raw-response and artifact hashes.
- Unavailable token, TTFT, VRAM and RAM telemetry is null, not zero.
- The initial grader is exact string match only.
- A passing answer is not independent proof of a reusable process.

## 5. Remaining gaps / HOLD gates

1. Full 200-item benchmark dataset is not yet authored, licensed, pinned or split.
2. Only local OpenAI-compatible HTTP is supported; no vLLM-specific, Transformers, llama.cpp CLI or hosted provider adapters.
3. No streaming TTFT, power, thermal, CPU/RAM/VRAM telemetry.
4. No code sandbox, tool-agent, multimodal, numeric-tolerance, citation-support or calibrated judge graders.
5. No paired multi-model scheduler, clustered bootstrap or adjusted inferential analysis. Current paired McNemar output is exploratory and unadjusted.
6. CGISA still needs explicit fixed-width dtype, signedness, overflow and accumulator semantics before native backend certification.
7. The implementation-diverse oracle remains same-trust-domain, not external independent attestation.
8. No independent human code review is recorded.
9. PR #5 and PR #6 remain open and unmerged. No merge was performed.

## 6. Promotion decision

Decision: `IMPLEMENTATION_TESTS_PASS / RESEARCH_ONLY / PROMOTION_HOLD`.

The runner may be used for local development fixtures after review. No model, procedure, benchmark score or generated answer is promoted into AUREN memory or CGISA until licensed task data, independent oracles, sealed holdouts, counterexamples, reproducible local runs and rollback evidence are available.


## 7. Follow-up IVS-0R dataset and runner hardening (2026-12-12)

### Source review
- Official KMMLU dataset card declares CC-BY-ND-4.0. The repository README metadata also appears to map Chemical-Engineering dev/test paths to Environmental-Science files. This is a source-integrity warning requiring upstream raw-file and configuration audit; it is not proof that the CSV payloads themselves are wrong.
- HAE-RAE Evaluation Toolkit is Apache-2.0, but that license applies to the toolkit code and does not automatically license every underlying benchmark dataset.
- LiveBench's public repository licenses its harness/sandbox/example tasks under Apache-2.0, while its current scored task sets remain private. Public examples cannot be represented as access to the private leaderboard test set.
- Therefore no public Korean benchmark corpus is presently approved for copying, adapting or redistributing into AUREN's pilot. Dataset rights and source integrity are tracked separately.

### Code change
- Added fail-closed task provenance requirements to `benchmarks/auren_llm_runner.py`: HTTPS source and license URLs, immutable 40/64-character hexadecimal revision, exact source-file SHA-256, and `provenance_status=APPROVED`.
- The runner rejects unapproved provenance, floating refs such as `main`, malformed hashes and non-HTTPS source/license URLs before a task is run.
- Updated runner tests for approved fixture provenance, unapproved provenance rejection and floating-ref rejection.
- Updated task format documentation and pilot manifest. Manifest now explicitly records `HOLD_NO_DATASET_APPROVED`, approved task count 0, corpus not created/downloaded.
- Added `docs/IVS0R_LLM_DATASET_PROVENANCE_GATE_v1.md` with source findings, rights boundaries and required verification sequence.

### Important limits
- `APPROVED` is a human/legal review flag. The runner validates the presence and shape of evidence; it cannot determine copyright permission or independently verify that a human review occurred.
- The source registry is triage, not legal advice or a completed license clearance.
- No dataset was downloaded, copied, transformed or redistributed. No model inference or paid API call was made.
- Initial provenance-test CI run `48926520874` failed because the test fixture wrote a literal escaped newline, producing invalid JSONL. The fixture was corrected; this failed run is retained. Current head CI run `48926554147` completed successfully after the correction.


## 8. Post-hardening CI result

- Failed run `48926520874`: runner compilation passed; 8 of 9 tests passed; provenance test failed because its fixture encoded a literal backslash-n instead of a JSONL line terminator.
- Root cause was test-fixture serialization, not the provenance validator.
- Corrected the fixture to write a real newline.
- Current tested commit `ee83fc6b841745886a697b194aebc09d2ab06cf2`; workflow run `48926554147` (run 39): completed successfully.
- This validates the runner/analyzer Python tests and compilation only. It does not validate a real dataset, legal clearance, model quality, GPU performance or production readiness.
