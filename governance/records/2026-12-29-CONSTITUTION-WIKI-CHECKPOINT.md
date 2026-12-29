# 2026-12-29 Constitution Wiki Checkpoint

## Durable checkpoint

- Repository: `gmodrasa7-rgb/AUREN-All`
- Pull request: [#22](https://github.com/gmodrasa7-rgb/AUREN-All/pull/22)
- Branch: `docs/constitution-library-registry-20261229`
- Verified implementation commit: `16c876d383ab080cc220fa9350c8e2eb67905d6a`
- PR state at checkpoint: OPEN / DRAFT / NOT MERGED
- This checkpoint is a preservation record, not an approval or merge authorization.

## Verified implementation snapshot

- 54 v4.0-DRAFT article knowledge objects.
- 28 CF4 source-backed falsification scenarios and failure signals.
- 20 CF3 historical test specifications from v3.0-DRAFT.
- 20 CF2 historical test specifications from v2.0-DRAFT.
- 44/54 v4 articles have proposed CF4 links; 10 have no direct CF4 link.
- Search index: 54 articles + 28 CF4 + 40 historical tests = 122 entries.
- v2/v3 historical tests remain NOT_RUN; provisional article mappings are PROPOSED_REVIEW_REQUIRED.
- All v4 CF4 tests remain NOT_RUN.
- Proposed CF4 mappings remain PROPOSED_REVIEW_REQUIRED.
- No empirical or normative validity claim is made.

## CI receipts for implementation commit

- Core tests: [run 52528665528](https://github.com/gmodrasa7-rgb/AUREN-All/actions/runs/52528665528), 22 tests passed.
- Wiki preview build: [run 52528665415](https://github.com/gmodrasa7-rgb/AUREN-All/actions/runs/52528665415), completed successfully.
- Preview artifact: `auren-constitution-wiki-preview`
- Artifact size: 189,915 bytes.
- Artifact SHA-256: `2de0d573bf84fc38984fb0ad3bd1acf395153c7f87436d3cfa03271220feaeff`
- Artifact expiry: 2027-01-12T13:16:17Z.

## Source lineage

- v2.0-DRAFT: PR #12, 34 articles, CF2-01..20, draft PR not merged.
- v3.0-DRAFT: PR #17, 43 articles, CF3-01..20, draft PR not merged.
- v4.0-DRAFT: PR #18 source; PR #20 main publication, 54 articles, CF4-01..28. Main publication does not change the document's DRAFT normative status.
- Original source commits, blob hashes, paths and test source-line references are retained in `knowledge/constitution/ocp-nes-v4-articles.json`.

## Additional preservation update (2026-12-29)

- Historical crosswalk proposal added in commit `9a19e9f1ea5dfe59f6adf918f1e9ed1965e7376d`.
- File: `knowledge/constitution/HISTORICAL_TEST_CROSSWALK_CF2_CF3_TO_V4_PROPOSAL.md`.
- Contains provisional mappings for CF2-01..20 and CF3-01..20 to v4 article IDs, with rationale and original source commit/blob/line references.
- All mappings remain PROPOSED_REVIEW_REQUIRED; all historical tests remain NOT_RUN. The proposal is not yet integrated into the machine-readable JSON index or wiki links.
- Commit read-back verified; no push-triggered workflow run was returned for this commit at the time of checkpoint update.

## Remaining work

1. Independently review CF4 proposed article mappings, especially the 10 articles without direct links.
2. Map CF2/CF3 tests to v4 only after semantic lineage review; do not auto-map by numbering.
3. Attach primary sources, competing hypotheses, counterexamples and verification conditions to each relevant article.
4. Execute CF2/CF3/CF4 tests and preserve NOT_RUN/INDETERMINATE/FAIL/PASS distinctions.
5. Review article-level semantic changes across v2/v3/v4, including split/merge/deletion lineage.
6. Conduct cross-repository consistency review with Project Intersection and private OCP sources without publishing private material.
7. Measure retrieval time, retrieval success and canonical-version confusion with human users.

## Preservation boundary

Original constitution Markdown files were not edited by the knowledge-index build. The generated site is a derived, rebuildable view. No Pages deployment or PR merge is authorized by this checkpoint.


## Historical crosswalk integration update (2026-12-29)

- Proposal: `knowledge/constitution/HISTORICAL_TEST_CROSSWALK_CF2_CF3_TO_V4_PROPOSAL.md`.
- JSON index now contains 40 historical tests, 128 proposed article links (CF2: 57; CF3: 71), and reverse links on 43 of 54 v4 articles.
- All 40 historical test mappings remain `PROPOSED_REVIEW_REQUIRED`; execution remains `NOT_RUN`; independent review status remains `NOT_INDEPENDENTLY_REVIEWED`.
- Validator now checks historical test IDs, provisional status, known article IDs, and bidirectional article/test links.
- Wiki builder now renders historical links on article pages and on the historical test register.
- Test fixture expanded to cover reverse-link integrity and prevention of status promotion.
- Latest code commit at checkpoint update: `77b09c655a54c9af16258d968ce6271756d764c3` (rendering fix). CI result not yet retrieved.


## Article lineage analysis update (2026-12-29)

- Added `knowledge/constitution/OCP_NES_ARTICLE_LINEAGE_V2_V3_V4_ANALYSIS_PROPOSAL.md`.
- Compared all 34 v2, 43 v3, and 54 v4 article bodies at immutable source commits.
- Retrieval method: NFKC-normalized character-bigram Jaccard similarity over title+body. This is candidate retrieval only, not semantic validation.
- v2→v3: 7/34 top matches >=0.400; 19/34 >=0.200; 15/34 <0.200.
- v3→v4: 23/43 top matches >=0.800; 31/43 >=0.500; 8/43 <0.300.
- Reverse comparison: 17/54 v4 articles have top v3 similarity <0.200; candidates are not confirmed new articles.
- No predecessor/successor relationships were promoted. Split/merge/deletion/continuity remain NOT_REVIEWED.
- JSON index records method and counts with status PROPOSED_REVIEW_REQUIRED.


## Foundational evidence candidate update (2026-12-29)

- Added `knowledge/constitution/OCP_NES_EVIDENCE_CANDIDATES_FOUNDATIONS_20261229.md`.
- Registered five sources: UNESCO AI Ethics Recommendation (2021), OECD AI Principles (2024 update), NIST AI RMF 1.0 (2023), Long et al. Taking AI Welfare Seriously (2024), and Peter Millican (2024) counterargument abstract.
- Added candidate IDs to nine article objects: A03, A04, A07, A08, A09, A11, A13, A14, A50.
- Candidates remain EVIDENCE_CANDIDATES_NOT_ASSESSED. No evidence_refs or VERIFIED status was promoted.
- Explicitly recorded the human-centered scope limitation and competing hypotheses concerning AI moral status, agency, consent, privacy, and creator diversity.
- Builder validates candidate source IDs and prevents candidate-only links from promoting evidence_status.
- Added tests for evidence-status promotion and source-register integrity.


## Creative foundation evidence update (2026-12-29)

- Added `knowledge/constitution/OCP_NES_CREATIVE_FOUNDATION_EVIDENCE_20261229.md`.
- Registered eight additional sources: Peukert et al. (Unsplash natural-experiment design), Kyi et al. (CHI 2025 interviews), UNESCO 2026 cultural policy report, UNESCO independent expert group report (2025), UNESCO civil-society pre-recommendations (2025), EU AI Act GPAI obligations, Gao et al. (game-theoretic data-market model), and Katsamakas & Sanchez-Cartas (platform-market model).
- Evidence candidates now cover 13 sources and 12 article objects, including A13, A17, A30, A50 and A53.
- Key empirical finding is bounded: in one Unsplash setting, the treated creator group showed higher platform exit and slower uploads, with changes in variety/novelty. It is not universal proof that all AI training depletes all creative ecosystems.
- Counter-hypotheses recorded: AI may increase productivity and new demand; compensation/data markets may align incentives; consent/credit/compensation mechanisms can have mixed effects; access restrictions may entrench incumbents.
- UNESCO 2026 revenue-loss figures are labeled projections, not observed realized losses.
- EU AI Act training-content summary/copyright-policy duties are described as EU GPAI-provider obligations, not universal per-work consent or remuneration rights.
- All candidates remain NOT_ASSESSED; no evidence_refs or VERIFIED status was promoted.
