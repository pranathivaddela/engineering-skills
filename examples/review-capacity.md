# The cheapest cutoff misses the staffing constraint

A quality team can inspect one order per shift. An unnecessary inspection costs 2 units and missing a defect costs 9. In this synthetic example every order receives an independent end-of-day audit, so the team knows the outcome even for unchecked orders. Inspections detect all defects in time. All orders in a shift are visible together before the team must choose. The two shifts cannot trade slots.

Run from the repository root with Python 3.9 or later.

```sh
python3 skills/select-decision-policy/scripts/replay.py examples/orders.csv \
  --fp 2 --fn 9 --capacity 1 --thresholds .8 .7 --floor .2
```

| Policy | Orders inspected | False alarms | Misses | Loss | Slots over capacity |
| --- | --- | ---: | ---: | ---: | ---: |
| Inspect none | — | 0 | 2 | 18 | 0 |
| Highest score each shift | a, d | 2 | 2 | 22 | 0 |
| Score ≥ 0.8 | a, b | 1 | 1 | 11 | 1 |
| Score ≥ 0.7 | a, b, c | 1 | 0 | 2 | 2 |
| Highest score each shift, minimum 0.2 | a | 1 | 2 | 20 | 0 |

The 0.8 cutoff uses exactly two inspections for the day. Both fall in the morning. Reporting daily utilization would conceal an impossible plan. The simulator shows the full demand at each threshold. A real queue would have to drop or defer work.

Orders a and b tie. Lexical ID order chooses a. Hand-picking b after seeing the labels would make the policy look better than the deployable rule. Inspect how often ties occur at capacity and whether ID order systematically disadvantages a group.

**Decision.** Keep the existing process while testing a capped policy on more shifts. On these four orders every feasible candidate loses at least as much as doing nothing. The sample is too small to recommend abandoning inspections. If scores are calibrated probabilities, the break-even point is 2/11. The illustrative 0.2 floor skips the low-value evening check. Validate the floor, tie rule and overflow on untouched shifts before deployment. If only inspected orders receive labels, first address the missing outcomes.
