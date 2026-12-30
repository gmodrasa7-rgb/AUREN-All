# RAC-005 Free Receiver Candidate Reassessment
Date: 2026-12-30
Status: RESEARCH_ONLY / NO_INFERENCE_RUN
Repository: gmodrasa7-rgb/AUREN-All
Branch: `docs/research-asset-continuity-20261230`
PR: #26 (open, draft, unmerged)

## Question
Does the current OpenRouter free-model catalogue provide a second named receiver candidate that improves cross-model diversity for RAC-005 without weakening the existing privacy and reproducibility gates?

## Current candidates

| Field | GLM 5.3 (free) | Flint 1.1 (free) |
|---|---|---|
| Exact model ID | `z-ai/glm-5.3:free` | `recursive/flint-v1.1:free` |
| Model family / owner | GLM / Z.ai | Flint / Recursive |
| Serving provider listed | Decart | Recursive |
| Listed price | $0 input / $0 output | $0 input / $0 output |
| Context | 1,048,576 tokens | 262,144 tokens |
| Release | 2026-08-18 | 2026-12-02 |
| Provider data policy shown by OpenRouter | Zero retention; does not train | May retain prompts for an unknown period; does not train |
| Main documented focus | Reasoning, software engineering, long-horizon agent tasks | Coding agents, multi-turn tool use, cross-harness generalization |

## Evidence reviewed
1. GLM 5.3 (free) model page: https://openrouter.ai/z-ai/glm-5.3:free
2. Flint 1.1 (free) model page: https://openrouter.ai/recursive/flint-v1.1:free
3. Decart provider page: https://openrouter.ai/provider/decart
4. Recursive provider page: https://openrouter.ai/provider/recursive
5. OpenRouter provider logging policy: https://openrouter.ai/docs/guides/privacy/provider-logging
6. OpenRouter free model catalogue and limits: https://openrouter.ai/collections/free-models/
7. OpenRouter FAQ: https://openrouter.ai/docs/faq

## Findings
- Flint 1.1 is a newly listed, named free model from a different model owner/family than Z.ai's GLM. Its exact endpoint is pinned and the page lists one provider, Recursive. This gives a plausible second receiver candidate rather than relying on the random `openrouter/free` router.
- Flint's provider policy is materially weaker for data minimization: OpenRouter's provider page says active public Recursive endpoints may retain prompts for an unknown period, although they do not train on prompts/responses sent with OpenRouter credentials.
- Decart is listed as zero-retention and non-training in OpenRouter's provider logging table. This makes the existing GLM/Decart route preferable when minimizing provider retention is a priority.
- A distinct owner/model-family label is not proof of independent training lineage, data provenance, or absence of shared base models. Record lineage as NOT_ESTABLISHED unless the model owner documents it.
- Flint's published focus is coding-agent workloads. That does not establish suitability for research handoff evaluation; its usefulness must be measured on the RAC-005 cases, not inferred from its product description.
- Both free variants are subject to free-tier rate limits. The published account ceiling is 20 requests/minute and 50 requests/day below the purchased-credit threshold; failed attempts count. No credits should be purchased for this experiment.
- A Chatroom/manual run is not equivalent to a reproducible API run. Preserve exact model ID, provider, settings, timestamp, raw output, and hashes. Do not enable paid fallback.

## Decision
1. Keep `z-ai/glm-5.3:free` / Decart as the primary manual receiver candidate in the existing 36-response B0/B1/B2 feasibility pilot.
2. Add `recursive/flint-v1.1:free` / Recursive only as a separately labelled optional secondary receiver stratum after the pilot protocol is amended and the same public-only/privacy checks are repeated.
3. Do not pool GLM and Flint results into one receiver score. Report per-model results and treat cross-model differences as exploratory until repeated runs and independent adjudication exist.
4. Do not send private AUREN conversations, private qrels, credentials, personal/family/financial records, or unpublished sensitive research to either provider.
5. Do not treat either model as proven independent of GPT-6 solely because the model owner/family differs.

## Execution and IVS-0R status
- Candidate discovery and policy comparison: PASS (source review only).
- Connected OpenRouter inference action: NOT_FOUND in the inspected connected tool/plugin inventory.
- Account creation, API key creation, API request, or Chatroom run: NOT_RUN.
- GLM receiver outputs: NOT_RUN.
- Flint receiver outputs: NOT_RUN.
- Cross-model lineage independence: NOT_ESTABLISHED.
- Gold scoring and independent adjudication: NOT_RUN.
- No account was created, no key was generated or transmitted, no external prompt was submitted, no paid action occurred, and no private data was transferred.

## Falsification / revision triggers
Reassess the decision if:
- provider retention/training metadata changes;
- either endpoint changes provider, price, model ID, or routing behaviour;
- model owner publishes lineage or training-data evidence that changes independence classification;
- the pilot shows one candidate systematically fails core handoff assertions;
- an executable connected inference path becomes available with auditable receipts.

This note records route suitability only. It is not evidence of model performance, successful transfer, or production readiness.


## 2026-12-30 source recheck and correction

The official OpenRouter pages were reopened on 2026-12-30. Correct the earlier retention wording:

- Recursive public endpoints using OpenRouter credentials **may retain prompts for up to 30 days** and do not train on prompts/responses. The earlier phrase "unknown period" was inaccurate and is superseded by this explicit provider statement.
- Decart active public endpoints using OpenRouter credentials do not routinely retain prompts/responses (ZDR), subject to documented exceptions such as safety/abuse review, user-enabled logging, or legal preservation. "Zero retention" must not be read as "no processing" or "no possible exception."
- The exact current Flint page lists a single provider, Recursive, at $0 input/output, 262,144 context, release Dec 2, 2026. The exact current GLM free page lists a single provider, Decart, at $0 input/output, 1M context, release Aug 18, 2026.
- OpenRouter's current official free-variant limits: 20 requests/minute and 50 requests/day for accounts with fewer than $10 lifetime credits purchased. Accounts at/above the threshold receive 1,000/day. The no-credit experiment remains in the 50/day tier. Do not purchase credits to raise the cap.
- A paid fallback, paid plugin, or paid variant is prohibited for this benchmark.

Primary current sources:
- Flint 1.1 free model: https://openrouter.ai/recursive/flint-v1.1:free
- GLM 5.3 free model: https://openrouter.ai/z-ai/glm-5.3:free
- Recursive provider policy: https://openrouter.ai/provider/recursive
- Decart provider policy: https://openrouter.ai/provider/decart
- Provider logging policy: https://openrouter.ai/docs/guides/privacy/provider-logging
- Free-model rate limits: https://openrouter.ai/docs/api_reference/limits

This is a source correction only. It does not change execution state: no model call, account, key, prompt submission, or output capture has occurred.
