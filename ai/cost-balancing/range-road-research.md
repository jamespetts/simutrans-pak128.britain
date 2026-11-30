# Range research: fuel capacity of road vehicles (draft for user review)

**Sector**: the 520 fuelled road vehicles in `ai/temp/range-inventory-road.csv` — rows with a
non-empty `fuel_per_km` (petrol, diesel and steam). The two rows without a `fuel_per_km`
(`MercedesCitaroG(Rear)` and `WrightStreetcar(Rear)`, the unpowered rear half-units of articulated
buses) are **excluded**: the pass writes no range and no dwell on them. Research date 2026-11-30.
**Status**: draft. Not reviewed.

Companion file: [range-road-classes.csv](range-road-classes.csv) — one row per road class, with the
20-column schema from the research brief.

## 1. The field and the formula

`range` is a vehicle `.dat` field (`uint16`, game kilometres) giving the maximum distance the
vehicle can travel on one full load of its own fuel at the calibrated service consumption before it
must replenish at a depot or a halt with `replenish_enable`. It is computed as:

```
range_km = usable_fuel_capacity / fuel_per_km
```

`fuel_per_km` (already in every powered object's `.dat`; values taken from
`ai/temp/range-inventory-road.csv`) is grammes of coal per km for `engine_type=steam`, millilitres
per km for petrol and diesel, watt-hours per km for battery. Capacities are converted to the same
unit before dividing: tonnes of coal x 1,000,000 = g; litres x 1,000 = mL; UK gallons x 4.54609 L.
Results are rounded to the nearest whole kilometre. The anchor is `new`: a full tank or bunker on a
new vehicle; capacity does not change over the overhaul cycle. Nominal tank or bunker capacity is
used as the usable capacity wherever the source states no reserve.

A **class** is a group of like vehicles sharing the fuel system, duty and era that determine the
capacity (for example the six cargo bodies of one chassis are one class). A value is applied only
where a source names the class (or the exact model within it); analogues, type averages and fleet
figures at unstated ages are not values. Where no source exists the class is `UNAVAILABLE` and the
object's range stays 0. Every `matching_rule` in the class table uses the mechanical syntax
(`file=`, `name=`, `name_regex=`, `file_regex=`, `intro_year` comparisons, joined by ` and `).

## 2. Method

1. The existing fuel evidence in `New/ai/fuel/road.md` and `New/ai/fuel/road-derivation.md` was read
   and reused for `fuel_per_km`; no fuel-consumption figure was re-researched or changed.
2. Every `New/bus/*.dat` comment was swept for capacity statements before external searching (the
   user identified this route). Two capacity comments were found and used:
   `New/bus/guy-arab-1933.dat` lines 51-52 ("fuel was carried in a 35 gallon tank", citing The
   Commercial Motor 23 June 1933) and `New/bus/bedford-wtb.dat` line 15 ("Fuel tank: 91l").
3. Period road tests and show reports in The Commercial Motor archive were fetched and read; their
   specification panels state bunker and tank capacities of the exact models (this is how the
   Sentinel steam-wagon figures were obtained).
4. Class-specific secondary sources (Routemaster Association type pages; Transit Center technical
   data) were fetched and read for the classes the trade press does not cover.
5. Where no named-class source exists, the class is `UNAVAILABLE` with a named archive route in the
   `notes` column. No analogue or type average was applied.

**Access failures recorded (not worked around by invention).**

- Exa web search returned HTTP 402 ("You have exceeded your credits limit") at 2026-11-30T20:12Z.
  Discovery fell back to the DuckDuckGo HTML endpoint and direct URL fetches; every cited page was
  fetched and read before use. A search result alone was never treated as evidence.
- The fetch tool cannot read PDFs ("Unsupported fetched file content type: application/pdf"). This
  blocks the DAF LF/CF factory spec sheets cited in `New/bus/daf-lf.dat` and `New/bus/daf-cf-rigid.dat`
  (both those URLs now return 404; one Wayback attempt failed), the Volvo B12B brochure cited in
  `New/bus/caeteno-levante-3-axle.dat`, and the wikibus "Leyland Titan Technical Data" PDF for the
  Titan B15.
- Google Books pages (the Bedford reference in `New/bus/bedford-wtb.dat`) are page images and could
  not be read back; the `.dat` comment is recorded as the source and graded accordingly.

## 3. Result: classes with a value

Eight classes (38 of the 520 fuelled objects) carry a capacity. Full arithmetic is in the `basis`
column of the class table.

| class | capacity | converted | fuel_per_km | range_km | grade |
|---|---|---|---|---|---|
| Sentinel DG6 (solid tyres, 12 objects incl. pneumatic) | 10 cwt coal | 0.508 t = 508,023 g | 1450 g/km | **350** | MEASURED |
| Sentinel DG6 (pneumatic tyres) | same | same | 2400 g/km | **212** | MEASURED |
| Sentinel S4 (6 objects) | 5 cwt coal | 0.254 t = 254,012 g | 1500 g/km | **169** | MEASURED |
| Sentinel S6 (6 objects) | 7 cwt coal | 0.356 t = 355,616 g | 1600 g/km | **222** | MEASURED |
| Guy Arab I-V (6 objects) | 35 UK gal | 159.1 L = 159,113 mL | 300 / 290 mL/km | **530 / 549** | STATED |
| Bedford WTB (1 object) | 91 L | 91,000 mL | 345 mL/km | **264** | STATED |
| Routemaster standard RM/RML (2 objects) | 29 UK gal | 131.8 L = 131,837 mL | 320 mL/km | **412** | STATED |
| Routemaster coach RMC/RCL (2 objects) | 41 UK gal | 186.4 L = 186,390 mL | 265 mL/km | **703** | STATED |
| Ford Transit Mk1 van SWB (3 objects) | 35 L | 35,000 mL | 110 mL/km | **318** | STATED |

**Range span of the applied values: 57 km (the smallest estimated class) to 1,818 km (the largest
lorry estimate), median 428 km.** Before the estimate ladder the grade counts over the 155 class
rows were MEASURED 3, STATED 5, DERIVED 0, ESTIMATE 0, UNAVAILABLE 147 (covering 482 objects).
After the ladder and the Exa-top-up upgrades in section 6 the table carries **9 MEASURED, 14
STATED and 132 ESTIMATE**.

Published full-tank ranges found alongside the capacities are recorded in `notes` per the brief and
are not used as the range, because the pakset consumption differs from the period test rate: the S4
bunker gave "say 190 miles" at 2.94 lb/mile in 1933 (vs 169 km at the pakset's calibrated 1500
g/km) and the S6 "about 143 miles" (vs 222 km at 1600 g/km). No published full-tank range was found
for a class without a capacity, so no `capacity_unit=km` row is needed.

**Battery vehicles**: none are in this inventory. The one battery vehicle in the road sector (Optare
Solo EV, 800 Wh/km) sits outside `range-inventory-road.csv`, so there is no battery capacity or
charging dwell to record here.

## 4. Sources

Capacity sources (each fetched and read):

1. The Commercial Motor, "Road Test No. 149" (Sentinel S4), 16 June 1933, pp. 45-46 —
   https://archive.commercialmotor.com/article/16th-june-1933/45/road-test-no-149 —
   "the tanks (170 gallons) ... and the bunker capacity (5 cwt.) is enough for, say, 190 miles".
2. The Commercial Motor, "The 'C.M.' tests a new six-wheeled steam wagon" (Sentinel DG6), 20
   December 1927, pp. 50-53 —
   https://archive.commercialmotor.com/article/20th-december-1927/51/the-cm-tests-a-nem--wheeled-steam-wagon
   — Brief Specification: "Capacity of bunker - 10 cwt. Capacity of water tank - 200 gallons".
3. The Commercial Motor, "A modern steamer" (Sentinel S6), 16 February 1934, pp. 42-44 —
   https://archive.commercialmotor.com/article/16th-february-1934/42/a-modern-steamei — "the coal
   bunkers can be filled (7 cwt.), thereby increasing the fuel range to about 143 miles".
4. The Commercial Motor, "A new Guy oiler", 23 June 1933, p. 46 —
   https://archive.commercialmotor.com/article/23rd-june-1933/46/a-new-guy-oile — "Fuel is carried
   in a 35-gallon tank fitted to the near side of the chassis" (Guy Arab double-deck chassis,
   Gardner 6LW). Also cited by `New/bus/guy-arab-1933.dat`; class scope extended to the Arab marks
   I-V by recorded user direction 2026-11-30.
5. Routemaster Association, "RMC - The Green Line coach version of the Routemaster (1962)",
   Production Vehicle Types — https://routemaster.org.uk/pages/history-68-RMC (retrieved 30
   November 2026) — "a fuel tank capacity increased from 29 to 41 gallons" (standard RM 29 gal;
   RMC coach 41 gal). RML and RCL pages of the same series (history-524-RML, history-43-RCL,
   retrieved 30 November 2026) establish the RML body bay and the RCL coach form.
6. Transit Center, "Ford Transit Mk1 - Specifications" (author Grzegorz Furdyna) —
   https://www.transitcenter.ie/transit-mk1-data-specification.php (retrieved 30 November 2026) —
   "Fuel tank capacity depending on the model was 35 liters (SWB) and 68 liters (LWB)".
7. `New/bus/guy-arab-1933.dat` lines 51-52 and `New/bus/bedford-wtb.dat` line 15 — pakset comment
   sources (the Bedford comment sits under a Google Books reference to a Bedford history, id
   -H5rDQAAQBAJ, p. PT85).

Context sources (read; no capacity applied): The Commercial Motor, "Sentinel's new steamer" (DG8),
9 September 1930, p. 63 (DG8 bunker 10 cwt - corroborates the DG family but the DG8 is not a pakset
class); "Trying-out an undertype steam wagon" (Super-Sentinel), 20 November 1923, pp. 26-27 (test
consumption only); "Sentinel.", 27 November 1923, p. 31 and "Sentinel Waggon Works (1920), Ltd.
Stand 161", 1 July 1924, p. 22 (show reports; the 1924 report states a 150-mile fuel capacity for
the Sentinel steam bus, which is not in this inventory); "The steam wagon's honourable career", 16
March 1926, p. 41 and "Concerning steam wagons generally", 16 February 1911, pp. 27-28 (no
capacities); "An early Leyland motor wagon", 18 May 1905, pp. 14-15 (1884 Sumner wagon, no
figures); The Commercial Motor, "Yorkshire . 30", 10 November 1931, p. 38 (see section 6);
Sentinel Drivers Club, "History of Sentinel 1928-33"
(https://www.sentineldriversclub.com/history_1928-33); Michael Walters, "Yorkshire Patent Steam
Wagon Co. Vehicle Classifications" (https://steamwagon.com/index.php/yorkshire/ypsw-vehicle-classifications);
Leeds Engine, "A Brief History of Yorkshire Patent Steam Wagon Co"
(http://www.leedsengine.info/leeds/histy.asp, the source cited in the pakset Yorkshire `.dat`);
phillaneum.com reprint of Engineer and Inventor, April 1893 (Fowler steam waggon: 300 gal water,
10 cwt coal - a different vehicle, not applied).

## 5. Gaps and routes (summary; full routes in the class table)

147 classes are `UNAVAILABLE`. The main blocks, with the route that closes them:

1. **Steam wagons other than the DG6/S4/S6** (Thornycroft van and wagon, Leyland B/H/F/F2,
   Sentinel standard 1906, Foden compound, Super-Sentinel, Sentinel DG4, road locomotives — 82
   objects). Routes: maker catalogues via the British Commercial Vehicle Museum archive (Leyland,
   Thornycroft), the Sentinel Drivers Club archive (catalogue scans; the 1923 CM full description
   of the Super-Sentinel chassis), the Foden Society, and for the DG4 the 1927-1928 Commercial
   Motor description (first DG4 sold April 1928 per the Sentinel Drivers Club). The April 1920
   Leyland F2 catalogue (noted in Grace's Guide) is a named single-document route for class F2.
2. **1900-1939 petrol buses and coaches** (~100 objects: LGOC B/X/K/S/NS, Milnes-Daimler, Daimler
   CC/CF6/CH6/CP6, Tilling-Stevens, ADC, Dennis 15/30 cwt and 4-ton and E-Lancet lines, AEC
   Regent ST/Regal T/Reliance/Renown/STL/Q2, Leyland Lion/Titan TD/Tiger TS/Cub, Guy petrol
   models, Bedford OB). Routes: Ian's Bus Stop (countrybus.org) type pages — several are already
   cited in the `.dat` comments and archived; Townsin's Daimler and Leyland histories (the `.dat`
   files cite Townsin pp. 53/63/88 for weights, so the same books are the tank route); PSV Circle
   chassis data sheets; Commercial Motor descriptions and show reports, whose specification panels
   state tank capacities exactly as the DG6 panel states the bunker.
3. **1935-1993 diesel buses** (~120 objects: AEC Q/Regal/RT/STL/Reliance/Swift/RF, Daimler
   COG/CLG/CVA/CVG/CWA/CVD/Fleetline/Freeline, Leyland Cub/Cheetaah/Lion LT7/Tiger TS7-TF/Titan
   PD/Tiger PS/Tiger Cub/Royal Tiger/National/Atlantean/Panther/Leopard/Olympian/Tiger TR/Lynx/
   Titan B15, Guy Special, Dennis Dominator/Falcon, MCW Metrorider, Optare pre-2000). Routes: PSV
   Circle chassis data; the Routemaster Association's type pages produced the RM figure and their
   RF page is the same style for the AEC RF; Commercial Motor road tests of the 1946-1980s models;
   for the Leyland National and Titan B15, the wikibus technical-data PDFs (blocked here by the
   PDF limitation — needs a PDF-capable fetch route).
4. **Modern low-floor buses and coaches 1989-** (~70 objects: Dennis Dart SLF/Lance/Arrow/Trident,
   Enviro200/300/400 and hybrids, Mercedes Citaro, Wright, Volvo, Caetano Levante, Optare
   Solo/Tempo/Excel/Alero/Metrorider). Routes: manufacturer specification sheets (ADL, Optare,
   Mercedes-Benz bus, Volvo, Wrightbus) — mostly PDFs; preserved-vehicle and operator
   specifications. Tank sizes vary with body length for Dart/Enviro200, so the figure is needed per
   length variant.
5. **Vans and light commercials** (~85 objects beyond the Transit Mk1). Routes: owner's-club and
   workshop-manual data (Austin Seven, Morris Eight/Minor/J4/LD/Marina/FG, Leyland Sherpa, Ford
   Escort/Transit/Connect), BL/BMC handbooks; for the Ford Transit (1986-) a class decision is
   needed first because the pakset object spans the Mk3-onward marks.
6. **Lorries and tractor units** (~80 objects: Leyland Comet/G/DAF 65-95/T45, Scammell
   Handyman/Highwayman/Routeman/Crusader/Mechanical Horse/Townsman, Thornycroft BT/Q/QC/Stag/
   Amazon, DAF LF/CF/XF). Routes: Commercial Motor road tests (the test panels give tank capacity);
   DAF and Leyland-DAF brochures via the Wayback Machine (the daf.co.uk spec-sheet URLs cited in
   the `.dat` files are dead and PDFs cannot be fetched in this environment).

**What moves the result most.** The three Sentinel road-test panels (1927, 1933, 1934) and the
Routemaster Association type pages produced every measured/stated figure except two; the Guy Arab
35-gallon tank and the Bedford WTB 91-litre comment are the pakset's own recorded evidence. The
biggest single remaining win would be a run of Commercial Motor road tests for the 1946-1960s
half-cab diesel buses and the 1950s-1970s lorries, because each test panel typically states the
tank capacity of the exact class.

## 6. Class estimates applied on 2026-11-30

The direct capacities above cover 38 of the 520 fuelled road objects. The user directed a
class-estimate ladder on 2026-11-30 so that every fuelled vehicle receives a range: where no tank
or bunker figure exists for a class, the class takes a documented anchor from the same duty and era,
at a stated rung and confidence. The class table now carries 3 `MEASURED`, 5 `STATED` and 147
`ESTIMATE` rows. Each estimate names its anchor in `basis` and keeps the measured-value route in
`notes`; the anchors are the Sentinel DG6/S4/S6 bunkers, the Guy Arab 35-gallon tank, the
Routemaster RM/RMC tanks, the Ford Transit Mk1 tanks, and the era/duty bands recorded in
`fill_range_estimates.py`. The estimates are not measurements; the routes in section 5 remain the
way to replace them. `[USER-DIRECTION:2026-11-30]`

### Exa-top-up upgrades (15 classes)

When the search credit was restored, 15 classes were upgraded from `ESTIMATE` to a named-class
figure: Leyland National 227.3 L (driver's operating manual, MEASURED); Leyland Titan PD 35 gal
(Commercial Motor 3 September 1954, STATED); Optare Solo 200 L (Optare specification, MEASURED);
Enviro200 and Enviro200 MMC 220 L (ADL specification and brochure, MEASURED); Enviro400 and MMC
275 L (ADL specification and brochure, MEASURED); Mercedes Citaro K 280 L (EvoBus technical
information, MEASURED); Leyland Titan B15 236 L (BL repair operation manual and technical data,
STATED); Leyland Atlantean 35 gal (Leyland O.600 brochure, STATED); Leyland Comet 24 gal
(Commercial Motor 25 May 1956 and 19 September 1958, STATED); Dennis Dart SLF 225 L (ADL operation
guide, STATED); Mercedes Citaro 280 L and Citaro G 290 L (EvoBus technical information, STATED);
Optare Alero 70 L (Optare catalogue, STATED); Volvo B10M/B12M 450 L (Volvo UK specification,
STATED). The five rows read through the search index's document-text extraction rather than a
direct page fetch carry reduced confidence and say so in the row. `[USER-DIRECTION:2026-11-30]`

## 7. Open questions and weakest rows

1. **Yorkshire steam wagon (WH or WJ?)** — the weakest evidence position. The 1931 Motor Show
   Yorkshire "Light-Six" six-wheeler is stated as 230 gallons water and "the fuel bunkers house 6
   cwt. to 8 cwt. of coal" (CM 10 November 1931, p. 38), which would give 218-290 km at the
   pakset's 1400 g/km. But the Yorkshire classification sheet gives WH as the 6-ton worm-drive
   wagon and WJ as the six-wheel rigid wagon, and Leeds Engine describes the WJ six-wheeler of 1931
   with pneumatic tyres while the last WH (shaft drive) left the works in 1937. The pakset object
   `yorkshire-steam-wagon-wh` is labelled WH but its data (1931 intro, pneumatic speed) fits the WJ.
   The figure is therefore **not applied** (it would be an analogue). User direction is sought: if
   the pakset vehicle is the Light-Six/WJ, apply 6 cwt (0.305 t) -> 218 km (8 cwt -> 290 km).
2. **Routemaster RML and RCL** — capacities inherited from the RM and RMC pages (the RML is the RM
   with a 2 ft 4 in body bay; the RCL is the RMC form on the 30 ft chassis). No separate tank
   figures were found for those two variants; confidence medium.
3. **Guy Arab marks II-V** — the 35-gallon figure is stated for the 1933 new Arab with the Gardner
   6LW. Its extension to the wartime utility and later marks rests on the recorded user direction
   of 2026-11-30, not on a per-mark source. If per-mark evidence is wanted, the PSV Circle Guy Arab
   data sheets are the route.
4. **Ford Transit Mk1 wheelbase** — the source gives 35 L (SWB) and 68 L (LWB); the pakset van is
   taken as SWB (35 L -> 318 km) and the minibus row is left `UNAVAILABLE` until its wheelbase is
   documented.

Class rules that would have covered the two unpowered rear half-units are narrowed to the powered
front unit (`name=MercedesCitaroG(Front)`, `name=WrightStreetcar(Front)`); the rear units are out
of scope for this pass.
