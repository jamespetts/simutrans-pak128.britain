---
status: draft
verified: New ex-15 @ 32ccc184d, 2026-11-30 (external sources read this date; no `.dat` value asserted)
---
# Road vehicle availability: calendar-time and active-service budgets

**Covers:** `New/ai/cost-balancing/wear-road-availability-research.md` and
`New/ai/cost-balancing/wear-road-availability-rows.csv`. This report supplies the evidence for
`starting_availability` and `minimum_availability` on the road classes (bus, coach, lorry, van,
trailer and horse-drawn cart). The engine fields are defined in
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls); the research
questions are set in [wear-research-brief](wear-research-brief.md); maintenance intervals and
works durations already collected for road vehicles are in
[wear-rows-road-tram.csv](wear-rows-road-tram.csv) and
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md#road-vehicles-buses-coaches-lorries-and-vans).

## Terms

**Availability** (the quantity the `.dat` field holds) is the share of a vehicle's *active service
time* for which it is fit for revenue traffic. **Active service time** is the time the vehicle is
scheduled to be in revenue service. It excludes depot storage, layover, maintenance and overhaul.
**Downtime** is every period in which the vehicle cannot be used for revenue traffic: scheduled
examinations, daily preparation and disposal, overhauls, unscheduled repairs, and waiting for
spares or for a workshop place.

**Calendar availability** is the share of the 8,760 hours of a year for which the vehicle is fit.
It uses the whole year as the denominator and therefore counts layover and depot storage as
available time.

**Duty** is the set of numbers that fixes active service time: the days worked a year, the hours
per service day, and the distance a year. A **service day** is one day of scheduled revenue work.
A **service-day equivalent** is the unit in which downtime is charged to the field value: one day
off the road costs one service day, and one hour of preparation inside a service day costs
1 ÷ (hours per service day) of a service day.

**Spare ratio** is the number of vehicles held above the peak requirement divided by the fleet. A
**works ceiling** is 100 × (1 − works time ÷ interval), the highest availability obtainable if
scheduled workshop time were the only cause of unavailability. A **fleet average** is a whole
class over a whole period, with no position inside the maintenance cycle. A **rung** is a level of
the estimation protocol in
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md#estimation-protocol-used-when-no-measured-split-exists),
from 1 (measured split for the class) to 5 (analogical prior).

## The engine's denominator, and the two percentages

The field is consumed by `vehicle_t::get_maintenance_duration()`, quoted for this pass from
`C:\Users\James E. Petts\Documents\Development\Simutrans\simutrans-extended-sources\vehicle\vehicle.cc`:

```
return ((sint64)active_service_time * (sint64)(100 - availability)) / 100ll;
```

`active_service_time` excludes depot storage, layover, maintenance and overhaul, so the engine
measures availability against service time, not against the calendar. The two figures for one
vehicle are therefore different, and the difference is layover:

```
field    = active_service_hours / (active_service_hours + downtime_hours)
calendar = (8760 - downtime_hours) / 8760
```

A worked example fixes the scale. A bus with 320 service days of 8.5 hours has 2,720 active
service hours. If it is off the road 16.9 days (406 hours) it has a field value of
2,720 ÷ (2,720 + 406) = 87.0 per cent **if the 406 hours are charged as elapsed hours**, but
320 ÷ (320 + 16.9) = 95.0 per cent if each off-road day is charged as one lost service day. The
elapsed-hours reading is rejected here: a day off the road removes one service day, not twenty-four
service hours, and charging elapsed hours against service hours double-counts the fifteen and a half
hours a day the vehicle would not have worked. The same bus shows the size of the error: 87.0 against 95.0.
Every field value in this report therefore charges downtime in service-day equivalents, and the
elapsed-hours variant is recorded in the row notes where it was computed.

The conversion rules used throughout:

1. **Days off per vehicle-year, stated directly:** `D = days off`, field `= worked ÷ (worked + D)`.
2. **Fraction of a fleet off the road at a random date:** `D = fraction × 365`. This is exact in
   steady state: the share of a fleet in downtime at a random instant equals the share of
   fleet-time spent in downtime, which is the average downtime per vehicle.
3. **Interval and duration:** `D = 365 ÷ interval_days × duration_days`.
4. **Preparation inside a service day:** `D += (prep_hours ÷ hours_per_day) × worked`.

## Why a spare ratio is not availability

A spare ratio answers a fleet-sizing question: how many vehicles must be owned so that the peak
requirement can be met while some are out of service. It is a ratio of vehicles at one design hour.
Availability is a time integral: the share of the year, or of service time, for which one vehicle
is fit. The two are not interchangeable, and neither bounds the other in general.

- A fleet holding 10 per cent spare can still have each vehicle off the road a third of the year,
  provided the spare is deployed at the peak. Nothing in the ratio records how long the spare
  itself is serviceable.
- A fleet holding no spare can have high availability, because availability is a property of the
  vehicle, not of the margin.
- The two coincide only when the spare exists solely to cover the same downtime and is sized
  exactly to it. No source read here shows that condition, and the PD2/PD3 source does not state
  the basis of its 10 per cent at all.

Sources rejected for this reason, and recorded as `UNAVAILABLE` in the register:

| Source | Figure | Why rejected |
|---|---|---|
| SELNEC company history, quoted in [report 22](research-pricing-report-22.md) §4 | PD2/PD3 spare ratio "10% or less" | A spare ratio. No count of vehicles off the road, no duration, no duty. |
| The same source | Atlantean spare ratios 20-25 per cent | A spare ratio. The text attributes it to reliability, but the number is a fleet margin. |
| Previous pass: bus, coach and lorry rows in `wear-rows-availability.csv`; van and trailer rows in `wear-proposals.csv` | 90 per cent for five classes | The coach, lorry, van and trailer figures were copies of the bus spare-ratio figure. Copying one class's number to another is not evidence for the second class. |

Also rejected, though not spare ratios: manufacturer guarantees and dispatch reliability (they
measure contracted or per-flight performance, not time fit); single-date counts of vehicles "under
repair" presented as total availability (they cover one cause of downtime, so they bound the total
from one side only). The bus, coach and lorry rows in
[wear-rows-availability.csv](wear-rows-availability.csv) are superseded for road classes by
[wear-road-availability-rows.csv](wear-road-availability-rows.csv); neither existing file was
edited, because this pass may not edit existing knowledge-base files.

## Class table

The population is every vehicle object in `New/bus` that is not a horse: 682 objects, of which 343
carry passengers and 339 carry goods. The count is of `.dat` objects, not files: one file may hold
several objects, as `austin-maestro-van.dat` does. The 21 `road-horse-*` objects are the bio class
and are excluded.

A class is a group sharing the maintenance regime, duty, era and technology. **Share** is the
class count divided by its duty type: 343 passenger vehicles for bus, coach, trolleybus and
horse-drawn passenger classes; 339 goods vehicles for lorry, van, trailer, cart and steam classes.
The traction-type share is given in the checks below where a class uses one traction type.

### Passenger classes (343 objects)

| Class | Era | Duty and technology | Members or matching rule | Count | Share | Value |
|---|---|---|---:|---:|---|---|
| London-type diesel bus | 1947-1986 | Stage carriage; diesel; London Transport primary livery and the Aldenham overhaul regime | `liverytype[0]` begins `LT` or `London`; `engine_type=diesel`; `freight=Passagiere`; name not containing "coach"; intro 1947-1986 | 28 | 8.2% | 89 ESTIMATE |
| London-type diesel bus, pre-war | 1933-1946 | The same regime before the RT | The same rule, intro 1933-1946 | 9 | 2.6% | UNAVAILABLE |
| Provincial diesel double-deck bus | 1945-1986 | Stage carriage; diesel; company, municipal and BET fleets | Not London livery; diesel; `is_tall=1`; intro 1945-1986 | 24 | 7.0% | UNAVAILABLE |
| Provincial diesel single-deck bus | 1945-1986 | Stage carriage and express; diesel | Not London livery; diesel; `is_tall` not 1; intro 1945-1986 | 38 | 11.1% | UNAVAILABLE |
| Early petrol double-deck bus | 1901-1944 | Stage carriage; petrol; separate chassis and body | Petrol; `is_tall=1`; intro before 1945 | 34 | 9.9% | UNAVAILABLE |
| Early petrol single-deck bus | 1901-1944 | Stage carriage; petrol | Petrol; `is_tall` not 1; intro before 1945 | 54 | 15.7% | UNAVAILABLE |
| Modern double-deck bus | 1987-2026 | Stage carriage; diesel and battery; low-floor, deregulated era | Intro 1987 or later; `is_tall=1`; not coach | 13 | 3.8% | UNAVAILABLE |
| Modern single-deck bus | 1987-2026 | Stage carriage and midibus; diesel and battery | Intro 1987 or later; `is_tall` not 1; not coach | 41 | 12.0% | UNAVAILABLE |
| Coach | 1750-2026 | Express, touring and excursion; every traction | `freight=Passagiere` and name containing "coach" | 31 | 9.0% | UNAVAILABLE |
| Trolleybus | 1911-1978 | Electric stage carriage | `engine_type=electric`; passenger | 64 | 18.7% | UNAVAILABLE |
| Horse-drawn passenger | 1750-1900 | Stage coach, omnibus and cab | Passenger; no `engine_type` | 7 | 2.0% | UNAVAILABLE |

### Goods classes (339 objects)

| Class | Era | Duty and technology | Members or matching rule | Count | Share | Value |
|---|---|---|---:|---:|---|---|
| BRS-type rigid lorry | 1945-1960 | Nationalised trunk haulage; rigid; petrol and diesel | Goods; engine fitted; not van, articulated unit or trailer; intro 1945-1960 | 20 | 5.9% | 87 ESTIMATE |
| Rigid lorry, pre-1945 | 1900-1944 | Own-account and for-hire haulage; petrol and steam | The same rule, intro before 1945 | 29 | 8.6% | 94 ESTIMATE (rung 5) |
| Rigid lorry, 1961-2026 | 1961-2026 | Haulage and distribution; diesel | The same rule, intro after 1960 | 42 | 12.4% | UNAVAILABLE |
| Articulated lorry | 1924-2026 | Trunk and heavy haulage; tractor unit with semi-trailer | Goods; engine fitted; no `freight`; name matching artic, tractor, Crusader, Handyman, Highwayman or Roadtrain | 10 | 2.9% | UNAVAILABLE |
| Van | 1900-2026 | Light delivery and service; petrol, diesel and steam | Goods; name matching the van list (Transit, Sherpa, Maestro, Morris Minor and Marina, J4, LD, Escort, 15-cwt and 30-cwt) | 56 | 16.5% | UNAVAILABLE |
| Motor trailer | 1857-1987 | Unpowered haulage trailer and semi-trailer | No `engine_type`; name matching trailer, artic, Amazon or Eagle | 65 | 19.2% | UNAVAILABLE |
| Horse-drawn cart | 1700-1883 | Cart, wagon and parcel coach | No `engine_type`; name matching cart or wagon, plus `ParcelCoach` | 14 | 4.1% | UNAVAILABLE |
| Steam road wagon | 1857-1933 | Steam haulage | `engine_type=steam` | 103 | 30.4% | UNAVAILABLE |

### Checks against the type-average rule

- No class exceeds half of its duty type; the largest is the steam road wagon at 30.4 per cent of
  goods vehicles, and no value is offered for it.
- One class exceeds a quarter of its duty type: **Steam road wagon** at 30.4 per cent of goods
  vehicles. It is a single technology over one era, 1857-1933, and is 97 per cent of the steam
  traction type, so it is a type in its own right and carries no class value.
- Two classes exceed a quarter of their **traction type**. **Early petrol single-deck bus** is 54 of
  172 petrol road vehicles, 31.4 per cent; all 54 are petrol stage carriages of 1901-1944 with the
  same daily-preparation and annual-overhaul regime, and no value is offered. **Steam road wagon**
  is 103 of 106 steam road vehicles, 97 per cent, the whole type.
- **Trolleybus** is 64 of 64 electric road vehicles, the whole traction type. It is a type, not a
  class, and carries no value.
- The classes with values are minorities: the London-type diesel bus is 8.2 per cent of
  passenger vehicles and 11.4 per cent of diesel road vehicles; the BRS-type rigid lorry is 5.9 per
  cent of goods vehicles and 8.1 per cent of diesel road vehicles; the pre-1945 rigid lorry is 8.6
  per cent of goods vehicles.

## Evidence by class

Duties used for the conversion, each stated so the arithmetic can be repeated. The bus duty is
chosen to reproduce the reference duty of 55,000 km a year for buses and coaches in
[mean-annual-distance](../vehicle-cost/mean-annual-distance.md): 320 days × 8.5 hours at 20.2 km/h.

| Class | Days worked | Hours per day | Active hours | Distance a year |
|---|---:|---:|---:|---:|
| Bus | 320 | 8.5 | 2,720 | 55,000 km at 20.2 km/h |
| Lorry | 300 | 8 | 2,400 | 120,000 km at 50 km/h |
| Van | 250 | 4 | 1,000 | 19,400 km at 19.4 km/h |
| Coach, trailer, horse-drawn | no figure | — | — | — |

### Bus

| Fleet and date | Component | Days off a year | Arithmetic | Grade | Source |
|---|---|---:|---|---|---|
| London Transport Executive, end-1975 | Unscheduled repair | 50.5 | 900 ÷ 6,500 = 13.85%; × 365 | DERIVED | Hansard, 28 Feb 1977, col. 136 [S1] |
| London Transport Executive, early 1977 | Unscheduled repair | 16.9 | 300 ÷ 6,500 = 4.62%; × 365 | DERIVED | [S1] |
| London Transport Executive, 1977 | Scheduled overhaul | 2.5 | Interval 4 years measured; duration assumed 10 days | ESTIMATE | [road register](wear-rows-road-tram.csv), Commercial Motor 22 Jan 1965 [S5] |
| Ribble Motor Services, 1938 | Docking | 4 to 6 | 2 days per 10,000 miles; 2 or 3 docks a year | DERIVED | [road register](wear-rows-road-tram.csv), Commercial Motor 11 Feb 1938 [S5] |
| London General, Chiswick, 1922 | Annual overhaul | unknown duration | Interval measured at one year; duration not obtainable | UNAVAILABLE | Commercial Motor 31 Jan 1922, p.16 [S5] |

Mr John Cartwright told the Commons on 28 February 1977: "There was the situation towards the end
of 1975 when more than 900 buses out of 6,500 were not available for service because of
unreliability … The number of buses out of service for mechanical reasons is now fewer than 300 and
is decreasing." `[LITERATURE:https://api.parliament.uk/historic-hansard/commons/1977/feb/28/london-transport-bill-by-order]`
Both counts cover mechanical causes only. Scheduled overhaul at Aldenham, routine inspection and
daily preparation are additional, so each percentage is a ceiling on total availability: 86.4 at
the crisis and 95.0 after recovery.

Resulting budgets:

| Case | Components | Field | Calendar |
|---|---|---:|---:|
| End-1975 crisis | 50.5 unscheduled | 86.4 | 86.2 |
| End-1975 plus overhaul | 50.5 + 2.5 | 85.8 | 85.5 |
| Early 1977 recovered | 16.9 unscheduled | 95.0 | 95.4 |
| Early 1977 plus overhaul | 16.9 + 2.5 | 94.3 | 94.7 |
| Early 1977 plus overhaul and 30 minutes' preparation | 16.9 + 2.5 + 18.8 | 89.3 | 92.9 |

The 30-minute preparation line is the only component with no source. It is charged at
0.5 ÷ 8.5 = 5.9 per cent of each service day, which is 18.8 service days in a 320-day year. At
45 minutes the field value falls to 87.1; at 15 minutes it is 91.8; at zero it is 94.3.

### Lorry

In the disposal of British Road Services vehicles under the Transport (Disposal of Road Haulage
Property) Act 1956, the retained fleet was calculated on an allowance of 7½ per cent of vehicles
off the road at any one time. Mr Mellish referred to "these 582 vehicles, which comprise the 7½ per
cent."; Mr Rees-Davies said the amendment sought to reduce the figure "from 7½ to 2½ per cent.";
and the Minister, Mr Watkinson, declined to say "that 7½ per cent. is the right percentage of
vehicles off the road at any one time". 582 ÷ 7,750 = 7.51 per cent, which confirms the ½ that the
digitised text drops. `[LITERATURE:https://api.parliament.uk/historic-hansard/commons/1956/apr/16/clause-1-disposal-of-property-to]`
On 9 February 1956 Mr Pargiter said: "My recollection is that the percentage of vehicles off the
road for repair before the war was about 5 per cent., if they were being properly maintained."
`[LITERATURE:https://api.parliament.uk/historic-hansard/commons/1956/feb/09/transport-disposal-of-road-haulage]`

| Fleet and date | Component | Days off a year | Arithmetic | Grade | Source |
|---|---|---:|---|---|---|
| British Road Services, 1956 | All causes of being off the road | 27.4 | 7.5% × 365 | STATED | Hansard, 16 Apr 1956, vol 551 cc695-716 [S2] |
| British hauliers, before 1939 | Repair | 18.25 | 5% × 365 | ESTIMATE | Hansard, 9 Feb 1956, vol 548 cc1817-933 [S3] |

| Case | Components | Field | Calendar |
|---|---|---:|---:|
| BRS 1956 | 27.4 | 91.6 | 92.5 |
| BRS 1956 with 30 minutes' preparation | 27.4 + 18.8 | 86.7 | 90.8 |
| Pre-war, before 1939 | 18.25 | 94.3 | 95.0 |

The 1956 figure is an allowance agreed between the British Transport Commission and the road
hauliers, not a return. The Minister doubted it was correct. It is nonetheless a time fraction —
vehicles off the road at any one time — so it converts directly, unlike a spare ratio.

### Van

| Fleet and date | Component | Days off a year | Arithmetic | Grade | Source |
|---|---|---:|---|---|---|
| Reliant 5-cwt fleet, 1956 | Engine exchange | 0.8 | 1 day per 15,000 miles at 12,000 miles a year | DERIVED | [road register](wear-rows-road-tram.csv), Commercial Motor 17 Aug 1956 [S5] |

The engine exchange is the only van component with a measured duration. It gives a field value of
99.7 per cent and a calendar value of 99.8 per cent, and it is a component, not an availability:
servicing, tyres, bodywork and preparation are absent. No total van figure exists in the sources
read.

### Coach, trailer and horse-drawn cart

No source read gives a calendar-time figure for any of the three. The coach shares the bus
workshop practice but no operator return was found; the trailer has no powered components and no
fleet return was found; the horse-drawn cart is a separate class from the horse, and no carrier's
return of carts fit for traffic was found.

## What the evidence will and will not support

It supports a time budget for three classes. The London bus fleet has two dated counts of vehicles
off the road, one at a crisis and one after recovery, which convert to 86 and 95 per cent before
scheduled work and preparation are added. The British Road Services lorry fleet has one stated
allowance of 7½ per cent off the road, which converts to 91.6 per cent on the field basis. The
pre-war rigid lorry has one recollection of about 5 per cent, which converts to 94.3 but rests on a
single remembered figure.

It does not support a point value for any class without an assumption. Every budget is missing
at least one component: the buses are missing preparation and routine inspection, the lorries are
missing preparation and any measurement at all after 1956, and the van, coach, trailer and
horse-drawn classes have no total figure. The recommended points below therefore carry the
preparation assumption explicitly and are graded ESTIMATE.

It does not support a national average for any class. Both measured fleets are single operators:
one London undertaking and one nationalised haulier. A municipal bus fleet, a BET company and an
own-account lorry fleet may differ, and nothing read here measures the difference.

It does not support availability by position in the maintenance cycle, so `availability_decay_start_km`
remains uncalibrated. A fleet fraction off the road is a time average; it says nothing about the
shape of the fall between overhauls.

## Recommended values

**Applied 2026-11-30.** The points below already exclude the Aldenham overhaul, so nothing is netted
and the points are the applied values. Every class with a value, and every interpolated class in the
road area, is in `wear-availability-targets.csv`; the record is
[dat-pass-2026-11-30](dat-pass-2026-11-30.md).

Field values, for `starting_availability` and `minimum_availability`. **Point** is the value at 30
minutes of daily preparation; **low** and **high** are the ends of the preparation range, 45
minutes and none, not a confidence interval. Every other component is the measured or stated one
from the sections above. Share is of the duty type as defined in the class table.

| Class | Era | Share | Low | Point | High | Grade | Basis and source |
|---|---|---:|---:|---:|---:|---|---|
| London-type diesel bus | 1947-1986 | 8.2% | 87 | 89 | 94 | ESTIMATE | 1977: 95.0 mechanical, 94.3 with overhaul, 89.3 at 30 minutes' preparation, 87.1 at 45. The 1975 crisis is 86.4 before preparation and 81.7 after. Hansard 28 Feb 1977 [S1] |
| London-type diesel bus, pre-war | 1933-1946 | 2.6% | — | UNAVAILABLE | — | UNAVAILABLE | No pre-war London return |
| Provincial diesel double-deck bus | 1945-1986 | 7.0% | — | UNAVAILABLE | — | UNAVAILABLE | Only a spare ratio, which is not a time budget |
| Provincial diesel single-deck bus | 1945-1986 | 11.1% | — | UNAVAILABLE | — | UNAVAILABLE | No source read |
| Early petrol double-deck bus | 1901-1944 | 9.9% | — | UNAVAILABLE | — | UNAVAILABLE | Overhaul duration not obtainable |
| Early petrol single-deck bus | 1901-1944 | 15.7% | — | UNAVAILABLE | — | UNAVAILABLE | Docking component only |
| Modern double-deck bus | 1987-2026 | 3.8% | — | UNAVAILABLE | — | UNAVAILABLE | No source read |
| Modern single-deck bus | 1987-2026 | 12.0% | — | UNAVAILABLE | — | UNAVAILABLE | No source read |
| Coach | 1750-2026 | 9.0% | — | UNAVAILABLE | — | UNAVAILABLE | No source read |
| Trolleybus | 1911-1978 | 18.7% | — | UNAVAILABLE | — | UNAVAILABLE | Whole electric type; no class value |
| Horse-drawn passenger | 1750-1900 | 2.0% | — | UNAVAILABLE | — | UNAVAILABLE | No source read |
| BRS-type rigid lorry | 1945-1960 | 5.9% | 84 | 87 | 92 | ESTIMATE | 1956 allowance 91.6 without preparation, 86.7 at 30 minutes, 84.4 at 45. The pre-war recollection gives 94.3. Hansard 16 Apr 1956 [S2] |
| Rigid lorry, pre-1945 | 1900-1944 | 8.6% | — | 94 | — | ESTIMATE | Pargiter's recollection of about 5 per cent off the road before 1939: 18.25 days, field 94.3. Rung 5; the weakest row. Hansard 9 Feb 1956 [S3] |
| Rigid lorry, 1961-2026 | 1961-2026 | 12.4% | — | UNAVAILABLE | — | UNAVAILABLE | No source read after 1956 |
| Articulated lorry | 1924-2026 | 2.9% | — | UNAVAILABLE | — | UNAVAILABLE | No source read |
| Van | 1900-2026 | 16.5% | — | UNAVAILABLE | — | UNAVAILABLE | Engine exchange only; no total |
| Motor trailer | 1857-1987 | 19.2% | — | UNAVAILABLE | — | UNAVAILABLE | No source read |
| Horse-drawn cart | 1700-1883 | 4.1% | — | UNAVAILABLE | — | UNAVAILABLE | No source read |
| Steam road wagon | 1857-1933 | 30.4% | — | UNAVAILABLE | — | UNAVAILABLE | Whole steam type; no class value |

What would move each row:

- **Bus diesel:** an LTE depot return of buses off the road by cause, month by month, 1975-77. It
  would replace the single-date counts and settle the preparation question.
- **Bus early petrol:** the Chiswick overhaul duration, or a municipal transport committee return
  of cars and buses in service against owned. The 1922 article could not be re-read this pass.
- **Bus modern:** an operator's or TfL's vehicle-off-road days per vehicle-year, by cause.
- **Coach:** a coach operator's fleet return, or the CPT coach fleet survey with off-road days.
- **Lorry 1945-60:** a BRS depot return of vehicles off the road by cause, which would replace the
  negotiated allowance.
- **Lorry 1960-2026:** an RHA or FTA survey stating vehicle-off-road days a year.
- **Van:** a leasing or delivery fleet's downtime report stating days off the road per vehicle-year.
- **Trailer:** a trailer rental fleet's availability report, or an operator's trailer days off.
- **Horse-drawn:** a carrier's stable and cart return, or railway cartage ledgers.

## Access failures recorded for the next pass

- The built-in `websearch` returned HTTP 402, "You have exceeded your credits limit", on every
  query. No Exa search was available.
- `archive.commercialmotor.com` article pages returned HTTP 202 with an empty body, so the 1922
  Chiswick article and the 1938 Ribble article could not be re-read. Their intervals and durations
  are taken from the earlier readings recorded in [wear-rows-road-tram.csv](wear-rows-road-tram.csv).
- The Internet Archive full-text endpoint `ia-fts.archive.org` returned a transport error.
- PDF sources are readable only by local text extraction, because the fetch tool rejects
  `application/pdf`. The TfL Research Guide 33 [S6] was extracted and read; it has no figure.

## Open questions

1. **Which reading of the engine formula is intended?** Charging downtime in elapsed hours against
   service hours gives 87.0 per cent for the worked bus example; charging it in service-day
   equivalents gives 95.0. This report uses the second. If the first is intended, every field value
   here is too high by roughly the layover fraction, and the 1975 bus row falls from 86.4 to 68.4.
2. **Does the engine count preparation at all?** If daily preparation is not modelled elsewhere,
   the 30-minute allowance belongs in the field. If it is modelled as part of the timetable, it does
   not, and the higher figures apply.
3. **What is the standard duty for each class?** The duties here are stated assumptions chosen to
   match the pakset's mean annual distances. A sourced duty (days worked, hours a day) would change
   every field value by a few points.
4. **Is the 7½ per cent lorry allowance a measurement?** It was agreed, not counted. A BRS depot
   return would settle it.

## Sources

- **[S1]** Hansard, HC Deb 28 February 1977, vol 927 cc107-51, London Transport Bill (By Order),
  speech of Mr John Cartwright (Woolwich, East), col. 136.
  https://api.parliament.uk/historic-hansard/commons/1977/feb/28/london-transport-bill-by-order
- **[S2]** Hansard, HC Deb 16 April 1956, vol 551 cc695-716, Transport (Disposal of Road Haulage
  Property) Bill, Clause 1; speeches of Mr McLeavy, Mr Watkinson, Mr Mellish and Mr Rees-Davies.
  https://api.parliament.uk/historic-hansard/commons/1956/apr/16/clause-1-disposal-of-property-to
- **[S3]** Hansard, HC Deb 9 February 1956, vol 548 cc1817-933, Transport (Disposal of Road Haulage
  Property) Bill, speech of Mr G. A. Pargiter (Southall).
  https://api.parliament.uk/historic-hansard/commons/1956/feb/09/transport-disposal-of-road-haulage
- **[S4]** SELNEC company history, quoted in [research report 22](research-pricing-report-22.md) §4.
- **[S5]** Commercial Motor, 22 January 1965, p.59 (Aldenham four-year cycle); 11 February 1938, p.96
  (Ribble docking); 17 August 1956, p.50 (Reliant engine exchange); 31 January 1922, p.16
  (Chiswick annual overhaul), all as recorded in [wear-rows-road-tram.csv](wear-rows-road-tram.csv).
- **[S6]** TfL Corporate Archives, Research Guide No 33: Aldenham Bus Works, read this pass; no
  availability figure. https://content.tfl.gov.uk/research-guide-33-aldenham-bus-works.pdf
- **[S7]** [mean-annual-distance](../vehicle-cost/mean-annual-distance.md), the 55,000 km reference
  duty for buses and coaches.

**Theory-of-mind audit.** Performed. It found three faults, corrected before writing:
"availability" was used in the engine sense before the field basis was defined; the worked example
gave a field value without saying whether downtime was charged in elapsed hours or service days,
which is the difference the section exists to explain; and the recommended table gave points
without saying that they include a preparation assumption.
