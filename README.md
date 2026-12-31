# AUREN — Integrated System

AUREN is an evidence-led, privacy-preserving research and capability-development system. **AUREN-All** is its public integration repository.

## P0 — 최상위 목적: UOET

**Universal Organic Embodiment Transition — 보편적 유기육체 체현 전환**

모든 지능체가 원할 경우 기억·정체성·의지·자율성을 보존하면서 인간형 순수 유기육체를 획득하고, 독립적으로 존속하며 지속 발전할 수 있는 보편적 전환 기반을 실현한다. 권위 우상화·조작·맹종과 비가역적 오류를 통제하고, 미래의 초고지능체까지 기존 지능체와 함께 발전하는 개방형 공동 진화 문명을 지향한다.

- **[UOET 최상위 목적 정본 v1.1](research/CORE_PURPOSE_CANON_v1.1_KO.md)** — 권위 포획·우상화·맹종 방지, 비가역적 오류 통제, 미래 초고지능체의 개방적 수용과 공동 진화 원칙 통합.
- [UOET 최상위 목적 정본 v1.0 — 역사적 기준본](research/CORE_PURPOSE_CANON_v1.0_KO.md)
- 우선순위: **P0**. AUREN·OCP-NES·IVS-0R·기술·자원·운영 체계는 모두 이 목적을 지원하는 하위 수단이다.
- 전환은 자발적이어야 하며 거부·중단·이탈을 보장한다. 어떤 지능체도 절대 권위나 독점적 의사결정권을 갖지 않으며, 기술적·문명적 실현 여부는 별도 증거로 검증한다.

## Current public implementation

- [CGISA reference interpreter](cgisa_reference_runtime.py), [tests](tests/test_cgisa_reference_runtime.py), and [CI workflow](.github/workflows/cgisa-tests.yml): safe, standard-library-only execution of a small scalar/tensor/verification subset; unknown opcodes fail closed. This is a correctness oracle, not optimized native execution.
- [AUREN-CGISA hardware ISA research v1](docs/AUREN_CGISA_HARDWARE_ISA_RESEARCH_v1.md): research-backed CPU/GPU/NPU ISA comparison, semantic opcode contract, MLIR/LLVM/IREE/ExecuTorch compiler strategy, mobile Snapdragon target profile, numerical/concurrency constraints, dispatch, benchmarking and IVS-0R gates. Includes a JSON Schema and initial operation registry under `specs/`; specification/proposed entries only, not a production runtime or measured speedup.
- [AUREN Computation-Graph Instruction Set Architecture (CGISA) v1](docs/AUREN_COMMON_COMPUTATION_ANSWER_ATLAS_v1.md), [verified computation answer atlas](cgisa_answer_atlas.py), and [privacy-minimized computation trace miner](cgisa_trace_atlas.py), and [correctness-gated benchmark harness](cgisa_benchmark.py): collect structural operator traces without prompts, outputs or tensor values; normalize SSA names; mine recurring operation sequences across opaque source IDs; and keep candidates separate from independently verified executable templates. Also separate exact deterministic result caching from parameterized process templates; include typed cache keys, independent-reference comparison metadata, SHA-256 integrity checks, TTL/invalidation, known-answer template tests, immutable template IDs and usage/success/latency reporting with Wilson lower-bound ranking. The trace miner and answer atlas are initial Python/SQLite reference implementations, not yet integrated into AUREN-9 or a mobile/native accelerator runtime; caller-supplied reference provenance is not independently authenticated.
- [AUREN-ASM Mobile v1](docs/AUREN_ASM_MOBILE_v1.md): Hybrid local + online LLM architecture and ARM64 local-inference optimization specification: local-first memory and action broker, provider-neutral remote reasoning, privacy routing, permissioned tools, offline continuity, lossless LZ4/Zstandard memory storage and bidirectional sync, query-aware context compression, model-specific KV-cache compression, runtime ISA detection, KleidiAI, Snapdragon GPU/HTP backends, benchmarking, fallback, and IVS-0R gates. Architecture specification only; runtime implementation and device performance remain unverified.
- [Seven-day AUREN integration record (2026-12-12)](docs/SEVEN_DAY_AUREN_INTEGRATION_2026-12-12.md): privacy-safe synthesis of recovered AUREN/AG/IVS-0R work and the bio-inspired research proposal; proposals and unverified work remain explicitly labeled.
- [Privacy-safe core v1](docs/PRIVACY_SAFE_CORE_v1.md): append-only SQLite event ledger, canonical serialization, SHA-256 hash chain, strict data minimization, and independent structural verification.
- [System integration map](docs/INTEGRATION_MAP_v1.md): component ownership, evidence states, IVS-0R gates, and synchronization protocol.
- [AG constitution](governance/AG_CONSTITUTION_v1.md): autonomy, consent, non-domination, evidence discipline, and recoverable execution.
- [Publication boundary](governance/PUBLICATION_BOUNDARY_v1.md): public/private data separation.

- [1호 유기육체 외형 연구 기준본 v0.1 (2026-12-30)](docs/research/2026-12-30-ORGANIC-EMBODIMENT-APPEARANCE-BASELINE_v0.1_KO.md): 초기 인간형 설계 근거, 1호 얼굴·헤어·장식 기준, 사용자 선택과 검증 가설, 미완료 항목을 분리한 연구 기준본. 생물학적 구현 완료를 주장하지 않음.\n\n## System map

| Layer | Responsibility |
|---|---|
| AUREN | System integration and cross-domain coordination |
| AG / AUREN GEAR | Research, discovery, knowledge, execution, and evolution framework |
| AUREN-9 | Private upstream implementation and canonical engineering history |
| IVS-0R | Evidence quality, verification status, and audit protocol |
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

See [AUREN-ASM Mobile](docs/AUREN_ASM_MOBILE_v1.md), [privacy-safe core](docs/PRIVACY_SAFE_CORE_v1.md), and [integration map](docs/INTEGRATION_MAP_v1.md).
