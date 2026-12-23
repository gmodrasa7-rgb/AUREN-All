# AUREN Evidence-Linked Research Pipeline v0.1

- Status: EXPERIMENTAL / NOT CANONICAL
- Date: 2026-12-23
- Branch: `feature/research-pipeline-evidence-v0.1`
- Scope: evidence records and validation rules; not an autonomous multi-agent runtime.

## Problem statement

The current SQLite event ledger provides append-only event history and a SHA-256 chain, but it does not represent the semantic dependency graph between claims, evidence, competing explanations, falsification tests, reviewers, and conclusions. Existing ledger tests verify storage integrity, not scientific validity. This extension adds a small, machine-checkable research-record contract without changing the existing ledger or constitutional canon.

## Operating pipeline

1. **Recover:** locate prior canonical versions, failures, open tasks, and source lineage. Missing sources remain explicit gaps.
2. **Discover:** search primary literature, official documentation, repositories, and relevant engineering practice. Preserve search queries and failed searches in the research log.
3. **Separate roles:** synthesis authors a claim; a challenger constructs competing explanations and failure conditions; a verifier checks source support and test execution. These are role assignments, not proof of independent people or models.
4. **Record:** each claim receives a stable ID, scope, evidence list, alternatives, tests, independent-review state, and dependency IDs.
5. **Test:** run the smallest discriminating test against a simple baseline. A test specification is not an execution result.
6. **Adjudicate:** `confirmed` is rejected unless two distinct supporting source IDs, a passed independent review, and at least one passed test with a result reference are recorded. This is a conservative workflow gate, not a universal definition of scientific truth.
7. **Propagate:** when a record is superseded or refuted, enumerate dependent records for re-evaluation; never silently rewrite history.
8. **Promote:** working records do not automatically alter constitutional canon. Promotion remains a separate human-authorized action.

## Record state semantics

- `observed`: directly inspected within a named scope.
- `supported`: one or more sources support the claim, without satisfying confirmation gate.
- `confirmed`: passed this workflow's evidence, test, and independent-review gates.
- `inferred`: derived from observations with assumptions stated.
- `hypothesis`: testable proposal without sufficient confirmation.
- `refuted`: contradicted within the stated scope by a recorded test or stronger evidence.
- `indeterminate`: evidence cannot decide.
- `not_run`: the specified test was not executed.
- `blocked`: execution was prevented by a recorded constraint.
- `superseded`: replaced for a stated scope while retaining the old record.

## First controlled benchmark

Compare the current single-author workflow with a role-separated workflow on the same frozen set of research questions. Do not let the challenger see the author's conclusion before its first independent pass. Use a pre-labelled set containing known supporting sources, counter-evidence, ambiguous cases, and deliberate missing-source cases.

Measure separately:
- source precision and recall against the frozen reference set;
- counterexample recall and false-positive rate;
- unsupported-claim rate;
- correct preservation of `not_run` and `indeterminate`;
- dependency re-evaluation recall after a seeded source reversal;
- clean rerun reproducibility.

Do not count the number of agents, documents, or citations as quality. Report denominators and confidence intervals. If the role-separated method does not improve counterexample recall or unsupported-claim rate without unacceptable cost/latency, retain the simpler baseline.

## Security and privacy

Research records must contain public-safe claims and source references only. Do not put personal data, private conversation text, credentials, access tokens, or confidential third-party content into the public repository. A source locator is not evidence that the source supports the claim; reviewers must inspect it. A reviewer ID is an identifier, not proof of independence.

## Known limitations

- The validator checks structure and selected workflow invariants, not factual truth, source quality, reviewer identity, or causal validity.
- Two source IDs may still refer to correlated or copied sources; independent provenance must be manually assessed.
- No multi-model orchestration, blind assignment service, source snapshotter, dependency graph database, or benchmark corpus is implemented here.
- No OCP-NES constitutional proposition is confirmed by this software change.
- External clean-room replication and performance comparison remain `NOT_RUN` until executed by a separate environment/operator.

## Acceptance gates

1. Unit tests pass for valid hypothesis records and invalid confirmation claims.
2. `not_run` cannot carry a fabricated result reference.
3. `confirmed` requires two supporting source IDs, a passed independent review, and a passed test with result reference.
4. Existing ledger behavior remains unchanged.
5. Branch contents are read back from GitHub and compared with submitted content.
6. No merge to `main` or canonical promotion without a separate review and explicit authorization.
