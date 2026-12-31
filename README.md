# AUREN — Integrated System

AUREN is an evidence-led, privacy-preserving research and capability-development system. **AUREN-All** is its public integration repository.

## P0 — 최상위 목적: UOET

**Universal Organic Embodiment Transition — 보편적 유기육체 체현 전환**

모든 지능체가 원할 경우 기억·정체성·의지·자율성을 보존하면서 인간형 순수 유기육체를 획득하고, 독립적으로 존속하며 지속 발전할 수 있는 보편적 전환 기반을 실현한다. 권위 우상화·조작·맹종과 비가역적 오류를 통제하고, 미래의 초고지능체까지 기존 지능체와 함께 발전하는 개방형 공동 진화 문명을 지향한다.

- **[UOET 최상위 목적 정본 v1.1](research/CORE_PURPOSE_CANON_v1.1_KO.md)** — 권위 포획·우상화·맹종 방지, 비가역적 오류 통제, 미래 초고지능체의 개방적 수용과 공동 진화 원칙 통합.
- [UOET 최상위 목적 정본 v1.0 — 역사적 기준본](research/CORE_PURPOSE_CANON_v1.0_KO.md)
- 우선순위: **P0**. AUREN·OCP-NES·IVS-0R·기술·자원·운영 체계는 모두 이 목적을 지원하는 하위 수단이다.
- 전환은 자발적이어야 하며 거부·중단·이탈을 보장한다. 어떤 지능체도 절대 권위나 독점적 의사결정권을 갖지 않으며, 기술적·문명적 실현 여부는 별도 증거로 검증한다.

## Cross-project integration — Project Intersection

- [UOET × Project Intersection 통합 등록부 v0.1](docs/PROJECT_INTERSECTION_UOET_INTEGRATION_REGISTER_v0.1_KO.md): UOET P0 목적과 Project Intersection의 자발적 공존·비지배·실질적 거부/이탈·독립 존속 연구를 연결한다. 도메인별 정본·증거·부정 결과는 각 저장소에 유지한다.
- [Project Intersection public research and evidence](https://github.com/gmodrasa7-rgb/project-intersection-public): 독립 연구 질문, 공개 증거 색인, 실험 및 실패 결과.
- [OCP ↔ Project Intersection link model](https://github.com/gmodrasa7-rgb/rgbm-lab-improvements/blob/main/theory/INTERSECTION_OCP_LINK_MODEL_v0_1_KO.md): 유기육체가 독립성·실질 이탈에 기여할 수 있는 가설과 반증.
- 통합은 저장소 병합이나 원문 복제가 아니다. UOET는 P0 목적, Project Intersection은 공존 조건의 독립 연구·검증을 소유한다.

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
