---
status: draft
verified: simutrans-extended ex-15 @ 2a60e66159 and 3a648db873 plus the 2026-11-28 working tree;
  New ex-15 working tree, 2026-11-28
---
# The conversion check

**Covers**: the mechanism that turns a `.dat` price into an in-game price, the resulting pounds per
raw unit, and the in-game confirmation at the pakset's 125 m/tile, 22-bit settings. Parent:
[balance-synthesis](balance-synthesis.md), which holds the operating account that depends on it.

## The mechanism

1. `set_scale()` computes the stored values:
   - `price = base_cost × meters_per_tile / 1000`, rounded to the nearest Simucent;
   - `maintenance_milli = base_maintenance × meters_per_tile`, in thousandths of a Simucent.
2. The tooltip and the charge read those stored values. The tooltip multiplies by
   `1000 / meters_per_tile` and divides by 100; the maintenance path divides the milli value by
   100,000 after the monthly and index factors.
3. The length factors cancel: per kilometre the displayed capital is `.dat / 100`, and the
   maintenance is `.dat × 0.02` per kilometre per month.
4. The engine applies the object type's price series at the current month. At 1900 the index is
   100.
5. `calc_adjusted_monthly_figure` doubles monthly charges: `2^(22-18) / INT(1000/125) = 2`.

The engine rescales the stored values at world load, after `karte_t::init`, and when
`meters_per_tile` changes (commit `2a60e66159`), so the two length factors cancel in normal play.

## The conversion

| Step | Capital | Maintenance |
|---|---|---|
| `.dat` value | 1 raw unit | 1 raw unit |
| engine scale | × 0.125 | × 0.125 |
| kilometre | × 8 | × 8 |
| display | ÷ 100 | ÷ 100 |
| monthly factor | — | × 2 |
| timescale, capital | × £0.396311 | × £0.396311 |
| **combined** | **× £0.00396311 per km** | **× £0.00792622 per km-month** |

One raw `.dat` unit is therefore £0.00396311 in 1900 for a capital amount and £0.00005208 for a
revenue amount. The capital rate scales one-off purchases and annualised charges; the revenue rate
scales anything charged per kilometre of travel.

## Confirmation at 125 m/tile and 22 bits

| Object | `.dat` cost | `.dat` maintenance | Way | Forge | Total | Maintenance |
|---|---:|---:|---:|---:|---:|---:|
| `wssri` | 75,000 | 500 | 750.00 | 880.00 | 1,630.00 | 10.00 |
| `wssr_light` | 32,000 | 375 | 320.00 | 880.00 | 1,200.00 | 7.50 |

The way and total columns are `.dat × 0.01`; the maintenance column is `.dat × 0.02`. The
`forge_cost_track = 88000` setting used in this check has since been re-derived to 76,400;
the arithmetic here checks the engine conversion only, not the forge value. The current
forge and its derivation are in
[cost-balancing/way-cost-and-maintenance-pass-2026-12-07](cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md). The drag estimate shows 16 tiles as 2.00 km, confirming the 125
m/tile scale. The capital figures are exact; the maintenances are exact because the milli value
carries the fraction instead of truncating it.

## What it confirms

- The measured permanent-way-only cost is £1,300-1,900 a kilometre.
- `wssri` at 750 a kilometre is £297 a kilometre: four to six times too low.
- `wssr`, the plain 86 lb/yard way at 55,000 a tile, is £218 a kilometre: six to nine times too
  low.
- The 97½ lb/yard `wssri-intermediate`, with its 15,000 forge, is £416 a kilometre: three to four
  times too low.
- Infrastructure capital is therefore too cheap, not too expensive, and the maintenance finding
  follows the same direction.
