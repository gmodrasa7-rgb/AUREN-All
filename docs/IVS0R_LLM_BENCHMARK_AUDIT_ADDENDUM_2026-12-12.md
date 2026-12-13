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

- Earlier baseline CI at `8ab5ea3584921aa3585086410d0a174c72b444fe`: success (run `48926614479`).
- Provenance implementation commit: `c599d3e74cc086d021e840652a3649d5252e8b6a`.
- Exact source-byte verification commit: `3cedc5beafb2eca91a5b3134c87a5b27c6882d38`.
- Test fixtures and regression coverage commit: `eecc0de8973e3b62456be4c7f44d08e0294a902c`.
- CI run `48932690221` failed because it tested the runner commit before the follow-up test fixture commit had landed; the error was missing `source_file_path` in the old fixture. This was a sequencing failure, not a runner regression. The subsequent code+test snapshot passed CI run `48932701128` (compile and all runner/analyzer tests).
- Latest documentation-only commits: `07e4015208ca7f16adccb000f7fe583ae2f09360` and `0410f0ffcc061d4d913994a243a12fe883b2ef47`.
- HRM8K is a candidate only; no task has been approved, downloaded, or run.
- Runner now verifies the exact local source file bytes against `source_file_sha256` and separately verifies review evidence bytes against `evidence_sha256`; both paths are constrained to the dataset directory.
- Review identity and decision remain self-asserted; no Sigstore/in-toto signature verification is implemented.
- No model inference, GPU benchmark, paid API use, or promotion to AUREN memory/CGISA occurred.
- PR #6 remains unmerged; no merge performed.

## Remaining gates

1. Add trusted signature verification for reviewer identity (Sigstore/in-toto or an equivalent independently verifiable trust policy).
2. Audit HRM8K and other candidate datasets at component/subset level, including upstream licensing, exact source bytes, split integrity and answer keys.
3. Only create a pilot corpus after rights, split integrity and answer-key review are complete.
4. Execute local inference only after the corpus and runtime are ready; preserve all failures and do not promote model-derived procedures without independent holdout verification.


## Cryptographic attestation follow-up

- Created design policy: [IVS0R_SIGNED_DATASET_REVIEW_ATTESTATION_POLICY_v1.md](IVS0R_SIGNED_DATASET_REVIEW_ATTESTATION_POLICY_v1.md).
- Follow-up tracked in GitHub Issue #8: https://github.com/gmodrasa7-rgb/AUREN-All/issues/8.
- The policy uses in-toto Statement v1 to bind source/evidence digests and proposes offline Cosign verification with a locally pinned trusted root plus exact certificate identity and OIDC issuer.
- No signer identity or trusted root has been configured. This is intentionally DESIGN ONLY; do not interpret the structured v1.1 record as cryptographic reviewer authentication.
