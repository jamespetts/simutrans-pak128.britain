---
status: draft
verified: none
---
# Aircraft maintenance as an absolute cost per aircraft-year and per flight hour

**Covers**: measured direct maintenance cost (DMC) per flight hour and annual utilisation for the
aircraft classes in `New/air/**/*.dat`, the measured split between calendar-driven and
usage-driven maintenance, the measured cost of a heavy (base) check per event, and the purchase
prices of the airframes whose cargo, mail or high-density variants are priced inconsistently with
the passenger variant. The deliverable is evidence, arithmetic and a recommendation only: no
`.dat` file, target CSV or index entry is changed here.

**Why this report exists.** Every aircraft row in the pakset currently carries a `fixed_cost` that
is a round share of the row's own `cost` (17.86 per cent for most passenger rows, 13.7, 8.2, 4.7,
3.07 and 9.11 per cent for some others). A share of capital is not a measurement of upkeep
([maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md), Hard Rule 21), and
for aircraft it also produces two further defects: the level is wrong by up to 5.8 times, and the
whole usage-driven cost is charged as a standing monthly charge because every aircraft
`runningcost` is 0. This report supplies the measured absolute rates that replace the share.

Parent evidence: [aircraft-maintenance](../vehicle-cost/aircraft-maintenance.md),
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md),
[source-composition](../vehicle-cost/source-composition.md). Earlier rate research:
[research-aircraft-maintenance-rate](research-aircraft-maintenance-rate.md),
[research-piston-turboprop-maintenance](research-piston-turboprop-maintenance.md). Rules:
[evidence-standards](../evidence-standards.md). Claim tags: [claim-tags](../claim-tags.md).
Deflator: [recurring-cost-deflator](../recurring-cost-deflator.md).

## Terms

Every term below has one meaning throughout this report.

- **DMC (direct maintenance cost)**: the money an operator spends maintaining one aircraft for one
  flight hour, including line maintenance, base (heavy) checks, heavy components, rotable
  components and engine shop visits, and excluding fuel, crew, insurance, landing fees,
  depreciation and engineering overhead. In the Aircraft Commerce budgets quoted here it is the
  sum of the rows of the guide's own "direct maintenance costs" table.
- **FH (flight hour)**: one hour of aircraft flight time, block to block. **FC (flight cycle)**: one
  take-off and landing. **EFH** and **EFC** are the same quantities counted on one engine.
- **Annual utilisation**: FH per aircraft per year. The `.dat` fields do not carry utilisation; it
  is an input to every conversion below, and each row states the utilisation its source assumed.
- **Calendar-driven cost**: cost incurred because time passes, whether or not the aircraft flies:
  daily and weekly (line and ramp) checks, calendar-limited inspections, calendar-limited
  life-limited part replacement. Its driver is the aircraft-year.
- **Usage-driven cost**: cost incurred because the aircraft flies: A checks, base checks, flight-hour
  and flight-cycle inspections, component and engine reserves. Its drivers are FH and FC.
- **Base check / heavy check**: the hangar visit that carries the structural and zonal inspection
  programme (the C check family; the D check where the type has one). In the pakset it is the
  event charged through `initial_overhaul_cost`, `max_overhaul_cost`,
  `overhauls_before_max_cost` and `max_distance_between_overhauls`.
- **GBP1900**: pounds sterling at 1900 prices, the unit in which the engine stores `fixed_cost`
  and `runningcost`. A nominal cost in year *Y* becomes GBP1900 by dividing by
  `index(Y) / 100`, where `index` is the `general` series in `New/config/prices.tab`.
- **Raw field unit**: the number written in the `.dat`. For aircraft the engine multiplies a raw
  `fixed_cost` by `0.01188936` to obtain GBP1900 per aircraft-year, and a raw `runningcost` by
  `0.00005208` to obtain GBP1900 per kilometre. Both factors are those recorded in the
  [evidence-standards](../evidence-standards.md) review checklist and verified against
  `ai/temp/inspect-air.csv` on 2026-12-07: an A320 raw `fixed_cost` of 5,859,595 gives
  GBP1900 69,667, and a raw `cost` of 787,514,856 gives GBP1900 390,126.
- **Block speed**: the distance an aircraft covers per flight hour including taxi, climb and
  descent, in kilometres per hour. It is a model parameter, not a measurement of the aircraft's
  maximum speed, and it is the conversion from a per-FH cost to the engine's per-kilometre
  `runningcost`.
- **Anchor**: the life stage an observation represents: `new`, `mid-life`, `end-of-life` or
  `fleet-average`.

## Field quantities

Quoted from the field register in [evidence-standards](../evidence-standards.md):

| Field | Registered quantity |
|---|---|
| `cost` | "Purchase or construction price of the object itself, excluding crew, fuel and station staff." |
| `fixed_cost` | "Monthly standing cost of the object itself." Raw cost per game month. |
| `runningcost` | "Per-kilometre cost of the object itself at the start of the overhaul cycle." Raw cost per km. |
| `max_distance_between_overhauls` | "Distance between heavy works events, converted from the historical interval at the class duty." |
| `max_months_between_overhauls` | "Calendar interval between heavy works events, whether or not the vehicle is used." |
| `overhaul_month_tenths` | "Out-of-service time for one heavy works event." |

The quantity this report measures is **DMC per aircraft-year** and **DMC per flight hour**, less the
base-check provision that the overhaul fields charge. `fixed_cost` takes the calendar-driven part;
`runningcost` takes the usage-driven part less the base-check provision.

## Conversion inputs

| Input | Value | Source |
|---|---|---|
| `general` index, 1900 | 100 | `New/config/prices.tab` `[CODE New ex-15 working tree, 2026-12-07]` |
| `general` index, 1936 / 1957 / 1969 / 1970 | 174 / 510 / 747 / 795 | as above |
| `general` index, 1997 / 2003 / 2005 / 2006 | 6,753 / 7,774 / 8,232 / 8,495 | as above |
| `general` index, 2007 / 2008 / 2012 / 2015 / 2018 / 2024 | 8,859 / 9,212 / 10,409 / 11,087 / 11,999 / 15,309 | as above |
| `vehicle purchase` index, 2015 / 2016 | 10,027 / 10,200 | as above |
| GBP/USD annual average, 1997 / 2003 / 2005 / 2006 | 1.6376 / 1.6347 / 1.8204 / 1.8434 | FRED `AEXUSUK` (Board of Governors of the Federal Reserve System, G.5A) `[LITERATURE:https://fred.stlouisfed.org/data/AEXUSUK]` |
| GBP/USD annual average, 2007 / 2008 / 2012 / 2015 / 2018 / 2024 | 2.0020 / 1.8545 / 1.5642 / 1.5284 / 1.3363 / 1.2781 | as above |
| £1 = $2.80, 1957 | fixed parity, 1949-1967 | used only as a cross-check; the 1957 figure below is already in US cents |

The two 1950s and 1960s British figures need no exchange rate: the 1957 BEA total is stated in US
cents per available ton-mile, and the 1969/70 BOAC figure is in pounds sterling.

**Worked deflation (ATR 42/72, low end).** The source gives `$557/FH` at 2,000 FH a year, in 2006
money. Annual DMC `= 557 x 2,000 = $1,114,000`. Pounds nominal `= 1,114,000 / 1.8434 = £604,318`.
GBP1900 `= 604,318 / (8,495 / 100) = £7,114`. Raw `fixed_cost` for the whole DMC
`= 7,114 / 0.01188936 = 598,334`. Reversing: at 2006 the engine would charge
`598,334 x 0.01188936 x 84.95 = £604,318`, which is the measured $1,114,000 at 1.8434.

## 1. Measured DMC per flight hour, by class

All sources read 2026-12-07. Money as the source states it. The class names follow
[evidence-standards](../evidence-standards.md#what-a-class-is): a group of like aircraft sharing
regime, duty, era and technology, not the whole air-transport type.

| Class | Source year | Type covered | DMC per FH | Annual utilisation | Annual DMC | Source | Grade |
|---|---|---|---|---|---|---|---|
| Regional turboprop | 2006/07 | ATR 42/72, PW120/121/124 | **$557-678/FH** | 2,000 FH, 2,400 FC | $1.11-1.36m | Aircraft Commerce Issue 49 `[LITERATURE:https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/ATR%2042%2072/ISSUE49_ATR42%2072MTCE.pdf]` | MEASURED (benchmark) |
| Regional turboprop | 2006/07 | ATR 42/72, PW127E/F | **$587-702/FH** | 2,000 FH | $1.17-1.40m | as above | MEASURED (benchmark) |
| Regional jet, 50 seat | 2008 | ERJ-135/-140/-145 | **$600-610/FH** | 2,500 FH, 2,000 FC | $1.50-1.53m | Aircraft Commerce Issue 61 `[LITERATURE:https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/ERJ-135-145/ISSUE61_ERJGUIDE.pdf]` | MEASURED (benchmark) |
| Regional jet, 76-100 seat | 2008 | E-170/-175 | **$783-837/FH** | 2,300 FH, 1,800 FC | $1.80-1.93m | Aircraft Commerce Issue 64 `[LITERATURE:https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/Aircraft%20guides/E-JETS%20FAMILY/ISSUE64_EJETSGUIDE.pdf]` | MEASURED (benchmark) |
| Regional jet, 76-100 seat | 2008 | E-190/-195 | **$771-811/FH** | 2,300 FH | $1.77-1.87m | as above | MEASURED (benchmark) |
| Regional jet, 70-112 seat | 2009 | BAe 146-100/-200/-300 | **$528/FH + $377/FC** | 2,500 FH | depends on sector | BAE Systems economic analysis, PM 047 July 2009 `[LITERATURE:https://www.yumpu.com/en/document/view/11572645/bae-146-general-data-regional-servicescom]` | MEASURED (manufacturer budget) |
| Narrowbody | 2006 | A320 family | **$898-920/FH** | 2,800 FH, 1,850 FC | $2.51-2.58m | Aircraft Commerce Issue 44, as recorded in [research-aircraft-maintenance-rate](research-aircraft-maintenance-rate.md) | MEASURED (benchmark) |
| Narrowbody | 2005 | 737-300/-400/-500 | **$1,045-1,270/FH** | 2,500 FH, 2,000 FC | $2.61-3.18m | Aircraft Commerce Issue 40 `[LITERATURE:https://pdfcoffee.com/737-classic-pdf-free.html]` | MEASURED (benchmark) |
| Narrowbody | 2008 | 737-600/-700/-800/-900 | **$909-1,128/FH** | 3,300 FH, 1,700 FC | $3.00-3.72m | Aircraft Commerce Issue 70 `[LITERATURE:https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/Aircraft%20guides/737NG-600-700-800-900/ISSUE70_737NG_GUIDE.pdf]` | MEASURED (benchmark) |
| Widebody, four engine | 2008 | 747-400 passenger | **$1,708-1,804/FH** | 5,000 FH, 625 FC | $8.54-9.02m | Aircraft Commerce Issue 51 `[LITERATURE:https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/747-400/ISSUE%2051-747-400%20MTCE.pdf]` | MEASURED (benchmark) |
| Widebody freighter | 2008 | 747-400F | **$1,891-1,975/FH** | 4,500 FH, 750 FC | $8.51-8.89m | as above | MEASURED (benchmark) |
| Widebody, twin | 2008 | 777-200/-300 medium haul | **$1,710-2,100/FH** | 3,000 FH | $5.13-6.30m | Aircraft Commerce Issue 60, as recorded in [research-aircraft-maintenance-rate](research-aircraft-maintenance-rate.md) | MEASURED (benchmark) |
| Widebody, twin | 2008 | 777-200ER long haul | **$1,200-1,475/FH** | 4,750 FH | $5.70-7.01m | as above | MEASURED (benchmark) |
| All civil types | FY2024 | 28 airlines, 2,703 aircraft | **$1,522/FH** | 3,318 FH | $5.05m | IATA MCX public report `[LITERATURE:https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/fy2024-mcx-report_public.pdf]` | MEASURED (industry sample) |
| Turboprop, 1950s | FY1956-57 | BEA fleet, Viscount-dominated | **£24.93/FH** (DERIVED, §1.1) | 1,867 FH | £46,540 | *Flight* 22 Aug 1958 cost table + *Flight* 29 Aug 1958 | DERIVED |
| Early jet | 1969/70 | BOAC Standard VC10 | **£130/FH** | 3,000-3,650 FH | £390,000-474,500 | Hall 1974 via vc10.net, as recorded in [research-aircraft-maintenance-rate](research-aircraft-maintenance-rate.md) | MEASURED |
| Early jet | 1969/70 | BOAC 707-436 | **£120/FH** | not stated | — | as above | MEASURED |
| Supersonic | 1997 | Concorde | **22 maintenance man-hours per FH** (no money) | 782 FH | — | *The Independent*, 3 Apr 1997; Hansard 3 Aug 1978 | MEASURED (hours), money UNAVAILABLE |

The IATA MCX figure is **total maintenance**, which IATA defines as DMC plus overhead, so it sits
above the other rows by construction and is used here only as an order-of-magnitude cross-check.
Every other row is DMC in the sense defined in Terms.

### 1.1 The 1957 British turboprop anchor, derived from the accounts

The BEA FY1956-57 cost table in *Flight* gives maintenance of 9.1 US cents per available ton-mile
and aircraft depreciation of 4.3 cents. The same year's annual-report review gives the fleet as 119
fixed-wing aircraft, average annual utilisation 1,867 hours and productivity 767 capacity ton-miles
per hour.

```
capacity ton-miles   = 767 x 119 x 1,867 = 170.4 million
maintenance money    = 170,400,000 x $0.091 = $15.51 million
in pounds            = 15,510,000 / 2.80 = £5.54 million
per aircraft-year    = 5,540,000 / 119 = £46,540
per flight hour      = 46,540 / 1,867 = £24.93
```

This is an absolute measurement of the fleet's maintenance money, not a share of capital: the
capital enters only through the separate depreciation row, which is not used here. It is a
**fleet average over a mixed fleet** (25 Viscount 701, 22 Viscount 802, 13 Elizabethan, 44 DC-3,
Viking, Heron, D.H.89), so it is an anchor for the 1950s turboprop class and a bound for the
1950s piston class, not a per-type value. The Viscount-dominated composition makes it the better
anchor for the turboprop class, which is the use made of it below.

Sources: "OPERATING COST COMPARISONS (cents per available ton mile)", *Flight*, 22 August 1958,
p. 56 `[LITERATURE:https://archive.org/details/sim_flight-international_1958-08-22_74_2587]`;
"B.E.A. 1957-1958", *Flight*, 29 August 1958, p. 399
`[LITERATURE:https://www.ludovicomosca.com/wp-content/uploads/2017/10/BEA-1957-1958.pdf]`.

### 1.2 Concorde: hours measured, money not

Two measured quantities exist and no money figure does.

- **Utilisation**: "the average hours flown per aircraft. For Concorde this was 782 hours per
  year" (Hansard, HC Deb 3 August 1978, vol 955 cc1026-35)
  `[LITERATURE:https://api.parliament.uk/historic-hansard/commons/1978/aug/03/concorde]`.
- **Maintenance intensity**: "Every plane has to undergo 22 hours of maintenance for every one hour
  of flight, more than three times that required for a Boeing 747" (*The Independent*, 3 April
  1997) `[LITERATURE:https://www.independent.co.uk/news/ailing-concorde-will-have-to-keep-flying-for-another-20-years-1264849.html]`.
  A 1987 trade article gives the same order for Air France at "20 maintenance manhours per flight
  hour" and states that both operators spent "about five times as much on maintenance" as on their
  747 fleets on a capacity basis
  `[LITERATURE:https://australianaviation.com.au/1987/01/a-day-in-the-life-4/]`.

`22 x 782 = 17,204` maintenance man-hours per aircraft-year. That is the measured effort. The
money is **UNAVAILABLE**: no source read states Concorde's DMC in pounds, and a man-hour total
cannot be converted without a 1997 UK aircraft-maintenance labour rate and a material-to-labour
ratio, neither of which was found. The nearest money datum is a *difference*, not a level: at the
April 2003 retirement decision, "Airbus forecasts of Concorde maintenance costs over the next few
years were £40 million ($62 million) in excess of airline projections" for the two fleets, and Air
France "quotes a 72% rise in maintenance costs" (*Flight International*, 15 April 2003)
`[LITERATURE:https://www.flightglobal.com/ops-safety/2003/04/high-costs-clip-concordes-wings/]`.
A £40m forecast excess over an unstated number of years cannot be turned into a per-aircraft-year
level.

### 1.3 Airships: a total operating cost, no maintenance figure

Eckener, giving evidence to the US Federal Aviation Commission in 1934 (published 1936), states
that one round trip of LZ 127 Friedrichshafen-Rio de Janeiro, "all inclusive, which means
amortisation, insurance and other charges included", cost "approximately Rm. 80,000", equal to
"Rm. 12.50 per statute mile" and "approximately $3.50" per mile in American conditions, at ten
round trips a season `[LITERATURE:https://doi.org/10.25172/jalc.7.2.4]`.

```
per round trip   = 13,000 statute miles x $3.50 = $45,500
per aircraft-year = 10 x $45,500 = $455,000   (all-in, not maintenance)
```

That is an **upper bound on maintenance**, since the total includes amortisation and insurance.
The maintenance share of it is `UNAVAILABLE`. No source read gives LZ 127 or LZ 129 gas, fabric or
engine upkeep separately, and the LZ 129 estimate in the same paper (Rm 125,000 per voyage) is a
forecast for an aircraft not yet in service, not an outturn.

## 2. The calendar / usage split, measured

The guides itemise DMC, which makes the split readable without any assumption. Each figure below
is that row's share of the guide's own total.

| Class | Line and ramp (calendar) | Base checks (overhaul events) | Usage remainder (A check, components, rotables, engines) |
|---|---|---|---|
| ATR 42/72 | **8.6-12.6%** ($60-70 of $557-702) | 7.1-9.0% ($50) | 78.5-84.3% |
| ERJ-145 | **5.7-5.8%** ($35 of $600-610) | 10.2-10.3% ($62) | 83.8-84.1% |
| E-170/-175 and E-190/-195 | **7.8-8.3%** ($65 of $783-837) | 9.4-10.1% ($79) | 81.6-82.8% |
| A320 family | **23.0-23.6%** ($212 of $898-920) | 13.9-14.3% ($128) | 62.1-63.1% |
| 737NG | **9.8-12.1%** ($110 of $909-1,128) | 5.8-7.7% ($65-70) | 80.2-84.5% |
| 747-400 | **9.1-9.7%** ($165 of $1,708-1,804) | 11.4-12.9% ($205-220) | 77.4-79.5% |

**Reading.** The calendar-driven share is **5.7-12.6 per cent** for five of the six classes. The
A320 is the outlier at 23 per cent because its guide prices the whole line-and-ramp package at
$212/FH and the A check separately at $28/FH. The remaining 62-84 per cent of every budget is
driven by flight hours, flight cycles or engine hours, and is not incurred by an aircraft standing
in a depot.

**Consequence for the fields.** This is the measured answer to the question whether the standing
charge or the per-kilometre charge should carry aircraft maintenance. The great majority belongs
in `runningcost`; only the line-and-ramp share belongs in `fixed_cost`. The present data put
**all** of it in `fixed_cost` and set `runningcost` to 0 on every aircraft row, so a parked aircraft
is charged the whole usage-driven cost. That is the opposite of the measured behaviour.

**What the split does not settle.** The share is measured for five modern classes only. For the
piston and early-jet classes the accounts give a single engineering total and no split; for the
737 Classic and the 777 the itemised tables were not recovered in this pass. Those rows are
`UNAVAILABLE` for the split and must take the class default of 10 per cent calendar / 90 per cent
usage, stated as an `ESTIMATE`, or stay on a single charge.

## 3. Heavy-check cost per event

The base-check provision must be known separately, because the pakset charges the event through
the overhaul fields and would otherwise charge it twice: once inside `runningcost` and once as the
event.

| Class | Base-check cycle cost | Interval | Implied reserve | Per-event cost | Source |
|---|---|---|---|---|---|
| ATR 42/72, first cycle | $715,000 for the four checks | 14,400 FH | $50/FH | C4 `5,500 MH x $50 + $110,000 materials = $385,000`; C1 `1,200-1,700 MH + $25,000-40,000 = $85,000-125,000` | Issue 49 |
| ATR 42/72, second cycle | $1,135,000 | 14,400 FH | $80/FH | C8 `9,000 MH x $50 + $160,000-185,000 = $610,000-635,000` | Issue 49 |
| ERJ-145 | $1,100,000 | 17,000 FH (4 checks) | $62/FH | about $275,000 average; C4 is the largest | Issue 61 |
| E-170/-175, E-190/-195 | not stated as a cycle total | 24,000 FH (4 checks) | $79/FH | `$79 x 24,000 = $1.90m` per cycle, about $474,000 average | Issue 64 |
| A320 family | C4 $0.99-1.11m; C8 $1.5m | 72 months / 16,800-26,000 FH (C4); 144 months / 34,000 FH (C8) | $128/FH first cycle | as stated | Issue 44 (existing) |
| 737NG | **$2.5m** | 39,000 FH | $65-70/FH | about $360,000-420,000 average over six or seven checks | Issue 70 |
| 747-400 passenger | $5.3-5.7m | 26,000 FH | $205-220/FH | as stated; the 4C and D coincide at 72 months / 30,000 FH in the MPD | Issue 51 |
| 747-400F | $4.7m | 25,000 FH | $190/FH | as stated | Issue 51 |
| 777 | C6 $1.55-1.7m | 90 months / 22,500-35,000 FH | $97-148/FH | as stated | Issue 60 (existing) |
| Concorde | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | — |

Two OCR defects are recorded rather than repeated. The 737NG table's cycle total extracts as
"25 million" for 39,000 FH, which contradicts its own $65-70/FH column; $2.5 million is the value
consistent with that column and is the one used. The ERJ-145 table's $1.1m over 17,000 FH gives
$64.70/FH against a printed $62; the printed reserve is used and the 4 per cent difference is
inside the guide's rounding.

## 4. The deflated class table

Every figure is GBP1900 per aircraft-year, computed as
`USD per FH x FH per year / GBP-per-USD / (index / 100)`. The final columns give the raw field
values a later pass would write under the split of §2.

| Class | USD/FH | FH/yr | GBP1900 per aircraft-year | GBP1900 per FH | Raw `fixed_cost` if the whole DMC were standing | Calendar share GBP1900/yr (raw `fixed_cost`) | Usage share GBP1900/yr (raw `runningcost` per km, §5) |
|---|---|---|---|---|---|---|---|
| ATR 42/72 (all variants) | 557-702 | 2,000 | **7,114-8,966** | 3.56-4.48 | 598,334-754,094 | 608-1,127 (51,159-94,793) | 5,182-7,851 |
| ERJ-145 | 600-610 | 2,500 | **8,780-8,927** | 3.51-3.57 | 738,503-750,811 | 504-520 (42,388-43,774) | 7,337-7,531 |
| E-175 / E-190 | 771-837 | 2,300 | **10,380-11,269** | 4.51-4.90 | 873,058-947,794 | 807-935 (67,836-78,669) | 8,308-9,483 |
| A320 family | 898-920 | 2,800 | **16,057-16,450** | 5.73-5.88 | 1,350,495-1,383,580 | 3,700-3,884 (311,163-326,666) | 9,829-10,517 |
| 737 Classic | 1,045-1,270 | 2,500 | **17,433-21,187** | 6.97-8.47 | 1,466,309-1,782,022 | UNAVAILABLE | UNAVAILABLE (single charge 17,433-21,187) |
| 737NG | 909-1,128 | 3,300 | **17,559-21,789** | 5.32-6.60 | 1,476,857-1,832,668 | 1,712-2,636 (143,995-221,750) | 13,245-19,066 |
| 747-400 passenger | 1,708-1,804 | 5,000 | **49,989-52,799** | 10.00-10.56 | 4,204,541-4,440,862 | 4,574-5,100 (384,713-428,987) | 38,088-42,546 |
| 747-400F | 1,891-1,975 | 4,500 | **49,811-52,023** | 11.07-11.56 | 4,189,525-4,375,628 | 4,533-5,046 (381,249-424,433) | 38,054-41,812 |
| 777-200/-300 | 1,710-2,100 | 3,000 | **30,029-36,877** | 10.01-12.29 | 2,525,679-3,101,711 | UNAVAILABLE | UNAVAILABLE |
| 777-200ER | 1,200-1,475 | 4,750 | **33,365-41,011** | 7.02-8.63 | 2,806,310-3,449,422 | UNAVAILABLE | UNAVAILABLE |
| IATA MCX all types | 1,522 | 3,318 | **25,809** | 7.78 | 2,170,805 | UNAVAILABLE | UNAVAILABLE |
| BEA fleet 1957 | £24.93 | 1,867 | **9,125** | 4.89 | 767,536 | UNAVAILABLE | UNAVAILABLE |
| BOAC VC10 1969/70 | £130 | 3,000 | **52,209** | 17.40 | 4,391,193 | UNAVAILABLE | UNAVAILABLE |

The arithmetic for each row is the worked example of §"Conversion inputs" applied with that
row's own year, rate and index. The 1957 and 1969 rows need no exchange rate: their money is
already in pounds, and the index at 1957 is 510 and at 1969 is 747.

## 5. From per-flight-hour to the engine's per-kilometre field

`runningcost` is charged per kilometre. The conversion is

```
GBP1900 per km = usage share GBP1900 per aircraft-year / (FH per year x block km per FH)
raw runningcost = GBP1900 per km / 0.00005208
```

Block km per FH is a model parameter. This report does not measure it; the later pass must take it
from the class's route duty, or set it as the `.dat` `speed` multiplied by a stated block factor.
Worked at a block factor of 0.8:

| Class | `.dat` `speed`, km/h | Block km/FH at 0.8 | Usage GBP1900/yr | GBP1900/km | Raw `runningcost` |
|---|---|---|---|---|---|
| ATR 42/72 | 450 | 360 | 5,182-7,851 | 0.00720-0.01090 | 138-209 |
| ERJ-145 | 833 | 666 | 7,337-7,531 | 0.00440-0.00452 | 85-87 |
| E-175/E-190 | 797-829 | 638-663 | 8,308-9,483 | 0.00545-0.00647 | 105-124 |
| A320 | 828 | 662 | 9,829-10,517 | 0.00530-0.00567 | 102-109 |
| 737NG | 833-844 | 666-675 | 13,245-19,066 | 0.00602-0.00867 | 116-166 |
| 747-400 | 907 | 726 | 38,088-42,546 | 0.01050-0.01173 | 202-225 |

The block factor is the only assumption in this table. A long-haul class flying 8-hour sectors has
a block factor near 0.9, which lowers its per-km figure by about 11 per cent; a 50-minute regional
sector has one near 0.75, which raises it by about 7 per cent. The direction is stated so that the
later pass can correct it without re-deriving the maintenance measurement.

## 6. What the pakset currently charges

`ai/temp/inspect-air.csv` lists all 230 aircraft sections. The `pct_cap` column is the annual
`fixed_cost` divided by the row's `cost`, and the `fixed_cost` column converts to GBP1900 per
aircraft-year by the factor of §"Conversion inputs".

| Type | Current GBP1900/yr | Current share of `cost` | Measured GBP1900/yr | Current / measured |
|---|---:|---:|---:|---:|
| A320 passenger | 69,667 | 17.9% | 16,057-16,450 | **4.24-4.34x** |
| 737-800 | 82,275 | 17.9% | 17,559-21,789 | **3.78-4.69x** |
| 737-300 | 57,306 | 17.9% | 17,433-21,187 | **2.70-3.29x** |
| ATR 42-320 | 13,994 | 17.9% | 7,114-8,966 | **1.56-1.97x** |
| ATR 72-200 | 19,843 | 17.9% | 7,114-8,966 | **2.21-2.79x** |
| ERJ-145 | 29,683 | 18.8% | 8,780-8,927 | **3.33-3.38x** |
| E-190 | 59,793 | 17.9% | 10,380-10,919 | **5.48-5.76x** |
| E-175 | 47,153 | 17.9% | 10,542-11,269 | **4.18-4.47x** |
| 747-400 | 49,979 | 3.1% | 49,989-52,799 | **0.95-1.00x** |
| 747-8F | 3,088 | 3.1% | 49,811-52,023 (inherited from 747-400F) | **0.06x** |
| Viscount 802 | 23,404 | 15.9% | 9,125 (1957 fleet anchor) | **2.56x** |

Three findings follow directly.

1. **The share is uniform where the measured cost is not.** Almost every row sits at 17.86 per
   cent, but the 747-400 rows sit at 3.07 per cent and the Concorde row at 4.24 per cent. The 17.86
   per cent is applied to a 10-tonne ATR and to a 220-tonne 747-8 alike. The consequence is that
   the pakset's spread between the ATR 42-320 and the 747-400 is 3.57 times
   (13,994 against 49,979), where the measured spread is 7.03 times (7,114 against 49,989). The
   model under-differentiates the classes by a factor of two.
2. **The level error is not one-directional, and the file already contains an unexplained second
   rate.** The 747-400 happens to sit within 5 per cent of its measured value because its rows were
   given 3.07 per cent rather than 17.86 per cent. The A320 at 17.86 per cent is 4.3 times too high
   and the E-190 5.8 times too high. A single corrective factor cannot fix both, and the 3.07 per
   cent has no recorded basis: it is a second, lower capital-share rate applied to a subset of rows.
3. **The charge is in the wrong field.** With `runningcost` 0, a parked aircraft pays the whole
   DMC. The measured calendar share is 5.7-12.6 per cent, so 87-94 per cent of the current charge is
   levied at the wrong time as well as at the wrong amount.

## 7. Classes with no measured money: the honest gap

| Class | Status | What exists | Route to a measurement |
|---|---|---|---|
| Airships (LZ 6, LZ 10, LZ 127, LZ 129) | **UNAVAILABLE** | All-in operating cost $3.50 per statute mile, 1934; no maintenance split | Zeppelin company accounts; LZ 129 Hindenburg operational records; R101 inquiry evidence |
| Pre-1945 piston and light types | **UNAVAILABLE** | No per-type or per-fleet maintenance money read | Imperial Airways and British Airways Ltd annual accounts (BA Heritage Collection); *Flight* 1930s accounts reviews; US CAB Form 41 for DC-2/DC-3 |
| Post-war piston (DC-4/C-54, DC-6, DC-7, Constellation, Stratocruiser, 377) | **UNAVAILABLE per type** | BOAC fleet total £13.6m/yr in 1957-58, no type split | BOAC annual reports 1946-58; CAB Form 41 Schedule P-6 |
| Small turboprops (DHC-6, Beech 1900C/D, King Air 200, Do 228) | **UNAVAILABLE at airline duty** | Business-aviation budgets at 300 FH/yr (Beech 1900D $1,100 maintenance + $500 engine per hour), a different population | Aircraft Commerce regional-turboprop analysis; operator DMC; BTS T2 |
| 787-8/-9/-10 | **UNAVAILABLE** | Boeing states "airframe maintenance cost reductions of up to 30% compared to previous generation types"; 4,625 FH/yr average, 6.65 FH/FC | Operator DMC; IATA MCX member report (splits by type); lessor presentations |
| Concorde | **UNAVAILABLE (money)** | 22 maintenance man-hours per FH; 782 FH/yr | BA engineering accounts; CAA continuing-airworthiness cost; Airbus 2003 technical review |
| BAe 146 per-event check cost | **UNAVAILABLE** | $528/FH + $377/FC total DMC | BAE Systems PM 047 cost matrix; operator invoices |
| 737 Classic and 777 calendar split | **UNAVAILABLE** | Totals only in this pass | Re-read Issue 40 and Issue 60 itemised tables |

**Do not fill these with a share of capital.** A gap recorded as `UNAVAILABLE` is a valid research
result ([evidence-standards](../evidence-standards.md) rule 8); a number manufactured from the
purchase price is the failure that Hard Rule 21 exists to prevent.

## 8. Purchase-price anomalies

The maintenance defect and the capital defect are separate, but the capital defect is visible in
the same inventory and would survive a correct maintenance pass, so it is recorded here. Prices
below are manufacturer list prices; they are not transaction prices, and the pakset's 737 and A320
capital values run 19-45 per cent below list, which is the expected direction for a negotiated
price. The **ratios between variants of one airframe** are basis-free and are the test used.

### 8.1 Boeing 747-8F against 747-8I

| Item | Current `cost`, GBP1900 | 2015 list | List GBP1900 | Current / list |
|---|---:|---:|---:|---:|
| 747-8I | 2,278,335 | $378.5m | 2,469,778 | 0.92 |
| 747-8F | **100,542** | $379.1m | 2,473,693 | **0.04** |

The freighter and the intercontinental are the same airframe and Boeing's list prices differ by
0.16 per cent. The pakset prices the freighter at 4.4 per cent of the passenger aircraft. The
defect is in `New/air/air256/boeing-747-8f.dat` (`cost=202955759`) and is not a maintenance error.

Boeing's 2015 list as reported by *Air Journal* (4 July 2015)
`[LITERATURE:https://www.air-journal.fr/2015-07-04-boeing-augmente-le-prix-de-ses-avions-de-29-5146724.html]`
and Bloomberg (1 July 2015)
`[LITERATURE:https://www.bloomberg.com/news/articles/2015-07-01/boeing-boosts-2015-jet-prices-2-9-as-777x-jumps-to-400-million]`.
The Boeing page itself was not fetched; these rows are `STATED`, not `MEASURED`.

### 8.2 Boeing 787-8 / -9 / -10

| Item | Current `cost` | 2015 list | List GBP1900 | Current / list | Current ratio to -8 | List ratio to -8 |
|---|---:|---:|---:|---:|---:|---:|
| 787-8 | 1,464,021 | $224.6m | 1,465,554 | 1.00 | 1.000 | 1.000 |
| 787-9 | **869,984** | $264.6m | 1,726,560 | 0.50 | **0.594** | **1.178** |
| 787-10 | 1,994,614 | $306.1m | 1,997,355 | 1.00 | 1.362 | 1.363 |

The -8 and -10 reproduce their list prices exactly after deflation on the `vehicle purchase`
index. The -9 is at half its list price and therefore cheaper than the shorter -8, which is
impossible. `New/air/air192/boeing-787-9.dat` carries `cost=1756164225` against the -8's
`2955297228`.

### 8.3 Airbus A318 / A319 / A320 / A321

| Item | Current `cost` | 2016 list | List GBP1900 | Current / list | Current ratio to A320 | List ratio to A320 |
|---|---:|---:|---:|---:|---:|---:|
| A318 | 343,495 | $75.1m | 543,176 | 0.63 | 0.880 | 0.766 |
| A319 | 373,478 | $89.6m | 648,050 | 0.58 | 0.957 | 0.914 |
| A320 | 390,126 | $98.0m | 708,804 | 0.55 | 1.000 | 1.000 |
| A321 | **626,371** | $114.9m | 831,037 | 0.75 | **1.606** | **1.172** |

The A321 is 37 per cent too expensive relative to the A320; the A318 15 per cent too expensive and
the A319 5 per cent too expensive. The A318, A319 and A320 levels are 55-63 per cent of list and
the A321 75 per cent; a level below list is consistent with a negotiated-price basis and is not
itself an anomaly.

Airbus 2016 average list prices (Airbus press release, 12 January 2016, archived)
`[LITERATURE:https://web.archive.org/web/20170616023526/http://www.airbus.com/newsevents/news-events-single/detail/new-airbus-aircraft-list-prices-for-2016/]`.

### 8.4 A320 cargo, mail and passenger

| Variant | Current `cost` | Ratio to A320 passenger |
|---|---:|---:|
| Airbus A320 passenger | 390,126 | 1.00 |
| Airbus A320 piece cargo | **680,700** | **1.74** |
| Airbus A320 mail | **589,802** | **1.51** |

A passenger-to-freighter conversion of an A320 costs a few million dollars against an aircraft
worth tens of millions, so a converted freighter is worth **less** than the passenger aircraft it
was built from, not 74 per cent more. The cargo and mail variants have been priced by payload, not
by airframe.

### 8.5 The high-density variants

Most Boeing narrowbody families have a `-high-density` section priced 14.5-21 per cent above the
passenger section of the same airframe: 737-300 1.156x, 737-400 1.123x, 737-700 1.134x, 737-800
1.129x, 737-900ER 1.184x, MAX-7 1.210x, MAX-8 1.200x, MAX-9 1.201x. Three families price the pair
identically and correctly: 707-120, 737-100 and 737-200 at 1.000x. The high-density cabin is a
different seating layout in the same airframe, and the list price is per airframe. The measured
basis for a price difference is zero; the 14.5-21 per cent uplift is an
artefact of pricing the seats.

### 8.6 Older types with the same defect

Recorded from `ai/temp/inspect-air.csv`; the internal inconsistency is the finding, and the
absolute price check is left to the pricing pass.

| Family | Passenger / base `cost` | Cargo or mail `cost` | Ratio | What the relation should be |
|---|---:|---:|---:|---|
| Zeppelin LZ 127 | 25,773 | 121,849 (mail) | **4.73x** | one airship; mail capacity is a hold, not a second airframe |
| Zeppelin LZ 10 | 10,569 | 31,315 (mail) | **2.96x** | as above |
| Bristol Type 170 | 29,888 | 2,913 (cars) to 35,981 (mail) | **0.10-1.20x** | one airframe, four holds |
| Douglas DC-4 / C-54 | 84,303 | 20,885 (piece) to 111,109 (mail) | **0.25-1.32x** | the C-54 is the military DC-4; the airframe price is the same |
| Vickers Vanguard 953 | 248,219 | 55,524 (piece), 97,599 (cool) | **0.22-0.39x** | one airframe |
| Vickers Vanguard 952 | 223,214 | 223,214 (cargo) | 1.00x | correct: this row shows what the relation should look like |
| Fairchild Metroliner | 29,735 | 6,001 (piece), 9,345 (cool), 34,668 (mail) | **0.20-1.17x** | one airframe |
| Boeing 747-200F | 1,539,919 | 1,539,919 | 1.00x | correct |
| Boeing 727-200 advanced | 442,133 | 442,133 (cargo) | 1.00x | correct |
| ATR 42-300F | 37,435 (mail) | 43,544 (cargo) | 1.16x | close to correct |

The Vanguard 952 cargo, the 747-200F, the 727-200 cargo and the ATR 42-300F show that a
one-airframe-one-price convention already exists in the file. The defective rows are the
exceptions, and each was priced from its payload.

## 9. Verdict

**1. Replace the share with the measured absolute rate, per class.** The measured class values
are in §4. The share of capital is not a measurement of upkeep and cannot be repaired by adjusting
the percentage: the measured annual cost spans 7.03 times between the smallest and largest measured
class while the present charge spans 3.57 times, and individual rows are between 0.95 and 5.8 times
their measured value. No single percentage reproduces those measurements, and the file already
carries two different percentages (17.86 and 3.07) with no recorded basis for either.

**2. Split the cost the way the measurement splits it.** Put the line-and-ramp share (5.7-12.6 per
cent of DMC for five classes; 23 per cent for the A320) in `fixed_cost`, and the rest in
`runningcost` less the base-check provision that the overhaul fields charge. The present data do
the opposite: all of it in `fixed_cost`, none in `runningcost`.

**3. Do not double-count the base check.** The base-check share is measured per class (§2, §3).
It is inside every DMC figure quoted here and is also charged through
`initial_overhaul_cost`/`max_overhaul_cost`. The continuous fields must therefore be
`DMC − calendar − base checks`. If the existing event ladder is kept unchanged, the same subtraction
still applies: the head carries the DMC less the measured base-check share, and any difference
between the ladder's provision and the measured base-check cost is an error in the **event** fields,
corrected there and not added back to the head.

**4. Keep the event and the head on the same price basis.** The class values in §4 are absolute
money and do not depend on the row's `cost`. That is their advantage: a later capital correction
does not move them.

**5. The 747-400's near-correct value is not evidence that the share model works.** It coincides
with its measured value because its rows carry 3.07 per cent rather than 17.86 per cent. That is a
second, unexplained capital-share rate in the same file, and it will move with the capital in the
same way as the first if the 747-400's price is ever corrected.

**6. Grade and anchor every row.** The modern benchmarks are `MEASURED` as benchmark budgets, not
as one operator's outturn; their anchor is `fleet-average` over mixed ages. The 1957 BEA and
1969/70 BOAC figures are `MEASURED` outturns at `mid-life`. Inherited rows (747-8 from 747-400,
787 from the Boeing direction claim) are `ESTIMATE` and need the user's direction before they are
applied.

**7. The purchase-price anomalies are a separate pass.** The 747-8F, 787-9, A321, A320 cargo and
mail, every high-density narrowbody, and the six older families in §8.6 are internally
inconsistent. They must be corrected before or with the maintenance pass, because a row's
`fixed_cost` no longer depends on `cost` after this change but its `initial_overhaul_cost` and
`max_overhaul_cost` still do.

## 10. Target-row summary for a later pass

| class | field | value | grade | basis | conversion | method | confidence | anchor |
|---|---|---|---|---|---|---|---|---|
| Regional turboprop (ATR 42/72) | `fixed_cost` + `runningcost` | GBP1900 7,114-8,966/aircraft-yr, 8.6-12.6% of it in `fixed_cost` | MEASURED | $557-702/FH x 2,000 FH | USD to GBP to GBP1900, §"Conversion inputs" | measured | medium | fleet-average |
| Regional jet 50-seat (ERJ-145) | as above | 8,780-8,927/yr, 5.7-5.8% calendar | MEASURED | $600-610/FH x 2,500 FH | as above | measured | medium | fleet-average |
| Regional jet 76-100 seat (E-175/E-190) | as above | 10,380-11,269/yr, 7.8-8.3% calendar | MEASURED | $771-837/FH x 2,300 FH | as above | measured | medium | fleet-average |
| Regional jet (BAe 146) | as above | $528/FH + $377/FC, 2,500 FH | MEASURED | manufacturer budget | FC→FH by the class's sector | measured | medium | fleet-average |
| Narrowbody (A320) | as above | 16,057-16,450/yr, 23.0-23.6% calendar | MEASURED | $898-920/FH x 2,800 FH | as above | measured | medium | fleet-average |
| Narrowbody (737 Classic) | as above | 17,433-21,187/yr; split UNAVAILABLE | MEASURED | $1,045-1,270/FH x 2,500 FH | as above | measured | medium | fleet-average |
| Narrowbody (737NG) | as above | 17,559-21,789/yr, 9.8-12.1% calendar | MEASURED | $909-1,128/FH x 3,300 FH | as above | measured | medium | fleet-average |
| Widebody (747-400) | as above | 49,989-52,799/yr, 9.1-9.7% calendar | MEASURED | $1,708-1,804/FH x 5,000 FH | as above | measured | medium | fleet-average |
| Widebody freighter (747-400F) | as above | 49,811-52,023/yr, 9.1-9.7% calendar | MEASURED | $1,891-1,975/FH x 4,500 FH | as above | measured | medium | fleet-average |
| Widebody (777) | as above | 30,029-41,011/yr; split UNAVAILABLE | MEASURED | Issue 60 | as above | measured | medium | fleet-average |
| 747-8I / 747-8F | as above | inherited from 747-400/-400F | ESTIMATE | same manufacturer, next generation | inherited | inherited | low | fleet-average |
| 787-8/-9/-10 | as above | 747-400 value less 30% airframe share | ESTIMATE | Boeing's stated direction only | none: no measurement | extrapolated | very low | fleet-average |
| Turboprop 1950s (Viscount, Britannia, Vanguard, Electra) | as above | 9,125/yr, £4.89/FH; split UNAVAILABLE | DERIVED | £24.93/FH x 1,867 FH, from the BEA accounts | direct | derived | medium | fleet-average |
| Early jet (VC10, 707, Comet, DC-8, 727, 737-100/-200, Trident, One-Eleven, Caravelle) | as above | 52,209/yr, £17.40/FH at 3,000 FH | MEASURED | £130/FH, Hall 1974 | direct | measured | medium | mid-life |
| Piston, pre-1945, airship, Concorde, small turboprop | as above | UNAVAILABLE | UNAVAILABLE | — | — | — | none | — |

## 11. Open questions

1. **A measured DMC for the 787.** The only public statement is Boeing's 30 per cent airframe
   direction. The IATA MCX member report splits by aircraft family and would close it; the public
   version stops at the aggregate.
2. **A measured DMC for the piston and pre-1945 classes.** The BOAC and BEA pairs are fleet
   totals. CAB Form 41 Schedule P-6 by type (1946-1960) and the Imperial Airways accounts are the
   two routes.
3. **Concorde in money.** The 22 man-hours per FH is measured; the labour rate and material ratio
   are not. The BA engineering ledger or the CAA continuing-airworthiness cost would close it.
4. **The 737 Classic and 777 calendar/usage split.** Both guides are itemised; the tables were not
   recovered cleanly in this pass.
5. **The block factor.** Every per-km value depends on it. A measured block speed per class, from
   the class's route duty in the pakset, would remove the only assumption in §5.
6. **Whether a later capital pass re-bases the overhaul ladder.** `initial_overhaul_cost` and
   `max_overhaul_cost` are still shares of `cost`; the base-check money in §3 is absolute and would
   replace them on the same principle.

## 12. Access failures

- The IATA MCX public PDF extracts only its first 26,394 characters in this environment; sections
  2.2 onward, which carry the segment split, were not reachable. The headline figures in §1 are
  from the reachable part and from [aircraft-maintenance](../vehicle-cost/aircraft-maintenance.md).
- The Boeing list-price page itself was not fetched; the 2015 prices are press reports of it
  (*Air Journal*, Bloomberg, Aviation Week) and are graded `STATED`.
- `bts.gov` returned a page body without the table in this environment; the Form 41 per-type
  table would require the TranStats query interface.
- The Airbus 2016 list price is from the archived Airbus press release, which was read in full.

## 13. Sources

1. *ATR 42 & 72 maintenance analysis & budget*, Aircraft Commerce Issue 49, December 2006/January
   2007. https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/ATR%2042%2072/ISSUE49_ATR42%2072MTCE.pdf — read 2026-12-07.
2. *ERJ-135/-140/-145 owner's & operator's guide*, Aircraft Commerce Issue 61, 2008.
   https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/ERJ-135-145/ISSUE61_ERJGUIDE.pdf — read 2026-12-07.
3. *E-Jet family owner's & operator's guide*, Aircraft Commerce Issue 64, 2008.
   https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/Aircraft%20guides/E-JETS%20FAMILY/ISSUE64_EJETSGUIDE.pdf — read 2026-12-07.
4. *737-300/-400/-500 maintenance analysis*, Aircraft Commerce Issue 40, April/May 2005.
   https://pdfcoffee.com/737-classic-pdf-free.html — read 2026-12-07.
5. *737NG family owner's & operator's guide*, Aircraft Commerce Issue 70, 2008.
   https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/Aircraft%20guides/737NG-600-700-800-900/ISSUE70_737NG_GUIDE.pdf — read 2026-12-07.
6. *747-400 maintenance analysis & budget*, Aircraft Commerce Issue 51, 2007.
   https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/747-400/ISSUE%2051-747-400%20MTCE.pdf — read 2026-12-07.
7. *787 & A350 XWB: how do they reduce maintenance costs?*, Aircraft Commerce Issue 102,
   October/November 2015. https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Analysis%20&%20Fleet%20Planning/2015/102_ANALYSIS.pdf — read 2026-12-07.
8. *787 base check maintenance analysis*, Aircraft Commerce Issue 118, June/July 2018.
   https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/Maintenance/2018/118_MTCE_A.pdf — read 2026-12-07.
9. BAE Systems, *BAe 146 general data*, PM 047, July 2009.
   https://www.yumpu.com/en/document/view/11572645/bae-146-general-data-regional-servicescom — read 2026-12-07.
10. IATA, *Maintenance Cost Data eXchange (MCX) — Executive Report, FY2024 Data*, January 2026,
    public version.
    https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/fy2024-mcx-report_public.pdf — read 2026-12-07.
11. "OPERATING COST COMPARISONS (cents per available ton mile)", *Flight*, 22 August 1958, p. 56.
    https://archive.org/details/sim_flight-international_1958-08-22_74_2587 — read 2026-12-07.
12. "B.E.A. 1957-1958", *Flight*, 29 August 1958, p. 399.
    https://www.ludovicomosca.com/wp-content/uploads/2017/10/BEA-1957-1958.pdf — read 2026-12-07.
13. Hall, G., *Aircraft Procurement in BOAC* (1974), Table 1, via "Economics of the VC10".
    https://www.vc10.net/Data/Economics_VC10.html — read 2026-11-30, recorded in
    [research-aircraft-maintenance-rate](research-aircraft-maintenance-rate.md).
14. Hansard, HC Deb 3 August 1978, vol 955 cc1026-35 (Concorde 782 hours per aircraft per year).
    https://api.parliament.uk/historic-hansard/commons/1978/aug/03/concorde — read 2026-12-07.
15. "Ailing Concorde will have to keep flying for another 20 years", *The Independent*, 3 April
    1997. https://www.independent.co.uk/news/ailing-concorde-will-have-to-keep-flying-for-another-20-years-1264849.html — read 2026-12-07.
16. "High costs clip Concorde's wings", *Flight International*, 15 April 2003.
    https://www.flightglobal.com/ops-safety/2003/04/high-costs-clip-concordes-wings/ — read 2026-12-07.
17. Eckener, H., "Commercial Possibilities of the Airship", *Journal of Air Law and Commerce* 7(2),
    1936. https://doi.org/10.25172/jalc.7.2.4 — read 2026-12-07.
18. Airbus, "New Airbus aircraft list prices for 2016", 12 January 2016, archived.
    https://web.archive.org/web/20170616023526/http://www.airbus.com/newsevents/news-events-single/detail/new-airbus-aircraft-list-prices-for-2016/ — read 2026-12-07.
19. "Boeing augmente le prix de ses avions de 2,9 %", *Air Journal*, 4 July 2015 (Boeing 2015 list).
    https://www.air-journal.fr/2015-07-04-boeing-augmente-le-prix-de-ses-avions-de-29-5146724.html — read 2026-12-07.
20. Board of Governors of the Federal Reserve System, G.5A, series `AEXUSUK`, annual averages.
    https://fred.stlouisfed.org/data/AEXUSUK — read 2026-12-07.
21. `New/config/prices.tab` (`general`, `vehicle purchase`) and `ai/temp/inspect-air.csv`
    `[CODE New ex-15 working tree, 2026-12-07]`.

**Theory-of-mind audit.** Performed on this report. It found and corrected four defects. First,
"DMC" and "line and ramp" were used before being defined, which made the split table unreadable to
a reader who had not seen the source tables; both are now in Terms. Second, the calendar/usage
percentages were first written without saying what they are a percentage **of**, which makes them
look like a split of the field values rather than of the guide's DMC total; the column heads now
say so. Third, the Concorde section first implied that a man-hour total could be converted to
money, which would have been a fabricated measurement; it now separates the measured hours from the
unavailable money and names what is missing. Fourth, the purchase-price section first compared
absolute deflated values across different basis years, which makes a consistent 30 per cent
discount look like an error; the test is now the variant-to-variant ratio, with the price basis
stated. Every term is defined at first use, every ratio names its denominator, and every
`UNAVAILABLE` names the route to a measurement.
