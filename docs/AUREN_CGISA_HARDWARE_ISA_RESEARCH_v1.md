# AUREN-CGISA Hardware ISA and AI Kernel Research v1

**Status:** research-backed architecture specification and initial registry proposal. This is not a native CPU ISA, hardware firmware, production compiler, or measured performance result.

## Executive decision

AUREN should **not** reimplement x86, AArch64, RISC-V, PTX, AMDGPU, or vendor NPU instruction sets. It should define a stable, typed, hardware-neutral semantic instruction layer and lower eligible operations through existing compiler stacks and vendor runtimes.

Recommended division:
- **AUREN-CGISA:** semantic operation IDs, process graphs, execution contracts, cost-aware planning, verification and recovery.
- **MLIR:** primary extensible multi-level compiler IR and transformation infrastructure.
- **LLVM:** CPU/native code generation where supported.
- **IREE / ExecuTorch:** candidate deployment runtimes for ML inference; choose per target and model.
- **ONNX:** model interchange/operator semantics where applicable, not the complete runtime ISA.
- **Vendor backends:** CUDA/PTX, ROCm/AMDGPU, Vulkan, QNN/HTP, Core ML, OpenVINO, etc. according to hardware and licensing/support.

This avoids a second incompatible compiler stack and preserves high-level tensor semantics until target selection.

## 1. Research scope and source hierarchy

Primary source hierarchy:
1. Official ISA manuals and vendor programming references.
2. Official compiler/runtime documentation and support matrices.
3. Peer-reviewed compiler/architecture research.
4. Maintainer repositories, issue trackers and engineering discussions.
5. Secondary tutorials only for navigation, never as sole evidence for a compatibility claim.

### Hardware ISA families

| Family | Architecture / programming layer | Useful capabilities | Critical caveat |
|---|---|---|---|
| Intel/AMD CPU | x86-64, SSE/AVX/AVX-512 where supported, AMX on supported processors | scalar, SIMD, fused arithmetic, matrix/tile operations, atomics and memory ordering | feature support is per CPU model and OS-enabled state; CPUID alone may not establish OS register-state enablement |
| Arm CPU | AArch64, NEON/Advanced SIMD, optional SVE/SVE2, optional SME/SME2 | scalar, fixed/scalable vectors, dot products, matrix tiles, atomics and barriers | extensions are optional; runtime feature detection and OS context support required |
| RISC-V CPU | base integer ISA plus optional M/A/F/D/C/V and other extensions | modular scalar, atomics, floating point, vector operations | do not assume V or any extension on all RISC-V implementations |
| NVIDIA GPU | CUDA programming model, PTX virtual ISA, target-specific SASS | SIMT, warp operations, shared memory, async copies, tensor/matrix operations | PTX is a virtual ISA; actual support and scheduling depend on target SM and compiler |
| AMD GPU | ROCm/HIP and AMDGPU ISA | wavefront execution, vector/scalar registers, LDS, matrix instructions on supported generations | wave size, instruction availability and matrix capabilities vary by architecture |
| Qualcomm mobile SoC | Kryo CPU, Adreno GPU, Hexagon DSP/HTP via QNN/AI Engine Direct | CPU kernels, GPU delegation, NPU/DSP graph execution | QNN is a supported API/runtime path, not a promise that arbitrary custom native instructions are accessible |
| Apple | CPU/GPU and Neural Engine through Metal/Core ML | delegated model execution and graph optimization | Neural Engine instruction encoding is not a portable public ISA |
| Google TPU | XLA/JAX/PyTorch compiler path and TPU runtime | systolic/matrix-oriented accelerator execution | compiler/runtime abstractions are the usable interface; not a universal public instruction vocabulary |

### Official reference index

- Intel 64 and IA-32 Software Developer Manuals: https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html
- Intel ISA extensions and intrinsics: https://www.intel.com/content/www/us/en/developer/tools/isa-extensions/overview.html
- Arm A-profile architecture, A64, NEON, SVE/SVE2, SME: https://www.arm.com/architecture/learn-the-architecture/a-profile
- RISC-V specifications: https://riscv.org/technical/specifications/
- NVIDIA PTX ISA: https://docs.nvidia.com/cuda/parallel-thread-execution/
- AMD GPU ISA documentation: https://gpuopen.com/amd-isa-documentation/
- MLIR language reference: https://mlir.llvm.org/docs/LangRef/
- MLIR dialects: https://mlir.llvm.org/docs/Dialects/
- IREE: https://iree.dev/
- ONNX operators: https://onnx.ai/onnx/operators/
- Qualcomm AI Engine Direct / QNN: https://docs.qualcomm.com/bundle/publicresource/topics/80-87189-1/0_2_0.html
- ExecuTorch Qualcomm backend: https://docs.pytorch.org/executorch/stable/backends-qualcomm.html

## 2. Important correction: semantic operation is not native opcode

AUREN-CGISA operations must be defined by mathematical/operational semantics, not by a superficial one-to-one mapping between mnemonic strings.

Examples:
- AUREN `CG.MATMUL` may lower to CPU loops, NEON/SVE/SME kernels, x86 vector/AMX kernels, CUDA MMA, AMD matrix instructions, or QNN HTP graph operations.
- AUREN `CG.FMA` must specify whether fused rounding is required. It cannot silently substitute separate multiply and add if numerical semantics differ.
- AUREN `CG.REDUCE_SUM` must specify reduction order/precision policy because floating-point addition is not associative.
- AUREN `CG.COPY_ASYNC` must return a completion token and require an explicit wait/dependency before consumers access the destination.
- AUREN `CG.ATTENTION` is a composite tensor operation, not a single CPU instruction.

The compiler may fuse, split, reorder, tile, vectorize, or delegate only when the declared semantics and numerical error contract permit it.

## 3. Proposed semantic instruction classes

Opcode IDs are stable namespaced identifiers. Mnemonics are readable aliases and may change without changing the opcode ID.

| Class | Canonical operation IDs | Meaning |
|---|---|---|
| Data / memory | `cg.mem.load`, `cg.mem.store`, `cg.mem.copy`, `cg.mem.prefetch`, `cg.mem.alloc`, `cg.mem.free` | typed memory effects and lifetimes |
| Scalar arithmetic | `cg.scalar.add`, `sub`, `mul`, `div`, `fma`, `min`, `max`, `sqrt`, `exp`, `log` | scalar numeric operations |
| Vector | `cg.vector.map`, `reduce`, `gather`, `scatter`, `shuffle`, `dot` | lane-wise and vector operations |
| Tensor | `cg.tensor.matmul`, `conv`, `transpose`, `reshape`, `broadcast`, `slice`, `concat` | multidimensional tensor transformations |
| Neural network | `cg.nn.attention`, `softmax`, `layer_norm`, `rms_norm`, `activation`, `embedding`, `rope` | model-level operators |
| Quantization | `cg.quant.quantize`, `dequantize`, `requantize`, `pack`, `unpack` | explicit scale/zero-point and rounding operations |
| Sparse | `cg.sparse.gather`, `scatter`, `segment_reduce`, `block_sparse_matmul` | sparse/irregular data paths |
| Control | `cg.ctrl.branch`, `call`, `loop`, `dispatch`, `return`, `halt` | graph and program control |
| Parallel / sync | `cg.parallel.fork`, `join`, `barrier`, `wait`, `signal` | dependency and concurrency semantics |
| Verification | `cg.verify.assert`, `compare`, `invariant`, `checksum`, `replay` | validation and audit |
| Recovery | `cg.recover.rollback`, `retry`, `fallback`, `resume` | explicit fault handling |
| Process / AI | `cg.process.parse`, `normalize`, `retrieve`, `infer`, `plan`, `critique`, `synthesize` | higher-level observable reasoning workflows; not native CPU instructions |

## 4. Mandatory instruction contract

Every operation must declare:

1. Stable ID and semantic version.
2. Operand count, type, shape/rank, layout, stride and alignment constraints.
3. Input/output aliasing and mutability rules.
4. Memory space and side effects.
5. Numeric behavior: rounding, overflow, saturation, NaN/Inf, determinism and allowed error.
6. Preconditions, postconditions and invariants.
7. Synchronous/asynchronous behavior and completion dependencies.
8. Required hardware features and legal fallback.
9. Cost model: latency, throughput, memory traffic, scratch bytes, energy estimate and launch overhead.
10. Verifier/test suite, provenance, specification version and known unsupported cases.

No optimizer may discard these contracts.

## 5. Compiler pipeline

```text
Model / task / permitted observable trace
                 |
                 v
       Frontend + trace adapters
                 |
                 v
       AUREN Process Graph IR
       (typed nodes, evidence, provenance)
                 |
                 v
       AUREN Tensor/Compute IR
       (shapes, dtypes, layouts, effects)
                 |
                 v
       Canonicalization + legality checks
                 |
                 v
       Cost model + partitioner + scheduler
          /             |              \
         v              v               v
     CPU backend     GPU backend      NPU backend
     LLVM/MLIR       MLIR/IREE/        QNN/Core ML/
     XNNPACK         CUDA/ROCm/VK      vendor runtime
          \             |              /
                 v
       Runtime + verifier + IVS-0R
                 |
                 v
       Telemetry (opt-in) and atlas update
```

### Recommended compiler strategy

- Use MLIR as the primary extensible IR and transformation substrate.
- Use LLVM for supported native CPU targets.
- Use IREE for suitable cross-platform ML deployment where its current backend/import support matches the target.
- Use ExecuTorch for mobile PyTorch deployment and backend delegation.
- Use ONNX as an interchange/operator reference, not as the only internal representation.
- Use vendor SDKs for proprietary accelerators. Do not reverse-engineer or claim direct access to closed instruction sets.
- Keep AUREN Process Graph IR separate from AUREN Tensor/Compute IR. An AI research workflow graph and a tensor kernel graph have different semantics and verification needs.

## 6. Runtime hardware discovery and dispatch

At startup, collect a capability record:
- architecture and ABI;
- CPU feature bits and OS-enabled vector state;
- GPU API/device/driver and supported shader/compute features;
- NPU backend availability, supported ops, data types, shapes and firmware/runtime versions;
- memory limits, thermal/power policy and concurrent load;
- compiler/runtime versions.

Dispatch sequence:
1. Check semantic legality.
2. Check backend operator coverage and exact dtype/shape constraints.
3. Estimate end-to-end cost, including transfer, quantization, layout conversion, compilation/cache miss and synchronization.
4. Select the lowest-cost legal backend.
5. Keep unsupported graph fragments on a fallback backend.
6. Validate output and record the actual backend/kernel.
7. Fall back on failure or thermal/memory pressure.

Do not route an entire model to GPU/NPU merely because an accelerator exists. Partition by supported subgraph and total cost.

## 7. Numerical and concurrency hazards

- Floating-point reassociation and reduction order can change results.
- FMA can produce a different rounded result from separate MUL then ADD.
- INT8/INT4 require scale, zero point, axis, rounding and saturation semantics.
- FP16/BF16/FP32 accumulation choices affect accuracy.
- Attention and normalization can be memory-bandwidth bound.
- Tensor layout changes and host/device transfers can erase accelerator gains.
- Async copies require explicit completion and memory visibility.
- Barrier/fence semantics differ across CPU/GPU programming models.
- Atomic operations and race freedom must be specified.
- Dynamic shapes, ragged batches and sparse tensors can make a nominally fast kernel unusable.

Therefore, instruction equivalence requires more than matching outputs on one example. Use property tests, adversarial shapes, error bounds and independent reference implementations.

## 8. Mobile Snapdragon target profile

A relevant mobile target is Qualcomm SM8550 (Snapdragon 8 Gen 2). Public ExecuTorch/QNN documentation lists SM8550 as a verified Qualcomm target and identifies the QNN path to Hexagon/HTP; some versions also document Adreno GPU delegation. This does **not** guarantee every model/operator is supported on a specific handset or firmware.

For a Galaxy S23 Ultra-class SM8550 device, the proposed backend order is a hypothesis to benchmark, not a performance claim:
- CPU: portable kernels / XNNPACK, with Arm-optimized kernels where compatible.
- GPU: Vulkan or QNN GPU delegation only where operator coverage and driver/runtime support are verified.
- NPU/HTP: QNN backend for supported static subgraphs, with AOT compilation and compatible QNN SDK.
- CPU fallback: always available for unsupported fragments.

Practical constraints:
- QNN toolchains may require a host build environment and Android deployment tooling; smartphone-only use is not assumed to be sufficient for compilation.
- Android thermal throttling, battery and memory pressure must be measured.
- Record device model, SoC, firmware, Android version, QNN SDK, backend, compiler and model hash in every benchmark.
- Do not assume an Android application can access raw HTP instructions or install arbitrary firmware.

## 9. Performance model and benchmark protocol

Measure end-to-end latency, not just kernel time.

For each candidate backend and workload, record:
- cold compile / first-run time;
- warm-up and steady-state p50/p90/p95 latency;
- tokens/s or samples/s where relevant;
- peak resident memory and scratch allocation;
- bytes moved and host/device transfer time;
- energy/battery and thermal state;
- numerical error versus a high-precision/reference implementation;
- compilation/cache hit rates;
- fallback frequency and failure rate.

Compare at equal correctness and equal workload. Use repeated randomized order, fixed input corpus, device thermal stabilization and confidence intervals. Include small, medium, large, dynamic and edge-case shapes. A speedup is accepted only if end-to-end latency or energy improves without violating correctness, reliability or memory constraints.

## 10. Security, privacy and provenance

- No raw private prompts or user traces enter a shared atlas by default.
- Keep raw traces locally/access-controlled; publish only de-identified, consented, minimal derived operator statistics.
- Treat model/tool output as untrusted data, never as executable instructions.
- Validate bytecode before execution; no arbitrary native code generation from untrusted traces.
- Use capability-based backend permissions and bounded memory/time budgets.
- Sign or hash compiler artifacts and retain source/spec/compiler/runtime versions.
- IVS-0R records source evidence, test vectors, negative results, benchmark environment and recovery outcomes.

## 11. IVS-0R acceptance gates

| Gate | Test | Failure disposition |
|---|---|---|
| G1 Semantics | typed contracts and reference tests | reject opcode |
| G2 Numerical | dtype-specific error bounds and edge cases | restrict precision/backend |
| G3 Legality | feature/operator/shape capability checks | compile fallback |
| G4 Memory | aliasing, bounds, lifetime, race and async-token tests | reject schedule |
| G5 Performance | end-to-end benchmark at equal correctness | do not promote |
| G6 Robustness | thermal, memory pressure, dynamic shape and device-loss tests | fallback/recover |
| G7 Privacy | no unauthorized trace or data export | block ingestion |
| G8 Reproducibility | repeatable build, artifact hashes, benchmark metadata | mark indeterminate |
| G9 Portability | at least two independent backend families | keep experimental |
| G10 Recovery | injected backend failure and fallback correctness | block release |

## 12. Initial implementation sequence

1. Freeze the semantic opcode registry and JSON Schema.
2. Implement registry validation and a reference interpreter for deterministic scalar/tensor subset.
3. Add golden vectors and property-based tests.
4. Add MLIR import/export bridge for the supported subset.
5. Add CPU backend first; measure baseline.
6. Add one GPU backend, then one NPU backend with operator capability manifests.
7. Implement partitioning and cost-based dispatch.
8. Add mobile thermal/energy telemetry and fallback tests.
9. Only then consider bytecode serialization, JIT/AOT policy and automatic process-atlas mining.

**Explicitly not implemented by this specification:** native ISA encoding, a production JIT, automatic multi-vendor dispatch, proprietary NPU instructions, a complete optimizer, or measured device speedups.

## 13. Research findings and design consequences

| Finding | Consequence for AUREN |
|---|---|
| MLIR supports multi-level IR and target-specific lowering | reuse MLIR rather than invent a complete compiler IR stack |
| IREE carries scheduling and execution logic toward CPU/GPU targets | evaluate it as a deployment backend, not as AUREN's semantic registry |
| ExecuTorch delegates supported model portions to CPU/GPU/NPU backends | use subgraph delegation and preserve fallback |
| Qualcomm QNN covers supported Qualcomm accelerator paths | treat QNN as API/runtime boundary; do not claim raw ISA access |
| PTX async copies require explicit completion/wait before consumption | model async tokens and memory visibility in CGISA |
| Arm has NEON, SVE/SVE2 and optional SME/SME2 | feature-gated lowering; never assume all Arm CPUs share extensions |
| ONNX operators are versioned | pin operator-set versions and semantics |
| Hardware performance is often limited by data movement and irregular operators | cost model includes transfers, layout, memory and launch overhead, not FLOPs alone |

## 14. Open questions / unresolved

- Exact legal/licensing constraints for redistributing vendor instruction descriptions and SDK headers.
- Current device-specific QNN and Vulkan support on the user's exact firmware.
- Full RISC-V and AMDGPU operation mapping beyond the first registry subset.
- Cross-backend floating-point equivalence tolerances per operator.
- Energy measurement access on Android without privileged APIs.
- Whether a custom bytecode offers measurable benefit over MLIR/IREE/ExecuTorch graph execution.
- Actual cross-model process traces and frequencies; no empirical corpus is yet available.


## 15. Additional primary-source verification (2026-12-12)

The current ExecuTorch backend documentation and implementation clarify several previously underspecified constraints:

- Backend delegation is partition-based. The Qualcomm QNN partitioner groups only nodes that pass backend capability checks; unsupported fragments remain eligible for portable CPU fallback. Therefore AUREN dispatch must operate on subgraphs, not assume whole-model accelerator support.
- HTP support is architecture- and operator-specific. The current partitioner checks HTP architecture gates, dtype support, data-dependent shapes and operation-specific constraints. A generic `supports(opcode)` boolean is insufficient; capability queries must include SoC/HTP generation, SDK/runtime version, dtype, shape, quantization and layout.
- QNN model artifacts are SDK/runtime sensitive. The SDK used for AOT compilation must be compatible with the deployed runtime; version mismatch can prevent context creation. Record and validate both versions in the artifact manifest.
- Custom QNN operators require the Qualcomm AI Engine Direct SDK and matching Hexagon SDK/tools. Do not make custom HTP kernels the initial implementation path.
- ExecuTorch recommends backend-specific exported artifacts for each target. AUREN should keep one canonical semantic graph and generate separately validated backend artifacts, rather than assuming one binary runs optimally everywhere.
- MLIR Transform and Linalg documentation show that vectorization, tiling, fusion and GPU mapping have legality constraints and can fail for unsupported dynamic shapes or IR forms. Transformations must return explicit success/failure and preserve a legal fallback path.

References:
- ExecuTorch backend partitioning and CPU fallback: https://docs.pytorch.org/executorch/stable/backends-section.html
- Qualcomm QNN partitioner, capability checks and HTP backend: https://docs.pytorch.org/executorch/stable/backends-qualcomm.html
- Qualcomm operator implementation/support matrix: https://github.com/pytorch/executorch/tree/main/backends/qualcomm/builders
- Qualcomm custom operator requirements: https://github.com/pytorch/executorch/tree/main/examples/qualcomm/custom_op
- MLIR Transform dialect: https://mlir.llvm.org/docs/Dialects/Transform/
- MLIR Linalg lowering: https://mlir.llvm.org/docs/Dialects/Linalg/

### Revised execution order

1. Reference interpreter and semantic conformance tests (portable, CPU-only).
2. Capability-manifest schema and backend compatibility checker.
3. MLIR lowering for a narrow deterministic tensor subset.
4. CPU backend baseline and differential tests.
5. Qualcomm QNN/HTP delegation only for explicitly supported partitions.
6. GPU backend, then cross-backend scheduler after benchmark data exists.

This order avoids prematurely implementing vendor-specific kernels before the semantic contract and reference behavior are stable.
