---
status: draft
research-date: 2026-12-07
scope: British road, airfield, tramway, canal and maglev capital and routine-maintenance cost evidence
---

# Ways other than rail: capital and routine-maintenance cost evidence

Focused cost research for Simutrans-Extended pak128.Britain-Ex. Six research questions are
answered below: roads (Q1 capital, Q2 maintenance), airfields (Q3), tramways (Q4), canals (Q5) and
maglev guideways (Q6).

## How to read this document

**Definitions used throughout.**

- **Nominal figure**: the number of pounds (or other currency) actually stated in the source, in the
  money of the year stated. No deflation, no inflation, no pakset conversion is applied anywhere in
  this document. Where a figure is converted, the conversion is arithmetic on a stated nominal
  figure, is labelled *derived*, and shows its inputs.
- **Capital cost**: one-off construction expenditure.
- **Routine maintenance**: recurrent work that does not replace a structural layer — patching,
  pothole repair, crack and joint sealing, drainage and gully clearing, verge and grass work,
  sweeping, winter salting/gritting, signs and markings, inspection.
- **Renewal / resurfacing / reconstruction / overlay**: replacement of a structural layer. Kept
  separate from routine maintenance everywhere it can be separated in the source.
- **Pavement**: the engineered layers of a road or airfield — surface course, binder course, base,
  sub-base, capping. **Pavement-box** means those layers only, excluding bulk earthworks, land,
  drainage, structures and fencing.
- **Carriageway-km**: one kilometre of one carriageway. **Lane-km**: one kilometre of one traffic
  lane. **Track-km**: one kilometre of one running track (a double-track route of 1 km is 2
  track-km).
- **sq yd / m²**: 1 sq yd = 0.836127 m². **mile / km**: 1 mile = 1.609344 km.

**Source grading.** Each figure carries one of:

- `[MEASURED]` — an outturn cost, contract price, or audited account of work actually done.
- `[PUBLISHED RATE]` — a published standard rate, price book rate, or official average of contract
  prices.
- `[ENGINEERING ESTIMATE]` — a designer's or agency's forward estimate, not an outturn.
- `[DERIVED]` — arithmetic on figures in this document, inputs shown.
- `[UNAVAILABLE]` — searched for and not found; the searches are listed in the last section.

**Context for a reader who has not seen the pakset.** A *pakset* is the data and graphics collection
that supplies Simutrans-Extended with its vehicles, ways and buildings. Each way object carries a
`cost` field (one-off construction) and a `maintenance` field (recurring cost), both in the game's
own currency unit. A *tile* is the game's square map unit. The pakset's motorway object represents
one tile as one two-lane carriageway about 7.3 m wide, so a motorway cost per tile must be compared
with a source figure per 2-lane carriageway, not with a source figure for a whole dual carriageway.
The research questions were prompted by five specific puzzles in the current data: a 15-fold jump
between a 1906 tarmac figure of £1,072/km (surface only) and a 1927 hot-rolled asphalt figure of
£15,765/km (whole road, 2011 money); capital cost that does not change between 130 mm and 280 mm of
asphalt; no concrete-road capital rate; an unresolved motorway tile scope; and a maintenance ordering
in which grass runways cost more per m² than asphalt, which cost more than concrete. Findings 1 to 5
in the last section address these puzzles directly.

**Verification rule applied.** Every figure below was read on the fetched page or fetched PDF named
in the Source column. Two figures are flagged as read only from the indexed extract of a paywalled
page (ICE *Minutes of Proceedings*, 1909 and 1933); they are marked *provisional* and should not be
used as a sole basis for a pakset value.

---

## Q1. British road construction costs by pavement type and thickness, 1823–2024

### Q1(a). Early macadam and tarred macadam, whole construction (not surface dressing)

| Date | Item | Nominal figure | Unit | Scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1823 | Reforming a rough road: lifting, breaking stone, forming, smoothing surface, cleaning watercourses, replacing stone, 4 in deep | 1d–2d per sq yd | per sq yd | Whole operation on an existing rough road; not new construction | MEASURED (McAdam's practice) | McAdam, *Remarks on the Present System of Road Making*, 7th ed. 1823, "Prices" — https://www.gutenberg.org/files/65022/65022-h/65022-h.htm |
| 1823 | Same, expressed per mile for a 6-yard-wide road at 2d/sq yd | £88 per mile | per mile | 6 yd (5.49 m) width, 4 in depth | DERIVED (stated in source: "one shilling per running yard, or 88l. per mile") | as above |
| 1823 | Blackfriars Bridge experimental road, complete, including materials and labour | 7½d per sq yd | per sq yd | Complete construction | MEASURED | as above, Select Committee evidence |
| 1823 | Same, at 30 ft width | about £528–£530 per mile | per mile | 30 ft (9.14 m) width | DERIVED (stated in source) | as above |
| 1825 | Turnpike road, 16 ft of well-made road in the middle | about £1,500 per mile | per mile | Includes land | PUBLISHED RATE (Tredgold's average) | Tredgold, *A Practical Treatise on Rail-Roads and Carriages*, 1825, p. 143 — https://www.e-rara.ch/download/pdf/12456758.pdf |
| 1908 | Dry macadam road including foundation ("hard ballast, well rolled") | 2s 6d–2s 9d per sq yd | per sq yd | Whole road including foundation | PUBLISHED RATE (city engineer's statement) | Brown and Hooley, discussion on "Present-Day Road Requirements in Town and Country", *J. Royal Sanitary Institute* 1908 — https://doi.org/10.1177/146642400802900302 |
| 1908 | Granite sett paving on 6–8 in concrete foundation, joints run with pitch and tar | about 12s 6d per sq yd | per sq yd | Whole paving including concrete foundation | PUBLISHED RATE | as above |
| 1908 | Tar macadam, two coats (3–4 in lower, 1–1½ in upper) | no price given in the fetched text | — | Laid over an existing formation | UNAVAILABLE in this source | as above |

**Answer to the question asked.** No British source was found that prices *new* tarred-macadam
construction (stone base plus tarred surfacing) per unit area for 1900–1930. The 1908 discussion
prices dry macadam with foundation (2s 6d–2s 9d/sq yd) and tar macadam is described only in
specification terms. The pakset figure of £1,072/km for 1906 tarmac cannot be checked against any
source found here; on the 1908 dry-macadam rate, a 6.7 m (7.33 yd) carriageway would cost
7.33 × 2s 7½d ≈ 19s 4d per running yard ≈ £1,703 per mile ≈ £1,058/km — that is, of the same order
as the pakset figure only if the pakset figure is a *whole-road* rate at about 6.7 m width, and is
far too low for a whole-road rate at 7.3 m width in 1906 if the 1908 rate is representative.

### Q1(b). Interwar asphalt and concrete roads, 1920–1940

| Date (money) | Scheme | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1922 | Eastern Avenue, 9.0 miles new construction | £357,500 total | total | Estimated cost of the whole scheme | PUBLISHED RATE (Ministry of Transport schedule) | HC Deb 29 May 1922 vol 154 cc1689-93 — https://api.parliament.uk/historic-hansard/commons/1922/may/29/arterial-roads |
| 1922 | London–Southend Road, 21.0 miles | £735,000 total | total | Whole scheme | PUBLISHED RATE | as above |
| 1922 | Watling Street, Dartford–Strood, 11.2 miles | £525,000 total | total | Whole scheme | PUBLISHED RATE | as above |
| 1922 | New Cambridge Road, 10.37 miles | £509,000 total | total | Whole scheme | PUBLISHED RATE | as above |
| 1922 | Great West Road, 5.0 miles | £931,586 total | total | Whole scheme | PUBLISHED RATE | as above |
| 1923 | New road, 30 ft carriageway, **excluding surfacing** (tenders accepted for Sidcup bypass and Purfleet–Tilbury road) | £32,000 per mile | per mile | Road construction including foundations and earthworks, **excluding surfacing** | MEASURED (accepted tenders, quoted by the Ministry's engineer) | Ministry of Transport, Maybury memorandum, 15 Sept 1923, file MT 39/41 — https://archive.roads.org.uk/index.php?title=National_Archives_2003-04-22 |
| 1923 | Surfacing an additional width to give a 50 ft carriageway | £14,500 per mile | per mile | Surfacing only (asphalt assumed) | ENGINEERING ESTIMATE | as above |
| 1923 | Road 50 ft wide, including earthworks and fencing, Coventry–Salford | £46,500–£52,300 per mile | per mile | Road box excluding bridges and land | ENGINEERING ESTIMATE | as above |
| 1923 | Bridges and culverts, 65 ft wide, no level crossings | £20,000 per mile | per mile | Structures only | ENGINEERING ESTIMATE | as above |
| 1923 | Land and buildings, 20 acres per mile | £660,000 for 110 miles = £6,000 per mile | per mile | Land only | ENGINEERING ESTIMATE | as above |
| 1925 | Great West Road, 5⅛ miles, Road Fund 75% contribution "roughly £750,000" | total ≈ £1,000,000 → ≈ £195,000 per mile | per mile | Whole scheme including land and property | DERIVED from the Minister's answer | HC Deb 7 July 1925 vol 186 c250W — https://api.parliament.uk/historic-hansard/written_answers/1925/jul/07/great-west-road |
| 1928 | Thurnscoe–Great Houghton concrete road, 24 ft carriageway, 8 in concrete; subsidiary roads 18 ft, 6 in | about 10s per sq yd (26,064 sq yd, so about £13,032 total) | per sq yd | New municipal road and subsidiary roads, complete | MEASURED (newspaper report of completed work) | *Mexborough and Swinton Times*, 27 Jan 1928 — https://thurnscoe.dearnevalleyhistory.org.uk/article/concrete-road-from-thurnscoe-to-great-houghton/ |
| 1930 | Bath Road, Wiltshire: 30 miles, carriageway widened from 18–21 ft to 30 ft | £360,000 total → £12,000 per mile | per mile | Reconstruction and widening, 30 miles | PUBLISHED RATE (Ministerial statement) | HC Deb 19 June 1930 vol 240 cc590-2W — https://api.parliament.uk/historic-hansard/written-answers/1930/jun/19/bath-road-wiltshire-reconstruction |
| 1932 | Concrete roads, 132 authorities, 82% of roads | 1s–1s 9d per sq yd **per inch of thickness** | per sq yd per inch | Concrete pavement only, excluding earthworks and land | MEASURED (Ministry of Transport technical committee questionnaire) | *The Commercial Motor*, 19 Jan 1932, p. 53 — https://archive.commercialmotor.com/article/19th-january-1932/53/a-summary-of-concrete-road-experience |

**Answers to the questions asked.**

1. The 1932 concrete figure is the single most useful interwar rate. At 8 in thickness it gives
   8s–14s per sq yd (DERIVED: 8 × 1s to 8 × 1s 9d), that is 11.9d–20.9d per m² per inch, or about
   8s–14s/sq yd for the pavement alone. The 1928 Thurnscoe outturn of about 10s/sq yd for 8 in
   concrete, complete, falls inside that band and confirms it.
2. The interwar sources separate pavement from land, earthworks and structures cleanly and
   consistently: bridges about £20,000/mile on a motorway-class road with no level crossings, land
   about £6,000/mile at 20 acres/mile, pavement surfacing about £14,500/mile for a 50 ft width.
3. No interwar source was found that states a **hot-rolled asphalt** whole-road rate. The £15,765/km
   figure in the pakset is therefore not traceable to an interwar British source; it appears to be a
   2011 HS2-era whole-road rate, as the question states.

### Q1(c). Asphalt (HRA, SMA, AC), roller-compacted concrete and continuously reinforced concrete pavement, British unit rates

Source: AECOM, *Pavement Whole Life Cost*, 30 November 2021, slides 27–29, which states that the
rates are extracted from *Spon's Civil Engineering and Highways Works Price Book* (published
annually; the 2021 edition prices at May/June 2020).
URL: https://www.mhaplus.org.uk/wp-content/uploads/filebase/asset_standards_and_commodities/aecom_-_concrete_roads_content/AECOM-Pavement-Whole-Life-Cost-Session-3-ppt.pdf

| Material | Layer thickness | Rate | Unit | Grade |
| --- | --- | --- | --- | --- |
| HRA surface course (TSCS, thin surface course system) | 30 mm | £10.22 | per m² | PUBLISHED RATE |
| HRA surface course (TSCS) | 50 mm | £15.73 | per m² | PUBLISHED RATE |
| HRA surface course in the worked example | 40 mm | £12.98 | per m² | PUBLISHED RATE |
| Asphalt concrete surface, general | 40 mm | £12.98 | per m² | PUBLISHED RATE |
| HRA binder course | 60 mm | £17.82 | per m² | PUBLISHED RATE |
| HRA binder course | 80 mm | £19.91 | per m² | PUBLISHED RATE |
| HRA (Clause 943) | 60 mm | £23.17 | per m² | PUBLISHED RATE |
| HRA (Clause 943) | 80 mm | £25.88 | per m² | PUBLISHED RATE |
| HRA (Clause 943) in worked example | 50 mm | £21.81 | per m² | PUBLISHED RATE |
| AC 20 dense binder course | 50 mm | £14.48 | per m² | PUBLISHED RATE |
| AC 20 dense binder course | 100 mm | £21.28 | per m² | PUBLISHED RATE |
| EME2 asphalt binder/base | 50 mm | £18.82 | per m² | PUBLISHED RATE |
| EME2 asphalt binder/base | 100 mm | £27.66 | per m² | PUBLISHED RATE |
| AC 32 dense asphalt base course | 100 mm | £22.20 | per m² | PUBLISHED RATE |
| AC 32 dense asphalt base course | 150 mm | £29.46 | per m² | PUBLISHED RATE |
| AC 32 dense asphalt base course | 200 mm | £36.73 | per m² | PUBLISHED RATE |
| Asphalt base, 285 mm, as priced in the worked example | 285 mm | £49.08 | per m² | PUBLISHED RATE |
| Roller-compacted concrete (RCC) base | 200 mm | £31.03 | per m² | PUBLISHED RATE |
| Continuously reinforced concrete pavement (CRCP) | 160 mm | £97.32 | per m² | PUBLISHED RATE |
| CRCP | 170 mm | £102.35 | per m² | PUBLISHED RATE |
| CRCP | 200 mm | £115.74 | per m² | PUBLISHED RATE |
| CRCP | 220 mm | £125.63 | per m² | PUBLISHED RATE |
| CRCP | 250 mm | £141.02 | per m² | PUBLISHED RATE |
| CRCP in worked example | 200 mm | £116.41 | per m² | PUBLISHED RATE |
| Granular sub-base, DfT Type 1 | 75 / 100 / 150 / 200 mm | £39.89 / £41.22 / £42.55 / £43.88 | per m³ | PUBLISHED RATE |
| Capping, imported selected granular fill Class 6F | — | £45.97 | per m³ | PUBLISHED RATE |
| Cement-bound granular mixture sub-base | 75 / 100 / 200 mm | £104.40 / £105.32 / £107.06 | per m³ | PUBLISHED RATE |
| CBGM Category B | 75 / 100 / 200 mm | £114.84 / £115.85 / £117.77 | per m³ | PUBLISHED RATE |
| CBGM Category C | 75 / 100 / 200 mm | £125.28 / £126.38 / £128.47 | per m³ | PUBLISHED RATE |

**Whole-pavement-box totals from the same document** (worked example, surface 40 mm plus binder and
base plus 230 mm sub-base; areas derived from the quoted totals divided by the quoted rates, giving
about 65,100 m²):

| Construction | Quoted total | Derived cost per m² | Grade |
| --- | --- | --- | --- |
| Fully flexible, AC base | £4,712,179 | £72.4 | DERIVED |
| Flexible with EME2 base | £4,814,331 | £74.0 | DERIVED |
| Flexible composite, RCC base | £4,956,868 | £76.1 | DERIVED |
| Flexible with CBGM Category B base | £4,874,594 | £74.9 | DERIVED |
| Flexible with CBGM Category C base | £4,754,996 | £73.0 | DERIVED |
| CRCP pavement | £9,095,396 | £139.7 | DERIVED |

**Important structural finding for the pakset.** Pavement cost is not flat across thickness. From the
Spon's rates above, asphalt in place costs about £0.18–£0.22 per m² per mm of thickness at base-course
level, and about £0.28–£0.34 per m² per mm at surface-course level. Going from a 130 mm to a 280 mm
asphalt pavement therefore adds roughly £27–£33 per m² (DERIVED from the AC 32 rates), which is
about a 45–60% increase on a thin flexible pavement. A pakset model with flat capital across
130–280 mm asphalt pavements contradicts the measured rate structure.

**Concrete versus asphalt, like-for-like.** A CRCP pavement at 200 mm costs £116.41/m² for the slab
alone, against £49.08/m² for a 285 mm asphalt base+binder plus £12.98/m² surface, that is £62.06/m²
for the bound layers of a flexible pavement. The rigid bound layer is therefore about 1.9× the
flexible bound layers per m² at these thicknesses (DERIVED). Roller-compacted concrete at 200 mm
(£31.03/m²) is cheaper than the equivalent asphalt bound layers.

### Q1(d). Motorway pavement-box and whole-road cost per mile, lane count and width

| Date (money) | Scheme | Nominal figure | Lane count / width | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1958–60 | M50 Ross Spur, 22 miles, 39 bridges, 2 major structures | about £6,000,000 total → £272,700 per mile | Dual two-lane, 24 ft carriageways, 8 ft hard shoulders, HRA surface | Whole scheme including bridges | MEASURED (outturn characterised as the cheapest motorway built) | CIHT Motorway Archive, M50 — https://ukmotorwayarchive.ciht.org.uk/motorways-by-region/m50/ |
| 1958–60 | M50 individual roadworks contracts | as low as £110,000 per mile (Contract 3) | Dual two-lane | Roadworks contract only | MEASURED (contract price) | as above |
| 1960 | M1, first 73 miles in use | about £395,000 per mile | Dual three-lane | Whole scheme, main works | PUBLISHED RATE (Ministerial answer) | HC Deb 3 Feb 1960 vol 616 cc984-5 — https://api.parliament.uk/historic-hansard/commons/1960/feb/03/london-yorkshire-motorway |
| 1964 | M1 Aldenham–Crick, 73.2 miles including M10 and M45 spurs | £50.5 million, main works only | Dual three-lane | Main works only | PUBLISHED RATE | HC Deb 28 July 1967 vol 751 cc305-11W — https://api.parliament.uk/historic-hansard/written-answers/1967/jul/28/trunk-roads-and-motorways |
| 1964 | M1 construction, original estimate and actual | £321,000 per mile estimated; £431,000 per mile actual, **excluding land and administration** | Dual three-lane | Main works | PUBLISHED RATE (1964 parliamentary answer, as reported) | Edgepedia, M1 — https://www.edgepedia.org/m1-motorway |
| June 1976 | Rural motorway schemes, contracts let 1 Jan 1972 – 31 Dec 1974 | £0.93 million – £4.73 million per mile | Dual three-lane | Construction cost | PUBLISHED RATE (Ministerial answer, June 1976 prices) | HC Deb 23 June 1976 vol 913 cc515-6W — https://api.parliament.uk/historic-hansard/written-answers/1976/jun/23/motorways-cost |
| June 1980 | Inter-urban motorways, contracts let since 1974 | Dual two-lane: £1.54m–£6.24m per mile, **mean £2.63m**; dual three-lane: £1.92m–£9.39m per mile, **mean £3.33m** | As stated | Construction cost, **land and rehousing excluded** | PUBLISHED RATE (Ministerial answer) | HC Deb 8 Aug 1980 vol 990 c491W — https://api.parliament.uk/historic-hansard/written-answers/1980/aug/08/road-construction-costs |
| June 1980 | All-purpose roads, same basis | Dual two-lane mean £2.01m; dual three-lane mean £2.32m; single two-lane mean £0.95m per mile | As stated | Construction cost, land excluded | PUBLISHED RATE | as above |

**Derived per-lane and per-carriageway figures** (arithmetic only; UK standard lane width 3.65 m, so
a two-lane carriageway is 7.3 m):

| Basis | June 1980, dual three-lane, mean £3.33M/mile | June 1980, dual two-lane, mean £2.63M/mile | 1960, M1 (dual three-lane), £395,000/mile |
| --- | --- | --- | --- |
| Per lane-km | £344,900 | £408,500 | £122,700 |
| Per 3-lane carriageway-km | £1,034,500 | — | £368,200 |
| Per 2-lane carriageway-km (7.3 m) | £689,700 | £817,100 | £245,400 |
| Per 2-lane-carriageway-km equivalent, scaled 2/3 from a 3-lane carriageway | £459,800 | — | £163,600 |

All four columns are DERIVED from the nominal figures above. Use them only with the lane-count and
scope caveats stated: they include earthworks, drainage, structures and fencing but exclude land,
and the 1980 figures are a mean of competitive tenders.

**Motorway tile scope.** The pakset convention that one motorway tile carries one two-lane
carriageway about 7.3 m wide is consistent with the sources: British motorway carriageways are
24 ft (7.3 m) in the 1958 standard (M50) and 3 × 3.65 m = 10.95 m for a three-lane carriageway.
Any pakset cost per tile must therefore be compared against the *per 2-lane carriageway-km* row
above, not against a whole dual-carriageway per-mile figure.

---

## Q2. British road routine maintenance only

### Q2(a). Historical: unimproved roads, turnpikes and MacAdam roads

| Date (money) | Item | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1819 | Turnpike roads of England and Wales: 25,000 miles "maintained at an annual expense of 1,200,000l. or 1,300,000l." | £48–£52 per mile per year (DERIVED: £1.2–1.3m ÷ 25,000 miles) | per mile-year | Repair and maintenance of turnpike roads | PUBLISHED RATE (speech reporting the committee's figures) | HC Deb 17 Feb 1819 vol 39 cc455-7 — https://api.parliament.uk/historic-hansard/commons/1819/feb/17/motion-for-a-select-committee-on-the |
| 1819 | Original construction of the same 25,000 miles | £7,000,000 → £280 per mile (DERIVED) | per mile | Construction | PUBLISHED RATE | as above |
| 1823 | MacAdam: "these bad roads cost more money per mile for their annual repair, than the original making of this useful new road" | Qualitative comparison; the new road's making cost is £88 per mile at 6 yd width (Q1a) | — | Annual repair of the old, badly formed roads versus first cost of a properly formed 6 in road | MEASURED (McAdam's own comparison of observed costs) | McAdam 1823, "Prices" section — https://www.gutenberg.org/files/65022/65022-h/65022-h.htm |
| 1825 | Turnpike road, 16 ft of well-made road: "the annual repairs will amount to £100 per annum per mile, where the traffic is considerable"; including management "not less than £200 per annum per mile" | £100 and £200 per mile-year | per mile-year | Repairs only; the second figure adds management | PUBLISHED RATE (Tredgold's average) | Tredgold 1825, p. 143 — https://www.e-rara.ch/download/pdf/12456758.pdf |
| 1909 | Kingston Road (London), before tar-spraying: coating 11.2d, patching 1.9d, watering 1d, scavenging 6d | 20.1d per sq yd per year | per sq yd-year | Coating, patching, watering and scavenging — that is, surface maintenance plus street cleansing; no reconstruction | MEASURED (reported costs) — *provisional, paywalled proceedings* | Discussion on "Construction and Wear of Roads", *Minutes of Proceedings ICE*, 1909 — https://doi.org/10.1680/imotp.1909.17715 |
| 1909 | Same road after tar-spraying at 1d/sq yd/yr: coating 7.5d, patching 0.7d, watering 0.3d, scavenging 2.5d | 11d per sq yd per year including the tar | per sq yd-year | As above | MEASURED — *provisional* | as above |
| 1923 | Motorway, promoter's estimate | £180 per mile-year | per mile-year | Road maintenance | ENGINEERING ESTIMATE | Maybury memorandum 1923 — https://archive.roads.org.uk/index.php?title=National_Archives_2003-04-22 |
| 1923 | Motorway, Ministry's counter-estimate | £300 per mile-year ordinary maintenance | per mile-year | Ordinary maintenance, asphalt surface, excluding renewal | ENGINEERING ESTIMATE | as above |
| 1923 | Motorway, provision for maintenance plus surface renewal | about £2,300 per mile-year | per mile-year | Renewal of asphalt surfacing on a seven-year life, £14,500 per mile per renewal, annualised | DERIVED (stated in source) | as above |

**Direct answer to the specific question.** Yes. McAdam's 1823 text states explicitly that the badly
formed roads "cost more money per mile for their annual repair, than the original making of this
useful new road", and the new road's making cost is £88 per mile at 6 yards width. The improved
turnpike roads of the older, deep-foundation construction therefore cost *more* per mile per year to
keep in repair than the whole first cost of a correctly formed MacAdam road of the same width. The
1819 aggregate of £48–£52 per mile-year for turnpikes is consistent with that: it is comparable with
or greater than McAdam's £88 per mile one-off reforming cost, which he presents as replacing
repeated annual expenditure.

### Q2(b). Modern British routine highway maintenance, by road class

| Date (money) | Item | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 2023 prices | Reactive repairs, carriageway | about £50 | per m² | Reactive defect repair | PUBLISHED RATE | DfT / AtkinsRéalis, *Economic appraisal for investing in local highways maintenance: Evidence Review*, Nov 2024, p. 16 — https://assets.publishing.service.gov.uk/media/67696f33e6ff7c8a1fde9d3f/dft-economic-appraisal-for-investing-in-local-highways-maintenance.pdf |
| 2023 prices | Reactive repairs, footway | about £70 | per m² | Reactive defect repair | PUBLISHED RATE | as above |
| 2023 prices | Preventative surface treatments | about £8 | per m² | Preventative only | PUBLISHED RATE | as above |
| 2023 prices | Resurfacing (all classes, general statement) | about £35 | per m² | Resurfacing (renewal) | PUBLISHED RATE | as above |
| 2023 prices | Resurfacing, strategic roads | £78.53–£95.71 | per m² | Renewal | PUBLISHED RATE (UKRLG Asset Management Board agreed ranges, CPI-uplifted to 2023) | as above, Table 3 |
| 2023 prices | Strengthening, strategic roads | £125.15–£154.60 | per m² | Structural renewal | PUBLISHED RATE | as above, Table 3 |
| 2023 prices | Resurfacing, classified roads | £28.22–£30.37 | per m² | Renewal | PUBLISHED RATE | as above |
| 2023 prices | Strengthening, classified roads | £58.90–£61.04 | per m² | Structural renewal | PUBLISHED RATE | as above |
| 2023 prices | Resurfacing, unclassified roads | £15.95–£18.10 | per m² | Renewal | PUBLISHED RATE | as above |
| 2023 prices | Strengthening, unclassified roads | £28.22–£30.37 | per m² | Structural renewal | PUBLISHED RATE | as above |
| 2021 | Patching (planned large patching), Brighton & Hove | £50 | per m² | Large patching | PUBLISHED RATE | Brighton & Hove City Council, Highway Asset Management Policy and Strategy, Appendix 3 — https://democracy.brighton-hove.gov.uk/documents/s102801/Enc.%203%20for%20Highway%20Asset%20Management%20Policy%20and%20Strategy.pdf |
| 2021 | Reactive repairs, Brighton & Hove | £60–£100 per repair | per repair | Potholes, dips, sunken ironwork | PUBLISHED RATE | as above |
| 2021 | Joint and crack sealing, mastic repairs | 11p | per m² | Concrete road joints and cracked surfaces | PUBLISHED RATE | as above |
| 2021 | Micro-asphalt preventative treatment | £6–£12 | per m² | Preventative | PUBLISHED RATE | as above |
| 2021 | Plane and lay resurfacing | £25–£45 | per m² | Renewal | PUBLISHED RATE | as above |
| 2021 | Local structural repair, plane and inlay 40 mm, Surrey | £40 | per m² | Renewal | PUBLISHED RATE | Surrey County Council, Highway Works Cost Schedule — https://mycouncil.surreycc.gov.uk/documents/s51054/Annex%202%20Highway%20Works%20Cost%20Schedule.pdf |
| 2021 | Local structural repair, overlay 40 mm, Surrey | £25 | per m² | Renewal | PUBLISHED RATE | as above |

**Gap statement.** No British source was found that publishes a measured *routine-maintenance-only*
cost per carriageway-km-year, split by road class (A, B/C, unclassified; rural versus urban). The
DfT 2024 review gives treatment unit rates per m² and benefit-cost ratios, not a per-km recurring
rate. Two building blocks exist from which a class rate could eventually be constructed, but neither
is a published per-km rate: the treatment rates above, and authority-level revenue budgets such as
Oxfordshire County Council's total highways maintenance spend of £70.6m in 2024-25 against its
network length
(https://www.oxfordshire.gov.uk/transport-and-travel/transport-policies-and-plans/highway-maintenance/26-highway-transparency-report).
Treat this question as `[UNAVAILABLE]` for a direct measured figure; the searches are listed at the
end.

### Q2(c). Concrete, HRA and SMA routine maintenance

No British source was found that states routine maintenance in currency per km-year separately for
concrete, HRA and SMA pavements. The best British evidence found is expressed as intervention
*frequency* against pavement type, not as currency per km:

| Pavement | Routine intervention | Frequency | Source |
| --- | --- | --- | --- |
| Flexible (asphalt) | Crack sealing | 2% of area every 20 years | AECOM, *Pavement Whole Life Cost*, 2021, slide 24 — https://www.mhaplus.org.uk/wp-content/uploads/filebase/asset_standards_and_commodities/aecom_-_concrete_roads_content/AECOM-Pavement-Whole-Life-Cost-Session-3-ppt.pdf |
| Flexible (asphalt) | Asphalt patching | 1% of area every 20 years | as above |
| Flexible (asphalt) | Resurfacing (renewal, not routine) | Years 12, 24, 36, 48; HRA life over 15 years | as above |
| Jointed concrete | Concrete joint sealing | 50% of joints every 20 years | as above |
| Jointed concrete | Joint and corner repair, dowel bar repair, slab grouting | 1% in first 20 years; 5% every 20 years | as above |
| Jointed concrete | Bay replacement | 1% in first 20 years; 3% every 20 years | as above |
| Jointed concrete | Surface grinding or grooving | Years 20–30 | as above |

This is a genuine and important structural fact for balancing: concrete pavements carry a *joint
sealing* routine cost that asphalt does not, and asphalt carries a *crack sealing* and patching cost
that concrete does not. Neither is a per-km currency rate.

### Q2(d). Motorway routine maintenance per carriageway-km and per lane-km

| Date (money) | Item | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1982 prices | "Typical annual costs for all maintenance activities on a 3-lane motorway" | Under 2 years: about £6,000; 2–5 years: about £10,000; 6–10 years: about £15,000; over 10 years: £40,000–£120,000 | per mile-year | **All** maintenance activities, including renewal after 10 years (the answer says the rise reflects "the need for the renewal as the original construction reaches the end of its useful life") | PUBLISHED RATE (Ministerial answer) | HC Deb 21 May 1984 vol 60 c340W, table headed "Annual cost per mile (1982) prices" — https://api.parliament.uk/historic-hansard/written-answers/1984/may/21/road-maintenance |
| 1979-80 to 1985-86 | M6 total annual maintenance | £8,728,420 (1979-80); £14,850,684 (1980-81); £22,721,130 (1981-82); £23,576,263 (1982-83); £26,594,463 (1983-84); £30,335,660 (1984-85); £118,121,164 (1985-86, estimate) | per year, whole motorway | "structural and routine maintenance"; **excludes bridge and lighting maintenance** | MEASURED (outturn) | HC Deb 25 Nov 1987 vol 123 cc188-9W — https://api.parliament.uk/historic-hansard/written-answers/1987/nov/25/m6-maintenance |
| 2023-24 | National Highways routine maintenance budget line | £273.2 million | per year | "Routine Maintenance" in the Performance Monitoring Statement | MEASURED (outturn) | National Highways, Performance Monitoring Statements year end 2023-24 — https://nationalhighways.co.uk/media/hymao3xw/20240719-national-highways-performance-monitoring-statements-year-end-2023-24.pdf |
| 2022-23 | National Highways resource operations and maintenance budget | £420 million budget; £462 million outturn | per year | Routine cyclical and reactive work; excludes capital renewals | MEASURED (outturn) | ORR, Annual Assessment of National Highways, Annex C — https://www.orr.gov.uk/monitoring-and-regulation/roads-monitoring/annual-assessment-national-highways/2023/annex-c |

**Scope verification of the 1982 figure, as requested.** The answer says "on a 3-lane motorway" and
gives a cost "per mile". It does **not** state whether the mile is a mile of three-lane carriageway
or a mile of dual three-lane motorway. A dual three-lane motorway has two carriageways and six
lanes. The safest reading, and the one consistent with the £6,000–£15,000 band, is that the figure is
per mile of *motorway route* (that is, of both carriageways together) for a dual three-lane road,
because £15,000 per mile of a single three-lane carriageway would imply about £9,300 per lane-mile,
which is far above the modern National Highways figure derived below once inflation is allowed for.
Treat the 1982 figure as per mile of dual three-lane motorway unless a primary clarification is
found; the ambiguity is recorded here rather than resolved by assumption.

**Derived from the National Highways figures.** The 2023-24 regional benchmarking report gives lane
lengths by region: North West 5,233 km; Midlands 7,405 km; Yorkshire and North East 4,064 km; South
West 3,805 km; South East 5,105 km; East 4,183 km — total 29,795 lane-km (DERIVED sum; source
https://nationalhighways.co.uk/media/hslebq5b/annual-regional-benchmarking-report-2023-2024-final.pdf).

- Routine maintenance £273.2m ÷ 29,795 lane-km = **£9,170 per lane-km-year** (DERIVED, 2023-24).
- Total operations and maintenance £458.4m ÷ 29,795 lane-km = **£15,385 per lane-km-year** (DERIVED,
  2023-24), including traffic officers, control centres, winter service and technology.
- Both exclude capital renewals (resurfacing), which ORR reports separately at about 1,800 lane-km
  per year and £1.8bn of ongoing renewals across the second road period
  (https://www.orr.gov.uk/sites/default/files/2023-10/benchmarking-national-highways-road-surface-condition-2023_0.pdf).

---

## Q3. British airfield runways and taxiways

### Q3(a). Capital cost

| Date (money) | Item | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1933 | Aerodrome surfacing, full surfacing | 8s | per sq yd | Complete surfacing of the landing area | PUBLISHED RATE (discussion contribution) — *provisional, paywalled proceedings* | Discussion on "The Construction of Aerodromes", *Minutes of Proceedings ICE*, 1933 — https://doi.org/10.1680/imotp.1933.15318 |
| 1933 | Bituminous soil surfacing (soil mixed with bitumen emulsion in situ) | 2s 4d | per sq yd | Surface treatment only, no imported stone | PUBLISHED RATE — *provisional* | as above |
| 1933 | Stone bottom with 3 in of bituminous soil on top | 4s | per sq yd | Two-layer pavement | PUBLISHED RATE — *provisional* | as above |
| 1939–45 | 444 RAF airfields constructed with paved runways, perimeter tracks and hardstandings | £200,000,000 in total, excluding buildings | total | Paving and associated civil works, excluding buildings | MEASURED (official wartime aggregate) | Francis, Flagg and Crisp, *Nine Thousand Miles of Concrete*, Historic England, Jan 2016 — https://historicengland.org.uk/research/results/reports/7018/NineThousandMilesofConcrete_AReviewofSecondWorldWarTemporaryAirfieldsinEngland |
| 1939–45 | Average heavy-bomber airfield | over £500,000 | per airfield | Excluding buildings and services (from *The Civil Engineer in War*, vol. 1, 1947) | MEASURED (official aggregate) | as above |
| 1939–45 | Total area of concrete, tarmacadam and other hard surfacing laid | about 175,000,000 sq yd | total area | Runways, perimeter tracks, dispersals | MEASURED | as above |
| 1945 | Selected bomber airfield main runway | 3,000 yd × 100 yd, 12 in high-grade concrete | dimensions | Pavement only | MEASURED (as-built) | as above |
| 1958–60 | Gatwick main runway, about 7,000 ft × 150 ft, concrete on clay, with lean-mix base | 77s | per sq yd | "Cost per square yard of pavement (including earthworks, but excluding drainage, electrical ducts, and other associated works)" | MEASURED (contract outturn, reported in discussion) | Discussion on "The Development of Gatwick Airport", *Proceedings ICE*, 1960 — https://doi.org/10.1680/iicep.1960.11784 |
| 1958–60 | Gatwick pavement cost split | Earthworks and subgrade preparation 37.7%; concrete slab including lean-mix base, membranes etc. 48%; joints 14.3% | percentage of the 77s/sq yd | As above | MEASURED | as above |
| 1958–60 | Gatwick alternative tender comparison | Lean rolled concrete with 1½ in HRA surface was £16,000 cheaper than the 4,000 lb concrete bay construction | total | Pavement | MEASURED (tender comparison) | as above |

**Derived:** Gatwick at 77s/sq yd is £3.85/sq yd, that is **£4.60/m²** in 1958–60 money, including
earthworks. Earthworks are 37.7% of that, so the pavement-only cost is about 48s/sq yd = £2.40/sq yd
= **£2.87/m²**.

**Gap statement.** No British source was found that gives modern (1990–2024) UK airport runway or
taxiway construction cost per m² on a like-for-like strength and width basis. The Valuation Office
Agency rating material and UK airport capital programmes were searched; nothing with a per-m²
pavement rate was retrieved. That item is `[UNAVAILABLE]`.

### Q3(b). Routine airfield pavement maintenance only

| Date (money) | Item | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| FY2025 USD | Fixed-wing runway, surfaced (FAC 1111) sustainment unit cost | $3.76 per sq yd per year ≈ $4.50 per m² per year (DERIVED) | per sq yd-year | Maintenance and repair to hold PCI 70, plus rubber removal and markings, plus PCI survey. Excludes overlays and reconstruction | PUBLISHED RATE (US Department of Defense) | DoD, *2025 Sustainment Unit Cost Documentation*, UFC 3-701-01 — https://legacy.wbdg.org/FFC/DOD/UFC/ufc_3_701_01_fy25_suc_documentation.pdf |
| FY2025 USD | Same, component: maintenance and repair from PAVER | $1.92 per sq yd per year | per sq yd-year | Holding PCI at 70; PAVER 7.0.10 default cost tables; deterioration 1.5 points/year for PCC, 2.5 points/year for AC | PUBLISHED RATE (AFCEC study, Oct 2019) | as above |
| FY2025 USD | Same, component: rubber removal and paint striping | $0.79 per sq yd per year (rubber removal $0.35 + partial marking removal $0.06 + complete marking removal $0.13 + remarking $0.25) | per sq yd-year | Runway only | PUBLISHED RATE | as above |
| FY2025 USD | Same, component: PCI survey and database | $0.18 per sq yd per year | per sq yd-year | Inspection every 5 years, database management | PUBLISHED RATE | as above |
| FY2025 USD | Aprons and taxiways (FACs 1112, 1113, 1121, 1122, 1131, 1161–1167) | $2.54 per sq yd per year | per sq yd-year | As runway but with $0.44 marking/rubber component | PUBLISHED RATE | as above |
| FY2025 USD | Rotary-wing landing area, surfaced (FAC 1112) | $3.32 per sq yd per year | per sq yd-year | As above | PUBLISHED RATE | as above |
| FY2011 USD | Runway, **unsurfaced** (FAC 1114): grass or aggregate surface | $2.13 per sq yd per year (FY25 SUC, inflated from the 2011 study); underlying study figure **$1.05 per sq yd per year**, stated as $0.32 per sq ft per year | per sq yd-year | Unpaved runway sustainment: aggregate renewal, watering, compaction, rolling. Based on costs incurred in the three fiscal years to FY2011 | MEASURED (US Army study of actual costs) | as above |

**Direct answer to the specific question about grass > asphalt > concrete.** The DoD data does not
support a ranking in which grass costs more per m² than asphalt or concrete. The measured unpaved
rate is **$1.05/sq yd/yr** (2011 costs), against **$3.76/sq yd/yr** for a surfaced runway (FY2025
dollars) and **$1.92/sq yd/yr** for pavement maintenance and repair alone (2019 dollars). Unpaved is
therefore the cheapest per unit area, and the surfaced rate is roughly three and a half times the
unpaved rate before any inflation adjustment, which would widen the gap. A model that gives grass a
higher maintenance cost per m² than asphalt or concrete is contradicted by this evidence.

The DoD figures also do **not** separate concrete from asphalt: the note states that "an average
runway is designed with 1,000 ft ends of concrete and interior of asphalt" and that "actual cost data
is used from PAVER that provides an average value that incorporates all pavement types". Any
concrete-versus-asphalt split must come from elsewhere; the AAPTP report 06-06 life-cycle cost
example is the closest found (see below), and it is a design example, not a measured network cost.

| Date (money) | Item | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| c. 2023 USD | 12 in PCC pavement, joint/crack seal and spall repair | $4.35 per sq yd per activity | per sq yd per activity | Routine, year 7 and year 15 of a 40-year example | ENGINEERING ESTIMATE (design example) | Mitchell, *Cost-Effective Analysis using Life Cycle Cost Analyses*, Iowa State University, 2023, quoting AAPTP report 06-06 — https://www.intrans.iastate.edu/wp-content/uploads/sites/7/2023/05/03-Cost-Effectvie-Analysis-using-Life-Cycle-Cost-Analyses.pdf |
| c. 2023 USD | 6 in asphalt pavement, crack seal | $3.13 per sq yd per activity | per sq yd per activity | Routine, years 4, 12, 19, 27 | ENGINEERING ESTIMATE | as above |
| c. 2023 USD | Asphalt pavement, seal coat | $1.50 per sq yd per activity | per sq yd per activity | Routine, years 8 and 23 | ENGINEERING ESTIMATE | as above |
| c. 2023 USD | Asphalt pavement, 2 in mill and overlay | $25.86 per sq yd | per sq yd | Renewal, not routine | ENGINEERING ESTIMATE | as above |

**Reading of the concrete/asphalt example.** Per *intervention*, concrete routine work ($4.35/sq yd,
covering joint and crack sealing plus spall repair, required at years 7 and 15) is more expensive than
asphalt crack sealing ($3.13/sq yd, required at four dates). But the asphalt example also pays seal
coats and an overlay. The routine-only comparison per unit area per year is therefore close, with
concrete slightly higher per intervention and asphalt higher in total because of more frequent
treatments. This is a design example and must not be presented as a measured rate.

---

## Q4. British tramway street track

### Q4(a). Modern UK light rail capital cost

| Date (money) | System | Nominal capital cost | Route length | Derived cost per km | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1992 | Manchester Metrolink Phase 1 | £145m | 30.9 km | £4.69m/km (stated) | Whole scheme | MEASURED | House of Commons Transport Committee written evidence, 2004-05 — https://publications.parliament.uk/pa/cm200405/cmselect/cmtran/378/378we64.htm |
| 2000 | Manchester Metrolink Phase 2 | £160m | 7.5 km | £21.3m/km (stated) | Whole scheme | MEASURED | as above |
| 1994-95 | Sheffield Supertram | £260m | 29.0 km | £9.0m/km (stated) | Whole scheme | MEASURED | as above |
| 1999 | Midland Metro | £145m | 20.4 km | £7.1m/km (stated) | Whole scheme | MEASURED | as above |
| 2000 | Croydon Tramlink | £200m | 28.0 km | £7.1m/km (stated) | Whole scheme | MEASURED | as above |
| 2004 | Nottingham Express Transit | £220m | 14.0 km | £15.7m/km (stated) | Whole scheme, including PFI grant value | MEASURED | as above |
| 1980 | Tyne and Wear Metro | £284m | 55.0 km | £5.2m/km (stated) | Whole scheme | MEASURED | as above |
| 1987 | Docklands Light Railway | £77m | 12.0 km | £6.4m/km (stated) | Whole scheme | MEASURED | as above |
| 2010/11 prices | Mean of ten English schemes | £178.8m actual | 14.1 miles | £25.4m per mile (stated) | Construction cost including infrastructure; conversion to 2010/11 prices by DfT | PUBLISHED RATE | DfT, *Green light for light rail*, Sept 2011, Table 4.1 — https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/3618/green-light-for-light-rail.pdf |
| 2019 prices | Croydon Tramlink, outturn | £205m at 1999 prices | 28.0 km | — | Of which utility diversions £20m and tram fleet £35m; original 1992 estimate £100m | MEASURED | Hylén and Pharoah, *Making Tracks – Light Rail in England and France*, VTI meddelande 926A, 2002 — https://www.diva-portal.org/smash/get/diva2:673707/FULLTEXT01.pdf |

**Separating track plus bed plus paving from the rest.** Every measured British figure above is a
whole-scheme cost: infrastructure plus stations plus overhead line plus depots plus vehicles plus
design and land. None of the sources separates street-running permanent way alone. The best
separation found is a vendor's unit rate, which is not a measured project outturn:

| Date (money) | Item | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 2023 USD | Embedded (street) track, complete | USD 10 million per track-mile ≈ £5 million per track-km (vendor's own conversion) | per track-mile | "Demolition, excavation, track construction, repaving" only. Excludes design, right-of-way, utilities relocation, drainage, stations, signalling, power, traffic management | ENGINEERING ESTIMATE (vendor quotation basis) | TIG/m LLC, quoted in Bristol & Bath Area Trams Association, 16 Sept 2023 — https://bathtrams.uk/10-modern-vlr-very-light-rail-track-costs-around-5-10m-km/ |

That vendor figure is the only located number that matches the requested scope — track, concrete
bed and road paving only, excluding stations, overhead line, depots, vehicles — and it is an
estimate for high-level project appraisal, including contingency. It should be used as an order of
magnitude, not as a measured value.

### Q4(b). Tramway permanent-way routine maintenance

| Date (money) | System | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| c. 1900 (Huddersfield) | New track, girder-section steel rails in granite setts | £50 per mile of single track per year | per single-track-mile-year | "average sum for maintenance" — routine only, separate from renewal | MEASURED (tramway manager's statement) | J. Pogson, Huddersfield Corporation Tramways, quoted in R. Kenyon, *Accrington on Rails*, p. 64 — https://user-29310172.cld.bz/Accrington-on-Rails-The-Tramways-A-Complete-History-Robert-Kenyon/64/ |
| c. 1900 (Huddersfield) | Annual contribution for renewal of paving | £44 per mile of single track per year | per single-track-mile-year | Renewal only (30-year sett life) | MEASURED (manager's statement) | as above |
| c. 1900 (Huddersfield) | Annual contribution for renewal of rails, points and crossings | £60 per mile per year | per single-track-mile-year | Renewal only (20-year rail life) | MEASURED | as above |
| c. 1900 (Huddersfield) | Total per single line of track | £156 15s per mile per year | per single-track-mile-year | Routine plus both renewals | MEASURED | as above |
| c. 1900 (Blackburn) | Paving maintenance between and beside rails | 2s 6d per sq yd per year for the first ten years, then 4½d per sq yd per year for the next ten | per sq yd-year | Paving only, 18 in margins and between rails | MEASURED (agreement terms) | as above |
| 1877 | Non-street tramway (Duke of Buckingham's), single line with sidings | "maintenance of the line, exclusive of renewals" stated as 6l. 7s. 6d. per mile per annum (OCR reads "$ 6 3 7s. 6d."; read as £6 7s 6d) | per mile-year | Routine only, flanged-wheel industrial line | MEASURED — *OCR unreliable, verify before use* | Discussion on "Street Tramways", *Minutes of Proceedings ICE*, 1877 — https://doi.org/10.1680/imotp.1877.22319 |
| 1877 | Street tramways generally | £250 a year per mile for repairs | per mile-year | Repairs | MEASURED — *as reported in discussion* | as above |
| 1892 | Huddersfield Corporation Tramways, permanent way maintenance | £6,654 per annum | per year, whole system | Permanent way maintenance | MEASURED (company accounts), as summarised in a secondary source | Simutrans forum post summarising Gladwin's history — https://forum.simutrans.com/index.php?topic=6521.105 — **secondary; the primary is Gladwin, not fetched** |
| 1892 | Same, per km | £234.30 per km-year (DERIVED by the secondary source from 17 miles 5 furlongs = 28.4 km) | per km-year | Permanent way maintenance, 98 lb/yd track | DERIVED, secondary | as above |
| 1935 | London Passenger Transport Board, track expenditure | £488,400 on 324 route miles → £1,507.41 per route mile per annum, £936.86 per route kilometre per annum (DERIVED by the secondary source) | per route-mile-year | Track expenditure; much of the system double track, so per track-mile is lower; includes some track lifting | MEASURED (LPTB accounts), secondary summary | as above |
| 1928 | Plymouth Corporation Tramways | £12,000 per year | per year, whole system | "actual road maintenance and repairs, irrespective of rails and equipment" | MEASURED (committee report) | *The Commercial Motor*, 16 Oct 1928, p. 24 — https://archive.commercialmotor.com/article/16th-october-1928/25/plymouths-municipal-passenger-transport |

**Reading.** The best-evidenced figure for historic street tramway routine permanent-way maintenance
is Pogson's £50 per single-track-mile-year (about £31 per single-track-km-year) for track in granite
setts, excluding renewals, with paving renewal separately at £44 and rail renewal at £60 per
single-track-mile-year. This is a manager's considered average offered as a fair basis of charge
between a corporation and its tramway department, so it is a negotiated rate rather than an audited
outturn; treat it as `[MEASURED]` but note the basis.

**Gap statement.** No source was found that states modern UK light-rail permanent-way routine
maintenance in currency per track-km-year, excluding renewals. Operator accounts (Manchester
Metrolink, Nottingham Trams, Tram Operations Ltd, Edinburgh Trams) were not located with that
breakdown. That item is `[UNAVAILABLE]`.

---

## Q5. British canals and waterways

### Q5(a). Construction cost

| Date (money) | Waterway | Nominal figure | Length | Derived per mile | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1825 | Average of 75 canals (Quarterly Review no. 62, p. 363) | £7,946 per mile | — | £7,946 per mile | Construction, as estimated (Tredgold notes actual costs commonly doubled the estimate) | PUBLISHED RATE (compilation of estimates) | Tredgold 1825, p. 143 footnote — https://www.e-rara.ch/download/pdf/12456758.pdf |
| 1825 | Union Canal | £12,000 per mile | — | — | Construction | PUBLISHED RATE | as above |
| 1825 | Forth and Clyde Canal | £12,400 per mile | — | — | Construction | PUBLISHED RATE | as above |
| 1805 | Grand Junction Canal | about £1,500,000 | 140 miles with branches | about £10,700 per mile | Construction including tunnels, reservoirs, land | MEASURED (company accounts) | *The Grand Junction Canal, a Highway Laid with Water*, ch. 7 — https://tringhistory.tringlocalhistorymuseum.org.uk/Canal/c_chapter_07.htm |
| 1894 (to 1 Jan 1900) | Manchester Ship Canal, works including plant and equipment | £10,327,666 | 35.5 miles / 58 km | £290,920 per mile; £180,760 per km | Works and plant only | MEASURED | *Encyclopaedia Britannica*, 11th ed., "Manchester Ship Canal" — https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Manchester_Ship_Canal |
| 1894 | Manchester Ship Canal, total capital | £15,248,437 | 35.5 miles / 58 km | £429,500 per mile; £262,900 per km | Works, purchase of Mersey and Irwell and Bridgewater navigations (£1,786,651), land and compensation (£1,223,809), interest during construction (£1,170,733), parliamentary and general expenses | MEASURED | as above |
| 1894 | Manchester Ship Canal, dimensions | Minimum depth 26 ft; minimum bottom width 120 ft; average width at water level 172 ft | — | — | Navigation prism | MEASURED | *Scientific American*, 10 March 1894 — https://doi.org/10.1038/scientificamerican03101894-145 |

**What is missing.** No British source was found that separates construction cost by the requested
size classes, that is tub-boat canal, narrow canal (7 ft beam), broad canal (14 ft beam and over),
concrete/brick/clay-lined canal, small ship canal and large ship canal. The 1825 averages and the
Manchester Ship Canal outturn are the two solid anchors. This part of the question is `[UNAVAILABLE]`
as a size-class series.

### Q5(b). Routine annual maintenance

| Date (money) | Waterway | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1825 | Canals generally, relative to railways | "the repairs and expenses of attendance and management will be also greater than those of the rail-road" | qualitative | Repairs, attendance and management | PUBLISHED RATE (Tredgold's comparison) | Tredgold 1825, p. 143 — https://www.e-rara.ch/download/pdf/12456758.pdf |
| 1870s | Anderton lift, cost £50,000 | £500 per year | per year per lift | Maintenance of the lift only | MEASURED | *British Canals* (Gutenberg) — https://www.gutenberg.org/files/47435/47435-h/47435-h.htm |
| 1858 | Grand Junction Canal, Wendover Arm: lining the canal bed with asphalt about 2½ in thick, 4,843 yards | £6,465 total → about £2,350 per mile (DERIVED) | per mile of canal | Lining only | MEASURED (company expenditure) | *The Grand Junction Canal*, ch. 7 — https://tringhistory.tringlocalhistorymuseum.org.uk/Canal/c_chapter_07.htm |
| 1858 | Same arm: alternative of complete repuddling | estimated £2,700 per mile | per mile of canal | Repuddling only | ENGINEERING ESTIMATE (Sir William Cubitt) | as above |
| 1858 | Same arm: earlier estimate for asphalting | £700 per mile | per mile | Lining only | ENGINEERING ESTIMATE | as above |
| 1913 and 1920 | Grand Junction Canal, maintenance charge for labour and materials, first six months | £12,644 (1913); £18,262 plus £20,032 war wage and war bonus (1920) | per half-year, whole company | Labour and materials only | MEASURED (company statement) | *The Grand Junction Canal*, ch. 13 — https://tringhistory.tringlocalhistorymuseum.org.uk/Canal/c_chapter_13.htm |
| 2025-26 | Canal & River Trust, "waterway operation, maintenance and repair" | £211.1 million | per year | Whole charity expenditure on waterway operation, maintenance and repair, including dredging and vegetation | MEASURED (audited accounts) | Canal & River Trust, *Annual Report & Accounts 2025/2026* — https://canalrivertrust.org.uk/media/document/i4G0k-le3LCjSDd_lCnPnA/t_QJHOq1buVGyrKls7ZA8AMhX44noZpfH6hCW1VMKvg/aHR0cHM6Ly9jcnRwcm9kY21zdWtzMDEuYmxvYi5jb3JlLndpbmRvd3MubmV0L2RvY3VtZW50Lw/01a0e7f2-7f73-7497-b06e-f4c1d1332131.pdf |
| 2025-26 | Same, component: dredging | £7.3 million, 75,000 tonnes removed, nearly 60 miles of waterway improved | per year | Dredging only | MEASURED | as above |
| 2025-26 | Same, component: vegetation management | £11.6 million | per year | Vegetation only | MEASURED | as above |
| 2026 | Canal & River Trust, network length | 1,568 miles of canals, 345 miles of rivers, 120 miles of feeders | — | Total 2,033 miles | MEASURED | as above |

**Derived from the Canal & River Trust figures.** £211.1m ÷ 2,033 miles = **£103,800 per mile-year**,
that is **£64,520 per km-year** (DERIVED, 2025-26 money, whole network including lock maintenance,
dredging, vegetation, embankments, aqueducts and bridges). This is an all-in figure for a mature,
largely grade-separated waterway network with 10,000 principal assets; it is not a narrow-canal
routine figure and it includes substantial structural work.

**Answers to the sub-questions asked.**

- **Narrow and barge canals, 19th-century company accounts:** searched (Grand Junction, Leeds and
  Liverpool, Trent and Mersey, Oxford Canal, Macclesfield Canal, and the Ginarlis Sheffield PhD on
  road and waterway investment 1750–1850). No annual repair figure per mile-year was located that is
  cleanly separated from improvements and new work; the Ginarlis thesis itself states that canal
  companies had "the greatest difficulty in distinguishing expenditure on new work from expenditure
  on maintenance". This item is `[UNAVAILABLE]`.
- **Lined versus unlined canal maintenance:** the only British quantified comparison found is the
  1858 Wendover Arm case: asphalt lining installed at about £2,350 per mile, against an estimated
  £2,700 per mile for complete repuddling, with the lining recorded as producing "an immediate saving
  of 18 locks per day" of leakage. There is no measured annual maintenance rate for a lined canal
  against an unlined one.
- **Ship canals and the Manchester Ship Canal:** no annual maintenance per km-year was located.
  The Manchester Ship Canal Company annual reports and Peel Ports material were searched; the
  available pages give traffic and tonnage, not a maintenance breakdown by waterway, banks, dredging
  and locks. This item is `[UNAVAILABLE]`.

---

## Q6. Maglev guideway

### Q6(a). Capital cost, medium-speed/lightweight versus high-speed

| Date (money) | System | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1992 USD | Transrapid 07, guideway structure only | Guideway beam $2.0m; glide and vertical guide plates, bearings and columns $2.25m; **total guideway structure $4.25m** | per single guideway mile | Structure subject to maintenance only, excluding systemwide electrical | ENGINEERING ESTIMATE | Volpe National Transportation Systems Center / Parsons Brinckerhoff, *Maglev Cost Estimation: Annual Operating & Maintenance Cost Elements*, March 1992 — https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/17219/Maglev%20Cost%20Estimation-%20Annual%20Operating%20%26%20Maintenance%20Cost%20Elements.pdf |
| 1992 USD | Transrapid 07, systemwide electrical | $2.9 million (substations $0.33m, feeder lines $0.97m, motor switches $0.48m, long stators $0.42m, command and communications $0.70m) | per single guideway mile | Electrical and command systems | ENGINEERING ESTIMATE | as above |
| 2002–03 USD | Four planned US and German Transrapid projects | Guideway $20.9m–$24.1m per track-mile; guideway plus propulsion, control and communications plus power distribution $24.0m–$32.4m per track-mile | per track-mile | Guideway only, and guideway plus systems | ENGINEERING ESTIMATE | FRA, *Report to Congress: Costs and Benefits of Magnetic Levitation*, Sept 2005, Annex A — https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/1176/maglev-sep05.pdf |
| 2002–03 USD | Same projects, whole capital | $37.0m (Las Vegas–Primm, single guideway) to $95.8m (Baltimore–Washington) per route-mile | per route-mile | Infrastructure, vehicles, stations, all appurtenances | ENGINEERING ESTIMATE | as above |
| 2004 USD | Shanghai maglev | $1.2 billion total for 30 km, that is $64m per mile as reported | — | Whole project | MEASURED (reported outturn), with the FRA caution that accounting and labour conditions differ | as above, footnote 34 |
| 2005 | Linimo (HSST, 100 km/h, 8.9 km, 9 stations, elevated) | Infrastructure ¥54,000 million; non-infrastructure ¥36,000 million; total about ¥90,000 million | total | Infrastructure = piers and girders, publicly funded; non-infrastructure = vehicles, electrical installation | MEASURED (project business plan) | Ishimoto and Kato, *The First Urban Maglev Transport Application in Japan*, Maglev 2004 — http://www.maglev.ir/eng/documents/papers/conferences/maglev2004/topic2/IMT_CP_M2004_T2_5.pdf |
| 2005 | Linimo, derived per km | ¥54,000m ÷ 8.9 km = **¥6,070 million per km** infrastructure only; ¥90,000m ÷ 8.9 km = ¥10,110 million per km total (DERIVED) | per km | As above | DERIVED | as above |
| 2015 | Changsha medium-speed maglev, 18.55 km, 100 km/h | 195 million yuan per route-km for the guideway; total investment 4.29 billion yuan | per route-km | Guideway; total project | MEASURED (reported) | *Railway Gazette International*, 30 Dec 2015 — https://www.railwaygazette.com/urban/2015/12/30/changsha-maglev-starts-trial-running/ ; People's Daily/Xinhua, 6 May 2016 — https://en.people.cn/n3/2016/0506/c202936-9054322.html |
| 2006 prices | Incheon Airport maglev, 6.1 km, 110 km/h design | €28.8 million per km construction cost; total project about €280 million | per km | Construction | PUBLISHED RATE (secondary compilation) | Almujibah and Preston, *The total social costs of constructing and operating a maglev line*, Transportation Systems and Technology 4(3), 2018 — https://journals.eco-vector.com/transsyst/article/view/10758 |
| 2003 prices | Guideway, general | €30 million–€70 million per km | per km | Guideway | PUBLISHED RATE (secondary compilation) | as above |
| 2009 prices | Transrapid, unit construction cost used in the model | €30,000,000 per km | per km | Infrastructure | PUBLISHED RATE (secondary compilation) | as above |

**Answer to the question asked.** Yes, published engineering studies do separate a medium-speed,
lightweight guideway from a high-speed one, but not in a single controlled comparison. The separation
is visible in the numbers:

- Medium-speed, elevated urban guideway: Linimo ¥6,070 million per km infrastructure (2005); Changsha
  195 million yuan per route-km guideway (2015); Incheon €28.8 million per km construction (2006).
- High-speed Transrapid guideway: $20.9m–$24.1m per track-mile, that is about $13.0m–$15.0m per
  track-km (2002–03 USD, DERIVED), for a guideway designed for 400–500 km/h operation, and $4.25m per
  single guideway mile (1992 USD) for the structure alone in the earlier Volpe estimate.

No study was found that holds alignment, proportion elevated, and station provision constant while
varying only design speed, so the medium-speed/high-speed difference cannot be isolated from the
published figures. Any pakset distinction between the two must be a **model parameter**, named as
such, not a measured value.

### Q6(b). Annual routine guideway maintenance in currency per track-km-year

| Date (money) | Item | Nominal figure | Unit | Stated scope | Grade | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1992 USD | Guideway structures, annual maintenance **materials** | $2,650 per single guideway mile per year ≈ $1,647 per guideway-km per year (DERIVED) | per single-guideway-mile-year | Materials only, derived from a capital-cost factor: 10% of the component renewed over an 80-year service life, 50% material content, giving a factor of 0.000625 | ENGINEERING ESTIMATE | Volpe/Parsons Brinckerhoff, March 1992 — https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/17219/Maglev%20Cost%20Estimation-%20Annual%20Operating%20%26%20Maintenance%20Cost%20Elements.pdf |
| 1992 USD | Systemwide electrical, annual maintenance materials | $15,500 per single guideway mile per year ≈ $9,632 per guideway-km per year (DERIVED) | per single-guideway-mile-year | Materials only; 25% renewed over 35-year life, 75% material content, factor 0.00536 | ENGINEERING ESTIMATE | as above |
| 1992 USD | Switches, annual maintenance materials | $9,500 each per year | per switch-year | Materials only | ENGINEERING ESTIMATE | as above |
| 1992 | Guideway inspection and maintenance labour | 200 labour-hours per guideway-mile per year, plus 8% for foremen ≈ 124 hours per guideway-km per year (DERIVED) | per guideway-mile-year | Labour only, at $30,000 base salary for crew and $35,000 for foremen | ENGINEERING ESTIMATE | as above |
| 2009 prices | Transrapid, infrastructure maintenance | €12,300 per track-km per year | per track-km-year | "regular maintenance" of infrastructure | PUBLISHED RATE (secondary compilation of Transrapid data) | Almujibah and Preston 2018, Table 6 — https://journals.eco-vector.com/transsyst/article/view/10758 |

**Answer to the question asked.** Yes, a currency-per-track-km-year figure exists, and it is not
expressed as a percentage of capital: the Volpe 1992 study gives guideway structure maintenance
materials at $2,650 per single guideway mile per year and 200 labour-hours per guideway mile per year,
and the Almujibah and Preston compilation gives €12,300 per track-km per year for Transrapid
infrastructure maintenance at 2009 prices. The Volpe figure is explicitly built from a capital-cost
factor, so although it is denominated in currency per length per year it is *derived from capital*
and is not a measured operational cost. No measured, in-service maglev guideway maintenance account
was located for any operator, British or foreign. Treat all three as engineering estimates.

---

## Cross-cutting findings for the pakset

1. **The 1906-to-1927 jump from £1,072/km to £15,765/km is a scope artefact, not a price movement.**
   The 1906 figure in the pakset is a surface-only rate; the 1927 figure, if it came from a
   2011 whole-road rate, is a whole-construction rate including earthworks and all pavement layers.
   A like-for-like 1908 whole-road dry macadam rate is about £1,058/km at 6.7 m width (DERIVED from
   2s 6d–2s 9d/sq yd), and a like-for-like interwar concrete whole-road rate is about 10s/sq yd
   (1928 outturn). Compare whole-road to whole-road, or surface to surface, never one to the other.

2. **Capital cost is not flat across 130–280 mm of asphalt.** From Spon's rates, bound-layer cost
   rises by about £27–£33 per m² between 130 mm and 280 mm of asphalt, roughly 45–60% (DERIVED).

3. **The real concrete road capital rate is about 1.9× the flexible bound layers per m²** for CRCP at
   200 mm (£116.41/m²) against 285 mm asphalt base plus 40 mm surface (£62.06/m²), with
   roller-compacted concrete at 200 mm (£31.03/m²) cheaper than either.

4. **A motorway tile of one two-lane carriageway about 7.3 m wide corresponds to the "per 2-lane
   carriageway-km" row**, not to a whole dual-carriageway per-mile figure. For June 1980 money, that
   is about £818,000 per 2-lane carriageway-km for a dual two-lane motorway and about £690,000 per
   2-lane carriageway-km within a dual three-lane motorway (DERIVED). For 1960 M1 money, about
   £245,000 per 2-lane carriageway-km (DERIVED).

5. **Grass runways cost less per m² to maintain than surfaced ones.** The measured US Army figure is
   $1.05/sq yd/year for unpaved, against $3.76/sq yd/year for a surfaced runway in FY2025 dollars and
   $1.92/sq yd/year for pavement maintenance and repair alone in 2019 dollars. A model that ranks
   grass above asphalt and concrete per m² is contradicted by this evidence.

6. **Improved pre-MacAdam roads did cost more to maintain than MacAdam roads.** McAdam states in
   1823 that the badly formed roads cost more per mile for annual repair than the whole first cost of
   a correctly formed road at the same width (£88 per mile at 6 yards). Tredgold's independent 1825
   average of £100 per mile-year for repairs on a well-made turnpike, and £200 including management,
   is consistent.

7. **Concrete and asphalt have different routine-maintenance *kinds*, not only different amounts.**
   Concrete pays for joint sealing (50% of joints every 20 years) and bay replacement; asphalt pays
   for crack sealing (2% every 20 years) and patching (1% every 20 years), and then resurfacing at
   years 12, 24, 36 and 48. A single scalar "asphalt maintenance" and "concrete maintenance" pair
   cannot represent both the frequency and the type difference.

8. **Nothing in this research supports a routine-maintenance value expressed as a share of capital.**
   Every measured routine figure found here is an absolute rate per unit (per m², per mile, per
   lane-km, per track-km) or per object (per lift, per switch), not a percentage of construction cost.

---

## What was searched and not found (UNAVAILABLE register)

| Question | Item sought | Searches run |
| --- | --- | --- |
| Q1(a) | British price for new tarred macadam including stone base, 1900–1930 | "Ministry of Transport annual report 1926 road construction costs"; "Roads and Road Construction journal 1925 cost per mile"; 1908 Royal Sanitary Institute discussion (prices dry macadam and sett paving, not tar macadam) |
| Q1(c) | A British source giving *whole-pavement* cost per m² by nominal thickness for 130/165/175/210/230/260/280/350 mm | "asphalt pavement construction cost per square metre UK 2020"; "Spon's civil engineering highway works price book asphalt surfacing rate per square metre"; AECOM/Spon's layer rates found instead |
| Q1(d) | Modern (1990–2024) motorway pavement-box cost per 2-lane carriageway-km | "motorway cost per mile 1958 Preston bypass M1 1959"; "motorway construction cost per mile 1970s Britain M6 M25" |
| Q2(b) | British routine-maintenance-only cost per carriageway-km-year by road class | "UK highway routine maintenance cost per km per year county council asset management plan"; "Asphalt Industry Alliance ALARM survey annual carriageway maintenance budget per km"; "highway maintenance revenue budget cost per kilometre of road county council report"; "Hertfordshire highway maintenance budget per km carriageway routine reactive" |
| Q2(c) | Currency per km-year for concrete, HRA and SMA routine maintenance | "road pavement whole life cost concrete versus asphalt UK per square metre construction maintenance TRL"; AECOM whole-life cost (frequencies only) |
| Q3(a) | Modern UK airfield runway/taxiway construction cost per m² and VOA rating data | "UK airport runway resurfacing cost per square metre asphalt overlay contract million"; "airfield runway construction cost per square yard 1930s Britain" |
| Q4(a) | Street-running track plus bed plus paving only, measured, excluding stations, OLE, depots, vehicles, utilities | "Manchester Metrolink cost per kilometre construction street running track"; "Edinburgh Trams cost per km track construction outturn"; "Croydon Tramlink cost per kilometre construction 2000"; "Nottingham Express Transit phase one cost per km". TfL FOI 1896-2223 states TfL does not hold a per-km installation cost because the tramway was built by Tramlink Croydon Ltd |
| Q4(b) | Modern UK light-rail permanent-way routine maintenance per track-km-year | "tramway track maintenance cost per mile per year Glasgow Corporation tramways accounts permanent way" |
| Q5(a) | Canal construction cost by size class, and by lining type | "Leeds Liverpool Canal annual repairs maintenance expenditure per mile 1900"; "canal restoration cost per mile UK narrow canal dredging puddle lining"; Grand Junction and Oxford Canal accounts |
| Q5(b) | Canal routine maintenance per km-year by size class; ship canal maintenance of waterway, banks, dredging and locks | "British Waterways annual report maintenance expenditure per mile canal 1980 1990"; "Manchester Ship Canal annual maintenance cost dredging locks per annum"; "Gloucester and Sharpness Canal annual maintenance cost"; "canal company per mile annual repairs maintenance 1830 1840" |
| Q6(b) | Measured in-service maglev guideway maintenance account | "maglev guideway capital cost per kilometre study FRA Volpe 2005"; "Transrapid guideway cost per kilometre concrete beam maglev"; operator accounts not located |

---

## Source register

| # | Source | Author / publisher | Date | URL |
| --- | --- | --- | --- | --- |
| 1 | *Remarks on the Present System of Road Making*, 7th ed., with the 1823 Select Committee report and evidence | John Loudon McAdam | 1823 | https://www.gutenberg.org/files/65022/65022-h/65022-h.htm |
| 2 | *A Practical Treatise on Rail-Roads and Carriages*, ch. VIII | Thomas Tredgold | 1825 | https://www.e-rara.ch/download/pdf/12456758.pdf |
| 3 | Motion for a Select Committee on the Highways and Turnpikes | Hansard, HC Deb 17 Feb 1819 vol 39 cc455-7 | 1819 | https://api.parliament.uk/historic-hansard/commons/1819/feb/17/motion-for-a-select-committee-on-the |
| 4 | Discussion on "Present-Day Road Requirements in Town and Country" | A. Brown and E. Purnell Hooley, *J. Royal Sanitary Institute* | 1908 | https://doi.org/10.1177/146642400802900302 |
| 5 | Discussion on "Construction and Wear of Roads" | *Minutes of Proceedings ICE* | 1909 | https://doi.org/10.1680/imotp.1909.17715 (paywalled; provisional) |
| 6 | Arterial Roads (schedule of schemes and costs) | Hansard, HC Deb 29 May 1922 vol 154 cc1689-93 | 1922 | https://api.parliament.uk/historic-hansard/commons/1922/may/29/arterial-roads |
| 7 | Maybury memorandum on the proposed London–Birmingham–Manchester–Liverpool motorway, file MT 39/41, transcribed | Ministry of Transport, via the Roads.org.uk ArchiveWiki | 1923 (transcription undated) | https://archive.roads.org.uk/index.php?title=National_Archives_2003-04-22 |
| 8 | Great West Road | Hansard, HC Deb 7 July 1925 vol 186 c250W | 1925 | https://api.parliament.uk/historic-hansard/written_answers/1925/jul/07/great-west-road |
| 9 | Concrete Road from Thurnscoe to Great Houghton | *Mexborough and Swinton Times*, 27 Jan 1928, via Thurnscoe local history | 1928 | https://thurnscoe.dearnevalleyhistory.org.uk/article/concrete-road-from-thurnscoe-to-great-houghton/ |
| 10 | Bath Road, Wiltshire (Reconstruction) | Hansard, HC Deb 19 June 1930 vol 240 cc590-2W | 1930 | https://api.parliament.uk/historic-hansard/written-answers/1930/jun/19/bath-road-wiltshire-reconstruction |
| 11 | "A Summary of Concrete-road Experience" | *The Commercial Motor*, p. 53 | 19 Jan 1932 | https://archive.commercialmotor.com/article/19th-january-1932/53/a-summary-of-concrete-road-experience |
| 12 | Discussion on "The Construction of Aerodromes" | *Minutes of Proceedings ICE* | 1933 | https://doi.org/10.1680/imotp.1933.15318 (paywalled; provisional) |
| 13 | Discussion on "The Development of Gatwick Airport" | *Proceedings ICE* | 1960 | https://doi.org/10.1680/iicep.1960.11784 |
| 14 | London–Yorkshire Motorway (cost per mile) | Hansard, HC Deb 3 Feb 1960 vol 616 cc984-5 | 1960 | https://api.parliament.uk/historic-hansard/commons/1960/feb/03/london-yorkshire-motorway |
| 15 | Trunk Roads and Motorways (section costs) | Hansard, HC Deb 28 July 1967 vol 751 cc305-11W | 1967 | https://api.parliament.uk/historic-hansard/written-answers/1967/jul/28/trunk-roads-and-motorways |
| 16 | Motorways (Cost) | Hansard, HC Deb 23 June 1976 vol 913 cc515-6W | 1976 | https://api.parliament.uk/historic-hansard/written-answers/1976/jun/23/motorways-cost |
| 17 | Road Construction Costs | Hansard, HC Deb 8 Aug 1980 vol 990 c491W | 1980 | https://api.parliament.uk/historic-hansard/written-answers/1980/aug/08/road-construction-costs |
| 18 | Road Maintenance (motorway cost per mile by age) | Hansard, HC Deb 21 May 1984 vol 60 c340W | 1984 | https://api.parliament.uk/historic-hansard/written-answers/1984/may/21/road-maintenance |
| 19 | M6 (Maintenance) | Hansard, HC Deb 25 Nov 1987 vol 123 cc188-9W | 1987 | https://api.parliament.uk/historic-hansard/written-answers/1987/nov/25/m6-maintenance |
| 20 | Discussion on "Street Tramways" | *Minutes of Proceedings ICE* | 1877 | https://doi.org/10.1680/imotp.1877.22319 |
| 21 | *Accrington on Rails: The Tramways*, p. 64 (quoting J. Pogson, Huddersfield Corporation Tramways, and the Blackburn agreement) | Robert Kenyon | undated | https://user-29310172.cld.bz/Accrington-on-Rails-The-Tramways-A-Complete-History-Robert-Kenyon/64/ |
| 22 | "Plymouth's Municipal Passenger Transport" | *The Commercial Motor*, p. 24 | 16 Oct 1928 | https://archive.commercialmotor.com/article/16th-october-1928/25/plymouths-municipal-passenger-transport |
| 23 | *The Grand Junction Canal, a Highway Laid with Water*, ch. 7 and ch. 13 | Tring Local History Museum | undated | https://tringhistory.tringlocalhistorymuseum.org.uk/Canal/c_chapter_07.htm and .../c_chapter_13.htm |
| 24 | "Manchester Ship Canal", *Encyclopaedia Britannica*, 11th ed. | E. Leader Williams | 1911 | https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Manchester_Ship_Canal |
| 25 | "The Manchester Ship Canal", *Scientific American* | Scientific American | 10 Mar 1894 | https://doi.org/10.1038/scientificamerican03101894-145 |
| 26 | *British Canals* | Gutenberg e-text | undated | https://www.gutenberg.org/files/47435/47435-h/47435-h.htm |
| 27 | Light rail scheme capital costs, written evidence | House of Commons Transport Committee, 2004-05 session | 2005 | https://publications.parliament.uk/pa/cm200405/cmselect/cmtran/378/378we64.htm |
| 28 | *Green light for light rail* | Department for Transport | Sept 2011 | https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/3618/green-light-for-light-rail.pdf |
| 29 | *Making Tracks – Light Rail in England and France* | B. Hylén and T. Pharoah, VTI meddelande 926A | 2002 | https://www.diva-portal.org/smash/get/diva2:673707/FULLTEXT01.pdf |
| 30 | TIG/m embedded track unit cost, quoted | Bristol & Bath Area Trams Association | 16 Sept 2023 | https://bathtrams.uk/10-modern-vlr-very-light-rail-track-costs-around-5-10m-km/ |
| 31 | *Economic appraisal for investing in local highways maintenance: Evidence Review* | Department for Transport / AtkinsRéalis | Nov 2024 | https://assets.publishing.service.gov.uk/media/67696f33e6ff7c8a1fde9d3f/dft-economic-appraisal-for-investing-in-local-highways-maintenance.pdf |
| 32 | *Pavement Whole Life Cost* (Spon's unit rates) | AECOM, for MHA+ | 30 Nov 2021 | https://www.mhaplus.org.uk/wp-content/uploads/filebase/asset_standards_and_commodities/aecom_-_concrete_roads_content/AECOM-Pavement-Whole-Life-Cost-Session-3-ppt.pdf |
| 33 | Highway Works Cost Schedule | Surrey County Council | undated | https://mycouncil.surreycc.gov.uk/documents/s51054/Annex%202%20Highway%20Works%20Cost%20Schedule.pdf |
| 34 | Highway Asset Management Policy and Strategy, Appendix 3 | Brighton & Hove City Council | undated | https://democracy.brighton-hove.gov.uk/documents/s102801/Enc.%203%20for%20Highway%20Asset%20Management%20Policy%20and%20Strategy.pdf |
| 35 | Annual Assessment of National Highways, Annex C | Office of Rail and Road | 2023 | https://www.orr.gov.uk/monitoring-and-regulation/roads-monitoring/annual-assessment-national-highways/2023/annex-c |
| 36 | Performance Monitoring Statements, year end 2023-24 | National Highways | 2024 | https://nationalhighways.co.uk/media/hymao3xw/20240719-national-highways-performance-monitoring-statements-year-end-2023-24.pdf |
| 37 | Annual Regional Benchmarking Report 2023-2024 (lane lengths) | National Highways | 2024 | https://nationalhighways.co.uk/media/hslebq5b/annual-regional-benchmarking-report-2023-2024-final.pdf |
| 38 | Benchmarking National Highways: road surface condition | Office of Rail and Road | Oct 2023 | https://www.orr.gov.uk/sites/default/files/2023-10/benchmarking-national-highways-road-surface-condition-2023_0.pdf |
| 39 | *Nine Thousand Miles of Concrete* | P. Francis, R. Flagg, G. Crisp, Historic England | Jan 2016 | https://historicengland.org.uk/research/results/reports/7018/NineThousandMilesofConcrete_AReviewofSecondWorldWarTemporaryAirfieldsinEngland |
| 40 | *2025 Sustainment Unit Cost Documentation*, UFC 3-701-01 | US Department of Defense | 2024-25 | https://legacy.wbdg.org/FFC/DOD/UFC/ufc_3_701_01_fy25_suc_documentation.pdf |
| 41 | *Cost-Effective Analysis using Life Cycle Cost Analyses* (quoting AAPTP report 06-06) | G. L. Mitchell, Iowa State University | 2023 | https://www.intrans.iastate.edu/wp-content/uploads/sites/7/2023/05/03-Cost-Effectvie-Analysis-using-Life-Cycle-Cost-Analyses.pdf |
| 42 | *Maglev Cost Estimation: Annual Operating & Maintenance Cost Elements* | Volpe Center / Parsons Brinckerhoff | March 1992 | https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/17219/Maglev%20Cost%20Estimation-%20Annual%20Operating%20%26%20Maintenance%20Cost%20Elements.pdf |
| 43 | *Report to Congress: Costs and Benefits of Magnetic Levitation* | Federal Railroad Administration | Sept 2005 | https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/1176/maglev-sep05.pdf |
| 44 | *The First Urban Maglev Transport Application in Japan* | S. Ishimoto and M. Kato, Aichi Rapid Transit | 2004 | http://www.maglev.ir/eng/documents/papers/conferences/maglev2004/topic2/IMT_CP_M2004_T2_5.pdf |
| 45 | "The total social costs of constructing and operating a maglev line" | H. Almujibah and J. Preston, *Transportation Systems and Technology* 4(3) | 2018 | https://journals.eco-vector.com/transsyst/article/view/10758 |
| 46 | "Changsha maglev starts trial running" | *Railway Gazette International* | 30 Dec 2015 | https://www.railwaygazette.com/urban/2015/12/30/changsha-maglev-starts-trial-running/ |
| 47 | "China's first home-grown maglev in operation" | Xinhua / People's Daily Online | 6 May 2016 | https://en.people.cn/n3/2016/0506/c202936-9054322.html |
| 48 | Annual Report & Accounts 2025/2026 | Canal & River Trust | 2026 | https://canalrivertrust.org.uk/media/document/i4G0k-le3LCjSDd_lCnPnA/t_QJHOq1buVGyrKls7ZA8AMhX44noZpfH6hCW1VMKvg/aHR0cHM6Ly9jcnRwcm9kY21zdWtzMDEuYmxvYi5jb3JlLndpbmRvd3MubmV0L2RvY3VtZW50Lw/01a0e7f2-7f73-7497-b06e-f4c1d1332131.pdf |
| 49 | M50 Ross Spur Motorway | CIHT Motorway Archive | undated | https://ukmotorwayarchive.ciht.org.uk/motorways-by-region/m50/ |
| 50 | M1 motorway (cost per mile, 1964 answer) | Edgepedia | undated | https://www.edgepedia.org/m1-motorway |
