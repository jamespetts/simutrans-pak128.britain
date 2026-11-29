---
status: draft
verified: New ex-15 @ 33a95dce1 plus working tree, 2026-11-29; simutrans-extended ex-15 @
  ebf26cfb9b for the per-object depot price section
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
price section covers a missing engine route for a field that already exists. Current status and the
ordered work are in [pakset-roadmap](pakset-roadmap.md).

## How to use this document

Each section states the engine fields, the default that applies when the field is omitted, and the pakset decision that is still needed. A field that is omitted does not fail to load: the descriptor default takes effect, and the feature behaves as if the field had that default. The defaults are therefore part of the requirement, not an error path.

Derive current coverage from the `.dat` files with the check in [Checking coverage](#checking-coverage). Do not record the resulting file counts in this document; they change as the pakset is edited.

## Routine maintenance and overhauls

**Availability** is the percentage of its working life for which a vehicle is available for transport service rather than being maintained. **Routine maintenance** is the periodic depot work derived from availability. **Overhaul** is the less frequent major work that resets the overhaul counters and returns availability to its starting value.

These fields drive `vehicle_t::is_maintenance_needed()`, `vehicle_t::get_availability()`, `vehicle_t::get_running_cost()`, `vehicle_t::get_maintenance_duration()` and `vehicle_t::overhaul()`. The cost fields are described in [vehicle-cost-model](vehicle-cost-model.md).

| Field | Type | Default when omitted | Effect |
|---|---|---|---|
| `maintenance_interval_km` | uint32 | 0 | 0 means use `maintenance_interval_months` from `config/simuconf.tab`. A non-zero value is the distance between routine maintenance visits. |
| `availability_decay_start_km` | uint32 | 0 | Distance after the last overhaul at which availability begins to fall and the running cost begins to rise. 0 means no decay. |
| `max_distance_between_overhauls` | uint32 | 0 | Distance after the last overhaul at which an overhaul is due. 0 means no overhauls. |
| `starting_availability` | uint8 | 100 | Percentage availability when the vehicle is new. |
| `minimum_availability` | uint8 | 100 | Percentage availability at `max_distance_between_overhauls`. |
| `max_running_cost` | uint16 | 65535 sentinel | The reader replaces 65535 with `runningcost * 3`. This is the running cost at maximum wear. |
| `initial_overhaul_cost` | sint64 | The vehicle's base cost (`base_cost`) / 5 | Overhaul price before the escalation in `overhauls_before_max_cost`. |
| `max_overhaul_cost` | sint64 | `initial_overhaul_cost` | Overhaul price at and after `overhauls_before_max_cost`. |
| `overhauls_before_max_cost` | uint16 | 0 | Number of overhauls over which the price rises from `initial_overhaul_cost` to `max_overhaul_cost`. 0 means no rise. |
| `overhaul_month_tenths` | uint8 | 10, or a per-waytype default from `vehicle_writer.cc` | Overhaul duration in tenths of a game month. |
| `max_takeoffs` | uint32 | 0 | Aircraft only. Number of takeoffs between overhauls. 0 means no takeoff-based overhaul. |
| `availability_decay_start_takeoffs` | uint32 | 0 | Aircraft only. Number of takeoffs after which availability begins to fall. 0 means no takeoff-based decay. |

A vehicle that omits all of these keeps 100% availability, pays its base running cost and never needs an overhaul. The maintenance feature has no effect on it. The pakset decision is a per-class policy: the two availability endpoints, the distance range over which they apply, the running-cost range, and the overhaul visit duration and price.

`maintenance_interval_km` is independent of the overhaul fields. A vehicle can need routine maintenance on the yearly interval while never needing an overhaul.

## Range stops and replenishment

**Range** is the maximum distance a vehicle can travel before it must be replenished. **Remaining range** is `get_range()` minus `km_since_last_replenish`. **Replenishment** is refuelling or otherwise restoring the range. A **range stop** is a scheduled halt at which the convoy replenishes because it cannot reach a later replenishment facility within its remaining range.

These fields drive the range-stop runtime described in the Simutrans-Extended repository's `ai/ex-15/range-stops-replenishment.md`.

| Field | Object | Type | Default when omitted | Effect |
|---|---|---|---|---|
| `range` | vehicle | uint16 | 0 | Maximum distance in kilometres before the vehicle must be replenished. 0 means no range restriction. |
| `replenishment_seconds` | vehicle | uint32 | 60 | Time required to replenish the vehicle at a replenishment stop. 0 means no dwell; use it only where instant replenishment is intended. |
| `replenish_enable` | building | flag | 0 | A halt containing a building with this flag is a replenishment facility. 0 means the building cannot replenish. |
| `waytype` | building | keyword | none | The building's waytype. A `type=extension` building without a waytype is a generic extension with `ignore_wt`; `ignore_wt` is the sentinel waytype for a building that is not tied to a transport mode, so it does not match a specific convoy waytype. |

The facility query is waytype-matched: a building counts only when its `get_finance_waytype()` equals the convoy's waytype `[RECOLLECTION:2026-11-28]`. A `type=stop` or `type=extension` building therefore needs the correct `waytype=` (`track`, `road`, `air`, `water`, `tram_track`, `narrowgauge_track`, `maglev_track` or `monorail_track`). A generic extension with no waytype does not count.

A maintenance or overhaul visit resets the counter, so a depot is a replenishment point for that visit. Whether every depot departure resets it is an engine design question; do not assume that a stored convoy that never undergoes maintenance has been replenished. A halt replenishment facility is therefore needed only for range stops away from depots.

The range-stop design replenishes every vehicle in the convoy with `range > 0` when the distance to the next replenishment facility exceeds the convoy's limiting remaining range `[RECOLLECTION:2026-11-28]`. The limiting remaining range is the smallest remaining range among the vehicles with `range > 0`. A **replenishment point** is an unconditional depot entry or a halt with a matching replenishment facility. The dwell is the longest `replenishment_seconds()` among those vehicles. The pakset must therefore:

- set `range` on every vehicle that should be range-limited;
- set `replenishment_seconds` on those vehicles;
- provide aircraft and ship replenishment buildings at airports and ports;
- keep road and rail halt facilities to deliberate service stops, because road and rail refuelling is normally a depot operation;
- keep the spacing between replenishment points within the smallest range of the vehicles that serve the route.

Where a pakset places `replenish_enable` is a realism decision. Road and rail refuelling is normally a depot or garage operation, so a pakset that follows the normal practice does not put the flag on road or rail station buildings; a convoy that needs to replenish visits a depot, which costs time and discards the load. Aircraft and ship replenishment normally happens at the stand or berth, so airports and ports carry the flag and passengers stay aboard. A road or rail halt facility is a deliberate service stop; its cost is the `replenishment_seconds` dwell, and the player chooses whether to use it. `replenish_enable` does not force the payload off; `discharge_payload` is the separate schedule flag for that.

The engine has one `range` field per vehicle. Steam locomotives have a coal range; a separate water range is not modelled. The open question is recorded below.

## Depot maintenance capacity

`max_vehicles_under_maintenance` (building, uint16, default 4) is the maximum number of vehicles that a depot can maintain at once. The queue is per vehicle, not per convoy: a convoy leaves when every one of its vehicles has been released. The pakset decision is whether depot capacity should vary by depot size, era and waytype.

## Per-object depot price

A depot cannot carry its own price in the `.dat`. Four settings exist: `cost_depot_rail`,
`cost_depot_road`, `cost_depot_ship` and `cost_depot_air`. `tram_wt`, `narrowgauge_wt`,
`maglev_wt` and `monorail_wt` all take `cost_depot_rail`. The charge is
`cost_depot_<waytype> × building_desc_t::get_level()`. `building_desc_t::get_price()` is never
consulted, so a depot's `.dat` `cost` field is dead.
`[CODE simutrans-extended ex-15 @ ebf26cfb9b]`

The pakset's depot `level` values are 1 to 16 and were set for an older engine in which `level` was
the depot price. They do not describe the building: a horse stable and a twelve-road steam shed
differ only by that number. `[CODE simutrans-extended ex-15 @ ebf26cfb9b]`

The effect is large: `cost_depot_rail` is 2,000 raw and the steam depot's level is 12, so the game
charges 24,000 raw, GBP95.11 at 1900, against a measured GBP3,000 for a four-road shed. The tram
depot is GBP47.56 against GBP9,560. The full table is in
[cost-balancing/research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §4.

### Proposed engine change

In the depot callers, take the price from the descriptor when it has one:

```cpp
const sint64 price = (desc->get_base_price() != PRICE_MAGIC)
    ? -desc->get_price()
    : settings.get_cost_depot_<waytype>() * desc->get_level();
```

`price` and `maintenance` already exist on every building descriptor, and
`building_reader.cc` already initialises `scaled_price` from `price` at read, so no `.pak` format
change is needed. With this, a depot can carry a measured price directly, and `level` can return to
being a size.

Note that `scaled_price` is not rescaled for depots (they are absent from
`hausbauer_t::modifiable_station_buildings`), so the descriptor price is charged unscaled, which is
the wanted behaviour: the same convention the depot `maintenance` field already uses.

### Interim treatment without the engine change

Set the four settings to the measured price per unit of size and set each depot's `level` to its
size, in one operation at the `.dat` pass. The proposed values are 189,245 rail, 47,185 road,
329,035 ship and 4,729,871 air raw. The required level per object is in the report's section 9.
Two limits remain: one setting cannot distinguish traction within a waytype, and the required level
is a price quotient rather than a measurement.

The proposed `.dat` pass and the settings are tracked in
[cost-balancing/handoff](../cost-balancing/handoff.md) under "Depots".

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

For a building facility, search `New/stations/` for `replenish_enable` and read the `type` and `waytype` in the same section.

## Open questions

- Should the engine model a separate water range for steam locomotives, in addition to the coal range? The engine has one `range` field; the pakset has coal-range figures but no water-range source.
- Should `replenishment_seconds` be a vehicle field, a facility field, or both? It is currently a vehicle field with a 60-second default.
- Should a replenishment building have to be on the tile the convoy serves, or does any tile in the halt count? The current proposal counts any tile in the halt that carries a matching building.
- Should a replenishment building with no waytype serve every waytype? The current proposal requires a waytype, so a generic extension does not count.
- Should automatic upgrades be configured for every class that had an in-service upgrade, or only where the upgrade changed the vehicle's capability enough to matter?
- Should depot maintenance capacity vary by depot, or is the default of 4 sufficient for every depot?
