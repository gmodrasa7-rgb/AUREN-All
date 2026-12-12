# IVS-0R Dataset Provenance and License Gate v1

Date: 2026-12-12
Status: SOURCE TRIAGE ONLY — no benchmark corpus approved or downloaded.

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
  "source_file_sha256": "<sha256 of exact upstream file>",
  "license": "<declared SPDX identifier or documented terms>",
  "license_url": "https://...",
  "provenance_status": "APPROVED"
}
```

`APPROVED` requires a recorded human review of dataset rights, permitted transformations, redistribution, attribution, split integrity and benchmark contamination. The runner enforces the fields and immutable revision/hash formats but cannot perform legal review.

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
