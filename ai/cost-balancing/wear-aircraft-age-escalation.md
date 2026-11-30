---
status: draft
verified: none; external sources fetched and read 2026-11-30, no `.dat` value asserted
---
# Aircraft availability by age: dispatch reliability and maintenance reserve evidence

**Covers:** `New/ai/cost-balancing/wear-aircraft-age-escalation.md` and
`New/ai/cost-balancing/wear-aircraft-age-escalation-rows.csv`. This report asks whether transport
aircraft become less available as they age, and whether a class age curve can be fitted. It
supplements the time-budget class values in
[wear-aircraft-availability-research](wear-aircraft-availability-research.md) and the first
ship-and-aircraft curve pass in
[wear-ship-aircraft-curves-research](wear-ship-aircraft-curves-research.md). The field quantity is
defined in [evidence-standards](../evidence-standards.md#field-register): the share of active service
time for which a vehicle is fit for revenue traffic, per cent, `active service hours / (active
service hours + downtime hours)`. This pass writes evidence only; it changes no `.dat` file.

## Terms

- **Field Availability**: the registered field quantity above. It is a time fraction over active
  service time; scheduled checks, unscheduled defects, aircraft-on-ground (AOG) time, waiting for
  spares and overhauls are all downtime.
- **FH and FC**: flight hour and flight cycle. One flight cycle is one takeoff.
- **MTBPR**: mean time between performance restorations, the engine on-wing interval between shop
  visits that restore performance.
- **Dispatch Reliability**: the share of *scheduled departures* that are not delayed beyond the
  airline's on-time threshold and are not cancelled for technical reasons. Avianca states the
  definition it uses: "the percentage of scheduled flights that are not delayed at departure more
  than 15 minutes or cancelled, in each case due to technical problems". A planned check removes the
  departure from the schedule, so it does not enter the denominator; an unplanned defect that
  cancels a flight does. Dispatch Reliability is therefore a departure-based measure, not a time
  fraction, and it excludes the largest scheduled downtime events by construction.
- **Operational Reliability**: the share of flights completed without a technical cancellation or a
  delay above a threshold. Also flight-based, with a different denominator from Dispatch
  Reliability.
- **Fleet Availability**: a manufacturer's or operator's percentage for an operating fleet. The
  denominator (active service time, calendar time or the operating fleet) is not stated in the
  sources read here.
- **Type age since entry into service**: years from the type's first commercial flight to the
  observation date. It is not the average age of the aircraft flying: a type six years after entry
  contains aircraft delivered in every one of those six years.
- **Fleet average age**: the mean age of the aircraft in a stated fleet at a stated date, as
  Avianca reports it. Avianca's seven-year series is the only long series in this report tagged with
  fleet average age; the other fleet tags are type age or an unstated age.
- **Age phase**: the part of an airframe's heavy-maintenance cycle. The maintenance-reserve documents
  define **first-run** as the first four to six years, **mature-run** as the period between the first
  and second heavy maintenance visits, and **aging-run** as the period after the second heavy visit,
  when non-routine work raises cost.
- **Maintenance reserve rate**: money accrued per aircraft-month or per engine flight hour against a
  future maintenance event. It is a cost proxy, not a time fraction.
- **Cost proxy**: a money measure (reserve rate, check cost, cost per flight hour) that is not the
  field quantity and cannot be converted to it without a stated link.
- **Class**: a group of like aircraft inside the aircraft type, sharing the maintenance regime, duty,
  era and technology that determine the field quantity; the definition is in
  [evidence-standards](../evidence-standards.md#what-a-class-is).
- **Register**: the CSV named in Covers, one row per observation, using the 20-column schema of
  [wear-rows-availability](wear-rows-availability.csv).
- **Anchor**: the life stage a value represents, as defined in
  [evidence-standards](../evidence-standards.md#interpolation-extrapolation-and-inheritance).

## The answer

**No Field Availability age curve can be fitted for aircraft.** No source read states the field
quantity at any aircraft age: not the share of active service time fit for revenue traffic, not days
unserviceable per aircraft-year, not AOG days by age.

**Dispatch Reliability has age points, and it rises with fleet maturity rather than falling.** The
Boeing 787 went from 96.3 per cent at age 0.2 years (ANA's first three aircraft) to more than 99 per
cent at type age 3.7 and 99.4 per cent at type age 6.3. Avianca's jet fleet held 99.4-99.6 per cent
across fleet ages 5.3 to 7.3 years, a fitted slope of +0.06 points a year. The IATA sample reports
98.86 per cent at an average fleet age of 10.6 years, and Boeing quotes 99.46 per cent for the
777-300ER at type age 13.8. Every one of these is a departure measure, and the rise in the 787
series is type maturity, not airframe ageing.

**Maintenance reserve rates rise with age phase.** For the A320 family the airframe heavy check
reserve is US$11,000-11,800 a month in the first-run phase and US$15,200-15,900 in the aging phase, a
rise of about 36 per cent; the CFM56-5B performance-restoration reserve rises from US$88-95 to
US$137-146 a flight hour, about 55 per cent; the A330-300 six-year structural check cost rises from
US$1.75 million to US$2.20 million, about 26 per cent. The age-related cost sits in scheduled heavy
maintenance, not in departure reliability.

**The anchor does not move.** The aircraft class values in
[wear-aircraft-availability-research](wear-aircraft-availability-research.md) remain time-budget
values at an unstated age, anchored at the cycle start (new or freshly overhauled). This pass finds
no observation that would set `minimum_availability` below `starting_availability` for any aircraft
class.

## 1. The age points found

### 1.1 Dispatch Reliability

All values are percentages. The age tag says which convention it uses.

| Fleet or type | Age tag | Value | Definition and note | Grade |
|---|---|---:|---|---|
| Boeing 787-8, ANA's first three aircraft | Fleet average about 0.2 yr (entry into service 1 Nov 2011; measured 13 Jan 2012) | 96.3 | No definition given by the source. ANA's group-wide "fleet reliability" was 96.5 at the same date | STATED |
| Boeing 787, global fleet | Type age 3.7 yr (June 2015) | more than 99 | Boeing programme statement at the Paris Air Show; no definition given | STATED |
| Boeing 787, global fleet | Type age 6.3 yr (24 Jan 2018) | 99.4 | Boeing regional director, Product Marketing; no definition given | STATED |
| Boeing 777-300ER, global fleet | Type age 13.8 yr (Jan 2018) | 99.46 | Same statement, used as the wide-body benchmark; average aircraft age not stated | STATED |
| Airbus A330 enhanced fleet | Age not stated (2015) | about 99.2 | Airbus FAST: "steady at around 99.2 % for the whole A330 enhanced fleet" | STATED |
| Airbus A330, last 60 delivered | Under 1 yr (2015) | about 99.4 (rolling) | Same passage; newest sixty aircraft | STATED |
| Airbus A380, global fleet | Type age 0-1 yr (Dec 2007-Feb 2008) | 97 | "Technical dispatch reliability", Emirates' Tim Clark, the same as Singapore Airlines | STATED |
| Avianca jet passenger fleet | Fleet average 5.3 yr (31 Dec 2013) | 99.4 | Avianca definition quoted under Terms | STATED |
| Avianca jet passenger fleet | 5.5 yr (2014) | 99.4 | Same | STATED |
| Avianca jet passenger fleet | 5.7 yr (2015) | 99.5 | Same | STATED |
| Avianca jet passenger fleet | 6.1 yr (2016) | 99.5 | Same | STATED |
| Avianca jet passenger fleet | 6.7-6.9 yr (2017; the filing gives both 6.70 and 6.86) | 99.5 | Same | STATED |
| Avianca jet passenger fleet | 7.30 yr (2018) | 99.5 | Same | STATED |
| Avianca jet passenger fleet | 7.33 yr (2019) | 99.6 | Same | STATED |
| IATA MCX sample, 28 airlines, 2,703 aircraft | Fleet average 10.6 yr (FY2024) | 98.86 | The public report gives no definition and no age breakdown | STATED |

The ANA group-wide figure of 96.5 per cent in January 2012 is recorded in the register as a
comparability warning: in the same year Avianca reports 99.5 per cent. A 3-point gap between two
airlines' "dispatch reliability" in the same year is as large as the entire 787 rise, so a
cross-airline fit would measure definitions, not aircraft.

### 1.2 Other measures, kept separate

| Fleet | Age tag | Value | Measure | Grade |
|---|---|---:|---|---|
| Airbus A380, global fleet | Type age about 8 yr (to September 2015) | 98.5 | Fleet Availability: the article's word "availability" with no stated denominator | STATED |
| Airbus A380, global fleet | Career average, ages 0-14 (reported December 2021) | 99 | Operational Reliability over 800,000 flights | STATED |

The A380 article contains an ambiguity worth recording: Tim Clark's 97 per cent is followed in the
same paragraph by Airbus being "committed to reach the industry standard of 98.5%", and the later
98.5 per cent is an "availability" figure. The same number appears twice with two meanings. The
earlier pass recorded all three A380 figures as different measures and declined to fit them; this
report keeps them in three separate rows and fits none of them together.

Of the types in the tables, the Boeing 787 and the A320 family are pakset objects. The A330, A380 and
777-300ER have no object in `New/air/`, so their figures are donor evidence for the wide-body class,
not class measurements.

### 1.3 Maintenance reserve rates and check costs by age phase

All figures are from maintenance-reserve method documents written for lessors, not from an
operator's outturn. They are cost proxies.

| Type and event | Age phase | Check cost | Reserve rate | Grade |
|---|---|---:|---:|---|
| A320 family, C4 / 6-year Structural Inspection | First-run (first 4-6 yr) | US$800,000-850,000 | US$11,000-11,800 per month | STATED |
| A320 family, C4 / 6-year SI | Mature-run (between first and second heavy visit) | US$920,000-970,000 | US$12,700-13,400 per month | STATED |
| A320 family, C4 / 6-year SI | Aging-run (after second heavy visit) | US$1,100,000-1,150,000 | US$15,200-15,900 per month | STATED |
| A320 family, C8 / 12-year SI | First-run | US$720,000-780,000 | US$5,000-5,400 per month | STATED |
| A320 family, C8 / 12-year SI | Aging-run | US$860,000-930,000 | US$5,900-6,400 per month | STATED |
| CFM56-5B4/3 performance restoration, 2.0-hour flight leg | First-run, MTBPR 25,000-27,000 FH | US$2.30-2.40 million | US$88-95 per FH | STATED |
| CFM56-5B4/3 performance restoration, 2.0-hour flight leg | Mature-run, MTBPR 16,000-18,000 FH | US$2.35-2.45 million | US$137-146 per FH | STATED |
| A330-300, 4C / 6-year SI | First-run (new to 6 yr) | US$1.75 million | US$292,000 per aircraft-year | STATED (rate DERIVED) |
| A330-300, 4C / 6-year SI | Mature-run (6-12 yr) | US$2.01 million | US$335,000 per aircraft-year | STATED (rate DERIVED) |
| A330-300, 4C / 6-year SI | Aging-run (over 12 yr) | US$2.20 million | US$367,000 per aircraft-year | STATED (rate DERIVED) |
| A330-300, 8C / 12-year SI | First-run | US$1.50 million | US$125,000 per aircraft-year | STATED (rate DERIVED) |
| A330-300, 8C / 12-year SI | Aging-run | US$1.65 million | US$137,500 per aircraft-year | STATED (rate DERIVED) |

The per-aircraft-year figures are the check cost divided by the check interval (72 months or 144
months), not a rate stated by the source. C4 and C8 are the source's labels for the check groups:
C4 is the 1C, 2C and 4C checks plus the 6-year structural inspection, and C8 adds the 8C checks and
the 12-year inspection. The source's own explanation of the rise is the non-routine ratio, the ratio
of non-routine to routine man-hours: "As an aircraft ages, the non-routine ratio can easily exceed
100%". The A330 deck states the escalation directly: 10-15 per cent added per phase.

The A320 monthly rates convert to US$47.1-68.1 per flight hour at the 2,800 flight hours a year
used for the modern narrow-body class in
[wear-aircraft-availability-research](wear-aircraft-availability-research.md) §1
(`11,000 × 12 ÷ 2,800 = 47.1`; `15,900 × 12 ÷ 2,800 = 68.1`). That conversion is DERIVED and rests
on the utilisation assumption, not on the source.

One inconsistency is recorded rather than smoothed: the primer says first-run engines "remaining
on-wing 20%-30% longer than mature-run engines", while its own CFM56-5B table gives 25,000-27,000
FH first-run against 16,000-18,000 FH mature, which is 39-50 per cent longer. The table is specific
to one engine and flight leg; the sentence is a general claim. The register uses the table and
notes the difference.

## 2. The fits

Only observations of one measure, on one population and one age convention, are fitted.

### 2.1 Avianca: Dispatch Reliability against fleet average age

Seven annual points, ages 5.3 to 7.33 years, values 99.4 to 99.6 per cent. Least squares:

`DR(age) = 99.08 + 0.064 × age` (residual sum of squares 0.010; n = 7)

The slope is +0.06 points a year, or +0.13 points across the observed range, which is barely above
the 0.1-point rounding of the published figures. The reading is **flat**: over fleet ages
5.3-7.3, Avianca's technical dispatch reliability did not fall, and the fitted rise is within
rounding plus a small genuine improvement. Using the filing's alternative 2017 age of 6.70 changes
the slope to +0.066. Grade DERIVED, rung 4, medium confidence.

Two population caveats. The age is the *jet passenger* fleet's, while the reliability figure covers
all scheduled flights, including the turboprop fleet (29 of 150 passenger aircraft in 2013). The
fleet is also continuously renewed: it averaged 5.3 years in 2013 and 8.1 years in 2020, but it is
not the same aircraft, because deliveries replaced older ones each year. The series measures a fleet
ageing slowly under replacement, not a cohort ageing.

The IATA sample's 98.86 per cent at 10.6 years is lower than Avianca's 99.5, but the two are not
comparable: the sample covers 28 airlines and mixed fleets, and its definition is not published. It
is not evidence of a decline from Avianca's level. The only valid comparison is within one
definition on one population.

All Avianca ages are at 31 December of the reporting year, while the reliability figure covers that
calendar year, so the mean age during the year is about half a year lower than the tagged age. The
shift is common to every point and does not change the slope.

### 2.2 Boeing 787: Dispatch Reliability against type age

Three points: (0.2, 96.3), (3.7, more than 99), (6.3, 99.4). A straight line through the first and
last points, `DR = 96.20 + 0.51 × age`, predicts 98.1 at age 3.7 and is contradicted by the middle
observation. A saturating curve fits all three:

`DR(age) = 99.5 − 3.59 × exp(−0.568 × age)` (with 99.5 as the assumed mature level)

It predicts 99.06 at age 3.7, consistent with "more than 99". Grade ESTIMATE, rung 5, low
confidence. Three points, one of them an operator's first three aircraft, cannot distinguish this
from any other concave curve, and the 99.5 asymptote is an assumption.

The important reading is not the curve but its cause. The 787's rise from 96.3 to 99.4 happened
while the *type* matured: Boeing and its suppliers fixed teething faults. The airframes themselves
were new throughout. In the pakset an aircraft object represents a mature type and starts at its
class value, so this rise is not an airframe-age effect and must not be used as one.

### 2.3 Why no Field Availability fit exists

A dispatch-reliability percentage cannot be converted into the field quantity from any source read:

- the scheduled downtime that dominates the field value (C and D checks, structural inspections)
  is outside the dispatch-reliability denominator, because no departure is scheduled during it;
- the unscheduled downtime that dispatch reliability does respond to is counted as delayed or
  cancelled *departures*, not as hours or days unavailable, and one delayed departure can be a
  two-hour delay or a three-day AOG;
- the conversion needs (a) the share of delayed departures that become AOG days and (b) the mean
  AOG duration. No source read gives either by aircraft age.

The maintenance reserve evidence is a money measure. Converting it to downtime needs the elapsed
duration of a heavy check by age phase, which no source read gives. The reserves therefore show
that age raises the *work content* of scheduled maintenance; whether that work lengthens the
aircraft's time in the hangar, and by how much, is unmeasured.

## 3. What the reserve evidence implies for the field

The direction is consistent across the three type families and the two reserve sources: heavy
maintenance cost rises with age phase, by about a quarter to a half between first-run and aging-run.
If the extra work is done inside the same check elapsed time (more mechanics, more parallel work),
availability does not fall; if it extends the check, it does. The non-routine ratio rising above
100 per cent means the additional work is comparable in size to the routine work, so an extension
is plausible but unproven.

For the engine this matters twice:

- `max_running_cost` is the field that carries the end-of-cycle cost, and the reserve rates are
  evidence that running cost should rise across the life. That belongs to the running-cost ramp,
  outside this brief.
- `starting_availability` and `minimum_availability` describe the within-cycle shape between
  overhauls. Age-phase cost is a lifetime effect across heavy visits, not a within-cycle effect, so
  it cannot set either endpoint. Setting `minimum_availability` from it would charge the same age
  effect twice, once as cost and once as availability, with no measured split.

## 4. The anchor and the engine mapping

The aircraft class values are time budgets at an unstated age, anchored at the cycle start (new or
freshly overhauled). This pass does not change that anchor, because it found no observation of the
field quantity at any age. The class names are those of
[wear-aircraft-availability-research](wear-aircraft-availability-research.md#the-classes-and-their-shares).
The status of each class is:

| Class | Age evidence found | Anchor | Change to the class value |
|---|---|---|---|
| Piston airliner | None | Cycle start, age unstated | None |
| Large piston | None | Cycle start, age unstated | None |
| Turboprop | None | Cycle start, age unstated | None |
| Narrow-body jet, first generation | None | Cycle start, age unstated | None |
| Narrow-body jet, modern | Dispatch reliability at fleet ages 5.3-7.3 (Avianca, different type family); reserve rates by phase (A320) | Cycle start, age unstated | None |
| Wide-body jet | Dispatch reliability at type ages 0.2-13.8 (787, 777-300ER, A380); reserve rates by phase (A330, age not stated) | Cycle start, age unstated | None |
| Pre-1945, light, airship | None | Cycle start, age unstated | None (values `UNAVAILABLE`) |

The engine gap is unchanged from [wear-availability-curves](wear-availability-curves.md): the
descriptor is static, so a lifetime decline cannot be represented even if one were measured. This
pass adds that, on the only age-tagged aircraft measure that exists, there is no lifetime decline to
represent from age 5 to about 14.

## 5. Confidence

| Item | Confidence | Why |
|---|---|---|
| No Field Availability age value exists in the sources read | high | Every aircraft source read was checked for days-unserviceable, AOG or time-fraction data; none has it |
| Dispatch Reliability does not fall with age to about 14 years | medium | Avianca's seven-year same-definition series is flat, the 787 series rises, and the A330 fleet is "steady"; but all are departure measures, definitions differ by airline, and the 777-300ER point at 13.8 years is a single figure |
| Avianca slope of +0.06 points a year | medium | Same airline, same definition, seven years; fleet composition changes each year and the age is for the jet fleet only |
| 787 saturation curve | low | Three points, mixed populations, one point is three aircraft of a new type |
| Reserve rates rise 26-55 per cent by age phase | medium | Two method documents, three type families; but both documents have the same author and are lessor assumptions, not operator outturns |
| Any conversion of either measure to Field Availability | none | The two required links (AOG days per delayed departure; check duration by age phase) are absent |

## 6. Gaps and the routes to close them

1. **Field Availability by aircraft age: `UNAVAILABLE`.** The routes, in order of likely yield:
   the IATA MCX member version, whose public PDF stops before section 2.4 (Aircraft Leasing and
   Maintenance Reserves) and which holds the age-band tables; an airline engineering return giving
   days unserviceable or AOG days per aircraft-year by fleet age; a continuing-airworthiness
   dataset from a national authority; and a lessor's technical report on a portfolio, which records
   check and AOG days per aircraft. None was reachable in this pass.
2. **DTIC ADA275701, *Aircraft Age Impacts on Maintenance Requirements* (1993): read, and it holds
   no availability measure.** `apps.dtic.mil` was still serving its maintenance page on 2026-11-30;
   the report was read from the Internet Archive copy. It correlates mean flight hours between
   failures and direct maintenance man-hours per flight hour with in-service year for the F-14,
   F/A-18, H-53E and E-2C, and concludes that failures become more frequent and man-hours per
   flight hour rise with age. It contains no availability, mission-capable or dispatch figure, and
   its subjects are combat aircraft, not transports. It closes the route rather than opening it.
3. **AOG days per delayed departure.** The missing link between dispatch reliability and the field.
   An airline's engineering key performance indicators or a maintenance, repair and overhaul (MRO)
   provider's AOG report would supply it.
4. **Check duration by age phase.** The missing link between the reserve rates and the field. The
   lessor documents give cost, not elapsed days; an MRO's check-card elapsed times by airframe age
   would settle whether the aging-run's extra non-routine work lengthens the check.
5. **Maintenance reserve balances by aircraft age: `UNAVAILABLE`.** Lessors disclose aggregate
   maintenance reserves and security deposits, not a balance by airframe age. The route is a lessor
   investor presentation or an *Airfinance Journal* fleet survey that tabulates reserve rates or
   balances by age; the two rate sources found are method documents by one author and are not
   independent.
6. **A second airline series.** Avianca is the only airline found with a numeric dispatch-reliability
   series and a stated fleet age in the same document. LATAM, Azul and JetBlue mention dispatch
   reliability only qualitatively in the filings read. No 737, 747 or A320 operator series by fleet
   age was found; the A320 evidence here is the reserve method, not an operator return.
7. **No public summary of the MCX reserves section.** The public report's contents list section 2.4
   at page 34, but the public file stops before it, and no secondary summary quoting its reserve
   figures was found.

**Access notes.** The built-in `websearch` returned HTTP 402, "You have exceeded your credits
limit", on 2026-11-30, so discovery ran on DuckDuckGo's HTML endpoint, SEC EDGAR full-text search,
Crossref and direct fetches; PDFs were read through a text-extraction reader. `apps.dtic.mil`
served its maintenance page, and the report was read from the Internet Archive instead. The IATA
MCX public PDF stops before section 2.4. Aviation Week blocked anonymous access on the day.

## 7. The three weakest rows

1. **The 787 age-0.2 point (96.3 per cent).** It is three aircraft of a brand-new type flown by one
   airline, and the source gives no definition. It sets the whole shape of the saturation curve; if
   it is an ANA-specific measure, the curve disappears. ANA's own group-wide 96.5 per cent in the
   same month suggests the airline's measure is the dominant term, not the aircraft's age.
2. **The 787 age-3.7 point ("more than 99 per cent").** It is a Boeing marketing statement with no
   definition, tagged with type age rather than fleet average age, and the value is a bound rather
   than a measurement. It is the only evidence that the rise saturates before age 6.
3. **The A330-300 check costs by phase.** The three costs (US$1.75m, 2.01m, 2.20m) are a lessor's
   illustrative assumptions in a conference deck, with phase boundaries defined only as "new to
   6 years", "6-12 years" and "over 12 years". The same author's later primer gives a separate set
   of illustrative figures for the A320 family, so both sets are method examples, not market
   observations.

## Rows added

[wear-aircraft-age-escalation-rows.csv](wear-aircraft-age-escalation-rows.csv) holds 37 rows. By
grade: 32 `STATED`, 2 `DERIVED`, 1 `ESTIMATE` and 2 `UNAVAILABLE`. By quantity: 15
`dispatch_reliability_pct`, 1 `fleet_reliability_pct`, 1
`dispatch_reliability_slope_pct_per_year`, 1
`dispatch_reliability_curve`, 1 `fleet_availability_pct`, 1 `operational_reliability_pct`, 5
`maint_reserve_usd_per_month`, 2 `maint_reserve_usd_per_fh`, 1 `maint_reserve_usd_per_year`, 5
`maint_check_cost_usd`, 1 `non_routine_ratio_pct`, 1 `dmh_per_fh`, 1 `availability_start_pct`
(`UNAVAILABLE`) and 1 `maint_reserve_balance_usd` (`UNAVAILABLE`).

## Sources

- Avianca Holdings S.A., Forms 20-F for fiscal years 2013 to 2020, SEC EDGAR CIK 0001575969,
  filings of 2014-04-30, 2015-04-30, 2016-04-29, 2017-05-01, 2018-05-01, 2019-04-29, 2020-06-11 and
  2021-05-03. Definition and annual table:
  https://www.sec.gov/Archives/edgar/data/1575969/000119312514171823/d717144d20f.htm ; latest
  filing read: https://www.sec.gov/Archives/edgar/data/1575969/000119312520165956/d878127d20f.htm .
- FlightGlobal, "787 achieves 96.3% dispatch reliability", 13 January 2012.
  https://www.flightglobal.com/airframers/2012/01/787-achieves-96-3-dispatch-reliability/
- Airways, "787 Program Update: Delivery and Dispatch Reliability Finally Catching Up with Demand"
  (Boeing media days before the 51st Paris Air Show, June 2015).
  https://www.airwaysmag.com/legacy-posts/787-program-update-delivery-and-dispatch-reliability-finally-catching-up-with-demand
- Airlineratings.com, Geoffrey Thomas, "Boeing 787 reliability soaring", 24 January 2018.
  https://www.airlineratings.com/articles/boeing-787-reliability-soaring
- Airbus, *FAST* magazine, "Incremental Development: Keeping the A330 ahead of the game", special
  edition, October 2015, systems section.
  https://www.aircraft.airbus.com/sites/default/files/2022-04/Airbus-FAST-special-edition-Oct2015.pdf
- IATA, *Maintenance Cost Data eXchange (MCX) — Executive Report, FY2024 Data*, January 2026,
  public version, p.1.
  https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/fy2024-mcx-report_public.pdf
- Ackert, S., *Basics of Aircraft Maintenance Reserve Development and Management*, Aircraft Monitor,
  version 1.0, August 2012, sections 3.1 and 3.3.1 (A320 airframe reserve table; CFM56-5B4/3 engine
  reserve table).
  https://www.aircraftmonitor.com/uploads/1/5/9/9/15993320/basics_of_aircraft_maintenance_reserves___v2.pdf
- Ackert, S., "Elements of Aircraft Maintenance Reserve Development", IATA Maintenance Cost
  Conference, Abu Dhabi, 20 October 2010, slides 7 and 10 (A330-300 heavy structural inspection
  costs by age phase).
  https://www.slideshare.net/slideshow/elements-of-aircraft-maintenance-reserve-development-iata-mcc-5549488/5549488
- *Aircraft Age Impacts on Maintenance Requirements*, Naval Aviation Maintenance Office, September
  1993, DTIC ADA275701, read from
  https://archive.org/download/DTIC_ADA275701/DTIC_ADA275701_djvu.txt (the DTIC host itself served
  its maintenance page on 2026-11-30).
- Wikipedia, "Airbus A380", read 2026-11-30 (the 97 per cent, 98.5 per cent and 99 per cent
  statements, each with its own measure).
- Dixon, M., *The Maintenance Costs of Aging Aircraft: Insights from Commercial Aviation*, RAND
  MG-486, 2006, as recorded in
  [wear-ship-aircraft-curves-rows.csv](wear-ship-aircraft-curves-rows.csv) rows 33-36.

**Theory-of-mind audit.** Performed on this report and the register. It found and corrected these
faults: "dispatch reliability" was used before the Avianca definition was quoted; "type age since
entry into service" and "fleet average age" were being used as one age tag, when the 787 points use
the first and the Avianca points the second; the A330 per-aircraft-year accruals were presented as
if the source stated them, when they are the check cost divided by the interval; the DTIC report's
closure was written as an access failure when the report had in fact been read from the Internet
Archive and found to hold no availability measure; and the report first said the earlier pass had
mixed the three A380 measures, when that pass had in fact kept them apart. Every age in the tables
is tagged with its convention, and every derived figure shows its arithmetic.
