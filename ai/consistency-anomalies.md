---
status: draft
verified: New ex-15 working tree, 2026-12-08; simutrans-extended ex-15 build #0b9287b, 2026-12-08
---
# Consistency anomalies

**Covers**: the working register for the first-order consistency rule in
[consistency-equilibrium](consistency-equilibrium.md). It lists every currently open anomaly in
`New/` with its exact scope, classification, live counts and next check, followed by the closed
anomaly index (`A1`–`A55`) for traceability.

## Terms

- **Conversion-only vehicle**: a vehicle section in `New/` carrying `available_only_as_upgrade=1`,
  meaning players obtain it solely by upgrading a donor vehicle listed with `upgrade[n]=<target>`.
- **Duty-coherence identity**: the check in
  [cost-balancing/validate_traction_maintenance.py](cost-balancing/validate_traction_maintenance.py)
  that recovers implied annual kilometres from `fixed_cost`, the class fixed/running split and mean
  running cost `(runningcost + max_running_cost) / 2`, and tests agreement with the documented class
  duty in [vehicle-cost/mean-annual-distance](vehicle-cost/mean-annual-distance.md).
- **Self-upgrade loop**: a `.dat` vehicle section whose `upgrade[n]` field names its own `name`.

## How to work an entry

Read [consistency-equilibrium](consistency-equilibrium.md) before changing any value. Close an entry
only when the root cause is fixed and every connected validator passes, or when the boundary is
proved local. When a fix reveals another anomaly, add it to the Open Anomalies table and work it
through the same process.

## Open anomalies (15 live entries)

### Actionable `.dat` and tooling defects (`A56`–`A61`)

| ID | Anomaly | Scope | Classification | Status |
|---|---|---|---|---|
| A56 | Three live `.dat` vehicle sections contain self-upgrade loops (`upgrade[0]=<self>`) | `bus/dennis-4t-bus-single-pneumatic.dat`, `trains/gwr-aberdare-superheated.dat`, `trains/lmr-4wheel-mail-short-wheelbase.dat` | local data error, upgrade graph | open |
| A57 | `LSWR-700-class-superheated` carries `available_only_as_upgrade=1` with zero donor `upgrade[...]` links; `BR-Class71` lacks an `upgrade[0]=BR-Class74` link to rebuilt `BR-Class74` (which also retains Class 71 full new-build `cost` from `A22`) | `trains/lswr-700-class.dat`, `trains/lswr-700-superheated.dat`, `trains/br-cl71.dat`, `trains/br-cl74.dat` | local data error, upgrade graph and rebuild capital | open |
| A58 | Seventy-two `available_only_as_upgrade=1` conversion-only vehicle sections (and 229 dual-available upgrade targets) omit `upgrade_price`, so `replace_frame.cc:920-949` and `vehicle/vehicle.cc:4693` charge full new-build `cost` with zero resale credit when converting an existing vehicle | 72 conversion-only sections across `New/bus/`, `New/narrowgauge/`, `New/trains/` and `New/london-underground/`, plus 229 dual-available targets | fundamental, missing conversion-price layer | open |
| A59 | `BR-Class769` Flex (bi-mode electric/diesel conversion of Class 319) is modelled as diesel-only (`engine_type=diesel`, `power=780`, `range=1863`, no electric mode or catenary mode constraint) despite carrying `BR-769Pantograph`; `BR-801MiddleComposite` carries `engine_type=electric, diesel` with `power=904, 560` and `range=0, 2663` (residual review from `A21`) | `trains/br-769.dat` (5 sections), `trains/br-801.dat` (`BR-801MiddleComposite`) | local, missing traction mode and emergency-generator range check | open |
| A60 | `upgrade_price` and classifier defects in validation tooling: `New/ai/field-registry.csv` omits `upgrade_price`; `validate_vehicle_families.py` checks `'upgrade_cost'` (present on 0 live sections) instead of `'upgrade_price'`; `validate_traction_maintenance.py` prints `upgrade_cost` in its error text, classifies 9 `engine_type=bio` rail/narrow-gauge horses as `loco-diesel` (`all_fixed`) and 2 `boats/holds/railway-mail-locker.dat` holds as `carriage` (`all_fixed`), and leaves `BR-Class43`/`BR-Class43Rear` excluded in `AMBIGUOUS` despite `A55` calibrating both to the 200,000 km/yr locomotive duty | `New/ai/field-registry.csv`, `New/ai/cost-balancing/validate_vehicle_families.py`, `New/ai/cost-balancing/validate_traction_maintenance.py` | tooling / registry defect | open |
| A61 | Thirteen live `.dat` files contain non-UTF-8 (Latin-1/Windows-1252) bytes, causing UTF-8 editors and parsers to reject or corrupt them | 7 files in `New/air/`, 4 in `New/bus/`, 2 in `New/trains/` | data hygiene / file encoding | open |

### Policy, primary-research and representation items (`A9`, `A10`, `A11`, `A13`, `A36`, `A37`)

| ID | Anomaly | Scope | Classification | Status |
|---|---|---|---|---|
| A9 | The `0.85` diesel-electric transmission efficiency in `fuel_per_kwh` is a component estimate (bounded `0.82`–`0.88`), rather than a class measurement | all diesel-electric vehicles | component estimate | open |
| A10 | `BR-Class93` battery-to-wheel efficiency (`0.85`) and light-move factor (`0.60`) are estimates governing its 28 km battery range | `trains/br-cl93.dat`; future battery rail vehicles | local estimate | open |
| A11 | High-speed trainsets use compressed formations while retaining most real installed power (`BR-373`: 12 sections, 484.8 t, 12,200 kW vs real 20 cars, 752 t; `BR-374`: 6 sections, 340.0 t, 10,000 kW vs real 16 cars, 921 t), raising fuel per gross tonne-km to 1.55–1.69 times real | `trains/br-373.dat`, `trains/br-374.dat` | fundamental, representation convention | open |
| A13 | Fleet `retire_year` values still follow the historical out-of-production convention rather than the 2026-12-02 no-gap role-continuity policy in [objects/vehicle-fields](objects/vehicle-fields.md); only `BR-Class67` (`2014-11`) and `BR-Class70` (`2026-10`) are converted | every live vehicle section with a `retire_year` or a replacement/upgrade chain | fundamental, shared policy model | open |
| A36 | Four early power signalboxes lack a `power` token in their `.dat` base names and take the mechanical lever capital rate and flat `maintenance=541` | `westinghouse-early-signalbox-large`, `westinghouse-early-signalbox-small`, `westinghouse-lms-box`, `underground-signal-cabin-tcb` | local, classification gap; pre-1951 power-box capital unmeasured | open |
| A37 | Mechanical signalbox maintenance is flat `maintenance=541` (the measured Spetisbury 9-lever whole-box figure of GBP 6/yr) regardless of lever capacity | 11 mechanical signalboxes in `New/signalboxes/` | local, whole-box figure applied to capacity-varying class | open |

### Integer-field resolution and validator-coverage limits (`A26`, `A27`, `A30`)

| ID | Anomaly | Scope | Classification | Status |
|---|---|---|---|---|
| A26 | Rail freight wagons carry the 65/35 split at 40,000 km where integer resolution permits, leaving 23 early/light wagons truncated to `runningcost=0` (`<0.5` raw/km) and 70 at `runningcost` 1–4 below the 5-unit duty-identity threshold (`4` wagons duty-checked, passing `0.96`–`1.05`) | 97 wagon sections in `New/trains/` and `New/narrowgauge/` | integer-field resolution limit | open |
| A27 | Rail carriages carry the 70/30 split across all 896 real carriages (`183` duty-checked, passing `0.92`–`1.04`), leaving 713 carriages at `runningcost` 1–4 below the 5-unit duty-identity threshold | 896 carriage sections in `New/trains/` and `New/narrowgauge/` | integer-field resolution limit | open |
| A30 | Duty-identity validator covers 1,353 of 3,669 live sections (0 failures); the remaining 2,316 sections fall outside a single-split check due to duty-dependent band splits (704 road, 230 air, 123 powered water), all-fixed design (219 water/holds/horses, 120 unpowered-other, 36 tram horses/zero-cost LRV sections, 22 maglev), integer rounding (822 sections: 713 carriages, 70 wagons, 33 MUs, 6 trams), classifier bugs tracked in `A60` (9 rail horses, 2 mail-locker holds, 2 `BR-Class43*`), and 4 unmarked `BR-491[TC]`/`BR-499[TLV]` MU trailers | 2,316 live vehicle sections across `New/` | validator coverage boundaries | open |

---

## Recommended starting order for the next session

1. **`A56` and `A57` (quick upgrade-graph fixes)**: remove the 3 self-upgrade loops (`dennis-4t-bus-single-pneumatic`, `gwr-aberdare-superheated`, and retarget `LMR-4Wheel-mail-short-wheelbase` to `LMR-4Wheel-Mail`), add `upgrade[0]=LSWR-700-class-superheated` to `New/trains/lswr-700-class.dat`, and resolve the `BR-Class71` → `BR-Class74` link and Class 74 rebuild capital/upgrade price.
2. **`A60` (validator and field-registry fixes)**: add `upgrade_price` to `New/ai/field-registry.csv`, switch `validate_vehicle_families.py` from `'upgrade_cost'` to `'upgrade_price'`, fix the `bio` horse / `railway-mail-locker` / `BR-Class43` classification in `validate_traction_maintenance.py`, and re-run the full validator suite.
3. **`A61` (UTF-8 hygiene)**: inspect and convert the 13 non-UTF-8 `.dat` files to clean UTF-8 without altering character meanings (verify byte diffs and `Makeobj-Extended` output).
4. **`A59` (`BR-Class769` bi-mode conversion and `BR-801MiddleComposite` check)**: follow the `A33` vehicle-addition path (`[USER-DIRECTION:2026-12-05]`) to add the Class 319 electric traction mode, auxiliary load and catenary mode constraint to `New/trains/br-769.dat`, and verify `BR-801MiddleComposite`'s emergency self-rescue diesel range (`range=0, 2663`).
5. **`A58` (`upgrade_price` pass for the 72 conversion-only vehicles)**: research or derive evidence-gated `upgrade_price` values (`<= cost`) for the 72 `available_only_as_upgrade=1` conversion sections across road pneumatic tyres, narrow-gauge vacuum brakes, carriage lavatory/DBSO/push-pull/augmentation conversions, steam superheating/rebuilds, and diesel/MU rebuilds.
6. **`A13` (fleet-wide `retire_year` no-gap policy pass)**: build the section-level inventory of `intro_year`, `retire_year` and `upgrade[...]` links by sector (rail locomotives first) and align retire dates with production-end evidence and role continuity.
7. **Primary-research and design-decision items (`A36`, `A37`, `A11`, `A9`, `A10`)**: seek pre-1951 power-box capital (`A36`) and per-lever mechanical upkeep (`A37`), confirm formation policy for `BR-373`/`BR-374` (`A11`), and replace component estimates (`A9`, `A10`) as primary data become available.
8. **Resolution and coverage boundaries (`A26`, `A27`, `A30`)**: structural limits of the integer `runningcost` field (1 raw unit = `0.00005208` GBP1900/km) and multi-split vehicle classes; close `A30`'s 13 classifier items alongside `A60`.

---

## Detailed notes for open anomalies

### A56 — Self-upgrade loops (3 live sections)

Verified directly in `New/`:
- `New/bus/dennis-4t-bus-single-pneumatic.dat` line 58: `dennis-4t-bus-single-pneumatic` has `upgrade[0]=dennis-4t-bus-single-pneumatic`.
- `New/trains/gwr-aberdare-superheated.dat` line 47: `gwr-aberdare-superheated` has `upgrade[0]=gwr-aberdare-superheated`.
- `New/trains/lmr-4wheel-mail-short-wheelbase.dat` line 48: `LMR-4Wheel-mail-short-wheelbase` has `upgrade[0]=LMR-4Wheel-mail-short-wheelbase`. Its two guard siblings in the same file upgrade to `LMR-4Wheel-Mail-Guard-front` and `LMR-4Wheel-Mail-Guard-rear`, and `New/trains/lmr-4wheel-mail.dat` defines `LMR-4Wheel-Mail`.

**Next check**: remove the two dead self-loops (`dennis-4t-bus-single-pneumatic`, `gwr-aberdare-superheated`), confirm whether `LMR-4Wheel-mail-short-wheelbase` should target `LMR-4Wheel-Mail`, add a self-upgrade check to `validate_traction_maintenance.py`, and rebuild `bus.pak` and `trains.pak`.

### A57 — Unreachable `LSWR-700-class-superheated` and unlinked `BR-Class74`

- `New/trains/lswr-700-superheated.dat` defines `LSWR-700-class-superheated` (`intro_year=1919`, `retire_year=1927`, `available_only_as_upgrade=1`). `New/trains/lswr-700-class.dat` (`LSWR-700-class`, `intro_year=1897`, `retire_year=1912`) carries no `upgrade[...]` entry, making the superheated variant unobtainable in game.
- `New/trains/br-cl71.dat` (`BR-Class71`) carries no `upgrade[0]=BR-Class74` entry to `New/trains/br-cl74.dat` (`BR-Class74`), and `BR-Class74` retains Class 71's full new-build `cost=42520142` (`21,064` GBP1900) with no `upgrade_price` (residual from `A22`).

**Next check**: add `upgrade[0]=LSWR-700-class-superheated` to `New/trains/lswr-700-class.dat` (and check donor `retire_year` continuity under `A13`); add `upgrade[0]=BR-Class74` to `New/trains/br-cl71.dat` and research the 1967 Crewe Class 71→74 electro-diesel rebuild cost and Class 74 duty. Add an unreachable-`available_only_as_upgrade` check to `validate_traction_maintenance.py`.

### A58 — Missing `upgrade_price` on 72 conversion-only vehicles

Engine verification (`../simutrans-extended-sources/gui/replace_frame.cc:920-949`, `vehicle/vehicle.cc:4693`) confirms that upgrading charges `target->get_upgrade_price()`, defaulting to full new-build `cost`, with zero resale credit for the donor vehicle. Across `New/`, 11 `available_only_as_upgrade=1` sections carry an explicit `upgrade_price`, while 72 carry none:

- **Road pneumatic-tyre conversions (7)**: `bus/super-sentinel-pneumatic.dat` (`super-sentinel-pneumatic-bulk`/`cool`/`long`/`piece`/`tanker`), `bus/tilling-stevens-ts7-double-pneumatic.dat`, `bus/tilling-stevens-ts7-single-pneumatic.dat`.
- **Narrow-gauge vacuum-brake retrofits (5)**: `narrowgauge/fr-ashbury.dat` (`FR-Ashbury-fitted`, `FR-Ashbury-first-fitted`), `narrowgauge/fr-small-birmingham.dat` (`FR-Small-Birmingham-fitted`, `-second-fitted`, `-first-fitted`).
- **Carriage lavatory, DBSO, push-pull and augmentation conversions (30)**: `london-underground/met-motor-third.dat` (4), `london-underground/met-push-pull.dat` (3), `trains/br-mk2-dbso.dat` (1), `trains/lnwr-6wheel-30ft.dat` (1), `trains/lnwr-8wheel-radials.dat` (5), `trains/mr-43ft-clerestory-carriages.dat` (4), `trains/mr-53ft-clerestory-carriages.dat` (4), `trains/sr-augmentation-trailers.dat` (8).
- **Steam superheating and boiler rebuilds (21)**: `trains/gwr-850-rebuilt.dat`, `gwr-aberdare-superheated.dat`, `gwr-birdcage-superheated.dat`, `gwr-buffalo-rebuilt.dat`, `gwr-bulldog-superheated.dat`, `gwr-city-superheated.dat`, `gwr-queen-rebuilt.dat`, `lbscr-b2x.dat`, `lbscr-b4x.dat`, `lbscr-c2x.dat`, `lms-rebuilt-royal-scot.dat` (engine; tender is `cost=0`), `lnwr-renown-class.dat`, `lswr-700-superheated.dat`, `lswr-l12-superheated.dat`, `lswr-s11-superheated.dat`, `lswr-t14-superheated.dat`, `lswr-t9-superheated.dat`, `mr-2000.dat` (`MR-2000-superheated`), `sr-mn-4-6-2-rebuilt.dat`, `sr-wc-4-6-2-rebuilt.dat`.
- **Diesel and MU rebuilds (9)**: `trains/br-769.dat` (5), `trains/br-141.dat` (`br-141-1-front`, `br-141-1-rear`), `trains/br-cl28.dat` (`BR-Class28-2`), `trains/br-cl29.dat` (`BR-Class29`).

A further 229 dual-available (`available_only_as_upgrade=0`) upgrade targets (174 in `trains/`, 21 in `bus/`, 17 in `london-underground/`, 9 in `narrowgauge/`, 6 in `trams/`, 2 in `air/`) also carry no `upgrade_price` and should be screened to distinguish genuine conversions from fleet-replacement paths.

**Next check**: research historical conversion costs by category (pneumatic tyre sets, continuous vacuum brake fitting, steam superheater fitting, boiler rebuilds, lavatory/DBSO conversion, Class 769/141/28-2/29 re-engining), generate an evidence-validated target CSV, and apply via `dat_pass.py --require-evidence --write`.

### A59 — `BR-Class769` missing electric traction mode and `BR-801MiddleComposite` review

- `New/trains/br-769.dat` (`BR-769Motor`) currently defines `engine_type=diesel`, `power=780`, `fuel_per_kwh=240`, `range=1863` with no electric traction mode and no catenary mode constraint, although the Class 769 Flex retains the Class 319's 25 kV AC pantograph (`BR-769Pantograph`) and 750 V DC third-rail equipment alongside two 390 kW MAN diesel generator rafts.
- `New/trains/br-801.dat` (`BR-801MiddleComposite`) carries `engine_type=electric, diesel`, `power=904, 560`, and `range=0, 2663` (representing the single emergency self-rescue diesel generator fitted to Class 801 electric sets). Its `2,663` km diesel range matches a full bi-mode fuel tank rather than an emergency self-rescue tank and awaits verification (residual from `A21`).

**Next check**: add the Class 319 electric mode (power, gear, `power_output_ratio`, `fuel_per_kwh`, `aux_fuel_per_hour`, `regen_braking_percent`, and `way_constraint_permissive_mode`) to `BR-769Motor` using the `A33` vehicle-addition path; check `BR-801MiddleComposite`'s real emergency generator fuel capacity and range.

### A60 — `upgrade_price` and classifier bugs in validation tooling

Verified in the live scripts:
1. `New/ai/field-registry.csv` has 0 rows for `upgrade_price`.
2. `New/ai/cost-balancing/validate_vehicle_families.py` line 31 checks `'upgrade_cost'` (unused in all live `.dat` files) instead of `'upgrade_price'`.
3. `New/ai/cost-balancing/validate_traction_maintenance.py`:
   - line 285 prints `upgrade_cost` in failure diagnostics instead of `upgrade_price`;
   - line 223 dumps `engine_type=bio` rail/narrow-gauge horses (`9` sections) into `loco-diesel` (`all_fixed`);
   - line 230 classifies `boats/holds/railway-mail-locker.dat` (`2` zero-cost ship mail-locker hold sections) as `carriage` (`all_fixed`);
   - lines 88–89 still exclude `BR-Class43` and `BR-Class43Rear` in `AMBIGUOUS` even though `A55` calibrates both to the 200,000 km/yr HST locomotive duty (`fixed_cost=62645`, `runningcost=43`, `max_running_cost=53`, implied 198,619 km).

**Next check**: register `upgrade_price` in `New/ai/field-registry.csv` verified against `vehicle_reader_t`; update `validate_vehicle_families.py` to check `upgrade_price`; update `validate_traction_maintenance.py` to classify `engine_type=bio` separately, exclude zero-cost `boats/holds/` modules from `carriage`, move `BR-Class43`/`BR-Class43Rear` into `LOCO_OVERRIDE` at `200000`, and add checks for self-upgrade loops (`A56`) and unreachable `available_only_as_upgrade=1` sections (`A57`).

### A61 — Non-UTF-8 encoding in 13 live `.dat` files

Byte-decode scan of `New/` (`livery-trains/` excluded) found 13 files containing Latin-1/Windows-1252 bytes:
`air/air256/zeppelin-lz6.dat`, `air/bristol-britannia.dat`, `air/dh-comet-1.dat`, `air/dh-comet-4.dat`, `air/douglas-dc-7.dat`, `air/douglas-dc7c.dat`, `air/vickers-vanguard-952.dat`, `bus/bedford-wtb.dat`, `bus/dennis-dominator-trolley.dat`, `bus/livestock_driver.dat`, `bus/pack-horses.dat`, `trains/gnr-stirling-8foot.dat`, and `trains/sr-wc-4-6-2-rebuilt.dat`.

**Next check**: inspect the non-ASCII bytes in each file (typically degree symbols, currency signs or curly quotes in comments), transcode cleanly to UTF-8, and verify zero object changes in `Makeobj-Extended`.

### A9 and A10 — Remaining fuel/battery component estimates

- **`A9`**: the `0.85` diesel-electric transmission efficiency in `fuel_per_kwh` is stated as a component estimate bounded by `0.82`–`0.88` in [fuel/pass-2026-12-04](fuel/pass-2026-12-04.md). Replace with measured class efficiencies when available.
- **`A10`**: `BR-Class93` battery-to-wheel efficiency (`0.85`) and light-move factor (`0.60`) govern its 28 km battery range in `New/trains/br-cl93.dat`. Replace with measured operator or manufacturer trial figures when available.

### A11 — Compressed formations on `BR-373` and `BR-374`

| Unit | Real formation | Modelled in `New/trains/` | Modelled vs real kW/t |
|---|---|---|---|
| `BR-373` (`trains/br-373.dat`) | 20 cars, 752 t, 12,200 kW | 12 sections, 484.8 t, 12,200 kW | 25.2 vs 16.2 kW/t |
| `BR-374` (`trains/br-374.dat`) | 16 cars, 921 t, 16,000 kW | 6 sections, 340.0 t, 10,000 kW | 29.4 vs 17.4 kW/t |

Compressing formation mass while retaining most installed power raises modelled energy per gross tonne-km by 1.55–1.69 times real and also increases modelled acceleration and payload density per metre.

**Next check**: confirm whether compressed formations are intended, and if so whether fuel consumption or installed power should be scaled by the modelled mass ratio.

### A13 — Fleet-wide `retire_year` no-gap policy

The user's 2026-12-02 no-gap policy ([objects/vehicle-fields](objects/vehicle-fields.md)) defines each vehicle's `retire_year` from production end, replacement introduction and role continuity, including keeping upgrade donors available long enough to feed conversion chains (such as `BR-Class56` → `BR-Class69`). Only `BR-Class67` (`2014-11`) and `BR-Class70` (`2026-10`) have been migrated.

**Next check**: generate a sector-by-sector inventory of `intro_year`, `retire_year`, role chains and `upgrade[...]` links (starting with standard-gauge locomotives) and apply sourced retire dates.

### A36 and A37 — Remaining signalbox capacity gaps

- **`A36`**: `westinghouse-early-signalbox-large` (`cost=1905574`), `westinghouse-early-signalbox-small` (`1360548`), `westinghouse-lms-box` (`1905574`) and `underground-signal-cabin-tcb` (`1701694`) describe pre-1951 power cabins but match the mechanical lever branch of `signalbox_rate` (`maintenance=541`). Needs a measured pre-1951 power-box capital source.
- **`A37`**: all 11 mechanical boxes in `New/signalboxes/` carry flat `maintenance=541` (GBP 6/yr, Spetisbury 9-lever whole-box measurement) regardless of lever count. Needs a second measured box or a per-lever apparatus upkeep rate.

### A26, A27 and A30 — Integer `runningcost` resolution and validator coverage

Live `validate_traction_maintenance.py` coverage across all 3,669 live sections (`duty_failures=0`, `structural_and_series_failures=0`):

| Class group | Total | Duty-checked | All-fixed | Rounding (`rc` 1–4) | Band / no single split |
|---|---:|---:|---:|---:|---:|
| `loco-steam` | 373 | 373 (`0.95`–`1.05`) | 0 | 0 | 0 |
| `loco-diesel` (incl. electric) | 78 | 69 (`0.97`–`1.02`) | 9 (rail horses; `A60`) | 0 | 0 |
| `mu` | 704 | 671 (`0.94`–`1.07`) | 0 | 33 | 0 |
| `carriage` | 898 | 183 (`0.92`–`1.04`) | 2 (mail lockers; `A60`) | 713 (`A27`) | 0 |
| `tram` | 95 | 53 (`0.98`–`1.05`) | 36 (horses + 30 zero-cost LRV) | 6 | 0 |
| `wagon` | 97 | 4 (`0.96`–`1.05`) | 23 (`A26`) | 70 (`A26`) | 0 |
| `road` | 704 | 0 | 0 | 0 | 704 (band split; audited in `A47`–`A49`) |
| `water` | 342 | 0 | 219 (sail/unpowered/holds/horses) | 0 | 123 (60/40 band; `A28`, `A53`) |
| `air` | 230 | 0 | 0 | 0 | 230 (DMC calendar/km band; `A28`, `A54`) |
| `maglev` | 22 | 0 | 0 | 0 | 22 (`fixed_cost=0`; `A50`) |
| `unpowered-other` | 120 | 0 | 120 (tenders/Garratt/holds) | 0 | 0 |
| `ambiguous` | 6 | 0 | 0 | 0 | 6 (2 `BR-Class43*` [`A60`] + 4 `BR-491[TC]`/`499`) |

Because 1 raw `runningcost` unit equals `0.00005208` GBP1900/km, low-upkeep carriages (`A27`) and freight wagons (`A26`) cannot represent a precise fixed/running ratio below `runningcost=5` without changing engine field resolution; they still recover their full annual maintenance envelope through `fixed_cost`.

---

## Closed anomalies register (`A1`–`A55`)

| ID | Summary | Closed | Resolution record |
|---|---|---|---|
| A1 | Fuel rates fitted as service averages while the engine adds its full-power acceleration branch | 2026-12-03 | [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md) (work-based `fuel_per_kwh` charge) |
| A2 | Two-branch rail fuel charge law (`vehicle_t::calc_fuel_consumption`) | 2026-12-03 | Intentional engine design since `ce30792ba7`; recorded in [engine-bugs](engine-bugs.md) |
| A3 | `BR-Class99` and `BR-Class93` electric vs diesel fuel-rate mismatch | 2026-12-03 | Closed with `A1` in [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md) |
| A4 | `BR-Class88` carried `power=4700` (Class 91 rating) and 2,980 kW fuel rate | 2026-12-03 | Corrected to `4000` kW; diesel mode added in `A33` |
| A5 | Five `BR-374` power cars carried `power=2000` with a 3,200 kW fuel rate | 2026-12-03 | Aligned to `2000` kW (`A11` tracks compressed formation separately) |
| A6 | Divergent cross-sector fuel calibration methods | 2026-12-03 | Unified under the work-based charge in [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md) |
| A7 | Mixed tax bases across fuel price series | 2026-12-03 | Net series plus separate `fuel_duty` keys in [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md) |
| A8 | `0.85` diesel duty factor vs measured ratio | 2026-12-03 | Re-expressed as transmission efficiency in `fuel_per_kwh` (estimate tracked in `A9`) |
| A12 | 60 trams carried duty `1.00`, doubling total fuel charge | 2026-12-03 | Migrated to work-based `fuel_per_kwh` in [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md) |
| A14 | `BR-Class66` and `BR-Class74` duty-identity mismatch | 2026-12-05 | [cost-balancing/traction-cost-correction-targets.csv](cost-balancing/traction-cost-correction-targets.csv) and [cost-balancing/traction-cost-proposals.csv](cost-balancing/traction-cost-proposals.csv) |
| A15 | `BR-Class69`, `BR-Class93`, `BR-Class99` wear ramp centred above target | 2026-12-05 | [cost-balancing/traction-cost-correction-targets.csv](cost-balancing/traction-cost-correction-targets.csv) |
| A16 | [conversion-chains](conversion-chains.md) vehicle purchase/fixed factors off by 8x | 2026-12-05 | Corrected to `0.00049539` and `0.00099078` with `x 0.125` object scale |
| A17 | Twelve live vehicles had upgrade price exceeding `cost` | 2026-12-05 | Capped at `<= cost` (`0` violations live; further superseded by sourced prices in `A51`–`A55`) |
| A18 | `max_running_cost < runningcost` on two Scammell trailers | 2026-12-05 | [cost-balancing/scammell-wear-ceiling-targets.csv](cost-balancing/scammell-wear-ceiling-targets.csv) and `A47` |
| A19 | 71 dormant sections in `New/livery-trains/` disagreed with base objects | 2026-12-05 | Folder deprecated and excluded from `New/Makefile` by user direction |
| A20 | Electric locomotive fleet split across four maintenance bases | 2026-12-05 | Unified electric series in [cost-balancing/electric-level-rebase-targets.csv](cost-balancing/electric-level-rebase-targets.csv) and `A55`; Calder 1977 gate `0.525` in `0.30`–`0.60` |
| A21 | EMU and DMU cars shared one flat per-car maintenance rate | 2026-12-05 | Mean-preserving traction split in [cost-balancing/mu-traction-premium-targets.csv](cost-balancing/mu-traction-premium-targets.csv) and [cost-balancing/mu-bimode-neutral-targets.csv](cost-balancing/mu-bimode-neutral-targets.csv) (`BR-801MiddleComposite` residual moved to `A59`) |
| A22 | `BR-Class74` carried 65,000 km duty rates against 113,000 km band | 2026-12-05 | Duty rebased in [cost-balancing/traction-cost-proposals.csv](cost-balancing/traction-cost-proposals.csv) and `A55`; Class 74 rebuild capital and `BR-Class71` link tracked in `A57`/`A58` |
| A23 | Derived-bound authorisation for `A17` and `A22` | 2026-12-05 | Authorised `[USER-DIRECTION:2026-12-05]` in [cost-balancing/traction-cost-proposals.csv](cost-balancing/traction-cost-proposals.csv) |
| A24 | 1960–1999 multiple units used 120,000 km duty instead of measured 131,000 km | 2026-12-05 | [cost-balancing/fleet-duty-targets.csv](cost-balancing/fleet-duty-targets.csv) |
| A25 | Early tube/metro stock used 100,000 km duty instead of measured 120,000 km | 2026-12-05 | [cost-balancing/fleet-duty-targets.csv](cost-balancing/fleet-duty-targets.csv) |
| A28 | All 342 ships and 230 aircraft were all-fixed with no per-km utilisation charge | 2026-12-07 | [cost-balancing/anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md) (refined in `A53` and `A54`) |
| A29 | 704 road vehicles unaudited on absolute standing/per-km figures | 2026-12-08 | Audited and rebased across `A47`, `A48` and `A49`; split-band validator coverage tracked in `A30` |
| A31 | `fuel_duty[petrol,air]` missed 1982–2007 avgas half-rate and 2009–2011 changes | 2026-12-05 | [fuel/duty-series-research](fuel/duty-series-research.md) section 7 |
| A32 | Rebated gas-oil duty held flat 1933–1968 instead of statutory 1947/1961/1967 steps | 2026-12-05 | [fuel/duty-series-research](fuel/duty-series-research.md) |
| A33 | `BR-Class88` modelled electric-only instead of dual-mode electric/diesel | 2026-12-05 | Dual-mode applied `[USER-DIRECTION:2026-12-05]`; verified in [fuel/gate-status](fuel/gate-status.md) |
| A34 | Modern signalboxes priced as a whole 488-route Euston box using `infrastructure` index | 2026-12-06 | [cost-balancing/signalbox-capacity-series-targets-2026-12-06.csv](cost-balancing/signalbox-capacity-series-targets-2026-12-06.csv) |
| A35 | Lineside roadsign capital 100x target (`roadsign_writer_t::write_obj` x100 unit error) | 2026-12-07 | [cost-balancing/roadsign-capital-unit-error-2026-12-06](cost-balancing/roadsign-capital-unit-error-2026-12-06.md) |
| A38 | Station and depot building-class rows deflated with `infrastructure` instead of `buildings` | 2026-12-06 | [cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md) |
| A39 | Standard and modern station class rates used wrong index years (1938/1950 vs 1932/1954) | 2026-12-06 | [cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md) |
| A40 | Eight goods/mail station extensions priced at passenger-place rate | 2026-12-06 | [cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md) |
| A41 | Marker boards, beacons and signs carried wrong signal maintenance rates | 2026-12-06 | [cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md) |
| A42 | Power and modern signalbox capital omitted fixed minimum building term | 2026-12-06 | [cost-balancing/signalbox-fixed-variable-2026-12-06](cost-balancing/signalbox-fixed-variable-2026-12-06.md) |
| A43 | `way_only_cost` written to 88 ground-level ways and overwrote 19 elevated values | 2026-12-07 | [cost-balancing/way-only-cost-audit-2026-12-07](cost-balancing/way-only-cost-audit-2026-12-07.md) |
| A44 | 84 ground-level ways carried single class-column rates instead of permanent-way accounts | 2026-12-07 | [cost-balancing/ways-tunnels-depots-rebalance-2026-12-07](cost-balancing/ways-tunnels-depots-rebalance-2026-12-07.md) |
| A45 | `forge_cost_*` and way `cost` derived as residuals of each other | 2026-12-07 | Rebased from bed-preparation accounts in [cost-balancing/ways-tunnels-depots-rebalance-2026-12-07](cost-balancing/ways-tunnels-depots-rebalance-2026-12-07.md) (optional per-object engine key remains an enhancement, not a data anomaly) |
| A46 | Recurring costs derived as a percentage of capital across infrastructure and vehicles | 2026-12-07 | Re-derived on physical drivers per [maintenance-not-a-share-of-capital](maintenance-not-a-share-of-capital.md); `audit_capital_proportional.py` reports 353 explained, 0 unexplained |
| A47 | Road same-chassis variant splits and undifferentiated specialist freight bodies | 2026-12-07 | [cost-balancing/road-vehicle-consistency-targets-2026-12-07.csv](cost-balancing/road-vehicle-consistency-targets-2026-12-07.csv) and [cost-balancing/special-road-bodies-targets-2026-12-07.csv](cost-balancing/special-road-bodies-targets-2026-12-07.csv) |
| A48 | Road capital misrouting (`MercedesSprinter` vs artics) and 18 bus metadata errors | 2026-12-08 | [cost-balancing/road-capital-rebalance-targets-2026-12-08.csv](cost-balancing/road-capital-rebalance-targets-2026-12-08.csv), `vehicle-features-general.csv`, `vehicle-adjustments.csv` |
| A49 | Road upkeep/overhaul misrouting, steam road locomotives, and BEB/trolley/hybrid ratios | 2026-12-08 | [cost-balancing/road-maint-rebalance-targets-2026-12-08.csv](cost-balancing/road-maint-rebalance-targets-2026-12-08.csv), [cost-balancing/road-batch1b-rebalance-targets-2026-12-08.csv](cost-balancing/road-batch1b-rebalance-targets-2026-12-08.csv), [cost-balancing/research-gaps-2026-12-08](cost-balancing/research-gaps-2026-12-08.md) |
| A50 | Maglev standing `fixed_cost` double-charge, truncated `payload[3]`, non-monotonic pricing | 2026-12-08 | [cost-balancing/maglev-rebalance-targets-2026-12-08.csv](cost-balancing/maglev-rebalance-targets-2026-12-08.csv) |
| A51 | Tramway 1948–1950 `+92%` cliff, trailers, `Toastrack`/`feltham`/`Blackpool-Millenium`, LRV upkeep, stale zero-section overhauls | 2026-12-08 | [cost-balancing/trams-rebalance-targets-2026-12-08.csv](cost-balancing/trams-rebalance-targets-2026-12-08.csv), [cost-balancing/research-gaps-2026-12-08](cost-balancing/research-gaps-2026-12-08.md) |
| A52 | Narrow-gauge unanchored upkeep, 155.8% diesel overhauls, non-tonne wagon splits | 2026-12-08 | [cost-balancing/narrowgauge-rebalance-targets-2026-12-08.csv](cost-balancing/narrowgauge-rebalance-targets-2026-12-08.csv), [cost-balancing/research-gaps-2026-12-08](cost-balancing/research-gaps-2026-12-08.md) |
| A53 | Water cross-class misbindings, inverted 60/40 running split, overhaul routing, conversion `upgrade_price` | 2026-12-08 | [cost-balancing/water-rebalance-targets-2026-12-08.csv](cost-balancing/water-rebalance-targets-2026-12-08.csv), [cost-balancing/research-gaps-2026-12-08](cost-balancing/research-gaps-2026-12-08.md) |
| A54 | Aircraft L-049 `weight`, 11 metadata errors, heavy-check scaling, rigid airships, cabin/P2F `upgrade_price`, 2 Vanguard self-loops | 2026-12-08 | [cost-balancing/air-rebalance-targets-2026-12-08.csv](cost-balancing/air-rebalance-targets-2026-12-08.csv), `vehicle-features-general.csv`, `New/air/vickers-vanguard-952.dat` |
| A55 | SG rail 112 zero-cost `-rear` carriages, 27 zero-cost MU cars, `br-mk1/3/4` sign, `ford` leak, pre-1956 kW/hp, tank `0.86`, Class 66 18-yr overhaul, `BR-Class43` duty, qualitative upkeep, rebuild `upgrade_price`, wagon chassis | 2026-12-08 | [cost-balancing/sg-carriages-rebalance-targets-2026-12-08.csv](cost-balancing/sg-carriages-rebalance-targets-2026-12-08.csv), [cost-balancing/sg-wagons-rebalance-targets-2026-12-08.csv](cost-balancing/sg-wagons-rebalance-targets-2026-12-08.csv), [cost-balancing/sg-locos-mus-rebalance-targets-2026-12-08.csv](cost-balancing/sg-locos-mus-rebalance-targets-2026-12-08.csv), [cost-balancing/evidence_data.py](cost-balancing/evidence_data.py) |
