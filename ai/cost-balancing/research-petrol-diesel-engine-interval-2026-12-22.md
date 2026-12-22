---
status: draft
verified: none
---
# Petrol and oil-engine overhaul intervals in UK commercial road vehicles, 1910-1975

**Covers**: this document and its per-row register [research-petrol-diesel-engine-interval-2026-12-22-rows](research-petrol-diesel-engine-interval-2026-12-22-rows.csv). The evidence answers one question: does the engine fuel justify different overhaul intervals for the petrol-engined and the diesel-engined variant of one road vehicle? Scope: United Kingdom buses, coaches, lorries and vans, 1910 to 1975, plus two marked non-UK rows (R13 and R14). The document records evidence and sets no `.dat` value. Rules: [conventions](../conventions.md); grades and tags: [claim-tags](../claim-tags.md) and [evidence-standards](../evidence-standards.md).

## Terms
- **Brief**: the research question this document answers. It named five 1952 municipal bus figures and three vehicle families: the Leyland Cub, the Daimler CP6 and COG5, and the A.E.C. Regent and Renown.
- **Oil engine**: a compression-ignition engine. Sources from the 1930s to the 1950s call it an "oil engine", an "oiler" or a "compression-ignition unit"; later sources say "diesel".
- **Petrol engine**: a spark-ignition engine.
- **Top overhaul**: removal of the cylinder head, examination of the pistons, new rings as required and valve grinding; the sources also call it "decarbonizing", "decoking" or "top overhaul".
- **Rebore**: machining the cylinder bores to an oversize and fitting oversize pistons.
- **Resleeve**: fitting new cylinder liners to restore the original bore size.
- **Complete engine overhaul**: stripping the engine, reboring or relining, grinding the crankshaft and renewing bearings, valves and springs; in the 1950s usually done by exchanging the engine for a reconditioned unit ("engine exchange", "reconditioned unit", "unit change", "engine change").
- **Dock / docking**: a scheduled garage inspection of the vehicle, from a light inspection to a "heavy dock" in which the cylinder block is removed.
- **Complete overhaul (vehicle)**: the whole vehicle, chassis and body, stripped and rebuilt. Where a source says "complete overhaul" without naming the engine, the register's scope column reads "complete vehicle as far as the source states".
- **Major overhaul**: the quantity behind `max_distance_between_overhauls`, defined in [evidence-standards](../evidence-standards.md#field-register) as a heavy general overhaul or major chassis or engine rebuild, never a routine check or light depot examination. Whether a resleeve on its own meets that definition is an open question below; every event is named here, not classified.
- **Distance conversion**: miles as printed, then kilometres as miles x 1.609344 rounded to the nearest kilometre, with the multiplication written out in the register.
- **Grades**: `MEASURED`, a contemporary transaction, an operator's own record or an official report; `STATED`, a trade-press or historian figure that is not an operator's record, including the costing assumptions of The Commercial Motor's costs writer; `COMPUTED`, arithmetic on stated figures with the arithmetic shown; `ESTIMATE`, judgement, which no register row carries; `UNAVAILABLE`, no figure found, listed as a gap and not as a row. The register labels arithmetic rows `COMPUTED`; [evidence-standards](../evidence-standards.md) names the same grade `DERIVED`.

| Field | Registered quantity ([evidence-standards](../evidence-standards.md#field-register)) |
|---|---|
| `max_distance_between_overhauls` | "Distance between **major overhauls** (heavy general overhaul with boiler lift, heavy works C6/C1 renovation, General Repair, major chassis/engine rebuild, Special Survey, or heavy structural D-check - never a routine check or light depot exam), converted from the historical distance by dividing by `76.0917`." Game km. |
| `max_months_between_overhauls` | "Calendar interval between **major overhauls** (or working-life replacement for horses), whether or not the vehicle is used; triggers alongside `max_distance_between_overhauls` on whichever limit is reached first." Game months. |
| `overhaul_month_tenths` | "Out-of-service time for one heavy works event." Tenths of a game month. |
| `fixed_cost` | "Monthly standing cost of the object itself." Raw cost per game month. |
| `runningcost` | "Per-kilometre cost of the object itself at the start of the overhaul cycle." Raw cost per km. |

## Register and cautions
The register holds 68 rows, R01 to R68, one per figure or statement read. Each row carries the row id, the year, the vehicle class and operator, the fuel, the figure exactly as stated, the scope of the event, the miles as printed with the kilometre conversion and its arithmetic, the source number, title, date, printed page and URL, the grade, any optical-character damage flag, a source note where the source carries one, and whether the source was read in full or in part. Rows are in date order of the source, except R64 to R68, which are grouped at the end. Sources are numbered S1 to S39, and every row names its own source. Fractions are written "n 1/2" so that the file is plain ASCII.

1. Most of the figures are an operator's *scheduled* interval (when the operator chose to overhaul), not a measured limit of engine life. A scheduled interval is the quantity `max_distance_between_overhauls` represents, and it is a policy, not an engineering limit.
2. The Commercial Motor archive pages are optical-character text with damage. One figure in the 12 February 1937 review reads "approximately every 5,900 miles" where the original almost certainly reads 5,000; it is recorded as printed and is not used as a number ([LITERATURE:https://archive.commercialmotor.com/article/12th-february-1937/85/system-essential-in-passenger-vehicle-maintenance]).
3. The archive web address contains a path segment that is not always the printed page number. The page number cited in every row is the one printed in the page's own heading.
4. The fuel of some rows is inferred from the components the article names (injectors, fuel pumps, carburetters, magnetos) or is not stated; the register's fuel column records which.

Three figures carried in earlier research reports were not re-read and are not used in any ratio here: a Reliant 5-cwt van needed an engine replacement every 15,000 miles, "little more than GBP 20"; a Commer 8-cwt van's original engine was expected to reach 40,000 miles; a Thornycroft 7-ton lorry had its engine replaced at 73,000 miles. The Commercial Motor, 17 August 1956, p. 50 ([LITERATURE:https://archive.commercialmotor.com/article/17th-august-1956/53/transp-for-30000-loads]); recorded in [research-pricing-report-37](research-pricing-report-37.md) and [research-pricing-report-48](research-pricing-report-48.md).

## 1. Intervals by event type, fuel, era and vehicle class
Row numbers are register rows, and each row's source is in the register. Sources: S1, S2, S3, S4, S8, S13, S14, S15, S16, S17, S19, S21, S22, S24, S26, S28, S29, S30, S31, S32, S38.

### 1.1 Petrol buses and coaches
| Event | Interval as printed | Era | Row |
|---|---|---|---|
| Dock overhaul including decarbonizing | every 10,000 miles | 1932 | R04 |
| Cylinder heads removed for valve grinding | approximately 15,000 miles | 1932 | R05 |
| Complete vehicle overhaul (annual, for the police licence) | once a year, at about 30,000 miles a year | 1920 | R01 |
| Complete vehicle overhaul (annual) | once a year, at 35,000 to 40,000 miles a year | 1927 | R03 |
| Complete overhaul | every 30,000 miles | 1932 | R04 |
| Complete overhaul with unit substitution | 75,000 to 80,000 miles | 1932 | R05 |
| Two petrol coaches without a rebore | upwards of 160,000 miles | 1954 | R52 |

No petrol rebore interval in miles was found. Two petrol operators in the same year show how much the petrol definition of "complete overhaul" differed between fleets: Maidstone Corporation in 1932 (30,000 miles) and Southdown Motor Services in 1932 (75,000 to 80,000 miles). The two events differ in scope: Southdown substituted overhauled units at each event, so the 75,000 to 80,000 miles is a unit-exchange cycle, whereas Maidstone's 30,000 miles is a full strip.

### 1.2 Oil-engined buses and coaches
| Event | Interval as printed | Era | Row |
|---|---|---|---|
| Heavy dock: pistons removed, rings renewed as necessary | 25,000 miles | 1952, Coventry | R42 |
| Cylinder heads machined, engine decarbonized, valves ground in | 15,000 to 20,000 miles | 1952, Don Everall | R46 |
| Engines not dismantled for decarbonizing or piston attention | 60,000 miles | 1952, Walsall | R44 |
| Average distance before decarbonizing or piston overhaul | over 100,000 miles | 1952, G. Cooper and Son | R47 |
| Block exchanged for a resleeved block | 50,000 miles | 1952, Coventry | R42 |
| Rebore to 0.030 in oversize | 50,000 miles | 1952, Burton-on-Trent | R45 |
| Resleeve to original bore | 100,000 miles (Burton-on-Trent); 60,000 miles (Walsall) | 1952 | R45, R44 |
| No rebore or resleeve before major overhaul | 120,000 miles | 1952, Wolverhampton | R43 |
| Engine life (operator's statement) | 100,000 to 120,000 miles, to be extended to 150,000 | 1951, Southampton | R32 |
| Major engine overhaul | 120,000 miles (Wolverhampton); 125,000 miles (Coventry); 147,000 miles (Midland Red D dock); 150,000 miles (Walsall) | 1952 | R43, R42, R41, R44 |
| Engine unit change | 200,000 miles | 1952, Burton-on-Trent | R45 |
| Major overhaul, coaches, by engine type | 75,000 to 140,000 miles | 1952, Don Everall | R46 |
| Major overhaul, single-deckers | often over 220,000 miles | 1952, G. Cooper and Son | R47 |
| Complete overhaul, small seven-litre engines | 115,000 to 175,000 miles | 1951 | R35, R37 |
| Complete overhaul, schedule set by bodywork and transmission | 120,000 to 130,000 miles | 1951 | R38 |
| Rebuild mileage, 7.4-litre engines in 53-seat double-deckers | over 300,000 miles; one engine 372,000 miles | 1951 | R36 |
| Major overhaul "frequently obtainable" | 100,000 miles | 1938, reported 1939 | R25 |
| Heavy dock (both fuels) | 30,000 to 35,000 miles | 1935, Cardiff | R09 |

### 1.3 Lorries and vans
| Fuel | Event | Interval as printed | Year | Row |
|---|---|---|---|---|
| Petrol | Lorry engines between replacements (one mechanic) | over 70,000 miles; new rings at 50,000 on some | 1951 | R27 |
| Petrol | Lorry engines between engine changes | about 100,000 miles; new rings at 35,000 to 40,000 | 1951 | R28 |
| Petrol | One 6-tonner, engine change | 115,000 miles | 1951 | R29 |
| Petrol | One 2-tonner, first engine dismantle, no rebore needed | 122,495 miles | 1957 | R58 |
| Petrol (costing) | 6-tonner: engine overhaul or reconditioned unit | 50,000 miles | 1955 | R54 |
| Petrol (costing) | 6-tonner: chassis and body overhaul including a second engine | 100,000 miles | 1955 | R54 |
| Oil (costing) | 3-5 ton lorry: top overhaul; complete engine overhaul | 30,000; 90,000 miles | 1950 | R26 |
| Oil (costing) | 6-ton oiler: top; minor including a reconditioned engine; major | 10,000; 40,000; 80,000 miles | 1955 | R56 |
| Oil | Goods vehicles, small engines: top overhaul; major overhaul | 50,000; 100,000 road miles | 1951 | R39 |
| Oil | Goods vehicles, large engines: top overhaul; major overhaul | 55,000 to 60,000; 95,000 road miles | 1951 | R39 |
| Oil | Gardner blocks reconditioned | 80,000 to 100,000 miles | 1955 | R57 |
| Oil | Perkins P6 engines "found to last" | up to 100,000 miles | 1958 | R59 |
| Oil | One Dodge lorry, oil engine changed once | about 120,000 miles | 1954 | R64 |
| Fuel not stated | Thames 10-cwt van engines | 35,000 miles | 1958 | R59 |
| Petrol (costing) | 10-cwt van: two replacement engines in a 100,000-mile life | 50,000 miles each (computed) | 1959 | R61 |
| Oil (costing) | 10-cwt van: life before major repair | more than 100,000 miles | 1959 | R61 |
| Fuel not stated | 4-5 ton lorry: full maintenance cycle ending in a major overhaul | 45,000 miles | 1938 | R24 |

## 2. Controlled comparisons and the diesel-to-petrol interval ratio
Sources: S3, S4, S8, S9, S12, S16, S17, S24, S26, S28, S29, S30, S31, S32.

### 2.1 Comparisons found
| Comparison | Period | Vehicle class | Petrol figure | Oil figure | Oil : petrol | Grade | Row |
|---|---|---|---|---|---|---|---|
| C1 Cardiff Corporation, one fleet, both fuels | 1935 | municipal buses, 106 vehicles | heavy dock at 30,000-35,000 miles | heavy dock at 30,000-35,000 miles; oil engines dismantled more often | 1.0 | MEASURED | R09 |
| C2 Wainfleet Motor Services, one fleet, both fuels | 1954 | 29-seat coaches and buses | not printed: oilers' 100,000 miles "does not greatly exceed" the petrol coaches' mileage | 100,000 miles before major overhaul | about 1; not quantifiable from the text | MEASURED (oil); UNAVAILABLE (petrol) | R50 |
| C3 Horton's Sunbeam Coaches against Allenways | 1954 | coaches, two different operators and two different events | upwards of 160,000 miles without a rebore | over 200,000 miles without a major overhaul | 1.25 = 200,000 / 160,000 at least | COMPUTED | R49, R52 |
| C4 Timothy Whites and Taylors, one fleet, two vehicle classes | 1958 | 8-ton articulated tractors against 10-cwt vans | 35,000 miles (fuel not stated in the source) | up to 100,000 miles (Perkins P6) | 2.86 = 100,000 / 35,000 | COMPUTED | R59 |
| C5 The Commercial Motor's own costing of one 10-cwt van, petrol against oil | 1959 | 10-cwt van, same vehicle | 50,000 miles per engine = 100,000 / 2 | more than 100,000 miles | above 2.0 | COMPUTED from STATED | R61 |
| C6 Petrol lorries against Gardner-engined lorries, different operators | 1951-1955 | 6-ton lorries | over 70,000; about 100,000; 115,000 miles | 80,000-100,000 miles, midpoint 90,000 | 0.78 = 90,000 / 115,000 to 1.29 = 90,000 / 70,000 | COMPUTED | R27, R28, R29, R57 |
| C7 The Commercial Motor's costings, same writer, different months and duties | 1955 | 6-ton lorry | engine overhaul 50,000; chassis and body 100,000 miles | reconditioned engine 40,000; major 80,000 miles | 0.8 = 40,000 / 50,000 = 80,000 / 100,000 | COMPUTED from STATED | R54, R56 |
| C8 Buses across 19 years, not a controlled comparison | 1932 against 1951 | buses | 30,000 or 75,000-80,000 miles (1932) | 100,000-120,000 miles (1951) | 1.25 = 100,000 / 80,000 to 4.0 = 120,000 / 30,000 | COMPUTED; confounded by era | R04, R05, R32 |

### 2.2 Can the ratio be quantified?
Not as a single value. The two same-operator, same-period comparisons both put the ratio at about 1.0, and the comparisons that give more than 2 are not controlled in the same way:

- **Cardiff Corporation, 1935 (C1).** The heavy dock fell at the same mileage for both fuels, and the oil engines were taken down more often than the petrol engines at that dock. The ratio at this event is 1.0. (`MEASURED`.)
- **Wainfleet Motor Services, 1954 (C2).** The oilers ran 100,000 miles before a major overhaul, and the managing director said that this "does not greatly exceed the mileage run by the coaches fitted with petrol engines". The ratio is near 1, but the petrol mileage is not printed. (`MEASURED` for the oil figure; `UNAVAILABLE` for the petrol figure.)

The two figures above 2 come from different sources of evidence: the journal's own 1959 costing assumption (C5, above 2.0) and a same-operator cross-class comparison in 1958 (C4, 2.86). The lorry evidence of 1951-1955 (C6) shows the two fuels' intervals overlapping: petrol engines changed at over 70,000, about 100,000 and 115,000 miles; Gardner blocks reconditioned at 80,000 to 100,000 miles.

**Range.** Comparisons C1 to C7 span about 0.8 to about 2.9, with the two controlled same-operator comparisons at about 1.0 and none above 3. Comparison C8, which compares buses 19 years apart, gives up to 4.0 and is not a measure of the fuel's effect. The 1959 van figure (C5) is a costing assumption by the journal, not an operator's record.

### 2.3 Did the ratio change with era?
The evidence shows the oil engine's position changing in two steps, neither of which is a clean change in the interval ratio:

- **1935-1937: no interval advantage, more routine work.** Cardiff (1935) docked both fuels at the same mileage and stripped oil engines more often (R09). W. Alexander and Sons (1936) reported all-in running costs for oilers "but slightly in excess" of petrol types (R12). In the 1937 symposium one operator said a longer period between overhauls "is therefore possible" with the oil engine (R22), another that oilers ran "long periods without overhaul" (R23), and a third that all-in costs over 500,000 to 600,000 miles were "still an unknown quantity" (R21). None gave a figure.
- **1938-1952: oil engines reached 100,000 to 200,000 miles.** The Diesel Engine Users' Association reported for 1938 that 100,000 miles before a major overhaul was "frequently obtainable" (R25); Southampton (1951) gave 100,000 to 120,000 miles (R32); the 1952 municipal fleets gave 120,000 to 200,000 miles (R41 to R45).
- **1951-1957: petrol engines had also lengthened.** Petrol lorries were changed at 70,000 to 115,000 miles (R27 to R29) and one petrol 2-tonner needed no rebore at 122,495 miles (R58). In 1954 The Commercial Motor reported that "the great improvement in bore wear obtainable with some of the latest petrol engines" qualified petrol coaches "for oil-engine status with regard to maintenance" (R52).

So a ratio measured in the mid-1930s cannot be carried forward to the 1950s, and vice versa.

## 3. The 1952 bus figures, by fuel, and petrol equivalents
Sources: S1, S2, S3, S4, S21, S22, S24, S35. All five 1952 figures named in the brief were found and read. Every engine concerned was an oil engine: each of the three operators' descriptions in the same article names injectors, injector pumps or fuel pumps, which a petrol engine of the period does not have.

| Operator | Figure in the brief | Figure as printed | Engine | Fuel evidence in the article | Row |
|---|---|---|---|---|---|
| Midland Red | 147,000 miles (D dock) | "For the D dock at 147,000 miles, the vehicle is returned to the Carlyle Road workshops for the major overhaul." Docks at 7,000, 49,000 and 98,000 miles | B.M.M.O. 8-litre 100 b.h.p. | "Injectors are tested and changed at every A dock"; "the fuel pump is returned for reconditioning at 35,000-mile intervals"; an injector and fuel-pump department | R41 |
| Coventry | 125,000 miles | "All engines are stripped for a major overhaul after 125,000 miles." Raised from 100,000 since the war | Gardner 5LW, Daimler 8.6-litre, A.E.C. 7.7-litre | "The injectors of the Coventry bus engines are serviced every 5,000 miles, and injector pumps are calibrated at 25,000-mile intervals" | R42 |
| Wolverhampton | 120,000 miles | "normally operate without reboring or resleeving up to the major overhaul mileage of 120,000 miles" | Gardner 5LW and 6LW | "Injectors of the Wolverhampton engines are tested on a C.A.V. nozzle tester after 3,500 miles" | R43 |
| Walsall | 150,000 miles | "the remaining 90,000 miles of the major-overhaul mileage of 150,000" | Gardner 5LW and 6LW | "Walsall Corporation returns injectors to the makers for reconditioning after 15,000 miles" | R44 |
| Burton-on-Trent | 200,000 miles | "the normal vehicle mileage before the unit is changed being 200,000" | not named in the article | "The injectors of the Burton-on-Trent buses are reconditioned at 12,500-mile intervals" | R45 |

**Citation correction.** The 11 April 1952 article ("Six Approaches to Maintenance") is printed on page 42, not page 45. Its web address ends in `/45/`, and the page heading reads "Page 42, 11th April 1952" ([LITERATURE:https://archive.commercialmotor.com/article/11th-april-1952/45/six-appr-maint-lches-to-tance]).

**Petrol equivalents found** (none from the 1950s bus fleets, which had largely converted):

| Operator and year | Event | Miles | Row |
|---|---|---|---|
| London General Omnibus Co., 1920 | annual complete overhaul, engine unit replaced | about 30,000 a year | R01 |
| A. T. Bennett and Co., 1927 | annual complete overhaul, engine bearings renewed at the second | 35,000 to 40,000 a year | R03 |
| Maidstone Corporation, 1932 | dock including decarbonizing; complete overhaul | 10,000; 30,000 | R04 |
| Southdown Motor Services, 1932 | complete overhaul with unit substitution; cylinder heads off | 75,000 to 80,000; about 15,000 | R05 |
| Allenways, 1954 | two petrol coaches without a rebore | upwards of 160,000 | R52 |
| Birmingham City Transport 1931 A.E.C. Regent, reported 2022 | petrol engine failure | 306,442 | R66 |

The last row is one preserved vehicle reported in the preservation press, and the article is internally inconsistent about when the vehicle was withdrawn (1944 in one sentence, 1946 in another). It is recorded because it is the highest petrol figure found, not as a fleet value.

## 4. Leyland Cub, Daimler CP6 and COG5, A.E.C. Regent and Renown
No engine-overhaul or engine-life mileage was found for any of these vehicle families in a source read in full. What was found is engine-type evidence, listed below, and the routes to the missing figures, which are in section 6. Sources: S17, S18, S34, S35, S36, S37.

**Read in full:**
- **Southampton Corporation, 1951 (R33).** The single-deckers were Leyland Cubs: nine 26-seaters with six-cylinder oil engines and two 20-seaters with six-cylinder petrol engines. The article gives the buses' engine life (R32) but not a separate figure for the Cubs.
- **A.E.C. Renown (R63).** The Commercial Motor, 6 July 1962: the Renown six-wheeler was current from 1929 to 1940; the London General Omnibus Company took over 1,400, mostly in 1931-32; "the majority of the class was converted from petrol to diesel by 1940, and remained in service [with] London Transport until 1948-49". No intervals.
- **A.E.C. Regent, petrol, Birmingham 1931 (R66).** One vehicle: "Failure of its petrol engine after 306,442 miles led to its withdrawal" (Bus and Coach Buyer, 12 July 2022).
- **A.E.C. Regent I, London Transport STL441 (R67).** Built 1934, "originally petrol-engined, but was modified in May 1939 at LT's Chiswick Works, to a flexibly-mounted 7.7 litre diesel engine"; withdrawn 1952.
- **A.E.C. 7.7-litre diesel in London Transport (R34).** The 1951 heavy-duty oil paper: mean engine life was 73 per cent greater with detergent oil than with plain oil across 484 engines (and about 1,240 comparison engines; the number is damaged in the optical-character text). The paper states a "critical" mileage of 42,500 miles and assumes a 100,000-mile engine life in its cost calculation. The mean lives in miles are not printed in the article read.
- **Daimler COG5, Birmingham (R68).** Transport Museum Wythall: "Apart from the first 10, they all had reliable and economic Gardner diesel engines. Around 800 were purchased from 1934 to 1939." No intervals.

**Leads from search-result extracts only, not read in full and not used as evidence:**
- Leyland Cub engine designations: London Transport's C76 and C1 had 4.4-litre petrol engines, C1 receiving a Perkins Leopard diesel in June 1935; the 74 Country Area Cubs (KPO3) had 4.4-litre diesels; the 22 Central Area Cubs (KPO3) had 4.7-litre diesels; the eight Interstation Cubs (SKPZ2) had 4.7-litre petrol engines. Source: Ian Smith, "The London Transport Cubs" ([LITERATURE:http://www.busspotter.com/C/Cub.html]; extract only).
- Coventry Corporation Leyland KPO2 Cubs, 1936: "Leyland 4.7 litre Light Six petrol engine". Source: Coventry Corporation Transport Society ([LITERATURE:http://cct-society.org.uk/corporation/buses/others_t08.htm]; extract only).
- Coventry Corporation Daimler CP6, 1933-34: "Daimler petrol engine"; one hired CP6 (KV64) had an A.E.C. diesel fitted in May 1934. Source: Coventry Corporation Transport Society ([LITERATURE:http://www.cct-society.org.uk/corporation/buses/daimler_t02.htm]; extract only).
- The Commercial Motor, 5 May 1939, p. 94: a fleet with "one a petrol-engined K.G. van and the other an oil-engined K.Z.1" Leyland Cub, no mileages ([LITERATURE:https://archive.commercialmotor.com/article/5th-may-1939/94/goods-transpor-stories-in-brief]; extract only).
- A forum quotation of Ron Phillips, "A History of the Leyland Bus": the diesel Cub cost GBP 135 more than the petrol Cub in 1933 (p. 34) ([LITERATURE:https://forum.simutrans.com/index.php?topic=6521.175]; extract only; a price differential, not an interval).

## 5. Routine servicing of early oil engines against petrol engines
Sources: S1, S2, S5 to S12, S16, S23, S24, S25, S27, S32, S33, S38, S39.

### 5.1 Evidence that early oil engines needed more, or extra, routine servicing
| Year | Evidence as stated | Source row |
|---|---|---|
| 1932 | The only attention a fleet's Gardner oil engines needed was cleaning the oil filters, "which should be done at least fortnightly and, preferably, weekly"; the maker recommended injector cleaning "every 4,000 miles"; the crankcase oil was "changed every 2,000 miles" | R06 |
| 1935 | Cardiff: "A dock overhaul of the fuel-supply system of each oil-engined vehicle is carried out monthly, when the injectors, filter, etc., receive attention; the whole injection pump is overhauled every three months." And: "the petrol engines are not dismantled quite so often as are the compression-ignition units, because sludge does not collect so readily" | R10, R09 |
| 1936 | W. Alexander and Sons: "regular attention to the setting and correction of injector pressures, for which periodical checks are taken every 10 days"; "the fuel-injection pumps are tested and overhauled in a specially equipped department"; sumps drained and flushed "with greater frequency than that usually applied to petrol units" | R12 |
| 1937 | The Commercial Motor's review of operator practice: petrol crankcase oil was changed every 10,000 miles; for oilers, "at 1,000 miles change the fuel filters; at 1,500 miles test and set the injectors; at 5,000 miles drain and clean sumps and change the oil filters" | R16, R17 |
| 1937 | Maidstone and District's chief engineer: "It is reasonably safe to say that the petrol engine has fewer inherent troubles than the oiler"; Sheffield: "It is necessary, of course, to give frequent attention to sprayers, nozzles and fuel filters" | R18, R19 |
| 1937 | Northern Ireland Road Transport Board: comparing all-in fuel and maintenance costs of a four-cylinder petrol engine with a six-cylinder oil engine, "I have found a slight advantage in favour of the former" | R21 |
| 1946 | The Commercial Motor's costs writer: "Lubricating oil for oil engines is more expensive than that used for petrol engines. Moreover, it is essential that the crankcase be emptied and replenished with greater frequency" | R65 |

### 5.2 Evidence that oil engines needed less, or no more, routine servicing
| Year | Evidence as stated | Source row |
|---|---|---|
| 1932 | The Commercial Motor on the injection pump: "this component has proved more reliable than the carburetter it replaces" ([LITERATURE:https://archive.commercialmotor.com/article/2nd-february-1932/97/the-oil-engine]; search-result extract only; not read in full; not used as evidence) | not in table |
| 1933 | An unnamed municipality with Crossley oil engines: "The maintenance of the oil-engined vehicles is as cheap as the petrol vehicles. Much care has to be exercised to ensure cleanliness in the fuel oil and in the jets" | R07 |
| 1935 | The Commercial Motor: "there are now many operators who can produce figures to show that the oilers in their fleets are cheaper to maintain and are in dock for fewer hours per year than their petrol vehicles" | R08 |
| 1935 | Cardiff: maintenance cost 0.65d a mile for a six-cylinder oiler against 0.69d for a six-cylinder petrol bus, and 1.04d against 1.14d for four-cylinder units; "the oil engine is quite as reliable as the petrol unit and ... is more easily kept in trim" | R11, R09 |
| 1936 | Montreal (non-UK): "Once the initial troubles had been overcome, it was found that the maintenance and repair costs of the oil engines were not greater than those of petrol engines of similar capacity" | R14 |
| 1937 | Coventry: "the interruptions in service with this type of power unit are 50 per cent. fewer than occur with well-maintained petrol engines"; maintenance cost "will not be any greater than that of the petrol engine" | R20 |
| 1937 | Nottingham: "The fuel pump is ... more reliable than the magneto"; "fuel pumps are proving extremely reliable, and the absence of a magneto and a carburetter cuts out the possible source of many failures in service" | R18, R22 |
| 1937 | Luton: "there is an absence of the minor troubles associated with petrol-engine auxiliaries" | R23 |
| 1946 | The Commercial Motor's costs writer: "the cost of repairs and overhauls in the case of an oil-engined vehicle is less than it is with a petrol-engined vehicle" | R65 |
| 1954-1960 | The Commercial Motor's costings: oil-engine maintenance 6 to 17 per cent lower per mile than petrol (section 5.4) | R53, R55, R62 |
| 1959 | "apart from requiring less frequent service than the petrol engine"; "the vehicle which requires much less servicing - as one with an oil engine undoubtedly, does" | R61 |

### 5.3 What the evidence supports
Both directions are documented by contemporary sources, and they concern different things. In the 1930s and in 1946, an oil engine carried extra *scheduled* tasks that a petrol engine did not have: injector setting and testing, fuel-filter cleaning, pump testing and more frequent crankcase oil changes. One large operator, Cardiff, stripped its oil engines more often than its petrol engines at the same 30,000 to 35,000-mile dock. At the same time, operators and the journal reported that the injection pump was more reliable than the magneto and carburetter it replaced, and several operators reported lower maintenance cost per mile or fewer service interruptions for oilers.

The warrant for a class split therefore does not rest on the interval evidence alone. If the pakset models routine upkeep in `fixed_cost` and `runningcost` and the scheduled works event in `max_distance_between_overhauls`, the extra scheduled servicing of early oil engines belongs to the routine fields and the exchange-engine times (section 5.5) belong to `overhaul_month_tenths`.

### 5.4 Maintenance cost per mile, oil against petrol (trade-press costings, no intervals)
| Year | Vehicle | Petrol | Oil | Oil / petrol (arithmetic) | Row |
|---|---|---|---|---|---|
| 1935 | six-cylinder bus | 0.69d | 0.65d | 0.94 = 0.65 / 0.69 | R11 |
| 1935 | four-cylinder bus | 1.14d | 1.04d | 0.91 = 1.04 / 1.14 | R11 |
| 1954 | 5-ton lorry | 2d | 1.85d | 0.93 = 1.85 / 2.00 | R53 |
| 1954 | 7-ton lorry | 2.42d | 2.22d | 0.92 = 2.22 / 2.42 | R53 |
| 1954 | 25-cwt van | 1.2d | 1d | 0.83 = 1.00 / 1.20 | R53 |
| 1955 | 7-ton lorry | 2.00d | 1.80d | 0.90 = 1.80 / 2.00 | R55 |
| 1959 | 10-cwt van | 0.85d | 0.57d | 0.67 = 0.57 / 0.85 | R61 |
| 1960 | 15-cwt van, 400 miles a week | 1.01d | 0.84d | 0.83 = 0.84 / 1.01 | R62 |

### 5.5 Works time for an engine change (for `overhaul_month_tenths`)
| Year | Vehicle | Works time as stated | Row |
|---|---|---|---|
| 1920 | London General Omnibus Co. complete vehicle overhaul | "approximately four to five days" | R01 |
| 1927 | Bennett's complete vehicle overhaul | "slightly less than ten working days" | R03 |
| 1951 | Morgan Jenkins lorry engine change | "One day is generally required for a mechanic and a boy to change an engine" | R28 |
| 1953 | Pridmore Bedford tipper engine change | "the time taken is about 6 1/2 hours" | R48 |
| 1954 | Wainfleet coaches | "A petrol engine can be changed by one man in 3 1/2 hours and an oil-engine change takes three fitters nine hours" | R51 |
| 1954 | Rickwood lorries | oil engine "occupies about 1 1/2 days" including a chassis check and minor renewals; petrol engine "changed in [fraction damaged in the optical-character text] day"; top overhaul of either type "from four to five hours" | R64 |

## 6. What remains unavailable, and the route
| Gap | Why it matters | Route that could close it |
|---|---|---|
| A controlled same-operator, same-class, same-period comparison of petrol and oil engine overhaul intervals, with both mileages printed | It is the only evidence that could give the ratio directly; the two nearest comparisons (Cardiff 1935, Wainfleet 1954) give 1.0 and "not greatly exceeding" | Municipal transport committee minutes at local record offices (Cardiff, Coventry, Maidstone, Southampton, Luton, Wolverhampton, Walsall, Burton-on-Trent) for the years when each converted; the PSV Circle; The Commercial Motor's issues around each conversion, 1933-1936 and 1948-1954 |
| Leyland Cub (KPZ, KPZ1, KPO, SKPZ) engine overhaul intervals, petrol and diesel | The Cub is the named test case with petrol and diesel variants | Leyland Motors, "Service manual for Leyland 'Cub' chassis, Goods and Passenger Models", August 1934, London Transport Museum object 2013/5849, Acton Depot ([LITERATURE:https://www.ltmuseum.co.uk/collections/collections-online/technical-documents/item/2013-5849]); Ron Phillips, "A History of the Leyland Bus"; the London Transport Cubs article in Classic Bus Yearbook 4; London Transport Museum Chiswick works records |
| Daimler CP6 petrol against COG5, CLG5 and CVD6 diesel engine intervals | The second named test case | Brian Townsin, "The Daimler"; the 1966 Daimler of Coventry commercial vehicles brochure on archive.org (item `0001_20260805`; it gives the model history, not the intervals); Birmingham City Transport records at Birmingham Archives; Coventry Transport Museum |
| A.E.C. Regent and Renown petrol engine intervals, beyond one preserved vehicle | The third named test case | The full history of the Wythall 1931 A.E.C. Regent in Bus and Coach Buyer issue 1625 (13 July 2022); London Transport Museum records for the LT Renown class; the paper by Mr Wilford on heavy-duty oils for the mean engine lives in miles of the A.E.C. 7.7-litre engine |
| Burton-on-Trent's engine make in 1952 | Identifies which engine was rebored at 50,000 and changed at 200,000 miles | Burton-on-Trent Corporation transport records at Staffordshire Record Office; The Commercial Motor, 11 April 1952, part two (18 April 1952), which the article says deals with chassis modifications |
| Petrol-engined bus fleets in the 1940s and 1950s | The petrol side of the ratio in the era when oil engines reached 100,000 to 200,000 miles | The Commercial Motor archive for 1946-1955; municipal minutes of undertakings that kept petrol buses (for example the London Transport country area and the smaller companies) |
| 1920s lorry engine overhaul intervals | Completes the era table for lorries | The Commercial Motor archive, 1920-1929; operator records |
| Mean engine life in miles of the London Transport A.E.C. 7.7-litre diesel | Turns the 73 per cent figure into a mileage | Mr Wilford's paper as printed in the proceedings of the body before which it was read |
| The fuel of the Thornycroft and Ford Thames engines in the Timothy Whites fleet (1958) | Decides whether R59 is a within-fuel or cross-fuel comparison | The report is enough to show a same-fleet difference; the vehicle's own specification, or the fleet's records, would settle the fuel |
| The petrol mileage at Wainfleet Motor Services (1954) | Turns "does not greatly exceed" into a ratio | The Commercial Motor's report of the same operator in other years; the operator's records |

## 7. Method
- **Tools.** The Exa MCP tools through the `execute` tool: `web_search_exa` for searching and `web_fetch_exa` for reading a known address. The OpenCode `websearch` and `webfetch` tools were not used.
- **Searches.** Eight searches, each followed by fetches of the pages it found: (1) the 9 January 1959 van article; (2) Maidstone 1932 and 1920s-1930s petrol bus maintenance; (3) Leyland Cub engine life; (4) Daimler CP6 and COG5; (5) 1932-1937 oil against petrol engine life and early oil-engine maintenance; (6) A.E.C. Regent and Renown; (7) 1945-1956 operators running both fuels; (8) 1920s petrol bus and lorry maintenance.
- **Pages read.** The research pass of 2026-12-22 fetched and read thirty-nine pages, of which six in part (S5, S16, S18, S19, S28, S39). Every figure in the register lies in a part that was read. A search-result extract was not treated as evidence; the extracts that were not followed up are listed in section 4 as leads.
- **Access.** Every `archive.commercialmotor.com` address returned the full article text through `web_fetch_exa`. No plain HTTP fetch of that site was attempted. One access failure: `http://www.countrybus.org/C/Cub.html` returned a consent and advertising page with no article text, so no Leyland Cub evidence was obtained from that site.
- **Optical-character damage.** Three figures are damaged in the source text and are not used as numbers: "5,900 miles" in S11, the count of comparison engines in S18, and the fraction of a day for a petrol engine change in S38.
- **Arithmetic.** Kilometre conversions were computed as miles x 1.609344 and rounded to the nearest kilometre; ratios were computed from the printed mileages.

## Open questions
1. Does a resleeve on its own count as a major overhaul under the definition of `max_distance_between_overhauls`, or only the events that replace or fully strip the engine?
2. On the evidence in section 2, the interval ratio does not by itself justify a class split. Is the extra scheduled servicing of early oil engines to be modelled in `fixed_cost` and `runningcost`, and the engine-change time difference in `overhaul_month_tenths`, instead of in the overhaul interval?
3. Should the two non-UK rows (R13 and R14: Montreal, 1932-1936) be used as an anchor for early oil engines, given the cold climate and the different duty?
4. Section 3 opens with the statement that each of the three operators' descriptions in the same article names injectors, injector pumps or fuel pumps, while its table lists five operators drawn from two articles (S21 and S22). Which operators the count of three refers to is not established, so the statement is left as recorded.
5. Neither this document nor its register is keyed from [index](../index.md); a read-when key is needed before an agent can find them by retrieval.
