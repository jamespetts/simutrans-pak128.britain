---
status: draft
verified: New ex-15 working tree, 2026-11-30; external sources read this date
---
# Age-tagged availability observations: road vehicles and horse/human-powered vehicles

**Covers:** `New/ai/cost-balancing/wear-road-bio-curves-research.md` and
`New/ai/cost-balancing/wear-road-bio-curves-rows.csv`. This report finds observations of
availability tagged with the age they measure, so that an availability-versus-age curve can be
fitted for road vehicles and for horses and human-powered vehicles. The method is
[wear-availability-curves](wear-availability-curves.md); the field quantity is the one in the
register of [evidence-standards](../evidence-standards.md): *the share of active service time for
which a vehicle is fit for revenue traffic, counting examinations, preparation, overhauls,
unscheduled repairs and waiting; per cent;
`active service hours / (active service hours + downtime hours)`*. The class values already
researched at unstated ages are in [wear-road-availability-research](wear-road-availability-research.md)
and [wear-bio-availability-research](wear-bio-availability-research.md); this report does not
repeat them except where the age tag matters.

## Terms

- **Age**: years since the vehicle (or working animal) was new. For a horse, "new" means the start
  of its working life, which the sources place at five to six years old.
- **Observation age**: the age at which a source measures. An observation with no stated age is
  recorded with the age tag `NONE` and is not a curve point.
- **Measure**: what the observation counts. Four measures recur here, and only observations of the
  same measure are fitted together: **fleet availability** (share of a fleet fit at a date or over
  an evaluation period), **time-budget availability** (share of active service time fit), a
  **guarantee** (a contracted figure, not an outturn), and a **spare ratio** (a fleet margin). Two
  further measures appear in the age series named in the brief and are tagged as such:
  **maintenance cost per mile** and **miles between road calls** (an in-service failure rate).
  Neither is the field quantity.
- **Anchor**: the life stage an observation represents — `new`, `mid-life`, `end-of-life` — as in
  the evidence standards.
- **Donor curve**: an age slope taken from a class of the same type and generation and applied to a
  class with only one age point, marked `interpolated`.

## Access failures recorded for the next pass

- The built-in `websearch` (Exa) returned HTTP 402, "You have exceeded your credits limit", on the
  first query; no search surface was available all pass. Every source here was reached by direct
  fetch of a named URL.
- The fetch tool rejects `application/pdf`. The workaround `https://r.jina.ai/<pdf url>` rendered
  the FTA, CARB, ATRI, Boudart-Figliozzi and NREL PDFs and is the reason those tables could be
  read. PDFs hosted at `nrel.gov` and `docs.nrel.gov` returned HTTP 422 through that proxy, so the
  underlying NREL evaluation reports (ZEBA Fourth Report; Foothill) could not be read and the NREL
  definition of "availability" remains unverified; the CARB review's quotations are used instead.
- A call to the `general` subagent for a second route was refused by the environment:
  "Subagent depth limit reached (1)". No second route was possible; this is why the search surface
  could not be covered.
- Shell execution was denied all pass ("Permission denied: shell"), so local PDF extraction and
  the application gate (`validate_evidence.py`) could not be run. This pass writes a research
  register, not a target file, so the gate does not apply to it.
- The ONS bulletin "Sickness Absence in the UK Labour Market" returned HTTP 404 at two URLs.
- Internet Archive metadata search found only four London Transport annual reports (1998-2003),
  which have no text layer; no Ministry of Transport "Municipal Passenger Transport Undertakings"
  item exists on the Archive. Historic Hansard search is still broken (as recorded in the earlier
  reports).

## Road: the age points found

All four points of the fitted curve are **fleet availability** measured by NREL fleet evaluations
and quoted in CARB's review [S1][S2]. Each is an average over a 12-month evaluation of ten to
twelve buses.

| Class and fleet | Age measured | Value | Measure | Grade | Anchor |
|---|---:|---:|---|---|---|
| Foothill Transit NABI CNG MY2014 (8 buses) | 0-1 | 94% | fleet availability | MEASURED | new |
| Foothill Transit Proterra BEB MY2014 (12 buses) | 0-1 | 90% | fleet availability | MEASURED | new |
| AC Transit Gillig diesel MY2013 (10 buses) | 1 | 88% | fleet availability | MEASURED | new |
| AC Transit Van Hool diesel MY2009 (4 buses) | 4 | 82% | fleet availability | MEASURED | early mid-life |
| SunLine New Flyer CNG MY2008 (5 buses) | 4-6 (avg 5) | 88% | fleet availability | MEASURED | mid-life |
| AC Transit fuel-cell bus MY2010 (12 buses) | 3 | 72% (78% excl. one long-down bus) | fleet availability | MEASURED | early mid-life |

The **same-fleet pair** (AC Transit Gillig age 1 and Van Hool age 4, same evaluation period, same
operator, both diesel) is the only pair in which class, fleet, period and measure all match.

### Age series of other measures (recorded, not fitted)

| Series | Ages and values | Measure | Why not availability |
|---|---|---|---|
| FTA road-call rate, five US operators [S3] | slope 1.3-1.9 × 10⁻⁵ road calls per mile per year of age (derived from Table 7-9: 320 riders ÷ 6.8 riders per call ÷ 100 buses ÷ 35,000 miles = 1.34 × 10⁻⁵; 25k case 1.32; 45k case 1.85) | in-service failures per mile | a failure frequency, convertible only with an unmeasured downtime per failure |
| FTA 10/12/14-year retirement tables [S3] | retirement at 10 yr: $25,000 O&M a vehicle-year; 12 yr: $27,000; 14 yr: $29,200 (35,000 miles a year) | life-cycle annualised O&M cost | cost, and a whole-life average at each retirement age, not a value at that age |
| King County age effect [S4] | new articulated diesel bus $1.70 O&M a mile; all maintenance costs rise about 1.5% a year with age | O&M cost per mile | cost |
| NYCT Orion VII Gen I hybrid [S5] | age 2: $1.23 maintenance a mile ($2.30 in CARB's $100/hour restatement), PMI $0.175, 5,188 miles between road calls; age 3: $1.42 ($2.58), PMI $0.204, 6,250 miles | cost per mile; miles between road calls | cost and failure rate; note the road-call rate **improved** from age 2 to 3 while cost rose |
| ATRI Class 8 tractors [S6] | miles between breakdowns 36,891 (2025, fleet age 3.6), 38,249 (2024), 37,700 (2023); trade cycle 7.0 yr / 633,772 miles; **no R&M-by-tractor-age table exists in the 2026 edition** | miles between unscheduled repairs | failure rate at a fleet average age |

## The fitted curve and the engine mapping

**Modern low-floor transit bus (diesel/CNG), US — fitted class curve.**
`A(age) = 90 − 2.0 × age` (direct reading of the NREL availability measure), or
`A(age) = 89 − 1.7 × age` after converting to the field's service-day basis at a 300-day duty
(`A_field = 300 ÷ (300 + 365 × (1 − A/100))`, which maps 88 → 87.3 and 82 → 82.0). Fit: two points,
one fleet, linear by default. Cross-fleet check: Foothill new CNG 94 and SunLine age-5 CNG 88 sit
±5 points off the line, so operator effects are about as large as the age effect; the fit is a
donor slope, not a universal law. **Confidence: low** (two points; one fleet; the NREL availability
denominator is unverified). **Anchor: the curve is anchored at `new` (age 0-1) and at early
mid-life (age 4); there is no end-of-life point at all.**

Engine mapping (per [wear-availability-curves](wear-availability-curves.md)), for a 7-year
mid-life overhaul cycle — the drivetrain rebuild cycle stated by CARB/FTA ("cost peaks at roughly
6 to 7 years and 12 to 14 years"; engine rebuilt about every 7 years) [S1][S3]:

| Field | Direct reading | Service-day reading |
|---|---:|---:|
| `starting_availability` (cycle start, age 0) | 90 | 89 |
| `minimum_availability` (cycle end, age 7) | 76 | 77 |
| `availability_decay_start_km` | 0 | 0 |
| Flat-policy alternative (both endpoints at cycle mean) | 83 | 83 (82.9) |

If the pakset overhaul interval for the class is 12 years rather than 7, the same curve gives 66 at
the cycle end. The lifetime decline across overhauls is not representable by the static descriptor
(engine gap, already recorded).

**Transfer to the pakset classes.** The measurements are of US transit buses. They are a class
curve for that class, and a **donor slope** for the pakset's modern bus classes (diesel/battery,
1987-2026). Applying them to UK classes is an analogue and needs a recorded
`[USER-DIRECTION:date]` under evidence-standards rule 4. **No age point exists for any historical
UK road class** (early petrol bus, London-type diesel bus, provincial buses, coach, rigid or
articulated lorry, van, trailer): the LTE 1975/1977 counts and the BRS 1956 allowance are
fleet-wide with no age split (rows in the register record the missing age tag). The only age
information for those classes is external: the FTA road-call slope is the one measured age slope
for the unscheduled-repair component, and it is US and modern.

## Horse and human-powered vehicles: anchors only

**No age-tagged availability observation exists for any horse or human-powered class.** What the
sources give is *working life by age and duty* — a wastage measure, not a time-fit measure — which
nevertheless fixes the life stages a future curve would use:

| Class and duty | Ages and working life | Source | Measure |
|---|---|---|---|
| London omnibus horse | bought at 5, works 5 years (stud 17,000; 12 miles a day); "some of the young ones will be worked out in eighteen months, some will last seven years" | Gordon 1893 [S7] | working life |
| Tram horse | same sort of horse, bought at the same age, "worked out in four-fifths of the time" — 4 years | Gordon 1893 [S7] | working life |
| London cab horse | average service 2½ years (1st ed.) rising to 3½-4 years (5th ed. 1901); "bought at all ages", so no fixed age anchor | Fitzwygram 1901 [S8] | working life |
| Job/carriage horse | 7 years in good places; 3-4 where knocked about | Fitzwygram 1901 [S8] | working life |
| Railway, omnibus, cab, parcel firms (table) | purchase at 5-6 years; service 5-6 years at the London General; other cells garbled in the scan OCR — do not quote | Fitzwygram 1901 [S8] | working life |

So a horse's life curve runs **new-in-work at 5-6 years to end-of-working-life at 9-13 by duty**
(omnibus 10-11, tram 9-10, cab variable, railway 18-20 when cast). The time-budget levels in
[wear-bio-availability-research](wear-bio-availability-research.md) (heavy draught 96.4, tram 95.1,
stage-coach 95.7, canal 96.5, all ESTIMATE rung 5) are fleet averages at an unstated age and are
not curve points; a horse age curve cannot be fitted until a stud sick-book or veterinary return
gives days lost per horse-year at two ages. The army veterinary route was tested this pass: *The
Veterinary Journal* vol. LXXVI (1920) contains no admissions-by-age table; the annual "Statistics
of the Army Veterinary Department" appear in other volumes and remain the named route. For the
human-powered classes even the modern analogue (ONS sickness absence by age) failed to load.

## What would move the result most

1. **An operator return of bus availability (days out of service per vehicle-year) by vehicle age**
   — this would replace the two-point donor fit with a class curve and settle the NREL denominator.
2. **The NREL ZEBA/Foothill methodology sections** — one paragraph defines the availability
   denominator and would raise every curve row from `low` to `medium` confidence.
3. **A stud sick-book or veterinary return with days lost per horse-year by age** — the single
   source that would lift every horse class from rung 5.

## Three weakest rows in the register

1. **Fitzwygram's mixed-employers table** — age- and duty-tagged but the scan OCR garbles the
   numeric cells; only the purchase ages and the London General duration are safely readable.
2. **SunLine CNG age-5 point (88%)** — different operator and traction from the fitted pair, mixed
   2012-2015 evaluation window, each bus over 220,000 miles before the test; it pulls against the
   fitted decline and is the reason the fit is offered as a band, not a line.
3. **The FTA road-call slope row** — derived from a riders-impacted table via an assumed 6.8
   riders per road call, with no intercept readable from the figure; it can shape an age curve for
   the unscheduled-repair component only after an assumed downtime per failure is supplied.

## Sources

- **[S1]** California Air Resources Board, *Appendix G: Literature Review on Transit Bus
  Maintenance Cost* (originally August 2016; revised June 2020), pp. 5-20, quoting the NREL
  evaluations listed below. Read 2026-11-30 via the r.jina.ai PDF proxy.
  https://ww2.arb.ca.gov/sites/default/files/2020-06/Appendix%20G%20Literature%20Review%20on%20Transit%20Bus%20Maintenance%20Cost.pdf
- **[S2]** NREL, *Zero Emission Bay Area (ZEBA) Fuel Cell Bus Demonstration Results: Fourth Report*
  (July 2015) and *Foothill Transit Battery Electric Bus Demonstration Results* (January 2016), as
  quoted by [S1]. The NREL-hosted PDFs returned HTTP 422 through the PDF proxy and were not read.
- **[S3]** Federal Transit Administration, *Useful Life of Transit Buses and Vans*, Report
  FTA VA-26-7229-07.1 (April 2007), Tables 7-7, 7-8, 7-9, Figure 7-15, ch. 6 "Bus Durability".
  https://www.transitwiki.org/TransitWiki/images/6/64/Useful_Life_of_Buses.pdf
- **[S4]** Boudart, J. and Figliozzi, M., *A Study of the Key Variables Affecting Bus Replacement
  Age Decisions and Total Costs*, TRB 91st Annual Meeting paper (November 2011), p. 6, quoting the
  King County Trolley Bus Evaluation (May 2011).
  https://web.cecs.pdx.edu/~maf/Journals/2012_A_Model_and_Study_of_the_Key_Variables_Affecting_Bus_Replacement_Age_and_Lifecycle_Costs.pdf
- **[S5]** Barnitt, R., *BAE/Orion Hybrid Electric Buses at New York City Transit: A Generational
  Comparison*, NREL/TP-540-42217 (revised March 2008), Tables 4-11.
  https://www.afdc.energy.gov/pdfs/42217.pdf
- **[S6]** American Transportation Research Institute, *Analysis of the Operational Costs of
  Trucking: 2026 Update* (July 2026), Tables 5, 6, 8, and Key Performance Indicators p. 46.
  https://truckingresearch.org/wp-content/uploads/2026/09/ATRI-Operational-Costs-of-Trucking-07-2026.pdf
- **[S7]** Gordon, W. J., *The Horse World of London* (London, 1893), chapter I, "The Omnibus
  Horse", pp. 9-28. https://www.victorianlondon.org/publications6/horse-01.htm
- **[S8]** Fitzwygram, J. H., *Horses and Stables*, 5th ed. (London, 1901), paras 9, 199a,
  pp. 5-6, 102-104. https://archive.org/download/horsesstables00fitzuoft/horsesstables00fitzuoft_djvu.txt
- **[S9]** *The Veterinary Journal*, vol. LXXVI (1920), full volume read; no admissions-by-age
  table. https://archive.org/download/in.ernet.dli.2015.20419/2015.20419.The-Veterinary-Journal-Vol-lxxvi-1920_djvu.txt

**Theory-of-mind audit.** Performed. It found and corrected: "availability" used before the four
measures were defined; the fitted curve quoted without saying which reading of the denominator it
used; and the horse life stages quoted without saying that working life is a wastage measure and
not a level of the field quantity. Every value marked `UNAVAILABLE` names the route that would
replace it.
