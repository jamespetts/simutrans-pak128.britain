---
status: draft
verified: New working tree @ 3eb1b698e, 2026-12-02
---
# Open consistency anomalies

**Covers**: the known anomalies found while applying the first-order consistency rule of
[consistency-equilibrium](consistency-equilibrium.md). This is the working register for the
anomaly protocol. It records the finding, the scope, the classification and the next check. It is
not a list of approved values.

## How to work an entry

Read [consistency-equilibrium](consistency-equilibrium.md) first. An entry is closed only when
the cause is fixed at the root and every connected check passes, or when the anomaly is proved
local with a checked boundary. If a fix reveals another anomaly, whether related or not, that
anomaly is added to this register and the same process applies. There is no limit on the number
of regression steps.

Do not change a value merely to make one entry disappear. A local patch that leaves a connected
value wrong is a new anomaly, not a fix.

## Register

| ID | Anomaly | Scope | Classification | Status |
|---|---|---|---|---|
| A1 | Rail type-average duty factors: 0.60 electric, 0.85 diesel applied to every non-steam track class | about 445 compiled non-steam track objects; the rail document's 595 includes livery variants and trams | fundamental, shared model | open |
| A2 | Engine speed heuristic does not match the journey-average derivation; acceleration penalty is added on top of an average that already includes acceleration | all fuelled objects, every sector | fundamental, engine model | open |
| A3 | Class 99 and Class 93 electric rates were 2.9x and 3.7x the rail power implied by their diesel modes | two locomotives, connected to A1 and A2 | local cross-mode error, provisional fix | provisionally fixed, not audited against the connected fleet |
| A4 | `BR-Class88` has `power=4700` but `fuel_per_km=14704`, which is the 2,980 kW rate | one electric locomotive, connected to the Class 88/92 family | unclassified; local data error suspected but not proved | open |
| A5 | `BR-374` power cars have `power=2000` but `fuel_per_km=7895`, which is the 3,200 kW rate | five power-car objects in `br-374.dat` | unclassified; local data error suspected but not proved | open |
| A6 | Cross-sector calibration methods are independent: rail duty factors, water load factors, road power scaling, air cruise models and steam grate models | all fuelled objects | fundamental, shared calibration | open |
| A7 | Fuel price bases differ by fuel and user: ships buy road diesel, hydrogen is unpriced, and coal, electricity, diesel and jet have different series | all fuel-cost comparisons | fundamental, price model | open |
| A8 | The 0.85 diesel correction is about 9 per cent below the inverse mean (0.93) of the five measured diesel ratios | all diesel objects on the 0.85 correction | part of A1 | open |
| A9 | The 0.85 diesel-electric transmission efficiency is a component estimate, not a measurement | all diesel-electric objects; it anchors the Class 99/93 electric rates | part of A1 and A3 | open |
| A10 | The Class 93 battery-to-wheel 0.85 and light-move 0.60 are assumptions; the 28 km range depends on them | Class 93 battery mode; future battery vehicles | local estimate, connected to A1 | open |

## A1 — Rail type-average duty factors

The 0.60 electric and 0.85 diesel corrections are fleet averages from a small measured sample, not
class values. They are baked into `fuel_per_km`, which the engine charges. The measured spread is
wide: the five diesel ratios run from 0.86 to 1.28, and the three electric ratios from 1.50 to
1.80. The Class 66 benchmark is 4,722 mL/km measured against 4,147 mL/km applied; the Class 90
heavy intermodal benchmark is 41.2 kWh a mile against 26.1 applied; the Class 92 matches at about
1,130 t.

Next check: build a class table for the non-steam track fleet. Use measured consumption first
(RSSB T618, Network Rail CP6, Rail Partners/Steer, ORR), a service-power derivation second, and a
type average only as a flagged last resort. Do not apply a fleet-wide correction.

## A2 — Engine speed heuristic

`vehicle_t::calc_fuel_consumption` charges a flat cruise rate when the train can reach the
calibration speed, a higher rate while accelerating, and a higher rate when the train is
power-limited. The 0.60/0.85 factors are journey averages derived independently of that formula,
so the acceleration penalty is added on top of an average that already includes acceleration.
The full-power branch also undercharges acceleration relative to the true full-output rate by the
duty factor.

Next check: build a journey harness that computes the physical source energy
`∫ (F_rail × v / efficiency) dt` plus auxiliary and idle consumption, and compare it with the
engine charge over the same journey. Do this for a heavy freight, a stopping passenger service, a
tram and a London Underground car. If the engine formula dominates, the fix is an engine
actual-work model, not a data patch.

## A3 — Class 99 and Class 93

The old electric rates implied 3,702 kW and 2,400 kW at the rail; the diesel modes imply 1,293 kW
and 650 kW. The corrected rates are 14,181 Wh/km and 4,834 Wh/km, both anchored on the diesel
service power. The correction is internally consistent at the calibration condition, but it has
not been checked against A1, A2, A8, A9 or the rest of the electric fleet. Treat it as
provisional until the rail class audit is complete.

## A4 and A5 — Power and fuel mismatches

The `power` and `fuel_per_km` fields are derived from different ratings. The fuel figures are
consistent with the corrected powers, so the `power` fields are the likely defect. A power change
alters acceleration and is a performance change, not only a fuel change. The boundary is not yet
proved: check the class evidence, the sister classes (Class 88/92 for A4; the 16-car e320 unit for
A5), the tractive effort and the acceleration consequences before changing either field.

## A6 — Cross-sector calibration

Rail, water, road, air, steam and tram values are derived by different methods and have not been
cross-checked on a common work unit. The next check is a sample audit: freight per gross tonne-km,
passenger service per seat-km, and vehicle consumption per vehicle-km, for comparable services in
each sector. Differences must be explained by physics, prices or service, not by the calibration
convention. Do not harmonise the methods by copying one sector's factor into another.

## A7 — Fuel price bases

The fuel price series are a separate layer from the consumption figures. Marine bunker fuel has
no series and ships buy road diesel; hydrogen is unpriced; coal, electricity, diesel and jet have
different bases. The next check is a price-basis table: fuel, user, series, year, unit and
conversion. A proxy price is allowed only with a stated conversion.

## A8, A9 and A10 — Sub-issues of the rail and battery calibration

A8 is the choice of the diesel correction; A9 is the diesel-electric transmission estimate; A10
is the battery chain. They are part of the same root as A1/A3 and should be resolved in the same
class audit, not as separate patches. Record the sensitivity of each result to the estimate.

## Starting order

1. Freeze data changes.
2. Build the connected-value register and the journey harness.
3. Work A1, A2 and A3 together: the rail fuel chain cannot be separated from the engine formula.
4. Work A6 and A7: the cross-sector work unit and the price basis.
5. Work A4 and A5 only after the boundary is proved, or treat them as fundamental if it is not.
6. Treat A8, A9 and A10 as part of the rail and battery calibration, not as independent values.

## Open questions

- What tolerance defines a pass for each field? The answer belongs in the acceptance tests of
  [consistency-equilibrium](consistency-equilibrium.md).
- Which parts of the connected-value graph can be automated?
- Which values are direct measurements today, and which are derived? The answer is the register
  that this document is the first part of.
