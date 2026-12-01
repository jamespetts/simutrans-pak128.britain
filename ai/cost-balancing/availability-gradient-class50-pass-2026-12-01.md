---
status: draft
verified: New ex-15 working tree, 2026-12-01 (Class 50 availability gradient; uncommitted)
---
# Class 50 availability-gradient pass

**Covers**: the `starting_availability`, `minimum_availability`, `availability_decay_start_km`,
`runningcost` and `max_running_cost` values written to `New/trains/br-cl50.dat` on 2026-12-01.
The target rows are
[availability-gradient-class50-targets](availability-gradient-class50-targets.csv). They
supersede the 84/84 rows for `BR-Class50` in
[availability-differentiated-targets](availability-differentiated-targets.csv) and the withdrawn
85/85 rows in [wear-availability-targets](wear-availability-targets.csv). The wider
flat-availability finding is in [availability-flatness-audit](availability-flatness-audit.md).

## What changed

| Field | Before | After |
|---|---:|---:|
| `starting_availability` | 84 | 84 (unchanged) |
| `minimum_availability` | 84 | 50 |
| `availability_decay_start_km` | 0 (omitted) | 5,198 |
| `runningcost` | 33 | 35 |
| `max_running_cost` | 41 | 43 |
| `max_distance_between_overhauls` | 10,395 | 10,395 (unchanged) |

## The 50 per cent floor

The 50 per cent is **anecdotal**. The user recalls that the class was around 50 per cent
available in the early 1990s, after overhauls ceased in 1988 and Old Oak Common was not
maintaining it well. The figure is recorded as `[RECOLLECTION:2026-12-01]`, graded `ESTIMATE`
and given `very low` confidence. It is used only as the floor while the overhaul is deferred,
not as a whole-life average.

The only measured deferred band in the record is the Class 60 stored fleet at 25-50 per cent
([wear-report-availability](wear-report-availability.md) section 2). The 50 per cent sits at
the top of that band. The new-build value remains 84: it is both the English Electric guarantee
(RAIL 85, October 1988: the manufacturers "guaranteed an availability of 84%" and were penalised
for missing it in the first years) and the D4b class time budget (84.2 per cent from 1,412
active hours, 278.3 hours downtime, less the works overhaul).

## The decay start

The user directed a moderate delay: begin the fall at about half the distance to the next
overhaul. The formula is `decay_start = 0.5 x max_distance_between_overhauls = 5,197.5`, rounded
to **5,198 game km** of the 10,395 km cycle. No source measures the shape of the within-cycle
decline, so the start is a policy choice, not a measured value.

The engine's availability curve is a cubic smoothstep from the decay start to the overhaul
distance. With the ramp covering the second half of the cycle, the cycle average falls from 84
to `0.5 x 84 + 0.5 x (84 + 50) / 2 = 75.5`. The engine charges maintenance time on the
instantaneous value, `active_service_time x (100 - availability) / availability`, so the
operational effect is slightly larger than the arithmetic average suggests. An on-time overhaul
spends the first half of the cycle at 84 and the second half falling to 50; a deferred overhaul
is held at 50.

## The running-cost re-base

The decay start is shared by the availability ramp and the running-cost ramp, so moving it
changes the life-average charge unless `runningcost` is re-based. The pre-ramp charge is 37 per
km ([wear-ramp-dat-targets](wear-ramp-dat-targets.csv), rail-diesel-loco 1960-1990, M=1.23).
With the ramp on the second half only, the life-average multiple is
`0.5 x 1 + 0.5 x (1 + 1.23) / 2 = 1.0575`; `37 / 1.0575 = 34.99`, rounded to 35. The pair
35/43 preserves the 37 average: `0.5 x 35 + 0.5 x 39 = 37`. The end-of-cycle multiple remains
1.23.

## Validation

- `py -3 New/ai/validate_evidence.py New/ai/cost-balancing/availability-gradient-class50-targets.csv`
  reports 4 rows, 0 errors, 0 warnings.
- `dat_pass.py --require-evidence` dry run reports 4 changed fields in 1 file; the write applied
  all four.
- The `.dat` trailing comments record the method and the anecdote tag.

## Open questions

- The 50 per cent has no published source. A depot or fleet return for the Class 50 in
  1988-1994 would replace the recollection.
- The 50 per cent floor makes the Class 50's cycle average 75.5, close to the Class 47's 73.5
  despite the 84 start. If the intended contrast is a clearly better Class 50 when maintained
  well, the decay start should move later (a shorter ramp) or the floor should rise.
- The Class 47 pair is 76/71 in the data, but its own curve at the seven-year overhaul gives 74.
  That inconsistency is recorded in [availability-flatness-audit](availability-flatness-audit.md)
  and is not changed here.
