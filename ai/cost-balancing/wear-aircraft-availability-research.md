---
status: draft
verified: New ex-15 working tree, 2026-11-30 (230 aircraft object names counted in `New/air/`);
  external sources read 2026-11-30
---
# Aircraft availability: active-service time budgets by class, 1909-2026

**Covers:** `New/ai/cost-balancing/wear-aircraft-availability-research.md` and
`New/ai/cost-balancing/wear-aircraft-availability-rows.csv`. This report supplies the evidence for
`starting_availability` and `minimum_availability` on aircraft and airships. The field quantity is
defined in [evidence-standards](../evidence-standards.md) and
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls); the maintenance
intervals already collected are in
[wear-report-aircraft-cycles](wear-report-aircraft-cycles.md),
[wear-report-ships-aircraft](wear-report-ships-aircraft.md) and
[wear-report-overhaul-duration](wear-report-overhaul-duration.md); the withdrawn earlier pass is
recorded in [dat-pass-2026-11-30](dat-pass-2026-11-30.md#availability).

## Terms

**Availability** (the quantity the `.dat` field holds) is the share of an aircraft's *active service
time* for which it is fit for revenue traffic. **Active service time** is the time the aircraft is
scheduled to be in revenue service. The engine accumulates it in `convoi_t::sync_step()` for every
convoy state except `INITIAL`, `EDIT_SCHEDULE`, `LAYOVER`, `MAINTENANCE` and `OVERHAUL`, so depot
storage, schedule editing, layover, routine maintenance and overhaul are outside the denominator
`[CODE simutrans-extended ex-15, simconvoi.cc and vehicle/vehicle.cc]`.

**Downtime** is every period in which the aircraft cannot take revenue traffic: A, B, C and D
checks, calendar and cycle limits, unscheduled defects and aircraft-on-ground (AOG) time, waiting
for spares or a hangar slot, and engine or component shop visits. A **service day** (also called an
operating day) is one day of scheduled revenue work. A **service-day equivalent** is the unit in
which downtime is charged: one day unavailable costs one scheduled service day, and an eight-hour
check inside a service day of eight hours costs one service day. A **major check** is the check that
terminates the maintenance cycle: the C or D check for a jet, the BEA check 4 for a piston
airliner. **Flight hours (FH)** are hours in flight; **flight cycles (FC)** are flights, so one
cycle is one takeoff. Turnaround at the stand is not downtime; it is replenishment and is modelled
by `replenishment_seconds`.

**Calendar availability** is the share of the 8,760 hours in a year for which the aircraft is fit.
It counts days with no scheduled flight as available, so it is always at least as high as the field
value. **Utilisation** is the flight hours or flight cycles an aircraft accumulates in a year; it is
an input to the check burden, not a measure of availability. An **operating season** is the part of
the year in which the operator schedules flights; outside it the aircraft or airship is laid up, and
the lay-up is layover rather than downtime if no flight is scheduled. A **check ladder** is the
ordered set of lettered inspections (A, B, C, D). A **C check** is a base check of systems and
structure; a **D check** is the deepest structural check. **AOG** is an aircraft temporarily
unairworthy and unable to continue in service. A **rung** is a level of the estimation protocol in
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md#estimation-protocol-used-when-no-measured-split-exists),
from 1 (measured split for the class) to 5 (analogical prior). A **class** is a group of like
aircraft, a minority of the aircraft type, sharing the maintenance regime, duty, era and technology
that determine the field quantity; the definition is in
[evidence-standards](../evidence-standards.md#what-a-class-is).

## Access limit, recorded so the next pass does not repeat it

`websearch` answered HTTP 402, "You have exceeded your credits limit", on 2026-11-30 at 13:35 UTC.
The Exa API was therefore unavailable. Sources were read by direct fetch: Wikipedia articles,
Qantas Newsroom, the Aircraft Commerce A320 guide (Issue 44, PDF extracted locally), the IATA
Maintenance Cost Data eXchange FY2024 report (PDF extracted locally), the *Flight* review of the BEA
1957-58 annual report (PDF extracted locally), and Airships.net. A search result is not evidence;
every figure below was read in the fetched page or PDF.

## The classes and their shares

`New/air/` holds 136 `.dat` files defining **230 object names** across `air/`, `air192/` and
`air256/`; the passenger, mail and freight variants of one airframe are separate objects, so the
share denominator is 230 objects, not 136 files. Each object was assigned by the matching rule in
the table: the object name is lowercased, hyphens and underscores are removed, and the resulting
string is searched for the listed fragments. The narrow-body jet was split into two era classes
because its members' cycle limits and check regimes differ: the Comet 1 is limited to about 1,000
flight cycles, while the A320 family's C-check structural tasks carry a 4,500-cycle parameter and
its heavy structural limit is 18,000 cycles
([wear-report-aircraft-cycles](wear-report-aircraft-cycles.md) §2). The split also keeps every class
below a quarter of the type.

| Class | Era | Duty and technology | Matching rule and members | Count | Share | Computed value |
|---|---|---|---|---|---:|---:|---|
| Piston airliner | 1934-1961 | 300 service days × 5.7 h = 1,710 h/yr; piston engines, 2-4 engines, unpressurised or early pressurised, short and medium haul | Fragments `dc2`, `dc3`, `dc4`, `c54`, `l049`, `ambassador`, `bristoltype170`, `viking`: DC-2, DC-3, DC-3A, DC-4, C-54, L-049, Ambassador, Bristol 170, Viking | 19 | 8.3% | 90.8 (84.8-94.0) |
| Large piston | 1946-1960 | 300 days × 9.3 h = 2,790 h/yr; four radial engines, pressurised, long haul | Fragments `dc6`, `dc7`, `l1049`, `l1649`, `boeing377`: DC-6/6B, DC-7/7C, L-1049C/G, L-1649, Boeing 377 | 17 | 7.4% | 87.6 (81.0-92.0) |
| Turboprop | 1950-2026 | 300 days × 8.0 h = 2,400 h/yr; 2-4 turboprops, short and medium haul | Fragments `viscount`, `fokkerf27`, `fokkerf50`, `baeatp`, `atr`, `vanguard`, `britannia`, `electral188` | 36 | 15.7% | 93.5 (89.9-95.9) |
| Narrow-body jet, first generation | 1952-1984 | 300 days × 7.5 h = 2,250 h/yr; turbojet or low-bypass turbofan, 2-4 engines | Fragments `comet`, `caravelle`, `convaircv`, `boeing727`, `trident`, `bac111`, `dc8` | 34 | 14.8% | 91.8 (87.3-94.9) |
| Narrow-body jet, modern | 1984-2026 | 355 days × 7.9 h = 2,804 h/yr; high-bypass turbofan, two or four engines, high daily utilisation | Fragments `airbusa3`, `boeing737`, `bae146`, `embraer`, `erj145` | 39 | 17.0% | 97.2 (92.0-97.8) |
| Wide-body jet | 1958-2026 | 320 days × 12 h = 3,840 h/yr; three or four engines or modern twins, long haul | Fragments `boeing707`, `boeing747`, `boeing787`, `tristar`, `vc10`, `concorde` | 36 | 15.7% | 92.7 (87.0-95.6) |
| Pre-1945 | 1910-1945 | 250 days × 3.6 h = 900 h/yr (assumed); fabric, wood and early metal; unpressurised except the Boeing 307 | Remaining names with `intro_year` before 1945: Handley Page O/400 and W8b, Junkers F13 and W34, Ford Trimotor, Lockheed Vega and Orion, Dragon Rapide, Lockheed 10 Electra, Boeing 247 and 307, Junkers Ju 52, D.H. Albatross, MailMonoPlane | 24 | 10.4% | UNAVAILABLE |
| Light | 1937-2026 | 220 days × 2.3 h = 500 h/yr (assumed); light twin or single, piston or turboprop | Fragments `beechcraft`, `aerocommander`, `otter`, `do228`, `metroliner`, `kingair` | 19 | 8.3% | UNAVAILABLE |
| Airship | 1909-1940 | 150 operating days × 12 h = 1,800 h/yr (operating season); rigid hydrogen airship, 3-5 engines | Names containing `zeppelin`: LZ 6, LZ 10 and mail, LZ 127 and mail, LZ 129 | 6 | 2.6% | UNAVAILABLE |

The narrow-body jet as a single type is 73 objects (31.7 per cent), which is over a quarter of the
type; the two era classes are 14.8 and 17.0 per cent. Every other class is under a quarter. No
class reaches half the type, so none is a type average. The regime evidence for each class is the
check ladder in §2 and the type limits in
[wear-report-aircraft-cycles](wear-report-aircraft-cycles.md).

## 1. Duty and utilisation

The field value is independent of the hours per service day only if downtime is charged in
service-day equivalents, so the duty sets the conversion of hour-based components but not the
percentage itself. The duties below are stated so the arithmetic can be repeated.

| Class | Service days | Hours per service day | Active hours a year | Evidence |
|---|---:|---:|---:|---|
| Piston airliner | 300 | 5.7 | 1,710 | BEA 1957-58: fleet average 1,731 h, Elizabethan 1,696 h, Viscount 701 2,383 h, Viscount 802 1,943 h `[LITERATURE:Flight, 29 August 1958, p.399]` |
| Large piston | 300 | 9.3 | 2,790 | No British utilisation figure read for the DC-6/7 or L-1649. The duty is an ESTIMATE scaled from long-haul operation; it changes the calendar figure, not the field percentage |
| Turboprop | 300 | 8.0 | 2,400 | Viscount 701 at 2,383 h a year is the measured anchor; the ATR duty is an ESTIMATE `[LITERATURE:https://www.ludovicomosca.com/wp-content/uploads/2017/10/BEA-1957-1958.pdf]` |
| Narrow-body jet, first generation | 300 | 7.5 | 2,250 | No measured annual-hours figure read. ESTIMATE |
| Narrow-body jet, modern | 355 | 7.9 | 2,804 | "Most A320s ... accumulate about 2,800 FH per year"; "355 days of actual operations, with an average of 10 days for downtime for base checks and other maintenance" `[LITERATURE:Aircraft Commerce Issue 44, p.18]` |
| Wide-body jet | 320 | 12.0 | 3,840 | IATA MCX FY2024 gives 9.06 hours a day across 28 airlines and 2,703 aircraft, mostly narrow-body; long-haul wide-bodies fly longer days. ESTIMATE |

## 2. Check intervals and durations

The applied maintenance programme is the one in [wear-proposals](wear-proposals.csv) and
[wear-report-aircraft-cycles](wear-report-aircraft-cycles.md): A check about every three months or
500 flight hours, C check every 18-24 months or 4,000-6,000 flight hours, D or heavy check every
6-9 years or 20,000-30,000 flight hours, with the durations in
[wear-report-overhaul-duration](wear-report-overhaul-duration.md) (C check about 21 days, D check
21-42 days).

| Event | Interval | Duration | Loss per aircraft-year | Evidence |
|---|---|---|---:|---|
| Line maintenance | weekly | about 12 hours a week | 0 scheduled days if done overnight; 26 days if charged as elapsed time | "Most aircraft would receive about 12 hours of line maintenance per week" `[LITERATURE:https://news.qantas.com/roo-tales/2016/the-a-c-and-d-of-aircraft-maintenance/]` |
| A check | 400-600 flight hours, 200-300 flights, 8-10 weeks or 100 days | 6-24 hours on a 737; minimum 10 hours; 50-70 man-hours | 0 days in normal operation; 0-1 day per check if it overruns the night | Qantas (6-24 h on a 737); Wikipedia, *Aircraft maintenance checks* (400-600 FH, 50-70 MH, minimum 10 h); A320 MPD 500 FH/100 days `[LITERATURE:https://en.wikipedia.org/wiki/Aircraft_maintenance_checks]` |
| B check | 6-8 months | 1-3 days; 160-180 man-hours | 0 on modern types, where B tasks are absorbed into successive A checks | Wikipedia, *Aircraft maintenance checks*; Qantas ("The B Check got absorbed into the others for more modern aircraft") |
| C check | 18-24 months, 4,000-6,000 flight hours or 20 months | 3 weeks (Qantas); 1-4 weeks (Wikipedia); 700 man-hours for a lighter A320 C check | 14 days at 21 days every 18 months; 4.7 days at 7 days every 18 months | Qantas; Wikipedia; Aircraft Commerce Issue 44, p.28 |
| D check | 6-10 years or 20,000-30,000 flight hours; 9 years for the A320 C8/D; 12 years for the 787 | 3-6 weeks (Qantas); 21-42 days (applied); six months to a year for a full D check (Wikipedia) | 7 days at 42 days every 6 years; 3.3 days at 30 days every 9 years | Qantas; [wear-report-overhaul-duration](wear-report-overhaul-duration.md) §2; Wikipedia |
| Engine shop visit | 4,500-20,000 engine flight cycles or 1,250-1,600 engine flight hours (Dart) | Shop turnaround not stated in any source read; the aircraft loses the removal and refit, not the shop visit, when a spare engine is pooled | 0.1-0.5 day for a modern jet; 4-7 days for a four-engine piston | [wear-report-aircraft-cycles](wear-report-aircraft-cycles.md) §4; BEA 1957-58 for Dart lives |

Two readings of the same ladder are in the sources. Qantas gives a C check of three weeks and a D
check of three to six weeks for an A330 and 737 fleet. Wikipedia gives a C check of one to four
weeks and a D check of six months to a year. The Aircraft Commerce A320 guide gives 700 man-hours
for a lighter C check, which is about five days for a crew of twenty working eight-hour days. The
applied programme's 21 days is therefore the middle of the range, not a universal duration: a
narrow-body A320 C check can be a week, a wide-body or classic C check three weeks, and a full
D check longer than six weeks. This spread is the largest single uncertainty in the budgets below.

## 3. Unscheduled defects, AOG time and hangar queues

No source read states AOG days per aircraft-year. The nearest quantity is **dispatch reliability**:
IATA's FY2024 sample of 28 airlines and 2,703 aircraft reports 98.86 per cent
`[LITERATURE:IATA MCX FY2024 Executive Report, p.1]`. Dispatch reliability is the share of
scheduled departures that leave within the airline's on-time window. It is not a time fraction: an
aircraft that is delayed for two hours counts against it, and an aircraft in a scheduled C check
does not, because no departure is scheduled. A 98.86 per cent dispatch reliability at five
departures a day and 355 days is about 20 delayed departures a year; the number of those that
become AOG days is not stated.

The A320 guide supplies the only total time budget read: 355 operating days and 10 days of
downtime for base checks and other maintenance. That 10 days is the anchor for the modern
narrow-body class. Its scheduled components are a C check of about 7 days every 18 months (4.7
days a year) and a D check of 30 days every 9 years (3.3 days a year), which leaves about 2 days a
year for unscheduled defects and AOG. The residual is arithmetic, not a separate observation.

For the older classes no total exists. The budgets charge 3-6 days a year for unscheduled defects
and AOG, with a range of 2-12. That component is an ESTIMATE at rung 5: the direction is that older
aircraft, piston engines and unpressurised structures had more unscheduled defects, and the size is
taken from the modern residual. It is the weakest component in every row and is named as such in
the CSV.

Waiting for a hangar slot is charged at zero in the point values. The sources describe operators
planning heavy checks years ahead and maintenance, repair and overhaul (MRO) capacity as a
constraint, but no source read gives a queue duration. The high values of the check-duration ranges
therefore stand in for queueing as well as works time; no separate queue term is added.

## 4. Computed availability

Each row is `availability = D ÷ (D + N)`, where `D` is service days a year and `N` is downtime in
service-day equivalents. In hours the same arithmetic is `active-service hours ÷ (active-service
hours + downtime hours)`, with `downtime hours = N × hours per service day`. The low and high
columns use the low and high component values. Calendar availability is `(365 − N) ÷ 365` and is
reported for comparison only; the `.dat` field takes the active-service value in the bold column.

| Class | D | Active hours | N low | N point | N high | Field low | **Field point** | Field high | Calendar point | Grade |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Piston airliner | 300 | 1,710 | 19.1 | 30.3 | 53.6 | 94.0 | **90.8** | 84.8 | 91.7 | ESTIMATE rung 4 |
| Large piston | 300 | 2,790 | 26.1 | 42.4 | 70.2 | 92.0 | **87.6** | 81.0 | 88.4 | ESTIMATE rung 4 |
| Turboprop | 300 | 2,400 | 13.0 | 20.7 | 33.9 | 95.9 | **93.5** | 89.9 | 94.3 | ESTIMATE rung 4 |
| Narrow-body jet, first generation | 300 | 2,250 | 16.2 | 26.9 | 43.8 | 94.9 | **91.8** | 87.3 | 92.6 | ESTIMATE rung 4 |
| Narrow-body jet, modern | 355 | 2,804 | 8.0 | 10.1 | 30.7 | 97.8 | **97.2** | 92.0 | 97.2 | DERIVED |
| Wide-body jet | 320 | 3,840 | 14.8 | 25.3 | 47.7 | 95.6 | **92.7** | 87.0 | 93.1 | ESTIMATE rung 4 |
| Pre-1945 | — | — | — | — | — | — | **UNAVAILABLE** | — | — | UNAVAILABLE |
| Light | — | — | — | — | — | — | **UNAVAILABLE** | — | — | UNAVAILABLE |
| Airship | — | — | — | — | — | — | **UNAVAILABLE** | — | — | UNAVAILABLE |

The components of each point value, in days a year:

| Class | Major or C check | D or structural check | Engine removals | Unscheduled and AOG | A and line | N point |
|---|---:|---:|---:|---:|---:|---:|
| Piston airliner | 21.0 | — | 4.3 | 5.0 | 0 | 30.3 |
| Large piston | 29.4 | — | 7.0 | 6.0 | 0 | 42.4 |
| Turboprop | 12.6 | 3.5 | 1.6 | 3.0 | 0 | 20.7 |
| Narrow-body jet, first generation | 14.0 | 7.0 | 0.9 | 5.0 | 0 | 26.9 |
| Narrow-body jet, modern | 4.67 | 3.33 | 0.1 | 2.0 | 0 | 10.1 |
| Wide-body jet | 14.0 | 7.0 | 0.3 | 4.0 | 0 | 25.3 |

Worked example, piston airliner: 300 service days at 5.7 hours is 1,710 active-service hours. The
major check is 1,700 flight hours, which at 1,710 hours a year falls once; 21 days. Eight engine
removals (four engines, 800-hour overhaul life) at half a day each is 4.3 days. Unscheduled
defects and AOG are 5 days. `N = 21 + 4.3 + 5 = 30.3` days, or 173 downtime hours at 5.7 hours a
day. `1,710 ÷ (1,710 + 173) = 90.8 per cent`.

Worked example, modern narrow-body: 355 service days at 7.9 hours is 2,804 active-service hours. The
C check is 7 days every 18 months (4.67 days a year), the D check 30 days every 9 years (3.33 days
a year), the engine removal 0.1 day, unscheduled 2 days. `N = 10.1` days, or 80 downtime hours.
`2,804 ÷ (2,804 + 80) = 97.2 per cent`. The Aircraft Commerce budget gives 355 operating days and 10
days of downtime, `355 ÷ 365 = 97.3 per cent`; the 0.1-point difference is the engine removal.

## 5. Why fleet availability and dispatch reliability are not this quantity

The withdrawn pass proposed 98 per cent for every aircraft on the strength of "Airbus A380 98.5"
([dat-pass-2026-11-30](dat-pass-2026-11-30.md#availability)). That figure is not this field.

- **A fleet "availability" percentage** is a manufacturer's or operator's statement about the
  operating fleet. The A380 figure has no stated denominator in time, and the source does not say
  whether parked or stored aircraft are counted; it is not
  `active service hours ÷ (active service hours + downtime hours)`. No A380 operates in this
  pakset, so the figure is also for a class that does not exist here.
- **Dispatch reliability** is the share of scheduled departures within an on-time window. IATA's
  98.86 per cent is a departure-based measure; Emirates' 97 per cent for the A380 is the same kind
  of figure. A dispatch-reliability percentage excludes scheduled checks by construction, because
  no departure is scheduled during a check. Converting it to availability requires the number of
  delayed departures that became AOG days, which no source read gives.
- **A spare ratio** is the number of aircraft held above the peak requirement divided by the fleet.
  It is a fleet-sizing margin, not a time integral: an airline with 10 per cent spare can still
  have each aircraft unserviceable for a third of the year.
- **A single-date count of aircraft AOG** is a stock, not a flow. It counts aircraft idle for want
  of a crew or a route as available.
- **A type average** is a value covering most of the aircraft type. The class table in this report
  exists to prevent one value being spread across classes with different regimes; the airship
  section shows why the 98 per cent figure is especially wrong for a lighter-than-air craft.

## 6. Airships

The pakset carries six airship objects in `New/air/air256`: `zeppelin-lz6` (1909), `zeppelin-lz10`
and `zeppelin-lz10-mail` (1911), `zeppelin-lz127` and `zeppelin-lz127-mail` (1928), and
`zeppelin-lz-129` (1936). They are 6 of 230 aircraft objects, 2.6 per cent. The checked-out files
carry `starting_availability=100` and `minimum_availability=100`, with
`overhaul_month_tenths=8` (0.8 month, 24.3 days) and `max_distance_between_overhauls=55197` km.
The withdrawn pass proposed 98 for aircraft; neither 100 nor 98 is an airship measurement.

An airship's downtime causes differ from an aeroplane's. It is hangared or moored, not parked on a
stand; it is walked in and out by a large ground crew; its lift depends on hydrogen in fabric gas
cells; its envelope absorbs water and loses gas; its engines are maintained in the hull or in
nacelles; and it cannot operate in the wind and weather that an aeroplane can. The operational
season is part of the duty, not a detail.

What the sources establish:

| Item | Evidence | Date |
|---|---|---|
| LZ 127 career | 590 flights, 17,177 hours, 1.7 million km, 1928-1937; 36 crew, 24 passengers; up to 300 people manhandled it into a hangar or secured it to a mooring mast | 1928-1937 `[LITERATURE:https://en.wikipedia.org/wiki/LZ_127_Graf_Zeppelin]` |
| LZ 127 seasons | Nine South America round trips in 1932, twelve in 1934, nineteen in 1935; 64 Brazil round trips in total; laid up in December 1931 for a complete overhaul | 1931-1937 `[LITERATURE:https://en.wikipedia.org/wiki/LZ_127_Graf_Zeppelin_operational_history]` |
| LZ 129 career | 63 flights; 17 Atlantic round trips in 1936 (ten to the United States, seven to Brazil), 308,323 km, 2,798 passengers; first flight 4 March 1936, destroyed 6 May 1937 | 1936-1937 `[LITERATURE:https://en.wikipedia.org/wiki/LZ_129_Hindenburg]` |
| LZ 129 hangar period | After the first South America round trip (nine days, 203 hours 32 minutes), "For the rest of April, *Hindenburg* remained at its hangar where the engines were overhauled and the lower fin and rudder received a final repair" | April 1936, same source |
| LZ 129 winter work | Over the winter of 1936-37 nine passenger cabins were added and the hull markings changed | 1936-37, same source |
| Gas cells and envelope | LZ 127's cotton envelope absorbed moisture in humid tropical air: at 90 per cent relative humidity the ship's weight rose by almost 1,800 kg. On the Hindenburg's return from South America in April 1936 the automatic valve for gas cell 3 stuck open; gas was transferred from other cells, and the crew thereafter used only the hand-operated valves for cells 2 and 3 | 1936 `[LITERATURE:https://en.wikipedia.org/wiki/LZ_127_Graf_Zeppelin]`; `[LITERATURE:https://en.wikipedia.org/wiki/LZ_129_Hindenburg]` |
| LZ 10 career | First flight 26 June 1911, in service 16 July 1911, 218 flights carrying 1,553 passengers; destroyed in a gale on 28 June 1912 when "The wind prevented it being put into its shed" and it broke loose | 1911-1912 `[LITERATURE:https://en.wikipedia.org/wiki/LZ_10_Schwaben]` |
| Weather limits | A planned landing at Helsinki was cancelled for strong winds (1930); a 35-degree crosswind gust damaged the Hindenburg's lower fin on 26 March 1936; the LZ 10 was lost because it could not be hangared | 1912-1936, sources above |

A component budget can be written, but not with a measured weather or gas-cell term. For the
operating season of 150 days at 12 hours, the components are: ground handling 2-4 hours per flight
(65 flights, 11-22 service days), weather losses 15-45 per cent of scheduled days (23-68 days),
gas-cell and envelope work 10-30 days, engine work 14-42 days (the Hindenburg's April 1936 period is
28 days), and unscheduled defects 5-20 days. The arithmetic gives 45-71 per cent, with a point near
57 per cent. That is an illustration of the size of the effect, not a value: the weather and
gas-cell terms are not sourced, and the season is a duty assumption. It shows that a 98 per cent
value overstates an airship's availability by 27 to 53 points.

The class is therefore `UNAVAILABLE`. The route to a value is the Zeppelin company's own records
(Luftschiffbau Zeppelin archive, Friedrichshafen, and the operating statistics of DELAG, the
Deutsche Luftschiffahrts-Aktiengesellschaft, and of its successor the Deutsche Zeppelin-Reederei,
DZR), the British airship records for R101 and R100 (Air Ministry AIR 2 and AIR 5 files at The
National Archives, and the Royal Airship Works at Cardington), and the Airship Heritage Trust's
fleet histories. A record of days in the hangar against days fit for flight, for
one airship over one season, would replace the illustration.

## 7. Recommended values

These are proposed values for `starting_availability` and `minimum_availability`. They are flat
levels: the engine returns `starting_availability` for the whole cycle when `minimum_availability`
is equal to it, and no source read gives a decay shape within the cycle. None is approved; the
ESTIMATE rows require user approval under [evidence-standards](../evidence-standards.md).

| Class | Era | Low | Point | High | Grade | Basis |
|---|---|---:|---:|---:|---|---|
| Piston airliner | 1934-1961 | 85 | 91 | 94 | ESTIMATE rung 4 | 1,710 active hours; 21-day major check at 1,700 h; 4.3 days engine removals; 5 days unscheduled |
| Large piston | 1946-1960 | 81 | 88 | 92 | ESTIMATE rung 4 | 2,790 active hours; 21-day check every 2,000 h; 7 days engine removals; 6 days unscheduled |
| Turboprop | 1950-2026 | 90 | 93 | 96 | ESTIMATE rung 4 | 2,400 active hours; 21-day C check every 4,000 h; 42-day structural check every 12 years; 1.6 days engines; 3 days unscheduled |
| Narrow-body jet, first generation | 1952-1984 | 87 | 92 | 95 | ESTIMATE rung 4 | 2,250 active hours; 21-day C check every 18 months; 42-day D check every 6 years; 5 days unscheduled |
| Narrow-body jet, modern | 1984-2026 | 92 | 97 | 98 | DERIVED | 355 operating days and 10 days of base-check and other maintenance downtime (Aircraft Commerce); 2,804 active hours |
| Wide-body jet | 1958-2026 | 87 | 93 | 96 | ESTIMATE rung 4 | 3,840 active hours; 21-day C check every 18 months; 42-day D check every 6 years; 4 days unscheduled |
| Pre-1945 | 1910-1945 | — | UNAVAILABLE | — | UNAVAILABLE | No check duration or unscheduled-defect figure read |
| Light | 1937-2026 | — | UNAVAILABLE | — | UNAVAILABLE | No check duration or unscheduled-defect figure read |
| Airship | 1909-1940 | — | UNAVAILABLE | — | UNAVAILABLE | No measured availability; the 98 per cent aeroplane value must be withdrawn. Route in §6 |

## 8. What would move each row

- **Piston airliner.** A BEA or BOAC engineering schedule giving the duration of check 4 and the
  monthly count of aircraft unserviceable. The check interval is measured; only the duration and
  the unscheduled rate are missing. A 30-day check lowers the value by 2.4 points to 88.4; a 14-day
  check raises it by 2.0 points to 92.8.
- **Large piston.** A BOAC engineering return for the DC-7 or L-1649, or a manufacturer's
  maintenance planning document. The engine removal term is larger here than for any other class;
  a spare-engine pool would cut it from 7 days to about 2.
- **Turboprop.** A BEA, British Air Ferries or Air UK engineering schedule for the Viscount, F27 or
  ATP, or the ATR maintenance planning document. The C-check duration is the largest term: 28 days
  instead of 21 lowers the value by 1.2 points.
- **Narrow-body jet, first generation.** A BEA or BOAC schedule for the Comet, Trident or
  One-Eleven, or a file from the CAA's British Civil Airworthiness Requirements (BCAR) D series.
  The Comet 1's 1,000-cycle limit is a member-specific constraint that the class value does not
  represent.
- **Narrow-body jet, modern.** An operator's AOG days per aircraft-year, and an Airbus or Boeing
  maintenance planning document (MPD) revision giving the achieved C-check duration. The value is
  already anchored by the Aircraft Commerce budget; the missing term is the split between scheduled
  and unscheduled downtime.
- **Wide-body jet.** A BOAC or British Airways 747 engineering return, or a Boeing maintenance
  planning document. The D-check duration is the largest term: the range 21-84 days moves the value
  from 95.6 to 87.0.
- **Pre-1945.** An Imperial Airways or British Airways predecessor's engineering schedule, or a
  CAA British Civil Airworthiness Requirements file for a type such as the Handley Page O/400 or the
  Junkers F13. No duration read.
- **Light.** A CAA light-aircraft maintenance schedule or a flying club's engineering return.
- **Airship.** A Zeppelin, DELAG, DZR, R101 or R100 record of days in the hangar against days fit
  for flight. The Airship Heritage Trust holds fleet histories; the Luftschiffbau Zeppelin archive
  holds the company's own statistics.

## 9. Open questions

1. **What is the unscheduled-defect and AOG rate per aircraft-year?** No source read gives it. It
   is 2 days for the modern narrow-body by residual arithmetic and 3-6 days for the older classes
   by estimate. Across the assumed ranges it moves the piston and large-piston values by about 2
   points and the modern value by about 1 point.
2. **Is 21 days the right C-check duration?** The applied programme says 21 days; the A320 guide's
   700 man-hours implies about 5 days; Qantas says three weeks for an A330. The choice moves the
   turboprop, first-generation and wide-body values by 1-3 points.
3. **Should the D check be in the availability field at all?** The engine charges a separate
   `overhaul_month_tenths` of 0.8 month (24.3 days) for the overhaul event. If that event is the D
   check and the availability field also counts it, the D check is charged twice. Excluding the D
   check would raise the wide-body value by about 1.9 points, the first-generation value by about
   2.0, the turboprop value by 1.1 and the modern narrow-body value by 0.9. The field definition in
   [evidence-standards](../evidence-standards.md) lists overhauls inside
   downtime, so this report includes them; the double count with `overhaul_month_tenths` is a
   question for the `.dat` pass.
4. **Are A checks a service-day loss?** This report treats an overnight A check as zero service
   days, with an overrun allowance in the range. If every A check costs a day, the modern
   narrow-body value falls from 97.2 to about 95.5.
5. **Is a spare engine pooled?** The engine shop-visit term assumes a spare engine, so the aircraft
   loses the removal and refit, not the 60-90 day shop visit. Without a pool, the term becomes tens
   of days a year for a four-engine aircraft.
6. **What is the airship operating season?** The North Atlantic season was about May to October;
   the South Atlantic service ran longer. The season sets the denominator and therefore the
   percentage, and no source states a standard season for the pakset's airships.
7. **Why does `New/air/` carry 100 per cent rather than the 98 per cent in the withdrawn pass?**
   The checked-out files carry 100; the withdrawn pass records 98 as applied. Neither is a
   measurement, and the discrepancy should be resolved before any value is written.
8. **The validation gate runs on a target file.** `New/ai/validate_evidence.py` and
   `dat_pass.py --require-evidence` are the rule-12 gate. This pass writes a research register, not
   a target file, so the gate was not run on it. The target file will be checked before any value is
   written.

## Rows added

[wear-aircraft-availability-rows.csv](wear-aircraft-availability-rows.csv) holds 38 rows: 19
`STATED`, 10 `DERIVED`, 5 `ESTIMATE` and 4 `UNAVAILABLE`. By quantity: 9
`availability_start_pct`, 7 `works_days`, 6 `overhaul_interval_years`, 6 `mean_annual_km`, 6
`trigger_basis`, 2 `routine_interval_months` and 2 `overhaul_interval_takeoffs`.

## Sources

- Aircraft Commerce, "A320 family maintenance analysis & budget", Issue 44, February/March 2006,
  pp. 18-31. https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/A320%20FAMILY/ISSUE%2044-A320%20MTCE.pdf
- Qantas Newsroom, "The A, C and D of aircraft maintenance", 2016.
  https://news.qantas.com/roo-tales/2016/the-a-c-and-d-of-aircraft-maintenance/
- Wikipedia, "Aircraft maintenance checks", revision of 12 November 2026, oldid 1385158333.
  https://en.wikipedia.org/wiki/Aircraft_maintenance_checks
- *Flight*, "B.E.A. 1957-1958", 29 August 1958, p. 399.
  https://www.ludovicomosca.com/wp-content/uploads/2017/10/BEA-1957-1958.pdf
- IATA, *Maintenance Cost Data eXchange (MCX) — Executive Report, FY2024 Data*, January 2026.
  https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/fy2024-mcx-report_public.pdf
- Wikipedia, "LZ 127 Graf Zeppelin", revision of 2026, oldid 1388598827.
  https://en.wikipedia.org/wiki/LZ_127_Graf_Zeppelin
- Wikipedia, "LZ 127 Graf Zeppelin operational history", revision of 2026, oldid 1388598840.
  https://en.wikipedia.org/wiki/LZ_127_Graf_Zeppelin_operational_history
- Wikipedia, "LZ 129 Hindenburg", revision of 2026, oldid 1383530463.
  https://en.wikipedia.org/wiki/LZ_129_Hindenburg
- Wikipedia, "LZ 10 Schwaben", revision of 2026, oldid 1383236001.
  https://en.wikipedia.org/wiki/LZ_10_Schwaben
- Aircraft Commerce Issues 38, 40, 49 and 70, as recorded in
  [wear-report-aircraft-cycles](wear-report-aircraft-cycles.md).
- [wear-report-overhaul-duration](wear-report-overhaul-duration.md) and
  [wear-report-ships-aircraft](wear-report-ships-aircraft.md), for the applied durations and the
  BEA check ladder.

**Theory-of-mind audit.** Performed on this report and the register. It found four faults, all
corrected before writing: "availability" was used in the manufacturer's fleet sense before the
field definition; the A-check treatment was stated as a number without saying that an overnight
check inside the non-flying window costs no service day; the class table gave counts without the
matching rule, so a reader could not reproduce them; and the airship section used "operating
season" before defining it. The audit also checked that every row's arithmetic can be reproduced
from the duty, the component table and the formula, and that every class names its share of the
230 aircraft objects.

**Superseded rows.** The single aircraft row in
[wear-rows-availability.csv](wear-rows-availability.csv) (Airbus A380 98.5, and the 97 per cent
dispatch-reliability row) is superseded for aircraft by
[wear-aircraft-availability-rows.csv](wear-aircraft-availability-rows.csv). That file has not been
edited, because this pass may not edit existing knowledge-base files.
