# IVS-0R Dataset Provenance and License Gate v1

Date: 2026-12-12
Status: SOURCE TRIAGE ONLY — no benchmark corpus approved or downloaded.

The executable runner requires a versioned review record and verifies the SHA-256 of its local evidence artifact. This proves the evidence bytes match the declared digest, not that the reviewer identity or decision is cryptographically authentic.

## Decision

The 200-item pilot remains a target allocation, not an available or licensed corpus.
The runner now fails closed unless every task carries:
- an HTTPS source URL and HTTPS license URL;
- an immutable 40/64-character hexadecimal source revision;
- a SHA-256 digest of the exact source file;
- a license identifier and `provenance_status=APPROVED`.

The approval flag is a human/legal review decision, not something inferred from a public repository license badge. The file digest must be computed from the exact upstream bytes actually used. Dataset code/toolkit licenses do not automatically license the datasets they load.

## Source triage

| Source | What is verified | License / access finding | IVS-0R disposition |
|---|---|---|---|
| KMMLU dataset | Official Hugging Face dataset card identifies Korean multiple-choice questions and links paper arXiv:2402.11548. | Card declares CC-BY-ND-4.0. This is not a permissive default for transformed/redistributed subsets. The README also contains an apparent metadata mapping anomaly: Chemical-Engineering dev/test paths point to Environmental-Science files. | HOLD for bundling, modification, or redistribution. Do not silently copy a selected subset. Require legal review and upstream integrity audit before any use. |
| HAE-RAE Evaluation Toolkit | Official GitHub project describes support for HAE-RAE Bench, KMMLU, KUDGE, CLIcK, HRM8K and other Korean datasets; Apache-2.0 applies to the toolkit repository. | Toolkit license does not establish the license of each underlying dataset. Dataset-by-dataset rights, split, revision and source hashes remain to be verified. | Candidate evaluator only; toolkit code may be evaluated separately. No dataset is approved by this entry. |
| LiveBench | Official repository states the harness, sandbox image and example tasks are Apache-2.0; scored task sets are private and not in the repository. | Public examples are not equivalent to current private scored tasks. One documented task exception retains upstream dataset terms. | Candidate for reproducible public examples and harness study; do not claim access to or reproduce private leaderboard tasks. Pin code/image/task revisions before use. |
| AUREN private holdout | Can be authored from original, non-sensitive, synthetic or independently licensed material. | Must not include private user/family data, secrets, copied restricted benchmark items, or unlicensed source material. | Preferred path for task-specific evaluation after independent answer-key review and sealed split creation. |

## Known source-level anomaly

The KMMLU dataset README metadata currently maps the Chemical-Engineering validation and test files to Environmental-Science paths. This is a source-integrity warning, not proof that the underlying CSV content is wrong. Before any evaluation, compare the repository tree, raw file hashes, config metadata and paper's reported split definition. Do not repair or redistribute upstream data under an assumed license.

## Required provenance record per task

```json
{
  "source_url": "https://...",
  "source_revision": "<immutable 40/64-char hex commit>",
  "source_file_path": "source-files/original-dataset.csv",
  "source_file_sha256": "<sha256 of exact upstream file>",
  "license": "<declared SPDX identifier or documented terms>",
  "license_url": "https://...",
  "provenance_status": "APPROVED",
  "provenance_review": {
    "schema_version": "1.0.0",
    "review_id": "review-<unique-id>",
    "reviewer_id": "<accountable-reviewer-identifier>",
    "reviewed_at": "2026-12-12T00:00:00Z",
    "decision": "APPROVED",
    "scope": ["rights", "source-integrity", "split-integrity", "answer-key"],
    "evidence_url": "https://<review-evidence-location>",
    "evidence_path": "review-evidence/<review-id>.md",
    "evidence_sha256": "<sha256-of-local-evidence-file>",
    "source_file_sha256": "<same-as-task-source_file_sha256>"
  }
}
```

`APPROVED` requires a recorded human review of dataset rights, permitted transformations, redistribution, attribution, split integrity and benchmark contamination. The runner enforces the structured record, UTC timestamp, non-empty review scope, HTTPS evidence URL, safe relative evidence path, evidence-file digest, and binding between the reviewed source digest and task source digest. It cannot establish reviewer identity or the truth/legal sufficiency of the review. The record remains self-asserted unless independently signed and verified (for example, with a trusted Sigstore/in-toto attestation).

## Required next verification

1. Resolve upstream repository/dataset immutable commit IDs and raw-file hashes.
2. Audit per-file licenses and attribution/notice obligations.
3. Verify split mappings, duplicate leakage, answer-key correctness and contamination.
4. Create a task manifest with source IDs and exact prompt/answer derivation.
5. Keep public development items separate from private AUREN holdout.
6. Independently verify answer keys; preserve disputed/invalid items as exclusions with reasons.
7. Only then set individual task provenance to APPROVED and run the local pilot.

## Sources

- KMMLU dataset card: https://huggingface.co/datasets/HAERAE-HUB/KMMLU
- KMMLU dataset README: https://huggingface.co/datasets/HAERAE-HUB/KMMLU/blob/main/README.md
- HAE-RAE Evaluation Toolkit: https://github.com/HAE-RAE/haerae-evaluation-toolkit
- LiveBench repository and license notes: https://github.com/LiveBench/LiveBench
- LiveBench data sheet: https://github.com/LiveBench/LiveBench/blob/main/docs/DATASHEET.md
- EleutherAI task configuration/reproducibility guide: https://github.com/EleutherAI/lm-evaluation-harness/blob/main/docs/task_guide.md

## Conclusion

No upstream dataset is currently cleared for inclusion in the AUREN 200-item corpus. This is an intentional HOLD, not a failed benchmark run. The runner's new provenance gate prevents unreviewed or floating-reference tasks from entering an experiment.


## Executable review-record checks (v1.1 implementation)

- `provenance_review` is mandatory even when `provenance_status` says APPROVED.
- The exact source dataset file and review evidence file must both exist beneath the dataset JSONL directory; absolute paths and parent traversal are rejected.
- The runner computes SHA-256 over the actual source-file bytes and compares it with `source_file_sha256`.
- The exact evidence bytes must match `evidence_sha256`.
- `source_file_sha256` inside the review must equal the task's source digest.
- Decision must be APPROVED; scope must be a non-empty list; timestamp must be timezone-aware UTC and not materially future-dated.
- The runner does not claim cryptographic reviewer identity. Signed attestations remain a separate future verification layer.
