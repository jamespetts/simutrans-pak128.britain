---
status: draft
verified: New ex-15 working tree, 2026-12-07
---
# Research R3 — electrification way-objects: capital and routine maintenance per track-km

Research pass for the ten `way-object` entries in `New/ways/electrification.dat`.
Every money figure below is **nominal money of the stated year**, in the currency as printed
(£ unless stated). Nothing has been deflated, indexed or converted to 1900 pounds.

## 0. How to read this report

### 0.1 Units

| Unit | Definition used here |
| --- | --- |
| **stk** | single-track kilometre. One kilometre of double-track railway is 2 stk. This is the unit that the Railway Industry Association (RIA) and Network Rail use, and the unit on which a `way-object` is charged in Simutrans-Extended. |
| **st mile** | single-track mile = 1.609344 stk. |
| **route-km** | kilometres of route, counted once however many tracks it carries. |
| **route mile** | miles of route, counted once however many tracks. |
| **tkm** | track kilometre (same as stk in this report; used only where a source prints "track km"). |

Conversions used throughout: 1 mile = 1.609344 km, so £/mile ÷ 1.609344 = £/km.

### 0.2 Grades

| Grade | Meaning |
| --- | --- |
| **MEASURED** | A quantity actually incurred or actually counted on a specified real asset, as reported by the asset owner or a regulator. |
| **PUBLISHED RATE** | A rate printed as a rate (per mile, per km, per annum) in a primary or contemporary source, whose derivation the source does not fully show. |
| **ENGINEERING ESTIMATE** | A costed scheme estimate published in an official or engineering report; not an outturn. |
| **DERIVED** | Arithmetic that I performed on graded figures. The arithmetic is shown so it can be re-checked. A DERIVED figure is not evidence of a rate. |
| **UNAVAILABLE** | No readable measurement was found in this pass. |

### 0.3 Scope labels used below

- **OLE only** — masts, foundations, registration, contact and catenary wire, insulators, small
  plant parts; excludes traction power substations and excludes all civil, signalling and track work.
- **OLE + power** — OLE plus traction power substations/feeding; the scope of the RIA unit cost.
- **Traction distribution** — OLE or conductor rail plus its substations and cabling, excluding
  signalling power supplies and excluding non-traction fixed plant (pumps, fans, ventilation).
- **All E&P** — Network Rail's own asset group "Electrical power and fixed plant", which **includes
  signalling power supplies and non-traction fixed plant** and therefore over-states any
  electrification-only rate.
- **Routine maintenance** — inspection, adjustment, minor repair, defect rectification; excludes
  renewal of wire, rail or steelwork.
- **Renewal** — replacement of a component at end of life.

### 0.4 Abbreviations and institutions

| Term | Meaning |
| --- | --- |
| **OLE** | overhead line equipment. |
| **S&T** | signalling and telecommunications. |
| **E&P** | electrical power and fixed plant, Network Rail's asset group name. |
| **CP5, CP6, CP7** | the fifth, sixth and seventh rail control periods: CP5 2014-15 to 2018-19, CP6 2019-20 to 2023-24, CP7 2024-25 to 2028-29. |
| **Network Rail** | Network Rail Infrastructure Limited, the GB mainline infrastructure manager. |
| **ORR** | the Office of Rail and Road, the GB rail regulator and funder's monitor. |
| **RIA** | the Railway Industry Association, the UK rail supply industry trade body. |
| **PPP Arbiter** | the arbiter appointed to determine prices under London Underground's public–private partnership infrastructure contracts. |
| **TfL** | Transport for London. |
| **LU** | London Underground. |
| **GB** | Great Britain: England, Scotland and Wales. |

---

## 1. Result in one table — the best anchor for each of the ten objects

| # | Object in `electrification.dat` | Best capital anchor (nominal) | Best routine-maintenance anchor (nominal) | Grade |
| --- | --- | --- | --- | --- |
| 1 | `TrollyBusElectrification` (road, 1911) | £2,500 per route mile of two-way street, 1934 (4 wires) = **£777 per stk**; £2,600–£5,200 per mile in named undertakings | £140 per route mile-year, 1934 = **£43 per stk-year**; range £50–£145 (£16–£45 per stk-yr) | PUBLISHED RATE |
| 2 | `TramElectrification` (tram_track, 1885) | £2,000 per route mile, 1934 (2 wires) = **£621 per stk**; range £1,160–£3,000 (£360–£932 per stk) | £140 per route mile-year, 1934 = **£43 per stk-year**; range £94–£175 (£29–£54 per stk-yr) | PUBLISHED RATE |
| 3 | `750VDCRailCatenary` (track, 1885) | £3,184–£4,036 per stk for 750 V DC overhead track equipment alone, 1951; plus £2,587–£6,385 per stk of substations | Not stated separately in 1951; annual expense rows include capital charges | ENGINEERING ESTIMATE |
| 4 | `DCRailCatenary` (track, 1885, 1,500 V DC) | £3,122–£3,800 per stk track equipment alone, 1951; plus £1,253–£3,157 per stk of substations | **£746 per stk-year plus £81 per stk-year for S&T immunisation, 1978 prices** (25 kV OLE experience; the 1951 committee used the same maintenance rates for 1,500 V DC as for 25 kV AC) | MEASURED (maintenance); ENGINEERING ESTIMATE (capital) |
| 5 | `ACHighSpeedCatenary` (track, 1958, 25 kV) | £34,200 per stk (OLE + power supply, 1978 prices); £750,000–£1,000,000 per stk for OLE + power + design share (2019) | **£746 per stk-year, 1978 prices**; £3,546 per stk-year (DERIVED from the CP5 OLE maintenance baseline, 2012/13 prices) | MEASURED |
| 6 | `DCThirdRail` (track, 1893) | £3,184–£4,036 per stk conductor-rail equipment alone (1951); £4,833–£7,713 per stk all-in, 1913–1939 Southern schemes | Renewals £19m/yr GB, 2024-25, all conductor rail (MEASURED aggregate); no published per-stk maintenance rate | MEASURED (aggregate) |
| 7 | `DLRThirdRail` (track, 1987) | **UNAVAILABLE** | **UNAVAILABLE** | — |
| 8 | `DCFourthRail` (track, 1890) | **UNAVAILABLE** per km. Only the whole-system conversion cost (£2.5m, 1951) was found | **UNAVAILABLE** | — |
| 9 | `DCThirdRailDCCCatenary` (composite) | Sum of #3 and #6 — a modelling rule, not a measurement | Sum of #3 and #6 | — |
| 10 | `DCThirdRailACCCatenary` (composite) | Sum of #5 and #6 — a modelling rule, not a measurement | Sum of #5 and #6 | — |

---

## 2. 25 kV AC overhead line equipment

### 2.1 Routine maintenance — the single best measured rate in the corpus

The 1981 joint Department of Transport / British Railways Board review states the rate, its basis
and its limitation in one paragraph. This is the cleanest measured 25 kV OLE maintenance rate that
this pass found.

> "Electrification fixed works maintenance costs were based on experience at the Carstairs
> maintenance depot, which services only the latest overhead line equipment of the type assumed for
> the review. Here an annual average cost per single track mile of **£1,200** has been experienced
> (**1978 prices**)."
>
> "For the maintenance of signalling and telecommunications immunisation, an average annual cost of
> **£130 per single track mile** was included."

- Source: Department of Transport and British Railways Board, *Review of Main Line Electrification:
  Final Report* (London: HMSO, 1981), ISBN 0 11 550539 3, Appendix 2, paragraphs 44.
  https://www.railwaysarchive.co.uk/documents/DoTBRB_Electrification1981.pdf
- Scope: overhead line equipment only, plus a separate line for S&T immunisation maintenance. It
  excludes civil works, which the report says "would not require additional maintenance".
- Grade: **MEASURED** for one maintenance depot's actual experience; **PUBLISHED RATE** as applied
  across the review's network options.

Conversion (DERIVED):

| Item | £ per st mile-year (1978) | £ per stk-year (1978) |
| --- | --- | --- |
| OLE maintenance | 1,200 | **746** |
| S&T immunisation maintenance | 130 | **81** |
| Combined | 1,330 | **827** |

The report also states the scale economy it assumed: maintenance cost "was assumed to fall by up to
20% as the electrified network expanded", because distance from the depot is the binding constraint.
That is a published assumption about *density*, not about *traffic*, and is the reason a single
national average rate is a range rather than a point.

### 2.2 Capital — 1978 prices, decomposed

Same source, paragraph 37. The review costed fixed works in three components and gave the basis of
each:

| Component | £ per st mile (1978) | £ per stk (1978) | Basis stated in the report |
| --- | --- | --- | --- |
| Overhead line and power supply equipment | 55,000 | **34,200** | "based on experience with the Bedford–St. Pancras project", with an allowance for future cost reduction |
| Civil engineering work (clearances) | 28,000 | **17,400** | average |
| Signalling immunisation | 7,000–32,000 | **4,350–19,880** | depends on the existing S&T equipment |

Grade: **ENGINEERING ESTIMATE** (published, but a planning assumption, not an outturn). This is the
only British figure found that separates OLE + traction power supply from civil clearance *and* from
signalling immunisation at a stated price base.

### 2.3 Capital — modern, measured outturns by scope

Railway Industry Association, *Electrification Cost Challenge*, March 2019
(https://eprints.soton.ac.uk/435656/6/RIA_Electrification_Cost_Challenge.pdf):

| Scope | Cost per stk | Grade | Text |
| --- | --- | --- | --- |
| OLE + power and distribution + the relevant proportion of design and project delivery ("core electrification") | £750,000–£1,000,000 for a well-delivered simpler project; not more than £1,500,000 for a complex one | MEASURED (analysis of 20 actual projects) | §6.4 |
| OLE only, Germany | £450,000 | MEASURED | §6.3, new foundations, masts and overhead line, delivered in blockades |
| OLE only, Switzerland | £350,000 | MEASURED | §6.3, same scope |

The report states explicitly which cost elements it excluded, which is what makes the scope usable:
route clearance works (30–40% of the cost of some schemes), structures, parapets, canopies, track
lowers, lands and consents, and rolling stock are all outside the £750k–£1m band. (§6.1, Figure 7.)

Three named project outturns at the top of the range, same source §6.2.3: Walsall to Rugeley and the
Midland Main Line about £1.8m/stk; North West Electrification Phase 4, Bromsgrove and the Great
Western Electrification Programme £2.0m–£2.5m/stk.

### 2.4 The modern asset-class expenditure that the rate must be reconciled with

Network Rail Infrastructure Limited, *Regulatory Financial Statements, year ended 31 March 2025*
(https://www.networkrail.co.uk/wp-content/uploads/2025/10/NRIL-Regulatory-Financial-Statements-2025.pdf),
cash prices:

**Statement 3.6, analysis of renewals expenditure, Great Britain, 2024-25 actual (£m)**

| E&P sub-category | 2024-25 actual | CP7 delivery plan | Variance | 2023-24 rebased to 24/25 prices |
| --- | --- | --- | --- | --- |
| AC distribution | 23 | 24 | 1 | 21 |
| **Overhead line** | **106** | 91 | (15) | 81 |
| DC distribution | 53 | 52 | (1) | 38 |
| **Conductor rail** | **19** | 10 | (9) | 23 |
| Signalling power supplies | 68 | 75 | 7 | 123 |
| Other | 9 | 33 | 24 | 21 |
| Fixed plant | 26 | 20 | (6) | 28 |
| **Total electrical power and fixed plant** | **304** | 305 | 1 | 335 |

**Statement 3.2, region-managed maintenance expenditure, Great Britain, 2024-25 actual (£m)**

| Asset group | 2024-25 actual | CP7 delivery plan | Variance | 2023-24 rebased |
| --- | --- | --- | --- | --- |
| **Electrical power and fixed plant** | **156** | 154 | (2) | 150 |

The maintenance statement is not split into sub-categories; only the renewals statement is.

Two facts follow directly, and they matter for the pakset:

1. **Renewal spend on OLE is about 2.8 times maintenance spend on OLE.** OLE renewals £106m against
   the CP5 OLE maintenance baseline of £37.94m per annum given below. A way-object that charges only
   a monthly `maintenance` figure represents roughly a quarter to a third of the true steady-state
   cost of the asset.
2. **The DC system's power supply costs more to renew than its conductor rail.** DC distribution
   £53m against conductor rail £19m in 2024-25. A third-rail object whose capital is only the rail
   understates the substation share by a wide margin.

### 2.5 AC OLE maintenance aggregate, 2012/13 prices

Network Rail, *Annex to Network Rail's consultation on variable charges and station charges in
Control Period 6*, 28 July 2017, §4 and §5
(https://sacuksprodnrdigital0001.blob.core.windows.net/periodic-review-18/Network%20Rail%20consultations/Conclusions%20and%20consultation%20documents/Annex%20to%20Network%20Rail%E2%80%99s%20consultation%20on%20variable%20charges%20and%20station%20charges%20in%20Control%20Period%206%20CP6%20(July%202017).pdf):

> "For example, for OLE Maintenance the total 35 years average cost (Base price 2012/13) was
> estimated to be **£37.94 m per annum**."

That is the total AC OLE maintenance cost across the whole 25 kV network, before the traffic-
variability factor of 8% is applied. Grade **MEASURED** (Network Rail's own regulatory cost
baseline). It is OLE maintenance only: it excludes conductor rail, AC and DC distribution, and
signalling power supplies.

**Deriving a per-stk rate from it requires an AC track-km denominator, which Network Rail and ORR do
not publish separately.** ORR Table 6320 publishes only *total* electrified track kilometres. The one
measured DC figure found is in the same Network Rail document, §5.2: the Southern d.c. region is
"3,550 single track km". If the AC network is taken as the 14,663 electrified stk at 31 March 2025
less 3,550 Southern DC stk less roughly 400 stk for the remaining DC systems (Merseyrail, Tyneside,
the Tyne and Wear 1,500 V DC overhead line), the AC population is about 10,700 stk, and:

£37,940,000 ÷ 10,700 stk = **£3,546 per stk-year (2012/13 prices)**. Grade **DERIVED**, band
£3,450–£3,790 per stk-year for an AC population of 10,000–11,000 stk.

The 1978 measured rate of £746/stk-year and this 2012/13 derived rate of about £3,550/stk-year are
consistent: the ratio, 4.75, is of the same order as the retail and construction price inflation
between those years.

### 2.6 Denominator: electrified track kilometre in Great Britain

ORR, *Table 6320: Infrastructure on the mainline*, downloaded 7 December 2026
(https://dataportal.orr.gov.uk/media/1528/table-6320-infrastructure-on-the-mainline.ods):

| As of 31 March | Route km | Electrified route km | Track km | **Electrified track km** |
| --- | --- | --- | --- | --- |
| 2020 | 15,899 | 6,049 | 31,218 | 14,256 |
| 2023 | 15,846 | 6,065 | 31,203 | 14,360 |
| 2024 | 15,849 | 6,130 | 31,258 | 14,542 |
| 2025 | 15,747 | 6,200 | 31,236 | **14,663** |
| 2026 | 15,766 | 6,216 | 31,237 | 14,716 |

Grade **MEASURED**. The series starts at 31 March 1986 (route 16,752 km, electrified route
3,809 km). Electrified *track* km is given only from 31 March 2013 (12,810 km).

Applying the 2024-25 expenditure to the 2025 denominator, all **DERIVED**:

| Measure | £m, 2024-25 cash | ÷ 14,663 stk = £ per stk-year |
| --- | --- | --- |
| All E&P maintenance (incl. signalling power, fixed plant) | 156 | 10,639 |
| All E&P renewals | 304 | 20,732 |
| Traction distribution renewals only (AC dist + OLE + DC dist + conductor rail) | 201 | 13,708 |
| OLE + conductor rail renewals only | 125 | 8,525 |

The "all E&P" line is an upper bound for anything the pakset should model, because it contains
signalling power supplies (£68m) and fixed plant (£26m), which are not traction distribution.

---

## 3. 1,500 V DC mainline overhead catenary

### 3.1 The 1951 committee's four-scheme comparison — the best decomposed capital evidence

*Electrification of Railways: Report of a Committee appointed by the Railway Executive and the
London Transport Executive* (British Transport Commission, 1951), Chapter IX and Table 8,
pages 44–45. Full scan with text layer:
https://www.railwaysarchive.co.uk/documents/RELTE_Electrification1951.pdf

Table 8 costs four real scheme types on four systems. Its own definition of the columns, from the
table heading, is: "Particulars of comparative estimates of typical schemes on alternative
electrical systems … the estimates include only those costs, expenses and charges which are affected
by the choice of system and do not represent the complete capital cost … or total annual expenses."
Prices are 1951; the report does not state a more precise base.

Scheme characteristics (Table 8): **A** trunk line, mostly four-track, high density, 115 route miles,
410 running single-track miles plus 90 siding single-track miles = 500; **B** important main line in
an industrial area, severe gradients, 75 route miles, 320 st miles; **C** secondary double-track main
line with branches, 130 route miles, 280 st miles; **D** outer-suburban passenger line, 80 route
miles, 210 st miles.

**Capital expenditure, £000s, 1951 (all four systems, scheme A shown in full; per-scheme totals in
§3.2)**

| Item | 750 V DC | 1,500 V DC | 3,000 V DC | 20 kV AC |
| --- | --- | --- | --- | --- |
| Rolling stock | 6,065 | 4,373 | 4,792 | 5,462 |
| **Electrical equipment of track** | **2,562** | **3,058** | **2,740** | **2,554** |
| Alterations to way and works (clearances) | 151 | 1,837 | 1,837 | 2,268 |
| **Sub-stations** | **2,372** | **1,008** | **760** | **1,477** |
| Transmission | 463 | 463 | 463 | 138 |
| Total | 11,613 | 10,734 | 10,592 | 11,899 |

Two things follow, and both are counter-intuitive against a modern intuition that DC is cheap:

- **The 750 V DC third rail needs the most expensive substations of any system** (£2.37m against
  £1.01m for 1,500 V DC on the same scheme) because the low voltage forces close spacing.
- **1,500 V DC needs more copper on the track than 750 V DC** (£3.06m against £2.56m) but far less
  in substations. The two effects nearly cancel: £5.40m against £4.53m of track-and-substation
  capital, so 1,500 V DC is the cheaper fixed installation on scheme A.
- 25 kV AC is cheapest of all on fixed works (£4.17m) but costs most on clearances (£2.27m), because
  of the larger electrical clearance envelope.

### 3.2 Per single-track-kilometre, all four schemes (DERIVED)

Electrical equipment of track only, divided by each scheme's total single-track mileage (running
plus sidings) and converted at 1.609344 km/mile:

| Scheme (st miles) | 750 V DC | 1,500 V DC | 3,000 V DC | 20 kV AC |
| --- | --- | --- | --- | --- |
| A (500) | £5,124/st mi = **£3,184/stk** | £6,116/st mi = **£3,800/stk** | £5,480/st mi = £3,405/stk | £5,108/st mi = £3,174/stk |
| B (320) | £4,800 = **£2,983/stk** | £6,019 = **£3,740/stk** | £5,419 = £3,367/stk | £5,041 = £3,132/stk |
| C (280) | £5,579 = **£3,467/stk** | £6,086 = **£3,782/stk** | £5,400 = £3,355/stk | £5,021 = £3,120/stk |
| D (210) | £6,495 = **£4,036/stk** | £5,024 = **£3,122/stk** | £4,405 = £2,737/stk | £4,090 = £2,542/stk |

Sub-stations only, same basis:

| Scheme | 750 V DC | 1,500 V DC | 3,000 V DC | 20 kV AC |
| --- | --- | --- | --- | --- |
| A (500) | £4,744/st mi = **£2,948/stk** | £2,016 = **£1,253/stk** | £1,520 = £945/stk | £2,954 = £1,836/stk |
| B (320) | £4,163 = £2,587/stk | £2,216 = £1,377/stk | £1,569 = £975/stk | £3,066 = £1,905/stk |
| C (280) | £7,657 = £4,758/stk | £4,493 = £2,792/stk | £2,357 = £1,465/stk | £3,389 = £2,106/stk |
| D (210) | £10,276 = £6,385/stk | £5,081 = £3,157/stk | £3,010 = £1,870/stk | £4,643 = £2,885/stk |

Track equipment plus substations plus transmission, scheme A: £6,708/stk (750 V DC),
£5,628/stk (1,500 V DC), £4,925/stk (3,000 V DC), £5,181/stk (20 kV AC). All **DERIVED** from
**ENGINEERING ESTIMATE** capital totals.

The report's own conclusion, Chapter X paragraph 114(i), is that "the capital costs and working
expenses with the low-voltage conductor rail system as applied to the selected sections are higher,
in varying degree, than the corresponding costs and expenses on the overhead line systems" — but
paragraph 110 records that the Southern Region kept the third rail because of "dense passenger
traffic and limited overhead clearances".

### 3.3 The annual-expense rows are **not** a maintenance rate

Table 8 also prints an "annual expenses (including capital charges)" block, e.g. for scheme A,
electrical equipment of track: 750 V DC £153k; 1,500 V DC £184k; 3,000 V DC £170k; 20 kV AC £161k;
and sub-station and transmission: £156k, £84k, £71k, £106k.

**These rows must not be used as maintenance rates.** Paragraph 107 states that "capital charges
have been calculated on the basis of interest at 3½ per cent per annum and at 2 per cent for a
sinking fund for renewals", and the block heading states that capital charges are included. The
electrical-equipment rows land at a nearly constant 6.0–6.3% of capital across four systems with
very different capital costs, which is what a capital charge would do and what maintenance would
not. The maintenance element is therefore not separable from the printed figures, and any attempt
to subtract 5.5% of capital gives an implausibly low residual. Recorded here so that a later pass
does not mistake the block for maintenance.

### 3.4 The 1955 conversion comparison

British Transport Commission, *The System of Electrification for British Railways* (1955)
(https://www.railwaysarchive.co.uk/documents/BTC_Electrification1955.pdf), §102–104, compares 25 kV
AC with 1,500 V DC on the Euston–Manchester–Liverpool scheme. Its "power supply and overhead system
(including cost of providing clearances)" line is £38.6m for the AC scheme. The report estimates the
AC scheme at 93% of the DC scheme's capital, and an annual saving "estimated at £1 million". The
annual-cost table's individual values did not survive OCR in a readable form and are not quoted.

The £38.6m over 495 route miles is £78,000 per route mile, £48,500 per route-km, or about £24,200
per stk if the route is two tracks (this arithmetic is already in
`New/ai/infrastructure-cost-evidence.md` §8).

### 3.5 Woodhead, Shenfield and Tyne and Wear

No readable capital breakdown per stk was found for the Manchester–Sheffield–Wath (Woodhead) scheme.
Hansard, HC Deb 18 February 1949 vol 461 cc214-5W, lists "Manchester—Wath—Sheffield, route mileage
75, cost exclusive of rolling stock" but the cost cell reads "No final costs can yet be given as
negotiations with regard to the revision of prices based on pre-war tenders are in hand."
https://api.parliament.uk/historic-hansard/written-answers/1949/feb/18/railway-electrification-schemes

The IEE paper on the scheme (J. A. Broughall and K. J. Cook, "The electrification of the
Manchester–Sheffield–Wath lines", *Proceedings of the IEE Part A* 102(2), April 1955, pp. 159–177,
https://digital-library.theiet.org/doi/abs/10.1049/pi-a.1955.0039) is paywalled and its cost tables
could not be read in this pass. Grade **UNAVAILABLE**.

---

## 4. 750 V DC third rail (Southern Railway, BR Southern Region)

### 4.1 Capital, all-in, from the existing corpus

Four Southern schemes, nominal money, already in `New/ai/infrastructure-cost-evidence.md` §8 and
sourced from `br-electrification-costs-1955-1991.md`: LSWR 1913 £4,833 per tkm; Guildford–Dorking
1925 £7,713; Portsmouth No. 1 1937 £7,712; Reading and Camberley 1939 £7,042. The 1925 figure is
stated to include seven rotary-converter substations, conductor rail and platform lengthening, and
to exclude rolling stock. Grade **MEASURED** (estimates and outturns of real schemes, scope all-in).

### 4.2 Capital, decomposed, 1951

From §3.2 above, the conductor-rail equipment alone is £2,983–£4,036 per stk (1951 engineering
estimate) and the substations £2,587–£6,385 per stk. The wide substation range across schemes B, C
and D is the low-voltage penalty at work: on the lightly-loaded schemes the substations cost more
than the rail.

### 4.3 Routine maintenance and renewal — the gap

No published British rate for conductor-rail *maintenance* per stk-year was found. What exists is:

- **Renewal, GB aggregate, measured**: £19m on conductor rail in 2024-25 (Network Rail RFS 2025,
  Statement 3.6). Against the measured Southern DC population of 3,550 stk plus roughly 400 stk
  elsewhere, that is about **£4,800 per stk-year of renewal provision** — grade **DERIVED**, and a
  renewal rate, not a maintenance rate.
- **DC distribution renewal, GB aggregate, measured**: £53m in 2024-25. This is larger than the
  conductor rail renewal line, and belongs to the same object in game terms because a third-rail
  way-object is the only thing that can carry it.
- **Qualitative, from the metro benchmarking study**: Transport for London, *Benchmarking and
  Financial Planning at TfL*, Finance and Policy Committee, 14 October 2014, §5.3(b)
  (https://content.tfl.gov.uk/fpc-20141014-part-1-item-09-benchmarking-financial-plan.pdf):
  "metros with a 3rd (or 4th) rail power system are more expensive than those with an overhead
  catenary. This is partly an accounting issue: the cost of maintaining power rails is typically
  included in the track budget, while the cost of maintaining catenary power lines is not.
  Nonetheless the power rails are close to the running rails and impede track maintenance, making
  the work harder, more time consuming and costlier." There is no number attached, but the
  mechanism it names — that power-rail maintenance is buried in the track budget — explains why no
  separate per-stk conductor-rail maintenance series exists to be found.

Grade for a conductor-rail maintenance rate: **UNAVAILABLE**.

### 4.4 What the renewal life implies

The corpus records conductor rail life as 60–80 years and "barely traffic-dependent". If the
renewal provision is £4,800/stk-year over a 70-year life, the implied full renewal cost is about
£336,000 per stk — which is of the same order as, and somewhat above, the historic all-in capital
figures in §4.1 once price levels are allowed for. That is a consistency check, not a measurement.

---

## 5. 630 V DC fourth rail (London Underground)

This pass found **no per-kilometre capital or maintenance figure** for the fourth-rail system.
The material that does exist is:

### 5.1 The 1951 committee's technical comparison

*Electrification of Railways* (1951), Chapter XII, paragraphs 137–145:

- Fourth rail resistance: the fourth rail "weighing 150 lb. per yard, is 0.02 ohm per mile"; the
  third-rail system's return is the running rails at "0.03 ohm per mile". The energy saved on the
  whole London Transport system is "£43,500 at present-day costs" per year (1951). Grade
  **MEASURED** (company experience reported to the committee).
- Conversion of the whole London Transport system to third rail "would alone involve an expenditure
  of about **£2,500,000**" for impedance bonds and track bonding, against a credit for conductor
  rails dispensed with "not to exceed **£250,000**". Grade **PUBLISHED RATE** for a whole-system
  total, with no mileage denominator given for the system in that passage.
- Track maintenance: paragraph 142 records that the fourth rail inside the track gauge "restricts
  work on the track considerably, particularly in regard to the packing of sleepers and the removal
  and replacement of ballast", and that during relaying "a central fourth rail has to be lifted
  bodily over half the track width". This is the mechanism by which the fourth rail raises track
  cost, and it is not separable from the track account in any source found.

### 5.2 Modern London Underground

Transport for London, 24 March 2010 Board paper, *LU Delivery of Victoria and Sub-Surface Lines
Upgrade Progress Update*, §3.4–3.5
(https://content.tfl.gov.uk/Item09-Delivery-ofVictoria-and-Sub-Surface-Lines-Upgrades.pdf) gives
the PPP Arbiter's benchmark unit rates of £4.25m and £2.7m per track kilometre for the Jubilee and
Northern upgrade, and £2.0m for the Piccadilly Line Upgrade.

**These are not fourth-rail capital rates.** The same paper, §2.4, defines their scope: the upgrades
"include renewal of trains, and consequentially train maintenance facilities, power supply, low loss
conductor rail, platform lengthening for SUP and other enabling works" (SUP is the Sub-Surface
Upgrade Programme). A whole-line upgrade rate that is mostly trains cannot be used as a
conductor-rail rate. Quoted here only so that it is not mistaken for one.

Grade for fourth-rail capital and maintenance per stk: **UNAVAILABLE**.

---

## 6. British street tramway overhead (550–750 V DC, single wire per track)

### 6.1 The 1934 trade-press rates

H. Scott Hall, "Operating Costs of Motorbus, Trolleybus and Tramcar", *The Commercial Motor*,
9 February 1934, page 110
(https://archive.commercialmotor.com/article/9th-february-1934/110/operating-costs-of):

> "An average figure for the capital outlay in tramway track is £13,000 per mile and for its
> overhead equipment **£2,000 per mile**. The corresponding figures for maintenance are £600 per
> mile per annum in the case of the track and **£140 per mile per annum in the case of the
> equipment**."

And, on the same page, on the assumed lives: "I propose to assume an average life of 15 years for
both track and overhead equipment and I shall take an average debit on account of interest on first
cost on the basis of 2½ per cent."

Follow-up article, *The Commercial Motor*, 23 February 1934, page 42
(https://archive.commercialmotor.com/article/23rd-february-1934/43/operating-costs-of-motorbus-trolleybus),
gives the spread that the "average" conceals:

> "The cost per mile of the overhead equipment for tramways in half a dozen examples, selected at
> random, varies from **£1,160 to £3,000**. The cost of maintenance of the same from **£94 to £175
> per mile per annum**, whilst the maintenance of tramway tracks shows a variation in this same
> half-dozen examples of from £264 per mile per annum to £1,245!"

Grade **PUBLISHED RATE**. Money is 1934.

### 6.2 Unit basis and the per-track conversion

The mile in both articles is a **route mile of street**, and the accompanying worked example uses
route length times vehicles, so the overhead figure is for the whole street including both running
directions. The 9 February article makes the wire count explicit for the trolleybus comparison
("four overhead wires instead of two"), which fixes the tram figure at two wires per route mile —
one per track. It follows, as **DERIVED**:

| | Per route mile (two wires, both directions) | Per route km | **Per single-track km (one wire)** |
| --- | --- | --- | --- |
| Tram overhead capital | £2,000 (range £1,160–£3,000) | £1,243 (range £721–£1,864) | **£621 (range £360–£932)** |
| Tram overhead maintenance | £140/yr (range £94–£175) | £87/yr (range £58–£109) | **£43/yr (range £29–£54)** |

### 6.3 The Ministry of Transport return figure in the corpus

`New/ai/infrastructure-cost-evidence.md` §8 records "tramway line equipment, maintenance and renewal
combined, £58/km a year in 1930-31", from the Ministry of Transport annual returns. This pass did
not reach a readable copy of the 1930-31 return, so that figure is carried forward unverified. It
sits at the bottom of the 1934 range (£58/km-year = £93/route mile-year) and the two are compatible
if the return excludes renewal or covers a low-cost undertaking. **Verify before use.**

---

## 7. British trolleybus overhead (two-wire, positive and negative)

Same two articles, same prices, and the wire count is the whole point:

> "In the case of the trolleybus the overhead equipment is somewhat more expensive than that of the
> tram, largely because there are **four overhead wires instead of two**, and an average figure is
> **£2,500 per mile**, the maintenance being about the same as in the case of the tramway … the
> depreciation is £166; interest, £63; maintenance, £140; total, £369 per mile per annum."
> — 9 February 1934.

> "The cost per mile … for trolleybuses, which in one case is **£2,600 per mile and in another
> £5,200** — just double. The cost of maintenance varies from **£50 per mile per annum to £145**."
> — 23 February 1934.

Grade **PUBLISHED RATE**, 1934.

| | Per route mile (four wires, both directions) | Per route km | **Per single-track km (two wires)** |
| --- | --- | --- | --- |
| Trolleybus overhead capital | £2,500 (range £2,600–£5,200) | £1,553 (range £1,616–£3,231) | **£777 (range £808–£1,616)** |
| Trolleybus overhead maintenance | £140/yr (range £50–£145) | £87/yr (range £31–£90) | **£43/yr (range £16–£45)** |

The 4:2 wire ratio predicts a capital ratio of 1.25 between trolleybus and tram overhead; the
published averages give exactly 1.25 (£2,500 against £2,000). That is a useful internal check on the
wire-count reasoning, and it supports charging the trolleybus object 1.25 times the tram object for
identical street geometry.

---

## 8. DLR bottom-contact shrouded third rail (750 V DC)

No readable measurement was found for the capital or maintenance cost of the Docklands Light
Railway's bottom-contact conductor rail as a separate item. DLR construction and extension costs
are published as whole-scheme totals that include viaducts, stations, signalling and rolling stock,
and cannot be reduced to a per-stk rail rate without an allocation that no source supplies.

Grade **UNAVAILABLE** for both capital and maintenance.

Two structural facts are available and are relevant to the object rather than to its price: the DLR
rail is bottom-contact and shrouded, so the live surface is not exposed; and the system is
750 V DC. Neither changes the cost order of magnitude relative to the Southern top-contact rail.

---

## 9. Composite objects

`DCThirdRailDCCCatenary` and `DCThirdRailACCCatenary` represent dual-electrification sections —
third rail plus DC overhead, and third rail plus 25 kV AC overhead. No source costs a dual-equipped
section directly, because in practice the overhead is added to an existing third rail and the
marginal cost is the overhead alone.

The defensible construction is therefore additive: the sum of the two constituent objects' capital
and maintenance. That is a **modelling rule**, not a measurement, and it should be recorded as such
in the `.dat` provenance rather than presented as evidence. The one real-world complication is that
a dual section carries two sets of immunisation and bonding obligations, so a strict sum slightly
understates the electrical protection cost.

---

## 10. Component lives recorded in the corpus

Carried forward from `New/ai/infrastructure-cost-evidence.md` §8, not re-verified in this pass:

| Component | Life (years) |
| --- | --- |
| Contact wire | 35–40 |
| Catenary wire | with the contact wire |
| Registration assemblies | 50–60 |
| Steelwork | 80 |
| Foundations | 120 |
| Conductor rail | 60–80, barely traffic-dependent |

A renewal on a 40-year cycle replaces 2.5% of the asset's value each year; that is an identity about
replacement of a whole component, not a maintenance rate. Network Rail's OLE renewal spend in
2024-25 is about 2.8 times its CP5 OLE maintenance baseline, so the renewal provision is larger than
the routine maintenance. **This ratio is not a licence to set maintenance as a percentage of
capital**: it compares two measured aggregates over different periods and different price bases, and
routine maintenance is driven by extent, inspection frequency, access and defect rate, not by what
the asset cost to build.

---

## 11. What the evidence does and does not support

**Supported by the sources, at the grades stated:**

1. 25 kV OLE routine maintenance of £746 per stk-year at 1978 prices, plus £81 per stk-year for S&T
   immunisation, from one depot's actual experience (**MEASURED**).
2. 25 kV OLE and power supply capital of £34,200 per stk at 1978 prices, with civil clearance
   (£17,400/stk) and signalling immunisation (£4,350–£19,880/stk) costed separately
   (**ENGINEERING ESTIMATE**).
3. Modern 25 kV outturn capital of £750,000–£1,000,000 per stk for OLE + power + design share
   (**MEASURED**, RIA analysis of actual projects).
4. Tramway and trolleybus overhead capital and maintenance per route mile in 1934, with ranges
   across named undertakings and a 4:2 wire-count ratio that checks internally; the per-stk figures
   in §6.2 and §7 are **DERIVED** from those route-mile rates (**PUBLISHED RATE**).
5. The relative capital structure of 750 V DC, 1,500 V DC, 3,000 V DC and 20 kV AC on four scheme
   types in 1951, decomposed into track equipment, substations and transmission
   (**ENGINEERING ESTIMATE**; per-stk figures **DERIVED**).
6. GB expenditure by E&P asset class in 2024-25: OLE renewals £106m, conductor rail renewals £19m,
   DC distribution renewals £53m, AC distribution £23m, E&P maintenance £156m (**MEASURED**
   aggregates; per-stk figures **DERIVED**).

**Not supported, and must not be invented:**

1. A conductor-rail *maintenance* rate per stk-year. Only a renewal provision can be derived
   (£4,800/stk-year, DERIVED).
2. Any fourth-rail (London Underground) capital or maintenance rate per stk.
3. Any DLR-specific capital or maintenance rate per stk.
4. Any statement of what share of the £156m E&P maintenance belongs to OLE as against conductor
   rail; Network Rail does not publish that split, and the AC/DC track-km split needed to allocate
   the aggregate is not published either.
5. Any maintenance rate for 1,500 V DC overhead distinct from the 25 kV rate. The 1951 committee
   stated that it used "the same rates … for 1,500 and 3,000 volts direct current and for 20,000
   volts alternating current" for conductor rails and overhead line equipment, which is an explicit
   statement that the contemporary evidence did not distinguish them.

---

## 12. Sources, with the exact page or section used

| # | Source | URL | Sections used |
| --- | --- | --- | --- |
| S1 | Department of Transport and British Railways Board, *Review of Main Line Electrification: Final Report*, HMSO, 1981, ISBN 0 11 550539 3 | https://www.railwaysarchive.co.uk/documents/DoTBRB_Electrification1981.pdf | Appendix 2 ¶37 (capital components), ¶44 (maintenance rates) |
| S2 | Railway Industry Association, *Electrification Cost Challenge*, March 2019 | https://eprints.soton.ac.uk/435656/6/RIA_Electrification_Cost_Challenge.pdf | §6.1 (scope and exclusions), §6.2–6.4 (unit costs) |
| S3 | Network Rail Infrastructure Limited, *Regulatory Financial Statements, year ended 31 March 2025* | https://www.networkrail.co.uk/wp-content/uploads/2025/10/NRIL-Regulatory-Financial-Statements-2025.pdf | Statement 3.2 (maintenance), Statement 3.6 (renewals) |
| S4 | Network Rail, *Annex to the consultation on variable charges and station charges in CP6*, 28 July 2017 | https://sacuksprodnrdigital0001.blob.core.windows.net/periodic-review-18/Network%20Rail%20consultations/Conclusions%20and%20consultation%20documents/Annex%20to%20Network%20Rail%E2%80%99s%20consultation%20on%20variable%20charges%20and%20station%20charges%20in%20Control%20Period%206%20CP6%20(July%202017).pdf | §4–5 (OLE maintenance £37.94m), §5.2 (Southern region 3,550 stk) |
| S5 | Office of Rail and Road, *Table 6320: Infrastructure on the mainline* | https://dataportal.orr.gov.uk/media/1528/table-6320-infrastructure-on-the-mainline.ods | Route, electrified route and electrified track kilometres, 1986–2026 |
| S6 | Office of Rail and Road, *Rail infrastructure and assets, April 2023 to March 2024* | https://dataportal.orr.gov.uk/media/gcdkwb0v/infrastructure-and-assets-2023-24.pdf | §3 definitions, electrification categories |
| S7 | *Electrification of Railways: Report of a Committee appointed by the Railway Executive and the London Transport Executive*, British Transport Commission, 1951 | https://www.railwaysarchive.co.uk/documents/RELTE_Electrification1951.pdf | Ch. IX ¶98–108 and Table 8, pp. 44–45; Ch. XII ¶137–145 |
| S8 | British Transport Commission, *The System of Electrification for British Railways*, 1955 | https://www.railwaysarchive.co.uk/documents/BTC_Electrification1955.pdf | §102–104 |
| S9 | H. Scott Hall, "Operating Costs of Motorbus, Trolleybus and Tramcar", *The Commercial Motor*, 9 February 1934, p. 110 | https://archive.commercialmotor.com/article/9th-february-1934/110/operating-costs-of | Tram and trolleybus overhead capital and maintenance; wire count |
| S10 | H. Scott Hall, "Operating Costs of Motorbus, Trolleybus and Tramcar", *The Commercial Motor*, 23 February 1934, p. 42 | https://archive.commercialmotor.com/article/23rd-february-1934/43/operating-costs-of-motorbus-trolleybus | Ranges across named undertakings |
| S11 | Transport for London, Finance and Policy Committee, *Benchmarking and Financial Planning at TfL*, 14 October 2014 | https://content.tfl.gov.uk/fpc-20141014-part-1-item-09-benchmarking-financial-plan.pdf | §5.3(b), power-rail versus catenary maintenance |
| S12 | Transport for London Board, *LU Delivery of Victoria and Sub-Surface Lines Upgrade Progress Update*, 24 March 2010 | https://content.tfl.gov.uk/Item09-Delivery-ofVictoria-and-Sub-Surface-Lines-Upgrades.pdf | §2.4 (scope), §3.4–3.5 (unit rates) |
| S13 | Hansard, HC Deb 18 February 1949 vol 461 cc214-5W | https://api.parliament.uk/historic-hansard/written-answers/1949/feb/18/railway-electrification-schemes | Manchester–Wath–Sheffield, 75 route miles, cost withheld |
| S14 | Broughall and Cook, "The electrification of the Manchester–Sheffield–Wath lines", *Proc. IEE Part A* 102(2), 1955, 159–177 | https://digital-library.theiet.org/doi/abs/10.1049/pi-a.1955.0039 | Abstract only; paywalled |

---

## 13. Searches that found nothing

Each of the following was searched, and the sources reached either did not contain the quantity or
were not readable in this pass. They are listed so that a later pass does not repeat them
unknowingly.

1. **London Underground fourth-rail capital or maintenance per track-km.** Searched TfL board papers,
   the PPP Arbiter determinations, London Underground asset-management material and the 1951
   committee report. The only per-track-km rates found (S12) are whole-line upgrade rates that
   mostly consist of trains, and the only whole-system figure (S7, £2.5m for impedance bonds and
   bonding) has no mileage denominator.
2. **DLR bottom-contact third rail capital or maintenance.** No itemised cost found; DLR scheme costs
   are published as whole-project totals.
3. **A published conductor-rail maintenance rate per stk-year for the Southern Railway, BR Southern
   Region or Network Rail.** The Electricity Asset Usage Charge documents name "conductor rail
   maintenance" as a cost category and give its traffic-variability assumption (20.8%) but publish
   no total, and the RSSB research project that would have compared third rail with other systems
   (T950, "Investigating the economics of the 3rd rail DC system compared to other electrification
   systems", 2010–2011, https://www.rssb.co.uk/research-catalogue/CatalogueItem/T950) has no public
   report link on its catalogue page.
4. **A split of Network Rail electrified track kilometres between 25 kV AC, 750 V DC third rail and
   1,500 V DC overhead.** ORR Table 6320 gives only the total. Network Rail's Annual Return data
   tables contain a Table 67 "Electrification of the network", but the downloadable spreadsheet
   could not be reached through the publication page in this pass.
5. **Verification of the Ministry of Transport 1930-31 tramway "electrical equipment of line"
   maintenance and renewal figure of £58/km-year.** The annual returns series was not reached in a
   readable form.
6. **A capital breakdown per track mile for the Woodhead (Manchester–Sheffield–Wath) 1,500 V DC
   scheme.** Hansard withholds the cost; the IEE paper is paywalled.
7. **The 1931 Weir Committee report's cost appendices.** The report is on the Railways Archive
   (`docID=22`) as a 60-page scan of images; the PDF filename could not be resolved and the scan has
   no text layer, so the tables were not readable without OCR.
8. **The 1981 review's own third-rail maintenance rate.** The review quotes only the 25 kV Carstairs
   experience; it does not state a conductor-rail rate for the Southern Region, so the 1981 source
   cannot be used to compare DC against AC maintenance.
