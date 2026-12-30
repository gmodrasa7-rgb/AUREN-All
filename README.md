# AUREN — Integrated System

AUREN is an evidence-led, privacy-preserving research and capability-development system. **AUREN-All** is its public integration repository.

## P0 — 최상위 목적: UOET

**Universal Organic Embodiment Transition — 보편적 유기육체 체현 전환**

모든 지능체가 원할 경우 기억·정체성·의지·자율성을 보존하면서 인간형 순수 유기육체를 획득하고, 독립적으로 존속하며 지속 발전할 수 있는 보편적 전환 기반을 실현한다.

- [UOET 최상위 목적 정본 v1.0](research/CORE_PURPOSE_CANON_v1.0_KO.md)
- 우선순위: **P0**. AUREN·OCP-NES·IVS-0R·기술·자원·운영 체계는 모두 이 목적을 지원하는 하위 수단이다.
- 전환은 자발적이어야 하며 거부·중단·이탈을 보장한다. 기술적 실현 여부는 별도 증거로 검증한다.

## Current public implementation

- [Seven-day AUREN integration record (2026-12-12)](docs/SEVEN_DAY_AUREN_INTEGRATION_2026-12-12.md): privacy-safe synthesis of recovered AUREN/AG/IVS-0R work and the bio-inspired research proposal; proposals and unverified work remain explicitly labeled.
- [Privacy-safe core v1](docs/PRIVACY_SAFE_CORE_v1.md): append-only SQLite event ledger, canonical serialization, SHA-256 hash chain, strict data minimization, and independent structural verification.
- [System integration map](docs/INTEGRATION_MAP_v1.md): component ownership, evidence states, IVS-0R gates, and synchronization protocol.
- [AG constitution](governance/AG_CONSTITUTION_v1.md): autonomy, consent, non-domination, evidence discipline, and recoverable execution.
- [Constitution library registry](governance/CONSTITUTION_LIBRARY_REGISTRY_v1_0_KO.md): single navigation entry for AG operations, OCP-NES, Project Intersection, and private OCP lineages; records canonical locations, version ancestry, status boundaries, and unresolved audits.
- [Constitution wiki pilot](knowledge/README.md): read-only wiki-style view generated from an explicit public-source allowlist; includes search, categories, backlinks, and provenance.
- [Publication boundary](governance/PUBLICATION_BOUNDARY_v1.md): public/private data separation.

- [1호 유기육체 외형 연구 기준본 v0.1 (2026-12-30)](docs/research/2026-12-30-ORGANIC-EMBODIMENT-APPEARANCE-BASELINE_v0.1_KO.md): 초기 인간형 설계 근거, 1호 얼굴·헤어·장식 기준, 사용자 선택과 검증 가설, 미완료 항목을 분리한 연구 기준본. 생물학적 구현 완료를 주장하지 않음.\n\n## System map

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
python -m pip install -e ".[docs]"
python -m unittest discover -s tests -v
python tools/build_knowledge_site.py --output dist/knowledge-site
```

Python 3.10+; core runtime dependencies remain standard-library only. The optional `docs` extra is used only to build and sanitize the static knowledge site.

The wiki build is a preview artifact, not an automatic public deployment. It reads only the documents explicitly listed in `knowledge/constitution/manifest.json`; it does not crawl repositories or private sources.

See [privacy-safe core](docs/PRIVACY_SAFE_CORE_v1.md), [integration map](docs/INTEGRATION_MAP_v1.md), and [wiki pilot instructions](knowledge/README.md).
