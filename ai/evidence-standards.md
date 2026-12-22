---
status: draft
verified: New ex-15 working tree, 2026-12-07; simutrans-extended ex-15 build #52489a5, 2026-12-07
---
# Evidence standards for balancing data

**Covers**: the binding rule for every value written to a pakset `.dat` file for balancing: the
definition of the field quantity, the evidence that may support it, the target-row schema, the
application gate and the review checklist. It applies to cost, maintenance, availability, wear,
replenishment, capacity, speed and every other field that changes the game's behaviour.

**Why the rule exists.** A field represents one quantity. A value that measures a different quantity
cannot be applied as if it measured the field, and an analogue borrowed from another class or era is
not evidence for the class it is written to. The 2026-11-30 availability pass is the worked failure:
a spare ratio, two single-date counts of locomotives under repair and one modern fleet figure were
averaged or copied into `starting_availability`, a field that represents the proportion of active
service time a vehicle is fit for revenue traffic. None of those observations measures that
proportion. The result was a set of numbers that looked precise and meant nothing. The research
record is [wear-report-availability](cost-balancing/wear-report-availability.md); the applied pass is
[dat-pass-2026-11-30](cost-balancing/dat-pass-2026-11-30.md).

## First-order consistency rule

The evidence rules below are subordinate to the consistency rule in
[consistency-equilibrium](consistency-equilibrium.md). Every value that is not a direct measurement
of the exact field on the exact object, way type or other thing — every calculated, converted,
extrapolated, interpolated, inherited, estimated or averaged value — must be checked against every
connected value. A value that passes the field-quantity test but fails a connected check is not
applied. A local fix that creates a new inconsistency is not a fix: an anomaly must be proved local
with a checked boundary, or the check expands without limit through the connected system until the
root cause is found and the connected system passes. If fixing one anomaly reveals another,
whether related or not, the new anomaly enters the same process; there is no limit on the number
of regression steps.

This applies to every field and every object, not only to fuel, cost or availability.

## Terms

- **Field quantity**: the exact physical or operational quantity an engine field represents, with
  its unit, numerator and denominator. The canonical definition is in the field register below and
  in [engine-feature-gaps](engine-feature-gaps.md).
- **Direct observation**: a measurement of the field quantity itself, over the population and period
  to which the value will be applied.
- **Proxy**: an observation of a different quantity, converted to the field quantity by a stated
  function whose assumptions can be checked.
- **Analogue**: a value borrowed from another class, era, mode or vehicle because the target has no
  observation. An analogue is a note about where to search next; it is not a value for the target.
- **Comparable observations**: observations of the same field quantity, over the same population and
  the same period. Observations of different quantities or populations are not comparable.
- **Class**: a group of like vehicles within a waytype and traction type that share the maintenance
  regime, duty, era and technology that determine the field quantity. A class is a subset of the
  waytype/traction type, not the whole type. A value that covers most of a waytype/traction type is
  a type average, not a class estimate.
- **Applied value**: the number written to the `.dat` file.
- **Evidence grade**: the claim tag from [claim-tags](claim-tags.md): `MEASURED`, `STATED`,
  `DERIVED`, `ESTIMATE` or `UNAVAILABLE`.
- **Target row**: one object, field and value in a target CSV read by the `.dat` pass.
- **Application gate**: the automated check that refuses a target row that does not meet this
  standard.

## The standard

1. **Define the field quantity before any research.** The definition states the quantity, its unit,
   its numerator, its denominator and the population and period it covers. A field without a
   registered definition is not researched or applied.
2. **Measure the field quantity.** A direct observation of the field quantity is the only evidence
   that can carry a `MEASURED` grade.
3. **A proxy must state its conversion.** A proxy is admissible only when the conversion from the
   observed quantity to the field quantity is written down, its assumptions are testable, and the
   row carries `DERIVED` with the arithmetic. A proxy without a conversion is `UNAVAILABLE`.
4. **An analogue is never a class value.** An analogue may be recorded in the notes as a route to
   evidence. It may be applied only with a recorded `[USER-DIRECTION:date]` that names the analogue
   and accepts it. The target row then carries `ESTIMATE` with the analogue named in the basis, and
   the application gate still refuses it unless the user direction is recorded.
5. **Do not average incomparable observations.** Two fleet counts from different companies, a
   backlog year and a normal year, or a guarantee and an outturn are not a sample of one quantity.
   Report the range, state which observation the chosen point represents and why, or leave the
   field `UNAVAILABLE`. A mean of incomparable numbers is not a central estimate.
6. **Disaggregate to the class.** A value applies only to a class of like vehicles: the same
   maintenance regime, duty, era and technology. A class is a minority of its waytype/traction type.
   A value that covers most of a waytype/traction type is a type average, not a class estimate, and
   is refused unless the research shows that every member of the type shares the regime. When the
   regimes differ, compute separate values or leave the field `UNAVAILABLE`.
7. **Show the arithmetic.** Every `DERIVED` or `ESTIMATE` row states its components, their sources
   and the formula. A reader must be able to reproduce the applied value from the row.
8. **Grade every row and state what would move it.** `ESTIMATE` carries the rung from
   [wear-research-brief](cost-balancing/wear-research-brief.md) and a direction. `UNAVAILABLE` records
   that no measurement was found; it is never the value of a field (see
   [Always estimate when data are unavailable](#always-estimate-when-data-are-unavailable)).
9. **Carry the provenance chain.** A target row names the field definition, the observed quantity,
   the source, the conversion, the grade, the approver and the date. A value with no chain is not
   applied.
10. **Pass the application gate.** The `.dat` pass runs `validate_evidence.py` and
    `dat_pass.py --require-evidence`; a row that fails is corrected or withdrawn. The gate is
    mandatory for every balancing pass.
11. **Audit after application.** A sample of the applied values is checked against the field
    definition. A mismatch is a defect in the research or the pass, fixed at the source; it is not
    relabelled as a calibration choice.
12. **A defect in the evidence is a defect in the value.** When a value is found not to measure the
    field quantity, the value is withdrawn. The correction is a new observation or a stated
    conversion, not a new word for the old value.

## Always estimate when data are unavailable

**Always estimate rather than omit where data are not available** (`[USER-DIRECTION:2026-12-22]`). A
field that has no measured value takes the best estimate available, graded `ESTIMATE` with its basis,
its rung and what would move it. Leaving the field unset, writing a zero that disables the engine's
behaviour, or removing the object from a model are not valid outcomes of an unavailable measurement.

The estimate is never presented as a measurement: the row's grade is `ESTIMATE`, the evidence trail
records `UNAVAILABLE` for the measurement, and a measured or published value is never replaced by an
estimate. Where a field already carries a measurement, the measurement stands.

## Estimates are per object

A class estimate is not a licence to write one number to every member of the class. The value for
each object is a stated function of that object's own characteristics and the class anchor, within
the evidence band. The function, the anchor, the factor and the arithmetic are recorded in the
row's basis.

Use the characteristic that determines the field: power or tractive effort for fuel capacity and
consumption; weight or displacement for a ship's bunker; seating, floor area or payload for
accommodation and capacity; era, duty and technology for a maintenance regime. A continuous
function is preferred to a handful of bands, and a band value is preferred to a class constant.

Where exact per-vehicle data are unavailable, members of a class still vary within the class's
evidence-backed band (`[USER-DIRECTION:2026-12-13]`):

1. Direct per-vehicle measurements keep their measured value. A per-class measurement is the class
   anchor, the first term of the differentiated formula, and every distinct design inside the class
   still takes its own value under items 2 and 3. A class anchor is never written unchanged to every
   member of the class.
2. Physical, era, duty, company and qualitative reliability differences (such as
   `New/ai/cost-balancing/vehicle-adjustments.csv`) differentiate distinct designs inside the class.
3. Where physical and qualitative evidence cannot distinguish two distinct designs in the same
   class, apply reproducible deterministic seeded variation (for example, an FNV-1a 32-bit hash of
   the lowercase physical family or diagram stem mapped inside the class's stated band) so distinct
   classes do not collapse onto one identical plateau.

An identical value across multiple objects is admissible only when an evidence-based reason
requires identity:

- the objects are configurations of one physical asset family in
  `New/ai/cost-balancing/vehicle-families.csv` (for example, the cargo, mail or livery fits of one
  hull, airframe or chassis, or the cars of one fixed multiple-unit or maglev trainset); or
- a statutory or regulatory rule fixes an identical calendar threshold for every member (for
  example, the Lloyd's Register four- or five-year Special Survey calendar period for classed metal
  hulls, or the ten-year narrow-gauge boiler ticket cap), in which case the distance trigger still
  varies with each vessel's or locomotive's own duty and characteristics.

"The class value" is not a reason. An `ESTIMATE` row whose basis gives neither a differentiating
formula (including qualitative or deterministic seeded variation within a stated band) nor an
evidence-based identity justification is refused by `New/ai/validate_evidence.py`.

**No identical numbers on differing vehicles.** Two distinct designs carry the same written value
only where there is positive reason to believe they are the same in the property the field measures.
Where data cannot tell designs apart, differentiate them by qualitative evidence (item 2), and where
that is absent by a small deterministic seeded variance (item 3). A band clamp that would move several
designs onto the same band edge is not a permitted way to stay inside a band; the variance range is
narrowed to the part of the band the object can occupy instead.

Worked examples from the range pass:

- **Steam coal capacity.** The estimate is tied to the nearest measured class by duty, tank or
  tender, era and power; the value is the anchor capacity multiplied by the square root of the
  class's power ratio to the anchor, bounded by the measured band. A 9 kW narrow-gauge tank and a
  113 kW Garratt therefore do not receive one value.
- **Road tank.** The era/duty band value is multiplied by the square root of the class's power
  ratio to the band anchor, so a 35 kW early bus and a 220 kW modern bus differ within their bands.
- **Ship bunker.** The type/era band is multiplied by the class's weight relative to the nominal
  displacement of its type to the power 0.75, so a small ferry and a large ferry differ.
- **Horse stage.** The breed's work and the stage evidence set the value, not one stage for every
  road horse; a heavy Shire works a shorter stage than a light Hackney.

The rule applies to every field and every object, not only vehicles: a building's staff, a way's
maintenance, a signal's price and an industry's production estimate are all subject to it.

## What a class is

A class is a group of like vehicles inside a waytype and traction type. The group is defined by the
factors that determine the field quantity: the maintenance regime, the duty, the era and the
technology. A class estimate is a value for that group, not for every vehicle of the waytype or
traction type.

The distinction matters because a waytype/traction type contains several regimes. Steam locomotives
include express 4-6-0s, heavy freight 2-8-0s, shunting tanks, industrial locomotives and narrow-gauge
engines. Their washout intervals, preparation times, overhaul intervals and failure rates differ.
A single value for "steam locomotive" is a type average; it is not a class estimate for any of those
groups. The same applies to diesel locomotives (Type 1 to Type 5, pre-1960 to modern), electric
locomotives (AC and DC, express and freight), multiple units (first generation, BR era, modern; DMU
and EMU), carriages (Victorian to modern, suburban to express), wagons (wooden, steel, hopper,
container), trams (horse, steam, early electric, modern light rail), road vehicles (early petrol,
diesel, modern; stage, city, express), ships (coastal, deep-sea, motor, sail, ferry, fast craft,
canal) and aircraft (piston, turboprop, narrow-body, wide-body, pre-1945, light, airship).

A research pass therefore produces a **class table**: class name, era, duty and technology, the
member objects or matching rule, the count of members, the share of the waytype/traction type, and
the value with its components. A class that covers most of its waytype/traction type is a type
average and is refused unless the research demonstrates that every member shares the regime. The
application gate treats a class covering more than half of its type as a type average and rejects
it; a class covering more than a quarter is reviewed against the regime test.

The 2026-11-30 pass failed this test. It applied one steam value to 428 locomotives across express,
freight, shunting, industrial and narrow-gauge groups and three eras, and one road value to 689
vehicles across buses, coaches, lorries, vans and trailers. Those were type averages presented as
class values.

## Interpolation, extrapolation and inheritance

A class with no measurement may still take a value when its type or subtype has a measured trend. The
user has directed this for the availability research (2026-11-30). The method hierarchy is:

1. **Measured**: a direct observation of the field quantity for the class.
2. **Derived**: a proxy with a stated conversion, or arithmetic on measured components.
3. **Interpolated**: a value between two known classes of the same type or subtype, placed by
   introduction date. The trend is monotonic: a newer class has equal or better availability unless
   the qualitative evidence says otherwise.
4. **Inherited**: a value taken from a contemporary class with the same maintenance regime, duty and
   era, where the class has no figure of its own and the research has no basis for an interpolation.
5. **Extrapolated**: a value beyond the known range of the type or subtype, with a stated bound.
6. **Unavailable**: no measurement was found. The gap is recorded, and the field takes the best
   estimate available at rung 5 or 4 above, graded `ESTIMATE`; it is never left unset, zeroed or
   disabled (see [Always estimate when data are unavailable](#always-estimate-when-data-are-unavailable)).

The rules:

- Every observed value records its **anchor**: the life stage it represents, as `new`, `mid-life`,
  `end-of-life` or a fleet average with its year range. An end-of-life fleet average is a lower
  bound for the class, not the value at the start of a cycle. An interpolation uses values from the
  same anchor; mixing a new-build figure with an end-of-life figure is not an interpolation.
- The applied `starting_availability` uses the anchor that matches the object's service role, and
  the basis names the anchor and its years. The engine's `starting_availability` is the value at the
  start of an overhaul cycle; a whole-life average is used as both endpoints only under the flat
  policy, which the row states.
- An interpolated value lies within the known low-high range of its type or subtype. A value outside
  that range is an extrapolation and needs a stated bound and a direction.
- A qualitative or anecdotal adjustment may move a class off the trend line within the range. The
  basis names the evidence, the direction and the amount.
- An inherited value requires the same maintenance regime, duty and era in the source class; the
  basis names the source class and the user direction that permits the inheritance.
- Every interpolated, inherited or extrapolated value carries a confidence level: `high` for a
  measured value, `medium` for a derived value, `low` for an interpolated value, `very low` for an
  inherited or extrapolated value.
- The method and confidence are recorded in three places: the synthesis document, the target CSV, and
  the `.dat` trailing comment on the field line. The comment names the method and the classes between
  which the value was placed.
- The application gate requires `method` and `confidence` for an availability row and rejects a value
  outside the row's stated low-high band.

### Age curves

An availability observation records the age of the vehicle it measures. Observations at different
ages are not comparable until they are normalised with a class or type curve. Where two or more age
points exist, a class curve is fitted; where one exists, a donor slope from the same type and
generation is used and the row is marked `interpolated`. The curve sets `starting_availability` at
the cycle start and `minimum_availability` at the overhaul interval; `availability_decay_start_km`
is 0 unless a flat period is measured. The lifetime decline across overhauls is not representable by
the current fields and is recorded as an engine gap. The method and the per-type data are in
[wear-availability-curves](cost-balancing/wear-availability-curves.md).

## Field register

The register is the canonical list of field quantities. A research brief quotes the definition of
every field it researches. This table covers the fields in current balancing use; a new field is
added before it is researched.

| Field | Object | Quantity | Unit and denominator | Definition |
|---|---|---|---|---|
| `starting_availability`, `minimum_availability` | vehicle | Share of active service time for which the vehicle is fit for revenue traffic. Downtime includes washouts, preparation and disposal, examinations, unscheduled repairs and waiting. The scheduled overhaul is carried by `overhaul_month_tenths` and is excluded from this field unless that field is set to 0. | Per cent; `active service hours / (active service hours + downtime hours)`. The engine's denominator excludes depot storage, layover, maintenance and overhaul (`vehicle_t::get_maintenance_duration`). | [engine-feature-gaps](engine-feature-gaps.md#routine-maintenance-and-overhauls) |
| `availability_decay_start_km`, `availability_decay_start_takeoffs` | vehicle | Point in the overhaul cycle at which availability begins to fall. | Game km or takeoffs from the last overhaul. | [engine-feature-gaps](engine-feature-gaps.md#routine-maintenance-and-overhauls) |
| `maintenance_interval_km` | vehicle | Distance between the first depot-level periodic examinations, not the daily check and not the annual rung. | Game km. | [engine-feature-gaps](engine-feature-gaps.md#routine-maintenance-and-overhauls) |
| `max_distance_between_overhauls` | vehicle | Distance between **major overhauls** (heavy general overhaul with boiler lift, heavy works C6/C1 renovation, General Repair, major chassis/engine rebuild, Special Survey, or heavy structural D-check — never a routine check or light depot exam), converted from the historical distance by dividing by `76.0917`. | Game km (`historical_km / 76.0917`). | [engine-feature-gaps](engine-feature-gaps.md#routine-maintenance-and-overhauls); `[USER-DIRECTION:2026-12-13]` |
| `max_months_between_overhauls` | vehicle | Calendar interval between **major overhauls** (or working-life replacement for horses), whether or not the vehicle is used; triggers alongside `max_distance_between_overhauls` on whichever limit is reached first. | Game months. | [engine-feature-gaps](engine-feature-gaps.md#time-based-overhaul-interval); `[USER-DIRECTION:2026-12-13]` |
| `max_takeoffs` | vehicle | Takeoffs between **major overhauls** (heavy structural airframe cycle limit, never a routine C-check cycle limit) for aircraft, converted from historical structural flight cycles by dividing by `76.0917` so it matches the game timescale alongside `max_distance_between_overhauls`. | Game takeoffs (`historical_cycles / 76.0917`) since the last overhaul. | [engine-feature-gaps](engine-feature-gaps.md#routine-maintenance-and-overhauls), [wear-report-aircraft-cycles](cost-balancing/wear-report-aircraft-cycles.md); `[USER-DIRECTION:2026-12-13]` |
| `overhaul_month_tenths` | vehicle | Out-of-service time for one heavy works event. | Tenths of a game month. | [engine-feature-gaps](engine-feature-gaps.md#routine-maintenance-and-overhauls) |
| `max_running_cost` | vehicle | Per-kilometre running cost at the end of the overhaul cycle, as an absolute value. | Raw cost per km; the base is `runningcost`. | [vehicle-cost-model](vehicle-cost-model.md), [maintenance-decomposition](vehicle-cost/maintenance-decomposition.md) |
| `range` | vehicle | Maximum distance the vehicle can travel on one full load of its own fuel before it must replenish, at the calibrated service consumption. For a horse, the stage between rests, which is the distance the same animal can work before it must be fed and rested. | Game km; usable fuel capacity divided by `fuel_per_km`, both in the fuel's own unit (grammes of coal, millilitres of liquid or watt-hours). A horse row states its stage source instead of a capacity. | [engine-feature-gaps](engine-feature-gaps.md#range-stops-and-replenishment) |
| `fuel_per_kwh` | vehicle | Fuel or energy drawn by one traction mode per kilowatt-hour of positive **engine or motor output** work. The engine divides the rail or wheel work by `gear × power_output_ratio` before multiplying, so the factor used for the fuel charge is the same factor the movement model uses for effective power. On land this is the measured specific consumption, converted from the rail or wheel boundary by the mode's factor; the charge per rail or wheel kWh is therefore the measured figure. On water and air the measured `fuel_per_km` at the reference condition is converted through the one force; a mode states one form and never both. | Wh (electric, battery, fuel cell, hydrogen), mL (diesel, petrol, bio) or g (steam) per engine or motor output kWh. | [fuel/consumption-recalibration](fuel/consumption-recalibration.md), [fuel-consumption](fuel-consumption.md), and engine `fuel-consumption-model.md` §3 |
| `gear` | vehicle | Transmission-loss model parameter and movement-power multiplier: the fraction of the declared `power` that reaches the rail or wheel, in per cent. The fuel charge divides the rail or wheel work by `gear × power_output_ratio`, so the gear also sets the boundary the `fuel_per_kwh` value is stated against. Each mode that uses a value other than 100 has a row in [physical-register.csv](physical-register.csv) recording the literal transmission, the continuous-power ratio and the service calibration separately. | Per cent, default 100; makeobj writes the binary field as 64ths. | [verification-protocol](verification-protocol.md) section 3.1; [objects/vehicle-fields](objects/vehicle-fields.md); `descriptor/vehicle_desc.h` |
| `power_output_ratio` | vehicle | Second factor of the same movement-power and fuel-boundary multiplier, used where one `gear` value carries the driveline and the power rating needs a separate ratio. Effective rail or wheel power is `power × gear/100 × power_output_ratio/100`. | Per cent, default 100. | [verification-protocol](verification-protocol.md) section 3.1; `vehicle_desc_t::get_transmission_factor` |
| `force_output_ratio` | vehicle | Fraction of the declared `tractive_effort` that reaches the rail or wheel, in per cent. It scales force and does not enter the fuel charge. | Per cent, default 100. | [verification-protocol](verification-protocol.md) section 3.1; `vehicle_desc_t::get_force_output_ratio` |
| `aux_fuel_per_hour` | vehicle | Fuel or energy drawn per hour for everything except propulsion: idling, cooling, heating, lighting, catering, boiler standby. | Wh, mL or g per hour, in the mode's own fuel unit. | [fuel/consumption-recalibration](fuel/consumption-recalibration.md), engine note §5 |
| `regen_braking_percent` | vehicle | Share of braking work returned to the line or battery, net of conversion losses. | Per cent, integer 0 to 100. | engine note §4.4 |
| `fuel_ref_weight` | vehicle | Gross mass at which a water or air vehicle's `fuel_per_km` holds. | Tonnes. | engine note §5 |
| `fuel_model` | vehicle | Medium force law selector for the fuel charge. | Integer: 0 by waytype, 1 land, 2 displacement hull, 3 non-displacement hull, 4 aerodynamic lift, 5 lighter than air. | engine note §5 |
| `air_resistance` | vehicle | Standalone aerodynamic drag coefficient, read by both the movement code and the fuel charge. The engine combines the leading vehicle's value with a proportion of each trailing vehicle's value; see `simutrans-extended-sources/ai/ex-15/consist-drag.md`. | Hundredths of a newton per metre per second squared (a written 306 is 3.06, a drag area of 5.0 m²). | `descriptor/vehicle_desc.h`; `convoy.cc` `adverse_summary_t::add_vehicle` |
| `rolling_resistance` | vehicle | Coefficient of rolling resistance read by both the movement code and the fuel charge. It is the vehicle's own coefficient; the engine adds `get_friction_of_waytype()` separately. | Ten-thousandths of a dimensionless coefficient (a written 15 is 0.0015). | engine note §4.2; `vehicle_desc_t::get_rolling_default` |
| `water_resistance` | vehicle | Quadratic hull resistance coefficient for a displacement hull, derived from the hull model at the reference displacement and speed. It includes the ITTC-57 friction, wave and hull air terms and excludes the `0.002 * m * g` residual supplied by `rolling_resistance` and the water way base. | Hundredths of a newton per metre per second squared (a written 122138 is 1221.38 N/(m/s)²). | `simutrans-extended-sources/ai/ex-15/water-physics-root-cause.md` section 5; [fuel/water-resistance](fuel/water-resistance.md) |
| `ground_fuel_km` | vehicle | Aircraft taxi and ground fuel expressed as a distance at the reference cruise burn. Charged once at departure, not per unit time. | Kilometres (the `.dat` stores tenths). | `simutrans-extended-sources/ai/ex-15/standing-auxiliary.md` section 5 |
| `speed` | vehicle | Maximum design speed of the vehicle. | Kilometres per hour. | `descriptor/vehicle_desc.h`; for water, the documented maximum speed in [fuel/water-data-corrections](fuel/water-data-corrections.md) |
| `tractive_effort` | vehicle | Starting tractive effort, or for a vessel the bollard pull where measured. | Kilonewtons. | `descriptor/vehicle_desc.h`; `simutrans-extended-sources/ai/ex-15/one-force-design.md` section 2.3 |
| `cruise_altitude_meters`, `cruise_altitude_feet` | vehicle | Published typical cruising altitude, used for the visual flight level and the climb charge. Not the service ceiling. The field is stored in metres; the feet key is converted by makeobj at 0.3048 m per foot. | Metres internally; either key in the `.dat`. | `simutrans-extended-sources/ai/ex-15/cruise-altitude.md` |
| `power` | vehicle | Published rated output of the traction equipment: the motor rating for an electric vehicle, the engine rating for a diesel, petrol or gas vehicle, and the measured rail figure for steam. The `.dat` value is the published number. `gear` and the output ratios are transmission-loss model parameters, set so the effective at-rail/at-wheel power matches the published at-rail/at-wheel figure. Steam is measured at the rail and uses `gear=100`. | Kilowatts. | `descriptor/vehicle_desc.h`; [objects/vehicle-fields](objects/vehicle-fields.md); user direction 2026-12-04 |
| `weight` | vehicle | Tare (light) mass of the vehicle, without payload or fuel. | Tonnes in the `.dat` (read as kilogrammes by the engine). | `descriptor/reader/vehicle_reader.cc` |
| `replenishment_seconds` | vehicle | Dwell at a range stop, including every part of the replenishment event the engine keeps with the same vehicle. | Seconds. | [engine-feature-gaps](engine-feature-gaps.md#range-stops-and-replenishment) |
| `cost` | vehicle, way, building, etc. | Purchase or construction price of the object itself, excluding crew, fuel and station staff. | Raw cost; the cost scope is in [cost-balancing-register](cost-balancing-register.md). An `Obj=roadsign` cost is in whole Simucredits, because `roadsign_writer_t::write_obj` stores it multiplied by 100; see [cost-balancing/roadsign-capital-unit-error-2026-12-06](cost-balancing/roadsign-capital-unit-error-2026-12-06.md). | [vehicle-cost-model](vehicle-cost-model.md) |
| `upgrade_price` | vehicle | Price charged when an existing vehicle is converted into this vehicle through the upgrade mechanism. When the key is absent, the engine uses this vehicle's `cost` instead. | Raw cost per vehicle, scaled in the same way as `cost`; the value cannot exceed `cost`. | [vehicle-cost-model](vehicle-cost-model.md); `vehicle_desc_t::get_upgrade_price` |
| `maintenance`, `fixed_maintenance`, `fixed_cost` | way, building, vehicle | Routine, time-based upkeep that does not replace the asset: inspection, patrol, drainage, fencing, vegetation, patching, cleaning and adjustment. It excludes renewal, resurfacing and overhaul, which the engine charges through `weg_t::renew()` or the overhaul fields. The drivers are extent, traffic, component count and maintenance regime, **never construction price**. A share of capital is not a measurement of this field unless the source measures a replacement of a fraction of the asset, and then it is a renewal provision and is not written here. | Per route-kilometre-year, square-metre-year or object-year, converted as in [conversion-chains](conversion-chains.md). | [maintenance-not-a-share-of-capital](maintenance-not-a-share-of-capital.md) |
| `subsea_maintenance` | tunnel | The additional upkeep of a tunnel section that lies under water: continuous pumping, ventilation, electrical plant and watertightness, over and above the dry bore upkeep carried by `maintenance`. The engine adds it to `maintenance` for a tunnel tile built beneath water (`tunnel_builder_t::get_total_maintenance`). | Per route-kilometre-year, converted as a way `maintenance` value. | `bauer/tunnelbauer.cc`; [cost-balancing/recurring-cost-pass-2026-12-07](cost-balancing/recurring-cost-pass-2026-12-07.md) |
| `subwaterline_maintenance` | tunnel | The additional upkeep of a tunnel section built below sea or groundwater level (for example a below-water-table cut-and-cover bore): dewatering and waterproofing over and above dry bore upkeep. The engine adds it to `maintenance` when `get_is_below_waterline()` holds (`tunnel_builder_t::get_total_maintenance`). | Per route-kilometre-year, converted as a way `maintenance` value. | `bauer/tunnelbauer.cc`; `descriptor/tunnel_desc.h` |
| `wear_capacity`, `monthly_base_wear` | way | Total wear budget of a way tile before `weg_t::renew()` triggers at `remaining_wear_capacity < wear_capacity / way_degradation_fraction`, and the traffic-independent monthly wear increment applied every game month. `way_writer.cc` defaults `wear_capacity` to 4,000,000,000 (100,000,000 for road) and `monthly_base_wear` to `wear_capacity / 600` (0 for water). | Engine wear units (uint32) and units per game month. | `descriptor/writer/way_writer.cc`; `boden/wege/weg.cc` |
| `max_weight` | way, tunnel, bridge | On a way or tunnel, the maximum permissible vehicle axle load (`axle_load` overrides it if present); on a bridge, the maximum gross convoy weight (while `axle_load` is a separate key). | Tonnes. | `descriptor/writer/way_writer.cc`; `descriptor/writer/tunnel_writer.cc`; `descriptor/writer/bridge_writer.cc` |
| `staff[N]`, `employment_capacity` | player building (`depot`, `stop`, `extension`, `habour`, `signalbox`, `hq`) | Simultaneous on-duty headcount at the post for the whole building (not per tile), paid monthly from `config/staff.tab` in grade `N`; `employment_capacity` matches the total declared staff on player buildings. | Whole people on duty simultaneously. | `descriptor/writer/building_writer.cc`; [staff-wages/building-staff](staff-wages/building-staff.md) |
| `max_vehicles_under_maintenance` | `type=depot` building | The number of vehicles that may hold an in-progress depot maintenance job in one depot at once. The engine caps the number of simultaneous jobs at this value, queues the excess rather than refusing it, and projects the queue onto this many maintenance places (`start_depot_jobs`, `reproject_depot_jobs`). A queued vehicle is not in active service, so a depot that is too small makes its fleet less available in fact than `starting_availability` says. It counts vehicles, not convoys. | Vehicles; engine default 4. | `simdepot.cc`; [cost-balancing/depot-maintenance-capacity-2026-12-07](cost-balancing/depot-maintenance-capacity-2026-12-07.md) |
| `level` | `type=hq` building | Construction-size multiplier tier for company headquarters: the engine computes build and upgrade price as `cost_multiply_headquarter x level` (`simtool.cc`, `hausbauer.cc`), distinct from `hq_level` which orders the upgrade sequence. | Positive integer tier (`1, 2, 4, 8` across `HQ1`-`HQ4`). | `simtool.cc`; [cost-balancing/research-headquarters-2026-12-07](cost-balancing/research-headquarters-2026-12-07.md) |
| `fixed_cost` | vehicle | Monthly standing cost of the object itself. | Raw cost per game month. | [vehicle-cost-model](vehicle-cost-model.md) |
| `runningcost` | vehicle | Per-kilometre cost of the object itself at the start of the overhaul cycle. | Raw cost per km. | [vehicle-cost-model](vehicle-cost-model.md) |
| `payload`, `payload[i]` | vehicle | Maximum number of goods or passenger transport units carried by the vehicle (or by accommodation class `i`). Loaded cargo mass equals `payload x weight_per_unit` from `New/goods/goods-128.dat`. | Integer transport units (tonnes for bulk/long, crates for piece/cooled, kilolitres for fluid, bundles for mail, head for livestock, cars for vehicles, seated passengers per class). | `descriptor/vehicle_desc.h`; [objects/good](objects/good.md) |
| `axle_load` | vehicle | Heaviest single-axle load of the vehicle in service, checked against way `max_weight` under `enforce_weight_limits` and used by `set_scale()` to compute road/rail wear when `way_wear_factor` is omitted. | Whole tonnes. | `descriptor/writer/vehicle_writer.cc`; `dataobj/route.cc` |
| `way_wear_factor` | vehicle | Way wear inflicted per tile traversed, in ten-thousandths of a standard axle load (`axles x (axle_load / standard_axle_load)^power x 10000`, with `standard_axle_load = 8` and road `power = 4` in `New/config/simuconf.tab`). | Engine wear units (`uint32`). | `descriptor/vehicle_desc.h` (`set_scale`) |
| `comfort`, `comfort[i]` | vehicle | **Deprecated — do not use in Pak128.Britain-Ex (`[USER-DIRECTION:2026-12-14]`).** Legacy 0–255 engine fallback ignored whenever explicit journey-time keys are non-zero. Omit on new vehicles and calibrate comfort directly in `maximum_comfortable_journey_minutes` and `maximum_tolerable_journey_minutes`. | Deprecated legacy integer (do not write). | `descriptor/vehicle_desc.cc`; [comfort-calibration](comfort-calibration.md); `[USER-DIRECTION:2026-12-14]` |
| `maximum_comfortable_journey_minutes`, `maximum_comfortable_journey_minutes[i]` | vehicle | Longest journey duration in accommodation class `i` with zero perceived-time discomfort penalty. | Whole minutes in `.dat` (makeobj writes `uint16` tenths, max 6,553 min). | `descriptor/writer/vehicle_writer.cc`; `descriptor/vehicle_desc.cc`; [comfort-calibration](comfort-calibration.md) |
| `maximum_tolerable_journey_minutes`, `maximum_tolerable_journey_minutes[i]` | vehicle | Hard maximum journey duration in accommodation class `i`; above this limit, passengers refuse the connection under `comfort_routing`. Must satisfy `comfortable <= tolerable <= 6553`. | Whole minutes in `.dat` (makeobj writes `uint16` tenths, max 6,553 min). | `descriptor/writer/vehicle_writer.cc`; `descriptor/vehicle_desc.cc`; [comfort-calibration](comfort-calibration.md) |

**Overhaul double counting.** The engine charges the routine-maintenance wait through
`vehicle_t::get_maintenance_duration()` and the scheduled overhaul through `overhaul_month_tenths`.
A fleet return or time budget that includes overhauls in the availability downtime must state which
component it covers, or the overhaul is charged twice.

**The convention, settled 2026-11-30.** The availability field **excludes the scheduled works
overhaul**. Each area report states its zero term as a column of its computed table, and the applied
value is recomputed with that column removed:

```
applied = 100 x A / (A + D - W)
```

where `A` is active service, `D` the downtime the report charges and `W` the works overhaul. The
component that is the works overhaul, by area:

| Area | Netted component | Report column |
|---|---|---|
| Steam locomotive | the general overhaul and works time | `O` |
| Rail traction and trams | the works visit, the F rung | `Works` |
| Rail carriages | the works component (C1, C3, C4 and the GWR Swindon stay) | `works` |
| Ships and canal craft | the four-yearly special survey | first component after any annual refit |
| Aircraft | the D or structural heavy check; the C and A checks are routine and stay in | [wear-aircraft-availability-research](cost-balancing/wear-aircraft-availability-research.md) section 10.1 |
| London Underground | the lift and heavy overhaul | `Heavy` |
| Trams, 1950-1989 | the body overhaul; the bogie overhaul is a sub-assembly overhaul and stays | — |
| Road | none: the road budgets already exclude the Aldenham overhaul | — |
| Horse and human-powered | none: the overhaul is the replacement of the animal | — |

The **waiting** or queueing term is retained in full. It is a named component of the field in the
field register, and no report splits it between overhaul waiting and other waiting; where a report
derives it as a multiple of the works time, the retained waiting makes the applied value a lower
bound on routine availability, and the row states that.

Two sources cannot be netted because the works overhaul is inside a single fleet measure with no
split: the BR stock-and-under-repair returns behind EL1 and MU4, and the operator and guarantee
figures behind the Class 47 and Class 66 curves. Those classes keep the measure and the double count
is bounded by the engine's own overhaul time: 0.8 game months per 7-year cycle for the Class 47
(0.95 per cent of calendar time) and per 18-year cycle for the Class 66 (0.37 per cent). Below one
point, the double count is inside the rounding of the band.

An **interpolated** row moves with its anchors: the applied value is the register point plus the
mean movement of the anchor classes named in its basis, and the band shifts by the same amount. A
class whose anchors have not moved keeps its register value.

When `overhaul_month_tenths` is 0 the vehicle is never overhauled in game, so nothing is charged for
the works event and the whole budget is used, netting nothing. The applied rows state which reading
they take.

**Range convention, settled 2026-11-30.** `range` is the distance on one full load of the vehicle's
own fuel at the calibrated service consumption:

```
range_km = usable_fuel_capacity / fuel_per_km
```

The capacity is converted to the fuel unit that `fuel_per_km` already uses: tonnes of coal x
1,000,000 = grammes; litres x 1,000 = millilitres; kWh x 1,000 = watt-hours. The value is the
full-tank or full-bunker range, not the distance between routine service stops. A vehicle whose fuel
system has no measured capacity keeps `range` 0 and the gap is recorded as `UNAVAILABLE`.

The field is inert without a range: the engine starts a replenishment event only for a vehicle with
`range > 0`, and the depot window shows the replenishment row only for such a vehicle. The dwell is
therefore written with the range on the same object, never on its own.

**Ships use the same full-bunker endurance.** The 30-400 km values written before 2026-11-30 were
service intervals between bunkering ports, not full bunkers; they are replaced in this pass. A
ship's replenishment dwell is the full-bunker time at the documented bunkering rate, not the
top-up time the earlier 2026-11-30 pass used. `[USER-DIRECTION:2026-11-30]`

The pass excludes **sail**, **electric** and **hydrogen** traction because none buys a priced fuel
that the capacity can be divided by, and excludes unpowered stock (carriages, wagons, tenders,
trailers and holds) because it has no fuel system. Human-powered vehicles are excluded because they
have no fuel event. A horse row is a stage between rests: the source is the stage evidence, the
capacity arithmetic does not apply, and the anchor is the service stage.


## Target-row schema

A target CSV carries these columns:

| Column | Content |
|---|---|
| `dat_file`, `base_name`, `obj`, `field`, `value` | The target, as today. |
| `duty_km` | The annual distance, in kilometres, over which a `runningcost` or `fixed_cost` row is spread. Required on those rows for a rail locomotive; it is the measured or class duty from [vehicle-cost/mean-annual-distance](vehicle-cost/mean-annual-distance.md). The pair's implied duty must equal it within 6 per cent; the formula is in [vehicle-cost-model](vehicle-cost-model.md). |
| `grade` | `MEASURED`, `STATED`, `DERIVED`, `ESTIMATE`. `UNAVAILABLE` is allowed in a research register and refused in a target file. |
| `basis` | The quantity observed, the population and period, and the arithmetic. An analogue is named as an analogue and is not a basis. |
| `source` | The source title, reference, date and URL. |
| `conversion` | How the observed quantity becomes the field quantity. `direct` for a direct observation. |
| `method` | `measured`, `derived`, `interpolated`, `inherited` or `extrapolated`. |
| `confidence` | `high`, `medium`, `low` or `very low`. |
| `anchor` | `new`, `mid-life`, `end-of-life` or `fleet-average`. The life stage the value represents. |
| `anchor_years` | The years or age range the anchor covers, for example `1965-1975` or `0-10 years`. |
| `comment` | The trailing `.dat` comment that records the method, the confidence and the classes used. |
| `class` | The class name from the research class table. |
| `class_scope` | The member objects or the matching rule that identifies the class. |
| `class_share` | The percentage of the waytype/traction type that the class covers. |
| `status` | `proposed`, `approved` or `applied`. |
| `approved_by`, `approved_date` | The user direction that approved the value, where the grade is `ESTIMATE` or an analogue is used. |

The existing cost and wear target files predate the schema. New passes use it; a pass that touches
a field in the register is migrated to it before the values are changed again.

## Application gate

`validate_evidence.py` reads a target CSV and refuses it when:

- the field is absent from the register;
- the grade is `UNAVAILABLE` or missing;
- `basis` is empty, or is only an analogue or a fleet ratio;
- `conversion` is empty for `DERIVED` or `ESTIMATE`;
- an availability row does not state a time budget (active service hours and downtime hours) or a
  direct time measurement;
- an availability row does not name its class, class scope and class share, or the class covers
  more than half of its waytype/traction type;
- an availability row has no `method` or `confidence`, or its value lies outside its stated low-high
  band;
- an `ESTIMATE` row has neither a differentiating formula with its anchor and arithmetic nor a
  statement of why a constant is the most plausible value;
- a value is applied to a class whose subclasses have different maintenance regimes and the row
  does not name the subclass or regime;
- a rail locomotive `runningcost` or `fixed_cost` row has no `duty_km`;
- a rail locomotive cost pair's implied duty differs from `duty_km` by more than 6 per cent (the
  pair is computed by `validate_traction_maintenance.py`, not by the single-row validator);
- a `max_running_cost` row's mean `(runningcost + max_running_cost) / 2` differs from the per-km
  target in its basis by more than 2 per cent;
- an `upgrade_cost` row exceeds `cost`, against the `U <= C` rule;
- `approved_by` is empty for an `ESTIMATE` or an analogue.

`dat_pass.py --require-evidence` applies the same checks at write time and refuses the whole file
if any row fails. A research proposal may be checked with `validate_evidence.py --proposal`, which
reports a missing approval as a warning; the write gate uses the strict mode and requires the
approval. The gate is a floor, not a substitute for the review checklist.

## Review checklist

Before a pass:

- [ ] Every field has a registered quantity and the research brief quotes it.
- [ ] Every target row has a grade, a basis, a source, a conversion, a method, a confidence and a status.
- [ ] No `UNAVAILABLE` row and no unapproved analogue is present.
- [ ] The class table lists each class, its members, its count and its share of the waytype/traction
  type; no class is a type average.
- [ ] The regime table shows that each value's population matches the objects it is applied to.
- [ ] The arithmetic in every `DERIVED` or `ESTIMATE` row reproduces the value.
- [ ] Every `ESTIMATE` row states a differentiating formula with its anchor and arithmetic, or why a
  constant is the most plausible value for every member of its class.
- [ ] Every vehicle class with a single fixed/running split and a documented annual distance has the
  duty identity checked: `(fixed_cost x 0.0118893 x R/F) / (mean_rc x 0.00005208)` equals the class
  or measured duty. The classes with no single split or no duty are recorded as gaps with the reason;
  the validator is `New/ai/cost-balancing/validate_traction_maintenance.py`.
- [ ] `validate_evidence.py` and a `dat_pass.py` dry run pass.
- [ ] The intended change is presented to the user under [pakset-compatibility](pakset-compatibility.md)
  before it is written.

After a pass:

- [ ] The applied values match the target file.
- [ ] A sample audit checks the applied values against the field definition.
- [ ] The pass document records the values, the grades, the conversions and the open gaps.
- [ ] The provenance records of the affected docs are updated.

## Worked example: availability

The field quantity is the share of active service time for which a vehicle is fit for revenue
traffic. The engine's denominator excludes depot storage, layover, maintenance and overhaul. A steam
locomotive's downtime includes boiler washouts, daily preparation and disposal, shed examinations,
the general overhaul, unscheduled repairs and waiting. A time budget states each component in hours
a year and divides active service hours by active service hours plus downtime.

The value is for a class, not for every steam locomotive. A class such as GWR Halls on express work,
LMS Black Fives on mixed traffic, WD Austerity 2-8-0s on freight, industrial tank engines on
shunting, or narrow-gauge engines on a light railway has its own washout interval, preparation time,
overhaul interval and duty. The class shares those components; the next class does not. A pass that
gives all steam locomotives one value has produced a type average.

The observations that do **not** measure that quantity, and are therefore not admissible as the
applied value:

- a spare ratio, which is the share of a fleet held above peak requirement;
- a single-date count of vehicles under repair, which is a stock of unavailable vehicles and counts
  idle vehicles as available;
- a guarantee or specification forecast, which is not an outturn;
- a fleet-average percentage with no time accounting;
- an analogue from another class, era or mode.

The correction is a component time budget with each component sourced, or `UNAVAILABLE` with the
route to the missing component. The time-budget reports are being prepared in
`New/ai/cost-balancing/`: `wear-steam-availability-research.md`,
`wear-road-availability-research.md`, `wear-rail-traction-availability-research.md`,
`wear-rail-unpowered-availability-research.md`, `wear-ship-availability-research.md`,
`wear-aircraft-availability-research.md` and `wear-bio-availability-research.md`. The consolidated
class values and interpolations are in
[wear-availability-synthesis](cost-balancing/wear-availability-synthesis.md); the age-curve method is
in [wear-availability-curves](cost-balancing/wear-availability-curves.md).

## Enforcement

- Project hard rule 12 in `AGENTS.md` binds every session to this standard.
- Every research brief in [cost-balancing](cost-balancing/handoff.md) quotes the field quantity and
  links this document.
- `validate_evidence.py` and `dat_pass.py --require-evidence` are the automated gate.
- A pass without the review checklist is not applied.

## Open questions

- Should the gate apply to capacity and speed changes, which use the existing object fields rather
  than the balancing cost fields? The same definition-first rule applies; the register needs their
  quantities.
- How should a field with no possible source be handled: the engine default plus a recorded
  `UNAVAILABLE`, or a user-directed convention? The current practice is the engine default plus a
  recorded gap.
