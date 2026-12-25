---
name: audit-ml-training-data
description: Verify that an ML training or evaluation dataset matches the decisions it claims to support. Use when reviewing labels, dataset builds, backfills, point-in-time joins, split validity, feature leakage, or implausible offline results.
---

# Audit ML training data

Find the first place where the dataset diverges from what the predictor would know or whom it would serve. Determine which metrics and artifacts that divergence invalidates.

## Trace examples from the decision backward

1. Open the caller or prediction logs, then the actual dataset builder, feature queries, label join, split code, and evaluation manifest. Establish prediction time, example key and grain, eligible population, and outcome horizon. Use bounded, authorized samples or existing fixtures. From specs alone, mark checks as unverified.
2. For influential features, record the event or effective time, when the value first became knowable to the serving path, and what gets overwritten. Check both the observation cutoff and availability at the decision boundary. An old event ingested late, or an old row rewritten after the outcome, can still leak. When availability history is absent, verify against retained snapshots or served values. Otherwise exclude the feature from the trusted evaluation or qualify the claim. Check join cardinality, time zone, lookback boundary, deduplication order, and behavior when the online key is missing.
3. Trace a positive, a negative, an unresolved example, and an unobserved example where applicable. Record label source, policy version, observation window, adjudication, and delays. Mark requests whose outcome window is incomplete as immature. Separate never exposed, never reviewed, and never observed from observed negatives. If a policy determines who gets a label, measure coverage by action and cohort. Claims about excluded cases need independently observed outcomes or an evaluation design with support for those cases. Sampling weights cannot restore missing support.

## Try to disprove the offline score

- Match the holdout to the claim. For future traffic use chronological cutoffs and ensure training labels were observable when that simulated model would have been trained. For new-account generalization hold out account groups. For returning-account traffic, earlier history can be legitimate evidence. Check overlap from duplicate records, retries, related entities, or synthetic variants when they share outcome information.
- Inspect fit boundaries for imputers, scalers, vocabularies, target encoders, resampling, and tuning. Trace pretrained checkpoints and cached encoders to their own fit data and cutoffs where available. A clean downstream split cannot undo earlier access to held-out targets. Mark unknown ancestry as a limitation. Fit learned transforms on training rows. When a row's target could enter its features, exclude it and honor the same group and temporal boundaries when estimating the feature. Preserve evaluation prevalence or document known sampling weights. Repeated selection on a holdout consumes it as independent evidence.
- For corrected event histories, use the [worked point-in-time fixture](references/as-of.md) to check whether the query selects a version before applying its effective time and deletion rules.
- Quantify the problem with coverage and overlap counts, and denominators by relevant slice. Try a timestamp boundary fixture, duplicate-group assertion, sampled offline-versus-served comparison, or ablation of suspicious columns. Compare the corrected dataset against the same baseline with the same eligibility and analysis window. A score drop is a useful estimate of the effect, but the lineage violation stands on its own evidence.

An order-cancellation model joins a shipping table on `order_id` using the last warehouse state. Rebuilding Tuesday's examples on Friday adds carrier scans that were unavailable at checkout. Removing the scan field can leave its proxy in `shipping_status`. Replay the checkout-time values or drop both features, then evaluate on a later mature cohort.

Report the verified violation or unresolved assumption, exact query or artifact, affected rows or slices, and metric claims the owner can still use. Prioritize a fix at the producer or dataset builder and a regression check at the failing boundary. Include the backfill or annotation cost, the datasets and models to rebuild, and who owns that decision. Preserve existing experiment artifacts so corrected results remain comparable.
