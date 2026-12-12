# IVS-0R CGISA Correctness Foundation — 2026-12-12

## Scope and baseline

- Repository: gmodrasa7-rgb/AUREN-All
- Parent PR: #4
- Baseline commit: 82163a5233911a71c1282040f35a3e5132e36c95
- Working branch: ivs0r/cgisa-correctness-foundation-2026-12-12
- Scope: reference runtime numeric semantics, SSA validation, answer-atlas verification, benchmark repeatability, JSON Schema CI.
- No merge to main and no change to PR #4 head were performed.

## IVS-0R evidence ledger

| ID | Finding | Evidence class | Action |
|---|---|---|---|
| F-01 | Python bool/int equality can conflate True and 1 | Direct code inspection + Python language behavior | Typed comparison rejects boolean/numeric mismatch |
| F-02 | Converting arbitrary integer matrix operands to float loses precision beyond 2^53 | Direct code inspection + IEEE-754 binary64 precision | Integer-only matmul accumulates exact Python integers |
| F-03 | Caller-provided result/reference pair and provenance strings do not prove independent verification | Direct code inspection | Added separate implementation-diverse oracle; caller pair must also match it |
| F-04 | Straight-line program execution allowed register redefinition | Direct code inspection | Enforce single assignment and reject input overwrite / duplicate outputs |
| F-05 | Template validation did not fully reject use-before-definition / duplicate outputs | Direct code inspection | Validate ordered definitions against test-vector input names |
| F-06 | CI checked JSON syntax but not Draft 2020-12 conformance | Workflow inspection + JSON Schema official specification | Add pinned jsonschema validator and registry conformance check |
| F-07 | Benchmark used one execution session and deterministic rotation only | Direct code inspection + Google Benchmark documentation | Add repeated sessions, selectable rotate/random interleaving, seed and order digest |

## Changes in this branch

1. `cgisa_reference_runtime.py`
   - Typed scalar and nested-value comparison.
   - Exact integer comparison; no float conversion for integer verification.
   - Exact integer accumulation for integer-only matrix multiplication.
   - SSA single-definition enforcement, including inputs and constants.
   - Reject duplicate output names and malformed attributes.

2. `cgisa_answer_atlas.py`
   - Add a separate, implementation-diverse oracle for cacheable scalar, matmul and softmax operations.
   - Require both the candidate result and caller-supplied reference to match the oracle before cache insertion.
   - Label evidence as `IMPLEMENTATION_DIVERSE_SAME_TRUST_DOMAIN`; provenance strings remain audit labels, not proof of external independence.
   - Validate SSA definitions and use-before-definition when registering templates.
   - Distinguish caller-supplied known-answer vector checks from independent verification.
   - Record template-run success/latency inside the actual execution path; reject caller-supplied run statistics.
   - Migrate legacy template-run observations as unverified and exclude them from rankings.
   - Label the ranking statistic as execution completion, not semantic correctness.

3. `cgisa_benchmark.py`
   - Add repeated measurement sessions.
   - Support deterministic rotation or seeded random interleaving.
   - Record session means, between-session standard deviation/CV, approximate mean CI and execution-order digest.
   - Continue to report host-call steady-state latency only.

4. CI and tests
   - Pin `jsonschema==4.23.0` in the workflow.
   - Validate the schema itself and every registry entry against Draft 2020-12.
   - Ensure every `tests/test_cgisa*.py` change triggers CI.
   - Add regression tests for 2^53 integer boundaries, bool/int mismatch, SSA violations, forged matching caller references, schema conformance and seeded benchmark order.

## CI execution record

- Workflow run 48923973987 (push) and run 48923976784 (pull request) executed against the earlier branch head.
- JSON syntax, Draft 2020-12 schema validation and Python compilation passed.
- Unit tests: 63 run, 5 errors. All five failures came from an over-strict input-contract condition that incorrectly required optional dtype contracts for ordinary templates.
- Corrective change: make input dtype contracts optional unless explicitly declared; add a regression test for templates without optional contracts.
- Additional hardening after that run: template registration is now labeled `TEMPLATE_VECTOR_CHECKED`, not `TEMPLATE_VERIFIED`; caller-supplied success/latency records are rejected; `run_template()` records its own measured successes/failures; legacy run rows migrate as `LEGACY_UNVERIFIED` and are excluded from ranking.
- The corrective branch head has advanced to `fdeeb5eb092ddbbc7fdc84d7d9d40878187737c1` after the failed run. The latest head has not yet produced a confirmed workflow result; the earlier failure remains part of the evidence record.
- A local `git clone` attempt could not resolve `github.com` from the execution container, so no local test result is claimed.

## Independent verification limits

- The answer-atlas oracle is implementation-diverse but resides in the same repository and process trust domain. It is not a third-party independent implementation, hardware proof, signed attestation or cryptographic provenance.
- Python arbitrary-precision integer behavior does not define fixed-width CGISA overflow semantics. The opcode specification still needs explicit signedness, width, overflow and accumulator contracts before fixed-width/native backends can be certified.
- The approximate 95% interval is based on between-session means and a normal approximation. It is descriptive, not a formal guarantee for small session counts or autocorrelated samples.
- No Android device, native ARM64 kernel, GPU/NPU backend, energy, thermal or cold-start measurement was run.
- No multi-provider trace corpus was collected.
- No claim of speedup, power saving, AGI capability or production readiness is made.

## Acceptance gates

- [ ] GitHub Actions completes successfully on the working branch.
- [ ] All regression tests pass.
- [ ] A separate reviewer checks the patch and the oracle's failure modes.
- [ ] Fixed-width numeric contracts are specified before native backend promotion.
- [ ] Target-device measurements are collected before performance claims.
- [ ] Parent PR #4 is updated only after review of this stacked change.

## Research anchors

- JSON Schema Draft 2020-12: https://json-schema.org/draft/2020-12
- Google Benchmark user guide: https://github.com/google/benchmark/blob/main/docs/user_guide.md
- Google Benchmark random interleaving: https://github.com/google/benchmark/blob/main/docs/random_interleaving.md
- SQLite WAL and synchronous semantics: https://sqlite.org/wal.html and https://www.sqlite.org/pragma.html
