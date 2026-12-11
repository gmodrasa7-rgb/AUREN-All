# AUREN Privacy-Safe Core v1

## Scope

This is a newly authored public implementation baseline. It does not copy private AUREN-9 source files or import personal conversation, family, health, finance, employment, location, account, or device records.

## Implemented

- SQLite append-only event ledger.
- Canonical JSON event encoding and SHA-256 hash chaining.
- Database triggers blocking ordinary row update/delete.
- Strict event and field allowlists; no free-form text field.
- Opaque entity references only.
- Evidence references limited to SHA-256 digests and AUREN URNs.
- Structural verification that reports row count, chain errors, and head hash.
- Standard-library-only unit tests.

## Security and privacy boundary

This ledger is an integrity mechanism, not encryption, access control, identity authentication, trusted timestamping, or proof that evidence is true. A local administrator can alter the database and triggers; the hash-chain verifier detects many edits but cannot defeat an attacker who can rewrite the full database and recompute the chain. External anchoring/signatures and independent backups are future work.

The schema deliberately rejects names, contact data, free text, arbitrary URLs, and unknown payload fields. Do not place personal data in entity references or evidence identifiers. Hashes of low-entropy personal data can still leak information; only hash non-sensitive artifacts.

## Run

```bash
python -m unittest discover -s tests -v
```

## Acceptance criteria

- All tests pass on Python 3.10+.
- Invalid fields and personal/contact-like identifiers are rejected.
- Append-only triggers block update/delete.
- Tampering with stored event content is detected by verification.
- No network or third-party runtime dependency is required.
