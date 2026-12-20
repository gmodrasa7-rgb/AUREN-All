# AUREN — Integrated System

AUREN is an evidence-led, privacy-preserving research and capability-development system. **AUREN-All** is its public integration repository.

## Current public implementation

- [Seven-day research record (2026-12-21)](docs/WEEKLY_RESEARCH_RECORD_2026-12-21.md): recovered research from 2026-12-14 through 2026-12-21, with partial-coverage disclosure, evidence labels, COEXIST observations, high-intelligence constitution, OCP-NES, intelligence measurement, and infrastructure-economy proposals.
- [Seven-day AUREN integration record (2026-12-12)](docs/SEVEN_DAY_AUREN_INTEGRATION_2026-12-12.md): privacy-safe synthesis of recovered AUREN/AG/IVS-0R work and the bio-inspired research proposal; proposals and unverified work remain explicitly labeled.
- [Privacy-safe core v1](docs/PRIVACY_SAFE_CORE_v1.md): append-only SQLite event ledger, canonical serialization, SHA-256 hash chain, strict data minimization, and independent structural verification.
- [System integration map](docs/INTEGRATION_MAP_v1.md): component ownership, evidence states, IVS-0R gates, and synchronization protocol.
- [AG constitution](governance/AG_CONSTITUTION_v1.md): autonomy, consent, non-domination, evidence discipline, and recoverable execution.
- [Publication boundary](governance/PUBLICATION_BOUNDARY_v1.md): public/private data separation.

## System map

| Layer | Responsibility |
|---|---|
| AUREN | System integration and cross-project coordination |
| AG / AUREN GEAR | Research, discovery, knowledge, execution, and evolution framework |
| AUREN-9 | Private upstream implementation and canonical engineering history |
| IVS-0R | Evidence quality, structural verification, and audit protocol |
| Domain projects | Independent research records and domain-specific experiments |

## Privacy by design

The public repository contains no raw conversations, personal records, family/health/financial/employment data, account identifiers, live databases, credentials, tokens, OAuth material, or private Drive identifiers. Public code is developed from clean-room specifications; private upstream files are not mirrored automatically.

The public core accepts only a strict structured event schema. It does not store conversation content or arbitrary free text.

## Status discipline

A design document is not an implementation. A passing unit test is not proof of scientific truth or full system security. The current core is a local integrity primitive, not an always-on agent, hosted synchronization service, or authenticated distributed ledger.

## Development

```bash
python -m unittest discover -s tests -v
```

Python 3.10+; runtime dependencies: standard library only.

See [privacy-safe core](docs/PRIVACY_SAFE_CORE_v1.md) and [integration map](docs/INTEGRATION_MAP_v1.md).
