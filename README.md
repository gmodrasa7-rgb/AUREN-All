# AUREN — Integrated System

**AUREN-All** is the public integration index and governance entry point for the AUREN ecosystem.

AUREN is a long-running research, knowledge, and assistance system. Its design connects discovery, evidence-grounded research, memory stewardship, authorized execution, independent verification, recovery, and measured improvement.

## System map

| Layer | Responsibility | Current source / status |
|---|---|---|
| AUREN | Integrated system identity and cross-project coordination | System-level architecture |
| AG (AUREN GEAR) | Research, discovery, evidence, knowledge, execution, and evolution framework | Initial definition recorded; later operating model remains a proposal |
| AUREN-9 | Core implementation: SQLite knowledge base, discovery, execution ledger, backup/restore, evaluation, CI | Private implementation repository; latest inspected source commit: `7d1e4382277fff5abcba36bdaa0d21ce5667e710` |
| IVS-0R | Evidence and outcome verification protocol | Audit CLI and verification documentation exist; external identity and remote-state authentication remain outside the local auditor |
| Independent projects | Domain research with their own goals and canonical records | Remain independently governed; AUREN does not silently take ownership |

## Implemented in AUREN-9 (source snapshot inspected 2026-12-12)

- SQLite knowledge base with provenance, atomic claims, evidence relations, five memory classes, discovery candidates, adjudication records, and FTS5 search.
- Local Python tools for knowledge operations, bounded discovery, backup/restore verification, task lifecycle, and memory-retrieval evaluation.
- Evidence-gated execution ledger with idempotency, append-only events, receipts, and explicit blocked/failed states.
- GitHub Actions workflows for unit tests, compilation, discovery, and performance baselines.
- Android-compatible manual Google Colab / Drive backup workflows; these are not always-on synchronization.
- IVS-0R structural audit with explicit `FAIL` and `INDETERMINATE` outcomes.

These are repository-documented capabilities, not a claim that every end-to-end capability has been independently re-executed in this public integration PR.

## Not to be represented as implemented

- Always-running autonomous agent or automatic external-system repair.
- Automatic ChatGPT conversation synchronization or hosted/shared database.
- Automatic GPT/LLM claim extraction or semantic truth verification.
- Continuous autonomous learning or model-weight modification.
- AG operating model v0.2 and lifespan-engineering proposal v0.3: research proposals, not canonical implemented capabilities.

## Architecture and governance

- [System integration map](docs/INTEGRATION_MAP_v1.md)
- [AG initial definition](governance/AG_INITIAL_DEFINITION_v0.1.md)
- [AG operating principles](governance/AG_CONSTITUTION_v1.md)
- [Publication and privacy boundary](governance/PUBLICATION_BOUNDARY_v1.md)

## Source of truth and publication boundary

The AUREN-9 implementation repository is private: https://github.com/gmodrasa7-rgb/AUREN-9  
AUREN-All is the public architecture/governance entry point. It does not imply that private implementation code or private datasets have been mirrored here.

Never publish conversation exports, private relevance labels, live SQLite databases, family/health/financial records, credentials, tokens, OAuth material, or private Drive identifiers. Publish implementation artifacts only after an explicit scope and secret/data scan.

## Evidence status

- Source repository metadata, default branch, tree, README, AGENTS.md, and latest commit were inspected on 2026-12-12.
- Latest observed AUREN-9 commit: `7d1e4382277fff5abcba36bdaa0d21ce5667e710`.
- AUREN-All initially contained only its Unlicense file and an 11-byte README.
- This integration index does not certify the latest source repository's CI as passing; workflow runs and test results must be checked separately.

See the integration map for ownership, state definitions, and the next synchronization gates.
