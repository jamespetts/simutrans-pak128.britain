---
status: record
verified: New working tree 2026-12-07; full `.dat` scan of 2,669 files, 2026-12-07
---
# Spurious derived-linkage audit, 2026-12-07

**Covers**: every recurring-cost field in the pakset (`maintenance`, `fixed_cost`,
`fixed_maintenance`) and every other value computed from a capital or capacity figure,
tested for a linkage that the evidence does not establish. This is the pakset-wide
follow-up to the way and forge rebase and to
[maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md).

**Nothing was applied by this audit.** It is a report; the fixes are listed in §4.

## The test

For each linkage:

1. Is it a **level coincidence** or a **scaling law**? A single observation that A/B = n
   does not show that A changes when B changes. A scaling law needs at least two
   observations of the same class in which B changed and A changed in proportion, with
   the other drivers held equal.
2. Is B a **plausible physical driver** of A? Extent, traffic, component count and
   operating regime drive upkeep; construction price does not.
3. **Would the value change if B changed, and should it?**

## 1. Suspect families

| # | Family | Rows | Field | Share of capital | Established? | Treatment |
|---|---|---:|---|---|---|---|
| 1 | Station, terminal, quay, harbour, goods-shed, staging-inn and bus-stop buildings | 76 | `maintenance` | 1.15%/yr | no: one budget ratio per type | convert to £/place-year and £/m²-year; the level can stay because capital is per place |
| 2 | Depots, plus `BulkGoodsBunker` and `OldPostOffice` | 29 | `maintenance` | 1.5%/yr | no: a general building benchmark, not a depot measurement; the Midland's own rate is 0.19-0.39% | convert to £/road-year and £/vehicle-space-year, per depot subclass |
| 3 | Concrete platforms, small concrete station building, car yard, fluid storage, modern goods warehouse, modern post office | 11 | `maintenance` | 2.0%/yr | no | convert to £/object-year from the report 59 floor-area rates |
| 4 | Old goods warehouse, livestock pen | 2 | `maintenance` | 5.0%/yr | no: a floor-area capital rate applied as a share | convert to £/m²-year |
| 5 | Wooden station building and platforms | 3 | `maintenance` | 6.0%/yr | no | convert to £/m²-year |
| 6 | Tunnels (rail, tube, power) | 21 | `maintenance` | 1.0%/yr | no: 1% was fitted so that 1% of a capital band landed on a measured renewal figure | rebase on 1.5-2.5 × the plain-line km-year rate |
| 7 | Maglev guideway | 6 | `maintenance` | 0.15%/yr | no: a planning rate at one point | keep as `ESTIMATE`; do not rescale with capital |
| 8 | Unpowered rail gates | 2 | `maintenance` | 1.5%/yr | no | £/object-year |
| 9 | Piers | 111 | `cost` | 0.19 × the bridge cost | no: a substructure share from another family | £/m of support structure; maintenance stays 0 |
| 10 | Water vehicles | 82 | `fixed_cost` | 1.0-5.0%/yr | no: single ratios (Martin 1924, Kirkaldy 1914) | per gross ton-year |
| 11 | Aircraft | 230 | `fixed_cost` | 2.0-8.2%/yr | partially: the numerator is a measured engineering cost per flight hour, but it is divided by a depreciation assumption | £/flight-hour or /km-year |
| 12 | Boat holds | 2 | `fixed_cost` | 1.0%/yr | no | `UNAVAILABLE` |
| 13 | Carts and the legacy road line | 94 | `fixed_cost` | 5.0%/yr | no, and already recorded as unsourced | `UNAVAILABLE` |
| 14 | Livery-train variants | 38 | `fixed_cost` | 5.0%/yr | no: a share of a placeholder price | recompute from the family head |
| 15 | All vehicles | 1,000 | `upgrade_cost` | 50% of `cost` | no for bus, air, boats, trams, most trains | per-class rebuild invoice, or `UNAVAILABLE` |
| 16 | Aircraft overhaul | 156 | `initial_`/`max_overhaul_cost` | 2.5-15% | partially: stated at the research-ceiling bound | keep as a renewal provision; check `P ≤ A` |
| 17 | Ships overhaul | 111 | `initial_`/`max_overhaul_cost` | 5-15% | partially: a fraction of the hull is replaced | keep, but keep out of `fixed_cost` |
| 18 | Roadsighs | 210 | `signal_upgrade_cost` | 100% of `cost` | no | delete or state "rebuild = new price" |
| 19 | Signalboxes, stations, depots | 97 | `cost` | per capacity unit | partially: one observation each | mark `ESTIMATE` |
| 20 | Tram permanent way | 7 | `maintenance` | per-lb rate equals 1.76% of the capital slope | no | state the per-lb rate and check it is not the capital slope |

The detector `cost-balancing/audit_capital_proportional.py` reports **126 rows** of 2,669
`.dat` files on the tree as checked out.

## 2. Legitimate, do not change

- **Signals and lineside boards**: `maintenance` 421, 1262 and 93 raw are £5.01, £15.00
  and £1.11 per object-year — absolute measured rates. The 12.5% match against a £120
  signal is arithmetic, not a derivation.
- **Signalboxes**: £6.43 a box-year and £19.46 a controlled-post-year; the percentages
  scatter 0.68-4.76%, the signature of a driver-based rate.
- **Rail, canal, power-line, road and air way maintenance**: flat within class and
  independent of capital. `cssr` £334/km-year on £19,314 of capital; `canal` £33.86 on
  £1,850-272,000. The 0.15-0.40% matches are coincidences.
- **Rail vehicle measured heads**, the bus, lorry, van and trailer heads, and the horse
  rate: measured per-vehicle-year or per-animal-year figures.
- **The fixed/running duty pair** (60/40, 65/35, 70/30, 75/25): a duty-coherence identity,
  not a scaling claim.
- **`max_running_cost = runningcost`**: the same quantity with `M = 1`, not a different
  one.
- **Depot, station and signalbox capital per road, place or route**: a measured per-unit
  capital rate is a legitimate way to price a unit; only its propagation into
  `maintenance` is the defect.

No physics quantity was found derived from a money quantity; the direction found is price
from capacity.

## 3. Legitimate inferences

- **Depots and station buildings are homogeneous in capital per driver** within a
  subclass, so `upkeep = (m/k) × capital` is arithmetically a per-driver rate. This is the
  area bridge, an `ESTIMATE`, not a scaling law. Check: depots are **not** uniform across
  waytypes (£753/road steam, £412/car tram, £146/bus road), so each subclass needs its own
  rate.
- **Water and aircraft overhaul events** are genuine renewal provisions, because a fraction
  of the asset is replaced. Check `P ≤ A`; it holds for the ATR 42 (13.8% against 22%).

## 4. Prioritised fix list

**Status 2026-12-07: applied.** Every family below except the ones named as
out of scope has been rebased, and the applied values, the derivations and the residuals are in
[recurring-cost-pass-2026-12-07](recurring-cost-pass-2026-12-07.md). Two of this audit's premises
were corrected by the engine when the pass applied them: a depot's `cost` field **is** charged
(`simtool.cc` `get_depot_price`), and a vehicle's `upgrade_cost` is the price of the **target**
vehicle, so the correct value is the vehicle's own `cost` and the field was removed. A pier is one
tile of elevated structure with a deck, so it shares one measured class with the bridge of its
material rather than taking 19 per cent of it; see [objects/pier](../objects/pier.md).

**Scope of the next pass, by user direction 2026-12-07:** every family in §1 that is a
recurring cost computed from the object's own capital, plus the piers (§1 row 9) and the
vehicle `upgrade_cost` (§1 row 15). Signalboxes are **accepted as correct as the research
data allow** and are not to be rebased. The brief is `ai/temp/handoff.md`.

1. **Tunnels, 21 rows**: £ per route-kilometre-year as a multiple of the plain-line rate
   (1.5-2.5×). Source: the Network Rail tunnel aggregate converted to an absolute
   per-metre-year, plus the 1878-2015 railway series.
2. **Buildings, 121 rows**: £/place-year and £/m²-year. Source: the report 59 floor-area
   ladder, and the Mill/Seeley per-m² upkeep rates. Where capital already equals a
   per-unit rate × units, rewriting it as the per-unit rate keeps the level and removes
   the sensitivity.
3. **Water and aircraft heads, about 275 sections**: £/gross-ton-year (Martin 1924,
   Kirkaldy 1914) and £/flight-hour (BOAC engineering cost per flying hour). Keep the
   overhaul events as renewal provisions.
4. **`upgrade_cost` (1,000 rows) and `signal_upgrade_cost` (210 rows)**: a rebuild or
   refurbishment invoice per class; where none exists, `UNAVAILABLE` and the engine
   default.
5. **Carts, holds, livery variants, piers and electrification components**: remove the
   invented shares and record the gap.

## 5. Residuals

- The lorry overhaul bands (35-50%, 44-56%, 25-35%, 20-30%) may be measured against new
  prices that are themselves estimates; treat as estimates.
- The electrification component maintenance rates (£47-181/km-year) are sums of
  components, not shares, but no measured per-track-km series stands behind them; the
  family is `UNAVAILABLE` under the rule.
- The detector's 126 and an earlier count of 127 differ because the tree changed; the
  script is authoritative for the tree as checked out.

## Open questions

- Which measured per-m²-year or per-place-year building upkeep rate should replace the
  1.15% and 2.0% station ratios?
- Does any British source give a measured per-gross-ton-year ship upkeep series?
- Is `upgrade_cost` a quantity the engine needs, or should it default to `cost`?
