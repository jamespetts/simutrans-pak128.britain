---
status: draft
verified: none; external sources fetched and read 2026-11-30, no `.dat` value asserted
---
# Ship, canal-craft and aircraft availability: age-tagged observations and curve fits

**Covers:** `New/ai/cost-balancing/wear-ship-aircraft-curves-research.md` and
`New/ai/cost-balancing/wear-ship-aircraft-curves-rows.csv`. This report collects availability
observations that are tagged with the age of the vehicle they measure, for ships, canal craft and
aircraft, so that age curves can be fitted for those types by the method in
[wear-availability-curves](wear-availability-curves.md). It supplements, and does not replace, the
class time budgets in [wear-ship-availability-research](wear-ship-availability-research.md) and
[wear-aircraft-availability-research](wear-aircraft-availability-research.md), which are values at
unstated age. The field quantity is defined in
[evidence-standards](../evidence-standards.md#field-register): the share of active service time for
which a vehicle is fit for revenue traffic, counting surveys, drydocking, checks, overhauls,
repairs and waiting. This pass writes evidence only; it changes no `.dat` file.

## Terms

- **Observation age**: the age of the vehicle or fleet at the moment a source measures it, in years
  since new. A rebuild does not reset it unless the source says so.
- **Measure**: the quantity an observation actually records. The measures in this report are
  **Field Availability** (the field quantity above, computed as service days divided by service days
  plus downtime days), **Off-Hire Days** (days a chartered vessel is off hire, the shipping
  convention: the vessel is not at the charterer's disposal, covering surveys, repairs, positioning
  and yard waiting), **Fleet Availability** (a manufacturer's or operator's percentage for an
  operating fleet, with no stated time denominator), **Dispatch Reliability** (the share of
  scheduled departures leaving within the airline's on-time window; scheduled checks are excluded by
  construction), **Operational Reliability** (the share of flights completed without a technical
  cancellation or delay above a threshold), and **Cost Proxies** (money measures: daily operating
  expenditure, maintenance cost per flight hour, maintenance reserve rates). Only observations of
  the same measure are fitted together.
- **Donor Slope**: a rate of change with age taken from one class and applied to another, when the
  target class has too few age points of its own. A Donor Slope is an ESTIMATE and is named in the
  basis with its source class.
- **Within-Cycle Curve**: the availability shape between two overhauls. **Lifetime Curve**: the
  shape from new to withdrawal. The engine's `starting_availability` and `minimum_availability`
  describe the Within-Cycle Curve only (see [wear-availability-curves](wear-availability-curves.md)
  "The engine mapping").
- **Anchor**: the life stage an observation represents: `new`, `mid-life`, `end-of-life` or a
  fleet average with its age range, as in [evidence-standards](../evidence-standards.md).

## 1. The age points found

All values are in [wear-ship-aircraft-curves-rows.csv](wear-ship-aircraft-curves-rows.csv), one row
per observation, each row opening with its age tag and measure. The table below lists the points
that bear on a curve.

| Class | Age (years) | Value | Measure | Source | Grade |
|---|---|---|---|---|---|
| Motor cargo ship, modern (2020 Bulkers Newcastlemax, 8 newbuilds) | 0-1 | about 6 off-hire days in H2 (fleet total) | Off-Hire Days | 2020 Bulkers Annual Report 2020 | STATED |
| Motor cargo ship, modern (same fleet) | 2-3 | 0 off-hire days in the year | Off-Hire Days | 2020 Bulkers Annual Report 2023 (operational days 2,920 = 8 x 365) | DERIVED |
| Motor cargo ship, modern (same fleet) | 3-4 | 0 off-hire days in the year | Off-Hire Days | same | DERIVED |
| Motor cargo ship, modern (Bulk Sandefjord, Bulk Santiago) | 4.5-4.6 | 13 days per vessel for the five-year special survey (26 days for two) | Off-Hire Days | 2020 Bulkers commercial update, March 2024 | MEASURED |
| Motor cargo ship, modern (same fleet, 4 hulls) | 4.5-5.8 | 24 days per vessel for the five-year special survey (96 days for four; 13 is the low) | Off-Hire Days | 2020 Bulkers Q2 2025 board report | MEASURED |
| Motor cargo ship, modern (same class) | 0-5 (fleet average, first cycle) | 98.4 / 98.9 / 99.3 | Field Availability | DERIVED from the rows above | DERIVED |
| Motor cargo ship, modern (Danaos container fleet, 68-75 ships, stated fleet age 15.1-15.2) | about 15 | 97.2 / 97.6 / 98.3 (years 2022-2025) | Field Availability | Danaos Forms 20-F for 2023 and 2025 | DERIVED |
| Motor cargo ship, modern (Danaos drybulk Capesize, stated age 13.3-15.3) | 13-16 | 87.0 in the acquisition-survey year 2024; 98.0 in 2025 | Field Availability | Danaos Form 20-F for 2025 | DERIVED |
| Motor cargo ship, tanker and bulker pools (Moore Maritime Index) | 0-3 vs 16-23 | OPEX 6,624 vs 7,728.5 USD/day (tankers); 5,281.5 vs 5,905 (bulkers) | Cost Proxy (daily OPEX) | Belesis, Kampouris and Fousteris (2024), Table 8 | DERIVED |
| Airbus A380 global fleet (donor only; no A380 object in the pakset) | 0-1 | 97 per cent technical dispatch reliability (Emirates and Singapore Airlines) | Dispatch Reliability | Wikipedia, Airbus A380, quoting Tim Clark | STATED |
| Airbus A380 global fleet | about 8 | 98.5 per cent availability (manufacturer-side) | Fleet Availability | Wikipedia, Airbus A380 (to September 2015) | STATED |
| Airbus A380 global fleet | career 0-14, reported at 14 | 99 per cent over 800,000 flights | Operational Reliability | Wikipedia, Airbus A380 (December 2021) | STATED |
| Transport fleets (IATA MCX sample, 28 airlines, 2,703 aircraft) | 10.6 (sample average) | 98.86 per cent dispatch reliability | Dispatch Reliability | IATA MCX FY2024 public report | STATED |
| Transport fleets (US DOT Form 41, per RAND MG-486) | bands 0-6 / 6-12 / over 12 | maintenance cost per flight hour +17.6 / +3.5 / +0.7 per cent per year of age | Cost Proxy | RAND MG-486 (2006), Table 4.1 | STATED |
| Canal craft (narrowboat, barge, keel, wherry, dumb barge, tug) | all | none found | — | — | UNAVAILABLE |

## 2. Curves, anchors and confidence

**Ships — a class curve for the Within-Cycle shape, and a Donor Slope for the lifetime shape.**
The 2020 Bulkers Newcastlemax newbuild cohort supplies the first ship age series on one measure.
Its shape is not a ramp but a step: off-hire days are zero at ages 2-4 (measured: operational days
equal ownership days) and fall in a single 13-24-day event per hull at the five-year special survey
(ages 4.5-5.8). The engine pair that represents this is: `starting_availability` 99.7 at the cycle
start (measured non-survey downtime 0-0.8 days a year) and `minimum_availability` 98.1 at the
overhaul interval, so that the smoothstep mean (99.7 + 98.1) / 2 = 98.9 equals the measured cycle
average. The cycle average 98.4-99.3 is DERIVED from measured events; the split between the two
endpoints is ESTIMATE (rung 5) because the observed downtime is a step at the survey, not a slope.
Anchor: fleet average, ages 0-5. Confidence: medium on the cycle average, low on the split.

For the lifetime shape, the Danaos container fleet supplies a mid-life point at a stated age:
about 97.6 at age about 15 (four years of off-hire at the same stated fleet age). The Donor Slope
between the two classes is (97.6 - 98.9) / (15 - 2.5) = **-0.10 Field Availability points per year
of age**, from a newbuild bulk carrier at cycle age 2.5 to a mid-life containership at 15. This
slope crosses classes (bulk carrier to containership) and confounds cycle age with life age, so it
is ESTIMATE rung 5, very low confidence, and may be used only to order classes by age, never as a
measured class value. The Danaos drybulk pair (87.0 in a survey year at age 13-16 against 98.0 the
following year) is a within-cycle contrast at mid life and must not be read as a lifetime decline.

**Aircraft — no curve can be fitted.** Each aircraft measure has at most one observation at a stated
age. The three A380 observations are three different measures (Dispatch Reliability at age 0-1,
Fleet Availability at age about 8, Operational Reliability as a career average over ages 0-14), and
the A380 does not exist in the pakset; it is a Donor Slope candidate for the wide-body jet class
(36 of 230 aircraft objects, 15.7 per cent) only. If the dispatch-reliability family is read
loosely as one measure, the points suggest reliability *growth* of about +0.15 points per year over
ages 0-14 (97 at age 0-1 to 99 as a career average reported at 14), with the IATA sample's 98.86 at
average fleet age 10.6 between them. That reading mixes a technical dispatch figure, a career
operational average and a cross-fleet sample; it is ESTIMATE rung 5, very low confidence, and it
gives a direction (availability does not fall with age in the first 15 years on departure-family
measures) rather than a value. For the Field Availability measure itself there is no aircraft
observation at any age.

**Canal craft — no curve.** No source read states days off service by vessel age for any inland
class. The class values in [wear-ship-availability-research](wear-ship-availability-research.md) §5
remain time-budget averages at unstated age (anchor: fleet average, age unstated), and sea-going
Donor Slopes do not transfer to canal craft, whose regime (blacking every two to three years,
four-yearly safety examination, winter stoppages) differs from the classification-society cycle.

## 3. Why the cost measures are not converted

The RAND MG-486 age bands are a Cost Proxy: maintenance cost per flight hour rises 17.6 per cent a
year at fleet ages 0-6, 3.5 per cent at 6-12 and 0.7 (not significantly different from zero) after
12; airframe-only cost rises 3.1 per cent a year after 12. A conversion to Field Availability would
need downtime hours per maintenance dollar and the split of the rise between real work and warranty
transfer; no source read gives the first, and RAND itself states the 17.6 per cent band "reflects
aircraft coming off warranty", a transfer of cost responsibility rather than more maintenance. The
bands are therefore recorded as a separate measure and as qualitative shape (concave: steep early,
flat after 12; the Boeing 2004 airframe maturity curve is convex, resuming growth after the second
D check at 10-14 years, and the two shapes disagree at old age).

The Belesis OPEX cohorts are likewise a Cost Proxy: a two-decade-old tanker's daily OPEX exceeds a
2018-2022 build's by about 1,105 US dollars (13.96 per cent) and a bulker's by about 624 US dollars
(10.36 per cent). The Moore Maritime Index 2026 bounds the maintenance component: daily repairs and
maintenance are 5.8-9.5 per cent of daily OPEX across bulker sizes and 6.3-8.6 per cent for small
and Handy tankers (DERIVED from the daily tables). Even if the whole age gap sat in repairs and
maintenance, converting it to downtime needs a repair cost per day of downtime that no source read
gives. The Belesis age profile (steep OPEX rise at ages 0-3, constant slope at 4-20, decline after
20 as owners defer maintenance near scrapping) is used as direction evidence only.

## 4. Register conventions in this pass

`wear-ship-aircraft-curves-rows.csv` keeps the 20-column schema of
[wear-rows-availability.csv](wear-rows-availability.csv). Because the schema's quantity list predates
the age-curve work, eight quantity codes carry the measures this task requires beyond the registered
availability fields: `offhire_days`, `dispatch_reliability_pct`, `fleet_availability_pct`,
`operational_reliability_pct`, `opex_daily_usd`, `cost_index_pct_per_year`, `rm_share_opex_pct` and
`maint_reserves_usd_per_fh`. Every row names its measure and age in the first words of `basis`;
Field Availability values use the registered `availability_start_pct` and `availability_min_pct`.
`era_from` and `era_to` carry the observation's calendar years; the age is in `basis` and `notes`.

## 5. Access failures and the escalation attempt

- The built-in `websearch` returned HTTP 402 (Exa credits exhausted) throughout 2026-11-30.
  Discovery ran on DuckDuckGo's HTML endpoint, Crossref and the Semantic Scholar API; pages were
  fetched directly, and PDFs were read through the Jina reader. A search result was never relied on
  without fetching the page.
- `apps.dtic.mil` was under scheduled maintenance, so DTIC ADA275701, *Aircraft Age Impacts on
  Maintenance Requirements* (1993), identified through Crossref, could not be read. Retry route:
  `apps.dtic.mil` or NTIS.
- Koehn (2008), *The Economic Determinants of Vessel Operating Expenses*, DOI 10.1057/mel.2008.5,
  the study Belesis cites for the OPEX-age relationship, is paywalled at Springer; only the
  abstract was readable. Route: a library copy.
- The IATA MCX FY2024 public PDF stops before section 2.4 (Aircraft Leasing and Maintenance
  Reserves). Route: the member version via `mcx@iata.org`.
- An escalation to the `general` subagent for a second route on aircraft age data was attempted and
  refused with "Subagent depth limit reached (1)", because this pass is itself a subagent. The
  specific brief the parent session may wish to launch is: find dispatch reliability or technical
  availability for transport aircraft at two or more stated fleet ages (airline annual reports and
  technical publications, Airbus/Boeing whitepapers, FAA aging-aircraft reports), and maintenance
  reserve rates or balances by aircraft age (lessor investor presentations, Airfinance Journal
  surveys), fetching and reading each source.

## 6. Implication for the engine fields

- `starting_availability` / `minimum_availability` for the modern motor cargo ship class: 99.7 /
  98.1 (curve pair, ESTIMATE) or 98.9 flat (DERIVED cycle average), replacing the single 97.2
  proposed in [wear-ship-availability-research](wear-ship-availability-research.md) §6 only if the
  `.dat` pass accepts the newbuild-cohort evidence; the Danaos age-15 reading of 97.6 supports the
  lower lifetime level. The choice of anchor (cycle start against fleet average) belongs to the
  `.dat` pass under [evidence-standards](../evidence-standards.md#interpolation-extrapolation-and-inheritance).
- Aircraft class values are unchanged: the age evidence adds a direction (departure-family
  reliability grows, maintenance cost grows and flattens) but no Field Availability value. The
  lifetime decline remains unrepresentable in the engine fields, as recorded in
  [wear-availability-curves](wear-availability-curves.md).
- Canal craft class values are unchanged and stay at unstated age.
- Open double-count question, unchanged from
  [wear-aircraft-availability-research](wear-aircraft-availability-research.md) §9: if a `.dat` pass
  charges survey or check time through `overhaul_month_tenths`, the same days must leave the
  availability field.

## 7. Rows added

`wear-ship-aircraft-curves-rows.csv` holds 37 rows. By grade: 8 MEASURED, 12 STATED, 12 DERIVED,
2 ESTIMATE and 3 UNAVAILABLE. By subject: 5 ship off-hire event rows (2020 Bulkers, ages 0-5),
6 Danaos off-hire rows (container fleet at age about 15 and drybulk Capesize at 13-16), 6 ship
Field Availability rows converted from the off-hire measures (including the curve pair), 6 Belesis
OPEX cohort rows and 2 Moore Maritime Index repairs-share rows (Cost Proxies), 1 age-tagged Lloyd's
Register survey-rule row, 3 A380 reliability rows, 1 IATA dispatch-reliability row, 4 RAND
maintenance-cost age-band rows, and 3 UNAVAILABLE rows (canal-craft age curve, aircraft Field
Availability by age, maintenance reserves by age).

## 8. The three weakest rows

1. **The ship Donor Slope (-0.10 points/year)**, implied by the DERIVED age-0-5 and age-15 points:
   it crosses from a newbuild Newcastlemax bulk carrier to a mid-life containership and confounds
   cycle age with life age (rung 5, very low).
2. **The A380 career-average row** (99 per cent operational reliability over ages 0-14): a
   cumulative average cannot be fitted as a point at age 14, and the measure differs from the
   age-0-1 dispatch-reliability row it would slope against.
3. **The 2020 Bulkers H2-2020 row** (about 6 off-hire days): the source does not say whether the
   figure is fleet-total or per vessel, and the cause (crew-change route deviations) is not a
   maintenance event.

## What would move each curve

- **Ships.** A per-vessel off-hire log for any class covering a full five-year cycle, or an owner's
  availability return at two stated hull ages, would replace the Donor Slope with a class curve. The
  Moore Maritime Index vessel-level database (access by arrangement with Moore Greece) would give
  OPEX and repairs-and-maintenance by vessel age directly.
- **Aircraft.** DTIC ADA275701 when `apps.dtic.mil` is back in service; an airline engineering
  return giving days unserviceable at two fleet ages; the MCX member version's age-band tables.
- **Canal craft.** The Fellows, Morton & Clayton docking book (BW118), the Polesworth Dock ledger
  (BW153/56/2) and the Grand Union Canal Carrying Company account books (BW58/3/1/7) at the Canal
  & River Trust archive: a boat-by-boat repair account would give days off service per boat-year.

## Sources

- 2020 Bulkers Ltd, *Annual Report 2020*, *Annual Report 2022*, *Annual Report 2023*, *Board of
  Directors' Report Q2 2025*, and *Commercial update for March 2024*, at
  https://2020bulkers.com/investor-relations/ and
  https://storage.mfn.se/f3b9cbcf-7b8c-48ca-b1c2-4ff6987ec012/2020-bulkers-board-of-directors-report-q2-2025.pdf,
  read 2026-11-30.
- Danaos Corporation, Forms 20-F for 2023 (filed 2024-02-29) and 2025 (filed 2026-02-27), SEC EDGAR
  CIK 0001369241, read 2026-11-30.
- Belesis, N. D., Kampouris, C. G., and Fousteris, A. E. (2024), "Vessels' operating expenses: A key
  variable on companies' strategic decisions", *Corporate and Business Strategy Review* 5(2),
  102-117, DOI 10.22495/cbsrv5i2art9; PDF read at
  https://pdfs.semanticscholar.org/1f41/d1c79b5d6b90898e728c9453d3f030b6c8c4.pdf and cached at
  `ai/temp/wear-ramp/vessel-opex-mmi.pdf`.
- Moore Maritime Index 2026, *Results for the Financial Year 2025*, Moore Greece, cached at
  `ai/temp/wear-ramp/mmi-2026.pdf`, read 2026-11-30.
- Dixon, M. (2006), *The Maintenance Costs of Aging Aircraft: Insights from Commercial Aviation*,
  RAND Corporation MG-486, https://www.rand.org/content/dam/rand/pubs/monographs/2006/RAND_MG486.pdf
  (the copy cached at `ai/temp/wear-ramp/rand-mg486.pdf` was read 2026-11-30).
- IATA, *Maintenance Cost Data eXchange (MCX) Executive Report, FY2024 Data*, January 2026, public
  version, read 2026-11-30.
- Wikipedia, "Airbus A380", Operational history section, read 2026-11-30.
- Lloyd's Register *Rules and Regulations* 1948-1949 and July 2007, as recorded in
  [wear-rows-ships-aircraft.csv](wear-rows-ships-aircraft.csv) rows 6 and 17.
- Koehn, P. (2008), "The Economic Determinants of Vessel Operating Expenses: A Semi-Parametric
  Approach", *Maritime Economics & Logistics*, DOI 10.1057/mel.2008.5 (abstract only; paywalled).
- Aircraft Monitor (Shannon Ackert), "Engine Maintenance Reserves: Why the Same Engine Carries
  Different Costs", November 2026, read 2026-11-30.
- Narrowboat *Just Heaven* log, "Dry dock days 3 & 4", 28 October 2010,
  https://www.justheaven.org.uk/2010/10/dry-dock-days-3-4/ (anecdote only, recorded in the canal
  row's notes).

**Theory-of-mind audit.** Performed on this report and the register before writing. It found and
corrected: "off-hire" used before definition; the 2020 Bulkers cohort ages given without the
delivery months that fix them; the Danaos age stated without naming the two 20-F dates that fix the
fleet age; and the Donor Slope arithmetic left implicit. Every age point in the table above now
names its measure, and every derived value in the register shows its arithmetic.
