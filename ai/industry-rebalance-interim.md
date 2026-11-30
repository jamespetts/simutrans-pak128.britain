---
status: draft
verified: New ex-15 @ 9d2bd0fcc
---
# Interim industry rebalance (15.x)

**Covers**: `New/industry/*.dat`, `New/industry/martin509-industry-rebalance-workbook.xlsx`,
and the 30 November 2026 merge of Martin Rivard's `ex-15-industry-rebalance` branch
(head `b3faed2cf`).

## Purpose

The full industry rebalance is a 16.x project. This merge takes Martin Rivard's
historical demand calibration as the 15.x interim basis so that players can test it and
report the flaws in play. It is not the final balance. This document records what was
taken, what was changed for the dairy chain, and what remains to be dealt with.

## What was merged

- 27 `industry/*.dat` files: 98 existing factory objects changed and five new objects
  added by the branch (`ClothesShop1960`, `ClothesShop1990`, `SupermarketSmall1990`,
  `SynthTextileMill1950`, `SynthTextileMill1980`). This merge adds `Dairy1985`.
- The new objects use existing image sheets; the industry references resolve.
- The bus-stop work in the branch was **excluded**. It is superseded by the
  29 November 2026 cost pass and remains a separate question.
- The `.github/workflows/deploy-nightly.yml` change was excluded.
- English `text/en.tab` entries were added for the new objects. Other language tabs were
  not completed: the branch's Italian, Japanese and Swedish entries were kept, and the
  remaining names are left for a separate pass.
- `industry/industry.xlsx` was renamed to
  `industry/martin509-industry-rebalance-workbook.xlsx`; it records Martin's demand and
  distribution-weight calculations and is kept as reference, not as pakset content.

## The dairy model

`milk` is bulk milk, measured in churns; it is not consumer-ready bottled milk.
`canned_food` is the packaged-food good (its English display name is `packaged food`); it
represents bottled milk and other packaged food. The chain therefore works as follows.

- **Before 1985** a dairy is a consumer sink: it takes bulk milk and has no output. Its
  `population_and_visitor_demand_capacity` is 0, so the engine consumes the milk over time
  as an ordinary consumer rather than through visitors. This represents the unseen milk
  float that delivered milk to households. `Dairy1945` and `Dairy1975` are in this form.
- **From 1985** `Dairy1985` is a producer: it takes bulk milk and produces packaged food.
  `Dairy1975` retires at the start of 1985 and upgrades to `Dairy1985`. The conversion is
  5 units of bulk milk to 1 unit of packaged food by unit count; it represents bottling,
  not cheese making.
- **Shops do not take bulk milk.** Milk was removed from `Supermarket1950`,
  `Supermarket1960`, `Supermarket1980`, `SupermarketSmall1990` and `Convenience1975`.
  The modern shops that sell bottled milk (`Supermarket1980`, `SupermarketSmall1990` and
  `Convenience1975`) have higher `canned_food` input factors instead, so the packaged milk
  reaches them through the dairy rather than as bulk milk.
- **Packaged-food producers.** `Dairy1945` (from 1945) and `Dairy1975` (from 1975)
  previously produced packaged food. That was removed. The 1945 and 1975 cannery
  distribution weights were restored to their pre-branch values (meat 6 and 4, fruit 9
  and 6, fish 6 and 4) so that the canneries, rather than the dairies, carry
  packaged-food supply before 1985. The
  1860 and 1900 cannery cuts were kept, because they match the lower canned-food demand
  and are not connected to the dairy change.

The field meanings used above are in [factory fields](../objects/factory-fields.md);
`range` is a production variation, not a catchment radius, and
`population_and_visitor_demand_capacity=0` is what makes a no-output factory an ordinary
consumer rather than a visitor-driven one.

## Deferred issues

1. **Full 16.x rebalance.** The interim numbers are a basis for playtesting, not a final
   calibration.
2. **Early milk demand.** `Dairy1750` and `Dairy1840` still have an effective milk demand
   of 210 each. The workbook's historical target is about 69 for 1750 and 125 for 1875.
   The early dairies were not reduced in this merge; decide whether to do so in 16.x.
3. **Milk supply.** Cattle farms were not changed. Late milk demand rises from the old
   `Dairy1975` figure of 50 to about 300 on the new `Dairy1945`/`Dairy1975`/
   `Dairy1985` series. Check cattle-farm field capacity in play; if milk is short, the
   supply side needs a separate pass.
4. **Pre-1985 supermarket demand.** `Supermarket1950` and `Supermarket1960` lose the milk
   stream, so their remaining goods demand is lower than the branch's figures. Their
   distribution weights were derived from floor area, not from the basket, so they may now
   be too common for the goods they sell. Watch whether they under-demand other goods and
   adjust weights or factors in 16.x.
5. **Packaged-food balance.** Canneries and `Dairy1985` now share packaged-food supply.
   The cannery weights were restored to preserve the branch's total supply, but the
   workbook's absolute totals are not a reliable check (see item 9). Watch for idle
   canneries or empty shop shelves after 1985.
6. **Synthetic textile inputs.** `SynthTextileMill1950` and `SynthTextileMill1980`
   consume `Chemicals` and `Plastik` from oil refineries. On the branch's own numbers one
   1950 mill consumes about 81 plastic a month while one 1925 refinery produces about 28,
   and the mill's distribution weight is twelve times the refinery's. Plastic may be the
   binding constraint; check before relying on the modern textile chain.
7. **Beer supply.** Early pub demand rises sharply (for example `Pub1750` beer demand
   32 to 172) while breweries are unchanged. Check early beer supply.
8. **Field-based producers.** `ArableFarm1975` halves its field count with an unchanged
   output factor, which cuts its output by about a third while the workbook raises flour
   demand. The orchard changes cut output per field sharply while doubling field counts.
   These are plausible only if the old field outputs were overbuilt; verify in play.
9. **Workbook baseline.** Several `current` rows in
   `martin509-industry-rebalance-workbook.xlsx` do not reproduce the pre-branch `.dat`
   values. For example, the workbook lists `Supermarket1960` as weight 14, productivity 14
   and input factor 16, while the pre-branch object has 9, 80 and 100; it lists
   `ClothesShop1910` as 15, 20 and 100, while the pre-branch object has 15, 5 and 100.
   The `new` columns do match the branch. Do not use the workbook's `% change` or
   `old total` columns as a measure of the change without re-deriving them.
10. **Other languages.** Only `text/en.tab` was completed. The branch's Italian, Japanese
   and Swedish entries were kept where they exist; the new `Dairy1985` and
   `SynthTextileMill*` names still need translation.
11. **Bus stops.** The branch's bus-stop costs were excluded. PR #176 and the separate
    cost work are the place to settle that question; do not reapply the branch hunk.
12. **Watch list.** `SteelMill1990` range changed from 0 to 212, `ForestSawmill1970`
    field count from 32 to 620, and the 1975 cannery weights were restored. These are
    intentional parts of the merge but are worth watching in play.
13. **Savegames.** A save made before 1985 keeps its dairies as consumer sinks; a save
    that crosses 1985 will see `Dairy1975` retire and `Dairy1985` become available. The
    dairy model was fixed now, rather than reverted later, so that a future change does
    not silently turn existing dairies into producers. Existing shops that held bulk milk
    will lose that stock when their descriptors no longer list `milk`; this is a one-time
    transition, not a later reversion. Test a save that crosses 1985.

## Open questions

- Should the early dairies be reduced to the workbook's milk target in 16.x?
- Should cattle farms be expanded to meet the higher late milk demand?
- Is 5:1 the right bulk-milk-to-packaged-food ratio, or should it be derived from churn
  and pallet volumes?
- Which of the branch's field-count and output changes are historical corrections and
  which are compensating adjustments for the old over-production?
