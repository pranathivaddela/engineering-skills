---
name: llm-release-eval
description: Build or run an application-specific evaluation for an LLM, prompt, or generative AI pipeline release. Use for regression gates, acceptance datasets, and calibration of LLM judges.
---

# Decide whether an LLM release meets its acceptance criteria

## Define what would change the release decision

Inspect the normal runtime path, current release bundle, failure reports, approved evaluation examples, and existing rollout criteria. Tie each criterion to a user outcome, a required system invariant, or a cost or latency limit. Before comparing variants, record the blocking failure classes, minimum useful improvement or acceptable regression, and who can accept residual risk. If targets are absent, label the proposed thresholds and present a conditional verdict.

Use representative authorized cases and separately identify critical slices that would be hidden by traffic-weighted scores. Include prior failures, legitimate abstentions, boundary cases, and relevant model or tool errors. Track expected outcome, allowed alternatives, and label provenance. Split development and final evaluation by source, customer, conversation, or time as appropriate to the leakage risk. Near-duplicate cases from a single conversation should count as related evidence.

## Run a comparison that can diagnose regressions

1. Record the prompt, model and decoding configuration, retrieval and tool versions, environment, datasets, and grader versions. Compare the actual runnable baseline and candidate on paired cases. Freeze available external state in replay and exercise changing dependencies separately. Report any unavailable baseline, unstable provider alias, or replay gap.
2. Check objective behavior in code where feasible. Validate schema, facts with a trusted reference, application state, and deterministic transformations directly. Score components when a lower-level signal can identify the failure, and retain a whole-task check for interactions. For subjective criteria, give each grade observable anchors and examples of borderline outputs. Assess quality dimensions independently when one can mask failure in another.
3. Calibrate a model grader against adjudicated examples from the slices that matter. Blind variant identity and swap presentation order on a paired sample. Watch disagreement on concise versus verbose answers and on critical failures. Allow ties and insufficient evidence. When grade changes drive the decision, review disagreements with a qualified human and rerun both variants on a new grader version. Treat grader explanations as leads for review.
4. Account for every assigned case in each arm. Count application timeouts and invalid outputs against task completion. Report grader outages as unknowns and bound their impact on the verdict. Show unmatched pairs by cause before reporting paired deltas, counts, and uncertainty for key slices. Repeat a subset when sampling variation could change the verdict. Use an interval appropriate to the dataset where possible, resampling by source or conversation when observations are correlated. Retain important failures even when sparse. A small zero-failure sample leaves uncertainty about the underlying failure rate.

## Close the release gate

Provide a go, hold, or restricted rollout recommendation with the exact bundle, failed and unverified gates, representative examples, and measured budget impact. Include cost per acceptable task and end-to-end latency if the change affects runtime. For a rollout, identify the owner, live signals, stop thresholds, and recovery action. Treat voluntary ratings and follow-up requests as leads to audit against outcomes because response and selection bias can change the apparent trend.

For example, a new invoice assistant improves overall preference by writing clearer summaries while occasionally misreading credit notes as amounts due. Check signed totals deterministically and evaluate credit notes as a defined slice. If that slice fails its financial correctness gate, surface it as a release blocker even when the average preference score rises.
