---
name: design-stream-processing
description: Design or review a CDC pipeline, durable event consumer, stream join, windowed aggregation, or continuously updated projection when ordering, late data, replay, or sink effects affect correctness.
---

# Design Stream Processing

Start at the visible output. Define what it means, when it can change, and what happens when the same input is processed again.

## Recover the actual contract

- Inspect producer IDs and schemas, broker keys and retention, consumer settings, state and checkpoint code, and every sink. Trace one real or fixture record from authority to output, with its record identity, key, version or offset, timestamp, acknowledgement, and checkpoint. Ask which acknowledgement a caller interprets as success.
- Compare a scheduled batch when its freshness and rerun time meet the requirement. For continuous processing, identify who needs replay and independent progress. A work queue may be enough for one-off tasks. A projection you must rebuild requires a source snapshot paired with subsequent changes or a retained history that can reconstruct the output. A compacted changelog can rebuild current state given complete keys and correct deletion handling. Historical windows need the history they aggregate.
- Specify where ordering is guaranteed and which events must share a key. For entity state, verify how stale updates and deletes are rejected using a comparable source version. If deleting a row also erases its version, a delayed update can resurrect it. Retain a deletion version through the latest supported replay or reject earlier events using a durable version boundary. Test an old update after tombstone cleanup. An offset orders records within its partition. Cross-partition or multi-source updates need an explicit version or merge rule. Check key changes, rebalances, and the cost of joins or repartitioning. Estimate whether growing the consumer pool helps the busiest key.

## Set time and join semantics

For a windowed or joined output, choose the source of event time and state how processing time is used. Define the window boundary, timestamp anomalies, watermark policy, idle partitions, and what happens to events later than the deadline. A watermark supports a policy for emitting results. Provide an explicit correction, backfill, or documented omission for beyond-policy arrivals. Derive the state and retention budget from the promised time horizon and observed skew.

For a stream-to-table join, check whether the result should use the reference value at event time or at processing time. An event-time join needs retained reference history and a defined response to missing versions. For a stream-to-stream join, bound the match interval and when unmatched records can appear. For changing tables, specify how updates and deletes retract or replace prior results. Verify replay semantics when a lookup can change over time.

## Follow failures through the sink

- Draw where source progress, state, and output are durable. A crash after a sink write and before a checkpoint can duplicate an effect. Checkpointing before a successful sink write can lose it. Establish atomic commitment across the relevant boundary, or a destination that can safely reapply the same logical effect with a durable key and version semantics.
- Scope every delivery claim to the components that participate. Broker or processor transactions can cover some sinks. For callbacks, emails, or provider requests, verify the receiver's deduplication or definitive outcome lookup. A missing receipt alone cannot exclude an in-flight action. During rebuild, use an isolated destination or disable irreversible effects unless reapplying them is intentional and safe.
- For a conservative retention budget include consumer downtime plus catch-up time with live arrivals. For backlog `B`, measured recovery rate `C`, and ongoing arrival rate `A`, estimate catch-up as `B / (C - A)` when `C > A`. Include checkpoint restore and check the busiest partition. For rolling expiry compare the projected read time of each at-risk segment with its deletion deadline. Full catch-up can finish later than the first deadline if older segments are read in time. For a fixed purge, the whole affected range must clear before it. If recovery cannot outrun ongoing writes, plan for staged rebuilding or additional recovery capacity.

Demonstrate with a short input whose expected output is known. Include a duplicate, out-of-order update or delete, a late event on the boundary, and a crash at the sink/checkpoint boundary when those affect the contract. Compare replayed output with live output at the same progress point. Measure end-to-end freshness, oldest outstanding work, checkpoint age, rejected or late events, and reconciliation drift where relevant. Name the owner and trigger for pausing, repairing, and replaying.

## Example

Parking meters report occupancy after reconnecting. A city dashboard publishes five-minute counts and a weekly rebuild. Meter timestamps assign readings to windows, and meter sequence numbers prevent a retried occupancy update from moving the current state backward. Decide how the dashboard shows a late correction. Replay the same readings through an isolated sink with a crash after output and confirm that each corrected window has one current result.
