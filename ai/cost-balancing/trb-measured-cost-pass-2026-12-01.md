---
status: draft
verified: New ex-15 working tree, 2026-12-01 (TRB cost correction; uncommitted)
---
# TRB measured-cost correction

**Status: the anchor-basis fit was withdrawn and reverted; the five measured classes were then
corrected on the money basis, which is the 2026-11-29 pass's own method.** The applied values are:

| Class | `runningcost` | `max_running_cost` |
|---|---:|---:|
| Class 37 | 134 | 165 |
| Class 47 | 249 | 286 |
| Class 55 | 291 | 320 |
| Class 86 | 76 | 87 |
| Class 87 | 31 | 36 |

The live rows are [measured-cost-corrections-targets](measured-cost-corrections-targets.csv). The
rest of the running costs are unchanged from 2026-11-29. The `fixed_cost` and overhaul fields of
the five are unchanged; only the running field and its end-of-cycle value are corrected. The
Class 47's 1976-77 measurement is a fleet average at age 14-15, not the 1962 new-build rung, so
its 249 is an aged-maintenance level; the class's new-build anchor needs a separate decision.

The anchor-basis values in the body below (37 14, 55 22, 87 4) are retained only as the record of
the rejected method. They are not applied.

**Covers**: the `runningcost` and `max_running_cost` values of the four British Rail locomotive
classes with a measured maintenance figure in
[published-maintenance](../vehicle-cost/published-maintenance.md) (TRB Special Report 180,
Tables 1-2): Classes 37, 47, 55 and 87. Target rows:
[trb-measured-cost-targets](trb-measured-cost-targets.csv).

## What was wrong

**Caveat, same day.** The comparison used below, `runningcost x duty_km + fixed_cost x 12`, is
the **anchor basis**, not a money total. `fixed_cost` and `runningcost` are on different engine
timescales (84.105 and 19,201 raw per 1900 pound), so one pound of distance maintenance counts
19.2 times one pound of standing maintenance in the raw sum. The four classes match on this
anchor basis, but their real-money ratios are 0.19-0.63, a 3.2-fold spread. The broader
reconciliation ([measured-cost-reconciliation](measured-cost-reconciliation.md)) reports the
money basis as the verdict and proposes much larger corrections: Class 37 134, Class 47 249,
Class 55 291, Class 87 31, and the Class 86 (missing from this pass) 76. The convention is
unresolved; the values below are an anchor-basis calibration, not a money-basis one. The +8%
Class 55 qualitative factor is not added on top of the measured figure.

The 2026-11-29 cost pass recorded the TRB figures but did not reconcile every class to them.
Only the Class 47's applied pair reproduced its measured annual total. The other three had
drifted because each was solved from a class-level maintenance model with its own old value and
fixed-cost allocation:

| Class | Measured US$/km | Before | After |
|---|---:|---:|---:|
| Class 37 | 0.44 | 25 | 14 |
| Class 47 | 0.61 | 21 | 21 (unchanged) |
| Class 55 | 0.59 | 10 | 22 |
| Class 87 | 0.13 | 12 | 4 |

The ratios were impossible on one source: the Class 37 was above the Class 47 despite a lower
measured per-km cost, the Class 55 was half the Class 47 despite an almost equal per-km cost, and
the Class 87 was near the Class 47 despite a fifth of its per-km cost.

## The correction

The Class 47 is the anchor: its applied pair gives
`21 x 113,000 + 17,314 x 12 = 2,580,768` raw, which reproduces its measured US$69,100 at a scale
of **37.348 raw per measured dollar**. Each other class is solved to its own measured annual at
that scale, keeping its existing fixed-cost allocation:

```
runningcost = (measured_annual x 37.348 - fixed_cost x 12) / measured_km
```

| Class | Measured annual | Measured km | Fixed a month | Running | Max (M) |
|---|---:|---:|---:|---:|---:|
| Class 37 | US$35,570 | 81,000 | 15,168 | 14 | 17 (1.23) |
| Class 47 | US$69,100 | 113,000 | 17,314 | 21 | 25 (1.15) |
| Class 55 | US$135,500 | 226,000 | 15,745 | 22 | 24 (1.10) |
| Class 87 | US$36,000 | 274,000 | 23,105 | 4 | 5 (1.15) |

The annual total of each pair now reproduces its measured figure at the common scale. The +8%
qualitative specialist adjustment for the Class 55 is **not** added on top: the TRB figure is the
measured maintenance and already includes the specialist work.

## Why it was not universal

The cost pass applied the measured figures where they were the class's primary source, but it had
no reconciliation step against every measured figure in the register. The evidence gate checks
that a row has a source and a method; it does not check whether a measured figure exists elsewhere
in the knowledge base that the row contradicts. The Class 47 passed by construction because its
pair was the anchor; the other three were not compared with it.

The same reconciliation is still owed to the other measured classes: the road, air and water
entries in [published-maintenance](../vehicle-cost/published-maintenance.md), and the steam
boiler figures, which are boiler-only and cannot be used as a whole-locomotive cost. The rail TRB
four are corrected here because they share one source, one year and one measure, which makes the
common scale defensible.

## Validation

- `validate_evidence.py --proposal` on the target file: 6 rows, 0 errors, 0 warnings.
- `dat_pass.py --require-evidence` dry run and write: 6 fields in 3 files.
- The Class 47 was not changed; its pair is the anchor.
