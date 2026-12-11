# AUREN Common Computation & Answer Atlas (AUREN-CCA)

Status: architecture proposal; no production telemetry corpus or runtime implementation is claimed.

## Purpose

Collect recurring computations and answer patterns from participating AI agents, normalize equivalent questions into canonical operations, rank them, verify their outputs, and expose them as a low-latency reusable atlas — analogous to multiplication tables.

The atlas is not a popularity contest and model agreement is not proof of truth. Frequency determines reuse priority; independent verification determines whether an entry may be served as a trusted answer.

## 1. Request path: cheapest safe source first

1. **Exact deterministic calculator** — evaluate arithmetic, unit conversions, date arithmetic, known formulas and validated domain functions.
2. **Exact cache** — reuse an answer only when the normalized request, parameters, units, locale, source snapshot and version match.
3. **Canonical operation atlas** — map paraphrases to a typed operation and execute its stored formula/function with current inputs.
4. **Semantic answer cache** — reuse a previous answer only when intent, constraints, freshness and evidence requirements match a strict threshold.
5. **Live model / external evidence** — call an AI or source when no safe hit exists, the facts may have changed, or the question is ambiguous.
6. **Verification and learning** — append the new request/result/evidence to the candidate pool; promote only after validation.

A cache hit must not bypass safety policy, privacy filtering, permissions, or required current-source checks.

## 2. Canonical operation records

Each entry contains:
- stable operation ID and schema version;
- canonical intent and paraphrase/alias set;
- typed input schema, units, locale, timezone and assumptions;
- executable formula or deterministic implementation where possible;
- canonical result and worked examples;
- source/evidence links, verifier identity/type, verification date and validity window;
- frequency count, distinct task count, distinct model/provider count and independent-family count;
- observed disagreement, known failure cases, confidence/calibration data;
- privacy class, cache policy, TTL/invalidation rule and provenance chain.

Keep original request/response records immutable and access-controlled. The atlas stores normalized, privacy-filtered derived records with pointers to originals. Never pool private prompts or personal data across users. Cross-user aggregation, if ever enabled, must be opt-in, de-identified and governed by retention controls.

## 3. Ranking: frequency is not correctness

Maintain separate rankings rather than one misleading score:

- **Usage rank:** number of valid invocations, unique tasks and recurrence over time.
- **Verification rank:** independently verified correctness rate, test coverage and evidence quality.
- **Reuse rank:** expected latency/cost saved minus lookup/verification overhead.
- **Risk rank:** volatility, ambiguity, impact of a wrong answer and stale-data exposure.

A candidate composite priority can be estimated from normalized usage, verification, reuse benefit, freshness and risk penalty. Weights must be fitted on held-out AUREN workload data; do not hardcode a universal weighting. Show the component values alongside any composite rank.

Model diversity must be measured by independent model families/providers, not raw number of agents. Correlated models, shared prompts, shared retrieval sources and copied answers count as correlated evidence, not independent votes.

## 4. Evidence classes and promotion rules

| Class | Meaning | Reuse policy |
|---|---|---|
| E0 | Deterministic calculation with tested implementation | Execute formula; verify types/units |
| E1 | Verified stable fact with authoritative source | Reuse until source/version expires |
| E2 | Multiple independent sources agree | Reuse with citations and freshness |
| E3 | Cross-model agreement without external verification | Candidate only; never certified by agreement |
| E4 | Single model answer or unverified synthesis | Search/live generation; do not promote |
| E5 | Contradicted, stale or failed result | Quarantine; retain negative evidence |

For arithmetic, validate with an independent implementation/property tests and boundary cases. For factual claims, prefer primary sources and record retrieval date. For volatile values (prices, laws, schedules, weather, exchange rates), cache only with an explicit TTL or source-version invalidation. For high-impact domains, require current evidence and appropriate expert/source review.

## 5. The multiplication-table interface

Expose small, typed lookup tables by operation family:
- arithmetic and percentages;
- units, time, storage and physical constants;
- geometry and common engineering formulas;
- statistics and probability;
- finance formulas (not personalized recommendations);
- nutrition conversions and label calculations;
- coding/API snippets and validated transformations;
- recurring AUREN workflow calculations.

Each table row shows: canonical operation, input pattern, formula, example, verified result, rank, evidence class, last checked date and expansion link to full derivation/source.

Examples are illustrative only:
- hours_to_seconds(h) = h × 3,600;
- minutes_to_seconds(m) = m × 60;
- km_to_m(km) = km × 1,000;
- discounted_price(p, r) = p × (1 − r), where r is a decimal fraction;
- arithmetic_mean(x) = sum(x) / count(x), for non-empty numeric input.

Never store only a fixed answer when the correct reusable object is a function/formula. Include unit conversion, rounding mode, decimal precision and edge-case behavior in the operation schema.

## 6. Semantic matching and cache safety

Use a staged matcher:
1. normalize text without deleting meaningful negation, numbers, units, dates or constraints;
2. exact key lookup;
3. typed intent/parameter match;
4. lexical retrieval (FTS/BM25);
5. optional embedding similarity;
6. constraint/freshness/evidence compatibility check.

A semantic similarity score alone must never authorize answer reuse. A paraphrase with a changed quantity, jurisdiction, time period, unit, version, or exclusion is a cache miss. If uncertain, ask/compute/search rather than return a nearby answer.

Separate:
- provider prompt-prefix cache (same input prefix, model still generates);
- exact response cache (identical canonical request);
- semantic cache (similar intent, false-hit risk);
- deterministic operation atlas (re-executes formula for new inputs).

These layers may coexist but must be measured separately.

## 7. Continuous learning and invalidation

On every eligible request:
- record privacy-safe operation fingerprint and outcome metadata;
- increment usage only after duplicate/retry filtering;
- add new paraphrases only after human/automated semantic validation;
- compare result with independent calculator or authoritative evidence;
- record disagreement as a first-class negative result;
- re-rank periodically from observed workload;
- expire or invalidate volatile entries when TTL/source version changes;
- never silently replace a prior verified answer: append a new version and preserve the old evidence.

Do not let the atlas train itself on its own cached outputs as if they were independent new observations. Mark cache-derived responses and prevent recursive frequency inflation.

## 8. IVS-0R benchmark and acceptance gates

| Test | Required measurement |
|---|---|
| Canonicalization | paraphrase precision/recall; changed-constraint false-match rate |
| Exact calculator | property tests, edge cases, numeric tolerance, unit correctness |
| Cache correctness | false-hit rate, stale-hit rate, answer accuracy |
| Model diversity | provider/family correlation and duplicate-source detection |
| Ranking | NDCG/MRR for useful reusable entries; verified correctness by rank |
| Speed | p50/p95 end-to-end latency, cache lookup overhead, saved model calls |
| Efficiency | tokens, energy and cost saved net of embeddings/indexing |
| Safety/privacy | prohibited data never leaves its scope; policy checks on hits |
| Recovery | deterministic rebuild from immutable event ledger and source records |

Acceptance is based on lower end-to-end latency with no unacceptable increase in false hits, stale answers or factual errors. Report confidence intervals and per-domain results. A high cache hit rate alone is not success.

## 9. Prior art and cautions

- Semantic caching benchmarks show substantial latency/cost gains but also a similarity-threshold/accuracy trade-off; the threshold must be calibrated to the actual workload: https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/semantic-caching-benchmarks.html
- AWS reports its own benchmark configuration and warns that semantic cache accuracy depends on threshold, embedding model and workload: https://aws.amazon.com/blogs/database/lower-cost-and-latency-for-ai-using-amazon-elasticache-as-a-semantic-cache-with-amazon-bedrock/
- Semantic caching architecture distinguishes exact-match caching, semantic response caching and provider prompt caching: https://vercel.com/i/semantic-caching-llm-apps
- Cross-model agreement is only a conditional confidence signal; correlated errors can make unanimous answers wrong: https://arxiv.org/abs/2607.08065
- Majority/self-consistency can backfire on difficult reasoning items: https://arxiv.org/abs/2608.18795

These results support a cache-and-verify architecture, not automatic trust in consensus. Published benchmark figures are workload-specific and are not AUREN measurements.

## 10. Implementation status

This document specifies the design only. No multi-provider telemetry has been collected, no frequency ranking has been measured, and no atlas runtime, calculator registry, semantic matcher, or cache invalidation worker has been implemented. First build a deterministic local atlas from explicitly available, privacy-safe AUREN records; then evaluate it on a held-out query set before connecting additional model providers.
