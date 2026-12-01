---
status: draft
verified: New ex-15 working tree, 2026-12-01 (applied `.dat` values read on that date); external
  sources read 2026-12-01
---
# Availability gradients for London Underground stock

**Covers**: the age evidence and the proposed within-cycle availability pairs for the London
Underground stock classes in `New/london-underground`, and the rows in
[availability-gradient-underground-targets](availability-gradient-underground-targets.csv) and
[wear-rows-underground-gradients](wear-rows-underground-gradients.csv). It is the London
Underground area output of the availability-gradient research brief. The field definition, the
target-row schema and the application gate are in [evidence-standards](../evidence-standards.md);
the class definitions and the class time budgets are in
[wear-underground-availability-research](wear-underground-availability-research.md); the
curve-fitting method is in [wear-availability-curves](wear-availability-curves.md). No `.dat`
file is changed by this report; every value is `status: proposed` and waits for review.

**Terms.** *Availability* is the share of active service time for which a train is fit for revenue
traffic: `100 x active service hours / (active service hours + downtime hours)`, the field
`starting_availability` / `minimum_availability` in
[evidence-standards](../evidence-standards.md). *Active service hours* (`H`) and *downtime hours*
(`L`) a year are the class time budget in
[wear-underground-availability-research](wear-underground-availability-research.md) §5.2, netted
of the works overhaul as that report §7 describes. *MDBF* is mean distance between failures: a
distance figure divided by a count of failure events. Four MDBF measures appear below, never mixed
within one fit: the *Scorecard Fleet MDBF* (kilometres operated divided by fleet incidents causing
a delay of two minutes or more, No OK Stock incidents excluded; TfL FOI-1299-2627, 2026, whose
`Notes.csv` prints the definition); the *2013 Panel MDBF* (train kilometres between
rolling-stock service disruptions of two minutes or more; definition printed in the TfL Rail and
Underground Panel Managing Director's Report of July 2013); the *2019 FOI MDBF* (TfL
FOI-3074-1819, an earlier definition that does not compare in level with the scorecard series);
and the *builder's service-failure MDBF* (Bombardier statements reported in *RAIL*, a narrower
failure population). The *wear-out window* is the last stretch of a class's observed ages over
which its incident rate rises. *Teething* is the raised failure rate of a new fleet in its first
two years, the first stage of the reliability *bathtub curve*
`[LITERATURE:https://www.londonreconnections.com/2010/the-victoria-line-bathtubs-and-breakdowns/]`.
Class codes U1-U12, S1-S5, M1, L1 are those of
[wear-underground-availability-research](wear-underground-availability-research.md) §3.

## 1. What this pass adds

The previous pass could fit no age curve for rail multiple units: every class value was a
time-budget average at an unstated age [wear-availability-curves](wear-availability-curves.md).
This pass adds measured age series: the Scorecard Fleet MDBF series (FOI-1299-2627) gives weekly
reliability for every tube fleet from 2018-19 to 2025-26, and the 2013 Panel and 2019 FOI tables
extend the window back to 2013. Three classes (U8 1973 stock, U10 1992 stock, U11 1995/96 stock)
now carry a measured decline; one class (U7 1967 stock) has a single end-of-life point and takes a
donor slope; two classes (U12 2009 stock, S5 S stock) decline by less than the engine's integer
resolution and keep their flat pairs.

## 2. Class table

Share is of the 144 passenger multiple-unit sections (143 in `New/london-underground`, one in
`New/trains/tyne-wear-cl994.dat`); counts and current values were read from the tree on 2026-12-01.
The pair is `starting_availability` / `minimum_availability` at `availability_decay_start_km` 0.

| Code | Class (members) | n | Current | Proposed | Basis | Grade | Conf. | Anchor |
|---|---|---:|---|---|---|---|---|---|
| U7 | 1967 stock (1967-tube-stock.dat) | 4 | 90/90 | **90/89** | one end-of-life point; U8 donor slope | ESTIMATE rung 4 | low | mid-life / end-of-life |
| U8 | 1973 stock (1973-tube-stock.dat) | 6 | 90/90 | **90/89** | measured wear-out slope, ages 47-51 | ESTIMATE rung 3 | low | mid-life / end-of-life |
| U10 | 1992 stock (1992-tube-stock-LU.dat) | 4 | 90/90 | **90/88** | measured decline, ages 20-34 | ESTIMATE rung 3 | low | mid-life / end-of-life |
| U11 | 1995/96 stock (1995-tube-stock.dat) | 6 | 91/91 | 91/91 (unchanged) | measured decline 0.1-0.7 points a cycle, below resolution | ESTIMATE rung 3 | low | mid-life |
| U12 | 2009 stock (2009-tube-stock.dat) | 6 | 91/91 | 91/91 (unchanged) | teething engine gap; measured decline below resolution | ESTIMATE rung 3 | low | mid-life |
| S5 | S stock (lul-s-stock.dat) | 3 | 91/91 | 91/91 (unchanged) | no measured decline at ages 2-16 | ESTIMATE rung 3 | low | mid-life |
| S4 | A, C and D stock (lul-a/lul-c/lul-d-stock.dat) | 14 | 89/89 | unchanged | gradient UNAVAILABLE (§3) | UNAVAILABLE | — | — |
| U6 | 1959/62 stock (1959-tube-stock.dat) | 4 | 88/88 | unchanged | gradient UNAVAILABLE (§3) | UNAVAILABLE | — | — |
| U9 | 1983 stock (1983-tube-stock.dat) | 6 | 88/88 | unchanged | gradient UNAVAILABLE (§3); current value is the U1-U5 interpolation | UNAVAILABLE | — | — |
| M1 | DLR P86/B92/B07 (dlr-*.dat) | 6 | 88/88 | unchanged | gradient UNAVAILABLE (§3); current value is the U1-U5 interpolation | UNAVAILABLE | — | — |

U1-U5, S1-S3 and L1 are not in this pass's rows: their values come from
[wear-availability-interpolations](wear-availability-interpolations.csv) and no gradient evidence
was sought. Sub-surface classes carry `H` = 3,429 hours a year (120,000 km at 35 km/h); tube
classes 3,636 hours (at 33 km/h).

## 3. Evidence by class

### U8 1973 stock (Piccadilly line; entered service 1975)

Scorecard Fleet MDBF, annual means of the weekly values, ages at the mid-point of each financial
year (2020-21 and 2021-22 are pandemic-distorted and excluded from fits):

| Year | 2018-19 | 2019-20 | 2020-21 | 2021-22 | 2022-23 | 2023-24 | 2024-25 | 2025-26 |
|---|---|---|---|---|---|---|---|---|
| MDBF km | 16,224 | 19,846 | 26,951 | 25,114 | 20,998 | 17,449 | 15,042 | 12,627 |
| age | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 |

Corroboration on two further measures: 42,571 km in 2013 (age 38, 2013 Panel MDBF) and
45,730 / 35,291 / 30,775 km in 2016-2018 (ages 41-43, 2019 FOI MDBF). The class is flat to age 41
and declines afterwards; the fit uses the wear-out window 2022-23 to 2025-26, where the incident
rate grows 20,998 / 12,627 = 1.663 in three years.

### U10 1992 stock (Central line; entered service 1993-95)

| Year | 2018-19 | 2019-20 | 2020-21 | 2021-22 | 2022-23 | 2023-24 | 2024-25 | 2025-26 |
|---|---|---|---|---|---|---|---|---|
| MDBF km | 6,952 | 7,751 | 11,568 | 8,416 | 7,181 | 5,166 | 4,462 | 4,491 |
| age | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |

Corroboration: 12,261 km in 2013 (age 20) and 8,893 / 8,787 / 8,530 km in 2016-2018 (ages 23-25),
so the decline runs across all three measures from age 20 to 33; the Central Line Improvement
Programme trains ran at 1,900 km in 2026/27 week 16 against the fleet's 4,491 km
`[LITERATURE:https://tfl.gov.uk/corporate/transparency/freedom-of-information/foi-request-detail?referenceId=FOI-1299-2627]`.
The wear-out window is 2022-23 to 2025-26: incident rate x 7,181 / 4,491 = 1.599 in three years.

### U7 1967 stock (Victoria line; entered service 1968)

One point: MDBF over 14,000 km at age 43 in the first half of 2010, the fleet's last full year,
measured alongside the 2009 stock's 600 km in the same TfL Rail and Underground Panel paper of 7
July 2010 `[LITERATURE:https://www.londonreconnections.com/2010/the-victoria-line-bathtubs-and-breakdowns/]`.
The paper defines neither denominator nor failure population; both fleets are on one measure, so
the 23:1 ratio of the contemporary press coverage stands `[LITERATURE:https://web.archive.org/web/20100901221711/http://www.thisislondon.co.uk/standard/article-23860358-new-victoria-line-trains-23-times-less-reliable-than-the-old-ones.do]`.
No new-build or mid-life figure was found, so the age slope is the **U8 donor slope** (same
waytype and traction, the same 120,000 km a year duty, and the same 14-day level-2 regime that
[wear-underground-availability-research](wear-underground-availability-research.md) §3 assigns to
the 1959/62, 1967 and 1973 stocks). Donor rows are `interpolated`, confidence low, and name the
donor in the comment.

### U11 1995/96 stock (Northern line 1995 stock and Jubilee line 1996 stock)

Scorecard Fleet MDBF falls over the window: Northern 21,926 (age 22) to 14,077 km (age 29);
Jubilee 1996 14,677 (age 20) to 10,027 km (age 27); earlier points 24,975 and 18,436 km in 2013
(ages 17 and 15) and 36,989 to 33,648 km for the Northern fleet in 2016-2018 (ages 20-22). The
decline is real but small in availability points (§4): 0.1 to 0.7 points per eight-year cycle.

### U12 2009 stock (Victoria line; entered service 2009-11)

The measured curve is a bathtub. New-build (age 0-1, first half of 2010): 600 km, converting to
65.1 per cent at eight hours per incident and 86.9 at one hour per incident — far below the mature
level on either assumption. Ages 2-9: 27,443 km (2013) and 31,040 / 48,039 / 42,321 km
(2016-2018), reliability growth after teething. Ages 7-17: 26,361 to 17,449 km (scorecard
series), a mild decline of 0.16 to 0.48 points per cycle. Teething is a once-per-life event the
engine's static pair cannot represent; it is recorded as an engine gap, not written to the fields.

### S5 S stock (Metropolitan, Circle, Hammersmith & City and District lines; S8 from 2010, S7 from 2012)

Scorecard Fleet MDBF: S7 25,766 (age 2) to 18,543 km (age 9-14); S8 19,431 (age 6-8) to 16,559 km
(age 14-16); flat within noise after 2022. The builder's service-failure measure shows reliability
growth: 75,000 km a failure at the end of 2014 (age about 4) to 110,000 km in December 2015 (age
about 5.5) `[LITERATURE:https://www.railmagazine.com/trains/current-trains/a-capital-pedigree]`.
Teething is documented: deliveries were suspended in November 2011 over reliability and 37 of 58
S8 trains were returned to the builder for modification in November 2012
`[LITERATURE:https://en.wikipedia.org/wiki/London_Underground_S_Stock]`. No decline to record.

### S4 A, C and D stock (District and Metropolitan lines)

Two single-date points on the 2013 Panel measure: C69/C77 stock 8,794 km at age 37-44 and D78
stock 27,346 km at age 28-35. End-of-life ratios on the builder's measure (2017): the S stock at
110,000 km a failure is about seven times the A and C stock and three times the D stock, giving
about 15,700 km (A/C) and 36,667 km (D)
`[LITERATURE:https://en.wikipedia.org/wiki/London_Underground_S_Stock]`. Two members at two ages
on two measures are not an age curve for the class; the gradient stays `UNAVAILABLE`.

### U6 1959/62 stock, U9 1983 stock, M1 Docklands Light Railway

No numeric observation was found for any of the three. U9's qualitative record is poor ("relatively
unreliable in service", generators and motors often failing, withdrawn after 14 years)
`[LITERATURE:https://en.wikipedia.org/wiki/London_Underground_1983_Stock]`, but the Hansard series
of rolling-stock delays by line for 1994-95 to 2000-01 mixes the 1983 and 1996 stocks and (to
1999-2000) the East London line 1938 stock, so it yields no clean class point
`[LITERATURE:https://api.parliament.uk/historic-hansard/written-answers/2002/jan/21/london-underground]`.
For M1, the DLR franchise regime measures departures (base target 98.4 per cent of scheduled
service), journey time, 20-minute delays, station closures and customer-facing asset availability,
not train fitness; the DLR general manager declined to give a fleet reliability statistic to the
London Assembly Transport Committee in December 2023
`[LITERATURE:https://content.tfl.gov.uk/board-20140703-part-1-item10-dlr-franchise-procurement.pdf]`.

## 4. Method and the arithmetic

**Conversion.** Each observation is a failure rate, not an availability. The conversion is the
area report's: a failure removes a train for a repair of `d` hours, so unscheduled-repair downtime
is `R = d x 120,000 / MDBF` hours a year (the class duty of 120,000 km a year), and
`availability = 100 x H / (H + L - Rrep + R)`, where `L` is the class's netted downtime and `Rrep`
its assumed repair term (U7 11.7, U8 7.3, U10 11.7, U11 7.3, U12 11.7, S5 9.9 hours a year).
`d` is 8 hours at the upper end (the report's assumption) and 1 hour at the lower end (a
two-minute delay costs minutes, not a shift), so every conversion is a band.

**Two readings of a gradient.** The *Ratio Reading* (central) keeps the researched repair level and
scales it by the measured MDBF ratio between the two ages: the incident mix, and so the mean
downtime per incident, is assumed age-invariant and the measure's level cancels. The *Absolute
Reading* (upper bound) charges `d = 8` hours to every measured incident and converts the series
directly; it overstates downtime because the scorecard counts minor delays, so it bounds the gap
from above.

**Window and cycle.** The window is the wear-out window (U8, U10) or the full observed window
(U11, U12, S5). The within-cycle drop applies the window's incident-rate growth across one
overhaul cycle of eight years (12,616 game km = 960,000 km at the class duty), following the
Class 47 precedent in [wear-availability-curves](wear-availability-curves.md): the lifetime slope
sets the within-cycle pair and the lifetime decline itself remains an engine gap.

**Worked arithmetic.** U8: incident rate x 1.663 in three years grows to x 3.88 in one cycle, so
`R` rises from 7.3 to 28.3 hours a year and `100 x 3,636 / (3,636 + 390.1 + 28.3) = 89.68`, a
0.47-point gap; the Absolute Reading is 89.30 to 88.64 over the window, 1.76 points a cycle; the
central gap is 1.11 and `floor(90.15 - 1.11) = 89`. U10: x 1.599 in three years grows to x 3.50,
`R` 11.7 to 40.9, `100 x 3,636 / (3,636 + 371.1 + 40.9) = 89.82`, gap 0.65; Absolute Reading
87.81 to 86.14, 4.45 points a cycle; central gap 2.55 and `floor(90.47 - 2.55) = 88`. U7: the
donor gap 1.11 applied to `100 x 3,636 / (3,636 + 401.8) = 90.05` gives `floor(88.94) = 89`.

**Rounding rule.** `starting_availability` keeps the researched level already in the tree;
`minimum_availability` is `floor(A - central gap)`; where the central gap is below 0.5 point the
pair stays flat and the gradient is recorded instead. U11 (0.40), U12 (0.32) and S5 (0.21) fall
below that line.

**Decay start.** No source read measures availability against distance since the last overhaul, so
`availability_decay_start_km` 0 is proposed for every pair as a labelled policy choice: the fall
covers the whole cycle. The field is absent from the underground `.dat` files, so the engine
default of 0 already applies; `starting_availability` and `minimum_availability` default to 100,
the flat branch that never decays, per the engine reading in
[wear-report-availability](wear-report-availability.md) §Correction (a minimum at or above the
start returns the start unchanged) — what the tree carried before the 2026-11-30 pass.

**Validation.** `py -3 New/ai/validate_evidence.py New/ai/cost-balancing/availability-gradient-underground-targets.csv --proposal`
was run on 2026-12-01: `rows=9 errors=0 warnings=9`. Every warning is "ESTIMATE requires
approved_by": all nine rows are `ESTIMATE`, so the write gate will require a recorded user
direction in `approved_by` before the parent applies them, as with the Class 50 rows in
[availability-gradient-class50-targets](availability-gradient-class50-targets.csv); the strict
mode reports those nine as errors until the direction exists.

**Engine gaps.** Two measured features cannot be written: the teething trough of a new fleet
(U12 65-87 against a mature 91; S5's 2011-12 episode), and the lifetime decline across overhauls
(the engine resets the pair at every overhaul). Both are recorded, not modelled.

## 5. What remains unavailable, and the route

| Class | Sought | Route |
|---|---|---|
| U6 1959/62 stock | any numeric observation | London Transport annual reports 1959-73 statistical appendices; *Underground News*; London Transport Museum LTM 36370 |
| U9 1983 stock | a class-specific failure or fitness figure 1984-98 | Jubilee line reliability returns; *Underground News*; London Transport performance reports |
| S4 A, C and D stock | a per-fleet MDBF series 2005-17 on one measure | a TfL FOI for the scorecard series by fleet for 2013-2018 (FOI-1299-2627 publishes 2018-19 onward); *Underground News* |
| M1 DLR | train-hours out of service by year | DLR franchisee maintenance returns; TfL FOI to DLRL |
| All classes | within-cycle shape (availability against distance since overhaul) | a depot return by train and date since overhaul |
| All classes | the duration of a two-minute-plus incident | a LU reliability instruction or depot time card giving average out-of-service hours per failure population |

The brief's PPP leads are closed as negatives: the PPP output measures were "principally
availability, capability and ambience" scored in Lost Customer Hours
`[LITERATURE:https://www.london.gov.uk/who-we-are/what-london-assembly-does/questions-mayor/find-an-answer/post-ppp-metronet-targets]`;
the Metronet interim review of 2004-05 reports availability only as ratios (train availability "42
per cent better year on year"; Central line reliability up "more than 150 per cent") with no level
`[LITERATURE:https://publications.parliament.uk/pa/cm200405/cmselect/cmtran/94/94we08.htm]`; and
the ASLEF and RMT memoranda to the Transport Committee of 2010 carry costs and work-cut figures,
no availability levels `[LITERATURE:https://publications.parliament.uk/pa/cm200910/cmselect/cmtran/100/100we01.htm]`.
The ARUC Schedules 9-11 negative and the Lost Customer Hours definition are already recorded in
[wear-underground-availability-research](wear-underground-availability-research.md) §1.
## 6. Open questions

- Is the Scorecard Fleet MDBF distance base train-kilometres or car-kilometres? The 2013 Panel
  definition says train kilometres; `Notes.csv` says only "kilometres operated". The ratio reading
  is unaffected; the absolute reading's level moves by the number of cars per train if the base is
  car-kilometres.
- The 2013 Panel measure gives the 1973 stock 42,571 km at age 38 and the scorecard measure
  16,224 km at age 43. Either the fleet deteriorated sharply between 2013 and 2018 or the two
  measures differ in their incident populations; this report treats them as non-comparable.
- Should a teething penalty be representable in the engine at all? A `new-build_availability`
  field or an age-scaled descriptor would carry the measured U12 trough; the current fields cannot.
- The donor slope for U7 comes from the 1973 stock, one design generation later. A measured 1967
  stock slope (London Transport annual reports 1968-80) would replace it and raise the row from
  rung 4.

## Sources

- TfL FOI-1299-2627, *London Underground Stock reliability figures*, 29 July 2026, attachments
  `Fleet MDBF.csv` (weekly scorecard MDBF by fleet, 2018-19 to 2025-26) and `Notes.csv` (measure
  definition), at
  https://tfl.gov.uk/corporate/transparency/freedom-of-information/foi-request-detail?referenceId=FOI-1299-2627
  (attachments at https://foi.tfl.gov.uk/FOI-1299-2627/). TfL FOI-1033-2627, *Tube service
  performance figures*, 28 July 2026, records that the scorecard definition changed and the
  series was reissued back to 2018-19 excluding No OK Stock incidents.
- TfL FOI-3074-1819, *Tube Train Reliability & Maintenance Costs*, 8 March 2019 (MDBF by fleet
  2016-2018), at
  https://tfl.gov.uk/corporate/transparency/freedom-of-information/foi-request-detail?referenceId=FOI-3074-1819.
- TfL Rail and Underground Panel, *Managing Director's Report*, 12 July 2013 (MDBF by line with
  the measure definition), at
  https://content.tfl.gov.uk/Item04-RUP-Managing-Directors-Report-July-2013.pdf, and *Managing
  Director's Report*, 7 July 2010 (2009 stock 600 km and 1967 stock over 14,000 km in the first
  half of 2010), quoted verbatim in London Reconnections, *The Victoria Line: Bathtubs and
  Breakdowns*, 30 July 2010, at
  https://www.londonreconnections.com/2010/the-victoria-line-bathtubs-and-breakdowns/. The 2013
  PDF was read by Exa full-text extraction because the local fetch route cannot parse PDFs.
- Ross Lydall, *New Victoria line trains '23 times less reliable' than the old ones*, Evening
  Standard, 27 July 2010, archived at
  https://web.archive.org/web/20100901221711/http://www.thisislondon.co.uk/standard/article-23860358-new-victoria-line-trains-23-times-less-reliable-than-the-old-ones.do.
- Richard Clinnick, *A capital pedigree*, RAIL 793, 3 February 2016 (S stock MDBF 75,000 to
  110,000 km a failure), at https://www.railmagazine.com/trains/current-trains/a-capital-pedigree.
- Wikipedia, *London Underground S Stock*, *London Underground 2009 Stock* and *London Underground
  1983 Stock*, read 2026-12-01 for the S8 modification episode, the 2009 stock teething and the
  1983 stock's service record; TfL Research Guide on the Jubilee line (1983 stock scrapped after
  14 years).
- Hansard, HC Deb 21 January 2002 vol 378 c565W (percentage of scheduled train kilometres
  operated by line 1995-96 to 2000-01; rolling-stock delays of over two minutes by line 1994-95 to
  2000-01), at
  https://api.parliament.uk/historic-hansard/written-answers/2002/jan/21/london-underground; and
  NERA, *A Report for The Tube Future Priorities Investigative Committee*, July 2002 (15-minute
  delays caused by rolling stock by line, 2000/01-2001/02), read by Exa full-text extraction.
- Transport Committee, *The Performance of the London Underground*, 2004-05 (Lost Customer Hours
  benchmark table), at
  https://publications.parliament.uk/pa/cm200405/cmselect/cmtran/94/94.pdf; Metronet interim
  review at https://publications.parliament.uk/pa/cm200405/cmselect/cmtran/94/94we08.htm; ASLEF
  and RMT memoranda at
  https://publications.parliament.uk/pa/cm200910/cmselect/cmtran/100/100we01.htm.
- DLR: TfL Board Item 10 *DLR Franchise Procurement* 3 July 2014; TfL Finance Committee *DLR
  Operations and Maintenance Procurement* 19 August 2024; London Assembly Transport Committee
  transcript 18 December 2023.
- Local: [wear-underground-availability-research](wear-underground-availability-research.md),
  [wear-availability-curves](wear-availability-curves.md),
  [wear-report-availability](wear-report-availability.md),
  [evidence-standards](../evidence-standards.md); `New/london-underground/*.dat` read 2026-12-01.

**Theory-of-mind audit.** Performed on this file. It checked that every term with a special
meaning (availability, active service hours, downtime hours, MDBF and its four measures, the
ratio and absolute readings, the wear-out window, teething, the class codes) is defined before
first use, that every definite reference has an antecedent, and that no statement depends on this
session. It corrected three faults before writing: an undefined "window", a level comparison
between the 2013 and 2026 MDBF measures, and the engine-default claim without its source link.
