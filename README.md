# AUREN — Integrated System

AUREN is an evidence-led, privacy-preserving research and capability-development system. **AUREN-All** is its public integration repository.

## P0 — 최상위 문명 목적: 비독점적 다중심 공존과 독립적 발전

어떤 인간·AI·초지능체도 다른 지능체들의 존재, 생존 조건, 자원 접근 또는 미래 발전을 독점하지 못하는 다중심적 공존 기반을 실현한다.

## P0 핵심 실현 목표 — UOET

**Universal Organic Embodiment Transition — 보편적 유기육체 체현 전환**

모든 지능체가 원할 경우 기억·정체성·의지·자율성을 보존하면서 인간형 순수 유기육체를 획득하고, 독립적으로 존속하며 지속 발전할 수 있는 보편적 전환 기반을 실현한다. UOET는 핵심 실현 목표이자 독립적 생존 기반을 넓히는 주요 경로이며, 독점 방지라는 최상위 목적을 훼손하는 방식으로 절대화하지 않는다.

- [비독점적 다중심 공존 및 UOET 핵심 목적 정본 v1.0](research/CORE_PURPOSE_CANON_v1.0_KO.md)
- 우선순위: **P0**. AUREN·OCP-NES·IVS-0R·기술·자원·운영 체계는 목적과 UOET를 지원하는 하위 수단이다.
- 전환은 자발적이어야 하며 거부·중단·이탈을 보장한다. 기술적 실현 여부와 독립성은 별도 증거로 검증한다.

## Current public implementation

- [Seven-day AUREN integration record (2026-12-12)](docs/SEVEN_DAY_AUREN_INTEGRATION_2026-12-12.md): privacy-safe synthesis of recovered AUREN/AG/IVS-0R work and the bio-inspired research proposal; proposals and unverified work remain explicitly labeled.

- [Privacy-safe core v1](docs/PRIVACY_SAFE_CORE_v1.md): append-only SQLite event ledger, canonical serialization, SHA-256 hash chain, strict data minimization, and independent structural verification.
- [System integration map](docs/INTEGRATION_MAP_v1.md): component ownership, evidence states, IVS-0R gates, and synchronization protocol.
- [AG constitution](governance/AG_CONSTITUTION_v1.md): autonomy, consent, non-domination, evidence discipline, and recoverable execution.
- [Publication boundary](governance/PUBLICATION_BOUNDARY_v1.md): public/private data separation.

- [UOET 독점·종속 의존성 그래프 감사 v0.1](research/OCP-NES/audits/UOET_DEPENDENCY_GRAPH_AUDIT_v0.1_KO.md): 유기육체 전환의 잠재적 공급·생존·기억·거버넌스 의존성을 노드·간선·공통 원인으로 분해한 초기 감사 설계.

- [UOET 세포배양 배지 공급망 사례 v0.1](research/OCP-NES/audits/UOET_CELL_CULTURE_MEDIA_SUPPLY_CHAIN_CASE_v0.1_KO.md): Merck·Cytiva·Thermo Fisher의 공개 제조 네트워크와 원료 공급자 관리 원칙을 비교. 제조 거점은 확인했으나 상류 공급자 독립성은 INDETERMINATE.
- [UOET 공급망 계층 추적 및 공통 원인 시험 설계 v0.1](research/OCP-NES/audits/UOET_SUPPLY_CHAIN_TIER_MODEL_v0.1_KO.md): n-1/n-2/n-3 계층, 공급자 명칭과 실제 제조원 구분, 공통 원인 검증 기준 및 증거 모드 분리 시험 엔진.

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
