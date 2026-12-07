---
status: draft
verified: New ex-15 working tree, 2026-12-07
---
# Research R2 — Overhead-line crossings, wrought-iron beam bridges, concrete bridges and width/gauge differentiation

Status: research report for the orchestrator. **No pakset file has been edited.**
All money is **nominal money of the year stated**, exactly as printed in the source. Nothing has been
deflated, indexed or converted to 1900 GBP or Simucredits.

### Terms used in this report

- **pakset** — the data set of vehicles, ways, bridges, stations and other objects that the
  Simutrans-Extended program loads; here pak128.Britain-Ex. Each object is defined by a `.dat` text
  file and a `.png` image.
- **`PowerBridge`** — the pakset bridge object whose image is a pair of tall steel lattice
  transmission towers with overhead conductors spanning a river, road or railway. It is not a deck
  bridge.
- **`BeamBridge`** — the pakset bridge object whose image is a shallow wrought-iron or early-steel
  beam/plate-girder railway deck on brick abutments.
- **corpus** — the body of sources already researched and held by the pakset project before this
  report; the figures listed in the task brief as "already in our corpus".
- **route-km** — one kilometre of a transmission line measured along the ground, carrying both
  circuits. **circuit-km** — one kilometre of one electrical circuit; a double-circuit route has two
  circuit-km per route-km.
- **commuted cost** — the present value, at a stated discount rate, of a recurring future cost,
  expressed as a single sum at the year of construction. It is not an annual cost.

Grades used: `MEASURED` (a physical dimension or a contract price recorded at the time),
`PUBLISHED RATE` (a unit rate stated by an owner, authority or price book), `ENGINEERING ESTIMATE`
(a costing-study or appraisal figure, not an outturn), `DERIVED` (arithmetic performed here from
graded inputs, with the arithmetic shown), `UNAVAILABLE` (searched, nothing readable found).

---

## Part A — UK overhead transmission line river / road crossings (`PowerBridge`)

### A.1 Physical scale of British crossings (what the object must represent)

| Crossing | Voltage | Tower height | Span | Conductors | Year | Grade | Source |
|---|---|---|---|---|---|---|---|
| Thames, Dagenham ↔ Abbey Wood | 132 kV (Grid) | 487 ft = 148.4 m | 3,060 ft = 932.7 m | 6 conductors, each ≈ 6 tons; 1 earth wire | 1932 | MEASURED | [Power Over the Thames, *Wonders of World Engineering*](https://www.wondersofworldengineering.com/power-over-thames.html) |
| Thames, West Thurrock ↔ Littlebrook | 400 kV, 2 circuits | 190 m | 1,372 m | — | 1961–65 | PUBLISHED RATE | [400 kV Thames Crossing](https://en.wikipedia.org/wiki/400_kV_Thames_Crossing); [Webb Aviation](https://www.webbaviation.co.uk/aerial/picture.php?%2F30304=) |
| Proposed replacement Thames crossing (Grain–Tilbury scheme, rejected option) | 400 kV | ≈ 245 m | ≈ 2 km | twin bundle | 2024 design | PUBLISHED RATE | [NGET (Grain to Tilbury) CPO Statement of Reasons, 2024](https://www.nationalgrid.com/document/356746/download) |

Steelwork masses, which are the physical quantity that drives cost, are recorded for the 1932
Dagenham crossing: **each 148.4 m suspension tower weighed approximately 290 tons**, with 17,000
pieces of steelwork, 35,000 rivets and 7,000 bolts; each anchor tower was 104 ft (31.7 m) high and
weighed 24 tons; the towers were **galvanised "to avoid the necessity of painting"**
([Power Over the Thames](https://www.wondersofworldengineering.com/power-over-thames.html)).
The 1965 Thames towers were fabricated by Horseley Ironworks of Tipton; no steelwork mass is
published for them in any source found.

For scale: the pakset `PowerBridge` depicts a span of up to 625 m. Both measured British estuary
crossings (933 m in 1932, 1,372 m in 1965) are **longer** than the pakset maximum.

### A.2 Capital cost of the overhead line itself (the baseline a crossing is a multiple of)

| Item | Value | Year of money | Scope | Grade | Source |
|---|---|---|---|---|---|
| 400 kV double-circuit overhead line, 3 km route | £4.5m build = **£1.50m/km** | 2011 Q4 | Build only (towers, conductors, foundations, access, 10% management, 10% contingency); flat/gently undulating English land | PUBLISHED RATE | [IET / Parsons Brinckerhoff / CCI, *Electricity Transmission Costing Study*, 2012](https://www.theiet.org/media/9376/electricity-transmission-costing-study.pdf) |
| 400 kV double-circuit overhead line, 75 km route | £134.6m build = **£1.79m/km** | 2011 Q4 | As above | PUBLISHED RATE | same |
| 400 kV double-circuit OHL, "Med" 6,380 MVA | **£3.15m/km** (40 km = £126.0m capital) | 2020/21 | Capital only, England/Wales | PUBLISHED RATE (owner's appraisal cost) | [National Grid Strategic Options Technical Appendix, Table D.12](https://www.nationalgrid.com/document/346096/download) |
| 400 kV double-circuit OHL, "Med" | **£3.64m/km** (£1.82m/km per circuit) | 2020/21 | "Rural/arable land installation with **no major obstacles** (examples of major obstacles would be **Roads, Rivers, Railways**)" | PUBLISHED RATE | [National Grid, *Norwich to Tilbury Strategic Options Backcheck and Review*, June 2023, Table D.2](https://www.nationalgrid.com/document/349281/download) |
| 400 kV double-circuit OHL, "Hi" 6,930 MVA | **£3.98m/km** (£1.99m/km per circuit) | 2020/21 | As above | PUBLISHED RATE | same |
| 400 kV OHL | **£50,000 per mile** = £31,070/km | 1965 | Ministerial statement of cost | PUBLISHED RATE | [Hansard HC Deb 4 Aug 1965 vol 717 cc1711–824](https://api.parliament.uk/historic-hansard/commons/1965/aug/04/electricity) |
| 400 kV underground cable, same statement | £1m per mile = £621,400/km | 1965 | For comparison | PUBLISHED RATE | same |

**Note for the orchestrator:** the corpus holds "£65.8k/mile (400 kV, 1965)". The Hansard statement of
the same year gives **£50,000/mile**. Both cannot be the same quantity. Recorded as an open question
(§E.2), not resolved here.

### A.3 The crossing premium — the measurable answer to the mandate

This is the key finding. The IET/PB costing study, in its overhead-line cost-sensitivity appendix,
states the effect of terrain and crossings on line cost:

> "Terrain: (i) flat arable land, no change in height: base case … **(iv) large river crossing and
> associated structures: +60% to +100% (not including exceptional crossings such as West Thurrock or
> the Severn)** … (v) span utilisation due to difficult terrain each: −10% to +4%"
>
> — [IET/PB/CCI, *Electricity Transmission Costing Study*, Appendix E-6.4](https://www.theiet.org/media/9376/electricity-transmission-costing-study.pdf)

and separately:

> "Additional costs are incurred at crossings of national railways or motorways. Apart from the extra
> cost of the higher towers that may be required, **safety scaffolding for such a crossing could run
> into hundreds of thousands of pounds each**." — same document, E-6.3

Applied to the baseline in §A.2:

| Case | Base | Multiple | Crossing-section capital | Year | Grade |
|---|---|---|---|---|---|
| Large river crossing on a 400 kV double circuit, short route | £1.50m/km | ×1.60 to ×2.00 | **£2.40m–£3.00m/km** | 2011 Q4 | DERIVED (from IET +60%/+100%) |
| Same, long route | £1.79m/km | ×1.60 to ×2.00 | **£2.86m–£3.58m/km** | 2011 Q4 | DERIVED |
| Same, owner's modern cost book | £3.64m/km | ×1.60 to ×2.00 | **£5.82m–£7.28m/km** | 2020/21 | DERIVED |
| Exceptional estuary crossing (West Thurrock, Severn) | — | "not included" in the range above; i.e. **> ×2** | **> £7.28m/km at 2020/21 rates** | 2020/21 | DERIVED, lower bound only |

The same study's sensitivity chart quantifies the whole-route effect of crossing frequency: changing
"significant crossings" from three per 50 km to one per 5 km changes total lifetime cost by roughly
**+4.4% to +7.2%** depending on route length and capacity.

**No British source found states a capital cost for one tall lattice crossing tower, or for one
crossing span, as a standalone figure.** The crossing premium is only ever published as a percentage
adder to a per-km line rate, or as scaffolding cost. This is recorded as `UNAVAILABLE` for the
per-tower figure.

### A.4 Annual maintenance of the line (and why a crossing-specific rate is `UNAVAILABLE`)

| Item | Value | Year of money | Scope | Grade | Source |
|---|---|---|---|---|---|
| 400 kV double-circuit OHL annual maintenance | **£2,660 per route-km per year** (£1,330 per circuit-km per year) | 2020/21 | Routine O&M of the line (inspections, patrols, vegetation, fittings, painting where applicable); excludes substations and losses | PUBLISHED RATE | [National Grid Strategic Options Technical Appendix, Table D.9](https://www.nationalgrid.com/document/346096/download) |
| 400 kV underground cable, same table | £5,644.45 per route-km per year (£2,822.22 per circuit-km) | 2020/21 | As above | PUBLISHED RATE | same |
| 400 kV GIL, same table | £2,687.83 per route-km per year | 2020/21 | As above | PUBLISHED RATE | same |
| OHL lifetime O&M, 75 km route | £4.9m present value (40 years, 6.25% real) | 2011 Q4 | Present value, not annual | PUBLISHED RATE | IET study, §7 |
| 400 kV line, "£650/km-yr" (corpus) | as held | 2015 | — | — | corpus; conflicts with the £2,660 figure above by scope, not necessarily by error |

**Crossing-tower-specific annual maintenance: `UNAVAILABLE`.** The 1932 towers were galvanised
specifically so that they would not need painting, so the usual steel-bridge repainting driver does
not apply. No British source found separates the upkeep of a river-crossing tower from the line rate.
The only defensible statement is that National Grid's per-km rate covers the whole route including
its crossings, and no source applies a multiplier to it for crossings.

### A.5 What this implies for `PowerBridge`

Two independent facts bear on the current £280,000/km:

1. A 400 kV double-circuit overhead line in open country already costs **£1.5m–£4.0m/km** (2011–2021
   money) before any crossing premium. £280,000/km is below even the cheapest published overhead-line
   rate by a factor of about five.
2. A crossing section is **1.6–2.0×** the line rate, and an exceptional estuary crossing more than
   that.

Any replacement value must be stated in a chosen year's money and must be a line rate, not a bridge
rate: the object is a length of overhead line with two tall towers, not a deck.

---

## Part B — Wrought-iron and early-steel plate-girder railway bridges (`BeamBridge`)

### B.1 Price per ton of wrought-iron bridgework (the measured input)

| Item | Value | Year | Scope | Grade | Source |
|---|---|---|---|---|---|
| Wrought-iron bridges, LNWR West Coast Main Line quadrupling, Stafford–Crewe; contract to Darlaston Iron Bridge & Roofing Co., Nov 1872 | **£19 per ton**, fixed and painted | 1872 | Supply and fix of main girders, cross girders, bent plates; ≈1,200 tons; total materials quoted £22,589 | MEASURED (contract price recorded in the 1877 High Court case) | [History of Darlaston — Darlaston Iron Bridge Co.](http://www.historywebsite.co.uk/articles/Darlaston/BridgeCo.htm) |
| Cast-iron bridges, same contract | £9 10s per ton | 1872 | As above | MEASURED | same |
| Wrought-iron girders and bridge tops, **delivered f.o.b. English port** | **£16 10s per ton** | 1868 | Material supplied, not erected | PUBLISHED RATE | [Maynard, *The Viaduct Works Handbook*, E. & F. N. Spon, 1868](https://tekniskkulturarv.dk/book/0ae58308-6caa-4d82-80dd-4688a268fb94/the-viaduct-works-handbook.pdf) |
| **Erecting and fixing** wrought-iron girders on piers already built, England, ordinary circumstances | **£4 per ton** (range £2–£6) | 1868 | Erection only | PUBLISHED RATE | same |
| Fabricated plate girder, cheap design, plate iron at £10/ton | £13 12s 8d per ton | c.1880 | Works fabrication complete (plating, riveting, painting, charges) | PUBLISHED RATE | [Hutchinson, *Girder-making and the Practice of Bridge Building in Wrought Iron*](https://archive.org/stream/girdermakingand02hutcgoog/girdermakingand02hutcgoog_djvu.txt) |
| Fabricated plate girder, expensive design | ≈ £15–£17 per ton | c.1880 | As above | PUBLISHED RATE | same |
| Plate iron (raw material), July 1885 price list | girder iron £9–£11 per ton | 1885 | Material only | PUBLISHED RATE | [Fidler, *Notes on Building Construction*, price current July 1885](https://chestofbooks.com.stason.org/architecture/Building-Construction-3-3/Relative-Value-Of-Different-Descriptions-And-Forms-Of-Wrought-Iron.html) |

### B.2 Ironwork mass per metre of deck (the other measured input)

Maynard records complete double-line plate-girder spans built at the Crumlin works:

| Span | Girders | Total ironwork | Mass per unit length | Grade |
|---|---|---|---|---|
| 100 ft (30.5 m), double line | 3 girders, 5 ft deep | 45 tons (centre 10 t 18 cwt; two side 17 t 12 cwt; 34 cross girders 13 t 12 cwt; bracing; bearing blocks) | **0.45 t/ft = 1.48 t/m** | MEASURED |
| 47 ft (14.3 m), double line | 3 girders | 32 tons | **0.68 t/ft = 2.23 t/m** | MEASURED |

Source: [Maynard, *The Viaduct Works Handbook*, 1868](https://tekniskkulturarv.dk/book/0ae58308-6caa-4d82-80dd-4688a268fb94/the-viaduct-works-handbook.pdf).
The same work records a Crumlin 100 ft double-line bridge whose **gross cost, piers and abutments
included, was £68,800, or about £41 10s per foot run** (= £136/m), and a large river bridge (192 t 11 cwt
of ironwork) at "somewhat less than £40 per foot run" (= £131/m), complete.

### B.3 Derived capital cost per metre

Ironwork only, double line, using measured mass × measured price:

| Span class | Mass | At £16 10s/t + £4/t erection (1868) | At £19/t fixed and painted (1872) | Grade |
|---|---|---|---|---|
| 30.5 m double-line plate girder | 1.48 t/m | **£30/m** | **£28/m** | DERIVED |
| 14.3 m double-line plate girder | 2.23 t/m | **£46/m** | **£42/m** | DERIVED |
| 30.5 m **single**-line (half the girders, indicative) | ≈0.74 t/m | ≈£15/m | ≈£14/m | DERIVED, flagged as an assumption about girder count |

Additions not included above and needing separate measurement: brick abutments, wing walls,
foundations, parapets, permanent way. The Maynard complete-bridge figures (B.2) put a **complete
multi-span iron viaduct, piers included,** at £131–£136/m in 1868 money; an all-in figure for a
shallow short-span iron underbridge on brick abutments is not recorded in any source found, and would
in any case be below those viaduct figures because the piers and their foundations are the dominant
cost of a viaduct.

### B.4 Comparison with the long-span classes already in the corpus

| Class | Capital per metre | Year | Grade |
|---|---|---|---|
| Short-span wrought-iron plate girder, ironwork only | £28–£46/m (double line) | 1868–72 | DERIVED |
| Complete Crumlin-type iron viaduct including piers | £131–£136/m | 1868 | MEASURED |
| Masonry/brick rail viaduct (corpus) | £55–£160/m | 1900 | corpus |
| Iron trestle, 150 ft spans, Humber 1860s (corpus) | £196–£280/m | 1860s | corpus |

On the figures in §B.3 the shallow plate-girder class is the **cheapest** iron railway bridge class
by a wide margin, which is consistent with the pakset description of `BeamBridge` as lighter than
heavy truss, lattice and tubular bridges. No British source found gives a per-metre cost for a
*shallow* beam bridge with brick abutments as a single all-in figure; the ironwork-only derivation
above is the strongest available.

---

## Part C — Concrete bridges and viaducts: capital and routine maintenance

### C.1 Capital cost per metre and per m² of deck — measured

| Structure | Cost | Length | Deck width | Derived £/m | Derived £/m² | Year of money | Scope | Grade | Source |
|---|---|---|---|---|---|---|---|---|---|
| HS2 Thame Valley Viaduct, 36 spans of 25 m, precast W-beam, double track | **£20,000,000** (contract award to Ferrovial Construction UK) | 880 m | 12.25 m (Structurae); 12.5 m (ABC conference paper); 12 m (Wikipedia) | **£22,727/m** | **£1,818–£1,855/m²** | 2021/22 | Viaduct construction contract: 72 precast beams, 68 precast piers, precast deck planks and parapets; excludes earthworks and rail systems | MEASURED | [Contracts Finder award notice](https://www.contractsfinder.service.gov.uk/Notice/37bbf469-a88b-42f6-a600-dd54acdc8bf3); [Structurae](https://structurae.net/en/structures/thame-valley-viaduct); [ABC 2024 paper](https://www.academia.edu/126389930/HS2_PRECAST_VIADUCTS_A_DFMA_SUCCESS_CASE) |
| HS2 Colne Valley Viaduct, 56 piers, 57 spans, double track | **No standalone cost published**; part of Align JV Contract C1 at £1.6bn with the 16 km Chiltern Tunnel | 3.38 km | 14.3 m | — | — | 2017 award | Cannot be used | UNAVAILABLE | [HS2 Ltd](https://www.hs2.org.uk/construction/viaducts-and-bridges/colne-valley-viaduct/) |
| Burnshot Bridge, Edinburgh: replacement integral 33 m single span, precast Y5 beams on in-situ piers, 15.5 m wide deck carrying single carriageway plus two 4 m paths | **£4.6m** project value; construction contract **£3.5m** | 33 m | 15.5 m (deck area 511.5 m²) | **£139,394/m** (project) or **£106,061/m** (construction contract) | **£8,993/m²** (project) or **£6,843/m²** (construction contract) | 2019–20 | Includes demolition of the 1964 bridge, design, and stainless reinforcement for 120-year life | MEASURED | [NEC Project Burnshot Bridge](https://www.neccontract.com/projects/burnshot-bridge-edinburgh-uk) |
| DLR City Airport concrete viaduct (already in corpus as an outlier) | £19–24m/km | — | — | £19,000–24,000/m | — | 2005 | Urban elevated light rail | corpus | corpus |

Note on Burnshot: £4.6m is the project value (design + demolition + construction);
£3.5m is the construction contract. Both are quoted; the per-m² figures must be labelled with which
one is used. This is a short single span over a live dual carriageway, so it is an upper bound, not a
typical rate.

### C.2 The UK measurement convention for bridge capital (needed to make any rate comparable)

The statutory UK valuation convention is **gross replacement cost per square metre of deck area**:

- "Structures — Bridges (includes subways) — Unit of Measurement: **Deck area (m²)**"
- "Bridge (Basic): C_Bridge = Deck Area × UR_Bridge × ADF … UR_Bridge in £/m² … a composite Unit Rate
  for the whole bridge"
- Deck area is defined as "(Overall Width) × (centreline to centreline of end supports)".

Source: [CSS/TAG/Roads Liaison Group, *Guidance Document for Highway Infrastructure Asset
Valuation*, 2005 edition, Tables 6.1 and 14.1](https://www.ukroadsliaisongroup.org/files/download.cfm/docid/0b6c87c1-f2ba-4bf3-bbae3fe735ed3c77.pdf).
The guidance deliberately publishes **no** national unit rate: each authority derives its own. No
published national £/m² for concrete highway bridges was found. Recorded as `UNAVAILABLE`.

### C.3 Routine maintenance — the only measured British figures found

Department for Transport / Highways Agency whole-life costing standard, 1988 prices, in pounds per
square metre of deck area:

| Material | Operation | Cost | Interval | Grade | Source |
|---|---|---|---|---|---|
| **Steel** | Scaffolding | **£4.00/m² of deck area** | every repaint | PUBLISHED RATE | [BA 28/92, Appendix B](https://www.standardsforhighways.co.uk/tses/attachments/0958ba73-68fc-45fa-bd80-21a27259be44?inline=true) |
| **Steel** | Cleaning down | £1.50/m² of painted area | every repaint | PUBLISHED RATE | same |
| **Steel** | 10% blast cleaning at £7.00/m² | £0.70/m² | every repaint | PUBLISHED RATE | same |
| **Steel** | 10% initial costs at £3.00/m² | £0.30/m² | every repaint | PUBLISHED RATE | same |
| **Steel** | Two coats at £3.00/m² | £3.00/m² | every repaint | PUBLISHED RATE | same |
| **Steel** | **Total works cost** | **£5.50/m² painted area + £4.00/m² deck** = **£9.50/m² deck** | **15-year cycle** | PUBLISHED RATE | same |
| **Steel** | Annualised (undiscounted) | **£0.63/m²-yr** | — | DERIVED | £9.50 ÷ 15 |
| **Concrete** | Commuted works cost, both components | **£0.80/m² + £2.80/m² = £3.60/m²** (present value) | 20-year cycle | PUBLISHED RATE | [BD 36/92 Table 3/1, as applied in BA 28/92 §8(ii)](https://www.standardsforhighways.co.uk/tses/attachments/0958ba73-68fc-45fa-bd80-21a27259be44?inline=true) |
| **Steel** | Commuted works cost, both components, for direct comparison | £2.53/m² + £1.84/m² = **£4.37/m²** (present value) | 15-year cycle | PUBLISHED RATE | same, §3(ii) |

Supporting statements from the same standard, which matter for how the pakset should model the
difference:

- "The maintenance of steel and concrete structures may be assumed to differ **only in respect of the
  maintenance of the protective system applied to the steelwork**, all other maintenance
  characteristics being substantially the same." (BE 21, quoted in BA 28/92 §1.2)
- "From analysis of a number of concrete bridge decks it has been found that **the probability of
  major maintenance being required on an individual structure is 0.02**." (BA 28/92 §4.1)
- Concrete maintenance interval used in the worked example: **20 years**; steel repainting interval:
  **15 years**.

**Interpretation.** The measured difference between painted steel and concrete upkeep is the
protective system only: **≈£9.50/m² of deck per 15 years (steel, 1988) against a commuted concrete
equivalent of £3.60/m²**. The concrete bridge is not free to maintain, but its periodic cost is for
minor repair at a 20-year interval and a 2% probability of major work, not a recurrent painting cycle.

### C.4 Network-level context (not a routine-maintenance rate)

| Item | Value | Year | Scope | Grade | Source |
|---|---|---|---|---|---|
| Transport Scotland trunk road bridges | 2,029 bridges (1,745 in the 2026 RAMP count) | 2026 | Inventory | MEASURED | [Transport Scotland, Bridges and Structures](https://www.transport.gov.scot/transport-network/roads/bridges-and-structures/) |
| Gross asset value of that bridge stock | **£7.62bn** | 2026 | Whole stock, all ages | MEASURED | same |
| Structures work bank | **£1.79bn** | 2026 | Backlog of all structural work | MEASURED | [RAMP 2026 Appendix B](https://www.transport.gov.scot/publication/scottish-trunk-road-network-road-asset-management-plan-2026/appendix-b-structures/) |
| Annual investment to hold current condition | **£149m/yr** | 2026 | Includes renewals and strengthening, **not routine upkeep alone** | MEASURED | same |
| Annual investment to clear the backlog in 13 years | £180m/yr | 2026 | As above | MEASURED | same |

These are whole-programme figures covering strengthening and replacement as well as day-to-day work,
so they must **not** be divided by structure count and presented as a routine-maintenance rate.

### C.5 Gap statement for Part C

No British source was found that publishes **routine** concrete bridge maintenance in £/m²-year
(inspection, drainage, joint sealing, bearing maintenance, minor spall repair) as a distinct quantity.
The DMRB figures in C.3 are the closest measured proxy: they are periodic works costs at a stated
interval and probability, not an annual routine rate, and must be described as such. Recorded as
`UNAVAILABLE` for a true routine-only annual rate.

No paired British costs were found for a **concrete beam road bridge against a steel truss or steel
cantilever road bridge of the same span and width**, which is what would be needed to price the
pakset's `ConcreteBeamRoad`, `ConcreteSteelTrussRoad`, `ConcreteSteelCantileverRoad`,
`PlateGirderRoad` and `ConcreteViaductRoad` as distinct classes on evidence rather than assertion.
The single measured concrete road bridge (Burnshot, C.1) has no steel counterpart with a published
cost. Recorded as `UNAVAILABLE`.

---

## Part D — Differentiation by width, gauge and load class

### D.1 Measured deck and trough widths across classes

| Asset | Class | Width | Length | Material | Year | Grade | Source |
|---|---|---|---|---|---|---|---|
| Pontcysyllte Aqueduct | Narrow canal (7 ft boat), cast-iron trough | **3.61 m** trough (11 ft 10 in) | 307 m; 38.4 m high; 18 spans of 13.4 m | Cast iron trough on stone piers | 1805 | MEASURED | [World Heritage nomination document](https://www.pontcysyllte-aqueduct.co.uk/wp-content/uploads/2020/11/Nomination_Document.pdf); [ICE](https://www.ice.org.uk/what-is-civil-engineering/infrastructure-projects/pontcysyllte-aqueduct) |
| Chirk Aqueduct | Narrow canal, iron-bottomed masonry trough | ≈3 m tank | 216.5 m; 20.7 m high; 10 arches of 12.2 m | Brick piers faced with stone ashlar; cast-iron bed plates | 1801 | MEASURED | [Cadw listed building report 618](https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=618) |
| Chelfham Viaduct | Narrow gauge single track (1 ft 11½ in) | not published | 121 m; 21 m high; 8 arches of 13 m | Brick (250,000+ Marland bricks) | 1898 | MEASURED (dimensions); width UNAVAILABLE | [Chelfham Viaduct](https://en.wikipedia.org/wiki/Chelfham_Viaduct) |
| Thame Valley Viaduct | Double track, 1,435 mm, high speed | **12.25 m** | 880 m | Precast concrete U/W beams + in-situ slab | 2021–25 | MEASURED | Structurae, ABC paper (above) |
| Colne Valley Viaduct | Double track, 1,435 mm, high speed | **14.3 m** | 3.38 km; 116,000 t | Precast segmental concrete | 2021–25 | MEASURED | [Wikipedia, citing HS2](https://en.wikipedia.org/wiki/Colne_Valley_Viaduct) |
| Burnshot Bridge | Single-carriageway road + 2 × 4 m paths | **15.5 m** | 33 m span | Precast Y5 beams, in-situ piers | 2020 | MEASURED | NEC (above) |
| Pooley Bridge | Single road lane + 2 footpaths | **7.5–9.5 m** | 40 m span | Stainless steel/concrete composite arch | 2021 | MEASURED | [Snow & Tennant, *Civil Engineering* 175(4)](https://www.emerald.com/jcien/article/175/4/159/437364/Replacement-Pooley-Bridge-in-Cumbria-the-UK-s-rst) |

The measured spread is what the pakset needs: a narrow canal trough is **3.0–3.6 m**, a road bridge
carrying one lane and footways is **7.5–9.5 m**, a single-carriageway road with two 4 m paths is
**15.5 m**, and a modern double-track high-speed railway viaduct is **12.25–14.3 m**. A narrow-gauge
railway deck is narrower than all of these (no published measurement found), and a heavy main-line
double-track deck is at the 12–14 m end.

### D.2 Aqueduct costs (measured contract sums)

| Aqueduct | Cost | Length | Cost per metre | Year | Grade | Source |
|---|---|---|---|---|---|---|
| Pontcysyllte | **£47,000** | 307 m | **£153/m** | 1805 | MEASURED | [ICE](https://www.ice.org.uk/what-is-civil-engineering/infrastructure-projects/pontcysyllte-aqueduct) |
| Chirk | **£20,898** (Cadw gives £21,000) | 216.5 m | **£96.5/m** | 1801 | MEASURED | [Canal & River Trust](https://canalrivertrust.org.uk/wales/chirk-aqueduct-225th-anniversary/the-story-of-chirk-aqueduct-through-the-ages); Cadw |

Both are narrow-canal structures. No measured cost was found for a **broad/barge** canal aqueduct
(Stanley Ferry, Barton, Lune) or for a modern concrete aqueduct carrying a canal over a motorway, so
the tub-boat/broad differentiation cannot be costed from primary sources at present.

### D.3 Narrow-gauge railway construction costs

Chelfham Viaduct: no construction cost published in any source found. The Lynton & Barnstaple
Railway as a whole was built for a contract sum widely quoted in railway histories, but no fetched
primary or authoritative source states it, so it is not recorded here.

No source found gives a narrow-gauge viaduct cost per metre, so the narrow-gauge class is
`UNAVAILABLE` for capital cost. Its widths are available (D.1), and its brick viaduct at Chelfham
(121 m, 21 m high, 8 arches) is directly comparable in form with a standard-gauge brick viaduct, which
supports the corpus masonry range of £55–£160/m (1900) as the starting point rather than a separate
narrow-gauge rate.

### D.4 How British practice scales bridge capital with width and load class

The UK valuation framework states explicitly which variable drives the unit rate:

- The **deck** unit rate "in £/m² is expressed as a function of **bridge maximum span**" — not of
  width and not of live-load class.
- **Width** enters only as a multiplier on deck area, and separately as the measurement basis for
  **intermediate supports**: "UR_Int-Sup is given in £/m **width of deck** per intermediate internal
  support".
- **Parapet** cost is per metre of bridge length, given for different containment levels.

Source: [CSS/TAG/Roads Liaison Group, *Guidance Document for Highway Infrastructure Asset Valuation*,
2005, Table 14.1](https://www.ukroadsliaisongroup.org/files/download.cfm/docid/0b6c87c1-f2ba-4bf3-bbae3fe735ed3c77.pdf).

Three consequences follow, and each is checkable against the measured cases in D.1 and C.1:

1. **Width scales area, not unit rate.** Doubling deck width roughly doubles total cost but leaves
   £/m² approximately unchanged. The measured cases are consistent: Thame Valley at 12.25 m and
   Burnshot at 15.5 m have very different £/m², but the difference is explained by span (25 m repeated
   spans in a long viaduct, against a 33 m single span over a live dual carriageway with demolition),
   not by width.
2. **Span drives the unit rate.** The framework says so directly, and the measured cases agree: a long
   run of 25 m spans is far cheaper per m² (£1,818–£1,855) than a one-off 33 m span (£6,843–£8,993).
3. **Live-load class is not a separate line item in British road-bridge costing.** No British source
   found gives a cost differential between a road bridge designed for 40-tonne vehicles and one
   designed for a lower class at the same span and width; the load effect is inside the structural
   design, not the published unit rate. For railway bridges the same applies. Recorded as
   `UNAVAILABLE` for an explicit load-class multiplier.

---

## E. Summary of what can and cannot be concluded

### E.1 Available and usable

1. **Part A**: a 400 kV double-circuit overhead line costs £1.50–£3.98m/km (2011–2021 money) before
   crossings; a **large river crossing adds 60–100%** to that section; exceptional estuary crossings
   such as West Thurrock and the Severn are **above** that range. Annual line maintenance is
   **£2,660 per route-km per year** (2020/21). A crossing-specific annual rate is not published.
2. **Part B**: wrought-iron bridgework cost **£16 10s/ton delivered + £4/ton erected (1868)** and
   **£19/ton fixed and painted (1872)**; double-line plate-girder spans weigh **1.48 t/m at 30.5 m**
   and **2.23 t/m at 14.3 m**, giving **£28–£46/m of ironwork**. Complete iron viaducts cost
   **£131–£136/m** including piers.
3. **Part C**: a modern concrete double-track high-speed viaduct costs **£22,727/m** and
   **£1,818–£1,855/m² of deck** (2021/22, contract sum). Painted steel upkeep is **£9.50/m² of deck
   per 15 years** (1988), against a commuted concrete equivalent of **£3.60/m²**.
4. **Part D**: measured widths are **3.0–3.6 m** (narrow canal trough), **7.5–9.5 m** (single-lane
   road), **12.25–14.3 m** (double-track high-speed rail), **15.5 m** (single carriageway + two 4 m
   paths). Aqueducts cost **£96.5/m (1801)** and **£153/m (1805)**.

### E.2 Open questions to record, not resolve here

1. The corpus holds "£65.8k/mile (400 kV, 1965)" while the Minister of Power stated **£50,000/mile**
   in the Commons on 4 August 1965. One of the two is mis-scoped or mis-dated.
2. The corpus holds overhead-line maintenance of "£650/km-yr (2015)"; National Grid's 2020/21 cost
   book gives **£2,660 per route-km-yr** for a double circuit. The difference is probably scope
   (National Grid's figure is its allowed annual maintenance per route-km; the corpus figure may be a
   narrower painting/patrol rate), but this is not proven.
3. Burnshot Bridge yields two different per-m² figures depending on whether the project value or the
   construction contract is used. Any future use must state which.

### E.3 What is still `UNAVAILABLE`

- Capital cost of a single tall lattice crossing tower or a single river-crossing span, as a
  standalone British figure.
- Annual maintenance specific to a crossing tower or crossing span.
- A national published £/m² rate for concrete highway bridges (UK guidance requires each authority
  to derive its own).
- A true **routine-only** annual concrete bridge maintenance rate in £/m²-yr.
- Capital cost of a broad/barge canal aqueduct (Stanley Ferry, Barton, Lune) or a modern concrete
  canal aqueduct.
- Capital cost per metre of a British narrow-gauge railway viaduct, and the deck width of Chelfham
  Viaduct.
- Paired costs for concrete against steel road bridges of equal span and width.
- An explicit live-load-class multiplier for bridge capital.

---

## Searches that found nothing

Each of the following was searched and either returned no readable measurement or returned only
pages that did not contain the figure. No figure from these is used anywhere above.

1. "400 kV Thames crossing pylons West Thurrock cost million pounds 1961 CEGB annual report" — found
   descriptions and dimensions of the crossing, and a 1965 Hansard figure for overhead line cost per
   mile, but **no capital cost for the crossing or its towers**.
2. "gracesguide 400 kV Thames crossing electricity pylon West Thurrock construction" — returned only
   the Wikipedia and Wonders of World Engineering pages already used; no cost.
3. "weight in tonnes of steel in a 190 m lattice electricity transmission tower crossing" — returned
   the 1932 Dagenham tower mass (290 tons at 148 m) but **no mass for the 190 m 1965 towers** and no
   per-tower price.
4. "Aust Severn crossing 275 kV overhead line towers 1959 height span cost Oldbury" — no readable
   engineering description with cost.
5. "Kincardine-on-Forth 275 kV overhead line crossing towers height span 1958" — no readable
   measurement.
6. "Parsons Brinckerhoff ... Electricity Transmission Costing Study 2012 ... crossing cost" — the
   study was found and read; it gives the 60–100% crossing adder but **no standalone crossing cost**.
7. "BD 36/92 ... table 3/2 commuted works costs concrete" — the full BD 36/92 tables could not be
   opened; the concrete commuted costs are taken from BA 28/92's worked example, which quotes them.
8. "highway asset management plan bridges maintenance cost pounds per square metre deck area per
   year" — no council HAMP with a stated £/m²-yr routine bridge maintenance figure.
9. "Network Rail structures bridge renewal cost per square metre underbridge reconstruction cost
   2019" — no published Network Rail unit rate.
10. "British Railways cost of reconstructing underline bridges for electrification average cost per
    bridge 1960s" — no readable figure.
11. "Pontcysyllte Aqueduct cost ... Chirk aqueduct cost" (first attempt) — the figures came only from
    the second, more specific search.
12. "Stanley Ferry Aqueduct 1898 cost ... Barton Swing Aqueduct cost 1894" — costs and trough widths
    not found in readable form.
13. "narrow gauge railway viaduct construction cost per mile 1900 Welsh Highland Vale of Rheidol
    contract sum" — no contract sums found.
14. "Chelfham Viaduct cost pounds 1898 Lynton Barnstaple Railway contract" — dimensions found, cost
    not.
