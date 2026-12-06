---
status: draft
verified: engine ex-15 @ 95dcd9caa5 plus the working tree; New @ 2e423538d plus the working tree
---
# Engine one-force physics: pakset handoff

**Covers**: the pakset `.dat` fields and values affected by the engine one-force physics package,
the actions by mode, the field defaults and their consequences, and the remaining data and balance
gate. The engine design is the engine repository's `simutrans-extended-sources/ai/ex-15/one-force-design.md`;
this note is the pakset action list derived from it and from the checked-out engine.

## 1. Status

**2026-12-04: the pakset data pass is applied and the pak builds.** The engine
physics identity probe passes 2,316 checks with 0 failures and 82 not
applicable; `-generate_map` passes. The applied values, the 18 comparative
checks and the residuals are in [pass-2026-12-04](pass-2026-12-04.md). The
action list below is kept as the derivation record.

The engine side is implemented in the working tree and the physics identity
probe passes every engine check. The pakset values below are now written: the
191 water hull coefficients, the rail and road drag tables, the measured
auxiliary rates, the aircraft altitude, ground fuel and drag, and the fuel
densities. A fresh makeobj build no longer fails on the old
`fuel_per_kwh = 1` sentinel.

The engine model in one paragraph: one resistance force
`R = g * (fr_vehicle * m + way_base * m + grade * m + curve * m) + cf * v^2`; one live mass
`vehicle_t::sum_weight` including the per-mode consumable fuel mass; one charge
`fuel = specific consumption * positive work + auxiliary * time`, where a direct `fuel_per_kwh` uses
the rail work divided by `gear * power_output_ratio` and a reference `fuel_per_km` uses the rail
work directly; one active drag coefficient per vehicle; and one thrust law with the general per-mode
`power_output_ratio` and `force_output_ratio`. The remaining action is the `fuel_per_kwh`
output-boundary migration for land in section 3.3; the current land values were derived at the rail
boundary.
The specific consumption is a measured `fuel_per_kwh`, or a measured `fuel_per_km` converted through
the same force at the reference condition. There is no medium force and no charge-method selector.

## 2. Field rules and defaults

Every field named here is a `.dat` vehicle key unless the text says otherwise. The defaults are the
engine's hard-coded defaults; a field whose default is not the intended value must be written
explicitly, because the engine does not derive a physical value from a missing key.

| Field | Unit and default | Consequence of the default | Action |
|---|---|---|---|
| `fuel_per_kwh` | per mode; Wh, mL or g per engine or motor output kWh; default 0 | 0 with a non-zero `fuel_per_km` derives the consumption through the one force; 0 with neither charges nothing | Land modes keep their measured value at the output boundary. The charge divides the rail work by `gear * power_output_ratio`. Water and air must not carry the old `1` marker. |
| `fuel_per_km` | per mode; fuel units per km at the reference speed and mass; default 0 | 0 with a non-zero `fuel_per_kwh` uses the measured specific consumption | Water and air keep their measured cruise burn. Land modes should not also carry it. |
| both fuel forms | - | makeobj calls `dbg->fatal` when both are non-zero in one mode, naming the object, mode and engine type; the old `fuel_per_kwh = 1` is not exempt | Remove `fuel_per_kwh = 1` from every water and air object. The engine reads an already-compiled old pak through a compatibility path only. |
| `water_resistance` | vehicle; `uint32` hundredths of a newton per metre per second squared; default 0 | 0 on a displacement hull uses the old-pak fallback: the leading vessel's `air_resistance` (water default 25.0), load-invariant, not a physical hull coefficient | Write a coefficient for every displacement hull, excluding the `0.002 * weight` low-speed residual. It cannot coexist with a non-zero `air_resistance` on the same object. |
| `air_resistance` | vehicle; `uint16` hundredths; waytype defaults: water 25.0, air 1.00, road 0.15, track/tram/monorail 1.60, narrow gauge 1.20, maglev 1.45 | The waytype default is used. For a hovercraft the water default is not its on-cushion drag; for an aircraft the 1.00 default is a placeholder | Write the measured or derived value on every hovercraft, aircraft and land object. A displacement hull uses `water_resistance`, not this field. |
| `power_output_ratio` | per mode; percent, default 100, stored in 64ths | 100 means no change from the rated power | Set the propulsive or transmission efficiency where it differs; a propulsive efficiency is this field. |
| `force_output_ratio` | per mode; percent, default 100, stored in 64ths | 100 means the rated low-speed force | Set it where the low-speed force differs from the rated value; `gear` remains the legacy combined multiplier and should stay at 100 in a new pak. |
| `cruise_altitude_meters` or `cruise_altitude_feet` | vehicle; metres internally, default 0 | 0 uses the speed-derived visual level and the old visual-height climb | Write the published typical cruise altitude; the feet value converts exactly with the 1 m agreement rule. |
| `ground_fuel_km` | vehicle; tenths of a kilometre, default 0 | 0 charges no taxi or ground fuel | Write the air re-audit's non-flying distance: A320 33.1, 747-400 36.3; generally `0.12 * v * t_ground / 60`, 20 minutes for turbine and 12 for petrol. |
| `aux_fuel_per_hour` | per mode; fuel or energy per hour, default 0 | 0 books no auxiliary while moving or standing | Write a measured value for every vehicle that draws one. The derived steam, electric, tram, road, diesel and passenger defaults are removed. |
| `fuel_density[engine]` | `config/fuel.tab`; grammes per litre, default absent | A missing density gives a volume fuel zero modelled fuel mass; the charge quantity is unaffected, but the live mass does not fall | Write diesel 840, petrol 745 and turbine 800 g/L (and any other volume fuel the pakset uses). Steam is already a mass unit; electric, battery and fuel cell have no consumable mass. |
| `range` | per mode; km, default 0 | 0 means no finite tank: the mode carries no modelled fuel mass and the vehicle stays at tare plus cargo | Write a range for every consumable mode. The engine derives the tank capacity from `range * reference fuel per km`; the reverse direction is not implemented, so record in the target row whether the range or the capacity is the measured quantity. |

`simuconf.tab` model parameters, not `.dat` fields:

| Key | Default | Meaning |
|---|---:|---|
| `trailing_drag_percent_track`, `_road`, `_tram`, `_narrowgauge`, `_maglev`, `_monorail` | 20 | Share of each trailing vehicle's standalone drag added to the consist. Water is fixed at 100. |
| `water_bollard_pull_factor_percent` | 200 | Default bollard pull as a percentage of the design-speed thrust for a propeller vessel with no `tractive_effort`. Supply measured `tractive_effort` so this is not used. |
| `fuel_reserve_percent` | 5 | Contingency and alternate reserve as a percentage of the trip fuel. |
| `fuel_reserve_minutes` | 30 | Final reserve time at the reserve speed. |
| `fuel_reserve_speed_kmh` | 0 | Reserve speed; 0 uses the mode's design speed. |

## 3. Actions by mode

### 3.1 Water

1. Remove `fuel_per_kwh = 1` from the 123 fuelled water objects. Keep the measured `fuel_per_km`.
   The old compiled pak still loads, but a new makeobj build rejects the pair.
2. Write `water_resistance` for every displacement hull. Derive it from the measured reference burn
   or the hull model at the reference condition, excluding the `0.002 * weight` residual that the
   vehicle rolling and way base already provide. Record the derivation and source in the target row.
   No water object currently has the key.
3. Hovercraft: write `air_resistance` as the on-cushion drag and set `fuel_model = 3` on the three
   diesel hovercraft (`SR-N4-Mountbatten-Mk1`, `SR-N4-Mountbatten-Mk3`, `SR-N6-Winchester`). The six
   petrol hovercraft are already on law 3 but have no measured drag. A hovercraft uses the
   constant-force law, no displacement scaling and no propeller curve.
4. Write measured bollard pull as `tractive_effort` for the 123 mechanical vessels. Write a nominal
   constant force for the 33 powered sail and bio objects that have none. `BoatHorsesSingle`'s 30 kN
   is a game device; record it as a model parameter, not a measured bollard pull. The engine uses the
   200 per cent default only when no force is written; that default is a model parameter.
5. Write `power_output_ratio` and `force_output_ratio` for propulsive efficiency, paddle installations
   and any measured low-speed force difference. `gear` stays the legacy combined multiplier.
6. Correct the coded speed and power data against the documented values:
   `MVBalmoral` 35 km/h against a documented 31.5 (the 1949 machinery rating is still open);
   `PSComet` 15 against about 9.3; `SeineNetterSteam` 25 against about 17.6; `TSSKingEdward`
   1,827 kW against the documented 3,500 ihp / 2,611 kW. The probe's only failure is `PSComet`;
   the other rows are hidden by the current 25.0 fallback.
7. Write measured `aux_fuel_per_hour` for each vessel. The water `alpha` share and the passenger
   hotel term are removed; the auxiliary is a time-based per-mode rate.
8. Write the waterline length in the target row for the Froude data check. It is not an engine field;
   `length` is the graphics and depot footprint and cannot be used. A displacement hull with
   `Fr` above about 0.45 at its design speed is at or beyond the hull-speed range.
9. Record whether `range` or the tank capacity is the measured quantity for each class. The engine
   currently assumes `range` is primary and derives the capacity.

### 3.2 Air

1. Remove `fuel_per_kwh = 1` from the 230 air objects. Keep the measured `fuel_per_km`.
2. Recompute every `fuel_per_km` for the real climb:
   `q = b * 1250 * D / (D + K + T)`, with `K` from the physical cruise altitude and `T` the
   non-flying term. The expected changes are A320 about -5.7 per cent (3,778 to 3,566),
   737-800 about -10.7 (4,186 to 3,739), ATR 42-500 about -10.5 (1,523 to 1,363), 747-400 about
   -1.1 (13,793 to 13,647). With the stored values the engine charges 1.0594 of the A320 published
   sector and 1.0107 of the 747.
3. Write `cruise_altitude_meters` or `cruise_altitude_feet` for every aircraft. Use the published
   typical cruise altitude, not the service ceiling; record which. The engine uses 11,000 m in the
   current probe; the cruise-altitude note lists 11,300 m for the A320 and 10,700 m for the 747.
4. Write `ground_fuel_km`: A320 33.1, 747-400 36.3, generally `0.12 * v * t_ground / 60` with
   20 minutes for turbine and 12 for petrol. The engine charges it once at departure, with the live
   mass ratio.
5. Write a measured `air_resistance` for the 187 objects on the 1.00 default; the 43 declared values
   also need a physical pass. The engine's air drag is `air_resistance * m / fuel_ref_weight`, a
   linear mass approximation; the field is the zero-lift drag at the reference mass.
6. Write `aux_fuel_per_hour` for the parked APU and hotel load only. It must exclude taxi fuel,
   because the taxi and ground burn is `ground_fuel_km`; otherwise the two double-count.
7. Restate gate 18 on the 747-400's 11,000 km reference sector, or give it an 8,000 km anchor. The
   stored `fuel_per_km` and `fuel_ref_weight = 269 t` are the 11,000 km reference; the gate's
   8,000 km sector is a different mid-mission mass.
8. Write `fuel_density[turbine]` (800 g/L) and the other volume fuels in `config/fuel.tab`.

### 3.3 Land

1. Land modes keep their measured `fuel_per_kwh`. It is per engine or motor output kWh, not per rail
   kWh; the charge divides the rail work by `gear * power_output_ratio`. Convert the current values
   from the rail boundary by multiplying by the transmission factor: diesel 282 mL per rail kWh at
   0.85 becomes 239.5 mL per engine kWh; electric 1,316 Wh per rail kWh at 0.80 becomes 1,053 Wh per
   motor kWh. The same factor must be used by the movement and the charge. The pakset applies the
   migration after the in-game acceleration and fuel tests. Do not add a `fuel_per_km` reference to
   the same mode: makeobj rejects both, and the engine uses one measured form.
2. Convert the road drag table from increments to standalone drag values before the new engine's
   trailing-drag rule is used: semi-trailer 61 to about 306, 13-14 m semi-trailer 70 to about 352,
   1955 semi-trailer 80 to about 398, Eagle trailer 86 to about 429, drawbar trailer 116 to about
   582, pre-1930 drawbar trailer 98 to about 490, mechanical-horse trailer 67 to about 337,
   articulated-bus rear section 61 to about 306. The values are in [road-air-drag](road-air-drag.md).
3. Derive a physical rail drag table for every locomotive, multiple-unit car and coach that can lead
   or trail. The 60 objects that carry `air_resistance` hold 1.05 to 1.40 and the rest take the 1.60
   waytype default; those are movement tuning values, not measured drag areas.
4. Supply the missing semi-trailer rolling data. 648 of 704 road objects declare
   `rolling_resistance`; the semi-trailers take the 0.009 cross-ply default although they run on
   radial tyres. The vehicle rolling coefficient is the vehicle's own; the way base is additive and
   is not part of it.
5. Write measured `aux_fuel_per_hour` for all stock. The engine no longer derives a steam, electric,
   tram, road, diesel or passenger default. Only six steam trams currently declare a measured rate.
6. Write `fuel_density` for diesel, petrol and bio, and `range` for every consumable land mode.
   `range = 0` means no finite tank and no modelled fuel mass.

## 4. Test state and gate

The engine probe runs 132 scenarios and 2,398 checks: 2,316 pass, 0 fail, 82 not applicable. The
`PSComet` coded speed was corrected in the pakset pass. The not-applicable checks are the electric
or battery modes with no consumable mass and the formations without a regenerative brake or a
measured auxiliary. The probe is the identity gate, not the balance gate.

After the data are written, run the eighteen comparative checks in
[gate4-comparative-checks](gate4-comparative-checks.md) and the twenty-five deployment shares in
[deployment-fuel-shares](deployment-fuel-shares.md). A failure is traced to a data error, a unit or
aggregation error or a model gap; it is not waived and no measured value is changed to make a check
pass.

Build the pakset with `MAKEOBJ_VERSION` 60.27 and vehicle pak extended version 20. The engine reader
accepts versions 18, 19 and 20; a version 18 pak loads with the new fields at their defaults. The
2026-12-04 pass removed the `fuel_per_kwh = 1` sentinel, so a fresh build of the current pakset
succeeds; makeobj still rejects any new mode that states both fuel forms.

## 5. Evidence and model parameters

The absolute rule in `AGENTS.md` applies: a measured field takes a measured or published value and
records its source. A derived or estimated value is a model parameter, named and documented, not
written into a measurement field. The fields that are model parameters in this package are the
output ratios, the propulsive efficiency, the bollard-pull default, the trailing-drag percentages,
the reserve percentages and times, the air climb-recovery factor, the class lift-to-drag ratio, and
the ground-fuel distance where it is not a measured sector term. Record each in the target row as a
model parameter with its basis.

## 6. Open questions

- What was `MVBalmoral`'s original 1949 machinery rating? The 2003 Grenaa engines are 1,180 kW; the
  original rating is the datum for the object's 1949-1968 service life.
- What is the documented maximum speed of the 95 t steam seiner `SeineNetterSteam`? The 9.5 kn in
  the water study is a type value, not a measurement.
- What is the true ihp/nhp ratio for the 1899 `PSWaverley2` compound diagonal engine, and the wetted
  surface of a fine paddle hull?
- Which speed should a ship object carry: service or maximum? The pakset convention is maximum, but
  the fuel figures were derived at the coded speed.
- Should the three diesel hovercraft take `fuel_model = 3` and measured on-cushion `air_resistance`?
- What is the bollard pull of each powered vessel? Only the horse boat records a force, and its
  30 kN is a game device.
- How should sail thrust be modelled: a nominal constant force per object (the current engine
  route), or a wind distribution? The 33 sail and bio objects currently lack a nominal force.
- For which classes is `range` the measured endurance and for which is the tank capacity the
  measured quantity?
- Are the air `ground_fuel_km` and the parked `aux_fuel_per_hour` separated correctly for every
  type, and is the 747-400 gate restated on its 11,000 km reference sector?
