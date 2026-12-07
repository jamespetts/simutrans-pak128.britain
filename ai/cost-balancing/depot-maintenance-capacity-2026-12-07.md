---
status: draft
verified: New ex-15 working tree, 2026-12-07; simutrans-extended ex-15 working tree, 2026-12-07
---
# Depot capital, building maintenance and simultaneous maintenance capacity

**Covers**: the `cost`, `maintenance` and `max_vehicles_under_maintenance` fields on all 27
`type=depot` buildings in `New/depots/`. Read before changing a depot's price, building upkeep or
simultaneous maintenance capacity, or before adding a depot.

Applied target CSV: [depots-rebalance-targets-2026-12-07.csv](depots-rebalance-targets-2026-12-07.csv).
Primary evidence archive: [research-depots-2026-12-07](research-depots-2026-12-07.md).

## Engine behaviour

1. **Capital (`cost`) and fallback (`level`).** `simtool.cc:get_depot_price` charges the building
   descriptor's explicit `cost` unscaled (`GBP1900 = raw x 0.00396311`, `raw = GBP1900 x 252.3271`,
   indexed by the `buildings` series in `New/config/prices.tab`). If `cost` is omitted, the engine
   falls back to `cost_depot_<waytype> x level`. `level` is that fallback price multiplier and carries
   no physical building size. `[CODE simutrans-extended ex-15 working tree, 2026-12-07]`
2. **Building upkeep (`maintenance`).** `building_desc_t::maintenance` is charged monthly per depot
   building, unscaled (`GBP1900/year = raw x 0.09511464`, `raw = GBP1900/year x 10.51363`, indexed by
   `buildings`). Depot staff wages are charged separately through `staff[N]` (defined in
   [building-staff](../staff-wages/building-staff.md)) and are excluded from `maintenance`.
3. **Simultaneous maintenance capacity (`max_vehicles_under_maintenance`).**
   `depot_t::start_depot_jobs()` and `depot_t::reproject_depot_jobs()` (`simdepot.cc`) cap the count
   of vehicles holding `vehicle_t::depot_job_in_progress` at `max_vehicles_under_maintenance`
   (engine default `4` in `descriptor/building_desc.h`, clamped to at least `1`). Each `.dat`
   `Obj=vehicle` section in a visiting convoy occupies one slot until its job finishes. Routine
   maintenance duration is `max(vehicle_t::get_maintenance_duration(),
   vehicle_t::get_replenishment_duration())`; overhaul duration is
   `max(vehicle_t::get_overhaul_duration(), vehicle_t::get_replenishment_duration())`. Waiting
   vehicles queue in `depot_t::maintenance_queue` without being refused.
   `[CODE simutrans-extended ex-15 working tree, 2026-12-07]`

## Governing physical model

Each of the 27 depots represents one defined single-tile building archetype whose floor area (`m2`),
construction cost (`GBP1900`), building fabric and fixed-plant upkeep (`GBP1900/year`), simultaneous
active maintenance positions (`max_vehicles_under_maintenance`) and on-duty workshop staff
(`staff[12]`) are mutually consistent.

- **Building maintenance is per square metre per year, independent of capital.** Rates derive from
  two British industrial-building running-cost benchmarks deflated by the `buildings` index in
  `New/config/prices.tab` (fabric, mechanical and electrical services, and redecoration; excluding
  staff wages, cleaning and utilities):
  - Plain unheated stables with minimal services: **0.06342 GBP1900/m2-year** (BMI 2002-03: 7.00
    GBP/m2-year divided by 110.38).
  - Historic workshops, running sheds and garages: **0.09513 GBP1900/m2-year** (BMI 2002-03
    factories: 10.50 GBP/m2-year divided by 110.38).
  - Modern traction depots, workshops and jet hangars: **0.11610 GBP1900/m2-year** (BCIS 4Q2017
    factories: 18.00 GBP/m2-year divided by 155.04).
- **Maintenance capacity counts vehicles actively worked on simultaneously.** Covered overnight
  stabling is excluded. Each figure is cross-checked against measured British repair-pit, bay,
  workshop-road, slipway-cradle and hangar-bay counts, against the depot's simultaneous on-duty
  workshop workforce (`staff[12]`), and against the steady-state fleet supported without queueing
  (`places / (1 - mid_life_availability)`). For modern articulated trams (five `.dat` vehicle
  sections for `Bombardier-Flexity-2`, `CAF-Urbos-3`, `Croydon-Variobahn` and `bombardier-incentro`,
  seven for `CAF-Edinburgh`), `ModernTramDepot` carries `10` slots, equal to two five-section trams
  actively on its two workshop roads.

## Applied values (`New/depots/*.dat`)

| Depot | Area (m2) | Capital GBP1900 (raw) | Maint GBP1900/yr (raw) | `max_vehicles_under_maintenance` | `staff[12]` | Capital & capacity anchor |
|---|---:|---:|---:|---:|---:|---|
| `CoachStable` | 400 | 2,500 (630,818) | 25.4 (267) | 4 | 6 | Fulham 1889 & Wandsworth 1895 stables; 4 loose boxes |
| `OldTrainDepotHorse` | 400 | 2,500 (630,818) | 25.4 (267) | 4 | 6 | Same commercial stable archetype |
| `OldTrainDepotNarrowHorse` | 320 | 2,000 (504,654) | 20.3 (213) | 3 | 6 | 0.80 narrow-gauge stable scale |
| `OldTramDepotHorse` | 450 | 2,800 (706,516) | 28.5 (300) | 4 | 4 | Commercial stable plus light horse-car shed |
| `OldTrainDepot` | 2,500 | 11,100 (2,800,831) | 237.8 (2,500) | 10 | 31 | Rowsley 1922 24-loco shed; Barrow Hill 9 service pits |
| `OldTrainDepotNarrow` | 1,000 | 4,500 (1,135,472) | 95.1 (1,000) | 6 | 25 | Pilton 1898 2 pitted roads + shop + outside pit |
| `OldTrainDepotElectric` | 2,200 | 14,500 (3,658,743) | 209.3 (2,200) | 8 | 27 | 4-road early electric shed; Ilford 1949 scaled |
| `OldTrainDepotDiesel` | 2,400 | 16,000 (4,037,233) | 228.3 (2,400) | 8 | 30 | 4-road early diesel shed + fuelling; Monument Rd / Thornaby |
| `ModernTrainDepot` | 3,000 | 34,000 (8,579,121) | 348.3 (3,662) | 10 | 23 | Medium 3-road TMD (~1/4 Doncaster 2017 / Three Bridges 2015) |
| `ModernTrainDepotElectric` | 2,600 | 29,000 (7,317,486) | 301.9 (3,174) | 8 | 18 | Medium 2-3 road electric TMD (without fuel farm) |
| `ModernTrainDepotNarrow` | 1,000 | 11,000 (2,775,598) | 116.1 (1,221) | 5 | 15 | 2-road modern narrow-gauge diesel workshop |
| `MaglevDepot` | 3,500 | 52,000 (13,121,009) | 406.3 (4,272) | 8 | 14 | Shanghai Longyang 3-track hall (1 heavy + 2 exam; 8-car set) |
| `OldTramDepotSteam` | 1,400 | 5,800 (1,463,497) | 133.2 (1,400) | 8 | 24 | Foleshill 1884 6 pit roads (24 cars x 34.5% steam downtime) |
| `OldTramDepot` | 1,400 | 5,200 (1,312,101) | 133.2 (1,400) | 6 | 13 | Queens Rd 1901 & Newlands 1910; active bays for ~80-car shed |
| `ModernTramDepot` | 2,000 | 25,000 (6,308,177) | 232.2 (2,441) | 10 | 9 | Starr Gate 2011 / Wilkinson St 2004: 2 maint roads = 2x5-sec trams |
| `OldRoadDepotSteam` | 1,100 | 4,800 (1,211,170) | 104.6 (1,100) | 4 | 30 | Leigh 1930 4 repair pits; high boiler-labour share |
| `OldRoadDepot` | 1,000 | 4,300 (1,085,006) | 95.1 (1,000) | 5 | 18 | Peckham 1905 35-bus scale; Larkfield / Lincoln m2 rate |
| `OldRoadDepot2` | 1,100 | 5,000 (1,261,635) | 104.6 (1,100) | 6 | 18 | Lincoln 1928 50-bus / Ravenhill 6 pits |
| `OldRoadDepotElectric` | 1,100 | 5,500 (1,387,799) | 104.6 (1,100) | 6 | 16 | Interwar trolleybus garage: 6 pits + OHW |
| `ModernRoadDepot` | 1,100 | 6,800 (1,715,824) | 127.7 (1,343) | 6 | 11 | Seacroft 1956 & BCIS 2025 median; 6 pits/lifts |
| `ModernRoadDepotElectric` | 1,100 | 7,500 (1,892,453) | 127.7 (1,343) | 6 | 8 | Modern garage + OHW/charging plant; 6 bays |
| `ModernRoadDepotMixed` | 1,200 | 7,500 (1,892,453) | 139.3 (1,465) | 8 | 12 | Modern general road depot; 8 pits/lifts |
| `OldBoatyard` | 1,200 | 6,500 (1,640,126) | 114.2 (1,200) | 2 | 65 | 2 patent slips (1832 benchmark) + timber workshops |
| `OldBoatyardSteam` | 2,000 | 16,500 (4,163,397) | 190.3 (2,000) | 3 | 110 | 3 slip/dock berths + iron and boiler workshops |
| `ModernBoatyard` | 2,200 | 27,600 (6,964,228) | 255.4 (2,685) | 4 | 36 | Fraserburgh 2000 & Macduff 2008 4-cradle slipway |
| `AirHangarOld` | 2,500 | 13,900 (3,507,347) | 237.8 (2,500) | 2 | 58 | RAF 1938 standard hangar; BOAC 1940s-50s 2-aircraft capacity |
| `AirHangarModern` | 7,000 | 82,400 (20,791,752) | 812.7 (8,544) | 3 | 60 | Luton Britannia Airways 1968 (7,023 m2); Cardiff BA 3-bay hangar |

## Open questions

- Measured British construction accounts that separate depot building works from rolling stock or
  grid upgrades are unavailable for trolleybus garages, modern electric bus depots, steam-wagon
  garages, Victorian commercial graving docks and maglev maintenance halls. Those rows are graded
  `ESTIMATE` in [depots-rebalance-targets-2026-12-07.csv](depots-rebalance-targets-2026-12-07.csv)
  under `[USER-DIRECTION:2026-12-07]`.
- `staff[N]` counts on the horse stables and boatyards remain the recorded establishment figures from
  [building-staff](../staff-wages/building-staff.md) and warrant a dedicated staffing audit.
