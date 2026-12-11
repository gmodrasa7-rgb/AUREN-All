# AUREN Public Publication Boundary v1

## Public by default only after review

Potentially publishable:
- Architecture and governance documents.
- Source code whose ownership, dependencies, and license are understood.
- Reproducible tests and synthetic fixtures with no personal data.
- Research summaries that cite and respect source licenses.

Never publish as part of routine synchronization:
- Raw ChatGPT exports, conversation transcripts, private relevance labels, or private memory databases.
- Personal, family, health, financial, employment, location, or account records.
- API keys, access tokens, passwords, OAuth refresh/access tokens, cookies, private URLs containing credentials, or secret-bearing logs.
- Private Drive file IDs, database snapshots, or backup manifests that expose private storage.
- Third-party copyrighted full text without a lawful basis.

## Required pre-publication checks

1. Confirm the exact files and target branch.
2. Inspect full content, notebooks, test fixtures, workflow files, and commit metadata.
3. Scan for credentials, personal identifiers, private records, and accidental binary payloads.
4. Check licenses and attribution for code and research material.
5. Record exclusions and unresolved scan findings.
6. Publish through a reviewable branch and PR.
7. Read back the published files and verify their hashes.

## Current boundary

AUREN-9 is private. This public repository currently receives only architecture and governance entry-point documents. No private conversation data, family records, health records, financial records, database files, OAuth material, or upstream implementation source code are included in this initial integration.
