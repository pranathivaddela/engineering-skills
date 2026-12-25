---
name: select-decision-policy
description: Turn predictions into actions under asymmetric errors, review budgets or capacity limits. Use to choose classifier thresholds, top-k policies, abstention rules, and offline metrics that reflect operating costs.
---

# Choose an operating policy

Find the score producer and the code that makes the decision. Trace score semantics, transforms, overrides, constraints, tie handling and fallback. Separate the quantity the model learns, the proxy used to compare models, the action taken, and the eventual outcome. A better ranking can coexist with a worse deployed threshold.

## Make trade-offs explicit

- Define one eligible decision, its timestamp, the information available then, feasible actions, who can reverse them and when the outcome matures. State the current policy including missing scores. Check whether taking action changes the label or determines whether it is ever observed.
- Write the consequence of each action under each actual state. Use incremental costs in common units, including true-positive handling cost and downstream labor when relevant. Surface hard limits separately. If estimates are uncertain, show where the preferred policy switches as costs vary.
- For a calibrated probability with only false-positive and false-negative costs, act when the expected missed cost exceeds the expected false alarm cost. The break-even probability is `FP / (FP + FN)` for positive total cost. Verify calibration near the cutoff on deployment-like data, especially after resampling or weighting. For general costs compare expected loss across all actions.
- If treatment can change the outcome, optimize incremental benefit versus the alternative action. High churn risk can include customers no offer can retain. Look for randomized evidence or a justified causal estimate before assigning value to intervention. When evidence is missing, estimate workload and describe the identification gap.

## Simulate the actual operating constraint

| Constraint | Comparison that matters |
| --- | --- |
| Fixed review slots per shift | Replay each shift separately. Rank by expected net benefit when slot costs are equal. Skip negative value and resolve ties deterministically. Compare with the incumbent at equal capacity. |
| Unequal service times | Model durations, deadlines and carryover. Simulate queue age and missed deadlines. Ranking by probability can consume the entire shift on a few long cases. |
| Abstention or manual review | Include human errors, review delay and unreviewed overflow. Compare harm at matched coverage and inspect who gets deferred. |
| Ranked suggestions | Check eligible candidates and recall before reranking. Compare whole lists at displayed depth with graded relevance or first useful result as appropriate. Audit position bias and unexposed items before inferring preferences from clicks. |

Check when the candidates become visible. A retrospective top-k requires all scores before the first irreversible choice. If a morning offer expires before afternoon arrivals, use chronological replay with only then-visible scores, remaining slots and deadlines. Treat whole-day top-k as an optimistic allocation benchmark.

For a small, fully labeled binary dataset, optionally run [scripts/replay.py](scripts/replay.py) with Python 3.9+ from this skill directory. It reads a CSV with `period,id,score,label`, one unique decision ID per row, finite higher-is-more-positive scores and labels 0 or 1. It compares inclusive cutoffs, act on none, and a fixed top-k per period using lexical ID ties. Top-k fills all available slots up to capacity. Add `--floor` to also test skipping low-value items under that cap. Inspect ties at the last slot and test whether the ID ordering systematically favors one group. Costs cover FP and FN only. It reports overload without silently truncating a threshold. It assumes independent periods, no intervention effect and complete labels.

```sh
python3 scripts/replay.py cases.csv --fp 2 --fn 9 --capacity 5 --thresholds 0.2 0.5 --floor 0.2
```

Select on validation data. Freeze the policy and evaluate once on untouched later periods, including peak load, rare cases and fallback. Compare actual action counts, false positives, misses, total loss, worst overload and slice harm against the incumbent. Use paired uncertainty at the independent unit. Report what would reverse the choice, the owner of the operating budget and the signal to revert. If no option satisfies hard limits, say so.

## Example

Two shifts have five slots each. A cutoff sends nine items in the morning and one at night. The daily total looks feasible, yet four morning cases miss their deadline. Compare a per-shift cap plus minimum benefit against adding morning capacity. Track missed value on overflow explicitly.
