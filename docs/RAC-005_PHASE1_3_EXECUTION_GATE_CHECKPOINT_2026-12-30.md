# RAC-005 Phase 1–3 Execution Gate Checkpoint

Date: 2026-12-30
Branch: `docs/research-asset-continuity-20261230`
PR: #26 (open, draft, unmerged)
Checkpoint scope: inspect existing evaluator and available execution interfaces; no private dataset access and no model benchmark run.

## 1. Phase 1 — existing evaluator inspection

Source: `gmodrasa7-rgb/AUREN-9/tools/auren_memory_eval.py`
Fetched blob: `b978170d83fcb599e16ca4d7759353be551930bb`

Observed implementation contract:
- Required inputs: `--db`, `--dataset`, `--output`; optional `--k` (default 10).
- Database must contain SQLite table `research_fts` with searchable entity IDs.
- Dataset is private JSONL with `case_id`, `category`, `query`, and non-empty `relevant_entity_ids`.
- Computes Hit@k, Precision@k, Recall@k, MRR, nDCG, retrieval errors, median latency and p95 latency.
- Emits database and dataset SHA-256 digests and per-case retrieved entity IDs.

Boundary:
- This is retrieval-only evaluation. It does not score generated answer correctness, evidence faithfulness, epistemic-status accuracy, abstention quality, negative-result retention, action completion, or cross-model transfer.
- It must remain the existing AUREN evaluator; do not create a parallel memory database or evaluator.
- No database or private qrels were opened or copied in this checkpoint.

Disposition: **NOT_RUN**. The source code contract was inspected, but no DB/qrels execution occurred. This is not a failed benchmark and not a PASS.

## 2. Phase 2 — independent model execution interface

The available connected tool inventory was inspected for generic model inference / text-generation interfaces. No direct Gemini, Claude, or other independent provider inference tool was exposed for this benchmark.

A Descript agent tool exposes model selectors, including Gemini and Claude variants, but its documented purpose is editing Descript media projects. It is not a general-purpose independent research-response execution interface and is not an acceptable substitute for B0–B4. No Descript job was started; no cost-bearing action was taken.

Disposition: **NOT_RUN**. No independent second-model outputs or run receipts were collected. GPT self-critique is not an independent model condition.

## 3. Phase 3 — independent adjudication

No independent human reviewer or blind adjudication result was available in the connected execution context.

Disposition: **NOT_RUN**. The primary model cannot serve as the sole independent evaluator of its own outputs.

## 4. Exact PR / CI state observed

- PR #26: open, draft, unmerged.
- Head branch: `docs/research-asset-continuity-20261230`.
- Head commit before this checkpoint: `1dfad872c99355d70de69c18ffab2955aee4e59b`.
- Phase 0 GitHub Actions run #30: `52646154180`.
- Observed job `validate-public-pilot`: completed / success. Checkout, exact-fixture receipt generation, seven regression tests, and receipt upload all completed successfully.
- Phase 0 receipt explicitly records `model_execution=NOT_RUN` and `answer_quality=NOT_EVALUATED`.

## 5. Required inputs to resume execution

Phase 1:
1. An explicitly approved path/access to the intended AUREN SQLite database.
2. The matching approved private JSONL qrels.
3. Permission to read those exact files for retrieval evaluation. Keep them outside Git and external model providers.

Phase 2:
1. A real independent provider/model execution path or independently produced outputs for the locked B0–B4 tasks.
2. Exact model/provider/version, prompts, sampling settings where available, timestamps, and raw output receipts.
3. No substitution of self-critique for independent transfer.

Phase 3:
1. A reviewer independent of sender and receiver, or a documented blind adjudication process.
2. Frozen outputs, gold labels, and scoring rubric before adjudication.

## 6. IVS-0R disposition

| Gate | Status |
|---|---|
| Existing evaluator source inspection | PASS (code read-back only) |
| Private DB/qrels execution | NOT_RUN |
| Generic independent model execution interface | NOT_AVAILABLE in inspected connected tools |
| B0–B4 model transfer | NOT_RUN |
| Independent adjudication | NOT_RUN |
| Phase 0 fixture/CI integrity | PASS within its stated scope |
| RAC-005 overall | PARTIAL PASS |

No model-performance, retrieval-performance, cross-model-transfer, or production-readiness claim is made by this checkpoint. PR remains draft and unmerged.


## 7. Additional provider/plugin discovery (2026-12-30)

Two plugin-directory searches were performed for Gemini/Claude/OpenRouter/Together/Groq/LLM inference and generic chat-completion execution.

- No available plugin was identified whose documented contract provides general-purpose independent LLM text inference for RAC-005 B0–B4.
- Vercel is listed for building/deploying apps and AI agents; this is not itself a ready-to-run independent model inference action in the current connected tool inventory.
- Deepnote is listed for notebook/project execution, but is not an independent model provider. No project was connected or run.
- Runway/Descript and other media-generation tools are not valid substitutes for text-response transfer evaluation.
- No plugin was installed, no external account connected, no API key requested or transmitted, and no paid job launched.

Search boundary: plugin directory discovery is not proof that no provider exists anywhere; it establishes only that no suitable, available, connected execution action was found in the inspected directory/tool inventory at this checkpoint.

Updated Phase 2 disposition: **NOT_RUN / EXECUTION PATH NOT FOUND**. The next valid route requires either (a) user-provided independent provider outputs with exact run metadata, or (b) explicit authorization to establish a provider/API execution path after provider, data-transfer, and cost review. No private AUREN conversation or qrels may be sent to an external provider by default.


## 8. Independent inference route research — OpenRouter free tier (2026-12-30)

Official documentation reviewed:
- Free models and limits: https://openrouter.ai/collections/free-models/
- Pricing: https://openrouter.ai/pricing/
- Free model variant behaviour: https://openrouter.ai/docs/guides/routing/model-variants/free
- Provider retention/training policies: https://openrouter.ai/docs/guides/privacy/provider-logging
- Data collection: https://openrouter.ai/docs/guides/privacy/data-collection
- ZDR: https://openrouter.ai/docs/guides/features/zdr
- Provider routing controls: https://openrouter.ai/docs/guides/routing/provider-selection

Observed candidate:
- OpenRouter currently lists free model variants and a free-model router. Its published free-tier ceiling is 20 requests/minute and 50 requests/day for :free models when the account has not purchased credits. Failed requests count toward the daily ceiling.
- The free-model router can route only among free models. Paid fallback models must not be included in a no-cost test configuration.
- API use requires an OpenRouter API key. The chatroom is a possible manual route, but this checkpoint did not create an account, authenticate, submit a prompt, or collect model output.
- Free model/provider availability and model identity can change. Record the exact provider, model ID, endpoint, timestamp, and raw response for every run; do not treat the router label alone as a stable model identity.
- OpenRouter says prompt/completion logging is off by default on its own service, but each underlying provider has separate retention/training rules. Provider data policies can be filtered; ZDR routing can be enforced where an eligible endpoint exists. ZDR does not prevent the provider from processing the input and does not make private data safe to disclose.
- OpenRouter's privacy documentation describes safety-retention and legal exceptions. A generic claim that all prompts are never retained would therefore be inaccurate.

RAC-005 admissibility:
- Candidate route is suitable for a possible low-volume **public synthetic fixture** pilot only, after the user chooses/authorizes the route and its exact privacy settings are checked.
- Do not send private AUREN conversations, private qrels, family/financial records, credentials, or unpublished sensitive research through this route.
- For a valid independent-model comparison, select and pin a named model/provider endpoint rather than relying on an unpinned router. Confirm that it is genuinely independent of the sender model family; unknown lineage must be labelled UNKNOWN and excluded from the cross-family stratum.
- A manually executed chatroom run can provide raw outputs for scoring, but it is not an automated reproducible API run unless request parameters and receipts are preserved.
- No API key was created or transmitted; no account was connected; no model request was made; no cost was incurred.

Updated disposition:
- Phase 2: **CANDIDATE ROUTE IDENTIFIED / NOT_RUN**. This narrows the previous search result but does not establish an executable connected path or independent model result.
- Phase 1 private DB/qrels: **NOT_RUN**.
- Phase 3 independent adjudication: **NOT_RUN**.
- RAC-005 overall: **PARTIAL PASS** unchanged.

Next safe execution boundary: public synthetic cases only, exact named free endpoint, provider data policy checked, paid fallbacks excluded, request count capped, raw outputs and metadata preserved. Any account setup, key creation, API use, or external data submission requires explicit user authorization.


## 9. Public synthetic execution packet prepared (2026-12-30)

- Added `docs/RAC-005_PUBLIC_SYNTHETIC_EXECUTION_PACKET_v0_1.md`.
- Commit: `7fdba53e8b711be18fcb94a4f56983ea9c1ad47b`.
- It contains only the 12 existing public synthetic cases with gold labels removed, a fixed receiver instruction, B0/B1/B2 condition definitions, sender prompts for plain and structured handoffs, a run receipt template, and scoring gates.
- Candidate pinned receiver model: `z-ai/glm-5.3:free`; official OpenRouter model page lists $0 pricing and Decart as the sole provider at preparation time. The model page and endpoint/provider can change; record the actual provider and $0 price at execution.
- Use the pinned model ID, not `openrouter/free`, because the latter randomly routes across available models and cannot support fixed-model comparability.
- Planned feasibility pilot: 12 cases × 3 conditions (B0 direct source, B1 plain summary, B2 structured handoff) = 36 receiver responses, one run per case/condition. This is a pilot, not the full repeated-run benchmark.
- Official free variant limits remain 20 requests/minute and 50/day on accounts below the purchased-credit threshold. No credits are to be purchased; failed attempts may count against the daily ceiling.
- Provider-side retention policy must be reviewed separately from OpenRouter's own logging policy. Only public synthetic fixtures are permitted.
- The packet is an execution-ready manual handoff artifact, not evidence that the receiver was invoked.

Execution state:
- Public fixture read and packet prepared: PASS (preparation only).
- Receiver account/chat session: NOT_RUN.
- Model inference / 36 outputs: NOT_RUN.
- Raw output capture and SHA-256 receipts: NOT_RUN.
- Gold scoring: NOT_RUN.
- Independent adjudication: NOT_RUN.
- No account setup, API key creation, API call, external model submission, credit purchase, or private-data transfer occurred.
- RAC-005 remains PARTIAL PASS. PR #26 remains draft/unmerged.


## 10. Free receiver candidate reassessment (2026-12-30)

Added `docs/RAC-005_FREE_RECEIVER_CANDIDATE_REASSESSMENT_2026-12-30.md` at commit `3d80686d4a01026878c517c0c5609bf6d4c421d3`; read-back verified on the research branch (blob `4f36d79a8311b6b79d85f4b38ff5f12af79d6082`).

New named free candidate:
- `recursive/flint-v1.1:free`, hosted by Recursive, $0, 262,144-token context, released 2026-12-02.
- OpenRouter's provider page says active public Recursive endpoints may retain prompts for up to 30 days and do not train on prompts/responses sent with OpenRouter credentials. This supersedes the earlier 'unknown period' wording; see Section 11 for the exact provider-policy correction and exceptions.
- GLM 5.3 free remains `z-ai/glm-5.3:free`, hosted by Decart, $0, 1,048,576-token context. OpenRouter's provider logging table lists Decart as zero-retention and non-training.
- Different model owner/family is not proof of independent training lineage. Record lineage as NOT_ESTABLISHED absent direct documentation.
- Decision: retain GLM/Decart as primary candidate for the existing 36-response public synthetic pilot. Flint/Recursive is an optional separately reported secondary stratum only after protocol amendment and renewed privacy check. Never pool model scores.
- No inference tool was found in the inspected connected plugin/tool inventory. No account, key, request, or paid action was created; no data was submitted.
- Candidate discovery/policy comparison: PASS (source review only). GLM and Flint inference: NOT_RUN. Lineage independence: NOT_ESTABLISHED. Scoring/adjudication: NOT_RUN.
- RAC-005 overall remains PARTIAL PASS; PR #26 remains open/draft/unmerged.


## 11. Provider-policy correction and manual scoring infrastructure (2026-12-30)

### Provider-policy correction
Reopened the exact current OpenRouter model/provider pages and official rate-limit documentation. Updated the candidate reassessment document at commit `d67091c5dbf5c51e6b8176be50c3bb81cc355677`, blob `d5525f22e6bce264732be1abb341624c1519457a`.

Correction to Section 10 / earlier candidate note:
- Recursive public endpoints using OpenRouter credentials may retain prompts **up to 30 days**, and do not train on prompts/responses. Earlier wording "unknown period" was inaccurate.
- Decart public endpoints using OpenRouter credentials do not routinely retain prompts/responses (ZDR), subject to safety/abuse, user-enabled logging, and legal exceptions.
- Exact current model pages each show one provider: Flint 1.1 free → Recursive; GLM 5.3 free → Decart. Both currently list $0 input/output.
- Official free-variant cap below $10 lifetime credits purchased: 20 requests/minute and 50 requests/day. At/above the threshold, 1,000/day. No credits are to be purchased. Keep paid fallback and paid plugins disabled.
- Official sources: https://openrouter.ai/recursive/flint-v1.1:free ; https://openrouter.ai/z-ai/glm-5.3:free ; https://openrouter.ai/provider/recursive ; https://openrouter.ai/provider/decart ; https://openrouter.ai/docs/guides/privacy/provider-logging ; https://openrouter.ai/docs/api_reference/limits

### Manual scoring infrastructure
Added:
- `docs/RAC-005_MANUAL_SCORING_LEDGER_v0_1.csv` (36 rows: H01–H12 × B0/B1/B2), commit `33abe3aaeea40c970f1acb9b0a97819ee57ad81a`.
- `docs/RAC-005_MANUAL_SCORING_RULES_v0_1.md`, commit `ee4851fb90565957b79e97055fc7729fe2357222`.

The scoring design requires frozen raw outputs, exact hashes, blind condition labels where feasible, atomic required-assertion scoring, separate forbidden-assertion and critical-failure reporting, exact quote evidence, and independent adjudication. No model grades itself. One run per case/condition remains a feasibility pilot only; no statistical winner claim.

### Updated status
- Provider policy source review and correction: PASS (documentation review only).
- 36-row scoring ledger and scoring rules prepared: PASS (template only).
- Receiver inference / raw responses: NOT_RUN.
- Gold scoring: NOT_RUN.
- Independent adjudication: NOT_RUN.
- No account, API key, inference request, credit purchase, or external data submission occurred.
- RAC-005 remains PARTIAL PASS. PR #26 remains open/draft/unmerged.
