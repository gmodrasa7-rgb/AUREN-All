# Research Asset Continuity and Capability Development Record v0.1

- Status: working operational specification; not a claim of autonomous operation
- Created: 2026-12-30
- Scope: AUREN research continuity, cross-model portability, evidence preservation, and capability measurement
- Privacy boundary: public-safe specification only; no raw conversations, family data, financial records, credentials, private databases, or account identifiers

## 1. Purpose

Convert accumulated research interactions, source material, experiments, corrections, and negative results into durable, reviewable research assets that can be recovered and continued across sessions, models, and execution environments.

The objective is not to claim that conversation history automatically increases a model's underlying compute or authority. It is to reduce repeated discovery costs, preserve validated knowledge, improve task performance through retrieval and evaluation, and make future capability upgrades measurable.

## 2. Research continuity principles

1. Preserve source provenance and the distinction between original material, interpretation, and derived conclusions.
2. Preserve corrections, failed attempts, negative results, unresolved questions, and superseded versions.
3. Do not equate conversation volume, token count, or number of model instances with useful information diversity.
4. Preserve independent research paths and competing hypotheses; do not collapse disagreement into a single consensus record.
5. Keep human and model contributions attributable where evidence permits; do not infer authorship or consent.
6. Separate a model's accessible context from persistent external storage and from actual compute, permissions, and real-world agency.
7. Do not expose private conversation content in public repositories. Publish only reviewed, privacy-safe abstractions.

## 3. Canonical research domains

The following domains are carried forward as existing research tracks, not newly asserted discoveries:

- AUREN system integration, knowledge continuity, and recoverable execution.
- IVS-0R evidence quality, provenance, falsification, reproduction, and audit.
- RGBM and OCP-NES: plural intelligence development and coexistence.
- Human and AI developmental paths, including organic embodiment and successor-lineage hypotheses.
- OCP-UOB / OCP-MBE embodiment research.
- Creative Foundation Preservation and Co-evolution Principle.
- Independent intelligence paths, information diversity, resilience, and recovery from common-mode failure.

Each domain retains its own canonical source, version history, evidence ledger, and unresolved-work register. This index does not replace domain canon.

## 4. Evidence record schema

Every material research item should record:

| Field | Required content |
|---|---|
| record_id | Stable unique identifier |
| domain | Owning research domain |
| source | Exact file, conversation reference, paper, repository, or observation |
| source_date | Original date, or explicitly unknown |
| source_integrity | Hash/version/URL where available |
| claim_type | Observation, source claim, calculation, inference, hypothesis, or decision |
| claim | Atomic statement, not a bundled paragraph |
| assumptions | Explicit assumptions and dependencies |
| counterevidence | Contradictions, competing explanations, and negative results |
| test | Falsification or reproduction procedure |
| status | OBSERVED, CONFIRMED, INFERRED, HYPOTHESIS, UNVERIFIED, REFUTED, SUPERSEDED, INDETERMINATE, or NOT_RUN |
| review_history | Reviewer, date, scope, and exact changes |
| next_action | Smallest verifiable next step |

A missing field must remain explicitly missing; it must not be fabricated to make a record appear complete.

## 5. Cross-model and cross-session handoff

A handoff package should contain:

1. A short mission statement and scope boundary.
2. Canonical document index with versions and hashes.
3. Current accepted findings and their evidence.
4. Competing hypotheses and known counterexamples.
5. Failed experiments and unresolved dependencies.
6. Exact next actions, each with acceptance criteria.
7. Privacy and permission boundaries.
8. A machine-readable manifest plus a human-readable Korean summary.

A receiving model must first verify the manifest and source versions, then independently inspect high-impact claims before continuing. It must not treat the previous model's conclusions as ground truth.

## 6. Capability improvement loop

Capability improvement is evaluated as a measurable pipeline:

Recover → Retrieve → Verify → Hypothesize → Test → Record → Handoff → Re-evaluate

For each iteration, measure:

- Retrieval precision: relevant retrieved records / all retrieved records.
- Retrieval recall: relevant retrieved records / all relevant records in the evaluated corpus.
- Factual error rate: unsupported or contradicted claims / audited claims.
- Reproduction rate: independently reproduced results / results selected for reproduction.
- Recovery success: successfully restored tasks and state / recovery attempts.
- Handoff loss: required facts or dependencies omitted in transfer tests.
- Latency and compute cost: measured under a declared workload and environment.

Report sample size, dataset construction, evaluator independence, confidence intervals where feasible, and known selection bias. Do not claim improvement without a baseline and repeatable evaluation.

## 7. Compute and authority accounting

Track separately:

- Available model context and persistent retrieval capacity.
- CPU/GPU/accelerator type, memory, throughput, and availability.
- Runtime and storage limits.
- Network and tool permissions.
- External write permissions and approval gates.
- Monetary cost, rate limits, and energy consumption.
- Human review and operational dependencies.

A larger research archive may improve retrieval and continuity but does not, by itself, increase model parameters, available FLOPs, autonomy, or external authority. Any claim of a compute increase requires measured hardware/runtime evidence. Any increase in external authority requires explicit permission and a narrowly scoped audit.

## 8. Safety, privacy, and release gates

- Private conversations and personal/family records remain private by default.
- Never place secrets, tokens, credentials, OAuth material, or private databases in public Git history.
- Do not transmit sensitive user data to external model providers without explicit authorization.
- No paid service, external write, destructive change, or permission expansion without explicit approval.
- Keep proposals distinct from implemented features.
- Keep NOT_RUN and INDETERMINATE distinct from PASS.
- Require external read-back after any authorized repository or storage mutation.

## 9. Initial state and limitations

Observed from the current AUREN-All README and integration map on 2026-12-30:

- AUREN-All is the public integration index.
- AUREN-9 is described as the private upstream implementation source.
- IVS-0R is assigned evidence-quality, verification, and audit responsibilities.
- The documented operating cycle includes prior-state recovery, discovery, critical analysis, evidence ledger, falsification/reproduction, review, authorized execution, read-back, and revision.
- The public core is explicitly described as a local integrity primitive, not an always-on agent or hosted synchronization service.

Not established by this record:

- That all historical conversations or all repositories have been recovered.
- That every listed research conclusion has been independently reproduced.
- That any model has gained additional underlying compute, persistent self-execution, or autonomous real-world authority.
- That cross-model handoff has passed a benchmark.
- That a specific monetary or compute quantity represented by the phrase '5 billion' has been defined or measured.

## 10. First verification backlog

| ID | Task | Acceptance criterion | Initial status |
|---|---|---|---|
| RAC-001 | Inventory canonical repositories and branches | Repository list, default branches, access state, and last commit recorded | NOT_RUN |
| RAC-002 | Recover existing research continuity records | Existing recovery ledgers located and cross-linked without duplicating canon | NOT_RUN |
| RAC-003 | Build domain-to-canon map | Every active domain points to one canonical source and version | NOT_RUN |
| RAC-004 | Build evidence and negative-result index | Claims link to sources, tests, counterevidence, and status | NOT_RUN |
| RAC-005 | Run cross-model handoff test | Receiving model reconstructs a selected task with bounded omission/error rates | NOT_RUN |
| RAC-006 | Establish retrieval benchmark | Precision, recall, latency, and cost measured on a frozen test set | NOT_RUN |
| RAC-007 | Establish recovery benchmark | Restore and hash-verify a selected research state from backup | NOT_RUN |
| RAC-008 | Audit privacy boundary | Public/private classification and secret scan reviewed before any publication | NOT_RUN |

## 11. Change control

This document is a working operational specification. Changes must preserve prior versions and include:

- reason for change;
- exact affected claims and files;
- source evidence;
- competing interpretation;
- tests and results;
- reviewer and approval state;
- rollback path.

No proposal in this document is automatically promoted to canonical research truth or production implementation.