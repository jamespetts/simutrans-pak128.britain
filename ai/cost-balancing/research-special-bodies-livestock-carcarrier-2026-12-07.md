---
status: draft
verified: New ex-15 working tree, 2026-12-07 (research only; no .dat, .csv or index.md file changed)
---
# Purchase capital and routine upkeep add-ons for livestock and car-transporter road bodies

**Covers**: the extra purchase price (`cost`) and the extra annual routine upkeep (`fixed_cost`,
`runningcost`) that a livestock body or a car-transporter body carries over a general-freight body
of the same era, for the 38 `freight=livestock` and 11 `freight=Cars` vehicle sections in
`New/bus/`. It answers the gap left open by
[research-trailer-special-bodies](research-trailer-special-bodies.md) §3, which recorded both
classes as `UNAVAILABLE` with direction up. It does **not** apply any value to any `.dat` file.

Binding rule: [evidence-standards](../evidence-standards.md). Claim tags:
[claim-tags](../claim-tags.md). Recurring-cost rule:
[maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md). Unit arithmetic:
[conversion-chains](../conversion-chains.md).

## 1. The question in precise terms

Three engine fields are involved. Their quantities are quoted from the field register in
[evidence-standards](../evidence-standards.md):

| Field | Quantity as defined | Raw unit, and what one unit is worth in 1900 pounds |
|---|---|---|
| `cost` | "Purchase or construction price of the object itself, excluding crew, fuel and station staff." | One raw `cost` unit = **£1900 0.00049539** ([conversion-chains](../conversion-chains.md), "Vehicle purchase") |
| `fixed_cost` | "Monthly standing cost of the object itself." | One raw `fixed_cost` unit = **£1900 0.00099078 per game month**, so **£1900 0.01188936 per year** |
| `runningcost` | "Per-kilometre cost of the object itself at the start of the overhaul cycle." | One raw `runningcost` unit = **£1900 0.00005208 per kilometre** |

Terms used in this report, defined here because each has a special meaning:

- **GBP1900** is the money unit of the `.dat` file: the value of the pound sterling in the year
  1900. Every `.dat` money field holds a 1900 figure, and the engine multiplies it by an index
  from `New/config/prices.tab` for the current game year
  ([vehicle-cost-model](../vehicle-cost-model.md), "Engine scaling of the money fields").
- **The vehicle-purchase index** is the `vehicle purchase` series of `New/config/prices.tab`. The
  engine applies it to `cost`. It is therefore the deflator used in this report for every capital
  figure.
- **The general index** is the `general` series of `New/config/prices.tab`. The engine applies it
  to `fixed_cost` and `runningcost`. It is therefore the deflator used in this report for every
  upkeep figure.
- **A general-freight body** is a flatbed (platform), dropside, curtain-sided or box/van body: the
  body a haulier fits when the load is pallets, board, steel or general goods.
- **A livestock body** is a body with slatted or panelled sides, internal partitions, one or more
  animal decks and a loading ramp or tailboard, whose cargo is live animals.
- **A car-transporter body** is a body with a lower deck, an upper deck, wheel chocks or straps and
  a loading ramp or hydraulic lift, whose cargo is cars.
- **The add-on** is the difference between the value for the specialist body and the value for the
  general-freight body on the same chassis. It is the quantity this report researches. It is not
  the whole body price, and it is not the whole vehicle price.
- **A class** is "a group of like vehicles within a waytype and traction type that share the
  maintenance regime, duty, era and technology that determine the field quantity"
  ([evidence-standards](../evidence-standards.md), "What a class is"). The classes used below are
  the six body classes in §9.
- **The reference duty** is 40,000 kilometres a vehicle-year, the road split reference in
  [vehicle-cost/mean-annual-distance](../vehicle-cost/mean-annual-distance.md) (row "Lorries",
  grade `ESTIMATE`). It converts an annual money figure into a `runningcost` increment. It is a
  split reference, not a measured fleet distance, and every per-kilometre figure below changes in
  inverse proportion to it.
- **C&D** is cleansing and disinfection: the wash-down and chemical treatment a livestock vehicle
  must receive after carrying animals.
- **LOLER** is the Lifting Operations and Lifting Equipment Regulations 1998. A **thorough
  examination** is the statutory inspection LOLER requires of lifting equipment.
- **A rung** is one era value in a ladder of values for one quantity, in the sense of
  [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md).

## 2. The objects in scope, as the checked-out data holds them

`[CODE New ex-15 working tree, 2026-12-07]` A scan of every `*.dat` file in `New/bus/`, splitting
each file at its `-----` section separators and reading the `name`, `freight`, `intro_year`, `cost`,
`fixed_cost`, `runningcost`, `payload` and `weight` keys of each `obj=vehicle` section, returns:

- **38 vehicle sections with `freight=livestock`**, plus one non-vehicle section,
  `LivestockDrover` (`freight=livestock`, `intro_year=1700`), which is a drover, not a truck, and is
  outside this report.
- Of the 38, **28 were introduced in 1857-1947** and **10 in 1955-2002**. A count of 26 and 12 for
  the same two eras, from which this research was commissioned, is not reproducible from the data;
  the data's split is the one used below.
- **11 vehicle sections with `freight=Cars`**, introduced 1913-1987.

Two facts about the current values govern how a recommendation must be expressed:

1. **Every body fit of one chassis family carries identical money values.** In
   `New/bus/standard-artics.dat`, the 1978 sections `StandardArticTrailerBulk`, `Long`, `Piece`,
   `Cool`, `Livestock`, `Fluid`, `Cars` and `Mail` all carry `cost=724683`, `fixed_cost=371` and
   `runningcost=6`. The same holds in `large-artics.dat` (1987), `scammell-1955-artic.dat` (1955),
   `daf-lf.dat` (2002) and the rigid lorry files. The `cost` line in each carries the comment "A47
   road asset-family unification 2026-12-07: aligned to <sibling>".
2. **The vehicle purchase index cannot reproduce a falling real price.** The pakset's own 1987
   semi-trailer value, £359 GBP1900, re-inflates at index 3958 to about £14,200 nominal, and its
   2002 value of £328 re-inflates at 6832 to about £22,400 nominal; a new 2026 13.6 m curtainsider
   is about £28,000 nominal, which the index would place at £190 GBP1900. The same physical article
   therefore carries a different 1900 value in each era. This is why the recommendation in §9 is
   expressed first as a **percentage of the section's own `cost`**, which is era-neutral, and only
   second as a GBP1900 amount.

The asset-family rule in [vehicle-cost/asset-families](../vehicle-cost/asset-families.md) gives
"one hull, airframe or body sold in several cargo or livery fits… one capital". A livestock body and
a curtainsider are **different bodies**, not different fits of one body, so differentiating them does
not break that rule; the chassis, cab and bogie remain one asset. §11 states the obligation this
creates for the pass.

## 3. Method, deflators and access record

### 3.1 Which index deflates which figure

`New/config/prices.tab` is the sole authority for both series, and the assignment is fixed by the
engine, not chosen here ([vehicle-cost-model](../vehicle-cost-model.md), "the series differ by
type"): `cost` takes `vehicle purchase`; `fixed_cost` and `runningcost` take `general`. Consistency
therefore requires that a 1959 body price be deflated with `vehicle purchase` (giving a `cost`
increment the engine will re-inflate with the same series) and a 1959 annual repair cost be deflated
with `general`. Mixing the two would put a 19 per cent error into a 1959 figure, because the two
series stand at 442 and 528 in that year.

A consequence worth stating: the body prices below are construction prices (steel, aluminium,
timber, labour, paint), while `vehicle purchase` is Feinstein's railway-rolling-stock index for
1856-1938 and Blue Book gross fixed capital formation for vehicles, ships and aircraft after 1965
(the comment block above the `vehicle purchase` line of `New/config/prices.tab`). The body deflator
is therefore a proxy, and the residual error is folded into the bands in §10 rather than hidden.

### 3.2 Access record

- Exa web search (`websearch`) was live on 2026-12-07 and returned results on every query.
- Archive article pages at `archive.commercialmotor.com` were **readable in full** by exact URL on
  2026-12-07, including their body text. This differs from the 2026-11-30 record in
  [research-trailer-special-bodies](research-trailer-special-bodies.md) §Method, which found the
  archive behind an AWS WAF challenge.
- **Access failure**: *Commercial Motor*, 1 April 1960, "The Cost of Carrying Cars" ends on page
  74 with "(Continued on page 273)". Two attempts to fetch
  `/article/1st-april-1960/273/the-cost-of-carrying-cars` and `/272/...` returned HTTP 404. The
  running-cost table, which would have given a measured car-transporter maintenance rate per mile
  for 1960, was **not obtained**. This is recorded rather than worked around.
- **Access failure**: the fee for a livestock vehicle approval inspection is not published.
  `logistics.org.uk` advertises "£60 off of the full price of selected inspections" without stating
  the full price, and Defra's own scheme document says only that inspection "is self financing" and
  that designated bodies "may therefore make a reasonable charge"
  (source table). No fee is used below.
- **Access failure**: no UK supplier publishes a new-build price for a 13.6 m multi-deck livestock
  semi-trailer. Houghton Parkhouse and Plowman both price on application; the highest-value
  livestock prices found are asking prices for used vehicles (§5). The livestock trailer capital
  add-on therefore rests on the 1959 and 1984 rigid anchors plus the 2026 asking-price band, and is
  graded `ESTIMATE`, not `DERIVED`.

## 4. Deflators, quoted exactly from `New/config/prices.tab`

`[CODE New ex-15 working tree, 2026-12-07]` Values are read from the `vehicle purchase` and
`general` lines of `New/config/prices.tab` (file last updated 2026-11-23). "Deflator" is
`100 / index`: multiply a nominal figure of that year by it to obtain GBP1900.

| Source year | `vehicle purchase` | `general` | Capital deflator (× to GBP1900) | Upkeep deflator (× to GBP1900) |
|---|---|---|---|---|
| 1857 | 89 | 109 | 1.1236 | 0.9174 |
| 1900 | 100 | 100 | 1.0000 | 1.0000 |
| 1906 | 92 | *interpolated 101.8* | 1.0870 | 0.9823 |
| 1911 | 91 | *interpolated 106.0* | 1.0989 | 0.9434 |
| 1913 | 98 | 107 | 1.0204 | 0.9346 |
| 1924 | 140 | 202 | 0.7143 | 0.4950 |
| 1931 | 124 | 180 | 0.8065 | 0.5556 |
| 1933 | 125 | 172 | 0.8000 | 0.5814 |
| 1934 | 125 | 172 | 0.8000 | 0.5814 |
| 1947 | 260 | 314 | 0.3846 | 0.3185 |
| 1955 | 391 | 468 | 0.2558 | 0.2137 |
| 1959 | 442 | 528 | 0.2262 | 0.1894 |
| 1960 | 448 | 534 | 0.2232 | 0.1873 |
| 1963 | 478 | 587 | 0.2092 | 0.1704 |
| 1964 | 491 | 607 | 0.2037 | 0.1647 |
| 1966 | 503 | 660 | 0.1988 | 0.1515 |
| 1973 | 843 | 1016 | 0.1186 | 0.0984 |
| 1975 | 1227 | 1465 | 0.0815 | 0.0683 |
| 1984 | 3210 | 3824 | 0.0312 | 0.0262 |
| 1987 | 3958 | 4370 | 0.0253 | 0.0229 |
| 2002 | 6832 | 7555 | 0.0146 | 0.0132 |
| 2016 | 10200 | 11279 | 0.0098 | 0.0089 |
| 2023 | 13407 | 14825 | 0.0075 | 0.0067 |
| 2024 | 13845 | 15309 | 0.0072 | 0.0065 |
| 2025 | 14295 | 15807 | 0.0070 | 0.0063 |
| 2026 | 14724 | 16281 | 0.0068 | 0.0061 |

The `general` line has no entry for 1906 or 1911; the engine interpolates linearly between the
listed years (`get_inflation_adjusted_price`, [vehicle-cost-model](../vehicle-cost-model.md)). The
two italic values are that interpolation and are marked `DERIVED`; every other value in the table is
read directly from the file.

## 5. Source table

Every row was read on a fetched page on 2026-12-07 unless marked "carried". "As stated" means the
figure is quoted as the source gives it, in the money of the stated year.

| Year | Subject | Figure as stated | Includes / excludes | Source | Claim tag |
|---|---|---|---|---|---|
| 1959 | 18-ft livestock body, aluminium against timber | "an 18-ft. aluminium body complete with ramp costs £1,175, compared with £640 for the wooden equivalent" | body only, with ramp, on a 5-7 ton chassis; excludes chassis and cab | *Commercial Motor*, 11 Sep 1959, "Banbury Hub of Lon[don]", pp. 70-73: https://archive.commercialmotor.com/article/11th-september-1959/70/banbury-hub-of-lon | MEASURED |
| 1959 | same article, weight and tyres | 18-ft body weight saving "around 1 ton 10 cwt"; "an average increase of 25 per cent. is obtained in tyre mileage"; 80,000 miles a set against 40,000 | operator claims, not audited figures | same | STATED |
| 1959 | livestock body upkeep regime | "thorough body washing at the main depot… with the aid of a Laycock high-pressure machine"; "body repairs usually being carried out on the premises"; Ministry inspectors examining 20 vehicles "on a scheduled basis of three vehicles a week" | regime only; no annual money figure | same | STATED |
| 1959 | 7-ton four-wheel chassis price | "the chassis would cost about £1,250" | chassis and cab | *Commercial Motor*, 21 Aug 1959, "Planning for Profit", p. 62: https://archive.commercialmotor.com/article/21st-august-1959/62/planning-for-profit | STATED |
| 1963 | factory platform and dropside body prices, 5-ton and 7-ton | 5-ton, 13 ft 4 in wb: chassis-cab £1,289; platform truck £1,391; dropside lorry £1,403 10s. 7-ton, 13 ft 4 in wb: chassis-cab £1,359; platform truck £1,485 10s; dropside lorry £1,500 | complete vehicles, so the body is the difference from the chassis-cab; timber construction | *Commercial Motor*, 22 Mar 1963, "Under the Floor by B.M.C.", p. 49: https://archive.commercialmotor.com/article/22nd-march-1963/49/under-the-floor-by-bmc | MEASURED |
| 1975 | 20-ft all-aluminium flat-platform body, 16-tonner | "The body costs £760, and with a timber floor cost would drop to just below £700." | body only; 6.1 m (20 ft) flat platform | *Commercial Motor*, 14 Nov 1975, "When a body meets a body", p. 56: https://archive.commercialmotor.com/article/14th-november-1975/56/when-a-body-meets-a-body-trevor-longcroft-in-kelvi | MEASURED |
| 1984 | hydraulic three-deck livestock body, 30.5 t eight-wheeler | "the chassis cost £40,000 and the Houghton's Parkhouse body (including the flat body underneath) cost a further £14,000. This Peter said is around £6,000 more than a conventional livestock body." | body including the flat platform beneath it; excludes chassis; steel frame, alloy panels, alloy floors, partitions and ramps | *Commercial Motor*, 11 Aug 1984, "Calmer pigs go to market in high style", p. 36: https://archive.commercialmotor.com/article/11th-august-1984/36/calmer-pigs-go-to-market-in-high-style | MEASURED |
| 1984 | same article, cost per mile and duty | the £6,000 premium is "about two pence per mile" over "four to five years"; the vehicle covers "60-70,000 miles a year" | a capital amortisation, not maintenance | same | STATED |
| 1960 | five-car double-deck car-transporter semi-trailer | "The special semi-trailer is reckoned to cost £2,200, and would provide accommodation on upper and lower decks for up to five cars." | semi-trailer only, with hydraulic gear; tractor separate at £1,500 plus £1,800 of special equipment | *Commercial Motor*, 1 Apr 1960, "The Cost of Carrying Cars", p. 74: https://archive.commercialmotor.com/article/1st-april-1960/74/the-cost-of-carrying-cars | STATED |
| 1964 | seven-Land-Rover car-transporter semi-trailer | "It is estimated that the price would be between £2,400 and £2,600." | Carter Engineering tandem-axle semi-trailer, 42 ft 7.75 in structure, rigid upper platform, electric lift | *Commercial Motor*, 15 May 1964, "Longer Carveyors", p. 42: https://archive.commercialmotor.com/article/15th-may-1964/42/longer-carveyors | STATED |
| 1966 | two-car car/transporter drawbar trailer | "Price: £335 ex works, full road lighting is extra." | complete trailer, 23 ft 5 in platform, 2.5 tons capacity, ramps stowed in the underframe | *Commercial Motor*, 30 Dec 1966, "Car carrier/transport loader", p. 31: https://archive.commercialmotor.com/article/30th-december-1966/31/car-carriertransport-loader | MEASURED |
| 1973 | car-transporter superstructure durability | superstructures are "vulnerable to fatigue failures produced by continual bouncing when the vehicle is running light" | qualitative; the maintenance consequence is not priced | *Commercial Motor*, 27 Jul 1973, "Catering for car carrier complexities", p. 80: https://archive.commercialmotor.com/article/27th-july-1973/80/catering-for-car-carrier-complexities | STATED |
| 1973 | equipment-variant premium | the Hoynor Mk VII is described as "costing £500 more than the Mk II standard seven-car transporter" | air suspension and a taller deck, not the whole superstructure | same | STATED |
| 2025 | new 13.6 m curtainsider semi-trailer | £26,995 + VAT, "as new… cancelled order" | 4.62 m height, BPW drum, ENXL curtains; excludes VAT | HTS Vehicle Sales: https://www.htsvehiclesales.co.uk/product/23399674/choice-of-14x-sdc-curtainsiders-2025-bpw-drum-4-62m | MEASURED (asking) |
| 2026 | new 13.6 m curtainsider semi-trailer | £30,907 ex VAT | Schmitz Cargobull, 39 t, 13.62 m, EN 12642 XL | via-mobilis listing: https://www.via-mobilis.co.uk/new/tautliner-semi-trailer/schmitz-cargobull/3-axles/ts-vi11267041 | MEASURED (asking) |
| 2025-2026 | UK 13.6 m curtainsider guide prices | "UK prices typically run £18,000 to £36,000"; SDC / Don-Bur / Cartwright / Montracon 13.6 m rows at £20,000-£30,000 | broker guide, not a quotation | Lendus, *Curtain Sider Trailer Finance*: https://lendus.co.uk/asset-finance/curtain-sider-trailer-finance/ | ESTIMATE |
| 2024-2025 | new 13.6 m car-carrier semi-trailer, 3 axles, 38 t | £62,555 ex VAT (€75,000) | Eroglu ERTRT, 28.5 t payload, 9.5 t empty, hydraulic winch; excludes VAT | market-truck.co.uk: https://www.market-truck.co.uk/eroglu-car-carrier-semi-trailer/3-axles-pyrenees-orientales/ts-vi10179965/new.html | MEASURED (asking) |
| 2025 | new car-carrier semi-trailer, 2 axles, 27 t | £73,662 ex VAT (€88,000) | 13.6 m, 10.38 t empty, "professional car carrier" | market-truck.co.uk: https://www.market-truck.co.uk/nc-car-carrier-semi-trailer/2-axles-gerona/ts-vi11420428/new.html | MEASURED (asking) |
| 2025 | new Lohr Eurolohr 1.53 car-carrier semi-trailer | €143,000 net | 8-9 cars, 2 axles, hydraulic ramps; European, not UK, price | autoline listing: https://auto-trader.pl/en/car-transporter-semi-trailer-Lohr-Eurolohr-1-53--a25112710565576920200.html | MEASURED (asking) |
| 2021 | 3.5 t livestock trailer, hydraulic-deck premium | Houghton-Parkhouse T35 12 ft twin axle £9,500; "adding the hydraulic deck system takes this up to £16,382". Bateson decks "+£675"; Falcon "decks add £1,175" | complete 3.5 t trailers, not HGV bodies; the deck is the only component comparable with a multi-deck HGV body | *Farmers Weekly*, 9 Apr 2021: https://www.fwi.co.uk/machinery/trailers/buyers-guide-4x4-towed-livestock-trailers-7-options | MEASURED |
| 2023 | used 26-ft Houghton Parkhouse cattle plus three-deck sheep container | winning bid £8,800 | container only, no chassis; used, auction | York Auction Centre, Aug 2023: https://ylcauctions.co.uk/lot-details/index/catalog/256/lot/170743/ | MEASURED |
| 2024 | used Plowman three-deck livestock box | £11,250 + VAT | used, 47 ft trailer | eBay listing 313633618704, Oct 2024: https://www.ebay.co.uk/itm/313633618704 | MEASURED (asking) |
| 2026 | livestock lorry asking prices, UK | "run from £9,500 to £159,950"; "bigger artic-class cattle wagons jump straight past £80,000" | asking prices, mixed VAT bases, mixed ages | CW Asset Finance, checked 28 Oct 2026: https://cwassetfinance.co.uk/hgv-truck-finance/livestock-lorry-finance/ | STATED |
| 2026 | livestock body condition driver | "Floor condition above all, constant washing and effluent attack the deck structure from underneath" | qualitative | same | STATED |
| 2002 | cleansing and disinfection at a Defra-approved centre | "This can cost up to £50/time" | an external C&D centre, per occasion; excludes the operator's own labour | *Farmers Weekly*, 15 Feb 2002: https://www.fwi.co.uk/news/clean-vehicle-rules-increase-haulage-costs | STATED |
| 2016 | C&D obligation | vehicle "thoroughly cleansed and disinfected after each load, and within 24 hours of delivery or before the next load"; pigs "before leaving the site of unloading"; "A vehicle wash facility must be available and useable" | duty only | Red Tractor, *Livestock Transport Standards* v3.0, standards BI.2, BI.2.1, BI.3: https://redtractorassurance.org.uk/wp-content/uploads/2021/08/LIVESTOCK_TRANSPORT_standards_JUN_2016_V11.pdf | STATED |
| 2018 | wash-down duration | "It can sometimes take up to 2½ hours to wash lorries, especially after four decks of sheep" | driver time only; no money | *The Scottish Farmer*, 12 Apr 2018: https://www.thescottishfarmer.co.uk/machinery/16154464.story-behind-iain-maceachen-transport/ | STATED |
| 2026 | livestock vehicle approval | certificate required for journeys over 8 hours; "valid for up to 5 years, or until you modify the vehicle in a way which affects animal welfare"; certifying bodies Logistics UK and NSF | regime only; no fee | GOV.UK, *Transporting animals in Great Britain*, updated 5 Jun 2026: https://www.gov.uk/guidance/transporting-animals-in-great-britain | STATED |
| 2011 | vehicle approval fees | "inspection and approval is self financing. Bodies designated to inspect and approve may therefore make a reasonable charge" | no fee published | Defra, *Road Vehicle (and Container) Certification in the UK*, §5.1: https://assets.publishing.service.gov.uk/media/5a78f6dced915d0422066bb8/vehicle-approval-scheme1103.pdf | STATED |
| 2026 | vehicle approval fee | none published; the only price signal is "£60 off of the full price of selected inspections" | — | Logistics UK, *Defra Vehicle Inspections*: https://logistics.org.uk/service/defra-vehicle-inspections-service/ | UNAVAILABLE |
| 2026 | LOLER interval | vehicle tail lifts are listed as lifting equipment; thorough examination "12 months, for all other lifting equipment" | interval only | HSE, INDG422, Tables 1 and 2: https://www.hse.gov.uk/Pubns/indg422.pdf | STATED |
| 2026 | LOLER examination price, mobile HGV tail lift | "expect £90-£150 per unit, with discounts for batch jobs of five vehicles or more" | examination only; defects quoted separately | TNS 365, 14 May 2026: https://www.tns365.com/news/tail-lift-loler-inspections-the-legal-minimum/ | MEASURED (vendor) |
| 2026 | LOLER and hydraulic labour rate | "£60 for LOLER inspection and weight test. Labour £45 per hour, or £40 per hour for account holders, plus parts." | examination and labour; parts separate | Complete Tail Lift Solutions: https://completetailliftsolutions.co.uk/blog/loler-vs-servicing-guide | MEASURED (vendor) |
| 2026 | LOLER price band, tail lifts | "£80 to £200" per examination | examination only | Lolerflow, 20 Apr 2026: https://www.lolerflow.co.uk/blog/loler-inspection-cost | ESTIMATE (vendor guide) |
| 2016 | general-freight semi-trailer upkeep, the base line | maintenance "GBP 4,002 a year (5.72 p/mile)"; capital GBP 22,488, at 70,000 miles a year | trailer only; tyres, depreciation, VED and insurance separate | carried from [research-trailer-special-bodies](research-trailer-special-bodies.md) (FTA *Managers' Guide* Oct 2016, reproduced in the WSP report) | STATED |

## 6. Derivation: the livestock capital add-on

### 6.1 The 1959 measured pair, and why it is the spine of the estimate

The 1959 pair is the only place in the record where a timber livestock body, an aluminium livestock
body and a standard body of the same year and size can be compared. Both livestock figures are for
an 18-ft body complete with ramp. Deflated with `vehicle purchase` at 442:

- timber body: £640 × 0.2262 = **£144.8 GBP1900**
- aluminium body: £1,175 × 0.2262 = **£265.8 GBP1900**
- the aluminium premium over timber: £535 × 0.2262 = **£121.0 GBP1900**

### 6.2 The standard-body comparator for 1959, which the 1959 article does not give

The 1959 article gives no platform price. The comparator is derived from the 1963 BMC factory
price list, which prices a chassis-cab, the same chassis with a platform truck body and the same
chassis with a dropside lorry body at one wheelbase. The body increment is the difference:

| 1963 model, 13 ft 4 in wheelbase | Chassis-cab | Platform truck | Body increment | Dropside lorry | Body increment |
|---|---|---|---|---|---|
| 5-ton, 5.1-litre diesel | £1,289 | £1,391 | £102 | £1,403 10s | £114 10s |
| 7-ton, 5.7-litre diesel | £1,359 | £1,485 10s | £126 10s | £1,500 | £141 |

`[LITERATURE:https://archive.commercialmotor.com/article/22nd-march-1963/49/under-the-floor-by-bmc]`
MEASURED. The conversion to an 18-ft body assumes the factory body on a 13 ft 4 in wheelbase
chassis is 14 ft long, and scales the increment linearly in length:

| Comparator | 1963, 18 ft | GBP1900 (÷ 478) |
|---|---|---|
| Platform, 5-ton basis | £131.1 | **£27.4** |
| Dropside, 5-ton basis | £147.2 | **£30.8** |
| Platform, 7-ton basis | £162.6 | **£34.0** |
| Dropside, 7-ton basis | £181.3 | **£37.9** |

`[DERIVED]` The assumption is load-bearing and is the largest single uncertainty in the 1959
comparison: a 14-ft basis gives £27-£38, a 16-ft basis gives £24-£33, and a 12-ft basis gives
£32-£44. The central comparator used below is **£33 GBP1900** for an 18-ft platform or dropside
body in 1959. A specialist bodybuilder's platform body would cost more than a factory body, which
would *reduce* the add-on; the direction is stated in §10.

### 6.3 The 1959 net add-on

| Body | Body, GBP1900 | Less the £33 platform comparator | Net add-on, GBP1900 | As a share of the complete 1959 outfit |
|---|---|---|---|---|
| Timber, 18 ft with ramp | £144.8 | £33 | **+£111.8** | 26.2% of £1,890 (chassis £1,250 + body £640) |
| Aluminium, 18 ft with ramp | £265.8 | £33 | **+£232.8** | 42.5% of £2,425 (chassis £1,250 + body £1,175) |

The outfit totals use the £1,250 chassis of *Commercial Motor*, 21 Aug 1959, for a 7-ton
four-wheeler. `[DERIVED]`

**Cross-check.** The 1934 `ThornycroftStagLivestock` carries `cost=1079960`, which is £535.0
GBP1900. Re-inflated at the 1959 index it is £535 × 4.42 = £2,365, against the £1,890 outfit the
1959 article describes for a 7-tonner. The two are the same order, which is all that can be claimed
at this precision. `[DERIVED]`

### 6.4 The 1984 three-deck body

`[LITERATURE:https://archive.commercialmotor.com/article/11th-august-1984/36/calmer-pigs-go-to-market-in-high-style]`
MEASURED. A Houghton's Parkhouse hydraulic three-deck body, including the flat platform beneath it,
cost £14,000 on a £40,000 30.5 t eight-wheeler chassis. The same article states that this is "around
£6,000 more than a conventional livestock body", so a conventional three-deck livestock body on the
same class of chassis is about **£8,000**. Deflated with `vehicle purchase` at 3210:

- hydraulic three-deck body: £14,000 × 0.0312 = **£436.1 GBP1900**
- conventional three-deck body: £8,000 × 0.0312 = **£249.2 GBP1900**
- hydraulic premium: £6,000 × 0.0312 = **£186.9 GBP1900**
- chassis: £40,000 × 0.0312 = **£1,246.1 GBP1900**

A 1984 flat platform body on the same chassis is not measured. Using £1,000-£1,500 nominal (the
1975 all-alloy 20-ft body of £760 re-inflated to 1984 and enlarged, `[DERIVED]`), the net add-on for
the conventional three-deck body is **£202-£218 GBP1900**, and for the hydraulic body **£389-£405
GBP1900**.

**This anchor is lower, as a share of the vehicle, than the 1959 anchor**: 13.5 per cent of the
£48,000 outfit against 26.2 per cent in 1959. The reason is visible in the two prices: between 1959
and 1984 the chassis price rose about 32-fold, from £1,250 to £40,000, while the body price rose
about 12-fold, from £640 to £8,000 — and the 1984 body is the larger, three-deck article. A
percentage of the vehicle's `cost` is therefore era-dependent, and §9 gives separate percentages for
the timber era and the aluminium era rather than one.

### 6.5 Modern UK prices

Measured: a new 13.6 m car-carrier semi-trailer at £62,555 ex VAT against new 13.6 m curtainsiders at
£26,995 and £30,907 (§7.2). For livestock, no new-build price is published. The best available
brackets are:

- **Used, container only**: a 2023 auction of a 26-ft Houghton Parkhouse cattle plus three-deck sheep
  container realised £8,800; a 2024 asking price for a three-deck Plowman box was £11,250 + VAT.
- **Used, complete**: a 2016 four-deck Houghton Parkhouse unit was advertised at £77,000; CW Asset
  Finance records that "bigger artic-class cattle wagons jump straight past £80,000" in October 2026.
- **The 3.5 t analogue**: the only published component price is the hydraulic deck itself, £675
  (Bateson) to £1,175 (Falcon) on a 14-ft trailer, and £6,882 for the Houghton-Parkhouse T35's deck
  (£16,382 less £9,500). These are one-tenth the scale of an HGV body and cannot be transferred.

`[ESTIMATE]` A new 13.6 m triple-deck livestock semi-trailer in 2026 costs £55,000-£80,000. The
lower bound is 1.8 times a £30,907 curtainsider and the upper bound 2.6 times a £26,995 one; the
band is set by the used asking prices above and by the 1984 ratio of a hydraulic three-deck body to
its chassis (£14,000 to £40,000). The corresponding add-on over a general-freight trailer is
**£24,000-£53,000 nominal 2026**, or **£164-£322 GBP1900** after deflation at 14724.

## 7. Derivation: the car-transporter capital add-on

### 7.1 The measured historical semi-trailers

| Year | Item | As stated | GBP1900 | Ratio to the pakset's general-freight semi-trailer of the same era |
|---|---|---|---|---|
| 1960 | Five-car double-deck semi-trailer with hydraulic gear | £2,200 | £491.1 | 1.52× the 1955 `Scammell1955TrailerPiece` (£322) |
| 1964 | Seven-Land-Rover tandem-axle semi-trailer | £2,400-£2,600 | £488.9-£529.6 | 1.52-1.64× the 1955 base |
| 1966 | Two-car drawbar car/transporter trailer, complete | £335 | £66.6 | a complete 2-car trailer, smaller than any pakset section |

`[DERIVED]` from the MEASURED/STATED figures in §5. The 1960 figure is described by the article as
"reckoned", so it is `STATED`; the 1964 figure is Carter's own estimate, also `STATED`.

The 1966 two-car trailer is the only measured price for the early 1-2 car class. At £66.6 GBP1900 it
is a complete 23 ft 5 in trailer with ramps, chocks and over-run brakes. Its platform is a flat deck
with wheel location and ramps, so the specialist element is small: the chassis, running gear and
lamps would account for most of the £66.6.

### 7.2 The modern ratio

`[DERIVED]` from the asked prices in §5:

| Comparison | Ratio | Differential |
|---|---|---|
| £62,555 car carrier against £26,995 curtainsider | **2.32×** | £35,560 → £241.5 GBP1900 |
| £62,555 car carrier against £30,907 curtainsider | **2.02×** | £31,648 → £209.9 GBP1900 |

The ratio is 1.52-1.64 in 1960-64 and 2.02-2.32 in 2025. The upward movement is consistent with the
change in the article itself: the 1960 unit was a two-deck five-car trailer with "hydraulic gear",
while the modern unit is a 13.6 m three-axle car carrier with a hydraulic winch and a 28.5 t
payload. The ladder in §9 uses a mid-value and states the band.

### 7.3 The early 1-car and 2-car flatbed class

`[ESTIMATE]` The specialist element is wheel chocks, lashing points, loading skids and, on the artic
trailers, a short upper ramp. The 1966 complete two-car trailer at £66.6 GBP1900 bounds the whole
article; a chock-and-ramp fitment on an existing flatbed is a small fraction of it. The
recommendation is +4% to +12% of the section's `cost`, central +7%.

## 8. Derivation: the routine upkeep add-on

### 8.1 The base line, and what the add-on must be measured against

The base line is the general-freight body's upkeep, which for a semi-trailer is carried by
[research-trailer-special-bodies](research-trailer-special-bodies.md) at the FTA 2016 line of
£4,002 a trailer-year, or **£35.5 GBP1900 a year** after deflation at 11279. The same document
records that the WSP special-body estimates (tipper 10.00 p/mile, moving-floor 12.00 p/mile against
the curtainsider 5.72 p/mile) are `ESTIMATE` figures whose method is not stated and which do not
resolve a body effect.

The add-on is therefore bounded by a physical argument that must be stated: **a body can only
contribute the part of a vehicle's upkeep that the body itself consumes.** For a semi-trailer that
is most of the line, because there is no engine, transmission or cab. For a rigid lorry it is a
minority of the line, because the chassis, engine, transmission, brakes and tyres dominate. The
recommendation applies that distinction: the semi-trailer add-ons are a large fraction of the base
line, the rigid-lorry add-ons a small one.

### 8.2 Livestock: the priced components

| Component | Evidence | Nominal | GBP1900 |
|---|---|---|---|
| C&D at an external centre, per occasion (upper bound) | "up to £50/time", 2002 | £50 | £0.66 |
| C&D consumables at an in-house wash, per occasion | not measured. The £50 external charge covers the centre's labour, plant, water, chemical, effluent disposal and margin; the consumable element alone is taken as 15-25% of it | £7.50-£12.50 | £0.10-£0.17 |
| Wash-down duration, for the driver-time check | "up to 2½ hours… after four decks of sheep", 2018 | — | driver time is charged through `config/staff.tab`, **not** through these fields |
| Vehicle approval inspection | 5-year certificate; fee not published | — | `UNAVAILABLE` |
| Floor, deck, ramp and partition repair | "constant washing and effluent attack the deck structure from underneath"; 1959 in-house body repairs; 1959 report that horses' shoes damage aluminium ramps | not measured | `UNAVAILABLE` |

`[DERIVED]` The C&D term, at 120-400 loads a year, is £900-£5,000 nominal 2002, or **£11.9-£66.2
GBP1900 a year** after deflation at 7555; at the external-centre rate the same range is £6,000-£20,000
nominal 2002, or **£79-£265 GBP1900**, which is why the in-house route is the one used. The central
value of about £26 assumes 250 loads at about £8 of consumables a load. The repair term is unmeasured
and is carried as an allowance inside the bands of §9.2 rather than as a separate number.

The whole livestock add-on therefore turns on two unmeasured quantities: **how many loads a year the
vehicle does**, and **how much of the wash is consumable rather than labour**. That is stated as the
primary uncertainty in §10.

For a **rigid lorry** the same per-load terms apply, but the body is a smaller share of the vehicle's
total upkeep (§8.1), so the recommended add-on is lower than the semi-trailer's.

### 8.3 Car carrier: the priced components

| Component | Evidence | Nominal 2026 | GBP1900 |
|---|---|---|---|
| LOLER thorough examination, 12-monthly | £90-£150 mobile per unit; £80-£200 band; £60 minimum | £60-£200 | £0.37-£1.23 |
| Hydraulic service labour | £40-£45 an hour, plus parts; a deck system with rams, hoses, a power pack and a winch takes an estimated 6-12 hours a year | £240-£540 labour | £1.5-£3.3 |
| Hydraulic parts: hoses, seals, ram repairs | not measured; allowance | £150-£400 | £0.9-£2.5 |
| Deck, ramp, lashing and winch repair | superstructures "vulnerable to fatigue failures produced by continual bouncing when the vehicle is running light" (1973); allowance | £400-£1,200 | £2.5-£7.4 |
| **Total** | | **£850-£2,340** | **£5.2-£14.4** |

`[DERIVED]` with two `ESTIMATE` allowances (the hours a year and the parts). The measured part is
the LOLER fee and the labour rate; the measured part alone is £0.37-£4.5 GBP1900 a year and is the
floor. Note how small the statutory fee is once deflated: the whole LOLER examination is worth less
than one pound of 1900 money a year. The dominant term is the unmeasured hydraulic and deck repair
allowance.

### 8.4 What is deliberately excluded

- **Driver wash-down time.** Two and a half hours a wash is crew time. Crew wages are charged from
  `config/staff.tab` by staff type and year and are explicitly outside the vehicle money fields
  ([vehicle-cost-model](../vehicle-cost-model.md), "What these costs exclude"). Charging it again in
  `fixed_cost` would double-count it.
- **Vehicle excise duty, insurance, tyres and fuel.** All are charged elsewhere or are unaffected by
  the body.
- **The vehicle approval fee**, which is unpublished.
- **Capital.** Nothing in this section is a share of the purchase price; that rule is
  [maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md).

## 9. Recommended add-on table

Everything below is a **proposal for the user's approval**, not an applied value. The grade of every
row is stated. A value is refused by the application gate unless the approval is recorded
([evidence-standards](../evidence-standards.md), "Application gate").

### 9.1 Capital add-on to `cost`

Apply the percentage to each section's **existing** `cost`. The GBP1900 column gives the amount this
produces at the band's reference section, so the user can see the magnitude without running the
arithmetic; the raw column is `GBP1900 ÷ 0.00049539`, rounded to the nearest thousand.

| Class | Members (this is the whole class) | Add-on, % of `cost` | Band | GBP1900 at the reference section | Raw `cost` increment | Grade |
|---|---|---|---|---|---|---|
| **L1** Livestock, timber container on a drawbar trailer | `EagleTrailerLivestock` 1857; `lorry-trailer-early-livestock` 1900; `lorry-trailer-5t-livestock` 1907; `ScammellMechHorseTrailerLivestock` 1934 | **+18%** | 12-25% | +£16 (£87) to +£44 (£242) | +32,000 to +88,000 | ESTIMATE |
| **L2** Livestock, timber container on a rigid chassis | the **24** sections of 1900-1947 that are not one of the four L1 trailers: `ThornycroftWagonLivestock` 1900; `leyland-class-b-livestock` 1901; `leyland-class-h-livestock` 1905; `SentinelStandardLivestock` and `sentinel-standard-6t-livestock` 1906; `FodenCompoundLivestock` and `leyland-class-f-livestock` 1911; `ThornycroftBTLivestock` 1913; `leyland-class-f2-livestock` 1919; `super-sentinel-livestock` 1923; `ThornycroftQArticLivestock` and `ThornycroftQRigidLivestock` 1924; `SentinelDGLivestock` and `sentinel-dg6-livestock` 1928; `ThornycroftQCLivestock`, `sentinel-dg4-pneumatic-livestock`, `sentinel-dg6-pneumatic-livestock`, `super-sentinel-pneumatic-livestock` and `yorkshire-steam-wagon-wh-livestock` 1931; `SentinelSLivestock`, `ThornycroftAmazonLivestock` and `sentinel-s6-livestock` 1933; `ThornycroftStagLivestock` 1934; `LeylandCometLivestock` 1947 | **+26%** | 18-33% | +£101 (£388) to +£206 (£791) | +204,000 to +415,000 | DERIVED from the 1959 measured pair |
| **L3** Livestock, aluminium multi-deck on a rigid chassis | `ScammellRoutemanLivestock` 1955; `MorrisFGLivestock` 1960; `LeylandGLivestock` 1975; `LeylandRoadrunnerLivestock` 1984; `LeylandDAF65Livestock` 1986; `DAFLFLivestock` 2002 | **+42%** | 25-55% | +£105 (£250) to +£279 (£665) | +212,000 to +564,000 | DERIVED from the 1959 measured pair |
| **L4** Livestock, aluminium multi-deck semi-trailer | `Scammell1955TrailerLivestock` 1955; `ScammellCrusaderTrailerLivestock` 1968; `StandardArticTrailerLivestock` 1978; `LargeArticTrailerLivestock` 1987 | **+60%** | 40-90% | +£139 (£232) to +£215 (£359) | +281,000 to +435,000 | ESTIMATE |
| **C1** Car carrier, 1-2 car flatbed with chocks and ramps | the 7 sections of 1913-1947: `ThornycroftBTCars`; `ThornycroftQArticCars`; `ThornycroftQRigidCars`; `ThornycroftQCCars`; `ThornycroftAmazonCars`; `ThornycroftStagCars`; `LeylandCometCars` | **+7%** | 4-12% | +£8 (£112) to +£40 (£565) | +16,000 to +80,000 | ESTIMATE |
| **C2** Car carrier, multi-deck hydraulic semi-trailer | `Scammell1955TrailerCars` 1955; `ScammellCrusaderTrailerCars` 1968; `StandardArticTrailerCars` 1978; `LargeArticTrailerCars` 1987 | **+85%** | 60-120% | +£197 (£232) to +£305 (£359) | +398,000 to +616,000 | DERIVED from the 1960/1964 and 2025 ratios |

Worked examples, so that the arithmetic can be checked:

| Section | Existing `cost` | GBP1900 now | Increment | New `cost` | New GBP1900 |
|---|---|---|---|---|---|
| `DAFLFLivestock` (2002) | 662,106 | £328.0 | +42% = +278,085 | 940,191 | £465.8 |
| `ThornycroftStagLivestock` (1934) | 1,079,960 | £535.0 | +26% = +280,790 | 1,360,750 | £674.1 |
| `StandardArticTrailerLivestock` (1978) | 724,683 | £359.0 | +60% = +434,810 | 1,159,493 | £574.4 |
| `LargeArticTrailerCars` (1987) | 724,683 | £359.0 | +85% = +615,981 | 1,340,664 | £664.2 |
| `Scammell1955TrailerCars` (1955) | 649,995 | £322.0 | +85% = +552,496 | 1,202,491 | £595.7 |

**Consistency check on the last row.** £595.7 GBP1900 re-inflated at the 1955 index (391) is £2,329
nominal 1955, which is 5.9 per cent above the £2,200 that *Commercial Motor* reckoned for a
comparable five-car semi-trailer in 1960. `[DERIVED]` That is the strongest single check available
for the car-carrier ladder and it supports the +85% central value.

### 9.2 Annual routine upkeep add-on

`X` is the total add-on in GBP1900 a vehicle-year. The **fixed share** is the part carried by
`fixed_cost`; the remainder is carried by `runningcost` and spread over the 40,000 km reference
duty.

| Class | `X`, GBP1900/yr | Band | Recommended fixed share | `fixed_cost` increment | `runningcost` increment at 40,000 km/yr | Grade |
|---|---|---|---|---|---|---|
| **L1** Livestock, timber, drawbar trailer | **3** | 2-6 | 40% | **+101** | **+0.9** | ESTIMATE |
| **L2** Livestock, timber, rigid | **8** | 4-16 | 40% | **+269** | **+2.3** | ESTIMATE |
| **L3** Livestock, aluminium rigid | **12** | 6-25 | 40% | **+404** | **+3.5** | ESTIMATE |
| **L4** Livestock, aluminium semi-trailer | **25** | 12-50 | 40% | **+841** | **+7.2** | ESTIMATE |
| **C1** Car carrier, 1-2 car | **2** | 1-4 | 60% | **+101** | **+0.4** | ESTIMATE |
| **C2** Car carrier, multi-deck semi-trailer | **14** | 8-22 | 60% | **+707** | **+2.7** | DERIVED (measured fee and labour rate) / ESTIMATE (repair allowance) |

Arithmetic, so that it can be reproduced: `X` = 25 and a 40% fixed share give £10.00 fixed, and
10.00 ÷ 0.01188936 = 841.1, written 841; and £15.00 running, and 15.00 ÷ (40,000 × 0.00005208) =
15.00 ÷ 2.0832 = 7.20, written 7.2.

**The split choice, and its consequence.** The existing `.dat` pairs in this area already carry a
26 per cent fixed / 74 per cent running **money** split: `StandardArticTrailerLivestock` has
`fixed_cost=371` (£4.41 a year) and `runningcost=6` (£12.50 a year at 40,000 km), a 26/74 split;
`DAFLFLivestock` has 624 (£7.42) and 10 (£20.83), the same 26/74; `ThornycroftStagLivestock` has
1107 (£13.16) and 18 (£37.50), the same. `[CODE New ex-15 working tree, 2026-12-07]` The
fixed/per-kilometre pair encodes one duty ([vehicle-cost-model](../vehicle-cost-model.md), "Duty
identity"), so an add-on applied at a different split moves the pair's implied duty. Two options:

- **(a) Recommended, physically correct.** Apply at the split in the table above (40/60 for
  livestock, 60/40 for the car carrier), because the add-on's drivers are calendar-driven (LOLER,
  hydraulic service, the C&D facility) more than distance-driven. Re-run
  `New/ai/cost-balancing/validate_traction_maintenance.py` afterwards and record the new implied
  duty.
- **(b) Duty-neutral.** Apply at 26/74, which leaves every pair's implied duty unchanged. The
  increments then become: `X`=3 → +66 fixed, +1.1 running; `X`=8 → +175 fixed, +2.8 running;
  `X`=12 → +262 fixed, +4.3 running; `X`=25 → +547 fixed, +8.9 running; `X`=2 → +44 fixed, +0.7
  running; `X`=14 → +306 fixed, +5.0 running.

Option (a) is preferred; option (b) is the fallback if the duty check cannot be re-run in the same
pass.

## 10. Uncertainty bands and what would narrow them

| Value | Band | What sets the band | Evidence that would narrow it |
|---|---|---|---|
| L2 timber rigid +26% | 18-33% | the 14-ft assumption for the 1963 factory body, and whether a specialist bodybuilder's platform body would have cost more than a factory body | a 1959 bodybuilder quotation for an 18-ft platform or dropside body; *Commercial Motor*'s annual body-price feature for 1959 |
| L3 aluminium rigid +42% | 25-55% | the same assumption, plus the difference between the 1959 light 7-tonner and the 1984 30.5 t eight-wheeler, whose body was only 13.5% of the outfit | a 1955-1975 livestock body invoice on a 6-8 t chassis |
| L4 livestock semi-trailer +60% | 40-90% | no published new-build price for any UK multi-deck HGV livestock trailer | a Houghton Parkhouse or Plowman new-build quotation; a dealer price for a 13.6 m triple-deck trailer |
| C2 car carrier semi-trailer +85% | 60-120% | the ratio moved from 1.5-1.6 in 1960-64 to 2.0-2.3 in 2025, and the ladder sits between them | a 1970s-1980s car-transporter trailer price against a platform trailer of the same year |
| C1 early 1-2 car +7% | 4-12% | only the 1966 complete two-car trailer at £335 bounds the article | a period chock, ramp and lashing equipment price from a bodybuilder's list |
| C2 upkeep £14/yr | 8-22 | the 6-12 hours a year of hydraulic labour and the parts allowance are `ESTIMATE`; the LOLER fee and the labour rate are measured | a car-transporter operator's annual hydraulic service invoice, or a Transporter Engineering or Lohr service schedule with prices |
| L4 upkeep £25/yr | 12-50 | the load count (120-400 a year) and the consumable share of a wash (15-25% of the £50 external charge); the repair term is unmeasured | a livestock haulier's annual C&D consumable spend, and its body-repair account separated from chassis repairs |
| L1-L3 upkeep | see bands | the same two drivers, at a smaller body size and, for a rigid, against a larger base line | the same evidence as the L4 row |
| Every per-kilometre increment | ±inverse to duty | the 40,000 km reference duty is an `ESTIMATE` split reference | a measured livestock or car-transport fleet annual distance; the operator accounts named in [research-trailer-special-bodies](research-trailer-special-bodies.md) `## Escalation record` |

Three statements about direction, which the report can make with confidence:

1. **The capital add-ons are floors, not ceilings, for the specialist bodies.** Every anchor found
   compares a specialist body with a standard body and finds the specialist dearer. No source found
   a specialist body that was cheaper.
2. **The upkeep add-ons are floors.** Two of the components named in §8 — the vehicle approval fee
   and the body repair — are unpublished, so the value that can be built is a lower bound.
3. **The ratio of a car-transporter trailer to a general-freight trailer has risen over the period.**
   It was 1.5-1.6 in 1960-64 and 2.0-2.3 in 2025. A single ratio applied to the whole 1955-1987
   range misstates one end of it; the ladder in §9 splits the difference and the band records the
   spread.

## 11. Application notes and consistency obligations

These are obligations on any pass that applies §9, not part of the research itself.

1. **The overhaul fields move with `cost`.** `initial_overhaul_cost` and `max_overhaul_cost` are a
   share of capital for a trailer ([research-trailer-special-bodies](research-trailer-special-bodies.md)
   §5, 0.33 of capital at 10-12 years). If `cost` rises, those two fields must be recomputed for the
   same rows or the two become inconsistent. This is the first-order consistency rule of
   [consistency-equilibrium](../consistency-equilibrium.md).
2. **`max_running_cost` moves with `runningcost`.** The wear ceiling is a multiple of the base
   `runningcost` ([vehicle-cost-model](../vehicle-cost-model.md), "Obsolescence and wear"). Every
   row whose `runningcost` changes must have its `max_running_cost` re-derived, or the mean charged
   over the cycle changes by more than the intended amount.
3. **The asset-family record must name the body as a distinct asset.** The family rule gives one
   capital to "one hull, airframe or body sold in several cargo or livery fits"
   ([vehicle-cost/asset-families](../vehicle-cost/asset-families.md)). A livestock body and a
   curtainsider are different bodies, so the family's registry entry needs a body dimension; without
   it, the next unification pass will re-flatten the values, as the 2026-12-07 "A47 road asset-family
   unification" did.
4. **All body fits of one chassis family share one `cost` field, so the add-on cannot be a separate
   engine field.** There is no body-specific engine field. The choice is either to differentiate
   `cost` (this report's recommendation) or to leave the body undifferentiated and record the gap,
   which is the present state.
5. **No value here is applied until the user approves it.** Every `ESTIMATE` row needs an
   `approved_by` and `approved_date` before `dat_pass.py --require-evidence` will write it.

## 12. Open questions and unresolved access

1. What is the fee for a livestock vehicle approval inspection? Logistics UK and NSF both price by
   enquiry; the Defra scheme document states only that inspection is self-financing. A published
   schedule from either body would close it directly.
2. What does a new 13.6 m triple-deck livestock semi-trailer cost in the UK in 2025-2026? This is the
   single largest gap in the report. Both principal UK builders price on application.
3. What is the annual body-repair spend of a livestock haulier, separated from chassis and engine
   repairs? The 1959 article says repairs were done in-house, which is why no invoice appears in the
   trade press.
4. What does a car-transporter operator spend a year on hydraulic rams, hoses, winches and deck
   repairs? The LOLER fee and the labour rate are measured; the parts and hours are not.
5. The running-cost table of *Commercial Motor*, 1 April 1960, "The Cost of Carrying Cars", page 273,
   could not be fetched (HTTP 404 on two URL forms). A read of the printed page would give a
   measured 1960 car-transporter maintenance rate per mile, which would be the first direct
   measurement for class C2.
6. Do the 1959 Ministry examinations of Hill and Sons' 20 livestock vehicles measure welfare
   compliance or roadworthiness? The article does not say, and the answer decides whether they are
   an analogue for the modern vehicle approval inspection or for the annual test.
7. Is the ratio of a multi-deck livestock trailer to a curtainsider stable across the 1955-1987
   sections, or does it rise with deck count? The 1984 hydraulic premium of £6,000 on an £8,000
   body (a 75 per cent uplift for the hydraulic system alone) suggests that deck count and
   hydraulic operation, not length, are the dominant drivers. A price list with two deck counts
   would settle it.
