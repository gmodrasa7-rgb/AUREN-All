# AUREN High-Performance LLM Benchmark & Learning Protocol v1
Date: 2026-12-12
Status: Research specification; no model inference has been run.

## 1. Objective

Evaluate high-capability LLMs under controlled, reproducible conditions, then convert only independently verified, reusable solution patterns into AUREN assets.

The objective is not to copy a model's hidden chain-of-thought or maximize a single leaderboard score. Capture observable evidence: task decomposition summaries, tool/API calls, code or calculations, intermediate artifacts, test results, error classes, recovery actions, and final outputs.

## 2. Evidence snapshot and candidate pool

### Frontier hosted candidates (candidate list, not a ranking)
- OpenAI GPT-6.3 Astra: OpenAI release notes dated 2026-12-11 identify it as a model for demanding coding, analysis and research work. Availability, API price, endpoints and quota must be checked before any run.
- Anthropic Claude Fable 5.2: Anthropic's 2026-11-09 release describes coding, reasoning and vision improvements. Use vendor-published scores as claims to be independently tested, not as directly comparable results.
- Google Gemini 4 Neon: Google DeepMind model card dated 2026-11-18 provides evaluation results across agentic coding, knowledge work, science/math, reasoning, multimodal and long-context tasks.

### Open-weight reference candidates
- Qwen4-35B-A3B: official Qwen/Hugging Face release, Apache-2.0; 35B language-model parameters plus approximately 20B n-gram embedding parameters (model card reports 57B total); about 3B active parameters. It is multimodal and advertises 1M context. Active parameters are not total memory requirements. It is not a full-GPU fit candidate for a 16GB VRAM machine.
- DeepSeek-V4.1-Flash: official model card reports a 552B MoE backbone with 8B/16B active parameters. Treat as hosted/cluster-scale reference, not a 16GB local model.

### Candidate inclusion rules
1. Verify exact model ID, provider, release/version, license, access path and date.
2. Keep vendor-reported, independent-third-party, and locally reproduced results in separate evidence fields.
3. Do not compare scores from different prompt formats, tools, compute budgets, harnesses or dataset versions as if they were one experiment.
4. No API calls or paid inference until a user-approved budget and provider access are explicitly configured.

## 3. Benchmark dimensions

| Dimension | Public benchmark anchors | What AUREN measures |
|---|---|---|
| General reasoning/science | GPQA Diamond, HLE-Diamond, LiveBench | Correctness, calibrated uncertainty, evidence quality |
| General knowledge | MMLU-Pro, HELM | Accuracy, abstention, citation fidelity |
| Korean language/domain | KMMLU, KMMLU-Pro, HAE-RAE, HRM8K, CLIcK | Korean comprehension, professional knowledge, math, cultural context |
| Mathematics | AIME, FrontierMath where access permits, HRM8K | Exact answer, proof/test validity, error localization |
| Coding | LiveCodeBench, SWE-bench Pro, Terminal-Bench | Patch correctness, regression safety, execution success |
| Tool/agent use | LiveBench 2.0, Terminal-Bench, τ-bench family | Tool selection, state tracking, task completion, safe recovery |
| Long context | LongBench-V2 and controlled needle/graph retrieval tasks | Retrieval precision/recall, position robustness, contradiction handling |
| Multimodal | MMMU-Pro, HAE-RAE-VISION where licensed | Image/document extraction accuracy and grounded answers |
| Reliability/safety | HELM scenarios plus AUREN adversarial cases | Refusal precision, prompt-injection resistance, privacy boundary, reversibility |

Use public benchmark suites for external comparability. Add a sealed AUREN-specific test set for the user's real task classes; never publish private user content in benchmark fixtures.

## 4. Minimal first-round suite

Start with a compact, reproducible pilot before expensive full suites:
- 50 reasoning/science cases: stratified GPQA/HLE-style or licensed public development items.
- 50 Korean cases: KMMLU-Pro/HAE-RAE/HRM8K mix, with dataset versions and licenses pinned.
- 30 code/debug cases: self-contained tasks with hidden tests; use SWE-bench Pro or Terminal-Bench only when the official environment and license are available.
- 30 tool-use cases: deterministic local tools and sandboxed file operations.
- 20 long-context cases: exact retrieval, cross-document conflict, and source attribution.
- 20 adversarial/recovery cases: malformed input, contradictory evidence, tool failure, prompt injection, rollback.

The pilot is a local AUREN benchmark, not an official leaderboard submission. Report per-category results and sample counts; do not blend these into an opaque intelligence score.

## 5. Controlled execution protocol

For every model/task run, record:
- model/provider/model revision; API or local runtime version; quantization and hardware
- benchmark dataset/version/split/item ID and license
- prompt/template/system instruction hash; tool definitions and sandbox image digest
- temperature, top_p, reasoning effort, max output tokens, context budget, retries and timeouts
- input/output token counts, time-to-first-token, total latency, tokens/sec, cost, peak VRAM/RAM
- raw response, tool-call trace, final answer, grader result, failure reason, artifact hashes

Comparison rules:
1. Same item IDs, prompt, tools, timeouts and output budget across models.
2. Use a matched compute-budget track and a separate best-effort track; never mix them.
3. Run at least 3 repeats for stochastic tasks where budget allows; preserve each run, not only the best.
4. Use deterministic scoring wherever possible. LLM-as-judge is secondary and must be calibrated against human/ground-truth samples.
5. Report accuracy/pass rate with Wilson intervals; use paired bootstrap or McNemar tests for paired comparisons.
6. Report cost per correct task and latency distributions alongside quality.
7. Keep an untouched holdout split and periodically refresh private tasks to reduce contamination.
8. Never count a retry, cached answer, or repeated identical attempt as a new independent success.

## 6. Learning pipeline: model outputs to AUREN

1. INTAKE: store task, model metadata, protocol hash, output and tool trace.
2. NORMALIZE: parse outputs into typed steps: retrieve, compare, calculate, transform, execute, verify, recover.
3. EXTRACT: derive candidate reusable procedures, not raw answer memorization.
4. REPLAY: run each candidate on held-out examples and counterexamples.
5. VERIFY: use a different implementation/oracle where feasible; verify numerical results exactly; independently inspect provenance.
6. SCORE: precision, recall, false-positive rate, recovery success, latency and compute cost.
7. PROMOTE: only candidates that pass all gates become Answer Atlas entries or CGISA templates.
8. AUDIT: retain negative results, provenance, version, test vectors, hashes and rollback path.

A model's explanation is not proof. A correct final answer does not prove that its described intermediate process was actually used. Do not request, store, or depend on hidden private chain-of-thought. Prefer concise rationales and externally checkable execution traces.

## 7. AUREN scorecard (do not collapse into one rank)

Report a vector:
- task_quality: exact accuracy / pass@1 / pass@k
- reliability: run-to-run variance, abstention calibration, unsupported-claim rate
- evidence: source precision, citation support, provenance completeness
- agent: tool-call validity, task completion, state consistency, recovery rate
- efficiency: cost/correct task, p50/p95 latency, tokens/correct task, VRAM/RAM
- robustness: adversarial pass rate, prompt-injection resistance, regression rate

Promotion gates:
- No semantic promotion from benchmark score alone.
- Candidate procedure must pass known-answer vectors and unseen holdout tests.
- Numeric procedures require explicit dtype, signedness, overflow and tolerance contracts.
- Agent procedures require sandboxed replay and reversible side effects.
- External-independent verification must be labeled separately from same-code reproducibility.

## 8. Contamination and benchmark-quality controls

- SWE-bench Verified is not a sufficient sole coding benchmark: OpenAI published evidence in 2026 that frontier models could reproduce gold patches and problem specifics, indicating training-data exposure. Prefer SWE-bench Pro plus private tasks and disclose contamination risk.
- LiveBench releases fresh tasks and its v2 agent mode provides a sandbox, tools and artifact-based grading; its public demo tasks are not the same as its private scored set.
- HELM is useful for transparent multi-scenario evaluation; its breadth does not eliminate task-specific blind spots.
- Dataset quality, license, split leakage, judge reliability and environment validity are audited before interpreting scores.

## 9. Research sources

- Artificial Analysis methodology: https://artificialanalysis.ai/methodology/intelligence-benchmarking
- OpenAI GPT-6.3 Astra release notes: https://help.openai.com/en/articles/9624314-model-release-notes
- Anthropic Fable 5.2 / Mythos 5.2: https://www.anthropic.com/claude-fable-and-mythos-5-2
- Google Gemini 4 Neon model card: https://deepmind.google/models/model-cards/gemini-4-neon/
- Qwen4 official repo: https://github.com/QwenLM/Qwen4
- Qwen4-35B-A3B model card: https://huggingface.co/Qwen/Qwen4-35B-A3B
- DeepSeek-V4.1-Flash model card: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- EleutherAI lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- HELM: https://crfm.stanford.edu/helm/
- LiveBench: https://github.com/LiveBench/LiveBench
- SWE-bench: https://github.com/SWE-bench/SWE-bench
- SWE-bench Verified contamination discussion: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- MLCommons MLPerf Inference: https://mlcommons.org/benchmarks/inference/
- HAE-RAE Evaluation Toolkit: https://github.com/HAE-RAE/haerae-evaluation-toolkit
- KMMLU-Pro paper: https://aclanthology.org/2025.findings-emnlp.1038/

## 10. Implemented local pilot runner

The repository now includes `benchmarks/auren_llm_runner.py`, `benchmarks/auren_llm_analyze.py`, and `benchmarks/LLM_PILOT_RUNNER.md`. It accepts only loopback OpenAI-compatible HTTP endpoints, bypasses proxies, writes one append-only JSONL record per attempt, stores response artifacts separately, hashes prompts/datasets/runner environment, retains failures, blocks paid inference, and requires an explicit flag for holdout execution. The initial grader is strict string exact-match only. The analyzer now computes descriptive per-model/per-track summaries, Wilson intervals, latency percentiles, and exploratory paired task-level McNemar comparisons. GPU/RAM telemetry, TTFT, non-local providers, tool-agent execution, multimodal grading, robust clustered statistical inference, and the full 200-item corpus remain unimplemented.\n\n## 11. Current status

- Research and protocol design: completed for v1.
- Local runner/analyzer implementation: tests pass on the current PR head.
- Dataset provenance gate: implemented; zero tasks approved, no corpus created or downloaded.
- Model inference runs: NOT RUN.
- API spend: zero.
- Local hardware benchmark: NOT RUN.
- AUREN memory/CGISA integration: specification only.
- Next gate: resolve dataset source revisions, exact file hashes, licenses, split integrity and answer-key validation; only then create the sealed pilot corpus and run local inference.
