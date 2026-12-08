---
status: draft
verified: New working tree @ 2026-12-08 (post-remediation); simutrans-extended ex-15 build #0b9287b
---
# Forensic audit and post-mortem: Issue #179 and fleet-wide physics pass (2026-12-08)

**Covers**: the mandatory section 9 post-mortem ([verification-protocol](../verification-protocol.md)) triggered by GitHub issue #179 (`jamespetts/simutrans-pak128.britain#179`: `[ex-15] Rolling resistance was applied to horses`), the root-cause audit across all 3,669 live vehicle objects in `New/`, the Gate 2 and fleet-equilibrium gate repairs, and the 783-row applied correction set in [issue179-physics-corrections-2026-12-08.csv](issue179-physics-corrections-2026-12-08.csv).

## Terms

- **Equilibrium Speed**: the steady level-ground speed at which a consist's available tractive force from `vehicle_desc_t::loaded()` equals total rolling and aerodynamic or hydrodynamic resistance from `adverse_summary_t::finalize()`.
- **Hold Module**: a separate `obj=vehicle` section (typically in `New/boats/holds/` or named `*AddMail`) coupled to a parent vessel or carriage solely to add freight or mail capacity inside the parent body.
- **Literal Transmission Efficiency**: the mechanical or electrical drivetrain efficiency between published shaft or battery power and wheel or rail output, stored in the `.dat` `gear` field (defined in [land-transmission-audit](land-transmission-audit.md) section 2.3).
- **Non-Wheeled Biological Traction**: a `waytype=road` or `waytype=water` vehicle with `engine_type=bio` that moves on hooves or feet rather than wheels (draught horses, pack horses, towpath horses, drovers and post-boys).
- **Road Way Base Friction**: the constant `0.004` rolling-resistance baseline added by the engine (`get_friction_of_waytype(road_wt)`) to every road vehicle's per-vehicle `rolling_resistance` field.
- **Water Drag Fallback**: the `25.0 N/(m/s)^2` coefficient returned by `vehicle_desc_t::get_air_resistance()` on `waytype=water` whenever a descriptor stores `air_resistance=0` or omits the key ([engine-bugs](../engine-bugs.md) section 7).

## 1. Triggering defect and root cause

GitHub issue #179 reported that commit `002e508` wrote `rolling_resistance=110` (`0.0110` vehicle-only; `0.0150` total with the `0.004` Road Way Base Friction) onto road draught horses, overwriting deliberate `rolling_resistance=0` overrides. Under the exact engine movement equations (`convoy.cc` and `descriptor/vehicle_desc.cc`), a consist of three Clydesdale horses pulling `OmnibusDoubleGardenseat` dropped in Equilibrium Speed from `11.0 / 11.0 km/h` (empty / loaded) to `10.1 / 7.1 km/h`, and `LivestockDrover` stalled completely at `0.0 km/h` when loaded.

Full-fleet forensic inspection across all 3,669 live vehicle objects identified a two-part root cause:

1. **Coarse classification in bulk generation scripts.** Scripts in the 2026-12-03/04 fuel and drag passes assigned values by `waytype`, `intro_year` cutoff, directory path or substring match, ignoring physical vehicle nature. That overwrote intentional `0` overrides and misclassified Non-Wheeled Biological Traction, towpath vehicles, Hold Modules, pre-1928 pneumatic-tyred buses, 1928 solid-tyred steam wagons, non-displacement river catamarans, rebuilt heritage trams, lightweight and streamlined railcars, electric maglev propulsion, battery drivetrains, semi-trailers and zero-length articulated middle sections.
2. **Gate blind spots.** `New/ai/validate_field_semantics.py` returned early whenever a vehicle lacked `engine_type` (`if modes == 0: continue`), skipping scalar checks on all unpowered trailers, carriages, wagons and Hold Modules, and omitted invariants for `rolling_resistance`, water-domain resistance, Hold Module drag suppression and electric maglev `fuel_per_kwh`. The engine harness `physics_probe.cc` tested 132 fixed scenarios alone, leaving fleet-wide Equilibrium Speed regressions and loaded stalls unscreened.

## 2. Gate repairs

Both gates are repaired before applying any `.dat` correction:

- **Field-semantics gate (`New/ai/validate_field_semantics.py`)**: runs scalar checks on every vehicle section (powered and unpowered), and enforces eight invariant families:
  1. Non-wheeled road `engine_type=bio` objects (all road `bio` except `MailBike`) declare `rolling_resistance=0`.
  2. Canal towpath vehicles (`BoatHorsesSingle`, `BoatHorsesFly`, `TowpathTractor`) carry `fuel_model=1`, omit `water_resistance`, and (for horses) declare `rolling_resistance=0`.
  3. Solid-tyred post-1927 steam wagons (`waytype=road`, `intro_year >= 1928`, `speed <= 20`, `way_wear_factor >= 5000`) carry solid-tyre rolling resistance above `55`.
  4. Water Hold Modules (`boats/holds/*` on `water` and `*AddMail` / `*(AddMail)`) omit `water_resistance` and declare `air_resistance=1` to suppress the Water Drag Fallback.
  5. Zero-length, zero-weight land modules (`mail-boot`, `railway-mail-locker*`, `Garrett-*-middle`) declare `air_resistance=1`.
  6. Displacement `water_resistance` appears only on `waytype=water` with `fuel_model` in `{0, 2}` and stays within the plausible hull ceiling (`<= 500000`).
  7. Unpowered road trailers with `speed >= 20` declare standalone drag (`air_resistance >= 150`) consistent with the engine's `20%` trailing-drag share (`trailing_drag_percent_road = 20`).
  8. Electric `maglev_track` vehicles declare `fuel_per_kwh` within the linear-motor range (`1000`–`1500` Wh/kWh).
- **Fleet equilibrium pre-gate (`New/ai/fuel/audit_fleet_equilibrium.py`)**: evaluates Equilibrium Speed under the exact engine equations across all 3,669 live vehicles (screening for any loaded zero-speed stall), 18 coupled and standalone benchmark consists (including the Issue #179 horse omnibus consist), and 3 water hull-plus-hold drag checks.
- **Hull classifier (`New/ai/fuel/water-root-cause/hull_model.py`)**: moves `thamesline` to `NONDISP` and excludes `towpath`, `boathorses` and `addmail` via `NONHULL`.

## 3. Applied fleet corrections

All 783 field rows in [issue179-physics-corrections-2026-12-08.csv](issue179-physics-corrections-2026-12-08.csv) pass `New/ai/validate_evidence.py --require-differentiation` (`0` errors, `0` warnings) and are applied across 247 `.dat` files, together with removal of 7 erroneous `water_resistance` keys and cleanup of 53 stale incremental-drag comments in road trailer files:

| Scope | Objects | Applied correction | Primary verification |
|---|---:|---|---|
| Non-wheeled road biological traction and `MailBike` | 21 | `rolling_resistance=0` on 13 draught horses, 5 pack horses, `LivestockDrover` and `post-boy`; `rolling_resistance=15` (`0.0055` total) on `MailBike` | `3x Clydesdale + OmnibusDoubleGardenseat` `11.0/11.0 km/h`; `LivestockDrover` `5.0/5.0 km/h` |
| Road tyre-era boundaries | 37 | `rolling_resistance=110` on 12 solid-tyred 1928 Sentinel DG4/DG6 wagons; `rolling_resistance=55` on 23 documented pre-1928 pneumatic buses, coaches and trolleybuses; `rolling_resistance=15` on 2 `LeylandT45Roadtrain*` radial tractors | Commercial Motor 1925–1928, *The World's Carriers* 15 Sep 1926, RTHA Journal 107, pakset `way_wear_factor` |
| Towpath traction and Hold Modules | 140 | `fuel_model=1`, `air_resistance=64`/`71`/`220`, `water_resistance` removed on `BoatHorsesSingle`, `BoatHorsesFly` (`rr=0`) and `TowpathTractor` (`rr=55`, `fuel_ref_weight=50`); `air_resistance=1` (and `water_resistance` removed on 3 Brunel mail holds) across all 134 water Hold Modules; `air_resistance=1` and host `rolling_resistance` (`110`/`19`) on `mail-boot` and `railway-mail-locker*` | `BoatHorsesFly + FlyboatMail` `18.0/18.0 km/h`; zero phantom `25.0 N/(m/s)^2` hold drag |
| Water non-displacement craft, documented hull particulars and payload-unit mass fixes | 27 | `ThameslineRiverbus` moved to `fuel_model=3`, `air_resistance=985` (`water_resistance=1452649` removed); `TyneFerry` updated to Mid-Tyne Ferry No. 3 particulars (`20 km/h`, `L=22.86 m`, `B=5.52 m`, `fuel_ref_weight=72`, `water_resistance=21198`, `fuel_per_km=857`, `range=7000`); `SeineNetterDiesel` updated to 65 ft seiner hull speed (`20 km/h`, `L=19.81 m`, `B=5.67 m`, `water_resistance=29017`, `fuel_per_km=1896`, `range=2637`); 24 water hulls re-derived at true laden mass (`weight + payload * weight_per_unit / 1000`) | *Maritime Reporter* June 1989 p.99, `tynebuiltships.co.uk`, National Historic Ships #1603 (`Britannia`), `New/goods/*.dat` |
| Electric maglev propulsion | 22 | `fuel_per_kwh=1176` (`1000 / 0.85` electric linear motor, replacing stale `2500` fuel-cell figure) across all 22 `New/maglev/*.dat` objects; `gear=100`, `power_output_ratio=100` added on `RMU-aerocab(rear)` | [consumption-recalibration](consumption-recalibration.md) section 5.5; `physical-register.csv` synced |
| Incomplete literal-transmission and `power_output_ratio` pass | 163 | 161 powered road passenger diesel buses aligned from `power_output_ratio=86` to the documented `74` (`0.6512` Atlantean road-test calibration) with charge-preserving `fuel_per_kwh` reconversion; `optare-solo-ev` (`gear 50 -> 85`, `fuel_per_kwh 588 -> 1000`) and `BR-Class93` mode 1 battery (`gear 80 -> 85`, `fuel_per_kwh 941 -> 1000`) | [apply_literal_gear.py](apply_literal_gear.py), [gate-status](gate-status.md), `physical-register.csv` (164 rows synced) |
| Road semi-trailer standalone drag | 14 | 7 `ThornycroftAmazon*` trailers (`86 -> 429`) and 7 `ThornycroftQArtic*` trailers (`92 -> 459`) converted to standalone drag; 53 stale increment comments cleaned on previously converted trailers | [road-air-drag](road-air-drag.md) sections 5–6, `trailing_drag_percent_road = 20` |
| Rail/tram misclassifications and zero-length Garratt middle sections | 9 | `Blackpool-Millenium` aligned to rebuilt Balloon double-deck tram (`aux_fuel_per_hour=6000`, `air_resistance=460`, `fuel_per_kwh=1319`); `BR-139` aligned to Parry People Mover 60 (`aux_fuel_per_hour=2370`, `air_resistance=299`); Armstrong-Swift drag from published dimensions on 4 streamlined GWR railcars (`321`/`383`) and `leyland-railbus` (`314`); `air_resistance=1` on `Garrett-K1-middle` and `Garrett-NGG16-middle`; 48 rows synced in [rail-air-drag.csv](rail-air-drag.csv) | Wikipedia published dimensions, Armstrong & Swift (1990), [regen-targets-2026-12-06.csv](regen-targets-2026-12-06.csv) |

## 4. Verification record

- **Gate 0 (Symptom regression)**: failed with `111` failures before the pass; passes with `0` failures after the pass (`3x Clydesdale + OmnibusDoubleGardenseat` restored to `11.0 / 11.0 km/h`).
- **Gate 1 (Evidence)**: `py -3 New/ai/validate_evidence.py New/ai/fuel/issue179-physics-corrections-2026-12-08.csv --require-differentiation` reports `rows=783 errors=0 warnings=0`.
- **Gate 2 (Field semantics)**: `py -3 New/ai/validate_field_semantics.py` failed with `212` live errors before the pass; passes with `0` live errors and `0` live warnings after the pass.
- **Fleet equilibrium and connected validators**:
  - `py -3 New/ai/fuel/audit_fleet_equilibrium.py`: `0` coupled-consist failures, `0` loaded zero-speed stalls (down from `14` failures and `1` stall).
  - `py -3 New/ai/fuel/audit_power_basis.py`: `0` flagged modes across `1,594` register rows (`163` calibrated road passenger diesel buses, `22` electric maglev, `2` battery/motor).
  - `py -3 New/ai/fuel/verify_fuel_pass.py`: `land modes=1971 water/air fuelled modes=353 failures=0`.
  - `py -3 New/ai/cost-balancing/validate_traction_maintenance.py`: `duty_failures=0`, `structural_and_series_failures=0`, `failures=0`.
  - `py -3 New/ai/cost-balancing/validate_vehicle_families.py`: `families_checked=179 defects=0`, `trailer_floor_defects=0`.
- **Build and built-engine test (Gate 3)**:
  - Rebuilt all 9 modified pak targets (`boats/holds`, `boats`, `boats/boats192`, `boats/boats224`, `bus`, `maglev`, `trains`, `trams`, `narrowgauge`) into `../../simutrans-extended-sources/simutrans/pak128.Britain-Ex` with `Makeobj-Extended` (`0` errors).
  - `Simutrans-Extended-debug-optimised.exe -objects pak128.Britain-Ex -generate_map -map_size 64,64 -physics_probe -nomidi -nosound` reported `MAP-GEN: PASS size=64x64 seed=877626279 towns=4 (cities=1 factories=19)` and `99` passing `-physics_probe` scenarios (`0` failed checks) before terminating on the MSVC `sprintf_s` 320-byte buffer truncation defect in `physics_probe.cc:1383` on `water-hovercraft/loaded/accelerating/0` ([engine-bugs](../engine-bugs.md) section 9).
- **Engine defects logged**: three engine defects uncovered during this audit are recorded in [engine-bugs](../engine-bugs.md) sections 7, 8 and 9.
