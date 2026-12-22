---
status: draft
verified: New ex-15 working tree, 2026-12-22 (uncommitted); simutrans-extended ex-15 working tree, 2026-12-22 (vehicle/vehicle.cc)
---
# Overhaul pass: fuel classes, the combined event, the calendar trigger and the residual rule (2026-12-22)

**Covers**: the road and bio major-overhaul targets applied on 2026-12-22, their generator, design-key module,
validator and calendar register, and the four research archives they rest on. It also covers the same
residual rule applied to the four non-road sectors through their 2026-12-22 generators and target CSVs.
This document replaces the road and bio part of [overhaul-redesign-pass-2026-12-14](overhaul-redesign-pass-2026-12-14.md),
which remains the record for the rail, water and air class points.

## Terms

- **Combined event**: the single overhaul event a vehicle can carry, firing at the earlier of its two component
  intervals. The engine supports one interval and one cost per vehicle.
- **Chassis-and-body point**: the class distance between chassis-and-body works visits, in historical kilometres.
  It is the class point of the 2026-12-14 pass unless this document says otherwise.
- **Engine point**: a sourced distance between engine overhauls or engine exchanges for one class and fuel,
  in historical kilometres.
- **Annual overhaul provision**: `((initial_overhaul_cost + max_overhaul_cost) / 2)` divided by the interval in
  years. This pass keeps it unchanged for every object and multiplies it by the interval written.
- **Design key**: the string that seeds a pseudo-random residual. Two objects share a design key only where
  research evidence or their names show they are variants of one design (`[USER-DIRECTION:2026-12-22]`).
- **Name-evident variant**: an object whose name differs from another object's name only by explicit variant
  tokens of `overhaul_design_key.py` (fuel, cargo or mail fit, deck or coach body, pneumatic tyres, section
  words). Statistical similarity is not evidence of a variant.

## User directions of 2026-12-22

1. No road vehicle carries a calendar trigger without a specific source stating that its type needs a true
   overhaul after a stated elapsed time.
2. Petrol and diesel are different classes to the extent that the engine dictates interval and cost.
3. A pseudo-random residual may not separate variants of one design, in any vehicle type.
4. The combined event fires at the earlier component interval and its cost is the annual provision times the
   interval written.
5. The calendar trigger comes off `MailBike`, `post-boy` and `LivestockDrover`; the last two then have no
   trigger and no cost.

## Research

| Archive | Read when |
|---|---|
| [petrol and diesel engine intervals](research-petrol-diesel-engine-interval-2026-12-22.md) | judging whether a fuel class may have its own engine interval |
| [engine share of overhaul cost and time](research-engine-share-overhaul-2026-12-22.md) | judging how an engine event and a chassis-and-body event relate |
| [petrol and diesel routine maintenance](research-petrol-diesel-routine-maintenance-2026-12-22.md) | judging the routine-upkeep difference between fuels |
| [calendar limits on road overhauls](research-road-calendar-overhaul-2026-12-22.md) | judging any road calendar trigger |
| [name-evident variant groups outside road](research-nonroad-name-variant-groups-2026-12-22.md) | judging which non-road objects are variants of one design |

Each archive has a `-rows.csv` with one row per evidence row.

Findings that shaped the pass:

- No road-vehicle type has a source-backed calendar limit on a true major overhaul that holds irrespective of
  use. Every calendar regime found assumes a vehicle in service.
- No single diesel-to-petrol engine-interval ratio exists. The two same-operator, same-period comparisons
  (Cardiff Corporation 1935; Wainfleet Motor Services 1954) sit at about 1.0.
- The engine and the chassis-and-body were usually separate events on different triggers, and engines were
  overhauled at least twice as often as the rest of the chassis (1955).
- Diesel bus complete overhauls, engine included, were measured at 161,000 km (Birmingham 1949) and 193,121 km
  (Birkenhead 1948). The 2026-12-14 bus class point of 120,000 km is a body-overhaul cycle.
- Whole maintenance per mile differs between the fuels by 3 to 17 per cent with the direction changing by era,
  and the journal's item contains repairs and overhauls.

## Model

For each paid section the generator (`build_overhaul_road_bio_2026-12-22.py`) computes:

```
class_id      = <2026-12-14 class>-<fuel>
duty          = original class point / (original class months / 12)
f_sub         = in-class sub-duty, including the trolleybus 1.25 factor of the 2026-12-14 pass
f_rel         = clamp(1/sqrt(m), 0.90, 1.10) from vehicle-adjustments.csv
u             = FNV-1a(design key) in [-1, +1]
engine governs when an engine point exists and is shorter than the chassis-and-body point
base          = point * f_sub * f_rel, held inside the class band when the chassis-and-body point governs
[lo_f, hi_f]  = [0.94, 1.06] when the engine governs, else [max(0.94, band_lo/base), min(1.06, band_hi/base)]
f_res         = lo_f + (u + 1) / 2 * (hi_f - lo_f), one range per design group
event         = base * f_res
written km    = round_half_up(event / 76.0917)
interval yrs  = written km * 76.0917 / duty
mean cost     = annual provision (2026-12-14 target CSV) * interval yrs
```

A field is always estimated when data are unavailable, and a measured class point is the class anchor only.
Two distinct designs inside one class never share a written distance: where the rounded residual would give
the same whole game kilometre, the later object's residual moves by the smallest amount that yields a
distinct value inside its band. The `initial / max` ratio and the `0.40 x cost` cap of the 2026-12-14 pass
are kept.

Applied:

| Change | Objects |
|---|---|
| `max_months_between_overhauls` set to 0 | every road object except the 35 horses and the two human specialists (696 of 731) |
| Class split by fuel (41 classes) | petrol 179, diesel 250, steam 106, electric 64, battery 1, bio 38, no engine 93 |
| `R05-diesel` class anchor the measured Birkenhead point 193,121 km, band 161,000 to 241,402 km, each object with its own value | 65 |
| `R21-petrol` engine point 80,467 km (1959 costing), 998 to 1101 game km | 6 |
| Battery bus keeps its class estimate (3,703 game km, months 0) and its applied availability pair | `optare-solo-ev` |
| Working-life estimates retained at 60 and 120 months, graded `ESTIMATE` | `post-boy`, `LivestockDrover` |
| Residual on the design key with collision avoidance; 40 objects moved to a distinct distance | all classes |

The `0.40 x cost` cap binds on eleven objects, which the target CSV names by the clause `cap 0.40 x ...
binds`, so on those the annual provision is not conserved.

## Non-road sectors

The rule that a residual may not separate variants of one design applies to every vehicle type. It is
implemented by `build_overhaul_steam_2026-12-22.py`, `build_overhaul_traction_mu_maglev_2026-12-22.py`,
`build_overhaul_carriages_wagons_trams_2026-12-22.py` and `build_overhaul_water_air_2026-12-22.py`, each
writing `overhaul-<sector>-targets-2026-12-22.csv`. Name-evident groups share one residual; rows graded
MEASURED, STATED or DERIVED take no residual; a basis prints no hash where no residual is applied.
`validate_overhaul_residuals.py` checks these three rules and the tree equality.

Applied:

| Sector | Objects | Distance or months changed |
|---|---:|---:|
| Steam | 493 | 6 |
| Traction, multiple units, maglev | 801 | 2 |
| Carriages, wagons, trams | 1,084 | 110 |
| Water and air | 437 | 106 |

The residual was removed from 47 carriage objects in bands C5 and W6 and from 105 aircraft objects with
STATED or DERIVED evidence. The largest changes are `BR-Mk1-Sub-Brake-front` and `-rear`, 12,584 to 13,142
game km, and `tristar-1`, 237,908 to 226,676 game km with 76 to 72 months.

These generators scope to the object sets of the 2026-12-14 target CSVs, because the live tree now holds
more sections than those sets. Ninety-one paid live objects (58 steam, 7 traction, 38 carriages and
2 aircraft) have no 2026-12-14 target and were not touched.

Checks: each generator reproduces its CSV on a second run; `validate_evidence.py` reports errors 0;
`validate_overhaul_residuals.py` reports defects 0 after the pass and exits 1 on the 2026-12-14 files; the
other gates are as in the table above.

## Engine findings

- `vehicle_t::get_availability()` returns `minimum_availability` for any positive distance when
  `max_distance_between_overhauls` is 0, while `vehicle_t::get_running_cost()` keeps the base cost in that
  case. The pakset side is a flat availability pair on the three objects without a trigger. The defect is
  recorded in the engine's `ai/known-bugs.md`, P2.
- `vehicle_t::get_months_since_last_overhaul()` counts calendar months in depot storage and is not paused by
  mothballing. Road objects other than horses no longer use that clock.

## Open questions

- The 2026-12-14 class points cite `research-road-overhauls.md`, which is absent from the repository. Every
  class point other than `R05-diesel` is therefore an unverified estimate of the 2026-12-14 pass.
- `R05-petrol` stays at 120,000 km as an estimate while `R05-diesel` is measured at 161,000 km, although the
  controlled fuel comparisons show a ratio near 1.0. Is the petrol point low?
- The single event cannot represent engines that were renewed twice as often as the chassis-and-body; they
  are charged inside the combined event.
- Ninety-one paid live objects (58 steam, 7 traction, 38 carriages and 2 aircraft) have no 2026-12-14
  overhaul target and no 2026-12-22 row, so they keep whatever values they carried.
- `post-boy` and `LivestockDrover` carry working-life estimates for which no measured source exists. The user chose on 2026-12-22 to remove their trigger before the always-estimate rule was restated; the estimates stand unless the user directs otherwise.
