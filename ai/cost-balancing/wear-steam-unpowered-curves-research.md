---
status: draft
verified: New ex-15 working tree, 2026-11-30; the BR 1966 carriage manual, Bond Table IV, the
  RAIB HAA report and the Annual Abstract Table 239 read at source on 2026-11-30
---
# Age-tagged availability observations: steam locomotives, carriages and wagons

**Covers**: the age-tagged observations found for steam locomotives, railway carriages and wagons,
the one age schedule that supports a curve (BR carriage coded repairs), the derived carriage age
bands, the absence of a steam or wagon availability curve, and the archive routes. It builds on
[wear-steam-availability-research](wear-steam-availability-research.md) and
[wear-rail-unpowered-availability-research](wear-rail-unpowered-availability-research.md).

## Terms

- **Age**: years since the vehicle was new.
- **Field availability**: the share of active service time for which a vehicle is fit for revenue
  traffic, per [evidence-standards](../evidence-standards.md).
- **Fleet availability**: the share of a fleet available on a single date; a different measure, and
  not the field value.
- **Works day**: one day a vehicle is in a workshop for a classified repair.
- **Coded repair**: a British Railways carriage repair grade, C1 the fullest and C6 the lightest.
- **Age band**: a range of years over which the works schedule and the measured durations give one
  availability level.

## Access

Exa `websearch` returned HTTP 402 throughout 2026-11-30. Discovery ran on DuckDuckGo's HTML
endpoint through `py -3` and urllib; PDFs were downloaded and read with PyMuPDF; HTML pages were read
through the `r.jina.ai` proxy. The BR 1966 carriage manual needed a browser user agent and a
`railcar.co.uk` referer. The National Archives Discovery pages return empty to a plain fetch but work
through the reader proxy. These routes are recorded so the next pass does not repeat the failures.

## 1. Carriages: a complete age-tagged schedule

The source is the British Railways **Workshops Overhaul Procedure — Carriages — Coded Repairs —
Coaching Stock**, Productivity Repair Manual No. 2, June 1966, which contains Code of Practice
M.C.65/80 of 1 December 1965. It was read page by page at
`https://www.railcar.co.uk/assets/documentation/workshops-overhaul-procedure.pdf`.

### 1.1 The coded-repair sequence by vehicle age

The chart "General Sequence and Codes of Repair" (manual p.9) gives the nominal repair by vehicle
year:

- Class A phase, years 1-14: **4A at years 1, 3, 6, 8, 11 and 13; 3A at years 2, 5, 7 and 12; 1A at
  year 10** (the 1A is condition-determined and may be extended beyond year 11). Years 4, 9 and 14
  carry no classified code.
- Class B phase: **3B at 15, 4B at 17, 2B at 20, 4B at 22, 3B at 25**.
- Class C: **4C at 27**.
- The chart notes that the periods could vary with operating mileage.

The Code of Practice (manual pp.2-3) adds the age rules: the full renovation of a Class A vehicle
falls "between the ninth and eleventh year of its life", with one tenth of the Class A stock
renovated each year; the second complete overhaul falls "between the nineteenth and twenty-first
year"; a vehicle stays in Class A for up to fifteen years, then up to ten years on Class B work, and
is relegated to Class C when rather more than twenty years old. After the second overhaul, repairs
costing over GBP 500 at ages 21-25 and over GBP 250 at 26+ need central authority.

### 1.2 Measured durations

The manual p.4 gives the "present average Days on Works" at Derby C&W, Eastleigh, Glasgow,
Inverurie, Wolverton and York, with the productivity target:

| Code | Days at the six works | Mean | Target |
|---|---|---:|---:|
| C1 | 38, 48, 76, 41, 52, 18 | 45.5 | 20 |
| C2 | 38, -, 66, 20, 34, 26 | 36.8 | 18 |
| C3 | 30, 18, 42, 13, 29, 16 | 24.7 | 14 |
| C4 | 26, 10, 12, 8, 19, 9 | 14.0 | 10 |

The manual p.10 defines C5 and C6: C5 is minor attention to bogies and underframe, wheel or journal
turning and out-of-course minor body repairs; C6 is body repairs and other necessary attention with
the vehicle not lifted.

**Proposed correction.** [wear-rail-unpowered-availability-research](wear-rail-unpowered-availability-research.md)
§3.2 states that C5 and C6 "do not appear" in the 1966 document. They do appear, on manual p.10. The
correction is proposed here; the existing report is not edited pending review.

### 1.3 The derived age bands

The works days per year of age come from the chart's event count multiplied by the measured six-works
means:

```
years 1-14:  6 x 14.0 + 4 x 24.7 + 1 x 45.5 = 228.3 days / 14 = 16.31 days a year
years 15-24: 24.7 + 14.0 + 36.8 + 14.0     = 89.5 days / 10 = 8.95 days a year
years 25-30: 24.7 + 14.0                   = 38.7 days / 6  = 6.45 days a year
```

With the unpowered report's Mk 1/2 convention (330 service days; examinations 4 days, unscheduled
repairs 4, waiting 2), the field values are:

| Age band | Works days a year | Total downtime | Field availability | Band |
|---|---:|---:|---:|---:|
| 1-14 | 16.31 | 26.31 | **92.0** | 86.0-95.1 |
| 15-24 | 8.95 | 18.95 | **94.3** | 88.2-97.3 |
| 25-30 | 6.45 | 16.45 | **95.0** | 89.0-98.1 |

Grade `ESTIMATE` rung 3.

**The sign is not determined.** The planned-works component falls with age because the classification
lightens; the unscheduled-repair component's age slope is unmeasured and probably rises, and the
Code's central-authority thresholds at 21-25 and 26+ show that old stock attracts less work. The
bands bound the curve; the flat policy remains the only shape the field-level evidence supports, and
the engine can use only the within-cycle pair in any case.

## 2. Steam locomotives: no age-tagged availability

No source read gives a steam locomotive's availability at two stated ages. The age-tagged structure
that does exist is interval and renewal data:

- **LNER A4 early-life anchor**: the A4s took a general overhaul about two years from new, with 44-55
  days in works (LNER record cards, SNG Trust, transcribed in
  [research-pricing-report-40](research-pricing-report-40.md) §1.8). The measure is the overhaul
  interval, not availability.
- **Bond Table IV, LNER Pacific family, one period, different class ages**: A1 "nearly new" (age
  about 3) 93,363 miles between periodical repairs; A2 (about 13) 85,671; A4 (about 15) 86,614; A3
  (about 22) 83,574. The least-squares slope is about **-515 miles a year of age (-0.55 per cent a
  year)**. Converted into the A4 time budget's works component (317 hours a year at a 1.59-year
  interval), that is about +1.7 hours a year, or **-0.025 availability points a year**: negligible.
  The works component cannot supply a usable steam donor slope. Grade `DERIVED` rung 4-5.
- **Lifetime renewal structure**: firebox renewal every 5-6 years and whole-boiler renewal every
  12-16 years (Ahrons, *Steam Locomotive Construction and Maintenance*, ch. XI); the L&YR boiler
  renewal fund used a 16-17-year boiler life (O'Brien 1920). O'Brien also records that half the works
  entries were boiler-condition-caused and that a works policy capped a class at 10 per cent awaiting
  repair at sheds; the cap is a policy, not a measurement.
- **GWR 2874 record card**: works events at vehicle age 2 (intermediate, 22 months), 6.5 (heavy
  overhaul) and 13-14 (heavy general) — an age-sequenced works ladder for one 28xx locomotive, not an
  availability series.

**Conclusion**: a steam availability age curve is `UNAVAILABLE`; there is no donor slope within the
type. The anchors are new (first overhaul at about 2 years) and the renewal cycles at 5-6 and 12-17
years.

## 3. Wagons: an age schedule, no durations

The HAA hopper General Repair ran on a seven-yearly cycle before 1992, dismantled to components with
most vehicles receiving new bodies, with an annual VIBT between (RAIB Report 02/2008, paras 87-92).
The source gives no duration. The age tag is measured; the duration is `UNAVAILABLE`, so the
seven-year dip cannot be sized. The route is HMRS ME0354, ME0350, ME0349 or ME0463, already in
[negative-findings](negative-findings.md); do not re-search those.

The 1948-55 BR repair-share series and the NER 1891 rate (1.90 visits a wagon-year) are fleet
measures with no age tag. The 1947 Hansard answer contains no age-of-fleet statement.

## 4. Fleet context without an age tag

The *Annual Abstract of Statistics for Great Britain* vol. 89 (1952), Table 239, "Repair and
availability of rolling stock", gives "available for traffic during last 24 hours" against operating
stock for 1938-1951: locomotives 82.2, 82.2, 81.6, 82.4, 80.9, 78.5, 80.6, 82.5, 83.1, 83.8 and
84.1 per cent; carriages 93.8 falling to 86.7 in 1946-47 and recovering to 92.1 in 1951; wagons 93.5
falling to 85.5 and recovering to 93.7. The measure is fleet availability on a single date; the
fleet's age is not stated. These are context rows, not curve points.

## 5. What would close the gaps

- **Steam**: TNA RAIL 254/509, "Availability of engines: statistics", 1946-1949, and RAIL 254/510,
  1950-1952 (GWR, Kew, open, not digitised) are the named returns, possibly by class and age. RAIL
  527/1452 (NER 1883-97) has locomotive renewals, boiler ages and failures; RAIL 527/1397 (NER
  1880-1904) has the statistics behind the 1892 rates. A second route is a BR motive-power survey
   in *Modern Railways* 1959-68 with class availability at two dates.
- **Carriages**: the schedule is measured; the missing components are the examination, unscheduled
  repair and waiting days by age. A BR works day-book or a depot return by vehicle age would close
  it.
- **Wagons**: a General Repair or VIBT duration, HMRS ME0354/ME0350/ME0349/ME0463.

## 6. Confidence

| Item | Confidence | Why |
|---|---|---|
| Carriage coded-repair sequence | high | The 1966 manual, read page by page |
| Carriage C1-C4 durations | high | Six works, measured averages |
| Carriage age bands | low | Exams, unscheduled and waiting by age are assumed; the sign is undetermined |
| Steam interval slope | low | Cross-class proxy across four designs at one date; negligible |
| Wagon General Repair age | high for the interval, `UNAVAILABLE` for the duration | RAIB; no duration |
| Fleet Table 239 | high for the measure, no age tag | Annual Abstract |

## Sources

- British Railways, *Workshops Overhaul Procedure — Carriages — Coded Repairs — Coaching Stock*,
  Productivity Repair Manual No. 2, June 1966, pp. 2-4, 9-10.
  https://www.railcar.co.uk/assets/documentation/workshops-overhaul-procedure.pdf
- Bond, Paper 520, *Journal of the Institution of Locomotive Engineers* 43 (1953), Table IV, via
  steamindex.com.
- E. L. Ahrons, *Steam Locomotive Construction and Maintenance*, ch. XI, Wikisource.
- W. O'Brien, "The Management of a Locomotive Repair Shop", Paper 86, 1920.
- RAIB Report 02/2008, paras 87-92.
- *Annual Abstract of Statistics for Great Britain* vol. 89 (1952), Table 239.
- LNER record cards and the SNG Trust, transcribed in
  [research-pricing-report-40](research-pricing-report-40.md) §1.8.
- [wear-steam-availability-research](wear-steam-availability-research.md) and
  [wear-rail-unpowered-availability-research](wear-rail-unpowered-availability-research.md).
