---
status: draft
verified: external sources read 2026-11-30 (URLs in the source list); class scopes and shares
  quoted from the named availability reports, 2026-11-30; no `.dat` value asserted
---
# Electric traction availability: electric-specific age and contract evidence

**Covers**: this report and [wear-electric-availability-rows.csv](wear-electric-availability-rows.csv).
The pass exists because [wear-rail-urban-curves-research](wear-rail-urban-curves-research.md) moved
electric classes down a diesel-locomotive donor slope and the user rejected that transfer
(correction section of that file, 2026-11-30). This pass looks only for **electric-specific**
evidence: two or more ages or years for the same class and the same measure, or an
electric-specific slope. No diesel donor is used, and no class level from the earlier reports is
restated. The field quantity is the share of active service time for which a vehicle is fit for
revenue traffic
([evidence-standards](../evidence-standards.md), [engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls)).

**Terms.** *Availability* (the field quantity) is active service hours divided by active service
hours plus downtime hours, downtime counting examinations, overhauls, repairs and waiting.
*Fleet-share availability* is the share of a fleet available at an instant or averaged over a
period; it is a different measure. *Peak vehicle availability* is the share of a fleet in service
in the peak hour. *Contract availability target* is a figure a maintenance contract requires or
pays against; it is a floor, not an outturn. *Outturn* is what the operator actually recorded. A
*TAS sheet* (trains available for service sheet) is London Underground's daily record of the
location and composition of serviceable trains, defined in ARUC Schedule 1. *Age* is years since
entry into service. An *anchor* is the life stage a value represents: `new`, `mid-life`,
`end-of-life` or `fleet-average` with its years. A *class* is a group of like vehicles within a
waytype and traction type sharing the maintenance regime, duty, era and technology; class scopes
and shares are quoted from [powered rail traction](wear-rail-traction-availability-research.md),
[London Underground and metro stock](wear-underground-availability-research.md) and
[electric trams 1950-1989](wear-tram-1950-1989-availability-research.md). A *rung* is the
estimation-protocol level from 1 (measured) to 5 (analogical prior) in
[wear-research-brief](wear-research-brief.md). Grades follow [claim-tags](../claim-tags.md).

## 1. What the pass found

1. **One class has an electric-specific availability series: TR4, modern light rail (Manchester
   Metrolink).** The operator's service performance reports publish "Tram availability", defined
   as "percentage of the fleet that has been available during each period", with a 90 per cent
   target level and a period-by-period outturn. Two twelve-month windows were read (averages 88.5
   per cent to February 2021 and 88.5 per cent to May 2021), with per-period values 87.0-90.3 per
   cent, and a 2026 fleet statement of "peak vehicle availability of over 90 per cent". Both
   windows are pandemic years on a mixed-age fleet, so the pair is flat and yields no age slope.
2. **U11 (1995/96 stock) has contract evidence but no availability target.** The route left open
   by the curves pass — the published ARUC schedules 9-11 of the Northern line Alstom PFI — is now
   closed: the schedules were read in full (via Wayback captures; see §6). They set a fixed usage
   payment per train per month and delay-related compensation rates. They contain **no vehicle-
   availability target and no availability outturn**. The contract records trains available for
   service daily (the TAS sheet definition) but publishes no number.
3. **MU5 has age-0-2 electric-specific failure evidence, not availability.** The body of the
   Ministry of Transport 1962 Final Report on failures of multiple-unit electric trains (the
   1961-era Glasgow and Eastern Region dual-voltage EMUs, entry into service 1960-62) was extracted
   in this pass — the extraction route recorded as closed in
   [report 21](research-pricing-report-21.md) §9.1 is now open. It gives measured component
   failure shares at age 0-1 and fleet mileage accumulation, on a component measure that has no
   stated conversion to availability.
4. **Every other class is UNAVAILABLE for the age-curve question**, with its route named in §5:
   EL1-EL4, MU4, MU6, U6-U8, U10, U12, S4, S5, TR2, TR3. The Class 395 (MU6) and Class 92 (EL4)
   contracts were checked and carry no published availability figure.

## 2. Contract evidence, with the measure and its conversion

### 2.1 U11, 1995/96 stock: the Alstom PFI ARUC schedules (read in full)

Source: Northern line maintenance service contract, 2002 Amended and Restated Usage Contract
(ARUC) terms, TfL publication page
(`https://tfl.gov.uk/corporate/publications-and-reports/northern-line-maintenance-service-contract`),
schedules read from the Wayback Machine captures of the 2021 `content.tfl.gov.uk` PDFs.

| Schedule | What it fixes | Figure | Measure |
|---|---|---|---|
| 1 (Definitions, 87 pp) | "TAS Sheet" = the trains available for service sheet; "Defective" = not fit for operation and/or use on the Northern line; "RAMS" = reliability, availability, maintainability and safety | — | definitions only |
| 9 (Usage Payments, 3 pp) | Monthly usage payment in Parts A-D by contract period | amounts in Part A-D tables | payment, not availability |
| 10A (Services Element, 9 pp) | Services Element per train per month in the Delivery Period | **£20,675 per train per month**, pro-rated by days held | payment per train; adjusted only for indexation (0.15 materials, 0.55 labour, 0.30 RPI, times 0.95), timetable changes (£0.19 per fleet-km against a scheduled annual fleet kilometreage of 9,136,000 km; clause threshold 12,250,000 km) and staff levels |
| 11 (Compensation, 4 pp) | Delivery delay, run-time overrun, platform closure | £1,543 per train per day late delivery (cap £15.75m; £47.25m aggregate with the other heads); £710,000 per second of run-time overrun beyond 10 s; £5 per platform-minute of closure; £17.50 per platform-minute of line disruption | delay compensation, not availability |

**Finding.** The measure the 2026-11-30 curves pass expected — a contractual availability
definition and target for the 1995/96 stock — does not appear in the published schedules 9-11.
Payment is per train per month regardless of serviceability; the incentive in the published text is
delay compensation. The contract's own availability vocabulary (TAS sheet, Defective) records that
trains available for service were tracked daily, so a contractual availability series exists
inside the contract administration; the published schedules do not give a target. Schedule 10
Parts B and C-1 to C-3 (payment adjustments for the post-delivery periods) are referenced by the
published text but are **not in the published set**; they are the remaining route.

Conversion: none. There is no figure to convert. The duty datum is usable elsewhere: 9,136,000
scheduled fleet-km a year over 106 six-car trains is 9,136,000 ÷ 106 = **86,200 km a train-year**
(DERIVED), consistent with the 120,000 km duty assumed in the Underground report.

### 2.2 TR4, modern light rail: Manchester Metrolink

Source: Greater Manchester Combined Authority, *Metrolink Service Performance Report* (GMTC
papers), PDFs read in full: report to GMTC 19 March (year 2021, covering the 12 months to February
2021) `democracy.greatermanchester-ca.gov.uk/documents/s13692/08 GMTC MRN 20200319 Metrolink
Service Performance Report.pdf`, and report to GMTC July 2021 (12 months to May 2021)
`democracy.greatermanchester-ca.gov.uk/documents/s15584/08 gmtc mrn jul 21 metrolink service
performance report.pdf`.

- **Measure, stated at source**: "Tram availability shows percentage of the fleet that has been
  available during each period." Periods are the four-week control periods; the reports carry a
  thirteen-period chart and a twelve-month average.
- **Target (floor), stated at source**: "Staffing levels as a result of covid have made it
  difficult to reach the **90% target level for tram availability**" (report to GMTC July 2021,
  para 3.9). `STATED`.
- **Outturn, measured**: twelve months to February 2021, thirteen periods 88.1, 89.5, 87.0, 87.4,
  87.2, 89.9, 89.6, 88.2, 87.5, 89.2, 90.3, 88.6, 88.6 per cent; twelve-month average **88.5 per
  cent**. Twelve months to May 2021: thirteen periods 87.2 to 90.3 per cent; twelve-month average
  **88.5 per cent**. `MEASURED` (chart values read from the PDF text layer). The reports state
  availability "dipped below 90% in both periods 10 and 11" (2020/21) and attribute the shortfall
  to component faults, pandemic staffing and criminal damage removing trams for repair.
- **2026 fleet statement**: "Metrolink achieves a peak vehicle availability of over 90%, meaning
  that during the morning peak, over 130 trams are in service as 2 car or 4 car, coupled units"
  (IMechE technical lecture page, Mike Todd, Head of Rolling Stock Delivery, KeolisAmey Metrolink,
  8 September 2026; 147-vehicle M5000 fleet delivered 2009-2022). `STATED`; the measure is peak
  vehicle availability, not a period average.

**Conversion to the field quantity.** Fleet-share availability `f` converts under the steady-state
convention of [wear-availability-curves](wear-availability-curves.md): `field = 100 × (1 − f)`.
For the 88.5 per cent windows: unavailable share 1 − 0.885 = 0.115, so the field quantity is
100 × 0.885 = **88.5 per cent** on that convention (`DERIVED`, trivial arithmetic). The
convention is an approximation in both directions: a fit tram stabled off-peak counts as
available in the fleet share and not in the active-service denominator (bias upward), while a
repair that runs through service hours costs more active time than its share of the calendar
(bias downward). The per-period range 87.0-90.3 per cent is the period-to-period spread, not an
age spread: the M5000 fleet was aged 0-13 across the two windows.

### 2.3 MU6, modern EMU: Class 395 maintenance contract

Source: Southeastern news release, "Southeastern and Hitachi Rail agree new deal to maintain UK's
fastest trains", 5 December 2024, read in full
(`https://newsroom.southeasternrailway.co.uk/news/southeastern-and-hitachi-rail-agree-new-deal-to-maintain-uks-fastest-trains`).
From 12 January 2025 the 29 Class 395 six-car EMUs move from a Hitachi Train Service Agreement
(TSA) to a Technical Support and Spares Supply Agreement (TSSSA), with maintenance brought
in-house at Ashford and Hitachi providing technical support and spares. The release says the
contract is "intended to reduce costs, and improve the availability of the units". **No
availability target, definition or outturn is published.** `STATED` (contract terms, no figure).

### 2.4 EL4: the Class 92 contract

The 2018 GBRf/Alstom full-maintenance contract for 12 Caledonian Sleeper Class 92 locomotives
(about £15m over 12 years; [report 50](research-pricing-report-50.md) row 19) is a priced
maintenance contract with no published availability clause. This pass re-checked the press
coverage (Alstom, GBRf, Railway News, Mass Transit, Rail UK, April 2018) and found no availability
measure. `UNAVAILABLE` for EL4.

## 3. Age points found this pass

| Class | Age or year | Value | Measure | Source | Grade | Anchor |
|---|---|---:|---|---|---|---|
| TR4 (Metrolink) | 2020/21 (fleet aged 0-13) | 88.5% (periods 87.0-90.3) | fleet-share availability, period average | GMCA report to GMTC 19 March 2021 | MEASURED | fleet-average 2020-2021, pandemic years |
| TR4 (Metrolink) | 12 months to May 2021 (fleet aged 0-13) | 88.5% (periods 87.2-90.3) | fleet-share availability, period average | GMCA report to GMTC July 2021 | MEASURED | fleet-average 2021-2022, pandemic years |
| TR4 (Metrolink) | contract level, 2020-2021 | 90% | contract availability target (floor) | GMCA report July 2021, para 3.9 | STATED | target, not an outturn |
| TR4 (Metrolink) | 2026 (fleet aged 0-17) | over 90% | peak vehicle availability | IMechE lecture page, 8 Sep 2026 | STATED | fleet-average 2026, peak measure |
| MU5 (Glasgow and Eastern Region dual-voltage EMUs) | age 0-1 (service Nov-Dec 1960) | 35% of 68 transformers damaged (24, of which 5 failed in service) | component damage share | MoT, *Failures of Multiple-unit Electric Trains on British Railways: Final Report* (Brigadier C. A. Langley, 17 March 1962), para 173 and Table 16 | MEASURED (component; no conversion to availability) | new (introduction crisis) |
| MU5 (same fleets) | age 0-2 (to 31 Dec 1961) | nearly 20,000,000 unit-miles, adding 1,500,000 a month | cumulative fleet mileage | same report, para 19 | STATED | new |
| MU5 (same fleets) | age 0-2 (to 31 May 1962) | 28,000,000 unit-miles | cumulative fleet mileage | Hansard, HC Deb 6 June 1962 vol 661 cc60-1W, "Electric Trains (Report)" | STATED | new |
| U10 (1992 stock) | 2023/24 (age about 31) | about 7 trains short daily after timetable reduction | fleet shortage count | TfL FOI-3967-2324 risk register entry, "Central trains risk L2 Fleet availability Impacting on service" (scanned PDF, no text layer; search-index snippet only) | UNAVAILABLE (route open) | end-of-life |

The MU5 component evidence is electric-specific and age-tagged but measures a different quantity:
a share of transformers damaged, not a share of service time. No source read gives the repair
duration that would convert it. It is recorded as the strongest age-0-1 observation for the class
and is not applied.

## 4. Curves and slopes

No electric-specific availability slope can be fitted. The two TR4 windows are the same measure
and the same fleet, but both are pandemic years and the fleet ages are mixed within each window;
88.5 to 88.5 is a flat pair, not a slope. The Metrolink period series (87.0-90.3) is
period-to-period noise around a level, not an age trend. The diesel donor slopes
(wear-rail-urban-curves §2) remain **withdrawn** for EL3, EL4, MU4, MU5, MU6, U6-U12, S4, S5 and
TR2-TR4; nothing in this pass replaces them. The classes keep their flat time-budget values from
the area reports (not restated here) and `availability_decay_start_km` 0, with the age curve
recorded as an engine gap in [wear-availability-curves](wear-availability-curves.md).

For normalising any future observation for TR4, the class's own measure is the Metrolink
fleet-share return: `field = 100 × (1 − f)` as above. For every other class there is no
electric-specific normaliser; the observation must be recorded at its stated age until one exists.

## 5. Rows added, and what remains unavailable

**Applied 2026-11-30.** This report's own numeric additions are the TR4 Metrolink fleet-share rows
and the BR stock-and-under-repair means behind EL1 (90.7) and MU4 (92.5). TR4 takes 89 from the
rail-traction time budget, which is the class value; EL1 takes the 90.7 as a nine-date fleet mean;
MU4 keeps its time budget 91, with 92.5 recorded as a cross-check. The fleet measures cannot be
netted of the works overhaul, so they carry a recorded double count. The applied rows are in
`wear-availability-targets.csv` and the record is
[dat-pass-2026-11-30](dat-pass-2026-11-30.md).

[wear-electric-availability-rows.csv](wear-electric-availability-rows.csv) carries 22 rows: 3
TR4 Metrolink outturn rows (2 MEASURED fleet-share windows, 1 contract target STATED), 1 TR4 peak
statement (STATED), 1 U11 ARUC contract row (UNAVAILABLE, with the payment terms in the basis),
1 U11 duty row (DERIVED mean_annual_km 86,200), 1 MU5 row carrying the 1962 component evidence
(UNAVAILABLE for the field quantity), and 15 UNAVAILABLE class rows.

| Class | Sought | Route |
|---|---|---|
| EL1 DC electric (ES1-73) | examination ladder or fleet returns at two dates | Southern Region and LMR electric-locomotive maintenance instructions; the 1969 return of locomotives available against strength by class at The National Archives (the RMweb lead in [report 21](research-pricing-report-21.md) §4.4); depot returns at the NRM |
| EL2 LU electric locomotives | examination ladder or availability count | London Transport Museum LTM 36370, *The Overhaul of Underground Rolling Stock* (1934); Met and District locomotive maintenance instructions |
| EL3 AC tap-changer (81-86) | any numeric point at a stated age | SR/LMR electric depot returns; *Modern Railways* motive-power surveys (print; archive route); BRB annual reports at Kew/BL |
| EL4 AC thyristor (87-92) | contract availability target or outturn | the GBRf/Alstom contract schedules (not published; FOI to GBRf or Alstom); Network Rail Class 92 hire documentation; the 2023 Class 99 Stadler full-service contract (TED award notice) as the modern comparison |
| MU4 first-generation EMU | availability at two dates pre-1960 | Southern Region EMU depot returns; BRB and BTC annual reports; the 1962 MoT report covers only the new AC EMUs |
| MU5 BR-era EMU | availability, not failure counts | BRB annual reports 1962-1999 (Kew/BL); *Modern Railways* EMU surveys; the same MoT report's appendix tables as printed |
| MU6 modern EMU | contract targets and outturns for Classes 700, 345, 800 | IEP maintenance agreement and TSA schedules (DfT/Agility Trains); Thameslink rolling stock contract; Elizabeth line rolling stock contract (TfL); GOV.UK contract notices |
| U6 1959/62 stock | any numeric point | London Transport annual reports 1959-2000 (LMA/HathiTrust); *Underground News* 1967-2000 |
| U7 1967 stock | as U6 | as U6 |
| U8 1973 stock | as U6 | as U6 |
| U10 1992 stock | the FOI risk-register figure read as text | TfL FOI-3967-2324 (scanned; OCR or page-image read); Jubilee/Central line reliability returns 1993-2024 |
| U11 1995/96 stock | availability target or outturn | ARUC Schedule 10 Parts B and C-1 to C-3 (referenced, not published; FOI to TfL); Alstom ARUC contract administration TAS sheets; Tube Lines PPP performance reports 2003-2010 |
| U12 2009 stock | availability target or outturn | the Bombardier/Alstom maintenance regime for the Victoria line (TfL Board papers 2003-2011; FOI); TfL performance reports |
| S4 A/C/D stock | availability at two dates | Metronet SSL performance regime 2003-2008; PPP Arbiter performance reports (UK Government Web Archive); LU annual reports |
| S5 S stock | availability target in the Bombardier regime | TfL FOI log (rolling stock data sheets are technical; the maintenance regime is the route); Bombardier/Alstom TSSSA schedules |
| TR2 early electric tram | cars available at two dates pre-1950 | Ministry of Transport tramway returns (cars owned and car-miles only); municipal tramways committee minutes |
| TR3 1950-1989 (Blackpool types) | cars available by month | Blackpool Corporation Transport Committee minutes 1950-1989 (Lancashire Archives); Rigby Road works day-books; do not re-search the web sources in [negative-findings](negative-findings.md) |

## 6. Access and method notes

- **Exa websearch returned HTTP 402** ("You have exceeded your credits limit") on 2026-11-30, as
  in the earlier passes. DuckDuckGo's HTML endpoint was used as an index; every page relied on
  above was fetched and read.
- **New route opened: in-browser PDF text extraction.** The TfL live content CDN returns HTTP 401
  for the ARUC PDFs even from a real browser; the Wayback Machine captures of the 2021
  `content.tfl.gov.uk` copies were read instead, extracting text with pdf.js in the page. This
  route reads any PDF that has a text layer and unblocks the "PDF-only" dead ends recorded in
  [report 21](research-pricing-report-21.md) §9.1 and the curves passes. **Scanned PDFs without a
  text layer remain unread**: TfL FOI-3967-2324 and FOI-2825-2526 (S1180 train requirements
  standard, 126 pp) both returned empty text; the remaining route is OCR or page-image reading.
- DuckDuckGo `site:` queries were unreliable and returned unrelated results; direct host searches
  and CDX index queries worked.

## 7. Implication for the engine fields

No value is justified or changed by this pass. If the evidence is later applied, the rows would
work as follows: the TR4 Metrolink rows set a class level for modern light rail on the
fleet-share measure, converted by `field = 100 × (1 − f)` and anchored fleet-average 2020-2022,
with the 90 per cent contract target as a floor for the same measure; the U11 duty row corrects
the Underground duty input; the MU5 component evidence would become a starting-decay input only
if repair durations are found. The diesel donor pairs stay withdrawn.

## Sources

- Greater Manchester Combined Authority, *Metrolink Service Performance Report*, reports to GMTC
  19 March 2021 (12 months to February 2021) and July 2021 (12 months to May 2021), read at
  `https://democracy.greatermanchester-ca.gov.uk/documents/s13692/08 GMTC MRN 20200319 Metrolink
  Service Performance Report.pdf` and
  `https://democracy.greatermanchester-ca.gov.uk/documents/s15584/08 gmtc mrn jul 21 metrolink
  service performance report.pdf`. Paras 2.3, 2.5, 3.1-3.9, 3.13.
- IMechE, "Metrolink Operations and Maintenance", technical lecture, Mike Todd (Head of Rolling
  Stock Delivery, KeolisAmey Metrolink), 8 September 2026, read at
  `https://nearyou.imeche.org/eventdetail?id=23789`.
- Transport for London, "Northern line maintenance service contract" (2002 Amended and Restated
  Usage Contract terms), publication page read at
  `https://tfl.gov.uk/corporate/publications-and-reports/northern-line-maintenance-service-contract`;
  ARUC Schedule 1 (Definitions), Schedule 9 (Usage Payments), Schedule 10 (Determination of, and
  Adjustments to, Usage Payments), Schedule 10 Part A (The Services Element) and Schedule 11
  (Compensation for Delay, Train Performance and Station or Platform Closure) read in full from
  the Wayback Machine captures of `https://content.tfl.gov.uk/1-2-aruc-schedule-1.pdf` (capture
  20210925171913), `9-1-aruc-schedule-9.pdf` (20210925171834), `10-1-aruc-schedule-10.pdf`
  (20210925143546), `10-2-a-aruc-schedule-10a.pdf` (20210925171439) and `11-1-aruc-schedule-11.pdf`
  (20210919191303).
- Ministry of Transport, *Failures of Multiple-unit Electric Trains on British Railways: Final
  Report*, Brigadier C. A. Langley, 17 March 1962, 80 pp, read at The Railways Archive
  (`https://www.railwaysarchive.co.uk/docsummary.php?docID=732`, PDF `documents/MoT_EMUFailures1962.pdf`).
  Paras 19, 173 and Table 16 used.
- Hansard, HC Deb 6 June 1962 vol 661 cc60-1W, "Electric Trains (Report)", read at
  `https://hansard.parliament.uk/commons/1962-06-06/debates/c152b7c7-91a1-4518-b407-2a38e74269a9/ElectricTrains(Report)`.
- Southeastern, "Southeastern and Hitachi Rail agree new deal to maintain UK's fastest trains",
  5 December 2024, read at
  `https://newsroom.southeasternrailway.co.uk/news/southeastern-and-hitachi-rail-agree-new-deal-to-maintain-uks-fastest-trains`.
- Alstom and GB Railfreight press releases, 17 April 2018 (the Class 92 maintenance contract),
  as recorded in [report 50](research-pricing-report-50.md) row 19; the 2024 search re-check
  found no availability term in any of the coverage.
- Class scopes, shares and time-budget levels: [powered rail traction](wear-rail-traction-availability-research.md),
  [London Underground and metro stock](wear-underground-availability-research.md),
  [electric trams 1950-1989](wear-tram-1950-1989-availability-research.md) — quoted, not restated.
- Method: [wear-availability-curves](wear-availability-curves.md) (the fleet-share conversion and
  the donor withdrawal), [evidence-standards](../evidence-standards.md), [claim-tags](../claim-tags.md).

**Theory-of-mind audit.** Performed. It checked that every term with a special meaning is defined
before first use (availability, fleet-share availability, peak vehicle availability, contract
availability target, outturn, TAS sheet, age, anchor, class, rung), that every definite reference
has an antecedent in the text, that each numeric statement names its measure, and that no
statement depends on having watched this session. It found two faults, corrected before writing:
"the 90 per cent target" was cited without the source's own wording, and the MU5 transformer share
was first written as if it were an availability point.
