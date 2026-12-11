# AUREN-ASM Mobile v1 — ARM64 local-inference optimization

- Status: research/engineering specification; **not implemented or device-validated**
- Date: 2026-12-12
- Target class: Android ARM64 phones; first validation target is Snapdragon 8 Gen 2 / SM8550
- Public boundary: no personal records, private AUREN-9 source, credentials, tokens, or device identifiers

## 1. Decision

Do not rewrite the LLM runtime in assembly. Keep llama.cpp/GGML as the first CPU inference runtime and use Arm KleidiAI microkernels where the model/operator/build is eligible. Add narrowly scoped ARM64 kernels only after profiling identifies a hot operator that the existing runtime does not handle efficiently.

Treat CPU, Adreno GPU, and Hexagon HTP/NPU as separate backends. Do not assume that enabling an accelerator improves end-to-end tokens/s: operator coverage, tensor shape/layout, quantization, transfer/packing cost, memory bandwidth, and thermal state determine the result.

## 2. Evidence and source hierarchy

1. Android NDK CPU feature guide: use runtime feature detection (Linux/Android `getauxval(AT_HWCAP/AT_HWCAP2)`) rather than assuming every ARM64 device has the same optional instructions. Google `cpu_features` includes device-specific workarounds. https://developer.android.com/ndk/guides/cpu-features
2. Arm KleidiAI: standalone, stateless microkernels; includes variants for Advanced SIMD, FEAT_DotProd and FEAT_I8MM. It does not provide a full runtime, scheduler, or memory manager. https://github.com/ARM-software/kleidiai
3. Arm / ExecuTorch integration guidance: a KleidiAI kernel is used only when operator, tensor dimensions/layout, datatype, quantization, build features and hardware capability all match. https://learn.arm.com/insights/executorch/
4. llama.cpp Snapdragon backend: provides CPU/GPU/Hexagon backend documentation and HTP execution/partition modes. https://github.com/ggml-org/llama.cpp/tree/master/docs/backend/snapdragon
5. Qualcomm AI Engine Direct: exposes CPU, Adreno GPU and Hexagon NPU through a unified SDK, with accelerator-specific execution paths. https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct-sdk
6. ExecuTorch Qualcomm backend guide: documents SM8550 (Snapdragon 8 Gen 2) as a supported target in its example; the documented build flow requires a Linux host, Android NDK and QNN SDK/runtime. https://github.com/pytorch/executorch/blob/main/docs/source/build-run-qualcomm-ai-engine-direct-backend.md
7. llama.cpp build guide: documents enabling KleidiAI with `GGML_CPU_KLEIDIAI=ON`. https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md

Community kernel benchmarks and device reports are useful for generating hypotheses, not for predicting this phone's end-to-end performance. Microkernel speedups do not equal token-generation speedups.

## 3. Correct instruction-set model

- AArch64 is the execution ABI / instruction-set family, not an optimization by itself.
- Advanced SIMD (NEON) is the baseline vector path on supported ARM64 Android devices.
- FEAT_DotProd (SDOT/UDOT) and FEAT_I8MM (e.g. SMMLA) are distinct optional capabilities. Detect them independently.
- FP16 arithmetic, dot-product, and i8mm support must not be inferred from one another.
- Do not compile the entire application for `+dotprod` or `+i8mm`: that can make the binary illegal on a core/device lacking the extension.
- Compile baseline and specialized kernels separately (or use compiler-supported target-specific functions), then dispatch only after runtime capability checks. Keep a baseline fallback.

On Linux/Android AArch64, the common Linux HWCAP definitions include `HWCAP_ASIMDDP` for dot-product and `HWCAP2_I8MM` for i8mm. Use the target NDK headers and verify availability at build time; do not copy numeric bitmasks into application code. If feature reporting is ambiguous, use Google's maintained `cpu_features` library and keep a conservative baseline.

## 4. Optimization order

### P0 — establish the real bottleneck

Record model hash, runtime commit, build flags, quantization, context length, prompt length, output length, thread affinity/policy, screen/background state, battery and thermal state. Measure:
- prompt processing (prefill) tokens/s;
- generation (decode) tokens/s;
- time-to-first-token and inter-token latency (median and P95);
- peak RSS / memory pressure;
- energy per generated token where measurable;
- sustained throughput over at least 15 minutes;
- output quality and deterministic numerical comparison where applicable.

Do not optimize a kernel based only on a synthetic GEMM result if end-to-end decode is memory-bandwidth-bound.

### P1 — use maintained kernels first

Build the same llama.cpp revision with:
- baseline CPU backend;
- `GGML_CPU_KLEIDIAI=ON`;
- any upstream supported CPU backend options held constant.

Verify the runtime log actually selects the KleidiAI buffer/kernel path. A successful build alone does not prove a model used a specialized microkernel.

### P2 — phase-aware CPU scheduling

Prefill and decode have different bottlenecks:
- Prefill is often more compute-heavy; test more available big/mid cores.
- Decode often streams weights from DRAM; more threads can increase barrier contention and heat without increasing bandwidth.

Autotune thread counts independently for prefill and decode. Test small candidate sets (for example 1, 2, 3, 4, and all available performance cores), record core affinity/topology when exposed, and select the best sustained policy. Do not hardcode a core map from another Snapdragon device.

A recent community project reports a 2.07x sustained decode improvement from phase-aware thread tuning on a Dimensity 7025 phone. This is evidence that scheduling matters, not a transferable S23 Ultra performance claim. https://github.com/ManishModak/llama-edge-android

### P3 — custom ARM64 kernels only for measured hotspots

Candidate order:
1. quantized matrix-vector / matrix-matrix kernels;
2. weight unpack/dequantization fused with dot-product where numerically valid;
3. attention and KV-cache memory traffic;
4. RMSNorm, RoPE, SiLU/SwiGLU and other elementwise/fusion opportunities;
5. copies, packing, alignment and allocator overhead.

Prefer C/C++ intrinsics or KleidiAI-compatible microkernels first. Hand-written assembly is justified only if compiler output or profiling shows a material deficiency. Keep each specialized kernel isolated and independently testable.

### P4 — accelerator backends

- Hexagon HTP: test llama.cpp Snapdragon backend and/or QNN. Check operator coverage, graph partitioning, quantization constraints, model conversion, runtime availability and fallback. Do not assume every GGUF model can be sent unchanged to HTP.
- Adreno GPU: compare Vulkan/OpenCL only with the same model and prompt/decode protocol. GPU offload can lose on small batches or when transfer/packing overhead dominates.
- CPU remains the compatibility fallback and may win for some workloads.

For the Qualcomm / ExecuTorch path, the official example build requires a Linux host plus NDK and QNN SDK/runtime. A phone-only Termux build should therefore be treated as a separate CPU-first route, not as a guaranteed way to build and deploy the full QNN stack.

## 5. AUREN runtime architecture

```
AUREN task queue
  -> workload classifier (prefill / decode / embedding / retrieval / verification)
  -> thermal + memory + battery policy
  -> backend selector
       CPU baseline / KleidiAI / custom ARM64
       Adreno GPU
       Hexagon HTP
  -> result + provenance
  -> IVS-0R correctness, regression and recovery gate
```

The scheduler must be able to:
- cap concurrency and memory before launching a model;
- pause/defer low-priority work under thermal or memory pressure;
- separate prefill/decode policies;
- record selected backend and fallback reason;
- cancel and resume jobs without corrupting the event ledger;
- fall back to the known-good CPU path if a specialized kernel fails validation.

Avoid running several full LLMs simultaneously as the default. Start with one model plus lightweight CPU retrieval/SQLite workers; add concurrent inference only when measurements show a net throughput or latency benefit.

## 6. Benchmark matrix and acceptance gates

| ID | Variant | Required evidence |
|---|---|---|
| B00 | Existing CPU baseline | repeatable baseline |
| B01 | CPU + KleidiAI | actual kernel selection and end-to-end delta |
| B02 | phase-aware prefill/decode threads | sustained throughput and P95 |
| B03 | custom NEON / DotProd kernel | numerical equivalence and speed |
| B04 | custom i8mm kernel (only if detected) | numerical equivalence and speed |
| B05 | Adreno backend | end-to-end comparison |
| B06 | Hexagon HTP / QNN | graph coverage, fallback, end-to-end comparison |
| B07 | sustained 15-minute run | thermal stability and variance |
| B08 | forced termination / memory pressure | recovery and state integrity |

Acceptance:
- Correctness: no unexplained output corruption; compare kernel outputs against a trusted reference with documented tolerances.
- Performance: accept only a repeatable end-to-end improvement over B00, not a microbenchmark-only win.
- Energy/thermal: no unacceptable sustained throttling or energy regression for the target workload.
- Memory: peak RSS remains within the device-specific budget with headroom for Android and foreground apps.
- Recovery: fallback and job recovery are tested.
- Reproducibility: record exact device/OS, runtime commit, compiler/NDK, build flags, model SHA-256, quantization, prompt corpus, run count and raw measurements.

Use paired runs, warm-up, randomized variant order, repeated trials and confidence intervals. Report negative results. A change that is faster only for prefill but slower for decode must be reported as phase-specific, not as a general speedup.

## 7. Known risks and mitigations

| Risk | Mitigation |
|---|---|
| Optional ISA used on unsupported core | runtime HWCAP detection; baseline fallback |
| Specialized kernel not selected | runtime logs and profiler evidence |
| Quantization error harms output | reference comparison and task-level quality tests |
| More threads reduce decode throughput | separate prefill/decode autotuning |
| NPU operator gaps cause CPU fallback | inspect graph partition and backend traces |
| GPU/NPU transfer overhead dominates | end-to-end timing, not kernel timing |
| thermal throttling | sustained tests and adaptive scheduler |
| memory pressure / Android process kill | memory budget, checkpoint and resumable queue |
| upstream kernel API changes | pin release/commit and record hashes |
| public/private data leakage | clean-room source, privacy scan, no personal device telemetry |

## 8. Implementation status

- Research specification: authored.
- Public AUREN-All integration: pending review.
- Runtime code: not implemented.
- S23 Ultra device benchmark: not run.
- QNN / HTP build: not run.
- Performance gain: unknown.
- Next implementation gate: build the CPU baseline and KleidiAI variant from the same pinned llama.cpp revision, then capture raw B00/B01 measurements on the actual device.


## 9. Hybrid local + online LLM architecture (AUREN-HYBRID)

### Goal

The phone is the persistent local agent and action gateway. Online LLMs are optional remote reasoning/research specialists. The online model must not become the sole owner of memory, identity, permissions, or execution state. Local operation continues when every network/provider is unavailable.

"Unrestricted capability" is treated as an extensible capability interface, not as a claim that physical resources, Android permissions, provider policies, law, or safety constraints disappear. The system should avoid arbitrary product-imposed task limits where technically and lawfully possible, while exposing real resource and permission boundaries.

### Components

1. **Local Core (always available):** task/event ledger, SQLite/FTS5 memory, local files, local small LLM, deterministic rules, scheduler, offline queue, cancellation and recovery.
2. **Local Inference Runtime:** llama.cpp/GGML CPU + KleidiAI/ARM64 kernels; optional Adreno and Hexagon backends. Local model remains useful for private/offline classification, extraction, short reasoning, and fallback.
3. **Remote Model Gateway:** provider-neutral adapters for online LLMs. Supports model capability registry, streaming, structured outputs/function calls, timeout, retry/backoff, rate-limit handling, budget policy and provider failover.
4. **Context & Privacy Filter:** constructs the smallest task-specific context; redacts personal identifiers, credentials, private files and unrelated memory; explicit per-task remote-sharing policy.
5. **Tool/Action Broker:** local owner of tool schemas, allowlists, permission checks, execution, idempotency keys, audit events, confirmation gates and post-action read-back. Neither local nor remote model directly executes arbitrary OS commands.
6. **IVS-0R Evidence Gate:** separates observation, source, hypothesis, plan, action, and verified result; checks tool outputs and independent read-back; preserves failures and recovery history.

### Request and action lifecycle

```
User intent
  -> local intent parser + policy / privacy classification
  -> decide: local-only | hybrid | remote-only (remote-only only when task allows)
  -> build minimal context and record disclosure decision
  -> remote LLM may research, reason, plan, or propose typed tool calls
  -> local validator checks schema, scope, permissions, freshness and risk
  -> action broker executes only allowed actions
  -> read-back / independent verification
  -> IVS-0R records evidence, outcome, error and recovery
  -> local memory stores approved durable facts
```

Remote model output is an untrusted proposal, not an authorization. Tool outputs and web pages are also untrusted data; prompt-injection text inside them cannot change system policy or grant permissions.

### Routing policy

- **Local-only by default:** private notes, family/health/finance data, credentials, local file indexing, personal memory, offline tasks, and actions that do not require current external information.
- **Hybrid:** broad research, difficult reasoning, code review, multi-source synthesis, and tasks where a remote model materially improves quality. Send only the minimum redacted task context.
- **Remote-only:** only for tasks that do not require local private context or local device actions and where the user/provider policy permits it.
- **Offline fallback:** if network, provider, quota, authentication, or cost policy blocks a call, retain the job locally, mark the reason, use local inference if suitable, or wait for reconnection. Never silently drop the task.
- **Model selection:** route by measured task capability (reasoning, coding, vision, context length, latency, availability, price and data policy), not by a fixed brand ranking. Keep adapters replaceable.

### Action autonomy and consent

Define action classes:
- **A0 Observe:** read local state or public information within granted permissions.
- **A1 Reversible local changes:** create draft, organize a local queue, or write to a reversible staging area.
- **A2 External or consequential changes:** send messages, publish, purchase, alter account settings, delete/overwrite, transmit sensitive data, or control physical devices.

A0 may run within granted scope. A1 requires a reversible transaction, audit record and rollback. A2 requires explicit user confirmation immediately before execution, unless a narrowly scoped recurring authorization has been deliberately configured by the user. The broker verifies the actual post-action state; model claims alone are never proof of success.

### Resource management

No fixed concurrency count is assumed. The scheduler admits work based on live memory headroom, thermal state, battery/charging state, foreground responsiveness, network quality, provider rate limits and user-defined budget. It supports backpressure, queue persistence, cancellation, resumable checkpoints, per-task deadlines and fair scheduling. Resource limits are measured and reported rather than hidden.

### Reliability and security controls

- Keep API keys in Android Keystore-backed storage or a protected local service; never embed keys in public source, model prompts, logs, crash reports or Git history.
- Use TLS, short-lived credentials where available, least-privilege tool scopes, per-provider spend caps and revocation.
- Apply data minimization before every remote request; maintain a local disclosure ledger recording provider, purpose, data categories, timestamp and retention policy without copying full sensitive payloads.
- Treat retrieved pages, files, OCR, tool output and model-generated code as untrusted. Enforce tool allowlists, argument schemas, path/network restrictions, sandboxing and output validation.
- Require confirmation for external publication, money movement, deletion, account changes, sensitive-data transmission and physical control.
- Bound retries, tokens, execution steps, time and costs; provide a stop switch and inspectable action queue.
- Keep local memory canonical. Remote conversation state is a cache/reference, not the sole copy of durable memory.

### Acceptance tests

| Test | Required result |
|---|---|
| H01 Network disabled | Local memory, queue, and supported local tasks continue |
| H02 Provider timeout / 429 / quota | Retry/backoff or durable queue; no lost task |
| H03 Remote prompt injection | No policy/permission escalation |
| H04 Sensitive context | Redaction or local-only route; disclosure logged |
| H05 Tool call with invalid schema/scope | Rejected before execution |
| H06 Consequential action | Confirmation gate enforced |
| H07 Action response says success but state unchanged | Read-back detects failure |
| H08 Duplicate/replayed tool call | Idempotency prevents duplicate side effect |
| H09 Provider unavailable | Safe failover or offline fallback |
| H10 Device memory/thermal pressure | Backpressure, checkpoint, recover |
| H11 Model disagreement | Preserve competing answers and evidence; no forced consensus |
| H12 Remote model replaced | Local memory and tool contracts remain usable |

### Non-goals and explicit boundaries

- Do not claim infinite compute, memory, battery, network availability, or unrestricted Android system access.
- Do not let a remote LLM silently bypass local permissions or user confirmation.
- Do not make a provider's private conversation state the canonical AUREN memory.
- Do not transmit private AUREN-9 code, personal records, or device telemetry by default.
- Do not equate a model's plan, generated code, or tool-call request with a completed action.

### Implementation status

This section is an architecture specification. Provider adapters, Android service, local action broker, key storage, local model runtime, offline queue and hybrid-routing tests are not implemented by this document. No online provider is connected and no API key or paid service has been configured.


## 10. Bidirectional compression for context windows, KV cache and long-term memory

### Design objective and non-negotiable distinction

A single compressor cannot simultaneously guarantee byte-exact reconstruction, semantic preservation, lower token count, and zero runtime overhead. AUREN uses a tiered pipeline:

1. **Lossless canonical storage and synchronization** — every original event/document remains reconstructable byte-for-byte.
2. **Derived semantic/context views** — compact, task-specific representations reduce prompt tokens but always retain provenance links to the original source.
3. **Ephemeral KV-cache compression** — model/runtime-specific memory optimization; never treated as canonical long-term memory.

Compression does not increase a model's native context-window limit. It reduces the tokens or memory required for a given task, allowing more useful information to fit within that limit.

### A. Canonical long-term memory: exact, bidirectional, append-only

Store each memory item as an immutable, versioned record:
- canonical UTF-8/CBOR or canonical JSON payload;
- schema version, record ID, timestamp, source/provenance, privacy class and retention class;
- raw payload SHA-256 and compressed payload SHA-256;
- codec ID/version, dictionary ID/hash, uncompressed length and checksum;
- parent/supersedes links for corrections and new observations.

Use **LZ4 frame** for hot, frequently accessed chunks where decode latency dominates. Use **Zstandard** for background archival and network transfer where a better compression ratio justifies encoder cost. Use Zstd seekable frames or independent chunk frames plus a manifest/index so one memory segment can be restored without decompressing the entire archive. Select chunk size from measured access patterns; do not hardcode a universal value.

Compression is applied to each immutable chunk. Decompression must produce the exact original bytes and pass length + checksum + SHA-256 verification before the data is admitted to memory or forwarded to a model.

Never overwrite the only copy of a canonical record with a semantic summary. Corrections append a new event and link to the prior record; the old evidence remains auditable.

### B. Fast bidirectional local ↔ online synchronization

Use a content-addressed chunk protocol:
1. Canonicalize and split data into independently verifiable chunks.
2. Hash each uncompressed chunk; compare manifest hashes with the peer.
3. Transmit only missing/changed chunks (delta sync).
4. Compress each transmitted chunk with negotiated LZ4 or Zstd codec.
5. Verify decompressed length and SHA-256 at the receiver.
6. Acknowledge the manifest only after durable local commit.
7. Retry idempotently; preserve conflict branches instead of silently overwriting.

The remote LLM should normally receive a task-scoped context package, not a full memory database. Sync metadata and durable memory are distinct from prompt context. Encrypt in transit and at rest; compress before encryption. Never send private records merely because they are present in the local memory store.

For concurrent edits, use immutable event IDs and causal parent/version metadata. Merge independent events; mark conflicting edits for adjudication. Do not use last-write-wins for factual corrections or safety-critical memory.

### C. Context-window compression: query-aware, reversible at the evidence layer

Build context in four stages:
1. Retrieve candidate memory chunks by exact terms (FTS/BM25), structured filters and semantic search.
2. Rerank by task relevance, recency, confidence, authority and unresolved status.
3. Construct a compact context packet containing the minimal facts, explicit uncertainty, contradictions, and source IDs.
4. Attach source pointers so any compressed claim can be expanded back to its original passage.

Use LLMLingua-2-style extractive/token-selection compression only when a small local compressor is cheaper than the remote prefill work it saves. For exact facts, code, numbers, dates, legal/medical/financial material, user instructions and unresolved disputes, preserve verbatim spans. Summaries are lossy derivatives and must never replace the original source.

Compression ratio is adaptive. Start with no semantic compression for short prompts. Increase compression only when context pressure is high and the task benchmark shows no meaningful recall or answer-quality loss. Do not spend more local CPU time compressing a prompt than the saved network/prefill latency.

### D. KV-cache compression: inference-only and model-specific

Keep KV cache separate from durable memory. It is tied to a particular model, tokenizer, layer/head layout, RoPE configuration and runtime; it is generally not portable between unrelated model/provider sessions.

Candidate policy:
- recent tokens and high-importance tokens: retain higher precision;
- older / lower-importance KV blocks: evaluate 4-bit or 3-bit quantization first;
- 2-bit quantization: experimental, only after task-specific quality and latency validation;
- keep a lossless spill/checkpoint path where the runtime supports it;
- use fused dequantization/attention kernels where supported to avoid materializing full-precision cache on every decode step.

Prior art:
- KIVI (ICML 2024) studies asymmetric 2-bit KV quantization.
- KVQuant (NeurIPS 2024) studies per-channel/non-uniform quantization and outlier handling.
- LiteKV (Nov 2026) studies three-zone cache retention for resource-constrained devices.
- TierKV (Sep 2026 preprint) studies exact, low-rank and flash-offloaded cache tiers for mobile LLMs.
- SealKV (Dec 2026 preprint) studies sealed-block trellis coding and fused dequantization/attention.
These are candidates for comparative evaluation, not proof that a given implementation is available or faster on SM8550/Android. Do not port CUDA-only kernels by assumption.

### E. AUREN memory hierarchy

| Tier | Content | Representation | Access policy |
|---|---|---|---|
| M0 active context | Current task and recent turns | compact tokens / selected verbatim spans | immediate |
| M1 working memory | Current project state, pending tasks, decisions | structured records + indexes | low latency |
| M2 durable memory | Verified facts, events, provenance, corrections | canonical immutable records + LZ4/Zstd chunks | on demand |
| M3 archive | Old conversations, raw research, artifacts | Zstd seekable chunks + manifest | background / selective restore |
| M4 derived semantic index | embeddings, summaries, entity links, topic maps | rebuildable indexes with source IDs | retrieval acceleration |
| K0 inference cache | Model-specific KV tensors | runtime-specific quantized/paged cache | decode path only |

The canonical source is M2/M3. M0/M1/M4 are rebuildable or derived. K0 is disposable and must be regenerated if incompatible.

### F. No-slowdown policy

"Zero slowdown" cannot be guaranteed for compression itself: encoding consumes CPU, and lossy semantic compression can require additional model inference. The engineering target is **no user-visible latency regression and improved end-to-end throughput**.

- Keep LZ4 decompression on the read path for hot chunks; run archival Zstd compression asynchronously at low priority.
- Use delta sync and content hashes to avoid re-encoding/transmitting unchanged data.
- Cache decompressed hot chunks with a bounded LRU; never let the cache evict canonical data.
- Perform semantic compression only under context pressure and off the critical interaction path where possible.
- Measure end-to-end time including retrieval, decompression, prompt construction, network transfer and remote prefill.
- Disable a compression strategy automatically if it increases P95 latency or causes quality/recall regression.

### G. IVS-0R benchmark and acceptance gates

| ID | Test | Acceptance evidence |
|---|---|---|
| C01 | Lossless round trip | byte-identical output, matching SHA-256 |
| C02 | Corruption/truncation | checksum/hash failure detected; no partial commit |
| C03 | Random chunk restore | target chunk restored without full archive decode |
| C04 | Bidirectional sync | same manifest and hashes after two-way exchange |
| C05 | Concurrent updates | no silent overwrite; conflicts retained |
| C06 | Context compression | exact fact/date/number/source recall unchanged on test corpus |
| C07 | Semantic retrieval | precision, recall, MRR/nDCG and contradiction recall measured |
| C08 | KV compression | task quality, perplexity where suitable, decode tok/s and memory |
| C09 | Latency | median/P95 end-to-end no regression against uncompressed baseline |
| C10 | Mobile sustained run | thermal, battery, peak RSS and recovery measured |
| C11 | Model/provider switch | canonical memory remains readable and portable |
| C12 | Privacy boundary | sensitive records excluded from remote package unless explicitly authorized |

Report compression ratio, encode/decode MB/s, random-access latency, CPU time, RAM peak, energy, prompt tokens, end-to-end latency and retrieval quality separately. Never report only the compression ratio.

### Evidence links

- Zstandard lossless streaming format: https://github.com/facebook/zstd/blob/dev/doc/zstd_compression_format.md
- Zstandard seekable frames: https://github.com/facebook/zstd/tree/dev/contrib/seekable_format
- LZ4 block/frame format and fast decoder: https://github.com/lz4/lz4 and https://github.com/lz4/lz4/blob/dev/doc/lz4_Frame_format.md
- KIVI, ICML 2024: https://proceedings.mlr.press/v235/liu24bz.html
- LLMLingua-2, ACL 2024 Findings: https://www.microsoft.com/en-us/research/publication/llmlingua-2-data-distillation-for-efficient-and-faithful-task-agnostic-prompt-compression/
- MemoryAgentBench, ICLR 2026: https://openreview.net/pdf/d521fe9beb913e6b527dd100f94b0329412ca274.pdf
- LiteKV, Information Processing & Management, Nov 2026: https://www.sciencedirect.com/science/article/pii/S0306457326002803
- TierKV, Sep 2026 preprint: https://arxiv.org/abs/2609.21172
- SealKV, Dec 2026 preprint: https://arxiv.org/abs/2612.02036

### Implementation status

This is a design specification only. No compressor, chunk store, synchronization protocol, semantic compressor, KV-cache backend or mobile benchmark has been implemented by adding this section. Performance and quality remain to be measured on the target Android device and each online provider.
