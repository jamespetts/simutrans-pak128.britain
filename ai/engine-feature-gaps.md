---
status: draft
verified: New working tree, 2026-12-14 (replenishment Traction Type masks); simutrans-extended ex-15
  working tree, 2026-12-14 (`replenish_type` and building extended version 11); New ex-15 @ e01f6b504
  (cost-pass-2026-11-29) for the per-object depot price section; the time-based overhaul interval
  and the wear-ramp fields read 2026-11-30
---
# Engine feature gaps

**Covers:** the engine capabilities and `.dat` fields that the pakset needs but the 15.x engine does
not yet provide or consume: the maintenance, replenishment, depot-capacity, automatic-upgrade and
livery fields, the per-object depot price, and the outstanding work. Engine source:
`descriptor/vehicle_desc.h`, `descriptor/building_desc.h`, `descriptor/writer/vehicle_writer.cc` and
`descriptor/writer/building_writer.cc`.

Read this before starting pakset work on a 15.x engine feature, or when checking which `.dat` fields
a vehicle class or building still lacks. This document defines each field, its hard-coded default
when omitted, and the consequence. Most sections cover an omitted `.dat` field; the per-object depot
price section states the direct price route and the settings fallback. Current status and the
ordered work are in [pakset-roadmap](pakset-roadmap.md).

## How to use this document

Each section states the engine fields, the default that applies when the field is omitted, and the pakset decision that is still needed. A field that is omitted does not fail to load: the descriptor default takes effect, and the feature behaves as if the field had that default. The defaults are therefore part of the requirement, not an error path.

Derive current coverage from the `.dat` files with the check in [Checking coverage](#checking-coverage). Do not record the resulting file counts in this document; they change as the pakset is edited.

## Routine maintenance and overhauls

**Availability** is the percentage of its working life for which a vehicle is available for transport service rather than being maintained. The engine's denominator is **active service time**: the time a vehicle spends in a convoy in revenue service, excluding depot storage, layover, maintenance and overhaul. `vehicle_t::get_maintenance_duration()` returns `active_service_time × (100 − availability) / availability`, with availability clamped to 1-100, so the field is the share of active-service-plus-maintenance time spent in service. `[CODE simutrans-extended ex-15 working tree, 2026-11-30]` A fleet percentage of vehicles not under repair on a given date is a different quantity: it counts idle vehicles as available and therefore overstates the percentage. **Routine maintenance** is the periodic depot work derived from availability. **Overhaul** is the less frequent major work that resets the overhaul counters and returns availability to its starting value.

These fields drive `vehicle_t::is_maintenance_needed()`, `vehicle_t::get_availability()`, `vehicle_t::get_running_cost()`, `vehicle_t::get_maintenance_duration()` and `vehicle_t::overhaul()`. The cost fields are described in [vehicle-cost-model](vehicle-cost-model.md).

| Field | Type | Default when omitted | Effect |
|---|---|---|---|
| `maintenance_interval_km` | uint32 | 0 | 0 means use `maintenance_interval_months` from `config/simuconf.tab`. A non-zero value is the distance between routine maintenance visits. |
| `availability_decay_start_km` | uint32 | 0 | Distance after the last overhaul at which availability begins to fall and the running cost begins to rise. 0 starts the ramp at the last overhaul, so it covers the whole cycle; for a flat level set `minimum_availability` equal to `starting_availability`. |
| `max_distance_between_overhauls` | uint32 | 0 | Distance after the last overhaul at which an overhaul is due. 0 means no distance-based overhauls. |
| `max_months_between_overhauls` | uint16 | 0 | Game months after the last overhaul at which an overhaul is due, whether or not the vehicle is used. 0 means no time-based overhauls. The overhaul is due when either this or `max_distance_between_overhauls` is reached. |
| `starting_availability` | uint8 | 100 | Percentage availability when the vehicle is new. |
| `minimum_availability` | uint8 | 100 | Percentage availability at `max_distance_between_overhauls`. The engine returns `starting_availability` unchanged when this is at or above it. |
| `max_running_cost` | uint16 | 65535 sentinel | The reader replaces 65535 with `runningcost * 3`. This is the running cost at maximum wear. With the default `availability_decay_start_km` of 0 the ramp is active from the first kilometre, so the life-average charge is (1 + `max_running_cost`/`runningcost`) / 2 times the base. |
| `initial_overhaul_cost` | sint64 | The vehicle's base cost (`base_cost`) / 5 | Overhaul price before the escalation in `overhauls_before_max_cost`. |
| `max_overhaul_cost` | sint64 | `initial_overhaul_cost` | Overhaul price at and after `overhauls_before_max_cost`. |
| `overhauls_before_max_cost` | uint16 | 0 | Number of overhauls over which the price rises from `initial_overhaul_cost` to `max_overhaul_cost`. 0 means no rise. |
| `overhaul_month_tenths` | uint8 | 10, or a per-waytype default from `vehicle_writer.cc` | Overhaul duration in tenths of a game month. |
| `max_takeoffs` | uint32 | 0 | Aircraft only. Number of takeoffs between overhauls. 0 means no takeoff-based overhaul. |
| `availability_decay_start_takeoffs` | uint32 | 0 | Aircraft only. Number of takeoffs after which availability begins to fall. 0 means no takeoff-based decay. |

A vehicle that omits all of these keeps 100% availability, pays its base running cost and never needs an overhaul. The maintenance feature has no effect on it. The pakset decision is a per-class policy: the two availability endpoints, the distance range over which they apply, the running-cost range, and the overhaul visit duration and price.

`maintenance_interval_km` is independent of the overhaul fields. A vehicle can need routine maintenance on the yearly interval while never needing an overhaul.

### Time-based overhaul interval

**The field.** `max_months_between_overhauls` is a vehicle `uint16`, read from the `.dat` key of the
same name, default 0. Zero disables the months trigger. A non-zero value is the number of game
months between overhauls, counted from the last overhaul. The overhaul is due when either the
distance trigger or the months trigger is reached, whichever comes first.

**The clock.** `vehicle_t::get_months_since_last_overhaul()` returns `welt->get_current_month() -
overhaul_time` (zero when the current month is not later than `overhaul_time`). `overhaul_time` is
initialised to the current month in both `vehicle_t` constructors and is reset by
`vehicle_t::overhaul()`. `last_overhaul_month` is also serialised and updated by `overhaul()`, but
it is not the trigger clock. A new vehicle therefore counts its first interval from its build
month, not from month zero.

**Semantics.** `vehicle_t::is_overhaul_needed()` returns true when
`get_months_since_last_overhaul() > desc->get_max_months_between_overhauls()`.
`vehicle_t::is_overhaul_nearly_due(percentage)` uses the same comparison on a percentage basis, so
the depot warning and the "nearly due" display agree. `do_not_overhaul` continues to suppress the
event. `air_vehicle_t::is_overhaul_needed()` ORs `max_takeoffs` with the base check, so an aircraft
carrying both fields overhauls on whichever is reached first.

**Code locations.** `descriptor/vehicle_desc.h` (field and getter), `descriptor/reader/vehicle_reader.cc`
(reader, extended vehicle version 14), `descriptor/writer/vehicle_writer.cc` (writer, version 14),
`vehicle/vehicle.h` (`get_months_since_last_overhaul`), `vehicle/vehicle.cc` (`is_overhaul_needed`,
`is_overhaul_nearly_due`, the constructors and `overhaul()`). `[CODE simutrans-extended ex-15
working tree, 2026-11-30]`

**Pakset use.** Every paid overhauled vehicle carries `max_months_between_overhauls` set to its
major-overhaul calendar interval in game months alongside `max_distance_between_overhauls` in game
kilometres (`historical_km / 76.0917`), so lightly worked vehicles overhaul on calendar schedule
while heavily worked vehicles overhaul on distance (`[USER-DIRECTION:2026-12-13]`). Horses carry
breed- and duty-specific working lives (`42`–`96` months) with `max_distance_between_overhauls = 0`.
Aircraft carry heavy structural D-check or complete-airframe-overhaul calendar limits, distance
limits, and structural `max_takeoffs` limits. Zero-cost auxiliary sections (steam tenders,
unpowered Garratt sections, zero-cost articulated tram parts, and ship cargo holds) carry `0` so
the coupled paid vehicle owns the overhaul event. The fleet-wide applied values are recorded in
[cost-balancing/overhaul-redesign-pass-2026-12-14](cost-balancing/overhaul-redesign-pass-2026-12-14.md).

**Compatibility.** The key is appended after the version 13 cost tail, so the vehicle descriptor
gains extended version 14. An engine that predates the field loads the pak and ignores the trailing
`uint16`, so the time trigger is inert on that engine. An engine that reads version 14 applies the
trigger. The savegame layout does not change because `overhaul_time` and `last_overhaul_month` are
already serialised.

**Acceptance tests.**

- A horse with 84 months and no distance trigger overhauls in month 85, not before.
- A locomotive with 0 months and a distance trigger is unaffected.
- An aircraft with `max_takeoffs` and 0 months still overhauls on the takeoff count.
- An aircraft with both fields overhauls on whichever comes first.
- A vehicle with `do_not_overhaul` set does not overhaul on the months trigger.
- A new vehicle's first interval counts from its build month, not month 0.

**Migration.** A savegame written before `overhaul_time` existed initialises it from the serialised
value; the existing constructor sets it to the current month for a new vehicle. There is no separate
migration for the months trigger beyond that constructor initialisation.

## Range stops and replenishment

**Range** is the maximum distance a vehicle can travel before it must be replenished. **Remaining range** is `get_range()` minus `km_since_last_replenish`. **Replenishment** is refuelling or otherwise restoring the range. A **range stop** is a scheduled halt at which the convoy replenishes because it cannot reach a later replenishment facility within its remaining range. A **Traction Type** is one of the engine's power-source classes, `vehicle_desc_t::engine_t`: `steam`, `diesel`, `electric`, `bio`, `sail`, `fuel_cell`, `hydrogene`, `battery`, `petrol` or `turbine`.

These fields drive the range-stop runtime described in the Simutrans-Extended repository's `ai/ex-15/range-stops-replenishment.md`.

| Field | Object | Type | Default when omitted | Effect |
|---|---|---|---|---|
| `range` | vehicle | uint16 | 0 | Maximum distance in kilometres before the vehicle must be replenished. 0 means no range restriction. |
| `replenishment_seconds` | vehicle | uint32 | 60 | Time required to replenish the vehicle at a replenishment stop. 0 means no dwell; use it only where instant replenishment is intended. |
| `replenish_type[N]` | building | keyword list | empty | The Traction Types the building can replenish. `N` counts from 0 and the list ends at the first empty index. Each value is an `engine_t` name: `steam`, `diesel`, `electric`, `bio`, `sail`, `fuel_cell`, `hydrogene`, `battery`, `petrol` or `turbine`. An unknown name stops the compile with a fatal error. |
| `replenish_enable` | building | flag | 0 | The legacy form of the same field. 1 with no `replenish_type[N]` list sets every Traction Type bit; an explicit list takes precedence. |
| `waytype` | building | keyword | none | The building's waytype. A `type=extension` building without a waytype is a generic extension with `ignore_wt`; `ignore_wt` is the sentinel waytype for a building that is not tied to a transport mode, so it does not match a specific convoy waytype. |

The building stores the list as `building_desc_t::replenish_types`, a `uint16` with one bit per
`vehicle_desc_t::engine_t` (`1 << engine_type`). The facility query is waytype-matched and
Traction-Type-matched: a building counts only when its `get_finance_waytype()` equals the convoy's
waytype and its `get_replenish_types()` mask intersects the convoy's Traction Type mask. The
convoy's Traction Type mask is `vehicle_desc_t::get_traction_type()`, the union of the powered modes
of every vehicle in the consist. A zero mask never matches, so an explicit `replenish_type[N]` list
limits the facility to the named types. A `type=stop` or `type=extension` building needs the correct
`waytype=` (`track`, `road`, `air`, `water`, `tram_track`, `narrowgauge_track`, `maglev_track` or
`monorail_track`); an extension without a waytype has `ignore_wt` and matches no convoy.

`haltestelle_t::can_replenish()` scans every tile in the halt, so the facility is halt-wide: a replenishing building anywhere in the station serves every convoy of its waytype that calls there. An air apron in a station that also has a bus stop matches only air convoys; a bus replenishes there only when a road building in the same halt carries the facility.

A maintenance or overhaul visit resets the counter, so a depot is a replenishment point for that visit. Whether every depot departure resets it is an engine design question; do not assume that a stored convoy that never undergoes maintenance has been replenished. A halt replenishment facility is therefore needed only for range stops away from depots.

The range-stop design replenishes every vehicle in the convoy with `range > 0` when the distance to the next replenishment facility exceeds the convoy's limiting remaining range `[RECOLLECTION:2026-11-28]`. The limiting remaining range is the smallest remaining range among the vehicles with `range > 0`. A **replenishment point** is an unconditional depot entry or a halt with a matching replenishment facility. The dwell is the longest `replenishment_seconds()` among those vehicles. The pakset must therefore:

- set `range` on every vehicle that should be range-limited;
- set `replenishment_seconds` on those vehicles;
- provide aircraft and ship replenishment buildings at airports and ports;
- keep road and rail halt facilities to deliberate service stops, because road and rail refuelling is normally a depot operation;
- keep the spacing between replenishment points within the smallest range of the vehicles that serve the route.

Where a pakset places a replenishment facility is a realism decision. Road and rail refuelling is
normally a depot or garage operation, so a pakset that follows the normal practice keeps road and
rail station buildings without a facility; a convoy that needs to replenish visits a depot, which
costs time and discards the load. Aircraft and ship replenishment normally happens at the stand or
berth, so airports and ports carry the facility and passengers stay aboard. A road or rail halt
facility is a deliberate service stop; its cost is the `replenishment_seconds` dwell, and the
player chooses whether to use it. A replenishment facility does not force the payload off;
`discharge_payload` is the separate schedule flag for that.

The pakset sets these masks, in `New/stations/`:

| Building | `replenish_type[N]` | Basis |
|---|---|---|
| `BasicApron`, `JetwayApron` | `petrol`, `turbine` | Every aircraft in `New/air/` is petrol or turbine. |
| `OldGoodsHarbour`, `HarbourPassengerOld` | `bio`, `steam`, `diesel` | Horse and rowed craft, steam watercraft from 1812, diesel watercraft from 1905. |
| `ModernGoodsHarbour` | `diesel`, `steam`, `turbine` | Diesel watercraft are in service throughout the building's life, steam watercraft remain in service until 1975, and gas turbine hovercraft enter service in 1965. |
| `HarbourPassengerDeco` | `diesel`, `steam` | Steam watercraft remain in service until 1975; the harbour retires in 1949, before gas turbine hovercraft enter service in 1965. |
| `HarbourPassenger1950s` | `diesel`, `steam`, `turbine` | Steam watercraft remain in service until 1975; gas turbine hovercraft enter service in 1965. |
| `HarbourPassengerModern` | `diesel`, `turbine` | The last steam watercraft retires in 1975; gas turbine hovercraft are in service from 1965. |
| `StagingInn`, `LargeInn` | `bio` | The first steam road vehicle enters service in 1857, after the inn retires in 1844. |
| `OldPassengerQuay`, `ModernPassengerQuay`, `GoodsQuay` | `bio` | Horse and rowed craft rest at any quay; motor vessels take bunkers at a harbour. |

Each harbour mask covers the Traction Types of the watercraft available during that building's
life. The quays carry `bio` so the rowed `skiff-wherry` sections, which have no retirement date,
keep a replenishment facility in every era. `LargeInn` carries `waytype=road` so its facility
applies; an extension without a waytype has `ignore_wt` and matches no convoy.

The mask makes the building descriptor extended version 11. An engine built before version 11
rejects the pak at load, and makeobj must be built from the engine source that writes `replenish_type`.
`[CODE simutrans-extended ex-15 working tree, 2026-12-14]`

The measured replenishment times are in
[cost-balancing/wear-report-replenishment](cost-balancing/wear-report-replenishment.md). The pakset
sets `replenishment_seconds` on every vehicle with a non-zero range, using the class range-stop dwell
in [cost-balancing/range-replenishment-pass-2026-11-30](cost-balancing/range-replenishment-pass-2026-11-30.md).
The stage-coach horse takes the full rest of the same horse (5,400 seconds), because the engine
cannot exchange the tractive unit at a stop.

The 2026-11-30 range pass completes the coverage: every fuelled vehicle (steam, diesel, petrol,
turbine, battery and horse) carries a range derived from its fuel capacity and a dwell; sail,
electric and hydrogen carry neither. Ships use full-bunker endurance, replacing the 30-400 km
service intervals written before that date. The values are in
[cost-balancing/range-replenishment-pass-2026-11-30](cost-balancing/range-replenishment-pass-2026-11-30.md).

The engine has one `range` field per vehicle. Steam locomotives have a coal range; a separate water range is not modelled. The open question is recorded below.

## Depot maintenance capacity

`max_vehicles_under_maintenance` (building, uint16, default 4) is the maximum number of vehicles that a depot can maintain at once. The queue is per vehicle, not per convoy: a convoy leaves when every one of its vehicles has been released. The pakset decision is whether depot capacity should vary by depot size, era and waytype.

## Per-object depot price

A depot's `.dat` `cost` sets its construction price. The engine charges `desc->get_price()` when the
descriptor carries a price; `cost_depot_<waytype> × level` is the fallback for a depot that omits
`cost`. Four settings exist: `cost_depot_rail`, `cost_depot_road`, `cost_depot_ship` and
`cost_depot_air`. `tram_wt`, `narrowgauge_wt`, `maglev_wt` and `monorail_wt` take
`cost_depot_rail` in the fallback. `[CODE simutrans-extended ex-15 working tree, 2026-11-29]`

The depot's `cost` and `maintenance` are unscaled: depots are absent from
`hausbauer_t::modifiable_station_buildings`, so `building_desc_t::set_scale()` does not adjust them.
Depot maintenance is charged through the `.dat` `maintenance` field, unscaled at 0.00792622 GBP per
raw per month. `level` is the depot size. The measured depot rates and the applied values are in
[cost-balancing/dat-pass-2026-11-29](cost-balancing/dat-pass-2026-11-29.md) and
[cost-balancing/research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §4.

## Automatic upgrades

| Field | Type | Default when omitted | Effect |
|---|---|---|---|
| `auto_upgrade_index` | uint8 | 255 | Index into the vehicle's `upgrade[...]` list. 255 means no automatic upgrade. |
| `upgrade[...]` | list | empty | The vehicle types to which this vehicle can upgrade. |
| `upgrade_price` | sint64 | `cost` | Price charged when the vehicle is bought as an upgrade rather than as new stock. `upgrade_cost` is accepted as an alias. |

At an overhaul, a vehicle with `auto_upgrade_index` other than 255 and without the player-set `do_not_auto_upgrade` flag is replaced in place by the listed type and charged the upgrade price. Omission means the vehicle never upgrades automatically. The pakset decision is which classes upgraded in service and which upgrade type each one uses.

## Liveries

`livery_image_type` (vehicle, uint8, default 0) is the number of liveries. Livery schemes and their introduction and retirement dates are defined in the livery scheme data. An overhaul updates an owned vehicle to the latest available livery in the current scheme. The pakset requirement is that every vehicle whose appearance changed during its service life has the livery images and the matching scheme entries. The livery system is described in [liveries-and-special-colours](graphics/liveries-and-special-colours.md).

## Checking coverage

The check is a text search over the `.dat` files for the field name. For example, to list the vehicle files that set the maintenance distance:

```sh
rg -l '^maintenance_interval_km' New/trains New/bus New/air New/boats New/trams New/narrowgauge New/london-underground
```

The folder list must follow the current [repo-map](repo-map.md); some vehicle folders are not compiled into the pak. A file that sets the field for one section may contain several sections; search the section, not only the file.

For a building facility, search `New/stations/` for `replenish_type` and read the `type`, `waytype`
and mask in the same section.

## Open questions

- Does `starting_availability` include the scheduled overhaul? **Settled 2026-11-30: it does not.**
  The engine charges the overhaul separately through `overhaul_month_tenths`, so a fleet return that
  counts vehicles under overhaul in the availability downtime double-counts it. The convention is in
  [evidence-standards](evidence-standards.md) under "Overhaul double counting", with the works
  component each area nets and the three fleet measures that cannot be split. The applied values are
  in [dat-pass-2026-11-30](cost-balancing/dat-pass-2026-11-30.md).
- Should the engine model a separate water range for steam locomotives, in addition to the coal range? The engine has one `range` field; the pakset has coal-range figures but no water-range source.
- Should `replenishment_seconds` be a vehicle field, a facility field, or both? It is currently a vehicle field with a 60-second default.
- Should a replenishment building have to be on the tile the convoy serves, or does any tile in the halt count? The current proposal counts any tile in the halt that carries a matching building.
- Should automatic upgrades be configured for every class that had an in-service upgrade, or only where the upgrade changed the vehicle's capability enough to matter?
- Should depot maintenance capacity vary by depot, or is the default of 4 sufficient for every depot?
