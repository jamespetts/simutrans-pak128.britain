---
status: draft
verified: none
---
# Aircraft maintenance rate: annual maintenance as a share of capital

**Covers**: measured evidence for (1) annual engineering or maintenance cost per aircraft-year
against the capital or new-build price of the same aircraft, by type and era; (2) whether a
freighter or mail conversion changes annual maintenance against the passenger version of the same
airframe; (3) the heavy-check (C-check and D-check) cost as a share of capital and its interval.
The deliverable is evidence and a recommendation only: no value is applied here and no `.dat`,
workbook or existing knowledge-base file is changed. Parent evidence:
[aircraft-maintenance](../vehicle-cost/aircraft-maintenance.md),
[source-composition](../vehicle-cost/source-composition.md),
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md);
schema: [wear-research-brief](wear-research-brief.md);
rules: [evidence-standards](../evidence-standards.md); grades: [claim-tags](../claim-tags.md).
Register: [research-aircraft-maintenance-rate-rows](research-aircraft-maintenance-rate-rows.csv).

## Terms

- **Engineering column**: one of six columns in Hall's BOAC cost breakdown per flying hour (Fuel,
  Engineering, Obsolescence, Landing fees, Traffic handling, Minor costs). It is BOAC's whole
  engineering spend: line maintenance, base maintenance (heavy checks), workshops and components.
  The Table 2 note "Costs increased due to engineering work to extend useful life" and the marked
  mid-life update cells show that major works events are inside it `[LITERATURE:https://www.vc10.net/Data/Economics_VC10.html]`.
- **FH, FC, EFH, EFC**: flight hour, flight cycle (one takeoff), engine flight hour, engine flight
  cycle.
- **Light C check / heavy check / D check**: the airline maintenance ladder. A **C check** is the
  periodic base check (the pakset's overhaul event candidate). A **heavy check** is the combined
  visit carrying the six- or twelve-year structural inspection (A320 C4/C8; 777 C6; historically
  the **D check**, 6-10 years and 50,000+ man-hours
  `[LITERATURE:research-pricing-report-40.md §1.5]`). A **base-check cycle** is the full run of
  checks between two heavy checks.
- **Reserve**: money accrued per flight hour, flight cycle or month against a future maintenance
  event; a cost rate, not a payment record.
- **Share of capital**: annual maintenance money divided by the aircraft's price. The denominator
  must name its **price basis** (original new-build price, price restated to the observation year,
  or residual value), because the ratio moves by a factor of two across the bases. Every ratio
  below states the basis. The pakset `cost` field is a purchase price
  ([evidence-standards](../evidence-standards.md#field-register)), so ratios against the original
  new-build price are the applicable ones.
- **Anchor**: the life stage an observation represents, per
  [evidence-standards](../evidence-standards.md#interpolation-extrapolation-and-inheritance).
  "Mid-life" below means aircraft age 5-6 in a 20-25-year life.

## Field quantities (quoted from [evidence-standards](../evidence-standards.md#field-register))

| Field | Registered quantity |
|---|---|
| `cost` | "Purchase or construction price of the object itself, excluding crew, fuel and station staff." |
| `fixed_cost` | "Monthly standing cost of the object itself." Raw cost per game month. |
| `runningcost` | "Per-kilometre cost of the object itself at the start of the overhaul cycle." Raw cost per km. |
| `max_distance_between_overhauls` | "Distance between heavy works events, converted from the historical interval at the class duty." Game km. |
| `max_months_between_overhauls` | "Calendar interval between heavy works events, whether or not the vehicle is used." Game months. |
| `overhaul_month_tenths` | "Out-of-service time for one heavy works event." Tenths of a game month. |

The event-cost ladder `initial_overhaul_cost` -> `max_overhaul_cost` over
`overhauls_before_max_cost` events is charged through `max_distance_between_overhauls`
([maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md#what-the-engine-charges-summary)).
The rate researched here is the **share of capital**: `(12 x fixed_cost + runningcost x mean annual
km + annualised overhaul provision) / cost`. The current state `[CODE New ex-15 working tree,
2026-11-30]`: `evidence_data.py` line 365 `AIR_MAINT_RATIO = 0.20`, commented "BOAC VC10 1969/70
GBP 49,057 against a VC10 capital of GBP 209,085"; `recompute_families.py` line 89 `AIR_RATE =
0.20`; the overhaul event is 2.5% -> 5% of capital every 4,200,000 km.

## Source table

All external pages fetched and read 2026-11-30. Money as stated by the source; ratios computed
here are `DERIVED` with the arithmetic shown.

| Year | Type | Annual engineering/maintenance | Capital / new price | Ratio | Scope and inclusions | Source | Tag |
|---|---|---|---|---|---|---|---|
| 1969/70 | BOAC Standard VC10 | £130/FH = £390,000/yr at 3,000 h; £474,500 at 3,650 h | £2.95m "typical purchase price from 1964" | **13.2%** (3,000 h on the 1964 price), **16.1%** (3,650 h), **9.2%** (3,000 h on the price restated to £4.22m in 1971) | Engineering column only; fuel, obsolescence, landing fees, traffic handling, minor costs excluded; major works inside (see Terms); airframe/engine split not itemised | [vc10.net](https://www.vc10.net/Data/Economics_VC10.html), Hall 1974 Table 1 | `[LITERATURE:https://www.vc10.net/Data/Economics_VC10.html]` |
| 1969/70 | BOAC Super VC10 | £123/FH = £369-449k/yr | not stated | UNAVAILABLE (12.5-15.2% at the £2.95m basis) | as above | Hall 1974 Table 1 | `[LITERATURE]` |
| 1969/70 | BOAC 707-436 | £120/FH (1972/73: £141) | not stated | UNAVAILABLE | as above; the 1972/73 rise is the mid-life wing programme | Hall 1974 Table 1 | `[LITERATURE]` |
| 1969/70 | BOAC 707-336 (freighter for much of its career) | £102/FH (1972/73: £117) | not stated | UNAVAILABLE | as above; confounded by the later -320B airframe and JT3D engines | Hall 1974 Table 1 | `[LITERATURE]` |
| 1967-69 | BOAC 707 wing structural overhaul | £835,000 (per aircraft or fleet: the page is ambiguous) | £2.95m class | not computable | Life extension 30,000 -> 50,000 FH | [vc10.net](https://www.vc10.net/Data/Economics_VC10.html) | `[LITERATURE]` |
| 2006 | A320 family benchmark | **$2.51-2.58m/yr** (=$898-920/FH x 2,800 FH) | not stated in the guide | UNAVAILABLE as a ratio | Full direct maintenance: line and ramp $212/FH, A checks $28, base checks $128 (first cycle), heavy components $120, rotables $170-180, engines 2 x $120-126/EFH; overhead excluded | [Aircraft Commerce Issue 44](https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/A320%20FAMILY/ISSUE%2044-A320%20MTCE.pdf) | `[LITERATURE]` |
| 2006 | A320 heavy checks | C4 $0.99-1.11m; C8 $1.5m (Ackert phase bands $0.8-1.15m / $0.72-0.93m) | — | C4+C8 ≈ 1.4-3.3% of a $40-65m value | C4 = C4 tasks + 6-year structural; C8 + 12-year structural | Issue 44; [Ackert 2012](https://www.aircraftmonitor.com/uploads/1/5/9/9/15993320/basics_of_aircraft_maintenance_reserves___v2.pdf) | `[LITERATURE]` |
| 2008 | 777-200/-300 medium-haul | **$5.13-6.30m/yr** ($1,710-2,100/FH x 3,000 FH) | $150-220m new (report 40 §1.5; not found in the fetched guide) | **2.3-4.7%** of new | Full direct maintenance incl. engines; overhead excluded | [Aircraft Commerce Issue 60](https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/Aircraft%20guides/777-200-300/ISSUE60_777MTCE.pdf) | `[LITERATURE]` |
| 2008 | 777-200ER long-haul | **$5.70-7.01m/yr** ($1,200-1,475/FH x 4,750 FH) | as above | 2.6-4.7% of new | as above | Issue 60 | `[LITERATURE]` |
| 2008 | 777 heavy C6 check | $1.55-1.7m at 90 months / 22,500-35,000 FH | as above | 0.7-1.1% of new | 17-18k MH + $700-800k materials incl. interior refurbishment; cycle $3.4-3.6m | Issue 60 | `[LITERATURE]` |
| 2008 | Widebody twin freighters (A300B4, A300-600, A310, 767-200/-300) | $2.62-3.33m/yr (A300-600/A310; $2,180-2,370/FH at 1,200 FH; $1,270-1,330/FH at 2,500 FH); 767 $2.70-5.33m/yr | not stated | UNAVAILABLE | Full direct maintenance incl. engines and QEC; express-package vs general-freight duty | [Aircraft Commerce Issue 56](https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Freight/2008/ISSUE56_FRT.pdf) | `[LITERATURE]` |
| FY2024 | IATA MCX sample, 28 airlines, 2,703 aircraft, avg age 10.6 yr | $5.05m/aircraft-year ($1,522/FH; 3,318 FH/yr) | not in the public report | UNAVAILABLE (report 15 pairs it with an unsourced $50m "market value") | Direct maintenance + overhead; line, components, engines, heavy checks, modifications; 96% passenger / 4% freighter, no split published | [IATA MCX FY2024](https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/fy2024-mcx-report_public.pdf) | `[LITERATURE]` |
| 1956 | BEA fleet (Viscount, Elizabethan, Viking) | 25-30% of total direct operating cost | — | conversion UNAVAILABLE | Maintenance inside direct operating cost; engine overhaul reserves unitemised | Major 1956, [Aeronautical Journal 60(549)](https://doi.org/10.1017/S0001924000126247) | `[LITERATURE]` |

**Arithmetic.** VC10: `130 x 3,000 = 390,000`; `390,000 / 2,950,000 = 13.2%`; `130 x 3,650 =
474,500`; `474,500 / 2,950,000 = 16.1%`; restated basis `390,000 / 4,220,000 = 9.2%`. Cross-check
on the same table's obsolescence column: `130 / 69 = 1.88`; at a 12-14-year depreciation life the
engineering charge is `1.88 / 12` to `1.88 / 14` = 13.4-15.7% of original capital, consistent with
the direct pair. A320: `212 + 28 + 128 + 120 + 170-180 + 2 x 120-126 = 898-920` per FH; `x 2,800 =
$2.51-2.58m`. 777: `1,710-2,100 x 3,000 = $5.13-6.30m`; `1,200-1,475 x 4,750 = $5.70-7.01m`.
Workbook pair: `49,057 / 209,085 = 23.5%` (the code applies 20%). The workbook capital £209,085 is
45-56% of the measured VC10 price on the same deflation basis (£2.95m x 0.1258 ≈ £371,000 at 1964
prices), so the 20-23.5% rate and the 13-16% rate are computed on different denominators.

## Class table

| Class | Measured maintenance share of new price | Heavy-check share / interval | Confidence |
|---|---|---|---|
| Piston airliner (1930-58) | **UNAVAILABLE**. No money pair found. Directional anchor: BEA 25-30% of direct operating cost (1956), not convertible without the capital-charge share of direct operating cost | UNAVAILABLE; engine overhaul lives 750-1,600 h (BEA Darts, 1957-58) | none (gap; routes in Open questions) |
| Turboprop (1950s-90s) | **UNAVAILABLE**; same anchor; modern Dash 8 data is total direct cost only | UNAVAILABLE | none (gap) |
| Early jet (Comet 4, VC10, 707; 1960-80) | **9-16% of new price**, central **13-16%** at the report-15 utilisation, anchor mid-life (VC10, age 5-6). Whole-life average higher: the 707 engineering column rose 17.5% nominal from 1969/70 to 1972/73 on mid-life structural work | The 707 wing structural programme (magnitude ambiguous: £835k per aircraft or fleet) at ~30,000 FH; interval UNAVAILABLE for the class | medium (one type, one operator, one date pair; price basis stated) |
| Narrow-body turbofan (A320/737; 2000-26) | Numerator measured ($2.51-2.58m/yr, 2006); **share UNAVAILABLE** pending a measured A320 price; on $40-65m value bases the share is 4-7% | C4 1.4-2.8% + C8 3.0-3.8% of a $40-50m value (or 1.4-2.3% of a $65-70m list); interval 6 yr / 16,800-26,000 FH (C4), 12 yr / 34,000 FH (C8), D 8-9 yr achieved | low-medium (costs measured; price gap) |
| Wide-body (777, A330, 747; 2000-26) | **2.3-4.7% of new** (777, 2008, on report 40's $150-220m price) | C6 0.7-1.1% of new; 7.5-12 yr / 23,000-35,000 FH | low-medium (price not re-verified) |
| Freighter / mail conversion (same airframe) | At or slightly **below** the passenger version at equal age and duty: heavy-check materials lower (no passenger interior), cargo handling adds man-hours, repaints less frequent; converted freighters are older (non-routine 70-100%+) and fly different duty | Same airframe programme; the 777F shares the 777 family MPD | medium (direction), none (magnitude) |

## Verdict

**1. The maintenance rate.** The universal 20-per-cent rate is not supported as a class value. The
only measured pair (BOAC Standard VC10 1969/70) puts annual engineering at **9-16% of the measured
1964 new price** (central 13-16% at the 3,000-hour utilisation the workbook itself uses), not 20%;
the workbook's stated pair (49,057 against 209,085 = 23.5%, applied as 20%) divides by a capital
figure of £209,085 in 1900 money that is 45-56% of the measured VC10 price on the same deflation
basis. The rate and the price basis must be fixed together, per row:

- If a row's `cost` carries the measured historical new price, the early-jet rate is **13-16% of
  `cost`** (mid-life anchor; a whole-life average of 13-18% is the directionally-correct
  adjustment from the measured age rise, `ESTIMATE` rung 5).
- If a row's `cost` is on the workbook's lower capital basis, **20-23.5%** reproduces the VC10
  spend but is portable only to rows on that same basis.
- Modern classes on measured prices: narrow-body **4-7%** (provisional: the A320 price is
  unmeasured in fetched sources), wide-body **2.3-4.7%**. Piston and turboprop: **UNAVAILABLE**;
  do not apply a rate until a pair is measured or a `[USER-DIRECTION]` accepts the BEA
  direct-operating-cost anchor with its conversion.

In every measured scope the heavy checks are **inside** the engineering/maintenance total (the
BOAC 1972/73 increase is life-extension engineering; every Aircraft Commerce total includes base
checks). The continuous head (`fixed_cost` + `runningcost`) must therefore be the measured total
**less the annualised heavy-check provision** charged through the overhaul fields
([source-composition](../vehicle-cost/source-composition.md) treatment ESTIMATED SPLIT), or the
heavy works are charged twice.

**2. Freighter or mail conversion: no change of rate.** The measured operator evidence (Aircraft
Commerce Issue 56, MNG Airlines technical director and the guide's analysis) is that freighter
heavy checks consume **less material** than passenger-configured aircraft because the passenger
interior is absent, offset by cargo loading and handling systems that "can often require a lot of
man-hours", with repaints less frequent. Converted freighters cost more per check because they are
15+ years old at conversion (third or fourth base-check cycle, non-routine ratio 70-100%+), and
freighters fly different duty (800-1,600 FH/yr express at 0.7-2 FH/FC, or 2,000-5,500 FH/yr
general freight) — those are age and duty effects, not airframe effects. No source read gives a
measured passenger/freighter money pair. **Recommendation**: a freighter or mail variant of an
airframe carries the passenger variant's maintenance at the same class duty; the current
payload-derived seat scaling of maintenance has no measured support (maintenance is per airframe,
engines and duty). A small downward cabin-material adjustment (0-5%) is directionally supported
but unmeasured; it should not be applied without a measured pair. The BOAC 707-336's lower
engineering column is not evidence: the airframe generation, engines and duty all differ.

**3. Heavy-check share and interval: the current pairing is wrong.** The pakset charges 2.5% ->
5% of capital every 4,200,000 km. The 4.2m km is the **light C-check** event distance (A320: "a C
check performed about every 4,200FH", 1.5-1.8 years at 2,800 FH/yr); the 2.5-5% share is the
**heavy-check** share, an event of 6-12 years (A320 C4 at 72 months / 16,800-26,000 FH, C8 at 144
months / 34,000 FH, D 8-9 years achieved; 777 C6 at 90 months / 23,000-35,000 FH; D-check 6-10
years, 50,000+ man-hours). Charging the heavy share at the light interval overcharges the measured
annualised provision by 2-6x and double-counts heavy works already inside the engineering head:

- measured annualised provision (A320 base-check reserve): `$128 x 2,800 = $358k/yr` on a $40-65m
  aircraft = **0.5-0.9% of capital a year** (777: `$97-148 x 3,000-4,750 = $0.33-0.70m` on
  $150-220m = **0.2-0.5% a year**);
- current model: `2.5-5% / 1.75 yr = 1.4-2.9% a year` in overhauls alone.

**Recommendation** (matching the ladder design already recorded in
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md#interval-coverage-and-the-km-gap)):
keep `max_distance_between_overhauls` = 4,200,000 km (light C check, measured) and set the event
ladder to the measured check costs on the row's own price basis: `initial_overhaul_cost` ≈ 0.3% of
`cost` (light C check $126-144k), `max_overhaul_cost` ≈ **2.5%** narrow-body / **1.2%** wide-body
of `cost` (the measured C4/C8 and C6 shares), `overhauls_before_max_cost` ≈ **4** narrow-body (C4
at the fourth C check) and **6** wide-body (C6 at the sixth). The measured age-phase rise in check
cost (+26-55% first-run to aging-run, Ackert) supports the sigmoid shape to `max_overhaul_cost`.
Then set the head = measured annual maintenance less the annualised provision (A320:
`2.51-2.58m - 0.36-0.39m = $2.12-2.22m/yr` for the continuous fields). The 2.5% -> 5% band itself
is defensible only as a heavy-check event **including** engine shop visits and landing gear (the
[aircraft-maintenance](../vehicle-cost/aircraft-maintenance.md) / report 40 band), i.e. if the
head excludes engine and gear reserves; with the engine reserves in the head (as the measured
budgets give them), the airframe heavy-check share is the 0.7-3% measured above.

**What would move each value, and in which direction.** (a) A paired measured (annual maintenance,
new price) row for any class moves the class rate; the piston/turboprop rate would likely land
**above** the early-jet 13-16% (piston engines on 750-1,600 h overhaul lives; BEA's 25-30% of
direct operating cost), the modern rates move **down** on list prices and **up** on transaction
prices. (b) A measured A320-family price c.2006 and verification of the 777 price basis close the
modern share rows. (c) One operator's engineering account or MRO budget for the same airframe in
both configurations at the same duty would quantify the freighter adjustment (expected: freighter
0-5% below passenger). (d) A C4/C8/D invoice per event against the aircraft's price moves the
overhaul shares; folding engines and gear into the event moves the share **up** toward 2.5-5% and
the head **down** by the same provision.

## Open questions

1. **Piston and turboprop maintenance as a share of capital: `UNAVAILABLE`.** Routes: British
   Airways Heritage Collection annual reports 1946-1958 (engineering expenditure and fleet book
   value per type); Crabtree 1955 "Reduction of Airline Costs" (Aeronautical Journal 59(540),
   [DOI 10.1017/S0368393100117389](https://doi.org/10.1017/S0368393100117389), paywalled; its
   "Engineering" definition would also settle the scope of the BOAC column); ICAO Digest of
   Statistics air carrier financial returns (maintenance and depreciation as shares of direct
   operating cost, 1946-1960).
2. **The price basis of each row's `cost`.** Measured pair (measured price, 13-16%) or workbook
   pair (workbook capital, 20-23.5%): the pass must choose one per row. If the pakset's aircraft
   `cost` fields are systematically below measured prices, one rate cannot serve both bases.
3. **The A320 and 777 capital figures.** The A320 guide gives engine values ($7.2m bare CFM56-5B4)
   but no aircraft price; the $150-220m 777 price is recorded in report 40 §1.5 but was not found
   in the fetched Issue 60 guide. Airline filings (SEC EDGAR 10-K purchase-price disclosures) or
   an appraisal source would close both.
4. **Freighter magnitude.** The IATA MCX member version splits freighter and passenger cost (12 of
   28 airlines report both; the public report stops before section 2.2). The BTS Form 41
   per-type table would give 767-300F against 767-300ER directly; `bts.gov` served HTTP 403 on
   2026-11-30 (recorded as an access failure).
5. **Composition of the BOAC engineering column.** The vc10.net notes show major works inside it
   (which upgrades the source-composition row from UNRECORDED to CONTAINED for major works), but
   the airframe/engine/component split remains unitemised; the Crabtree definition would settle the
   overhead question.
6. The wear-research-brief's `quantity` and `area` vocabularies have no cost quantities; the
   register extends them (`maintenance-rate` area; `maint_share_of_new_price_pct` and related).
   A later schema decision should admit cost quantities formally.

## Target-row summary for a later pass

| class | field | value | grade | basis | source | conversion | method | confidence | anchor | comment |
|---|---|---|---|---|---|---|---|---|---|---|
| Early jet | `fixed_cost`+`runningcost`+overhaul, as share of `cost` | 13-16% (whole-life 13-18%) | DERIVED | VC10 £130/FH x 3,000-3,650 h against the £2.95m 1964 price | Hall 1974 via vc10.net | direct ratio on measured pair | derived | medium | mid-life (age 5-6) | replaces the universal 20% only where `cost` is the measured price; net the overhaul provision out of the head |
| Narrow-body turbofan | share of `cost` | 4-7% (provisional) | UNAVAILABLE (numerator MEASURED) | A320 budget $2.51-2.58m/yr; price unmeasured | Issue 44 | needs measured price | derived (pending) | low | fleet-average, first cycle | do not apply until the price pair exists |
| Wide-body | share of `cost` | 2.3-4.7% | DERIVED | 777 $5.13-7.01m/yr against $150-220m new | Issue 60 + report 40 | direct | derived | low-medium | fleet-average (mixed age) | denominator unverified in this pass |
| Piston | share of `cost` | UNAVAILABLE | UNAVAILABLE | BEA 25-30% of direct operating cost not convertible | Major 1956 | missing capital-charge share | — | none | — | routes in Open questions 1 |
| Turboprop | share of `cost` | UNAVAILABLE | UNAVAILABLE | as piston | Major 1956 | as piston | — | none | — | as piston |
| Freighter/mail | same fields | equal to passenger variant at same duty | ESTIMATE | freighter heavy checks use less material; cargo systems add man-hours; converted aircraft older | Issue 56 | inherited from the passenger class | inherited | low | as passenger class | 0-5% downward adjustment directionally supported, unmeasured; reject seat-derived scaling |
| All classes | `max_distance_between_overhauls` | 4,200,000 km (keep) | STATED | light C check every 4,200-4,500 FH achieved | Issue 44 | FH -> km at 857 km/h cruise | measured | medium | fleet-average | event = light C check, not the heavy check |
| Narrow-body | `initial_overhaul_cost` | 0.3% of `cost` | DERIVED | C1/C2 $126-144k against $40-65m value | Issue 44 | direct | derived | low | first cycle | price basis must match `cost` |
| Narrow-body | `max_overhaul_cost` | 2.5% of `cost` | DERIVED | C4/C8 measured $0.99-1.5m = 1.4-3.3% of value | Issue 44, Ackert | direct | derived | low-medium | aging-run upper band | rises 26-55% with age phase (measured shape) |
| Narrow-body | `overhauls_before_max_cost` | 4 | STATED | C4 at the fourth C check (16,800 FH) | Issue 44 | direct | measured | medium | — | wide-body 6 (777 C6 at the sixth check) |
| Wide-body | `max_overhaul_cost` | 1.2% of `cost` | DERIVED | 777 C6 $1.55-1.7m = 0.7-1.1% of $150-220m | Issue 60 | direct | derived | low | mid-life | with engines and gear folded in the band rises to 2-5% and the head falls equally |

## Register

[research-aircraft-maintenance-rate-rows.csv](research-aircraft-maintenance-rate-rows.csv) holds
27 rows on the 20-column schema of [wear-rows-availability](wear-rows-availability.csv): by grade,
5 `MEASURED`, 11 `STATED`, 8 `DERIVED` and 3 `UNAVAILABLE`.

## Access failures and routes

- Built-in `websearch` (Exa) returned HTTP 402 "credits limit" on 2026-11-30; discovery ran on the
  DuckDuckGo HTML endpoint and direct fetches; PDFs were read through the r.jina.ai text
  extraction reader (the `webfetch` tool rejects `application/pdf`, and `shell` was
  permission-denied in this session).
- `bts.gov` data spotlight "Aircraft Maintenance" returned HTTP 403. Route: fetch with browser
  headers or the underlying Form 41 P-12 tables.
- Crabtree 1955 (Aeronautical Journal) is paywalled at Cambridge; article purchase "temporarily
  unavailable". The "Engineering" cost-line definition visible in the search index is a snippet,
  not fetched full text, and is not relied on for any value.

## Sources

1. "Economics of the VC10", vc10.net (compiler J. Hieminga; tables from Hall, G., *Aircraft
   Procurement in BOAC*, 1974, and BOAC annual reports). https://www.vc10.net/Data/Economics_VC10.html — fetched 2026-11-30.
2. *A320 family maintenance analysis & budget*, Aircraft Commerce Issue 44, February/March 2006.
   https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/A320%20FAMILY/ISSUE%2044-A320%20MTCE.pdf — fetched 2026-11-30.
3. *777 family maintenance analysis & budget*, Aircraft Commerce Issue 60, October/November 2008.
   https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/Aircraft%20guides/777-200-300/ISSUE60_777MTCE.pdf — fetched 2026-11-30.
4. *Widebody twin freighter maintenance costs*, Aircraft Commerce Issue 56, February/March 2008.
   https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Freight/2008/ISSUE56_FRT.pdf — fetched 2026-11-30.
5. IATA, *Maintenance Cost Data eXchange (MCX) — Executive Report, FY2024 Data*, January 2026,
   public version. https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/fy2024-mcx-report_public.pdf — fetched 2026-11-30.
6. Ackert, S., *Basics of Aircraft Maintenance Reserve Development and Management*, Aircraft
   Monitor, version 1.0, August 2012.
   https://www.aircraftmonitor.com/uploads/1/5/9/9/15993320/basics_of_aircraft_maintenance_reserves___v2.pdf — fetched 2026-11-30.
7. Major, E. R., "Some Maintenance Aspects of Viscount Operation", *The Aeronautical Journal* Vol.
   60, No. 549, September 1956, pp. 605-617. https://doi.org/10.1017/S0001924000126247 — as recorded in [aircraft-maintenance](../vehicle-cost/aircraft-maintenance.md) §3.
8. Crabtree, H. S., "Reduction of Airline Costs", *The Aeronautical Journal* Vol. 59, Issue 540,
   December 1955, pp. 829-842. https://doi.org/10.1017/S0368393100117389 — extract read; full text paywalled.
9. EUROCONTROL, *Standard Inputs for Economic Analyses*, release 10.0.2, chapter 12 "Aircraft
   operating costs" (IATA ACMG FY2019 collection, 2025 prices).
   https://standard-inputs.netlify.app/chapters/aircraft_operating_costs.html — fetched 2026-11-30 (context only: total direct cost, not maintenance alone).
10. [research-pricing-report-40](research-pricing-report-40.md) §1.5 — the 777 price basis
    ($150-220m) and the D-check statement (AviTrader MRO360, November 2025, Vallair).

**Theory-of-mind audit.** Performed on this report and the register. It found and corrected: the
share-of-capital ratios were first written without naming the price basis, which makes the 20% and
the 13% figures look contradictory when they divide by different capitals; "engineering" was used
before its scope was defined; "heavy check" and "C check" were not separated, which hides the
interval mismatch the verdict turns on; and the freighter conclusion was first stated as "no
difference" when the measured evidence says "no measured difference, with a small negative
direction". Every ratio above states its denominator and every term is defined at first use or
linked.
