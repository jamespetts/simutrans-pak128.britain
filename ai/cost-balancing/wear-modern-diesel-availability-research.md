---
status: draft
verified: New ex-15 working tree, 2026-11-30 (`.dat` values read this date); external sources read
  2026-11-30; no `.dat` value changed
---
# Modern diesel locomotive availability: the Class 59 and Class 66 record

**Covers:** `New/ai/cost-balancing/wear-modern-diesel-availability-research.md` and
`New/ai/cost-balancing/wear-modern-diesel-availability-rows.csv`. This report supplies the evidence
for `starting_availability` and `minimum_availability` on the modern diesel locomotive classes in
`New/trains`, and for the older classes used as the age trend. The field definition is in
[evidence-standards](../evidence-standards.md) and
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls); the examination
ladders already collected are in
[rail traction availability](wear-rail-traction-availability-research.md), and the failed
fleet-average pass is in [availability](wear-report-availability.md).

## Terms

**Availability** (the quantity the `.dat` field holds) is the share of a locomotive's *active service
time* for which it is fit for revenue traffic. **Active service time** is the time the locomotive is
scheduled to be in revenue service; it excludes depot storage, layover, maintenance and overhaul.
**Downtime** is every period in which the locomotive cannot take revenue traffic: scheduled
examinations, overhauls, unscheduled repairs, and waiting for spares or a workshop place.

**Calendar availability** is 100 × (365 − whole days unavailable) ÷ 365. It differs from the field
value whenever downtime does not fall evenly across service time and layover.

**Duty** is the annual distance and the mean end-to-end speed that together set the hours in traffic.
**Hours in traffic** are annual kilometres divided by mean end-to-end speed; they are the real-world
counterpart of the engine's active service time.

**A class** is a group of like vehicles inside a waytype and traction type that share the maintenance
regime, duty, era and technology. A **fleet fraction** is the share of a fleet unavailable at a
random instant. **A spare ratio** is the number of locomotives held above peak requirement divided
by the fleet. **A guarantee** is the availability a manufacturer or rebuilder contracted to; it is a
floor written before service, not an outturn. **A works ceiling** is 100 × (1 − works days ÷
overhaul interval in days), the highest availability obtainable if the works visit were the only
cause of unavailability. **MTBF** is mean time between failures; where a source gives kilometres
between casualties, that is a mean distance between failures. An **anchor** is a figure for a class
outside the group being valued, recorded to place the trend and bound the group; it is not a value
for the class being researched. A **rung** is the estimation-protocol level from 1 (measured) to 5
(analogical prior) in [wear-research-brief](wear-research-brief.md). Grades follow
[claim-tags](../claim-tags.md).

## 1. What the tree holds

`New/trains` contains 40 diesel locomotive sections, in the power bands the
[rail traction report](wear-rail-traction-availability-research.md) calls D1 to D7. All 40 carry
`starting_availability=100` and `minimum_availability=100`, the engine default. The overhaul interval
varies with the class: `max_distance_between_overhauls` is 3,680, 5,980, 7,452, 10,395, 13,799 or
20,791 according to the class, and the five classes 57, 66, 67, 68 and 70 carry 13,799 with
`overhaul_month_tenths=8` (0.8 of a game month, 24 days). `[CODE New ex-15 working tree, 2026-11-30]`

The modern classes in the tree are Class 56 (intro 1976), Class 58 (1982), Class 60 (1989), Class 57
(1997), Class 66 (1998), Class 67 (2000), Class 70 (2009) and Class 68 (2014). **Class 59 and Class 69
are not modelled**: no section carries either name or number. `br-cl66.dat`, `br-cl67.dat` and
`br-cl70.dat` each note `# Also class 59` against their AAR multiple-working constraint, which is the
only trace of the class in the tree. `[CODE New ex-15 working tree, 2026-11-30]`

The existing register leaves D6 (Classes 57 and 67) and D7 (Classes 66, 68 and 70) `UNAVAILABLE`,
because no first depot-level examination interval is published for any of them. This report does not
supply those intervals. It supplies measured availability for one member of each of two adjacent
generations, and it shows what the measured figures mean.

## 2. How a fleet percentage becomes the field quantity

The engine consumes the field in `vehicle_t::get_maintenance_duration()`:

```
return ((sint64)active_service_time * (sint64)(100 - availability)) / 100ll;
```

A **fleet fraction** converts exactly, in steady state: the share of a fleet unavailable at a random
instant equals the share of fleet-time spent in downtime, which is the average downtime per
locomotive. If 8 per cent of a homogeneous fleet is unavailable at every instant, each locomotive is
unavailable 8 per cent of its time, and the field value is 92. The conversion is
`field = 100 × (1 − f)`, where `f` is the fleet fraction unavailable. This is the same rule as rule 2
of [road availability](wear-road-availability-research.md), applied to locomotives.

The field and the calendar value then coincide, because a time fraction is dimensionless. They
separate only when the timing of downtime is known: downtime deliberately scheduled into layover
raises the field value above the calendar value, because the engine does not charge layover at all.
That is the likely case for the Class 59 below.

The conversion does **not** apply to a guarantee, a spare ratio, a single-date count, or a
geography-adjusted figure. Those are treated in §7.

## 3. Class table

Share is of all 40 diesel locomotive sections, so the rows sum to less than 100 per cent: the classes
below are the post-1960 Type 4 and Type 5 groups, and the Type 1 to Type 3 classes are outside this
report. A count of 0 means the class has no object in the tree.

| Code | Class | Era | Duty and technology | Members | n | Share | Value |
|---|---|---|---|---|---:|---:|---:|
| M1 | Class 59/0, dedicated aggregates flow | 1986-1996 | 482,790 km/yr, 70 km/h; EMD 16-645E3C, component exchange at Merehead | not modelled | 0 | — | 99.8 MEASURED |
| M2 | Class 66, heavy freight | 1998-2014 | 88,900 km/yr, 60 km/h; EMD 12N-710G3B, 1.6 million km rebuild | `BR-Class66` | 1 | 2.5% | 92 STATED |
| M3 | Class 68, heavy freight and passenger | 2014-2026 | 88,900 km/yr, 70 km/h; Stadler UKLight (Vossloh Eurolight) under a Train Services Agreement | `BR-Class68` | 1 | 2.5% | UNAVAILABLE |
| M4 | Class 70, heavy freight | 2009-2026 | 88,900 km/yr, 60 km/h; GE PowerHaul | `BR-Class70` | 1 | 2.5% | UNAVAILABLE |
| M5 | Class 57, re-engineered mixed traffic | 1997-2007 | 120,000 km/yr, 70 km/h; Class 47 body, EMD 645 engine | `BR-Class57` | 1 | 2.5% | UNAVAILABLE |
| M6 | Class 67, high-speed mixed traffic | 2000-2026 | 120,000 km/yr, 70 km/h; EMD 710 in a Bo-Bo body | `BR-Class67` | 1 | 2.5% | UNAVAILABLE |
| M7 | Class 56 and 58, British Type 5 | 1976-1989 | 150,000 km/yr, 70 km/h; Ruston-Paxman 12RK3ACT | `BR-Class56`, `BR-Class58` | 2 | 5.0% | UNAVAILABLE |
| M8 | Class 60, heavy Type 5 | 1989-1998 | 88,900 km/yr, 60 km/h; Mirrlees MB275T | `BR-Class60` | 1 | 2.5% | UNAVAILABLE (95 requirement only) |
| M9 | Class 47 anchor | 1962-1972 | 113,000 km/yr, 80 km/h; Sulzer 12LDA28C | `BR-Class47` | 1 | 2.5% | 65 STATED |
| M10 | Class 43 HST power car | 1976-1987 | 113,000 km/yr, 80 km/h; Paxman Valenta | `BR-Class43`, `BR-Class43Rear` | 2 | 5.0% | UNAVAILABLE |
| M11 | Class 50 anchor | 1967-1973 | 113,000 km/yr, 80 km/h; English Electric 16CSVT | `BR-Class50` | 1 | 2.5% | 84 STATED (guarantee) |
| M12 | Class 55 anchor | 1961-1967 | 150,000 km/yr, 70 km/h; Napier Deltic | `BR-Class55` | 1 | 2.5% | UNAVAILABLE |
| M13 | Class 69 conversion | 2021-2026 | not modelled; Class 56 body with Class 66 engine and control system | none | 0 | — | UNAVAILABLE |

No class exceeds a quarter of the diesel locomotive type. The duties for M2 to M6 and M8 are the D5,
D6 and D7 duties of the [rail traction report](wear-rail-traction-availability-research.md), repeated
so that the arithmetic can be followed; they are class duties, not measurements of these particular
locomotives. The M1 duty is measured (§4.1).

## 4. Measured evidence

### 4.1 Class 59: the operator's ten-year record

Foster Yeoman bought four Class 59/0 locomotives (the /0 subclass is the Foster Yeoman batch of five,
59001-59005; the first four were the 1984 order) for the Merehead stone traffic after Class 56
diagrams ran up to 40 per cent late. Brush Traction and British Rail Engineering Limited tendered and
**could not meet the 95 per cent availability Foster Yeoman demanded**; the Electro-Motive Division
could, and the order was placed on 16 November 1984. The locomotives arrived on 21 January 1986 and
began work on 17 February 1986.

| Measurement | Value | Period | Grade |
|---|---:|---|---|
| Availability demanded of tenderers | 95% | 1984-1985 | STATED |
| Availability, first year | 99.3% | 1986-1987 | MEASURED |
| Availability, ten-year average | 99.8% | 1986-1996 | MEASURED |
| Distance per locomotive, first year | 439,884 km | 1986-1987 | MEASURED |
| Distance per locomotive, ten years | 4,827,900 km | 1986-1996 | MEASURED |
| Tonnage, ten years (scope not stated) | 50 million t | 1986-1996 | MEASURED |
| Trains hauled, ten years (read as per locomotive) | 20,000 | 1986-1996 | MEASURED |
| Failures delaying a train over ten minutes (read as fleet total) | 40 | 1986-1996 | MEASURED |
| Reliability | 120,698 km per casualty (as printed) | 1986-1996 | MEASURED |
| Contemporary state-railway diesel availability | 60% | 1986-1996 | STATED |

Sources: Marsden, *Modern Locomotives Illustrated* 173, for the first year and the tender
requirement; Heavy Haul Power International, *The Track Record of Heavy Haul Power EMD General
Motors Locomotives over Ten Years*, for the ten-year record, which names Foster Yeoman as its
source.

**The distance reading.** 4,827,900 km is read as distance **per locomotive** over the ten years, for
two reasons: 4,827,900 ÷ 20,000 trains is 241 km a train, which is the length of a Merehead to
Acton or Theale stone run, and the independently measured first-year distance is 439,884 km a
locomotive. Read as a fleet total it would give 120,698 km a locomotive-year, which the first-year
measurement contradicts by a factor of four. The page does not label its totals "per locomotive", so
the reading is inferred from the arithmetic; the row notes say so.

**The reliability reading.** The printed 120,698 km per casualty is 4,827,900 ÷ 40 and cannot be
reproduced from the other figures: 40 failures over four locomotives and ten years is one failure a
locomotive-year, and one failure a year against 482,790 km a locomotive-year is 482,790 km per
casualty. The printed figure is therefore not used. What the page supports is **about one casualty a
locomotive-year**, which is the component the availability figure is built from.

**The component budget.** At 482,790 km a year and a mean speed of 70 km/h, the hours in traffic are
6,897, so the locomotive worked about 18.9 hours a day and had about five hours of layover. A
ten-year availability of 99.8 per cent is 0.73 days, or 17.5 hours, unavailable a year. One casualty
a year at 17.5 hours is a depot repair of about a day. The first-year figure of 99.3 per cent is 2.6
days, or 61 hours, which is three and a half casualties' worth and consistent with a shakedown year.
Planned examination is therefore either inside the daily five-hour layover or excluded from the
percentage; the source does not say which. That is the single largest uncertainty in the row.

**The comparison.** The same page states that "the diesel locomotives of state railway companies
achieve an average availability of 60% and reliability of less than 20,000 km/h per casualty" (the
unit is printed as km/h; kilometres are meant), and attributes the comparison to Foster Yeoman. This
is the operator's own comparison, not an independent measurement of British Rail, and it is graded
STATED. It is the figure that answers the recollection that the Class 59 was much more available than
its contemporaries. The Class 60 requirement of 1987 says 95 per cent was "far higher than any
locomotive to have been operated by British Rail at that time", which is consistent with a
contemporary fleet well below 95 per cent.

### 4.2 Class 66: the guarantee and the outturn

The Class 66 was specified and guaranteed to **95 per cent availability**, with a target of at least
**180 days mean time between failures** and **1.6 million km between major rebuilds**, equivalent to
18 years' service at the class duty, each rebuild costed at GBP 200,000. The comparison offered at
the time was the Class 47: a major overhaul every seven years at up to GBP 400,000, and **16 days
between major failures**; Wikipedia's summary of the same article adds that the Class 47 had "an
average daily availability of less than 65%". EWS's engineering director expected the fleet to better
the guaranteed 95 per cent after a shakedown period, so the 95 per cent is a floor and a forecast, not
an outturn.

The outturn comes from the operator. John Smith, founder and chief executive of GB Railfreight, told
the Institution of Mechanical Engineers Railway Division in November 2023 that the Class 66's
**headline availability from the workshop is 92 per cent**, and that this "can be more like 70% when
the location of the load is taken into account": a locomotive outshopped at Doncaster and needed at
Fort William is classed as available but is not available for that traffic. The same speaker reported
that much less Class 66 maintenance is now carried out than the manufacturer's instructions required,
after reviewing service performance, and that **reliability and availability improved** as a result,
with component exchange replacing in-workshop overhaul of engines, bogies and other assemblies.

Two further figures frame the class. Ed Burkhardt, EWS's chief executive at privatisation, wrote that
of the 1,000-plus road diesel locomotives EWS inherited "it proved impossible to keep more than
two-thirds of them operational on any given day", so the pre-1996 generation is bounded above by
66.7 per cent. And the Class 60 requirement of 1987 records that 95 per cent was far above anything
British Rail had operated.

### 4.3 The classes with no figure

| Class | What is known | Why it is not a value | Route |
|---|---|---|---|
| Class 56 | "Relatively high" maintenance needs "even amongst its contemporaries"; "somewhat uneconomic to operate in comparison to more modern types, such as the Class 66, in terms of availability or maintenance costs" | Both statements are comparative and give no percentage or time budget | A BR Trainload Freight or EWS depot availability return; the Class 69 repowering case compares donor and recipient |
| Class 58 | "Considerably more reliable than the preceding Class 56" within two years; "EWS's most reliable and consistent Type 5s" in the late 1990s | Comparative only | The same returns |
| Class 57 | Rebuilt because Class 47s had become "increasingly unreliable"; improved reliability recorded; four First Great Western examples replaced by Class 67s on the Taunton-Cardiff diagram "primarily due to unreliability" | No percentage | Brush Traction acceptance figures, or Freightliner's 1998-2001 returns |
| Class 67 | A Class 66 mechanical derivative (EMD 710 engine) in a Bo-Bo body; Transport for Wales reported in 2023 that "a lot of the problems we are having is with the interface between the Class 67 locomotives and the coaches and DVTs" | A description of a fault, not a time fraction; the Class 66 figure is an analogue, not evidence | DB Cargo UK's availability return under the Transport for Wales lease |
| Class 68 | Maintained under a Train Services Agreement; Chiltern's February 2026 market engagement names an interim agreement to 1 December 2026 and a ten-year replacement contract | The agreement's availability schedule is not published | The Chiltern Class 68 Train Services Agreement, or the 2023 TransPennine Express contract extension terms |
| Class 70 | Freightliner's early PowerHaul units are reported to have suffered availability problems until a cooling modification, while Colas Rail's later Class 70/8 units were reliable from delivery | No percentage | Freightliner's Wabtec/GE maintenance schedule, or a Colas Rail fleet return |
| Class 69 | A Class 56 body with a Class 66 engine, alternator and control system, rebuilt at Longport; not modelled in the pakset | No object, no figure | The Class 69 acceptance figures held by GB Railfreight and Progress Rail |
| Class 43 | HST power car, modelled as `BR-Class43` and `BR-Class43Rear` | A forum estimate of "80% is more normal" was read and rejected as not evidence | An InterCity or Great Western power car availability return |
| Class 55 | Five-year overhaul interval under the English Electric contract | No examination ladder and no availability return | The Deltic maintenance contract or an Eastern Region depot return |

## 5. Component and computed availability

The works visit explains very little of the unavailability in any modern class. That is the main
quantitative finding of this pass.

| Class | Works interval | Works days | Works ceiling | Measured value | Days off a year | Of which works explains |
|---|---:|---:|---:|---:|---:|---:|
| Class 47 (EWS) | 7 years | 24.3 | 99.0% | 65% | 127.8 | 3.5 days (2.7%) |
| Class 59/0 | not evidenced | — | — | 99.8% | 0.73 | unknown |
| Class 60 | 20,000 operating hours | 24 | 98.7-99.3% | 25-50% (deferred state) | 182.5-273.8 | 2.4-4.8 days |
| Class 66 | 18 years (1.6 million km) | 24 | 99.6% | 92% | 29.2 | 1.3 days (4.6%) |

The works ceiling is `100 × (1 − works days ÷ (interval years × 365))`. For the Class 66 the ceiling
is 99.63 per cent, so the 1.6-million-km rebuild accounts for 0.37 of the 8 points of unavailability
at 92 per cent. For the Class 47 it accounts for 0.95 of the 35 points. **The examination ladder and
the failure rate set the figure, not the overhaul.**

Computed field values, using the conversion in §2:

| Class | Fleet fraction unavailable `f` | Field `100 × (1 − f)` | Calendar | Days off a year `365f` | Hours off a year `8,760f` | Hours in traffic `H` | Downtime charged by the engine `H × f ÷ (1 − f)` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Class 59/0 | 0.2% | **99.8** | 99.8 | 0.73 | 17.5 | 6,897 | 13.8 |
| Class 66 (workshop) | 8.0% | **92.0** | 92.0 | 29.2 | 700.8 | 1,482 | 128.9 |
| Class 66 (geography) | 30.0% | 70.0 | 70.0 | 109.5 | 2,628.0 | 1,482 | 635.1 |
| Class 47 (EWS) | 35.0% | **65.0** | 65.0 | 127.8 | 3,066.0 | 1,413 | 760.8 |
| Class 60 (deferred) | 50-75% | 25-50 | 25-50 | 182.5-273.8 | 4,380-6,570 | 1,482 | 1,482-4,446 |

The last column is what the engine would subtract. It is smaller than the calendar hours because the
engine's denominator is service time, not the calendar: a locomotive that works 18.9 hours a day has
5.1 hours of layover in which the engine charges nothing.

## 6. Why guarantees and fleet figures are not availability

Six kinds of number were read. Only one is the field quantity.

1. **A fleet fraction over time is the field quantity**, and converts exactly in steady state (§2).
   The Class 59 ten-year figure and the Class 66 workshop figure are of this kind.
2. **A guarantee is a floor written before service.** The Class 66 95 per cent, the Class 50 84 per
   cent and the Class 60 95 per cent are contract terms. The Class 50 case shows why: the
   manufacturer was penalised for missing 84 per cent, so the outturn was below it. A guarantee is
   an upper bound on nothing and a lower bound only on the supplier's liability.
3. **A spare ratio is a fleet-sizing margin.** EWS wanted "a reserve fleet of mothballed but useable
   locos, up to 25% of the total". That is a statement about how many locomotives to own, not about
   how long any one of them is fit.
4. **A single-date count is one sample.** The October 1965 Class 47 figure of 25 per cent out of
   traffic is one month in the class's third year; the class later ran for four decades.
5. **A fleet average across a heterogeneous fleet is not a class value.** Burkhardt's two-thirds is
   the whole inherited BR diesel fleet of eight classes, from Class 20 shunters to Class 60s.
6. **A geography-adjusted figure is an operating figure.** The 70 per cent includes a constraint the
   engine does not model: the locomotive is fit, but not where the traffic is. It is reported as the
   lower bound of the Class 66 bracket and is not the field quantity.

One further caution applies to every figure here. A fleet availability percentage counts a fit but
idle locomotive as available, and the engine does too, so the two agree on that point; they differ
only in the denominator. The conversion in §2 assumes that downtime falls in proportion to service
and layover time. Where an operator schedules examinations into the layover window, the field value
is higher than the fleet fraction, which is the likely explanation of the Class 59 result.

## 7. The age trend

| Introduction | Class | Value | What the figure measures |
|---:|---|---:|---|
| 1962 | Class 47 | 65% | Average daily fleet availability, EWS, 1996-2007 |
| 1961-1967 | Classes 55, 50 | 84% (Class 50) | Manufacturer's guarantee under the lease |
| 1976-1982 | Classes 56, 58, 43 | — | No figure |
| 1986 | Class 59 | 99.3%, 99.8% | Fleet availability, dedicated flow, four locomotives |
| 1989 | Class 60 | 95% requirement; 25-50% deferred | Requirement; deferred-overhaul state |
| 1998 | Class 66 | 95% guarantee; 92% outturn; 70% effective | Guarantee; workshop availability; geography-adjusted |
| 2009-2014 | Classes 70, 68 | — | No figure |

**The measured data do not support a trend in introduction year.** The Class 59 of 1986 is the most
available locomotive in the record, above the Class 66 of 1998. What the data support is a step
between two regimes: the British Rail generation, measured at 65 per cent for the Class 47 and bounded
above at 66.7 per cent for the inherited fleet, with one contractual floor of 84 per cent for the
Class 50; and the EMD two-stroke generation at 92 to 99.8 per cent. The Class 59 is the higher of the
two because it was a four-locomotive fleet on a single dedicated flow with no spare, so a failed
locomotive cost a train immediately and the operator had every reason to keep the figure at 99.8 per
cent; the Class 66 is a 480-locomotive fleet spread across five operators, with a spare margin and a
geography problem.

Interpolation between those two anchors is therefore safe for nothing except a statement of the
regime. The classes without a figure cannot be placed on the line between the 1960s British classes
and the EMD classes by date alone, because the Class 57 is a rebuilt Class 47 and the Class 67 is a
Class 66 derivative: their position on the line is a question about which regime they inherit, and
that is what the missing operator figures would settle.

## 8. Recommended values

**Applied 2026-11-30.** These are fleet measures, so the works overhaul cannot be netted out of them;
the engine's own overhaul time is short relative to the cycle for the two classes the pakset
models, so the double count is below one point. Class 47 takes the curve pair 76/71 and Class 66
95/93; Class 59 and Class 69 have no pakset object. The rows are in
`wear-availability-targets.csv` and the record is
[dat-pass-2026-11-30](dat-pass-2026-11-30.md).

The only value this pass proposes for application to a modern class is the Class 66. Every other
modern class stays `UNAVAILABLE` at the engine default of 100.

| Object | Class | Value | Grade | Rung | Tree now |
|---|---|---:|---|---:|---|
| `BR-Class66` | M2, Class 66, 1 of 40 (2.5%) | 92 | STATED | — | 100 |
| `BR-Class68` | M3, Class 68, 1 of 40 (2.5%) | UNAVAILABLE | — | — | 100 |
| `BR-Class70` | M4, Class 70, 1 of 40 (2.5%) | UNAVAILABLE | — | — | 100 |
| `BR-Class57` | M5, Class 57, 1 of 40 (2.5%) | UNAVAILABLE | — | — | 100 |
| `BR-Class67` | M6, Class 67, 1 of 40 (2.5%) | UNAVAILABLE | — | — | 100 |
| `BR-Class56`, `BR-Class58` | M7, 2 of 40 (5.0%) | UNAVAILABLE | — | — | 100 |
| `BR-Class60` | M8, 1 of 40 (2.5%) | UNAVAILABLE | — | — | 100 |
| `BR-Class47` | M9, 1 of 40 (2.5%) | 65 | STATED | — | 100 |
| `BR-Class50` | M11, 1 of 40 (2.5%) | UNAVAILABLE (84 guarantee only) | — | — | 100 |

The Class 66 row is the one proposed change: `starting_availability=92` and
`minimum_availability=92`, a flat level, because no source measures availability against distance
since the last overhaul. The 92 is the workshop headline, not the 70 per cent geography figure,
because the engine does not model the position of the load. The row is `STATED` rather than `DERIVED`
because the operator stated the percentage and the pass did not build it from an examination ladder.

The Class 47 and Class 50 rows are anchors, not proposals for those objects: the existing
[availability register](wear-rows-availability.csv) already carries them, and they are restated here
so the trend can be read in one place.

The register's columns predate the target schema in [evidence-standards](../evidence-standards.md).
It therefore carries the class name in `subclass`, the scope and share at the start of `basis`, and
the share again in `notes`. A target file derived from it must add `class_scope`, `class_share`,
`conversion` and `status` as separate columns before `validate_evidence.py` and
`dat_pass.py --require-evidence` are run.

## 9. What would move each row

| Row | Most sensitive to | Effect |
|---|---|---|
| Class 66 | the period the 92 per cent covers, and whether examinations sit inside it | A 95 per cent outturn gives 18.3 days off a year; a 90 per cent outturn gives 36.5. The point moves a point for every point the operator figure moves. |
| Class 59 | whether planned examination is inside or outside the 99.8 per cent | If examinations are excluded, the field value is below 99.8 by the examination share, which is unmeasured. |
| Class 47 | whether the 65 per cent is a fleet average or a bad month | The source says "less than 65%", so 65 is an upper bound; the true figure is lower. |
| Class 60 | the 20,000-hour works interval converted to years | At 4,000 hours a year the works is 24 days every 5 years, or 4.8 days a year; at 2,000 hours a year it is 24 days every 10 years, or 2.4 days a year. The deferred state is not a cycle. |
| Class 57, 67, 68, 70 | one operator availability return each | Any of the four would replace `UNAVAILABLE` with a `STATED` value and remove the largest gap in the modern range. |

The single change that would improve the most rows is a **depot availability return by locomotive and
date since overhaul** from any one of DB Cargo UK, Freightliner, GB Railfreight, Direct Rail Services
or Colas Rail. It would give the Class 66 outturn by month, the Class 68 and Class 70 figures, and the
decay shape that `availability_decay_start_km` needs.

## 10. Access limit

The built-in `websearch` tool returned HTTP 402, "You have exceeded your credits limit", on
2026-11-30, so no Exa search was available. The DuckDuckGo HTML endpoint was used as a free index and
every page it named was fetched and read; a search result was not treated as evidence. The following
were read and are recorded here so that the next pass does not pay for them twice:

- **Not readable.** The *Modern Railways* article "Class 60 availability soars" (premium
  subscriber only; the headline is visible, the figure is not). The *Railway Gazette* /
  *Rail Business UK* Class 67 article is readable but carries no percentage. `bidstats.uk` returned
  HTTP 403. The 1985-86 railway press itself was not reachable: *Modern Railways*, *Railway Gazette
  International* and *The Railway Magazine* for 1985-86 are not digitised in a readable form, and the
  Internet Archive copies of the periodicals are lending-restricted, the condition recorded in
  [availability](wear-report-availability.md).
- **Read.** The archived Heavy Haul Power International track-record page (8 October 2007); the
  archived *Railway Gazette International* article of 1 April 1998; *Rail Engineer* of 15 February
  2024 and 26 August 2021; *RAIL* 796 of 16 March 2016; `railmagazine.com` of 21 August 2013; and the
  Wikipedia articles for Classes 56, 57, 58, 59, 60, 66, 67, 68 and 70, each read through the raw
  wikitext so that the citations could be checked.
- **Rejected.** A RailUK Forums post giving "80%" as normal HST power car availability, because a
  forum post is not a measurement.

## 11. Open questions

1. **Does the engine intend `active_service_time` to include layover?** If it does, the Class 59
   conversion changes: 18.9 hours of traffic plus 5.1 hours of layover gives 24 hours of denominator,
   and the field value falls. The class value is unaffected in percentage terms only because the
   fleet fraction is dimensionless; the hours charged are affected.
2. **Should a class with a published guarantee be set to the guarantee when no outturn exists?** The
   Class 60 and the Class 50 have guarantees and no outturns. This report refuses them, in line with
   [evidence-standards](../evidence-standards.md), but the resulting default of 100 is further from
   the truth than 95 would be.
3. **Is a 480-locomotive fleet's availability a class value at all?** The Class 66 is one class by
   maintenance regime, but its five operator fleets have different duties. A per-operator split would
   give five classes of unequal size, one of which would still be a type average.
4. **Why is the Class 59 absent from the pakset?** It is the highest-availability diesel locomotive in
   the British record and it introduced the regime the Class 66 inherited. Its absence means the
   pakset cannot represent the 1986 step at all.

## Sources

- Marsden, Colin J., "The Class 59s", *Modern Locomotives Illustrated* 173 (October-November 2008),
  Key Publishing, Stamford, pp. 5-9. Tender requirement and first-year availability, read via
  https://en.wikipedia.org/wiki/British_Rail_Class_59.
- Heavy Haul Power International, "The Track Record of Heavy Haul Power EMD General Motors
  Locomotives over Ten Years", Erfurt, archived 8 October 2007 at
  https://web.archive.org/web/20071008091653/http://www.hhpi.org/track_record.htm. Ten-year
  availability, distance, failures and the state-railway comparison; the page names Foster Yeoman as
  its source.
- "EWS workhorses will deliver savings", *Railway Gazette International*, 1 April 1998, archived at
  https://web.archive.org/web/20200302145922/https://www.railwaygazette.com/news/ews-workhorses-will-deliver-savings/27540.article.
  Guarantee, MTBF target, rebuild interval and the Class 47 comparison.
- Dobell, Malcolm, "Whole Life Cost Optimisation: main line passenger and freight", *Rail Engineer*,
  15 February 2024, https://www.railengineer.co.uk/whole-life-cost-optimisation-main-line-passenger-and-freight/.
  The GB Railfreight 92 per cent and 70 per cent figures and the maintenance review.
- Dobell, Malcolm, "56+66=69 (or 56 plus 66 equals 69)", *Rail Engineer*, 26 August 2021,
  https://www.railengineer.co.uk/566669-or-56-plus-66-equals-69/. The Class 69 conversion.
- Clinnick, Richard, "Class '66s' 'clickety-clicked' for UK freight", *RAIL* 796, 16 March 2016,
  https://www.railmagazine.com/operations/freight/class-66s-clickety-clicked-for-uk-freight.
  Burkhardt's "two-thirds" statement.
- Clinnick, Richard, "The resurgent '60s'", *RAIL*, 21 August 2013,
  https://www.railmagazine.com/trains/current-trains/the-resurgent-60s. The 95 per cent requirement,
  the 20,000-hour works point and the "four in traffic" state.
- "Reliability headaches hinder Welsh train fleet renewal", *Rail Business UK*, 14 February 2023,
  https://www.railwaygazette.com/uk/reliability-headaches-hinder-welsh-train-fleet-renewal/63538.article.
  The Class 67 interface problem.
- "Class 68 Lead Train Services Agreement Provider", Find a Tender notice 2026/S 000-024381,
  published 11 February 2026, https://www.find-tender.service.gov.uk/Notice/024381-2026. The Class 68
  maintenance structure.
- Wikipedia articles read on 2026-11-30 through the raw wikitext: *British Rail Class 56*,
  *British Rail Class 57*, *British Rail Class 58*, *British Rail Class 59*, *British Rail Class 60*,
  *British Rail Class 66*, *British Rail Class 67*, *British Rail Class 68*, *British Rail Class 70
  (diesel)*.
- Applied `.dat` values: `New/trains`, working tree, 2026-11-30.

**Theory-of-mind audit.** Performed, twice: once on the draft and once on the written files. It
checked that every term with a special meaning is defined before first use (availability, active
service time, duty, class, fleet fraction, spare ratio, guarantee, works ceiling, MTBF, anchor, rung),
that every definite reference has an antecedent, that the class table states its denominator of 40
sections, and that no statement depends on having watched this session. It found six faults, all
corrected: the first draft called the Class 59 figure "the best in the record" without saying what the
record contains; it gave the 120,698 km per casualty as a usable reliability figure without showing
that the arithmetic contradicts it; the computed table charged downtime against the calendar, which
mixes denominators; the recommended table gave the Class 66 value without saying that the engine does
not model the position of the load; the works-days column gave the Class 47 figure on the Class 66 row;
and the trend paragraph said the British Rail generation was "at or below about 65 per cent" when the
Class 50 guarantee is 84 per cent. The re-read also replaced a claim about the Internet Archive
full-text endpoint, which this pass did not test, with the lending restriction that the earlier pass
recorded.
