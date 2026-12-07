---
status: draft
verified: New ex-15 working tree, 2026-12-07; simutrans-extended ex-15 build #52489a5, 2026-12-07
---
# Cost-balancing register

**Covers**: the coverage status of the cost-balancing project for every class of costed item in the
pakset, and for each class whether (a) cost balancing is complete, (b) class-level historical data
exists, (c) individual-item historical data exists, and (d) whether class data is sufficient to
extrapolate or interpolate items that have none. The per-item rows (every vehicle, way, building and
setting) live in the working spreadsheets `New/cost-balancing-capital.xlsx` and
`New/cost-balancing-maintenance.xlsx`; this doc registers class-level status only. What the data
*is*: [vehicle-cost-evidence](vehicle-cost-evidence.md),
[infrastructure-cost-evidence](infrastructure-cost-evidence.md) and the docs they key.
Data-quality assessment per class: [cost-data-coverage](cost-data-coverage.md).

> **Re-derived and applied 2026-12-07.** The way and forge values and the
> maintenance values in this document are superseded by the applied pass; the
> measured evidence it records stands. The forge is measured from a component
> account that separates the formation from the way, not from a
> renewal-versus-creation residual. Model, applied values and residuals:
> [cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md](cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md).
> Routine maintenance is a rate on its own driver, never a share of capital:
> [maintenance-not-a-share-of-capital.md](maintenance-not-a-share-of-capital.md).


## How to read

- **Balanced** — the item's or class's costs have been set from historical data and checked in the
  synthesis. At the register's creation nothing has been completed: the `.dat` cost values are
  pre-calibration and are to be replaced, not adjusted
  ([vehicle-cost-model](vehicle-cost-model.md#purpose)).
- **Class data** — measured historical figures for the class (average prices, per-ton or per-metre
  rates, account totals), usable to derive a level for an item with no price of its own.
- **Item data** — a measured historical price or maintenance figure for a named item corresponding
  to a pakset object.
- **Extrapolate** — whether class data can produce a defensible individual figure (yes / partial /
  no), and on what basis.
- Evidence pointers name the doc and section holding the figures; the spreadsheets carry the same
  references row by row.

**The costing pass.** The spreadsheets are the research store; the `.dat` files carry the workbook
targets. The pass was applied on 2026-11-29; the record, field map, way-only rebase and exceptions
are in [dat-pass-2026-11-29](cost-balancing/dat-pass-2026-11-29.md). Corrections found after the
pass accumulate in the spreadsheets and are applied by the next pass.

**The wear pass.** The maintenance, overhaul, wear and replenishment fields were applied on
2026-11-30 from the maintenance-and-wear research. The record is
[dat-pass-2026-11-30](cost-balancing/dat-pass-2026-11-30.md); the evidence is
[cost-balancing/wear-synthesis](cost-balancing/wear-synthesis.md) and the per-class ramp multiples
are in [cost-balancing/wear-ramp-research](cost-balancing/wear-ramp-research.md). The availability
values from that pass are superseded: the field measures the share of active service time, not a
fleet percentage. The class-level time-budget research, the interpolations and the age curves are in
[cost-balancing/wear-availability-synthesis](cost-balancing/wear-availability-synthesis.md) and
[cost-balancing/wear-availability-curves](cost-balancing/wear-availability-curves.md).

**The availability gradient programme.** An audit on 2026-12-01 found 3,535 of 3,666 vehicle
sections flat, 174 of 177 classes entirely flat, and no researched non-zero decay start. A flat
pair is the engine's no-decay branch, not a research result. The finding, the per-class record and
the area research programme are in
[cost-balancing/availability-flatness-audit](cost-balancing/availability-flatness-audit.md). The
first correction, the Class 50's delayed decay, is in
[cost-balancing/availability-gradient-class50-pass-2026-12-01](cost-balancing/availability-gradient-class50-pass-2026-12-01.md).
The programme closed on 2026-12-01. The only flat pairs left are the 35 horse sections, and those
are flat by policy: a horse is biological, its availability is the time to shoe it and the time to
sleep, neither of which changes with age, and its overhaul is its death and replacement at full
capital. The policy is
[cost-balancing/horse-availability-policy-2026-12-01](cost-balancing/horse-availability-policy-2026-12-01.md);
the last curved classes are in
[cost-balancing/wear-residual-gradients](cost-balancing/wear-residual-gradients.md).

**The running cost cap.** Every live vehicle section (3,669 sections) carries an explicit
`max_running_cost` cap at or above `runningcost` (`audit_running_cost_cap.py` reports 0 uncapped
sections). Vehicles with zero per-kilometre maintenance carry `max_running_cost=0`
([cost-balancing/running-cost-cap-pass-2026-12-01](cost-balancing/running-cost-cap-pass-2026-12-01.md);
human-powered and mounted road sections closed in
[cost-balancing/anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md)).

**The measured-cost reconciliation.** The 2026-12-01 TRB correction found that the 2026-11-29 cost
pass had not reconciled every class to its measured maintenance figure: the Class 37, 55 and 87
were inconsistent with the Class 47 and with each other. All four now share the Class 47's
measured scale. The record is
[cost-balancing/trb-measured-cost-pass-2026-12-01](cost-balancing/trb-measured-cost-pass-2026-12-01.md).

## Continuous brakes

The `Continuous brakes` sheet in each workbook records the fitted and unfitted carriage pairs and
the price and maintenance ratio each should carry. The measured premium is **+7.7 per cent**: an
automatic continuous brake cost about GBP 35 a carriage fitted (Msrs Peel and Makins, HC Deb
13 June 1879, vol 246 cc1840-1842), against carriage prices of GBP 397.86 to GBP 517.50 in the
1870s, and the extra maintenance was about 7.1 per cent a year of the brake capital, against
carriage maintenance of GBP 18.3 to GBP 45.3 a vehicle a year (Hill 1895, Appendix II Table II).

The current `.dat` values do not carry that premium. Cost ratios run from 54.2 to 191.9 per cent,
with six of the thirty fitted vehicles cheaper than the vehicle they upgrade, and maintenance
ratios from 8.9 to 1,818 per cent. In `New/trains/4wheel-1870s.dat` the eight fitted vehicles take
only four distinct prices, so a GBP 185,000 mail van and a GBP 655,000 TPO both become GBP 355,000
fitted. No `.dat` value has been changed; the correction is held in the workbooks for the costing
pass (defined above). `[CODE New ex-15 working tree, 2026-11-23]`

## Cost scope: what the cost fields do and do not hold

- **Vehicles.** `cost`, `runningcost`, `fixed_cost` and `upgrade_cost` cover the vehicle itself
  only: purchase, repair and servicing, and the standing cost of owning it. **Crew wages are not
  in them**: they come from `config/staff.tab` and are charged only for a vehicle that declares
  `staff[i]`. **Fuel and energy are not in them**: they are priced in `config/fuel.tab` and charged
  per unit consumed. The canonical statement is
  [vehicle-cost-model](vehicle-cost-model.md#what-these-costs-exclude).
- **Buildings and infrastructure.** The `maintenance` field (and a vehicle's `fixed_cost`) is the
  upkeep of the object's fabric only. **Station and depot staff, and administrative overhead, are
  or will be simulated separately and are not in it**; the proposed headquarters standing charge is
  the proxy for general administration
  ([infrastructure-cost-synthesis](infrastructure-cost-synthesis.md) §9). `[USER-DIRECTION:2026-11-21]`
- The cost-balancing workbooks keep these separate: no staff or fuel figure appears in any fixed
  or per-kilometre column.

## Vehicle classes

| Class | Balanced | Class data | Item data | Extrapolate | Basis and pointer |
|---|---|---|---|---|---|
| Rail locomotives | no | yes | yes (13 classes, 1831-1960) | partial | Price per ton of engine weight (£32-78/ton steam era; diesels above) and £/1,000 dbhp (1951 Hansard); enough to interpolate steam-era items with a known weight, not diesels or pre-1850. Maintenance uses the 215 / 306 / 800 / 2,100 / 1,045 / 520 GBP diesel ladder at 1900-2020 and a separate electric series of 1,476 / 1,103 / 1,014 at 1950 / 1977 / 2020; the electric series was applied on 2026-12-05 to Classes 83, 85, 86, 87, 88, 90, 93 and 99 at their introduction years (1,325 / 1,311 / 1,256 / 1,152 / 1,014 / 1,082 / 1,014 / 1,014), Class 92 keeps its measured 868 contract (2018), Classes 89 and 91 keep the old electric track, and the 2020 rung of 520 remains the Class 66 freight-diesel line ([research-pricing-report-46](cost-balancing/research-pricing-report-46.md) section 5; [electric-level-rebase-targets](cost-balancing/electric-level-rebase-targets.csv)). Pass 69 puts the per-km charge and the overhaul interval on the class and era distance table, keeping the measured class duties of Classes 37, 47, 55, 86 and 87. [vehicle-cost-evidence](vehicle-cost-evidence.md) "Locomotives", "Price per ton" |
| Rail carriages | no | yes | yes (9 builds, 1846-1980s; 1955 Plan average and 1971 Hansard coach) | yes outside 1934-1980; across the gap partial, anchored at 1955 and 1971 | Era-band ladders by vehicle type (bogie third £1,200-1,500 etc.) and the NER build records 1905-34 as matched-model pairs. The 1934-1980 gap is a priority gap (wartime, nationalisation and Mark 1/2/3 across two inflation surges): [cost-data-coverage](cost-data-coverage.md) "Rail carriages". Maintenance uses the measured era ladder 33 / 39 / 121 / 265 / 460 / 440 GBP a vehicle-year at 1900 / 1920 / 1950 / 1970 / 1990 / 2020, re-based by pass 62 on [report 51](cost-balancing/research-pricing-report-51.md); the 1948 and 1966 points are 112 and 226 by interpolation ([research-pricing-report-43](cost-balancing/research-pricing-report-43.md)). [vehicle-cost-evidence](vehicle-cost-evidence.md) "Carriages" |
| Rail wagons | no | yes | yes (11 Shildon 1906 builds by capacity; 1971 Hansard coal wagon) | yes | Price per ton of capacity £6.37-8.40 (mean £7.2); proportional with a modest fixed element. Maintenance uses the measured era ladder 4.2 / 8.7 / 14.3 / 24.8 / 23.8 GBP per 10-tonne wagon-year at 1900 / 1950 / 1970 / 1990 / 2020, scaled by (payload/10)^0.4, replacing the 8-per-cent-of-capital rule ([research-pricing-report-43](cost-balancing/research-pricing-report-43.md)). The 1961 wagon level is £54.3 nominal (£9.84 in 1900 money), and the standard-gauge rows split head = 0.8A and overhaul event = 1.2A every six years at the 40,000 km/yr reference duty, so the head plus the annualised event equals the measured total ([wagon-overhaul-source-analysis](cost-balancing/wagon-overhaul-source-analysis.md)). [vehicle-cost-evidence](vehicle-cost-evidence.md) "Wagons" |
| Multiple units | no | yes (maintenance ladder 1900-2026) | no purchase prices | partial (maintenance only; no capital ladder) | Research pass 45 gives a ladder of 66 / 241 / 380 / 510 / 780 GBP a car-year at 1900 / 1950 / 1970 / 1990 / 2020, an overhaul provision of 15 per cent of A with a 1.2A event every eight years, and 50/50 fixed/per-km at a 100,000-mile reference duty; the 1900-1950 span rests on an estimate because no pre-1948 per-car measurement was found. Applied to 707 cars; `is_multiple_unit()` catches the fleet and the distance table sets the 100,000 / 120,000 / 161,000 km reference duties. [research-pricing-report-45](cost-balancing/research-pricing-report-45.md); [vehicle-cost/mean-annual-distance](vehicle-cost/mean-annual-distance.md) |
| Road vehicles (buses, coaches, lorries, vans, steam wagons) | **yes, applied 2026-12-07** | yes | partial (Routemaster, Atlantean, Guy Arab, Bedford OWB, Ford Transit, Scammell Crusader, Schmitz Cargobull, Kässbohrer, Banbury 1959) | yes | Complete-vehicle ladders: bus GBP 1,240 at 50 seats, seats^0.67 (articulated buses on combined seated capacity on the leading section; multi-door variants unified to the 1-door chassis); lorry GBP 162 at 1 ton in 1950, payload^0.30 below 7 tons and 0.75 above, with a 1.8 per cent a year real fall to 1960; steam wagons on `300 x tons^0.464`; battery-electric bus at twice the diesel. General-freight fits (`Bulk`, `Long`, `Piece`, `Mail`) carry one unified physical-chassis profile, while all 140 refrigerated/insulated (`Cool`), tanker (`Tanker`/`Fluid`/`Oil`), livestock (`Livestock`) and car-carrier (`Cars`) sections carry researched era-specific capital multipliers and physical-driver upkeep add-ons (TRU donkey-engine diesel and pre-1950 ice excluded from maintenance fields). Maintenance from a measured per-km total, split 75/25 between running and standing charges (standing share is an estimate). [vehicle-cost-evidence](vehicle-cost-evidence.md) "Buses, coaches and lorries"; [research-special-bodies-reefer-tanker-2026-12-07](cost-balancing/research-special-bodies-reefer-tanker-2026-12-07.md); [research-special-bodies-livestock-carcarrier-2026-12-07](cost-balancing/research-special-bodies-livestock-carcarrier-2026-12-07.md); [anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md) |
| Trams and light rail | no | yes (modern vehicle prices solid 2007-19; historic cars 1901-50) | partial (Metrolink M5000, Croydon CR4000, Edinburgh CAF, Blackpool Flexity 2) | yes | Historic ladder: £670 (1902 car), £904 (1929). Modern: £24,026 (1996) to £24,500 (2026) in 1900 money, from every UK order 2007-19 falling in a £1.80-2.72m band. Maintenance: pre-1950 gross car-only 84 / 131 / 106 / 89 GBP a car-year at 1900 / 1920 / 1931 / 1939 (35 per cent renewals inside); the 1950-90 rung is 150 repairs-only (band 130-210), with no renewals and a 28 per cent works-overhaul provision at three years; the modern value is 1,177 from 1990 (Nottingham 2011 contract), with no renewals and a 6 per cent provision at twelve years. The rebuild is an upgrade at 22-50 per cent of the new price ([research-pricing-report-47](cost-balancing/research-pricing-report-47.md); [research-pricing-report-49](cost-balancing/research-pricing-report-49.md)). The 1950-90 rung is an estimate. Articulated sections are priced zero on all but the leading section. [cost-balancing/research-pricing-report-35](cost-balancing/research-pricing-report-35.md) |
| Ships | **yes, applied 2026-12-07** | yes (76 purchase rows 1845-1987; Cranfield 1968 hovercraft; OpCost 2004 Handysize; BR 1955 coastal; CalMac FY2022-23 ferries; GSN 1850-60; Mercer 1862) | yes (Frontenac 1816, Industry 1814, SS Great Britain 1843, SS Great Eastern 1858, SR.N6, SR.N4, 14 passenger vessels) | yes (by gross tonnage, deadweight or hovercraft all-up weight) | Purchase capital uses `84.1 x GT^0.90` for passenger vessels, GBP 35/GT for cargo/coasters, GBP 17/GT for inland craft, GBP 39/GT for tugs, and researched hull prices for `PSIndustry*` (69 GRT *Industry* 1814, GBP 3,800), `SR-N6-Winchester` (GBP 26,690), `SR-N4-Mountbatten-Mk1`/`Mk3` (GBP 285k/380k), `BHC-AP1-88`/`BHT-150` cargo unifications and `skiff-wherry-*` (GBP 30). Routine upkeep is derived from physical vessel size (GT, dwt or AUW), split 60% monthly `fixed_cost` and 40% per-kilometre `runningcost`/`max_running_cost` on powered vessels (123 sections), and 100% `fixed_cost` on sailing vessels, rowed skiffs, boat horses and unpowered craft; dry-docking and refits stay in overhaul fields. Invisible `mail-boot` and `railway-mail-locker` compartments carry `cost=0`, `fixed_cost=0`. [research-water-absolute-maintenance-2026-12-07](cost-balancing/research-water-absolute-maintenance-2026-12-07.md); [anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md) |
| Inland boats | **yes, applied 2026-12-07** | yes (motor, steam, horse and sail per-ton prices 1909-37; GJCC 1879-90; IWA 2020) | partial (individual craft) | yes (by gross tonnage and propulsion) | Purchase prices: £8/t horse, £11/t sail, £14/t motor, £32/t steam. Routine upkeep scales by `(GT/22)^0.70`: unpowered canal craft 4.00 GBP1900/year (`TubBoat*`, 4.8 GT), 8.00 GBP1900/year (22 GT narrowboats), 16.50-18.40 GBP1900/year (60-70 GT dumb barges), 100% in `fixed_cost`; motor/steam inland craft 14.30-36.30 GBP1900/year split 60/40 fixed/running at 15,000 km/year (`TowpathTractor` 40.16 GBP1900/year lorry analogue). [research-water-absolute-maintenance-2026-12-07](cost-balancing/research-water-absolute-maintenance-2026-12-07.md) |
| Aircraft | **yes, applied 2026-12-07** | yes (116 purchase prices 1936-2015; *Aircraft Commerce* Issues 40, 44, 49, 51, 60, 61, 64, 70; BAE PM 047; Hall 1974 VC10; BEA FY1956-57) | yes (112 physical airframes unified across 230 sections) | yes (OEW^0.65 and engine/power class scaling from measured benchmarks) | All 112 physical airframes carry one unified `cost`, `fixed_cost`, `runningcost`, `max_running_cost` and overhaul profile across passenger, high-density, mail and cargo variants (including list-price fixes on 747-8, 787-9, A321 and A320). Direct Maintenance Cost is derived per airframe class and split between calendar `fixed_cost` (line and ramp checks), per-kilometre `runningcost`/`max_running_cost` (flight-hour, cycle and engine wear, wear-rebased with class `M=1.12-1.36`), and absolute base-check overhaul fields. [research-aircraft-absolute-maintenance-2026-12-07](cost-balancing/research-aircraft-absolute-maintenance-2026-12-07.md); [anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md) |
| Horses, horse vehicles and human-powered road | **yes, applied 2026-12-07** | yes (annual horse keep £28-60; Clerkenwell Vestry 1892 & *Commercial Motor* 1909 carts/wagons; GPO 1926 bicycle; FTA 2016 trailers) | partial (LGOC 1893, London coal wharf 1830, B.S.A. 1885 bicycle, National Archives DD/E/170/8 harness) | yes | Working horse keep 45.00 GBP1900/year (`fixed_cost=3785`); carts and wagons 8.00 GBP1900/year (`fixed_cost=673`); stage wagons and Eagle trailers 12.00 GBP1900/year (`ESTIMATE`); all 14 Thornycroft articulated semi-trailers on the measured FTA 2016 motor-trailer line (28.40 GBP1900/year); `MailBike` (£12.77 / £2.11/year), `post-boy` (£58.27 / £45.00/year) and `LivestockDrover` (£2.00 / £1.00/year `ESTIMATE`) all `runningcost=0, max_running_cost=0` with calendar replacement overhauls. [research-horse-carts-wagons-upkeep-2026-12-07](cost-balancing/research-horse-carts-wagons-upkeep-2026-12-07.md); [research-human-powered-road-2026-12-07](cost-balancing/research-human-powered-road-2026-12-07.md) |
| Narrow-gauge vehicles | no | no | no | no | Nothing measured; forge basis is terrain not gauge. The 34 narrow-gauge carriage rows take the standard-gauge carriage ladder because no source distinguishes gauge in carriage maintenance, re-based on report 51 by pass 67; the 14 wagon rows keep the wagon ladder. [infrastructure-cost-synthesis](infrastructure-cost-synthesis.md) §5 |
| Monorail vehicles | no | no | no | no | "No British historical basis". [infrastructure-cost-synthesis](infrastructure-cost-synthesis.md) §5 |
| Maglev vehicles | no | no (no British maglev exists) | yes (Shanghai imported-car acquisition at 1,088 GBP a seat; maintenance EUR 0.011 a seat-km at 2009 prices, 0.00010257 GBP) | yes (seats, or car length for non-passenger stock) | The overseas-system rule and the conversion: [vehicle-cost/maglev-costs](vehicle-cost/maglev-costs.md); [research-pricing-report-55](cost-balancing/research-pricing-report-55.md). No mainline maglev in Britain, so British evidence cannot exist. |
| Vehicle overhauls and upgrades | no | yes (rail, road, tram, ship and aircraft) | partial (steam locomotives, carriages, buses, trams) | yes | Interval and cost share by class, in the `Overhauls & upgrades` sheet of the capital workbook (3,539 vehicles). Steam and diesel/electric: the intervals and provision shares are in the handoff table and [maintenance-decomposition](vehicle-cost/maintenance-decomposition.md) "Rail locomotives"; the measured annual total is the envelope, not a capital share (pass 49), and the Class 92 takes the measured 868 GBP override (pass 63). Carriage: the measured annual maintenance total is the envelope — the works overhaul is 28 / 24 / 19 / 12 / 10 / 8 per cent of A at 6 / 5 / 3 / 2 / 2 / 2.6-year intervals (210,000 / 180,000 / 165,000 / 176,000 / 240,000 / 294,000 km), the first event 0.70 of the maximum over three ([research-pricing-report-44](cost-balancing/research-pricing-report-44.md)); A is the report 51 series 33 / 39 / 121 / 265 / 460 / 440 at 1900 / 1920 / 1950 / 1970 / 1990 / 2020, applied by pass 62; the interval and the provision are the band values stated above. Multiple units: 15 per cent of A, event 1.2A every eight years at 100,000 / 120,000 / 161,000 km a car-year (research pass 45/53; [vehicle-cost/mean-annual-distance](vehicle-cost/mean-annual-distance.md)). Bus: 220,000 km, 25 and 40, rescaled to a 37.5 per cent annual share of the measured maintenance head where the capital-share profile exceeds it (the 1947 fleet composition; [vehicle-cost/source-composition](vehicle-cost/source-composition.md)). Lorry: bands by introduction year - before 1930 35-50 per cent, 1930-59 44-56, 1960-84 25-35, 1985-2004 20-30 - with the interval corrected to 80,000 / 80,000 / 160,000 / 400,000 km (the 1938-55 costings give 46, 53 and 44 per cent; [research-pricing-report-42](cost-balancing/research-pricing-report-42.md)). Tram: pre-1950 28 per cent of gross A at two years, event 0.35A rising to 0.75A, 35 per cent renewals; 1950-90 28 per cent of the repairs-only 150 rung at three years, event 0.54A rising to 1.15A, no renewals; modern 6 per cent at twelve years, one event of 0.75A, no renewals (96,000 / 144,000 / 1,080,000 km). Ship 2 and 5; aircraft 2.5 and 5. Wagon: head = 0.8A and overhaul event = 1.2A every six years at the 40,000 km/yr reference duty (240,000 km), where A is the measured wagon ladder; the 0.20 share and six years are an estimate, reconciled in [wagon-overhaul-source-analysis](cost-balancing/wagon-overhaul-source-analysis.md). Upgrade: 30-35 per cent of the new price for rail, 22-50 per cent for trams by introduction year (research pass 47), 50 per cent for the remaining classes. [vehicle-cost-evidence](vehicle-cost-evidence.md) "Overhauls and upgrades" |

## Way and structure classes

| Class | Balanced | Class data | Item data | Extrapolate | Basis and pointer |
|---|---|---|---|---|---|
| Rail ways (track) | **yes, applied 2026-12-07** | yes | yes (L&M 1830 account; Leicester/Leeds/Dewsbury 1877-82; Mills c.1898; rail weights in the object comments) | yes | The way cost is the installed permanent way by rail weight; the forge is the L&M formation and fencing. Applied values and arithmetic: [way-cost-and-maintenance-pass-2026-12-07](cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md). |
| Road ways | no | yes | partial (2011 motorway yard rates) | yes | Turnpike to motorway: construction and upkeep figures 1819-2021; the motorway object is the decisive 2.5x-too-cheap check. [infrastructure-cost-evidence](infrastructure-cost-evidence.md) §3 |
| Canal ways | no | yes | yes (7 named canals 1724-1905; itemised Leeds & Liverpool estimate) | yes | £1,850-5,560/km narrow and barge, £14,750-33,000/km ship; canals are deliberately zero-forge and unrenewed — for a canal the forging is the building, so the formation is folded into the per-class way cost and `forge_cost_water` goes to 0 at the costing pass (decision 2026-11-24, conflict 7 resolved). [infrastructure-cost-evidence](infrastructure-cost-evidence.md) §5 |
| Tram ways | no | partial (track £600/mile 1911; forge £600-1,200/km; 1930-31 permanent-way charge and capital) | no | partial | Street reservation basis. Forge corrected to 89,000 raw (GBP352.70/km), 225,000 being 2.54 times its own source; the 41 lb measured bind rejected. Maintenance target 446-526 raw a km-year (GBP42-50), the routine component of the measured 4.568 per cent a year, band 297-767 at a 25-40 year renewal life. [research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §2 |
| Narrow-gauge ways | no | partial (forge £250-620/km) | no | partial | Terrain-dominated forge basis only. [infrastructure-cost-synthesis](infrastructure-cost-synthesis.md) §5 |
| Monorail / maglev ways | no | yes (maglev: labour-adjusted overseas guideway rates) | partial (Munich 2007, Hamburg-Berlin 1993, Shanghai 2004, Changsha 2022) | partial | Maglev capital GBP128,000 a track-km at grade and GBP158,000 elevated (bands GBP105,000-160,000 and GBP130,000-195,000), structure only: the 1993 and 2007 German estimates agree within 4 and 7 per cent once deflated and labour-adjusted, and the Shanghai and Changsha rates bracket them. Maintenance 0.15 per cent of capital a year, raw 2,019 and 2,492, band 0.08-0.25 per cent. The linear motor and line-side power are charged nowhere because the pakset has no maglev electrification way object. [research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §3 |
| Bridges and viaducts | no | yes | yes (25 named viaducts 1828-1978) | partial | £/m ladders by material and span class; height and span are deliberately not costed in the data. [infrastructure-cost-evidence](infrastructure-cost-evidence.md) §4 |
| Tunnels | no | yes | yes (21 named tunnels 1779-1962) | partial | £/m by ground and method; two table artefacts recorded. [infrastructure-cost-evidence](infrastructure-cost-evidence.md) §4 |
| Piers, docks, quays | no | yes (per metre by construction) | partial (Margate 1853; Tilbury works) | yes | Per-metre ladder by construction type, shared with the bridge of the same material. The 111 pier rows are one tile of elevated structure each, with a deck (`grund_t::pierdeck`), and a pier and a bridge of one material are the same structure built with different tools: both fields take the measured per-metre rates of that one class, so a brick arch pier and a brick arch bridge carry identical `cost` and `maintenance`. The upkeep is Cudworth's measured rate per metre-year and is not a percentage of the capital. [objects/pier](objects/pier.md), [cost-balancing/recurring-cost-pass-2026-12-07](cost-balancing/recurring-cost-pass-2026-12-07.md), [infrastructure-cost-evidence](infrastructure-cost-evidence.md) §4 |
| Signals and signalboxes | no | yes (1912 post prices; mechanical vs colour light) | partial (Spetisbury 1901; Kent Coast; Tilbury 1929; Reading 1963) | partial | One signal object is one signal in reality (post with its arms or lamps); the general signalling infrastructure is represented by the signalbox cost (settled 2026-11-24). The 181 classified signal and sign objects carry the per-post class values; the other 29 roadsign objects carry the measured roadsign rates. A roadsign `.dat` price is in whole Simucredits. A signalbox carries the era's rate times its controlled-post count, in real 1900 GBP, deflated with the `buildings` series: GBP 33.708 a lever for the mechanical rows, and GBP 5,824.57 fixed plus GBP 589.879 a route for the power and modern rows (the fixed minimum building plus the marginal Euston rate, so the 488-route total is preserved); maintenance is GBP 19.46 a post-year for the power and modern rows and GBP 6.43 a box-year for the mechanical rows. [infrastructure-cost-evidence](infrastructure-cost-evidence.md) §7; [cost-balancing/signalbox-fixed-variable-2026-12-06](cost-balancing/signalbox-fixed-variable-2026-12-06.md); [cost-balancing/roadsign-capital-unit-error-2026-12-06](cost-balancing/roadsign-capital-unit-error-2026-12-06.md) |
| Roadsigns | no | yes (small signs 1935; traffic signals 1932, 1963 and 2017; level-crossing equipment 1965; motorway direction signs 2017; one-way and no-entry signs 2024) | partial | yes | The class values per object are in [cost-balancing/research-signal-lineside-prices](cost-balancing/research-signal-lineside-prices.md). A roadsign `.dat` price is in whole Simucredits; the applied values and the conversion are in [cost-balancing/roadsign-capital-unit-error-2026-12-06](cost-balancing/roadsign-capital-unit-error-2026-12-06.md). |
| Way objects (electrification) | no | yes | partial (Southern 1925; BR 1955 pair; Romford 1986) | yes | £/track-km ladders 1925-2016; pakset era order reversed (750 V DC cheaper than AC). [infrastructure-cost-evidence](infrastructure-cost-evidence.md) §8 |
| Crossings (level) | no | no | no | no | Field semantics only ([objects/crossing](objects/crossing.md)); no cost data. |
| Stations, platforms, shelters, bus stops | no | yes (platform £/m of face; canopies; shelters) | yes (25 forum station rows 1851-1984) | yes | Per-metre and per-item ladders by construction; station maintenance conflict unresolved (conflict 2). The eight goods and mail extension buildings are priced by floor area at a measured £/m² ladder (GBP225-1,800 each) and maintained at 1.5-5 per cent a year, not as passenger concourses. The standard and modern per-place rates are GBP 16.4352 and GBP 20.1097 after the 2026-12-06 source-year correction. [research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §5 |
| Depots | no | yes (per-unit rates: £750 a rail road, £187 a bus, £478 a tram car, £208 a horse, £1,304 a slip, £13,812-25,440 a hangar stand) | partial (8 named sheds 1851-1969) | partial | Capital: measured per-unit rate x size, deflated with the `buildings` series at the source year. A depot's `.dat` `cost` sets its price; `cost_depot_* x level` is the fallback, so the pass writes `cost` and `maintenance` and `level` is the size. Figures in [research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §4 and §9; route in [engine-feature-gaps](engine-feature-gaps.md#per-object-depot-price). Maintenance: 1.5 per cent of capital a year (band 1.0-2.0, report 16), charged through the depot `.dat` `maintenance` field, which is unscaled at 0.00792622 GBP per raw per month. |
| Airports (runways, terminals, hangars, towers) | no | yes (per m2 ladders; control towers £2.3m-£50m) | partial (Stansted 1991; Luton; Heathrow) | yes | Deflate modern £/m2 on the `buildings` index for pre-1950. [infrastructure-cost-evidence](infrastructure-cost-evidence.md) §9 |
| Power lines | no | yes (132/275 kV 1959; 400 kV 1965, 2012) | partial (the line rates) | yes | 132 kV £10,000/mile and 275 kV £25,000/mile 1959; 400 kV £65,800/mile 1965 and £1.6m/km 2012; maintenance £650/km-year. [infrastructure-cost-evidence](infrastructure-cost-evidence.md) §9 |
| Grid substations (engine `cost_transformer`) | **yes, applied 2026-12-07** | yes (CEB 1933; UKPN 2014) | partial | yes | Both `cost_transformer` and `cost_maintain_transformer` are whole Simucredits indexed on `buildings` in `New/config/prices.tab`: `cost_transformer=63082` (25,000 GBP1900, `DERIVED`, corroborated by CEB 1933 £16.2k-34.8k and UKPN 2014 £21.1k-34.9k) and `cost_maintain_transformer=17` (161.70 GBP1900/year, `ESTIMATE` floor from UKPN 2014 £165.31/site-year). [research-grid-substation-2026-12-07](cost-balancing/research-grid-substation-2026-12-07.md) |

## Buildings, land and engine-charged actions

| Class | Balanced | Class data | Item data | Extrapolate | Basis and pointer |
|---|---|---|---|---|---|
| Headquarters | **yes, applied 2026-12-07** | yes (BCO 12.0 m2 GIA/head; BCIS/BRE office upkeep; NER 1906 & Unilever 1932 £14.90/m2 GIA) | partial | yes | `cost_multiply_headquarter=10000` in `New/config/simuconf.tab`; `HQ1`-`HQ4` carry `level=1,1,1,1,2,4,8` and unscaled `maintenance=328,328,328,298,1004,2092,3765` (28.34-358.11 GBP1900/year fabric upkeep across 240-2,160 m2 GIA). Paid `staff[N]` and `employment_capacity` are separate engine fields. [research-headquarters-2026-12-07](cost-balancing/research-headquarters-2026-12-07.md); [hq-rebalance-targets-2026-12-07.csv](cost-balancing/hq-rebalance-targets-2026-12-07.csv) |
| Industry buildings | no | no | no | no | Whole class unmeasured; `buildings` index gives movement but no base level. |
| City buildings | no | no | no | no | Whole class unmeasured; forum holds no pre-1845 building prices. |
| Land purchase (city and country) | no | yes (Savills farmland; JST house price proxy) | n/a | n/a | 1900 anchors provisional against `meters_per_tile` scaling ([prices-config](prices-config.md)). |
| Land alteration (raise/lower, cuttings, embankments) | no | yes (formation £110-400/km; earthworks 9d-1s 3d a cubic yard; derived cutting-depth table) | partial (L&M 1830; Tring; Grand Junction contracts) | partial | The derived table rests on assumed slopes; "per km for a stated cross-section" not established. [infrastructure-cost-evidence](infrastructure-cost-evidence.md) §2 |
| Tree removal | no | no | no | no | Engine key coverage only. |
| Building and field removal | no | no | no | no | Engine key coverage only. |
| Trees (planting) | no | no | no | no | No cost data of any kind. |
| Groundobj, fences, ground | no | no | no | no | No costed groundobj present. |
| Forge costs (`forge_cost_*`) | **yes, applied 2026-12-07** | yes | yes (L&M 1830, Telford 1825, Arup 2012, Gatwick 1960, Munich 2007) | yes | The forge is measured from a component account that separates the formation from the way. Applied settings and derivation: [way-cost-and-maintenance-pass-2026-12-07](cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md). |
| Engine finance settings (`cost_depot_*`, `cst_*`) | no | partial (per action, from structure ladders) | no | partial | Unscaled by length; receive only inflation adjustment. [infrastructure-base-costs](infrastructure-base-costs.md) |

## Config-driven costs (not object costs, for completeness)

| Class | Balanced | Class data | Item data | Extrapolate | Pointer |
|---|---|---|---|---|---|
| Fuel (`config/fuel.tab`) | no | yes (coal, oil, electricity, jet series) | n/a | n/a | [fuel-evidence](fuel-evidence.md); open M3 (steam unit question). |
| Crew wages (`config/staff.tab`) | no | yes (1907 grades; 1914-61 Hansard; 1946; 1956-68 Table 50; NES 1980; ASHE 1999-2026; sea grades 1912-1960 NMB and ASHE; air grades 1924-1969 and ASHE) | n/a | n/a | [staff-wages](staff-wages.md), [staff-wages/reconstruction](staff-wages/reconstruction.md) and [staff-wages/post-1980](staff-wages/post-1980.md); review workbook `New/staff-wages.xlsx`; gaps 1926-68 by grade, 1981-98, sea 1938-66/1981-89 and air 1909-23/1925-53/1955-68/1970-98. |
| Revenue rates (fares, mail, goods) | no | yes (statutory schedules; charged-rate series) | n/a | n/a | [goods-rate-evidence](goods-rate-evidence.md); [class](class.md). |

## Cross-cutting status

- **Pre-pass cost gate.** Every cost pass runs
  `py -3 New/ai/cost-balancing/validate_traction_maintenance.py` and treats a hard failure as a
  stop. The invariants are the duty identity (implied annual duty within 6 per cent of the measured
  or class duty), the wear rebase (the mean of `runningcost` and `max_running_cost` equals the
  whole-life per-km target within 2 per cent), the `U <= C` upgrade cap, and the electric/diesel
  per-kW pair. The method is in [vehicle-cost-model](vehicle-cost-model.md); the defect record is
  [cost-balancing/forensic-electric-diesel-maintenance-2026-12-05](cost-balancing/forensic-electric-diesel-maintenance-2026-12-05.md).
- Conversion and normalisation method: established and recorded
  ([prices-config](prices-config.md#unit-conversion),
  [infrastructure-base-costs](infrastructure-base-costs.md#the-conversion-chain)); the workbook x8
  trap is recorded in [balance-synthesis](balance-synthesis.md).
- Class data sufficient to extrapolate, in summary: rail carriages, rail wagons, multiple units,
  road vehicles, ships, aircraft, rail ways, road ways, canal ways, piers, stations, airports,
  electrification, power lines, grid substations, horses, forge costs. Partial: locomotives (steam
  with known weight only), inland boats, trams, tram ways, maglev ways and vehicles, narrow-gauge
  and monorail, bridges, tunnels, signals, roadsigns, depots, land alteration. No: crossings,
  industry and city buildings, trees, ground objects.

## Open questions

- Does the register need a per-item tier below the spreadsheets for items where no spreadsheet row
  can hold the derivation (for example the locomotive per-ton method needs each engine's weight)?
- Should the revenue-side classes (fares, goods rates) remain in this register or move to
  [balancing](balancing.md) once the cost work is under way?
