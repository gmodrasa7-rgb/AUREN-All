# IVS-0R LLM Benchmark Audit Addendum

Date: 2026-12-12

## Independent code-to-policy audit

The current runner's `load_tasks` checks that `provenance_status` equals the literal string `APPROVED`, and validates HTTPS URLs plus hexadecimal revision and SHA-256 formats. It does not require a review-record identifier, reviewer identity, review timestamp, scope, evidence URL, or digest of the review evidence. Consequently, the runner cannot distinguish a genuinely reviewed approval from a self-asserted field. The existing policy document requires human review, but the executable schema does not require evidence that such review occurred.

**Disposition:** implementation/policy mismatch confirmed. Do not interpret the current provenance gate as proof of legal review or trusted reviewer identity. Track remediation in GitHub issue IVS-0R; require a versioned review record and negative tests. A structured record alone remains self-asserted unless signed or bound to a trusted reviewer identity.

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
