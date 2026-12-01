---
status: draft
verified: New ex-15 working tree, 2026-12-01
---
# Steam locomotive availability gradients: the negative result per class

**Covers**: whether any of the 38 steam railway locomotive classes (376 sections) in `New/trains`
and `New/narrowgauge` has evidence for an **availability gradient** — a difference between the
availability at the start of an overhaul cycle and at the overhaul interval — and the record of
what was searched. It answers the brief in `ai/temp/research-brief-availability-gradients.md` and
supplies [availability-gradient-steam-targets.csv](availability-gradient-steam-targets.csv) and
[wear-rows-steam-gradients.csv](wear-rows-steam-gradients.csv). The class levels themselves are
settled in [wear-steam-availability-research](wear-steam-availability-research.md); the curve
method is in [wear-availability-curves](wear-availability-curves.md); the field definition is in
[evidence-standards](../evidence-standards.md).

**Terms.** *Availability* is the share of **active service time** for which the locomotive is fit for revenue traffic (field definition, [evidence-standards](../evidence-standards.md)). A *within-cycle segment* is the stretch of a locomotive's life between two general overhauls; the engine models availability falling from `starting_availability` at the last overhaul to `minimum_availability` at `max_distance_between_overhauls`, and resets at every overhaul ([wear-availability-curves](wear-availability-curves.md)). *Age* is years since the locomotive was new. A *gradient* is the change in availability across the within-cycle segment, or across age. The *decay start* (`availability_decay_start_km`) is the point in the cycle at which the fall begins. A *donor slope* is an age slope borrowed from another class of the same type, traction and generation to stand in for a missing class curve. A *fleet return* (stock-and-under-repair count) is a count of locomotives available on one date; it is not the field quantity. A *cycle-average level* is the value a component time budget gives for the whole cycle, with no split between cycle start and end. A *policy choice* is a value set by an instruction rather than by measurement; the row labels it and the application gate treats it as an `ESTIMATE`. The *engine gap* is the lifetime decline the static descriptor cannot represent ([wear-availability-curves](wear-availability-curves.md)). *Washout*, *general overhaul*, *class* and *class share* are as defined in [wear-steam-availability-research](wear-steam-availability-research.md); class share here is the class's sections over the 376 steam locomotive sections counted in [availability-flatness-classes.csv](availability-flatness-classes.csv).

## 0. Access

`websearch` worked on 2026-12-01 (Exa credits had lapsed on 2026-11-30: HTTP 402, recorded in [wear-steam-availability-research](wear-steam-availability-research.md) section 0). National Archives Discovery pages were read through the `r.jina.ai` reader proxy. The Pearce and Landau PDFs were downloaded and read with PyMuPDF. Every page relied on below was fetched and read.

## 1. Result

**No class has a measured availability curve.** For all 38 classes the two measured endpoints are
`UNAVAILABLE`: no source read gives a steam locomotive's availability at any age, or at any stated
point in its overhaul cycle. The one age slope in the steam record — the Bond Pacific interval slope — measures
a works interval, not availability, and converts to about **-0.04 availability points a year**
(section 2.2): across a whole overhaul cycle that is under 0.1 points, below the one-point
resolution of the applied values. It cannot supply a donor slope, in measure or in magnitude.

**Update, 2026-12-01: the flat-policy conclusion below is superseded by the user's defect-ramp decision.** The user accepted the defect-ramp — the method of [wear-tram-bio-gradients.md](wear-tram-bio-gradients.md) section "Method: the defect-ramp" — for classes with no measured curve, and directed it for all 38 steam classes. Every class now carries a proposed within-cycle pair computed from its own class time budget:

```
start = 100 x H / (H + D_c + 0.5 x D_w)      min = 100 x H / (H + D_c + 1.5 x D_w)
```

where `D_c` is the fixed-interval downtime (washouts, preparation and disposal, shed examinations, retained waiting on scheduled work) and `D_w` is the unscheduled-repair component alone; the works overhaul stays netted out and `availability_decay_start_km` stays 0 (no measured flat period). The ramp sets `D_w(u) = D_w x (0.5 + u)`: half the cycle-mean defect rate just after the works, 1.5 times just before the next works. The pairs are in [availability-gradient-steam-targets.csv](availability-gradient-steam-targets.csv) (76 rows, one start and one minimum row per class; `validate_evidence.py --proposal`: `rows=76 errors=0 warnings=0`). Every row is `ESTIMATE`, method `derived`, confidence `very low`, `approved_by` "user, 2026-12-01: accepted the defect-ramp for classes with no measured curve". **Class-mean check**: every pair mean is within 0.5 points of the applied class level — 20 classes sit at exactly ±0.5 (13 at +0.5, 7 at -0.5) and the other 18 at 0.0; no class needed a split adjustment. The negatives below stand as the evidence record: the ramp is a labelled policy shape, not a measurement, and the routes in section 4 remain the way to replace it.

## 2. The four leads

### 2.1 Boiler washout intervals and durations: no age dependence

Verified at source. A British locomotive was kept "in steam" about **eight to ten days** and then
cooled for a hot-water washout; express engines were scheduled **by mileage**
(`[LITERATURE:https://en.wikipedia.org/wiki/Fire-tube_boiler]`, section "Washout", citing A. M.
Bell, *Locomotives*, 7th ed., Virtue, 1957; read 2026-12-01). Continental practice: every **10 to
14 days, or 2,000 km for express and 1,500 km for goods** locomotives; a cold wash took **up to 14
hours** (`[LITERATURE:https://en.wikipedia.org/wiki/Bahnbetriebswerk_(steam_locomotives)]`,
sections "Washing out" and "Boiler washout points"; read 2026-12-01). GWR hot-water washing took
**"from three to five hours ... according to the class of engine dealt with"**, on a fixed washing
day per boiler (Pearce, *Locomotive Boiler Washing*, Swindon Engineering Society Transactions
1927-28, no. 160, `[LITERATURE:http://www.kesr-mic.org.uk/resources/Locomotive+Boiler+Washing.pdf]`,
read 2026-12-01; already in the area report section 3.1).

The gradient question is answered by what drives the interval: **feedwater quality, frequency of
runs and route demands**, not locomotive age. At Radyr the water was changed every third day and
the boiler washed every seven days when the River Taff was low; under scale conditions
"periodical examinations [became] very frequent ... and the percentage of engines out of traffic
was often above that for other purposes" (Pearce). The interval is therefore cycle-position
invariant: washouts recur at a fixed period across the overhaul cycle and contribute to the
**level** (already charged in the area report's budget), not to a within-cycle gradient. One
measured method effect: after hot-water washing was introduced at Stourbridge, **tube renewals fell
by 2,000 a year** (Pearce, MEASURED; a maintenance-frequency effect, not an availability point).

### 2.2 Works overhaul intervals by class and era: the Bond slope cannot supply a curve

The age-anchored works ladder, all confirmed:

- **A4 first general overhaul about 2 years from new, 44-55 days in works** (LNER record cards, SNG
  Trust; [research-pricing-report-40](research-pricing-report-40.md) section 1.8; STATED).
- **Firebox renewal every 5-6 years; whole-boiler renewal 12-16 years** (Ahrons, *Steam Locomotive
  Construction and Maintenance*, ch. XI; the same report; STATED).
- **New this pass** (Landau, *Some Locomotive Boiler Statistics*, SLS Journal 2004,
  `[LITERATURE:https://www.advanced-steam.org/wp-content/uploads/2018/04/Boiler-Statistics.pdf]`,
  read 2026-12-01): 26 ex-LNER medium boilers scrapped at **15-25 years, average about 20
  "irrespective of mileage"**, minimum about 15 (Table 5, Yeadon notes; STATED); the original **A4
  boilers averaged 14-15 years**; the oldest **King boilers were 25 years** at the 1951 renewal
  programme and the oldest **Princess Royal boilers 30 years** at first withdrawals. Landau also
  states the mechanism: *"Boiler deterioration was to some extent time related rather than miles
  run"* — measured as boiler maintenance cost, not availability.

**The Bond Pacific interval slope, re-derived.** Bond's Table IV (Paper 520, *J. Instn Loco. Engrs*
43 (1953), `[LITERATURE:https://www.steamindex.com/jile/jile43.htm]`, read 2026-12-01) gives
average miles between periodical repairs for four LNER Pacific classes at one date: A1 "nearly
new" 93,363; A2 85,671; A4 86,614; A3 83,574. Least squares of these on class age (3, 13, 15, 22
years in the convention of
[wear-steam-unpowered-curves-research](wear-steam-unpowered-curves-research.md) section 2) gives

```
sum(dx*dy) = -95,541.5 ; sum(dx^2) = 184.75 ; slope = -95,541.5 / 184.75 = -517 miles a year
```

(the earlier pass's -515). With build-year ages (4.5, 8, 16.5, 28.5) the same points give -303
miles a year; the honest band is **-300 to -520 miles a year of class age**, and the four points
compare different designs at one date, so age and class are confounded.

**Conversion to the field quantity** (the arithmetic of
[wear-rows-steam-gradients.csv](wear-rows-steam-gradients.csv) row 1). The A4 budget charges works
317 h a year and waiting 158 h a year (area report section 5), 475 h in total, which scale as
1/interval. -515 miles a year on an 86,614-mile interval is -0.595 per cent a year, so a year of
age adds 475 x 0.00595 = 2.83 h a year of works and waiting. The field value is
`100 x A / (A + D)` at A = 2,700 h and D = 1,685 h, so

```
d(field)/dD = -100 x 2700 / 4385^2 = -0.01403 points an hour
2.83 h x -0.01403 = -0.040 availability points a year of age
1.59-year cycle x -0.040 = -0.063 points across the whole within-cycle segment
```

Even at the top of the age band (-520 miles a year) and the gross budget, the entire within-cycle
gradient the slope could generate is **under 0.1 points**, and the engine's applied values are
integers. The slope is therefore unusable as a donor slope twice over: it measures a works
interval rather than availability, and its availability conversion is below rounding.

### 2.3 Availability by locomotive age: no age-tagged series exists

- **TNA RAIL 254/509-510** — the named route. Discovery read 2026-12-01
  (`[LITERATURE:https://discovery.nationalarchives.gov.uk/details/r/C4350352]`): *"Availability of
  engines: statistics"*, GWR Locomotive and Rolling Stock Records (Tender Cards subseries),
  RAIL 254/509 1946-1949 and RAIL 254/510 1950-1952; **open, not digitised**. The catalogue gives
  the title only: whether the returns are split by class, shed or locomotive age is not stated and
  can be settled only by reading the pieces at Kew.
- **BR motive-power surveys** — negative. The "motive power surveys" locatable on the web are
  allocation and roster listings (RCTS locomotive stock books, the model-press survey articles,
  the 1968 steam depot directory), not availability returns. The *Modern Railways* survey run
  1959-1968 is lending-restricted (Internet Archive search-inside returns HTTP 403;
  [wear-electric-era-escalation](wear-electric-era-escalation.md) section 6). Searched 2026-12-01.
- **Fleet returns exist but have no age axis.** The BR "No. 3 Transport Statistics" returns
  (quoted verbatim in [wear-electric-era-escalation](wear-electric-era-escalation.md) section 3,
  source *The Railway Gazette*, e.g. 24 February 1961,
  `[LITERATURE:https://archive.org/details/sim_railway-gazette-international_1961-02-24_114_8]`)
  give the **steam share under repair at eight dates**: 14.8 (30 Dec 1956), 14.8 (mid-Jun 1957),
  15.2 (28 Dec 1958), 16.3 (22 Mar 1959), 19.8 (27 Mar 1960), 19.2 (19 Jun 1960), 19.7 (1 Jan 1961)
  and 21.0 (26 Mar 1961) per cent, i.e. 79.0-85.2 per cent available. The system target was 85 per
  cent (*The Railway Gazette*, 9 January 1953, with year-end outturns 81.7 (1938) to 84.1 (1951);
  Bond's paper: 85 per cent "could be considered satisfactory", Riddles' reply at
  steamindex.com/jile/jile43.htm). These are **stock-and-under-repair counts at one instant for the
  whole steam type**: they include works overhauls (the engine charges the overhaul separately),
  they cannot be a class value, and they carry no age tag. The 1956-61 rise is a rundown-era and
  fleet-composition effect, not an age curve. Recorded in the register; not applied.
- **LNER and LMS repair books and record cards** — works ladders only. The transcriptions in
  [research-pricing-report-40](research-pricing-report-40.md) section 1.8 give event and duration
  (A4 general overhaul at 2 years, 44-55 days; GWR 2874 intermediate at age 2, heavy overhaul at
  6.5, heavy general at 13-14) but no days out of traffic by age. The measurement that would close
  the gradient question is the **light-repair rate within a cycle** — the dates of Light Repair
  entries on the full record cards, or a shed time book.
- **The "maintenance against age" lead is an aircraft cost curve.** Forum topic 6521 post #212
  (27 June 2017, `[FORUM:https://forum.simutrans.com/index.php/topic,6521.216.html]`, read
  2026-12-01) quotes a **RAND Corporation** document: aircraft maintenance **cost** normalised to
  1.0 at age 6, 0.4 when new, 1.2 at age 12, +0.7 per cent a year after. That is the "0.4 new ->
  1.0 at 6 years -> 1.2 at 12" figure recorded without the aircraft attribution in
  [research-pricing-report-40](research-pricing-report-40.md) section 1.6; a correction is
  proposed there. It is a different traction and a different quantity and supplies no steam point.
  (The same post's Deltic "planned availability 77 per cent in the 1970s" is diesel.)

### 2.4 The start/mid/end columns of the 21-class table are sensitivity, not age

Determined. The Low/Point/High columns of the recommended-values table
([wear-steam-availability-research](wear-steam-availability-research.md) section 7) are **time-
budget sensitivity bands**: the report says in terms that "low and high are the range produced by
the component ranges in section 8", and section 8 varies preparation time, hours in traffic,
washout duration and the boiler-day conversion. Section 4's "Field point" is the cycle-average
level. **No column of the area report's tables is a life-stage point.** The only age anchors the
steam record holds are works-ladder anchors (A4 first overhaul at 2 years; firebox renewal 5-6
years; boiler renewal 12-16 years, extended by Landau to 15-25), and those are interval and
renewal anchors, not availability observations.

## 3. Class table

Counts, applied levels and class definitions follow
[availability-flatness-classes.csv](availability-flatness-classes.csv) (376 sections in 38
classes; share over 376). `Start` and `Min` are the defect-ramp pair (the formula is in section 1;
the full per-class arithmetic is in each target row's `basis`); `Δ` is the pair mean minus the
applied level; `Decay` is the proposed `availability_decay_start_km`, 0 by the same method. Every
row is grade `ESTIMATE`, method `derived`, confidence `very low`, status `proposed`,
`approved_by` "user, 2026-12-01: accepted the defect-ramp for classes with no measured curve",
anchor `new` at cycle start and `end-of-life` at the overhaul interval. `Source` names the route
that would settle the class's measured gradient.

| Class | Scope (sections, share) | Applied | Start | Min | Δ mean | Decay | Grade / conf. | Anchor | Source (route) |
|---|---|---|---|---|---|---|---|---|---|
| steam.A4 | LNER A4 (1, 0.27%) | 66 | 69 | 64 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | SNG Trust A4 record cards in full; NRM LNER repair books |
| steam.castle | GWR Castle (1, 0.27%) | 61 | 64 | 59 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | TNA RAIL 254/509-510 at Kew |
| steam.princess | LMS Princess Royal (1, 0.27%) | 61 | 64 | 59 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | NRM LMS repair books |
| steam.saint | GWR Saint (2, 0.53%) | 47 | 49 | 45 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | TNA RAIL 254/509-510; GWR record cards |
| steam.mn | SR Merchant Navy (2, 0.53%) | 67 | 69 | 65 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | NRM SR repair records |
| steam.8p | BR Standard 8P (1, 0.27%) | 67 | 70 | 65 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | BR "No. 3 Transport Statistics" by class |
| steam.hall | GWR Hall/Modified Hall (2, 0.53%) | 57 | 59 | 55 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | TNA RAIL 254/509-510 |
| steam.black5 | LMS Black Five (1, 0.27%) | 55 | 58 | 53 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | NRM LMS repair books |
| steam.4300 | GWR 4300 (1, 0.27%) | 47 | 50 | 45 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | TNA RAIL 254/509-510 |
| steam.5mt | BR Standard 5MT (1, 0.27%) | 64 | 67 | 62 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | BR "No. 3 Transport Statistics" by class |
| steam.28xx | GWR 2800 (2, 0.53%) | 54 | 56 | 51 | -0.5 | 0 | ESTIMATE / very low | new -> end-of-life | 2874 Trust record cards; RAIL 254/509-510 |
| steam.8f | LMS Stanier 8F (1, 0.27%) | 61 | 63 | 59 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | NRM LMS repair books |
| steam.wd | WD Austerity 2-8-0 (1, 0.27%) | 70 | 72 | 68 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | WD/BR repair returns |
| steam.9f | BR Standard 9F (1, 0.27%) | 68 | 70 | 66 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | BR "No. 3 Transport Statistics" by class |
| steam.850 | GWR 850 saddle tanks (2, 0.53%) | 57 | 59 | 54 | -0.5 | 0 | ESTIMATE / very low | new -> end-of-life | TNA RAIL 254/509-510 |
| steam.jinty | LMS Jinty 3F (2, 0.53%) | 65 | 67 | 63 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | NRM LMS repair books |
| steam.pannier | GWR Pannier (1, 0.27%) | 65 | 67 | 63 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | TNA RAIL 254/509-510 |
| steam.hunslet | Hunslet quarry tanks (5, 1.33%) | 54 | 58 | 51 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | Penrhyn/Dinorwic works records (NLW) |
| steam.fairlie | Ffestiniog Fairlies (4, 1.06%) | 54 | 57 | 51 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | Ffestiniog Railway archives |
| steam.manning | Manning Wardle 2-6-2T (2, 0.53%) | 59 | 62 | 56 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | WHR works records |
| steam.garrett | Garratt NGG16 (1, 0.27%) | 64 | 67 | 61 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | SAR/WHR works records |
| steam.new.express.pre1870 | express, pre-1870 (11, 2.93%) | 49 | 51 | 46 | -0.5 | 0 | ESTIMATE / very low | new -> end-of-life | Company works records; RAIL 527/1397, 527/1452 |
| steam.new.express.pre1923 | express, 1870-1923 (33, 8.78%) | 49 | 51 | 46 | -0.5 | 0 | ESTIMATE / very low | new -> end-of-life | Company works records; RAIL 527/1397, 527/1452 |
| steam.new.express.1923-48 | express, 1923-48 (16, 4.26%) | 60 | 63 | 58 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | RAIL 254/509-510 (GWR); NRM books |
| steam.new.express.1948-68 | express, 1948-68 (2, 0.53%) | 65 | 68 | 63 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | BR "No. 3 Transport Statistics" by class |
| steam.new.freight.pre1870 | freight, pre-1870 (12, 3.19%) | 54 | 56 | 51 | -0.5 | 0 | ESTIMATE / very low | new -> end-of-life | Company works records |
| steam.new.freight.pre1923 | freight, 1870-1923 (28, 7.45%) | 54 | 56 | 51 | -0.5 | 0 | ESTIMATE / very low | new -> end-of-life | Company works records; RAIL 527 series |
| steam.new.freight.1923-48 | freight, 1923-48 (15, 3.99%) | 63 | 65 | 61 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | RAIL 254/509-510 (GWR); NRM books |
| steam.new.mixed.pre1870 | mixed, pre-1870 (57, 15.16%) | 47 | 50 | 45 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | Company works records |
| steam.new.mixed.pre1923 | mixed, 1870-1923 (85, 22.61%) | 47 | 50 | 45 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | Company works records; Metropolitan records |
| steam.new.mixed.1923-48 | mixed, 1923-48 (13, 3.46%) | 57 | 59 | 54 | -0.5 | 0 | ESTIMATE / very low | new -> end-of-life | RAIL 254/509-510 (GWR); NRM books |
| steam.new.mixed.1948-68 | mixed, 1948-68 (3, 0.80%) | 65 | 67 | 63 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | BR "No. 3 Transport Statistics" by class |
| steam.new.shunt.pre1870 | shunting, pre-1870 (9, 2.39%) | 61 | 64 | 58 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | Company works records |
| steam.new.shunt.pre1923 | shunting, 1870-1923 (36, 9.57%) | 61 | 64 | 58 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | Company works records; RAIL 254 series |
| steam.new.shunt.1923-48 | shunting, 1923-48 (15, 3.99%) | 66 | 69 | 64 | +0.5 | 0 | ESTIMATE / very low | new -> end-of-life | RAIL 254/509-510 (GWR); NRM books |
| steam.new.shunt.1948-68 | shunting, 1948-68 (4, 1.06%) | 71 | 73 | 69 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | BR "No. 3 Transport Statistics" by class |
| steam.new.ng.pre1870 | narrow gauge, pre-1870 (1, 0.27%) | 54 | 57 | 51 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | Ffestiniog Railway archives |
| steam.new.ng.pre1923 | narrow gauge, 1870-1923 (1, 0.27%) | 54 | 57 | 51 | 0.0 | 0 | ESTIMATE / very low | new -> end-of-life | WHR works records |

Member lists are in [availability-flatness-sections.csv](availability-flatness-sections.csv) and
`class_scope` in the target CSV names each class's rule. The 17 `steam.new.*` rows are duty/era
bands of the unnamed classes (the 341 sections the 21 named classes do not cover); each band's
regime statement is the one in
[availability-differentiation-research](availability-differentiation-research.md): the members
share the era's washout regime, preparation allowance, examination rungs and waiting multiplier.
No class exceeds 22.6 per cent of the steam type, below the quarter-share review threshold.

## 4. What remains UNAVAILABLE, and the route

| Gap | Classes affected | Route |
|---|---|---|
| Availability at two stated ages, or at cycle start and end | all 38 | TNA **RAIL 254/509-510** ("Availability of engines: statistics", 1946-52) read at Kew: if the returns are per class and per date, they give GWR class points |
| Within-cycle light-repair rate | all 38 | Full **record-card transcriptions** (SNG Trust A4 cards; 2874 Trust GWR cards) with Light Repair dates, or a **shed time book** |
| LMS/LNER/SR class points | the 8 named non-GWR classes and their bands | **NRM company repair books** (York): locomotive repair histories by date |
| Pre-grouping points | the 12 pre-1923 named and band classes | Company works records; **TNA RAIL 527/1397 and 527/1452** (NER statistics: renewals, boiler ages, failures) |
| Narrow-gauge points | steam.hunslet, steam.fairlie, steam.manning, steam.garrett, the ng bands | Ffestiniog, Penrhyn/Dinorwic and WHR works records |
| BR-era class returns | the 1948-68 classes | The BR "No. 3 Transport Statistics" returns split by class (trade press at the NRM/BL); BRB annual reports at the BL/TNA |
| A measured decay start | all 38 | Any source that dates availability loss within a cycle; until then 0 is the labelled policy |

## 5. Method and confidence

The search order was the brief's hierarchy: measured class points first, then a donor slope of the
same type, traction and generation, then the negative. No class reached the first rung; the only
steam slope failed the donor test on measure (works interval, not availability) and on magnitude
(-0.04 points a year; under 0.1 points a cycle). Cross-traction analogues (the Class 47 and 66
diesel slopes, the RAND aircraft cost curve) are not permitted without a user direction and are
recorded as closed leads, not used. Since the user's defect-ramp decision (2026-12-01) the 76
target rows are the ramp pairs, `ESTIMATE`, method `derived`, confidence `very low`: a labelled
policy shape on each class's own time budget, not measurement; `availability_decay_start_km` is 0
by the same method and is recorded in each pair row's comment rather than as a separate row. The
per-class negatives are `UNAVAILABLE` in [wear-rows-steam-gradients.csv](wear-rows-steam-gradients.csv) and
are not written to the target file, as the gate refuses `UNAVAILABLE` there.

## 6. Open questions

- Are the GWR "Availability of engines: statistics" returns (RAIL 254/509-510) split by class or by locomotive age? The catalogue cannot say; a Kew visit settles it.
- What is the light-repair rate as a function of distance since general repair? The record cards carry the dates; no transcription read so far extracts them.
- Should the engine represent the lifetime decline? The renewal ladder (firebox 5-6 years; boiler 15-25 years, Landau) is real and the descriptor resets every overhaul: the decline is an engine gap, not a curve the fields can hold.
- Does any *Modern Railways* motive-power survey (1959-68) print a locomotive availability percentage at two dates? The run is lending-restricted; a print or subscriber run would answer it.
- The level's largest uncertainties remain those of the area report (preparation and disposal time; hours in traffic a day). They move the level, not the gradient, and no gradient exists to move.

## Sources

- R. C. Bond, "Organisation and control of locomotive repairs on British Railways", Paper 520, *J. Instn Loco. Engrs* 43 (1953), Table IV and discussion. Read 2026-12-01 at https://www.steamindex.com/jile/jile43.htm .
- H. Landau, "Some Locomotive Boiler Statistics", *SLS Journal*, 2004, Tables 1-5 and text. Read 2026-12-01 at https://www.advanced-steam.org/wp-content/uploads/2018/04/Boiler-Statistics.pdf .
- W. H. Pearce, "Locomotive Boiler Washing", Swindon Engineering Society Transactions 1927-28, no. 160. Read 2026-12-01 at http://www.kesr-mic.org.uk/resources/Locomotive+Boiler+Washing.pdf .
- *Fire-tube boiler*, Wikipedia, section "Washout" (citing A. M. Bell, *Locomotives*, 7th ed., Virtue, 1957). Read 2026-12-01 at https://en.wikipedia.org/wiki/Fire-tube_boiler .
- *Bahnbetriebswerk (steam locomotives)*, Wikipedia, sections "Washing out" and "Boiler washout points". Read 2026-12-01 at https://en.wikipedia.org/wiki/Bahnbetriebswerk_(steam_locomotives) .
- The National Archives, Discovery: RAIL 254/509 (C4350352) and RAIL 254/510 (C4350353), "Availability of engines: statistics". Read 2026-12-01 at https://discovery.nationalarchives.gov.uk/details/r/C4350352 .
- Simutrans forum, "A snippet of relative pricing information", topic 6521, post #212 (27 June 2017, quoting RAND Corporation). Read 2026-12-01 at https://forum.simutrans.com/index.php/topic,6521.216.html .
- *The Railway Gazette*, "No. 3 Transport Statistics" BR returns 1956-1961 and 9 January 1953 (85 per cent target), quoted in [wear-electric-era-escalation](wear-electric-era-escalation.md) section 3; 24 February 1961 issue at https://archive.org/details/sim_railway-gazette-international_1961-02-24_114_8 .
- [research-pricing-report-40](research-pricing-report-40.md) section 1.8 (A4 record cards, GWR 2874 record card, Bond Table IV transcription); [wear-steam-unpowered-curves-research](wear-steam-unpowered-curves-research.md) section 2 (the earlier -515 slope and the absence conclusion); [wear-steam-availability-research](wear-steam-availability-research.md) (the class levels); [availability-flatness-classes.csv](availability-flatness-classes.csv) (counts and pairs).

## Theory-of-mind audit

Performed on this report and the two CSVs. It checked that every term with a special meaning
(availability, within-cycle segment, age, gradient, decay start, donor slope, fleet return,
cycle-average level, policy choice, engine gap, class share) is defined before first use; that the
slope arithmetic reproduces from the four Bond points and the A4 budget; that every observation
names its measure and its URL; that "the report" and "the brief" are identified where first used;
and that no session shorthand survives. It found three faults, corrected before writing: the
first draft wrote "the interval slope" without naming Bond's Table IV; the fleet-return paragraph
once implied the 1956-61 series was age-tagged; and the class table originally gave the area
report's class counts where they differ from the flatness register. The report does not claim any
class has a measured curve, and does not present the defect-ramp pairs as measurements. The
2026-12-01 defect-ramp update was checked the same way: the supersession is marked in section 1,
the class table carries every pair with its mean deviation, each target row's basis reproduces its
own arithmetic, and no negative section was removed.
