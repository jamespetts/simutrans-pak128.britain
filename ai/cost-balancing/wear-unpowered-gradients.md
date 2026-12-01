---
status: draft
verified: New ex-15 working tree, 2026-12-01 (register and applied values checked against
  availability-flatness-sections.csv; external sources fetched and read 2026-12-01)
---
# Availability gradients for unpowered rail stock

**Covers**: [availability-gradient-unpowered-targets](availability-gradient-unpowered-targets.csv),
[wear-rows-unpowered-gradients](wear-rows-unpowered-gradients.csv) and this report. The report
replaces the flat `starting_availability`/`minimum_availability` pairs on the unpowered railway
stock of `New/trains`, `New/narrowgauge` and the carriage stock of `New/london-underground` with
two-point within-cycle curves, one row per class per field. It changes no `.dat` file; the parent
session applies the targets after review. It builds on
[wear-rail-unpowered-availability-research](wear-rail-unpowered-availability-research.md) (the
2026-11-30 time budgets), [wear-steam-unpowered-curves-research](wear-steam-unpowered-curves-research.md)
(the coded-repair age ladder) and [wear-report-availability](wear-report-availability.md) (the
method). The field definition and the application gate are in
[evidence-standards](../evidence-standards.md); the gradient brief is
[research-brief-availability-gradients](../temp/research-brief-availability-gradients.md).

## Terms

- **Availability**: the share of active service time for which a vehicle is fit for revenue traffic
  (`starting_availability`, `minimum_availability`). Downtime covers examinations, unscheduled
  repairs and waiting; the scheduled works overhaul is charged through `overhaul_month_tenths` and
  is netted out of this field.
- **Within-cycle pair**: the two endpoints the engine uses inside one overhaul cycle:
  `starting_availability` at the cycle start (new or freshly overhauled) and `minimum_availability`
  at `max_distance_between_overhauls`, which the engine also holds while an overhaul is deferred.
- **Cycle average**: `(start + min) / 2`, the average of the engine's full-cycle smoothstep. In a
  steady state a fleet's unavailable share measures this cycle average, because the share of a fleet
  in repair at a random instant equals the share of vehicle-time spent in repair.
- **Steady-state fleet share**: a published count of vehicles under (or awaiting) repair against the
  stock at a stated date, converted by `field = 100 x (1 - under/stock)`. It is a time fraction in
  steady state, so it is the cycle average measure, not a start value.
- **Deferred state**: a fleet whose overhaul cycle is stretched by a repair backlog. The engine
  holds `minimum_availability` while the player defers an overhaul, so a deferred fleet share
  measures that hold value.
- **Examinations floor** (fresh bound): a freshly overhauled carriage still takes its periodic
  examinations but carries no latent defects, so the fresh state is bounded by the examinations-only
  budget: `100 x (service days - exam days) / service days`.
- **Donor spread**: the within-cycle distance (start minus minimum) of a measured class of the same
  waytype, transferred in percentage points to a class with one level point and no split of its own.
- **Coded repair**: a British Railways carriage repair grade, C1 the fullest and C4 the lightest,
  with C5 and C6 the non-lifting grades (the 1966 manual p. 10 defines them, correcting the note in
  [wear-rail-unpowered-availability-research](wear-rail-unpowered-availability-research.md) §3.2).
- **Service day**: one day the vehicle would otherwise have worked; downtime is charged in
  service-day equivalents, per the convention in the 2026-11-30 report §1.

## 1. Class table

The area is 25 class groups covering 1,025 unpowered sections (the parent brief counts about 1,125
sections in 36 classes; the difference is register classes that the 2026-11-30 pass merged, e.g.
`Grouping suburban` and `Mk 1/2 parcels` inside the classes below, and sections without target rows).
`A` is the class's applied level (the cycle average). The pair is centred on `A`, so the change adds
a gradient without moving the mean, except the wagon fleet class where new evidence moves the mean.
`Decay` is `availability_decay_start_km` in every row: **0** (see §3.4).

| Class | Count | A | Start | Min | Basis | Grade | Anchor (start/min) |
|---|---:|---:|---:|---:|---|---|---|
| unpowered.gwr-main | 27 | 97 | 98 | 96 | own budget: exams floor 98.8, identity min | ESTIMATE 3 | new / mid-life |
| unpowered.mk12-main | 43 | 97 | 99 | 95 | own budget: exams floor 98.8, spread 3.6 | ESTIMATE 3 | new / mid-life |
| unpowered.mk12-sub | 4 | 97 | 99 | 95 | own budget at 320 service days, spread 3.75 | ESTIMATE 3 | new / mid-life |
| unpowered.mk12-cat (96) | 8 | 96 | 98 | 94 | own budget at 280 service days, spread 4.3 | ESTIMATE 3 | new / mid-life |
| unpowered.mk12-cat (97) | 1 | 97 | 99 | 95 | as above, centred on the block's level | ESTIMATE 3 | new / mid-life |
| unpowered.mk34-main | 10 | 98 | 99 | 97 | own budget: exams floor 99.1, spread 2.4 | ESTIMATE 3 | new / mid-life |
| interp:Mk 3/4 catering | 2 | 96 | 98 | 94 | donor spread from mk12-cat | ESTIMATE 5 | mid-life |
| interp:Victorian main-line | 352 | 96 | 98 | 94 | donor spread from mk12-main; 1938 cross-check | ESTIMATE 5 | mid-life |
| interp:Victorian suburban | 24 | 98 | 99 | 97 | donor spread capped by the fresh bound | ESTIMATE 5 | mid-life |
| interp:Victorian catering | 16 | 96 | 98 | 94 | donor spread from mk12-cat | ESTIMATE 5 | mid-life |
| interp:Edwardian main-line | 155 | 96 | 98 | 94 | donor spread from mk12-main; 1938 cross-check | ESTIMATE 5 | mid-life |
| interp:Edwardian suburban | 13 | 97 | 99 | 95 | donor spread from mk12-main | ESTIMATE 5 | mid-life |
| interp:Edwardian catering | 20 | 96 | 98 | 94 | donor spread from mk12-cat | ESTIMATE 5 | mid-life |
| interp:Grouping main-line | 86 | 96 | 98 | 94 | donor spread from mk12-main | ESTIMATE 5 | mid-life |
| interp:Grouping catering | 30 | 96 | 98 | 94 | donor spread from mk12-cat | ESTIMATE 5 | mid-life |
| interp:Modern main-line | 4 | 99 | 100 | 98 | donor spread capped at 100 | ESTIMATE 5 | mid-life |
| unpowered.wagon-steel | 4 | 93 | 97 | 90 | measured pair: 1948 floor + identity | DERIVED | fleet-average 1951-58 / fleet-average 1948 |
| interp:Wooden wagon | 36 | 92 | 95 | 89 | donor spread from wagon-steel | ESTIMATE 5 | mid-life |
| interp:Parcel and milk (93) | 99 | 93 | 96 | 90 | donor spread from wagon-steel | ESTIMATE 5 | mid-life |
| interp:Parcel and milk (94) | 24 | 94 | 97 | 91 | donor spread from wagon-steel | ESTIMATE 5 | mid-life |
| interp:Livestock wagon | 7 | 93 | 96 | 90 | donor spread from wagon-steel | ESTIMATE 5 | mid-life |
| interp:Brake van | 10 | 94 | 97 | 91 | donor spread from wagon-steel | ESTIMATE 5 | mid-life |
| interp:Tank wagon | 39 | 93 | 96 | 90 | donor spread; private-owner caveat | ESTIMATE 5 | mid-life |
| interp:Hopper wagon | 2 | 94 | 97 | 91 | donor spread; cross-generation | ESTIMATE 5 | mid-life |
| interp:Container and flat wagon | 9 | 94 | 97 | 91 | donor spread; cross-generation | ESTIMATE 5 | mid-life |

Bands, per-row arithmetic, class scope rules and the per-object split rules (the two value groups in
`unpowered.mk12-cat` and `interp:Parcel and milk wagon`) are in the target CSV. Class shares are
percentages of the 1,025-section unpowered type; `interp:Victorian main-line` at 34.3 per cent is
above the quarter threshold and its regime test is in §4.

## 2. What the record measures

### 2.1 Wagon fleet shares, 1945-1960 (new in this pass)

Counts of wagons under or awaiting repair against the stock, converted by
`100 x (1 - under/stock)`. Days a wagon-year = `365 x (100 - share) / 100` at a 365-service-day duty.

| Date | Under/awaiting | Stock | Available | Source |
|---|---:|---:|---:|---|
| 1 June 1945 | 122,745 | ~1,265,600 | 90.3 | Hansard 5 Feb 1948; stock from Abstract Table 239 |
| 26 April 1947 | 142,311 | ~1,219,000 | 88.3 | Hansard 21 May 1947 |
| 27 December 1947 | 160,666 | ~1,219,000 | 86.8 | Hansard 5 Feb 1948 |
| end-1948 | 115,237 | 1,179,404 | **90.2** | Facts and Figures 1956; Abstract Table 239 |
| end-1951 | 69,987 | 1,109,233 | 93.7 | Facts and Figures 1956 |
| end-1952 | 79,353 | 1,120,118 | 92.9 | Facts and Figures 1956 |
| end-1953 | 69,879 | 1,122,044 | 93.8 | Facts and Figures 1956 |
| end-1954 | 73,669 | 1,124,710 | 93.5 | Facts and Figures 1956 |
| end-1955 | 75,403 | 1,124,812 | 93.3 | Facts and Figures 1956 |
| mid-June 1957 | 75,908 | 1,101,340 | 93.1 | Railway Gazette, 16 Aug 1957 |
| end-1957 | 63,389 | 1,104,891 | 94.3 | Facts and Figures 1958 staff edition |
| end-1958 | 51,484 | 1,020,197 | 95.0 | Facts and Figures 1959 edition |
| 19 June 1960 | 62,282 | 964,746 | 93.5 | Railway Gazette, 12 Aug 1960 |

The 1951-58 normal-state points average **93.5-93.7** (band 92.9-95.0); the 1945-48 deferred points
run **86-90.3**. The 1958 stock table splits the measured fleet: 542,241 mineral, 260,363 open,
141,934 covered, 54,308 rail/timber/special, 14,671 brake vans, 6,680 cattle trucks — so the measure
is dominated by open and mineral wagons and contains the covered, brake-van and cattle classes.
Privately owned wagons (the tank-wagon regime) left the series at take-over; the 1938 split measures
private-owner stock at 94.2 against railway-owned 97.2 (DERIVED by subtraction, weak), 2-3 points
worse through the war years.

### 2.2 Coaching stock, 1938-1951 (new transcription)

Annual Abstract of Statistics No. 89 (1952), Table 239, "Repair and availability of rolling stock",
passenger carrying vehicles (loco-hauled, rail motors and multiple units; Pullman and Wagons-Lits
excluded; parcel and luggage vans excluded — they are "non-passenger carrying" and have no series):

| Year | 1938 | 1942 | 1943 | 1944 | 1945 | 1946 | 1947 | 1948 | 1949 | 1950 | 1951 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Available % | 93.8 | 94.0 | 93.4 | 91.4 | 87.9 | 86.7 | 86.7 | 90.5 | 91.7 | 91.5 | 92.1 |

Normal years (1938, 1942-43, 1949-51) average 92.8; the deferred years 1944-47 run 86.7-91.4. The
table was dropped after No. 89: Nos 95 (1958) and 96 (1959) were read in full and carry no
repair-and-availability table, so the series ends at 1951. The measure is gross of works overhauls.

### 2.3 The coded-repair ladder re-derived

The 1966 manual's nominal sequence for vehicle years 1-14 is 4A at years 1, 3, 6, 8, 11, 13; 3A at
2, 5, 7, 12; 1A at 10: **eleven classified events in fourteen years**, not the five-per-decade the
2026-11-30 budget assumed. At the measured six-works means (C1 45.5, C2 36.8, C3 24.7, C4 14.0 days)
that is 228.3 days / 14 = **16.31 works days a year** in the Class A phase, against the 14.4 used
before; the age bands 15-24 and 25-30 give 8.95 and 6.45. The works component is netted out of the
engine field, so the correction moves the works charge (`overhaul_month_tenths`), not the applied
availability, but it is recorded here so the parent can reconcile the overhaul ladder. The Code of
Practice fixes the full renovation between the ninth and eleventh year, a second complete overhaul
at the nineteenth to twenty-first, and one tenth of Class A stock renovated each year. The
proportion of the fleet in each repair grade is not printed: it is derivable from the age map plus
the age structure, and the route is a BR works loading return (§5).

### 2.4 Context rows (register only)

Shildon wagon works: repair capacity 800 wagons a week; BREL's 1982 closure case states a capacity
"to repair in excess of 20,000 wagons a year" (Larkin 1988 and Sansick 1990 via the works article).
1947 repair throughput: 1,420,892 wagons repaired and returned to traffic in 17 weeks on a fleet of
about 1.2 million = one repair event per 101 days, scope undefined and including light running
repairs. Neither figure gives a repair duration.

## 3. Method

### 3.1 The pair identity

The engine's full-cycle smoothstep averages `(start + min) / 2`. In steady state the measured fleet
share is that cycle average, so one level anchor plus one state measurement fixes the pair:

```
start = 2 x cycle average - min        min = 2 x cycle average - start
```

**Wagons**: both states are measured. min = 90.2 (the 1948 deferred return), cycle average = 93.5
(1951-58), giving start = 96.6-97.1; the target pair is **97/90** (mean 93.5, replacing the flat 93;
the level moves +0.5 within its measured band 92.9-95.0). This is the only class in the area whose
curve is fitted from two measured states.

**Carriages**: the deferred state cannot be used. The 1944-47 coaching shares are 5-7 points below
the normal years; a smoothstep centred on the class level (~97 netted) would need start above 100 to
reach them, so the deferred collapse is an **engine gap** (one field serving both the at-interval and
the deferred-hold roles), not a `minimum_availability` value. The second point instead comes from
the fresh bound: the examinations floor (§ terms) with the class's own component budget, and the
minimum from the identity. Example, Mk 1/2 main-line: exams floor (330-4)/330 = 98.8; class level
(330-10)/330 = 97.0; min = 2 x 97.0 - 98.8 = 95.2; pair **99/95**. The implied within-cycle model is
a linear ramp of the state-dependent components (unscheduled repairs + waiting) from zero at the
fresh end to twice their mean at the cycle end; the ramp is unmeasured and is labelled ESTIMATE.

### 3.2 Donor spreads

Classes with one level point and no component budget take the spread of the nearest measured class
of the same waytype and name the donor: carriages 3.6 points (Mk 1/2 main-line, `2 x 6 days a year /
330 service days`), 4.3 for catering duties (280-day donor); wagons 6.9 points measured, rounded to
6 (`2 x 11.6 days a year` state-dependent downtime at 365 service days). Where the class level sits
under 2 points below 100 (Victorian suburban, Modern main-line) the spread is capped by the fresh
bound. Cross-generation transfers (hopper, container/flat) and the private-owner transfer (tank) are
`ESTIMATE` rung 5 with `very low` confidence.

### 3.3 Netting

Every carriage pair sits on the netted basis of the 2026-11-30 convention (works component removed;
charged through `overhaul_month_tenths`). The wagon pairs sit on the fleet measure, which cannot be
netted (the General Repair duration is unmeasured); the double count is bounded by the engine's own
overhaul time and the register rows say so.

### 3.4 Decay start

No source measures a flat period before the fall within a cycle for any class in this area. The
coded-repair ladder is condition-determined at the heavy end (the 1A "may be extended beyond year
11"; C5/C6 are "out-of-course" work) and the examination ladder is periodic, but neither measures
the failure-rate shape between overhauls. `availability_decay_start_km` therefore stays at the
evidence default **0** (the fall covers the whole cycle). A flat-then-fall start at 50 per cent of
the overhaul distance is available as a labelled policy choice on user direction, as applied to the
Class 50 on 2026-12-01; it is not proposed here as a measurement.

## 4. Class notes and the regime test

- **Main-line, suburban, parcels.** No source splits duties. The 2026-11-30 duty assumptions (330,
  320, 280 service days) carry the whole duty difference and are unchanged; the pairs inherit them.
- **Wooden and steel bodies.** No source splits body materials; the wooden-body penalty in the level
  is qualitative (register rung 5) and unchanged.
- **Victorian main-line (34.3 per cent of the type).** Above the quarter threshold; the regime test
  is the company works throughput in the 2026-11-30 report §3.1 (NER 1891, Midland 1910, GWR 1935),
  which covers each company's whole carriage stock rather than one duty. The class spans four-wheel
  stock and the corridor and bogie stock of the 1890s and the evidence does not separate them.
- **Parcel and milk wagons.** Outside both measured populations (the Abstract coaching population
  excludes non-passenger carrying vehicles; the wagon returns exclude passenger-rated vans). The pair
  is donor-only; the scope gap is in the target rows.
- **Tank wagons.** Owner-maintained before 1948; the donor transfer runs against the measured
  private-owner penalty (94.2 against 97.2 in 1938), so the level sits at the lower end of its band
  and confidence is `very low`.

## 5. What remains UNAVAILABLE, and the routes

| Gap | Route |
|---|---|
| Carriage examination, unscheduled-repair and waiting days by age (the ramp in §3.1 is a model) | BR examination schedule with hours allowed; a works day-book or depot return by vehicle age |
| The wagon General Repair and VIBT durations (without them the wagon works component cannot be netted) | HMRS ME0354, ME0350, ME0349, ME0463; TNA AN 112/87 (General Repair procedure); do not re-search the web routes |
| Coaching-stock availability after 1951 | Annual Abstract vols 90-94 or *Railway Statistics of Great Britain* at the British Library / TNA (the table was dropped after No. 89); BRB annual reports |
| The fleet proportion in each repair grade by age | BR works loading returns; the 1966 manual gives the age map but no fleet counts |
| LNER and LMS carriage repair books (works stay per visit for 1923-47 classes) | NRM York and HMRS; the archive routes are in [archive-visit-kew](archive-visit-kew.md) |
| The IET / Mk 5a overhaul and examination durations (Modern class rests on the register level) | A readable copy of *Modern Railways* 27 Dec 2018 or an operator maintenance schedule |
| Car flats and container flats | An operator or wagon-lessor fleet return with days off the road |

## 6. Open questions

1. **The engine gap for deferred overhauls.** Carriage evidence separates the at-interval value
   (~95) from the deferred-hold value (~88); the engine holds one number. Should `minimum_availability`
   follow the Class 50 convention (the deferred floor, which would lower the carriage pairs to a mean
   below the measured level) or the at-interval fit used here?
2. **The works ladder.** The corrected Class A works rate (16.31 days a year, §2.3) should be checked
   against `overhaul_month_tenths` on these classes: the engine charges one works event per overhaul
   interval and cannot represent the whole C1-C4 ladder, so part of the 228.3-day decade may be
   uncharged after the 2026-11-30 netting.
3. **The wagon level.** The measured mean (93.5-93.7) is 0.5 above the applied 93; the target row
   moves the mean, and the parent may prefer to preserve 93 (pair 96/90).
4. **Rounding.** Every pair is integer and centred on the applied integer level; the Mk 1/2 start (99)
   sits 0.2 point above its examinations floor, inside the examination-duration band.

## 7. Validation and application

- The parent ran `validate_evidence.py --proposal` (50 rows, 0 errors, 50 warnings) and the
  `dat_pass.py --require-evidence` gate. The approved rows were applied on 2026-12-01: **1,989
  fields in 345 files**, covering the 25 class groups and about 995 sections. The `approved_by`
  field records the user's direction of 2026-12-01.
- **Shell access was denied in the research session** (`permission.rejected` on every call), and
  the Blender MCP Python route was unavailable ("Could not connect to Blender"), so the agent
  hand-checked the CSV against every rule in [validate_evidence](../validate_evidence.py) before
  handing it to the parent. The parent's run confirmed the hand-check.
- The built-in `websearch` (Exa) worked this session; one query returned the *Facts and Figures*
  1958/1959 editions and the two Hansard answers. PDFs are not fetchable by `webfetch`; the two
  booklet PDFs were read through the `r.jina.ai` reader proxy, and the Annual Abstract volumes from
  their public `djvu.txt` on archive.org.
- Not relied on: a Shildon Heritage booklet figure ("more than 20,000 wagons" repaired in 1970) seen
  only in a search-result snippet; it is not cited as evidence.

## Sources

- Central Statistical Office, *Annual Abstract of Statistics No. 89* (HMSO, 1952), Table 239,
  "Repair and availability of rolling stock". https://archive.org/details/annual-abstract-of-statistics-gb_1952_89
  (public OCR text read; Nos 95 (1958) and 96 (1959) read to confirm the table was dropped).
- British Transport Commission, *Facts and Figures about British Railways* (1956 edition), pp. 23-24.
  https://my1950s.com/wp-content/uploads/2022/02/BR-1956-OCR.pdf
- British Transport Commission, *Facts and Figures about British Railways* (1958 staff edition),
  "Wagons" and "Summary of Facts and Records 1957". https://my1950s.com/wp-content/uploads/2022/04/br-1958.pdf
- British Transport Commission, *Facts and Figures about British Railways* (1959 edition), "Wagon
  Repair", the wagon stock table and "Summary of Facts and Records 1958".
  https://my1950s.com/wp-content/uploads/2022/04/br-1959.pdf
- Hansard, HC Deb 5 February 1948, vol 446, cc327-8W, "Locomotives and Wagons".
  https://api.parliament.uk/historic-hansard/written-answers/1948/feb/05/locomotives-and-wagons
- Hansard, HC Deb 21 May 1947, vol 437, cc262-3W, "Railway Wagon Repairs".
  https://api.parliament.uk/historic-hansard/written-answers/1947/may/21/railway-wagon-repairs
- *The Railway Gazette*, 16 August 1957, "Freight Rolling Stock"; and 12 August 1960, "Railway
  Results to Mid-June". https://archive.org/details/sim_railway-gazette-international_1957-08-16_107_7 ,
  https://archive.org/details/sim_railway-gazette-international_1960-08-12_113_7
- British Railways Board, *Workshops Overhaul Procedure — Carriages — Coded Repairs — Coaching
  Stock* (1966), via [wear-steam-unpowered-curves-research](wear-steam-unpowered-curves-research.md).
  https://www.railcar.co.uk/assets/documentation/workshops-overhaul-procedure.pdf
- "Shildon railway works", citing Larkin, *Railway Workshops of Britain 1823-1986* (1988) and
  Sansick, *The jewel in British Rail's crown* (Durham thesis, 1990, quoting the BREL *Railtalk*
  special). https://en.wikipedia.org/wiki/Shildon_railway_works

**Theory-of-mind audit.** Performed on this report and the two CSVs. Every term of art (within-cycle
pair, cycle average, deferred state, steady-state fleet share, examinations floor, donor spread,
coded repair, service day) is defined before use; each definite reference names its antecedent
("the 1948 deferred return", "the pair identity"); no statement depends on this session's history;
file names, field names and formulas are exact. It found and corrected three faults before writing:
a draft called the 1948 share a "minimum" without stating the engine's dual role for that field; the
1938 private-owner residual was presented as a direct count when it is a subtraction from OCR-read
columns; and the class table omitted that the Mk 1/2 start exceeds its examinations floor by 0.2
point after integer rounding.
