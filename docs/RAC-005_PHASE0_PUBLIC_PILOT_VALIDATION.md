# RAC-005 Phase 0 Public Pilot Validation

Date: 2026-12-30  
Status: PARTIAL PASS  
Branch: `docs/research-asset-continuity-20261230`  
Scope: public synthetic fixture integrity only

## 1. Changes

Added `tools/validate_rac005_public_pilot.py`.

The validator checks:
- UTF-8 JSON parsing and schema version;
- explicit public-synthetic data classification and privacy-rule declaration;
- exactly 12 unique case IDs H01-H12 and the expected category mapping;
- non-empty task, source facts, source identifiers, and gold assertions;
- critical gold invariants for provenance/version, hypothesis typing, negative-result retention, temporal supersession, unresolved contradiction, abstention, project boundary, NOT_RUN, authority hold, recovery inputs, dependency invalidation, and untrusted quoted content;
- high-confidence email and common API-token patterns in fixture strings;
- fixture byte count and SHA-256 in its receipt.

The validator returns `PASS_FIXTURE_INTEGRITY_ONLY` and hard-codes `model_execution=NOT_RUN` and `answer_quality=NOT_EVALUATED`. It cannot grade model outputs or establish cross-model transfer.

## 2. Verification evidence

| Check | Result | Evidence boundary |
|---|---|---|
| Fixture source read-back | PASS | GitHub fetch returned blob `5ce9d74cd44892615e49504bd161e809933f780c`, 7,278 bytes |
| Validator source read-back | PASS | GitHub fetch returned corrected blob `a2c0c0fc3c4b16fd83392fdeb8631dab77203279` |
| Validator code review | PASS, limited | Corrected regex word-boundary and receipt newline escaping were re-read |
| Local contract-equivalent positive test | PASS | Reconstructed synthetic contract exercised all 12 case categories and required gold invariants |
| Local adversarial mutation checks | PASS | Six mutations rejected: duplicate case ID, NOT_RUN→PASS, contradiction→PASS, dropped negative result, invented write authority, injected email |
| Exact committed script execution against exact GitHub fixture bytes | PASS | GitHub Actions run #6 checked out commit `3168104dfeb991486bb1a280bdf5df190549c691`; the checked-in test suite ran against the exact fixture and all 7 tests passed |
| Regression tests and workflow files | PASS | `tests/test_rac005_public_pilot.py`; GitHub Actions run #6 completed successfully; workflow `.github/workflows/rac005-public-pilot.yml` uses `contents: read` only |
| GitHub Actions run #6 | PASS | [Run 52645393596](https://github.com/gmodrasa7-rgb/AUREN-All/actions/runs/52645393596), conclusion `success`; checkout, Python 3.12 setup, and all 7 regression tests completed successfully |
| Local container clone | BLOCKED, superseded | Local DNS could not resolve github.com; GitHub-hosted runner subsequently checked out the exact commit and ran all tests successfully |
| B0-B4 model/handoff experiment | NOT_RUN | No model outputs or run receipts collected |
| Independent adjudication | NOT_RUN | No second reviewer execution |

The local contract-equivalent test used a reconstructed representation of the public synthetic fixture, not the exact remote file bytes. Its generated serialization hash is not the fixture's canonical hash and must not be substituted for it.

## 3. Critical findings and limitations

1. The public fixture has 12 distinct categories and explicit gold assertions. This is coverage by construction, not evidence of real-world prevalence.
2. The new validator protects fixture integrity and selected high-risk assertions. It does not check semantic correctness of free-form model answers.
3. The existing AUREN-9 `tools/auren_memory_eval.py` remains an SQLite FTS5 retrieval evaluator. Its documented scope excludes answer correctness, evidence faithfulness, abstention quality, and agent action completion. It must not be repurposed as a cross-model answer score.
4. The exact committed test suite was executed by GitHub Actions against the checked-in fixture and passed 7/7. A separate CLI receipt-generation and artifact-upload step has now been added to the workflow; its first run is still pending.
5. The initial CI run emitted the full test output in its job log. The workflow has since been extended to generate and upload the validator's exact-fixture JSON receipt; that enhanced workflow run remains pending.

## 4. IVS-0R disposition

- Fixture and validator artifacts: present and remotely read back.
- Exact GitHub-hosted execution of all seven regression tests: PASS (run #6).
- Receipt generation and artifact upload in the enhanced workflow: PENDING.
- Model execution and answer-quality evaluation: NOT_RUN.
- Overall: PARTIAL PASS. No performance improvement, reliable handoff, or production readiness is claimed.

## 5. Next required execution gate

Restore a runtime path to GitHub or obtain a GitHub Actions run for the read-only workflow; confirm all seven regression tests pass against the exact checked-in fixture, and retain stdout and receipt bytes. The present execution environment cannot resolve github.com, and the connected GitHub tools expose run lookup but no workflow-dispatch action. Only after that should the locked H01-H12 cases be run through B0-B4 with frozen prompts, model identifiers, token budgets, and raw receipts. Keep the private AUREN dataset out of Git and out of this public pilot.
