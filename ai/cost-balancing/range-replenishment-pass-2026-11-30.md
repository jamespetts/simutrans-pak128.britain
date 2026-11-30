---
status: draft
verified: none
---
# Range and replenishment pass, 2026-11-30

**Covers**: the `.dat` values this pass writes for `range` and `replenishment_seconds` on every
fuelled vehicle, the class tables behind them, the replacement of the legacy ship service intervals
with full-bunker endurance, the steam-tram dwell correction, and the exclusions.

**Terms.** **Range** is the maximum distance a vehicle may run between replenishment stops; the
field register defines it as the distance on one full load of the vehicle's own fuel at the
calibrated service consumption. **Full-bunker endurance** is that full-load distance. A **service
interval** is a shorter planned distance between bunkering ports. **Dwell** is
`replenishment_seconds`, the time the engine keeps the convoy at a replenishment stop. The field
definitions are in [evidence-standards](../evidence-standards.md) and
[engine-feature-gaps](../engine-feature-gaps.md#range-stops-and-replenishment).

## Scope

- Every fuelled vehicle: steam, diesel, petrol, turbine and battery traction.
- Horses: the stage between rests, not a tank capacity.
- Ships: **full-bunker endurance**. The 64 fuelled vessels that carried a 30-400 km service
  interval are replaced, as well as the 59 that carried no range.
  `[USER-DIRECTION:2026-11-30]`
- Excluded: sail (no priced fuel), electric (current collection) and hydrogen (the price is
  commented out in `config/fuel.tab`), unpowered stock (carriages, wagons, tenders, trailer cars,
  articulated-bus rear units and holds), and human-powered vehicles (no fuel event).
- The user approved adding a range to vehicles that had none and the full-bunker ship convention on
  2026-11-30.

## Field quantity and arithmetic

```
range_km = usable_fuel_capacity / fuel_per_km
```

The capacity is converted to the unit `fuel_per_km` already uses: tonnes of coal x 1,000,000 =
grammes; litres x 1,000 = millilitres; kWh x 1,000 = watt-hours. A class with no measured capacity
keeps `range` 0 and is recorded as `UNAVAILABLE`; its dwell is still written, so a later capacity
source completes the pair. The applied value is the full-load distance, not the distance between
routine service stops.

The dwell is the replenishment event, not the whole depot visit. For a ship it is the full-bunker
time at the documented bunkering rate. A coach horse takes the full rest of the game's same animal,
5,400 seconds; a draught or pack horse takes a midday water and feed, 2,400 seconds; a rail or tram
draught horse takes one hour, 3,600 seconds; the canal horse keeps the overnight rest of 32,400
seconds.

**Class estimates are per object.** Direct tank or bunker capacities exist for only a minority of
the classes. The user directed on 2026-11-30 that an estimate is a function of the object's own
characteristics and its class anchor, not a class constant; the rule is stated in
[evidence-standards](../evidence-standards.md#estimates-are-per-object) and the gate is
`validate_evidence.py --require-differentiation`. The estimates are 132 road, 63 water, 136 steam
and 89 rail-diesel classes, plus the horse classes. Each row states its anchor, formula or constant
justification, rung and confidence; the route to a measured value stays in the notes. They are not
measurements and are visibly graded. The audit of this rule against the other estimated fields is
[estimate-differentiation-audit](estimate-differentiation-audit.md). `[USER-DIRECTION:2026-11-30]`

## Fields written

| Field | Rows | Source |
|---|---:|---|
| `range` | 1,054 | the five sector class tables |
| `replenishment_seconds` | 1,049 | `wear-report-replenishment.md`, `wear-report-bunkering.md` |
| `range` cleared on sail | 11 | exclusion policy: sail has no fuel event |
| `replenishment_seconds` corrected on steam trams | 6 | the earlier 2026-11-30 wear pass wrote 0 for every tram |

The pass classifies 1,069 vehicle sections in 531 classes; the audit after the write reports 1,461
fuelled vehicles with **0 missing ranges, 0 missing dwells and 0 excluded vehicles carrying a
range**.

## Sector class tables

### Road

155 classes over 520 fuelled objects in the pass (the three existing road ranges are left alone):
9 `MEASURED` (Sentinel DG6/S4/S6, Leyland National, Optare Solo, Enviro200/MMC, Enviro400/MMC,
Mercedes Citaro K), 14 `STATED` (Guy Arab, Bedford WTB, Routemaster RM/RML and RMC/RCL, Ford
Transit Mk1 SWB, Leyland Titan PD, Titan B15, Atlantean, Comet, Dennis Dart, Citaro, Citaro G,
Optare Alero, Volvo B10M/B12M) and 132 `ESTIMATE` from the class-estimate ladder. The 132
estimates are 62 inherited at low confidence and 70 extrapolated at very low confidence, moved
within their bands by the class power ratio; 94 distinct estimated capacities. The applied ranges
run from 57 km to 1,818 km, median 428 km. The research and the routes to measured values are in
[range-road-research](range-road-research.md) and
[range-road-classes](range-road-classes.csv).

### Rail diesel and petrol

89 classes over 168 fuelled vehicles: **40 `STATED`** from named-class tank capacities (Wikipedia
class infoboxes, railcar.co.uk and the pakset's own railcar annotations) and **49 `ESTIMATE`**. The
stated anchors include the BR Class 47 850 UK gallon tank, the Class 127 2 x 95 UK gallon tank, the
Class 50 1,540 gallons and the Class 66 8,180 L; the estimates keep the Class 47, Class 127, GWR
railcar and Class 158 anchors and are moved within their power bands, giving 20 distinct estimated
capacities. The applied ranges run from 459 km to 4,776 km, median 2,365 km. The research is
[range-rail-diesel-research](range-rail-diesel-research.md) and the class table is
[range-rail-diesel-classes](range-rail-diesel-classes.csv); a per-class tank figure replaces the
remaining estimates.

### Steam

206 classes over 208 fuelled locomotives: **70 `STATED`** from named class coal capacities (Bird
1910, Locobase, the LNWR Society, Wikipedia infoboxes, SteamIndex/Radford and Sekon) and **136
`ESTIMATE`**. Every class carries a coal capacity in tonnes, so the range is always capacity /
`fuel_per_km`. An estimate is tied to the nearest measured class in the same duty and tank/tender
group, at the square root of its power ratio and bounded by the band; narrow-gauge classes use a
0.04 t/kW relation anchored on the Garratt and the small quarry tanks. The applied ranges run from
39 km to 753 km, median 295 km. The class table is
[range-steam-classes](range-steam-classes.csv); a class coal-capacity row replaces an estimate.

### Water

75 classes over 123 fuelled vessels: 12 `STATED` (Great Western, Great Britain, Great Eastern,
SR.N4 Mk1, the Clyde puffer, Handysize, Clan Line, IronSteamTug, SeineNetterSteam,
DieselNarrowboat, BantamPusher and ChannelScrewSteamship) and 63 `ESTIMATE`. The 63 estimates are
1 inherited at low confidence, 1 inherited at very low confidence and 61 extrapolated at very low
confidence, moved within their bands by the vessel weight; 41 distinct estimated capacities. The
applied full-bunker ranges run from 74 km to 65,535 km, median 1,677 km; the Clyde cargo steamer
estimate exceeds the `uint16` maximum and is capped. The research, the legacy service intervals and
the bunkering rates are in [range-water-research](range-water-research.md) and
[range-water-classes](range-water-classes.csv).

### Horses

23 classes over 44 bio objects (24 horses in the pass; the 11 installed coach horses keep their
values and the 9 human-powered objects are excluded). The coach horse keeps the installed 19-30 km
stage and the full 5,400-second rest. The draught horse is a different duty: it walks 36-40 km with
a 2,400-second midday water and feed; the pack horse walks 32 km with the same 2,400-second stop.
Rail draught horses work 56-60 km with a one-hour stop, tram draught horses 26-28 km and
narrow-gauge draught horses 56-60 km, all with 3,600 seconds. The Shire is the heaviest breed and
takes the shorter value in each class. The canal horse keeps 24 km and the overnight 32,400-second
rest. [range-bio-classes](range-bio-classes.csv).

## Replacement of the legacy ship ranges

The earlier 2026-11-30 wear pass treated the ship `range` as a service interval of 30-400 km and
sized the dwell as a top-up. That is a different quantity from the full-load endurance the field
register defines. The user directed full-bunker endurance on 2026-11-30, so this pass replaces both
the range and the dwell on every fuelled vessel. Examples:

| Class | Legacy range | Full-bunker range | Legacy dwell | Full-bunker dwell |
|---|---:|---:|---:|---:|
| Clyde puffer | 180 km | 3,333 km | 900 s | 1,890 s |
| Clyde cargo steamer | 150 km | 52,885 km | 1,800 s | 95,400 s |
| Clan Line steamer | 400 km | 9,815 km (466 t, smallest turret ship) | 2,700 s | 27,960 s |
| Mersey ferry | 60 km | 4,656 km | 900 s | 2,700 s |

## Corrections to the 2026-11-30 pass

### Steam trams

The six steam tram engines carry a coal range of 132-248 km but `replenishment_seconds=0`: the
2026-11-30 builder assigned the `tram` class the electric dwell of 0. A steam tram takes coal and
water. The pass writes 1,200 seconds, the narrow-gauge manual-coaling case, from the 275-410 kg
bunker in [fuel/steam-tram](../fuel/steam-tram.md). `ESTIMATE` at rung 4.

### Sail

The eleven Humber keels and Thames sailing barges carry a legacy `range=50` with a dwell of 0.
Sail has no priced fuel and no replenishment event; the pass clears the range to 0 so the engine
does not force a pointless stop.

## Gaps

- **Road.** 132 of the 155 classes are `ESTIMATE`; the routes to a measured tank or bunker are in
  the `notes` of [range-road-classes](range-road-classes.csv). The estimates are 62 inherited at
  low confidence and 70 extrapolated at very low confidence.
- **Water.** 63 of the 75 classes are `ESTIMATE`; the routes are in the `notes` of
  [range-water-classes](range-water-classes.csv). The estimates are 2 inherited and 61
  extrapolated, almost all at very low confidence. The Great Eastern's 15,000 t is a design upper
  bound, not the as-operated capacity; the 10,000-15,000 t band records the conflicting Historic
  England figure.
- **Rail and steam.** 49 of the 89 rail-diesel classes are `ESTIMATE` and 40 are `STATED`; 136 of
  the 206 steam classes are `ESTIMATE` and 70 are `STATED`. The rail estimates keep the Class 47,
  Class 127, GWR railcar and Class 158 anchors and the power-band differentiation; the remaining
  gaps are the first-generation and modern DMU families and the railcars, whose tank capacities are
  not published. The steam estimates are tied to the nearest measured class by duty, tank type, era
  and power and scaled by the square root of the power ratio, bounded by the band; the narrow-gauge
  classes use a 0.04 t/kW relation anchored on the Garratt and the small quarry tanks. The routes
  are recorded in the class tables.
- **The two Enviro350H hybrids** keep their legacy 100 km range (a 38 L tank at 380 mL/km). The
  class estimate is a 250 L tank, but the user's direction covered vehicles with no range, not a
  replacement of every existing value; the inconsistency is recorded rather than silently changed.
- **The Optare Solo EV** keeps its 40 km battery range, which is the full 32 kWh capacity at
  800 Wh/km and is consistent with the range convention.
- **Human-powered vehicles** (the three road objects and the six skiffs) are excluded: no fuel
  event. The skiffs keep their legacy 6 km range and 5,400 s rest.
- **Exa search credit limit.** Exa returned HTTP 402 ("You have exceeded your credits limit")
  during the research on 2026-11-30. Discovery search was therefore unavailable for part of the
  session; the agents used direct page fetches, archive.org texts and the in-repo evidence. The
  class-estimate ladder is the consequence for the classes whose capacity page could not be found.
  After the user topped up the account, the correction pass added 15 road and 7 water classes from
  named sources. Five road and five water rows were read through Exa's document-text extraction
  rather than a direct page fetch; they carry reduced confidence and say so in the row. The gap
  lists in the class tables name the route for each remaining estimate.

## Validation

- Target file: `range-dat-targets.csv`, 2,103 rows.
- `validate_evidence.py` in strict mode: 0 errors, 0 warnings.
- `validate_evidence.py --require-differentiation`: 0 errors, 0 warnings. Every `ESTIMATE` row
  states a per-object formula or a constant justification.
- `dat_pass.py --require-evidence --write`: 2,103 fields over 678 files.
- A second `dat_pass.py --require-evidence` dry run reports 0 changes.
- `audit_range_coverage.py`: 1,461 fuelled vehicles, 0 missing ranges, 0 missing dwells, 0
  excluded vehicles carrying a range.
- Build: the final `New/mkpak.sh` completed with exit 0 and wrote 33 `.pak` files to the debug
  pakset folder.
- Map generation: the pre-bi-mode build reported `MAP-GEN: PASS size=64x64`. The final build with
  the bi-mode data needs a bi-mode-capable engine executable: the current
  `Simutrans-Extended-debug-optimised.exe` predates the data and hangs at load, and
  `Simutrans-Extended-debug.exe` opens its GUI without processing `-generate_map`. The pakset
  build itself passed; the map test is outstanding on the engine side.

## Compatibility

`range` and `replenishment_seconds` are descriptor fields loaded at pak load; the pass does not
change the savegame layout. An existing savegame reads the new descriptor when the pakset loads.
The engine's out-of-range guard compares the distance from the current position to the next halt or
depot with the full range; a route whose single leg exceeds the new range enters the out-of-range
recovery. The class ranges are hundreds of kilometres, so normal routes are unaffected; the new
range on a vehicle that had none is the change to record.

The ship replacement **raises** every existing ship range, so no running ship becomes out of range.
The dwells become full-bunker times, which apply only at a replenishment point the convoy selects.

## Provenance

- Engine source: `C:\Users\James E. Petts\Documents\Development\Simutrans\simutrans-extended-sources`,
  working tree, 2026-11-30. The `range` and `replenishment_seconds` fields, the range guard in
  `simconvoi.cc` and the depot display were read at source.
- Pakset source: `New/` working tree, 2026-11-30. The pass is uncommitted.
- Research: [range-road-research](range-road-research.md),
  [range-water-research](range-water-research.md), the five class tables
  `range-road-classes.csv`, `range-rail-diesel-classes.csv`, `range-steam-classes.csv`,
  `range-water-classes.csv` and `range-bio-classes.csv`, plus
  [wear-report-replenishment](wear-report-replenishment.md),
  [wear-report-bunkering](wear-report-bunkering.md), [../fuel/steam](../fuel/steam.md),
  [../fuel/rail](../fuel/rail.md), [../fuel/water](../fuel/water.md),
  [../fuel/road](../fuel/road.md) and `New/steam-physics-calcs.ods`.
- Tooling: `build_range_targets.py`, `range_classes.py`, `validate_range_classes.py`,
  `audit_range_coverage.py`, `fill_range_estimates.py` and `dat_pass.py`.
