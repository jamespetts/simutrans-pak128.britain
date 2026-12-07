---
status: draft
verified: New ex-15 working tree, 2026-12-07
---
# Research R4 — Station, shelter, harbour, apron and goods-yard costs and upkeep

Researcher: primary-source British building-surveying and transport-infrastructure cost subagent.
Date of research: 2026-12-07. Purpose: provide evidence for the `maintenance` and `cost` fields of
the 95 objects in `New/stations/*.dat` of pak128.Britain-Ex.

Every monetary figure below is in **nominal money of the year stated**, as printed in the source.
Nothing has been deflated, indexed, converted to 1900 GBP or converted to Simucredits.

---

## 0. How to read this report

### 0.1 Grades used

| Grade | Meaning |
| --- | --- |
| `MEASURED` | An observed outturn or metered expenditure on real assets, reported by the body that incurred it. |
| `PUBLISHED RATE` | A rate published by a cost authority (BCIS/BMI, Valuation Office Agency Rating Cost Guide, Network Rail block unit rates) as the rate to use for the stated purpose, or an approved regulatory charge. A model, benchmark or forecast, not an outturn on a specific asset. |
| `ENGINEERING ESTIMATE` | A professional cost estimate for a scheme, or an authority's own stated assumption. |
| `DERIVED` | Arithmetic performed by me on two or more sourced figures. The arithmetic is shown. |
| `UNAVAILABLE` | No British measurement was found within the search budget. Not a zero. |

### 0.2 Scope of "upkeep" in this report

Simutrans-Extended charges station operating staff separately through `staff[N]` and pays wages
through the engine, so every figure here **excludes staff wages**. Where a source includes wages,
that is stated and the figure is either excluded or flagged.

The cost categories that this research separates, following the BCIS definition (see §1.1):

| Category | In this report | Notes |
| --- | --- | --- |
| Fabric maintenance and renewal | Yes — the core quantity | Structure, roof, walls, floors, joinery, glazing, painting of external fabric |
| Services (M&E) maintenance and renewal | Yes — the core quantity | Lighting, heating, plumbing, lifts, fire and communications electronics where included by the source |
| Decoration (internal and external) | Yes — the core quantity | BCIS reports this as a separate line |
| Cleaning | **No** | Labour-dominated; charged through `staff[N]` or excluded |
| Utilities (energy, water) | **No** | Not a fabric cost |
| Rates, insurance, administration | **No** | Not a fabric cost |
| Staff wages of any kind | **No** | `staff[N]` |

### 0.3 The driver unit matters

A maintenance rate is meaningless without its driver. This report tags every figure with one of:
per m² of floor area-year, per m² of plan or surface area-year, per metre of platform face-year,
per shelter-year, per station-year, per bridge-year, per object-year.

---

## 1. Mandate 1 — British per-m²-year building maintenance benchmarks

### 1.1 The BMI / BCIS series, and its definition

The Building Maintenance Information service (BMI) was the facilities-data arm of the Royal
Institution of Chartered Surveyors' Building Cost Information Service (BCIS). BMI was replaced by
BCIS Building Running Costs Online (BRCOL) in about 2008; the index series kept the "BMI" name in
the database until 2021.
`[LITERATURE:https://www.bcis.co.uk/news/maintenance-indices-change-of-name/]`

The definition used throughout the series, quoted verbatim from *Building* magazine's report of BMI
Special Report 299:

> "BMI defines maintenance as all planned and reactive maintenance including internal and external
> decorations, and fabric and services maintenance. The maintenance of services and equipment that
> is independent of the buildings such as telephones, refrigerators, cookers and process plant is
> excluded. Improvements and adaptations and major refurbishments are also excluded."
> `[LITERATURE:https://www.building.co.uk/maintenance/1009373.article]`

That definition matches the scope this pakset needs, with one important caveat: it excludes major
refurbishment, so it is a *maintenance* rate and not a whole-life renewal rate. Network Rail's
charge (§2) is the opposite: it is maintenance *and* renewal. The two are not interchangeable.

### 1.2 Measured and published rates per building function

All figures are £ per m² per year, obtained by dividing the published £/100 m² figures by 100.

| Building function | Fabric | Services | Decoration | Total maintenance | Money year | Source and grade |
| --- | --- | --- | --- | --- | --- | --- |
| Warehouse | not split | not split | not split | **9.50** | 2001 | BMI Special Report 299, via *Building* 7 Jul 2001 `PUBLISHED RATE` |
| Factory | 4.00 | 5.00 | 1.50 | **10.50** | 2002–03 | BMI, Table 1 of Constructing Excellence whole-life fact sheet `PUBLISHED RATE` |
| Offices, air-conditioned | 9.00 | 17.50 | 2.50 | **29.00** | 2002–03 | BMI, same table `PUBLISHED RATE` |
| Offices, air-conditioned | not split | not split | not split | **27.00** | 2001 | BMI Special Report 299 `PUBLISHED RATE` |
| Hospitals, general and acute | 10.00 | 13.50 | 2.50 | **26.00** | 2002–03 | BMI, same table `PUBLISHED RATE` |
| Sports centre | 7.00 | 8.00 | 2.00 | **17.00** | 1Q 1998 | BMI Special Report 272, via *Facilities* May 1999 `PUBLISHED RATE` |
| Factories | 16.00 | included | 2.00 | **18.00** | 4Q 2017 | BCIS life-cycle data, via *PBC Today* 17 Aug 2018 `PUBLISHED RATE` |
| Shops | 23.00 | included | 3.00 | **26.00** | 4Q 2017 | BCIS, same `PUBLISHED RATE` |
| Universities | 31.50 | included | 2.50 | **34.00** | 4Q 2017 | BCIS, same `PUBLISHED RATE` |
| Hospitals | 37.50 | included | 3.50 | **41.00** | 4Q 2017 | BCIS, same `PUBLISHED RATE` |
| Swimming pools | 30.50 | included | 2.50 | **33.00** | 4Q 2017 | BCIS, same `PUBLISHED RATE` |
| Hotels | 29.50 | included | 3.50 | **33.00** | 4Q 2017 | BCIS, same `PUBLISHED RATE` |
| All building types, mean | — | — | — | **23.17** per m² GIA | 2011 | BSRIA Operation & Maintenance Benchmarking Network, self-reported member data `MEASURED` |

Sources:
- https://www.building.co.uk/maintenance/1009373.article
- https://constructingexcellence.org.uk/wp-content/uploads/2015/03/wholelife.pdf
- https://www.pbctoday.co.uk/news/building-control-news/costs-maintaining-operating-buildings/45107/
- https://www.emerald.com/f/article/doi/10.1108/f.1999.06917eab.005/109960/Maintaining-costs
- https://www.pfmonthenet.net/article/42806/Benchmarking-maintenance.aspx

The BSRIA figure is the average of a benchmarking club's member buildings (offices, education,
and others) for hard-services and fabric maintenance; the by-type breakdown is members-only, so the
mean is the only published number and it cannot be assigned to a building type.

### 1.3 The two findings that matter most for Item 6

**Finding 1: the BMI/BCIS extracts read for this report have no material dimension at all.** Every
published extract of the series read here classifies buildings by *function* (factory, warehouse,
office, shop, hospital, university, hotel, swimming pool, sports centre). Not one extract classifies
by structural material (brick, stone, timber, concrete, steel frame). No British measured series of
the shape "concrete buildings cost X per m²-year, brick buildings cost Y" was found.

**Finding 2: the British government stated in 1977 that it could not make the comparison even for
houses.** Asked for "the average annual maintenance cost of a traditional brick-built house as
compared with that of maintaining the average system-built house", the Minister for Housing and
Construction answered:

> "I am unable to compare the average annual maintenance cost of a traditional brick-built house
> with that of an average system-built house because the limited records available for publicly and
> privately built houses generally make no distinction between the various construction methods
> employed."
> `[LITERATURE:https://api.parliament.uk/historic-hansard/written-answers/1977/feb/10/houses-maintenance-costs]`
> HC Deb 10 February 1977 vol 925 c769W. This is a primary official statement, not a measurement;
> the comparison it declines to make is graded `UNAVAILABLE`.

**Consequence for the pakset.** The current station values apply annual repair shares of 1.15% to
brick, 2.00% to concrete and 6.00% to timber, producing a 5.2-fold timber-to-brick ratio and a
1.74-fold concrete-to-brick ratio. The corpus itself records that the brick share is measured (London
County Council loan conditions and municipal repair funds) while "timber and concrete are estimated
from qualitative evidence"
(`New/ai/infrastructure-cost-evidence.md` §6). **No British measured series found in this research
supports either ratio.** The concrete-to-brick ratio in particular has no evidential basis at all:
nothing found suggests concrete buildings cost more per m²-year to maintain than brick buildings of
the same function, size and specification.

### 1.4 The one measured British material-specific upkeep comparison found

The Railway Heritage Trust commissioned a study of station canopy fascia "daggerboards" (the
decorative valancing on a canopy edge) that compares timber with fibre-reinforced polymer (FRP) on
identical geometry. It is the only measured British timber-versus-alternative upkeep comparison
found, and it is directly relevant because it is a *station canopy* element.

Test geometry: canopy 100 m long, daggerboards 0.5 m deep, so 50 m² of board.

| Item | Treated softwood timber | Class 2 FRP | Money year |
| --- | --- | --- | --- |
| Material, per m² | £50 | £410 | 2018 |
| Painting "in possession", per m² | £150 | not applicable | 2018 |
| Uplift for piecemeal installation, per m² | £100 | not applicable | 2018 |
| Initial material cost, per m² | £300 | £410 | 2018 |
| Upkeep, years 5–10, per m² | £150 repaint | £30 deep clean | 2018 |
| Upkeep, years 10–15, per m² | £150 repaint | £30 deep clean | 2018 |
| Upkeep over 15 years, per m² | £300 | £60 | 2018 |
| Labour to renew 100 m of valancing | £80,800 | £66,400 | 2018 |

Additional measured labour parameters from the same study: an eight-hour shift costs £3,400; timber
valancing is stripped at 10 m per shift and renewed at 8.5 m per shift; FRP at 10.5 m per shift.
`[LITERATURE:https://www.railwayheritagetrust.co.uk/wp-content/uploads/2019/04/1754-150_Examination-of-the-use-of-FRP_final.pdf]`
`MEASURED` (rates supplied to the consultant by Network Rail and BAM Nuttall).

Derived per-metre-of-canopy rates, since 0.5 m² of board sits on each metre of canopy:

- Timber repainting: £150/m² × 0.5 m²/m ÷ 5 years = **£15.00 per metre of canopy per year** (material
  only; labour excluded by the source).
- FRP deep cleaning: £30/m² × 0.5 m²/m ÷ 5 years = **£3.00 per metre of canopy per year**.

The study's own conclusion is that "timber daggerboards are five times more expensive to upkeep than
FRP equivalents". That is a 5-fold ratio for a *painted decorative timber element against a
non-painted modern element*, not for a timber building against a brick building. It is not evidence
for a 6% versus 1.15% whole-building repair share.

### 1.5 Historic masonry buildings

Historic England commissioned an assessment of 30 listed church buildings (all masonry, mostly
stone, some with timber roofs) using their quinquennial inspection reports. The report gives:

- Cost of all defects if rectified when first identified: **about £6,950,000** across the 30
  buildings.
- Additional cost caused by delaying repair: **about £1,200,000**, giving **about £8,150,000**.
- The report also records a further **£1,800,000** "across the study" relating to the difference
  between the initial and the last quinquennial inspection reports; the extract read does not define
  that quantity precisely, so it should not be used arithmetically.

`[LITERATURE:https://historicengland.org.uk/images-books/publications/value-of-maintenance/value-of-maintenance-report/]`
`MEASURED` (costed defect schedules from professional quinquennial inspections, 2019).

Average repair liability per building: £6,950,000 ÷ 30 = **£231,667 per building over the
quinquennium**. Assuming a five-year quinquennium, that is **about £46,333 per building-year**. The
report publishes **no floor areas**, so no per-m² rate can be derived, and it warns that "figures
quoted in this report are to be used for guidance only and are not to be extrapolated beyond the
context of the report". I therefore record the per-building figure and mark the per-m² rate
`UNAVAILABLE`.

### 1.6 Answer to the mandate-1 question

| Question asked | Answer | Grade |
| --- | --- | --- |
| Is there a British measured per-m²-year benchmark for non-air-conditioned offices or civic buildings? | No line item was found. The extracts read publish only an air-conditioned office line, at £27.00 (2001) and £29.00 (2002–03) per m²-year. | `UNAVAILABLE` |
| Is there one for warehouses and industrial sheds? | Yes: £9.50/m²-year (2001); £18.00/m²-year for factories including decoration (4Q 2017). | `PUBLISHED RATE` |
| Is there one for air-conditioned offices and modern concourses? | Yes: £27.00 (2001) and £29.00 (2002–03) per m²-year. No airport-terminal-specific rate was found. | `PUBLISHED RATE` |
| Does any British measured series show concrete buildings costing more per m²-year than brick? | None found. | `UNAVAILABLE` |
| Does any British measured series show timber costing 6× brick? | None found. The only measured material comparison is timber versus FRP on canopy valancing, at about 5× for that element alone. | `UNAVAILABLE` |

---

## 2. Mandate 2 — Network Rail and ORR station, platform and canopy upkeep

### 2.1 What the Station Long Term Charge covers

The Office of Rail and Road's own description:

> "The LTC recovers the cost of maintaining, repairing and renewing operational property assets
> (e.g. station buildings, platforms, canopies), passenger information systems (e.g. information
> screens, public address systems) and security systems (e.g. CCTV). When calculating the LTC, the
> last two elements are grouped together and labelled Station Information and Security Systems
> (SISS)."
> `[LITERATURE:https://www.orr.gov.uk/access-charging-framework-use-network-rail-infrastructure-user-guide/station-long-term-charge]`

Network Rail's CP7 recalibration methodology adds:

> "Operational Property … broadly covers any assets which comprise the physical fabric/structure of
> the station building(s). It includes, but is not limited to, assets such as staircases, platforms,
> and canopies."
> `[LITERATURE:https://www.networkrail.co.uk/wp-content/uploads/2026/01/CP7-station-LTC-recalibration-methodology.pdf]`

This is the closest British equivalent to the pakset's station `maintenance` field: a recurring
annual charge for the maintenance, repair *and* renewal of station buildings, platforms and
canopies, excluding operating staff. It is not a per-m² rate; it is a per-station rate.

### 2.2 Category-averaged station charge, CP7, per station per year

From the published CP7 Station Long Term Charges workbook, tab "CP7 Cat Avg station LTC prices",
column "Annual Operational Property LTC (£)", CP7 year 1, **2023/24 prices**.
`[LITERATURE:https://www.networkrail.co.uk/wp-content/uploads/2023/12/CP7-Station-Long-Term-Charges.xlsx]`
`PUBLISHED RATE` (an ORR-approved regulatory charge that recovers Network Rail's forecast
maintenance, repair and renewal cost; the charge itself is not outturn expenditure on the station).

| Region | Cat A | Cat B | Cat C | Cat D | Cat E | Cat F |
| --- | --- | --- | --- | --- | --- | --- |
| Eastern | 1,652,974 | 376,493 | 250,222 | 149,028 | 86,179 | 27,733 |
| North West & Central | 1,040,693 | 863,327 | 434,470 | 182,905 | 91,236 | 29,902 |
| Scotland | no A or B stations | — | 590,539 | 217,548 | 70,803 | 31,594 |
| Southern | 576,875 | 378,268 | 247,357 | 158,128 | 87,326 | 46,540 |
| Wales & Western | 625,403 | 653,133 | 1,001,179 | 245,197 | 137,874 | 32,471 |

Station counts behind those bands (same workbook): Eastern 6/18/31/44/108/207; North West & Central
3/17/24/61/188/263; Scotland —/—/6/15/110/226; Southern 6/36/64/107/165/171; Wales & Western
2/7/13/18/96/239.

**Two warnings for anyone using this table.**

1. **The bands are not a monotonic size ladder.** Wales & Western category C (£1,001,179) exceeds its
   own category A (£625,403). The methodology (§6.12–6.14 of the recalibration document) allocates a
   regional total between the six bands in proportion to the *sum of station-specific long-term
   renewal costs* in each band, so a band containing a few expensive-to-renew stations carries a
   high per-station charge. Reading the numbers as "a category C station is bigger than a category B
   station" is wrong.
2. **New stations are charged 10% of the equivalent existing station** for the operational property
   element for the first five years. The workbook contains both the full value and exactly 10% of it
   for those stations; the table above uses the full value.

Source of the 10% rule and the band thresholds:
`[LITERATURE:https://www.orr.gov.uk/access-charging-framework-use-network-rail-infrastructure-user-guide/station-long-term-charge]`

Daily passenger entries defining the bands in CP7 (same methodology document, Table 3):
A 6,302+; B 3,058–6,302; C 1,528–3,058; D 765–1,528; E 189–765; F 0–189.

### 2.3 Large and complex stations, CP7, per station per year

Operational Property element only, **2023/24 prices**, from tab "CP7 Large station LTC prices".
`PUBLISHED RATE` (station-specific forecast, same basis as §2.2). Same workbook URL.

| Station | Operational property LTC (£/yr) | Station | Operational property LTC (£/yr) |
| --- | --- | --- | --- |
| London Euston | 6,496,470 | Edinburgh Waverley | 3,361,801 |
| London Waterloo | 5,645,285 | London Victoria | 3,296,638 |
| Birmingham New Street | 5,497,358 | Glasgow Central | 3,110,863 |
| London Bridge | 4,665,456 | Bristol Temple Meads | 2,296,281 |
| Manchester Piccadilly | 4,117,386 | Liverpool Lime Street | 2,048,242 |
| Leeds | 4,102,154 | Clapham Junction | 1,839,231 |
| London King's Cross | 4,082,838 | London Marylebone | 1,446,365 |
| London Paddington | 3,964,144 | Gatwick Airport | 1,362,939 |
| Reading | 3,730,921 | Brighton | 1,235,754 |
| London Liverpool Street | 3,236,037 | London St Pancras International | 1,128,036 |

(Glasgow Queen Street High Level £1,008,724; Cardiff Central £853,053; East Croydon £822,948;
Liverpool Central £746,199; London Cannon Street £691,969; Wimbledon £582,386; Highbury & Islington
High Level £442,211; Glasgow Central Low Level £299,368; Vauxhall £201,448; Highbury & Islington Low
Level £189,391; Glasgow Queen Street Low Level £101,548.)

### 2.4 Network Rail block unit rates for station asset renewal

Network Rail's CP7 Buildings and Architecture Policy publishes "block unit rates" for asset
interventions, Table 8, page 46. These are **capital renewal rates**, not annual maintenance.
`[LITERATURE:https://www.networkrail.co.uk/wp-content/uploads/2018/04/NR-CP7-Buildings-and-Architecture-Policy-2025.pdf]`
`PUBLISHED RATE`. The document's own caveat: "These only represent a high-level assumption of what
the cost should be … based on the Faithful and Gould analysis and have been updated through CP6."
Table 8 states no price base and none was found in the document, so the money year cannot be
asserted; treat it as CP7-era money pending confirmation (see §10).

| Block and intervention type | £ per m² |
| --- | --- |
| Footbridge B1, including lifts | 26,000 |
| Footbridge B2 | 5,000 |
| Footbridge C1/C2 | 3,000 |
| **Canopy C1/B2** | **1,200** |
| **Canopy B2 including re-roof** | **3,500** |
| **Train shed** | **1,600** |
| **Platform C1/B2** | **1,500** |
| **Platform B1** | **3,500** |
| **Building** | **250** |
| M&E (per m²) | 130–260 |
| Lifts | £250,000 per car |

The same document gives the condition-trigger thresholds that decide which intervention applies:
Building PARL 5%/5–50%/50%+; Canopy 20%/20–50%/50%+; Platform 20%/20–50%/50%+; Train shed
10%/10–50%/50%+; with an adjusted renewals spend factor of 3 for canopies and platforms and 3.5 for
buildings. PARL is the percentage of the asset below its required condition.

**The m² basis is not defined in the table.** For a building it is presumably gross floor area; for
a platform, surface area; for a canopy, plan area. This is recorded as an open question rather than
assumed.

### 2.5 ORR renewals unit cost per m² for buildings

The ORR's CP6 year-4 cost benchmarking report, Annex C, gives renewals average unit costs per asset
class in **2022-23 prices** (the year-4 column, which is the 2022-23 outturn):

| Asset class | Scotland | Eastern | NW&C | Southern | Wales & Western | GB |
| --- | --- | --- | --- | --- | --- | --- |
| Structures (£k per m²) | — | — | 3.3 | 2.1 | 4.6 | 2.0 |
| **Buildings (£k per m²)** | 1.4 | 2.2 | 2.8 | 0.7 | 3.8 | **1.5** |

`[LITERATURE:https://www.orr.gov.uk/sites/default/files/2023-12/cost-benchmarking-of-network-rail-annual-report-year-4-of-cp6.pdf]`
`MEASURED` (outturn renewals expenditure divided by delivered volume).

GB buildings renewals unit cost of £1,500 per m² is about six times Network Rail's own £250/m²
"Building" block rate, and the Valuation Office Agency's 2026 rate for a new bus station building is
£2,821–£4,491 per m² (§3.1), which is eleven to eighteen times that block rate. The "Building £250/m²"
figure therefore probably represents a partial or low-specification intervention, or a different m²
basis, and **the £7.14 per m²-year derived from it in §2.6 must be read as a lower bound**. The block
rate and the ORR unit cost are not the same quantity and must not be averaged.

### 2.6 Deriving a per-m²-year rate from the Network Rail evidence

The LTC methodology states the asset-life assumption explicitly: "an annual average renewal cost
over 35 years … based on a standard 35 year average expected asset life, unit replacement costs and
local cost and condition adjustment factors" (footnote 7 of the CP7 recalibration methodology).
Using that stated 35 years with the block unit rates gives renewal-only annualised rates:

| Asset | Capital renewal rate | Annualised over 35 years | Grade |
| --- | --- | --- | --- |
| Station building | £250/m² | **£7.14 per m²-year** | `DERIVED` |
| Canopy, C1/B2 | £1,200/m² of plan area | **£34.29 per m²-year** | `DERIVED` |
| Canopy with re-roof | £3,500/m² of plan area | **£100.00 per m²-year** | `DERIVED` |
| Platform | £1,500/m² of surface | **£42.86 per m²-year** | `DERIVED` |
| Train shed | £1,600/m² of plan area | **£45.71 per m²-year** | `DERIVED` |

These are **renewal only**. Routine maintenance is additional. Two sanity checks:

- The £7.14/m²-year building renewal rate is of the same order as the BMI factories and warehouses
  maintenance rates of £9.50–£18.00/m²-year, and well below the air-conditioned office rate of
  £27–£29/m²-year. That is the expected relationship: an unheated, lightly serviced building.
- The platform figure converts to **£128.57 per metre of platform face-year for a 3 m wide platform**
  (£42.86 × 3), renewal only. The corpus's 1900-era platform capital figures are £2–£10 per metre of
  face; the two are not comparable in scope or price level and no conversion is attempted.

### 2.7 TfL London Underground, per station

TfL's 2011 Rail and Underground asset benchmarking report gives station maintenance unit rates in
**constant 2009/10 prices**:

> "in 2009/10 the unit cost per Station varies from £332,000 to £440,000 … and from £366,000 to
> £423,000 after normalisation" … "The Phase 6 asset maintenance benchmarking … includes the
> maintenance costs for station services (communication, fire, mechanical and electrical assets) and
> premises, including cleaning costs."

`[LITERATURE:https://content.tfl.gov.uk/Item10-Board-29-June-2011-RUP-asset-benchmarking.pdf]`
`MEASURED`. Scope warning: this figure **includes cleaning**, which the pakset charges elsewhere, so
it is an upper bound and is not directly usable as a fabric+M&E rate.

Also from the same paper: total station asset maintenance of about £0.8 bn over 2010/11–2017/18
across 250 stations, and a unit rate for the Bakerloo, Central and Victoria lines and the sub-surface
lines combined of £381,500 per station in 2009/10, rising to a forecast £434,300 per station in
2017/18.

TfL's 2019 Finance Committee business plan gives "Stations £30–50m p.a. Includes costs to maintain
the condition and key assets within our 270 stations, many of them complex, underground structures."
`[LITERATURE:https://content.tfl.gov.uk/fincom-20191218-business-plan-slide-presentation.pdf]`
`PUBLISHED RATE`. Midpoint £40m ÷ 270 stations = **about £148,000 per station-year**, 2019 money.

TfL's 2024 award of the "FM Premises (RAIL) Fabric Maintenance Services" contract to Close Brothers
Rail Ltd is **£119,178,818 over 5 years with an option of 2 further years**, covering "fabric
maintenance, doors and locks, vegetation of structures and safety markings" across London
Underground stations, depots and other buildings.
`[LITERATURE:https://www.sell2wales.gov.wales/search/show/search_view.aspx?ID=JUL482773]`
`MEASURED` (awarded contract value). The number of buildings is not stated, so no unit rate can be
derived from it.

### 2.8 Platform, canopy and train shed: what the evidence can and cannot support

| Quantity wanted | Status |
| --- | --- |
| Capital renewal rate per m² of platform, canopy, train shed, building | `PUBLISHED RATE` (§2.4) |
| Annualised renewal per m²-year | `DERIVED` (§2.6) |
| **Routine maintenance per metre of platform face-year** | `UNAVAILABLE` — no British source separates routine platform maintenance from renewal |
| **Routine maintenance per m² of canopy or train shed-year** | `UNAVAILABLE` — same limitation |
| Annual charge per station covering fabric, platforms and canopies together | `PUBLISHED RATE` (§2.2, §2.3) |
| Timber versus modern material upkeep of a canopy element | `MEASURED` (§1.4) |

No British source was found that measures timber platforms, brick platforms and concrete platforms
separately for upkeep. The corpus's platform material differentiation therefore rests on capital
cost, not on measured upkeep.

---

## 3. Mandate 3 — Bus stops, shelters, bus stations, lorry parks

### 3.1 Capital cost per m²: Valuation Office Agency Rating Cost Guide 2026

The VOA publishes the rates its valuers must use for the contractor's-basis replacement cost of bus
stations and their components. These are **capital replacement costs per m² at 2026**, and they are
the only consistent, published, component-level British rates found for shelters and station paving.
`[LITERATURE:https://www.gov.uk/guidance/rating-manual-section-6-part-3-valuation-of-all-property-classes/bus-stations-and-park-and-rides]`
`PUBLISHED RATE`.

| Component | Cost guide code | £ per m² (2026) |
| --- | --- | --- |
| Roads, hard standings and passenger paving | 60P00H | 129 |
| Shale or hardcore hard standing, drained | 60P00L | 43 |
| Shale or hardcore hard standing, not drained | 60P00K | 17 |
| Bus shelter, enclosed galvanised steel | 60P10G | 774 |
| Bus shelter, enclosed anodised aluminium | 60P10K | 2,615 |
| Bus shelter, open-fronted galvanised steel, anti-vandal | 60P10B | 1,261 |
| Bus shelter, open-fronted galvanised steel | 60P10A | 1,060 |
| Bus shelter, open-fronted anodised aluminium | 60P10D | 1,824 |
| Bus station building, 101–1,000 m² | 60P00E | 2,991 |
| Bus station building, more than 1,000 m² | 60P00A | 2,821 |
| Bus station building, less than 100 m² | 60P00C | 4,491 |
| Canopy to concourse | 60P00B | 863 |
| Cantilever canopy | 60P00J | 308 |
| Office and staff toilets, single storey | 40500A | 995 |
| Office and staff toilets, two storey | 40500P | 889 |

The practice note adds: "An addition of 5% should be made for external works. This reflects
connection to mains services, lighting, CCTV and landscaping."

Note the shelter rates are per m² **of shelter**, not per shelter. A typical 3 m × 1.5 m open-fronted
galvanised shelter is about 4.5 m², giving roughly £4,770 at 2026 rates.

### 3.2 Bus shelter annual maintenance: contract evidence

The British market procures bus shelter maintenance as a term service. Five contracts were read;
only one states both a value and a shelter count with a matching term.

| Authority | Shelters | Term | Value (ex VAT) | Derived per shelter-year | Scope stated | Grade |
| --- | --- | --- | --- | --- | --- | --- |
| Rutland County Council | about 188 | 3 years, +1 optional | **£36,000 awarded** (estimate £80,000) | **£63.83** on the award; £141.84 on the estimate | Inspections, repairs, graffiti removal, replacement of damaged components, lighting, RTPI equipment, condition reporting | `DERIVED` |
| Erewash Borough Council | not stated | 36 months (+24) | £150,000 | not derivable | "Repair and maintenance of bus shelters across the Borough" | `UNAVAILABLE` |
| Tayside Procurement Consortium | not stated | from 17/12/2021 | £175,212 across 2 lots | not derivable | Lot 1 cleaning at 6 cleans per year; Lot 2 glazing and minor maintenance | `UNAVAILABLE` |
| Bristol City Council | about 600 | 15 years | £6,467,819 awarded | not derivable (includes supply and install of up to 400 new shelters) | Design, supply, install and maintain | `UNAVAILABLE` |
| Lancashire County Council | about 730 | up to 4 years | £2,500,000 | not derivable (includes new shelter supply and installation) | Reactive maintenance plus replacement programme | `UNAVAILABLE` |

Sources:
- https://tenderroster.com/en/notice/fts-097070-2026/ and
  https://www.find-tender.service.gov.uk/Notice/066110-2026 (Rutland award notice 097070-2026 and
  tender notice 066110-2026, both 2026)
- https://procontract.due-north.com/ContractsRegister/ViewContractDetails?contractId=284fdf31-836c-f011-813a-005056b64545&p=527b4bbd-5c58-e511-80ef-000c29c9ba21
- https://core.beta.contractfinderpro.com/notices/la4PZ/award/tayside-procurement-consortium/bus-shelter-cleaning-and-glazing-minor-maintenance
- https://procontract.due-north.com/ContractsRegister/ViewContractDetails?contractId=9f9ce4d2-7134-e611-8114-000c29c9ba21&p=1a2530c9-009e-e511-8107-000c29c9ba21
- https://www.find-tender.service.gov.uk/Notice/008767-2024

**Scope warning on the Rutland figure.** It covers lighting and real-time passenger information
electronics, which are M&E rather than fabric, and graffiti removal, which is cleaning-adjacent. It
does **not** state that it excludes cleaning. The £63.83 per shelter-year figure is therefore an
upper bound for pure fabric upkeep, not a pure fabric rate. The award at 45% of the estimate is also
a warning that tender estimates in this market are not reliable: the two figures differ by a factor
of 2.2.

**No British source was found that measures shelter upkeep per shelter-year separating structural
repair from cleaning and advertising.** Contracts that bundle advertising rights (for example the
Bristol Clear Channel contract, where the contractor supplies, installs and maintains shelters in
exchange for advertising) conceal the maintenance element entirely.

### 3.3 Lorry parks, haulage yards and car parks

`UNAVAILABLE` for both capital per m² and upkeep per m²-year. The VOA bus station practice note gives
hard-standing rates (§3.1: £17, £43 and £129 per m², 2026), which are the closest published British
rates, but they are bus-station paving, not a lorry park, and no HGV-specific loading rate was found.
No British routine-upkeep rate per m²-year for a surfaced goods or lorry yard was found.

---

## 4. Mandate 4 — Harbours, quays, wharves and port passenger terminals

### 4.1 Capital, already in the corpus

`New/ai/infrastructure-cost-evidence.md` §5 records, per metre, in 1900 prices: masonry quay wall
£100–131; concrete dock wall £40; rubble harbour wall £131; timber wharf £18; iron pier £32; heavy
stone sea pier £295; Admiralty breakwater £1,061.

### 4.2 What this research added

| Finding | Figure | Money year | Grade |
| --- | --- | --- | --- |
| Gunite repair of reinforced-concrete jetty and quay decking, cost per superficial foot of deck area affected, including labour, material and plant depreciation | 10½d to 1s per ft² | 1936–39 | `MEASURED` |
| Reconstruction in slightly heavier reinforced concrete of part of an 1893 quay, complete with rails and crane track | £1 2s 6d per ft² | 1938 | `MEASURED` |
| Newlyn Harbour: encasing the underside of a 1906–07 reinforced-concrete quay decking with 12-inch gunite, 4,800 superficial feet plus about 70 new raking members | total about £930 | late 1930s | `MEASURED` (total cost only; the per-foot figure in the extract is truncated and is not used) |
| Steel quay, 400 lineal feet with 30 ft of water alongside, concrete back part already built: repair of timbers and bracings needed after 8–10 years | "a couple of thousand pounds" | 1918 | `MEASURED` |

Sources: Pannell, discussion on cement-gun repairs to marine structures,
`https://www.emerald.com/jendp/article-pdf/4/11/18/2450267/idivp_1946_13124.pdf`; correspondence on
the West Quay of Madras Harbour, *Minutes of the Proceedings of the Institution of Civil Engineers*
(1918), `https://doi.org/10.1680/imotp.1918.15856`.

The Madras Harbour comparison is quoted only for its repair-cost-per-foot method; the works
themselves are not British and its capital rates should not be used for a British harbour.

### 4.3 What is missing

| Quantity wanted | Status |
| --- | --- |
| Routine upkeep of a masonry or concrete quay wall per linear metre-year | `UNAVAILABLE` |
| Capital and annual fabric maintenance of a small or medium British ferry terminal building | `UNAVAILABLE` |
| Annual upkeep of a transit shed or dock crane | `UNAVAILABLE` |
| Port-authority accounts isolating quay-wall maintenance | `UNAVAILABLE` — statutory docks are rated on a receipts-and-expenditure basis, so published accounts do not isolate the element |

The VOA's Docks and Harbours practice note was read in full and contains **no** cost-guide unit rates
for quay walls: statutory docks and harbours are valued on the receipts-and-expenditure basis, and
"the contractor's basis brings with it practical difficulties in costing civil engineered features
which vary widely between ports according to their exposure to weather and tidal issues."
`[LITERATURE:https://www.gov.uk/guidance/rating-manual-section-6-part-3-valuation-of-all-property-classes/docks-and-harbours]`

**Consequence for the pakset.** The six `Harbour*` building objects and the `*Quay` stops cannot be
given an evidenced quay-wall upkeep rate from British sources at present. The corpus's quay capital
figure and any future upkeep rate must be kept as separate quantities.

---

## 5. Mandate 5 — Aprons, passenger boarding bridges and control towers

### 5.1 Apron and pavement capital cost per m²

Valuation Office Agency Rating Manual, airports practice note 2026, Table A "Minor Airport Pavement
Costs", Estimated Replacement Cost (ERC) per m² by pavement classification number (PCN):

| Cost guide code | PCN | ERC £ per m² (2026) |
| --- | --- | --- |
| 70501A | 10 | 69 |
| 70501B | 11 | 72 |
| 70501C | 12 | 75 |
| 70501D | 13 | 78 |
| 70501E | 14 | 81 |
| 70501F | 15 | 84 |
| 70501G | 16 | 87 |
| 70501H | 17 | 90 |
| 70501J | 18 | 92 |
| 70501K | 19 | 95 |

`[LITERATURE:https://www.gov.uk/guidance/rating-manual-section-6-part-3-valuation-of-all-property-classes/airports-practice-note-2026]`
`PUBLISHED RATE`.

The same table covers runways, taxiways and aprons as one class, so the rate is a concrete-pavement
rate generally, not apron-specific. PCN is the pavement classification number, a load-carrying
measure; a higher PCN needs a thicker pavement and therefore costs more.

Other airport building rates from the same note:

| Building | Code | £ per m² (2026) |
| --- | --- | --- |
| Hangar, basic uninsulated, sheet metal, 3 m eaves, 500–1,000 m² | 41P64A | 582 |
| Fire station and crash/rescue, 4-bay | 70500Z | 2,970 |
| Basic vehicle garage up to 500 m² | 63A00E | 1,143 |
| **Visual control room (civil airport), all-round glazing, balcony** | **70510A** | **14,015** |

The practice note adds: "Maximum GIA expected to be 65 m² for the VCR only. Cost excludes any
supporting structure. Note the VCR at minor airports is normally located above office accommodation
and not as elaborate as the example above."

That last warning is decisive for the pakset: the £14,015/m² is for the glazed cab alone, on top of
a building. A control tower object in the pakset is the whole structure, so this rate cannot be
applied to the whole object.

### 5.2 Apron routine maintenance per m²-year

`UNAVAILABLE`. The rating manual uses age-related depreciation allowances for pavements (Table B,
0% for 2016–2026, rising to a 15% maximum at older ages), which are a depreciation model and not a
maintenance rate. No British source was found giving pavement upkeep per m²-year.

### 5.3 Passenger boarding bridges: capital

| Item | Figure | Money year | Grade |
| --- | --- | --- | --- |
| Gatwick: "a £26 million, 5-year programme, to replace 27 passenger boarding bridges" | £26,000,000 ÷ 27 = **£962,963 per bridge**, replacement including installation | Q2 2025 prices | `MEASURED` (airport capital programme) → `DERIVED` per bridge |
| Stansted: "a new £1.5million double airbridge … The project … also included new fuel hydrants, underground cabling, and modifications to the existing aircraft parking stand facilities" | £1,500,000 for the project | 2022 | `MEASURED` |
| Gatwick Pier 6 extension: "£140 million … to provide eight new full Code-C pier-served stands" | £17,500,000 per stand, including pier building, gate rooms and link bridge | Q2 2025 prices | `MEASURED` → `DERIVED` per stand |

Sources:
- https://www.gatwickairport.com/on/demandware.static/-/Sites-Gatwick-Library/default/dwbee46de5/images/Corporate-PDFs/2025%20CIP%20final.pdf
- https://mediacentre.stanstedairport.com/double-airbridge-boosts-long-haul-capabilities/

The Stansted £1.5 m cannot be used as a bridge price because the project bundling is explicit.

**Airport stand capital per stand, for comparison.** The Airports Commission's cost study (Jacobs,
2014 prices) gives a Heathrow-type scheme element "Taxiways and aprons" at £846 m and "Airfield
ancillary" (which includes the control tower, rescue and firefighting, fencing and airside roads) at
£252 m, but publishes no areas and no per-stand rates.
`[LITERATURE:https://assets.publishing.service.gov.uk/media/5a81648eed915d74e33fdf53/cost-and-commercial-viability-reduced-scope-scenarios-costs.pdf]`
`ENGINEERING ESTIMATE`.

### 5.4 Passenger boarding bridges: annual maintenance

`UNAVAILABLE` for the United Kingdom. No UK airport, CAA or contractor document was found stating an
annual maintenance cost per bridge. Gatwick's financial statements confirm only that boarding bridges
sit inside the "Core Asset Stewardship" renewal programme without a unit rate.

A United States vendor blog quoting "$15,000–$25,000 annual maintenance cost per bridge" was found
and is **excluded**: it is not British, not a primary source, and not a measured contract.

### 5.5 Control towers

Already in the corpus: Luton tower £2.3 m for 48 m height; Heathrow tower £50 m for 87 m.

This research adds:

| Item | Figure | Money year | Grade |
| --- | --- | --- | --- |
| Visual control room cab, glazed, all-round visibility, per m² of cab (excluding supporting structure, cab GIA max 65 m²) | £14,015/m² | 2026 | `PUBLISHED RATE` |
| Gatwick: "provision of back-up control tower capability … to replace the obsolete 'old control tower'" | part of a £529.8 m five-year asset stewardship total; no separate figure published | Q2 2025 prices | `UNAVAILABLE` |

No construction cost was found for the 1920s–30s towers named in the mandate (Croydon 1928, Heston,
Speke 1939, Elmdon 1939). That is recorded in §9.

---

## 6. Mandate 6 — Goods sheds, coal drops, bunkers, tanks, post offices, coaching inns

| Quantity wanted | Status | What exists |
| --- | --- | --- |
| Historic railway goods shed capital cost | `UNAVAILABLE` | The corpus's floor-area ladder (old goods shed timber £2.50/m², goods shed steel £3.25/m², 1900 prices) is the only figure held, and its provenance is the pakset's own earlier research, not a primary source found here. |
| Coal drop, coal bunker or staith capital cost | `UNAVAILABLE` | Nothing found. |
| Bulk storage silo or bunker capital cost | `UNAVAILABLE` | Nothing found. |
| Liquid storage tank capital or upkeep | `UNAVAILABLE` | Nothing found. |
| Post office or sorting office capital and upkeep | `UNAVAILABLE` | Nothing found. Post offices would be rateable as "offices" or "shops" in the BMI/BCIS series; the series' shops rate is £26.00/m²-year (4Q 2017) and its air-conditioned offices rate is £27.00–£29.00/m²-year (2001–02). |
| Coaching inn capital and upkeep | `UNAVAILABLE` | Nothing found. An inn would be rated as "hotels" in the BCIS series: £33.00/m²-year (4Q 2017, maintenance £29.50 plus decoration £3.50). |
| Small-to-medium industrial shed upkeep | `PUBLISHED RATE` | Warehouse £9.50/m²-year (2001); factory £10.50/m²-year (2002–03) and £18.00/m²-year (4Q 2017). |

The two usable substitutions are therefore: **goods shed, warehouse and bulk store ⇒ the warehouse or
factory rate**; **coaching inn ⇒ the hotel rate**; **post office or sorting office ⇒ the shop rate**.
All three substitutions are legitimate because the BMI/BCIS series classifies by function, and these
building functions match.

---

## 7. Synthesis for the 95 station objects

### 7.1 Rates the evidence supports, by object family

| Object family in `New/stations/` | Best evidenced driver | Rate | Money year | Grade |
| --- | --- | --- | --- | --- |
| `GoodsWarehouseOld`, `GoodsWarehouseModern`, `GoodsShed*`, `GoodsSiding*`, `BulkLoading*`, `BulkGoodsBunker` | m² of floor-year | £9.50 (warehouse, 2001) to £18.00 (factory incl. decoration, 4Q 2017). This is a bracket across two *functions* and two years, not a time series; choose the warehouse rate for an unheated store and the factory rate for a serviced workshop. | as stated | `PUBLISHED RATE` |
| `OldPostOffice`, `ModernPostOffice` | m² of floor-year | £26.00 (shops, 4Q 2017) | 4Q 2017 | `PUBLISHED RATE` |
| `LargeInn`, `SmallInn` (coaching inns) | m² of floor-year | £33.00 (hotels, 4Q 2017) | 4Q 2017 | `PUBLISHED RATE` |
| Victorian, interwar and modern passenger buildings | m² of floor-year | Lower bound £10.50–£18.00 (factory/warehouse, lightly serviced); upper bound £27.00–£29.00 (air-conditioned offices). A non-air-conditioned office or public building rate is `UNAVAILABLE`. | 2001–4Q 2017 | `PUBLISHED RATE` |
| Platform stops of every material | per station-year, or £42.86/m² of platform surface-year renewal only | LTC per station-year by band; platform renewal block rate | 2023/24 | `PUBLISHED RATE` / `DERIVED` |
| Canopy and overall roof | £34.29/m² of plan area-year (renewal), £100.00/m²-year with re-roof | plus £15.00/m of canopy-year measured timber repainting | 2023/24 and 2018 | `DERIVED` / `MEASURED` |
| Bus shelters in the pakset (`stations/` shelter objects) | per shelter-year | £63.83 (awarded) to £141.84 (estimated) | 2026 | `DERIVED` |
| Modern terminal and concourse buildings | per station-year | Gatwick, Stansted and Heathrow figures are object-specific; the LTC large-station operational property charge is the British benchmark | 2023/24 | `PUBLISHED RATE` |
| `ControlTowerModern`, `DecoTerminalBuildingTower` | whole object-year | £14,015/m² of glazed cab only, excluding structure | 2026 | `PUBLISHED RATE` — insufficient alone |
| `*Quay`, `Harbour*` | per metre of quay-year | `UNAVAILABLE` for upkeep; capital from corpus | — | `UNAVAILABLE` |
| `BasicApron`, `JetwayApron` | m² of apron-year | £69–£95/m² capital; upkeep `UNAVAILABLE`; jetway £962,963 per bridge capital | 2026 and Q2 2025 | `PUBLISHED RATE` / `MEASURED` |

### 7.2 What the evidence forbids

1. **No material-based multiplier.** Nothing supports charging a timber station 5.2× a brick station,
   or a concrete station 1.74× a brick station, per m²-year. If the pakset keeps any material
   differentiation it must be labelled an unverified estimate, and the honest default is a single
   rate per building function.
2. **No percentage-of-capital derivation.** Hard Rule 21 of `AGENTS.md` and
   `New/ai/maintenance-not-a-share-of-capital.md` forbid deriving a recurring cost as a share of
   capital without an evidenced scaling law. None of the sources found provides such a law for
   station buildings, platforms or canopies. The BMI/BCIS rates are *absolute* £/m²-year rates; the
   Network Rail charges are *absolute* £/station-year charges. Both are usable directly and neither
   requires a capital base.
3. **No averaging of a maintenance rate with a renewal-inclusive rate.** BMI/BCIS exclude major
   refurbishment; the LTC includes renewal. They answer different questions and must not be blended.
4. **No reuse of the £14,015/m² visual control room rate for a whole tower.** The source explicitly
   excludes the supporting structure.
5. **No reuse of a bundled contract price as a unit price.** The Stansted £1.5 m airbridge, the
   Bristol £6.47 m shelter contract and the Lancashire £2.5 m shelter contract all bundle capital
   works with maintenance and cannot yield unit rates.

### 7.3 The two arithmetic results the orchestrator is most likely to need

Both are `DERIVED`, and both are shown with their inputs so they can be recomputed.

**Warehouse-class fabric+services+decoration upkeep.** £9.50 per m²-year in 2001 is the only published
British *warehouse* rate found. A goods shed of 250 m² would therefore carry
250 × £9.50 = **£2,375 per year** in 2001 money, and a 400 m² steel goods shed
400 × £9.50 = **£3,800 per year**. These are the first defensible absolute figures for the goods
shed family, replacing the flat unverified platform price currently applied.

**Platform stop upkeep from the LTC.** The LTC category-averaged operational property charge is per
station, and a station is not a platform. It cannot be divided by platform length without a station
inventory that is not published. What it does establish is the order of magnitude of a whole small
station's fabric, platform and canopy upkeep: **£27,733 to £46,540 per station-year for category F
and £70,803 to £137,874 for category E, in 2023/24 prices**. Any pakset platform-stop value that is
orders of magnitude away from that band, for a comparable station, is wrong.

---

## 8. Cross-checks performed

| Check | Result |
| --- | --- |
| BMI 2002–03 factories: corpus says £10.50 (fabric £4 + services £5 + decor £1.50). Constructing Excellence Table 1 says 400 + 500 + 150 per 100 m². | Agrees exactly. |
| BMI 2002–03 air-conditioned offices: corpus says £29.00 (fabric £9 + services £17.50 + decor £2.50). Table 1 says 900 + 1,750 + 250 per 100 m². | Agrees exactly. |
| BMI 2002–03 hospitals: corpus says £26.00. Table 1 says 1,000 + 1,350 + 250 per 100 m². | Agrees exactly. |
| BMI 2001 range £950–£2,700 per 100 m² across 47 building types, with warehouses at the bottom and air-conditioned offices at the top. | Consistent with the 2002–03 values; the two years differ by about 7%, which is the right order for one year of building cost inflation. |
| Station LTC: every category band contains exactly one distinct full value per region, plus exactly 10% of it for new stations. | Confirms the 10% new-station rule stated by ORR, and confirms I have read the correct column. |
| Gatwick boarding bridge: £26 m programme ÷ 27 bridges. | £962,963 per bridge. Consistent with the Stansted £1.5 m double-bridge project once the bundled stand works and the double-width configuration are allowed for. |

---

## 9. Searches that found nothing

Each line is a search or fetch that returned no readable British measurement. The topic is recorded
so that a later pass does not repeat it blindly.

1. **BCIS or BMI per-m² maintenance rate for non-air-conditioned offices.** Four query forms
   returned only the air-conditioned office line. The series appears to publish one office category.
2. **BCIS or BMI per-m² maintenance rate for warehouses in any year other than 2001.** Only the 2001
   £9.50/m²-year figure was located; later BCIS tables published in trade press omit warehouses.
3. **Any British measured series comparing maintenance per m²-year by structural material** (brick
   against concrete against timber). Nothing. The 1977 Hansard answer (§1.3) is positive evidence
   that no such series existed even for housing.
4. **Maintenance of system-built or precast-concrete housing compared with traditional brick.**
   Nothing measurable was retrieved; the 1977 answer closes the official route.
5. **Network Rail or ORR routine maintenance cost per metre of platform face-year, or per m² of
   canopy-year.** Only renewal block rates and the per-station LTC were found.
6. **Measured upkeep of timber against brick against concrete railway platforms.** Nothing.
7. **Station canopy or overall roof upkeep separate from renewal, per m²-year.** Nothing beyond the
   daggerboard study.
8. **Routine upkeep of a masonry or concrete quay wall per linear metre-year.** Nothing. Pre-1914
   Institution of Civil Engineers papers give capital cost per lineal foot and repair episodes, not
   an annual rate.
9. **Capital and annual fabric maintenance of a named British ferry terminal** (Dover, Portsmouth,
   Holyhead, Heysham, Harwich, Cairnryan, CalMac/CMAL). Nothing at building level.
10. **Port authority or municipal harbour accounts isolating quay-wall maintenance.** Nothing usable;
    statutory docks are rated on receipts and expenditure.
11. **Apron or pavement routine maintenance per m²-year in the United Kingdom.** Nothing. The VOA
    gives capital rates and depreciation allowances only.
12. **Annual maintenance cost per passenger boarding bridge in the United Kingdom.** Nothing. Only a
    non-British vendor blog, which is excluded.
13. **Construction cost of a 1920s–30s British airport control tower** (Croydon 1928, Heston, Speke
    1939, Elmdon 1939). Nothing.
14. **Separate published cost for the Gatwick back-up control tower.** Bundled into the asset
    stewardship total.
15. **Nineteenth- or twentieth-century railway coal drop, coal bunker or staith construction cost.**
    Nothing.
16. **Goods shed, transit shed or bonded warehouse construction cost from a British primary source.**
    Nothing beyond the pakset's existing floor-area ladder.
17. **Post office or sorting office capital and upkeep from a British primary source.** Nothing.
18. **Coaching inn capital and upkeep from a British primary source.** Nothing.
19. **Surfaced lorry park or haulage yard construction cost per m² and upkeep per m²-year in the
    United Kingdom.** Nothing; only bus-station hard-standing rates.
20. **Bus shelter annual maintenance per shelter-year separating structural repair from cleaning and
    advertising.** Only bundled contracts; the Rutland contract is the single usable point and it
    includes lighting and RTPI electronics.

---

## 10. Open questions

1. **m² basis of the Network Rail block unit rates.** Table 8 does not state whether the £/m² is
   gross floor area, plan area or surface area. The platform and canopy conversions in §2.6 assume
   surface and plan area respectively and must be re-checked against a document that defines it.
2. **Price base of the Network Rail block unit rates.** Not stated in the CP7 Buildings and
   Architecture Policy. Probably 2023/24 or 2024/25, but unconfirmed.
3. **Whether the BMI/BCIS series ever published an office category other than air-conditioned.**
   The full BRCOL dataset has 109 building functions; the extracts read here show one office line.
   A subscriber could resolve this.
4. **The Rutland discrepancy.** An award at 45% of the estimate suggests either a scope reduction or
   an inflated estimate. The tender documents, not the award notice, would settle it.
5. **Whether any British port publishes quay-wall maintenance in a form that isolates the element.**
   Trust ports such as Dover and Aberdeen may, but nothing was retrieved.
