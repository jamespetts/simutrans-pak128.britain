---
status: draft
verified: New working tree 2026-11-29 (dat values read directly; no commit sha taken, because git commands were out of scope for this pass)
---
# Rail locomotive overhaul intervals — research report

**Area:** the distance or time between major works events for steam, diesel and electric
locomotives, class by class, and the event sequence (light, intermediate, heavy general,
rebuild). Evidence register: [wear-rows-rail-locomotives.csv](wear-rows-rail-locomotives.csv)
(40 rows). Definitions and the engine fields: [wear-research-brief](wear-research-brief.md).

## A limit on this pass

The web search tool returned no results for every query, and the Exa API answered
`NO_MORE_CREDITS`. DuckDuckGo and Mojeek refused automated queries with bot challenges. No
general search was therefore available. Evidence came from two places: documents already cited
in the knowledge base, re-read at source where the document is reachable, and direct fetches of
35 Wikipedia class articles, which yielded no works interval except the Class 55
contract and the Class 66 rebuild. The per-class diesel schedules are therefore not reachable on
the open web.

## 1. Diesel and electric locomotives

**The fleet ladder is verified at source.** Hansard, 11 March 1996, vol. 273: "Locomotive
overhaul is also based on hours in traffic, but the regime consists of three types of overhaul
occurring approximately at two and three-quarter, five and a half and 11-year intervals
respectively." The statement describes InterCity West Coast electric locomotives and push-pull
stock, and extends itself only by the sentence "Similar specifications and frequencies apply to
other engines and coaches." `[LITERATURE:https://hansard.parliament.uk/Commons/1996-03-11/debates/3523c0ba-a67a-4c8e-bb28-bb2605561e75/Railways(RollingStockMaintenance)]`
It is a time ladder driven by hours in traffic.

**Class overrides, all stated:**

| Class | Interval | Event | Source |
|---|---|---|---|
| 47 | 7 years, £400,000 | major works overhaul, EWS 1998 | Railway Gazette International, 1 April 1998 |
| 55 | 5 years | English Electric service contract 1961-66, engines exchanged | Wikipedia Class 55, citing Carr and Semmens |
| 52 | 4-5 years; 6,000 h light (≈18 months) | complete overhaul; light overhaul | Western Locomotive Association, via report 21 §7.3 |
| 66 | 1,600,000 km ≈ 18 years | major rebuild, £200,000 | Railway Gazette International, 1 April 1998 |
| 43 (HST) | 252,000 miles = 405,555 km | D examination | Rail Engineer 2016, via report 40 §1.7 |

**Exam ladders are not works events.** The Cardiff Canton A-F ladder (5 February 1991) runs
Class 47 at 55/275/825/1,650/4,950/9,900 TOPS hours and Class 37 at 55/275/825/1,650/4,950, with
works "shopping" above the F examination `[LITERATURE:report 40 §1.7]`. The routine maintenance
field should take the A or B examination, not the overhaul field.

**Class-specific intervals for Classes 20, 26, 27, 31, 33, 40, 42, 44, 45, 46, 50, 58, 59, 60,
67 and 92: none found.** Classes 87 and 90 take the Hansard ladder, converted at the measured
Class 87 duty of 274,000 km a year: 2.75 years = 753,500 km. For 92 the 2018 Alstom contract
gives a price and a term, not an interval.

**Duty values** (Transport Research Board SR180, Calder, 1976-77): Class 87 274,000 km/yr; 55
226,000; 47 113,000; 86 176,000; 37 81,000. D9000 ran 827,055 miles in the five-year Class 55
contract, 266,203 km a year, 18 per cent above the TRB figure for the class.

## 2. Early diesel classes

Nothing. Classes 15, 16, 17, 21, 22, 23, 28, 41 and 43 have no works interval, works turnround
or exam ladder in any source reached. Report 21 §7.4 recorded the same negative in 2020, and the
class articles add only the qualitative statements that Class 16 was concentrated at Stratford to
be near the shops and that Class 21 faults needed depot or works attention. The route is Kew
COAL 101/164 and AN 112/89.

## 3. Steam locomotives

**Bond Table IV is verified at source**, with the paper's own heading: "average mileage between
periodical repairs of principal regional types of locomotives" (Paper 520, JILocoE 43 (1953),
175-216) `[LITERATURE:https://steamindex.com/jile/jile43.htm#pap520]`.

First, **the applied steam values are Bond's miles converted exactly**: Hall 87,942 mi =
141,529 km (applied 141,528); Class 5 56,969 mi = 91,683 km (applied 91,682); A4 86,614 mi =
139,392 km (applied 139,391) `[CODE New working tree 2026-11-29]`. The applied figures are one
kilometre lower, from rounding. The steam rows therefore already carry a measured basis, unlike
the diesel rows.

Second, **the express 4-4-0 gap is partly closed**. Bond gives the SR 4-4-0 Schools at 69,851
miles = 112,414 km, inside the 95,000-160,000 km archetype band and toward its lower half. The
Victorian 4-2-2 and 2-4-0 remain an estimate.

Third, **Bond's months are a gate, not a cycle**: "A period in months since previous shop
repairs was laid down for each class which, casualties excepted, had to elapse before
locomotives were considered for shop repairs." Class 5 was 24 months, Class 7 15, Class 6 18,
Class 2 2-6-0 36. These are minimum elapsed periods before a locomotive could be considered, so
they support a time-based floor and not a fixed calendar.

**The 2874 record card gives the measured ladder** `[LITERATURE:https://2874trust.org/about-us/loco-history/]`:
intermediate repair October 1920, 22 months after entering traffic; heavy overhaul August 1925;
heavy general July 1932 to April 1933 at 380,592 miles and 13.3-14.3 years from new; intermediate
repairs 1939 and 1947; heavy intermediate 1957. Boiler exchanges ran at a mean of about 83,000
miles. The 380,592 miles to the heavy general imply about 26,600 miles a year (42,800 km), close
to the 40,000 km/yr era value in [mean-annual-distance](../vehicle-cost/mean-annual-distance.md).

**Unclosed steam classes**: Victorian 4-2-2 and 2-4-0 (estimate, rung 3); industrial and
shunting (estimate, rung 5, both the interval and the annual duty assumed); narrow gauge (the
ten-year boiler ticket is a modern regulatory cycle, not a works history).

## 4. Which event the single field should represent

- **Diesel and electric, BR era**: the **first works overhaul**, 2.75 years, with
  `overhauls_before_max_cost` = 4 so the sigmoid reaches the heavy share at 11 years. This is the
  report 40 §1.7 recommendation and the only mapping that uses all three rungs.
- **Diesel and electric, class override**: the class's own heavy event, with
  `overhauls_before_max_cost` = 1: Class 47 7 years (791,000 km), Class 55 5 years
  (1,130,000 km), Class 66 1,600,000 km, Class 43 405,555 km, Class 52 4.5 years.
- **Steam**: the **periodical-repair spacing** (Bond Table IV), with
  `overhauls_before_max_cost` = 2 so the heavy general is the second event. Where a measured
  general overhaul exists (A4 107,257 mi; Duchess 195,993; Merchant Navy 195,934; King 104,261;
  Class 5 145,000-160,000; Standard 5 189,000), the alternative is the general as the interval
  with `overhauls_before_max_cost` = 1.

**The applied diesel rows cannot take the ladder as they stand.** Class 47 has
`initial_overhaul_cost` equal to `max_overhaul_cost` and `overhauls_before_max_cost` = 0
`[CODE New working tree 2026-11-29]`, so every event costs the full amount. Shortening the
interval to 2.75 years without setting the sigmoid would charge four times as many full-cost
overhauls. The steam rows already carry the ladder (Hall: initial 327,420, max 982,461,
`overhauls_before_max_cost` = 2).

## 5. Years and kilometres

The engine triggers on distance only, so every year figure needs a class duty. The duties are
measured for Classes 37, 47, 55, 86 and 87 only; for every other class the 1961-1989 central
value of 113,000 km/yr in [mean-annual-distance](../vehicle-cost/mean-annual-distance.md) stands
in, and the row says so. Two applied values follow no class duty: Class 90 carries the Class 47
figure (791,000 km) and Class 92 the Class 66 figure (1,050,000 km at 150,000 km/yr).

## What remains unavailable, and the route

| Sought | Result | Route |
|---|---|---|
| Per-class diesel works intervals, all classes | No readable source | Kew COAL 101/164 (NCB 1957); AN 112/89 (BREL 1966 charge schedules) |
| Early diesel works intervals and turnround | None | The same two files; class records at the National Railway Museum |
| Class-specific electric intervals (87, 90, 92) | Only the fleet ladder | AN 112/89; the Class 92 contract terms |
| Steam 4-2-2 and 2-4-0 card | None | A pre-1900 record card; the 2874 method |
| Industrial and narrow-gauge works histories | None | Industrial Railway Society; Festiniog works records |

## Summary of the register

40 rows: 24 `STATED`, 6 `DERIVED`, 5 `MEASURED`, 3 `ESTIMATE`, 2 `UNAVAILABLE`. By class: 20
diesel, 2 electric, 18 steam (the two `UNAVAILABLE` rows name 27 classes between them). By
quantity: 22 `overhaul_interval_km`, 12 `overhaul_interval_years`, 4 `mean_annual_km`, 2
`event_sequence`. The four duty rows matter because every year-to-kilometre conversion depends
on them.

## Sources

- Hansard, HC Deb 11 March 1996 vol. 273, *Railways (Rolling Stock Maintenance)*.
- Bond, R.C., "Organisation and control of locomotive repairs on British Railways", Paper 520,
  *Journal of the Institution of Locomotive Engineers* 43 (1953), 175-216, Table IV.
- *Railway Gazette International*, "EWS workhorses will deliver savings", 1 April 1998.
- The 2874 Trust, "History of 2874" (GWR engine record card, The National Archives).
- Wikipedia, *British Rail Class 55* (citing Carr and Semmens 1990) and *British Rail Class 66*
  (citing the Railway Gazette article).
- Research-pricing-report-21 §7.1, §7.3; research-pricing-report-40 §1.7, §1.8.
