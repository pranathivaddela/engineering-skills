---
name: plan-data-migration
description: Plan or implement a live schema, encoding, rekey, or datastore migration with existing records, mixed versions, backfill, cutover, and rollback. Use for changes that must preserve service or retained data.
---

# Plan Data Migration

Treat the migration as a sequence of states with different safety properties. Prove that every deployed version can read, write, and survive a restart in each state where it can run.

## Inventory the compatibility surface

- Trace producers and consumers through DDL and deployed code, including background jobs, older clients, imports, CDC, materialized views, and retained messages. Record who writes each representation and where old bytes or rows can reappear through replay, restore, or delayed work.
- Build the compatibility matrix for pairs that can actually meet. Exercise new readers with legacy writes and old readers with new writes during rollout or rollback. Include an old read-modify-write cycle that can strip unfamiliar fields. Use representative persisted data, including absent values, nulls, defaults, collisions after normalization, and removed enum values where relevant. Check semantic compatibility with actual serializers as well as schema validation.
- Check the change's lock and rewrite behavior for the engine version, table size, and deployment tooling. Identify the write, transformation, or deletion that makes rollback lossy. Where the mapping drops information, preserve enough data to restore it or make the irreversible transition explicit in the plan.

## Make each transition restartable

1. **Expand.** Add compatibility support in an order that every deployed reader can tolerate. Establish the authority for writes for this phase and how changes reach the new representation. If both representations share one transaction, test that boundary. Across stores, use a durable capture of authoritative changes with observable repair. Two independent writes can split on failure.
2. **Backfill.** Keep progress by a stable range or checkpoint and make chunks resumable. Throttle against the affected online SLOs and replica or log pressure. Use a snapshot and a position paired by the database or connector guarantee, then capture intervening changes. For an in-place conversion, use version checks or equivalent precedence so a late backfill cannot overwrite a newer update or resurrect a delete. Check the record of work against the data after restart.
3. **Verify and cut over.** Compare old and new as of a common committed position or version. Check keys and transformed values, duplicates, deletes, invariants, and realistic query or index behavior. Counts alone can agree after a lost write and a duplicate. For a write-authority switch, establish how in-flight old writes are drained or fenced and how the new authority catches up before accepting writes. Gate traffic on observed parity, lag, and error or latency thresholds.
4. **Retire.** Verify that old writers and incompatible consumers are gone from live traffic, recovery, and supported rollbacks. Remove legacy state after the agreed observation period and retention constraints permit it. Include restored backups and retained event history in the compatibility window if they are still supported inputs.

For each gate, give the evidence, owner, stop condition, and recovery action. Before cutover, prove that a pause and resume leave the old path healthy. After cutover, returning reads to the old store is safe only while it covers all accepted writes. Demonstrate compatible reverse propagation or a controlled catch-up procedure before relying on rollback. Otherwise define how to repair forward after the identified boundary.

## Rehearse the disputed transitions

Test a concurrent update and delete during backfill, failure after a chunk writes but before its checkpoint, and a mixed-version deploy or rollback. Assert values as well as progress. Estimate duration and resource pressure at realistic scale, and identify who can throttle, pause, flip traffic, and reconcile. Report which steps were exercised, using a fixture or staging if production access is outside scope.

## Example

A museum changes loan due dates to timestamps that represent closing time in each branch's time zone. Older checkout terminals keep editing dates during backfill. Test the mapping across an offset change and pause a backfill after its read while a terminal extends the loan. Verify that the target contains the extended deadline after catch-up. Delay support for arbitrary due times until older terminals can preserve them or have retired.
