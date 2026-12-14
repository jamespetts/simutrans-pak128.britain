---
status: draft
verified: New working tree, 2026-12-14 (hovercraft traction types); New ex-15 working tree,
  2026-12-08; simutrans-extended ex-15 @ 39db47c223 plus staged working tree (convoy.cc
  Option-A vessel-grouped scaling), 2026-12-08
---
# Fuel consumption

**Covers**: the per-vehicle `.dat` fields that make the engine charge fuel — `fuel_per_kwh`,
`aux_fuel_per_hour`, `regen_braking_percent`, `fuel_ref_weight`, `fuel_model`,
`water_resistance`, `air_resistance`, `rolling_resistance`, and the legacy `fuel_per_km`,
`calibration_speed` and `cut_off_speed` — and the `config/fuel.tab` unit convention they depend on. The researched
figures per sector are in the child documents; the pass that applied them is
[fuel/pass-2026-12-03](fuel/pass-2026-12-03.md).

Read before setting or checking any vehicle's fuel consumption, and before changing
`config/fuel.tab` or the `fuel_duty` series.

## Documents

| Document | Read when | Contents |
|---|---|---|
| [fuel/consumption-recalibration](fuel/consumption-recalibration.md) | planning, writing or checking a fuel value under the work-based charge, or rewriting `config/fuel.tab` for purchaser-qualified prices | the specification, the per-mode specific consumption by technology, the water and air re-audit, the price series, and the gates |
| [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md) | checking what was applied, or why a value is what it is | the applied pass, the gates, the anomalies and the open items |
| [fuel/steam](fuel/steam.md) | setting or checking a steam locomotive, steam tram, narrow-gauge steam engine, steam ship or steam wagon | the sheet the figures come from, the coal types, the calibration decision, and the range analysis |
| [fuel/steam-tram](fuel/steam-tram.md) | setting or checking a steam tram engine | why a tram engine's fire is demand-limited, the company coal accounts, and why its `power` and its fuel disagree |
| [fuel/road](fuel/road.md) | setting or checking a bus, coach, lorry, van, steam wagon, trolleybus or horse-drawn vehicle | mpg and pounds-per-mile evidence from the forum thread and the *Commercial Motor* archive |
| [fuel/trolleybus-electrification](fuel/trolleybus-electrification.md) | setting or checking a trolleybus `fuel_per_kwh`, `gear`, `power` or `aux_fuel_per_hour`, or auditing the trolleybus electrification calibration | the 64-mode class values, the trolley-pole-to-wheel boundary, the 1949 service-acceleration test and the output-boundary migration |
| [fuel/rail](fuel/rail.md) | setting or checking a diesel or electric locomotive, multiple unit, tram, tube train or maglev | the brake-specific-consumption and traction-energy derivation |
| [fuel/water](fuel/water.md) | setting or checking a ship, barge, ferry or hovercraft | coal per indicated horsepower-hour and marine diesel consumption, and the engine-type corrections made |
| [fuel/water-reaudit](fuel/water-reaudit.md) | checking a water `fuel_per_km`, `fuel_ref_weight`, `power` or `fuel_model` value, or auditing the water derivation | the per-model re-audit, the power and displacement repairs, the changed rows, the unresolved items and the target CSV |
| [fuel/air](fuel/air.md) | setting or checking an aircraft or airship | cruise fuel flow from documented sector burns and from engine specific consumption |
| [fuel-evidence](fuel-evidence.md) | you need the published price of a fuel | the coal, oil, petrol, electricity and aviation series behind `fuel.tab` |
| [conversion-chains](conversion-chains.md) | converting a fuel figure to pounds | the canonical conversion table |

## The work-based charge

A land vehicle whose active mode has a non-zero `fuel_per_kwh` is charged for the mechanical work
the consist performs, converted by that figure, plus a per-hour auxiliary rate:

```
dW = change in kinetic energy + (medium resistance + slope force) * distance
transmission = (gear / 100) * (power_output_ratio / 100)
dQ = sfc * (dW_positive / transmission) / 3,600,000 + aux * dt / 3,600
```

`sfc` is the active mode's `fuel_per_kwh`; `aux` is its measured `aux_fuel_per_hour`,
default 0; `regen_braking_percent` credits the negative (braking) branch. A braking step
therefore charges no traction fuel. The charge changes no movement, acceleration, gradient
speed or timetable behaviour.

The `fuel_per_kwh` value is per **engine or motor output kWh**, not per rail or wheel kWh. The
engine converts the rail or wheel work to output work by dividing by the same `gear` and
`power_output_ratio` factor that the movement model uses for effective power. A mode whose
published power is already at the rail or wheel uses `gear=100` and `power_output_ratio=100`, so
the factor is 1. A mode whose published power is the engine or motor rating uses the real
transmission loss, or the documented service calibration where the existing value reproduces the
measured acceleration. The acceleration and the fuel charge use one factor; the rule and the
diesel arithmetic are in [verification-protocol](verification-protocol.md) section 4.2. A water
or air mode charges its measured `fuel_per_km` through the reference resistance force instead
and does not use this division.

A land mode states a measured `fuel_per_kwh`. A water or air mode states a measured
`fuel_per_km` at its reference speed and mass. A mode states one form and never both;
makeobj rejects both. The engine converts a water or air `fuel_per_km` through the one
resistance force at the reference condition. The old `fuel_per_kwh = 1` selector is
removed from the water and air objects.

Every land mode's `fuel_per_kwh` is stated at the engine or motor output boundary. The value
was derived from the specific consumption measured at the rail or wheel boundary and multiplied
by the mode's `gear/100 × power_output_ratio/100`. The engine divides the work by the same
factor, so the charge per rail or wheel kWh reproduces the measurement to within 0.4 per cent, the
rounding of the integer field. The engine computes the reference fuel per km as
`fuel_per_kwh × reference_force / 3,600 / factor`, the same factor the charge uses, so a converted
value gives the measured specific consumption times the reference force and the modelled tank
`range × reference fuel per km` is the measured one. Where a mode's `gear` is a
service calibration rather than the literal transmission, the stored value is per **model**
output kWh: it is the measured rail- or wheel-boundary value multiplied by the calibrated
factor, and its ratio to the engine's brake-specific fuel consumption is the ratio of the
calibration to the literal transmission. The physical register records the literal
transmission, the continuous-power ratio and the service calibration as separate columns for
every such mode. The applied values and the conversion arithmetic are in
[land-output-boundary-targets.csv](fuel/land-output-boundary-targets.csv); the gate record is
[fuel/gate-status](fuel/gate-status.md).

## The fields

| Key | Per mode | Unit | Default | What it is |
|---|---|---|---|---|
| `fuel_per_kwh` | yes | Wh, mL or g per engine or motor output kWh | `0` | fuel or energy per kilowatt-hour of positive output work; the charge divides the rail or wheel work by `gear × power_output_ratio`; land uses this form |
| `aux_fuel_per_hour` | yes | Wh, mL or g per hour | `0`, which charges nothing | everything except propulsion; measured per mode, no derived default |
| `regen_braking_percent` | yes | integer 0 to 100 | `0` | share of braking work returned to the line or battery |
| `fuel_ref_weight` | no | tonnes | `0`, meaning `get_max_loading_weight() / 1000` | reference gross mass for a water or air vehicle's drag scaling and `fuel_per_km`; every hull+holds water vessel (fuelled or sailing) must declare whole-vessel laden displacement so zero-payload hulls do not fall back to bare hull tare |
| `fuel_model` | no | integer 0 to 5 | `0`, meaning select by waytype | force law for the fuel charge |
| `water_resistance` | no | hundredths of a newton per m/s squared | `0`, meaning the old `air_resistance` fallback | quadratic hull coefficient for a displacement hull |
| `air_resistance` | no | hundredths of a newton per m/s squared | waytype default | standalone drag coefficient; land, air, hovercraft and non-displacement hull |
| `rolling_resistance` | no | ten-thousandths of a coefficient | waytype default | vehicle's own rolling coefficient; the way base is added separately |
| `fuel_per_km` | yes | thousandths of the fuel unit per km | `0` | water and air cruise burn at the reference condition; retired on land |
| `calibration_speed` | yes | km/h | `0` | legacy speed field; kept only where a water or air row states it |
| `cut_off_speed` | yes | km/h | `0` | retired |

`fuel_model` values: `1` land, `2` displacement hull, `3` non-displacement hull (linear speed
exponent), `4` aerodynamic lift, `5` lighter than air. The nine hovercraft (six diesel and three
turbine) take `3`; the four airship types take `5`.

**There is no derived auxiliary rate.** The engine charges a mode's measured
`aux_fuel_per_hour` and nothing else. The rates for every land, water and air mode are in
[fuel/auxiliary-rates-land](fuel/auxiliary-rates-land.md) and
[fuel/auxiliary-rates-water-air](fuel/auxiliary-rates-water-air.md). A mode with no
measurement carries 0; a value chosen to move a check is not a measurement and is not used.

## Water and air

Water and air keep `fuel_per_km` as the cruise burn at the object's `speed` and at
`fuel_ref_weight`. A displacement hull carries a `water_resistance` coefficient, scaled by
`(vessel displacement / fuel_ref_weight)^(2/3)` and by the square of speed (`convoy.cc`
`adverse_summary_t`). The engine computes **vessel displacement** as the live total weight of the
hull plus every vehicle coupled behind it up to the next displacement hull (including all cargo
holds). Two pakset consequences follow:

1. Every hull that carries cargo in separate `New/boats/holds/` modules — whether fuelled or
   sailing — must declare `fuel_ref_weight` equal to the whole vessel's laden displacement. A hull
   with zero payload of its own falls back to its own tare weight when `fuel_ref_weight` is omitted,
   which overstates drag whenever holds are loaded. `New/ai/validate_field_semantics.py` enforces
   this invariant.
2. Loaded ships experience higher hydrodynamic drag and higher work-based fuel consumption than
   empty ships, and reach lower equilibrium speeds where power-limited.

A hovercraft and a non-displacement hull carry `air_resistance`, unscaled by mass. Air carries
`air_resistance`, scaled by `live mass / fuel_ref_weight`, and adds one climb charge on the
transition to flight using the real `cruise_altitude_meters`; an airship takes no wing-lift climb
charge. Ships and aircraft pay no slope term. The aircraft taxi and ground burn is
`ground_fuel_km`, charged once at departure; it is not an hourly auxiliary.

## Units

`config/fuel.tab` stores, per traction type, one `year,value` series. The engine takes the value
for the current year with **no inflation index**, so the series are nominal prices. A stored value
is **192 × the price in decimal pence per unit of fuel**, so that one stored unit is one Simucent
(£0.00005208 on the revenue timescale). The `÷1000` divider in `simuconf.tab` therefore makes a
consumption figure read directly in:

| Traction | `fuel.tab` prices | consumption unit | example |
|---|---|---|---|
| steam | per kilogramme of coal | grammes per kWh (or per km) | Black 5 at 1,881 g/kWh |
| diesel, petrol, turbine | per litre | millilitres per kWh (or per km) | Class 66 at 289 mL/kWh |
| electric, battery, fuel cell | per kilowatt hour | watt-hours per kWh (or per km) | Class 390 at 1,316 Wh/kWh |

`config/fuel.tab` holds **net-of-tax** prices. Fuel duty is a separate additive series in
`config/prices.tab`, keyed `fuel_duty[engine,waytype]`, in the same unit; its default is zero.

**Check every figure against its neighbour.** Fuel cost per kilometre is
`consumption per km × fuel.tab value ÷ 1000` in Simucents. Fuel and `runningcost` — which is
maintenance only — should normally be within a factor of about three of each other. A figure thirty
times its neighbourhood is a unit error.

## Coverage

Every powered land mode carries `fuel_per_kwh` and a measured `aux_fuel_per_hour` unless it is
unfuelled bio traction. Every fuelled water object carries `fuel_per_km`, `fuel_ref_weight` and
either `water_resistance` or `air_resistance`; every aircraft carries `fuel_per_km`,
`fuel_ref_weight`, `air_resistance`, `ground_fuel_km` and, where published, a cruise altitude.
The counts, the classes and the exceptions are in
[fuel/pass-2026-12-04](fuel/pass-2026-12-04.md).

## Open questions

- The engine uses one measured `fuel_per_kwh` per mode. A load-dependent specific consumption
  would close the part-load checks for buses, steam locomotives and multiple units; the engine
  does not have one.
- No window shows a whole-consist estimate; the vehicle windows quote one vehicle's reference
  figure.
- The steam sheet's corrected power is about 20 per cent above the `.dat` power for 20 classes;
  whether to follow it is recorded in the pass document.
- Seventeen aircraft types publish no cruise altitude and keep the speed-derived fallback.
