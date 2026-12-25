---
name: design-ml-experiment
description: Plan or interpret an online experiment for an ML-driven product change. Use for A/B tests, switchbacks, interference, biased exposure logs, inconclusive results, and rollout decisions based on causal impact.
---

# Decide what a product experiment can prove

Inspect assignment code, exposure logs, event joins, dashboards and the planned rollout. State the decision, target population, alternative policy and minimum effect worth shipping in natural units. Identify who bears the downside. Distinguish an engineering canary from an experiment powered to measure value.

## Follow one eligible unit

Trace eligibility before assignment, assignment persistence, actual exposure, fallback, repeat visits, conversion and outcome maturity. Check that each arm logs failures and zero outcomes. Count distinct units at each step by arm. An impression emitted only when a model succeeds creates a selected population. Start with outcomes by original assignment for all eligible units. Report exposure and failure rates separately. If the assignment denominator is lost, limit claims and repair logging first.

## Pick the unit that contains the effect

- Stable independent users can receive sticky assignments. For shared accounts, teams or shared inventory, map how treatment changes another unit's opportunities. Randomize the smallest sufficiently isolated group. Account for unequal sizes and the number of independent groups in inference.
- For common capacity pools, consider randomized time blocks within isolated markets. Balance weekday and hour. Estimate carryover from queues, caches, learning or inventory depletion. Predefine washout windows and analyze at the randomized level with serial dependence accounted for. Persistent effects beyond feasible blocks can rule out a switchback.
- Interleaving can compare ranker preferences when both contribute results to one list. It cannot by itself price the effect of deploying a whole ranking policy. If a shared learner updates from both arms, isolate training state or define exactly which joint policy is being estimated.
- Where randomization is infeasible, name the assumption making a comparison credible, test a falsification such as pre-period placebo dates, and show plausible confounding. Offline replay needs support for the new actions and defensible exposure probabilities. Without these, limit the conclusion to observed behavior.

State the target rollout fraction. A 10% cohort can fit spare capacity while full deployment saturates the queue. Compare isolated pools at intended utilization or randomize exposure fractions across independent groups. Limit conclusions to tested load when scale changes the effect.

## Make the decision reproducible

1. Define the primary metric, numerator, denominator, attribution window, treatment of repeated outcomes, and whether each unit or event has equal weight. Pick explicit guardrails and tolerable harm margins with their owners. Freeze metric versions and eligibility logic.
2. Estimate variance and feasible duration from mature historical units. Replay the intended randomization under zero effect and an injected minimum useful effect. Preserve clustering and seasonality. Report false alarm rate and power estimates or the missing data required. Allow time for enrollment, business cycles and delayed labels.
3. Before reading impact, check assignment proportions against the configured allocation by ramp phase, cross-arm contamination, invariant pre-treatment attributes and differential missingness. Investigate unexplained sample ratio mismatches. Use a fixed analysis horizon or a specified sequential design. Define immediate safety stops separately.
4. Report absolute effects and compatible intervals at the randomization unit, plus exposure, guardrails, and limits to generalization. Address multiple comparisons for planned claims. Mark exploratory slices. Compare the entire interval with the decision thresholds. A wide interval spanning material harm and benefit leaves the decision open. Describe the next measurement and who can pause rollout.

## Example

A queue scheduler appears to reduce waiting time among completed jobs. It also discards slow jobs earlier. Reconstruct assigned arrivals including dropped jobs. Measure on-time completions per eligible arrival and inspect abandonment. Because both schedulers draw from one pool, a request-level split can make treatment faster by slowing control. Compare separately provisioned pools or randomized blocks long enough for the backlog to clear.
