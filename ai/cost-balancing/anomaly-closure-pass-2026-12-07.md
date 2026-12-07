---
status: draft
verified: New ex-15 working tree, 2026-12-07; simutrans-extended ex-15 build #52489a5, 2026-12-07
---
# Pakset cost, maintenance and audit closure pass, 2026-12-07

**Covers**: the applied 2026-12-07 cost, maintenance, capital-unification and audit fixes across grid
substations (`New/config/simuconf.tab`), company headquarters (`New/hq/CompanyHeadquarters.dat`),
human-powered and mounted road transport, horse-drawn carts, wagons, stage wagons and road trailers
(`New/bus/`), roadsign upgrade keys (`New/ways/`), all 230 aircraft (`New/air/**/*.dat`), all 345
water-vehicle sections (`New/boats/**/*.dat`), the vehicle asset-family registry
([vehicle-families.csv](vehicle-families.csv)), and the capital-proportional detector and reviewed
explanations register ([audit_capital_proportional.py](audit_capital_proportional.py),
[capital-share-explanations-2026-12-07.csv](capital-share-explanations-2026-12-07.csv)).

## Terms and conversions

- **GBP1900**: pounds sterling deflated to the 1900 price level using the appropriate series in
  `New/config/prices.tab` (`buildings` for headquarters and grid substations; `vehicle purchase`
  for vehicle purchase prices; `general` for recurring maintenance and operating costs).
- **Direct Maintenance Cost (DMC)**: the direct expenditure an operator incurs to keep one aircraft
  airworthy (line and ramp calendar checks, flight-hour and cycle component and engine wear, and
  heavy hangar base checks), excluding fuel, crew and depreciation.
- **Operating Empty Weight (OEW)**: the tare mass of an aircraft in tonnes (the `.dat` `weight`
  field), excluding payload and fuel.
- **Gross Tonnage (GT)**: the internal-volume size measure of a water vessel recorded in
  [water-gross-tonnage.csv](water-gross-tonnage.csv) and
  [water-gross-tonnage-additions.csv](water-gross-tonnage-additions.csv).

Engine-verified conversions at `meters_per_tile=125` and `bits_per_month=22`
([conversion-chains](../conversion-chains.md)):

- Vehicle `cost` and overhaul event fields: `raw = round(GBP1900 x 2018.617)`.
- Vehicle monthly `fixed_cost`: `raw = round(GBP1900/year x 84.1088)` (`1 raw = 0.01188936 GBP1900/year`).
- Vehicle per-kilometre `runningcost` and `max_running_cost`: `target_rc = (GBP1900/km) / 0.00005208`,
  rebased with class wear multiple `M` from [build_ramp_targets.py](build_ramp_targets.py) as
  `runningcost = round(target_rc x 2 / (1 + M))` and
  `max_running_cost = round(target_rc x 2 x M / (1 + M))` where `target_rc >= 5` so the life
  average `(runningcost + max_running_cost) / 2` preserves `target_rc`.
- Unscaled `type=hq` building `maintenance` and `cost_maintain_transformer`:
  `raw = round(GBP1900/year x 10.51363)`.
- Grid substation `cost_transformer` (whole Simucredits, indexed on `buildings`):
  `raw = round(GBP1900 x 2.523271)`.

## Primary research archives and validated target files

| Domain | Research archive | Applied target CSV | Rows |
|---|---|---|---:|
| Grid substations | [research-grid-substation-2026-12-07](research-grid-substation-2026-12-07.md) | `New/config/simuconf.tab` (direct config keys) | 2 |
| Company headquarters (`HQ1`-`HQ4`) | [research-headquarters-2026-12-07](research-headquarters-2026-12-07.md) | [hq-rebalance-targets-2026-12-07.csv](hq-rebalance-targets-2026-12-07.csv) | 14 |
| Human-powered and mounted road | [research-human-powered-road-2026-12-07](research-human-powered-road-2026-12-07.md) | [human-powered-road-targets-2026-12-07.csv](human-powered-road-targets-2026-12-07.csv) | 27 |
| Horse carts, wagons, stage wagons and road trailers | [research-horse-carts-wagons-upkeep-2026-12-07](research-horse-carts-wagons-upkeep-2026-12-07.md) | [carts-wagons-trailers-targets-2026-12-07.csv](carts-wagons-trailers-targets-2026-12-07.csv) | 88 |
| Aircraft (all 230 sections, 112 airframes) | [research-aircraft-absolute-maintenance-2026-12-07](research-aircraft-absolute-maintenance-2026-12-07.md) | [aircraft-rebalance-targets-2026-12-07.csv](aircraft-rebalance-targets-2026-12-07.csv) | 2,070 |
| Water vehicles (all 345 sections, 208 paid) | [research-water-absolute-maintenance-2026-12-07](research-water-absolute-maintenance-2026-12-07.md) | [water-rebalance-targets-2026-12-07.csv](water-rebalance-targets-2026-12-07.csv) | 687 |
| Road vehicle asset-family unification (85 files, 193 sections) | [vehicle-cost-method](../vehicle-cost-method.md); [asset-families](../vehicle-cost/asset-families.md) | [road-vehicle-consistency-targets-2026-12-07.csv](road-vehicle-consistency-targets-2026-12-07.csv) | 1,070 |
| Specialist road vehicle bodies (63 files, 140 sections) | [research-special-bodies-reefer-tanker-2026-12-07](research-special-bodies-reefer-tanker-2026-12-07.md); [research-special-bodies-livestock-carcarrier-2026-12-07](research-special-bodies-livestock-carcarrier-2026-12-07.md) | [special-road-bodies-targets-2026-12-07.csv](special-road-bodies-targets-2026-12-07.csv) | 644 |

## Applied values by domain

### 1. Grid substations (`New/config/simuconf.tab`)

Both `cost_transformer` and `cost_maintain_transformer` are read by `settings_t` in whole
Simucredits and indexed on `buildings` in `New/config/prices.tab`:

- `cost_transformer = 63082` (25,000 GBP1900, `DERIVED`, corroborated by 1933 Central Electricity
  Board grid accounts at 16,200-34,800 GBP1900 and UK Power Networks 2014 grid-substation unit
  costs at 21,100-34,900 GBP1900).
- `cost_maintain_transformer = 17` (161.70 GBP1900/year, `ESTIMATE` floor from UK Power Networks
  2014 site upkeep of 24,090 GBP/site-year deflated on `buildings` to 165.31 GBP1900/year).

The updated `New/config/simuconf.tab` is copied to
`../simutrans-extended-sources/simutrans/pak128.Britain-Ex/config/simuconf.tab`.

### 2. Company headquarters (`New/hq/CompanyHeadquarters.dat`)

Headquarters buildings are priced by `cost_multiply_headquarter x level` (`cost_multiply_headquarter
= 10000` in `New/config/simuconf.tab`) and carry unscaled `maintenance` (`building_desc_t::get_maintenance`,
`hausbauer.cc` and `building_reader.cc`). `level` is registered in `New/ai/validate_evidence.py`
and [evidence-standards](../evidence-standards.md).

| Section | `hq_level` | `level` | Gross internal area (m2) | `maintenance` (raw) | Annual upkeep (GBP1900/year) |
|---|---:|---:|---:|---:|---:|
| `HQ1-1750`, `HQ1-1830`, `HQ1-1900` | 0 | 1 | 264 | 328 | 31.20 |
| `HQ1-1970` | 0 | 1 | 240 | 298 | 28.34 |
| `HQ2` | 1 | 2 | 576 | 1004 | 95.50 |
| `HQ3` | 2 | 4 | 1,200 | 2092 | 198.98 |
| `HQ4` | 3 | 8 | 2,160 | 3765 | 358.11 |

Headquarters already accept paid `staff[N]` and commuter `employment_capacity` in the engine
(`building_writer.cc`, `gebaeude.cc`, `simtool.cc`); staffing headcounts remain separate from
building fabric upkeep.

### 3. Human-powered and mounted road transport (`New/bus/`)

All three `engine_type=bio` non-horse road sections carry `runningcost=0`, `max_running_cost=0`
and calendar-based `max_months_between_overhauls` (`max_distance_between_overhauls=0`), closing all
remaining uncapped vehicle sections across the pakset:

- `New/bus/man_on_bicycle.dat` (`MailBike`): `cost=25778` (12.77 GBP1900, B.S.A. safety bicycle
  1884-85), `fixed_cost=177` (2.11 GBP1900/year, GPO 1926 control ceiling), replacement overhaul
  `25778` every `48` months.
- `New/bus/post-boy.dat` (`post-boy`): `cost=117625` (58.27 GBP1900: 55.00 hackney riding horse
  plus 3.27 saddle and bridle), `fixed_cost=3785` (45.00 GBP1900/year measured London horse keep),
  horse replacement `111024` every `84` months.
- `New/bus/livestock_driver.dat` (`LivestockDrover`): `cost=4037` (2.00 GBP1900 working dog and
  gear `ESTIMATE`), `fixed_cost=84` (1.00 GBP1900/year working dog keep `ESTIMATE`), replacement
  `4037` every `84` months; drover wages remain billed separately through `driver[5]=1`.

### 4. Horse carts, wagons, stage wagons and road trailers (`New/bus/`)

- `New/bus/carts.dat` and `New/bus/wagons.dat`: measured routine upkeep of 8.00 GBP1900/vehicle-year
  (`fixed_cost=673`, Clerkenwell Vestry 1892 and *Commercial Motor* 1909), with mail-cart capital
  aligned to the cart body (`cost=70652`).
- `New/bus/stage-wagons.dat` and `New/bus/eagle-trailers.dat`: 12.00 GBP1900/vehicle-year
  (`ESTIMATE`), with stage-wagon purchase prices aligned across cargo fits.
- `New/bus/thornycroft-amazon.dat` and `New/bus/thornycroft-q-artic.dat`: all 14 articulated
  semi-trailers assigned to the measured Freight Transport Association (FTA) 2016 motor-trailer
  maintenance line (28.40 GBP1900/year routine plus refurbishment, 75/25 running/standing split).

### 5. Roadsign upgrade cost cleanup (`New/ways/`)

Removed all 210 redundant `signal_upgrade_cost` lines across the seven files in `New/ways/` where
the upgrade price equalled the purchase price. Recompiled `ways.pak` produces byte-identical
output (SHA-256 `6BA535D9D70AFB0CCCC64198025B13670FCF54206EE1DECD4F514A3BB3EB1EFE`).

### 6. Aircraft (`New/air/**/*.dat`, 230 sections, 112 physical airframes)

Every aircraft's Direct Maintenance Cost is derived from physical class benchmarks (measured
*Aircraft Commerce* Issues 40, 44, 49, 51, 60, 61, 64, 70; BAE Systems PM 047; Hall 1974 VC10; BEA
FY1956-57 accounts) and OEW/power scaling for unmeasured classes:

- **Calendar/usage split**: monthly `fixed_cost` carries daily and weekly calendar line-and-ramp
  checks (5.8-15.0% of DMC across most classes, 23.3% for A320, 25% for airships, 50% for Concorde
  at 782 flight hours/year); per-kilometre `runningcost` and `max_running_cost` carry flight-hour,
  cycle and engine wear (38-84% of DMC, rebased with class wear multiple `M` from 1.12 to 1.36);
  heavy hangar base checks stay as absolute event amounts in `initial_overhaul_cost` and
  `max_overhaul_cost` (preserving `dh-comet-1`'s 1,000-takeoff fatigue event and unifying Vickers
  Vanguard 952 and 953 Check IV at `max_distance_between_overhauls=13799`).
- **One airframe, one cost profile**: all 112 physical airframes carry identical `cost`,
  `fixed_cost`, `runningcost`, `max_running_cost` and overhaul fields across passenger,
  high-density, mail, post, piece, cool and car-carrying variants, including list-price corrections
  on `boeing-747-8` (`4599085062`), `boeing-787-9` (`3481339144`), `airbus-a321` (`922968195`) and
  `airbus-a320` (`787514856`).

### 7. Water vehicles (`New/boats/**/*.dat`, 345 sections, 208 paid)

Every paid water vessel carries routine upkeep derived from physical vessel size (gross tonnage,
deadweight tonnage, or hovercraft all-up weight) anchored on primary marine accounts (Cranfield
1968 hovercraft model, OpCost 2004 Handysize, British Railways 1955 coastal fleet, CalMac FY2022-23
ferries, General Steam Navigation 1850-60, Grand Junction Canal Company 1879-90, Mercer 1862):

- **Split**: powered vessels (123 sections, including steamers, motor ships, diesel ferries, fast
  craft, hovercraft, tugs, motor/steam narrowboats and `TowpathTractor`) split routine upkeep 60%
  monthly `fixed_cost` and 40% per-kilometre `runningcost` and `max_running_cost` (wear multiples
  `M = 1.08-1.13`, `SRInvictaOil` matched to `SRInvicta`'s `M = 1.13` coastal steam turbine);
  sailing ships, unpowered canal barges (all four `TubBoat*` variants unified at 4.8 GT,
  `fixed_cost=336`), rowed skiffs and boat horse teams remain 100% in `fixed_cost`. Dry-docking
  and refits remain in the overhaul fields.
- **Capital and compartment fixes**: `PSIndustry*` unified to 69 GRT *Industry* of Fairlie (1814,
  `cost=7670745`), `SR-N6-Winchester` (`53876888`), `SR-N4-Mountbatten-Mk1` (`575305845`),
  `SR-N4-Mountbatten-Mk3` (`767074460`), `BHC-AP1-88_400*` (`8074467`), `BHT-150*` (`10500844`),
  `skiff-wherry-*` (`60559`); `PSPremierCovered` aligned to `PSPremier`; `RMSColumba` reclassified
  to coastal alongside `PSWaverley2`; `TTEuropeanFreight` reclassified to ferry/Ro-Pax alongside
  `POSuperEuropeanFreight`; invisible `mail-boot` and `railway-mail-locker` compartments set to
  `cost=0` and `fixed_cost=0`.

### 8. Road vehicle asset-family unification (`New/bus/`, 85 files, 193 sections; closes `A47`)

Auditing `New/bus/` established that steam-wagon upkeep uses the Commercial Motor per-kilometre
lorry ladder (`0.38 d/km x (tons/5)^0.45`), independent of purchase capital (the constant 1.25%
ratio arises because steam-wagon capital uses `tons^0.464`). The same audit found variant splits
across 85 `New/bus/` files where raw non-tonne Simutrans `payload` unit counts (`Bucher`, `meat`,
`fish`, `vegetables`, `livestock`, `Oel`, `Post`, `Autos`) or doorway seat reductions produced
divergent prices and upkeep on identical physical vehicles. Applying 1,070 validated rows in
[road-vehicle-consistency-targets-2026-12-07.csv](road-vehicle-consistency-targets-2026-12-07.csv)
unified all affected families:

- **Steam wagons (17 lorry files, 101 sections) and rigid motor lorries (14 files, 80 sections)**:
  unified every cargo variant (`Bulk`, `Long`, `Piece`, `Cool`, `Livestock`, `Fluid`/`Oil`,
  `Tanker`, `Post`, `Cars`) to the true-tonne `Bulk` (`Kohle`, 1,000 kg/unit) chassis profile;
  unified `thornycroft-steam-van.dat` to its 1.0-ton steam-van profile (`cost=605585`,
  `fixed_cost=207`, `runningcost=6`).
- **Light commercial vans (17 files, 51 sections)**: unified `Cool` and `Post` variants to each
  van's calibrated 25,000 km `Piece` light-van profile.
- **Articulated mail tractors (5 units in `large-artics.dat` and `standard-artics.dat`)**: unified
  every `*ArticMail` and `*RoadtrainMail` unit to its identical base tractor unit.
- **Horse carts, wagons, Eagle trailers, Thornycroft semi-trailers and Scammell Mechanical Horse**:
  unified `CartCool` to `CartBulk` (preserving `CartMailNew` at GBP 50), `WagonPiece`/`WagonCool`
  to `WagonBulk`, all six `EagleTrailer*` sections to `EagleTrailerBulk`, all 14 Thornycroft
  semi-trailers to their respective `Bulk` profiles, and `ScammellMechHorseTrailerPiece`
  `max_running_cost` to `10` (closing the `A18` reconciliation note).
- **Multi-door and articulated buses (28 files)**: unified 24 1-door/2-door bus pairs to each
  bus's 1-door full-seat chassis profile; aligned `Leyland_National_11(LC)`,
  `leyland-national-11-lc-2-door` and `leyland-national-2-standee` to `leyland-national-2-1-door`
  (49 seats with the +10% maintenance comment adjustment); rebased `MercedesCitaroG(Front)`
  (49 combined seats) and `WrightStreetcar(Front)` (42 combined seats) on the complete-bus ladder
  and zeroed `initial_overhaul_cost` and `max_overhaul_cost` on both zero-cost rear sections.

### 9. Specialist road vehicle body add-ons (`New/bus/`, 63 files, 140 sections)

Applying 644 validated rows in
[special-road-bodies-targets-2026-12-07.csv](special-road-bodies-targets-2026-12-07.csv) added
researched era-specific capital multipliers and physical-driver annual upkeep add-ons above each
chassis's general-freight base (`pack-horses.dat` and `livestock_driver.dat` excluded):

- **Refrigerated and insulated (`Cool`, 60 sections)**
  ([research-special-bodies-reefer-tanker-2026-12-07](research-special-bodies-reefer-tanker-2026-12-07.md)):
  1750 horse carts/wagons/stage wagons (3 sections: capital `x1.15`, `+0.50` GBP1900/year fixed);
  pre-1950 unrefrigerated insulated boxes (36 sections: capital `x1.25`, `fixed_cost x1.08`);
  post-1950 mechanically refrigerated light vans (11 sections: capital `x1.55`, `+5.87` GBP1900/year
  fixed from CoolKit UK contract + DVSA ATP), rigid lorries (6 sections: capital `x1.40`, `+6.14`
  GBP1900/year fixed) and semi-trailers (4 sections: capital `x2.00` from Schmitz Cargobull 2026
  SKO 24 vs dry box, `+6.48` GBP1900/year fixed bounded by BS Trailers UK hire pair). Transport
  Refrigeration Unit donkey-engine diesel and pre-1950 ice are excluded from maintenance fields
  per the single-source rule.
- **Road tankers (`Tanker`/`Fluid`/`Oil`, 31 sections)**: pre-1950 mild-steel/gravity rigid &
  steam wagons (20 sections: capital `x1.25`, `+2.00` GBP1900/year fixed) and early trailers (3
  sections: capital `x1.50`, `+2.50` GBP1900/year fixed); post-1950 multi-compartment alloy/ADR
  rigid tankers (4 sections: capital `x1.25`, `+3.69` GBP1900/year fixed) and semi-trailers (4
  sections: capital `x2.00` anchored on Kässbohrer 42,000 L alloy tanker vs Schmitz dry box,
  `+4.91` GBP1900/year fixed from DVSA ADR, 2/3/6-year tank/PSSR inspections and pump/valve
  upkeep).
- **Livestock carriers (`Livestock`, 38 sections)**
  ([research-special-bodies-livestock-carcarrier-2026-12-07](research-special-bodies-livestock-carcarrier-2026-12-07.md)):
  pre-1950 timber containers on drawbar/early semi-trailers (6 sections: capital `x1.18`, `+3.00`
  GBP1900/year at 40/60 fixed/running; `EagleTrailerLivestock` at 10,000 km/year) and rigid
  lorries/steam wagons (22 sections: capital `x1.26` from 1959 Banbury £640 timber vs 1963 BMC
  platform, `+8.00` GBP1900/year at 40/60); post-1950 aluminium multi-deck rigid lorries (6
  sections: capital `x1.42` from Banbury £1,175 & 1984 Houghton's Parkhouse, `+12.00` GBP1900/year
  at 40/60) and semi-trailers (4 sections: capital `x1.60`, `+25.00` GBP1900/year at 40/60 for
  cleansing/disinfection consumables and deck/ramp repairs, excluding driver wash time in
  `config/staff.tab`).
- **Car transporters (`Cars`, 11 sections)**: 1913-1947 1-car and 2-car ramp flatbeds (7 sections:
  capital `x1.07`, `+2.00` GBP1900/year fixed); 1955-1987 multi-deck hydraulic semi-trailers (4
  sections: capital `x1.85` from 1960/1964 and 2025 UK new car-carrier vs curtainsider ratios,
  `+14.00` GBP1900/year at 60/40 fixed/running from 2026 LOLER examination and hydraulic service
  rates).
- **Overhaul scaling**: trailer overhauls scale with the body capital multiplier (preserving the
  0.33 works-refurbishment share); powered rigid vehicle overhauls scale by
  `(A_base + upkeep_add_on) / A_base`.

### 10. Capital-proportional detector and asset-family registry

- `New/ai/cost-balancing/audit_capital_proportional.py` scans `maintenance`, `fixed_maintenance`
  and `fixed_cost`, excludes dormant `New/livery-trains/`, and applies ratio `0.24` to roadsign
  `maintenance` and `24.0` to all other objects.
- `New/ai/cost-balancing/capital-share-explanations-2026-12-07.csv` records all 392 matches across
  the pakset (`281 measured-absolute`, `111 driver-rate`), confirming zero unexplained capital-share
  recurring costs remain.
- `New/ai/cost-balancing/vehicle_families.py` extends road `body_type()` to all road vehicles so
  each specialist body forms a distinct asset family; regenerated
  `New/ai/cost-balancing/vehicle-families.csv` holds `3,793` rows, `3,398` families and `194`
  multi-member families (registering `BR-Class69`, `BR-Class74`, `BR-Class93`, `BR-Class99`).

## Verification

All gates ran against the live working tree on 2026-12-07:

- `py -3 New/ai/validate_evidence.py <target.csv> --require-differentiation`: 4,600 rows across all
  seven new target CSVs; 0 errors, 0 warnings.
- `py -3 New/ai/cost-balancing/audit_capital_proportional.py`: 392 explained (`281 measured-absolute`,
  `111 driver-rate`), 0 unexplained; exit 0.
- `py -3 New/ai/cost-balancing/vehicle_families.py --check`: 3,793 vehicles, 3,793 registry rows,
  194 multi-member families, 0 defects; exit 0.
- `py -3 New/ai/cost-balancing/validate_vehicle_families.py`: 179 multi-member families checked,
  0 defects; 8 trailer floor stems, 0 defects; exit 0.
- `py -3 New/ai/cost-balancing/validate_traction_maintenance.py`: 3,669 vehicles, `duty_failures=0`,
  `structural_and_series_failures=0`, `failures=0`; exit 0.
- `py -3 New/ai/cost-balancing/audit_running_cost_cap.py`: 3,669 vehicle sections, 0 uncapped;
  exit 0.
- `py -3 New/ai/validate_field_semantics.py`: 0 live errors, 0 live warnings (31 dormant errors in
  uncompiled `New/livery-trains/`); exit 0.
- Compilation (`Makeobj-Extended.exe` into `../simutrans-extended-sources/simutrans/pak128.Britain-Ex/`):
  `ways.pak`, `hq.pak`, `bus.pak`, `air.pak`, `air.air192.pak`, `air.air256.pak`, `boats.pak`,
  `boats.boats192.pak`, `boats.boats224.pak` and `boats.holds.pak` compiled with exit 0.
- Engine smoke test (`Simutrans-Extended-debug-optimised.exe -use_workdir -singleuser -objects
  pak128.Britain-Ex -generate_map -map_size 64,64 -nosound -nomidi -log`): `MAP-GEN: PASS
  size=64x64 seed=1 towns=0 (cities=0 factories=0)`, exit 0, 0 errors or warnings in `simu.log`.
