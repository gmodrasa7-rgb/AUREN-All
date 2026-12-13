# AUREN Computation-Graph Instruction Set Architecture (AUREN-CGISA) v1

**Status:** design specification. No cross-provider process corpus, measured frequency ranking, or runtime engine is currently claimed.

## 0. Correct target

The object to collect is not the final answer. It is the **observable computation process that transforms an input state into an output state**.

For each task, collect externally available and permitted artifacts:
- structured solution steps explicitly emitted by a model;
- tool/function calls and arguments;
- code, formulas, symbolic expressions and intermediate numeric values;
- retrieval/search operations and cited evidence;
- verifier outcomes, corrections and rejected branches;
- state transitions and dependencies between steps.

Private hidden chain-of-thought is not assumed to be accessible or necessary. A model that does not expose its internal reasoning can still contribute observable tool traces, structured intermediate results, code, and verifiable input/output transitions. Never infer hidden reasoning from a final answer.

## 1. Core concept: computation graph, not answer list

Represent each process as a directed, typed computation graph:
- **Node:** an operation, observation, decision, transformation, tool call, or verification.
- **Edge:** data dependency, control dependency, evidence dependency, or state transition.
- **Input/output ports:** typed values with units, schemas, provenance and constraints.
- **Invariant:** condition that must remain true across a transformation.
- **Precondition/postcondition:** when an operation is valid and what it guarantees.
- **Failure edge:** known invalid result, failed precondition, contradiction or recovery route.

A process is a graph or a sequence of graph transformations, not merely prose. Preserve both the original trace and its normalized graph.

## 2. How to find the intersection across AI systems

Given traces T1...Tn for the same task family:
1. **Task alignment:** group only tasks with equivalent goals, constraints, inputs and expected output semantics.
2. **Step segmentation:** parse each observable trace into atomic operations.
3. **Operation normalization:** map synonyms and syntax variants to typed canonical operators (e.g. “split into tens and units” and “rewrite 17 as 10+7”).
4. **Dependency alignment:** align not only step labels but their input/output dependencies and order constraints.
5. **Equivalence checking:** prove or test whether two operators/subgraphs preserve the same semantics under the same preconditions.
6. **Intersection extraction:** identify common nodes, common dependency motifs, and common subgraphs across independent traces.
7. **Complement extraction:** retain useful steps that appear in only one or a minority of traces; do not discard them by majority vote.
8. **Verification:** test every candidate step and whole path independently.
9. **Canonicalization:** produce a reusable process template with parameters, preconditions, invariants, alternatives and checks.
10. **Ranking:** rank patterns by observed recurrence and verified utility, separately.

Distinguish:
- **Exact intersection:** same normalized operator and dependency structure.
- **Semantic intersection:** different surface forms but equivalent operation under explicit assumptions.
- **Frequent motif:** recurring partial sequence/subgraph, not necessarily a complete solution.
- **Complementary branch:** a valid unique step that improves coverage or handles an edge case.
- **Disagreement motif:** paths diverge; preserve as a decision point with evidence, not flatten to one answer.

## 3. Example: multiplication as a reusable process

Task: calculate 17 × 24.

Trace A:
1. Decompose 24 → 20 + 4.
2. Distribute multiplication: 17×20 + 17×4.
3. Evaluate partial products: 340 + 68.
4. Add: 408.
5. Verify by an independent equivalent calculation.

Trace B:
1. Decompose 17 → 10 + 7.
2. Distribute: 10×24 + 7×24.
3. Evaluate: 240 + 168.
4. Add: 408.
5. Verify.

Trace C:
1. Apply a standard multiplication algorithm.
2. Produce 408.
3. Verify with a second method.

**What is common?**
- The exact decomposition is not common.
- Distribution is semantically common between A and B.
- Partial evaluation and accumulation are common at a higher abstraction level.
- Independent verification appears in all three, but the verification operator may differ.
- The result 408 is only the terminal output, not the principal reusable knowledge.

Canonical process template:
`multiply(a,b) → choose_decomposition → distribute → evaluate_terms → aggregate → verify`

Parameters select the decomposition strategy. The engine may retain several valid strategies and select the lowest-cost path for the actual input.

## 4. AUREN-CGISA: executable instruction architecture

The process atlas is compiled into a provider-neutral instruction set. This is an AUREN-defined virtual ISA, not a claim of compatibility with any vendor CPU ISA.

### Instruction record

Each opcode has:
- stable opcode ID and version;
- typed input/output operands and memory effects;
- preconditions, postconditions and invariants;
- deterministic / nondeterministic execution classification;
- verifier binding and failure/recovery behavior;
- cost metadata (latency, memory, energy, tool calls);
- provenance and evidence tier.

### Instruction classes

| Class | Example opcodes | Purpose |
|---|---|---|
| Data movement | `LOAD`, `STORE`, `COPY` | Move typed values and references |
| Parsing | `PARSE`, `TOKENIZE`, `STRUCT` | Convert input into typed structures |
| Normalization | `NORM`, `UNIT`, `CANON` | Canonicalize units, schemas and expressions |
| Graph operations | `SPLIT`, `MAP`, `JOIN`, `MERGE` | Build and transform dependency graphs |
| Computation | `ADD`, `MUL`, `REDUCE`, `SOLVE` | Execute deterministic or domain-specific operations |
| Retrieval | `SEARCH`, `FILTER`, `RANK` | Retrieve and order evidence |
| Control flow | `BRANCH`, `CALL`, `LOOP`, `HALT` | Select and sequence process paths |
| Verification | `ASSERT`, `CHECK`, `PROVE`, `DIFF` | Validate invariants and outputs |
| Recovery | `ROLLBACK`, `RETRY`, `REPAIR`, `RESUME` | Recover from failed operations |

These names are provisional opcode identifiers, not a finalized binary encoding.

### Compilation layers

1. **Trace IR:** normalized observable model/tool traces.
2. **Process Graph IR:** typed nodes, edges, constraints and provenance.
3. **AUREN-CGISA bytecode:** versioned opcodes, operands, branches and verifier references.
4. **Execution backends:** deterministic local runtime, domain kernels, or explicit calls to model/tool backends.
5. **Native lowering:** optional compilation of eligible numeric/vector kernels to ARM64/NEON or other host instructions. Natural-language judgment remains a model/tool operation.

Example:
```text
LOAD r0, input
PARSE r1, r0
NORM r2, r1
SPLIT r3, r2
MUL r4, r3.left, r3.right
CHECK r5, r4, independent_method
BRANCH r5 == PASS, commit, recover
commit: STORE result, r4
HALT
recover: ROLLBACK; REPAIR; RESUME
```

The runtime must not treat an opcode name as proof of correctness. Each instruction is checked against its declared types, preconditions, invariants and verifier.

## 5. Operator and process-table format (“like multiplication tables”)

Build a process atlas in layers:

### P0 — Atomic operator table
| Operator | Input → output | Preconditions | Invariant/check |
|---|---|---|---|
| Decompose | value → equivalent components | exact decomposition | components preserve original value |
| Normalize units | quantity(unit A) → quantity(unit B) | valid conversion factor | physical quantity preserved |
| Substitute | variable expression + binding → expression | type/domain compatible | substitution semantics preserved |
| Distribute | k(x+y) → kx+ky | algebraic domain permits | equivalence test |
| Aggregate | values → summary | valid collection | defined aggregation rule |
| Verify | candidate → pass/fail + evidence | independent checker | checker scope recorded |

### P1 — Frequent operator-pair/triple table
Examples: normalize → validate; decompose → distribute; retrieve → filter → rank; hypothesize → test → update; calculate → unit-check → independently verify.

### P2 — Reusable process motifs
Parameterized subgraphs that solve a recurring subproblem.

### P3 — End-to-end process templates
Complete verified workflows composed from P0–P2, with branches and recovery routes.

Each entry stores canonical operator IDs, typed ports, graph edges, frequency, independent provider families, success/failure rates, cost, latency, preconditions, invariants, tests, provenance, version and known counterexamples.

## 6. Ranking by process recurrence and utility

Publish separate leaderboards:
1. **Node frequency:** how often a canonical operator appears.
2. **Edge frequency:** how often one operator feeds another.
3. **Motif frequency:** how often the same ordered subgraph appears.
4. **Cross-family recurrence:** number of independent model families/providers exhibiting it.
5. **Verified process success:** proportion of applicable cases where the step/path is correct.
6. **Transfer utility:** performance on unseen tasks, inputs and domains.
7. **Efficiency:** wall-clock time, tool calls, tokens, memory and energy per verified solution.
8. **Robustness:** performance under perturbations, edge cases and adversarial counterexamples.
9. **Recovery quality:** ability to detect and repair a failed intermediate step.

A composite score may be added only after weights are calibrated on a held-out workload. Always expose its component metrics. Count unique tasks, not repeated retries or self-generated copies. Correlated models and shared prompts/sources do not count as independent votes.

## 7. The crucial distinction: common does not mean optimal

Three paths can share a slow or flawed method. A rare path may be faster, more reliable or necessary for an edge case.

Maintain:
- **Common path:** most recurrent verified process.
- **Best path:** lowest measured cost subject to correctness and safety constraints.
- **Robust path:** highest reliability across perturbations and boundary cases.
- **Fallback path:** known recovery strategy.
- **Minority insight:** valid complementary operation not present in the dominant path.

Select a path by measured objective (correctness, latency, compute, energy, risk), not frequency alone. Preserve alternative equivalent forms and use cost-aware extraction.

## 8. Graph equivalence and optimization

Use a layered representation:
- typed operator DAG / computation graph for dependencies;
- canonical operator vocabulary and schemas;
- equivalence classes for expressions or subgraphs proven equivalent;
- rewrite rules with explicit domain assumptions;
- cost model for latency, memory, energy, tool calls and numerical stability.

Equality saturation / e-graphs can retain many equivalent expressions and select a low-cost representative. It is suitable for algebraic/code expression optimization, but not a universal proof of equivalence for arbitrary natural-language or real-world workflows. Use domain-specific validators and formal proof where available.

Do not merge two nodes solely because their text embeddings are similar. Similarity proposes a candidate; typed signature, preconditions, semantics and test evidence decide equivalence.

## 9. Error and disagreement mining

Store failed paths as first-class data:
- first failing node and all downstream affected nodes;
- failure type: wrong assumption, bad retrieval, invalid transform, arithmetic error, unit mismatch, tool error, stale evidence, unsupported inference;
- whether the verifier detected it;
- minimal counterexample;
- repair operation and whether repair succeeded.

A process template is not promoted as verified if a required intermediate step is unverified. Evaluate step-level accuracy and path-level correctness; final-answer accuracy alone hides silent process failures.

## 10. AUREN execution architecture

1. **Trace adapters:** provider-neutral ingestion of permitted structured traces, tool events and outputs.
2. **Privacy gate:** remove personal/private material before shared aggregation; keep source records access-controlled.
3. **Trace parser:** convert observations into typed operator nodes and dependency edges.
4. **Canonicalizer:** normalize synonyms, schemas and equivalent expressions.
5. **Alignment engine:** align steps/subgraphs for comparable task families.
6. **Intersection/mining engine:** exact graph intersection, semantic equivalence candidates, frequent subgraph mining and minority-complement retention.
7. **Verifier suite:** deterministic tests, formal checks where possible, independent tools/models and authoritative evidence.
8. **Process atlas store:** versioned operator, motif and workflow registry.
9. **Cost-aware planner:** select common/best/robust/fallback process for a new input.
10. **Runtime monitor:** compare predicted and observed transitions; stop, branch or recover when invariants fail.
11. **IVS-0R ledger:** append-only provenance, test receipts, negative results, hashes and reproducible ranking snapshots.

## 11. IVS-0R validation

| Dimension | Metric / test |
|---|---|
| Trace parsing | node/edge precision and recall against annotated traces |
| Alignment | correct step alignment; false alignment rate |
| Intersection | exact and semantic intersection precision/recall |
| Equivalence | false-equivalence rate; proof/test coverage |
| Process quality | step accuracy, path success, first-failure localization |
| Generalization | held-out inputs, paraphrases, domains and model families |
| Ranking | NDCG/MRR for verified useful motifs; rank vs success correlation |
| Optimization | speedup and resource use at equal correctness |
| Robustness | perturbation, boundary and counterexample suites |
| Recovery | failure detection, rollback and successful repair rate |
| Privacy | no unauthorized cross-user or private trace aggregation |
| Reproducibility | deterministic rebuild from trace IDs, versions and hashes |

A successful result must improve held-out task performance or efficiency without increasing unsafe errors. Report confidence intervals and per-task-family results.

## 12. Research anchors

- **Process supervision / PRM800K:** evaluate intermediate steps rather than only final answers. https://arxiv.org/abs/2305.20050
- **MiPS (Findings EMNLP 2024):** model-induced process supervision and intermediate-step verification. https://aclanthology.org/2024.findings-emnlp.429/
- **TRACE (EACL 2026):** decomposes reasoning into auxiliary reasoning sets and dependency-aware paths; helps identify first failure steps. https://aclanthology.org/2026.eacl-long.166/
- **Beyond Consensus: Trace-Level Synthesis in Mixture of Agents (2026 preprint):** argues for trace-level synthesis and preserving complementary minority steps rather than answer voting. https://arxiv.org/abs/2605.29116
- **Equality Saturation:** e-graphs represent equivalent expressions and support cost-aware extraction. https://www.cs.cornell.edu/~ross/publications/eqsat/

These works motivate process-level evaluation and graph-level optimization. Their reported results do not establish that AUREN has already achieved such performance.

## 13. Implementation boundary and next experiment

This specification does not claim access to hidden internal model thoughts. First create a small opt-in benchmark of observable traces from several independently identified model families on identical tasks. Include arithmetic, unit conversion, code transformation, research synthesis and planning tasks.

For each task:
- collect structured traces and tool events where available;
- manually/automatically annotate operation nodes and dependencies;
- compute exact and semantic intersections;
- retain minority valid subgraphs;
- verify each step and complete path independently;
- compare the common path, best path and baseline model outputs on held-out inputs.

Only after this experiment should AUREN build a production process-atlas runtime. No actual cross-model frequency ranking is available until such traces have been collected.


## 14. Implemented reference slice: computation answer atlas (caller-vector checked)

The repository now includes a small, standard-library-only SQLite reference implementation in `cgisa_answer_atlas.py`. It separates two kinds of reuse:

### A. Exact result cache

- Cache key binds canonical JSON inputs, opcode ID/version, attributes, atlas schema and execution profile.
- Only an explicit allow-list of pure deterministic reference operations is eligible; verification, recovery, I/O, stochastic and unknown operations are excluded.
- A result is stored only after it matches a separately supplied reference value under explicit absolute/relative tolerances.
- Each entry stores a reference identifier, verification-method label, SHA-256 of the serialized result, creation time and optional TTL.
- Cache reads re-hash the result; corrupted entries are deleted and raise an error.
- Opcode/version invalidation is supported. Version/profile changes naturally produce different keys.
- No TTL is used by default for pure operations; callers can set one when the surrounding data or policy can become stale.

**Important evidence boundary:** `reference_id` and `verification_method` are provenance fields supplied by the caller. The library cannot prove that a reference was genuinely independent. IVS-0R must validate the reference source and independence claim before treating the cache entry as externally certified.

### B. Known-answer-vector-checked process templates

- A template is a parameterized, straight-line CGISA program, not a stored final answer.
- It is restricted to an allow-list of safe reference opcodes and JSON constants; no Python evaluation, arbitrary source, native code or plugin execution is accepted.
- Registration requires at least one known-answer vector; every supplied vector must pass before the template is stored.
- Template content is SHA-256 checked before execution.
- Template IDs are immutable: changed program bytes or versions require a new ID, preserving historical identity.
- Runtime observations record success and latency separately. Ranking exposes recurrence, success rate, 95% Wilson lower bound and latency as separate fields. The lower bound reduces over-ranking of templates with perfect but tiny samples; popularity is not treated as correctness. The Wilson method is a finite-sample binomial interval, not a guarantee about future distribution shift. Reference: Brown, Cai & DasGupta, “Interval Estimation for a Binomial Proportion” (2001): https://pmc.ncbi.nlm.nih.gov/articles/PMC2706447/.

### C. Explicit non-goals and limits

- This is a reference implementation, not yet an AUREN-9 integration, mobile background service, distributed synchronization service, MLIR compiler, ARM64 native backend or GPU/NPU runtime.
- The initial template interpreter is straight-line and does not yet implement branch/loop control-flow templates.
- The reference runtime's current numeric operations and verifier are intentionally narrow. Floating-point tolerance handling for nested structured outputs, NaN/Inf policies, dtype/shape contracts and formal proofs need further work.
- A caller-provided reference value is not itself proof of independent verification. Evidence provenance and reviewer separation remain IVS-0R responsibilities.
- A cache hit is correct only within the full key scope. Any omitted semantic input, unit, locale, model/runtime version, external state or backend behavior can cause an unsound hit; such operations must not be cached until those inputs are represented.
- No latency improvement is claimed until repeatable benchmarks compare cold execution, warm cache hits and template execution at equal correctness.

### D. Current acceptance tests

The CI suite now covers exact-cache hit/miss, key separation by version/attributes/profile, rejection of failed or unapproved cache writes, provenance requirement, TTL expiry, invalidation, corruption detection/removal, finite tolerance and TTL checks, JSON-only template inputs, known-answer vector checks and runtime-measured execution records, unsafe-opcode rejection, immutable template IDs, and uncertainty-aware usage/success/latency ranking. These are software regression tests, not external independent verification, device benchmarks or proof of production security.


## 15. Privacy-minimized computation trace mining (implemented reference slice)

The new `cgisa_trace_atlas.py` module records structural computation traces and mines recurring instruction sequences. It does **not** capture model prompts, responses, tensor values, weights, file paths, provider names or arbitrary free text.

### Trace intake contract

Each trace contains only:
- opaque `trace_id` and `source_id` tokens;
- schema version;
- ordered CGISA operation IDs and versions;
- input/output references, dtype and shape;
- a restricted allow-list of structural attributes (axis, layout, dtype, rounding, etc.).

Unknown fields, raw values, free-form strings, unknown attributes, invalid SSA references, non-finite metadata and oversized traces are rejected. Source identifiers are opaque caller-provided tokens; their uniqueness/independence must be checked by the collector and IVS-0R.

### Normalization and mining

- SSA/register names are alpha-renamed to stable `argN` and `vN` references, so irrelevant temporary names do not split equivalent traces.
- Operand order is canonicalized only for scalar integer addition/multiplication with matching integer dtypes and scalar shapes. Floating-point operand order and all unapproved transformations are preserved.
- Operation frequency reports occurrences, distinct traces and distinct source tokens separately.
- Contiguous 2–8 operation patterns are mined. A pattern becomes a candidate only when it appears in at least two distinct source tokens by default.
- Candidate records are explicitly `candidate`; observation frequency never promotes executable templates. A separate known-answer verification and IVS-0R review gate is required.

### Observability boundary

OpenTelemetry's GenAI conventions define spans, inference duration, token usage and tool operations. These are useful for observing model/API-level activity, but they do not expose every internal matrix, reduction or attention kernel. CGISA operation traces must therefore come from an instrumented compiler/runtime or explicit operator graph; they cannot be reconstructed reliably from natural-language answers alone. Input/output content fields are optional and potentially sensitive, so this atlas does not ingest them.

### Current limitations

- This first miner extracts contiguous operation n-grams, not arbitrary graph isomorphism or full equality saturation.
- `source_id` is a caller-supplied pseudonymous token, not proof of an independent implementation or provider.
- The miner does not infer hidden model reasoning or chain-of-thought.
- No real multi-provider trace corpus has yet been ingested; therefore no empirical cross-model common-operation leaderboard or speedup is claimed.
- Trace observations do not execute code and cannot be promoted without independent known-answer tests.

### Research references

- OpenTelemetry GenAI inference spans and metrics: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/client-inference.md
- OpenTelemetry GenAI span content/privacy guidance: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-spans.md
- MLIR canonicalization and CSE: https://mlir.llvm.org/docs/Canonicalization/
- MLIR Transform Dialect: https://mlir.llvm.org/docs/Dialects/Transform/
- MLIR Linalg transformations: https://mlir.llvm.org/docs/Dialects/Linalg/
- Equality saturation / e-graphs (egg, POPL 2021): https://popl21.sigplan.org/details/POPL-2021-research-papers/23/egg-Fast-and-Extensible-Equality-Saturation
- MLPerf Tiny reproducibility rules: https://github.com/mlcommons/tiny/blob/master/benchmark/MLPerfTiny_Rules.adoc


### Candidate-to-template bridge (implemented, deliberately narrow)

The trace miner can now turn a mined candidate into a **proposal**, not an executable template. The initial bridge accepts only straight-line scalar integer `add`, `sub` and `mul` patterns with matching `i8/i16/i32/i64/u8/u16/u32/u64` scalar contracts and no unsupported attributes. It carries explicit input/output register contracts into the proposal.

The answer atlas enforces those integer ranges during known-answer registration and every template execution. Overflow is rejected rather than silently wrapped. Registration means only that caller-supplied known-answer vectors passed; it is not independent verification. External independent review and implementation-specific evidence are still required before native/backend promotion. Floating-point, tensor, mixed-dtype, asynchronous, side-effecting and control-flow patterns remain non-promotable through this bridge.

This restricted bridge is intentionally conservative: it demonstrates the complete observation → normalization → cross-source candidate → typed proposal → known-answer verification path without claiming a general compiler or unsafe semantic equivalence.


## 16. Correctness-gated benchmark harness (implemented)

`cgisa_benchmark.py` provides a standard-library microbenchmark runner for equivalent callable implementations:
- warm-up and repeated steady-state measurements;
- interleaved case ordering to reduce systematic order bias;
- per-sample correctness comparison against a reference output;
- median, p95, mean, min and max latency;
- output SHA-256, Python/runtime and target-profile metadata;
- fail-closed behavior on any incorrect result.

This is a measurement harness, not an optimization. It measures the supplied callable in the current host process. Cold-start, energy, thermal throttling, battery draw and native accelerator behavior require separate device instrumentation. MLPerf Tiny requires reproducibility and public benchmark details; comparisons must hold workload, semantics, accuracy and target conditions constant.

Reference: https://github.com/mlcommons/tiny/blob/master/benchmark/MLPerfTiny_Rules.adoc
