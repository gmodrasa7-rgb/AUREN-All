# RAC-002 Research Continuity Reconciliation — 2026-12-30

- Status: PARTIAL PASS (targeted repository read-back; not an exhaustive archive audit)
- Scope: reconcile existing continuity, memory, OCP recovery, and Project Intersection evidence entrypoints.
- Publication class: public-safe metadata and findings only.
- Privacy boundary: no private conversation text, family/personal data, private qrels, credentials, private database content, or raw private recovery records are reproduced here.

## 1. Reconciled canonical ownership

| Domain | Canonical owner / entrypoint | Observed state | Boundary |
|---|---|---|---|
| AUREN execution, continuity, evidence, memory implementation | `AUREN-9`; research continuity and IVS-0R records | Active source repository; continuity contracts and memory evaluation documents present | Do not create a competing task, memory, or audit subsystem |
| OCP / organic embodiment research | Private `rgbm-lab-improvements`; `CANONICAL_INDEX_KO.md`; OCP v0.15 Korean canonical file | Domain manifest identifies OCP canonical role; v0.15 is the last recorded OCP canonical upgrade (2026-09-23) | Private research remains private; public index may expose only reviewed metadata |
| Project Intersection / ICM / RGBM research | `project-intersection-public`; README, research overview, public evidence index, research TOC, experiment records | Public research and experiment tree present; README preserves negative and incomplete evidence | Project-specific hypotheses and conclusions remain owned by this domain |
| Public architecture and integration summaries | `AUREN-All`; `docs/INTEGRATION_MAP_v1.md` | Public integration baseline | Index only; not a replacement for domain canon |

The ownership map agrees with the AUREN-9 living continuity note and the AUREN-All integration map. Reuse source records across domains, but do not merge their interpretations or canonical conclusions.

## 2. Existing continuity records recovered

| Record | Source identity | Reconciliation result |
|---|---|---|
| Weekly synthesis 2026-W52 | `AUREN-9/research/weekly/2026-W52_RESEARCH_SYNTHESIS.md`; blob `a9df3e48ff7775224c277d84b7e6837f3782b62e` | Curated 2026-12-20..27 synthesis; explicitly non-exhaustive. It is an index, not a replacement for source records. |
| IVS-0R audit addendum 2026-W52 | `AUREN-9/research/weekly/2026-W52_IVS-0R_AUDIT_ADDENDUM.md`; blob `e2d10082ff039517f8584ddd016d70639dad462d` | Overall verdict INDETERMINATE. Canonical and failure recovery PARTIAL. Full export audit and local SQLite audit NOT_RUN. |
| Living research continuity and evidence surveillance v1.0 | `AUREN-9/research/LIVING_RESEARCH_CONTINUITY_AND_EVIDENCE_SURVEILLANCE_v1_0_2026-12-20.md`; blob `f1af1a74f5ea139aa7a5483f5233ae22895f8a4c` | Operating design, not an automated service. Explicitly assigns AUREN-9, OCP, Project Intersection, and AUREN-All distinct ownership and publication boundaries. |
| Real conversation memory evaluation v1 | `AUREN-9/research/REAL_CONVERSATION_MEMORY_EVALUATION_v1.md`; blob `85c54126467a1eb1c8ee3fd67ad5b540bc10993f` | Existing SQLite FTS5 retrieval evaluation against private labelled qrels; metrics include Hit@k, precision, recall, MRR, nDCG, category breakdown, syntax errors, and latency. Private dataset must remain outside Git. |
| Conversation continuity gate PR #127 | [PR #127](https://github.com/gmodrasa7-rgb/AUREN-9/pull/127) | OPEN / DRAFT / UNMERGED at read-back. Adds a pre-answer recovery and response-audit contract plus six regression tests. Tests validate written clauses, not model behaviour. Runtime integration and held-out evaluation remain outstanding. |
| Agentic memory benchmark update PR #148 | [PR #148](https://github.com/gmodrasa7-rgb/AUREN-9/pull/148) | OPEN / DRAFT / UNMERGED at read-back. Literature update adds agentic/continual-memory evaluation dimensions. It explicitly does not claim AUREN benchmark execution or performance improvement. |
| OCP historical recovery ledger v0.2 | Private source metadata: `rgbm-lab-improvements/archive/recovery_sources/ORGANIC_EMBODIMENT_CONVERSATION_RECOVERY_v0_2_2026-12-19_KO.md`; blob `2e7aa288f280dad8ec438a98620e964c4c9456bd` | RECOVERY / INTEGRATION / OPEN. It preserves historical lineage and explicitly says the 2025 and 2026-01..07 originals are NOT RECOVERED. |
| OCP canonical index and manifest | Private source metadata: `rgbm-lab-improvements/CANONICAL_INDEX_KO.md` blob `88ea2a74ddc4933d28001477dee16481e8e7afaf`; `manifest.json` blob `9decda76ad84d72c1042cc53e9f27fab7933a43d` | Manifest identifies OCP v0.15 Korean as canonical file and records 2026-09-23 as last OCP canonical upgrade. Recovery archives do not supersede canon. |
| Project Intersection public evidence and continuity structures | `project-intersection-public/continuity/`, `evidence/`, `evaluation/`, `experiments/`, `benchmarks/` | Directory structures and records were observed. This pass did not exhaustively audit every nested file or experiment. |

## 3. Material corrections and conflicts

1. **W52 synthesis is not exhaustive.** Its own scope says it is a curated synthesis. The W52 audit addendum explicitly records material omissions, including continuity/memory research and earlier work. Do not use the synthesis alone as the continuity source of truth.
2. **PR state is not implementation state.** PR #127 and #148 remain draft/unmerged. Their content is recoverable as proposals and tests, not evidence of merged runtime behaviour.
3. **Contract tests are not behaviour benchmarks.** PR #127's six tests protect required text clauses. They do not demonstrate that a model actually retrieves prior context, preserves identity/commitments, or completes actions more reliably.
4. **Memory recall is not downstream task competence.** The current FTS5 evaluation is retrieval-oriented. PR #148 proposes measuring action-conditioned memory, temporal invalidation, transfer, and contamination, but those proposed evaluations are not yet run.
5. **OCP recovery material is not OCP canon.** The private recovery ledger marks itself RECOVERY / INTEGRATION / OPEN. OCP v0.15 and the canonical index/manifest remain the domain's canonical starting point. The historical recovery gaps remain open.
6. **Project Intersection retains contrary evidence.** Its public README reports that independent external replication is not established; E009 is an internal synthetic negative result with 42.35% higher mean regret than the best simple baseline and 3/4 preregistered criteria failed. E008 has no completed main policy comparison. These are not field estimates or proof of a universal social law.
7. **Repository scale is not research completeness.** Branch counts and the existence of many directories do not establish active status, canonical status, independent replication, or successful recovery.

## 4. Evidence and dependency graph

- AUREN-9 operating contract / IVS-0R standard
  -> continuity and evidence surveillance operating design
  -> W52 synthesis + W52 audit addendum
  -> PR #127 continuity contract (draft; text-level regression only)
  -> PR #148 memory-evaluation literature update (draft; no AUREN run)
  -> existing SQLite FTS5 memory evaluator (private qrels; no result set retrieved in this pass).

- OCP canonical manifest + `CANONICAL_INDEX_KO.md`
  -> OCP v0.15 canonical documents
  -> historical recovery ledger and archived source lineage (non-canonical)
  -> outstanding original-source recovery for 2025 and 2026-01..07.

- Project Intersection README / research overview / public evidence index
  -> experiment-specific records and benchmarks
  -> E008 incomplete main comparison; E009 negative synthetic result
  -> external independent replication remains unestablished.

- AUREN-All integration map
  -> cross-domain ownership, evidence vocabulary, privacy boundary, and release gates
  -> RAC-001 inventory and this RAC-002 reconciliation record.

## 5. RAC-002 status

| Acceptance item | Result |
|---|---|
| Locate existing AUREN continuity records | CONFIRMED for the targeted records listed above |
| Recover continuity/memory PR state | CONFIRMED: #127 and #148 OPEN / DRAFT / UNMERGED at read-back |
| Identify OCP canonical boundary | CONFIRMED from private domain manifest/index metadata; raw private content not copied |
| Identify Project Intersection continuity/evidence/experiment structures | PARTIAL: top-level structures and key README evidence states observed |
| Preserve negative and incomplete evidence | CONFIRMED for E008/E009 and W52 audit limitations |
| Resolve all historical source gaps | NOT_RUN / OPEN; 2025 and 2026-01..07 OCP originals remain NOT_RECOVERED in the source ledger |
| Full private archive, all branch, all experiment, and SQLite qrels audit | NOT_RUN |
| Independent verifier identity | NOT_RUN; read-back was performed through the connected GitHub tool in this execution session |

**Overall RAC-002 verdict: PARTIAL PASS.** The main continuity entrypoints and ownership boundaries are reconciled. Exhaustive recovery, private archive validation, runtime memory evaluation, and independent replication are not established.

## 6. Next smallest verifiable actions

1. RAC-003: create the domain-to-canon map using the ownership boundaries above; include canonical path, version, blob hash, status, and supersession relation.
2. RAC-004: extract atomic claim/evidence/test/negative-result references from public-safe sources, retaining E008/E009 and all NOT_RUN states.
3. Separately inspect PR #127/#148 diffs and their current CI/review state before any promotion; do not merge automatically.
4. Keep private qrels, conversation exports, and OCP raw recovery sources private. Only publish reviewed aggregates and hashes.
5. Do not claim continuity or memory capability improvement until a locked, held-out task set measures retrieval precision/recall, downstream task success, temporal correction, transfer, contamination, and handoff loss.

---
This record is an index/reconciliation artifact. It does not supersede any domain canonical document, merge any pull request, execute the private memory evaluator, or establish external replication.
