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


## 9. P0 read-only overlap audit — first pass (2026-12-30)

### Confirmed file overlaps

Changed-file lists were retrieved for AUREN-9 PRs #140, #147, #4, #60, #9, #145, #148, #150, #142 and #146. The following executable/schema/workflow paths overlap:

- `.github/workflows/tests.yml`: #4, #9, #60, #140, #145, #147.
- `database/schema.sql`: #4, #9, #60.
- `tests/test_adaptive_research.py`, `tools/auren_discovery.py`, `tools/auren_research.py`: #4, #9, #60.
- `tools/auren_sync.py`: #9 and #147.
- `tools/auren_kb.py`: #9 and #146.
- `tools/auren_backup.py`, `tests/test_backup.py`: #60 and #145.
- `.github/workflows/auren-event-driven-research.yml`, `tools/auren_event_loop.py`: #140, #145 and #147; `tests/test_auren_event_loop.py`: #140 and #145.

### Exact blob comparisons and schema collision

- `tools/auren_sync.py` is byte-identical on PR #9 and #147 (blob `319e6e2569384b33f1e4b492b570d3696664aace`). PR #147 adds the research bridge and integration tests; do not copy the sync module twice.
- `tools/auren_research.py` is byte-identical on PR #9 and #60 (blob `9617d033b83caeff130b038a55a06142fb9db445`). Keep one canonical copy.
- The three `database/schema.sql` files are not interchangeable:
  - PR #4: schema through v4.
  - PR #60: schema v8, where migration v6 = source lineage/snapshots/status checks, v7 = provider HTTP cache/request pacing, v8 = provider request leases.
  - PR #9: schema v10, where migration v6 = discovery-result lineage, v7 = adjudication evidence freeze, v8 = claim snapshot freeze, v9 = adjudication seals, v10 = sync outbox/inbox/receipts/quarantine.
- Therefore PR #60 and PR #9 have a confirmed migration-number semantic collision at versions 6–8. Their full schema files cannot be merged or layered by copying SQL. A deliberate migration rebase/renumber plus upgrade tests from every supported prior schema is required before integration. This is a blocking conflict, not a cosmetic overlap.
- PR #4 schema is older (v4) and its execution harness is a distinct subsystem. It must be tested against the selected canonical schema, not assumed compatible because it shares the research table names.

### Event-worker and backup conflict

- PR #140's event loop includes the trusted author-association allowlist; PR #145's copied event-loop file does not. PR #147 retains the allowlist and adds the task-to-session bridge. PR #145's copies are stale and must not overwrite #140/#147.
- PR #140 and #147 event-worker workflow files both declare `contents: write` and a six-hour schedule. These remain unmerged branch content and must stay disabled/unpromoted until a separate permission, event-trigger, cost, external-write and explicit-approval review.
- PR #145 backup code is format v1 and uses SQLite `user_version` as schema_version. PR #60 backup code is format v2 and reads the actual maximum `schema_migrations.version` separately from SQLite `user_version`. PR #145's signing changes are potentially valuable, but its older backup implementation must not replace the v2 schema-provenance behavior. Selectively port signing onto v2 and test legacy compatibility, tampering, wrong-key, Drive bridge, and disposable restore.
- PR #145's previous CI note says 85/88 passed with three Drive bridge failures; rerun is pending in its PR description. No live restore has been performed.

### Current disposition

| PR | First-pass disposition |
|---|---|
| #140 | Canonical event-worker base candidate; do not merge/activate before security review and #147 reconciliation |
| #147 | Preferred task-to-session bridge candidate; stack only after exact base/head ancestry reconciliation |
| #4 | Distinct isolated harness; retain, then validate against chosen canonical schema and wire as bounded evaluation boundary |
| #60 | Useful provider reliability/source lineage work; migration v6-v8 collision blocks direct merge with #9 |
| #9 | Useful adjudication freeze/seal and sync receipt work; migration v6-v8 collision blocks direct merge with #60 |
| #145 | Selectively port Ed25519 signing to backup v2; reject stale event-loop/workflow copies and backup-v1 replacement |
| #148 | Documentation/benchmark scope only; no executable overlap identified in this changed-file pass |
| #150 | Separate local Windows assistant; actual Windows end-to-end remains NOT_RUN |
| #142 | Separate candidate archive; no direct path overlap in this pass |
| #146 | Korean retrieval change; overlaps #9's KB CLI and needs rebase/compatibility review, not blind replacement |

### Audit boundary

This was a read-only first-pass audit of selected PR metadata, changed-file lists and selected exact file blobs. It is not a full Git ancestry proof, complete schema semantic diff, migration execution, workflow permission audit, independent code review, or merge approval. Exact branch ancestry and migration replay remain NOT_RUN. No PR was merged, no workflow activated, no user database touched, and no paid/external model action taken.

P0 is therefore **PARTIAL / BLOCKING CONFLICTS FOUND**, not PASS.

## 10. Updated immediate engineering direction

The next implementation unit is not a new subsystem. It is a migration reconciliation design that preserves both PR #60's source/provider reliability work and PR #9's adjudication/sync integrity without reusing migration numbers with different meanings.

Required sequence:
1. Select a single canonical base commit and schema owner.
2. Produce a migration crosswalk for v1-v10, assigning unique monotonic migration IDs to all distinct changes.
3. Implement additive migration scripts, not a replacement full schema file.
4. Test clean install and upgrade paths from v4, v8-PR60 and v10-PR9 snapshots in disposable databases.
5. Run `PRAGMA integrity_check`, `foreign_key_check`, table/index/trigger inventory comparison, row-count and byte-level preservation checks.
6. Rebase #140/#147/#4/#60/#9/#145/#146 in dependency order and inspect exact resulting diff.
7. Only then consider PR review readiness. Merge remains a separate explicit decision.

The immediate blocker is now precisely identified: migration v6-v8 namespace collision between PR #60 and PR #9. Resolve this before integrating provider discovery, adjudication seals, sync transport or the isolated harness.


### 9.1 Current-main and PR #147 migration finding

A further exact read-back changed the integration diagnosis:

- Current AUREN-9 `main` schema is migration v5. It owns `execution_tasks`, `execution_events`, `execution_task_blocks` and `execution_receipts`; it does not contain `research_sessions`.
- PR #140 and PR #147 inherit that exact main schema blob (`42d3272a26b3b23b0641e0153fad201cca13143e`).
- PR #147's `tools/auren_research_bridge.py` creates `research_sessions`, `research_queries`, `sync_outbox`, `sync_inbox`, `sync_receipts` and `sync_quarantine` itself, then records migration version **6** with description "Add task-linked research sessions, discovery queries and transactional sync receipts".
- PR #60 also assigns migration v6 to source lineage/snapshots/status checks.
- PR #9 assigns migration v6 to discovery-result lineage.
- Thus three distinct implementations claim migration version 6: PR #147, PR #60 and PR #9. This is a confirmed collision.
- PR #147's runtime-created tables overlap conceptually and by table name with PR #9's schema v10 sync tables. Their coexistence must be tested for exact column, constraint, trigger and index compatibility; table names alone are not enough.
- PR #147 does preserve the current main task ledger by referencing `execution_tasks`, which is an important compatibility advantage. PR #4/#60/#9 were developed on older/different base schemas and cannot simply replace current main's task schema.

The previously recorded PR #60 vs PR #9 v6-v8 collision remains valid, but is incomplete without PR #147's separate v6. The canonical base must be current main v5 unless a separately reviewed migration proves otherwise. Do not choose an ordering solely by branch age or number of tests.


## 11. Independent reinspection and corrections — 2026-12-30

This section supersedes any broader interpretation in Sections 9–10. The earlier audit was useful for locating conflicts but did not fully establish branch ancestry or runtime schema compatibility.

### 11.1 Branch ancestry correction

The selected PRs do **not** all descend from one current main snapshot:

- Current main is at commit `b524ce8e5d067b6e7455ded3961a6a5d8358e81f` in the compare response.
- PR #4 and #9 share merge base `620af350d18fb4d3b9c56804882759644bc138a2`; their compare responses show main 41 commits ahead.
- PR #60 has merge base `d51f0e4a203d049c41e5e4df16df0cb72bd739b3`; main is 35 commits ahead.
- PR #140 and #145 have merge base `65ae3a43aa59941c95e5112b1934bb85ec96fbfe`; main is 11 commits ahead.
- PR #147 targets PR #140's branch, not main. Its compare against the current #140 head reports 17 commits ahead and 2 behind; it is a stacked PR whose base has moved since its recorded base SHA.
- PR #146 and #148 also have the older `65ae3a...` merge base; PR #150 has a different recorded base SHA and needs its own ancestry check.

Therefore a single global merge order cannot be inferred from PR numbers or changed-file overlap. Rebase/ancestry reconciliation is a prerequisite. GitHub's current mergeable flag is not a substitute for semantic compatibility or test evidence.

### 11.2 Confirmed runtime schema incompatibility: PR #9 vs PR #147

The incompatibility is stronger than a migration-number collision.

PR #9 schema v4 defines `research_sessions` without `task_id` and with `stop_reason`. PR #147's bridge expects `task_id` and inserts it, but its `CREATE TABLE IF NOT EXISTS` cannot add that column to a table already created by PR #9.

PR #9 `research_queries` has `executed_at` and a constrained `query_role`, but no `query_fingerprint`. PR #147 expects and inserts `query_fingerprint`, and adds a uniqueness constraint on (session_id, query_fingerprint). Again, `CREATE TABLE IF NOT EXISTS` does not alter an existing table.

Consequently:
- If PR #9 schema is applied first, PR #147's `link_task` attempts to read/insert a missing `task_id` column and insert a missing `query_fingerprint` column. This is a direct runtime incompatibility.
- If PR #147 bridge schema is applied first, PR #9's `CREATE TABLE IF NOT EXISTS` will not add `stop_reason`, `executed_at`, or the stronger role constraint. PR #9 consumers may then encounter missing-column or weakened-invariant behaviour.
- The bridge's sync tables are also weaker than PR #9 v10 in specific ways: PR #9 checks 64-character payload/receipt hashes and adds a lease index; PR #147's runtime DDL omits some of those checks and the lease index. If bridge-created tables exist first, later `CREATE TABLE IF NOT EXISTS` statements do not retrofit them.

This is a confirmed blocking incompatibility based on exact source definitions and SQL statements, not a hypothetical table-name collision.

### 11.3 Test coverage gap

PR #147's bridge tests initialize a fresh temporary database using the current v5 task schema and then call the bridge's `ensure_schema`. The inspected tests do not initialize the database from PR #9 v10 or PR #60 v8 and then run the bridge, nor do they exercise both migration orders. Therefore the reported bridge tests do not cover the incompatibility above.

Required new disposable-database tests:
1. v5 main -> PR #147 bridge.
2. PR #9 v10 -> PR #147 bridge.
3. PR #147 bridge -> PR #9 v10.
4. PR #60 v8 -> reconciled schema.
5. Both orders of PR #60 and PR #9 migrations.
6. Existing-data preservation and exact table/index/trigger inventory.

### 11.4 Event worker permission/security correction

Exact workflow and worker source reads show:

- PR #140 and #147 event-worker workflows declare `contents: write`, six-hour schedules, and issue/PR/comment triggers. Their workflow job filter and worker code include OWNER/MEMBER/COLLABORATOR checks. This is a mitigation, not approval to enable the worker.
- PR #145 also contains an event-worker workflow with `contents: write`, six-hour schedule, `issues` and `issue_comment` triggers. Its job condition excludes pull_request and successful workflow_run, but does not filter untrusted issue/comment authors. The inspected PR #145 worker source does not contain the trusted-author-association check present in #140/#147.
- Thus PR #145's worker workflow/code pair has an authorization-filter gap for issue/comment-triggered execution. This is a security blocker; do not copy or activate its worker workflow/code as-is. This finding does not establish arbitrary code execution; it establishes that the documented trusted-actor gate is absent on those trigger paths while the workflow has write permission.
- PR #145's event worker is not a safe substitute for #140/#147's trusted-actor-gated version.

### 11.5 Backup format correction

PR #145's signed-backup implementation declares format v1 and its verifier requires exactly that format. PR #60's backup v2 records the actual maximum `schema_migrations.version` separately from SQLite `PRAGMA user_version` and accepts both v1 and v2 manifests. Porting PR #145 wholesale would regress v2 manifest compatibility. The correct candidate is a narrowly scoped Ed25519 signing change rebased onto the v2 backup implementation, followed by legacy-v1/v2, tamper, wrong-key and restore tests.

### 11.6 Updated disposition

- **Block direct integration** of PR #9 and PR #147 until research-session/query schemas and sync-table constraints are reconciled by explicit additive migrations.
- **Block direct integration** of PR #60 and PR #9 until their v6-v8 migration meanings are renumbered/rebased and replay-tested.
- **Keep PR #147 stacked on #140**, but refresh its base and test the resulting exact head.
- **Reject PR #145 worker workflow as-is** due missing trusted-author filter; separately port signing onto backup v2.
- **Keep PR #4 isolated** until its v4-era schema and harness are tested against the chosen current-main schema.
- **Keep PR #140/#147 write-capable workflows disabled** pending independent permission and trigger review and explicit authorization.
- **No merge, workflow activation, production DB mutation, or external model action occurred during this reinspection.**

### 11.7 Revised status

- PR metadata and compare/merge-base inspection: PASS for the selected refs at inspection time.
- Migration-number collision: CONFIRMED.
- PR #9/#147 runtime schema incompatibility: CONFIRMED by source-level column/DDL mismatch.
- PR #147 tests cover fresh v5->bridge path: CONFIRMED by inspected test setup.
- PR #9/#147 migration-order tests: NOT_PRESENT in inspected test file.
- PR #145 trusted-author gate: ABSENT in inspected workflow/worker pair.
- Actual migration replay, production DB restore, security execution test, and full independent review: NOT_RUN.
- Overall P0 audit: **PARTIAL / BLOCKED**.
