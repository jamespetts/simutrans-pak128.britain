---
status: draft
verified: New ex-15 working tree, 2026-11-29; simutrans-extended ex-15 @ 2ec587a
---
# Prices config

**Covers**: `New/config/prices.tab`: the price types, the year-index method, the unit
conversion, and the research required for each type that has no series of its own.

> **Re-derived and applied 2026-12-07.** The way and forge values and the
> maintenance values in this document are superseded by the applied pass; the
> measured evidence it records stands. The forge is measured from a component
> account that separates the formation from the way, not from a
> renewal-versus-creation residual. Model, applied values and residuals:
> [cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md](cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md).
> Routine maintenance is a rate on its own driver, never a share of capital:
> [maintenance-not-a-share-of-capital.md](maintenance-not-a-share-of-capital.md).


## Mechanism

- The engine multiplies a base price by index divided by 100, so an index of 100 leaves the
  price unchanged. Between listed years the index is interpolated linearly; before the first
  year the first value applies; after the last year the last value applies. With the timeline
  off, base prices are returned unadjusted. A type with no entry falls back to `general`.
  Engine mechanism and coverage: [balancing](balancing.md#inflation-recording-ex-15).
- `prices.tab` holds one line per type as `key=year,index,year,index,...`.
  `[CODE New ex-15 @ 8d0603d81]`
- Base prices in `.dat` files and in the finance settings of `simuconf.tab` are in 1900
  terms, and 1900 is 100 by construction. `[CODE New ex-15 @ 8d0603d81]`

## Which series the engine applies

The engine applies a **different series to different object types**. Getting this wrong makes a
`.dat` value and a historical price incomparable, because the two are on different 1900 bases.

| Object | Series applied by the engine | Where |
|---|---|---|
| Vehicle `cost` | `vehicle purchase` | `vehicle_desc_t::get_value` |
| Vehicle `runningcost`, `fixed_cost`, `upgrade_price`, overhauls | `general` (`vehicle maintenance` is commented out and falls back) | `vehicle_desc.cc` |
| Ways, tunnels, bridges, way objects, signals, roadsigns | `infrastructure` | `obj_desc_transport_infrastructure_t::get_value` / `get_base_price`; `obj/roadsign.cc`, `obj/signal.cc` |
| Buildings: stations, station buildings, signalboxes, depots, HQ, city buildings, industries | `buildings` | `building_desc_t::get_price` / `get_base_price` |
| Goods | `goods rate` | `goods_desc.cc` |
| Land | `city land` / `country land` | `karte_t::get_land_value` |
| Engine settings | `general` (`forge_cost_*`: `infrastructure`) | `settings.cc`, `karte_t::get_forge_cost` |

`[CODE simutrans-extended ex-15 @ 2ec587a]`

The in-game figure for an object at a given month is therefore

```
displayed = (.dat x meters_per_tile / 1000) x series(month) / 100 / 100        (scaled objects)
displayed = .dat x series(month) / 100 / 100                                   (unscaled objects)
displayed = per-month figure x 2^(bits_per_month-18) / INT(base_mpt/mpt)       (monthly charges)
```

The series diverge substantially, so substituting `general` for all of them is a material error:
in 2026, `vehicle purchase` is 0.90 times `general`, `infrastructure` 0.57 times, and `buildings`
1.35 times. Before 1900 the three are close but not identical (`vehicle purchase` is about 0.82
times `general` in 1891); after 1950 they are far apart. The first version of the
`cost-balancing-capital` and `cost-balancing-maintenance` workbooks deflated every historical
price with `general`; the 2026-11-22 rebuild uses the series in this table.
`[USER-DIRECTION:2026-11-22]`

## Types and state

Eleven types have a series of their own: `general`, `passenger fare`, `mail rate`,
`corporation tax`, `base rate`, `city land`, `country land`, `buildings`, `infrastructure`,
`goods rate` and `vehicle purchase`. The remaining type is present only as a commented-out
placeholder and therefore uses `general`:

- `vehicle maintenance`

`[CODE New ex-15 @ 8d0603d81]`; `buildings` added 2026-11-15, `infrastructure` and
`goods rate` added 2026-11-16, `vehicle purchase` added 2026-11-17.

The placeholder is flat at index 100. Do not uncomment it without a real series: that would
remove inflation from the category entirely, which is a larger error than inheriting `general`.

`corporation tax` and `base rate` are rates, not index numbers. Their entries are percentages
used as rates rather than as multipliers on a base price; confirm this against the engine.

## Engine change: land base split

- The engine reads `cost_buy_land` for country land and `cost_buy_city_land` for land inside
  towns; the C++ fields are `cst_buy_land` and `cst_buy_city_land`. Inside a town the city
  base is multiplied by 6 (capital), 4 (city) or 3 (town) before applying the `city land`
  index; outside a town the `country land` index applies with no multiplier. The same
  multiplied city base feeds the wayleave deduction on elevated or underground ways.
  `[CODE simutrans-extended ex-15 @ 0d41455e]`
- The city land cost is stored in saves from Extended 15.15. Older saves load with the city
  cost equal to the country cost, and a pakset that sets only `cost_buy_land` mirrors it into
  the city cost. `[CODE simutrans-extended ex-15 @ 0d41455e]`
- `simuconf.tab` carries `cost_buy_land=1500` and `cost_buy_city_land=2625`. The city base is
  set for a reference multiplier of 4: 1500 × 7 ÷ 4 = 2625. With the capital/city/town
  multipliers of 6/4/3, the 1900 urban/farmland ratio is about 10.5:1 for a capital, 7:1 for
  a city and 5.25:1 for a town. Both price types stay at the 1900=100 convention.
  `[USER-DIRECTION:2026-11-15]`
- The value 2625 assumes the multipliers remain and are applied to `cost_buy_city_land`. If
  they are removed, the city base must be 10500 instead. Both values are provisional against
  the `meters_per_tile` scaling and the per-tile land model. Do not change either 1900 anchor
  while the per-tile land model is outstanding. `[USER-DIRECTION:2026-11-15]`

## Unit conversion

The canonical table covering every category of money, with its timescale and monthly factor, is
[conversion-chains](conversion-chains.md). This section gives only the two rates it is built from.

The pakset uses two conversion rates because the engine has two timescales.

- Revenue (short timescale): 1 Simucredit = £0.005208 in 1900 = 1.25 old pence = 0.5208 new
  pence. 80 Simucents = 1d; 192 Simucents = 1 new penny; £1 = 19,200 Simucents.
- Capital and annualised costs (long timescale): 1 Simucredit = £0.396311 in 1900, held as
  `RATE_CAPITAL` on the `Params` sheet of `New/cost-balancing-capital.xlsx`. The derivation is the
  `Currency conversion` sheet of the 2023 working paper `New/Infrastructure balancing
  calibration-2.ods`. `[CODE New ex-15 @ 8d0603d81]`
  `[CODE New ex-15 working tree, 2026-11-23]`

The engine stores money as a signed integer in **Simucents** (1/100 Simucredit); every display
path divides by 100 to show **Simucredits**. Do not call the displayed unit a Simucent.

The index itself is unitless, so the same percentage applies to both timescales. The
conversion rates are for sanity checks: index divided by 100, multiplied by the relevant
rate and the real price for a year, should reproduce the entered value.

## Authoring a series

1. Choose a nominal price series for the class of thing the price type covers.
2. Index equals price(year) divided by price(1900), multiplied by 100.
3. Where the source starts after 1750, extend backwards by holding the real level constant:
   index(year) equals `general`(year) divided by `general`(1900), multiplied by 100.
4. Where the source ends before 2050, extend forwards by holding the real level constant:
   index(year) equals the last index multiplied by `general`(year) divided by
   `general`(last year).
5. Keep both ends of a plateau; drop only interior repeats. A plateau needs its first and
   last points or linear interpolation cuts the corner.
6. Add a `Last updated:` line and name the source, the base year and the transformations in
   the comment ([calibration-sources](calibration-sources.md)).
7. Check the structure: pair count, ascending years, no duplicate years, integers only, and
   no redundant same-value entries.
8. Check the result against a second source at several dates. A block that changes basis
   mid-series produces a step that is not in the historical record; divide by a known real
   price for several years to test it.

## What each outstanding type needs

| Type | What the engine scales | Series required | Main source route |
|---|---|---|---|
| `vehicle maintenance` | Vehicle running, fixed and upgrade costs | Repair and servicing price index | ONS RPI DOCT and CPI repair components for 1987-2026; wage and parts indices before 1987 |

`vehicle purchase` covers `cost` alone. `runningcost`, `max_running_cost`, `fixed_cost` and
`upgrade_price` all follow `vehicle maintenance`, so an upgrade and an overhaul move together;
see [vehicle-cost-model](vehicle-cost-model.md) and [engine-bugs](engine-bugs.md).

## Access

- Free to use: ONS time series and methodology, ORR statistics, GERS handbooks, Savills and
  Knight Frank reports, RICS/RAU summaries, the JST Macrohistory Database, and digitised
  Railway Returns.
- Paywalled or print: Spon's handbook, the BCIS index series, and Feinstein's national accounts
  tables. These need a library or a subscription; record the edition and table used.
- The Bank of England workbook "A millennium of macroeconomic data for the UK" carries long
  annual series that would otherwise need print sources, including the Mitchell building-cost
  index 1845-1938 and Holmans's construction-cost index from 1939 (sheet A32).
  `[LITERATURE:https://www.bankofengland.co.uk/statistics/research-datasets]`
- For era-relative prices, which a year index cannot supply, start from the forum thread
  "A snippet of relative pricing information" ([research-and-forum](research-and-forum.md));
  what it holds for buildings: [prices-forum-fragments](prices-forum-fragments.md).

## Type notes

### `vehicle purchase`

- Implemented 2026-11-17 as a three-block chain plus a hold. Each block and its link:
  - **1856-1938**: Feinstein, *National Income, Expenditure and Output of the United Kingdom
    1855-1965* (1972), table 63 column 6, railway rolling stock, 1913 = 100. The 1856-1920 part
    is an index of the cost of labour and materials, not of quoted prices, so it measures a
    fixed specification rather than a changing machine.
    `[LITERATURE:https://escoe-website.s3.amazonaws.com/wp-content/uploads/2018/10/02122909/TABLES-Feinstein-1972-National-Income-Expenditure-and-Output-of-the-United-Kingdom-1855-1965.xlsx]`
  - **1938-1965**: Feinstein table 63 column 4, plant and machinery, 1913 = 100, linked at 1938
    by a factor of 0.9432. This is a proxy, not a vehicle series. Feinstein's vehicle columns
    are blank for 1939-1947, and plant and machinery is the only continuous published
    engineering-capital index that spans the war.
  - **1965-1997**: Blue Book 1997 tables 13.2 and 13.4, gross fixed capital formation, vehicles,
    ships and aircraft, current prices divided by constant 1990 prices. The pair returns exactly
    1.0000 in 1990, and over its 1987-1997 overlap it tracks `general` to within 0.3 per cent.
    The deflator is scaled so that its 1965 value equals 526.6 on Feinstein's 1913 = 100 basis.
  - **1998-2050**: the 1997 real level held, tracking `general`.
- Two alternative tails were tested and rejected. The Blue Book 2026 pair DLWZ/DLWJ implies
  that vehicle prices fell 4 per cent between 1990 and 1997 while `general` rose 25 per cent.
  ONS CPI D7CO closes the series but covers consumer cars only: no railway rolling stock,
  ships, aircraft or commercial goods vehicles. Neither can carry a single index applied to
  every vehicle type, so the real level is held instead.
- The engine applies one key to every vehicle, so the series is a compromise between cars,
  lorries, buses, locomotives, ships and aircraft, whose real prices moved differently. The
  compromise is stated here and in the file comment rather than hidden.
- The `.dat` purchase costs are not evidence of the correct level and must not be adjusted to
  the index ([vehicle-cost-evidence](vehicle-cost-evidence.md)).

### `vehicle maintenance`

- Covers repairs, overhaul and consumables. Fuel is priced separately in `fuel.tab`; crew is
  priced in `staff.tab`.
- ONS RPI motoring expenditure: maintenance of motor vehicles (series DOCT, January 1987 = 100)
  is annual from 1987; CPI maintenance and repair components are annual from 1988.
  `[LITERATURE:https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/doct/mm23]`
- Before 1987, use railway repair cost per mile from the Railway Returns and British Rail
  statistics, and road vehicle repair cost data, or construct a weighted index of wages and
  parts prices.
- The mix differs by mode. A single index cannot represent a steam locomotive overhaul and a
  bus service at the same time; choose the index that is defensible for the majority of
  vehicles in each era.
- This series is expected to diverge least from `general`. If the result stays close to
  `general` across the game's era, leaving the type on the fallback is preferable to adding a
  fragile series.

### `passenger fare`

- Built as a chain of four blocks. The 1d/mile base is the **low** class; motor bus and tram
  fares are the **very low** class, whose revenue multiplier is 50 against 100 for low
  (`class_revenue_percent[0]` and `[1]` in `New/goods/goods-128.dat`; [class](class.md)). The
  bus series therefore supplies only the rate of change, and the 1937 absolute value is kept.
  The series is a **fare per fare-paying passenger-mile**, not per journey: the blocks that
  measure average receipts per journey are divided by average trip length before they are
  chained, because the `.dat` fare is charged per kilometre. The DfT block is a fixed-basket
  fare index and needs no division.
  `[CODE New ex-15 working tree, 2026-11-29]`
- Design basis: the 1900 distance structure (the 1844 maximum and the railway mileage tariff)
  is retained for every era, and the post-1937 index follows fare-paying bus yields rather
  than the suppressed rail series. The pakset models a more consistently free-market
  counterfactual than the actual post-war economy, so subsidies, concessionary reimbursement
  and rail fare suppression are excluded. Two consequences are deliberate: the 1900 distance
  structure is flatter than the modern market, so long-distance coach and rail fares sit above
  the actual regulated market; and the low-class rail fare sits above the actual suppressed
  level. `[USER-DIRECTION:2026-11-29]`
- **1750-1937**: rail fares. The basic fare structure is assumed unchanged to 1914; nominal
  third-class fares reached 1.5d/mile in 1923 (Acworth, 2nd ed., p. 207). The 1937 value is
  150.
- **1937-1970**: average receipts per passenger journey for public road passenger transport,
  Great Britain, divided by average trip length. The 1937 anchor, 2.44d, is the Seventh Annual
  Reports of the Traffic Commissioners, the regional bodies that licensed road passenger
  services (*Commercial Motor*, 13 January 1939, p. 62); 1949-1970 are from the Annual
  Abstract of Statistics (1956 ed. Table 230, 1961 ed. Table 234, 1971 ed. Table 244). Trip
  length is 3.2 miles for 1937-1959, equal to the 1960 measured value because no 1948 figure
  was found; 1960-1967 comes from the Annual Abstract (1971 ed. Table 238) and 1968-1970 from
  the 1980 edition (Table 10.2), which gives 3.80 miles in 1970. 1938-1948 fares are a straight
  interpolation between the 1937 and 1949 anchors because the wartime returns are not
  continuous. Each year's index is 150 times its fare per mile divided by 0.7625d.
  `[LITERATURE:https://archive.commercialmotor.com/article/13th-january-1939/62/drivers-hours-warning-in-c-amissioners-annual-repo]`
- **1971-1974**: average receipts per journey from the Annual Abstract (1980 ed. Table
  10.17), divided by the same edition's table 10.2 trip length (4.03 miles in 1971 to 4.04 in
  1974).
- **1974-2004**: the DfT local bus fares index shape, log-scaled with exponent 0.955 so
  that it runs from the 1974 measured fare (1.955p per passenger-mile) to the 2005
  fare-paying yield (23.28p). The index supplies the shape only; its own level is not used.
- **2005-2026**: passenger fare receipts (England) divided by fare-paying passenger miles:
  BUS0501 and BUS05ai receipts, BUS03a_mi miles and the BUS01c concessionary journey share.
  Fare receipts exclude concessionary reimbursement, BSOG, tendering and the fare-cap grant.
  Fare-paying miles assume concessionary journeys have the same average length as the rest.
  `[LITERATURE:https://www.gov.uk/government/statistical-data-sets/bus-statistics-data-tables]`
- Results: 1937 = 150, 1949 = 182, 1959 = 323, 1965 = 450, 1970 = 606, 1974 = 923,
  2005 = 10,993 and 2026 = 16,274. The 2026 value is 1.00 times `general` (16,281). As a
  check, the very-low class (50 per cent) then gives 34.2p per fare-paying passenger-mile,
  against the measured 2026 fare-paying yield of 34.47p (3,506m divided by 10.17bn
  fare-paying miles). `[CODE New ex-15 working tree, 2026-11-29]`
- Real-terms check: the 1d/mile base is the 1844 statutory maximum. The actual average
  third-class fare around 1900 was about 0.55d/mile, which sits in the very-low band rather
  than the low band. Inflated by `general` to 2026 (16,281), 0.55d becomes 37.3p per mile;
  the bus fare-paying yield of 34.2p is 0.92 of that, and the measured rail 29.4p is 0.79.
  Against the 1d maximum the same figures are 0.50 and 0.43, which overstates the real fall
  because almost nobody paid the maximum.
- The pre-war cross-check is the Board of Trade tramway returns: 1.14-1.19d average fare per
  passenger journey in England and Wales from 1903 to 1914, flat across the period. Set against
  rail at 1.57d per mile in 1938, bus and tram fares were below the low-class rail level before
  the war and had caught up by about 1960. That is why the bus series is used for its movement
  rather than as an absolute replacement for the rail level.
- Traps: the 1937 Traffic Commissioners' figure is an all-services average whose operator
  coverage differs from the post-1949 series; no 1948 trip length was found, so the
  1937-1959 value is the 1960 measured 3.21 miles rounded to 3.2, and it sets the level of
  every per-mile value; the trip-length source changes in 1968 from table 238 to table 10.2,
  which puts 1971 at 4.03 miles, 6 per cent above 1970; the 1974-2004 DfT shape is damped
  with exponent 0.955 to meet the measured endpoints and is not a measured path; the pre-2005
  Annual Abstract receipts include concessionary reimbursement; the 2005 block changes
  coverage from Great Britain to England; the fare-paying miles assume concessionary journeys
  have the same average length as the rest, so the after-2005 yield is an approximation; and
  the 2023-2026 fare-cap grant is excluded from fare receipts. The 2026 check (34.2p against
  34.47p) is a level check on the fare-paying basis.

### `buildings`

- Implemented in `prices.tab`. The engine applies this key to building purchase and maintenance
  cost, and to the depot, headquarters, found city, found industry, building removal, field
  removal and transformer costs and the transformer maintenance. A halt building with an
  explicit `cost=` or `station_price=` is also priced through this key.
  `[CODE simutrans-extended ex-15 @ 22cc3af]`
- The station, dock, roadstop, air terminal and post office multipliers do **not** follow this
  key; they follow `infrastructure`. The engine mapping recorded here before the series was
  built said that every `cst_*` multiplier follows `buildings`, and that was wrong: the mapping
  is the same at `d4893f3` and at `22cc3af`, so it was misread rather than changed.
  `[CODE simutrans-extended ex-15 @ 22cc3af]`
- The series is a four-block chain, each block linked on an overlap period and the whole rebased
  to 1900 = 100:
  - **1845-1938**: Mitchell, *British Historical Statistics* (1988) ch VII table 8, building
    costs, 1930 = 100, in sheet A32 column S of the Bank of England "A millennium of
    macroeconomic data" workbook.
  - **1939-1954**: Holmans, *Historical Statistics of Housing in Britain* table M.10,
    construction costs, 1958-60 = 100, in the same sheet, column T; 1940-1947, which that sheet
    omits, from Mitchell and Deane, *Abstract of British Historical Statistics* (1962) ch IX
    table 4.
  - **1955-2013**: BIS output price index, all new construction, 2005 = 100, BIS quarterly price
    and cost indices 2014 Q1, table 1; 2013 is the mean of the four published quarters.
  - **2014-2026**: ONS construction output price index, all new work, 2015 = 100, annual means of
    the monthly series; 2026 is the mean of January to September.
- Link periods: 1938/1939 by continuity, following the join the Bank of England sheet makes (the
  implied 1938 value in the Holmans base is 29.0 against a published 1939 value of 29, so the
  join adds no step); 1955 on the Holmans-BIS overlap; 2014 Q1 on the BIS-ONS overlap.
- Before 1845 the block is a backcast that holds the 1845 real level and tracks `general`. That
  is a tested choice, not a default. The obvious alternative is a wage series: the same workbook
  carries Clark's building craftsmen's money wage for England (sheet A47), overlapping the
  Mitchell index 1845-1914. Fitting a blend of w times the wage ratio and (1 - w) times the
  price ratio to the Mitchell index gives a best fit at w = 0.02 (log RMSE 0.052); w = 0.5 gives
  0.231 and w = 1 gives 0.407. Money wages rose 82% between 1845 and 1900 while the index rose
  10% with prices flat, so a wage-based backcast contradicts the best-documented period and
  ignores the fall in unit labour input. No free pre-1845 building cost series was found; the
  remaining candidates are print or paywalled: Chalklin's building-cost appendix, the London
  *Builder's Price Books* of 1776-1796, and Spon's.
  `[LITERATURE:https://www.bankofengland.co.uk/statistics/research-datasets]`
  `[USER-DIRECTION:2026-11-15]`
- Results: 1845 = 91, 1900 = 100, 1920 = 302, 1955 = 571, 1980 = 4,462, 2026 = 22,040 and
  2050 = 36,854. The 2026 level is 1.35 times `general`; the ratio ranges from about 0.8 (1847)
  to about 1.6 (1980). `[CODE New 2026-11-15]`
- Traps: the blocks measure slightly different things — the Mitchell and Holmans indices are cost
  indices, the BIS and ONS series are output prices paid by clients. Tender prices are not input
  costs; specifications and quality change; VAT replaced purchase tax in 1973. Repair and
  maintenance prices are not spliced in, although the engine applies the same key to
  maintenance, which is more labour-intensive. `[LITERATURE:https://doi.org/10.4324/9780203473283]`

### `infrastructure`

- Implemented in `prices.tab`. Read [prices-infrastructure](prices-infrastructure.md) when
  reviewing or amending this series: the engine coverage verified against the source, the three
  published vintages, the link factors and the treatment of the period before 1980.
- The key covers ways, bridges, tunnels, piers, way objects, signals and roadsigns, their
  maintenance, the `forge_cost_*` settings, and the station, dock, roadstop, air terminal and
  post office multipliers. `[CODE simutrans-extended ex-15 @ 22cc3af]`
- The official series is the ONS output price index for new work: infrastructure, which measures
  roads and bridges and starts in 1980. No free civil engineering series reaches back further;
  the forum's individual structure prices were tested as a substitute and cannot carry an index.
- The `Infrastructure capital costs (historical)` sheet of the 2023 working paper
  `New/Infrastructure balancing calibration-2.ods` holds project costs at specific dates
  (ship canal 1724 to motorway 2011) normalised to 1900. It is a calibration workbook, not a
  price index, and must not be used as one. The live cost workbooks quote the same rows with their
  source keys on the type sheets; take the figure from those, not from the old sheet.
  `[CODE New ex-15 working tree, 2026-11-23]`

### `city land`

- Implemented in `prices.tab`. Covers land purchase inside town boundaries; confirm the
  boundary rule against the engine.
- 1900-1995 uses the JST Macrohistory Database UK nominal house price index (`hpnom`) as a
  land-price proxy. The series is UK-specific, starts in 1899, and has a gap for 1939-1945
  which is interpolated. `[LITERATURE:https://www.macrohistory.net/database/]`
- 1995-2025 uses the ONS series "Land underlying dwellings" (AN.21111, current prices).
  `[LITERATURE:https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/adhocs/3709-landunderlyingcultivationbuildingsandstructuresestimatesfrom1995to2025]`
- The series is an average urban land price. The engine applies its own ×3 (town), ×4 (city)
  and ×6 (capital) multipliers to the base, so `cost_buy_city_land` is set for the ×4 city
  reference; see the engine change section.
- Before 1900 the 1900 real level is held. After 2025 the 2025 real level is held and grown
  with `general` to 2050.
- Traps: the pre-1995 section assumes land prices moved with house prices; the ONS series is
  a total value, not a value per dwelling, so the 1995-2025 growth includes the increase in
  the dwelling stock. Both are first-pass limitations until the per-tile land model replaces
  the index. No United States or other-country land data is used.

### `country land`

- Implemented in `prices.tab`. Covers land purchase outside town boundaries.
- 1900-2024 uses the Savills England farmland series, all land types, from the chart data
  embedded on the Savills rural land values page. The source values are real, rebased to
  2023; they are converted to nominal with `general` and indexed to 1900.
  `[LITERATURE:https://www.savills.co.uk/landing-pages/rural-land-values.aspx]`
- Before 1900 the 1900 real level is held. After 2024 the 2024 real level is held and grown
  with `general` to 2050.
- Savills reports nominal growth of 5.7% a year over the past century and real growth of just
  under 2% a year; the implemented index sits at about 2.6 times `general` in 2026.
- Traps: the series is England, not the whole United Kingdom; the source is a chain of
  several surveys and may contain splice steps (1959-1960 and 1963-1964 are visible in the
  data); holding the real level flat before 1900 misses the Napoleonic and mid-Victorian
  movements.

### `goods rate`

- Covers goods revenue. Implemented in `prices.tab` on 2026-11-16; specified in
  [prices-goods-rate](prices-goods-rate.md); the measured evidence and source records are in
  [goods-rate-evidence](goods-rate-evidence.md).
- The 1900 anchor has two parts: the game's base rates are the c. 1890s statutory maximum
  schedule (the Ackworth p. 145 GER table converted in `goods-128.dat`), while the index
  measures charged rates, with the pre-war charged average of 1.235d per ton-mile as 100.
- The earlier plan to build the series from the Board of Trade *Railway Returns* is
  superseded: those returns contain no ton-mile or per-ton-mile columns (official ton-mile
  statistics begin 1919/1920), and the GERS handbook was identified as the *British Railways
  Yearbook* series, from which the 1948–1977 measurements were taken.
  `[LITERATURE:https://archive.org/details/railwayreturns00britgoog]`
- Traps (scale percentages against measured blends, mix shift, basis steps, real against
  nominal) are recorded in [prices-goods-rate](prices-goods-rate.md).

## Order of work

1. `vehicle maintenance`. Remains on the fallback, and the evidence suggests it should stay
   there. No UK maintenance or repair price index exists before January 1987, and the series
   available from that date measure private motor cars. A series that is `general` for 237 years
   and motor cars for 39 years is worse than the stated fallback. Revisit only if a rail or
   engineering repair price series is found.

`infrastructure`, `goods rate`, `buildings`, `vehicle purchase` and the land pair (`city land`,
`country land`) are implemented; the `infrastructure` method is set out in
[prices-infrastructure](prices-infrastructure.md), the `goods rate` one in
[prices-goods-rate](prices-goods-rate.md), and the `vehicle purchase` one above. The land pair
will be revisited when the engine models land value per tile.

## Open questions

- Confirm from the engine source which `.dat` fields each price type scales, especially the
  split between vehicle purchase and vehicle maintenance.
- Confirm that `city land` applies inside town boundaries and `country land` outside.
- Confirm the `meters_per_tile` scaling of `cost_buy_land` and `cost_buy_city_land` before
  the per-tile land model replaces the index. The base split carries the 1900 urban/farmland
  ratio; the absolute land levels still depend on that scaling.
