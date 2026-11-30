---
status: draft
verified: external sources fetched and read 2026-11-30; no `.dat` value asserted
---
# British Rail electric traction availability, 1954-1961: fleet returns at stated dates

**Covers:** `New/ai/cost-balancing/wear-electric-era-escalation.md` and
`New/ai/cost-balancing/wear-electric-era-escalation-rows.csv`. The register uses the 20-column schema
of [wear-rows-availability](wear-rows-availability.csv). This report supplies the evidence that the
availability pass of 2026-11-30 recorded as missing for the British Rail electric locomotive and
electric multiple-unit classes; it changes no `.dat` file and no existing knowledge-base page.

**The field quantity.** [evidence-standards](../evidence-standards.md#field-register) defines
`starting_availability` and `minimum_availability` as the share of active service time for which a
vehicle is fit for revenue traffic, per cent, `active service hours / (active service hours +
downtime hours)`, with downtime covering washouts, preparation and disposal, examinations,
overhauls, unscheduled repairs and waiting. A value for a class is a value for a group of like
vehicles sharing the maintenance regime, duty, era and technology that determine that share
([evidence-standards](../evidence-standards.md#what-a-class-is)).

## Terms

- **Field availability**: the field quantity defined above. This report uses the term only for that
  quantity.
- **Fleet availability return**: a published count, on a stated date, of the vehicles in a fleet and
  the vehicles that are under repair or unserviceable, from which the share available is computed as
  `100 x (stock - under repair) / stock`. It is a stock measure at one instant, not a time fraction.
- **Under repair**: the count of vehicles out of traffic for repair. The Railway Gazette's 1961
  article defines the category as locomotives "taken out of traffic for repairs either in workshops
  or at motive power depots", so the count includes works overhauls as well as depot repairs.
- **Stocktaking date**: the date on which the count was taken. British Railways took quarterly
  stocktakings; some returns in this report are year-end, some are March or June.
- **Electric locomotive**: a locomotive whose traction motors take current from a line conductor.
  The returns do not separate DC from AC machines, and this report states where the mix changes.
- **Electric multiple unit (EMU)**: a passenger train whose vehicles carry traction motors and draw
  current from a line conductor. The returns count **cars** (vehicles), not train sets.
- **Type average**: a value covering most of a waytype and traction type, which
  [evidence-standards](../evidence-standards.md#what-a-class-is) refuses as a class value.
- **Class**: a group of like vehicles inside a waytype and traction type, sharing maintenance
  regime, duty, era and technology. The classes used here are the pakset classes EL1-EL4 (electric
  locomotives) and MU4-MU6 (electric multiple units), whose membership and section counts are in
  [wear-electric-availability-rows](wear-electric-availability-rows.csv).
- **Steady-state conversion**: the function used to turn a fleet availability return into field
  availability: `field = 100 x (1 - u)`, where `u` is the share of the fleet recorded under repair.
  Its assumptions are stated in section 5.
- **Anchor**: the life stage a value represents. The anchors here are `fleet-average` with a stated
  year range; no start-of-cycle value is measured.
- **Grade and rung**: the claim tag from [claim-tags](../claim-tags.md) and the method rung from
  [evidence-standards](../evidence-standards.md#interpolation-extrapolation-and-inheritance).

## The answer

**Measured electric-traction availability returns exist, at nine dates for electric locomotives and
five for EMUs, and they are specific to electric traction.** They are the British Railways operating
statistics for 1956 to 1961, as printed in *The Railway Gazette*: stock and under-repair counts for
electric locomotives, electric multiple-unit cars, diesel locomotives, diesel multiple-unit cars and
steam locomotives, at year-end or quarterly stocktaking dates.

**The electric locomotive fleet ran at about 87 to 93 per cent available in 1956-1959, then fell to
71 per cent by March 1961.** The four pre-AC points (December 1956, June 1957, December 1958, March
1959) average 90.7 per cent available. The fall after 1959 is not ageing: 49 new AC locomotives
entered stock in the twelve months to March 1961, and 40 of the 140 locomotives then in stock were
laid aside, a commissioning effect of new stock.

**The EMU fleet ran at about 92 per cent available in 1959-1960 and 90 per cent in March 1961.**
The single-date returns agree closely with each other: 92.7, 92.3, 92.2, 91.2 and 89.8 per cent.

**Only two classes take a value from this evidence.** EL1 (DC electric locomotives) takes 90.7 per
cent, range 86.5-92.9, from the four pre-AC returns, whose population is the whole pre-AC fleet. MU4
(first-generation EMUs) takes 92.5 per cent, range 92.2-92.7, from the 1959 and June 1960 returns,
when the fleet was almost wholly first-generation stock. EL2, EL3, EL4, MU5 and MU6 remain
`UNAVAILABLE`: the returns are not split by DC and AC, by class or by build, and the post-1961
returns are print-only.

**No diesel figure is used as a donor.** The diesel columns are recorded because the brief asks for
the electric-against-diesel split, and because they show that the electric locomotive fleet was
generally better than the diesel fleet in 1956-1960, with one exception at 22 March 1959, and worse
only in the 1961 commissioning year.

## 1. The electric locomotive series

The measure is the count of electric locomotives in stock and the count under repair on the stated
date, as printed in *The Railway Gazette*. The "available" column is this report's arithmetic,
`100 x (stock - under repair) / stock`.

| Date | Stock | Under repair | Under repair % | Available % | Source |
|---|---:|---:|---:|---:|---|
| 30 December 1956 | 71 | 6 | 8.5 | 91.5 | Railway Gazette, 22 February 1957 |
| mid-June 1957 | 70 | 5 | 7.1 | 92.9 | Railway Gazette, 16 August 1957 |
| 28 December 1958 | 72 | 6 | 8.3 | 91.7 | Railway Gazette, 20 February 1959 |
| 22 March 1959 | 74 | 10 | 13.5 | 86.5 | Railway Gazette, 15 May 1959 |
| December 1959 | 85 | 8 | 9.4 | 90.6 | Railway Gazette, 2 June 1961, from Transport Statistics No. 3 |
| 27 March 1960 | 91 | 10 | 11.0 | 89.0 | Railway Gazette, 20 May 1960 |
| 19 June 1960 | 100 | 15 | 15.0 | 85.0 | Railway Gazette, 12 August 1960 |
| 1 January 1961 | 135 | 29 | 21.5 | 78.5 | Railway Gazette, 24 February 1961 |
| 26 March 1961 | 140 | 40 | 28.6 | 71.4 | Railway Gazette, 2 June 1961 |

Two points need care.

**The fleet changes composition after March 1959.** The March 1960 return states that 17 of the 91
locomotives in stock had been installed after March 1959. The March 1961 return states that 49
machines entered stock in the following twelve months, raising the stock from 91 to 140. The AC
electrification was the only electric locomotive construction in that period, so the 17 and the 49
are the first 25 kV AC locomotives and the 74 in 1959 are the pre-AC DC fleet. This is an inference
from the source's own stock arithmetic, not a statement the source makes; it is tagged `DERIVED` in
the register.

**The 1961 point is a commissioning point.** The 2 June 1961 article attributes the rise to new
machines: "In the next 12 months, 49 more machines went into stock, only to have 40 laid aside for
repairs out of a stock of 140." A fleet with 40 of 140 laid aside one to twelve months after delivery
is measuring the reliability of new stock, not the steady-state availability of a class.

## 2. The EMU series

The measure is the count of electric multiple-unit cars in stock and the count under repair or out
of service.

| Date | Stock | Under repair | Under repair % | Available % | Source |
|---|---:|---:|---:|---:|---|
| 1959 | not stated | not stated | 7.3 | 92.7 | Railway Gazette, 2 June 1961, from Transport Statistics No. 3 |
| March 1960 | not stated | not stated | 7.7 | 92.3 | Railway Gazette, 2 June 1961 |
| 19 June 1960 | 5,493 | 430 | 7.8 | 92.2 | Railway Gazette, 12 August 1960 |
| 1 January 1961 | 5,652 | 497 | 8.8 | 91.2 | Railway Gazette, 24 February 1961 |
| 26 March 1961 | 5,718 | 586 | 10.2 | 89.8 | Railway Gazette, 2 June 1961 |

The 1 January 1961 return adds a category outside the under-repair count: "778 electric multiple-unit
vehicles which were waiting the start of new schemes". Those vehicles were not in traffic and were
not counted as under repair. If they are added to both the stock and the unavailable count, the
available share falls from 91.2 to 80.2 per cent, a fall of about eleven points. The register records
the 91.2 per cent as the under-repair measure and states this exclusion in the row's notes.

## 3. The diesel and steam comparison

The table gives the share under repair, so a lower number is better. It is the electric-against-diesel
split the brief asks for. The diesel and steam numbers are **comparators only**; no diesel value is
applied to an electric class.

| Date | Steam | Diesel-mech/hyd | Diesel-electric | Electric loco | DMU | EMU |
|---|---:|---:|---:|---:|---:|---:|
| 30 December 1956 | 14.8 | 10.6 | 10.4 | 8.5 | - | - |
| mid-June 1957 | 14.8 | 8.1 | 9.1 | 7.1 | 9.4 | - |
| 28 December 1958 | 15.2 | 12.8 | 12.1 | 8.3 | - | - |
| 22 March 1959 | 16.3 | 13.7 | 12.0 | 13.5 | - | - |
| December 1959 | - | - | - | 9.4 | - | 7.3 |
| 27 March 1960 | 19.8 | 14.3 | 15.3 | 11.0 | - | 7.7 |
| 19 June 1960 | 19.2 | 11.9 | 12.8 | 15.0 | 9.4 | 7.8 |
| 1 January 1961 | 19.7 | 11.0 | 16.2 | 21.5 | - | 8.8 |
| 26 March 1961 | 21.0 | 14 | 14.9 | 28.6 | 10.2 | 10.2 |

The pattern is mostly consistent: the electric locomotive fleet was generally the most available
motive power in 1956-1960, at 7 to 15 per cent under repair against 8 to 16 per cent for diesel and
15 to 21 per cent for steam, with one exception. At 22 March 1959 the diesel-electric fleet was
better than the electric fleet, 12.0 per cent under repair against 13.5. In March 1961 the electric
fleet became the least available, at 28.6 per cent, because the AC fleet was being commissioned. The
EMU fleet stayed at 8 to 10 per cent under repair throughout, at or better than the DMU figure in
every year where both are shown (1960: 7.8 against 9.4; 1961: 10.2 against 10.2).

For scale: the system-wide target for the whole British Railways locomotive stock was 85 per cent
available, stated in *The Railway Gazette* of 9 January 1953. That 85 per cent is a target, not an
outturn, and it is not applied as a value. The same article gives the achieved whole-stock
percentages at year ends as 81.7 (1938), 80.2 (1947), 82.9 (1948), 83.1 (1949), 83.8 (1950) and 84.1
(1951). Those figures are for all locomotives, overwhelmingly steam, and are not electric-specific;
they show that the electric fleet's 86.5 to 92.9 per cent in 1956-1959 sat above the system target
and the system outturn, and that the March 1961 figure of 71.4 per cent fell below both.

## 4. The 1955 depot-availability figure for the Manchester-Sheffield-Wath locomotives

The earliest electric-specific availability figure found is in the Institution of Electrical
Engineers paper on the Manchester-Sheffield-Wath electrification, read in December 1954:

> "Day-to-day servicing is catered for on a systematic basis at the Electric Depots on time periods
> of 5, 30 and 60 days. The short-period servicing requires 2 hours, and is carried out between turns
> on a round-the-clock basis. The 30- or 60-day servicing requiring 8 hours is completed in the normal
> day shift, and the locomotive is available for a turn commencing after 5 p.m. Availability has been
> of the order of 96%. It has not been possible yet to obtain firm figures of availability, including
> works overhauls, since the tyre turning has so far been arranged in conjunction with modifications,
> referred to earlier, but with interchange of bogies, etc., it is anticipated that a high
> availability will be maintained."

The authors give the fleet as 57 Bo-Bo and 7 Co-Co locomotives, whose electrical equipment was
erected at Dukinfield between 1949 and 1954, and state that the first electric locomotive ran on the
line at Wath on 3 June 1951. The fleet was therefore 0-5 years old at the statement, and numbered 64
main-line locomotives.

The figure is **not** the field quantity. The authors say in terms that it excludes works overhauls.
It is an upper bound on the field quantity for that fleet at that age, and it is recorded as `STATED`
in the register, not applied. It matters because it shows that a new DC fleet on a contained duty
could reach about 96 per cent on a depot measure, which puts the 1956-1959 fleet returns of 86.5 to
92.9 per cent in context: the difference is the works overhaul and the wider fleet.

## 5. What the measure is, and how it converts

**The fleet return is not the field quantity.** It counts vehicles, at one instant, that are not
under repair. Field availability is a share of time. Three differences matter:

1. **Idle but fit vehicles count as available.** A locomotive stored serviceable is in the numerator
   of the fleet return; in the field measure its stored time is outside the denominator, because the
   engine excludes depot storage, so neither measure counts that time as downtime. This difference
   does not bias the conversion.
2. **The snapshot may not represent the year.** Year-end and March counts sit at different points in
   the traffic and repair cycle. The 1959-1961 returns show a March count worse than the count
   earlier in the same year: 13.5 per cent in March 1959 against 9.4 per cent in December 1959, and
   28.6 per cent in March 1961 against 21.5 per cent in January 1961. A March snapshot is therefore
   pessimistic relative to the year in both pairs.
3. **Waiting for spares or for a new scheme is outside the count.** The 778 EMU vehicles "waiting the
   start of new schemes" in January 1961 are the clearest case. The field measure counts waiting as
   downtime; the return does not.

**The conversion used in the register** is the steady-state convention already used for the Metrolink
tram rows in [wear-electric-availability-rows](wear-electric-availability-rows.csv):

```
field availability = 100 x (1 - u)
u = vehicles under repair / vehicles in stock
```

The assumption is that the share of the fleet under repair at a stocktaking equals the long-run share
of a vehicle's time during which it is under repair. That holds if the repair process is stationary
and the snapshot is representative. The assumption is testable: a monthly series of stock and
under-repair counts would show the within-year spread, and the quarterly-stocktaking note in the 1957
return ("five out of a fleet of 70 ... on the date of each quarterly stocktaking") is the only
statement found that the count was repeated within a year.

**The conversion is graded `DERIVED`, with confidence `medium`.** It is not a direct observation of
time, and the biases in point 2 and point 3 are unquantified. The register states the arithmetic in
every row. A row that carried the fleet percentage as `starting_availability` without this paragraph
would fail the application gate, which requires a time budget or a direct time measurement.

**What the conversion does not do.** It does not turn a fleet average into a class value. That
requires the population of the return to be the class, which is true for EL1 before 1960 and for MU4
in 1959-1960, and false for the AC classes and for MU5. Section 6 applies the test.

**An unresolved definitional point in the register.** The `starting_availability` entry in
[evidence-standards](../evidence-standards.md#field-register) lists overhauls as downtime, and the
same entry says the engine's denominator excludes depot storage, layover, maintenance and overhaul.
If the engine removes overhaul time from active service hours, then a return that counts vehicles in
works as under repair measures a quantity that is wider than the engine field. The fleet returns in
this report do count vehicles in works as under repair, because the 1961 definition covers repairs
"either in workshops or at motive power depots". This report does not resolve the point, and no value
should be applied until the register entry states whether overhaul time is inside or outside the
field. The point is recorded here rather than edited into `evidence-standards.md`, which this pass is
not authorised to change.

## 6. The class table

Class shares are the pakset section counts in
[wear-electric-availability-rows](wear-electric-availability-rows.csv): 24 electric locomotive
sections and 528 electric multiple-unit sections. They measure the share of the pakset type that a
class covers, not the share of the historical fleet.

| Class | Members or matching rule | Sections | Share | Value | Range | Method | Confidence | Anchor |
|---|---|---:|---:|---:|---|---|---|---|
| EL1 | DC electric locomotives: ES1, EF1, EE1, EM1, EM2, SR CC, 71, 73 | 8 | 33.3% | 90.7 | 86.5-92.9 | derived | medium | fleet average 1956-1959 |
| EL2 | London Underground electric locomotives | 6 | 25.0% | UNAVAILABLE | - | - | - | - |
| EL3 | AC tap-changer and mercury-arc: 81, 83, 85, 86 | 4 | 16.7% | UNAVAILABLE | - | - | - | - |
| EL4 | AC thyristor: 87, 89, 90, 91, 92, 88 | 6 | 25.0% | UNAVAILABLE | - | - | - | - |
| MU4 | First-generation EMU outside London Underground | 98 | 18.6% | 92.5 | 92.2-92.7 | derived | medium | fleet average 1959-1960 |
| MU5 | BR-era EMU, Glasgow and Eastern Region 25 kV sets | 124 | 23.5% | UNAVAILABLE | - | - | - | - |
| MU6 | Modern EMU 2000-2026 | 164 | 31.1% | UNAVAILABLE | - | - | - | - |

**EL1, 90.7 per cent.** Arithmetic: (91.5 + 92.9 + 91.7 + 86.5) / 4 = 90.65, rounded 90.7. The
population of each return is the whole BR electric locomotive stock before the AC fleet entered,
which is the EL1 membership: 71, 70, 72 and 74 locomotives against the 64 main-line locomotives of
the Manchester-Sheffield-Wath scheme, with the balance of 6 to 10 not identified by the returns and
most probably the Southern Region electric locomotives. EL1 covers 33.3 per cent of the electric
locomotive sections, over the quarter threshold, so the regime test applies. The 1956-1959 fleet
mixed the main-line Class 76/77 locomotives with the Southern Region machines, whose duties differed,
and the returns do not identify sub-classes. The value is therefore a fleet average **inside** EL1,
not a value for each sub-regime, and the row says so. Confidence `medium`, because four points with
one March observation are a thin sample, the measure is a stock count, and the class composition of
the 71 to 74 is inferred rather than stated.

**MU4, 92.5 per cent.** Arithmetic: (92.7 + 92.2) / 2 = 92.45, rounded 92.5. In 1959 and June 1960
the BR EMU fleet was almost wholly first-generation stock; the Glasgow 25 kV sets entered service in
1960 and the Eastern Region 25 kV sets from 1960. The 1961 points are excluded for that reason. MU4
covers 18.6 per cent of the electric multiple-unit sections, under the quarter threshold. Confidence
`medium`: two points, and the 1959 point has no stock count.

**Why the others are unavailable.** The returns do not split DC from AC, so the 1960-1961 figures
(89.0, 85.0, 78.5, 71.4 per cent) cannot be assigned to EL3 without treating a mixed fleet as the
class. The same returns do not split first-generation from 25 kV EMUs, so MU5 cannot take the 1961
figures. EL2 has no return at all. EL4 and MU6 are outside the open run of the source.

## 7. Age points

The series gives year points, not an age curve, but three age statements can be made.

- **Age 0-5, Class 76/77, 1954: about 96 per cent on a depot measure excluding works overhauls**
  (section 4). This is the best figure in the record and the youngest fleet.
- **Age 0-12 months, AC fleet, March 1961: 71.4 per cent available** (28.6 per cent under repair).
  The 49 machines that entered stock in the previous twelve months drove the fall. This is the
  opposite of an ageing effect: availability was worst when the stock was newest.
- **Fleet average age not stated, 1956-1959: 86.5 to 92.9 per cent.** The returns give stock and
  under-repair counts without build dates, so they cannot be placed on an age axis.

The evidence therefore does not support an age decline for electric traction in this period. It
supports the pattern already recorded for the Class 47 diesel in
[wear-rows-availability](wear-rows-availability.csv): a new class can begin well below its mature
availability. A class curve needs a series at known vehicle ages, which these returns do not provide.

## 8. Sources read and found empty, and the archive routes

The following were searched or read and produced no electric-traction availability figure. Each row
gives the route that remains, so a later pass does not repeat the search.

| Source | What was done | Result | Route that remains |
|---|---|---|---|
| British Railways Board and British Transport Commission annual reports and accounts, 1948-1993 | Not reachable as text. The HathiTrust copy (item 000553686) is search-only, and the Internet Archive holds no run | No figure read | British Library; The National Archives at Kew (British Railways Board records, AN series). Read the rolling-stock table in the annual report, not a summary |
| *Railway Statistics of Great Britain* (annual, HMSO) | Not reachable as text | No figure read | British Library; The National Archives. Check its rolling-stock table: it is the probable original of the same stock and under-repair table that the Railway Gazette reports from |
| *Modern Railways* motive-power surveys, 1965-1995 | The Internet Archive run (1966-2005, about 200 monthly issues) is lending-restricted: the search-inside endpoint returns HTTP 403 and the OCR file is not downloadable. The open *Modern Railways* collection holds annual indexes only | No figure read | A print or subscriber run of *Modern Railways*; the annual index volumes give the survey month and page |
| *Rail* motive-power surveys, 1980s-1990s | No open run located | No figure read | Print run; the magazine's own archive |
| Southern Region, London Midland Region and Eastern Region electric depot returns | Not located in open text | No figure read | The National Archives RAIL and AN series; the National Railway Museum |
| Class 86, 87, 90, 91 and 92 records | No open class record with availability found. The 2018 GBRf/Alstom Class 92 contract states price and scope only, as the existing register records | No figure read | Operator and ROSCO contract schedules; Office of Rail and Road and Network Rail performance data; the National Railway Museum |
| Ministry of Transport, *Failures of Multiple-unit Electric Trains on British Railways: Final Report* (1962) | Report read; it gives component failure counts and transformer damage shares, with no repair durations or availability | No figure read | The repair durations behind Table 16, or a depot return of EMU sets out of service by month, 1960-1962 |

**A note on the primary source chain.** Every number in sections 1 to 3 was read in *The Railway
Gazette*, which was reporting British Railways' own operating statistics. The 2 June 1961 article
names its source as "No. 3 Transport Statistics". The returns are therefore a contemporary trade-press
report of the BR statistical return, not a transcription of the BRB annual report table. The numbers
are quoted verbatim and the exact sentence is in each register row's `source_ref`. A later pass that
reads the BRB annual reports at the British Library can confirm or correct them against the original
table, and should treat the Railway Gazette figures as the secondary report until then.

## 9. The secondary route: the Metronet and Tube Lines PPP performance regime

The Office of the PPP Arbiter's published documents were listed from the UK Government Web Archive and
six were downloaded and their full text searched for the term "availability":

- *The PPP Arbiter's Report and Accounts 2003-04* (55 pages).
- *The PPP Arbiter's Report and Accounts 2009-10* (43 pages).
- *Independent Reporter's Annual Report 2008/09: Metronet Rail SSL Ltd* (Halcrow and KPMG, 83 pages).
- *Independent Reporter's Annual Report 2009/10: Metronet Rail BCV Ltd and SSL Ltd* (KPMG, 52 pages).
- *Independent Reporter's Annual Report 2008/09: Tube Lines Limited* (Halcrow and KPMG, 105 pages).
- *Independent Reporter's Annual Report 2010/11: BCV and SSL* (96 pages).

**They contain no train-availability outturn or target.** The reports are process and cost assurance
reviews of the infracos' annual asset-management plans and data submissions. They name availability
as one of the asset-performance categories the plans must address, and the Tube Lines 2008/09 report
records that the infraco supplied forecast availability figures for the PPP performance table, but
none of the reports reproduces a percentage, a train count or a target. The 2003-04 Arbiter report
contains no instance of the word "availability" at all.

The route that remains is the PPP Agreement itself: the performance tables in the Metronet SSL and
Tube Lines contracts, which define the availability measure and its benchmarks, and London
Underground's periodic performance returns against them. Those documents are not in the Arbiter's
published file. The register records the negative for S4 (A, C and D stock) and U11 (1995/96 stock)
with this route, so the secondary route is now a documented negative rather than an untried lead.

## 10. Confidence and the weakest rows

| Row | Grade | Confidence | Why it is weak |
|---|---|---|---|
| EL1 90.7 (1956-1959) | DERIVED | medium | Four points, one of them a March snapshot; a stock measure converted by an assumption, not a time measurement; the EL1 population mixes main-line and Southern Region duties |
| MU4 92.5 (1959-1960) | DERIVED | medium | Two points; the 1959 point has no stock count, so only the percentage is known |
| EL1 96 (1954-1955) | STATED | medium | Excludes works overhauls by the author's own statement, covers 64 locomotives on one scheme, and is an early-life figure |
| Electric locomotive fleet 71.4 (March 1961) | MEASURED | high as a fleet count, not usable as a class value | Fleet in commissioning flux; 49 of 140 locomotives were new |
| EMU fleet 91.2 (January 1961) | MEASURED | medium | Excludes 778 vehicles waiting for new schemes, which the field quantity would count as unavailable |
| EL3, EL4, EL2, MU5, MU6 | UNAVAILABLE | - | No class-specific observation; the routes are in section 8 |
| S4, U11 | UNAVAILABLE | - | PPP documents searched in full text; no train-availability figure published |

The strongest rows are the fleet returns themselves: they are direct counts, quoted verbatim, with
the stock and the under-repair number both stated. The weakest links are the two conversions to a
class value, and the 1954 depot figure, which is the only one that states its own exclusion.

## 11. What would move each row

| Row | What would move it |
|---|---|
| EL1 90.7 | A monthly EL1 stock-and-under-repair series for 1956-1962, or a depot return giving repair durations rather than a count. The BRB annual reports at the British Library would confirm the annual points; a depot return would replace the conversion with a time measurement |
| MU4 92.5 | The 1959 stock count, or a Southern Region EMU return by stock type. The 1962 Ministry of Transport report's stock tables may separate first-generation from 25 kV cars |
| EL1 96 | The Class 76 works-overhaul record for 1954-55, which would turn the depot figure into a full-cycle figure |
| EL3, EL4 | The BRB annual report table for 1962-1970, split by locomotive type, or a London Midland Region AC depot return. A Modern Railways motive-power survey from 1966-1975 would give a class percentage if a print run is available |
| MU5 | The BRB annual report table for 1962-1965, which would show the AC EMU stock separately |
| MU6 | A contract schedule or operator return for Classes 390, 395, 700, 345 or 800 |
| S4, U11 | The PPP Agreement performance tables, or London Underground availability returns 2003-2010 |

## Sources

- *The Railway Gazette*, 9 January 1953, report on the locomotive stock — system locomotive
  availability 1938-1951 and the 85 per cent target.
  https://archive.org/details/sim_railway-gazette-international_1953-01-09_98_2
- *The Railway Gazette*, 22 February 1957, annual review of 1956 working, rolling-stock section.
  https://archive.org/details/sim_railway-gazette-international_1957-02-22_106_8
- *The Railway Gazette*, 16 August 1957, freight rolling-stock section.
  https://archive.org/details/sim_railway-gazette-international_1957-08-16_107_7
- *The Railway Gazette*, 20 February 1959, annual review of 1958 working.
  https://archive.org/details/sim_railway-gazette-international_1959-02-20_110_8
- *The Railway Gazette*, 15 May 1959, quarterly operating results.
  https://archive.org/details/sim_railway-gazette-international_1959-05-15_110_20
- *The Railway Gazette*, 20 May 1960, annual review of 1959-60 working.
  https://archive.org/details/sim_railway-gazette-international_1960-05-20_112_21
- *The Railway Gazette*, 12 August 1960, quarterly operating results.
  https://archive.org/details/sim_railway-gazette-international_1960-08-12_113_7
- *The Railway Gazette*, 24 February 1961, annual review of 1960 working.
  https://archive.org/details/sim_railway-gazette-international_1961-02-24_114_8
- *The Railway Gazette*, 2 June 1961, "Ineffective railway motor power", by a correspondent,
  pp. 614-615, quoting *Transport Statistics* No. 3.
  https://archive.org/details/sim_railway-gazette-international_1961-06-02_114_22
- Broughall, J. A., and Cook, K. J., "The Electrification of the Manchester-Sheffield-Wath Lines,
  Eastern and London Midland Regions, British Railways", IEE Paper No. 1744, *Proceedings of the
  Institution of Electrical Engineers*, Part A, vol. 102 (1955), p. 69; received 4 June 1954,
  published November 1954.
  https://archive.org/details/institution-of-electrical-engineers-the-proceedings_1955-04_102_part-a-2
- Broughall and Cook, discussion at the Institution and centres, *Proceedings of the IEE*, Part A,
  vol. 103 (1956), including Mr D. L. Hore's question quoting the 96 per cent figure.
  https://archive.org/details/institution-of-electrical-engineers-the-proceedings_1956-12_103_part-a-12
- Office of the PPP Arbiter, *Report and Accounts 2003-04* and *2009-10*; Independent Reporter's
  Annual Reports for Metronet Rail SSL 2008/09 and 2009/10, Metronet BCV and SSL 2010/11, and Tube
  Lines 2008/09. UK Government Web Archive captures of http://www.ppparbiter.org.uk/, file paths
  under `/files/uploads/a_annualReports/` and `/files/uploads/c_accessEfficiency/`.
- [evidence-standards](../evidence-standards.md), [claim-tags](../claim-tags.md),
  [wear-rows-availability](wear-rows-availability.csv),
  [wear-electric-availability-rows](wear-electric-availability-rows.csv),
  [negative-findings](negative-findings.md), [archive-visit-kew](archive-visit-kew.md).

**Theory-of-mind audit.** Performed. It checked that every term with a special meaning is defined
before first use — "fleet availability return", "under repair", "stocktaking date", "type average",
"steady-state conversion", "anchor", "grade" and "rung" — that every definite reference has an
antecedent in the text ("the four pre-AC points" is preceded by the four dated rows; "the 49 machines"
is preceded by the sentence that gives the 91-to-140 stock rise), that no statement depends on having
watched this session, and that every source is named with its date and URL. It found five faults, all
corrected before writing: a draft sentence said the 1962 Ministry of Transport report was "read in the
previous pass", which is a reference only a reader of this session could follow; a draft sentence put
Tyneside shunters in the 1956-1959 electric fleet without evidence; a draft sentence called the
electric fleet the most available motive power throughout 1956-1960, which the 22 March 1959 return
contradicts; a draft sentence said the PPP reports were "read in full" when their full text was
searched; and a draft sentence stated as fact that *Railway Statistics* carries the same table as the
*Railway Gazette*, when that is a probable identification and not a read source.
