---
status: draft
verified: New ex-15 working tree, 2026-12-08
---
# Primary-Source Cost and Technical Data Gaps (2026-12-08)

**Covers**: verified primary-source nominal prices, repair accounts, maintenance ratios, rebuild costs and empty weights collected on 2026-12-08 to resolve vehicle-balancing gaps across road traction engines, electric and hybrid buses, tramcars, narrow-gauge rolling stock, water vessels, aircraft and standard-gauge rail in `Pak128.Britain-Ex`.

Every numeric value in this register was read directly from a fetched webpage, downloaded document or visually inspected scan of an original printed page. All monetary figures are recorded in nominal currency of the stated year of money. Evidence grades follow [evidence-standards](../evidence-standards.md) (`MEASURED`, `STATED`, `UNAVAILABLE`) and source tags follow [claim-tags](../claim-tags.md).

## Terms

- **Year of Money**: The nominal calendar or financial year in which a quoted price or statutory accounting return was stated.
- **Nominal Horse-Power (NHP)**: The Victorian British commercial cylinder-bore rating used by traction-engine makers (for example 6 NHP, 8 NHP or 10 NHP). Contemporary papers (J. McLaren, 1891) state that indicated horse-power was roughly four times nominal horse-power.
- **Board of Trade *Railway Returns* (pre-1913 format)**: Statutory annual returns for British and Irish railways before the Railway Companies (Accounts and Returns) Act 1911 took effect in 1913. Table No. 3 combines footplate wages, coal, water, oil, stores and locomotive repairs into **Locomotive Power**, and combines passenger carriage and goods wagon upkeep into **Repairs and Renewals of Carriages and Waggons** (`C&W`).
- **Abstract B and Abstract C (1911 Act format)**: Statutory railway accounts from 1913 onward separating **Abstract B (Maintenance and Renewal of Rolling Stock)** into **(1) Locomotives**, **(2) Carriages** and **(3) Wagons** — each dividing **Repairs and Partial Renewals** from **Complete Renewals** — from **Abstract C (Locomotive Running Expenses)** covering crew wages, fuel, water and lubricants.
- **Pre-decimal British currency (£ s. d.)**: Pre-1971 pounds sterling of 20 shillings (`s.`) and 240 old pence (`d.`).
- **Operating Empty Weight (`OEW`) / Empty Weight**: Airframe empty weight published in manufacturer Airport Planning manuals (`ACAP`) or aviation technical references; distinguished explicitly from Maximum Design Zero Fuel Weight (`MZFW`).

---

## Part I — Road Traction Engines, Electric/Hybrid/Trolley Buses, Tramcars and Narrow-Gauge Rolling Stock

### 1. Victorian and Edwardian British Steam Road Locomotives (1860–1895)

#### 1.1 New-build purchase prices (GBP)

Contemporary Royal Agricultural Society trial tables confirm that a 6 NHP traction engine weighed 5.2–5.9 tons working (Aveling & Porter 6 NHP: 5 tons 4 cwt 2 qr 6 lb, *The Engineer*, 7 July 1871, p. 6; Charles Burrell 6 NHP: 5 tons 17 cwt, *The Engineer*, 4 February 1876, p. 79), an 8 NHP engine weighed 8–9 tons (Burrell 8 NHP: 8 tons 17 cwt 3 qr), and a 10 NHP engine weighed ~11 tons (Aveling & Porter 10 NHP: 11 tons 4 cwt 3 qr).

| Builder and model | Size / weight | Price (GBP) | Year of money | Exact scope | Grade | Source |
|---|---|---|---|---|---|---|
| J. Aveling (Aveling & Porter), Patent Agricultural Locomotive | 10 NHP | £420 | 1862 | 1862 London International Exhibition catalogue price, complete with tender, water tank, chain, steerage and brake; also cited by Kent farmers in Head (1873), p. 76 | `STATED` | `[LITERATURE:https://gracesguide.co.uk/1862_London_Exhibition:_Catalogue:_Class_IX.:_J._Aveling]` ; `[LITERATURE:https://zenodo.org/records/1833140/files/article.pdf]` |
| Charles Burrell, Boydell's Traction Engine | 10 NHP | £750 | 1862 | 1862 London International Exhibition catalogue price with Boydell endless-railway wheels complete | `STATED` | `[LITERATURE:https://www.gracesguide.co.uk/1862_London_Exhibition%3A_Catalogue%3A_Class_IX.%3A_Charles_Burrell]` |
| E. R. & F. Turner Ltd (Ipswich), Traction Engines | 5 / 8 / 10 NHP | £280 / £340 / £370 | 1865 | Published secondary history of Agricultural & General Engineers Ltd citing 1865 launch prices | `STATED` | `[LITERATURE:https://www.paxmanhistory.org.uk/paxagel.htm]` |
| John Fowler & Co. (Leeds), wrought-iron wheels | 8 NHP | £512 | c. 1872–1873 | Actual capital outlay recorded for Farnley Iron Co. and Low Moor Iron Co. (John Head, *Min. Proc. ICE* 36, April 1873, pp. 78–79) | `MEASURED` | `[LITERATURE:https://zenodo.org/records/1833140/files/article.pdf]` |
| John Fowler & Co. (Leeds), india-rubber wheels | 8 NHP | £651 | c. 1872–1873 | Actual capital outlay recorded for Messrs. Lister, Manningham Mills near Bradford (Head 1873, p. 77) | `MEASURED` | `[LITERATURE:https://zenodo.org/records/1833140/files/article.pdf]` |
| British 8 NHP contractor's traction engine (near Doncaster) | 8 NHP | £560 | c. 1890–1891 | J. McLaren, *Min. Proc. ICE* 103 (1891): engine £560 + 4 sprung wagons £332 = £892 ("say £900"; OCR-damaged currency glyphs cross-checked arithmetically) | `STATED` | `[LITERATURE:https://doi.org/10.1680/imotp.1891.20546]` |
| Marshall, Sons & Co. / Aveling & Porter 5–6 t (6 NHP) traction engine price | 5.2–5.9 t | `UNAVAILABLE` | 1860–1895 | Undigitised MERL order notebooks (`TR MAR ET3/1`) and *The Engineer* trial tables omit 6 NHP traction-engine sale prices | `UNAVAILABLE` | `[LITERATURE:https://merl.reading.ac.uk/wp-content/uploads/sites/10/2017/04/TR-MAR.pdf]` |

#### 1.2 Annual repair accounts (1860–1895)

Audited multi-year repair accounts isolating traction-engine repairs from depreciation, wagons and fuel are `UNAVAILABLE` in digitised sources. Head (1873, pp. 76–79) and McLaren (1891) publish only percentage-of-capital estimates (2.5% on a new £781 Lister plant, visually verified against OCR; 20% combined wear-and-tear on a £555 Kent plant + 3 wagons), which are excluded as routine-maintenance derivations under [maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md).

---

### 2. Battery-Electric, Diesel-Electric Hybrid and Trolleybus Maintenance Ratios

#### 2.1 UK Battery-Electric Bus (`BEB`) vs Diesel maintenance per km

Public UK reports — including DfT/TRL *Low Emission Bus Scheme (LEBS) Monitoring Programme Final Report* (March 2022, p. 13, `[LITERATURE:https://assets.publishing.service.gov.uk/media/646f304c24315700136f4228/lebs-monitoring-report.pdf]`) — report qualitative maintenance savings for BEBs and publish appraisal/TCO benchmarks (`STATED`), corroborated by US National Renewable Energy Laboratory (`NREL`) work-order measurements (`MEASURED`).

| Source | Diesel | BEB | Ratio (`BEB / Diesel`) | Currency & year | Exact scope | Grade | Source |
|---|---|---|---|---|---|---|---|
| UK DfT *Greener Bus Tool* (Feb 2026), `I- Veh Maint Cost` (`H2SM v3.0.3`) | £0.3571/km | £0.2629/km | **0.736** | GBP, 2017 | Official ZEBRA vehicle maintenance per km (excludes depot chargers; hybrid £0.3571/km, hydrogen £0.2891/km, CNG £0.2251/km) | `STATED` | `[LITERATURE:https://assets.publishing.service.gov.uk/media/69a81745a2495f2d259f1437/greener-bus-tool.xlsm]` |
| EY for Scottish Government, *Scottish Bus Electrification* (Sept 2020), pp. 19–20, 33 | SD 14.99 p/km; DD 15.52 p/km | SD 11.47 p/km; DD 13.33 p/km (vehicle-only) | **SD 0.765; DD 0.859** | GBP, FY 2020 | 50,000 mi/yr over 15-yr life; excludes mid-life battery pack cell replacement and charger upkeep | `STATED` | `[LITERATURE:https://www.zemo.org.uk/assets/reports/EY_Report_Low_Carbon_Investment_-_Scottish_Bus_Electrification_commercial_and_economic_content_report.pdf]` |
| Zenobē, *Charging Forward* (Nov 2024), Annex 2 p. 20 | £23,400/yr (29.08 p/km) | £18,000/yr (22.37 p/km) | **0.769** | GBP, 2024 | UK double-deck TCO benchmark at 50,000 mi/yr (mid-life battery funded separately in lease) | `STATED` | `[LITERATURE:https://www.zenobe.com/wp-content/uploads/2024/11/Zenobe_EV_Report_Charging-Forward.pdf]` |
| Leicester City Council, *ZEBRA Full Business Case* (Aug 2021), pp. 5, 31 | £10,200/yr | £5,200/yr (bus + chargers) | **0.510** | GBP, 2021 | 6-bus contracted fleet (battery replacement at Year 9 capitalised separately at £130k/bus) | `STATED` | `[LITERATURE:https://www.leicester.gov.uk/sites/default/files/2026-01/zebra-fbc-commercial-case-redacted.pdf]` |

#### 2.2 US NREL empirical fleet work-order evaluations (`MEASURED`, USD)

| Agency & report | Baseline | BEB / Hybrid | Ratio | Period & scope | Source |
|---|---|---|---|---|---|
| County Connection (CA), NREL/TP-5400-72864 (Dec 2018) | Diesel $0.44/mi | BEB $0.39/mi | **0.886** (propulsion 0.71) | 2017–18 work orders excl. warranty & accidents; BEBs under warranty, slower circulator duty | `[LITERATURE:https://afdc.energy.gov/files/u/publication/zero-emission_evaluation_county_connection_bec.pdf]` |
| King County Metro (Seattle), NREL (Mar 2019) | Diesel $0.46/mi | Hybrid $0.32/mi; BEB $0.26/mi | **Hybrid 0.70; BEB 0.565** | 2016–17 work orders excl. warranty & accidents; BEBs under full OEM warranty | `[LITERATURE:https://doi.org/10.21949/1503508]` |
| Long Beach Transit (CA), NREL/TP-5400-75582 (2020) | CNG $0.56/mi | BEB $0.47/mi | **0.839** vs CNG | 2019 work orders; BEBs under warranty | `[LITERATURE:https://docs.nlr.gov/docs/fy20osti/75582.pdf]` |
| Foothill Transit (CA), NREL/TP-5400-80022 (Jun 2021) | CNG $0.320–0.354/mi | Aged Pomona BEB $0.500–0.564/mi; Arcadia BEB $0.364/mi | **1.56–1.76** aged; **1.03** new | 81-month dataset showing out-of-warranty aging and slow-duty cost inflation on early-generation Proterra BEBs | `[LITERATURE:https://docs.nlr.gov/docs/fy21osti/80022.pdf]` |

#### 2.3 Trolleybus vs Diesel maintenance ratio

| Source | Diesel | Trolleybus | Ratio (`Trolleybus / Diesel`) | Scope | Grade | Source |
|---|---|---|---|---|---|---|
| Booz, Allen & Hamilton (1991), 5-city North American study (Tbus UK table) | 5-city mean $1.416/mi | 5-city mean $1.046/mi | **0.739** (SF 0.851, Van 0.772, Sea 0.762, Phi 0.802, Day 0.534) | Vehicle maintenance per mile (excludes overhead wires and substations) | `STATED` | `[LITERATURE:http://tbus.org.uk/tbus.pdf]` |
| LACMTA Report 1302 (2004), quoted in CARB ICT Appendix G (2020) | 100 | 68 (vehicle-only) | **0.68** vehicle-only | San Francisco Muni comparative index | `STATED` | `[LITERATURE:https://ww2.arb.ca.gov/sites/default/files/2020-06/Appendix%20G%20Literature%20Review%20on%20Transit%20Bus%20Maintenance%20Cost.pdf]` |
| King County Metro (Seattle), NREL (Mar 2019) | $0.46/mi (14.6 mph) | $0.46/mi (9.0 mph) | **1.000** | Slower steep downtown routes under warranty | `MEASURED` | `[LITERATURE:https://doi.org/10.21949/1503508]` |
| UK municipal trolleybus comparative accounts | `UNAVAILABLE` | `UNAVAILABLE` | `UNAVAILABLE` | LowCVP/Ricardo 2013 states UK trolleybus differential unknown | `UNAVAILABLE` | `[LITERATURE:https://www.zemo.org.uk/assets/reports/LowCVP-Ricardo%20Bus%20Roadmap%20FINAL.pdf]` |

---

### 3. Blackpool Tramcars (1950–2004) and Feltham Tramcar (1931)

| Tramcar class | Build / rebuild cost (GBP) | Year of money | Exact scope | Grade | Source |
|---|---|---|---|---|---|
| **Blackpool Coronation** (Nos. 304–328, 25 cars) | **£13,170 complete car** | 1950 | Steve Palmer, *Blackpool's Trams Past & Present* (Venture, 2007), p. 22: Charles Roberts body £4,902 + Crompton Parkinson Vambac electrical £2,503 + Maley & Taunton hornless bogies £5,765 = £13,170/car (£329,250 for 25 cars) | `STATED` | `[LITERATURE:https://www.lthlibrary.org.uk/library/MDS/BlackpoolTrams.pdf]` |
| **Blackpool Centenary** (prototype No. 641) | **£138,000 complete car** | 1983–1984 | Palmer (2007), p. 90: East Lancashire Coachbuilders body tender £59,000 + Brush chopper electrical £27,000 + Wickham bogie frames reusing wheelsets; total deemed £138,000 against £330,000 for a continental Duewag car | `STATED` | `[LITERATURE:https://www.lthlibrary.org.uk/library/MDS/BlackpoolTrams.pdf]` |
| **Blackpool Jubilee** (Nos. 761–762) | `UNAVAILABLE` | 1976–1982 | Only a £40,000 partial grant for 762 is printed (Palmer 2007, p. 82) | `UNAVAILABLE` | `[LITERATURE:https://www.lthlibrary.org.uk/library/MDS/BlackpoolTrams.pdf]` |
| **Blackpool Millennium** (rebuilt 1998–2004 from Balloons 707, 709, 718, 724) | `UNAVAILABLE` | 1998–2004 | Fleet list verified (Balloon 711 was a separate 2012 widened-door modification); rebuild price per car unlocated | `UNAVAILABLE` | `[LITERATURE:https://www.lthlibrary.org.uk/library/MDS/BlackpoolTrams.pdf]` ; `[LITERATURE:https://www.blackpool.cc/blackpool-millennium-trams/]` |
| **Feltham Tramcar** (1931 new build, Union Construction Co.) | `UNAVAILABLE` | 1931 | Original 1931 new-build contract price unlocated (only 1949–51 second-hand resale to Leeds at £500/car is published, which is excluded as a new-build price) | `UNAVAILABLE` | `[LITERATURE:https://www.ltmuseum.co.uk/collections/collections-online/vehicles/item/1981-532-part-0]` |

---

### 4. British and Irish Narrow-Gauge Rolling Stock Maintenance and Locomotive Prices

#### 4.1 Visually verified 1932–1933 Irish 3 ft statutory Abstract B accounts (`MEASURED`, nominal GBP)

Transcribed directly from scanned statutory annual reports under the Railway Companies (Accounts and Returns) Act 1911 in the Córas Iompair Éireann (`CIÉ`) historical archive (`[LITERATURE:https://www.cie.ie/getContentAsset/3667f40b-5781-4cdc-a6f2-9480f99d1d0b/7bb26847-c361-42bb-98b0-48e612da32bf/IrBrRailCo_1933.pdf?language=en-ie]`). All three companies recorded zero Complete Renewals in 1932 and 1933.

| Company & year (3 ft gauge) | Stock & engine mileage | Abstract B(1) Locomotives (total / direct) | Loco maint. / loco-yr & d/eng-mi | B(1) share of B(1)+C | Abstract B(2) Carriages / pass.-carr-yr | Abstract B(3) Wagons / traffic wagon-yr |
|---|---|---|---|---|---|---|
| **Clogher Valley — 1932** (100% steam) | 6 steam locos; 13 pass. carr. (20 coach.); 97 traffic wagons; 69,945 eng-mi | £1,294 (£1,101 direct) | **£215.67/yr** (4.44 d/eng-mi) | 26.8% | £268 (**£20.62**) | £457 (**£4.71**) |
| **Clogher Valley — 1933** (6 steam + 1 railcar) | 7 power units; 13 pass. carr.; 97 wagons; 71,205 mi | £904 16s 5d (£755 direct) | **£129.26/unit-yr** (3.05 d/mi) | 28.7% | £150 (**£11.54**) | £310 (**£3.19**) |
| **Londonderry & Lough Swilly — 1932** (100% steam) | 16 steam locos; 44 pass. carr.; 276 traffic wagons; 168,997 eng-mi | £2,841 (£2,462 direct) | **£177.56/yr** (4.03 d/eng-mi) | 24.3% | £706 (**£16.05**) | £1,313 (**£4.76**) |
| **Londonderry & Lough Swilly — 1933** (100% steam) | 15 steam locos; 44 pass. carr.; 276 traffic wagons; 118,881 eng-mi | £2,365 12s 9d (£2,028 direct) | **£157.71/yr** (4.78 d/eng-mi) | 29.1% | £560 (**£12.72**) | £771 (**£2.79**) |
| **County Donegal (CDRJC) — 1932** (steam + railcars) | 17 steam + 7 railcars; 43 pass. carr.; 309 wagons; 384,560 mi | £4,328 gross (£4,015 direct) | **£180.33/unit-yr** (2.70 d/mi) | 25.2% | £1,130 (**£26.28**) | £1,661 (**£5.38**) |
| **County Donegal (CDRJC) — 1933** (steam + railcars) | 17 steam + 8 railcars; 43 pass. carr.; 309 wagons; 378,098 mi | £4,615 gross (£4,362 direct) | **£184.61/unit-yr** (2.93 d/mi) | 30.8% | £686 (**£15.96**) | £1,457 (**£4.72**) |

Pre-1913 Board of Trade *Railway Returns* visually transcribed for 1873 (`[LITERATURE:https://archive.org/details/railwayreturnsr00tradgoog/page/n96]`) and 1905 (`[LITERATURE:https://archive.org/details/railwayreturnsr00deptgoog/page/n128]`) confirm combined `C&W` upkeep of £0.36–£2.66/veh-yr on wagon-heavy British lines (Festiniog 1905: £1.00 across 1,317 vehicles) and £5.24–£9.05/veh-yr on bogie-carriage-heavy lines (Vale of Rheidol £5.24; Lynton & Barnstaple £9.05), alongside Locomotive Power (fuel + crew + repairs) of £155–£456/loco-yr in England & Wales versus £837/loco-yr standard-gauge average. Modern Festiniog Railway Company 2019 audited net Boston Lodge ex-fuel cost is £862,279 aggregate (`[LITERATURE:https://www.festrail.co.uk/pdf/FFR_2019_ACCOUNTS.pdf]`), with per-vehicle disaggregation `UNAVAILABLE`.

#### 4.2 Narrow-gauge locomotive purchase prices (GBP)

| Locomotive | Gauge & weight | Price (GBP) | Year of money | Exact scope | Grade | Source |
|---|---|---|---|---|---|---|
| Hunslet 0-4-0ST Penrhyn Mainline (*Blanche* / *Linda*) | 1 ft 10¾ in, 12.25 t | **£800 each** | 1893 | New from Hunslet Engine Co., Leeds | `STATED` | `[LITERATURE:https://www.festipedia.org.uk/wiki/Blanche]` |
| Hunslet 0-4-0ST Dinorwic "Alice" class (*Alice*) | 1 ft 10¾ in, 6.0 t | **£550** | 1902 | Supplied to Dinorwic Quarry, order 24820 | `STATED` | `[LITERATURE:https://bala-lake-railway.co.uk/steam-locos/alice/]` |
| Manning Wardle Lynton & Barnstaple 2-6-2T (*Yeo* / *Exe* / *Taw*) | 1 ft 11½ in, 27.25 t | **£1,100 each** | 1896–1898 | Accepted Manning Wardle tender for 3 locomotives | `STATED` | `[LITERATURE:http://www.ngrs.org/downloads/TNG.1-100/tng47-apr-1968.pdf]` ; `[LITERATURE:https://www.gaugemasterretail.com/rightlines-article/baldwin-locomotive.html]` |
| Beyer, Peacock Garratt K1 & K2 (0-4-0+0-4-0T) | 2 ft 0 in, 33.5 t | **£3,462 each** | 1909 | Ordered for Tasmanian Government Railways (AUD = GBP parity 1909) | `STATED` | `[LITERATURE:https://www.railtram.com.au/the-world-s-first-garratt-locomotiv]` |
| Hudswell Clarke 2 ft 0-4-0WT *Mena* | 2 ft 0 in, 5.5 t | **£400** | 1912 | New to Barry Sand & Gravel Co. | `STATED` | `[LITERATURE:http://www.ngrs.org/downloads/TNG.1-100/tng39-sep-1965.pdf]` |
| W. G. Bagnall 2 ft 0-4-2T *Isaac* | 2 ft 0 in, 16.0 t | **£5,540** | 1953 | New for Rustenburg Platinum Mines | `STATED` | `[LITERATURE:https://lynton-rail.org.uk/page/locomotives]` |
| Ballymena & Larne 3 ft stock average (W. Lewis 1882, pp. 16–17) | 3 ft 0 in | Locos **£1,450**; 35 ft bogie carr. **£530**; coal trucks **£40** | 1882 | Stated average fleet unit purchase prices | `STATED` | `[LITERATURE:https://distantreader.org/stacks/trust/ien/ien_35556042946624.txt]` |
| SAR Class `NGG16` & 1954–1985 2 ft diesel locomotives (`Hibberd`, `Baguley-Drewry`, `Funkey`) | 2 ft 0 in | `UNAVAILABLE` | 1937–1985 | Undigitised Beyer Peacock order books; only second-hand preservation transfers located for 2 ft diesels | `UNAVAILABLE` | `[LITERATURE:https://www.festipedia.org.uk/wiki/Harlech_Castle]` |

---

## Part II — Water Vessels, Aircraft and Standard-Gauge Rail

### 5. Water Vessels

| Subject | Nominal value | Currency | Year of money | Exact scope | Grade | Source |
|---|---|---|---|---|---|---|
| BHC `AP1-88` (UK BHC/Hovertravel) | `UNAVAILABLE` | GBP | 1983–1989 | Only £1.24m development funding and BHC target ("half SR.N6 cost") published | `UNAVAILABLE` | `[LITERATURE:https://www.islandecho.co.uk/40-years-of-the-ap1-88-hovercraft-from-ryde-to-russia/]` |
| `AP1-88` licence-built comparator (*Courier*, NQEA Cairns) | 2,800,000 | AUD | 1986 | Reported Australian licence-built construction cost | `STATED` | `[LITERATURE:https://intown.com.au/historic/the-hovercraft-courier.htm]` |
| Griffon Hoverwork `BHT-130` (*Suna-X*, Alaska) | ~9,000,000 | USD | 2007 | Craft acquisition only (excludes $7m terminal) | `MEASURED` | `[LITERATURE:https://dot.alaska.gov/sereg/projects/mid_region/assets/MRA_Air-Cushion_Vehicle_Memorandum.pdf]` |
| Griffon Hoverwork `BHT-130` (*Solent Express*, Hovertravel) | 6,000,000 | GBP | 2007 | Acquisition from Hoverwork (Ferrer 2015) | `STATED` | `[LITERATURE:https://jmr.unican.es/jmr/article/view/338]` |
| Handysize bulk carrier (18,000 dwt / 30,000 dwt) | 3.1m / 3.5m / 3.6m (18k dwt); 3.7m / 3.8m / 4.3m (30k dwt) | USD | 1963 / 1964 / 1965 | UNCTAD *Review of Maritime Transport 1972–73* Table 17 (Fearnley & Egers contract prices) | `MEASURED` | `[LITERATURE:https://commons.wmu.se/cgi/viewcontent.cgi?article=1000&context=uromt]` |
| British steam drifter (generic benchmark) | £10,000 or upwards | GBP | 1938 | HL Deb 5 July 1938, vol. 110, col. 568 (motor replacement "about one-third"); *Lydia Eva* 1930 price `UNAVAILABLE` | `STATED` | `[LITERATURE:https://api.parliament.uk/historic-hansard/lords/1938/jul/05/herring-industry-bill]` |
| Scottish wooden motor drifter comparator (*Gleanaway* KY 40, 75 ft) | ~2,800 | GBP | 1930 | Built by J. & G. Forbes, Sandhaven (GRT unstated) | `STATED` | `[LITERATURE:https://www.cellardyketrust.org/further-cellardyke-research/cellardyke-boatbuilders/5/]` |
| *TS Invicta (III)* (4,178 GRT) 1939 new-build / 1946 oil conversion | £276,434 new-build; conversion `UNAVAILABLE` | GBP | 1939 / 1946 | Initial Denny build price stated; 1946 Walker coal-to-oil conversion cost unlocated | `STATED` / `UNAVAILABLE` | `[LITERATURE:https://www.doverferryphotosforums.co.uk/ts-invicta-iii-past-and-present/]` |

### 6. Aircraft

| Subject | Nominal value | Unit / Currency | Year | Exact scope | Grade | Source |
|---|---|---|---|---|---|---|
| Rigid airship `LZ 10 Schwaben` (`LZ 6` `UNAVAILABLE`) | 650,000 | German Goldmarks | 1911 | Secondary compilation; primary yard ledger unlocated | `STATED` | `[LITERATURE:https://airliner.narod.ru/2dirigible/lz-10.htm]` |
| Rigid airship `LZ 127 Graf Zeppelin` | 7,000,000 | Reichsmarks (RM) | 1925–1928 | Reported funds required to build (Airships.net) | `STATED` | `[LITERATURE:https://www.airships.net/blog/zeppelin-eckener-spende/]` |
| Rigid airship `LZ 129 Hindenburg` | 2,600,000 USD / 500,000 GBP | USD / GBP | 1936–1937 | Smithsonian 2012 catalogue & 1937 *Lincolnshire Echo* estimate | `STATED` | `[LITERATURE:https://repository.si.edu/server/api/core/bitstreams/a6bc03bf-2a3b-4541-acc8-8e3816392537/content]` ; `[LITERATURE:https://www.britishnewspaperarchive.com/blog/the-hindenburg-disaster-as-told-by-our-newspapers]` |
| `Lockheed L-049 Constellation` empty weight | 49,392 lb (22,404 kg) | lb / kg | N/A | FAA Specification A-763 Rev 19 omits OEW; secondary sources state 49,392 lb empty weight | `STATED` | `[LITERATURE:https://www.enginehistory.org/BBimages/A-763%20REV19.pdf]` ; `[LITERATURE:https://en.wikipedia.org/wiki/Lockheed_L-049_Constellation]` |
| `Boeing 737 MAX 7` (`737-7`) published OEW | `UNAVAILABLE` | lb / kg | N/A | Boeing ACAP `D6-38A004` Rev K (July 2025) omits OEW from Model 737-7 table | `UNAVAILABLE` | `[LITERATURE:https://www.boeing.com/content/dam/boeing/v2/airports/acaps/737MAX%5FRevK.pdf]` |
| Narrowbody (A320) seat-only retrofit | $150k seats + $7k belts + $20k covers + $9k–$15k cushions + ~$8k labour | USD | 2010 | *Aircraft Commerce* Issue 68 (Feb/Mar 2010), hardware + 1 MH/seat installation; widebody `UNAVAILABLE` | `STATED` | `[LITERATURE:https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Maintenance/2010/ISSUE68_MTCE_B.pdf]` |
| `Airspeed Ambassador` (AS.57) BEA launch order | £3,000,000 for 20 aircraft (£150k mean) | GBP | 1948 | Sept 1948 BEA launch order (secondary historical consensus; 1957 Butler resale excluded) | `STATED` | `[LITERATURE:https://en.wikipedia.org/wiki/Airspeed_Ambassador]` |

### 7. Standard-Gauge Rail

| Subject | Nominal value | Currency | Year of money | Exact scope | Grade | Source |
|---|---|---|---|---|---|---|
| `HTA` 102 t bogie coal hopper (Thrall Europa / EWS) | £60,000/wagon (£50m for 845 wagons) | GBP | 2000 | New-build 18 m coal hopper handover report (*York Press*, 8 Dec 2000); `TEA`, `FCA`/`FIA`/`FSA` and `Cartic-4` new-build prices `UNAVAILABLE` | `MEASURED` | `[LITERATURE:https://www.yorkpress.co.uk/news/7949377.50m-wagons-roll-for-york-firm/]` |
| `BR Class 57` rebuild (Freightliner 6-loco batch) | £500,000 per locomotive | GBP | 1998 | Purchase of donor Class 47s from Adtranz for Brush conversion (*Railway Gazette*, 1 May 1998) | `MEASURED` | `[LITERATURE:https://www.railwaygazette.com/news/1998/05/01/steady-workload-at-brush/]` |
| `BR Class 31/1` re-engining forecast | Up to £6,000,000 for 263 locos | GBP | 1964 | *Modern Railways* Sept 1964 fleet forecast (~£22,814/loco arithmetic mean); contract outturn `UNAVAILABLE` | `STATED` | `[LITERATURE:https://brdatabase.info/locoqry.php?action=class&id=28&page=history&type=D]` |
| `BR Class 483` (1989–90) & `BR Class 769` (2017–20) full conversion costs | `UNAVAILABLE` | GBP | 1989–2020 | Only partial Welsh Gov (£1.9m) + Arriva (£1.0m) launch funding published for 5 × Class 769 units | `UNAVAILABLE` | `[LITERATURE:https://www.modernrailways.com/article/class-769s-wales]` |
| `DLR` `B90` (1989) & `B2007` (2005–06) contracts | B90 £9.85m (10 cars); B2007 £45m (24 cars) & £50m (31 cars) | GBP | 1989 / 2005 / 2006 | Hansard 6 Feb 1989 c539W & *Railway Gazette* 13 Mar 2008; `P86`/`B92` rolling-stock-only prices `UNAVAILABLE` | `MEASURED` | `[LITERATURE:https://api.parliament.uk/historic-hansard/written-answers/1989/feb/06/docklands-light-railway]` ; `[LITERATURE:https://www.railwaygazette.com/urban/2008/03/13/docklands-light-railway-car-unveiled/]` |
| `BR Class 800` (bi-mode) vs `Class 801` (electric) IEP | Class 801 £2.4m–£2.43m/car; Class 800 £2.8m–£2.93m/car | GBP | 2012 | DfT per-vehicle figures at July 2012 financial close; NAO HC 531 whole-life PFI PV £7.65bn (2014 prices) over 27.5 yrs | `MEASURED` | `[LITERATURE:https://www.railjournal.com/rolling-stock/britains-intercity-express-programme-reaches-financial-close/]` ; `[LITERATURE:https://www.nao.org.uk/wp-content/uploads/2014/07/Procuring-new-trains.pdf]` |
| `BR Class 195` (DMU) + `Class 331` (EMU) CAF Civity | £490m–£492m combined for 98 trains / 281 vehicles | GBP | 2016–2017 | Eversholt Rail combined procurement/financing (140 DMU + 141 EMU cars; class split `UNAVAILABLE`) | `MEASURED` | `[LITERATURE:https://eversholtrail.co.uk/news/eversholt-rail-to-finance-new-trains-for-northern-franchise/]` ; `[LITERATURE:https://media.northernrailway.co.uk/news/engineering-northerns-modernisation-plans]` |
