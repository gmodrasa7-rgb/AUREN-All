# AUREN Research Direction Reassessment and Execution Order v0.1

Date: 2026-12-30
Status: DECISION_RECORD / EXECUTION_GATES_OPEN
Repository: gmodrasa7-rgb/AUREN-All
Branch: `docs/research-asset-continuity-20261230`
PR: #26 (open, draft, unmerged)

## 1. Decision

Shift the centre of work from adding infrastructure and documentation to proving one complete, reproducible research cycle in the existing AUREN architecture.

The target cycle is:

context recovery -> source discovery -> claim/evidence graph -> competing hypotheses -> falsification -> bounded experiment -> adjudication -> durable receipt -> next-session recovery.

A component test, CI pass, prepared protocol, or stored document is not evidence that this cycle works end to end.

## 2. Current evidence and limits

### Repository evidence checked on 2026-12-30

- AUREN-All PR #26 is open, draft, unmerged; its current head before this decision record was `28e47542e9528a72b05344177caf304cadbd315e`. The PR currently contains 17 changed files and 42 commits. These are repository metadata, not proof of integration quality.
- AUREN-9 PR #147 is open/draft/unmerged. Its stated exact-head CI passed 173 tests. Its own boundary says provider-result ingestion, citation graph, claim adjudication, authenticated network transport and isolated-harness integration remain unimplemented.
- AUREN-9 PR #150 is open/draft/unmerged. Its stated CI passed 93 tests on Ubuntu/Python 3.11. Actual Windows 11 / Python 3.10.6 / Edge / Ollama end-to-end and PowerShell 5.1 execution remain NOT_RUN.
- AUREN-9 PR #148 is an open draft literature update. It makes no AUREN performance claim.
- AUREN-9 PR #145 describes Ed25519 backup-signing changes; live production database backup/restore and byte-exact operational comparison remain separate acceptance gates.
- AUREN-9 PR #140 remains draft/unmerged. Its privileged write-capable workflow must remain disabled pending explicit permission, security, cost and external-write review.
- AUREN-All PR #26 remains draft/unmerged. No merge is authorized by this record.

These statuses were read from the connected GitHub repository at the time of this record. PR descriptions and CI summaries are author/repository claims unless independently reproduced.

### RAC-005 evidence boundary

- Phase 0 public-fixture integrity validation passed within its stated scope: 12 synthetic cases, validator, seven regression tests and receipt generation.
- The Phase 0 receipt explicitly records model_execution=NOT_RUN and answer_quality=NOT_EVALUATED.
- The B0/B1/B2 36-response packet and manual scoring ledger are prepared.
- Actual receiver inference, raw output capture, hashes, gold scoring and independent adjudication remain NOT_RUN.
- OpenRouter GLM/Decart is a researched candidate route, not an executed route. No account, key, request, paid action or private-data transfer is claimed.
- Private AUREN database/qrels evaluation remains NOT_RUN.

## 3. Priority order

### P0 — Freeze and reconcile the existing execution path

Inspect exact heads, ancestry, schemas, workflow permissions and overlap for the existing AUREN-9 PRs that touch the canonical task/session/research path. Preserve one task ledger and one schema lineage. Do not merge by test-count or PR-description alone.

Acceptance: a dependency map identifies the single canonical task/session path, exact compatible commits, superseded copies, unresolved conflicts and safe merge order. All privileged workflows remain disabled until separately approved.

### P1 — Complete one real public-synthetic research cycle

Use the existing RAC-005 fixture and packet. Do not invent a second fixture or evaluator.

Run the 12 public synthetic cases under B0/B1/B2 only when a usable, pinned independent receiver route is available and its current price/provider/privacy policy is verified. Capture verbatim outputs and metadata, freeze hashes, score against gold only after output freeze, and preserve every missing/failed case.

Acceptance: an immutable receipt set; per-case assertion and forbidden-assertion scores; critical-failure report; no NOT_RUN->PASS promotion; independent adjudication status explicit. One run per condition is a feasibility pilot, not a statistical winner.

### P2 — Wire result ingestion and evidence adjudication

After P1 has real outputs, connect provider-result ingestion to the existing research session and claim/evidence ledger. Avoid duplicate queues, databases or parallel evaluators.

Acceptance: an end-to-end test proves source identity, raw output custody, claim-level evidence links, contradiction handling, invalidation propagation, and durable recovery after a simulated interruption.

### P3 — Validate on the user's actual local environment

Use the existing read-only AUREN PC assistant path. First inspect the inventory; then test Windows compatibility and Ollama integration without changing model directories, installing packages, or enabling cloud calls.

Acceptance: exact OS/runtime report, inventory receipt, local request/response evidence, negative tests for unauthorized tools/origins, and a recovery test. Startup logs alone do not prove successful task execution.

### P4 — Independent multi-agent cooperation and OCP-NES experiments

Only after P1-P3 produce stable evidence, compare single-agent, independent-peer and structured-cooperation conditions. Measure information diversity, discovery gain, error propagation, premature consensus, correction quality, resource use and reversibility. Keep normative principles separate from empirical results.

## 4. Stop / hold conditions

- No new framework, database, task queue or repository unless a demonstrated gap cannot be solved in the canonical path.
- No PR merge based only on CI success or descriptions.
- No activation of write-capable scheduled workflows without explicit approval.
- No private conversations, qrels, family, financial or credential data sent to external providers.
- No paid model, credit purchase or paid fallback.
- No claim of autonomous research, self-improvement, cross-model transfer or independent replication without corresponding raw evidence.
- Preserve failed runs, negative results, incomplete cases and superseded conclusions.

## 5. Competing hypotheses

- H1: Current bottleneck is primarily missing end-to-end integration and execution evidence.
- H2: Current bottleneck is primarily memory retrieval/representation quality.
- H3: Current bottleneck is primarily lack of independent model execution and adjudication.
- H4: Multiple bottlenecks interact; improving one alone will not materially improve research outcomes.

The next experiments must distinguish these hypotheses rather than assume H1.

## 6. Falsification and review

This direction is falsified or must be revised if:
- A minimal end-to-end cycle succeeds without the proposed integration work;
- Existing AUREN components already implement the supposedly missing ingestion/adjudication path on an exact, accessible head;
- Retrieval-only changes materially improve held-out end-to-end task success without added integration;
- Independent peer outputs do not improve error detection or instead increase correlated errors, leakage, cost or latency;
- The selected execution path cannot meet privacy, cost, provenance or reproducibility constraints.

Review after the first completed public-synthetic pilot and after the first local end-to-end run. Do not promote this decision to PASS merely because the document or workflow exists.

## 7. Immediate next action

The immediate engineering task is a read-only ancestry/schema/workflow overlap audit across AUREN-9 PR #140, #147, #4, #60, #9, #145, #148 and #150, followed by an exact-head integration map. In parallel, preserve RAC-005 as the only public-synthetic handoff pilot. Do not merge or activate workflows during the audit.

## 8. Status

- Direction reassessment: RECORDED.
- Existing repository metadata review: PARTIAL; selected PRs only.
- Exact ancestry/schema overlap audit: NOT_RUN.
- RAC-005 model execution: NOT_RUN.
- Local Windows end-to-end: NOT_RUN.
- Independent adjudication: NOT_RUN.
- Merge/deployment/privileged workflow activation: NOT_AUTHORIZED.
