---
status: draft
verified: external sources read 2026-11-30; class levels and overhaul intervals read from the named
  availability reports, 2026-11-30; no `.dat` value asserted
---
# Rail and urban availability curves: age-tagged observations and donor slopes

**Covers**: the age-tagged availability observations found for diesel and electric locomotives, multiple
units, London Underground stock and trams; the fitted or donor curve each class can carry; and the rows
in [wear-rail-urban-curves-rows.csv](wear-rail-urban-curves-rows.csv). The field quantity is the share
of active service time for which a vehicle is fit for revenue traffic, counting examinations,
overhauls, repairs and waiting ([evidence-standards](../evidence-standards.md),
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls)). The age-curve
method is in [wear-availability-curves](wear-availability-curves.md); the donor slopes are the Class 47,
59 and 66 fits in [wear-diesel-availability-curves](wear-diesel-availability-curves.md). The class
levels referenced here are the time-budget values in [powered rail traction](wear-rail-traction-availability-research.md),
[London Underground and metro stock](wear-underground-availability-research.md),
[modern diesel locomotives](wear-modern-diesel-availability-research.md) and
[electric trams 1950-1989](wear-tram-1950-1989-availability-research.md).

**Terms.** *Age* is years since the vehicle entered service; a rebuild does not reset age unless the
source says so. An *observation age* is the age at which a source measures. *Fleet availability* is the
share of a fleet available at an instant or on average; in steady state it converts to the field
quantity as `field = 100 × (1 − f)` where `f` is the fleet fraction unavailable. *Time-budget
availability* is the field quantity computed from component hours. A *guarantee* is a contract, lease
or specification target, including a new-build acceptance figure; a *workshop headline* is an
operator's stated figure. Only observations of the same measure are fitted together. A *donor slope*
is an age slope transferred from another class or type; it moves a level with age and never sets the
level. A *curve* is `A(age) = level + s × (age − a)`, where `s` is the slope in points a year and `a`
is the *anchor age*: the age the class level represents. An *anchor* is the life stage a value
represents: `new`, `mid-life`, `end-of-life` or `fleet-average` with its years. The *within-cycle pair*
is the `starting_availability`/`minimum_availability` pair the engine derives from the curve over one
overhaul interval. A *rung* is the estimation-protocol level from 1 (measured) to 5 (analogical prior)
in [wear-research-brief](wear-research-brief.md). Grades follow [claim-tags](../claim-tags.md).

## 1. The questions and what the pass found

The pass asked for age-tagged availability observations at two or more ages for the named classes, so
that curves can be fitted rather than assumed. The result is thin and is stated as found:

1. **No class in the four groups has two numeric availability points of the same measure.** The only
   fitted class curves in the knowledge base remain the diesel locomotive curves for Class 47, Class 59
   and Class 66 ([wear-diesel-availability-curves](wear-diesel-availability-curves.md)), which this
   pass was directed to use as donors and does not repeat.
2. **Two locomotive age points were found or restated with their age tags**: the Class 50 guarantee of
   84 per cent at age 0-3, and the Class 60 requirement of 95 per cent at age 0 plus the deferred-fleet
   band of 25-50 per cent available at age 15-18 (a deferred-overhaul state, excluded from any fit).
   The Class 60 acceptance story (60001 out of traffic more than two years; last acceptance March 1993)
   is age-tagged but carries no number `[LITERATURE:https://www.railmagazine.com/trains/current-trains/the-resurgent-60s]`.
3. **Multiple units produced no availability figure at any age.** The Class 150/158 specification
   forecast of 85 per cent is the single age-0 point; the EMR 2026 fleet paper is an age-tagged
   obsolescence statement, not a figure.
4. **London Underground produced no availability figure at any age**, but it produced two firm routes:
   the 1995 stock PFI pays Alstom on "the availability and reliability of the trains", so a contractual
   measure and target exist in the published ARUC schedules (PDF, unreadable here), and the 2009 stock
   and S stock introduction records give age-tagged **reliability** series (MDBF), not availability.
5. **Trams produced three age-tagged counts**: the Coronation class at age 0-2 (14 of 25 off the road,
   1954), the Blackpool fleet on a 1953 peak day, and the traditional fleet at end of life in 2007
   (46 of 75 available). None is a time budget; they are bracketing observations.

## 2. The donor slopes

Recorded here only by reference; the fits are in
[wear-diesel-availability-curves](wear-diesel-availability-curves.md).

| Donor | Slope `s` (points a year) | Fit | Transfer regime |
|---|---:|---|---|
| Class 47 | −0.274 | 75 at age 3 to 65 at age 39.5, both fleet availability | 1960s-80s mechanical fleets: overhauls in works, breakdown-driven defects |
| Class 66 | −0.12 | 95 guarantee at age 0 to 92 workshop headline at age 25 | post-1990 contracted fleets: component exchange, condition monitoring |
| Class 59 | 0.00 | 99.3 first year to 99.8 ten-year average | dedicated-flow fleets with examinations inside layover; upper donor bound |

The user direction of 2026-11-30 (the research brief for this pass) directs these slopes to be used as
the donors for the other classes named in the brief. Where a class's own type has no fitted slope
(every multiple unit, Underground and tram class), the slope is therefore a cross-type analogue applied
under that direction, and the row is an ESTIMATE at rung 5. Slope selection by regime: pre-1990
maintenance regimes take −0.274; post-1990 regimes take −0.12.

## 3. Age points found

### 3.1 Diesel and electric locomotives

| Class | Age | Value | Measure | Source | Grade | Anchor |
|---|---:|---:|---|---|---|---|
| Class 50 | 0-3 | 84% | guarantee | RAIL 85 (Oct 1988) via [report 21](research-pricing-report-21.md) §4.4 | STATED | new (floor, not outturn) |
| Class 50 | 7-9; 18-20 | — | fleet availability sought | same article: "extremely high" mid-1970s; no figure | UNAVAILABLE | mid-life; end-of-life |
| Class 55 | 0-21 | — | fleet availability sought | Carr and Semmens; report 21 §4.4 | UNAVAILABLE | all |
| Class 56 | 0-18 | — | fleet availability sought | Etwell; comparative statements only | UNAVAILABLE | all |
| Class 58 | 0-17 | — | fleet availability sought | Etwell; comparative statements only | UNAVAILABLE | all |
| Class 60 | 0 | 95% | guarantee | RAIL, 21 Aug 2013 | STATED | new (contract floor) |
| Class 60 | 0-4 | — | acceptance | same source: acceptance dates and faults, no figure | STATED (blank value) | new |
| Class 60 | 15-18 | 25-50% | fleet availability (deferred state) | Wikipedia/RAIL | STATED | end-of-life, excluded from fits |
| Class 67, 68, 70 | 0-26 | — | returns or contract schedules sought | Rail Business UK 2023; Find a Tender 2026 | UNAVAILABLE | all |
| EL3 (81-86), EL4 (87-92) | 0-53 | — | depot returns or the Class 92 contract | report 50 | UNAVAILABLE | all |

### 3.2 Multiple units

| Class | Age | Value | Measure | Source | Grade | Anchor |
|---|---:|---:|---|---|---|---|
| Class 150/158 family | 0 | 85% | guarantee/forecast at specification | Wikipedia/Shore; [wear-rows-availability](wear-rows-availability.csv) | STATED | new |
| BR-era DMU end-of-life | 25-40 | — | fleet returns sought | EMR 2026 fleet paper (obsolescence, no figure) | UNAVAILABLE | end-of-life |
| MU1, MU3, MU4, MU5, MU6 | 0 and end-of-life | — | acceptance and fleet returns sought | reports 21/40/45; 1962 MoT EMU report (PDF-only) | UNAVAILABLE | all |

### 3.3 London Underground (U6-U12, S4-S5)

| Class | Age | Value | Measure | Source | Grade | Anchor |
|---|---:|---:|---|---|---|---|
| U6 1959/62 | 10-13; 35-38 | — | fleet availability sought | "best record for low failures" 1972; "deteriorating rapidly" 1997 | UNAVAILABLE | mid-life; end-of-life |
| U7 1967 | 0-31 | — | fleet availability sought | no figure | UNAVAILABLE | all |
| U8 1973 | 36-43 | — | fleet availability sought | "by far the most reliable" 2011; MDBF series | UNAVAILABLE | end-of-life |
| U9 1983 | 0-15 | — | fleet availability sought | withdrawn at 14 years; no figure | UNAVAILABLE | all |
| U10 1992 | 22 | — | fleet availability sought | MDBF 8,000 km (2015), not availability | UNAVAILABLE | mid-life |
| U11 1995/96 | 0-28 | — | PFI availability target and outturn | TfL ARUC schedules (PDF); "pay Alstom depending on the availability and reliability" | UNAVAILABLE | all |
| U12 2009 | 0; 0.5; 7-9 | — | fleet availability sought | MDBF 1,075/1,744 km; 31-48 million car-km | UNAVAILABLE | new; mature |
| S4 A/C/D | 30-47 | — | fleet availability sought | >15% of Circle peak trains cancelled 2006/07 (operational) | UNAVAILABLE | end-of-life |
| S5 S stock | 0-1; 2-7 | — | fleet availability sought | deliveries suspended "low availability" 2011; MDBF ~110,000 km 2017 | UNAVAILABLE | new; mature |

### 3.4 Trams

| Class | Age | Value | Measure | Source | Grade | Anchor |
|---|---:|---:|---|---|---|---|
| Blackpool Coronation | 0-2 | 44% | single-date class count (lower bound) | Palmer p. 24; 14 of 25 "off the road" 1954 | DERIVED | new (crisis date) |
| Blackpool fleet | mixed 0-20 | 74-78% | peak-day share in service | Palmer p. 23; 112 cars, 26 July 1953 | ESTIMATE | mixed; demand-limited |
| Blackpool fleet | mixed | — | holiday-day count | Palmer p. 23; 62 cars, 1 Jan 1954 | STATED (blank value) | mixed |
| Blackpool traditional fleet | mixed 17-70 | 61.3% | single-date fleet count | Palmer p. 4; 46 of 75 available 2007 | DERIVED | end-of-life |
| Balloon, Brush, Centenary, Jubilee, Progress Twin, Millennium | all | — | fleet returns sought | Palmer; Wikipedia; archive routes only | UNAVAILABLE | all |

## 4. Curves

No new class curve can be fitted: every class has at most one point of any measure. The deliverable is
therefore a **donor curve per class**: the class level (a time-budget value at a fleet-average anchor
from the area reports, or the observed point), moved by the donor slope. The within-cycle pair is
centred on the class level over the overhaul interval `T`, so that the cycle average equals the class
level: `starting = level + |s| × T/2`, `minimum = level − |s| × T/2`, rounded to the nearest whole
point for the engine. The lifetime decline these lines imply is an engine gap
([wear-availability-curves](wear-availability-curves.md) §the engine limitation). `availability_decay_start_km`
is 0 throughout: no source measures a flat period before decline.

| Class | Level | Anchor (fleet-average window) | `s` | `T` (years) | Within-cycle pair | Confidence |
|---|---:|---|---:|---:|---|---|
| Class 50 (D4b group) | 84 | 1968-1988 | −0.274 | 7.0 | **85 / 83** | low (rung 4; level DERIVED, one guarantee point) |
| Class 55/58/60 (D5 group) | 87 | 1961-1998 | −0.274 | 5.0 | **88 / 86** | low (rung 4; no class observation) |
| Class 56 (D5 group) | 87, qualitative −2 | 1976-1994 | −0.274 | 5.0 | **86 / 84** | very low (rung 5; adjustment is comparative only) |
| Class 67/68/70 (Class 66 analogue level) | 92 | 1998-2026 | −0.12 | 11.8 | **93 / 91** | very low (rung 5; level is an analogue) |
| EL3 | 87 | 1959-1988 | −0.274 | 2.75 | 87 / 87 (flat) | low (rung 4) |
| EL4 | 90 | 1973-2026 | −0.12 | 2.75 | 90 / 90 (flat) | low (rung 4) |
| MU1 | 87.3 | 1933-1975 | −0.274 | 2.0 | 87 / 87 (flat) | low (rung 4) |
| MU2 | 90.2 | 1960-1999 | −0.274 | 4.0 | **91 / 90** | low (rung 4) |
| MU3 | 87.1 | 2000-2026 | −0.12 | 2.6 | 87 / 87 (flat) | low (rung 4) |
| MU4 | 89.4 | 1893-1975 | −0.274 | 2.0 | 89 / 89 (flat) | low (rung 4) |
| MU5 | 91.9 | 1960-1999 | −0.274 | 4.0 | **92 / 91** | low (rung 4) |
| MU6 | 86.1 | 2000-2026 | −0.12 | 2.6 | 86 / 86 (flat) | low (rung 4) |
| U6 | 88 | 1959-2000 | −0.274 | 8.0 | **89 / 87** | very low (rung 5; level rung 4 on assumed exams) |
| U7 | 89 | 1967-1998 | −0.274 | 8.0 | **90 / 88** | very low (rung 5) |
| U8 | 90 | 1973-2026 | −0.274 | 8.0 | **91 / 89** | very low (rung 5) |
| U10, S5 | 90 | 1992-2026 | −0.12 | 8.0 | 90 / 90 (flat) | very low (rung 5) |
| U11, U12 | 91 | 1998-2026 | −0.12 | 8.0 | 91 / 91 (flat) | very low (rung 5) |
| S4 | 89 | 1960-2014 | −0.274 | 8.0 | **90 / 88** | very low (rung 5) |
| TR2 | 95.3 | 1885-1949 | −0.274 | 2.0 | 95 / 95 (flat) | low (rung 4) |
| TR3 / Blackpool traditional | 91 | 1934-2015 | −0.274 | 4.0 | **92 / 90** | very low (rung 5; level is an interpolation) |
| TR4 | 88.7 | 1990-2026 | −0.12 | 12.0 | **89 / 88** | very low (rung 5) |

Arithmetic, two worked cases. MU2: `90.2 ± 0.274 × 4.0/2 = 90.2 ± 0.55`, giving 90.7 and 89.7, rounded
91 and 90. U6: `88 ± 0.274 × 8.0/2 = 88 ± 1.10`, giving 89.1 and 86.9, rounded 89 and 87. The overhaul
intervals are the researched values: 7 years (Class 47 ladder F rung), 5 years (Class 55 English
Electric contract), 11.8 years (13,799 game km × 76.0917 = 1,050,000 km at 88,900 km a year), 2.75
years (Hansard 1996), 2 years (first-generation works visit), 4 years (C4 at 325,000 miles), 2.6 years
(950 days), 8 years (12,616 game km = 960,000 km at 120,000 km a year), 4 years (Blackpool repaint and
body-overhaul cycle), 12 years (Metrolink refurbishment). Where the pair is flat the whole decline is
below one rounding point over one cycle.

Normalisation of any future observation uses `A(target) = A(observed) + s × (target − observed)` with
the slope of the class's own regime. The lifetime lines behind these pairs are the ones already
published for the D classes (D4b new-equivalent 87.6 falling 0.274 a year; D5 90.6; D7 analogue 93.4)
in [wear-diesel-availability-curves](wear-diesel-availability-curves.md) §applying the slope; the
MU, Underground and tram lines share those shapes anchored on their own levels.

## 5. What the observed points say about the class levels

The three tram counts bracket, but do not contradict, the class level of 91: the 1954 Coronation count
(44 at age 0-2) is a class-in-crisis lower bound on a single date, and the 2007 count (61.3 at end of
life) includes 29 cars "stored for optional further use" that may have been fit. The Class 50
guarantee of 84 at age 0-3 equals the D4b time-budget level of 84, which is a coincidence of two
different measures and not a cross-validation. The Class 60 requirement of 95 at age 0 bounds the
D5 level of 87 from above only as a contract floor; the deferred-fleet band of 25-50 per cent at age
15-18 shows what an unhonoured overhaul interval does and is excluded from every fit.

## 6. Rows added

[wear-rail-urban-curves-rows.csv](wear-rail-urban-curves-rows.csv) carries 39 rows: 13 locomotive rows
(3 with values: Class 50 guarantee 84, Class 60 requirement 95, Class 60 deferred band 25-50), 7
multiple-unit rows (1 with a value: the Class 150/158 forecast 85), 9 Underground rows (all
UNAVAILABLE), and 10 tram rows (4 with values or counts: Coronation 44, peak-day 74-78, holiday count
blank, end-of-life 61.3; 6 UNAVAILABLE for the named Blackpool types). Every row opens its basis
with the observation age and the measure.

## 7. Gaps and routes

| Class | Sought | Route |
|---|---|---|
| Class 50 outturn | fleet availability by year, 1968-88 | the National Archives return behind the RMweb 1969 figures (locomotives available against strength by class); RAIL 85 in full |
| Classes 55, 56, 58 | any numeric point | BR Trainload Freight/EWS depot returns; TNA AN 112 series; NRM class records |
| Class 60 outturn | acceptance outturn and in-traffic figures | Brush Traction acceptance returns; the "Class 60 availability soars" Modern Railways article at the NRM library |
| Classes 67, 68, 70 | one operator return each | DB Cargo UK, Chiltern Class 68 TSA availability schedule, Freightliner/Colas returns |
| EL3, EL4 | any numeric point | SR/LMR electric depot returns; the 2018 Class 92 full-service contract award notice |
| MU1-MU6 | new-build and end-of-life returns | BRB annual reports (Kew/BL); the 1962 MoT EMU report (PDF at the Railways Archive); ROSCO and TOC fleet returns; the IET maintenance agreement |
| U6-U12, S4, S5 | one numeric point per class | London Transport annual reports (LMA/HathiTrust); Underground News; LTM 36370 *The Overhaul of Underground Rolling Stock* (1934); the published ARUC schedules 9-11 for the 1995 stock PFI availability target; PPP Arbiter performance reports; Bombardier TSSSA returns |
| Blackpool types | cars available by month | Blackpool Corporation Transport Committee minutes 1934-2005 (Lancashire Archives); Rigby Road works day-books |

## 8. Access failures and the escalation record

- The built-in `websearch` (Exa) returned HTTP 402, "You have exceeded your credits limit", on every
  query on 2026-11-30. No Exa search was available in this pass either.
- PDFs cannot be fetched or parsed on this machine. This blocks the Alstom ARUC schedules, the TfL and
  TfGM performance reports, the EMR fleet paper's body and the 1962 MoT EMU report.
- `rmweb.co.uk` returns HTTP 403; `whatdotheyknow.com` pages return HTTP 403. The DuckDuckGo HTML
  endpoint worked and was used as an index; every page relied on above was fetched and read.
- **Escalation attempted and refused.** The brief permitted a `general` subagent for a second route on
  the locomotive and multiple-unit classes. The call was refused by the environment
  ("Subagent depth limit reached (1)", 2026-11-30): this pass is itself a subagent and cannot spawn
  one. The second route was therefore not available and the search was continued serially by this
  agent; no general-subagent findings exist to record.

## 9. Implication for the engine fields

Every curve above would set `starting_availability` and `minimum_availability` to the within-cycle pair
and `availability_decay_start_km` to 0. Nothing in this pass justifies changing any value: the pairs
are rung 4-5 constructions from donor slopes and the earlier time-budget levels, not new measurements.
They are recorded so that a future measurement at one stated age can replace the donor slope, normalise
the level, and promote the row. The single source that would move the most rows is the published
ARUC schedules 9-11 of the Northern line contract, read as text: they would give a contractual
availability definition, a target and therefore a guarantee point for U11 at age 0, and a template for
what the S stock TSSSA should contain.

## Sources

- [wear-availability-curves](wear-availability-curves.md) and
  [wear-diesel-availability-curves](wear-diesel-availability-curves.md): the age-curve method, the
  Class 47, 59 and 66 fits and the donor slopes (not repeated here).
- [wear-rail-traction-availability-research](wear-rail-traction-availability-research.md),
  [wear-underground-availability-research](wear-underground-availability-research.md),
  [wear-modern-diesel-availability-research](wear-modern-diesel-availability-research.md),
  [wear-tram-1950-1989-availability-research](wear-tram-1950-1989-availability-research.md): class
  levels, overhaul intervals and class tables.
- [research-pricing-report-21](research-pricing-report-21.md) §4.4 and §9.3 (Class 50 and Class 55
  material and the 1969 RMweb lead); [research-pricing-report-26](research-pricing-report-26.md) §4
  (the Underground age-tagged record); [wear-report-availability](wear-report-availability.md) and
  [wear-rows-availability.csv](wear-rows-availability.csv) (the Class 50 and Class 158 rows).
- Clinnick, Richard, "The resurgent '60s", *RAIL*, 21 August 2013,
  https://www.railmagazine.com/trains/current-trains/the-resurgent-60s (read 2026-11-30).
- Transport for London, "Northern line maintenance service contract" (2002 Amended and Restated Usage
  Contract terms, schedules as PDFs),
  https://tfl.gov.uk/corporate/publications-and-reports/northern-line-maintenance-service-contract
  (page read 2026-11-30; PDFs unreadable).
- Wikipedia articles read through raw wikitext on 2026-11-30: "London Underground S Stock", "London
  Underground 1995 Stock", "Firema T-68".
- Palmer, Steve, *Blackpool's Trams Past & Present* (Venture Publications, 2007),
  https://www.lthlibrary.org.uk/library/MDS/BlackpoolTrams.pdf, pages 4, 23, 24 (via the tram
  availability report).
- Transport for Greater Manchester, "Metrolink Performance reports",
  https://tfgm.com/public-transport/tram/performance (read 2026-11-30; reliability is miles operated
  against planned miles, not vehicle availability).
- TfEM, "EMR Regional Fleet Renewal", July 2026,
  https://www.emcouncils.gov.uk/wp-content/uploads/2026/07/TfEM-Product-C2-EMR-Regional-Fleet.pdf
  (index extract only; PDF unreadable).

**Theory-of-mind audit.** Performed. It checked that every term with a special meaning is defined
before first use (age, observation age, the four measures, donor slope, curve, anchor, anchor age,
within-cycle pair, rung), that every definite reference has an antecedent, that each table states its
denominator or names its class window, and that no statement depends on having watched this session.
It found three faults, corrected before writing: "the pair" was used before the within-cycle
definition; the donor-slope direction was stated as if it were in the knowledge base rather than in
this pass's brief; and the Class 60 deferred band was listed among age points without saying it is
excluded from every fit.

## Correction, 2026-11-30: the diesel donor is not evidence for electric traction

The donor slopes come from diesel locomotives. They are a same-traction analogue for the other
diesel locomotive classes only. Applying them to electric locomotives, electric multiple units,
Underground stock or trams transfers a regime that has an engine, fuel system and exhaust to one that
has none, with a different examination ladder. The pairs for MU5 (EMU), U6-U12, S4, S5, TR2, TR3 and
TR4, and the electric locomotives EL3 and EL4, are **withdrawn**. Their electric-specific flat
time-budget values remain the class values. MU2 (DMU) is a weak diesel-multiple-unit analogue and is
not applied without a user direction. The Class 50, 55, 56, 58, 60, 67, 68 and 70 pairs remain
same-traction diesel analogues, at the stated low or very low confidence.
