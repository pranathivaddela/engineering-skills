# Reconstruct what a decision could see

Use this fixture when the source records corrections to prior events. It assumes an append-only history of complete state changes, one key per decision, and strictly increasing revision numbers within each event. A retraction removes an event's contribution. A state change to a business value such as "closed" is a valid event. Establish those semantics before adapting the query.

At 10:00 the service acted on a status. At 10:05 a previously unseen event arrived with an effective time of 09:55. At 10:10 that event was retracted. At 10:15 a correction moved an earlier event into the future. A query against today's latest row can leak all three changes into the 10:00 decision.

The following read-only SQLite example uses minutes from 09:00. The availability clock is when the feature became accessible to the prediction path. It can lag the warehouse receipt.

```sql
WITH decisions(decision_id, entity, at_min) AS (
    VALUES ('d1', 7, 60), ('d2', 7, 66), ('d3', 7, 71),
           ('d4', 7, 76), ('d5', 8, 76)
),
history(entity, event_id, revision, effective_min, visible_min, retracted, status) AS (
    VALUES (7, 10, 1, 10, 11, 0, 'pending'),
           (7, 20, 1, 45, 46, 0, 'ready'),
           (7, 30, 1, 55, 65, 0, 'held'),
           (7, 30, 2, 55, 70, 1, NULL),
           (7, 20, 2, 90, 75, 0, 'ready')
),
visible AS (
    SELECT d.decision_id, d.at_min, h.*,
           ROW_NUMBER() OVER (
               PARTITION BY d.decision_id, h.event_id
               ORDER BY h.revision DESC
           ) AS version_rank
    FROM decisions d JOIN history h ON h.entity = d.entity
    WHERE h.visible_min <= d.at_min
),
eligible AS (
    SELECT decision_id, status,
           ROW_NUMBER() OVER (
               PARTITION BY decision_id
               ORDER BY effective_min DESC, event_id DESC
           ) AS state_rank
    FROM visible
    WHERE version_rank = 1 AND retracted = 0 AND effective_min <= at_min
)
SELECT d.decision_id, e.status
FROM decisions d LEFT JOIN eligible e
  ON e.decision_id = d.decision_id AND e.state_rank = 1
ORDER BY d.decision_id;
```

Expected results are d1 ready, d2 held, d3 ready, d4 pending, d5 NULL. Filtering tombstones too early resurrects the hold in d3. Filtering future effective times before selecting the visible revision brings back an obsolete ready event in d4. An inner join drops d5 and inflates coverage.

The fixture assumes updates at the same minute are visible before a decision and higher event IDs win effective-time ties. For real data require an ordering guarantee, logged read position or actual served values. If the history was overwritten, this query cannot recreate it. Bound the query to a small cohort and compare against logged predictions before scaling a potentially large time join.
