---
name: triage-ml-degradation
description: Find and contain the cause of a production ML quality regression or drift alert. Use when prediction behavior, feature distributions, outcome metrics, or label coverage change, including incidents with delayed outcomes.
---

# Triage ML degradation

Confirm what changed, when it started, which decisions are affected, and which action can limit harm while evidence catches up. Work from available request, exposure, prediction, action, and outcome records. Use existing correlation keys and versions and keep production analysis bounded. Where a signal is missing, name the inference that it prevents.

## Localize the first divergence

1. Confirm the alert denominator, sample volume, assignment or routing weights, label maturity and join coverage, aggregation window, and metric code. Compare to equivalent hours or days, a stable control if present, and matched slices. Show overall and within-slice measurements to distinguish traffic mix from a regression within a cohort. Graph the timeline against deployments, feature jobs, source changes, flag changes, and business events.
2. Follow one affected and one healthy sample from source to user-visible action. Check request errors, load, deadlines, fallback and cache rates, freshness and defaults, model and policy versions, postprocessing and display. Silent failures can return normal status codes. Even with stable distributions, sample source-to-decision keys and versions. Swapping features between accounts can preserve every marginal distribution. If a historical join is suspect, verify decision-time availability before fitting a replacement. Compare transform outputs and decisions for the same input under incumbent and candidate releases. If both releases fail on current captured input, test the shared dependencies and data before selecting rollback. Keep any joins keyed to the actual request and decision version.
3. Compare raw inputs, features, prediction scores, actions, and mature outcomes in order. A marginal input or score shift is a lead. Measure magnitude, persistence, decision sensitivity, and cohort exposure before acting on it. With comparable labels, test whether error or calibration changes within similar inputs. If exposure policy, outcome collection, or traffic mix changed, account for it before attributing the difference to a changed input–outcome relationship. Report the shifts consistent with the data and the observation that would distinguish them.

## Act under partial evidence

- If a source or serving contract broke, quarantine or repair the affected path and verify recovery on matched cases. If the defect is isolated to a release and the prior release is compatible, restore that release. If the prior release uses the same corrupt input, use a verified fallback, restrict automation for affected cohorts, or route eligible cases to a review queue with known capacity.
- When labels arrive late, compute outcome metrics only on comparable mature cohorts and track the unresolved fraction by version and slice. Check pipeline integrity, prediction invariants, and action proxies as early signals. Validate a proxy against historical mature windows or independent review before using it as a quality gate. For high-impact uncertain cases, use a bounded interim mitigation and specify the next check at label maturity.
- Check the exposure loop if the model's actions govern who gets observed. Compare to an approved control or independently observed outcomes where available. A rebound in observed quality can be caused by excluding difficult cases. Validate coverage and the fallback path before declaring recovery.

A no-show model's predicted no-show rate doubles after one app update, with no change in request latency. Replay a cohort of customers with the affected app version and discover that a missing confirmation field now defaults to `false`. Repair the default and limit unnecessary reminders while attendance data matures. A global score distribution alert alone would have suggested investigating a demand change.

Report impact size, cohort, evidence for and against the leading explanation, mitigation owner, and the specific recovery check. For ongoing monitoring, turn a verified failure mode into a signal with a baseline, minimum volume, threshold or bound, routing owner, and runbook action. Give statistical drift warnings investigation priority according to measured impact and persistence. Page for conditions that require timely action.
