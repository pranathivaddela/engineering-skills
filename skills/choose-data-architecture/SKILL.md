---
name: choose-data-architecture
description: Choose or review a datastore, data model, index, partition key, replica strategy, or dedicated read model when an application has a concrete workload, latency, capacity, or recovery decision.
---

# Choose Data Architecture

Find the smallest change that meets the workload and recovery requirements. Keep the current architecture in the comparison, including tuning or isolating its most expensive path.

## Find the limiting operation

- Trace the important reads and writes from their normal entry points into query code, DDL, indexes, replica routing, and downstream stores. Identify the authoritative writer for each dataset and which copies can be rebuilt. Confirm effective topology from deployment configuration or telemetry before assuming it from repository defaults.
- Use available traces, query plans, cardinalities, production-like fixtures, and capacity or incident evidence. Identify which operations dominate latency, load, lock contention, or recovery time. Capture peak concurrency, p95 or p99 by operation, rows scanned versus returned, read/write mix, growth, and the heaviest key or tenant when relevant. For missing measurements, provide a range or a measurement that would change the recommendation.
- State the limits that would reject a choice. Include required tail latency and throughput, acceptable stale reads, tolerated data loss, time to resume service, and budget where they matter. Use the workload's actual peak and skew. An average query or tenant can hide the bottleneck.

## Compare designs at the point where they diverge

- **Data shape.** Start with which facts change together and which relationships must be constrained. Embedding can favor bounded aggregates read as a unit. Independent updates to shared facts favor references. Justify a graph engine with recurring traversal shapes and realistic branching and depth. Show whether the current model can already serve those paths.
- **Access path.** Test an index, a narrower query, or an isolated read workload before changing the primary store. Account for index maintenance, write amplification, and space. If scans or specialized search dominate, consider a rebuildable projection and price its lag, refresh, reconciliation, and restore. Test a write-optimized engine with compaction, background work, and a populated dataset.
- **Partitioning.** For each candidate key, estimate load on the busiest shard and which queries touch multiple shards. Run the top tenant and time-correlated bursts through the mapping. Hashing spreads distinct keys. A single hot key still maps to one shard. If bucketing splits that key, quantify the resulting query fan-out and cross-bucket coordination. Include secondary-index traffic and the impact of rebalancing during peak use.
- **Replication.** Trace which writes count as acknowledged and which reads may use lagging copies. Show what a regional outage or failover does to acknowledged writes, read freshness, and the write path. Price synchronous acknowledgments in tail latency and the failure modes in which writes must wait or reject.

Validate the disputed assumption with a representative comparison. Include slowdown under concurrent background activity, a hot slice of the dataset, or a failure drill where that is the deciding risk. Use authorized read-only evidence, staging, or a fixture. An execution plan that runs a statement requires the same care as running the statement directly.

Return the decision, the evidence that selects it, and the measurable condition that would reopen it. Estimate recurring infrastructure, backfill and restore effort, and the team responsible for lag, failover, and repair. Call out which measurements are still estimates.

## Example

A municipal permits portal needs faster parcel lookups. Request traces show that weekly staff exports scan the same tables during peak hours while indexed parcel lookups are fast outside the export window. Compare an isolated export copy against sharding the write database. Benchmark peak lookup latency during exports and verify that the copy's measured lag meets the export deadline. Keep permit approval and the immediate confirmation read on the authority.
