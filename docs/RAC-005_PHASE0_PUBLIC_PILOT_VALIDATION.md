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
| Exact committed validator execution against exact GitHub fixture bytes | PASS | GitHub Actions run #10 checked out commit `8bde7e95ce7181432dd98e5f1ccb414d6b88d6b0`; validator CLI produced the receipt below from the exact 7,278-byte fixture |
| Regression tests and workflow files | PASS | GitHub Actions run #10 completed successfully; all 7 tests passed; workflow `.github/workflows/rac005-public-pilot.yml` uses `contents: read` only |
| GitHub Actions run #6 | PASS | [Run 52645393596](https://github.com/gmodrasa7-rgb/AUREN-All/actions/runs/52645393596), conclusion `success`; all 7 regression tests completed successfully |
| GitHub Actions run #10 | PASS | [Run 52645529908](https://github.com/gmodrasa7-rgb/AUREN-All/actions/runs/52645529908), conclusion `success`; exact validator CLI, all 7 regression tests, and artifact upload completed successfully |
| Exact-fixture receipt | PASS | `PASS_FIXTURE_INTEGRITY_ONLY`; 12 cases; 7,278 bytes; SHA-256 `59e97963fbc9178161d9e3d8e2dc4ff751bf65fdbde50f19d3991aa106ca9d32`; both privacy-pattern scans PASS |
| Receipt artifact | PASS | Artifact `18197186553`, 700-byte ZIP, SHA-256 `6217c55cfb20d650d3102ef3ac84dea0c9fce9aa757d88ab5b9d47ff73d439bf`; [download from run #10](https://github.com/gmodrasa7-rgb/AUREN-All/actions/runs/52645529908/artifacts/18197186553); expires 2027-03-30 |
| Durable receipt copy | PASS | `docs/receipts/RAC-005_PHASE0_RECEIPT_RUN_52645529908.json`; Git blob `f11e7e1739cde25a4efe281f05f5275b63a86a62`; 985 bytes in the downloaded artifact copy; local SHA-256 `c4a753db65cf8a06d983aff1a643d78fbffc0fe037ca14cf440f1fb472f90383` |
| Final-head verification rerun | PASS | [Run #24](https://github.com/gmodrasa7-rgb/AUREN-All/actions/runs/52645905226) checked out final PR head `41b48a76b92c7750e55f19f2deaa7cc192df0ddd`; validator, 7 tests, and artifact upload all succeeded. Artifact `18195649197`, ZIP SHA-256 `3dffa5e6e018d8045e2db689d1ec68c8cd3f128f554edad8bcf5fc0b60a065d8`; extracted receipt SHA-256 matches durable copy: `c4a753db65cf8a06d983aff1a643d78fbffc0fe037ca14cf440f1fb472f90383` |
| Final workflow configuration verification | PASS | [Run #30](https://github.com/gmodrasa7-rgb/AUREN-All/actions/runs/52646154180) on commit `7e60f29d506e6ff15ba8ea8b163571230c721daa`; all 7 tests, exact-fixture CLI, receipt upload, and artifact creation succeeded after path-filter optimization. Artifact `18198121231`, ZIP SHA-256 `2940b305a2be4305259348c1970efecea84476fc492e9069e72cc3099d066a26` |
| Local container clone | BLOCKED, superseded | Local DNS could not resolve github.com; GitHub-hosted runner subsequently checked out the exact commit and ran all tests successfully |
| B0-B4 model/handoff experiment | NOT_RUN | No model outputs or run receipts collected |
| Independent adjudication | NOT_RUN | No second reviewer execution |

The local contract-equivalent test used a reconstructed representation of the public synthetic fixture, not the exact remote file bytes. Its generated serialization hash is not the fixture's canonical hash and must not be substituted for it.

## 3. Critical findings and limitations

1. The public fixture has 12 distinct categories and explicit gold assertions. This is coverage by construction, not evidence of real-world prevalence.
2. The new validator protects fixture integrity and selected high-risk assertions. It does not check semantic correctness of free-form model answers.
3. The existing AUREN-9 `tools/auren_memory_eval.py` remains an SQLite FTS5 retrieval evaluator. Its documented scope excludes answer correctness, evidence faithfulness, abstention quality, and agent action completion. It must not be repurposed as a cross-model answer score.
4. The exact committed validator CLI ran against the exact checked-in fixture; the resulting receipt records all 12 case IDs, the exact fixture SHA-256, and both privacy-pattern scans as PASS. The 7-test suite also passed 7/7.
5. The enhanced workflow generated and uploaded the JSON receipt successfully. The artifact is retained for 90 days. Its ZIP digest and artifact ID are recorded above.

## 4. IVS-0R disposition

- Fixture, validator, and exact CI receipt artifacts: present and remotely read back; receipt also preserved in Git for durability.
- Exact GitHub-hosted execution of all seven regression tests: PASS (runs #10, #24, and #30).
- Exact-fixture CLI receipt generation and artifact upload: PASS (runs #10, #24, and #30); downloaded run #24 receipt hash matches the Git-preserved JSON byte-for-byte. Run #30 confirms the final path-filtered workflow configuration.
- Receipt generation and artifact upload in the enhanced workflow: PASS.
- Model execution and answer-quality evaluation: NOT_RUN.
- Phase 0 overall: PASS for fixture integrity, privacy-pattern screening, exact CLI execution, and seven regression tests. The wider RAC-005 benchmark remains PARTIAL PASS because model transfer, answer-quality scoring, retrieval evaluation, and independent reproduction have not run. No performance improvement or production readiness is claimed.

## 5. Next required execution gate

Phase 1 remains blocked on access to the private AUREN SQLite database and approved labelled qrels; these were intentionally not opened. Phase 2 requires a second independent model/provider and a separate adjudicator. No such external model execution interface was available in this run, so B0-B4 cross-model execution remains NOT_RUN. The prepared public protocol and fixture are ready for that experiment. Keep private qrels and conversations out of Git.
