---
status: draft
verified: New working tree 2026-12-07 (345 water-vehicle sections parsed from New/boats/**/*.dat via ai/temp/inspect-boats.csv); external sources fetched and read 2026-12-07
---
# Water absolute maintenance: measured routine upkeep per vessel-year and per ton-year

**Covers**: primary-source measurements of the annual cost of keeping a water vehicle serviceable,
expressed on the driver that causes the cost rather than as a share of the vehicle's purchase price.
The report answers four questions for the water waytype of this pakset: what a routine-repairs
account contained and how much it came to, separately from dry-docking and survey overhauls; what
the same figure is for coastal steamers, ferries, hovercraft, inland craft and sailing craft; what
capital a hovercraft and an early steamer actually cost; and which rows of `New/boats/**/*.dat` hold
a capital value that contradicts another row of the same hull. It writes no value to any `.dat` file
and does not edit `New/ai/index.md`.

Read with [evidence-standards](../evidence-standards.md) (the field register and the evidence
grades), [maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md) (project
hard rule 21: a recurring cost is measured on its own driver and is never derived from capital),
[recurring-cost-deflator](../recurring-cost-deflator.md) (which price series the engine applies),
[claim-tags](../claim-tags.md) (the inline tags used below) and
[conversion-chains](../conversion-chains.md) (the raw-unit factors). The three earlier water
research records are
[research-water-maintenance-composition](research-water-maintenance-composition.md),
[research-water-coastal-inland-ferry](research-water-coastal-inland-ferry.md) and
[vehicle-cost/ship-maintenance](../vehicle-cost/ship-maintenance.md); their figures are carried
forward here only where they are named as such, and this report does not repeat them.

**Four results, stated first.** (1) A British government-commissioned study of 1968 prices hovercraft
maintenance as a quantity of its own, per block hour and as a function of all-up weight: £5,691 a
craft-year at 1900 money for an SR.N6 and £33,920 for an SR.N4. (2) The Moore Stephens OpCost 2004
handysize bulk carrier figure is verified line by line as routine repairs plus spares of $162,196 a
vessel-year, with dry-docking a separate head in both OpCost and Drewry. (3) The 1955 British
Transport shipping account gives £4,892 a vessel-year and £8.32 an NRT-year at 1900 money for a
112-ship fleet, an upper bound that includes depreciation. (4) The 1814 steamer in
`boats/ps-industry.dat` is identified as the 69 GRT *Industry* of Fairlie, and its £268 capital is 13
to 16 times below the £3,550-£4,250 that two contemporary build-cost statements imply.

## 1. The defect this research exists to repair

The water waytype holds 345 vehicle sections in `New/boats/**/*.dat`. Two counts were taken from
`ai/temp/inspect-boats.csv` on 2026-12-07:

| State of `fixed_cost` | Sections | What the value is |
|---|---:|---|
| zero | 287 | no standing upkeep is charged at all: 162 are whole craft or holds that carry a `cost`, and 125 are add-on compartments (`AddMail`, `AddPax` names) that carry no `cost` at all |
| non-zero | 58 | 56 are round shares of the section's own `cost`; 2 are the horse-team rows at 44.28 per cent |

The 56 capital-share rows fall into these groups:

| Share of the section's own `cost`, per year | Sections | Class as recorded in the family rules |
|---|---:|---|
| 3.0 per cent | 19 | deep-sea (`boats/boats192/clan-line-steamer.dat`, `boats/boats192/handysize.dat`, `boats/boats192/ss-great-britain.dat`, `boats/boats192/ss-great-western.dat`, `boats/boats192/tt-european-freight.dat`, `boats/boats224/ss-great-eastern.dat`, `boats/rms-columba.dat`) |
| 0.686 per cent | 31 | coastal and ferry (`boats/ps-*.dat`, `boats/clyde-*.dat`, `boats/tss-*.dat`, `boats/tug-barges.dat`, `boats/boats192/sr-invicta.dat`, `boats/boats192/sr-isle-of-thanet.dat`, `boats/seine-netter.dat`, `boats/steam-barge-tug.dat`, `boats/ps-waverley2.dat`) |
| 1.3 per cent | 2 | `boats/ps-premier-covered.dat`; `boats/towpath-tractor.dat` |
| 0.688, 0.713, 0.999, 1.0 per cent | 4 | two of the three `boats/ps-industry.dat` fits (the third, `PSIndustryCool`, sits in the 0.686 band) and the two `boats/holds/` compartments |

The arithmetic identity that produces those percentages is

```
share of capital per year = fixed_cost x 24 / cost
```

because the annual money value of `fixed_cost` is `fixed_cost x 0.01188936` in 1900 pounds and the
money value of `cost` is `cost x 0.00049539` in 1900 pounds, so the ratio between the two factors
is 24. A section written at 0.686 per cent therefore holds a maintenance value that moves in exact
proportion to its capital value. Under hard rule 21 that is not a measurement of maintenance, and a
correction to the capital would move the maintenance whether or not the physical upkeep changed.

The rest of this report supplies the measured absolute figures that can replace those shares.

## 2. Terms and field quantities

Definitions used throughout, with the exact engine meaning taken from the field register in
[evidence-standards](../evidence-standards.md):

- **`fixed_cost`** — "Monthly standing cost of the object itself. Raw cost per game month." The
  engine charges it every game month while the vehicle exists, and indexes it by the `general`
  series in `New/config/prices.tab`.
- **`runningcost`** — "Per-kilometre cost of the object itself at the start of the overhaul cycle."
  It is not used in this report; every figure below is a time-based cost and therefore belongs in
  `fixed_cost` (or in the overhaul fields where it prices a heavy-works event).
- **Routine upkeep** — repairs, servicing, cleaning, painting and inspection carried out while the
  vehicle stays in service. It is the quantity `fixed_cost` represents.
- **Dry-docking** — taking the vessel out of the water for hull cleaning, painting, survey and the
  repairs that the survey finds. Classification societies require it at intervals: four-yearly
  special surveys under the Lloyd's rules of 1872 to 2004 and five-yearly from the July 2007 rules
  ([research-water-maintenance-composition](research-water-maintenance-composition.md) S2 and
  [wear-ship-availability-research](wear-ship-availability-research.md) section 4.1). Because the
  engine charges heavy works through `initial_overhaul_cost`, `max_overhaul_cost` and
  `max_distance_between_overhauls`, a dry-docking figure must not also be written into
  `fixed_cost`.
- **Refit** — the periodic renewal of a sailing vessel's hull, rig and sails, treated in this report
  as a heavy-works event and not as routine upkeep.
- **Gross tonnage (GT) and gross register tonnage (GRT)** — the measure of a ship's enclosed volume
  used for registration and for most published cost-per-ton statistics. **Net registered tonnage
  (NRT)** is the earning-space remainder after crew and machinery spaces are deducted; it is
  smaller than GT for the same hull. **Deadweight (dwt)** is the weight in tonnes a ship can carry
  when loaded to her marks. The three are different quantities and are never interchanged below
  without saying so.
- **Block hour** — one hour of scheduled service from the moment a craft leaves its terminal to the
  moment it arrives at the next, including manoeuvring. It is the denominator of the hovercraft
  figures in section 5.1.
- **GBP1900** — the pakset's price year. A figure "at 1900 money" is the nominal figure multiplied
  by `100 / index(year)`, where `index(year)` is the `general` series in `New/config/prices.tab`
  for a maintenance cost and the `vehicle purchase` series for a capital cost
  ([recurring-cost-deflator](../recurring-cost-deflator.md)).
- **Class** — a group of like vehicles inside a waytype sharing the maintenance regime, duty, era
  and technology that determine the upkeep ([evidence-standards](../evidence-standards.md),
  "What a class is"). The water classes used here are the six of
  [research-water-maintenance-composition](research-water-maintenance-composition.md): powered
  coastal, powered deep-sea, inland motor, sailing inshore/coastal, sailing deep-sea, and
  ferry/fast craft.
- Claim tags are those of [claim-tags](../claim-tags.md). `[LITERATURE:<url>]` marks a published
  source read this session; a figure carried from another knowledge-base document names that
  document and is not presented as newly read.

## 3. Conversion constants and the index values used

The two raw-unit factors are the verified ones of [conversion-chains](../conversion-chains.md):

```
capital in GBP1900        = cost       x 0.00049539
annual upkeep in GBP1900  = fixed_cost x 0.01188936   (= 12 x 0.00099078)
```

The deflation factor is `100 / index(year)`. The index values used below, read from
`New/config/prices.tab` (a year absent from the series is linearly interpolated between its
neighbours and the interpolation is stated):

| Year | `general` | `vehicle purchase` | Note |
|---:|---:|---:|---|
| 1750 | 56 | 47 | first year of both series |
| 1814 | 154 | 129 |  |
| 1824 | 112 | 94 |  |
| 1825 | 132 | 111 |  |
| 1850 | 92 | 77 |  |
| 1860 | 101 | 85 |  |
| 1898 | 95 | 83 |  |
| 1900 | 100 | 100 | the pakset's price year |
| 1906 | 101.75 | 92 | interpolated between 1903 (101) and 1907 (102) |
| 1913 | 107 | 98 |  |
| 1924 | 202 | 140 |  |
| 1947 | 314 | 260 |  |
| 1955 | 468 | 391 |  |
| 1958 | 526 | 441 |  |
| 1968 | 709 | 562 |  |
| 1972 | 932 | 769 |  |
| 1974 | 1179 | 950 |  |
| 1983 | 3642 | 2986 |  |
| 2003 | 7774 | 7030 |  |
| 2005 | 8232 | 7445 |  |
| 2020 | 12521 | 11323 |  |
| 2021 | 12832 | 11605 |  |
| 2023 | 14825 | 13407 |  |

The one exchange rate used is the 2003 average of the US dollar against sterling, **$1 = £0.6122**
(annual average close, 1 January to 31 December 2003, exchangerates.org.uk:
`[LITERATURE:https://www.exchangerates.org.uk/USD-GBP-spot-exchange-rates-history-2003.html]`).

A limitation stated plainly: maintenance is mostly labour, and the `general` index is a general
price index. Deflating a modern maintenance bill to 1900 money therefore understates it relative to
a 1900 bill, because money wages rose faster than the general index over the twentieth century. The
project applies the `general` index by rule; the direction of the residual bias is known and is
named on any row that uses a post-1950 maintenance figure.

## 4. Measured sources found this session

One row per figure. "Figure as stated" keeps the source's own scope words; the arithmetic column
converts it to the form the pakset needs.

| # | Year | Object | Figure as stated | Contains / excludes | Arithmetic to the field | Source and tag |
|---|---|---|---|---|---|---|
| W1 | 1968 | SR.N6 hovercraft, 38 seats, 10.72 t all-up weight, first cost £150,000 | "Total Maintenance costs … = 20.175 [£/block hr]", itemised equipped hull £3.089, skirt £5.105, engines £7.900, lift and drive £2.111, propellers £1.970 | Maintenance labour and materials, scheduled and unscheduled, including overhauls of hull, skirt, engines, lift and drive and propellers. **Excludes** crew, insurance, depreciation, fuel and oil, and terminal and administration costs, each of which the study prices as a separate line | `[COMPUTED]` 20.175 x 2,000 block hours a year = £40,350 a craft-year nominal 1968; at the 1968 `general` index 709 = **£5,691 a craft-year at 1900 money**; 40,350 / 150,000 = 26.9 per cent of first cost a year | Cranfield, College of Aeronautics Memo No. 200, "Some preliminary suggestions on the standardisation of data collection procedures from U.K. commercial hovercraft operators", August 1968, Ministry of Technology contract AT/2028/048/HOV, worked example No. 1: `[LITERATURE:https://dspace.lib.cranfield.ac.uk/server/api/core/bitstreams/22106e03-1f69-4b29-bbaa-7c2851cb198a/content]` STATED (commissioned study, operator data 1966-68) |
| W2 | 1968 | SR.N4 hovercraft, 254 passengers and 30 cars, 177 t all-up, first cost £1,750,000 | "Total Maintenance Costs … = 120.246 [£/block hr]", itemised hull £24.536, skirt £29.549, engines £41.600, lift and drive £13.672, propellers £10.889 | as W1 | `[COMPUTED]` 120.246 x 2,000 = £240,492 a craft-year; at index 709 = **£33,920 a craft-year at 1900 money**; 13.7 per cent of first cost a year | as W1, worked example No. 2 |
| W3 | 1968 | HM.2 sidewall hovercraft, 60 passengers, first cost £85,000 | "Total Maintenance costs = 5.586 [£/block hr]" | as W1, with marine diesel engines and a sidewall hull | `[COMPUTED]` 5.586 x 2,000 = £11,172 a craft-year; £1,576 at 1900 money; 13.1 per cent of first cost | as W1, worked example No. 3 |
| W4 | 1968 | VT.1 hybrid hovercraft, 148 passengers and 10 cars, first cost £500,000 | "Total Maintenance Costs = 43.579 [£/block hr]" | as W1 | `[COMPUTED]` 43.579 x 2,000 = £87,158 a craft-year; £12,293 at 1900 money; 17.4 per cent of first cost | as W1, worked example No. 4 |
| W5 | 1968 | The method itself | Equipped-hull upkeep `0.129 x AUW + 1.706` £/block hour; skirt `0.147 x AUW + 3.529` £/block hour; gas-turbine engines `(0.001 x MCR + 7) x n` £/block hour; lift and drive `0.00091 x MCR + 1.292`; propellers `(0.006 x MCR + 34) x n / 20` | A formula in all-up weight (AUW, tonnes) and maximum continuous rating (MCR, shaft horsepower), fitted to 1966-68 operator data for SR.N5 and SR.N6 craft | `[COMPUTED]` reproduces W1 exactly: 0.129x10.72+1.706 = 3.089; 0.147x10.72+3.529 = 5.105; 0.001x900+7 = 7.900; 0.00091x900+1.292 = 2.111; (0.006x900+34)/20 = 1.970 | as W1, sections 209-216 |
| W6 | 2003 | Handysize bulk carrier, sample 28,909 dwt, average year built 1985, 89 ships in the sample | "Spares 85,041"; "Repairs & maintenance 77,155"; "Repairs & maintenance total 162,196"; total operating costs 1,198,647 US dollars | Routine spares and routine repairs and maintenance. **Excludes** dry-docking, lubricants, stores, crew, insurance, registration, management, administration and depreciation, each a separate line of the same table | `[COMPUTED]` $162,196 x £0.6122 = £99,296 nominal 2003; at index 7774 = **£1,277 a vessel-year at 1900 money**; per dwt 162,196 / 28,909 = $5.61 a dwt-year = £0.0442 a dwt-year at 1900 money | Pocuca, "Methodology of day-to-day ship costs assessment", *Promet* 18 (2006) 5, Table 4, reproducing Moore Stephens OpCost 2004: `[LITERATURE:https://traffic2.fpz.hr/index.php/PROMTT/article/download/2188/1066]` MEASURED (survey database; table read directly this session) |
| W7 | 2011 | Moore Stephens OpCost reporting structure | "12 cost categories: Including crew costs, stores, repairs & maintenance and insurance as well as dry-docking" | Establishes that the survey keeps dry-docking as a head **separate** from repairs and maintenance | Confirms the separation used in W6 | Moore Stephens, "Ship operating costs: current and future trends", December 2011: `[LITERATURE:https://www.moorestephens.gr/images/OpCost_Seminar.pdf]` STATED |
| W8 | 2025 | Drewry Ship Operating Costs 2025/26 reporting structure | Chapter 2 runs "General repair and maintenance and dry-docking"; appendix 11 is "Repair & maintenance costs 2021-2025" and appendix 12 is "Dry-docking costs 2021-2025" | Repairs and maintenance and dry-docking are reported as separate quantities, with the annual dry-docking allowance obtained by dividing a survey-and-dock event by its interval | Confirms the separation; the event-based treatment matches the engine's overhaul fields | Drewry, *Ship Operating Costs Annual Review and Forecast 2025/26*, contents: `[LITERATURE:https://www.drewry.co.uk/AfcMediaLibrary/Display/SecureDownload.cfm?code=48008]` STATED |
| W9 | 1955 | British Transport shipping services, 112 ships owned, 65,844 NRT, plus 10 jointly owned and 8 operated but not owned | Working expenses: "Ship Operating Expenses 4,754"; "Maintenance and Depreciation of Ships, etc. 2,564" (£ thousand) | Ship operating expenses and the combined maintenance-and-depreciation head. **Excludes** other traffic expenses, structures and general expenses, which are separate lines. The split between maintenance and depreciation is **not** given in this summary | `[COMPUTED]` £2,564,000 / 112 = £22,893 a vessel-year nominal; at index 468 = **£4,892 a vessel-year at 1900 money**. £2,564,000 / 65,844 = £38.94 an NRT-year; = **£8.32 an NRT-year at 1900 money**. Because depreciation is inside, both are upper bounds on upkeep | *Facts and Figures about British Railways*, 1956 edition (year 1955), pages 5 and 35: `[LITERATURE:https://my1950s.com/wp-content/uploads/2022/02/BR-1956-OCR.pdf]` STATED (official summary) |
| W10 | 1955 | The same fleet's age | "The total number of ships owned is 112, with a net registered tonnage of 65,844 … Services are now maintained with a smaller aggregate fleet (152 vessels in 1938)" | Fleet size and tonnage only | Denominators for W9 | as W9, page 35 |
| W11 | 2021 | Thames sailing barge *Cabby*, 92 ft, 160 tons cargo, built 1925 | "considerable maintenance costs (circa £25,000 PA)" | The barge's ongoing maintenance and personnel are separated in the text: personnel costs are named beside maintenance, and the £25,000 is described as the maintenance cost that charter income partly covered | `[COMPUTED]` £25,000 at the 2021 `general` index 12832 = **£194.8 a vessel-year at 1900 money** | Crowdfunder "Cabby 2025", condition-survey appeal, 2021: `[LITERATURE:https://www.crowdfunder.co.uk/p/cabby-2025]` STATED (owner/restorer statement) |
| W12 | 1898-2010 | Norfolk wherry *Albion*, 22.78 GRT | Built for £455 (1898); restoration 1949 £1,033; keel repair about £40,000 (2008); £125,000 over three winters (about 2007-2010) | Build price and refit events; the refits are heavy-works events, not routine upkeep | `[COMPUTED]` £455 at the 1898 `vehicle purchase` index 83 = **£548 at 1900 money**; the 2008 keel repair £40,000 at the `general` index 9,212 = £434 at 1900 money | BBC Suffolk, 23 January 2008: `[LITERATURE:https://www.bbc.co.uk/suffolk/content/articles/2008/01/23/albion_gc_feature.shtml]`; Yachting Monthly, 18 February 2010: `[LITERATURE:https://www.yachtingmonthly.com/news/albion-to-sail-again-7566]`; Norfolk Wherry Trust history: `[LITERATURE:https://wherryalbion.com/history/trust-history/]` STATED (secondary) |
| W13 | 1974 | All boats on the British Waterways Board system, about 25,000 craft | "Repairs and refitting of boats carried out is estimated at £600,000 p.a.; chandlery and equipment at £3.4 million p.a." | Trade turnover of the boat-repair industry on the system, not the upkeep of any one craft | `[COMPUTED]` £600,000 / 25,000 = £24 a boat-year nominal 1974; at index 1179 = £2.04 a boat-year at 1900 money. The quotient is an industry average across all boats and is not a class value | Inland Waterways Amenity Advisory Council, *Priorities for Action on the Waterways of the British Waterways Board*, September 1975, paragraph 20: `[LITERATURE:https://www.waterways.org.uk/wp-content/uploads/2021/03/priorities_for_action_on_waterways_of_bwb_rep._to_sec._state_env.__1975_.pdf]` STATED (trade estimate) |
| W14 | 1958 | Petrol-engined 5-ton lorry, platform body, 500 miles a week | "maintenance 1.95d. per mile", one of five running-cost items beside fuel, lubricants, tyres and depreciation | Routine maintenance only; standing charges excluded | `[COMPUTED]` 1.95d x 26,000 miles = 50,700d = £211.25 a vehicle-year nominal 1958; at index 526 = **£40.16 a vehicle-year at 1900 money** | "Ten Years of Rising Costs", *The Commercial Motor*, 3 January 1958, pp. 64-65, carried forward from [vehicle-cost/published-maintenance](../vehicle-cost/published-maintenance.md) section 4 (the table is recorded there with its scope words) |
| W15 | 1824 | Scottish steam vessels, about 95 built by the end of 1823 | Henry Bell: "the cost of which will average about £4,000 each" | Build cost of the hull and machinery of a steam vessel | `[COMPUTED]` £4,000 at the 1824 `vehicle purchase` index 94 = **£4,255 a vessel at 1900 money** | Cormack, *An Economic History of Shipbuilding and Marine Engineering* (PhD thesis, Glasgow, 1930), pp. 108-109, quoting the *Glasgow Mechanics' Magazine* IV (1825-26): `[LITERATURE:https://theses.gla.ac.uk/1101/1/1930cormack1phd.pdf]` STATED (contemporary statement, OCR text) |
| W16 | 1825 | Steam packet of 350 tons with a 100 hp engine | William Bain: "averaged £20,000 … of which the boilers alone accounted for £1,200"; the per-ton figure is printed as a corrupted glyph in the scan | Hull, machinery and boilers | `[COMPUTED]` £20,000 / 350 = £57.14 a ton nominal 1825; £20,000 at the 1825 `vehicle purchase` index 111 = **£18,018 at 1900 money, or £51.5 a ton** | as W15, pp. 108-109. The report uses the quotient 20,000 / 350, which the source's own total fixes |
| W17 | 1858 | Wooden steamers, repairs over life | John Grantham: "the expense of repairs will, in ten or twelve years, have equalled the first cost … it is frequently more expensive to keep in repair the copper sheathing alone of a wooden vessel, than to effect the whole repairs in the hull of an iron vessel" | Total repairs of a wooden steamer over its early life; a statement of the rate at which repair spend accumulates against first cost | `[COMPUTED]` first cost recovered in 10-12 years = **8.3 to 10 per cent of first cost a year** in repairs for a wooden steamer | as W15, page not legible in the scanned text (Grantham, *Iron Shipbuilding*, 1858, quoted by Cormack). OCR text; the reading is confirmed by the surrounding sentences |
| W18 | 1972 | SR.N4 hovercraft GH-2008 *Sir Christopher* | "purchased for ~£2M" | Purchase price of one craft | `[COMPUTED]` £2,000,000 at the 1972 `vehicle purchase` index 769 = **£260,078 at 1900 money**; the 1968 study price (W2) was £1,750,000 = £311,388 at 1900 money | James Hovercraft, SR.N4 timeline, citing the Hovercraft Museum and Barton (2006): `[LITERATURE:https://www.jameshovercraft.co.uk/srn4]` STATED (secondary) |

## 5. What the figures measure, class by class

### 5.1 Hovercraft: the strongest new result

The Cranfield study (W1-W5) is the only source found that prices hovercraft maintenance as a
quantity of its own. Three properties make it usable:

1. **It separates maintenance from everything else.** Crew, insurance, interest, depreciation, fuel
   and oil, and terminal and administration costs are each priced on their own line in the same
   worked example, so the maintenance figure is the routine-upkeep quantity that `fixed_cost`
   represents. That is the same separation the engine makes between `fixed_cost`, staff wages,
   `runningcost` and the overhaul fields.
2. **It contains the driver.** The five maintenance formulae are functions of all-up weight,
   engine rating and engine or propeller count, which is exactly the per-object differentiation
   [evidence-standards](../evidence-standards.md) requires of an estimate ("Estimates are per
   object").
3. **It is a British government-commissioned study of British operators**, built on 1966-68
   operating data for the SR.N5 and SR.N6, with worked estimates for the SR.N4, HM.2 and VT.1.

Its limits are equally clear and must travel with any value taken from it. The study says of itself
that the craft were "the first A.C.V.'s used for commercial services", that the SR.N6 "was thus
somewhat of a guinea pig", that "large cost fluctuations for many items of maintenance costs can be
seen", and that the maintenance conclusions "are intended to provide only an approximate guide to
current maintenance costs". The figures are therefore **1966-68 first-generation hovercraft
maintenance**, graded STATED, and they overstate a 1983 AP1-88 or a 2005 BHT-130, whose diesel
engines and skirt materials were the improvements the study itself predicted.

The study also supplies the pattern the pakset rows need: maintenance per craft-year rises with
all-up weight but falls as a share of first cost as craft get larger (26.9 per cent for the 10.72 t
SR.N6, 13.7 per cent for the 177 t SR.N4). A single percentage for "hovercraft" would be a type
average; a weight-based absolute value is the correct form.

### 5.2 Deep-sea cargo and passenger: routine repairs measured, the docking separated

W6 is the anchor. It was verified line by line this session against the published table, not taken
from the earlier record: spares $85,041 and repairs and maintenance $77,155 are two lines, and the
table totals them as "$162,196". The table contains no dry-docking line, and W7 and W8 establish
that the two surveys that dominate this market keep dry-docking as a separate head. The split the
research brief asked for therefore exists in the sources:

- **routine upkeep** = spares plus repairs and maintenance = $162,196 a vessel-year for a 28,909 dwt
  handysize in 2003;
- **dry-docking and survey** = a separate event, priced per docking and annualised over its
  interval. The corpus already holds event shares of 0.5-1.3 per cent of new-build price for the
  bare docking and 3-9 per cent with found steelwork per five-year cycle
  ([research-water-maintenance-composition](research-water-maintenance-composition.md) S17), and
  the same document's S16 records Drewry's own instruction to "take the total indicative cumulative
  cost of an intermediate survey and a dry docking and divide it by five".

The figure does **not** transfer to the pakset's nineteenth- and early twentieth-century deep-sea
rows. A 2003 handysize is a welded-steel motor ship maintained by a contracted management company;
an 1844 or 1912 steamer is a riveted or iron hull with boilers, and W17 measures a wooden steamer's
repairs at 8.3-10 per cent of first cost a year. The measured 2003 level is therefore an anchor for
the modern end of the class only, and the historical deep-sea rows remain without a measured
absolute (section 8).

One further limit: the OpCost table gives deadweight, not gross tonnage. The per-dwt figure of
£0.0442 a dwt-year at 1900 money is a **derived** proxy with the division stated; a per-GT figure
would need the sample's GT, which the source does not print.

### 5.3 Coastal steamers, coasters, puffers and tugs

One measured figure is new (W9/W10, 1955); the other is the General Steam Navigation Company bills
already in the corpus (S3-S5):

- **W9/W10, 1955.** The British Transport shipping account gives £2,564,000 for "maintenance and
  depreciation of ships, etc." across 112 owned ships of 65,844 NRT. Per ship £22,893 nominal,
  £4,892 at 1900 money; per NRT £38.94 nominal, £8.32 at 1900 money. The head includes
  depreciation, so the upkeep alone is below those figures; the source summary does not split them.
- **The General Steam Navigation Company bills already in the corpus**, £724.9 a vessel-year in
  1850, £1,313 in 1855 and £947.6 in 1860 nominal, which are £788, £1,152 and £938 at 1900 money
  ([research-water-maintenance-composition](research-water-maintenance-composition.md) S3-S5).

The two are not directly comparable: the 1955 fleet's average ship was 65,844 / 112 = 588 NRT, far
larger than a GSN short-sea steamer of 1850, and no GSN fleet tonnage is recorded, so the 1850 bills
cannot be reduced to a per-ton figure. The 1955 per-NRT value of £8.32 is therefore an upper bound
on the class's per-ton upkeep in that year, and the GSN figures remain per-vessel values with no
tonnage denominator. The band across the class is about **£800 to £4,900 a vessel-year at 1900
money** between 1850 and 1955.

This class also carries the two classification errors named in the research brief, which are
capital-driver errors rather than maintenance errors (section 7.4).

### 5.4 Ferries

The existing CalMac figure is the only measured ferry total: £36.5m in the financial year ending
March 2023 on "maintenance and its annual overhaul programme" across 35 vessels, from the audited
David MacBrayne Ltd accounts recorded in
[research-water-coastal-inland-ferry](research-water-coastal-inland-ferry.md). At 1900 money that is

```
36,500,000 / 35 = 1,042,857 a vessel-year nominal 2023
1,042,857 x 100 / 14,825 = 7,035 a vessel-year at 1900 money
```

which sits close to the 1955 British Transport figure of £4,892 a vessel-year (W9) despite the
different eras, and gives the ferry class a cross-check it did not have. The CalMac head contains
both routine repair and the annual overhaul, and the accounts do not split them, so the routine head
alone remains unmeasured.

The same 2023 index converts the *Manxman* build price of £78m to £581,786 at 1900 money on the
`vehicle purchase` series, which is the first capital denominator for a large ferry in the corpus
and allows the CalMac figure to be read as about 1.2 per cent of a large ferry's capital a year — a
description, not a derivation.

### 5.5 Inland motor craft and the towpath tractor

No measured annual upkeep for a working narrowboat, wide barge or river steamer was found. The two
figures that do exist measure different things:

- **W13** is the turnover of the boat-repair trade across about 25,000 craft, £24 a boat-year
  nominal 1974, £2.04 at 1900 money. It is an industry average and includes DIY and part-year work;
  it is not a class value.
- The modern pleasure-narrowboat budget of £850 a year at 2020 prices already in the corpus is
  £6.79 at 1900 money (`850 x 100 / 12,521`). It measures a leisure craft maintained to a hobby
  standard.

Both convert to single-figure pounds at 1900 money, which is the same order as the existing 2 per
cent placeholder on a £300-£700 working boat. That coincidence is not evidence: it is the deflator
compressing a labour-heavy modern bill (section 3). The historic working-craft value stays
`UNAVAILABLE`.

For `boats/towpath-tractor.dat`, W14 gives an independent absolute check. A 1958 five-ton petrol
lorry at 500 miles a week spent £211.25 a year on maintenance, which is £40.16 at 1900 money. The
tractor row currently carries £41.6 at 1900 money, so the *level* is corroborated by a measured
road-vehicle figure. The *basis* is not: 1.3 per cent of £3,200 is a share of capital and must be
replaced by the absolute figure and its arithmetic, with the lorry named as an analogue and the
difference in duty (intermittent towpath work against 26,000 miles a year) stated.

### 5.6 Sailing craft

**W12** gives the wherry *Albion*'s build price and two refit events; **W11** gives a Thames sailing
barge's ongoing maintenance at about £25,000 a year in 2021, which is £194.8 at 1900 money. Set
against the *Cambria*'s build price of £1,895 in 1906 (£2,060 at 1900 money on the `vehicle purchase`
series, from [research-pricing-report-25](research-pricing-report-25.md) as carried in
[research-water-maintenance-composition](research-water-maintenance-composition.md) S19), the barge
figure is about 9.5 per cent of capital a year. That is a modern preserved-craft figure at
professional yard rates, and it is far above what a trading barge owner spent; it establishes the
shape of the account (hull, rig, sails and gear, with docking separately) and not a 1900 value.

The corpus's one measured component remains Mercer's sheathing at £120 a year on a 400-500 ton ship
in 1862, 0.25-0.31 GBP a gross ton at 1900 money (S6). No measured total for a trading sailing
vessel of any class was found.

## 6. What each class can carry into the `.dat` pass

"Measured" is the quantity actually observed; "grade" is the claim tag the target row would carry;
"what remains unavailable" is the gap the pass must record rather than fill.

| Class | Measured quantity | Value at 1900 money | Grade | What remains unavailable |
|---|---|---|---|---|
| Powered deep-sea, modern (post-1960) | Routine repairs plus spares, handysize bulk carrier, 2003 | **£1,277 a vessel-year**, or £0.0442 a dwt-year | MEASURED (level); DERIVED (per-dwt proxy) | GT of the sample; the class's own dry-docking event price |
| Powered deep-sea, 1900-1960 | — | — | UNAVAILABLE | A British cargo-steamer repair account separated into routine and docking; the P&O cost and repair ledgers (Royal Museums Greenwich P&O/5) are the named route |
| Powered coastal | Maintenance plus depreciation, British Transport fleet, 1955 | **£4,892 a vessel-year**, £8.32 an NRT-year (upper bounds) | STATED | The maintenance/depreciation split; a per-GT figure |
| Powered coastal, 1850-1860 | Fleet repairs, General Steam Navigation Company | **£788-£1,152 a vessel-year** (carried) | STATED | Fleet tonnage, so no per-ton figure; the routine/docking split |
| Ferry | Maintenance and annual overhaul, CalMac, FY2022-23 | **£7,035 a vessel-year** | STATED | The routine/refit split; the fleet's capital value |
| Hovercraft | Maintenance only, SR.N6 and SR.N4, 1968 | **£5,691 a craft-year** (SR.N6); **£33,920** (SR.N4) | STATED | A post-1983 figure for the AP1-88 and BHT craft; the purchase price of either |
| Inland motor | — | — | UNAVAILABLE | A working narrowboat or wide barge repair account |
| Sailing inshore/coastal | Maintenance, Thames sailing barge, 2021 | **£194.8 a vessel-year** (modern preserved craft) | STATED (modern) | A 1900 trading-barge account |
| Sailing deep-sea | Sheathing only, 1862 | **£0.25-£0.31 a gross ton-year** (carried) | MEASURED (component) | A total; the rig and sail refit |
| Towpath tractor | Maintenance, five-ton lorry, 1958 | **£40.16 a vehicle-year** | DERIVED (analogue, one class) | The tractor's own measured upkeep |

## 7. Same-hull capital discrepancies

A capital value is a measurement like any other
([evidence-standards](../evidence-standards.md), first paragraph). Five discrepancies were
found. Each is proved from the checked-out files and the published identity of the vessel; where a
measured price exists it is given, and where it does not the row is left for a measured price rather
than a guess.

### 7.1 `boats/ps-industry.dat` — the 1814 steamer *Industry*, misidentified and mispriced

The file holds three fits of one 1814 hull. At the `vehicle purchase` index for 1814 (129) their
capitals are £268.0, £156.0 and £20.0 at 1900 money — a spread of 13.4 times on one hull. The
tonnage workbook called the hull "unidentified"
(`New/ai/cost-balancing/water-gross-tonnage.csv`, rows `PSIndustryCool`, `PSIndustryMail`,
`PSIndustryPiece`: "The name does not correspond to a Clyde steamer the pass could verify").

The hull is identified. The paddle steamer *Industry* was built in 1814 at Fairlie on the Firth of
Clyde by John and William Fife for Cochrane & McTaggart of Glasgow, a wooden-hulled luggage boat of
**69 gross register tons**, 68.1 ft by 17.2 ft by 8.1 ft, with a 10 nominal horsepower side-lever
engine by George Dobbie and Company. Andrew C. Whyte, "The Paddle Steamer Industry Engine at
Riverside Museum", June 2026:
`[LITERATURE:https://acwhyte.droppages.com/downloads/research/PS_Industry_Engine_June_2026.pdf]`;
and *The Clyde from the Source to the Sea*, chapter VI, which prints "Length, 68 ft.; breadth,
17 ft.; depth, 8 ft.; gross tonnage, 69; register, 42":
`[LITERATURE:https://electricscotland.com/history/clyde/chapter06a.htm]`. Whyte records that other
authorities print 53 tons (Cuthbert) and 52.xx (Williamson); the 69 GRT reading is the one both
sources above share.

The research brief's attribution to "John & Charles Wood, Port Glasgow" is contradicted by both
sources: the builders were the Fifes at Fairlie. Wood built the *Comet* (1812), the *Elizabeth*
(1812-13), the *Clyde* (69 tons) and the *Glasgow* (74 tons), not the *Industry*.

Her capital can be bounded from two contemporary statements (W15, W16), each deflated on the
`vehicle purchase` series at its own year:

```
small steamer at the 350-ton packet's rate: 69 t x (20,000 / 350) = 3,943 nominal 1825
  3,943 x 100 / 111 = 3,552 at 1900 money
at Henry Bell's average of 4,000 a vessel (1824 index 94):
  4,000 x 100 / 94 = 4,255 at 1900 money
```

So a 69 GRT early steamer's capital is of the order of **£3,550-£4,250 at 1900 money**, and the
row's £268 is 13 to 16 times too low. The three fits must in any case share one hull capital; the
difference between a vegetable, a meat and a mail fit is accommodation, not a new vessel.

### 7.2 `boats/skiff-wherry.dat` — six capitals for one open boat

The six sections are six cargo fits of one rowed open boat of under five tons (the file's own
comment cites the Walberswick ferry). Their capitals at the 1750 `vehicle purchase` index 47 are
£120.0 (passenger), £28.0 (piece goods) and £20.0 (livestock, meat, coal, timber): a spread of six
times on one hull, with the passenger fit the most expensive. No measured price for a rowed
estuarine ferry skiff was found; a 16-20 ft clinker boat's 1900 price is not recorded in any source
read this session. The correct treatment is one measured hull price with a stated accommodation
difference, and until a price is found the row is `UNAVAILABLE` rather than six invented values.

### 7.3 `boats/ap1-88.dat`, `boats/bht-130.dat`, `boats/bht-150.dat` — cargo fits priced as toys

The AP1-88 file holds one craft at 48 t and 894 kW in three fits: passenger £4,000, piece goods
£172, refrigerated £87 at 1900 money. The BHT-130 passenger craft is £5,202, while the two cargo
fits of the near-identical BHT-150 are £207 and £105. The AP1-88 cargo fits are therefore 23 and 46
times cheaper than the passenger fit of the same craft, and the BHT-150 cargo fits are 25 and 50
times cheaper than the BHT-130 passenger craft.

A hovercraft's cargo variant differs from its passenger variant in the seats, the cabin lining and
the loading arrangements. It does not differ in hull, skirt, engines, lift system or propellers,
which are the items that make up about 80 per cent of the maintenance cost in W1 and W2 (hull,
skirt and engines alone are 79.5 per cent of the SR.N6 total and 79.6 per cent of the SR.N4 total).
The capital of the cargo fit must therefore be the craft price less a small accommodation
allowance; it cannot be a fiftieth of the passenger fit.

The measured craft prices found are for the earlier generation: £150,000 for an SR.N6 in 1968
(£26,690 at 1900 money) and £1,750,000 for an SR.N4 in 1968 (£311,388 at 1900 money), with a
production SR.N4 bought for about £2m in 1972 (£260,078 at 1900 money). No price for an AP1-88 or a
BHT-130/BHT-150 was found: the AP1-88 is documented as designed "for only half the cost" of the
SR.N6 and its operating cost was projected at "around £120 per hour"
(`[LITERATURE:https://en.wikipedia.org/wiki/British_Hovercraft_Corporation_AP1-88]`, citing Wheeler),
and the BHT-130 is a 2007 Griffon Hoverwork craft of 29.3 m and 130 passengers
(`[LITERATURE:https://www.griffonhoverwork.com/products/hovercraft/used-hovercraft/solent-express-bht-130-series/]`),
but neither source states a price. Their capital stays `UNAVAILABLE` pending a builder's or
operator's figure; the *relative* values across the fits are corrected regardless, because the
defect is provable from the craft's own specification.

### 7.4 Classification errors inside the capital-share rules

Three rows contradict a sibling row of the same hull or of equal size:

| Row | Capital at 1900 money | Rate applied | Annual upkeep at 1900 money | The contradiction |
|---|---:|---:|---:|---|
| `boats/rms-columba.dat` `RMSColumba` | £24,328.6 | 3.0 per cent | £729.9 | The MacBrayne 543 GRT passenger steamer is a Clyde and Highland coastal vessel, not a deep-sea ship. `PSWaverley2` at 537 GT and £24,086.5 carries 0.686 per cent, £165.2 |
| `boats/ps-waverley2.dat` `PSWaverley2` | £24,086.5 | 0.686 per cent | £165.2 | as above; the two ships are within 1 per cent of each other in size and capital |
| `boats/ps-premier.dat` `PSPremier` | £6,673.1 | 0.686 per cent | £45.8 | `ps-premier-covered` is the covered livery of the same hull at the same capital and carries 1.3 per cent, £86.7 |

The `ps-premier-covered` pair is the cleanest demonstration of the defect: two sections with
identical `cost` and a 1.9-times difference in `fixed_cost` because the family rule, not the
physical upkeep, set the number.

### 7.5 The two invisible holds

`boats/holds/mail-boot.dat` (name `mail-boot`) and `boats/holds/railway-mail-locker.dat` (names
`railway-mail-locker` and `railway-mail-locker-rear`) are `length=0` compartments carried inside a
road mail coach and an LMR carriage. They have no hull of their own, and the tonnage workbook
already records that repeating a parent's tonnage on a hold would charge the same hull twice
(`New/ai/cost-balancing/water-gross-tonnage-additions.csv`). They currently carry `cost` 100,931
and 355,277 and `fixed_cost` 42 and 148, which is £50 and £176 of capital and £0.50 and £1.76 a year
of upkeep for a compartment that does not exist as a vehicle. They take `cost=0`, `fixed_cost=0`,
matching every other hold.

## 8. Recommended values for the `.dat` pass (proposals only; nothing applied)

Each recommendation names its driver. No recommendation uses a share of capital as its basis; where
a percentage appears in this table it is a description of what the absolute value works out at on
the row's present capital, not the way the value was obtained.

| Class | Recommended `fixed_cost` basis | Arithmetic | Grade | Anchor |
|---|---|---|---|---|
| Powered deep-sea, modern rows (`boats/boats192/handysize.dat`, `boats/boats192/tt-european-freight.dat`) | Absolute per vessel-year, differentiated by deadweight: **£0.0442 a dwt-year at 1900 money** | 162,196 USD x 0.6122 = 99,296 GBP; 99,296 / 28,909 = 3.435 GBP a dwt in 2003; x 100 / 7,774 = 0.0442 | DERIVED (from MEASURED level) | 2003 survey, ships built about 1985 |
| Powered deep-sea, 1900-1960 rows | Keep the existing value and record the absolute gap; do not rebase on 1955 or 2003 | — | UNAVAILABLE | — |
| Powered coastal (`boats/clyde-puffer.dat`, `boats/clyde-steamer.dat`, `boats/ps-comet.dat` and the other paddle-steamer files, the three tug fits in `boats/tug-barges.dat`) | Absolute per gross ton-year from the 1955 fleet figure, as an **upper bound**: £8.32 an NRT-year at 1900 money. The depreciation inside the head has to be removed before the value is a maintenance rate; until the ledger is read, the row is graded ESTIMATE and the assumed depreciation share is stated on the row | 2,564,000 / 65,844 = 38.94; x 100 / 468 = 8.32 | STATED (envelope); ESTIMATE when the depreciation share is assumed | 1955 fleet, 588 NRT average ship |
| Powered coastal, 1850-1860 rows | Absolute per vessel-year, **£788-£1,152 at 1900 money**, as a band with the vessel named | 31,896 / 44 = 724.9; x 100 / 92 = 787.9 (and the 1855 and 1860 rows likewise) | STATED | 44-vessel fleet, composition unrecorded |
| Ferry (`boats/mersey-ferry.dat`, `boats/tyne-ferry.dat`, `boats/mv-balmoral.dat`, `boats/mv-lochfyne.dat`, `boats/superloch.dat`) | Absolute per vessel-year, **£7,035 at 1900 money** for a fleet-average vessel, and the overhaul event as a separate field | 36,500,000 / 35 = 1,042,857; x 100 / 14,825 = 7,035 | STATED | FY2022-23, 35 vessels |
| Hovercraft (`boats/ap1-88.dat`, `boats/bht-130.dat`, `boats/bht-150.dat`, `boats/sr-n4-mountbatten-mk1.dat`, `boats/sr-n4-mountbatten-mk3.dat`, `boats/sr-n6-winchester.dat`) | Absolute per craft-year, differentiated by all-up weight and engine rating, at a stated fraction of the 1968 levels | SR.N6: 20.175 x 2,000 = 40,350; x 100 / 709 = 5,691. SR.N4: 120.246 x 2,000 = 240,492; x 100 / 709 = 33,920 | STATED (1968); ESTIMATE for later craft | 1966-68 operator data |
| Inland motor | Keep the modern narrowboat absolute (£850 at 2020 prices = £6.79 at 1900 money) with its pleasure-craft caveat; historic `UNAVAILABLE` | 850 x 100 / 12,521 = 6.79 | STATED (modern) | 2020 leisure craft |
| Sailing inshore/coastal | The 2021 barge figure, £194.8 at 1900 money, as a **modern-preserved upper bound**; the historic value `UNAVAILABLE` | 25,000 x 100 / 12,832 = 194.8 | STATED (modern) | 2021, 92 ft barge |
| Towpath tractor | Rebase on the absolute 1958 lorry figure, £40.16 a vehicle-year at 1900 money, with the duty difference stated | 1.95d x 26,000 = 211.25; x 100 / 526 = 40.16 | DERIVED (analogue) | 1958, 26,000 miles a year |

Two ordering rules follow from the sources:

1. **The overhaul fields take the dry-docking, not `fixed_cost`.** W7 and W8 both keep dry-docking
   as its own head; the engine charges heavy works through
   `initial_overhaul_cost`/`max_overhaul_cost`. A value taken from W6 or W9 must not be multiplied
   up to cover docking as well.
2. **A band is not a series.** The coastal band £788-£1,152 is one fleet's three years, not three
   class values; the differentiation between a 200 GT puffer and a 2,000 GT cross-channel steamer
   must come from the tonnage driver, not from assigning the band's ends to the rows.

## 9. What remains `UNAVAILABLE`, and the route to close it

1. **A British deep-sea repair account split into routine and docking, 1880-1960.** The P&O ships'
   cost and repair ledgers at Royal Museums Greenwich (P&O/5, 1855-1859 and 1864-1941) hold
   per-voyage repair costs. A Chamber of Shipping repair return would serve equally.
2. **The maintenance/depreciation split inside the 1955 British Transport shipping head.** The
   British Transport Commission *Report and Accounts* for 1955 (HMSO) is the next document; the
   1956 *Facts and Figures* booklet summarises the two together.
3. **A working narrowboat or wide barge repair account.** The Grand Union Canal Carrying Company
   books at the Canal & River Trust (BW58/3/1/7 and BW58/3/1/11) and the Fellows Morton & Clayton
   docking book (BW118) are the named route. The Royal Commission on Canals and Inland Navigations
   (1906-1911) volumes include canal-company returns with repairs to boats; volumes 1 and 3-12 are
   full-view at HathiTrust (`https://catalog.hathitrust.org/Record/100007410`) and the set is held
   at the Canal & River Trust (BW196/1/1), but neither was readable this session.
4. **A 1900 trading sailing barge's annual account.** The Society for Sailing Barge Research and the
   surviving barge trusts hold the accounts; the modern trust figures (W11, W12) are the only
   measured numbers found.
5. **A hovercraft purchase price after 1983.** Griffon Hoverwork and Hovertravel are the sources; the
   AP1-88 and BHT prices are not published in any page read this session.
6. **A rowed ferry skiff's capital.** No price for a 16-20 ft open boat at 1900 was found; the six
   fits need one measured hull price.
7. **The 1814 *Industry*'s actual build price.** The two contemporary statements (W15, W16) bound it
   to £3,550-£4,250 at 1900 money; a shipbuilder's account or the Cochrane & McTaggart papers would
   replace the bound with a measurement.

## 10. Arithmetic appendix

Every conversion used above, in one place, so that a reader can reproduce it.

```
Capital:      GBP1900 = cost x 0.00049539
Upkeep:       GBP1900 a year = fixed_cost x 0.01188936
Share:        per cent of capital a year = fixed_cost x 24 / cost x 100
Deflation:    GBP1900 = nominal x 100 / index(year)

W1  SR.N6:    20.175 x 2,000 = 40,350;  40,350 x 100 / 709 = 5,691
              40,350 / 150,000 = 26.9 per cent
W2  SR.N4:    120.246 x 2,000 = 240,492;  240,492 x 100 / 709 = 33,920
              240,492 / 1,750,000 = 13.7 per cent
W3  HM.2:     5.586 x 2,000 = 11,172;  11,172 x 100 / 709 = 1,576;  / 85,000 = 13.1 per cent
W4  VT.1:     43.579 x 2,000 = 87,158;  87,158 x 100 / 709 = 12,293;  / 500,000 = 17.4 per cent
W6  OpCost:   162,196 x 0.6122 = 99,296;  99,296 x 100 / 7,774 = 1,277
              162,196 / 28,909 = 5.61 USD a dwt;  1,277 / 28,909 = 0.0442 GBP1900 a dwt
W9  BR 1955:  2,564,000 / 112 = 22,893;  22,893 x 100 / 468 = 4,892
              2,564,000 / 65,844 = 38.94;  38.94 x 100 / 468 = 8.32
Ferry:        36,500,000 / 35 = 1,042,857;  1,042,857 x 100 / 14,825 = 7,035
Manxman:      78,000,000 x 100 / 13,407 = 581,786   (vehicle purchase index)
W11 Cabby:    25,000 x 100 / 12,832 = 194.8
W12 Albion:   455 x 100 / 83 = 548;  40,000 x 100 / 9,212 = 434
W13 IWAAC:    600,000 / 25,000 = 24;  24 x 100 / 1,179 = 2.04
W14 lorry:    1.95 x 26,000 / 240 = 211.25;  211.25 x 100 / 526 = 40.16
W15 Bell:     4,000 x 100 / 94 = 4,255
W16 Bain:     20,000 / 350 = 57.14 a ton;  20,000 x 100 / 111 = 18,018;  18,018 / 350 = 51.5 a ton
W17 Grantham: 100 / 10 = 10 per cent;  100 / 12 = 8.3 per cent
W18 GH-2008:  2,000,000 x 100 / 769 = 260,078
Narrowboat:   850 x 100 / 12,521 = 6.79
Cambria:      1,895 x 100 / 92 = 2,060
Industry:     69 x 57.14 = 3,943;  3,943 x 100 / 111 = 3,552
              4,000 x 100 / 94 = 4,255
```

## 11. Audit note

The theory-of-mind audit was performed on this document. Terms that carry a project meaning are
defined in section 2 or linked to the document that defines them: `fixed_cost`, `runningcost`,
routine upkeep, dry-docking, refit, gross tonnage, net registered tonnage, deadweight, block hour,
GBP1900, class and the claim tags. Every definite reference has an antecedent in the text: "the
study" is the Cranfield study introduced in section 5.1, "the fleet" is the 112-ship British
Transport fleet of W9 and W10, "the coastal band" is the three General Steam Navigation Company
years named at its first use. Every code
entity is named by its exact path: `New/boats/ps-industry.dat`, `boats/holds/mail-boot.dat`,
`New/config/prices.tab`, `fixed_cost`, `initial_overhaul_cost`, `max_distance_between_overhauls`.
Every figure states its source and its arithmetic, and every figure carried from an earlier
knowledge-base document names that document. The positive-prose rule is met by stating what each
source measures; the negative clauses that remain state a real limit of the evidence (what a source
excludes, what was not found), which is information the reader needs.

No `.dat` file and no `New/ai/index.md` was edited in producing this report.
