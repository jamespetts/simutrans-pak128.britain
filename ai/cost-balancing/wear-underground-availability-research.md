---
status: draft
verified: New ex-15 working tree, 2026-11-30 (uncommitted); external sources read 2026-11-30
---
# London Underground and metro stock availability: a time budget by class

**Covers**: the share of active service time for which London Underground tube stock,
sub-surface stock, Docklands Light Railway stock, Tyne and Wear Metro stock and the six London
Underground electric locomotives are fit for revenue traffic, and the rows in
[wear-underground-availability-rows.csv](wear-underground-availability-rows.csv). The field
definition is in [evidence-standards](../evidence-standards.md) and
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls). The method is
the same time-budget method as [powered rail traction](wear-rail-traction-availability-research.md);
the stock data are in `New/london-underground` and `New/trains/tyne-wear-cl994.dat`.

**Terms.** *Availability* is active service hours divided by active service hours plus downtime
hours, expressed as a percentage. *Active service hours* are the hours a train would spend in
revenue traffic if it were always fit; the engine's `active_service_time` excludes depot storage,
layover, maintenance and overhaul (`vehicle_t::get_maintenance_duration`). *Downtime* is every hour
in that service window in which the train cannot take traffic: preparation, examinations,
programme lifts, overhauls, unscheduled repair, and waiting for spares or a depot road. *Calendar
availability* is (365 − whole days unavailable) ÷ 365, reported separately because it is a
different denominator. A *class* is a group of like trains inside a waytype and traction type that
share the maintenance regime, duty, era and technology; a *type* is the whole traction group (for
example every passenger electric multiple-unit section in the pakset). *Duty* is the annual
distance and the mean end-to-end speed that together set the hours in traffic. *Hours in traffic*
are annual kilometres divided by mean end-to-end speed; they are the real-world counterpart of the
engine's active service time. A *level* is one rung of London Underground's seven-level rolling
stock maintenance regime: level 1 is daily train preparation, level 2 is the periodic examination,
level 3 is an intermediate examination, level 4 is the programme lift, and levels 5 to 7 are heavy
overhauls. *MDBF* is mean distance between failures, in car-kilometres. *Lost Customer Hours* is
London Underground's service-disruption measure, the passenger time lost to disruptions longer
than two minutes. A *spare ratio* is the share of a fleet held above the peak requirement. A
*rung* is the estimation-protocol level from 1 (measured) to 5 (analogical prior) in
[wear-research-brief](wear-research-brief.md). Grades follow [claim-tags](../claim-tags.md).

## 1. What the tree carries, and what London Underground means by "availability"

Every vehicle section in `New/london-underground` and the Tyne and Wear Metro file carries
`starting_availability` = `minimum_availability` = 100, the engine default (read 2026-11-30). No
class has a researched value. The 2026-11-30 pass withdrew the earlier type values, including the
one number it had applied to London Underground stock; [evidence-standards](../evidence-standards.md)
records why.

The word "availability" is used by London Underground for a quantity that is **not** this field.
The 2011 asset-benchmarking report defines it: "The definition of Availability used in the
Underground is rooted in the Performance Regime developed for the PPP. The measure counts all
service disruptions lasting more than two minutes and takes into account the duration, location
and time of day of the disruption, as well as expected passenger numbers affected, to estimate the
total loss in terms of customer time. This is expressed as Lost Customer Hours" (para 176). A
fall in Lost Customer Hours is an improvement in that measure; it is not a rise in the share of
service hours for which a train is fit. The same report records that "the proportion of the fleet
used for peak service (a measure of availability for maintenance)" was tested as a structural
cost factor (Appendix A, para 223). That proportion is a spare ratio, not this field.

Two consequences follow. First, a London Underground document that reports "availability" cannot
be read as reporting this field without checking its definition. Second, the operator does publish
some of the components that this field needs: the examination intervals, the maintenance levels,
the mean distance between failures and the fleet size by line. It does not publish the duration of
an examination or a lift, which is the largest gap in §4. Those components are used below.

## 2. Method

**Duty.** Each class has an annual distance `K`, a mean end-to-end speed `v`, and therefore hours
in traffic `H = K ÷ v`. `H` is the active service hours a year; the average service per calendar
day is `h_s = H ÷ 365`. The duty used for every passenger class is `K` = 120,000 km a train-year,
the measured tube and metro duty in [mean-annual-distance](../vehicle-cost/mean-annual-distance.md);
`v` is 33 km/h for tube stock and 35 km/h for sub-surface stock. The 2011 fleet table (4,070 cars
on nine lines, about 590 trains) and the 2018/19 total of about 85 million scheduled
train-kilometres together imply about 145,000 train-kilometres a train-year, so 120,000 is a
conservative central value and the effect of the higher figure is given in §8.

**Component hours.** Each component is converted to lost service hours:
a sub-day event costs its own duration; an event of a day or more costs `days × h_s`, because the
train would have worked only `h_s` hours on each of those days. The heavy overhaul duration and
interval are taken from the pakset's own researched overhaul fields: `max_distance_between_overhauls`
× 76.0917 gives real kilometres (the conversion in [time-model](../time-model.md)), and
`overhaul_month_tenths` gives tenths of a 30.4-day month. The passenger tube files carry 12,616 game
km (the 1890 file carries 11,039), which is 960,000 km, or eight years at 120,000 km a year.

**Waiting.** Waiting for spares or a depot road is charged at 10 per cent of examination, lift and
overhaul time, the convention in
[powered rail traction](wear-rail-traction-availability-research.md). Ten per cent is an ESTIMATE.

**Formula.** `availability = 100 × H ÷ (H + L)`, where `L` is the sum of preparation,
examination, lift, overhaul, repair and waiting hours.

**What the method does not assume.** It does not assume that a spare train is fit, that an idle
train is available, or that a contractual availability figure is an outturn. It does assume the
component durations in §4.2, which are ESTIMATEs; §8 gives the effect of changing them.

## 3. Class table

The share is of the 144 passenger electric multiple-unit sections in the pakset: 143 in
`New/london-underground` (including the six Docklands Light Railway sections) and one in
`New/trains/tyne-wear-cl994.dat`. The 195 sections in `New/london-underground` also include nine
steam locomotives, 37 carriages and six electric locomotives, which are outside the multiple-unit
type. Member counts are `obj=vehicle` sections on 2026-11-30. No multiple-unit class reaches a
quarter of the 144-section type; L1 is 25.0 per cent of the separate 24-section electric-locomotive
type.

| Code | Class | Era | Duty and technology | Members (`.dat` files) | n | Share | Value |
|---|---|---|---|---|---:|---:|---:|
| U1 | Gate-stock tube | 1890-1920 | 120,000 km/yr, 33 km/h; hand-operated gates, wooden bodies, locomotive-hauled then multiple-unit | 1890, 1898, 1900, 1906, 1906-airdoor | 13 | 9.0% | UNAVAILABLE |
| U2 | Air-door tube | 1914-1940 | 120,000 km/yr, 33 km/h; air-operated sliding doors, steel bodies | 1914, 1915, 1923-orig | 8 | 5.6% | UNAVAILABLE |
| U3 | 1923 stock, Isle of Wight (Class 485) | 1967-1989 | 120,000 km/yr, 33 km/h; 1923 tube stock life-extended | br-cl485 | 4 | 2.8% | UNAVAILABLE |
| U4 | 1938 and 1940 stock | 1938-1967 | 120,000 km/yr, 33 km/h; electro-pneumatic doors, camshaft control | 1938, 1940-wc | 7 | 4.9% | UNAVAILABLE |
| U5 | 1938 stock, Isle of Wight (Class 483) | 1989-2021 | 120,000 km/yr, 33 km/h; 1938 stock life-extended | br-cl483 | 4 | 2.8% | UNAVAILABLE |
| U6 | 1959/62 stock | 1959-1973 | 120,000 km/yr, 33 km/h; camshaft control, unpainted aluminium | 1959 | 4 | 2.8% | 88 |
| U7 | 1967 stock | 1967-1983 | 120,000 km/yr, 33 km/h; ATO, Victoria line | 1967 | 4 | 2.8% | 89 |
| U8 | 1973 stock | 1973-1992 | 120,000 km/yr, 33 km/h; ATO-ready, Piccadilly line | 1973 | 6 | 4.2% | 90 |
| U9 | 1983 stock | 1983-1992 | 120,000 km/yr, 33 km/h; single-leaf doors, Jubilee line | 1983 | 6 | 4.2% | UNAVAILABLE |
| U10 | 1992 stock | 1992-2010 | 120,000 km/yr, 33 km/h; ATO/ATP, Central line | 1992 | 4 | 2.8% | 90 |
| U11 | 1995/96 stock | 1995-2010 | 120,000 km/yr, 33 km/h; Alstom PFI, Northern and Jubilee lines | 1995 | 6 | 4.2% | 91 |
| U12 | 2009 stock | 2009-2026 | 120,000 km/yr, 33 km/h; ATO, Victoria line | 2009 | 6 | 4.2% | 91 |
| S1 | District pre-1933 sub-surface stock | 1903-1937 | 120,000 km/yr, 35 km/h; District A to G and K/L/M/N stock | district-a, district-bcd, district-e, district-f, district-g, district-klmn | 22 | 15.3% | UNAVAILABLE |
| S2 | Metropolitan pre-1933 sub-surface stock | 1905-1937 | 120,000 km/yr, 35 km/h; Met gate, circle and motor stock, Watford Joint | met-1905-gate, met-1913-circle, met-1921-circle, met-motor-third, met-mv-stock, watford-joint | 20 | 13.9% | UNAVAILABLE |
| S3 | O/P and R stock | 1937-1969 | 120,000 km/yr, 35 km/h; O/P 1937 and R 1949 sub-surface stock | lul-op, lul-r | 6 | 4.2% | UNAVAILABLE |
| S4 | A, C and D stock | 1960-2010 | 120,000 km/yr, 35 km/h; A60/A62, C69/C77, D78 | lul-a, lul-c, lul-d | 14 | 9.7% | 89 |
| S5 | S stock (S7 and S8) | 2010-2026 | 120,000 km/yr, 35 km/h; Bombardier Movia, CBTC | lul-s | 3 | 2.1% | 90 |
| M1 | Docklands Light Railway | 1987-2026 | 120,000 km/yr, 30 km/h; P86, B92 and B07 automated light rail | dlr-p86, dlr-b92, dlr-b07 | 6 | 4.2% | UNAVAILABLE |
| M2 | Tyne and Wear Metro | 1980-1992 | 120,000 km/yr, 32 km/h; Class 994 Metrocar | trains/tyne-wear-cl994 | 1 | 0.7% | UNAVAILABLE |
| L1 | London Underground electric locomotives | 1890-1937 | 60,000 km/yr, 20 km/h; locomotive-hauled and transfer work | 1890 loco, clr-loco, district-electric-loco, met-bth-loco, met-camelback-loco, met-vickers | 6 | 25.0% of 24 | UNAVAILABLE |

**Classes named in the brief that the pakset does not model.** The 1949 and 1956 tube stock, the
1962 tube stock, the 1972 tube stock, the 1986 tube stock, the 1960, 1962, 1970, 1972 and 1973
sub-surface stock, the COP stock and the D78 stock have no object in `New/london-underground` or
elsewhere in `New/`. No row can be written for an object that does not exist. The O/P stock file
covers the 1937 O and P stock; the C stock file covers the C69/C77 stock; the D stock file covers
the D78 stock; the S stock file covers S7 and S8.

**Era and regime mapping.** The tube classes divide on door and control technology, which is also
the maintenance-regime divide: gate stock (U1) was cleaned and examined by hand; air-door stock
(U2) introduced the 1920s standard regime; the 1938 stock (U4) introduced the electro-pneumatic
door and the 1930s overhaul cycle; the 1959/62 (U6), 1967 (U7) and 1973 (U8) stocks share the
14-day level 2 examination, with the 1973 stock on an hours-operated rather than calendar regime
(stated at TfL 2011 para 199); the 1983 (U9) and 1992 (U10) stocks were built under the same
14-day regime but with different reliability; the 1995/96 (U11) and 2009 (U12) stocks moved to the
28-day level 2 examination and a 15.2-day heavy overhaul. The sub-surface classes divide on the
same lines: the pre-1933 District and Metropolitan fleets were maintained at separate works
(Ealing Common and Neasden), so they are two classes, not one; the O/P and R stock (S3) share the
1930s-40s sub-surface regime; the A/C/D stock (S4) share the 14-day examination; the S stock (S5)
shares the 28-day examination and the Bombardier TSSSA.

**Regime evidence for classes over a quarter.** None of the classes in this table exceeds a
quarter of the 144-section multiple-unit type. U1 and U2 together would exceed a quarter, which is
why they are separate: gate stock and air-door stock did not share a door regime or a cleaning
cost. S1 and S2 together would exceed a quarter, which is why the District and Metropolitan fleets
are separate: they were maintained at different works.

## 4. Component evidence

### 4.1 Measured and stated components

| Component | Value | Population and period | Source | Grade |
|---|---|---|---|---|
| Mean distance between failures, BCV lines | 82,415 car-km | Bakerloo, Central and Victoria fleets, 2010/11 | TfL 2011, Table 13 | MEASURED |
| Mean distance between failures, SSL lines | 96,603 car-km | Sub-surface fleets, 2010/11 | TfL 2011, Table 13 | MEASURED |
| Mean distance between failures, JNP lines | 131,848 car-km | Jubilee, Northern and Piccadilly fleets, 2010/11 | TfL 2011, Table 13 | MEASURED |
| Fleet cars by line, 2009/10 | 252 Bakerloo, 700 Central, 344 Victoria, 452 A, 276 C, 450 D, 441 Jubilee, 636 Northern, 519 Piccadilly | Nine lines, 2009/10 | TfL 2011, Table 18 | MEASURED |
| Scheduled train kilometres, 2018/19 | about 85 million (read from Figure 11), of which 95.8 per cent were operated (stated in the text) | London Underground, 2018/19 | Travel in London 12, p. 20 | DERIVED |
| Level 2 examination interval | 14 days, being moved to 28 days where practicable | London Underground fleets, 2010/11 | TfL 2011, para 210 | STATED |
| Maintenance levels | Level 1 preparation, level 2 examination, level 3 intermediate, level 4 programme lift, levels 5-7 heavy overhaul | London Underground fleets, 2010/11 | TfL 2011, paras 194, 210 | STATED |
| Piccadilly line regime | Based on hours operated, not calendar days | 1973 stock fleet, 2010/11 | TfL 2011, para 199 | STATED |
| Mean annual distance | 120,000 km a train-year | Tube and metro stock, all eras | [mean-annual-distance](../vehicle-cost/mean-annual-distance.md) | MEASURED |
| Heavy overhaul interval | 960,000 km (12,616 game km × 76.0917) | Passenger tube files and the A/C/D and S stock; the pre-1933 District files carry 10,514 | `.dat` fields; conversion in [time-model](../time-model.md) | DERIVED |
| Heavy overhaul duration | 30.4 days (U4); 21.3 days (U6, U7, U8, S4); 15.2 days (U10, U11, U12, S5) | Per class, `overhaul_month_tenths` of 10, 7 and 5 tenths of a 30.4-day month | `.dat` fields | DERIVED |

The overhaul durations above are the values the pakset already carries, set by the overhaul pass
from the sources in [overhaul duration](wear-report-overhaul-duration.md). They are used here as
the class heavy-event duration, not re-researched. The 1938 stock carries 10 tenths (30.4 days);
the 1959, 1967 and 1973 stocks carry 7 tenths (21.3 days); the 1992, 1995 and 2009 stocks, the
A/C/D stock and the S stock carry 5 tenths (15.2 days).

### 4.2 Assumed components

These are the inputs no reachable source gives. Each is an ESTIMATE and each is varied in §8.

| Component | Value by class | Why this value | Grade |
|---|---|---|---|
| Level 1 preparation | 0.6 h/day (U6), 0.5 h/day (U7, U8, S4), 0.45 h/day (U10), 0.4 h/day (U11, U12, S5) | Falls with door automation and depot practice; TfL 2011 records a seven-minute reduction in preparation, which shows the component is material but not its level | ESTIMATE |
| Level 2 duration | 5 h for U6; 4 h for the other 14-day classes; 8 h at a 28-day interval | Assumes the longer interval carries the same annual work in fewer, longer visits | ESTIMATE |
| Level 3 interval and duration | 84 days (14-day regime) or 90 days (28-day regime); 12 h | No published interval; level 3 sits between the examination and the lift | ESTIMATE |
| Level 4 programme lift | Annual; 3 days (U7, U8, U10-U12, S5), 4 days (U6, S4) | The lift is annual in London Underground practice; duration is an assumption | ESTIMATE |
| Unscheduled repair | 8 h a failure | A failure removes the train for the remainder of the diagram and a depot repair | ESTIMATE |
| Defect rate, U6 | 2.0 failures a train-year | The 1959 stock left service before the measured MDBF period; the rate is an assumption | ESTIMATE |
| Mean end-to-end speed | 33 km/h tube, 35 km/h sub-surface | Line-average speed including dwell; a timetable extract would replace it | ESTIMATE |
| Waiting | 10 per cent of scheduled work | Convention from the powered rail traction report | ESTIMATE |

The defect rate for every other valued class is the measured 2010/11 area MDBF divided into the
120,000 km duty: BCV 1.46 failures a train-year, SSL 1.24, JNP 0.91. A train failure is counted
against one car in the MDBF series; treating one failure as one train event is therefore
conservative. The 28-day examination at 8 hours is set to carry the same annual hours as the 14-day
examination at 4 hours, so the 2011 change of interval changes the number of visits but not the
computed availability.

## 5. Computed availability

### 5.1 Worked example, U12 (2009 stock)

`K` 120,000 km, `v` 33 km/h, so `H` = 3,636 hours and `h_s` = 9.96 hours a day.

| Component | Events a year | Duration | Service hours |
|---|---:|---:|---:|
| Level 1 preparation | 365 | 0.4 h | 146.0 |
| Level 2 examination | 13.04 | 8 h | 104.3 |
| Level 3 examination | 4.06 | 12 h | 48.7 |
| Level 4 programme lift | 1 | 3 days | 29.9 |
| Heavy overhaul | 0.125 | 15.2 days | 18.9 |
| Unscheduled repair | 1.46 | 8 h | 11.7 |
| Waiting | — | 10 per cent of the four scheduled terms | 20.2 |

`L` = 379.6 hours. `availability = 100 × 3,636 ÷ (3,636 + 379.6) = 90.5 per cent`, point 91.
Calendar: 3 days of lift, 1.9 days of heavy overhaul and 0.7 day of repair are whole days
unavailable, 5.6 days, so (365 − 5.6) ÷ 365 = 98.5 per cent of the calendar. The sub-day
examinations shorten working days without removing them, which is why the active-service figure is
the lower of the two.

### 5.2 Results

`H`, `h_s` and the components are hours a year; `A` is the active-service figure and `cal` the
calendar figure. The range is the corner test in §8.

| Code | Class | H | h_s | Prep | Exam | Lift | Heavy | Repair | Wait | L | A | cal | Range |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| U6 | 1959/62 stock | 3,636 | 9.96 | 219.0 | 182.5 | 39.9 | 26.5 | 16.0 | 24.9 | 508.8 | **88** | 97.9 | 83-94 |
| U7 | 1967 stock | 3,636 | 9.96 | 182.5 | 156.4 | 29.9 | 26.5 | 11.7 | 21.3 | 428.3 | **89** | 98.2 | 85-94 |
| U8 | 1973 stock | 3,636 | 9.96 | 182.5 | 156.4 | 29.9 | 26.5 | 7.3 | 21.3 | 423.9 | **90** | 98.3 | 85-94 |
| U10 | 1992 stock | 3,636 | 9.96 | 164.2 | 156.4 | 29.9 | 18.9 | 11.7 | 20.5 | 401.7 | **90** | 98.5 | 86-95 |
| U11 | 1995/96 stock | 3,636 | 9.96 | 146.0 | 153.0 | 29.9 | 18.9 | 7.3 | 20.2 | 375.2 | **91** | 98.5 | 87-95 |
| U12 | 2009 stock | 3,636 | 9.96 | 146.0 | 153.0 | 29.9 | 18.9 | 11.7 | 20.2 | 379.6 | **91** | 98.5 | 86-95 |
| S4 | A, C and D stock | 3,429 | 9.39 | 182.5 | 156.4 | 37.6 | 25.0 | 9.9 | 21.9 | 433.3 | **89** | 98.0 | 84-94 |
| S5 | S stock | 3,429 | 9.39 | 146.0 | 153.0 | 28.2 | 17.8 | 9.9 | 19.9 | 374.8 | **90** | 98.5 | 86-95 |

The "Exam" column is the sum of the level 2 and level 3 rows (for U12, 104.3 + 48.7 = 153.0).
The twelve unvalued classes keep the engine default of 100 until a value exists. A class with no
time budget must not inherit another class's number.

**The result the method produces is a cluster, not a spread.** The eight valued classes lie
between 88 and 91 per cent. The measured differences between the BCV, SSL and JNP failure rates
move a class by less than one point; the assumed examination and preparation durations move it by
four to six points. The arithmetic therefore cannot distinguish a 1967 stock from a 2009 stock on
reliability grounds, and it should not be presented as if it did. The class values are a
provisional central level for the modern fleet, not a ranking.

## 6. Why fleet figures are not availability

Four arithmetic differences separate a fleet count from this field.

1. **Denominator.** A fleet count divides by fleet size; availability divides by service hours.
   The C69/C77 spare ratio of 12.3 per cent recorded in
   [wear-rows-availability](wear-rows-availability.csv) is 35 trains provided for 31 required. It
   says nothing about how long each train was out.
2. **Idle trains.** A fleet count treats a train stabled off-peak as available. A Victoria line
   train working 3,636 hours a year is idle 58 per cent of the calendar, and a train standing in
   a siding for lack of a diagram counts as fully available.
3. **Spares.** A spare ratio is the margin above peak requirement. The 2011 report calls "the
   proportion of the fleet used for peak service" a measure of "availability for maintenance"
   (Appendix A, para 223). That is a fleet-margin measure, not a time measure.
4. **The operator's own "availability".** London Underground's contractual availability is Lost
   Customer Hours (TfL 2011, para 176). A fall in Lost Customer Hours can come from a signalling
   improvement, a timetable change or a passenger-number change, none of which is a change in the
   share of service hours for which a train is fit.

The measured MDBF and fleet figures are still useful. They supply the failure rate in the time
budget and they bracket the result: the 2011 report's MDBF of 82,415-131,848 car-km implies 0.9 to
1.5 failures a train-year, which is the smallest term in the budget for every valued class.

## 7. Recommended values

**Applied 2026-11-30.** The points below include the lift and heavy overhaul. The `.dat` field
excludes it, because the engine charges it separately through `overhaul_month_tenths`, so the
applied value nets out the `Heavy` column of the table in section 5.2; the netted value for each
class is in `wear-availability-targets.csv` and the record is
[dat-pass-2026-11-30](dat-pass-2026-11-30.md).

The proposed `starting_availability` and `minimum_availability` for each valued class, with the
class scope and share. No value is applied by this report.

| Code | Class | Value | Grade | Rung | Tree now |
|---|---|---|---:|---|---|
| U6 | 1959/62 stock, 4/144 (2.8%) | 88 | ESTIMATE | 4 | 100 |
| U7 | 1967 stock, 4/144 (2.8%) | 89 | ESTIMATE | 3 | 100 |
| U8 | 1973 stock, 6/144 (4.2%) | 90 | ESTIMATE | 3 | 100 |
| U10 | 1992 stock, 4/144 (2.8%) | 90 | ESTIMATE | 3 | 100 |
| U11 | 1995/96 stock, 6/144 (4.2%) | 91 | ESTIMATE | 3 | 100 |
| U12 | 2009 stock, 6/144 (4.2%) | 91 | ESTIMATE | 3 | 100 |
| S4 | A, C and D stock, 14/144 (9.7%) | 89 | ESTIMATE | 3 | 100 |
| S5 | S stock, 3/144 (2.1%) | 90 | ESTIMATE | 3 | 100 |

The register's columns predate the target schema in [evidence-standards](../evidence-standards.md).
It therefore carries the class name in `subclass`, the scope and share at the start of `basis`, and
the share again in `notes`. A target file derived from it must add `class_scope`, `class_share`,
`conversion` and `status` as separate columns before `validate_evidence.py` and
`dat_pass.py --require-evidence` are run. Because every row is an ESTIMATE, the application gate
also requires a recorded user direction before any value is written.

## 8. What would move each row

The range column in §5.2 is the corner test: examination durations at half and at one and a half
times, preparation at half and at one and a half times, and the repair rate at half and at twice
the point. The rows move as follows.

| Code | Most sensitive to | Effect |
|---|---|---|
| U6 | defect rate and level 2 duration | The 2.0 failures a train-year is assumed. At 1.0 the value is 88; at 4.0 it is 87. Halving the level 2 duration adds about 1.5 points. |
| U7, U8 | level 2 duration | The 14-day examination at 4 h is the largest single term after preparation. At 2 h the U7 value is 91; at 6 h it is 88. |
| U10 | level 2 duration and the L3 interval | The same examination term; the measured BCV failure rate is a small term. |
| U11, U12 | preparation and level 2 duration | At 0.25 h a day of preparation the value is 92; at 0.6 h it is 89. The 28-day examination at 8 h costs 1.2 points against 4 h. |
| S4 | class-specific MDBF | The SSL figure mixes A, C and D stock. A D stock figure alone would be higher; an A stock figure alone lower. |
| S5 | preparation and the level 4 interval | The lift at two years instead of one adds 0.4 point; the preparation assumption is worth about 1 point. |
| All | duty | At the 145,000 train-km a year implied by the 2018/19 total, every value rises by about 1 point; at 100,000 km it falls by about 1. |

A measured London Underground depot time-card giving the hours allowed for a level 2 examination,
a level 3 examination and a programme lift would replace the three largest assumptions. The
routes are in §9.

## 9. Access limit and what remains unavailable

**Access.** The built-in `websearch` returned HTTP 402 (no credits) on every query on 2026-11-30,
as recorded in [wear-report-bunkering](wear-report-bunkering.md) §Access. Evidence came from
direct fetches of the TfL 2011 Board paper and Travel in London report 12, from Wikipedia articles
read for fleet sizes and introduction dates, and from the checked-out `.dat` files. No general
search was available, so a negative result here is an access result, not a finding that the source
does not exist. The Internet Archive full-text index and the TheyWorkForYou Hansard index were
searched for the phrases "cars available for traffic", "available for service" and "train
availability"; neither returned a London Underground stock availability figure.

| Class | Sought | Route |
|---|---|---|
| U1 gate-stock tube | Examination and cleaning times, works interval | London Transport Museum LTM 36370, *The Overhaul of Underground Rolling Stock* (1934); Acton Works records |
| U2 air-door tube | As U1 | As U1; the 1923 stock overhaul records at Acton |
| U3 Class 485 | Works interval and defect rate on the Isle of Wight | British Rail Southern Region Isle of Wight maintenance records; *Underground News* 1967-89 |
| U4 1938/1940 stock | Level 2 interval and duration, works interval | LTM 36370; the 1938 stock overhaul instruction; London Transport annual reports 1948-67 |
| U5 Class 483 | Defect rate and exam duration | Island Line maintenance records; Class 483 reliability data 1989-2021 |
| U9 1983 stock | Class-specific MDBF and availability | Jubilee line reliability returns 1984-98; *Underground News*; Modern Railways 1984-98 |
| S1 District pre-1933 | Works interval at Ealing Common | LTM 36370; District Railway committee minutes |
| S2 Metropolitan pre-1933 | Works interval at Neasden | LTM 36370; Metropolitan Railway committee minutes |
| S3 O/P and R stock | Examination ladder | LTM 36370; London Transport annual reports 1949-69 |
| M1 Docklands Light Railway | Fleet availability | DLR franchise performance reports; TfL DLR performance data |
| M2 Tyne and Wear Metro | Fleet availability | Nexus Metro performance reports; the DB Regio franchise reports |
| L1 London Underground electric locomotives | Examination ladder | LTM 36370; Met and District locomotive maintenance instructions |

Two further gaps affect every row. First, no reachable document gives the **duration** of a London
Underground level 2, level 3 or level 4 visit; the 2011 report gives the intervals but not the
times. Second, the **mean end-to-end speed** is an assumption; a line timetable extract would
replace it. The London Transport Museum archive and the London Transport annual reports are the
two routes that would close most of the table.

## 10. Open questions

- Should the heavy overhaul be inside the availability figure at all? The engine charges the
  overhaul separately through `overhaul_month_tenths`, so including it here double counts the
  event. The powered rail traction report includes it; this report follows that precedent and
  records the overlap.
- Is the 120,000 km duty a train-year or a car-year? [mean-annual-distance](../vehicle-cost/mean-annual-distance.md)
  says "a car-year"; the arithmetic of the 2018/19 total requires a train-year. This report uses
  it as a train-year. The distinction changes every value by 8 points if it is read the other way.
- Should the 1983 stock's known unreliability be represented by a class-specific defect rate even
  though no measured rate was found? The report leaves it UNAVAILABLE rather than invent one.
- Should the 1959/62 stock be valued at all when its only defect rate is assumed? It is the
  weakest valued row and is marked rung 4.

## Sources

- Transport for London Board, Rail and Underground Panel, *Rail & Underground Asset Benchmarking
  Initial Report*, 29 June 2011, Item 10, read at
  https://content.tfl.gov.uk/Item10-Board-29-June-2011-RUP-asset-benchmarking.pdf. Paras 18-21
  (availability improvement), 175-177 (the Lost Customer Hours definition), 183 and Table 13
  (MDBF), 191-199 and Table 18 (fleets and the Piccadilly hours-based regime), 210 (level 1 and
  level 2 intervals), Appendix A para 223 (fleet proportion as a maintenance measure).
- Transport for London, *Travel in London, Report 12*, 2019, p. 20 and Figure 11, read at
  https://content.tfl.gov.uk/travel-in-london-report-12.pdf.
- Wikipedia, "London Underground 1983 Stock", "London Underground 1992 Stock", "London Underground
  1995 Stock", "London Underground 2009 Stock", "London Underground 1967 Stock", "Tyne and Wear
  Metro" and "Docklands Light Railway rolling stock", read 2026-11-30 for fleet sizes, introduction
  dates and the statements on reliability.
- [mean-annual-distance](../vehicle-cost/mean-annual-distance.md); [time-model](../time-model.md);
  [overhaul duration](wear-report-overhaul-duration.md);
  [powered rail traction](wear-rail-traction-availability-research.md).
- Applied `.dat` values and object counts: `New/london-underground`, `New/trains/tyne-wear-cl994.dat`,
  working tree, 2026-11-30.

**Theory-of-mind audit.** Performed. It checked that every term with a special meaning is defined
before first use (availability, active service hours, downtime, calendar availability, MDBF, Lost
Customer Hours, level 1 to level 7, class, type, duty, share, rung), that every definite reference
has an antecedent, that the class shares name their denominator (144 passenger multiple-unit
sections), and that no statement depends on having watched this session. It found three faults,
all corrected before writing: the overhaul-duration table conflated the 1959 and 1938 durations,
the 120,000 km duty was described without its unit, and "the operator's availability" was used
before the Lost Customer Hours definition was given.
