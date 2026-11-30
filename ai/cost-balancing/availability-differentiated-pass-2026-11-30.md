---
status: draft
verified: none
---
# Availability differentiated pass, 2026-11-30

**Covers**: the per-object rebuild of `starting_availability` and `minimum_availability` from the
class time budgets, the differentiation formulas, the steam-road-wagon split, the filled and
`UNAVAILABLE` classes, and the `.dat` application.

The research record is
[availability-differentiation-research](availability-differentiation-research.md); the target is
`availability-differentiated-targets.csv`. The field definition, the class rule, the per-object rule
and the overhaul netting are in [evidence-standards](../evidence-standards.md).

## Scope and result

| Item | Count |
|---|---:|
| Objects | 3,414 |
| Rows (`starting_availability` + `minimum_availability`) | 6,828 |
| Classes | 177 |
| Sections left at 100 by the previous pass | 687 |
| Of those filled | 435 |
| `UNAVAILABLE` revenue objects | 24 |
| Excluded unpowered parts (holds, tenders, horse-tram trailers) | 228 |
| Objects with annual-distance ratio `r != 1.00` | 219 |
| Objects whose value differs from the class anchor | 30 |

The 435 filled sections are 341 unnamed steam locomotives (17 new steam classes), 86 Grouping
non-GWR main-line carriage blocks (one interpolated class), 7 Underground electric locomotive
sections (EL2 and the U1-U5 trailer) and BR-Class74 (EL1).

The 24 `UNAVAILABLE` revenue objects are 22 maglev sections, the NER Tyne petrol-electric railcar
and the Sheffield Roberts tram; each has a route in the research report. The engine default of 100
stands for them.

## The formula

Budget classes:

```
value = 100 x A x r / (A x r + S x r + F)     [W netted out]
```

where `A` is active service hours a year, `S` the distance-scaled downtime, `F` the calendar-fixed
downtime, `r` the object's annual distance over the class reference duty, and `W` the works overhaul
removed because `overhaul_month_tenths` carries it. At `r = 1` this is the class value
`100 x A / (A + D - W)`.

Interpolated classes:

```
d = (100 - Vc) / Vc;   s = phi x d;   f = (1 - phi) d
value = 100 x r / (r (1 + s) + f)
```

with `Vc` the applied class value and `phi` the scaled share of netted downtime from the anchor
class. Both are bounded by the class band.

## Steam road wagons

The previous target applied one 88% value to 105 steam road sections, 99% of the steam road
traction type. The road report refuses a single class value. The user directed on 2026-11-30 to
split them into the 15 maker/era classes from `range-road-classes.csv` and differentiate by power.
Each class is 1.9-11.3% of the 106 steam road sections; the 88% interpolation anchor is moved by
the square root of the object power over the class anchor, clamped 0.85-1.15 and 80-95. 104 sections
take 88 and one takes 95. `[USER-DIRECTION:2026-11-30]`

## Application

The target was applied with:

```
py -3 New/ai/cost-balancing/dat_pass.py New/ai/cost-balancing/availability-differentiated-targets.csv \
  --require-evidence --write \
  --skip-file trains/br-800.dat --skip-file trains/br-801.dat \
  --skip-file trains/br-cl73.dat --skip-file trains/br-cl74.dat
```

The four bi-mode files are owned by a concurrent pass and were not written. The result: **1,136
changed fields in 387 files**, 5,644 rows already equal, and 48 rows skipped in the four bi-mode
files.

## Validation

- `validate_evidence.py --require-differentiation`: 6,828 rows, **0 errors**, 2,218 warnings.
  The warnings are the class-share review notices for 13 classes over a quarter of their
  waytype/traction type; no class exceeds half. The largest is TR4 at 47.2%.
- The report's steam-class table has the computed `D netted` and `W` values; the target rows were
  generated from the budget function and are correct.
- The application result is in `ai/temp/availability-apply.log`: 1,136 changed fields in 387
  files, 5,644 rows already equal and 48 rows skipped in the four bi-mode files.
- The final pakset build completed with exit 0 and 33 `.pak` files. The map-generation test is
  outstanding on the engine side: the debug-optimised binary predates the bi-mode data and hangs at
  load, and the newer debug binary opens its GUI without processing `-generate_map`.

## Gaps

- **Maglev (22 sections).** No area report covers the waytype; a maglev operator availability
  contract or a TRANSRAPID test record is the route. The engine default 100 stands.
- **NER Tyne petrol-electric railcar.** Petrol rail traction falls in no area report class; the NER
  works history is the route.
- **Sheffield Roberts tram.** The tram report records the negative; a Sheffield tramways fleet
  return is the route.
- **The 17 new steam classes.** The duty-family assignment is an ESTIMATE rung 5 rule from name,
  waytype, speed and weight; a per-class works or shed allocation study would replace it. The
  Bond 520 median 78,000-mile interval and 35 boiler days move the values 2-5 points either way.
- **traction.D1.** The light mixed-traffic sub-regime saturates at 96.1 and is bounded to 90;
  splitting D1 into shunting and light mixed-traffic classes would give it its own budget.
- **Steam road wagons.** The split values are estimates from the 88% anchor and the class power
  ratio; a steam-wagon availability time book would replace them.
- **Aircraft.** The six aircraft classes remain the values applied by the previous pass; the user's
  re-research is recorded in the aircraft section of the earlier pass record.

## Provenance

- Research: [availability-differentiation-research](availability-differentiation-research.md) and
  the ten `wear-*-availability-research.md` reports.
- Class anchors: [availability_classes](availability_classes.py), the applied
  `wear-availability-targets.csv`, and [mean-annual-distance](../vehicle-cost/mean-annual-distance.md).
- Steam-wagon split: [range-road-classes](range-road-classes.csv) and the `.dat` power.
- Tooling: `build_availability_differentiated.py` (the reproducible builder, run from the workspace
  root) and `split_steam_road_availability.py`.
