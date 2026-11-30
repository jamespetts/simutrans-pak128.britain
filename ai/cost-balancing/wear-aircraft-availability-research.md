---
status: draft
verified: New ex-15 working tree, 2026-11-30 (230 aircraft object names counted in `New/air/`);
  external sources read 2026-11-30; second pass 2026-11-30 (IATA *Aircraft Operational Availability*
  2nd edition read via text extraction; Exa HTTP 402 recorded)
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
check inside a service day of eight hours costs one service day. A **base check** is the routine
hangar check of systems and structure: the C check on a jet or turboprop, the BEA Check IV-type
dock check on a piston airliner. It recurs every 12-24 months and its downtime is routine
downtime, charged through the availability field. A **heavy check** is the deepest structural
check: the D check or the C8/D heavy event on a jet, and the twelve-year structural check on the
ATR family. It is the major works event that `overhaul_month_tenths` charges, so it is netted out
of the availability budget. (The first version of this report called the cycle-terminating check
the **major check** and treated the base check and the heavy check as one event; §10 splits them
under the user direction of 2026-11-30, and the labels in §2, §4, §7 and §8 that say "major" or
"Major or C check" are the first pass's.) **Flight hours (FH)** are hours in flight; **flight cycles (FC)** are flights, so one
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

*Superseded for the applied values by §10 (revision of 2026-11-30): the budgets below charge the
whole check ladder, including the heavy check, and the sensitivity figures in §8 use that first
pass's budget. The rows below are kept as the record of the first pass.*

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

*Superseded by §10 (revision of 2026-11-30), which rebuilds the budgets so that only the heavy
check is netted out and the base check stays in.*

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
3. **Should the D check be in the availability field at all?** Resolved 2026-11-30 by §10: the
   heavy check is the overhaul and is netted out of the availability budget; the base check
   (C check, BEA Check IV) is routine work and stays in. The engine charges the overhaul through
   `overhaul_month_tenths`, so the heavy check is charged once.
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

## 10. Revision of 2026-11-30: routine downtime only (second pass)

**Covers:** the revised class values in
[wear-aircraft-availability-rows.csv](wear-aircraft-availability-rows.csv). This section supersedes
the computed values of §4, the recommended values of §7 and the sensitivity figures in §8.

**Why.** The user direction of 2026-11-30 `[USER-DIRECTION:2026-11-30]`: "Re-research aircraft
because that's fundamentally implausible for aircraft. Overhauls represent *major* overhauls, not
routine work." The engine charges a scheduled overhaul through `overhaul_month_tenths`, and that
field carries a major works event. A base check (the C check, about every 12-24 months) is routine
work, so its downtime belongs in the availability field; only the heavy check (the D check, or the
equivalent heavy structural check) is the overhaul and is netted out of the budget. The pass that
netted the whole "Major or C check" column produced 97, 96, 97, 96, 98 and 97 across the six
classes: it removed the piston classes' annual base check from the budget entirely and flattened
every class into 96-98 per cent. The user has rejected that result.

### 10.1 What each class nets

| Class | Base check (stays in) | Heavy check (netted) | Netted, days a year |
|---|---|---|---:|
| Piston airliner | BEA Check IV-type dock check, 21 days every 1,700 FH (about 12 months) | none evidenced in any source read | 0 |
| Large piston | same ladder, 21 days every 2,000 FH (about 8.6 months) | none evidenced | 0 |
| Turboprop | C check, 21 days every 4,000 FH (about 20 months) | ATR-family structural check, 42 days every 12 years | 3.5 |
| Narrow-body jet, first generation | C check, 21 days every 18 months | D check, 42 days every 6 years | 7.0 |
| Narrow-body jet, modern | C check, 7 days every 18 months | C8/D heavy event, 30 days every 9 years | 3.33 |
| Wide-body jet | C check, 21 days every 18 months | D check, 42 days every 6 years | 7.0 |

The piston classes net nothing because no source read gives a heavy airframe visit on a multi-year
cycle for a 1930s-50s piston airliner. BEA's Check IV is "the major check, for which the aircraft
goes into the specially designed dock" (Major 1956), but at 1,700 flight hours (about one year at
the Elizabethan's measured 1,696 hours) and 2,000 flight hours (about 8.6 months at the class
duty), it recurs at base-check frequency and is routine work under the user direction. The
turboprop netting is evidenced for the ATR family only (zonal and structural checks at 2, 4, 8 and
12 years; C8 at about 34,700 flight cycles); for the Viscount-era members no heavy visit is
evidenced, and if none existed their value is the un-netted 93.5.

### 10.2 The budgets and the arithmetic

Every component is in service-day equivalents a year (the unit defined in Terms: one day
unavailable costs one scheduled service day). The field value is
`100 x active service hours / (active service hours + routine downtime hours)`, with
`downtime hours = N x hours per service day`; the service-day and hours forms give the same
percentage. The low and high cases take the low and high value of every routine component at once:
base-check duration 14, 21 or 28 days (Wikipedia "1 to 4 weeks"; Qantas three weeks), or 5, 7 or 14
days for the modern narrow-body (the Aircraft Commerce A320 guide's 700 man-hours is about five
days for a crew of twenty); engine removal 0.25, 0.5 or 1.0 day per removal; unscheduled defects
and AOG 2 days at the low and 12 at the high for the pre-modern classes (§3), and 1 and 5 for the
modern narrow-body, whose complete source budget caps the whole year's downtime at ten days.

| Class | Active service | Base check | Engines | Unscheduled | A and line | N routine | Value |
|---|---|---:|---:|---:|---:|---:|---:|
| Piston airliner | 300 d x 5.7 h = 1,710 h | 21.0 | 4.3 | 5.0 | 0 | 30.3 (172.7 h) | **90.8** |
| Large piston | 300 d x 9.3 h = 2,790 h | 29.3 | 7.0 | 6.0 | 0 | 42.3 (393.4 h) | **87.6** |
| Turboprop | 300 d x 8.0 h = 2,400 h | 12.6 | 1.6 | 3.0 | 0 | 17.2 (137.6 h) | **94.6** |
| Narrow-body jet, first generation | 300 d x 7.5 h = 2,250 h | 14.0 | 0.9 | 5.0 | 0 | 19.9 (149.3 h) | **93.8** |
| Narrow-body jet, modern | 355 d x 7.9 h = 2,804 h | 4.67 | 0.1 | 2.0 | 0 | 6.77 (53.5 h) | **98.1** |
| Wide-body jet | 320 d x 12 h = 3,840 h | 14.0 | 0.3 | 4.0 | 0 | 18.3 (219.6 h) | **94.6** |

Worked example, piston airliner: 300 service days at 5.7 hours is 1,710 active-service hours. The
base check is 21 days every 1,700 flight hours, which at 1,710 hours a year is 21.0 days a year.
Engine removals are 4 engines x 2.14 overhauls a year (800-hour lives) x 0.5 day = 4.3 days.
Unscheduled defects and AOG are 5 days; A and line checks are overnight and cost 0 service days.
`N = 21.0 + 4.3 + 5.0 = 30.3` days, or 172.7 downtime hours.
`1,710 / (1,710 + 172.7) = 90.8 per cent`. No heavy check is netted.

Worked example, modern narrow-body: the Aircraft Commerce A320 budget states 355 operating days and
10 days of downtime a year for base checks and other maintenance. The heavy check (C8/D at about
nine years, 30 days) is the overhaul and is netted: 30 / 9 = 3.33 days a year. Routine downtime is
`10 - 3.33 = 6.67` days by the stated total, or 6.77 by the components (C check 7 days every 18
months = 4.67, engine removal 0.1, unscheduled 2). `2,804 / (2,804 + 53.5) = 98.1 per cent`.
The 10-day total decomposes as 4.67 + 3.33 + 2.0, which is exactly consistent with the guide's own
check figures.

### 10.3 The proposed values

| Class | Low | Point | High | Grade | Method | Confidence | Anchor |
|---|---:|---:|---:|---|---|---|---|
| Piston airliner | 86.1 | 90.8 | 94.3 | ESTIMATE rung 4 | derived | low | mid-life (fleet averages at unstated age) |
| Large piston | 82.2 | 87.6 | 92.3 | ESTIMATE rung 4 | derived | low | mid-life (fleet averages at unstated age) |
| Turboprop | 90.4 | 94.6 | 96.4 | ESTIMATE rung 4 | derived | low | mid-life (fleet averages at unstated age) |
| Narrow-body jet, first generation | 90.2 | 93.8 | 96.2 | ESTIMATE rung 4 | derived | low | mid-life (fleet averages at unstated age) |
| Narrow-body jet, modern | 96.1 | 98.1 | 98.8 | DERIVED | derived | medium for the A320-family members; low for the 737, BAE 146 and Embraer members | mid-life (fleet averages at unstated age) |
| Wide-body jet | 91.1 | 94.6 | 96.5 | ESTIMATE rung 4 | derived | low | mid-life (fleet averages at unstated age) |
| Pre-1945, light, airship | — | UNAVAILABLE | — | UNAVAILABLE | — | — | — |

Method `derived` is the arithmetic route: each value is a budget computed with the stated
conversion `100 x active / (active + routine downtime)`. Grade `ESTIMATE` marks the rows whose
component durations are assumed (the evidence standard: a component budget with assumed durations
is an `ESTIMATE`, not a `DERIVED` value); only the modern narrow-body row is arithmetic on a stated
complete time budget. The within-cycle anchor is the cycle start and the pair is flat: no source
read gives a decay shape within the cycle, so `starting_availability` and `minimum_availability`
take the same value (the age question is in
[wear-aircraft-age-escalation](wear-aircraft-age-escalation.md)). Values are per cent to one
decimal place; the `.dat` pass rounds.

### 10.4 Are the revised values plausible for aircraft?

Yes. The revised set spans 87.6 to 98.1 and orders the classes as the evidence does: a modern
narrow-body flying 355 days a year with a seven-day C check every 18 months and no heavy check
inside the year is about 98 per cent available; a 1950s piston airliner carrying a 21-day dock
check every twelve months, four piston engines on 800-hour lives and five days of unscheduled
defects is about 91 per cent; the four-engined long-range piston types, with a 21-day check every
8.6 months and the largest engine-removal term of any class, are about 88 per cent. The implausible
result was the flattened 96-98 set: it deleted the older classes' routine check burden by netting a
check that recurs every 8-15 months.

A direct measure of the field quantity now exists and corroborates the modern value. IATA's
*Aircraft Operational Availability* (2nd edition, 2022), co-authored by IATA's Maintenance Cost
Technical Group with Airbus, Boeing, Embraer and nine airlines, defines **Technical Grounding (TG)**
as "the time an aircraft is on ground in a non-airworthy condition (no valid certificate release to
service) for technical reasons", covering planned and unplanned maintenance, and states availability
as `Total time - Unavailability time` in days per year per aircraft, convertible to per cent
`[LITERATURE:https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/aoa-2nded-2022.pdf
sections 2.1, 2.2]`. Its worked examples give **9 days of TG per aircraft-year over a 12-year
period** and 5 days of Unplanned Technical Grounding (§6.2.1, §6.2.3). The TG figure nets to
`9 - 3.33 = 5.67` routine days and 98.4 per cent for a modern type, against the Aircraft Commerce
budget's 10 days and 98.1 per cent: two independent industry sources agree within one day a year.
The document's own taxonomy separates Light maintenance (weekly and A checks), Base maintenance
("typically C-check event") and Heavy maintenance ("structure checks driven by the MPD"), which is
exactly the split the user direction applies: base in the availability field, heavy in
`overhaul_month_tenths` (§3.1.2).

The IATA figures are **not** applied as class values. The worked examples name no aircraft type,
operator or fleet age: they are a modern-fleet example, and the class rule in
[evidence-standards](../evidence-standards.md#what-a-class-is) forbids an untyped figure as a class
value. They are recorded in the register as corroboration. If the user prefers the IATA example as
the modern narrow-body's direct measure, the point becomes 98.4 instead of 98.1: a 0.3-point choice
between two stated industry budgets. For the pre-1945, light and airship classes nothing changes:
no source read measures their availability, and the aeroplane figures must not be carried across.

### 10.5 `max_takeoffs` and the overhaul fields (the second question)

If the overhaul event is the major check, then yes: `max_takeoffs` should carry the heavy
structural cycle limit, and the other overhaul fields must move with it. The checked-out files
today carry the C-check limbs: `airbus-a320.dat` has `max_takeoffs=4500`,
`max_months_between_overhauls=20`, `overhaul_month_tenths=8`
`[CODE New ex-15 working tree, 2026-11-30]`. The sources say:

| Family | C-check limb (routine event) | Heavy-check limb (overhaul event) | `max_takeoffs` under the major-check overhaul |
|---|---|---|---:|
| A320 family | 6,000 FH / 4,500 FC / 20 months | structural multiples 4,500 / 9,000 / 18,000 FC; C8/D at about 26,000 FH or 9 years; 144 months under Revision 28A | 18,000 |
| 737NG | 6,000 FH / 3,000 FC / 24 months | top structural group at 36,000 FC and 10 or 12 years | 36,000 |
| ATR 42/72 | 4,000 FH multiples (1C, 2C, 4C) | C8 at about 34,700 FC; all groups due at 36,000 FC; zonal checks at 2, 4, 8, 12 years | 36,000 |
| 737-200 | 3,000 FH (cycle terminating at C7) | D check at 20,000 FH; the 37,500-FC threshold is a supplemental structural inspection document trigger, not a D-check trigger | 0 (hour-driven) |
| 737 Classic | 4,500 FH / 4,000 FC / 15 months | C6/D at 85-90 months and 18,000-19,000 FH; no heavy cycle limit stated | 0 (no cycle trigger) |
| Comet 1 | — | about 1,000 FC pressurisation limit (C.A.P. 127) | 1,000 (unchanged) |

Sources: Aircraft Commerce Issue 44 pp.18-22 (A320), Issue 70 pp.12-15 (737NG), Issue 49 pp.12-13
(ATR), Issue 38 pp.11-13 (737-200), Issue 40 pp.14-15 (737 Classic), all as recorded in
[wear-report-aircraft-cycles](wear-report-aircraft-cycles.md) §2; C.A.P. 127 for the Comet 1 as
recorded in [research-pricing-report-40](research-pricing-report-40.md) §1.10.

Four consequences. (1) The fields move together: `max_months_between_overhauls` goes from the
C-check calendar limb (20 months on the A320) to the heavy limb (144 months), and
`max_distance_between_overhauls` from the C-check hour limb (6,000 FH) to the heavy limb (26,000
FH) at the class block speed. Moving `max_takeoffs` alone would leave the overhaul firing every 20
months. (2) `overhaul_month_tenths` carries the heavy-check duration (21-42 days; the IATA
collection template's sample "12Y check / Major" event is 12 days, suggesting the applied range may
be high for modern types, but that row is illustrative template data). (3) The C-check limbs become
the routine-maintenance event: `maintenance_interval_km` from 6,000 FH (or 4,500 FH on the 737
Classic), and the C-check time is already paid inside the availability value through
`vehicle_t::get_maintenance_duration()`, so nothing is double charged. (4) The advice in
[wear-report-aircraft-cycles](wear-report-aircraft-cycles.md) §7 that "the C check is the better
analogue" was written under the first pass's convention (overhaul = "the major or C check") and is
superseded by the user direction of 2026-11-30. **Applied 2026-11-30** by
`build_aircraft_overhaul_targets.py` / `wear-aircraft-overhaul-targets.csv`; the record is
[dat-pass-2026-11-30](dat-pass-2026-11-30.md).

### 10.6 The piston and Viscount-era members have no evidenced overhaul

Under the corrected mapping the piston classes' overhaul fields have no source. Their pakset
overhaul today is calibrated to Check IV (the applied fleet-wide interval converts a 1,700-hour
check to about 1.19m game km, per
[research-piston-turboprop-maintenance](research-piston-turboprop-maintenance.md)), and the
checked-out files charge `overhaul_month_tenths=8` (0.8 game month, 24.3 days) on that interval. If
that calibration stays while the availability budget charges Check IV as routine, the check is
charged twice: about 16-21 days a year, far above the sub-one-point double counts recorded in
[evidence-standards](../evidence-standards.md). The options are: (a) find the heavy airframe visit
that followed Check IV on the piston types and calibrate the overhaul fields to it; (b) set
`overhaul_month_tenths=0` for those classes until (a) is found, so the availability value carries
the whole routine burden; or (c) net Check IV and accept the 97.0 and 95.9 values, which the user
has rejected. Route for (a): BEA and BOAC engineering schedules in the British Airways archive, or
CAA British Civil Airworthiness Requirements D-series files at The National Archives (the route
named in [negative-findings](negative-findings.md) and
[archive-visit-kew](archive-visit-kew.md)). The same question applies to the Viscount, Vanguard and
Britannia members of the turboprop class.

### 10.7 Class shares

Recount 2026-11-30: `New/air/` contains exactly 230 `name=` lines across the air, air192 and air256
folders, matching the class table above. The largest class is the modern narrow-body jet at 39
objects (17.0 per cent); the widest combined type, the two narrow-body era classes, is 73 objects
(31.7 per cent). No class reaches half of the type, so none is a type average
([CODE New ex-15 working tree, 2026-11-30]).

### 10.8 Access record and negative findings for this pass

`websearch` returned HTTP 402, "You have exceeded your credits limit", at 2026-11-30 19:52 UTC, so
the Exa API was unavailable for discovery. The DuckDuckGo HTML endpoint answered but returned no
results for two broad queries. The in-app browser's DuckDuckGo search then located IATA's
*Aircraft Operational Availability*; `webfetch` cannot parse PDFs (recorded failure), so the
document was read through the r.jina.ai text-extraction reader, the same class of reader the
earlier passes used. Every figure quoted above was read in the extracted text, with the printed
page numbers from the PDF's own page footers. Negative findings: no source read in any pass gives
class-level availability for piston, turboprop, first-generation jet or airship types; no source
gives a piston-era heavy airframe-visit interval or duration; and the IATA worked examples name no
aircraft type, so no direct measure replaces the component budgets for any class.

### 10.9 Dependent documents (for the parent pass)

- [wear-availability-synthesis](wear-availability-synthesis.md) records "Aircraft (range
  87.6-97.2)" and interpolates pre-1945 at 88 and light at 92 between the first-pass class points.
  The revised range is 87.6-98.1 and an interpolated row moves with its anchors: light, between the
  piston airliner 90.8 and the turboprop 94.6, moves up by about one point; pre-1945, between the
  large piston 87.6 and the piston airliner 90.8, is unchanged; the airship estimate is unchanged.
- The convention table in [evidence-standards](../evidence-standards.md) nets "the major or C
  check" for Aircraft; under this revision the netted component is the heavy check, report column
  `D or structural check`. That file is outside this pass's write scope.
- [wear-availability-targets](wear-availability-targets.csv) carries the first-pass values (91
  piston, 94 turboprop, 97 modern narrow-body) with "less the 0.0 works overhaul" in the basis, and
  its class counts differ from the class table above (37 turboprop objects at 16.1 per cent against
  36 at 15.7). Both the values and the counts need regenerating from §10.3 and the class table.
- The checked-out `.dat` files carry `starting_availability=97` on the A320 family
  `[CODE New ex-15 working tree, 2026-11-30]`, the first-pass un-netted value.

**Theory-of-mind audit (this section).** Performed on §10. It found and corrected: "routine" used
before the base-check and heavy-check definitions were added to Terms; the netted column named
without saying why the piston classes net nothing; the IATA example figures quoted without the
warning that the examples name no type; and the `max_takeoffs` table given without the linked-field
consequence. Every value in §10.2 and §10.3 is reproducible from the components, the duty and the
formula stated in §10.2.

## Rows added

[wear-aircraft-availability-rows.csv](wear-aircraft-availability-rows.csv) holds 41 rows: 22
`STATED`, 10 `DERIVED`, 5 `ESTIMATE` and 4 `UNAVAILABLE`. By quantity: 9
`availability_start_pct`, 9 `works_days`, 6 `overhaul_interval_years`, 6 `mean_annual_km`, 6
`trigger_basis`, 2 `routine_interval_months`, 2 `overhaul_interval_takeoffs` and 1
`event_sequence`. The six class rows carry the second-pass routine-downtime values of §10.3; the
three rows added by the second pass are the IATA Technical Grounding and Unplanned Technical
Grounding worked examples and the IATA maintenance taxonomy.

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
- IATA, *Aircraft Operational Availability*, 2nd Edition, November 2022 (definitions of Aircraft
  Operating Time, Technical Grounding and Operational Technical Grounding; the 9-day Technical
  Grounding and 5-day Unplanned Technical Grounding worked examples; the Light/Base/Heavy
  maintenance taxonomy). Read 2026-11-30 through the r.jina.ai text-extraction reader.
  https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/aoa-2nded-2022.pdf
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
