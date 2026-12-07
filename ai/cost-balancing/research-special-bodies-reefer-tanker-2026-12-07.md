---
status: draft
verified: primary sources read 2026-12-07 by the routes recorded in section 12; New/bus/ reading taken from the working tree on 2026-12-07
---
# Capital and routine-upkeep add-ons for refrigerated and tanker road bodies (Cool and Tanker/Oel)

**Covers**: the money by which a refrigerated/insulated body in `New/bus/` costs more to buy
and more to keep than the equivalent general-freight body on the same chassis, and the same
two quantities for a road-tanker body. It answers the request recorded as outstanding in
[research-trailer-special-bodies](research-trailer-special-bodies.md) §Verdict 1, 2 and 6: that
document measured the statutory *regimes* (ATP, ADR Chapter 6.8, PSSR) but left the transport
refrigeration plant, the tank-inspection prices and the tanker plant unmeasured.
Parent: [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md). Binding
rule: [evidence-standards](../evidence-standards.md). Claim tags: [claim-tags](../claim-tags.md).

This document records research only. It changes no `.dat` file and no `.csv` file.

## 1. Terms used in this document

- **Add-on**: the difference between the value a field should hold for a specialist body and the
  value it holds for the general-freight body on the same chassis. An add-on of zero means the
  two bodies are priced identically, which is the state of every row named here before this pass.
- **General-freight body**: a flatbed/platform, curtain-sided or box/van body — a load space with
  no plant and no statutory examination regime of its own. In `New/bus/` these are the rows with
  `freight=Bucher` (box), `freight=Bretter` (boarded flat) and `freight=Kohle` (bulk).
- **Cool body**: the refrigerated or insulated body. In `New/bus/` these are the rows with
  `freight=meat` and the rows with `freight=fish`, which share the `-cool` image set (verified:
  `eagle-trailers.dat` `EagleTrailerCool` uses `./images/eagle-wagon-cool_S...`).
- **Tanker body**: the liquid-carrying body. In `New/bus/` these are the rows with `freight=Oel`.
- **Refrigerated** means the body is cooled by a machine. **Insulated** means the body resists heat
  gain but carries no machine; before about 1950 the heat sink was a bunker of ice or solid carbon
  dioxide, replenished at each loading point.
- **TRU** (transport refrigeration unit): the engine-driven compressor set mounted on a
  refrigerated body. It is a separate machine from the vehicle: it burns its own fuel, has its own
  service schedule and, in the UK, its own statutory examination. Trade usage also calls it the
  *fridge unit* or *fridge motor*.
- **Donkey engine**: the small engine inside a TRU. The phrase distinguishes the TRU's engine from
  the vehicle's propulsion engine.
- **ATP**: the UN Agreement on the International Carriage of Perishable Foodstuffs and on the
  Special Equipment to be used for such Carriage. It sets construction and temperature standards
  and requires periodic certification of the equipment. The UK administration is the Driver and
  Vehicle Standards Agency (DVSA), with testing at Cambridge Refrigeration Technology and three
  named alternative sites.
- **ADR**: the European Agreement concerning the International Carriage of Dangerous Goods by
  Road. **ADR Chapter 6.8** governs the construction, inspection and testing of fixed tanks.
- **PSSR**: the Pressure Systems Safety Regulations 2000. A **written scheme of examination**
  (WSE) is the document PSSR requires before a qualifying pressure system is used; it fixes what
  is examined and how often. The interval is set per scheme by a competent person.
- **VTT** (vapour tightness test): the test of a petroleum tank's vapour space. It is required
  every three years under the dangerous-goods regulations and every two years for the **Safe
  Loading Pass** (SLP), an industry scheme that admits a vehicle to a fuel terminal.
- **Class**: a group of like vehicles within a waytype and traction type that share the duty, era
  and technology that determine the field quantity ([evidence-standards](../evidence-standards.md),
  "What a class is").
- **A**: the measured annual maintenance total of a class, in money per vehicle-year
  ([maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md), "Terms"). In this
  pakset A is written in **GBP1900**.
- **GBP1900**: pounds sterling expressed in the purchasing power of the year 1900. Every money
  figure in this document is converted to GBP1900 with `New/config/prices.tab` (§2). A nominal
  figure and its GBP1900 equivalent are always shown together, because a GBP1900 figure cannot be
  read back to a source year without the index.
- **Multiplier**: the factor by which the general-freight body's value is multiplied to obtain the
  specialist body's value. A multiplier of 2.00 means the specialist body's vehicle costs twice
  the general body's vehicle. The multiplier is scale-free, so it can be applied to a `.dat` value
  without knowing the pakset's internal money scale.
- **Standing share**: the fraction of an annual upkeep figure that does not depend on distance
  travelled. Statutory examinations and scheduled services recur on the calendar and are standing;
  panel damage and hose wear recur with distance.
- **Ex-VAT**: prices exclude value added tax, because a VAT-registered business reclaims it. All
  figures below are ex-VAT unless stated.

Field names used: `cost` (purchase price of the object), `fixed_cost` (standing upkeep per game
month), `runningcost` (upkeep per vehicle-kilometre), `initial_overhaul_cost` and
`max_overhaul_cost` (the money of a heavy works event).

## 2. Deflators from `New/config/prices.tab`

`New/config/prices.tab` holds two series used here. `general` is the general price index and is the
series the pakset applies to maintenance money. `vehicle purchase` is the nominal purchase price of
transport equipment and is the series the pakset applies to `cost` and `upgrade_price`. Both are
`1900 = 100`, and both are read directly from the file (line 20 for `general`, line 143 for
`vehicle purchase`).

**Every year cited in this document is a tabulated point in both series, so no deflator below is
interpolated.**

| Source year | `general` | `vehicle purchase` | Divisor to GBP1900 (`general` ÷ 100) |
|---|---:|---:|---:|
| 1750 | 56 | 47 | 0.56 |
| 1857 | 109 | 89 | 1.09 |
| 1900 | 100 | 100 | 1.00 |
| 1935 | 173 | 130 | 1.73 |
| 1953 | 440 | 372 | 4.40 |
| 1959 | 528 | 442 | 5.28 |
| 1975 | 1465 | 1227 | 14.65 |
| 1982 | 3483 | 2883 | 34.83 |
| 2016 | 11279 | 10200 | 112.79 |
| 2021 | 12832 | 11605 | 128.32 |
| 2025 | 15807 | 14295 | 158.07 |
| 2026 | 16281 | 14724 | 162.81 |

Reading: a nominal price in year *Y* is converted to GBP1900 by dividing by
`general(Y) / 100`. The 2026 dry-freight box trailer price used in §5.1 therefore becomes
`30 790 / 162.81 = GBP1900 189.12`.

Two warnings about this table.

1. **Maintenance money deflates on `general`, capital money on `vehicle purchase`.** The pakset
   makes that split deliberately: `prices.tab` line 144 records that no UK maintenance or repair
   price index exists before January 1987, so vehicle maintenance stays on the general index.
   Deflating a capital figure on `general` instead of `vehicle purchase` makes it too small by the
   ratio of the two series, `162.81 / 147.24 = 1.106` — 9.6 % in 2026.
2. **The pakset's raw `cost` field is not on the GBP1900 scale.** The `fixed_cost` field does
   convert at a documented rate: the existing rows carry the divisor in their own comments, for
   example `eagle-trailers.dat` `fixed_cost=197  # ... 0.25 x head / 0.01188936 = 197`, which
   fixes the rate at **0.01188936 GBP1900 per raw `fixed_cost` unit per year**. That divisor already
   contains the engine's monthly adjustment, which doubles the stored monthly figure — the
   adjustment `New/config/staff.tab` line 4 records as
   `calc_adjusted_monthly_figure (x2 at bits_per_month=22, meters_per_tile=125)`. The raw `cost`
   field has no equivalent published divisor in the tree, so this document gives the capital add-on
   **as a multiplier**, which needs none. The GBP1900 capital column is the deflated source price,
   for the record and for checking.

## 3. What is in `New/bus/` now

Read from the working tree on 2026-12-07. `[CODE New (working tree) 2026-12-07]`

| Family | Rows | Body variants | Split by era |
|---|---:|---|---|
| Cool (`freight=meat`) | 55 | meat | 34 introduced before 1950; 21 from 1950 |
| Cool (`freight=fish`, same `-cool` art) | 6 | fish | 6 introduced before 1950 |
| **Cool total** | **61** | | **40 before 1950; 21 from 1950** |
| Tanker (`freight=Oel`) | 31 | oil/fluid | 23 before 1950; 8 from 1950 |

The brief for this pass gave 60 Cool rows split 36/24 and 31 Tanker rows. The verified counts are
61 Cool rows split 40/21 and 31 Tanker rows. The difference is in the pre-1950 count, where the six
`freight=fish` rows carry the Cool body and belong in the family: `carts.dat` `CartCool` and
`wagons.dat` `WagonCool` and `stage-wagons.dat` `StageWagonCool` (all 1750),
`eagle-trailers.dat` `EagleTrailerCool` (1857), `lorry-trailers-early.dat`
`lorry-trailer-early-cool` (1900) and `lorry-trailers-5t.dat` `lorry-trailer-5t-cool` (1907).

The 31 Tanker rows divide into 24 rigid and 7 semi-trailer rows. The semi-trailers are
`eagle-trailers.dat` `EagleTrailerFluid` (1857), `thornycroft-q-artic.dat` `ThornycroftQArticFluid`
(1924), `thornycroft-amazon.dat` `ThornycroftAmazonFluid` (1933),
`scammell-1955-artic.dat` `Scammell1955TrailerFluid` (1955),
`scammell-crusader.dat` `ScammellCrusaderTrailerFluid` (1968),
`standard-artics.dat` `StandardArticTrailerFluid` (1978) and
`large-artics.dat` `LargeArticTrailerFluid` (1987).

**Every one of the 92 rows currently carries exactly the `cost`, `fixed_cost` and `runningcost` of
its general-freight sibling.** The comments say so: `# A47 road asset-family unification
2026-12-07: aligned to FordTransitPiece` in `ford-transit.dat`, `# ... aligned to
EagleTrailerBulk` in `eagle-trailers.dat`. The add-on this document recommends is therefore the
whole of the differential; no part of it is already present.

Chassis scale, from the same reading (payload in the pakset's units, introduction year):

- Cool light vans: `MorrisMinorCool` 1948 (payload 5), `MorrisLDCool` 1952 (12),
  `FordTransitCool` 1986 (11), `FordTransitConnectCool` 2002 (7).
- Cool rigid lorries: `sentinel-standard-6t-cool` 1906 (15), `MorrisFGCool` 1960 (10),
  `LeylandDAFCool` 1986 (13), `DAFLFCool` 2002 (13).
- Cool semi-trailers: `Scammell1955TrailerCool` 1955 (28), `ScammellCrusaderTrailerCool` 1968 (40),
  `StandardArticTrailerCool` 1978 (48), `LargeArticTrailerCool` 1987 (60).
- Tanker semi-trailers: `ThornycroftQArticFluid` 1924 (15), `Scammell1955TrailerFluid` 1955 (26),
  `ScammellCrusaderTrailerFluid` 1968 (42), `StandardArticTrailerFluid` 1978 (50),
  `LargeArticTrailerFluid` 1987 (62).
- Tanker rigids: `leyland-class-b-tanker` 1901 (4), `sentinel-dg6-tanker` 1928 (8),
  `LeylandT45ConstructorFluid` 1978 (32), `DAFCFRigidFluid` 2000 (30).

## 4. Source table

Every figure below was read on the page body rather than taken from a search snippet. The retrieval
route for each site — direct fetch, or the search API's page extraction — is recorded in §12,
because the route affects how much weight a figure carries.

### 4.1 Refrigerated capital

| Year | Subject | Figure as stated | Includes / excludes | Source | Tag / grade |
|---|---|---|---|---|---|
| 2026, page read 2026-12-07 | new refrigerated semi-trailer, Schmitz Cargobull SKO 24, mono-temperature, Thermo King SLXi 300 (diesel and electric), meat rails, ATP/FRC, 3 axles, 39 t, 8 630 kg empty | **GBP 64 755 ex-VAT** | complete new trailer with TRU; excludes tractor unit and VAT; listed by a Netherlands dealer, priced in GBP; the listing does not state the body length, and SKO 24 is the 13.6 m class | market-truck.co.uk listing 11508024: https://www.market-truck.co.uk/schmitz-cargobull-sko-refrigerated-semi-trailer/mono-temperature/3-axles-noord-brabant/ts-vi11508024/new.html | `[LITERATURE:<url>]` MEASURED (price as listed) |
| 2026, page read 2026-12-07 | new 13.625 m dry-freight box semi-trailer, Schmitz Cargobull Trockenfrachtkoffer Standard, 3 axles, 39 t | **GBP 30 790 ex-VAT** | complete new trailer, no TRU; excludes tractor and VAT | market-truck.co.uk listing 11563586: https://www.market-truck.co.uk/schmitz-cargobull-box-semi-trailer/3-axles-limburg/ts-vi11563586/new.html | `[LITERATURE:<url>]` MEASURED |
| 2026, page read 2026-12-07 | new 13.62 m curtain-sided semi-trailer, Schmitz Cargobull Curtainsider Standard, 3 axles, 39 t | **GBP 30 907 ex-VAT** | complete new trailer; excludes tractor and VAT | via-mobilis.co.uk listing 11267041: https://www.via-mobilis.co.uk/new/tautliner-semi-trailer/schmitz-cargobull/3-axles/ts-vi11267041 | `[LITERATURE:<url>]` MEASURED |
| 2026 (page dated 17 Jul 2025, updated 2026), fetched 2026-12-07 | UK light-van refrigerated conversion, cost decomposition | chiller van complete GBP 36 000-46 000; **conversion GBP 10 200-13 800**; freezer conversion GBP 13 800-16 800; dual-compartment conversion GBP 15 500-20 000; **chassis (Renault/Ford) GBP 17 000-22 000**; **refrigeration system GBP 7 800-11 600**; **75 mm GRP lining GBP 2 950-4 500**; compliance documents GBP 900-2 300; shelving GBP 1 200-3 250; livery GBP 800-1 400 | conversion excludes the base vehicle; the figure is a UK market band published by a UK converter, not an invoice | Glacier Vehicles, *How much does a Refrigerated Van cost*: https://www.glaciervehicles.com/vans/refrigerated/how-much-does-a-refrigerated-van-cost/ | `[LITERATURE:<url>]` STATED (published band) |
| 2026, read 2026-12-07 | UK refrigerated van, listed retail price, Renault Trafic L1H1 Advance SWB, chiller, Thermo King C150 | **GBP 28 995 ex-VAT** (freezer version GBP 30 995; L2H2 freezer GBP 35 995; Sprinter LWB chiller GBP 48 995) | complete converted vehicle; excludes VAT | CoolKit vehicle listing: https://www.coolkit.co.uk/vans/renault-trafic-l1h1-swb-chiller-bn39338/ | `[LITERATURE:<url>]` MEASURED (listed price) |
| 2026, read 2026-12-07 | UK panel van list price, Renault Trafic SL30 Blue dCi 130 Advance panel van MY26 | **GBP 30 300** as configured | Renault UK configurator price; the page does not state whether VAT is included, so this figure is **not** used in any arithmetic below | c2gweb.renault.com: https://c2gweb.renault.com/uk/pub/c/BACSk/AlFQ?embed=true | `[LITERATURE:<url>]` STATED, scope unresolved |
| 1935, fetched 2026-12-07 | insulated ice-cream van body, Eastern Carriage and Motor Works on a Fordson 2-ton chassis | construction described: "insulated by means of a 4-in. lining of kapok between the inner and outer shells", zinc inner lining of sides and roof, "floor of each compartment is of cork 4 ins. thick", roof bunkers holding 25-lb blocks of solid CO2 | no price given in the article | *Commercial Motor*, 7 Jun 1935, p. 49: https://archive.commercialmotor.com/article/7th-june-1935/49/new-insulated-vans-for-ice-cream-transport | `[LITERATURE:<url>]` STATED (construction only) |
| 1953, fetched 2026-12-07 | meat-van body construction and insulation materials | "The conventional insulation methods employ materials such as Onazote, Isoflex or Fibreglass"; aluminium floor "costs no more than one of 11-in. oak" | no body price given; a qualitative statement that the light-alloy floor is not dearer than oak | *Commercial Motor*, 3 Jul 1953, p. 59: https://archive.commercialmotor.com/article/3rd-july-1953/59/meet-for-meat-light-alloy-bodywork | `[LITERATURE:<url>]` STATED |
| 1959 | specialist body price against a plain body on the same chassis, Banbury livestock hauliers | "an 18-ft aluminium body complete with ramp costs GBP 1 175, compared with GBP 640 for the wooden equivalent" | body only, not chassis; the specialist body carries pens, decks and a ramp that an insulated body does not | carried from [research-trailer-special-bodies](research-trailer-special-bodies.md) source table (*Commercial Motor*, 11 Sep 1959, pp. 70-73) | STATED (as quoted); underlying `[LITERATURE:<url>]` |

### 4.2 Refrigerated upkeep

| Year | Subject | Figure as stated | Includes / excludes | Source | Tag / grade |
|---|---|---|---|---|---|
| 2026, fetched 2026-12-07 | UK van fridge-unit contract maintenance, CoolKit | **Basic from GBP 49.50 per van per month ex-VAT** (= GBP 594 a year): service and inspection, calibration certificate, refrigerant disposal. **Premium from GBP 67.50 per van per month** (= GBP 810 a year): the Basic scope plus breakdown repair, inclusive breakdown repair hours and 20 % discount on parts | per van; parts at a discount, not free; the page states the service covers "light commercial vehicle direct drive refrigeration units" and "truck & trailer diesel refrigeration units" but prices the package "per van" | CoolKit, *Refrigerated van repairs*: https://www.coolkit.co.uk/fridge-van-service-maintenance-repair/ | `[LITERATURE:<url>]` MEASURED (published price) |
| 2026 (page dated 17 Jul 2025, updated 2026), fetched 2026-12-07 | UK van refrigerated total cost of ownership, per van | **scheduled service GBP 1 800-3 600**; compliance renewal GBP 950-2 200; unplanned repair GBP 450-2 500; depreciation 22-35 % a year | the column heading is "1-3 Year (per van, GBP)", so the service band is **GBP 600-1 200 a year**; the scope is a van, not a trailer | Glacier Vehicles, as above | `[LITERATURE:<url>]` STATED |
| 2013-2026, page updated 29 Jan 2026, fetched 2026-12-07 | ATP examination and certification of a unit of equipment | **inspection GBP 90 ex-VAT and new certificate GBP 60 ex-VAT** per unit at Cambridge Refrigeration Technology; on the operator's own site, "inspection of up to 3 units together GBP 350", "each extra vehicle above 3 vehicles GBP 80", certificate GBP 60 each, weekend inspection GBP 100, tester travel "50 pence per mile"; "The initial certificate lasts for 6 years. You then need to get the vehicle or trailer retested every 3 years" | statutory examination and certificate only; excludes all repair work; applies to carriage to or from the 50 ATP countries, and "There are different rules if you're only transporting perishable food within the UK" | DVSA, *Get a vehicle approved to transport perishable food in or out of the UK by road*: https://www.gov.uk/guidance/atp-rules-on-carrying-perishable-foodstuffs-in-road-vehicles | `[LITERATURE:<url>]` MEASURED (fees), STATED (interval) |
| 2026, read 2026-12-07 | UK TRU service scope and frequency, GAH Transport Refrigeration | "A Plan 1 contract covers two scheduled services per year on your premises. All parts, labour and travel are included"; "All contracts are based on 50,000 miles per annum for Direct Drive Units and up to 2 hours travel time, per visit"; "current rates are available on request" | scope only, no price | GAH, *Transport Refrigeration Servicing*: https://gah.co.uk/transport-refrigeration-servicing/ | `[LITERATURE:<url>]` STATED |
| 2026, read 2026-12-07 | UK TRU and trailer service scope, Thermo King UK / Marshall Fleet Solutions | Gold Assist: "6 monthly inspections", "Standard annual servicing = 1XA + 1XB", annual F-GAS compliance, annual calibration. Platinum adds "repairs due to wear and tear mechanical failures", 24/7 breakdown, call-outs, parts and oils | scope only, no price; the page confirms that a trailer unit's upkeep is a separate contract from the trailer | Thermo King UK, *Dealer Service Contracts*: https://www.thermo-king.co.uk/services/dealer-service-contracts/ | `[LITERATURE:<url>]` STATED |
| 2021 | refrigerated trailer duty, Huntapac Produce | trailers on contract hire through TIP Trailer Services "with Marshall Fleet Solutions handling the Advancer refrigeration system service and maintenance support"; trial running profile "1,500 hours per annum" per unit | duty only; no price | carried from [research-trailer-special-bodies](research-trailer-special-bodies.md) (*Motor Transport*, 7 Jun 2021) | STATED |
| 2026, fetched 2026-12-07 | refrigerated trailer hire rate, UK hirer | **"FROM GBP 250 PER WEEK"**, including "Routine maintenance. Servicing. Normal tyre wear replacement. 24-hour national breakdown assistance. MOT." | hire rate, so it contains capital recovery as well as upkeep; short- and long-term; excludes fuel and driver | BS Trailers, *HGV Fridge Trailer Hire*: https://bstrailers.com/hire/hgv-trailer-hire/fridge-trailers/ | `[LITERATURE:<url>]` MEASURED (published rate) |
| 2026, fetched 2026-12-07 | curtain-sided trailer hire rate, same hirer, same inclusions | **"FROM GBP 140 PER WEEK"**, same inclusion list | as above | BS Trailers, *Curtainside Trailer Hire*: https://bstrailers.com/hire/hgv-trailer-hire/curtainsider-trailers/ | `[LITERATURE:<url>]` MEASURED |
| 2024 (survey to 30 Sep 2023) | scope note, RHA Cost Tables | operational overheads carry "maintenance and cleaning of tanker/refrigerated/garage equipment", outside the trailer repairs-and-maintenance line | scope only | carried from [research-trailer-special-bodies](research-trailer-special-bodies.md) | STATED |

### 4.3 Tanker capital

| Year | Subject | Figure as stated | Includes / excludes | Source | Tag / grade |
|---|---|---|---|---|---|
| 2026, post dated 2026-07-30, read 2026-12-07 | new alloy fuel-tanker semi-trailer, Kaessbohrer K.STB E 45 | **"Price: GBP 77 950 + VAT"**; 42 000 litres, six compartments of 7 000 litres, tare 5.5 t, BPW drum brakes, EMCO manholes, alloy wheels, "Available With or Without Pump" | complete new tanker semi-trailer; excludes tractor and VAT; sold by the UK Kaessbohrer dealer (M M Acquisitions, Preston); the post does not itemise barrel against running gear | MMA, sole UK Kaessbohrer dealer, LinkedIn post: https://www.linkedin.com/posts/kassbohrer-uk_kassbohrer-fueltanker-tankertrailer-activity-7488576684506386434-xdva | `[LITERATURE:<url>]` MEASURED (price as advertised) |
| 2026, page read 2026-12-07 | new fuel-tanker semi-trailer, Lider, 42 t gross | **GBP 33 498 ex-VAT** | complete new trailer; a budget imported brand, listed by a French dealer; **the listing does not state the barrel capacity** and does not state UK ADR fuel-distribution specification | via-mobilis.co.uk listing 9571704: https://www.via-mobilis.co.uk/new/oil-fuel-tanker-semi-trailer/lider/3-axles/ts-vi9571704 | `[LITERATURE:<url>]` MEASURED (price as listed), scope uncertain |
| 2026, read 2026-12-07 | UK rigid fuel-tanker build scope, Maine Group | "we can build you any configuration of tanker from 5000 ltr Mini tanker to 25,000 8 wheeler"; "Capacities from 1,500 l to 28,000 l"; "Single compartment to 5 or 6 compartments"; "Construction Material Aluminium or Steel"; EN 13094 and ADR; discharge by hose reel, metered or unmetered pump | scope only, quote-only; no price | Maine Group, *Rigid Fuel Tankers*: https://www.maine-group.com/products/rigid-fuel-tankers-33 | `[LITERATURE:<url>]` STATED |
| 2018 build, advertised 2026-12-07 | used rigid fuel tanker, DAF LF230 Euro 6 4x2, 18 000 kg plated, 13 000 litres aluminium, 4 compartments, gearbox-driven pumping | **GBP 22 750** | used vehicle at 290 876 km; a depreciated whole-vehicle price, not a body differential | Walker Movements ref. 35827: https://walkermovements.com/vehicle-pdf/419930/ | `[LITERATURE:<url>]` MEASURED (asking price), not usable as a new-price differential |
| 2015 build, advertised 2026-12-07 | the same specification, one year-group older | **GBP 15 450** | as above, 363 355 km | Gumtree listing by Walker Movements: https://www.gumtree.com/p/trucks/daf-lf250-euro-6-4x2-13-000-ltr-aluminium-fuel-tanker-2015-wv65-lhh/1805290123 | `[LITERATURE:<url>]` MEASURED (asking price) |
| 2026, read 2026-12-07 | new tanker, UK independent importer's specification sheet | 42 800 litres, 5182-grade aluminium, six compartments, "Full European Homologation and ADR compliance with full European Audit trail including X-ray map and insurance inspection tank testing. Full UK EI & SLP compliance"; price field shows "GBP 0.00" | specification only; the published price field is empty | Tankcare, *Fuel tank semi-trailer*: https://www.tank-care.com/product-page/fuel-tank-semi-trailer-1-x-ex-stock-uk-1-x-ex-stock-spain | `[LITERATURE:<url>]` STATED (specification); price UNAVAILABLE |

### 4.4 Tanker upkeep

| Year | Subject | Figure as stated | Includes / excludes | Source | Tag / grade |
|---|---|---|---|---|---|
| 2026, fetched 2026-12-07 | ADR vehicle certification | **"Initial inspection GBP 116"**, "Re-inspection within 14 days GBP 63", "Replacement certificate GBP 14", "New type approved artic tractor certificate GBP 28"; "The fees listed are in addition to the standard annual test fee"; "Vehicles and trailers need individual certification, so an articulated or drawbar combination will need 2 ADR applications ... You have to pay a fee for each part." | the vehicle's own ADR certification only; excludes tank inspection, excludes the annual test fee, excludes repairs | DVSA, *Specialist tests for lorries: ADR test*: https://www.gov.uk/specialist-tests-for-lorries/the-adr-test | `[LITERATURE:<url>]` MEASURED |
| current, read 2026-12-07 | tank inspection regime and one inspection body's accreditation | periodic testing "every six yearly" using gas or water; intermediate testing "up to three yearly ... however it is common industry practice to have this test carried out at two yearly intervals in line with the vapour tightness test"; VTT "necessary every two years" for the Safe Loading Pass; "AIB appointed by the VCA"; UKAS 0311 Type C | regime only; "Ready to discuss your project?" — no price | Adler & Allan, *ADR tanker testing*: https://www.adlerandallan.co.uk/services/assets-infrastructure/road-tanker-testing | `[LITERATURE:<url>]` STATED |
| current, read 2026-11-30 | tank inspection regime, second body | periodic every six years; intermediate every three years; VTT every 3 years (CDG) and every 2 years (Safe Loading Pass); exceptional after repair or alteration; EN 12972:2018 | regime only; prices quote-only | carried from [research-trailer-special-bodies](research-trailer-special-bodies.md) (BES Group / UKRTI) | STATED |
| 2026, page updated 9 Dec 2025 | PSSR written scheme of examination | "Before using any qualifying pressure equipment ... a written scheme of examination (WSE) must be in place, and an examination undertaken"; the competent person sets and repeats examinations | regime only; hydraulic oils are out of scope | carried from [research-trailer-special-bodies](research-trailer-special-bodies.md) (HSE, PSSR) | STATED |
| 2026, searched 2026-12-07 | tank inspection prices | **none published**. Maine Group, Tankquip, Adler & Allan and BES Group all quote individually; no UK inspection body publishes a rate card on any surface searched | — | as above | UNAVAILABLE |

## 5. Capital add-on: derivation

### 5.1 Refrigerated semi-trailer: a measured same-make, same-year, same-class pair

The three Schmitz Cargobull listings are the strongest evidence in this pass: one manufacturer, one
model year (2026), the same 13.6 m body class, one gross weight (39 t), sold through the same dealer
channel, differing only in body.

| Body | Nominal 2026 | GBP1900 | Ratio to the dry box |
|---|---:|---:|---:|
| Dry-freight box, 13.625 m | GBP 30 790 | 189.12 | 1.000 |
| Curtain-sided, 13.62 m | GBP 30 907 | 189.83 | 1.004 |
| Refrigerated (SKO 24 + TK SLXi 300) | GBP 64 755 | 397.73 | **2.103** |

Two results follow, and both matter.

1. **The general-freight body type does not change the price.** A dry box and a curtain-sider of the
   same length differ by GBP 117, or 0.4 %. The pakset's single general-freight body line is
   therefore the correct comparator for either, which closes the comparator question that
   [research-trailer-special-bodies](research-trailer-special-bodies.md) §Verdict 4 left open.
2. **The refrigerated trailer costs 2.10 times the dry trailer.** The differential is
   GBP 33 965 nominal, GBP1900 208.62.

**Independent check of that multiplier.** The van decomposition in §4.1 gives a refrigeration
system at GBP 7 800-11 600 and a 75 mm insulated lining at GBP 2 950-4 500. Scaled to a 13.6 m
trailer the unit is larger and the body is far larger, but the arithmetic is at least the right
order: `30 790 + 20 000 (trailer TRU) + 14 000 (insulated body over dry box) = 64 790`, against the
listed 64 755. The 2.10 multiplier is therefore consistent with a component build-up, not a
brand artefact. `[DERIVED]`

**Scope caveats.** The listed price includes meat rails and a dual diesel/electric unit, which
raise it above a plain single-temperature reefer; and all three prices come from Netherlands
dealers quoting GBP, so they are EU list prices expressed in sterling rather than UK list prices.
Both effects sit inside the uncertainty band in §7, and neither affects the *ratio*, which is what
the recommendation uses.

### 5.2 Refrigerated van and rigid lorry: the measured components, and an interpolation

For a van the measured conversion is GBP 10 200-13 800 on a chassis of GBP 17 000-22 000
(Glacier). The multiplier is `(chassis + conversion) / chassis`:

| Case | Chassis | Conversion | Complete | Multiplier |
|---|---:|---:|---:|---:|
| Low conversion, dear chassis | 22 000 | 10 200 | 32 200 | 1.464 |
| Central | 19 500 | 12 000 | 31 500 | **1.615** |
| High conversion, cheap chassis | 17 000 | 13 800 | 30 800 | 1.812 |

CoolKit's own listed converted Trafic at GBP 28 995 ex-VAT sits below the implied complete price of
GBP 31 500. That is not a contradiction: a converter buying vans in volume pays less than list, so
CoolKit's package price cannot be subtracted from a list price to yield a conversion cost. The
Glacier decomposition is used because it is the only source that states the chassis and the
conversion separately.

One caution on that source: its component menu (chassis 17 000-22 000, unit 7 800-11 600, lining
2 950-4 500, compliance 900-2 300, shelving 1 200-3 250, livery 800-1 400) sums to
GBP 30 650-45 050, while its own "chiller van complete" band is GBP 36 000-46 000 and its conversion
band is GBP 10 200-13 800. The bands are therefore a menu of separately quotable items rather than a
single build-up, and the multiplier above is stated as a range for that reason. The second route
gives about the same answer: complete GBP 36 000-46 000 against a bare van of GBP 22 000-32 000
implied by those figures is 1.44-1.64.

For a rigid lorry there is no UK published decomposition, so the premium is interpolated between
the two measured endpoints on load volume — the physically relevant scale, because the TRU's
capacity and the body's surface area both follow the load space:

- van: about 5-6 m³ of load space, premium GBP 12 000;
- 13.6 m trailer: 92 m³, the load volume the curtain-sider listing states for the same 13.62 m by
  2.48 m by 2.73 m body, premium GBP 33 965.

Log-linear interpolation at 40 m³, the load space of a 7.5-18 t box body, gives a premium of
GBP 24 727 — GBP1900 151.88. The multiplier that follows depends on the chassis price, which no
source in this pass establishes: on a dry 18 t lorry of GBP 55 000-63 000 (a working assumption, not
a measured price) the premium is 1.39-1.45. Recommended 1.40. `[DERIVED]` The interpolation is the
weakest of the three refrigerated multipliers and is graded ESTIMATE in §7; a 20 % change in the
assumed load volume moves the premium by about 15 %, well inside the band.

### 5.3 Insulated body with no machine (all pre-1950 Cool rows)

Before the mechanical TRU the body carried only the insulation, the inner lining, the insulated
doors and the ice or solid-CO2 bunkers. The 1935 *Commercial Motor* description fixes what that
construction was: 4-inch kapok between inner and outer shells, a zinc inner lining, a 4-inch cork
floor, vaned roof bunkers, two insulated doors with refrigerator-type locks.

Three anchors bound the resulting premium:

- **Lower bound.** The modern insulated-lining component alone is GBP 2 950-4 500 on a chassis of
  GBP 17 000-22 000, a multiplier of 1.13-1.27 (Glacier).
- **Upper bound.** A 1959 specialist body on the same chassis — an 18-ft aluminium livestock body
  with ramp — cost GBP 1 175 against GBP 640 for the wooden equivalent, a multiplier of 1.84. That
  body carries pens, decks and a ramp, so it overstates an insulated body's premium.
- **Construction content.** An insulated body adds a complete second skin, the insulant, insulated
  doors and bunkers to a body that would otherwise have one skin and plain doors.

Recommended central value: **1.25**, band 1.15-1.40, for all pre-1950 insulated bodies. `[ESTIMATE]`

### 5.4 Tanker semi-trailer

| Body | Nominal 2026 | GBP1900 | Ratio to the dry box |
|---|---:|---:|---:|
| Dry-freight box, 13.625 m | GBP 30 790 | 189.12 | 1.000 |
| Fuel tanker, premium UK-sold brand, 42 000 l, 6 compartments | GBP 77 950 | 478.78 | **2.532** |
| Fuel tanker, imported budget brand, capacity not stated, 42 t gross | GBP 33 498 | 205.75 | 1.088 |

The two tanker prices bracket the market but they are not equally informative. The Kaessbohrer is
sold by the sole UK dealer for that brand, with UK ADR fuel-distribution equipment (bottom loading,
vapour recovery, API adaptors, overfill protection), and is the specification a UK petroleum
distributor buys. The Lider listing is a French dealer's budget import whose barrel capacity and UK
ADR specification are both unstated, so only its price is usable. The measured *tank-plus-equipment*
premium from the Kaessbohrer is `77 950 - 30 790 = GBP 47 160` for 42 000 litres, or
**GBP 1.12 a litre**, which is the figure used to price rigid tanks below.

Recommended: **2.00**, band 1.60-2.50, for a tanker semi-trailer. `[DERIVED]` The central value sits
below the single premium-brand measurement because a UK operator buying from a mid-market builder
pays less than the Kaessbohrer list, and above the budget import because that listing's
specification is unverified.

### 5.5 Tanker rigid lorry

The barrel premium is GBP 1.12 a litre, measured on the 42 000-litre trailer. Applying it to the
13 000-litre four-compartment rigid in the UK used listing:

`13 000 l x GBP 1.12 = GBP 14 560` on a dry 18 t lorry of roughly GBP 55 000 (chassis) plus
GBP 8 000 (dropside body) = GBP 63 000, giving GBP 77 560, a multiplier of **1.23**. The chassis and
dropside figures are working assumptions, not measured prices; only the GBP 1.12-a-litre barrel rate
is measured. Small tanks cost more per litre than large ones because the fixed equipment — manlids,
footvalves, pipework, hose trays, discharge cabinet — does not scale with capacity, so the central
value is set at **1.25**, band 1.15-1.40. `[ESTIMATE]`

The same reasoning applies to the pre-1950 rigid tankers, where the tank was riveted mild steel with
gravity or valve discharge on a cheap chassis: a smaller tank carries the same fixed equipment on a
much cheaper vehicle, which holds the multiplier in the same band. This is consistent with the
modern derivation rather than independent of it, and is graded as such.

## 6. Routine upkeep add-on: derivation

### 6.1 Refrigerated van: measured

Three independent UK statements of the same quantity:

| Source | Annual figure ex-VAT | Scope |
|---|---:|---|
| CoolKit Basic | GBP 594 | service, inspection, calibration certificate, refrigerant disposal |
| CoolKit Premium | GBP 810 | the above plus breakdown repair, inclusive labour hours, parts at 20 % discount |
| Glacier, scheduled service 1-3 years | GBP 600-1 200 a year | scheduled service only |
| Glacier, compliance renewal | GBP 950-2 200 | separate line; includes non-ATP compliance |

The CoolKit figures are actual published prices; the Glacier figures are a published band. They
agree. The TRU service element is therefore **GBP 600-900 a year** plus parts, and the ATP
examination adds GBP 50-58.89 a year (§6.5). Recommended central total: **GBP 955 a year**, band
GBP 705-1 155, which is GBP1900 5.87 (4.33-7.09).

As a share of the capital the add-on represents, GBP 955 against GBP 12 000 is **8.0 % a year** —
high, but the refrigeration plant is a small engine-driven machine with a shorter life than the
vehicle and a service visit twice a year.

### 6.2 Refrigerated semi-trailer: derived from a hire-rate pair, not measured directly

No UK source publishes a trailer TRU service price. Two things are measurable, and together they
bound the quantity.

**The hire-rate pair.** The same hirer quotes a refrigerated trailer at "from GBP 250 per week" and
a curtain-sided trailer at "from GBP 140 per week", with an identical inclusion list (routine
maintenance, servicing, normal tyre wear, 24-hour breakdown, MOT). The differential is
**GBP 110 a week, GBP 5 720 a year**. A hire rate is the sum of capital recovery, upkeep and
overheads, so that differential contains both the GBP 33 965 capital premium and the TRU upkeep.

Capital recovery on GBP 33 965 over a seven-year trailer life at 7 % is about GBP 6 300 a year.
That approximately consumes the whole hire differential, which says the TRU upkeep sits in the
low hundreds to low thousands of pounds a year — not in the several thousands. It rules out the
large US analogue figures (USD 3 000-6 000 a year) that
[research-trailer-special-bodies](research-trailer-special-bodies.md) §Verdict 1 refused to apply.

**The unit size.** A trailer unit (Thermo King SLXi 300 class, diesel and electric) is a larger
machine than a van's C150-class unit, serviced on the same twice-yearly schedule and under the same
scope (Thermo King's Gold Assist lists "6 monthly inspections" and "1XA + 1XB" annual servicing for
both). Scaling the measured van figure of GBP 600-900 by 1.3-1.8 for the larger unit gives
GBP 780-1 620, or GBP 835-1 675 once the ATP fee of GBP 50-58.89 is added.

**Reconciling the two.** The unit-size route centres on about GBP 1 250; the hire-rate route pulls
the value towards its lower end, because the capital premium alone nearly exhausts the hire
differential. The recommended central value is therefore set in the lower half of the scaled range,
at **GBP 1 055 a year**, band GBP 655-1 855, which is GBP1900 6.48 (4.02-11.39). Grade ESTIMATE,
direction of correction up. `[ESTIMATE]`

**The rigid lorry.** A truck unit on a 7.5-18 t rigid is larger than a van's and serves one
compartment and a smaller body than a trailer's, so its upkeep sits between the two measured
anchors. Recommended **GBP 1 000 a year**, band GBP 750-1 600, GBP1900 6.14 (4.61-9.83). The
ordering that follows — van 955, rigid 1 000, trailer 1 055 — is what unit size and duty predict.

### 6.3 Tanker: the statutory floor is measured, the plant is not

The only measured money in the tanker upkeep is the ADR vehicle certification: **GBP 116 a test**
(DVSA, 2026), which the DVSA page places alongside the annual test and charges separately for a
tractor and a trailer. Two facts follow:

- a tanker semi-trailer pays GBP 116 for its own certificate; the tractor's GBP 116 belongs to the
  tractor and is not part of the trailer's add-on;
- the test is annual in practice, because the page calls the fee "in addition to the standard
  annual test fee", although the page does not state the certificate's validity period.

Everything else — the 2-yearly VTT, the 3-yearly intermediate inspection, the 6-yearly periodic
inspection, the PSSR written-scheme examination, and the pump, valve, hose and meter upkeep — is
quote-only and was not obtained. No UK inspection body publishes a rate card: Adler & Allan, BES
Group / UKRTI, Tankquip, Maine Group and Tankcare all answer by quotation.

Recommended, graded ESTIMATE with direction up:

- rigid tanker: **GBP 600 a year**, band GBP 300-1 000, GBP1900 3.69 (1.84-6.14);
- tanker semi-trailer: **GBP 800 a year**, band GBP 400-1 500, GBP1900 4.91 (2.46-9.21).

The basis for the central values is the measured GBP 116 floor plus the barrel-and-equipment capital
at 1.2-1.8 % a year: a pressure vessel with a pump set, examined on a two-to-six-year cycle, costs
of that order to keep. That is a reasoned estimate, not a measurement, and it is the weakest value
in this document.

### 6.4 The TRU's own fuel is excluded, and that is deliberate

`aux_fuel_per_hour` is the engine's field for the fuel a vehicle draws per hour "for everything
except propulsion: idling, cooling, heating, lighting, catering, boiler standby and hotel load"
([auxiliary-rates-land](../fuel/auxiliary-rates-land.md) §1). Its road class is a single band,
`diesel.road.goods`, covering "diesel lorries and vans", derived as engine-idle fuel scaled by the
square root of the power ratio to the band anchor (the same document, §3), so the field as
calibrated measures the *propulsion engine's* standing draw.

The TRU's diesel is a different quantity: it is burnt by the donkey engine, only while the body is
being cooled, at a rate set by the unit and the ambient temperature, not by the vehicle's engine
power. It is therefore **not** charged by the current calibration of `aux_fuel_per_hour`, and it
must not be added to `fixed_cost` or `runningcost`: a fuel quantity placed in a maintenance field
would be the same money counted against two quantities, which the single-source rule in
`simutrans-extended-sources/ai/ex-15/single-source-of-truth.md` forbids.

**Recommendation: exclude the TRU's fuel from the add-on, and record the exclusion.** The quantity
omitted is material — Huntapac's trailers run 1 500 hours a year on the unit (source table) — but no
UK per-hour burn rate was obtained in this pass, so its magnitude is not stated here. If the pakset
later chooses to charge it, the correct home is `aux_fuel_per_hour` for the Cool rows, with a
sourced per-hour rate, and that is a fuel-quantity decision for a separate pass, not a maintenance
decision.

The pre-1950 rows have the same exclusion for their own era: the ice or solid CO2 in the bunkers was
a consumable bought per trip, and it is the historical analogue of the TRU's diesel. It is excluded
on the same principle.

### 6.5 The ATP component, stated separately because it is the only measured part

`(90 + 60) / 3 = GBP 50 a unit a year` on the single-unit route; `(350 + 3 x 60) / 3 / 3 =
GBP 58.89` on the operator's own site for three units. Both ex-VAT, both `[DERIVED]` from the DVSA
fee table, and both exclude the 50p-a-mile tester travel that the own-site route adds. In GBP1900:
0.31-0.36 a unit a year.

The fee applies only to carriage to or from the 50 ATP countries. A Cool body used wholly inside
the UK is outside the ATP regime, so a domestic-duty operator does not pay it. It is included in
the recommended totals because the pakset cannot distinguish domestic from international duty, and
the amount is small.

No pre-1950 Cool row takes this fee: the ATP agreement post-dates every pre-1950 row.

### 6.6 Insulated body with no machine

An insulated body carries no plant, so its add-on is the extra cleaning, the door-seal renewal and
the occasional re-lining of a damaged panel. No source measured it. Recommended: **multiply the row's
existing upkeep by 1.08**, band 1.03-1.15, applied to `fixed_cost` only, and grade ESTIMATE. The
basis is that the 1982 Alcan Bonallack report (carried in
[research-trailer-special-bodies](research-trailer-special-bodies.md)) records that a modular
refrigerated body section is replaced in "about three or four hours ... about half the time for a
conventional aluminium-clad body", which puts insulated-body repair at or a little above
dry-body repair, and adds the vapour-seal discipline that a dry body does not need.

## 7. Recommended add-on table

Apply to every row in the named family. `cost` and the maintenance fields are **multiplied** where a
multiplier is given, and **incremented** where an absolute GBP1900 figure is given; the two forms
are not interchangeable and the table says which to use for which field.

### 7.1 Capital (`cost`)

| Class | Rows | `cost` multiplier | Band (low-high) | Capital add-on, GBP1900, at the reference size | Grade |
|---|---|---:|---|---:|---|
| Refrigerated light van, post-1950 | the van-bodied rows from `MorrisLDCool` (1952) to `FordTransitConnectCool` (2002) | **1.55** | 1.35-1.75 | 73.71 (add-on GBP 12 000 nominal 2026) | DERIVED |
| Refrigerated rigid lorry, post-1950 (6-16 t) | `MorrisFGCool` 1960 to `DAFLFCool` 2002 | **1.40** | 1.25-1.55 | 151.88 (add-on GBP 24 727 nominal 2026) | ESTIMATE |
| Refrigerated semi-trailer, post-1950 | `Scammell1955TrailerCool` 1955 to `LargeArticTrailerCool` 1987 | **2.00** | 1.75-2.30 | 208.62 (add-on GBP 33 965 nominal 2026) | DERIVED (measured point 2.103) |
| Insulated body, no machine, all pre-1950 Cool rows | 40 rows, 1750-1948 | **1.25** | 1.15-1.40 | not stated: use the multiplier | ESTIMATE |
| Tanker rigid lorry, all eras | 24 rigid rows: 20 introduced before 1950 and 4 from 1950 (1978 to 2000) | **1.25** | 1.15-1.40 | 89.43 (add-on GBP 14 560 nominal 2026) | ESTIMATE |
| Tanker semi-trailer, all eras | 7 rows: `EagleTrailerFluid` 1857, `ThornycroftQArticFluid` 1924, `ThornycroftAmazonFluid` 1933, and the 1955, 1968, 1978 and 1987 artics | **2.00** | 1.60-2.50 | 289.66 (add-on GBP 47 160 nominal 2026) | DERIVED (measured point 2.532) |

Worked example. `StandardArticTrailerPiece` carries `cost=724683`. `StandardArticTrailerCool`
currently carries the same value; at the recommended multiplier it becomes
`724683 x 2.00 = 1 449 366`, and `StandardArticTrailerFluid` becomes the same. The row's
`initial_overhaul_cost` and `max_overhaul_cost` follow the same multiplier (§8).

Three cautions on applying the multipliers.

1. **They apply to the whole vehicle, not to a body share.** The three Schmitz listings are
   complete trailers on the same running gear, so the ratio is a whole-vehicle ratio. That is
   exactly what the pakset `cost` field holds, which is why no split into chassis and body is
   needed.
2. **They assume the row's `cost` is a list or purchase price, not a discounted fleet price.** A
   converter buying vans in volume pays well below list, so a `cost` taken from a discounted
   transaction would carry a smaller differential than the conversion price implies. If the pass
   finds that a row's `cost` came from a discounted transaction, the low end of the band is the
   right value.
3. **The van and rigid boundary is not sharp.** `MorrisJ4Cool` (1960, payload 9) and
   `LeylandSherpaCool` (1976, payload 10) sit on the line between a large van and a light lorry. The
   two bands overlap (1.35-1.75 against 1.25-1.55), so a row put on the wrong side of the line moves
   by at most about 10 %, well inside either band.

### 7.2 Routine upkeep (`fixed_cost` and `runningcost`)

Absolute add-ons in GBP1900 per vehicle-year, at the reference size in §6. The physical split is
70 % standing and 30 % distance, but the whole add-on is entered in `fixed_cost` and `runningcost` is
left unchanged, because the distance share is below the field's resolution; §7.3 gives the
arithmetic and the reason.

| Class | Upkeep add-on, GBP1900/yr | Band | Nominal 2026 equivalent | Standing share | `fixed_cost` increment (raw) |
|---|---:|---|---:|---:|---:|
| Refrigerated light van | **5.87** | 4.33-7.09 | GBP 955 (705-1 155) | 0.70 | **+494** |
| Refrigerated rigid lorry | **6.14** | 4.61-9.83 | GBP 1 000 (750-1 600) | 0.70 | **+517** |
| Refrigerated semi-trailer | **6.48** | 4.02-11.39 | GBP 1 055 (655-1 855) | 0.70 | **+545** |
| Tanker rigid lorry | **3.69** | 1.84-6.14 | GBP 600 (300-1 000) | 0.70 | **+310** |
| Tanker semi-trailer | **4.91** | 2.46-9.21 | GBP 800 (400-1 500) | 0.70 | **+413** |
| Insulated body, pre-1950 | 8 % of the row's existing `fixed_cost` (`fixed_cost x 0.08`) | 3-15 % | — | 1.00 | multiplier form |
| ATP examination, any Cool row, post-1950 | **0.31-0.36** | — | GBP 50-58.89 | 1.00 | +26 to +30 |

Two notes on that table.

- The ATP line is shown separately because it is the only measured component of the upkeep, but it is
  **already inside** the five class totals above. Do not add it a second time.
- The insulated-body row is a multiplier on the row's own `fixed_cost`, not an absolute sum, because
  an insulated body carries no plant and the correct level is not known.

The `fixed_cost` increment is `add-on / 0.01188936`. That divisor already contains the engine's
monthly adjustment, which doubles the stored monthly figure — the adjustment
`New/config/staff.tab` line 4 records as
`calc_adjusted_monthly_figure (x2 at bits_per_month=22, meters_per_tile=125)` — so the stored value
is the halved monthly charge.

Worked example. `StandardArticTrailerPiece` carries `fixed_cost=371`, which at the documented rate is
GBP1900 4.41 a year of standing upkeep; at a 25 % standing share that implies an annual maintenance
total A of about GBP1900 17.6. `StandardArticTrailerCool` becomes `371 + 545 = 916`. That raises the
standing field by 147 % and the annual total A by about 37 %, which is consistent with the FTA
trailer line of GBP 4 002 a year (2016) plus a GBP 1 055 TRU-and-ATP line (2026).

### 7.3 The fixed/running split

The physical split is **70 % standing, 30 % distance**, band 55-85 % standing, and the reason is in
the drivers: the ATP retest is three-yearly, the ADR test is annual, the vapour-tightness test is
two-yearly, the intermediate inspection three-yearly, the periodic inspection six-yearly, the PSSR
examination per its scheme, and the TRU is serviced twice a year (Thermo King, GAH). All of those
recur on the calendar. Only panel damage, door-seal wear, hose and pump wear and meter drift follow
distance.

**In practice the whole add-on should be entered in `fixed_cost`, leaving `runningcost` unchanged.**
The distance share is below the resolution of the field: 30 % of GBP1900 6.48 is GBP1900 1.94 a
year, which at a 40 000 km duty is 0.0000485 GBP1900 a kilometre, and at the rate the existing rows
imply for the distance field (about 0.0000573 GBP1900 per raw unit per kilometre, from
`thornycroft-amazon.dat`: GBP1900 18.327 a year at 40 000 km against `runningcost=8`) that is
**+0.85 raw unit**. Rounding that to +1 would overstate the distance charge by about a fifth, and
rounding it to 0 would lose it entirely, so the field cannot carry the split at this duty. Entering
the whole add-on in `fixed_cost` is the honest representation at this field resolution.

If a later pass has a per-row measured split, the arithmetic is
`runningcost increment = (1 - standing share) x add-on / (annual km x 0.0000573)`.

## 8. Overhaul treatment

The overhaul fields hold absolute money, so the question is whether the higher capital should carry
a higher overhaul event and whether the share should change.

**Recommendation: keep the 0.33 share and let the absolute event follow the capital multiplier.**
The general-trailer event is 0.33 of the new price at 10-12 years
([research-trailer-wagon-body-maintenance](research-trailer-wagon-body-maintenance.md) §4, carried
from TIP 2025 and Cooks 1988). Because `initial_overhaul_cost` and `max_overhaul_cost` are absolute,
applying the same multiplier to them preserves that share automatically and needs no new evidence:

- refrigerated semi-trailer: multiply both overhaul fields by **2.00** with `cost`;
- tanker semi-trailer: multiply both by **2.00** with `cost`;
- refrigerated rigid and tanker rigid: multiply both by the row's own multiplier (1.40 and 1.25).

**Direction at or above 0.33, unquantified, for two structural reasons.** A TRU is a separate
machine with a shorter life than the trailer it is bolted to, so a mid-life works event that renews
the unit is a real cost the general-trailer ratio does not contain; and a tanker works event that
repairs or alters the barrel triggers an exceptional ADR inspection (Adler & Allan, source table),
which adds a statutory charge to the event. No special-body refurbishment invoice was found, so
neither is quantified. `[ESTIMATE, direction up]`

## 9. Consistency checks

The values in §7 were checked against every connected quantity, as
[consistency-equilibrium](../consistency-equilibrium.md) requires.

| Check | Result |
|---|---|
| Upkeep add-on as a share of the capital add-on it belongs to | van 8.0 %, rigid reefer 4.0 %, reefer trailer 3.1 %, tanker rigid 4.1 %, tanker trailer 1.7 % a year. Refrigeration plant costs more to keep than a tank, and the smallest body costs most per pound of plant — the ordering is physically right. |
| Reefer trailer against the measured FTA trailer line | FTA GBP 4 002 a year (2016) on GBP 22 488 capital; the recommended TRU-and-ATP line is GBP 1 055 a year on GBP 33 965 of added capital, about 26 % of the general line for a body that carries a machine. Plausible and not double counting, since the RHA scope note puts refrigeration plant outside the trailer repairs line. |
| Reefer trailer add-on against the hire differential | GBP 5 720 a year of hire differential, of which about GBP 6 300 is capital recovery at 7 % over seven years; the remaining room for upkeep is small, which is why the central upkeep figure is GBP 1 055 and not the USD 3 000-6 000 US analogue. |
| Tanker trailer multiplier against the barrel rate | 42 000 l at GBP 1.12/l = GBP 47 040 against the measured GBP 47 160 differential. Self-consistent, because the rigid tank values are derived from the same rate. |
| Dry box against curtain-sider | 0.4 % apart, so the single general-freight comparator is sound and no separate body-type line is needed. |
| Capital deflated on `vehicle purchase`, upkeep on `general` | Both used as the pakset defines them; deflating capital on `general` instead would move it down by 9.6 %, and deflating upkeep on `vehicle purchase` would move it up by 10.6 %. |
| The recommended multipliers against the rows' current alignment | Every target row currently equals its sibling, so the multiplier is applied once and no residual is double counted. |

## 10. Uncertainty, and what would narrow each value

| Value | Current band | What would narrow it |
|---|---|---|
| Refrigerated semi-trailer multiplier 2.00 | 1.75-2.30 | A UK list price for a plain single-temperature 13.6 m reefer without meat rails, from Gray & Adams, Schmitz UK or Chereau UK. Direction: a plain unit sits **below** 2.10, so the band's lower half is the likely home |
| Refrigerated rigid multiplier 1.40 | 1.25-1.55 | One UK bodybuilder quotation for a 7.5-18 t insulated body plus unit against a dry box on the same chassis. This is the interpolation in §5.2 and is the least secure number here |
| Refrigerated van multiplier 1.55 | 1.35-1.75 | A converter's invoice split showing the base vehicle at the price actually paid, which would settle the CoolKit-versus-Glacier gap |
| Insulated-body multiplier 1.25 | 1.15-1.40 | A pre-1950 bodybuilder price for an insulated meat body against a plain body of the same size. The *Commercial Motor* archive holds the construction descriptions (1935, 1953) but no price was found on any searched surface |
| Tanker semi-trailer multiplier 2.00 | 1.60-2.50 | A UK list price for an RTN Clayton Vallely or Feldbinder 40 000-litre ADR tanker, which would replace the single premium-brand point and the unverified budget import |
| Tanker rigid multiplier 1.25 | 1.15-1.40 | A tank-body-only price from Maine Group or Tankquip for a named capacity |
| Refrigerated trailer upkeep GBP 1 055 | 655-1 855 | A Thermo King or Carrier trailer service-contract quotation, or a temperature-controlled operator's account. Direction: **up**, because the van figure it is scaled from excludes parts |
| Refrigerated van upkeep GBP 955 | 705-1 155 | A twelve-month service invoice set including parts, rather than a package price that discounts parts |
| Tanker upkeep GBP 600 / 800 | 300-1 000 / 400-1 500 | A UKAS Type C inspection-body quotation for one VTT and one intermediate inspection, plus a pump-and-valve repair invoice. This is the weakest pair of values in the document. Direction: **up** |
| Insulated-body upkeep 8 % | 3-15 % | Any measured insulated-body repair account |
| Special-body overhaul share 0.33 | at or above 0.33 | A refurbishment invoice itemising the TRU renewal or the tank repair and its exceptional inspection |

## 11. What this pass did not measure

1. **A UK trailer TRU service price.** Thermo King UK, Carrier Transicold UK, Marshall Fleet
   Solutions and GAH all price by contract quotation; the CoolKit menu is priced per van.
2. **Any UK tank inspection fee.** Five inspection bodies were checked; all quote individually.
3. **The pre-1950 insulated-body price.** The *Commercial Motor* archive yields construction and
   materials (1935, 1953) but no body price on any searched surface. The 1959 body pair is the
   nearest measured specialist-body price and it is fourteen years later.
4. **A per-hour TRU fuel burn rate**, which is why the excluded fuel quantity in §6.4 has no
   magnitude.
5. **A rigid reefer body-plus-unit quotation**, which is why §5.2 rests on an interpolation.
6. **The ADR certificate's validity period.** The DVSA page fixes the fee per test and places it
   beside the annual test; it does not state the period.

## 12. Access record

Every figure in §4 was read on the page body, not taken from a search snippet. The retrieval method
differs by site, and the difference matters for how much weight each figure carries.

- **Direct fetch, full page.** The two `gov.uk` pages (ATP and ADR), their fee tables quoted
  verbatim; the CoolKit service and conversion pages; the Glacier Vehicles cost page; the
  *Commercial Motor* article of 3 July 1953.
- **Retrieved complete through the search API's page extraction.** The three Schmitz listings
  (market-truck.co.uk returns HTTP 403 to a direct fetch), the Lider listing, the two BS Trailers
  hire pages, the *Commercial Motor* article of 7 June 1935, and the scope pages of Maine Group,
  Tankquip, Tankcare, Thermo King UK, GAH, Adler & Allan and BES Group. The extraction returns the
  page body — prices, measurements, specification notes — rather than a snippet, which is why the
  figures are usable; but it is one step further from the page than a direct fetch.
- **Dealer's own post, not directly fetchable.** The Kaessbohrer price comes from the UK sole
  dealer's LinkedIn post. LinkedIn does not serve the post body to an unauthenticated fetch, so this
  is the one price in the document whose page could not be read directly. It is quoted as the dealer
  stated it, and it is the only evidence behind the tanker trailer multiplier, which is why that
  multiplier carries a wide band.
- **Read but not used numerically.** The Renault configurator price for a standard Trafic panel van
  (the page does not say whether VAT is included), the Toyota Proace price list, and the UK used
  rigid-tanker listings (depreciated asking prices, not new-price differentials).
- **Two access failures recorded rather than worked around.** No UK inspection body publishes tank
  inspection prices, and no `commercialmotor.com` search surface yielded a pre-1950 insulated-body
  price.
- No nested subagent was used. No `.dat`, `.csv` or index file was modified by this pass.

## 13. Target-row-style summary (proposed, for approval)

Schema: the target-row columns of [evidence-standards](../evidence-standards.md). These rows are
proposed context, not applied values.

| class | class_scope | field | value | grade | basis | conversion | method | confidence | anchor | anchor_years | comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| road-reefer-trailer | the 4 post-1950 Cool semi-trailer rows | `cost` | x 2.00 (1.75-2.30) | DERIVED | Schmitz SKO 24 GBP 64 755 against Schmitz dry box GBP 30 790, both 2026, both the 13.6 m class, both 39 t | deflated on `vehicle purchase`; multiplier needs no deflation | ratio of complete trailers | medium | mid-life | 2026 price, applied to 1955-1987 rows | measured point is 2.103; the recommended 2.00 allows for meat rails and brand |
| road-reefer-trailer | as above | `fixed_cost` | + 545 raw (GBP1900 6.48/yr) | ESTIMATE | CoolKit GBP 594-810 a year for a van unit, scaled 1.3-1.8 for a trailer unit; ATP GBP 50-58.89; bounded by the GBP 110-a-week hire differential | GBP nominal / 162.81; then / 0.01188936 | scaled from the measured van contract | low | mid-life | 2026 fees and contracts | direction up; parts are excluded from the package price |
| road-reefer-rigid | the post-1950 Cool rigid rows | `cost` | x 1.40 (1.25-1.55) | ESTIMATE | log-linear interpolation of the measured van and trailer premiums on load volume, 40 m3 | — | interpolation | low | mid-life | 2026 prices | weakest capital value; a UK rigid reefer quotation would close it |
| road-reefer-rigid | as above | `fixed_cost` | + 517 raw (GBP1900 6.14/yr) | ESTIMATE | between the measured van contract and the derived trailer figure, on unit size and duty | as above | interpolation | low | mid-life | 2026 | direction up |
| road-reefer-van | the post-1950 Cool van rows | `cost` | x 1.55 (1.35-1.75) | DERIVED | Glacier chassis GBP 17 000-22 000 plus conversion GBP 10 200-13 800 | — | ratio of complete vehicle | medium | mid-life | 2025-2026 | use the low end where the row's `cost` is a fleet-discounted price |
| road-reefer-van | as above | `fixed_cost` | + 494 raw (GBP1900 5.87/yr) | MEASURED (contract), DERIVED (total) | CoolKit Basic GBP 594 and Premium GBP 810 a year; Glacier GBP 600-1 200; ATP GBP 50-58.89 | as above | measured contract plus derived ATP | medium | mid-life | 2026 | the best-measured upkeep value in this document |
| road-reefer-insulated | the 40 pre-1950 Cool rows | `cost` | x 1.25 (1.15-1.40) | ESTIMATE | modern lining component GBP 2 950-4 500; 1959 specialist body 1.84x a plain body; 1935 construction content | — | bounded estimate | low | mid-life | 1935-1959 evidence | no pre-1950 insulated-body price exists on any surface searched |
| road-reefer-insulated | as above | `fixed_cost` | x 1.08 (1.03-1.15) | ESTIMATE | 1982 insulated-panel repair at about half the time of a conventional body, plus vapour-seal discipline | — | multiplier | very low | mid-life | 1982 | no machine, so no TRU term and no ATP fee |
| road-tanker-trailer | the 7 tanker semi-trailer rows | `cost` | x 2.00 (1.60-2.50) | DERIVED | Kaessbohrer 42 000 l GBP 77 950 against Schmitz dry box GBP 30 790 | — | ratio of complete trailers | medium | mid-life | 2026 | measured point is 2.532; the budget import at 1.088 is unverified for UK ADR spec |
| road-tanker-trailer | as above | `fixed_cost` | + 413 raw (GBP1900 4.91/yr) | ESTIMATE | ADR GBP 116 measured; inspections and plant quote-only; barrel capital at 1.2-1.8 % a year | as above | floor plus reasoned rate | very low | mid-life | 2026 fees | direction up; the inspection fees are the gap |
| road-tanker-rigid | the 24 rigid tanker rows | `cost` | x 1.25 (1.15-1.40) | ESTIMATE | barrel premium GBP 1.12/l from the Kaessbohrer, applied to 13 000 l on an 18 t chassis | — | capacity scaling of a measured rate | low | mid-life | 2026 | holds for the pre-1950 riveted tanks on cheap chassis by the same fixed-equipment argument |
| road-tanker-rigid | as above | `fixed_cost` | + 310 raw (GBP1900 3.69/yr) | ESTIMATE | ADR GBP 116 plus barrel capital at 1.2-1.8 % a year | as above | floor plus reasoned rate | very low | mid-life | 2026 | direction up |
| road-special-bodies | all Cool and Tanker rows | `initial_overhaul_cost`, `max_overhaul_cost` | multiply by the row's `cost` multiplier | DERIVED | the 0.33-of-capital share is preserved by scaling the absolute event | — | share preservation | low | 10-12 years | 2025, 1988 | direction at or above 0.33: a TRU renewal and a tank repair with its exceptional inspection are both outside the general ratio |
| road-reefer, road-tanker | all Cool and Tanker rows | TRU fuel, ice and CO2 | **excluded, recorded** | STATED | `aux_fuel_per_hour` is calibrated to the propulsion engine's idle and hotel load, so the donkey engine's diesel is uncharged | — | exclusion | high (that it is excluded) | — | — | the magnitude is not stated because no per-hour burn rate was obtained; if charged later, the home is `aux_fuel_per_hour` |
