---
status: draft
verified: New ex-15 working tree, 2026-12-07
---
# Research report R1 — Maglev guideway lifespans and renewal; British subsea and dry tunnel upkeep

Prepared for the Simutrans-Extended pak128.Britain-Ex balancing work. This is a research
report only: it proposes no `.dat` value and changes no file under `New/`.

Every monetary figure below is quoted in the nominal money of the year or price base stated
by the source (GBP, EUR, USD, JPY, CNY or DM). Nothing is deflated, indexed or converted.

## 0. Method and grades

Each row carries a grade:

| Grade | Meaning in this report |
| --- | --- |
| `MEASURED` | A metered or audited quantity published by the operator or a statutory body. |
| `PUBLISHED RATE` | A rate, budget line or allocation published by an authority, operator or manufacturer, not independently audited here. |
| `ENGINEERING ESTIMATE` | A figure calculated by a study, consultant or engineer, with its method stated. |
| `DERIVED` | Arithmetic performed by me on figures in this report; the operands are named. |
| `UNAVAILABLE` | Searched for and not found in a readable primary source. |

A search-result snippet was never accepted as evidence. Every figure below was read on the
fetched page or PDF named in the Source column. Where a PDF's text layer was damaged, the
affected rows say so or are omitted.

Two rules governed Part A and Part B alike:

1. No percentage of capital is offered as a maintenance rate. Where a source states one
   (Vieregg, section A4), it is reported as that source's method and explicitly marked as
   failing the pakset rule in `New/ai/maintenance-not-a-share-of-capital.md`.
2. Renewal (replacement of a component at end of life) and routine maintenance (inspection,
   adjustment, cleaning, minor repair) are kept in separate columns throughout, because the
   engine treats them differently: `way_only_cost` for elevated guideway renewal, and
   `maintenance` for tunnel bore upkeep.

## 0.1 Terms used

| Term | Definition as used here |
| --- | --- |
| Guideway | The elevated or at-grade structure the maglev vehicle runs on: girder or beam, piers, and the equipment fixed to the girder. |
| Girder / beam | The longitudinal structural member carrying the vehicle; in Transrapid practice a steel or concrete hollow box 6–62 m long. |
| Pier / substructure | The column and foundation supporting the girder. In the engine these are excluded from `way_only_cost`. |
| Long stator | A linear motor whose stator (the stationary part that produces the travelling magnetic field) is built into the guideway along its whole length rather than into the vehicle. |
| Stator pack | One laminated iron core segment of a long stator, bolted to the guideway. |
| Stator winding cable | The three-phase cable laid through the stator packs, carrying the propulsion current. |
| Glide strip / glide plate | The non-magnetic sliding surface on the guideway that the vehicle's skids rest on when it is not levitating. |
| Head house | A surface building over a tunnel shaft containing ventilation plant and cable terminations (National Grid usage). |
| Lifecycle scheme | A contracted renewal or replacement of an asset at end of life, as distinct from routine inspection and repair (Dartford accounts usage). |
| `way_only_cost` | Engine field: the capital cost of a way tile's own structure, excluding the piers or substructure, and the base for elevated-way renewal charging. |
| `monthly_base_wear` | Engine field: the time-based wear increment applied to a way tile each month, independent of traffic. |
| `subsea_maintenance` | Engine field: upkeep charged in addition to `maintenance` on underwater tunnel tiles, for pumping, dewatering, watertightness, saline corrosion protection and subsea ventilation. |

---

# PART A — Maglev guideway component lives, wear and renewal

## A1. Component design lives and renewal intervals

| Component | Life or interval | Basis stated by the source | Grade | Source |
| --- | --- | --- | --- | --- |
| Guideway beam substructure (piers, foundations) | 80 years | Assumed equal to road and railway bridge substructures; the study states "Die Nutzungsdauer der Fahrwegträgerunterbauten wurde mit 80 Jahren angesetzt, wie es gleichermaßen auch bei Straßen- oder Eisenbahnbauten üblich ist" | `ENGINEERING ESTIMATE` | Gers, Hübner, Otto, Stiller, *Zur Ressourcenproduktivität von spurgeführten Hochgeschwindigkeitsverkehrssystemen: Ein Vergleich von ICE und Transrapid*, Universität GH Kassel / Wuppertal-Institut, 1997, https://econstor.eu/bitstream/10419/49125/1/242958753.pdf |
| Long-stator winding cable (20 kV, Neoprene-sheathed, Nexans) | 80 years | Manufacturer statement that the cable "eine 80jährige Einsatzdauer garantieren kann" | `PUBLISHED RATE` (manufacturer claim) | DuPont Dow Elastomers / Nexans text, kunststoffFORUM, 2004, https://kunststoffforum.de/information/news_archiv_das-herzstueck-des-maglev-transrapid-systems:-fuehrschiene,-stator-und-das-mit-neoprene-ummantelte-kabel-fuer-die-motorwicklung_2503 |
| Concrete guideway girder (Transrapid, elevated and at-grade) | No finite life stated; the operator position is that running causes no wear | ThyssenKrupp Transrapid technical catalogue: "der Fahrbetrieb verursacht weder Dejustage noch Verschleiß der Fahrwegstruktur, der Fahrwegausrüstung oder des Oberflächenschutzes" | `PUBLISHED RATE` (manufacturer claim) | *Hochtechnologie für den „Flug in Höhe 0"*, Transrapid catalogue, http://userpage.fu-berlin.de/~cbuehler/transrapid/ext_img/Transrapid_Katalog.pdf |
| Guideway inspection regime | Inspection from a maintenance vehicle running on the guideway, with measuring systems for change in guideway equipment | Same catalogue, section "Instandhaltung"; maintenance reduced to "die konventionellen Bauwerke und Schäden die durch äußere nicht planbare Einflüsse entstehen" | `PUBLISHED RATE` (qualitative) | as above |
| Superconducting maglev: ground coils (地上コイル) | 35 years | JR Central equipment-renewal calculation, replacement at the "技術開発目標" (technical development target) | `PUBLISHED RATE` | JR Central, *中央新幹線の維持運営費、設備更新費、輸送需要量について*, 21 July 2009, https://company.jr-central.co.jp/chuoshinkansen/procedure/_pdf/08.pdf |
| Superconducting maglev: cables (ケーブル) | 40 years | Same document, replacement by 法定耐用年数 (statutory useful life) | `PUBLISHED RATE` | as above |
| Superconducting maglev: switchgear (開閉器) | 12 years | Same document | `PUBLISHED RATE` | as above |
| Superconducting maglev: substation converters (変電設備・変換器等) | 15 years | Same document | `PUBLISHED RATE` | as above |
| Superconducting maglev: control and distribution equipment (指令設備・配電機器) | 17 years | Same document | `PUBLISHED RATE` | as above |
| Superconducting maglev: tunnels, viaducts, bridges | Not replaced within 50 years | The document states these basic civil structures are assumed not to be replaced within the 50-year renewal calculation, and are therefore excluded from 設備更新費 | `PUBLISHED RATE` | as above |
| Linear-motor stator packs (Transrapid long stator): **iron core and pack fastening** | **No published life found** | 2006 assessment concerns a new fastening design with "warm redundancy" and over-dimensioning instead of redundant fasteners; it sets test and acceptance criteria, not a life | `UNAVAILABLE` for a life figure | Steinert & Bohlscheid, *Transrapid Guideway: Safety Assessment on a New Design of Long Stator Pack Fastening*, Maglev 2006, https://maglev.ir/eng/documents/papers/conferences/maglev2006/topic6/IMT_CP_M2006_T6_3.pdf |
| Guideway expansion joints, elastomeric bearings, glide/guide strips | **No published life found for guideway elements** | The only published 5–10-year figure found is for *vehicle* rubber bearings in secondary suspension ("exchange of minor wearing parts like rubber bearings" after five to ten years), which is not a guideway component | `UNAVAILABLE` (guideway); vehicle figure `PUBLISHED RATE` | Rampelmann & Köhler, *Service experiences Maglev vehicles Shanghai*, Transportation Systems and Technology 4(3), 2018, https://journals.eco-vector.com/transsyst/article/view/10427/en_US |

The JR Central replacement lives are the single most useful published set, because they are
the operator's own planning assumptions for a revenue maglev line and they separate the
electrical plant from the civil structure. Their text layer is partly corrupted; only
intervals whose number and noun were both unambiguous are listed. Two further intervals in
the document (a 19-year item and a 30-year item) could not be matched to a noun reliably and
are therefore not reported.

## A2. Capital breakdown of an elevated or at-grade maglev guideway

### A2.1 Hamburg–Berlin Transrapid costing, price base 1993, DM

The most detailed published split of *elevated support versus girder versus renewable
functional equipment* found. Line length 294 km of double track (292 km open line plus depot
and maintenance roads), 57 guideway switches.

| Cost category | Quantity | Unit cost | Total | Grade | Notes |
| --- | --- | --- | --- | --- | --- |
| Guideway proper (girder, at-grade "bridge on 0.1–2 m piers") | 294 km | DM 21.0m/km | DM 6,174m | `ENGINEERING ESTIMATE` | Includes foundations, excludes track and piers for the elevated sections |
| Elevated support (Aufständerung, average 7 m pier height) | 140 km | DM 5.5m/km | DM 770m | `ENGINEERING ESTIMATE` | Derived by the source from DM 0.78m/km per metre of pier height |
| Marsh/peat foundation surcharge | 60 km | DM 5.0m/km | DM 300m | `ENGINEERING ESTIMATE` | Deep foundation replacement |
| Stator support rail (Tragschiene für Langstator) | whole line | — | DM 616m | `ENGINEERING ESTIMATE` | Magnet-specific item; source adopts the planning company's figure |
| Stator cable winding (Kabelwicklung Langstator) | whole line | — | DM 345m | `ENGINEERING ESTIMATE` | Magnet-specific item |
| Power installations (substations, feeders, HV lines) | 294 km | DM 8.13m/km | DM 2,375m | `ENGINEERING ESTIMATE` | Includes 50% premium for the peak-load profile of the linear motor |
| Operation control technology (comparable to signalling) | 294 km | DM 1.0m/km | DM 282m | `ENGINEERING ESTIMATE` | |
| Guideway switches | 57 | DM 2.0m each | DM 109m | `ENGINEERING ESTIMATE` | 80 m long, 75 km/h turnout speed |

Source: Martin Vieregg, *Wirtschaftlichkeit des Transrapid-Vorhabens Hamburg – Berlin –
Berechnung der Kosten der Transrapid-Verbindung*, http://www.vr-transport.de/transrapid-wirtsch/n004t.html
(fetched in full; tables 3, 4 and 5 read directly).

**Piers as a share of an elevated kilometre** (`DERIVED`): girder DM 21.0m + piers DM 5.5m =
DM 26.5m per elevated route-km, of which the piers are 5.5 / 26.5 = **20.8%**. The girder,
not the substructure, dominates elevated guideway capital at this price base.

**Renewable functional elements as a share of guideway-plus-propulsion capital** (`DERIVED`):
(stator support rail DM 616m + stator cable winding DM 345m) / (guideway and special
structures DM 8,529m + the two items) = 961 / 9,490 = **10.1%**. Power installations and
operation control are separate systems, not guideway.

### A2.2 FRA / Volpe comparison of five US projects and Munich, price bases 2000–2003

| Project | Money year | Route miles | Track miles | % route elevated | Guideway $M | Propulsion, control & comms $M | Power distribution $M | Total capital $M | Guideway $M/route-mile |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baltimore–Washington | 2002 | 39.1 | 78.2 | 32.6% | 1,694.0 | 589.0 | 47.0 | 3,741.0 | 43.29 |
| Full Pittsburgh | 2003 | 54.4 | 88.0 | 100.0% | 1,802.3 | 246.8 | 64.0 | 3,725.3 | 33.15 |
| Pittsburgh IOS | 2003 | 17.6 | 33.7 | 100.0% | 725.4 | 88.8 | 32.0 | 1,550.0 | 41.20 |
| Anaheim–Ontario | 2000 | 31.7 | 63.4 | 81.6% | 1,717.7 | 310.2 | 26.0 | 2,770.6 | 54.23 |
| Las Vegas–Primm | 2000 | 34.8 | 46.3 | 33.9% | 599.5 | 244.9 | 36.5 | 1,286.7 | 17.22 |
| Munich (Transrapid) | 2002 | 22.9 | 45.7 | 34.5% | 951.7 | 358.4 | 34.6 | 1,977.5 | 41.68 |

Grade `ENGINEERING ESTIMATE` (project feasibility estimates, 10–30% contingency included).
Source: Kupferman, Yachmetz, Harding & Mauri (FRA / Volpe), *Comparison of Maglev Projects
Planned for U.S. and Germany Using Transrapid Technology*, annex to the FRA maglev report,
September 2005, https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/1176/maglev-sep05.pdf
(Table A-3 read directly).

Annual operation and maintenance in the same table: Munich $40.17m/yr at a 2015 operating
year, of which energy $11.25m; Baltimore $53.00m/yr at 2020, energy $11.30m (21% of O&M);
total O&M per train-mile $20.92 (Munich) and $29.13 (Baltimore). The table's own comment is
that O&M statistics "because they vary widely, appear to be less useful" than capital
statistics for transfer to other projects.

## A3. In-service refurbishment and renewal evidence

### A3.1 Shanghai Maglev Demonstration Line (commercial service from 2004)

| Observation | Value | Grade | Source |
| --- | --- | --- | --- |
| Post-construction guideway settlement, mean | 16.8 mm | `MEASURED` | Wu Xiangming, *Experience in operation and maintenance of Shanghai Maglev Demonstration Line and further application of maglev in China*, Maglev 2006, http://www.maglev.ir/eng/documents/papers/conferences/maglev2006/topic1/IMT_CP_M2006_T1_1.pdf |
| Post-construction settlement, individual maximum | 65.2 mm | `MEASURED` | as above |
| Points where adjacent-pier settlement differential exceeded 5.5 mm | 23 points, 1.9% of all points | `MEASURED` | as above |
| Correction mechanism | "pre-equipped adjustable bearings can be used very conveniently to adjust the guideway system" | `PUBLISHED RATE` | as above |
| Guideway condition after more than 20 years | Stated to have degraded because the line is built on soft soil, requiring a dedicated guideway maintenance methodology | `PUBLISHED RATE` (qualitative, no figures) | Zeng Guofeng (Tongji University), seminar abstract, Politecnico di Milano DICA, 11 December 2025, https://www.dica.polimi.it/en/evento/guideway-condition-monitoring-assessment-and-maintenance-technology-practices-from-the-shanghai-high-speed-maglev-line/ |
| 2024 guideway beam realignment works | Adjustment of the bearing elevation at **80 guideway beam supports**, 90 calendar days, 2-year warranty; state funding 100% | `PUBLISHED RATE` (procurement notice) | *上海磁浮示范运营线轨道梁调整项目（2024年度）项目招标公告*, 12 June 2024, http://www.chinaiut.com/zhaobiao/101729.html |
| Stator coil replacement, Longyang Road and Pudong Airport stations | Tender issued April 2025 for 定子线圈更换 (stator coil replacement) at both stations | `PUBLISHED RATE` (procurement notice title) | Shanghai Maglev procurement listing, http://shdt.ai8.com.cn/v1/2/ (entries dated 2025-04-03 and 2025-04-18) |
| Other recurring Shanghai maintenance procurements visible in the same listing | High-power inverter chillers and substation/wayside air-conditioning maintenance (2026–2028); substation and lineside UPS maintenance (2026–2028); fire pump and control cabinet replacement at Longyang Road; cable-layer temperature-sensing cable at Pudong Airport | `PUBLISHED RATE` | as above |

The 80-bearing realignment in 2024 is the clearest single data point for the engine: it shows
that the *adjustable bearing* is the renewable/adjustable element that absorbs soft-ground
settlement, and that the work recurs two decades into service rather than being a one-off
construction fix.

### A3.2 Linimo (Aichi Rapid Transit HSST, opened March 2005)

| Observation | Value | Grade | Source |
| --- | --- | --- | --- |
| Operating expenses, whole line, FY2024 actual | ¥1,684m | `PUBLISHED RATE` | Aichi Rapid Transit, *中期経営計画（2026年度～2029年度）*, February 2026, https://www.linimo.jp/news/doc/2026030317000873_0.pdf |
| Operating revenue, FY2024 actual | ¥1,960m | `PUBLISHED RATE` | as above |
| Capital investment plan FY2026–FY2029 | ¥6,055m total (FY2026 ¥690m, FY2027 ¥2,462m, FY2028 ¥1,650m, FY2029 ¥1,252m) | `PUBLISHED RATE` | as above |
| Capital investment reported by the trade press for the same four years | ¥5,188m total (FY2026 ¥1,437m, FY2027 ¥1,958m, FY2028 ¥1,279m, FY2029 ¥514m) | `PUBLISHED RATE` | 建通新聞, 24 September 2025, https://digital.kentsu.co.jp/articles/artcl_rglr/01K5WTR1ZCZV46TVH04FH0RFA8 |
| Named renewal items | ITV/station cameras, passenger information, station control equipment, electronic interlocking, ground ATC, ticket machines and gates, tactile paving; the plan states the first fare rise since opening is needed to fund "老朽化した設備" | `PUBLISHED RATE` | as above |
| Guideway, beam, stator or bearing renewal | **None named** in the 2026–2029 plan | `UNAVAILABLE` | as above |

The Linimo evidence is negative but important: twenty years after opening, the operator's
first major renewal wave is electrical, signalling and station equipment, and the guideway
does not appear in it. The two press and company totals differ (¥5,188m against ¥6,055m);
both are reported rather than reconciled.

## A4. Published maglev guideway-and-infrastructure maintenance rates

| Rate | Money year / price base | Scope | Grade | Source |
| --- | --- | --- | --- | --- |
| €0.15–0.17m per km of **double track per year** for maglev infrastructure maintenance | Not stated in the quotation (book published 2006) | Infrastructure only, double track, whole line; compared with €0.23m/km-yr for an HSL | `PUBLISHED RATE` (quoted from a book I did not read directly) | Schach, Jehle & Naumann, *Transrapid und Rad-Schiene-Hochgeschwindigkeitsbahn – Ein gesamtheitlicher Systemvergleich*, Springer 2006, pp. 296–297, as quoted at https://www.stichtingfrom.nl/201406-presentatie-toekomst-met-magneetzweeftrein/?lang=en |
| Same source: maintenance cost as a share of capital | — | Stated by the quoting page as "about 0.5% of the initial capital investment" | `ENGINEERING ESTIMATE`, and **fails the pakset rule** (a share of capital is not a maintenance measurement) | as above |
| DM 87m/yr for steel components, DM 4m/yr for concrete piers, DM 19m/yr for substations, DM 11m/yr for cables, DM 10m/yr for buildings; total DM 131m/yr for 294 km double track | 1993 DM | Whole-line infrastructure maintenance, derived as a percentage of each component's investment (steel 1.4%, concrete piers 0.5%, substations 1.5%, cables 1.0%, buildings 1.5%) | `ENGINEERING ESTIMATE`, and **fails the pakset rule** | Vieregg, as above, Table 6 |
| `DERIVED` from Vieregg: DM 131m/yr / 294 km = **DM 0.446m per route-km-year, double track** (1993) | 1993 DM | As above | `DERIVED` (from an estimate that itself fails the rule; reported as the literature's order of magnitude, not as a candidate value) | arithmetic on the row above |
| ¥177.0bn/yr (Kiso valley route), ¥181.0bn/yr (Ina valley), ¥162.0bn/yr (Alps route) | As published 2009; price basis not stated | **Whole-system** maintenance and operation for Tokyo–Nagoya, including staff, power, rolling-stock repair and civil upkeep; not guideway-only | `PUBLISHED RATE` | JR Central, 2009, as above |
| ¥67.0bn/yr, ¥68.0bn/yr, ¥58.0bn/yr | As published 2009 | Equipment renewal averaged over 50 years, whole line, excluding civil structures and rolling stock | `PUBLISHED RATE` | as above |
| **€12,300 per track-km-year** (already in corpus from Almujibah & Preston 2018, 2009 prices) | 2009 EUR | Regular maintenance | `PUBLISHED RATE` | Corpus |

**The rates in the literature disagree by roughly an order of magnitude**: €12,300 per
track-km-year (Almujibah & Preston) against roughly €75,000–85,000 per track-km-year
(Schach et al., €0.15–0.17m per double-track km) and roughly €228,000 per route-km-year
(Vieregg, DM 0.446m per double-track km at 1993 prices). The three are not the same quantity:
Almujibah & Preston is described as *regular maintenance*, Schach as *infrastructure
maintenance*, Vieregg as *Instandhaltung der Anlagen* including substations, cables and
buildings. Any one of them applied without its scope would misstate the field.

## A5. What the engine needs and what the evidence supplies

| Engine quantity | Evidence available | Evidence missing |
| --- | --- | --- |
| Elevated maglev `way_only_cost` (renewable superstructure, excluding piers) | The girder is 79.2% of an elevated route-km's girder-plus-pier capital at 1993 German prices (`DERIVED`, A2.1); stator support rail and winding are about 10.1% of guideway-plus-propulsion capital | No source separates the *renewal* cost of the stator packs, glide strips and bearings from first construction cost |
| Elevated maglev `monthly_base_wear` (time-based only, no traffic wear) | Piers 80 years (Kassel 1997); winding cable 80 years (manufacturer); ground coils 35 years, cables 40 years, switchgear 12 years, converters 15 years, control gear 17 years (JR Central, superconducting system); civil structures assumed to outlive 50 years | A published life for Transrapid stator packs, glide/guide rails, expansion joints or guideway bearings |
| Evidence that renewal is genuinely time-based | Transrapid operator position that running causes no wear or misalignment of the guideway structure or equipment | Any measured wear rate, which by that same position does not exist |

The honest position for the pakset is therefore: the guideway structure is a long-life
element (order 80 years for the substructure, effectively unbounded for the girder in the
sources' framing), while the *electrical* plant on it has finite lives of 12–40 years, and the
adjustable bearings are the recurring intervention (Shanghai, 80 bearings in 2024). A single
`monthly_base_wear` for the whole elevated guideway cannot represent both; if the engine has
one field, the value must be stated in the knowledge base as representing the electrical plant
and bearings, not the concrete.

---

# PART B — British subsea and dry tunnel upkeep

## B1. Subsea and under-river road tunnels

### B1.1 Mersey Tunnels (Queensway and Kingsway), Merseytravel for the Liverpool City Region Combined Authority

| Figure | Value | Money year | Scope | Grade | Source |
| --- | --- | --- | --- | --- | --- |
| Mersey Tunnels outturn, cash budget basis | £15.885m (revised budget £18.942m; variance £3.057m) | 2023/24 | Whole tunnel undertaking: employees, premises, transport, supplies, toll collection, police | `MEASURED` | Merseytravel Statement of Accounts 2023/24, narrative revenue table, https://liverpoolcityregion-ca.moderngov.co.uk/documents/s77475/Appendix%202%20-%20Merseytravel%202023-24%20Statement%20of%20Accounts.pdf |
| Mersey Tunnels gross expenditure and income, accounting basis | gross £20.135m, income £20.135m, net nil (comparative year £20.149m / £19.433m / £0.715m) | 2023/24 | Whole undertaking, CIES basis including depreciation and corporate recharges | `MEASURED` | same document, Comprehensive Income and Expenditure Statement |
| Budget by subjective heading: employees £6.580m; premises £3.270m; transport £0.121m; supplies and services £1.226m; income −£0.029m; total £18.669m | as stated | 2024/25 budget | Whole undertaking. The extracted table's column alignment was damaged; the total exceeds the visible lines because debt servicing is carried within the tunnels total (the report says at 5.6 that "the debt servicing element of Tunnels expenditure" is treated separately from the operating grant) | `PUBLISHED RATE` | Merseytravel Budget 2024/25 report to the LCR Transport Committee, 1 February 2024, Appendix 1, https://liverpoolcityregion-ca.moderngov.co.uk/documents/s71360/Merseytravel%20Budget%20202425.pdf |
| Ventilation station repairs, eight stations | £16.5m (2027/28 £8.0m, 2028/29 £3.5m, 2029/30 £3.0m, 2030/31 £2.0m) | 2026 money as allocated | Capital renewal of ventilation plant across the Mersey Tunnels estate | `PUBLISHED RATE` | LCRCA, *Transport for City Regions Programme Update*, 17 July 2026, para 3.21 and Table 2, https://liverpoolcityregion-ca.moderngov.co.uk/mgConvert2PDF.aspx?ID=85314 |
| Critical electrical infrastructure improvements (security of supply, generators, UPS, obsolete switchgear) | £8.5m | 2026 money as allocated | Capital renewal, both tunnels | `PUBLISHED RATE` | as above |
| Total non-highways maintenance allocation for the Mersey Tunnels estate | £25m | 2026 money as allocated | Ventilation plus electrical, 2027/28–2031/32 | `PUBLISHED RATE` | as above |
| 2021/22 capital programme, tunnels total | £7.480m, comprising (inter alia) replacement of the main water discharge pipework that prevents the Kingsway Tunnel from flooding £2.000m; Kingsway concrete repairs and painting £0.450m and £0.500m; Queensway ventilation infrastructure repairs £0.500m, £0.100m, £0.200m, £0.450m; Queensway ventilation fan control replacement £0.120m; Kingsway ventilation enhancements £0.300m; public address renewal £0.485m; critical transformer and switchgear £0.750m | 2021/22 | Capital renewal, itemised by component | `PUBLISHED RATE` | Merseytravel Capital Programme 2021-22, Appendix B, https://liverpoolcityregion-ca.moderngov.co.uk/documents/s51027/Enc.%20B%20for%20Merseytravel%20Budget%20Setting%20Report%20-%20202122.pdf |

Tunnel lengths (Queensway 3.24 km, Kingsway 2.48 km) are as given in the task brief. I did not
verify them against a fetched primary source in this pass, and therefore compute no per-km
rate from them: the £3.270m "premises" line covers administration buildings and toll plazas as
well as the bores, so any division would be an unsupported allocation.

Note the structural fact for the engine: Mersey's own accounts put *ventilation* and
*electrical infrastructure* at the top of the renewal list, and *floodwater discharge* as a
£2m single item. That is the same set of drivers the engine's `subsea_maintenance` field is
meant to represent, and it is orders of magnitude larger than lining repointing.

### B1.2 Dartford–Thurrock River Crossing (two tunnels plus the Queen Elizabeth II Bridge)

| Figure | Value | Money year | Scope | Grade | Source |
| --- | --- | --- | --- | --- | --- |
| Managing agent (Connect Plus M25) apportioned cost | £42.274m (2023-24 restated £47.069m) | 2024-25 | Operation **and** maintenance of the whole crossing: two tunnels and the bridge. Apportioned from the M25 DBFO service charge by a stated allocation method | `MEASURED` (audited accounts) but `UNAVAILABLE` for a tunnel-only split | Dartford–Thurrock River Crossing Charging Scheme Accounts 2024-2025, HC 1648, https://assets.publishing.service.gov.uk/media/697b77ce2ff8d10a830d5d4e/Dartford-Thurrock_River_Crossing_Charging_Scheme_Accounts_2024-25.pdf |
| of which: operational and management | £26.6m (2023-24 £30.5m) | 2024-25 | Routine structures inspection and maintenance, incident response, other routine, charge collection, depot management, vehicle recovery, lifecycle tunnels | `MEASURED` | as above, Note 3 |
| of which: lifecycle schemes | £13.8m (2023-24 £14.6m) | 2024-25 | Pavements (length-apportioned) and **tunnels, where "the whole amount is related to the Dartford–Thurrock River Crossing"** | `MEASURED` | as above, Notes 1.6.2 and 3 |
| of which: overhead and management | £1.9m (2023-24 £2.0m) | 2024-25 | Head office, energy (metered supplies specific to the crossing), insurance | `MEASURED` | as above |
| Dart Charge service providers (tolling) | £26.583m (2023-24 £24.031m) | 2024-25 | Revenue collection only, excluded from tunnel upkeep | `MEASURED` | as above |

This is the best British separation of *routine* (£26.6m) from *lifecycle/renewal* (£13.8m)
found for a subsea road tunnel, but it cannot be reduced to a tunnel figure: the crossing
includes the bridge, and the accounts say outright that "there is no separate identification
of costs specifically attributable to the Dartford–Thurrock River Crossing" inside the DBFO
payment. Tunnel lengths (2 × 1.43 km) are as given in the task brief and are not used for any
division.

### B1.3 Tyne Tunnels (TT2 Limited, operator for the North East Mayoral Strategic Authority)

| Figure | Value | Money year | Scope | Grade | Source |
| --- | --- | --- | --- | --- | --- |
| Turnover | £28.797m | year to 31 March 2026 | Whole concession: toll revenue | `PUBLISHED RATE` (filed accounts, read through an aggregator) | TT2 Limited (06346957) filed accounts, summarised at https://theaccounts.uk/company/06346957/tt2-limited/; filing history at https://find-and-update.company-information.service.gov.uk/company/06346957/filing-history |
| Operating profit | £10.558m | as above | Whole concession | `PUBLISHED RATE` | as above |
| Employees / wages | 122 / £5.500m | as above | Whole concession | `PUBLISHED RATE` | as above |
| Maintenance and infrastructure spend | **Not disclosed**; the operator describes recent investment in resurfacing, ventilation systems and solar panels without figures | 2026 | — | `UNAVAILABLE` | Chronicle Live, 17 September 2026, https://www.chroniclelive.co.uk/news/north-east-news/record-journeys-through-tyne-tunnels-34632557 |

## B2. Subsea and wet rail tunnels

### B2.1 Channel Tunnel (Getlink / Eurotunnel; concession to 2086)

| Figure | Value | Money year | Scope | Grade | Source |
| --- | --- | --- | --- | --- | --- |
| Eurotunnel segment operating charges | €531m, stated as "+2% compared to 2024" | 2025 EUR | Whole segment: truck and passenger shuttles plus railway network. Includes maintenance, customs services, taxation, energy | `MEASURED` (audited) but `UNAVAILABLE` for tunnel-only | Getlink SE Universal Registration Document 2025, https://www.getlinkgroup.com/content/uploads/2026/03/getlink-se-urd-2025-online_pw_uk.pdf |
| The Channel Tunnel Group Limited: operations, maintenance, subcontracting and spares | £56.834m (2024: £55.524m) | 2025 GBP | The UK concessionaire company's own operating expenses, not the fixed link as a whole | `MEASURED` | The Channel Tunnel Group Limited, annual report and financial statements 2025, https://assets.getlinkgroup.com/assets/content/uploads/2026/11/annual-reports-and-financial-statements-2025-the-channel-tunnel-group.pdf |
| Maintenance regime | "Scheduled weekly maintenance of the Tunnel"; rapid-action cameras inspecting track and catenary weekly; automatic monitoring of tunnel equipment; AI-assisted predictive maintenance being extended to other tunnel equipment | 2025 | Twin rail tunnels | `PUBLISHED RATE` (qualitative) | Getlink URD 2025, section 1.2.4.2 |
| Asset-life statement | The group is "managing the lifecycle of its assets after more than 30 years of operation" and is in "a phase of major investment … to meet the challenges of asset renewal and modernisation" | 2025 | Whole Eurotunnel asset base including rolling stock | `PUBLISHED RATE` | Getlink URD 2025, investment policy |
| Tunnel-only maintenance or renewal expenditure | **Not published** | — | — | `UNAVAILABLE` | — |

The Channel Tunnel therefore supplies a strong qualitative statement (weekly scheduled
maintenance, a renewal phase beginning after about 30 years) but no bore-level money. Its
accounts are not constructed to yield one: the Concessionaires report one segment.

### B2.2 Severn Tunnel (7.01 km, brick lined, Great Spring pumped at Sudbrook)

| Figure | Value | Money year | Scope | Grade | Source |
| --- | --- | --- | --- | --- | --- |
| Sudbrook pumping station refurbishment, completed December 1996 | "over £10 million", three years | 1996 GBP | Renewal of 14 pumps in five shafts, new electrical distribution, replacement of one centrifugal ventilation fan by four axial fans, new lift in a 200 ft shaft, new access tunnel | `PUBLISHED RATE` (operator press release) | Railtrack plc press release, 3 December 1996, archived at https://www.railnews-business.co.uk/rh7/archive/arc_article.php?doc=1996-12-03+RTK-001 |
| Great Spring pumping rate | average 11 million gallons per 24 hours (≈49.9 Ml/day) | 1996 | Continuous dewatering of the bore | `MEASURED` | as above |
| Track renewal, Wales-bound line | £10m; 7 km of track, 16 days, 11,000 sleepers, 22,000 t ballast, 66 rails of 216 m | 2024 GBP | **Track inside the tunnel, not the bore** | `MEASURED` | Network Rail media centre, 19 July 2024, https://www.networkrailmediacentre.co.uk/news/train-services-resume-through-severn-tunnel-as-gbp-10m-track-renewal-is-completed-on-time |
| Track life in the tunnel | About 10 years, against 25 years elsewhere, because of salt water and minerals | 2024 | Track only | `PUBLISHED RATE` | as above |
| Electrification-related upgrade, six-week closure | £10m | 2016 GBP | Tunnel works to prepare for electric trains | `PUBLISHED RATE` | BBC News, 5 October 2016, https://www.bbc.co.uk/news/uk-wales-south-east-wales-37553620 |
| Annual cost of pumping or bore maintenance | **Not published** | — | — | `UNAVAILABLE` | — |

For the engine this is the single most important British subsea rail datum: the *recurring*
cost driver is continuous pumping of about 50 Ml/day and the *renewal* driver is pump and fan
plant, while the railway track inside has a shortened 10-year life that belongs to the track
object, not the tunnel object.

## B3. Dry, urban, canal and power tunnels

### B3.1 London Underground

| Figure | Value | Money year | Scope | Grade | Source |
| --- | --- | --- | --- | --- | --- |
| Deep tube tunnel length | 350 km (301 route km, 35% of the network) | 2016 | Deep tube running tunnels | `PUBLISHED RATE` | London Underground, *Asset Management Strategy Summary*, June 2016, https://content.tfl.gov.uk/lu-asset-management-strategy.pdf |
| Other civils assets | 16,000 bridges and structures; 500+ km of drainage | 2016 | Civils portfolio | `PUBLISHED RATE` | as above |
| Cost of maintaining and renewing all LU assets | approximately £2.4bn per annum, about 60% of LU's total budget; of asset investment, about 60% on upgrade and renewal and 40% on day-to-day maintenance | 2016 | All assets, all modes of spend | `PUBLISHED RATE` | as above |
| Tunnel-lining-specific maintenance or renewal expenditure | **Not published** | — | — | `UNAVAILABLE` | — |
| Annual funding shortfall, LU track | £66m per year (largest single shortfall, alongside road bridges at £45m) | 2026 | Track, not tunnels | `PUBLISHED RATE` | London Assembly Budget and Performance Committee, *TfL capital renewals and reliability*, October 2026, https://www.london.gov.uk/media/114438/download |

No British source found gives a £/km-year for cast-iron or precast-concrete tube lining
upkeep. The £2.4bn figure cannot be apportioned to tunnels without inventing a share.

### B3.2 Canal & River Trust tunnels

| Figure | Value | Money year | Scope | Grade | Source |
| --- | --- | --- | --- | --- | --- |
| Spend caring for waterways | £39.9m | 2025/26 | All principal assets: reservoirs, aqueducts, locks, bridges, towpaths, culverts, embankments, tunnels | `MEASURED` (audited accounts) but `UNAVAILABLE` for tunnels alone | Canal & River Trust, *Annual Report & Accounts 2025/2026*, https://canalrivertrust.org.uk/media/document/i4G0k-le3LCjSDd_lCnPnA/t_QJHOq1buVGyrKls7ZA8AMhX44noZpfH6hCW1VMKvg/aHR0cHM6Ly9jcnRwcm9kY21zdWtzMDEuYmxvYi5jb3JlLndpbmRvd3MubmV0L2RvY3VtZW50Lw/01a0e7f2-7f73-7497-b06e-f4c1d1332131.pdf |
| Spend on day-to-day operations and customer service | £46.0m | 2025/26 | Whole network | `MEASURED` | as above |
| Winter maintenance projects | 137 projects across 45 canals and rivers, including a detailed inspection of the 3.25-mile Standedge Tunnel and an underwater structural inspection of Ellesmere Tunnel | 2025/26 | Locks, bridges, tunnels, embankments, sluices, culverts, walls | `PUBLISHED RATE` | as above |
| Tunnels in the asset register | 57 | 2025/26 | Principal assets | `PUBLISHED RATE` | as above, asset table |
| Per-tunnel or per-km tunnel maintenance | **Not published** | — | — | `UNAVAILABLE` | — |

### B3.3 National Grid London Power Tunnels (high-voltage cable tunnels)

This is the only British tunnel class found with a published, component-level capital unit
rate. All figures are 2018/19 prices.

| Item | LPT1 | LPT2 | Unit | Grade |
| --- | --- | --- | --- | --- |
| Tunnel and shaft works | £10,200,229.63 | £16,613,395.09 | per km | `PUBLISHED RATE` |
| Head house, ventilation and M&E | £6,448,970.31 | £8,387,748.38 | per head house | `PUBLISHED RATE` |
| Cable works | £2,526,339.73 | £2,883,995.57 | per circuit-km | `PUBLISHED RATE` |
| Land for infrastructure | £20,450,101.55 | £37,001,127.22 | total | `PUBLISHED RATE` |
| Total non-load, with land | £24,196,372.94 | £26,421,801.08 | per km | `PUBLISHED RATE` |
| Head houses / fan sites / TBM drives / circuits / circuit-km | 11 / 6 / 5 / 9 / 64.18 | 7 / 4 / 5 / 6 / 64.48 | count | `PUBLISHED RATE` |
| Tunnel length and diameter | 32 km, 3–4 m | 32.5 km | — | `PUBLISHED RATE` |
| Project cost | not stated in this document | £852m (RIIO-T2 share £645.8m) | — | `PUBLISHED RATE` |

Source: National Grid Electricity Transmission, *Investment Decision pack NGET_A9.19 – London
Power Tunnels Phase 2*, December 2019, https://www.nationalgrid.com/document/332581/download
(Table 16 and section 9.2 read directly); LPT1 length and diameter from the same document,
section 3.

A separate NGET pack gives the RIIO-T1 tunnel portfolio spend: allowance £459.4m, actual
£241.4m, forecast £104.9m, total £346.3m, annual average £43.0m (price base not stated in the
extracted table). Source: *Investment Decision Pack A9.07 – Underground Cables*, December
2019, https://www.nationalgrid.com/document/332571/download.

Tunnel operating, ventilation, inspection or maintenance cost: **`UNAVAILABLE`**. The
investment packs are capital documents; the seven LPT2 head houses and four fan sites exist
"to ventilate the tunnel", which establishes ventilation as a real operating cost but not its
amount.

## B4. What Part B establishes, and what it does not

1. **Routine upkeep and renewal are separately reported only at Dartford** (£26.6m operational
   and management against £13.8m lifecycle, 2024-25). Everywhere else they are merged or
   published only as a capital programme.
2. **The dominant subsea recurring cost is plant, not lining**: Mersey's £16.5m ventilation
   programme and £2.0m floodwater discharge renewal; Severn's 14 pumps and four fans; LPT's
   seven head houses and four fan sites. Lining repointing appears nowhere as a distinct
   published cost.
3. **No British source publishes a bore-only maintenance rate per km-year.** Not Mersey, not
   Dartford, not the Channel Tunnel, not London Underground, not the Canal & River Trust, not
   National Grid. The engine's `maintenance` and `subsea_maintenance` values therefore cannot
   be sourced as a measured rate from these operators; they can only be built from
   component quantities (pumps, fans, lighting, inspection) or left `UNAVAILABLE`.
4. **Tunnel lengths in this report** are as supplied in the task brief for Mersey, Dartford
   and Tyne; no per-km rate is derived from any of them.

---

# Searches that found nothing

Each of these returned no readable measurement in a primary source, or returned only pages
that were not evidence.

1. **Transrapid stator pack, glide plate, guide rail, expansion joint and guideway bearing
   design lives.** German and English queries on "Nutzungsdauer", "Statorpaket",
   "Gleitplatte", "Lebensdauer" returned brochures, an inspection-method paper and a
   fastening-safety assessment, none stating a life in years. The only component life found
   for Transrapid is the 80-year winding cable (manufacturer) and the 80-year substructure
   assumption (Kassel study).
2. **Component-level cost of a Transrapid stator pack replacement, or of glide-strip renewal,
   anywhere in service.** No source found, for Shanghai, Emsland or Linimo.
3. **A Transrapid or Shanghai guideway maintenance cost in CNY, RMB or EUR per km-year.**
   Chinese-language searches returned procurement notices (which give scope and duration but
   no price) and one newspaper interview.
4. **A verified cost of the Shanghai line's coil replacement.** The only figure encountered,
   €90m for one coil replacement and €30m for burnt contacts after three months of trial
   running, is an assertion by an academic critic in a 2008 newspaper interview
   (http://news.sciencenet.cn/htmlnews/20083208123518204028.html). It is not an operator
   disclosure, carries no stated scope, and is therefore **not reported as a figure** in this
   document; it is recorded here only so that the parent session knows it exists and is
   unusable.
5. **British subsea road tunnel maintenance split for Tyne.** TT2 Limited's filed accounts
   were readable only through an aggregator giving turnover, operating profit, employees and
   wages; no maintenance line. The full accounts PDF on Companies House was not retrievable
   in this pass.
6. **Channel Tunnel tunnel-only maintenance or renewal expenditure.** Neither the Getlink URD
   nor the Channel Tunnel Group Limited accounts separate the fixed link from the shuttle
   operation.
7. **Annual cost of Severn Tunnel pumping**, in £/year or kWh/year, for any year after 1996.
   Parliamentary and ORR searches returned route-level structure budgets, not the tunnel.
8. **London Underground tunnel-lining maintenance or renewal expenditure** as a distinct
   figure. TfL, LUL and ORR documents found give whole-asset totals (£2.4bn/yr) and
   track-specific shortfalls (£66m/yr), never tunnels.
9. **Canal & River Trust per-tunnel or per-km tunnel maintenance.** The annual report gives
   whole-waterway care (£39.9m) and a tunnel count (57) but no tunnel line.
10. **National Grid London Power Tunnels annual tunnel maintenance, ventilation or inspection
    cost.** Ofgem and NGET documents found are capital investment packs. No opex figure was
    located.
11. **A British cut-and-cover or sub-waterline tunnel with a separately published
    `subwaterline`-type upkeep figure** (for example a below-water-table box tunnel under a
    watercourse). Not found.
12. **Blackwall, Rotherhithe, Silvertown and Clyde Tunnel operating or maintenance accounts.**
    Searches returned charging-scheme and project pages; no maintenance expenditure was
    readable in a primary document.

---

# Source list

| # | Source | URL | Used for |
| --- | --- | --- | --- |
| 1 | JR Central, 中央新幹線の維持運営費、設備更新費、輸送需要量について, 2009 | https://company.jr-central.co.jp/chuoshinkansen/procedure/_pdf/08.pdf | Component lives, whole-system O&M and renewal cost |
| 2 | Gers et al., Universität GH Kassel / Wuppertal-Institut, 1997 | https://econstor.eu/bitstream/10419/49125/1/242958753.pdf | 80-year guideway substructure life |
| 3 | Vieregg, Transrapid Hamburg–Berlin cost calculation | http://www.vr-transport.de/transrapid-wirtsch/n004t.html | Guideway versus pier capital split; maintenance table |
| 4 | Kupferman et al., FRA / Volpe, 2005 | https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/1176/maglev-sep05.pdf | Capital and O&M by project, per route-mile and track-mile |
| 5 | Wu Xiangming, Maglev 2006 | http://www.maglev.ir/eng/documents/papers/conferences/maglev2006/topic1/IMT_CP_M2006_T1_1.pdf | Shanghai settlement measurements, adjustable bearings |
| 6 | Shanghai Maglev 2024 beam adjustment tender | http://www.chinaiut.com/zhaobiao/101729.html | 80 bearings adjusted, 90 days |
| 7 | Shanghai Maglev procurement listing | http://shdt.ai8.com.cn/v1/2/ | Stator coil replacement tender, other plant maintenance |
| 8 | Politecnico di Milano DICA seminar, 2025 | https://www.dica.polimi.it/en/evento/guideway-condition-monitoring-assessment-and-maintenance-technology-practices-from-the-shanghai-high-speed-maglev-line/ | 20-year guideway degradation, qualitative |
| 9 | Aichi Rapid Transit mid-term plan 2026–2029 | https://www.linimo.jp/news/doc/2026030317000873_0.pdf | Linimo opex, capex, renewal scope |
| 10 | 建通新聞, 24 September 2025 | https://digital.kentsu.co.jp/articles/artcl_rglr/01K5WTR1ZCZV46TVH04FH0RFA8 | Linimo capex by year |
| 11 | Rampelmann & Köhler, 2018 | https://journals.eco-vector.com/transsyst/article/view/10427/en_US | Vehicle rubber bearing life 5–10 years |
| 12 | DuPont Dow / Nexans, kunststoffFORUM 2004 | https://kunststoffforum.de/information/news_archiv_das-herzstueck-des-maglev-transrapid-systems:-fuehrschiene,-stator-und-das-mit-neoprene-ummantelte-kabel-fuer-die-motorwicklung_2503 | 80-year winding cable life, 1,000 km of cable for 30 km line |
| 13 | Transrapid catalogue | http://userpage.fu-berlin.de/~cbuehler/transrapid/ext_img/Transrapid_Katalog.pdf | No-wear operating claim, inspection regime |
| 14 | Schach et al. 2006, quoted | https://www.stichtingfrom.nl/201406-presentatie-toekomst-met-magneetzweeftrein/?lang=en | €0.15–0.17m/km-yr double track |
| 15 | Merseytravel Statement of Accounts 2023/24 | https://liverpoolcityregion-ca.moderngov.co.uk/documents/s77475/Appendix%202%20-%20Merseytravel%202023-24%20Statement%20of%20Accounts.pdf | Tunnels outturn and CIES |
| 16 | Merseytravel Budget 2024/25 | https://liverpoolcityregion-ca.moderngov.co.uk/documents/s71360/Merseytravel%20Budget%20202425.pdf | Subjective budget lines |
| 17 | LCRCA Transport for City Regions update, 2026 | https://liverpoolcityregion-ca.moderngov.co.uk/mgConvert2PDF.aspx?ID=85314 | £25m ventilation and electrical allocation |
| 18 | Merseytravel Capital Programme 2021-22 | https://liverpoolcityregion-ca.moderngov.co.uk/documents/s51027/Enc.%20B%20for%20Merseytravel%20Budget%20Setting%20Report%20-%20202122.pdf | Component-level capital items |
| 19 | Dartford–Thurrock Charging Scheme Accounts 2024-25 | https://assets.publishing.service.gov.uk/media/697b77ce2ff8d10a830d5d4e/Dartford-Thurrock_River_Crossing_Charging_Scheme_Accounts_2024-25.pdf | Operational versus lifecycle split |
| 20 | TT2 Limited filings | https://find-and-update.company-information.service.gov.uk/company/06346957/filing-history and https://theaccounts.uk/company/06346957/tt2-limited/ | Turnover, operating profit, employees |
| 21 | Chronicle Live, 17 September 2026 | https://www.chroniclelive.co.uk/news/north-east-news/record-journeys-through-tyne-tunnels-34632557 | Tyne investment items, no figures |
| 22 | Getlink URD 2025 | https://www.getlinkgroup.com/content/uploads/2026/03/getlink-se-urd-2025-online_pw_uk.pdf | Eurotunnel operating charges, weekly maintenance regime |
| 23 | Channel Tunnel Group Limited accounts 2025 | https://assets.getlinkgroup.com/assets/content/uploads/2026/11/annual-reports-and-financial-statements-2025-the-channel-tunnel-group.pdf | Operations, maintenance, subcontracting and spares |
| 24 | Railtrack press release, 3 December 1996 | https://www.railnews-business.co.uk/rh7/archive/arc_article.php?doc=1996-12-03+RTK-001 | Sudbrook refurbishment, pumping rate |
| 25 | Network Rail, 19 July 2024 | https://www.networkrailmediacentre.co.uk/news/train-services-resume-through-severn-tunnel-as-gbp-10m-track-renewal-is-completed-on-time | Severn track renewal, 10-year track life |
| 26 | BBC News, 5 October 2016 | https://www.bbc.co.uk/news/uk-wales-south-east-wales-37553620 | Severn £10m electrification works |
| 27 | LU Asset Management Strategy, 2016 | https://content.tfl.gov.uk/lu-asset-management-strategy.pdf | 350 km deep tube, £2.4bn/yr all assets |
| 28 | London Assembly, October 2026 | https://www.london.gov.uk/media/114438/download | LU track funding shortfall |
| 29 | Canal & River Trust Annual Report 2025/26 | https://canalrivertrust.org.uk/media/document/i4G0k-le3LCjSDd_lCnPnA/t_QJHOq1buVGyrKls7ZA8AMhX44noZpfH6hCW1VMKvg/aHR0cHM6Ly9jcnRwcm9kY21zdWtzMDEuYmxvYi5jb3JlLndpbmRvd3MubmV0L2RvY3VtZW50Lw/01a0e7f2-7f73-7497-b06e-f4c1d1332131.pdf | Waterway care spend, tunnel count, inspections |
| 30 | NGET LPT2 investment decision pack, 2019 | https://www.nationalgrid.com/document/332581/download | Tunnel unit rates, head houses, fan sites |
| 31 | NGET A9.07 Underground Cables, 2019 | https://www.nationalgrid.com/document/332571/download | RIIO-T1 tunnel portfolio spend |
