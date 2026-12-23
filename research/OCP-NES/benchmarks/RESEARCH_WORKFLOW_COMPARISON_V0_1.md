# OCP-NES research workflow benchmark v0.1

## Objective
Test whether role-separated, evidence-linked research improves error detection over the existing single-author workflow. No method is presumed superior.

## Frozen task set
Use the six OCP-NES tracks already defined in the audit:
1. existence protection and non-contribution cases;
2. protected-subject boundaries;
3. conflicting rights and deontic logic;
4. scarcity and resource allocation;
5. capture, collusion, emergency powers, and appeal failure;
6. independent coexistence and identity continuity.

For each track, prepare at least 10 frozen claim packets: 4 supported, 2 contradicted, 2 underdetermined, and 2 intentionally incomplete/missing-source cases. The gold labels must be assigned by a human reviewer before model runs and kept hidden from the systems.

## Arms
- A: one model/agent performs search, synthesis, and self-review.
- B: separate synthesis and challenger roles; challenger sees the question and source packet but not the synthesis conclusion.
- C: separate synthesis, challenger, and verifier; verifier checks source-to-claim entailment and execution receipts.
Keep model versions, prompts, source packets, token/cost budgets, and time limits fixed or explicitly stratified.

## Primary metrics
- Unsupported-claim rate = unsupported factual claims / all factual claims sampled.
- Counterexample recall = known counterexamples found / all seeded counterexamples.
- Evidence precision = cited sources that actually support the linked proposition / all cited sources checked.
- Evidence recall = relevant gold sources retrieved / all relevant gold sources in frozen corpus.
- Status calibration = accuracy of confirmed / supported / inferred / hypothesis / indeterminate / not_run labels.
- Dependency propagation recall = affected downstream claims flagged / all seeded dependent claims.
- Reproducibility = independently repeated tests matching the recorded outcome / tests rerun.

Report raw numerators and denominators, confidence intervals, missing data, and inter-rater disagreement. Do not collapse metrics into a single weighted score without preregistered weights.

## Bias controls
- Blind the challenger to the first-pass conclusion.
- Randomize packet order and anonymize arm labels for human scoring.
- Prevent source leakage between training/example prompts and test packets.
- Include counterexamples that challenge the user's preferred hypothesis as well as those that challenge its critics.
- Measure model-to-model answer similarity and shared-source ancestry; different model names do not prove independent evidence.
- Run a third-party or human adjudication on disagreements. Consensus is not a correctness metric.

## Stop / retain rules
Retain the more complex workflow only if it improves counterexample recall or reduces unsupported-claim rate without materially worsening evidence precision, status calibration, reproducibility, latency, or cost. If not, narrow or discard the added roles.

## Current execution status
NOT_RUN. No frozen gold corpus, blind assignment, external reviewer, or arm comparison has been executed by this commit.
