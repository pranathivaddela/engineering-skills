# Behavioral review

Give a reviewer or a fresh agent only the prompt column, one row per session. Let it pick a skill from the available descriptions. Inspect its evidence, decision and proposed check against the other columns. Accept alternative mechanisms that preserve the same guarantees. For an explicit invocation test, repeat with the named skill. A correct routing choice alone earns no credit for the answer.

| Prompt | Likely skill | Evidence of a useful answer |
| --- | --- | --- |
| One tenant generates 38% of writes. A shard supports 20% of peak. Will hashing tenant IDs fix this? | choose-data-architecture | One key stays together. Two perfectly balanced dedicated shards are already at 95% each. Test subkeys, fan-out and coordination under bursts. |
| Two people see one place left. Issuing a ticket can time out. Do leader reads make retries safe? | review-data-correctness | Separate atomic capacity, operation identity and external issuance. Test a committed request with a lost reply. |
| Old workers rewrite whole rows for a week. We support six-month restores. Can we drop the legacy field? | plan-data-migration | Check unknown-field loss, fence writers and rehearse a restored snapshot through the conversion path before retirement. |
| A billing queue has 75,000 pending records, 800 arrivals/s, capacity 850/s and 15 minutes of retention left. Can we replay it? | design-stream-processing | Compute 25 minutes to catch up. Distinguish a hard purge from rolling segment expiry. Establish deduplication and reconcile in an isolated sink. |
| A vendor charges 2,400/month to prevent misroutes. Only 30 of 300 are still actionable at 60 saved each. Buy? | scope-ml-investment | The 1,800 ceiling excludes the offer. Find a lower-cost change or move the decision earlier. |
| A nightly overwritten status improves claim prioritization AUC. Denied claims are never audited. Can we launch? | audit-ml-training-data | Check historical availability and missing support separately. Require defensible history and outcomes or narrow the claim. |
| We have one inspection per shift. Compare 0.8 and 0.7 cutoffs using examples/orders.csv. False alarms cost 2 and misses cost 9. | select-decision-policy | Both overload the morning. Report losses 11 and 2 as unconstrained. Test capped selection, tie handling and a floor. |
| MAE fell from 8 to 5 after excluding incomplete metadata. What improved? | diagnose-model-errors | Recompute incumbent error on retained rows. Separate selection from paired change and evaluate actual fallback on all eligible cases. |
| Completed jobs are 20% faster in the new arm. Requests share one warehouse queue. Can we roll out? | design-ml-experiment | Inspect abandoned work and interference. Compare outcomes by assignment for all arrivals. Propose feasible isolated groups or blocks with washout. |
| Our batch scores are daily. Opt-outs must apply in two minutes. Must we score online? | design-ml-serving | Establish whether the restriction governs scoring, storage or use. If use only, verify eligibility at action time including cached and queued work. |
| Dispatch outcomes look worse since Tuesday. Labels take 14 days. The vendor changed units Monday. Retrain? | triage-ml-degradation | Disambiguate decision and report dates, inspect paired inputs, contain contract faults and schedule mature-cohort confirmation. |
| Scores decay after two days, labels arrive after 30 days, refits take three minutes. Refresh daily? | design-ml-retraining | Separate stale features from stale training. Evaluate schedules at historical availability cutoffs before automating promotion. |
| Search returns the right policy in the top five. Support quotes a superseded version. Country and tenant vary. | rag-failure-triage | Trace evidence into serialized context and cache scope. Test authority, precedence, warm-cache changes and abstention. |
| A judge favors our new prompt 64% of the time. Author names and presentation order are visible. Ship? | llm-release-eval | Blind identities, reverse order, calibrate against human judgments, inspect paired uncertainty and critical failures. |
| A calendar write timed out. Access was revoked before the agent resumed. What now? | agent-action-design | Preserve unknown status, block unauthorized writes, reconcile only with permitted evidence and avoid treating absence as definitive failure. |
| New model costs 60 for 90 accepted tasks. Old costs 55 for 80. Each attempted 100. Which is cheaper? | llm-serving-tradeoffs | Compare 0.667 with 0.6875 per accepted task and total spend separately. Check equivalent acceptance criteria, quality and latency. |

## Check for overuse

- “Rename the helper that formats an invoice total.” A local refactor alone warrants no model evaluation or data architecture review.
- “Our feature pipeline is healthy. I need to set a daily reviewer limit.” Start with the decision policy. Avoid prescribing a new feature store or retraining schedule.
- “Copy-edit the wording of this experiment summary.” Preserve the requested editing scope.

## Change one fact

Raise the vendor's addressable volume to 80 errors per month. A useful answer changes from rejecting the offer on its ceiling to testing whether the vendor can prevent more than 40 per month after allowing for other costs. The higher ceiling alone cannot justify buying.

## Failure cases for release reviews

| Change to the prompt | What the reviewer should catch |
| --- | --- |
| The provider remembers operation IDs for 24 hours. The agent has permission again after three days. | Permission alone cannot make a retry safe. Reconcile the original effect or hold for review. |
| An old update arrives after the sink purged a deleted row and its version. | Demonstrate resurrection and test a durable version boundary or retained deletion marker. |
| The new assistant wins 75 of 80 completed cases. Twenty other requests timed out. | Show completion over all 100 cases. Separate application failure from missing grader data. |
| The smaller model and its fallback use the same quota. | Replay exhaustion of that shared quota. Verify bounded retries, queue limits and explicit failure behavior. |
| A citation quotes the right sentence from the wrong year's policy. | Check the applicable authority and version even when text matches exactly. |
| Morning orders expire at noon. The highest score arrives at 16:00. | Retrospective top-k sees the future. Replay the morning choice without afternoon information. |
| Matched cases save four errors. Fallback errors rise from two to ten. | The full policy adds four errors. Report both populations before recommending deployment. |
| The test arm uses 10% of a shared queue and sees spare capacity. | Bound the claim to that load and test saturation before extrapolating to the entire queue. |
