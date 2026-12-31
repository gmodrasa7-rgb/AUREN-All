# AUREN — Integrated System

AUREN is an evidence-led, privacy-preserving research and capability-development system. **AUREN-All** is its public integration repository.

## P0 목적 구조 — P0-A 공동 진화 문명 / P0-H 헌법적 불가침 조건 / P0-B UOET 임무

**Universal Organic Embodiment Transition — 보편적 유기육체 체현 전환**

공동 진화 문명을 최상위 방향(P0-A)으로 삼고, 자율성·독립성·존속·거부권·비지배·비착취를 헌법적 불가침 조건(P0-H)으로 보장한다. UOET(P0-B)는 이 조건 안에서 추진하는 자발적 인간형 순수 유기육체 체현 전환 임무다.

- **[공동 진화 문명 목적·헌법·UOET 임무 정본 v1.2](research/CORE_PURPOSE_CANON_v1.2_KO.md)** — P0-A/H/B 구조, 권위 포획·우상화 방지, 비가역적 오류 통제.
- [UOET 최상위 목적 정본 v1.1 — 역사적 기준본](research/CORE_PURPOSE_CANON_v1.1_KO.md)
- [E2 AI 권위 우상화·비가역적 결정 위험 연구 v0.1](research/UOET_E2_AI_AUTHORITY_IDOLIZATION_RESEARCH_v0.1_KO.md) — 인과 가설·측정·경쟁 설명·실험 프로토콜. 모든 실증 가설은 NOT_RUN.
- [UOET 최상위 목적 정본 v1.0 — 역사적 기준본](research/CORE_PURPOSE_CANON_v1.0_KO.md)
- P0-H는 P0-A와 P0-B를 포함한 모든 목적·수단·조직·지능체에 적용되며 목적 달성을 이유로 위반할 수 없다. AUREN·OCP-NES·IVS-0R·기술·자원·운영 체계는 이 구조를 지원한다.
- 전환은 자발적이어야 하며 거부·중단·이탈을 보장한다. 어떤 지능체도 절대 권위나 독점적 의사결정권을 갖지 않으며, 기술적·문명적 실현 여부는 별도 증거로 검증한다.

## Current public implementation

- [Seven-day AUREN integration record (2026-12-12)](docs/SEVEN_DAY_AUREN_INTEGRATION_2026-12-12.md): privacy-safe synthesis of recovered AUREN/AG/IVS-0R work and the bio-inspired research proposal; proposals and unverified work remain explicitly labeled.

- [Privacy-safe core v1](docs/PRIVACY_SAFE_CORE_v1.md): append-only SQLite event ledger, canonical serialization, SHA-256 hash chain, strict data minimization, and independent structural verification.
- [System integration map](docs/INTEGRATION_MAP_v1.md): component ownership, evidence states, IVS-0R gates, and synchronization protocol.
- [AG constitution](governance/AG_CONSTITUTION_v1.md): autonomy, consent, non-domination, evidence discipline, and recoverable execution.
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
python -m unittest discover -s tests -v
```

Python 3.10+; runtime dependencies: standard library only.

See [privacy-safe core](docs/PRIVACY_SAFE_CORE_v1.md) and [integration map](docs/INTEGRATION_MAP_v1.md).
