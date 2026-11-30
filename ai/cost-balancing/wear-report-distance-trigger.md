# Mean annual distance and the overhaul trigger

**Status:** research report for the 2026-11-29 maintenance-and-wear pass.
**Area:** `mean-annual-distance` and `trigger`. Rows: [wear-rows-distance-trigger.csv](wear-rows-distance-trigger.csv) (35 rows).
**Question:** Simutrans-Extended triggers overhauls on distance only (`max_distance_between_overhauls`), so every interval measured in years is converted at a class mean annual distance from the pakset's [mean annual distance table](../vehicle-cost/mean-annual-distance.md). Which of those distances are measured, what did the historical overhaul actually depend on, and where is the conversion unsafe?

## Method and a note on access

The built-in `websearch` returned no results for any query and the Exa REST API answered `NO_MORE_CREDITS`, so searches ran through DuckDuckGo HTML/Lite and gov.uk's own search. Grades and tags follow [claim-tags](../claim-tags.md): `[LITERATURE:...]` marks external evidence, DERIVED means arithmetic on measured inputs.

## 1. Measured annual distance

### Road

The Department for Transport's 2025-26 statistics give three fleet means that can be computed directly from measured totals:

- **Bus, England:** 1.0 billion vehicle miles by 30,641 buses = **52,500 km** (range 49,900-55,150 from the published rounding) `[LITERATURE:https://www.gov.uk/government/statistics/annual-bus-statistics-year-ending-march-2026/annual-bus-statistics-year-ending-march-2026]`.
- **Lorry:** 19.0 billion vehicle km by GB-registered HGVs over 520,000 licensed HGVs = **36,500 km**; the road-traffic series (16.3 billion vehicle miles) over the same stock gives **50,400 km**. The gap is scope: the freight survey counts domestic haulage only, the traffic counts all HGVs on GB roads `[LITERATURE:https://www.gov.uk/government/statistics/road-freight-statistics-2025/domestic-road-freight-statistics-united-kingdom-2025]`.
- **Van:** 58.8 billion van miles by 4,880,000 licensed vans = **19,400 km** `[LITERATURE:https://www.gov.uk/government/statistics/road-traffic-estimates-in-great-britain-2025/road-traffic-estimates-in-great-britain-2025-traffic-in-great-britain-by-vehicle-type]`.

The bus figure corroborates the table's 55,000 km, but that value is **not independent evidence**: it is 220,000 km at the four-year overhaul divided by four. The lorry 40,000 km sits inside the measured 36,500-50,400 range. The van 40,000 km is 2.1 times the measured fleet mean; the 25,000 km short-duty value is 29 per cent above it.

No separate coach duty was measured. GB bus and coach traffic (2.0 billion miles over 143,000 public service vehicles = 22,500 km) is diluted by school, works and low-mileage vehicles and must not be read as a coach duty.

### Rail

**Steam, 1948-60.** Bond gives both the average mileage between periodical repairs (Table IV) and the months between shop repairs. Dividing one by the other gives a class annual mileage: Class 5 45,800 km; Class 4 2-6-0 58,400; Class 2 2-6-0 56,000; Class 4 2-6-4T 38,300; Class 2 2-6-2T 44,600. The mean is **48,600 km** (range 38,300-58,400) `[LITERATURE:https://steamindex.com/jile/jile43.htm#pap520]`. The table's 65,000 km is 34 per cent above that mean; the express classes measured 155,600-168,000 km a year ([mean annual distance table](../vehicle-cost/mean-annual-distance.md)), so the 1948-60 class spread is about 4.4 to 1.

**Diesel and electric locomotives, 1977.** Calder's measured per-class duties are Class 37 81,000, Class 47 113,000, Class 86 176,000, Class 55 226,000 and Class 87 274,000 km a year: a 3.4 to 1 spread around the table's single 113,000 km ([report 40 §1.7](research-pricing-report-40.md)). The only post-1990 anchor is the Class 66: 1.6 million km between major rebuilds at about 18 years = **88,900 km** a year, 41 per cent below the table's 150,000 km for 1990-2026.

**Multiple units.** The C4 coded repair (body and paint) divided by its nominal four-year interval gives Class 150 **130,800 km**, Class 153/156 **140,800 km** and Class 357 **181,100 km** a car-year ([report 40 §1.7](research-pricing-report-40.md)). Against these 2010s figures the table's 120,000 km for 1960-1999 is 8-34 per cent low; the 161,000 km for 2000-2026 sits inside the range. No pre-1960 measurement was found.

**Carriages.** Both figures the table treats as measured ranges are train-miles multiplied by an **assumed train length**: 1892 is 3,650 train-miles per LNWR carriage × 5-7 carriages = 29,000-41,000 km; 1961 is 229.6m passenger train-miles × 6-10 carriages / 33,607 vehicles = 66,000-110,000 km ([report 44 §4.3](research-pricing-report-44.md)). The ranges describe the train-length assumption, not variation between vehicles, and neither is a per-vehicle measurement. The Sprinter specification gives 113,000 km (design, 1983); Barnett assumes 120,000-220,000 train-miles a set-year for an 8-car High Speed Train (HST) set in 1984 = 193,000-354,000 km per coach, the high-duty end ([report 43 row 16](research-pricing-report-43.md)).

**Trams.** The 1930-31 Ministry return gives 330,338,578 car-miles over 11,504 cars = **46,200 km**; the 2011 Nottingham Express Transit contract sets a 90,000 km forecast ([report 47](research-pricing-report-47.md)). The table's 48,000 km is the measured average rounded up 3.9 per cent, which is immaterial; the 90,000 km is a forecast, not an outturn.

**Wagons, ships and aircraft.** No measurement was found for any of the three (section 4).

## 2. The historical trigger

| Class | Trigger | Source |
|---|---|---|
| Steam locomotive | **Condition**, mileage a factor; "wide variations preclude the use of average mileage" | Bond 1953 |
| Diesel/electric locomotive | **Time**: overhauls at 2.75/5.5/11 years; exams on engine hours | Hansard 11 Mar 1996; TRB Supplementary Report 180 |
| Multiple unit | **Time or mileage, whichever first**: C4 at 4 years or 325,000-450,000 miles | Rail Delivery Group (RDG) Fleet Management Guide 14 §9 |
| Carriage | **Time**: full renovation years 9-11, second overhaul years 19-21, coded C1-C6 scopes | BR Code of Practice M.C.65/80 |
| Wagon | **Time**: seven-year HAA coal-hopper general repair | [Report 52](research-pricing-report-52.md) |
| Tram | **Time**: two years before 1950, three years 1950-90, twelve years modern | [Reports 47](research-pricing-report-47.md) and [49](research-pricing-report-49.md) |
| Bus | **Mileage**: 220,000 km at four years, with time-based safety inspections | Aldenham practice |
| Lorry | **Mileage**: engine exchange 100,000-250,000 miles; complete overhaul 250,000 | Commercial Motor 1960-69 |
| Ship | **Calendar**: five-year special survey, annual surveys between | Drewry; US National Academies |
| Aircraft | **Hours, calendar or cycles**, whichever first: C-check 4,000-6,000 flight hours; heavy about 950 days | Aircraft Commerce; Modern Railways 2018 |

Only the lorry used a distance trigger in the sense the engine models. Every other class was time-, condition- or hours-gated. The distance field is therefore a conversion of another quantity for most rows, and its accuracy depends entirely on the class duty.

## 3. The scatter

Three measured or stated spreads matter more than any point value:

1. **Steam, 1948-60: 38,300-168,000 km** across classes (4.4 to 1). The 65,000 km value sits between the mixed-traffic mean and the express end and matches neither.
2. **Diesel/electric, 1977: 81,000-274,000 km** (3.4 to 1). One class interval cannot represent that fleet.
3. **Bus duty, 1959: 16,700-50,200 km** in the Commercial Motor costing range, which is why the fixed share of bus maintenance falls from 47 to 22 per cent across it.

Bond's caution applies to every class average in this report: the class figures are averages with wide class-to-class scatter, and the same caution applies to the 1977 locomotive table and to the tram national average, for which no per-undertaking distribution was read.

## 4. Unavailable, and the route

- **Rail wagons.** The Office of Rail and Road (ORR) publishes freight train kilometres, not wagon kilometres. Route: a UIC (International Union of Railways) synopsis or Eurostat wagon-km total with a wagon stock count, or The National Archives file **AN 112/25**.
- **Ships.** No sea-days figure read. Route: the IMO Fourth GHG Study 2020 activity annex (average annual distance by ship type) or the European Maritime Safety Agency (EMSA) THETIS-MRV per-ship distance.
- **Aircraft.** Civil Aviation Authority (CAA) airline data publishes fleet and route capacity, not aircraft km per airframe; ch-aviation's annual hours are subscription-only. Route: CAA fleet returns with block hours, or lessor utilisation reports.
- **First-generation multiple units.** No pre-1960 measurement; the nearest is the 1961 all-passenger-vehicle figure of 66,000-110,000 km, which places 100,000 km near its top.
- **Carriages 1923-47 and 1975-99.** Both remain interpolations; no per-vehicle mileage series was found.

## 5. Implication for the engine fields

`max_distance_between_overhauls` is `interval_years × mean_annual_km`, so each of these moves the interval proportionally. Proposed, not applied:

| Class | Table value | Evidence | Action |
|---|---|---|---|
| Bus | 55,000 | 52,500 measured, but 55,000 is 220,000/4 | keep; record the circularity |
| Lorry | 40,000 | 36,500-50,400 | keep |
| Van | 40,000 (25,000 short-duty) | 19,400 | **replace** with 19,400, or keep 25,000 for short duty |
| Steam 1948-60 | 65,000 | 48,600 mixed-traffic mean; 156,000-168,000 express | **replace** with the class mean and split expresses |
| Loco 1990-2026 | 150,000 | Class 66 88,900; 1977 range to 274,000 | **lower** toward 89,000 for the Class 66 freight fleet; keep a separate express value |
| MU 1960-99 | 120,000 | 130,800-181,100 | **raise** to about 131,000 |
| Tram pre-1990 | 48,000 | 46,200 | keep |
| Wagons, ships, aircraft, first-generation MUs, carriages 1923-47 and 1975-99 | as tabled | none | **hold** until measured |

The trigger rows also carry an engine consequence the distance field cannot express: for time-gated classes a vehicle run below the class duty will overhaul later in calendar time than history did, and one run above it earlier. The engine's only time field, `maintenance_interval_months`, governs routine maintenance, not overhauls. The distortion should be recorded in the row note rather than corrected by stretching the distance.

## Sources

- Department for Transport, *Annual bus statistics: year ending March 2026* (24 November 2026).
- Department for Transport, *Domestic road freight statistics, United Kingdom: 2025* (27 May 2026).
- Department for Transport, *Vehicle licensing statistics, United Kingdom: 2025* (29 April 2026), Table 3.
- Department for Transport, *Road traffic estimates in Great Britain, 2025: Traffic in Great Britain by vehicle type* (30 September 2026).
- Bond, Paper 520, *Journal of the Institution of Locomotive Engineers* 43 (1953), Table IV.
- Calder, TRB Supplementary Report 180 (1977), per-class annual km.
- Hansard, HC Deb 11 March 1996, WCML electric fleet maintenance.
- BR Code of Practice M.C.65/80 (1 December 1965); *Workshops Overhaul Procedure — Carriages Coded Repairs* (June 1966).
- Rail Delivery Group, *Fleet Management Guide* Issue 14 §9.
- Hill 1895, Appendix II Table II; Railway Returns 1961.
- Barnett 1992, citing Potter 1988; Railway Gazette 1998 (Class 66).
- Ministry of Transport, *Tramways and trolley vehicle undertakings*, 1930-31 return; Nottingham Express Transit availability contract 2011.
- Commercial Motor, 2 January 1959 and 1960-69 costings.
- Aircraft Commerce, Boeing 777 maintenance guide; Modern Railways 2018.
