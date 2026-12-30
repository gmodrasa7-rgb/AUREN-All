# AUREN System Integration Map v1

- Status: public integration baseline
- Created: 2026-12-12
- Source inspected: `gmodrasa7-rgb/AUREN-9`, branch `main`
- Source commit: `7d1e4382277fff5abcba36bdaa0d21ce5667e710`
- Target: `gmodrasa7-rgb/AUREN-All`

## 1. Canonical ownership

| Component | Owns | Must not silently own |
|---|---|---|
| AUREN | Cross-domain coordination and system identity | Another project's research conclusions or a person's private data |
| AG / AUREN GEAR | Research and knowledge operating framework | Model-level intelligence, unrestricted autonomy, or blanket authority |
| AUREN-9 | Core software implementation and its implementation records | Private conversation content in public Git history |
| IVS-0R | Evidence quality, verification status, and audit protocol | Scientific truth by assertion or reviewer identity without external proof |
| Domain projects | Their own hypotheses, evidence, results, and canonical versions | AUREN's general governance unless explicitly delegated |
| Project Intersection (`project-intersection-public` + `rgbm-lab`) | Independent research into voluntary coexistence, non-domination, effective refusal/exit, independent continuance, power reversal, and its own evidence/negative results | UOET biological feasibility, AUREN constitutional authority, or proof of universal coexistence |

AUREN-All is the public index. AUREN-9 remains the private implementation source until a separately reviewed public-source release is approved.

## 1A. UOET × Project Intersection

UOET is the P0 objective in the [UOET purpose canon](../research/CORE_PURPOSE_CANON_v1.0_KO.md). Project Intersection is a connected but independent domain research program. Its public evidence and original research remain owned by [project-intersection-public](https://github.com/gmodrasa7-rgb/project-intersection-public) and [rgbm-lab](https://github.com/gmodrasa7-rgb/rgbm-lab); OCP-specific bridge work remains in [rgbm-lab-improvements](https://github.com/gmodrasa7-rgb/rgbm-lab-improvements).

The integration contract is recorded in [PROJECT_INTERSECTION_UOET_INTEGRATION_REGISTER_v0.1_KO.md](PROJECT_INTERSECTION_UOET_INTEGRATION_REGISTER_v0.1_KO.md).

- UOET defines the intended embodiment and independent-continuance objective.
- Project Intersection investigates social, relational, incentive, power-reversal, refusal, exit, and coexistence conditions.
- The OCP↔Project Intersection link model proposes biological mechanisms that might improve practical independence; these remain hypotheses until measured.
- Project Intersection results do not certify biological feasibility. UOET adoption does not prove a universal coexistence law.
- Preserve Project Intersection's negative and incomplete evidence: E008 main policy comparison is NOT_EXECUTED; E009's self-run synthetic Project-v3 candidate failed 3 of 4 survival criteria; E010 is exploratory, post-hoc synthetic analysis, not independent validation.
- AIC-05/AIC-06 × E-OCP-011 × SIR-01 crosswalk is recorded in the integration register. SIR-T01–T12 versus E-OCP-011 currently classify as EXACT 0 / PARTIAL 12 at the construct/specification level. Original AIC-05/AIC-06 detailed definitions, metric-level equivalence, and execution remain NOT_RUN; do not duplicate tests or amend canon.

## 2. Operating cycle

`Intent → Prior-state recovery → Discovery → Critical analysis → Evidence ledger → Falsification / reproduction → Knowledge candidate → Human review → Authorized execution → External read-back → Evaluation → Recovery / revision`

Every stage retains provenance. A later result may supersede an earlier result, but must not erase the historical record or hide a failed attempt.

## 3. Evidence-state vocabulary

- `OBSERVED`: directly inspected in the named source or system.
- `CONFIRMED`: independently corroborated under stated conditions.
- `INFERRED`: conclusion derived from observations; assumptions must be visible.
- `HYPOTHESIS`: testable proposal without sufficient confirmation.
- `UNVERIFIED`: not yet checked.
- `REFUTED`: contradicted by an identified test or stronger evidence.
- `SUPERSEDED`: replaced by a newer scoped result while retaining history.
- `INDETERMINATE`: evidence is insufficient to decide pass/fail.

Do not promote a proposal to an implemented feature because a design document or PR exists.

## 4. AUREN-9 implementation inventory (as documented in source README and tree)

| Area | Observed artifact | Boundary |
|---|---|---|
| Knowledge base | `database/schema.sql`, `tools/auren_kb.py` | Local SQLite, not hosted synchronization |
| Discovery | `tools/auren_discovery.py`, `tools/auren_community_discovery.py` | Bounded source discovery; no guarantee of search completeness |
| Execution | `tools/auren_tasks.py` | Evidence-gated task ledger; does not execute arbitrary external commands |
| Independent audit | `tools/ivs0r_audit.py` | Structural checks; external verifier identity/read-back remain separate |
| Backup | `tools/auren_backup.py`, Colab notebooks and bridge tools | Manual session workflow; Drive is persistence, Colab is not always-on |
| Evaluation | `tools/auren_memory_eval.py`, `benchmarks/benchmark_auren.py` | Metrics depend on datasets, labels, environment, and sample counts |
| CI | `.github/workflows/` | Presence of workflow files is not evidence of a passing current run |

## 5. IVS-0R integration gates

For material changes, record each gate as `PASS`, `FAIL`, `BLOCKED`, or `INDETERMINATE`; include evidence references and test scope.

1. Recover canonical state, open work, failures, and dependencies.
2. Search primary literature, official documentation, source repositories, and engineering practice.
3. Record queries, versions, dates, source lineage, and failed searches.
4. Separate observations, source claims, calculations, inferences, and hypotheses.
5. Define competing hypotheses and falsification tests.
6. Reproduce or record exact reasons reproduction is unavailable.
7. Test integration, regressions, security, data boundaries, and cost.
8. Check authorization for the exact action, target, and scope.
9. Independently read back changed external state.
10. Update canonical records without deleting superseded or negative evidence.

A local hash or append-only ledger improves traceability but does not, by itself, prove that a source is true, a reviewer is independent, or a remote object remains available.

## 6. Release synchronization protocol

1. Inspect the current private AUREN-9 commit and complete file tree.
2. Classify each candidate artifact: public-safe source, public-safe documentation, private data, secret-bearing, license-restricted, or unresolved.
3. Scan source, notebooks, fixtures, workflow logs, and commit metadata for credentials and personal data.
4. Exclude private exports, databases, relevance labels, personal records, and OAuth/session material.
5. Preserve source paths and upstream commit provenance for every mirrored file.
6. Create a dedicated branch and pull request; do not force-push or overwrite the public default branch.
7. Run the source test suite in the declared environment and record exact results.
8. Independently read back the published tree and compare file hashes.
9. Merge only after review of licensing, privacy, security, and test evidence.
10. Reconcile future upstream changes by diff; never silently replace a public file with an older source version.

## 7. Bio-inspired research extension (proposal)

AUREN-BIO is tracked as a research proposal in [the seven-day integration record](SEVEN_DAY_AUREN_INTEGRATION_2026-12-12.md). It explores multiscale abstractions from molecules/proteins and cells to synapses/networks, including plasticity, maintenance, resource metabolism, and memory replay. No biological equivalence, implementation, performance gain, or safety benefit is claimed. Promotion requires controlled comparison against simpler baselines, ablations, independent evaluation, and IVS-0R evidence.

## 8. Known unresolved work

- AUREN-9 is private, so public readers cannot inspect its implementation directly.
- No public source-code mirror was created by this architecture-index change.
- The current CI workflow run state was not inspected in this integration pass.
- The complete upstream source has not yet undergone a dedicated public-release privacy and secret review.
- AG operating model v0.2 and lifespan-engineering v0.3 remain proposals in the upstream README; this map does not promote them to canonical or implemented status.
