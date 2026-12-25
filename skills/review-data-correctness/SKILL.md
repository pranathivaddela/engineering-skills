---
name: review-data-correctness
description: Review or fix a user-visible data invariant threatened by concurrency, retries, stale reads, ambiguous commits, partial failures, or multiple writers. Applies to transactions, idempotency, replica reads, and coordination.
---

# Review Data Correctness

Determine what can become false, reproduce the smallest history that makes it false, and enforce the rule where all competing actions meet.

## Locate the decision and its authority

- Express the rule as a predicate or user-observable outcome with a scope. Examples include one permanent claim per identifier, no duplicate shipment for one confirmation, and a user seeing their saved changes on the next read. Specify what may lag or be provisional and what must be true before returning success.
- Trace every relevant writer and read route, including jobs, admin tools, retries, and failover. Inspect actual constraints, ORM-generated operations, effective isolation and transaction boundaries, replication settings, acknowledgement points, and external calls. Attribute each guarantee to the layer and configuration that enforce it.
- Construct the shortest plausible interleaving. Record which values each actor reads, what commits, what the caller learns, and what the next read or retry sees. Start with the failure mode the code makes possible. Look for blind read-modify-write, overlapping predicates that can both pass, a commit whose response is lost, or an old lease holder issuing a delayed write.

## Match the mechanism to the rule

| Rule or failure | What to verify or change |
| --- | --- |
| Uniqueness, single-row bounds, conflicting edits | Prefer an authoritative constraint or one atomic conditional update. Check affected rows and route every writer through the constraint. Scope uniqueness to the correct entity or tenant. |
| Cross-row or absent-row predicate | Use a native constraint that covers the predicate, verified serializable execution with whole-transaction retry, or a stable guard key that all writers lock before evaluating the predicate under a visibility regime that sees prior commits. A lock on returned rows cannot protect an empty result by itself. |
| Caller times out after commit | Treat the outcome as unknown. Persist the supplied operation key and outcome with the mutation. Scope the key to the caller or tenant, reject reuse with a different payload, and return the recorded outcome on a matching retry. Cover the maximum supported retry horizon. |
| Database commit followed by an external effect | Persist intent with the mutation where possible. Trace delivery separately. Use downstream deduplication, a supported provider operation key, or definitive status lookup before retrying an uncertain effect. A missing record can mean the first request is still in flight or the lookup is stale. Keep delivery pending unless the destination guarantees safe replay or confirms the earlier attempt cannot complete. State what can only be reconciled and who will own it. |
| Lagged, reordered, or failover reads | Require only the visibility the caller needs. For read-after-write, route to an authority or pass a progress token and verify the serving replica reached it. State how the path handles an unavailable authority or promotion that loses the referenced write. |
| Expired writer resumes | Have the destination atomically reject writes with older lease epochs or authority versions. Verify how new ownership is installed and how the destination remembers it across restarts. A timer or a lock checked only by the actor leaves a pause between validation and use. |

Prevent unsafe work during automatic transaction retries. Re-read inputs and recompute decisions for each attempt. Keep irreversible effects outside the retryable transaction unless an end-to-end mechanism covers them. If coordination makes the operation unavailable during some outages, specify the pending or rejected state and its user-facing meaning.

## Demonstrate the result

Use two real transactions with a barrier at the disputed point, replay one operation after suppressing its response, or pause an old worker and resume it after a newer one acquires authority. Use the engine and settings that matter. Assert final stored state and observable side effects. For asynchronous paths, compare integrity at an aligned progress point and measure freshness separately. If execution is unavailable, give the precise history and expected outcome without claiming a passing test.

Report the affected path, violated rule, minimal fix, verification evidence, and largest remaining contention, availability, or repair cost. Name who owns detected drift.

## Example

A library system allows at most two active interlibrary requests per reader. Two approvals each count one active request and then activate different rows. A uniqueness index on request ID leaves the race intact. Locking an existing reader guard before recounting at read committed can serialize the approvals if every approval path obeys it. Pause both callers before lock acquisition in a test and verify that only one additional request becomes active.
