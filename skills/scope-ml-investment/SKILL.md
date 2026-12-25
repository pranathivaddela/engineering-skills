---
name: scope-ml-investment
description: Decide whether to build, buy, simplify, or stop a proposed ML system. Use for ML design docs, feasibility reviews, and investment decisions before committing to a model or platform.
---

# Decide whether ML earns its operating cost

Start the recommendation with the decision someone can make today. Separate the cost of learning whether an idea works from the cost of operating it. When the user has already committed to a product or technique, apply this reasoning to unresolved scope within it.

## Work backward from a decision

Trace one real case through the existing workflow. Look for a handler, queue, operator screen, service contract, support ticket, or business report. Identify who can take which action, by what deadline, using what information. Follow the outcome back to a record that can be joined to the decision. Mark evidence, estimates, and open assumptions separately.

Write the current rule in executable terms. Include manual overrides, timeouts, cases the team never sees, and which downstream resource limits the action. A better prediction has no value on cases where every possible score leads to the same action. If the binding constraint is operational, consider changing the workflow first.

## Bound the upside

1. Count eligible decisions per period. Narrow these to addressable errors or opportunities after exclusions, deadlines, and action capacity. Compute an optimistic ceiling with perfect information. Check for interactions such as multiple interventions claiming credit for saving one account.
2. Estimate incremental value against the strongest feasible alternative. Include downstream labor, unnecessary interventions, review, vendor minimums, labeling, ongoing evaluation, support and migration. Compare alternatives over the same horizon, including amortized setup and cost of delay. Keep hard constraints such as data residency outside the monetary trade.
3. Solve for the unknown that would flip the decision. For instance, divide incremental monthly cost by recoverable value per success to get the required extra successes. Test a plausible low and high case. If even the ceiling misses, stop that branch. If action changes the outcome, predictive accuracy alone cannot establish attainable value.

## Choose the cheapest decisive test

| Uncertain premise | Test before committing |
| --- | --- |
| Errors are preventable | Blindly replay a stratified sample with only evidence available at decision time. Have an operator attempt the permitted action. Track abstentions and reasons. Replay establishes feasibility. Use a controlled pilot to estimate how often acting changes outcomes. |
| Data is usable | Join a sample of eligible decisions to mature outcomes. Compare coverage across routes including rejected or unreviewed cases. Price the missing instrumentation. |
| A model beats the current process | Compare the incumbent, a repaired rule, and a small model on identical future cases at the same capacity. Include fallback cases and handoff delays. |
| A vendor saves time | Exercise one representative integration with permitted fixtures. Price retries, review, export, exit work, and a provider outage. Require a verifiable way to preserve decision history across versions. |
| Multiple components are needed | Replace one stage at a time with ideal outputs on sampled cases. Estimate recoverable downstream loss. Split at a boundary only when it buys measurable isolation, reuse, or independent control. |

For an architecture review, sketch the shortest path from input to action, fallback, and feedback. Assign responsibilities to existing roles. Identify the decision owner, the responder when predictions fail, and the cost of replacing the approach. Ask each reviewer to challenge one specific assumption. If nobody owns an essential duty, identify it as an unresolved launch dependency.

Close with a bounded next step, success and abandonment criteria, and what evidence would reverse the recommendation. Preserve the team's design-doc format. Skip speculative infrastructure.

## Example

A repair team wants to predict missed visits. Of 400 missed visits per month, only 60 have a reachable customer and an available replacement slot. At 18 units saved per recovered slot, a perfect intervention saves at most 1,080 per month. A managed service costs 1,400 before labor. Test a cheaper confirmation rule, and reconsider the service if dispatch can release more slots before the cutoff. Better classifier accuracy cannot close this gap.
