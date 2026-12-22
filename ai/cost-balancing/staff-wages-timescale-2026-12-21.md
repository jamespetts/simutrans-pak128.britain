---
status: draft
verified: New ex-15 working tree, 2026-12-21
---
# Staff wages timescale correction, 2026-12-21

> **Superseded 2026-12-22 by
> [staff-wages-hourly-basis-2026-12-22](staff-wages-hourly-basis-2026-12-22.md).** This pass
> corrected the revenue-to-capital timescale but retained the one-employee monthly salary model;
> `config/staff.tab` now uses the hourly game-month rule for every grade. This record is kept for
> the historical conversion arithmetic; the validator path named below is replaced by
> `New/ai/cost-balancing/validate_staff_hours.py`.

**Covers**: the stored salary values in `New/config/staff.tab`, their conversion from nominal
annual old pence to Simucents, and the documents that state that conversion:
[conversion-chains](../conversion-chains.md), [time-model](../time-model.md),
[balancing](../balancing.md), [staff-wages](../staff-wages.md),
[staff-wages/reconstruction](../staff-wages/reconstruction.md),
[staff-wages/admin-and-air-evidence](../staff-wages/admin-and-air-evidence.md),
[staff-wages/van-driver](../staff-wages/van-driver.md),
[staff-wages/post-1980](../staff-wages/post-1980.md),
[staff-wages/building-staff](../staff-wages/building-staff.md),
[staff-wages/signalling-staff](../staff-wages/signalling-staff.md),
[calibration-sources](../calibration-sources.md), [balance-synthesis](../balance-synthesis.md),
[fuel/consumption-recalibration](../fuel/consumption-recalibration.md),
[pakset-compatibility](../pakset-compatibility.md), [project-notes](../project-notes.md) and
`New/staff-wages.xlsx`.

## Terms

- **Simucent**: one hundredth of the engine's displayed money unit, the **Simucredit**; 100
  Simucents = 1 Simucredit. The engine stores money as integer Simucents.
- **Revenue timescale**: 1 Simucredit = £0.005208 in 1900 (1 Simucent = £0.00005208). Used for
  per-kilometre fares and running costs, because the game year covers about 1/76 of the historical
  annual distance.
- **Capital timescale**: 1 Simucredit = £0.396311 in 1900 (1 Simucent = £0.00396311). Used for
  one-off capital and for monthly charges. The ratio between the two rates is 76.0917.
- **Stored staff value**: the integer after `staff[N]=` in `config/staff.tab`. It is half the
  monthly salary in Simucents: `karte_t::get_staff_salary` returns it, and the vehicle
  `convoi_t::get_salaries` path and the building `finance_t::get_staff_costs_with_bits` path both
  apply the engine's ×2 monthly factor through `calc_adjusted_monthly_figure`.

## Symptom

Staff costs in game were tens to thousands of times too large against capital. At the engine's
2026 prices:

- `Airbus ATR-42-500`: purchase 31,454,540 Simucredits; crew of two pilots and one cabin crew
  member cost 3,574,565 Simucredits a month, 42,894,778 a year, which is **136 per cent of the
  purchase price**.
- `Airbus A320` (base): purchase 144,942,109 Simucredits; crew annual cost 54,478,176 Simucredits,
  **37.6 per cent of the purchase price**.
- `Junkers F 13` at its 1920 introduction: purchase 9,683 Simucredits; two pilots cost 20,226
  Simucredits a month, **2.09 times the purchase price each month**, or 25 times the purchase price
  a year.
- `Junkers W 34` at its 1926 introduction: purchase 8,395 Simucredits; two pilots cost 27,621
  Simucredits a month, **3.29 times the purchase price each month**.

## Cause

The 2026-11-23 staff rebuild compiled nominal annual old pence into the stored monthly figure with
the revenue rate: 1 old penny = 80 Simucents, so `stored = annual old pence × 10/3`. That put every
wage on the revenue timescale, 76.0917 times larger than the capital-scale equivalent.

A salary is a monthly/annual charge, not a per-kilometre flow. It is charged once per game month
like vehicle `fixed_cost` and building maintenance, so it takes the capital rate. The revenue rate
applies to per-kilometre fares and `runningcost`, where the game distance compression cancels the
annual charge; a monthly salary does not travel any distance and must not receive that multiplier.
`New/ai/staff-wages/reconstruction.md` §5 had already recorded the revenue-rate choice as an open
question; this pass closes it.

## Correction

All 22 grade lines in `New/config/staff.tab` were converted from the old revenue-rate stored value
to the capital-rate stored value:

```
new stored = round(old stored × 0.043806785860375085 / (10/3))
           = round(old stored / 76.0917)
```

Equivalently, `stored = annual old pence × 0.0438068 = annual GBP × 10.5136`, using 1 old penny =
1.05136 Simucents at the capital rate, divided by 12 months and by the engine's ×2 monthly factor.
The year keys, points and annual pound values are unchanged; only the stored Simucent values
change.

Examples:

| Value | Old stored | New stored | Implied annual wage |
|---|---:|---:|---:|
| `staff[0]` (train driver), 1907 | 83,200 | 1,093 | £104.00 |
| `staff[0]` (train driver), 2026 | 59,098,880 | 776,680 | £73,873.60 |
| `staff[10]` (flight crew), 2026 | 77,298,080 | 1,015,854 | £96,622.60 |
| `staff[21]` (senior manager), 2026 | 139,512,960 | 1,833,484 | £174,391.00 |

After correction the examples above become:

- `Airbus ATR-42-500`: annual crew 563,725 Simucredits, **1.79 per cent of purchase**.
- `Airbus A320` (base): annual crew 715,954 Simucredits, **0.494 per cent of purchase**.
- `Junkers F 13` (1920): monthly crew 265.8 Simucredits, **2.75 per cent of purchase**;
  annual crew 3,189.6 Simucredits, **32.9 per cent of purchase**.

## What was not changed

No `.dat` file, no `prices.tab`, no `fuel.tab`, no fare, no vehicle `cost`, `runningcost`,
`fixed_cost`, `max_running_cost`, `upgrade_cost` or overhaul field, and no building or way
`maintenance` field was changed. The recalibrated staffing levels (headcounts and grades) are
unchanged. `New/staff-wages.xlsx` has its `Params` constants, `README` basis notes and
`Reconstruction` stored column updated to the capital conversion; the annual GBP columns are
unchanged.

## Verification

- **Gate 0, symptom regression.** `New/ai/cost-balancing/validate_staff_timescale.py` fails on the
  pre-correction file (14 failures, exit 1) and passes on the corrected file (exit 0). The
  before/after outputs are summarized below.

  | Check | Before | After |
  |---|---:|---:|
  | `staff[0]` 1907 annual charge | £7,913.54 (+7,509%) | £103.96 (−0.04%) |
  | `staff[10]` 2026 annual charge | £7,352,178.66 (+7,509%) | £96,622.58 |
  | ATR-42-500 2026 annual crew / purchase | 1.363707 (fail) | 0.017922 (pass) |
  | Airbus A320 2026 annual crew / purchase | 0.375862 (fail) | 0.004940 (pass) |
  | Junkers F 13 1920 monthly crew / purchase | 2.088812 (fail) | 0.027451 (pass) |

- **Conversion validator.** `New/ai/cost-balancing/validate_staff_timescale.py` checks all 22 grade
  lines, the pair structure, the capital conversion closure, the engine ×2 monthly charging and the
  aircraft symptom ratios. The corrected file passes (`RESULT: PASS`).
- **Existing checks.** `New/ai/validate_field_semantics.py` exits 0 (0 live errors, 31 dormant
  errors in the uncompiled `New/livery-trains/` folder). `validate_traction_maintenance.py` exits 0
  (`failures=0 warnings=46`). `audit_capital_proportional.py` exits 1 with six pre-existing
  unexplained `fixed_cost` rows in `trains/` (`br-cl45`, `ger-belpaire-claud`, `ger-claud`,
  `ger-super-claud`, `lnwr-17in-coal-engine`, `lnwr-cauliflower`); that script reads `.dat` files
  and its register, not `config/staff.tab`, so the failure is independent of this correction.
- **Build copy.** `New/config/staff.tab` was copied to the debug pakset config folder
  `../../simutrans-extended-sources/simutrans/pak128.Britain-Ex/config/staff.tab` as usual; the
  two copies have the same SHA-256 (`A43541664CA7B3D31995A7AA9F7234DD28780DF45072E00FA0DFFC8A91A17DA1`).
  The headless `-generate_map` command launched the ex-15 engine but this shell printed only the
  version line and wrote no `MAP-GEN` line, so the engine load test is not claimed here.
- **Savegames.** The engine serialises the salary table into version-15 saves; an existing save
  keeps its stored salary table on load unless `pak_overrides_savegame_settings = 1` is set or a
  new game is started. This is recorded in [pakset-compatibility](../pakset-compatibility.md).

## Open questions

- Existing savegames continue to charge the old revenue-rate wages until re-saved with
  `pak_overrides_savegame_settings = 1` or started fresh; no automatic migration is performed.
- The `staff.tab` change alters all staff costs in new games, so any balance conclusions that
  assumed the old 76-fold wage bill need re-checking in gameplay. The maintenance, fuel, fare and
  capital values themselves are unchanged.
