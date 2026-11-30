---
status: draft
verified: not yet reviewed; wear research pass, 2026-11-29
---
# Wear: the running-cost rise between overhauls

**Covers**: the evidence for the pakset value of `max_running_cost`, the running cost at maximum
wear, for each vehicle class. This report answers the questions in
[wear-research-brief](wear-research-brief.md) and records its rows in
[wear-rows-wear.csv](wear-rows-wear.csv). Engine mechanics are in
[vehicle-cost-model](../vehicle-cost-model.md) "Obsolescence and wear" and the fields are in
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls).

## Terms

- **Wear ramp**: the rise in the charged running cost as distance accumulates since the last
  overhaul. Its ceiling is `max_running_cost`; its start is `availability_decay_start_km`.
- **Overhaul**: the discrete depot event that resets `km_since_last_overhaul`, charges
  `initial_overhaul_cost` rising to `max_overhaul_cost`, and restores availability.
- **Obsolescence ramp**: the separate age-based rise that begins at the retirement date and reaches
  `increase_maintenance_by_percent` over `years_before_maintenance_max_reached`.
- **End-of-cycle ratio**: the maintenance cost per kilometre at the end of the interval between
  overhauls divided by the same cost when the vehicle is new. The CSV column
  `running_cost_multiple_at_max_wear` records it.
- **Smoothstep**: the cubic `t*t*(3 - 2*t)` the engine uses for the ramp; flat at both ends and
  steepest at the midpoint.

## What the engine does

Four facts from the checked-out code govern how any evidence maps to the field.

1. The ramp exists only where overhauls are configured. `vehicle_t::get_running_cost` returns the
   base cost when `max_distance_between_overhauls` is 0, so a vehicle without an overhaul interval
   pays its base running cost for its whole life. `[CODE simutrans-extended ex-15, vehicle/vehicle.cc]`
2. `availability_decay_start_km` defaults to 0, so a vehicle with an overhaul interval ramps from
   new rather than from a mid-cycle point. `[CODE simutrans-extended ex-15, vehicle/vehicle.cc]`
3. The interpolation is `sigmoid()` in `utils/simrandom.h`, the smoothstep above. The curve is
   symmetric, so the mean multiplier over a cycle is `(1 + M) / 2` for a ceiling `M`. At the default
   `M = 3` the life-average charge is twice the base field, which is why
   [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md) divides the base fields
   by two when it records the mid-cycle convention.
4. The ceiling passes through the same obsolescence function as the base (`get_max_running_cost`
   calls `calc_running_cost`), so the ramps compose multiplicatively: full wear twenty years after
   retirement charges 4 x 3 = 12 times the raw base running cost. `[CODE simutrans-extended ex-15,
   descriptor/vehicle_desc.cc]`

## Question 1: the ratio by class

No source read measures maintenance cost per kilometre at the end of an overhaul cycle against the
same vehicle when new. The evidence read falls into three kinds: fuel ratios at the end of a
maintenance cycle, maintenance cost per mile by age, and statements that cost rises with age.

| Class | Best figure read | Ratio | Grade |
|---|---|---|---|
| Ship | Fuel at month 18 after drydocking, 400 vessels | 1.083 | STATED |
| Aircraft | Fuel burn over the shop-visit interval, nominal | 1.03-1.06 | STATED |
| Aircraft | The same, harsh environment | 1.06-1.12 | DERIVED |
| Bus | Total maintenance per mile, age 2 to age 3 | 1.12 | MEASURED |
| Bus | Marginal cost of years 11-12 of a 12-year life | 1.48 | DERIVED |
| Bus | Marginal cost of years 13-14 of a 14-year life | 1.70 | DERIVED |
| Bus | Mileage slope of operating and maintenance cost per mile, Illinois operators | 1.09-1.18 at 500,000 miles | DERIVED |
| Bus | Agencies extending life beyond 12 years | 1.10-1.50 | STATED |
| Lorry | Year-on-year industry repair and maintenance per mile | 1.086 | STATED |
| Steam locomotive | Boiler scale, fuel penalty at 1/16 inch (industrial boiler analogue) | 1.039-1.062 | STATED |
| Diesel/electric loco, multiple unit, carriage, wagon, tram | none read | UNAVAILABLE | - |

The lorry figure is a year-on-year change in an industry average and part of it is parts-price
inflation, so its wear contribution is smaller than 8.6 per cent.

## Question 2: which items drive the rise

- **Boiler scale.** 1/64 inch of normal scale costs 1.0 per cent of fuel, 1/16 inch costs 3.9 per
  cent, and 1/16 inch of high-iron scale costs 6.2 per cent.
  `[LITERATURE:https://www.energy.gov/sites/prod/files/2014/05/f16/steam7_surfaces.pdf]` The scale
  accumulates between washouts and is removed at the washout.
- **Engine gas-path deterioration.** Blade-tip clearance growth, seal leakage and variable-stator
  wear raise exhaust gas temperature and fuel flow. An overhauled engine recovers only 80 per cent
  of a new engine's exhaust gas temperature margin.
  `[LITERATURE:https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Flight%20Operations/2011/ISSUE%2079_FLTOPNS.pdf]`
- **Hull fouling.** The measured fleet average is an 8.3 per cent fuel penalty at month 18.
  `[LITERATURE:https://website.oceanix.cloud/resource/hull-fouling-fuel-penalty]`
- **Component replacement, not drift.** The bus evidence puts the cost peaks at 6 to 7 years and 12
  to 14 years, concurrent with drivetrain rebuilds, with smaller peaks for turbos, alternators,
  brakes and batteries. `[LITERATURE:https://www.transitwiki.org/TransitWiki/images/6/64/Useful_Life_of_Buses.pdf]`
  Brake relines are discrete: nine four-wheel relines after about 18,000 miles on New York City
  Transit's compressed-gas buses, none on the hybrid group.
- **Tyres and brake blocks.** Both are consumed in proportion to distance, so their cost per
  kilometre is set by life in kilometres and stays flat across the cycle. This is reasoning from the
  components' lives, not a fetched measurement. `[UNVERIFIED]`

Fuel and energy penalties cannot set `max_running_cost`: the pakset charges fuel through
`config/fuel.tab` and `fuel_per_km`, and the field ramps only the maintenance part of the running
cost. The fuel figures above bound the deterioration that also drives maintenance.

## Question 3: the shape

The measured shapes are a straight line in lifetime distance (the Illinois regression) and a
sawtooth, in which cost rises within a component cycle and drops when the component is replaced. The
engine's smoothstep is neither: it rises slowly at first, fastest at mid-cycle, and flattens into the
overhaul. No source read reports a mid-cycle-steep profile, and the bus data put the largest steps in
the last quarter of life. A linear ramp matches the mileage evidence and a step change at the
overhaul matches the component evidence.

## Question 4: is three times plausible?

The evidence does not support it. Measured end-of-life maintenance multiples are 1.1 to 1.7 and
measured fuel multiples 1.01 to 1.12; three times is roughly double the highest of them, and no
source read reports a tripling between overhauls.

Three times also carries an internal cost. With the smoothstep, a ceiling of 3 makes the life-average
charge twice the base field, so a base entered at the measured new-vehicle cost overcharges by two
over the cycle, and a base entered at half the measured cost undercharges a new vehicle by half. The
choice between a mid-cycle base and a flat life-average is recorded in
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md).

A defensible ceiling from this evidence: 1.3 to 1.5 for ships and road vehicles, 1.5 to 1.8 for
buses near the end of a 12-year life, and 1.2 to 1.5 for rail classes with no measurement. A class
with no measured intra-cycle deterioration takes a flat ceiling (`max_running_cost` equal to
`runningcost`) and leaves the overhaul cost to the overhaul fields.

## Question 5: double counting

- The wear ramp charges running cost per kilometre; the overhaul charges a discrete overhaul price. A
  ceiling that includes the cost of the work the overhaul performs charges it twice.
- The obsolescence ramp is age-based and runs from the retirement date; the wear ramp is
  distance-based and runs from `availability_decay_start_km`. They compose multiplicatively, so the
  ceiling is justified on wear alone.
- `runningcost` is the as-new cost if the ceiling is an end-of-cycle multiple, and a life-average if
  the ceiling is 1.

## What remains unavailable, and the route

| Class | Sought | Route |
|---|---|---|
| Diesel and electric locomotive | Maintenance cost by distance since works overhaul | The regression coefficients in 'Electric-locomotive maintenance cost equation' (IEEE, paywalled); a BR or AAR running-repair series |
| Steam locomotive | Repair cost between general overhauls | A running-shed repair cost book or works job-cost record, The National Archives or the National Railway Museum |
| Carriage | Repair cost between overhauls | A BR works job cost for an overhaul with the intervening running repairs; the missing event prices named in research pass 44 |
| Wagon | Repair cost between periodic overhauls | The National Archives AN 112/25, open and not digitised |
| Tram | Repair cost between works overhauls | A works order at Charlton, Coplawhill or Kirkstall |
| Ship, heavy fouling | A single-hull measured ratio | A monitoring dataset reporting fuel by fouling severity |

## Implication for the fields

`max_running_cost` is a per-class policy field. The evidence supports a ceiling between 1.2 and 1.8
by class and does not support the 3 default. `availability_decay_start_km` also needs a deliberate
value: at its default of 0 the ramp covers the whole cycle, and a later start shortens the ramp and
steepens its slope. Where the ceiling exceeds 1, the base fields are the as-new cost and the
life-average charge is `(1 + M) / 2` times them.

## Sources

1. Oceanix, *The Hidden Fuel Penalty of Hull Fouling: Data from 400 Vessels*, 2026.
   https://website.oceanix.cloud/resource/hull-fouling-fuel-penalty
2. *Aircraft Commerce* Issue 79, "Engine deterioration and the rise in fuel burn", December 2011.
   https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Flight%20Operations/2011/ISSUE%2079_FLTOPNS.pdf
3. California Air Resources Board, *Appendix G: Literature Review on Transit Bus Maintenance Cost*,
   2020. https://ww2.arb.ca.gov/sites/default/files/2020-06/Appendix%20G%20Literature%20Review%20on%20Transit%20Bus%20Maintenance%20Cost.pdf
4. Federal Transit Administration, *Useful Life of Transit Buses and Vans*, Report FTA VA-26-7229-07.1,
   2007. https://www.transitwiki.org/TransitWiki/images/6/64/Useful_Life_of_Buses.pdf
5. American Transportation Research Institute, *An Analysis of the Operational Costs of Trucking:
   2026 Update*, 2026. https://truckingresearch.org/wp-content/uploads/2026/09/ATRI-Operational-Costs-of-Trucking-07-2026.pdf
6. US Department of Energy, *Energy Tips: STEAM*, Steam Tip Sheet 7, 2014.
   https://www.energy.gov/sites/prod/files/2014/05/f16/steam7_surfaces.pdf
7. *Electric-locomotive maintenance cost equation*, IEEE (abstract only).
   https://ieeexplore.ieee.org/document/6371672
8. Rail Engineer, "Whole Life Cost Optimisation: main line passenger and freight", 2024.
   https://www.railengineer.co.uk/whole-life-cost-optimisation-main-line-passenger-and-freight/
