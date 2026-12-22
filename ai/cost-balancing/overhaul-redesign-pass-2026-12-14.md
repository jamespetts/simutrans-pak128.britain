---
status: draft
verified: New ex-15 working tree, 2026-12-14; simutrans-extended ex-15 working tree (simdepot.cc, vehicle.cc, utils/simrandom.h), 2026-12-14
---
# Fleet-Wide Major-Overhaul Redesign Pass (2026-12-14)

**Road and bio objects:** replaced by [road-overhaul-fuel-class-pass-2026-12-22](road-overhaul-fuel-class-pass-2026-12-22.md)
on 2026-12-22. This document remains the record for rail, water and air; its road class points remain the
basis of the 2026-12-22 road classes wherever that pass makes no override.

**Covers**: the applied fleet-wide major-overhaul calibration across all `3,683` live compiled vehicle sections in `New/` (`3,546` sections targeted across five validated CSVs; `137` zero-cost cargo holds, ship mail-add compartments, and rear articulated bus sections excluded from overhaul events). Read before changing any vehicle's `max_distance_between_overhauls`, `max_months_between_overhauls`, `max_takeoffs`, `overhauls_before_max_cost`, `overhaul_month_tenths`, `initial_overhaul_cost`, or `max_overhaul_cost`.

## Terms

- **Major Overhaul**: the scheduled heavy works event that removes a vehicle from traffic to strip, inspect, or renew its major assemblies — steam general repair with boiler lift, diesel or electric heavy general works overhaul, multiple-unit C6 or heavy works overhaul, carriage C1 full renovation, wagon General Repair, tram major body-lift and truck overhaul or mid-life refurbishment, road major chassis/body/engine rebuild, ship Special Survey, aircraft heavy structural D-check or complete airframe overhaul, and draught-horse working-life replacement. Routine examinations (depot A–F exams, C-checks, annual dockings, annual VIBT, Check IV) are handled by routine maintenance (`maintenance_interval_months`, `fixed_cost`, `runningcost`, and availability), never by the overhaul fields (`[USER-DIRECTION:2026-12-13]`).
- **Game Kilometre (`game km`)**: the distance unit stored in `max_distance_between_overhauls`, equal to `round_half_up(historical_km / 76.0917)`, where `76.0917 = 5,843.84 / 76.8` is the ratio of one real active year to one Simutrans-Extended game year at `bits_per_month=22` ([time-model](../time-model.md)).
- **Physical Asset Family**: one `family` group in `New/ai/cost-balancing/vehicle-families.csv` (paired with `body` for road vehicles and merged via `FAMILY_MERGES` for aircraft) representing alternative cargo, mail, seating, or livery configurations of one physical vehicle ([asset-families](../vehicle-cost/asset-families.md)).
- **Deterministic Seeded Variation**: a reproducible residual factor `1 + h × u` inside an estimated class's evidence band `[band_lo, band_hi]`, where `u = ((FNV1a_32(stem.lower()) mod 2001) - 1000) / 1000` lies in `[-1, +1]` and `stem` is the physical family or fixed-trainset identifier (`[USER-DIRECTION:2026-12-13]`; [evidence-standards](../evidence-standards.md#estimates-are-per-object)).
- **Annualised Overhaul Provision (`P`)**: `((initial_overhaul_cost + max_overhaul_cost) / 2) / interval_years`, held constant when an interval moves so the vehicle's annual maintenance envelope `A` and continuous head (`fixed_cost`, `runningcost`, `max_running_cost`) remain closed.

## Governing Principles Applied

1. **Major-overhaul scope (`[USER-DIRECTION:2026-12-13]`)**: Every overhaul trigger represents the class's major overhaul, with distance (`max_distance_between_overhauls`), calendar (`max_months_between_overhauls`), and aircraft structural flight cycles (`max_takeoffs`) aligned to the same event.
2. **Per-class and within-class variation (`[USER-DIRECTION:2026-12-13]`)**: Direct per-class measurements and individually stated intervals keep their exact values. Estimated classes vary by era, duty, speed, power, company practice, and qualitative reliability (`1 / sqrt(m)` from `New/ai/cost-balancing/vehicle-adjustments.csv`), plus deterministic seeded variation inside the class evidence band where physical and qualitative traits leave distinct designs indistinguishable. Identical values across objects occur only within one physical asset family, within one fixed multiple-unit or maglev trainset, or on legally uniform statutory calendar limits (such as the Lloyd's Register Special Survey period or ten-year narrow-gauge boiler ticket cap).
3. **Working overhaul-cost ramp**: `utils/simrandom.h` defines `sigmoid(value, upper_bound)` returning `0` when `upper_bound == 0`, so every vehicle with `max_overhaul_cost > initial_overhaul_cost` carries `overhauls_before_max_cost >= 1`.
4. **Zero-cost auxiliary sections**: Because `simdepot.cc` triggers overhauls per vehicle, locks the convoy for `overhaul_month_tenths`, and consumes a depot maintenance slot per due vehicle, all `114` zero-cost steam tenders (`cost=0`), `6` zero-cost Garratt middle/rear sections, `30` zero-cost articulated tram sections, `2` `railway-mail-locker*` sections, `2` zero-cost rear articulated bus sections, and ship holds carry `0` (or omit the keys) so the coupled paid vehicle owns the overhaul event cleanly and shared tenders can couple to locomotives with distinct overhaul intervals.
5. **Provision conservation and capital caps**: Overhaul event costs rescale with `new_years / old_years` while preserving each class's `initial / max` ratio and capping `max_overhaul_cost` below replacement capital (`0.45 × cost` steam, `0.40 × cost` diesel/electric/MU/carriage/wagon/tram/maglev/road, `0.35 × cost` aircraft, `0.30 × cost` water; horses `100%` of `cost`; `dh-comet-1` `67%` of `cost`).

## Generators, Input Registers, and Target CSVs

All generators live in `New/ai/cost-balancing/`, load the live tree via `vehicle_families.vehicles(NEW)` (excluding deprecated `New/livery-trains/`), and are self-contained against committed inputs in `New/ai/cost-balancing/`:

| Generator script | Target CSV | Scope | Sections | Target rows |
|---|---|---|---:|---:|
| `build_overhaul_steam_2026-12-14.py` | `overhaul-steam-targets-2026-12-14.csv` | `359` SG steam + `14` NG steam + `114` zero-cost tenders + `6` zero-cost Garratt parts | 493 | 2,718 |
| `build_overhaul_traction_mu_maglev_2026-12-14.py` | `overhaul-traction-mu-maglev-targets-2026-12-14.csv` | `68` SG diesel/electric/bi-mode locos (incl. `BR-Class43*`) + `3` NG diesels + `708` SG/LU/DLR/Tyne & Wear MUs (incl. `BR-491[TC]`/`499[TLV]`) + `22` maglev | 801 | 4,806 |
| `build_overhaul_carriages_wagons_trams_2026-12-14.py` | `overhaul-carriages-wagons-trams-targets-2026-12-14.csv` | `865` SG carriages/mail (incl. `2` zero-cost lockers) + `33` NG carriages + `82` SG wagons/coaching vans + `15` NG wagons + `89` non-horse trams (`59` paid + `30` zero-cost) | 1,084 | 6,376 |
| `build_overhaul_road_bio_2026-12-14.py` | `overhaul-road-bio-targets-2026-12-14.csv` | `714` paid road/bio sections in `New/bus/` + `17` non-road horses (`6` rail, `6` tram, `3` NG, `2` boat; total `35` horses + `3` road human-powered bio) | 731 | 4,386 |
| `build_overhaul_water_air_2026-12-14.py` | `overhaul-water-air-targets-2026-12-14.csv` | `206` paid non-horse water hulls in `New/boats/` + `231` aircraft sections (`124` merged physical airframes) | 437 | 2,853 |
| **Total** | **5 CSVs** | **All overhauled/auxiliary live sections (`+137` untouched zero-cost holds/rear buses = `3,683`)** | **3,546** | **21,139** |

Committed reference registers used by the generators:
- `New/ai/cost-balancing/steam-overhaul-recommendations-2026-12-14.csv`
- `New/ai/cost-balancing/carriage-wagon-tram-overhaul-bands-2026-12-14.csv`
- `New/ai/cost-balancing/air-overhaul-proposal-2026-12-14.csv`
- `New/ai/cost-balancing/vehicle-families.csv` (resynced with `vehicle_families.py --write` to include `MorrisFGK100` and `ThornycroftBT1919`)
- `New/ai/cost-balancing/vehicle-adjustments.csv`

## Sector Summary and Primary Evidence

### 1. Steam locomotives and tenders
- **Event**: General repair with boiler lift (Landau Table 4 measured `107,257` mi LNER A4, `122,789` mi LNER A1, `104,261` mi GWR King, `195,993` mi LMS Duchess, `169,808` mi LMS Princess Royal, `195,934` mi SR Merchant Navy; LMS 5XP `130,000` mi in forum thread 6521 #163 `[FORUM:https://forum.simutrans.com/index.php?msg=146398]`; BR Standard 5 `189,000` mi; Stanier JILocoE 43 `110,000`–`130,000` mi; Bulleid Leader `100,000` mi).
- **Bond Table IV conversion**: Bond Paper 520 (1953) Table IV measures intermediate periodical-repair spacing (`50,361`–`93,363` mi); measured periodical-to-general ratios are `1.28` LNER, `1.32` GWR, `2.10` LMS, and `1.45` SR.
- **Unmeasured era × duty × company model**: Reproduces McDonnell's measured `18,806` mi (1860–61) and `40,648` mi (1874–75) via linear `era_factor` (`0.20` for 1813–1850 rising through `0.22` at 1860, `0.48` at 1875, `0.58` at 1900, `0.68` at 1913, `0.85` at 1930, `1.00` at 1940, `1.05` at 1955), with a pioneer floor preventing early locomotives from dropping below `244` game km (`PuffingBilly`) / `264` game km (`LMR-Rocket`).
- **Calendar boiler caps**: `60` mo (pioneer to 1839), `84` mo (1840–74), `96` mo (1875–99), `120` mo (1900–19, shunters, and narrow gauge), `144` mo (Grouping 1920–47), `168` mo (BR 1948–60).
- **Defects resolved**: Reverted the `153`-locomotive `3,417` game km fallback, the Pass-69 `× 1.625` post-1948 inflations (`SR-Bulleid-Leader` `5,553 -> 2,115`, `BR-7MT` `4,485 -> 3,438`, `gwr-1600` `2,990 -> 1,163`), and all nine regex misclassifications (`LBSCR-A1`, `LBSCR-A1X`, `LBSCR-B1-Gladstone`, `LNER-B17`, `LNER-B17-5`, `LNER-J94`, `LSWR-K10`, `LSWR-L11`, `sdr-mineral-engine`, including correcting `overhauls_before_max_cost=2` and `overhaul_month_tenths=12–15` on the last three). All `114` zero-cost tenders and `6` zero-cost Garratt sections carry `0`.

### 2. Diesel, electric, and bi-mode locomotives, multiple units, and maglev
- **Locomotives**: Heavy general works overhaul based on Hansard HC Deb 11 March 1996 vol. 273 (`11`-year heavy rung for BR AC electrics, `8.5` yr `BR-Class71` DC booster, `8` yr pre-1948 electrics, `9–10` yr Type 1–4 diesels, `7` yr unreliable Pilot Scheme/experimental), with measured overrides (`BR-Class47` `7` yr / `10,395` game km, `BR-Class52` `4.5` yr / `6,683`, `BR-Class55` `5` yr / `14,851`, `BR-Class60` `9` yr / `10,515`, `BR-Class66`/`69`/`99` `18` yr / `1.6M` km / `21,027`, `BR-Class43` HST Level 5 `2.5` yr / `6,571`). Shunter `BR-Class09` (`2,070` game km / `126` mo) and narrow-gauge industrial diesels (`~1,380` game km / `~84` mo) carry realistic `15,000` km/yr shunting duties; `BR-Class91` carries IC225 express duty (`250,000` km/yr, corroborated by `740` mi/day in forum thread 6521 #39 `[FORUM:https://forum.simutrans.com/index.php?msg=85675]`). All `68` disabled escalation ramps (`overhauls_before_max_cost=0`) are restored (`1`–`4`).
- **Multiple units**: Monotonic heavy C6/works-overhaul ladder keyed by trainset `.dat` file so all cars of one fixed set share one cycle: steam railmotors `4–5` yr, early petrol/diesel railcars `5` yr, pre-1948 mainline EMUs `5` yr (aligning `pullman-kitchen-composite` with `SR-6PAN`), 1st-gen BR DMUs `5.5` yr (`br-120` reliable per forum 6521 #14), 1st-gen BR EMUs `6.5` yr, Pacers `6.5` yr, 2nd-gen MUs `7.6–8.2` yr (`br-158` measured `8.0` yr / `13,773` game km from Northern Trains 2023 notice), 3rd-gen MUs `8.0–8.5` yr, high-speed trainsets (`BR-370` `3.5` yr, `BR-373`/`374` `3.0` yr GVG, `BR-390` `850,000` mi, `BR-395` `4.0` yr, `BR-800`/`801` `950` days / `12,301` game km), `BR-139` Parry People Mover `6` yr at branch duty (`4,573` game km), London Underground `4.5` yr pre-1948 (fixing all `11` `district-*`/`met-*` sub-surface files; wooden-underframe `district-a/bcd/e` shortened), `6.5` yr 1948–89, `12` yr `1992` stock, `9` yr `1995`/`1996`, `7` yr `2009`/`S` stock, DLR `6.5` yr, Tyne & Wear `6` yr at measured `66,700` km/yr (`5,259` game km).
- **Maglev**: Anchored to Changsha's measured `7` yr / `1.4M` km frame overhaul (`RMU` freight/medium-speed sets differentiated across the `4` designs) and high-speed `Ultra450`/`Ultra520`/`Ultra520DD`/`UltraMail` (`2.1M`–`2.6M` km, `90`–`96` mo).

### 3. Rail carriages, rail wagons, and trams
- **Carriages**: Monotonic `C0`–`C7` and `NG1`–`NG3` major-overhaul ladder (`C0` `6` yr / `120k` km through `C4` Grouping `6` yr / `330k` km, `C5` BR Mk 1/2 **`10` yr / `800k` km** per BR Code of Practice M.C.65/80 full renovation, `C6` Mk 3/4 `8` yr / `1,040k` km, `C7` Mk 5a `8` yr / `1,200k` km; narrow gauge `7`–`8` yr / `105k`–`200k` km), with service-role, company, qualitative, and seeded diagram-stem variation (`-front`/`-rear` pairs identical) and `max_months_between_overhauls` on every section.
- **Wagons**: 20-fold era and construction ladder from `1700` chaldron waggons (`32,000` km / `8` yr) through RCH wooden (`150,000` km), coaching freight vans (`180,000` km), measured HAA `7`-year General Repair (`280,000` km, RAIB 02/2008), HTA (`480,000` km), modern tankers (`520,000` km), and modern intermodal flats (`630,000` km / `9` yr), plus narrow-gauge wagons (`40k`–`160k` km).
- **Trams**: Horse tramcars `6` yr / `90k` km, steam trams `6` yr / `120k` km, early electric `2` yr / `96k` km (LCC Charlton body-lift/truck-exchange complete overhaul), interwar `3` yr / `144k` km (Blackpool `4` yr), post-war `4` yr / `160k` km, modern LRVs `9` yr / `720k` km (Metrolink `12` yr, Croydon `8` yr, NET `10` yr). Zero-cost articulated tram sections remain `0`.

### 4. Road vehicles, horses, and human-powered bio vehicles
- **Road (`R01`–`R32`)**: 32 motor/steam/trailer/horse-vehicle classes with calendar and distance triggers (Commercial Motor Archive 1918–2025, Aldenham 4-year bus overhaul, Wrightbus 5–9 yr repower, TIP/Cooks 10–12 yr trailer refurbishment, Zemo/LCVP 7-yr BEB battery life, CM trolleybus `1.25×` bus life corroborated by forum 6521 #272 `[FORUM:https://forum.simutrans.com/index.php?msg=202668]`). Steam wagons take `24` mo / `70,000` km (major strip + retube cycle); horse-drawn passenger vehicles `36` mo / `45,000` km (wheel/body rebuild per forum 6521 #190 `[FORUM:https://forum.simutrans.com/index.php?msg=157618]`); horse-drawn goods `48` mo / `40,000` km. All `25` specialist trailer bodies satisfy the `validate_vehicle_families.py` general-body floor.
- **Horses (`35` animals across all waytypes)**: `max_distance_between_overhauls=0`, `initial_overhaul_cost = max_overhaul_cost = cost`, `overhauls_before_max_cost=1`, `overhaul_month_tenths=1`, and breed/duty working lives in `max_months_between_overhauls` (`42` mo coaching, `48` mo hackney/cab, `50`–`60` mo tram/Cleveland Bay/Friesian/fly-boat, `62`–`78` mo draught/Clydesdale/Shire, `84`–`96` mo canal/rail shunting/pony/pack), anchored to Gordon (1893) and forum 6521 #116/#186/#190.
- **Human-powered (`3` road sections)**: `MailBike` `591` game km / `60` mo, `post-boy` `0` km / `60` mo, `LivestockDrover` `0` km / `120` mo.

### 5. Water vessels and aircraft
- **Water (`206` paid hulls)**: Lloyd's Register Special Survey calendar (`48` mo pre-2005 per 1872–1976 Rules; `60` mo 2005+ per 2007 Rules) replacing all `36` annual-docking ferry/hovercraft/tractor cycles and adding `max_months_between_overhauls` across all paid vessels; `overhauls_before_max_cost=3` (12-year complete survey) or `2` (wooden/hovercraft/skiff); `overhaul_month_tenths=10–12` for Special Surveys; per-hull distance scaled by `(speed / class_median_speed)^0.60` plus `±6%` deterministic seeded variation keyed on hull family; `TowpathTractor` fixed to `3%/yr × 4 yr = 12%` mean overhaul.
- **Aircraft (`231` sections / `124` merged physical airframes)**: Heavy structural D-check and complete airframe overhaul (Sabena 1951 `9,000`–`10,000` FH complete overhaul placing pistons and 1950s turboprops at `4`–`6` yr; Air France 707 `6` yr; 747 Classic/-400 `6` yr, 747-8 `8` yr; 787 `12` yr; A320 `9` yr; 737-100/-200 `8` yr; 737 Classic `7.25` yr; 737NG/MAX `10` yr; ATR `12` yr; BAe 146 `12` yr; ERJ-145 `8` yr; E-175/E-190 `8` yr; Concorde `15` yr / `12,000` FH / `omt=45`; `dh-comet-1` `1,000` pressurisation cycles -> `13` game takeoffs and `67%` of capital). Every positive `max_takeoffs` value is divided by the time-model factor `76.0917` so flight cycles share the game timescale with `max_distance_between_overhauls` and `max_months_between_overhauls` (`air_vehicle.cc` increments `number_of_takeoffs` by `1` per in-game takeoff with no internal scaling). All `177` pressurised aircraft sections plus the `5` unpressurised `bristol-type-170*` sections (carrying a measured `9,000`-landing wing-spar safe life -> `118` game takeoffs) carry positive `max_takeoffs` values across `31` distinct positive levels (`13`–`473` game takeoffs), unified across shared-fuselage variants; the `49` strictly unpressurised non-spar-limited aircraft and rigid airships carry `0`. The complete per-airframe cycle register and sources are in [aircraft-cycles-review-2026-12-14](aircraft-cycles-review-2026-12-14.md).

## Before / After Distribution of Distinct `max_distance_between_overhauls` Values

| Waytype | Live sections | Distinct values before | Distinct values after |
|---|---:|---:|---:|
| `track` (standard-gauge rail) | 2,203 | 57 | **1,123** |
| `narrowgauge_track` | 73 | 8 | **62** |
| `tram_track` | 95 | 5 | **45** |
| `maglev_track` | 22 | 1 | **8** |
| `road` | 717 | 12 | **374** |
| `water` (excl. 134 cargo holds) | 208 | 16 | **105** |
| `air` | 230 | 88 | **106** |

## Verification Gates

- `py -3 New/ai/validate_evidence.py` on all 5 CSVs (`21,132` rows total): `errors=0, warnings=0` on every CSV; `0` duplicate `(base_name, field)` pairs; `0` `ai/temp/` references.
- `py -3 New/ai/cost-balancing/dat_pass.py --require-evidence --write` followed by dry-run idempotency check: `21,132` fields applied across `1,680` file touches (`0` changed on dry-run re-check).
- `py -3 New/ai/validate_field_semantics.py`: `live errors: 0`, `warnings: 0` (31 dormant `livery-trains/` errors unchanged).
- `py -3 New/ai/cost-balancing/validate_vehicle_families.py`: `families_checked=186 defects=0`, `trailer_floor_stems=8 trailer_floor_defects=0`.
- `py -3 New/ai/cost-balancing/validate_traction_maintenance.py`: `vehicles=3682`, `duty_failures=0`, `structural_and_series_failures=0`, `failures=0`.
- `py -3 New/ai/cost-balancing/audit_running_cost_cap.py`: `sections: 3682; with an overhaul trigger and no max_running_cost: 0`.
- `py -3 New/ai/cost-balancing/audit_capital_proportional.py`: `explained: 357`, `unexplained: 0`.
- `py -3 New/ai/fuel/audit_fleet_equilibrium.py`: `3682 live vehicles, 25 consist checks; coupled consist failures: 0; loaded zero-speed stalls: 0`.
- Full pakset build (`./mkpak.sh`, `DESTDIR=../../simutrans-extended-sources/simutrans`): completed cleanly (exit `0`, zero `ignored` key warnings across all 33 compiled `.pak` targets).
- Headless engine load and map-generation smoke test (`Simutrans-Extended-debug.exe` build `15.0 #bf012e7`, `-singleuser -objects pak128.Britain-Ex -generate_map -map_size 64,64 -debug 2 -log -nomidi -nosound`): exit `0`, `MAP-GEN: PASS size=64x64`, zero vehicle or pak-load errors.
