# RAC-003 Domain-to-Canonical Map — 2026-12-30

- Status: PARTIAL PASS — targeted main-branch source verification; not an exhaustive repository/path census.
- Parent work: RAC-001 repository inventory; RAC-002 research continuity reconciliation.
- Publication: public-safe navigation metadata and conflict findings only.
- No domain source document was edited. No canonical version was promoted.
- No private conversation, personal data, private qrels, credentials, or raw private archive content is copied here.

## 1. Canonical ownership map

| Domain / layer | Canonical owner | Verified entrypoint | Version / identity | Language rule | Role of other repositories |
|---|---|---|---|---|---|
| RGBM / Project Intersection parent research | `gmodrasa7-rgb/rgbm-lab` (private) | `README_KO.md`; L0 `TOP_PRIORITY_RGBM_ICM_UPWARD_GRAPH_v0_1_KO.md`; `CANONICAL_REPOSITORIES_KO.md` | L0 document v0.1, dated 2026-09-23; README research preamble v1.3 | Legacy parent-research policy is Korean Original 1. New human-readable research publications follow policy v0.3: English Original 1 + full Korean Original 2; do not retroactively rewrite older artifacts. | `project-intersection-public` is an approved public evidence/review/replication interface, not the private parent-canon owner. |
| OCP / organic continuity platform | `gmodrasa7-rgb/rgbm-lab-improvements` (private) | `CANONICAL_INDEX_KO.md`; `manifest.json`; `DOMAIN_MANIFEST.json`; `OCP_v0_15_KO.md` | OCP v0.15, dated 2026-09-23; Korean canonical file and English companion | OCP's own manifest/index: Korean Primary Original, English Secondary Original; Korean governs semantic divergence. Do not apply RGBM v0.3 publication policy retroactively to OCP v0.15. | Parent research is `rgbm-lab`; OCP-specific claims cannot override parent research without explicit cross-repository promotion. |
| AUREN research/knowledge implementation | `gmodrasa7-rgb/AUREN-9` (public implementation repository) | `README.md`; existing governance, schema, research and IVS-0R records | AUREN-9 implementation substrate; no single scientific domain version | Per artifact; AUREN does not impose a language policy on domain science. | Supports domain research but must not become a competing canonical owner for RGBM or OCP conclusions. |
| IVS-0R / evidence and outcome verification | Cross-cutting protocol; implementation and source records primarily in AUREN-9, with domain-specific gates in each project | AUREN-9 evidence-state vocabulary and IVS-0R records; AUREN-All integration map is a public pointer | No single domain-science version assigned in this pass | Per source artifact | AUREN-All documents governance/integration pointers; it does not own scientific truth or replace project-level verification. |
| Public evidence, external review and replication interface | `gmodrasa7-rgb/project-intersection-public` (public) | `START_HERE_KO.md`; `README.md`; `research/PUBLIC_EVIDENCE_INDEX_KO.md`; `navigation/RESEARCH_VERSIONS_EN_KO.md`; `RESEARCH_STATUS_POLICY.md` | Research-version registry snapshot v0.2.1 dated 2026-10-21; evidence/status records are individually versioned | Current public research policy uses paired English Original 1 / Korean Original 2 for new human-readable research; older documents retain their own historical policy and status | Approved public derivatives, evidence, benchmarks and review material only; not a second full canonical store. |
| Cross-repository navigation / continuity | `gmodrasa7-rgb/AUREN-All` (public) | `docs/INTEGRATION_MAP_v1.md`; RAC-001/002/003 | Integration map v1; RAC records dated 2026-12-30 | Korean-first working documentation unless a specific paired publication rule applies | Index and governance layer only. Links to domain-owned sources; must not copy or silently supersede them. |

## 2. Verified source identities (Git blob SHA)

These hashes identify the exact main-branch file bytes returned during this audit. They are Git blob identities, not SHA-256 checksums of a separately exported archive.

| Repository / path | Version or role | Blob SHA |
|---|---|---|
| `rgbm-lab/README.md` | Current convenience entrypoint; identifies v0.3 language policy | `c246b7da6c1824be7393f5ba0bc615358586f884` |
| `rgbm-lab/README_KO.md` | Korean research preamble / reading entrypoint | `85c0e950536a3ecf24ca2935053dc773a1eebad7` |
| `rgbm-lab/TOP_PRIORITY_RGBM_ICM_UPWARD_GRAPH_v0_1_KO.md` | L0 top-priority research criterion | `514c654ba1103938a93322faa266c88cd7d48204` |
| `rgbm-lab/CANONICAL_REPOSITORIES_KO.md` | Repository ownership map; contains stale language-policy references | `0bacc827175d22a3390d35ae33cc3cc39209ef20` |
| `rgbm-lab/governance/CANONICAL_LANGUAGE_POLICY_v0_3_KO.md` | Current future-publication language policy | `c80755a79a0c2e9809c1a6aa16274f4442bc3973` |
| `rgbm-lab/docs/index/CROSS_REPOSITORY_PORTAL_2026-10-10_KO.md` | Historical cross-repository portal snapshot | `74766d53a3618dc55c414b433f605daa0b6aa02b` |
| `rgbm-lab/theory/FINAL_PURPOSE_AND_INVARIANTS_v0_9_KO.md` | Compatibility pointer, not confirmed as current parent canon | `a1bf6606516c8206d56c96d76ac20895025631fe` |
| `rgbm-lab/theory/FINAL_PURPOSE_AND_INVARIANTS_v0_9_EN.md` | Explicitly SUPERSEDED / provenance pointer / not current canon | `c17c56e72ff924a65425fb41bf0bb1197aca1204` |
| `rgbm-lab-improvements/DOMAIN_MANIFEST.json` | Declares OCP canonical role and boundary | `997ba43d563b716aa44257d956ce9e2e0720d40a` |
| `rgbm-lab-improvements/manifest.json` | OCP v0.15 manifest | `9decda76ad84d72c1042cc53e9f27fab7933a43d` |
| `rgbm-lab-improvements/CANONICAL_INDEX_KO.md` | OCP canonical index | `88ea2a74ddc4933d28001477dee16481e8e7afaf` |
| `rgbm-lab-improvements/OCP_v0_15_KO.md` | OCP v0.15 Korean canonical file | `f8665d04e86920fb93ee4e885dc49deb37bb68e8` |
| `rgbm-lab-improvements/OCP_v0_15_EN.md` | OCP v0.15 English companion | `e8db43dcb35dc45cf444d41b05b183a4e3aa0293` |
| `AUREN-9/README.md` | Implementation boundary | `062edd82a7996e6a0b6dffcaa5ab4ff0d880b735` |
| `AUREN-9/research/LIVING_RESEARCH_CONTINUITY_AND_EVIDENCE_SURVEILLANCE_v1_0_2026-12-20.md` | Cross-domain operating design, not automated service | `f1af1a74f5ea139aa7a5483f5233ae22895f8a4c` |
| `AUREN-All/docs/INTEGRATION_MAP_v1.md` | Public integration baseline | `29c878df690bb9892ecb3f6af8bb3d41972e5486` |
| `project-intersection-public/README.md` | Public project/evidence entrypoint | `98ef2a5072882cbd72e85ad66f078d9537e060db` |
| `project-intersection-public/navigation/RESEARCH_VERSIONS_EN_KO.md` | Research component/version/status registry snapshot v0.2.1 | `1fd33df9c1df2f04eda65250a212fc08cc1f8c4e` |
| `project-intersection-public/research/PUBLIC_EVIDENCE_INDEX_KO.md` | Public evidence boundary and negative-result index | `e9b5bfafe3ff8c6ab402eecdf2ec976915e56a21` |
| `project-intersection-public/RESEARCH_STATUS_POLICY.md` | Public research-status interface | `e99419192c4a0e406bacde0ded39dec2098d987a` |

## 3. Conflicts, stale pointers, and required handling

### C-001 — Public Project Intersection repository mistaken for canonical owner

- **Conflict:** Some continuity summaries and casual repository naming can imply `project-intersection-public` is the parent research canon.
- **Direct evidence:** `rgbm-lab/CANONICAL_REPOSITORIES_KO.md` assigns Project Intersection / RGBM parent research to private `rgbm-lab`; the cross-repository portal explicitly assigns `project-intersection-public` to approved public evidence, external review and replication guidance.
- **Resolution:** `rgbm-lab` owns the parent research canon. `project-intersection-public` is a curated public interface/derivative. Do not copy full private canon into public.
- **Status:** RESOLVED for this map; portal itself is a dated 2026-10-10 snapshot and requires future freshness checks.

### C-002 — RGBM language-policy references are stale in the repository map

- **Conflict:** `CANONICAL_REPOSITORIES_KO.md` still describes RGBM's current language rule as Korean-only v0.2. The current `rgbm-lab/README.md` identifies v0.3 (2026-10-13) as the current policy for new human-readable research: English Original 1 followed by a complete Korean Original 2.
- **Resolution:** Apply v0.3 to new human-readable research publications. Preserve the historical v0.2 and all older documents without retroactive rewriting. `README_KO.md` remains a Korean reading entrypoint; it does not cancel the v0.3 paired-publication rule for new research.
- **Status:** CONFLICT CONFIRMED; source map requires a later separately reviewed correction. This RAC document does not edit it.

### C-003 — OCP language rule is separate from RGBM language rule

- **Conflict:** RGBM v0.3 paired-publication policy could be incorrectly applied to the older OCP v0.15 pair.
- **Direct evidence:** OCP `manifest.json` declares Korean primary and English secondary, with Korean governing semantic divergence; OCP v0.15 files identify the same pair.
- **Resolution:** Preserve OCP v0.15 as its own canonical pair and language contract. Do not translate, reorder, or promote it solely because the parent RGBM repository later changed its future-publication policy.
- **Status:** RESOLVED for routing.

### C-004 — OCP parent-invariant pointer references a superseded compatibility path

- **Conflict:** OCP `manifest.json` still points parent invariants to `rgbm-lab/theory/FINAL_PURPOSE_AND_INVARIANTS_v0_9_KO.md` and its English companion. Direct read-back shows the Korean file is now a short compatibility pointer; the English file explicitly says SUPERSEDED / PROVENANCE POINTER / NOT CURRENT CANON.
- **Resolution:** Do not treat the v0.9 paths as active parent canon. The currently identified L0 parent criterion is `rgbm-lab/TOP_PRIORITY_RGBM_ICM_UPWARD_GRAPH_v0_1_KO.md`. The complete current parent-invariant set and the intended OCP traceability target still require source-level reconciliation before changing OCP manifest or claims.
- **Status:** BLOCKED for automatic pointer replacement; exact intended parent invariant target not yet verified as a complete one-to-one replacement.

### C-005 — OCP manifest and OCP canonical index are different layers

- **Observation:** `manifest.json` declares the v0.15 canonical file, supporting-document groups, state files and previous versions. `CANONICAL_INDEX_KO.md` supplies human navigation and historical recovery links.
- **Rule:** The index is not itself a substitute for the OCP specification. A recovery archive is not a newer canonical version. A supporting design or experiment does not automatically change v0.15.
- **Status:** RESOLVED for routing.

### C-006 — Research version is not evidence status or publication status

- **Direct evidence:** Project Intersection's version registry distinguishes artifact version, merged-main/candidate PR state, scientific evidence state, and research decision state. E008 remains without a completed main-policy comparison; E009 is a negative synthetic result; external independent replication is not established.
- **Rule:** Never promote a claim because its document version increased, its PR exists, or CI passed. Keep version, publication, scientific evidence, and decision state as separate fields.
- **Status:** RESOLVED as a map invariant; individual project artifacts remain subject to their own status records.

## 4. Canonical routing rules

1. One full artifact has one canonical home. Cross-domain repositories use stable links and metadata, not duplicate full copies.
2. Parent RGBM criteria govern interpretation priority but do not make domain-specific claims empirically true.
3. OCP owns OCP-specific design and experiments. OCP claims cannot override parent research without explicit cross-repository promotion.
4. Public Project Intersection records expose only approved evidence, review, and replication materials. Public visibility is not canonical authority.
5. AUREN-9 implements research/knowledge/evidence operations; it does not own the scientific conclusion of every supported domain.
6. AUREN-All is an integration/navigation layer. It must preserve the domain owner, exact path, version, source hash, publication state, and evidence state.
7. A pointer, index, translation, summary, recovery note, experiment ID, and canonical specification are different artifact classes.
8. A higher version number, recent commit, open PR, or passing CI does not by itself supersede a domain canon.
9. If a canonical pointer cannot be resolved unambiguously, mark it BLOCKED/UNRESOLVED and retain the previous source. Do not guess a replacement.
10. Keep negative evidence, old versions, failed tests, and unresolved source gaps linked rather than overwritten.

## 5. RAC-003 acceptance status

| Acceptance criterion | Result |
|---|---|
| Identify parent RGBM canonical owner | CONFIRMED |
| Identify OCP canonical owner and v0.15 pair | CONFIRMED |
| Separate AUREN implementation from scientific canon | CONFIRMED |
| Separate public Project Intersection interface from private parent canon | CONFIRMED |
| Capture source file identities / blob hashes | CONFIRMED for listed files |
| Identify current RGBM language policy and stale map conflict | CONFIRMED |
| Identify OCP language boundary | CONFIRMED |
| Resolve superseded OCP parent-invariant pointer | BLOCKED; intended replacement needs full invariant traceability audit |
| Exhaustively map every domain artifact, submodule, branch, and PR | NOT_RUN |
| Independently verify every linked target and semantic pair | NOT_RUN |
| Repair stale source maps or manifests | NOT_RUN; no domain source changed |

**Overall RAC-003 verdict: PARTIAL PASS.** Canonical ownership is clear for the main domains, but one material parent-invariant pointer and one stale RGBM language-policy map remain unresolved for source-level repair.

## 6. Next action

RAC-004 should extract atomic claim → source → evidence → test → result → negative-result relationships from the public-safe registries and canonical indexes. Before any manifest repair, separately audit the full current RGBM invariant set and OCP's `OCP_TO_PARENT_INVARIANT_TRACEABILITY` pair; do not replace the v0.9 pointer by guesswork.

---
This is a navigation and reconciliation record, not a new scientific canon. It does not alter OCP v0.15, RGBM parent claims, language policy, experiment status, or any private source.
