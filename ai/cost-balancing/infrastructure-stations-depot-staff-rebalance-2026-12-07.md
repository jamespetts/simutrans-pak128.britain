---
status: draft
verified: New ex-15 working tree, 2026-12-07; simutrans-extended ex-15 working tree, 2026-12-07
---
# Maglev, tunnels, electrification, bridges, piers, stations and depot staffing rebalance, 2026-12-07

**Covers**: the applied balancing values across live maglev ways (`New/ways/maglev_tracks.dat`),
all 21 tunnels (`New/ways/tunnels.dat`, `New/ways/tube-tunnel.dat`, `New/ways/Powerlines.dat`),
all 10 electrification way-objects (`New/ways/electrification.dat`), all 32 live bridges
(`New/ways/*.dat`, including `PowerBridge` and `BeamBridge`), all 111 piers (`New/piers/*.dat`),
all 95 station buildings and stops (`New/stations/*.dat`), and simultaneous on-duty `staff[N]`
and `employment_capacity` on seven depots (`New/depots/*.dat`). Retired legacy objects with
`intro_year=1600, retire_year=1600` remain untouched (`[USER-DIRECTION:2026-12-07]`).

Applied target CSVs:
- [maglev-tunnels-elec-targets-2026-12-07.csv](maglev-tunnels-elec-targets-2026-12-07.csv) (69 rows)
- [bridges-targets-2026-12-07.csv](bridges-targets-2026-12-07.csv) (64 rows)
- [piers-targets-2026-12-07.csv](piers-targets-2026-12-07.csv) (222 rows)
- [stations-rebalance-targets-2026-12-07.csv](stations-rebalance-targets-2026-12-07.csv) (139 rows)
- [depot-staff-targets-2026-12-07.csv](depot-staff-targets-2026-12-07.csv) (42 rows)

Primary research archives:
- [research-maglev-tunnels-2026-12-07](research-maglev-tunnels-2026-12-07.md)
- [research-bridges-piers-2026-12-07](research-bridges-piers-2026-12-07.md)
- [research-electrification-2026-12-07](research-electrification-2026-12-07.md)
- [research-stations-2026-12-07](research-stations-2026-12-07.md)
- [research-depot-staff-2026-12-07](research-depot-staff-2026-12-07.md)

## Conversion and scope

All monetary values are calibrated to pounds sterling at 1900 prices (`GBP1900`) using
`New/config/prices.tab` (`infrastructure` for ways, tunnels, bridges, piers and way-objects;
`buildings` for stations and depots) and converted using [conversion-chains](../conversion-chains.md):

- Ways, tunnels, bridges, piers and way-objects: `raw_cost = GBP1900/km x 252.3271`;
  `raw_maint = GBP1900/km-yr x 10.51363`.
- Scaled 1x1 station objects (`New/stations/*.dat`, registered in
  `hausbauer_t::modifiable_station_buildings`): `raw_cost = GBP1900 x 2018.617`;
  `raw_maint = GBP1900/yr x 84.1087`.

Tunnels (`tunnel_writer.cc`), bridges (`bridge_writer.cc`), piers (`pier_writer.cc`),
electrification way-objects (`way_obj_writer.cc`) and buildings (`building_writer.cc`) carry
no `wear_capacity` field. By `[USER-DIRECTION:2026-12-07]`, tunnel `maintenance` and
`subsea_maintenance`, electrification `maintenance`, and timber bridge and deck-pier
`maintenance` carry whole-life upkeep including measured periodic component renewal.

## Summary of applied bases

1. **Maglev ways (`New/ways/maglev_tracks.dat`).** All four live maglev ways set
   `wear_capacity=4000000000`, `monthly_base_wear=3571429` (triggering renewal at 960 game months
   = 80.0 years at `way_degradation_fraction=7`, anchored on Kassel/Wuppertal 1997 and Nexans 2004),
   and `max_weight=50` (per-car axle load matching 14–38 t single-axle maglev cars in
   `New/maglev/*.dat`). The two elevated maglev ways set `way_only_cost` to the non-pier guideway
   girder capital: `Concrete_Maglev_Track_Elevated = 32297869` (128,000 GBP1900/km, 81.0% of
   elevated capital, matching Vieregg 1993 79.2% girder / 20.8% pier split) and
   `Economical_Concrete_Maglev_Track_Elevated = 24223402` (96,000 GBP1900/km).
2. **Tunnels (21 objects in `New/ways/`).** Every tunnel carries whole-life dry bore `maintenance`
   anchored on Network Rail 2023–25 tunnel renewals (379–489 GBP1900/single-track-km-yr) and the
   ICE 1947 lining ordering (100–280 GBP1900/km-yr; `PowerTunnel` 65 GBP1900/km-yr). All 11
   subsea-capable tunnels declare additive `subsea_maintenance` (110–650 GBP1900/km-yr, anchored
   on Mersey Tunnels ventilation/electrical/discharge allocations, Dartford lifecycle schemes and
   Severn Tunnel Sudbrook pumping refurbishment), and the three below-water-table cut-and-cover
   tunnels declare additive `subwaterline_maintenance` (60–80 GBP1900/km-yr).
3. **Electrification way-objects (10 objects in `New/ways/electrification.dat`).** Street tramway
   (`TramElectrification`: 450 GBP1900/stk capital, 50 GBP1900/stk-yr whole-life upkeep) and
   two-way 4-wire trolleybus (`TrollyBusElectrification`: 1,125 GBP1900/road-km, 110 GBP1900/km-yr)
   are anchored on H. Scott Hall (*The Commercial Motor*, 9 & 23 Feb 1934). Mainline 25 kV AC
   (`ACHighSpeedCatenary`: 3,200 GBP1900/stk, 155 GBP1900/stk-yr), 1,500 V DC (`DCRailCatenary`:
   3,500 GBP1900/stk, 145 GBP1900/stk-yr), 750 V DC third rail (`DCThirdRail`: 2,800 GBP1900/stk,
   140 GBP1900/stk-yr), `DLRThirdRail` (3,000 / 140), `750VDCRailCatenary` (2,400 / 115) and
   `DCFourthRail` (3,400 / 165) are anchored on BTC 1951 Table 8, BTC 1955, HMSO 1981 (Carstairs
   depot 1978), ECML 1984, Network Rail Regulatory Financial Statements 2025 and ORR Table 6320.
   The two composite dual-electrification objects sum their constituent systems.
4. **Live bridges (32 objects in `New/ways/`) and piers (111 objects in `New/piers/`).**
   - `PowerBridge` carries 5.884 GBP1900/m capital (2.0x `Powerline`, IET/PB 2012 Appendix E-6.4
     +60–100% large river-crossing adder) and 0.0084 GBP1900/m-yr incremental maintenance above
     the 0.01018 GBP1900/m-yr booked by `leitung_t` (total 18.6 GBP1900/km-yr, National Grid
     2020/21). `BeamBridge` carries 115 GBP1900/m capital (Maynard 1868 / LNWR 1872) and
     0.220 GBP1900/m-yr structure upkeep.
   - Concrete viaducts and deck piers use HS2 Thame Valley Viaduct 2021–22 (23.8 GBP1900/m2 =
     145 GBP1900/m single-track rail) and UK DTp DMRB `BA 28/92` (0.0187 GBP1900/m2-yr =
     0.110 GBP1900/m-yr single-track rail). Bridges differentiate by measured deck width (CSS/TAG
     2005: narrow-gauge 0.60x, standard rail 1.00x, high-speed rail 1.10x, two-lane road
     1.13–1.28x). `ConcreteSteelTrussRoad` and `ConcreteSteelCantileverRoad` sit in the steel
     bridge class; `irondiag1`, `irondiag2` and `iron-postPier` sit in the iron pier class.
   - Bridge `maintenance` carries structure upkeep only; ways laid on bridges are planned to book
     their own maintenance in the engine (`[USER-DIRECTION:2026-12-07]`; tracked in
     [engine-bugs](../engine-bugs.md)).
   - Full pier classification (78 deck-carrying piers and 33 pure vertical support pillars at 25%
     capital and 20% upkeep, with deckless wood columns at 0.060 GBP1900/m-yr) is documented in
     [objects/pier](../objects/pier.md).
5. **Station buildings, stops, harbours and aprons (95 objects in `New/stations/*.dat`).**
   Routine fabric, M&E and decoration upkeep uses BMI/BCIS functional per-m2-yr rates
   (warehouse 0.096, lightly serviced small station 0.130, shops/standard station/post office
   0.168, modern station 0.200, hotel/coaching inn 0.213, air-conditioned terminal 0.265
   GBP1900/m2-yr) with zero structural-material multiplier, matching the depot pass in
   [depot-maintenance-capacity-2026-12-07](depot-maintenance-capacity-2026-12-07.md). Bus shelters
   follow Rutland County Council's 2026 maintenance award; platforms follow Network Rail CP7
   categories and block rates; capital anomalies are rectified on `ControlTowerModern` (30,000
   GBP1900, Luton 48 m tower), `DecoTerminalBuildingTower` (2,500 GBP1900), `BasicApron` (700
   GBP1900, VOA 2026 PCN 20), `JetwayApron` (6,400 GBP1900, VOA 2026 PCN 75 + Gatwick Q2 2025
   boarding bridge), the six `Harbour*` buildings (4,500–8,500 GBP1900), `LT_Station1_pc_*`,
   goods stops, truck stops, and `TimingPoint`. Twenty-four dead legacy `station_price` and
   `station_maintenance` shadow lines in `bus-stops.dat` and `truck-stops.dat` were removed.
6. **Depot on-duty staffing (7 depots in `New/depots/*.dat`).** Simultaneous on-duty `staff[N]`
   and `employment_capacity` are updated to primary British staffing ratios in
   [building-staff](../staff-wages/building-staff.md): `CoachStable` and `OldTrainDepotHorse` 5,
   `OldTrainDepotNarrowHorse` 4, `OldTramDepotHorse` 6, `OldBoatyard` 36, `OldBoatyardSteam` 100,
   and `OldRoadDepotSteam` 23 (`ModernBoatyard` stays at 51).

## Verification

- `py -3 New/ai/validate_evidence.py <csv> --require-differentiation`: all five target CSVs
  (536 rows total) exit 0 with zero errors and zero warnings.
- `py -3 New/ai/cost-balancing/audit_capital_proportional.py`: 70 matches across 2,669 `.dat`
  files, all 70 explained in
  [capital-share-explanations-2026-12-07.csv](capital-share-explanations-2026-12-07.csv)
  (48 `measured-absolute`, 22 `driver-rate`, zero `out-of-scope-per-km`, zero unexplained),
  exit 0.
- `py -3 New/ai/cost-balancing/audit_way_only_cost.py`: 107 `Obj=way` sections, 19 legitimate
  elevated users, zero delinquent rows.
- `py -3 New/ai/validate_field_semantics.py`: zero live errors, zero live warnings.
- Compiled `ways.pak`, `piers.pak`, `stations.pak` and `depots.pak` with
  `../simutrans-extended-sources/simutrans/Makeobj-Extended.exe` into
  `../simutrans-extended-sources/simutrans/pak128.Britain-Ex/`. Zero ignored-key warnings on
  `piers.pak`, `stations.pak` and `depots.pak`.
- Smoke test with `Simutrans-Extended-debug-optimised.exe` (`-use_workdir -objects
  pak128.Britain-Ex/ -generate_map -map_size 64,64 -map_towns 1 -map_factories 1 -startyear 1960
  -until 1960.2 -nosound -nomidi -log`): `MAP-GEN: PASS`, exit code 0.
