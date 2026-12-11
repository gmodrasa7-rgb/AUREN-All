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
