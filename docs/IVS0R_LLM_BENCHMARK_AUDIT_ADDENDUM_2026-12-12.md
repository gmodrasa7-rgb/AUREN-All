# IVS-0R LLM Benchmark Audit Addendum

Date: 2026-12-12

## Independent code-to-policy audit

The initial implementation/policy mismatch was confirmed and has now been addressed in code: `provenance_review` is mandatory; the runner checks reviewer identifier, review ID, UTC timestamp, APPROVED decision, non-empty scope, HTTPS evidence URL, safe relative evidence path, evidence-file SHA-256, and equality between reviewed and task source-file digests. Negative tests cover missing records, rejection decisions, malformed timestamps, path traversal, digest mismatch and source-digest mismatch.

**Residual assurance limit:** these fields and the evidence file are still self-asserted. The runner does not cryptographically authenticate reviewer identity. A signed in-toto/Sigstore attestation with a trusted identity policy is the stronger follow-up; do not describe the current schema as proof of legal review.

## HRM8K source triage update

The official Hugging Face dataset card currently declares MIT and describes 8,011 evaluation instances: 1,428 Korean School Math items and 6,583 prior-set items. The README says the prior-set component draws from GSM8K, MATH, Omni-MATH and MMMLU, while Korean School Math sources include KMO, KJMO, CSAT, KMS and TQ. The dataset also describes bilingual translation and human review.

This is a useful Korean math benchmark candidate, but the aggregate MIT label alone does not establish the complete rights and provenance chain for every upstream component or translation. Keep HRM8K on HOLD until subset-level source/rights review, immutable revision, exact source-file digest, split validation and answer-key checks are recorded.

Sources:
- https://huggingface.co/datasets/HAERAE-HUB/HRM8K
- https://huggingface.co/datasets/HAERAE-HUB/HRM8K/blob/main/README.md

## Updated status

- Current CI at commit `8ab5ea3584921aa3585086410d0a174c72b444fe`: success (run `48926614479`).
- Existing tests verify the approval string and immutable-looking hash formats, but not the existence or authenticity of a review record.
- HRM8K is a candidate only; no task has been approved, downloaded, or run.
- No model inference, GPU benchmark, paid API use, or promotion to AUREN memory/CGISA occurred.
- PR #6 remains unmerged; no merge performed.

## Next acceptance gates

1. Add versioned review-record fields and validation to the runner.
2. Add negative and positive tests; preserve all failures.
3. Re-run CI and verify the exact commit/run relationship.
4. Audit HRM8K and other candidate datasets at component/subset level.
5. Only create a pilot corpus after rights, split integrity and answer-key review are complete.
