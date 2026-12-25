---
name: design-ml-serving
description: Choose or revise how an ML prediction reaches its caller. Use for batch versus online inference, feature freshness, training-serving parity, inference latency or cost, and reversible routing or model cutover.
---

# Design ML serving

Start at the caller's action. Trace the feature sources, transformation, model, decision logic, and any writes or downstream side effects from the real entry point. Read request volumes, interarrival bursts, latency traces, batch completion times, feature age, and caller behavior on failure. When measurements are missing, identify the smallest replay or load probe that could change the architecture decision.

## Choose when to compute

- Use precomputed outputs if keys are knowable in advance and the outcome tolerates measured staleness. Compare full candidate coverage with actual lookups and cost per served decision. A batch may be cheaper per inference and more expensive after wasted computation. Define snapshot publication, late partitions, expiration, and the behavior for unknown keys.
- Use on-demand inference with precomputed features for unpredictable keys or request-specific context when source changes within a request add little value. Add live dependencies only when replaying real arrivals shows that fresher information changes enough decisions to justify latency and operational cost. A frequently changing feature can be irrelevant to a decision, and a rarely changing feature can be essential at the moment it changes.
- Separate score age from permission to act. Check fast-changing eligibility or revocation at the last responsible point, including queued work. For strict revocation, test a pause between eligibility check and effect. Have the destination enforce current eligibility at commit or reject stale authorization versions. If the restriction also covers computation or retention, apply it before precomputing or storing results.
- Consider a hybrid only with a reason to carry both paths. Define which cases miss or bypass the cache, whether both paths meet quality expectations, and what happens when all traffic needs the expensive path after an invalidation.

## Establish the serving contract

Record the input and output schemas, feature availability and freshness, treatment of missing or stale values, and the model, transformation and policy versions that must work together. Reuse transformations where practical. For independent implementations, replay the same event-time records through each path and check joins, nulls, units, late events, and decision parity at thresholds. For cached or batched outputs, namespace by compatible versions and publish complete snapshots without mixing epochs. If considering shared feature infrastructure, identify the repeated parity, freshness, or access bottleneck it would solve and cost its migration and on-call ownership for the actual adopters.

Budget end-to-end latency across fan-out, queue time, feature reads, prediction, and response handling. Benchmark representative input sizes and skew at steady load, bursts, cold start, and dependency degradation. When tuning microbatching, include time waiting for the batch to fill. Compare quality at the intended action, tail latency, resource saturation, and cost per usable prediction on target hardware. For compression or hardware changes, recheck the sensitive slices and precision near routing thresholds.

## Make cutover reversible

Hold the current release available, including compatible features, policy config, and cached outputs. Run a side-effect-free shadow where paired comparison is useful. Isolate the shadow's dependency load or sample requests to protect production. Use a limited canary to bound real traffic exposure and observe routing, failures, and fallback use. If ground truth arrives later, distinguish operational rollout gates from evidence of quality. Define who can stop the rollout, the trigger, and the exact rollback operation. Rehearse rollback with the new schema and persisted data in place. Reverting a model pointer alone cannot undo downstream writes or restore expired feature versions.

A parcel-locker selector can precompute travel times but should verify capacity when a customer reserves a slot. Replay requests during bursts to measure how many choices fresh occupancy actually changes. If occupancy lookup fails, use a supported staffed pickup option or decline to promise a locker. Serving an old capacity estimate would shift the failure to the pickup counter.

Deliver the selected path, the observation that justified it, the version and fallback contract, the cost and latency evidence, and the release and rollback owners. Identify the first measurable condition that would justify changing the serving mode.
