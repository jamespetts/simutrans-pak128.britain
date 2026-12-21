---
status: draft
verified: New working tree, 2026-12-21 (indexed payload writer rule recorded); simutrans-extended working tree, 2026-12-21 (vehicle_writer.cc payload scan)
---
# Vehicle fields

**Covers**: what every `Obj=vehicle` `.dat` field does, and what happens if it is omitted.
Reference for all vehicle editing; keyed from [vehicle](vehicle.md). Engine semantics come
from Simutrans-Extended master at `d09e920` unless stated otherwise.

The general rule is a hard-coded default in makeobj: absent keys are read as empty or via
`obj.get_int(key, DEFAULT)`. Notable consequences of omission are called out per field below.

## Identity and dates

- `name` is the savegame identity of the vehicle; renames need a `compat.tab` entry (see
  [pakset-compatibility](../pakset-compatibility.md)). If omitted it is empty, which is not a
  compile error but makes the object unusable: every nameless vehicle shares one key and
  overwrites the others, and lookup by name fails. Treat it as required.
  `[CODE simutrans-extended master @ d09e920]`
- `copyright` is the authorship credit. If omitted it is empty.
  `[CODE simutrans-extended master @ d09e920]`
- `intro_year` and `intro_month` open availability for new purchase. If omitted they default
  to the engine's 1492 introduction in month 1.
  `[CODE simutrans-extended master @ d09e920]`
- `retire_year` and `retire_month` close new availability: retirement ends production only,
  the engine's retired check meaning "no longer in production". Existing vehicles keep
  running, and upgrades to a retired type stop being offered. If omitted they default to the
  engine's 2999 retirement in month 1.
  - **Retire-date policy (2026-12-02, clarified 2026-12-08).** A vehicle's retire date is its actual
    out-of-production date (the end of its new-build deliveries) unless that would leave the
    pakset with a multi-year gap where a particular type of vehicle is absent from new purchase, in
    which case the retire date extends to a random one to four months after the replacement class
    becomes available (the replacement's `intro` date). The offset is drawn per class so replacement
    handovers do not all fall in one month; the draw and the replacement link are recorded in the
    class's `.dat` comment. Where there is no obvious replacement for an active vehicle type, the
    class carries no retire date until a replacement is added, and the rule is then applied.
    Shunting is abstracted in the game, so trip-freight classes such as `BR-Class09` are retired at
    production end without creating a shunting gap; a donor retiring before a later upgrade
    conversion introduces is also not a gap.
    `[USER-DIRECTION:2026-12-02; USER-DIRECTION:2026-12-08]`
  `[CODE simutrans-extended master @ d09e920]`
- The timeline must be on for dates to apply; this pakset runs `use_timeline = 3` from
  `starting_year = 1750`. `[CODE New master @ f8859c42d]`

## Economics

- `cost` is the purchase price; if omitted it is 0.
  `[CODE simutrans-extended master @ d09e920]`
- `runningcost` is the per-kilometre cost; if omitted it is 0.
  `[CODE simutrans-extended master @ d09e920]`
- `fixed_cost` is the monthly cost. `fixed_maintenance` is the original Extended name and is
  still read; if both are omitted the value is 0.
  `[CODE simutrans-extended master @ d09e920]`
- `battery_round_trip_efficiency` is the battery round-trip efficiency as an integer
  percentage (85 = 85 percent), used only by `engine_type=battery` vehicles. Battery
  traction has no entry of its own in `config/fuel.tab` (see [balancing](../balancing.md)):
  the engine prices its energy from the electricity entry (`fuel[electric]`) of that file
  divided by this efficiency, because electricity is bought from the grid and a proportion
  of it is lost in charging and discharging the battery. If omitted it is 85, the average
  of 2020s-dated values: 85 percent (NREL Annual Technology Baseline 2023 and 2024
  utility-scale battery storage assumptions, from Cole & Karmakar 2023); 84 percent
  (computed from EIA 2022 United States utility-scale battery fleet data: gross generation
  2,913,805 MWh against 539,294 MWh of charging electricity and own loads, published 2023);
  86 percent (measured round-trip efficiency of a 3.0Ah NMC 18650 cell at a 0.2C charge
  rate; Bobanac, Basic & Pandzic, IEEE EUROCON 2021); (85 + 85 + 84 + 86) / 4 = 85. A value
  of 0 falls back to the unscaled electricity cost.
  `[CODE simutrans-extended ex-15, uncommitted working tree @ 2026-09-20]`
- For how these values are calibrated, see [balancing](../balancing.md).

## Physics and running

- `speed` is the maximum speed in km/h; if omitted it is 0, and a zero-speed vehicle is not
  rejected by makeobj. `[CODE simutrans-extended master @ d09e920]`
- `power` is the **published rated power** of the traction equipment: the motor rating for an electric vehicle, the engine rating for a diesel, petrol or gas vehicle, and the measured drawbar/rail figure for steam. If omitted it is 0.
  `gear` is the **transmission-loss model parameter**, in per cent, default 100. The `.dat` value is a percentage; makeobj converts it to the binary 64ths field (`value * 64 / 100`). The effective power at the rail or wheel is `power × gear / 100` (and `power_output_ratio`, if used). The effective figure must match the published at-rail/at-wheel figure. Steam is measured at the rail and uses `gear=100`. Do not alter a published `power` value to compensate for a gear error; correct the gear.
  `[CODE simutrans-extended master @ d09e920; USER-DIRECTION:2026-12-04]`
- `fuel_per_kwh` is the specific fuel or energy consumption per **engine or motor output kWh**, in the mode's own fuel unit. The engine divides the rail or wheel work by `gear × power_output_ratio` before multiplying by this value, so the factor is the same one the movement model uses for effective power. A mode whose published power is already at the rail or wheel uses `gear=100` and `power_output_ratio=100` and states its value per rail or wheel kWh. A mode whose published power is the engine or motor rating uses the real transmission loss, or the documented service calibration where that value reproduces the measured acceleration. If omitted it is 0, and the mode charges no traction fuel unless it states a `fuel_per_km` reference. The rule and the diesel arithmetic are in [verification-protocol](../verification-protocol.md) section 4.2.
  `[CODE simutrans-extended ex-15 working tree @ 95dcd9caa5; USER-DIRECTION:2026-12-04]`
- `tractive_effort` is starting tractive effort in kN; if omitted it is 0.
  `[CODE simutrans-extended master @ d09e920]`
- `brake_force` is vehicle braking force in kN, meaning the force stopping the vehicle, not
  the force of the brakes on the wheels. If omitted it is `BRAKE_FORCE_UNKNOWN` (65535), which
  the engine treats as unknown rather than zero; a value of 0 means an unbraked vehicle.
  `[CODE simutrans-extended master @ d09e920]`
- An unknown `brake_force` is not treated as zero: `potential_convoy_t::get_brake_summary`
  substitutes a force derived from the vehicle's weight, about half the weight in kilogrammes
  expressed in newtons. A vehicle that is meant to brake must therefore still declare a value,
  or its braking will silently follow that fallback rather than the pakset's convention.
  `[CODE simutrans-extended ex-15]`
- Pakset convention for continuous-braked carriages: about 0.42 kN per tonne, rounded to a whole
  number and never below the unfitted counterpart. The fitted four-wheel carriage of 9.6 t uses 4,
  the fitted suburban carriage of 10 t uses 4, and the same ratio reproduces the hand-brake brake
  vans already in the data (7.2 t at 3, 17.5 t at 7). Every fitted carriage in `New/` now declares
  a value; before 2026-11-23 seventeen of them omitted the field and fell back to the weight
  estimate. `[CODE New ex-15 working tree, 2026-11-23]`
- `weight` is in kilogrammes; if omitted it is 0.
  `[CODE simutrans-extended master @ d09e920]`
- `axles` counts the vehicle's axles; it is not stored directly. If omitted it is 1 for water
  and maglev, otherwise 2. `[CODE simutrans-extended master @ d09e920]`
- `axle_load` is the load of the heaviest axle, used in routing against each way's limit. If
  omitted it is computed as `weight / axles` in tonnes.
  `[CODE simutrans-extended master @ d09e920]`
- `length` is in carunits, of which there are 16 to a tile: 8 is half a tile and 4 a quarter.
  If omitted it is 8. One carunit is 1.875 m at the pak's graphics scale (30 m per tile); the
  value, however, must cover the drawn sprite rather than the real body, because the field
  spaces the images. Derivation and method: [road-vehicle-lengths](road-vehicle-lengths.md).
  `[CODE simutrans-extended master @ d09e920]` `[CODE New master @ fc87c0424]`
- `waytype` selects the way system: `track`, `road`, `tram_track`, `water`, `air`,
  `narrowgauge_track`, `maglev_track`. It is required: if omitted, makeobj aborts with an
  invalid-waytype error. `[CODE simutrans-extended master @ d09e920]`
- `engine_type` selects traction: steam, diesel, electric, bio, sail, fuel_cell, hydrogene,
  battery, petrol or turbine. If omitted it is "unknown", except that an `electrified_track`
  waytype forces electric. `[CODE simutrans-extended master @ d09e920]`
- `freight` names the good carried, as defined in `New/goods/goods-128.dat` (see
  [goods](good.md)). If omitted it is the special `None` good.
  `[CODE simutrans-extended master @ d09e920]`
- `air_resistance` and `rolling_resistance` are the drag coefficients in physics
  calculations. If omitted they default per waytype: air resistance 1.6 track/tram/monorail,
  1.2 narrow gauge, 25 water, 1.45 maglev, 1.0 air, 0.15 road; rolling resistance 0.0015
  track/monorail, 0.006 tram, 0.0017 narrow gauge, 0.001 air and water, 0.0013 maglev, 0.009
  road. `[CODE simutrans-extended master @ d09e920]`
- `range` is the maximum kilometres between stops, used by aircraft and some road vehicles;
  if omitted it is 0 (no limit). `minimum_runway_length` gates aircraft by airfield size; if
  omitted it is 0. `[CODE simutrans-extended master @ d09e920]`
- `fuel_per_km`, `calibration_speed` and `cut_off_speed` make the engine charge fuel on top of the
  maintenance in `runningcost`. `fuel_per_km` is the fuel consumed per kilometre in thousandths of
  the fuel unit — grammes of coal, millilitres of liquid fuel or watt-hours of electricity — and
  `calibration_speed` is the speed it was measured at. If either is omitted it is 0, and a fuel figure
  with no calibration speed charges nothing. Full model and the researched figures:
  [fuel-consumption](../fuel-consumption.md).
- `way_wear_factor` is the wear the vehicle inflicts on ways, in standard 8-tonne axle loads
  times 10,000, applied on every tile traversed. If omitted it is left uninitialised and the
  engine computes it from waytype, axle load, weight and steam hammer-blow during scaling.
  `[CODE simutrans-extended master @ d09e920]`
- `is_tall` marks vehicles barred from restricted-height bridges: routing treats
  height-restricted tiles as land for tall convoys. If omitted it is not set, so the vehicle
  is not treated as tall. `[CODE simutrans-extended master @ d09e920]`
- `is_tilting` marks tilting trains, which take corners at higher speeds. If omitted it is
  false. `[CODE simutrans-extended master @ d09e920]`
- `override_way_speed` frees the vehicle from the underlying way's speed limit, intended for
  fly boats. If omitted it is false. `[CODE simutrans-extended master @ d09e920]`
- `is_sidewalker` matches no code in Extended master or its makeobj writer, so it has no
  effect whether present or omitted. It is present in `New/bus/man_on_bicycle.dat` and
  `New/bus/post-boy.dat`. `[CODE simutrans-extended master @ d09e920]`
  `[CODE New master @ f8859c42d]`

## Capacity, comfort and loading

- `payload[i]` is capacity per accommodation class index (`payload` when unindexed; default 0).
  The writer reads the indexed keys consecutively from index 0 and stops at the first absent
  index. When `payload[0]` is absent it uses the unindexed `payload` key (default 0) and ignores
  higher indices. A section containing only `payload[3]=9` therefore compiles without a
  diagnostic and carries no passengers. Declare every lower index, including explicit zeros,
  before the class that carries capacity: `payload[0]=0`, `payload[1]=0`, `payload[2]=0`,
  `payload[3]=9`.
  `[CODE simutrans-extended ex-15, descriptor/writer/vehicle_writer.cc]`
  Passenger comfort per class index is declared directly in journey minutes via
  `maximum_comfortable_journey_minutes[i]` and `maximum_tolerable_journey_minutes[i]` (or their
  unindexed / `_tenths` forms; `uint16` tenths of a minute up to `6,553` min;
  [comfort-calibration](../comfort-calibration.md), [player-vehicles](../comfort/player-vehicles.md)).
  Legacy `comfort` and `comfort[i]` keys are an inactive engine fallback and are prohibited for new
  vehicles and comfort edits in Pak128.Britain-Ex (`[USER-DIRECTION:2026-12-14]`).
  `[CODE simutrans-extended ex-15, descriptor/writer/vehicle_writer.cc, descriptor/vehicle_desc.cc]`
- `overcrowded_capacity` is standing capacity; if omitted it is 0.
  `[CODE simutrans-extended master @ d09e920]`
- `mixed_load_prohibition` forbids mixing another good in the same car; if omitted it is
  false. `[CODE simutrans-extended master @ d09e920]`
- `catering_level` is 0 for no catering, higher for better catering; see
  [class](../class.md). If omitted it is 0.
  `[CODE simutrans-extended master @ d09e920]`
- `min_loading_time` and `max_loading_time` bound loading time with few versus full
  boardings, in seconds. If omitted they are the sentinel 65535, and the vehicle reverts to
  the old tick-based default by waytype: 2000 road and tram, 4000 rail, narrow gauge,
  monorail and maglev, 20000 water, 30000 air.
  `[CODE simutrans-extended master @ d09e920]`

## Operation, cabs and upgrades

- `bidirectional`, `can_lead_from_rear`, `has_front_cab` and `has_rear_cab` feed the
  coupling placement flags; see [coupling-constraints](coupling-constraints.md). If
  `has_front_cab` and `has_rear_cab` are omitted, they are the sentinel 255 meaning "auto",
  and the placement flags are derived from `bidirectional`, `power` and the constraint lists.
  Setting a cab key to 0 suppresses the derived head flag on that end and disables the
  corresponding automatic rule. `[CODE simutrans-extended master @ d09e920]`
- `sound` names the running sound; -1 means none. If omitted it is no-sound.
  `[CODE simutrans-extended master @ d09e920]`
- `smoke` names the exhaust smoke object shown while running; if omitted there is none.
  `[CODE simutrans-extended master @ d09e920]`
- `upgrade[i]` names successor vehicle types. If omitted there is no upgrade target.
  `upgrade_price` is the upgrade cost; `upgrade_cost`, where present, overrides it. If both
  are omitted the upgrade price equals `cost`. `available_only_as_upgrade` blocks new
  purchase, leaving the type obtainable only by upgrading; if omitted it is false.
  The variant key `available_as_upgrade_only`, formerly used in
  `New/trains/gwr-aberdare-superheated.dat` and `New/trains/br-cl69.dat`, is not read by
  makeobj and has no effect; both files were corrected to the canonical key on 2026-12-02
  after a user report that an upgrade-only locomotive was still purchasable as new.
  `[CODE simutrans-extended master @ d09e920]` `[CODE New master @ f8859c42d]`
- `consist_staff[N]` declares staff of type `N` whom a consist needs once, at the largest
  number any one of its vehicles declares, in whole persons. It writes a separate map from
  `staff[N]` and `staff_hundredths[N]`, so a vehicle that declares the same type in both
  maps is charged for both. If omitted, the vehicle declares no per-consist staff. The guard
  of a continuously braked vehicle is declared `consist_staff[2]=1`; the guard of a vehicle
  without a continuous brake stays in `staff[2]`. Counting rule and display:
  [coupling/engine-mechanics](../coupling/engine-mechanics.md#per-consist-staff);
  [staff-wages/crew-complements](../staff-wages/crew-complements.md).

## Obsolescence

- `increase_maintenance_after_years` is the number of years after retirement at which
  maintenance begins to rise; if omitted it is 0, meaning use the `simuconf.tab` default for
  the waytype. `increase_maintenance_by_percent` is the size of the eventual increase; if
  omitted it is 0. `years_before_maintenance_max_reached` is the number of years over which
  the rise reaches its maximum; if omitted it is 0.
  `[CODE simutrans-extended master @ d09e920]`

## Constraints, liveries and images

- `Constraint[Prev][i]` and `Constraint[Next][i]` name coupling partners, with the special
  values `none` and `any`; if all are omitted the end is free and the placement flags are
  derived as described above. Full rules: [coupling-constraints](coupling-constraints.md).
- `coupling_constraint_provides[face][N]`, `coupling_constraint_requires[face][N]` and
  `coupling_constraint_requires_any[face][N]` set the coupling categories of one face:
  `face` is `front` (the `Constraint[Prev]` side) or `rear` (the `Constraint[Next]` side),
  `N` is a slot number from 0 to 15, and the value is the category number from 0 to 15. A
  value of 16 or more is reported by makeobj and ignored. If a mask has no key it is empty,
  and a face that provides nothing is refused by any neighbour that requires a category. The
  engine applies the categories on a face without a partner list; a face with a partner list
  still shows them and offers them to its neighbour. The seventeen categories and the rule each
  role declares: [coupling/categories](../coupling/categories.md); the engine rule and the
  defaults: [coupling/engine-mechanics](../coupling/engine-mechanics.md#the-dat-keys).
- `way_constraint_permissive[i]` and `way_constraint_prohibitive[i]` set way access bits; if
  omitted they are ignored (the writer's sentinel of 255 is out of range), so no constraint
  is set. Full rules: [way-constraints](way-constraints.md).
- `liverytype[i]` names liveries; if no `EmptyImage` livery index is present no livery types
  are required, but once any `EmptyImage[dir][livery]` exists, every `liverytype[i]` up to the
  livery count is mandatory and makeobj aborts if one is missing.
  `[CODE simutrans-extended master @ d09e920]`
- `EmptyImage[dir]` (and `[dir][livery]`) supplies the empty/base images. If omitted there
  are none and the vehicle has no sprite. `FreightImage[...]` supplies loaded images; if
  omitted there are none and the base image is used. `FreightImageType[i]` names the goods
  shown; it is required once loaded images exist. See
  [liveries-and-special-colours](../graphics/liveries-and-special-colours.md) and
  [image-layout](../graphics/image-layout.md).
  `[CODE simutrans-extended master @ d09e920]`

## Open questions

- What historical sources calibrate `brake_force` values? None located: thread 8087 covers
  only the braking-distance formula, and `.dat` comments cross-reference other vehicles
  (for example Class 331 reuses Class 195 brakes).
- Should `New/ai/validate_field_semantics.py` reject an indexed `payload[n]` key when any
  lower index is absent? The writer silently treats the vehicle as having zero capacity.
