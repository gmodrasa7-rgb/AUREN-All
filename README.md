# AUREN — Integrated System

AUREN is an evidence-led, privacy-preserving research and capability-development system. **AUREN-All** is its public integration repository.

## Current public implementation

- [AUREN LLM benchmark and learning protocol](docs/AUREN_LLM_BENCHMARK_LEARNING_PROTOCOL_v1.md), [local pilot runner](benchmarks/LLM_PILOT_RUNNER.md), and [IVS-0R dataset provenance gate](docs/IVS0R_LLM_DATASET_PROVENANCE_GATE_v1.md): controlled local-only benchmark harness, hash-chained evidence ledger, and fail-closed license/source provenance. The 200-item corpus is still a target specification; zero items are approved and no model inference has run.

- [IVS-0R CGISA Correctness Foundation (2026-12-12)](docs/IVS0R_CGISA_CORRECTNESS_FOUNDATION_2026-12-12.md): records numeric/SSA defects, implementation-diverse oracle limits, benchmark repeatability, schema CI, regression gates and unverified device claims.

- [CGISA reference interpreter](cgisa_reference_runtime.py), [tests](tests/test_cgisa_reference_runtime.py), and [CI workflow](.github/workflows/cgisa-tests.yml): safe, standard-library-only execution of a small scalar/tensor/verification subset; unknown opcodes fail closed. This is a correctness oracle, not optimized native execution.
- [AUREN-CGISA hardware ISA research v1](docs/AUREN_CGISA_HARDWARE_ISA_RESEARCH_v1.md): research-backed CPU/GPU/NPU ISA comparison, semantic opcode contract, MLIR/LLVM/IREE/ExecuTorch compiler strategy, mobile Snapdragon target profile, numerical/concurrency constraints, dispatch, benchmarking and IVS-0R gates. Includes a JSON Schema and initial operation registry under `specs/`; specification/proposed entries only, not a production runtime or measured speedup.
- [AUREN Computation-Graph Instruction Set Architecture (CGISA) v1](docs/AUREN_COMMON_COMPUTATION_ANSWER_ATLAS_v1.md), [computation answer atlas](cgisa_answer_atlas.py), and [privacy-minimized computation trace miner](cgisa_trace_atlas.py), and [correctness-gated benchmark harness](cgisa_benchmark.py): collect structural operator traces without prompts, outputs or tensor values; normalize SSA names; mine recurring operation sequences across opaque source IDs; and keep candidates separate from templates checked against caller-supplied known-answer vectors. Also separate exact deterministic result caching from parameterized process templates; include typed cache keys, implementation-diverse same-trust-domain oracle checks, SHA-256 integrity checks, TTL/invalidation, caller-vector-checked templates, immutable template IDs and runtime-measured execution/latency reporting with Wilson lower-bound ranking. The trace miner and answer atlas are initial Python/SQLite reference implementations, not yet integrated into AUREN-9 or a mobile/native accelerator runtime; caller-supplied reference provenance is not independently authenticated.
- [AUREN-ASM Mobile v1](docs/AUREN_ASM_MOBILE_v1.md): Hybrid local + online LLM architecture and ARM64 local-inference optimization specification: local-first memory and action broker, provider-neutral remote reasoning, privacy routing, permissioned tools, offline continuity, lossless LZ4/Zstandard memory storage and bidirectional sync, query-aware context compression, model-specific KV-cache compression, runtime ISA detection, KleidiAI, Snapdragon GPU/HTP backends, benchmarking, fallback, and IVS-0R gates. Architecture specification only; runtime implementation and device performance remain unverified.
- [Seven-day AUREN integration record (2026-12-12)](docs/SEVEN_DAY_AUREN_INTEGRATION_2026-12-12.md): privacy-safe synthesis of recovered AUREN/AG/IVS-0R work and the bio-inspired research proposal; proposals and unverified work remain explicitly labeled.
- [Privacy-safe core v1](docs/PRIVACY_SAFE_CORE_v1.md): append-only SQLite event ledger, canonical serialization, SHA-256 hash chain, strict data minimization, and independent structural verification.
- [System integration map](docs/INTEGRATION_MAP_v1.md): component ownership, evidence states, IVS-0R gates, and synchronization protocol.
- [AG constitution](governance/AG_CONSTITUTION_v1.md): autonomy, consent, non-domination, evidence discipline, and recoverable execution.
- [Publication boundary](governance/PUBLICATION_BOUNDARY_v1.md): public/private data separation.

## System map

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
