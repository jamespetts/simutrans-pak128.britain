---
status: draft
verified: New ex-15 working tree, 2026-12-07; simutrans-extended ex-15 working tree, 2026-12-07
---
# Ways, forge settings, tunnels and depots rebalance, 2026-12-07

**Covers**: the applied capital (`cost`), routine upkeep (`maintenance`), way-formation
(`forge_cost_*`) and depot maintenance capacity (`max_vehicles_under_maintenance`) values across
ground-level ways in `New/ways/*.dat`, six corrected tunnel rows in `New/ways/tunnels.dat`,
`New/config/simuconf.tab` and all 27 depots in `New/depots/*.dat`.

Target CSVs:
- [ways-rebalance-targets-2026-12-07.csv](ways-rebalance-targets-2026-12-07.csv) (174 rows: 84 ways
  x 2 fields plus 6 tunnel maintenance rows)
- [depots-rebalance-targets-2026-12-07.csv](depots-rebalance-targets-2026-12-07.csv) (81 rows: 27
  depots x 3 fields)

Primary research archives:
- [research-ways-rail-2026-12-07](research-ways-rail-2026-12-07.md) (British Railways CWR capital
  and maintenance, slab track, Network Rail budget deconstruction, pre-1830 and Victorian rail)
- [research-ways-other-2026-12-07](research-ways-other-2026-12-07.md) (UK road layer rates 1819-2024,
  airfields, tramways, canals, maglev)
- [research-narrowgauge-maint-2026-12-07](research-narrowgauge-maint-2026-12-07.md) (Board of Trade
  *Railway Returns* 1873 and 1905 read from page scans, Tyler 1865, Lewis 1882, Robertson 1898)
- [research-depots-2026-12-07](research-depots-2026-12-07.md) (all seven British depot families and
  BMI/BCIS industrial building running costs per square metre per year)

## Conversion and scope

All monetary values are calibrated to pounds sterling at 1900 prices (`GBP1900`) using
`New/config/prices.tab` (`infrastructure` for ways, tunnels and `forge_cost_*`; `buildings` for
depots):

- Way and unscaled depot capital: `raw = GBP1900 x 252.3271` (`GBP1900 = raw x 0.00396311`).
- Way, tunnel and unscaled depot annual maintenance: `raw = GBP1900/year x 10.51363`
  (`GBP1900/year = raw x 0.09511464`).

Every ground-level way carries `wear_capacity` and is replaced through `weg_t::renew()`, so way
`maintenance` measures routine upkeep only and excludes renewal. Construction on virgin ground
charges `cost + forge_cost_<waytype>`; renewal charges `cost`.

## Summary of applied bases

1. **Forge settings (`New/config/simuconf.tab`).** `forge_cost_*` represents bed preparation,
   drainage and fencing rather than bulk earthworks: `road = 20000` (79.3 GBP/km), `track = 76400`
   (302.9 GBP/km, parallel 67%), `narrowgauge = 54300` (215.0 GBP/km), `tram = 89000` (352.7 GBP/km),
   `water = 0`, `air = 124600` (493.8 GBP/km), `monorail = 630800` and `maglev = 630800`
   (2,500 GBP/km, within the `0-1000000` range enforced by `gui/settings_stats.cc`).
2. **Standard-gauge rail.** Pre-1830 tracks order monotonically (`waggonway` 420, `plateway` 580,
   `cast_iron_track` 780 GBP/km; routine maintenance 8.6-9.6 GBP/km-year from Surrey Iron Railway).
   Classic wrought-iron and bullhead steel tracks (28-109 lb/yd, including `brick_Faced_Tunnel_Track`
   at 60 lb) follow Mills 1898 plus Dewsbury 1881-82 laying (960-1,915 GBP/km) and NER 1878 / BR
   1951-66 routine permanent-way upkeep (36.0-48.0 GBP/km-year). Modern continuously welded rail
   (`cssr_light` through `cssri`) is anchored to British Railways 1977-95 measured CWR complete
   relaying (2,450-3,400 GBP/km) and the 1951 ICE BR Western Region 35% CWR routine maintenance
   reduction (26.0-40.0 GBP/km-year, rising with high-speed geometry tolerances). Slab track (`tgv`,
   `Channel_Tunnel_Track`) is set at 5,100 GBP/km capital (1.5x `cssri`, `ESTIMATE`) and 16.0 / 18.0
   GBP/km-year routine upkeep (0.40x `cssri`, `ESTIMATE`).
3. **Narrow-gauge rail.** Capital retains the Welsh Highland 1922 40%-of-standard-gauge ladder
   (327-535 GBP/km way-alone, corroborated by Lewis 1882). Routine maintenance spans 11.0-29.0
   GBP/km-year across `fishbelly_N` (11.0, horse-worked), `wrought_iron_N` (18.0, light early steam),
   `wrought_iron_improved_N` (29.0, heavy steam wrought iron), `wssrN` (25.0, 40 lb steel anchored to
   1905 Board of Trade Lynton & Barnstaple and Festiniog returns) and `wssrN-improved` (21.0, stiffer
   60 lb steel per Robertson 1898).
4. **Roads.** Capital and maintenance use a single thickness and strength curve per 7.0 m two-lane
   carriageway (10.6 m with hard shoulder for `motorway` and `motorway-sma`) without an urban
   gullies premium on the legacy `city_road`, `city_road-sma` and `tarmac_city_road` names
   (`[USER-DIRECTION:2026-12-07]`): unsurfaced and early stone roads 20.7-870.7 GBP/km (with
   `dirt_road` maintenance 15.0 above `macadam_road` 10.0), Tar MacAdam 1,471 / 1,771 GBP/km
   (maintenance 50 / 54), setts 5,051 GBP/km (110), Spon's 2020 SMA 130-175 mm 6,917-7,752 GBP/km
   (50-56), Spon's 2020 HRA 210-280 mm 8,138-9,438 GBP/km (55-62), Spon's 2020 CRCP 200 mm
   `concrete_road` 15,086 GBP/km (42, `ESTIMATE`) and `motorway-sma` / `motorway` 16,285 / 19,259
   GBP/km (145 / 160 from 1982 Hansard and National Highways 2023-24).
5. **Airfields, tramways, canals, rivers and maglev.** Airfield capital scales from VOA 2024 grass
   (156 / 354), 1933 ICE tarmac (5,923 / 8,016), WWII/1960 asphalt (12,284 / 24,506) to Gatwick 1960
   concrete (19,319 / 38,270); routine sustainment uses DoD UFC 3-701-01 and PAVER deterioration
   rates so grass (92 / 120) < concrete (395 / 1,125) < asphalt (520 / 1,485). Tramways keep Garcke
   1911 capital (2,133-2,683; 1992 welded `TramTrack-98lb` 3,150) and routine maintenance across
   35-52 GBP/km-year. Canals differentiate by prism size (1,850-26,500; Manchester Ship Canal
   `CanalLargeShip` works-and-plant-only 190,274 GBP/km; maintenance 25-220 GBP/km-year). Natural
   rivers in `New/ways/river.dat` carry `maintenance=0` and graduated 2x culverting removal costs
   (`750000` to `500000000` raw). Maglev guideways carry Munich 2007 capital (96,000 / 128,000 grade;
   118,500 / 158,000 elevated) and Almujibah & Preston 2018 Transrapid routine upkeep (165 / 189
   grade; 215 / 239 elevated, independent of capital).
6. **Tunnels (`New/ways/tunnels.dat`).** Six bore-maintenance rows are aligned to concrete, stone
   and subsea tunnel comparators: `LightRailTunnelConcrete = 936` (89.0 GBP/km-yr),
   `RailTunnelHighSpeed = 1053` (100.2), `Channel_Tunnel = 1577` (150.0), `RoadTunnelStone = 946`
   (90.0), and `MaglevTunnelConcrete` / `MaglevTunnelEco = 1262` (120.0).
7. **Depots (`New/depots/*.dat`).** Full table and derivation are in
   [depot-maintenance-capacity-2026-12-07](depot-maintenance-capacity-2026-12-07.md).

## Verification

- `New/ai/validate_evidence.py --require-differentiation`: 174 rows (ways/tunnels) and 81 rows
  (depots), zero errors, zero warnings.
- `New/ai/cost-balancing/audit_capital_proportional.py`: 86 matches across 2,669 `.dat` files, all
  86 explained in [capital-share-explanations-2026-12-07.csv](capital-share-explanations-2026-12-07.csv),
  zero unexplained.
- `New/ai/cost-balancing/audit_way_only_cost.py`: 107 way sections checked, 19 legitimate elevated
  users, zero delinquent rows.
- `New/ai/validate_field_semantics.py`: zero live errors, zero live warnings.
- Compiled `ways.pak` and `depots.pak` with `simutrans-extended-sources/simutrans/Makeobj-Extended.exe`
  (2026-12-07 build) and copied `config/simuconf.tab` into
  `simutrans-extended-sources/simutrans/pak128.Britain-Ex/`. Zero ignored keys on `depots.pak`.
- Debug engine load and map-generation check with `Simutrans-Extended-debug-optimised.exe`
  (`-objects pak128.Britain-Ex/ -generate_map -map_size 64,64 -map_towns 1 -map_factories 1
  -startyear 1960 -until 1960.2`): `MAP-GEN: PASS`, exit code 0.

## Open questions

- Measured UK airfield routine pavement sustainment rates (replacing the US DoD UFC 3-701-01
  sustainment benchmarks) remain unavailable.
- Measured British routine-only concrete-road upkeep and narrow-gauge horse-era absolute permanent-way
  accounts remain unavailable; those rows are marked `ESTIMATE` in the target CSV.
- Tunnel structural maintenance across all 22 tunnels lacks a British lining-specific primary series
  separating lining upkeep from periodic tunnel lining renewal.
