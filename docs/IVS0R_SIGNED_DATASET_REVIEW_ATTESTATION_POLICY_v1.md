# IVS-0R Signed Dataset Review Attestation Policy v1

Date: 2026-12-12
Status: DESIGN ONLY — no signer identity, trust root, bundle, or real dataset approval configured.

## 1. Why this layer exists

The runner's current v1.1 gate verifies exact source bytes and review-evidence bytes, but the reviewer identifier and decision are self-asserted JSON fields. A digest proves integrity of bytes, not the identity of the person who approved them.

The next layer must bind the source dataset and review evidence to a cryptographically verified reviewer identity. The runner must fail closed if the signature, identity, issuer, trust root, transparency evidence, or statement claims do not match policy.

## 2. Attestation format

Use an in-toto Statement v1 envelope with a project-specific predicate type. The statement must contain two subjects:

1. The exact local source dataset file with its SHA-256 digest.
2. The exact review evidence file with its SHA-256 digest.

The predicate must include:
- schema version and stable review ID;
- decision exactly `APPROVED`;
- accountable reviewer identifier;
- UTC review timestamp;
- explicit review scope (rights, attribution, transformations, redistribution, source integrity, split integrity, answer-key validity, contamination);
- dataset source URL, immutable source revision and declared license;
- review evidence URL and digest.

The verifier must compare every subject digest and relevant predicate field with the task JSONL and local files. A valid signature over a statement with mismatching subject digests is not an approval.

Reference: in-toto Statement v1 requires a typed statement and immutable subjects with digests; predicate types identify the semantics of the attested metadata:
https://github.com/in-toto/attestation/tree/main/spec/v1

## 3. Sigstore/Cosign verification policy

Use a locally supplied Cosign verification bundle and locally pinned trusted-root file. Verification must be offline at runtime; no runtime fetches of trust roots, registry data, or transparency-log entries.

Policy inputs must be explicit and required:
- absolute path to the Cosign executable, with version pinned and checked;
- local Sigstore bundle path;
- local trusted-root path and SHA-256 pin;
- exact certificate identity (not a regex);
- exact OIDC issuer (not a regex);
- attestation statement path;
- expected source and review evidence digests.

The intended command shape is:

```bash
cosign verify-blob \
  --bundle review.sigstore.json \
  --trusted-root trusted_root.json \
  --certificate-identity "$EXPECTED_CERTIFICATE_IDENTITY" \
  --certificate-oidc-issuer "$EXPECTED_OIDC_ISSUER" \
  --offline \
  review-attestation.json
```

The exact flags and offline behavior must be tested against the pinned Cosign release before implementation is marked complete. Never use wildcard identity or issuer matching. Never treat a successful signature check as sufficient without validating the in-toto statement's subject digests and predicate contents.

Sigstore documents offline verification using a local bundle and trusted root; the trust root must be maintained and pinned out-of-band:
https://github.com/sigstore/cosign

Keyless identity verification binds the certificate identity and OIDC issuer to the signature:
https://docs.sigstore.dev/cosign/verifying/verify/

## 4. Reviewer identity model

A signer identity is not yet configured. Do not invent one from a repository owner name, email, or generic GitHub account.

Before production approval, select and document one of:
- a dedicated GitHub Actions workflow identity, protected by a GitHub Environment with required human reviewers and protected workflow permissions; or
- an individually controlled identity/key with a documented key lifecycle and revocation process.

A workflow identity attests that the protected workflow signed the review record; it does not automatically prove which human performed the review. If individual human accountability is required, the review record must carry a verifiable reviewer identity and the signing workflow must enforce that identity through a trusted approval mechanism.

## 5. Fail-closed rules

Reject:
- missing or invalid bundle/trusted root;
- unpinned or unexpected Cosign version;
- identity or issuer mismatch;
- wildcard identity/issuer policy;
- missing transparency proof or invalid signed timestamp under the chosen policy;
- signature over a different attestation file;
- in-toto subject digest mismatch;
- source or evidence bytes that differ from the attested digests;
- non-APPROVED decision, empty scope, stale/replayed review ID, or invalid timestamp;
- any verification that requires network access at runtime.

## 6. Security and regression tests

Use synthetic fixture files and test bundles only. Cover:
- valid signed attestation;
- wrong certificate identity and wrong issuer;
- invalid signature and invalid bundle;
- missing transparency proof / invalid timestamp;
- altered source bytes and altered review evidence;
- signed statement with wrong source digest or evidence digest;
- non-APPROVED decision and scope omission;
- review ID replay against a different dataset revision;
- missing trusted root, wrong root digest, missing Cosign binary, wrong version;
- runtime network disabled.

Do not add real benchmark questions, private user content, or secrets to fixtures.

## 7. Current status

- Structured review record and local evidence digest verification: implemented in PR #6.
- Exact local source-file digest verification: implemented in PR #6.
- CI for code+tests: passed run 48932701128 (12 tests).
- Cryptographic reviewer attestation: NOT IMPLEMENTED.
- Trusted signer identity and trust-root pin: NOT CONFIGURED.
- Real datasets approved or downloaded: none.
- Model inference or paid API calls: none.

## 8. Decision

Keep signed attestation as a separate production gate. Do not silently downgrade to self-asserted review JSON if signature verification is unavailable. No benchmark task may be treated as production-approved until this policy is implemented, independently tested, and bound to a trusted human approval process.
