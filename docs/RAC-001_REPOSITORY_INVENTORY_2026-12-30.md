# RAC-001 Repository Inventory — 2026-12-30

- Status: PARTIAL inventory based on authenticated GitHub connector read-back.
- Scope: owner `gmodrasa7-rgb`; six research/system repositories selected from 21 repositories visible to the connected account.
- Limitation: branch enumeration is a live connector result, not a full Git object/archive audit. No local working tree, all refs, tags, issues, workflows, or hidden/private source exports were exhaustively inspected.

## Repository inventory

| Repository | Visibility | Default branch | Size (GitHub-reported KB) | Branches returned | Latest default-branch commit observed |
|---|---|---:|---:|---:|---|
| `AUREN-9` | public | `main` | 2361 | 175 | `b524ce8e5d067b6e7455ded3961a6a5d8358e81f` — 2026-12-27 05:26:22Z |
| `AUREN-All` | public | `main` | 1063 | 25 | `cbb55c3ffd630cf4f76b10fcc08a6274d48d0822` — 2026-12-23 11:57:15Z |
| `rgbm-lab-improvements` | private | `main` | 2280 | 22 | `cce1718146b9c662a79aa41ab2f6087e4b539c69` — 2026-12-20 04:48:03Z |
| `rgbm-lab` | public | `main` | 8223 | 160 | `30ee9f1f53cfe84a5862b10c43f0b6e557cdd2ac` — 2026-11-12 20:20:10Z |
| `project-intersection-public` | public | `main` | 8662 | 440 | `6b71d840751c8c0f47b3c66e50d71868826d3a0a` — 2026-12-23 03:35:09Z |
| `AUREN` | private | `main` | 0 | 0 | No commit returned by repository-scoped commit search |

Branch counts are the number of branch names returned across connector cursor reads in this pass. They are not evidence that every branch is active, mergeable, or canonical. The branch lists include many historical experiment and fix branches; branch count must not be interpreted as independent research diversity or completed capability.

## Canonical/recovery artifacts read back

1. `AUREN-9/research/weekly/2026-W52_RESEARCH_SYNTHESIS.md` — blob `a9df3e48ff7775224c277d84b7e6837f3782b62e`. The record covers 2026-12-20 to 2026-12-27 and explicitly says it is not exhaustive. It identifies draft PR #150 and PR #140/#147, and lists multiple NOT_RUN integration checks.
2. `AUREN-9/research/weekly/2026-W52_IVS-0R_AUDIT_ADDENDUM.md` — blob `e2d10082ff039517f8584ddd016d70639dad462d`. Overall verdict INDETERMINATE; canonical recovery and failure recovery PARTIAL; full export/branch inventory and local SQLite audit not performed in that audit.
3. `rgbm-lab-improvements/archive/recovery_sources/ORGANIC_EMBODIMENT_CONVERSATION_RECOVERY_v0_2_2026-12-19_KO.md` — blob `2e7aa288f280dad8ec438a98620e964c4c9456bd`. Status RECOVERY / INTEGRATION / OPEN. It preserves the OCP v0.15 canon boundary, historical sources, missing original conversation periods, and organic embodiment research lineage.
4. `rgbm-lab-improvements/CANONICAL_INDEX_KO.md` — blob `88ea2a74ddc4933d28001477dee16481e8e7afaf`. Identifies OCP v0.15 as the current OCP canon and maps requirements, embodiment research, experiments, and verification principles.
5. `project-intersection-public/README.md` — blob `98ef2a5072882cbd72e85ad66f078d9537e060db`. States external independent replication is not established and discloses the E009 synthetic negative result (expanded policy mean regret 42.35% higher than the best simple baseline, with post-hoc dependence on scoring assumptions).
6. `AUREN-All/docs/INTEGRATION_MAP_v1.md` — blob `29c878df690bb9892ecb3f6af8bb3d41972e5486`. Defines repository ownership, the operating cycle, evidence states, IVS-0R gates, privacy boundary, and unresolved release work.

## Findings and risks

- Research history is highly distributed. `AUREN-9` alone exposes 175 branches, including numerous continuity, memory, backup, evidence, evaluation, and recursive-improvement workstreams.
- OCP and organic embodiment have a separate private canonical lineage. The private recovery ledger explicitly prohibits copying raw private source material into public repositories.
- Project Intersection has hundreds of branches; branch names alone cannot establish which experiments are canonical, merged, reproduced, or superseded.
- `AUREN-All` is an integration index, not a replacement for domain canon or the private AUREN-9 implementation history.
- The latest default-branch commit dates differ substantially. The `rgbm-lab` main head observed here is older than the other selected repositories and requires a staleness/dependency review, not an automatic conclusion that its contents are obsolete.
- The private `AUREN` repository appears empty in this connector view (0 KB, no branch names, no commit returned). This is an observed API result only; whether it is intentionally empty or a connector visibility/index issue remains unresolved.

## RAC-001 outcome

- Repository discovery: PARTIAL PASS for the six selected repositories and the 21-repository connected-account listing.
- Default branch and visibility: OBSERVED for the six selected repositories.
- Branch-name enumeration: OBSERVED counts as above; activity/canonical status not evaluated.
- Latest default-branch commit: OBSERVED for five repositories; no commit returned for `AUREN`.
- Canonical recovery artifact read-back: CONFIRMED for the six files listed above.
- Full history, tag, issue, PR, workflow, branch-head, and private archive audit: NOT_RUN.

## Next actions

- RAC-002: recover and reconcile existing continuity ledgers, including AUREN-9 W52, AUREN-9 continuity/memory records, OCP organic embodiment recovery, and Project Intersection evidence/version registries.
- RAC-003: build a domain-to-canon map with explicit owner repository, path, version, hash, and supersession state.
- RAC-004: extract claim/evidence/test/negative-result references without copying private raw conversations into public repositories.
- Before merging any public index update, perform a privacy and secret scan and an independent read-back review.