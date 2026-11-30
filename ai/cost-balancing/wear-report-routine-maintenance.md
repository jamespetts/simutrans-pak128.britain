---
status: draft
verified: sources read 2026-11-29 (DVSA guide 2025; IACS UR Z7 2022; report 40 sections 1.7-1.9)
---
# Routine maintenance intervals: the examination ladder beneath the overhaul

**Area:** `routine-maintenance`. **Compiled:** 2026-11-29. **Evidence register:**
[wear-rows-routine-maintenance.csv](wear-rows-routine-maintenance.csv), 30 rows.

**Covers:** the periodic examination and inspection ladders that sat below the works overhaul, class
by class, and which rung of each ladder the engine's routine-maintenance field should represent.

**Terms.** *Routine maintenance* is the ordinary depot work a vehicle needs between overhauls. In the
engine it is the event set by `maintenance_interval_km`, or by the global
`maintenance_interval_months` (12 months) when that field is zero; the vehicle then returns to a
depot at its next scheduled visit `[CODE New/config/simuconf.tab]`. An *examination ladder* is
the ordered set of inspections an operator applied, from a daily check up to the works overhaul. A
*depot-level examination* is one that takes the vehicle out of service and has it attended at a
shed, depot or hangar, as distinct from a check the crew performs in traffic.

## The questions

The pass was asked for examination intervals by class and era across all vehicle types; the full
ladder rung by rung; which rung best matches the engine's one routine event; whether the interval
varied with class, duty or era; and the sequence, so that the single field can be chosen explicitly.

## Method and its limits

The workspace's built-in web search returned no results for every query tried, so sources were
located through DuckDuckGo's HTML endpoint and fetched directly; PDFs were extracted locally. Three
sources were read in full: the DVSA *Guide to maintaining roadworthiness*
(updated 28 April 2025) `[LITERATURE:https://www.gov.uk/government/publications/guide-to-maintaining-roadworthiness]`,
IACS Unified Requirement Z7 Rev.29 (2022)
`[LITERATURE:https://www.classnk.or.jp/hp/pdf/info_service/iacs_ur_and_ui/ur_z7_rev.29_may_2022ul.pdf]`
and a 1927 Swindon Engineering Society paper on GWR boiler washing
`[LITERATURE:http://www.kesr-mic.org.uk/resources/Locomotive+Boiler+Washing.pdf]`. The aircraft
ladder rests on a secondary compilation of type data; the British rail ladders are transcribed from
[research pricing report 40](research-pricing-report-40.md) sections 1.7-1.9. An attempt to re-read
the 1996 Hansard passage behind the rail figures did not recover its exact wording, so those rows are
recorded at research-record level and say so.

## Findings

### 1. No class had an interval; every class had a ladder

Steam locomotives ran five or more rungs: a daily ashpit inspection, a weekly boiler wash and stay
examination, a monthly firebox and shed examination (with the GWR adding four-monthly and eight-monthly
divisional examinations), mileage examinations at about 4,500 miles for tyres and axles and 20,000
miles for bogies, springs and slide valves, and then the works repairs. Diesel locomotives ran the
A-F ladder — A, B, C, D, E and F examinations at increasing intervals — recorded at Cardiff Canton in
1991 as 55, 275, 825, 1,650, 4,950 and 9,900 TOPS hours for a Class 47, where a TOPS hour is a
recorded unit of locomotive operating time `[LITERATURE:report 40 section 1.7]`. Electric locomotives
ran a purely time-based ladder of 14, 42, 84 and 168 days plus an annual examination. First-generation
diesel multiple units ran 14-day, 42-day and 84-day examinations below two-yearly works visits.
Carriages ran 3-4 day, 1, 3, 6 and 12-month examinations. Road vehicles run a daily walkaround check,
a periodic safety inspection and an annual test. Ships run annual, intermediate and special surveys.
Aircraft run A, B, C and D checks.

### 2. The bottom rung is not a depot event

The daily check is a crew task done in service: the DVSA requires a walkaround before use and at
least once in every 24 hours, with no workshop involved
`[LITERATURE:https://www.gov.uk/government/publications/guide-to-maintaining-roadworthiness/guide-to-maintaining-roadworthiness-commercial-goods-and-passenger-carrying-vehicles]`.
The steam ashpit inspection took fifteen minutes at the shed between turns; the carriage 3-4 day
examination was a siding cleaning and preparation check. None of these is the engine's event, which
removes the vehicle to a depot.

### 3. The first depot-level examination by class

| Class | Depot-level rung | Period | Source |
|---|---|---|---|
| Steam locomotive | monthly shed examination | 1 month | report 40 §1.8 |
| Diesel locomotive | A examination, 120 hours in traffic | 10-14 days | Hansard 1996 via report 40 §1.7 |
| Electric locomotive | 14-day examination | 14 days | TRB SR180 via report 40 §1.7 |
| Multiple unit, first generation | 14-day maintenance | 14 days | Hornsey via report 40 §1.7 |
| Multiple unit, modern | 10-day interval examination | 10 days | IET via report 40 §1.7 |
| Carriage | 1-month examination | 1 month | Hansard 1996 via report 40 §1.7 |
| Wagon | annual light works visit | 12.7 months | NER 1892, computed |
| Bus | safety inspection | 6 weeks | DVSA 2025 |
| Coach, lorry | safety inspection | 6-10 weeks | DVSA 2025 |
| Van | safety inspection | 10-13 weeks | DVSA 2025 |
| Ship | annual survey | 12 months | IACS UR Z7 |
| Aircraft | A check | about 3 months | type data compilation |

The rung is consistent for powered rail vehicles: a fortnight to a month. Road vehicles sit at six
weeks to three months; ships at a year.

### 4. Duty drove the interval more than era did

The DVSA band runs from 4 weeks for arduous constant-load work to 13 weeks for light work, with 6
weeks the minimum for a vehicle 12 years or older: one standard, four intervals, set by duty. Steam
examination frequency followed boiler water: at Radyr the boiler was washed every seven days and the
water changed every third day when the river was low. Diesel intervals lengthened within one class:
the 1977 TRB schedule ran 55/275/825/2,500/5,000 hours, while the 1991 Canton ladder ran
55/275/825/1,650/4,950/9,900, adding a rung. Aircraft A-check limits are set per type and have
been extended by manufacturers over time. Era is therefore a weak predictor; class and duty are
strong.

### 5. The annual rung was a heavier event, not the ordinary one

Where a ladder existed, the annual rung sat near the top: the carriage 12-month examination was the
last before the two-yearly coded overhaul, and the ship annual survey is a classification surveyor's
attendance. The aircraft ladder has no annual rung; its equivalent is the C check at 18-36 months, a
hangar visit of one to four weeks. Setting a routine event at 12 months therefore collapses the
ordinary visit into the annual examination.

## Recommended mapping

**The engine's routine event should represent the first depot-level periodic examination** — the
steam monthly shed examination, the diesel A examination, the electric and first-generation multiple
unit 14-day examination, the carriage 1-month examination, the road safety inspection, the ship
annual survey and the aircraft A check. It should not represent the daily or pre-departure check,
which involves no depot, nor the annual or heavy rung, which is closer to the overhaul.

Consequences for the fields:

- **The global 12 months is the annual rung, not the ordinary one.** It matches ships, wagons and
  the carriage annual examination; for every other class it understates examination frequency by
  a factor of four to twenty-six. A single global value of about 3 months would be the central value
  across classes, but it would still compress the road fleet's six weeks and the steam month into
  one event.
- **The per-class expression is `maintenance_interval_km` = k × months ÷ 12**, where k is the
  class's mean annual distance in [mean-annual-distance](../vehicle-cost/mean-annual-distance.md).
  A monthly examination is k/12; a fortnightly one is k/24. This is the only per-vehicle field the
  engine offers and it avoids leaving the whole fleet on one rung.
- **`extended_maintenance_interval_months` = 18 is a grace period, not a historical rung.** No
  source describes an operator tolerating half as long again before returning a vehicle; it should
  be treated as an engine convenience.
- **The gameplay cost is real**: a fortnightly depot visit is expensive in time and double-counts
  the downtime that availability already models. If the pakset prefers one rare event, 12 months is
  defensible as an explicit abstraction that folds the intermediate examinations into the annual
  one, with the daily, weekly and monthly rungs then unrepresented.

## What remains unavailable

1. **A primary British Rail examination schedule.** The 1996 Hansard answer, the Cardiff Canton
   depot paper and TRB SR180 are the sources behind the rail ladders, but none was read at first
   hand in this pass. Route: the Commons Hansard volume for 11 March 1996; the L&CI archive copy of
   the Canton paper.
2. **Tramcars.** No examination interval was found at all: the LRSSB reference library is advisory
   and carries no vehicle interval, and reports 47 and 49 found no measured tramcar repair figure
   after 1949-50. Route: municipal tramways committee minutes and depot records (Glasgow, Sheffield,
   Blackpool, Leeds), not the web.
3. **Pre-1968 road vehicle schedules.** The DVSA standard is a 2014-2025 operator-licensing
   document. Route: a bus company's or municipal transport department's maintenance schedule from
   the 1920s-1960s.
4. **Aircraft primary data.** The intervals come from a secondary compilation. Route: the Airbus,
   Boeing or ATR Maintenance Planning Document for each type.

## Sources

- DVSA, *Guide to maintaining roadworthiness: commercial goods and passenger carrying vehicles*,
  updated 28 April 2025.
- IACS, *Unified Requirement Z7 Rev.29, Hull classification surveys*, May 2022.
- W. H. Pearce, *Locomotive boiler washing*, Swindon Engineering Society Transactions 1927-28,
  no. 160.
- [Research pricing report 40](research-pricing-report-40.md) sections 1.7-1.9, which transcribes
  Hansard 11 March 1996, TRB report SR180, the Cardiff Canton depot paper of 5 February 1991, the
  Hornsey depot regime, and *Round the Works of our Great Railways* (1893).
- *Aircraft maintenance checks*, type comparison table
  `[LITERATURE:https://en.wikipedia.org/wiki/Aircraft_maintenance_checks]`.
