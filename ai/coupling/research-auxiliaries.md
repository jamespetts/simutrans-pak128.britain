---
status: draft
verified: none
---
# Through-train auxiliary services: steam heat and electric train supply

**Covers**: research evidence for declaring, per coupling face, which rail vehicles in `New/trains/`,
`New/narrowgauge/`, `New/london-underground/`, `New/maglev/` and `New/trams/` supply, use or pass a
through-train auxiliary service. Input to the auxiliary categories that will sit beside the `Constraint[Prev]`
and `Constraint[Next]` lists described in [coupling constraints](../objects/coupling-constraints.md).

## 1 Basis and method

- Inventory read on 2026-12-20 from `ai/temp/rail-inventory.csv`: 2,391 rail vehicles in 1,056 `.dat` files,
  of which 789 are passenger-carrying unpowered vehicles in 226 files.
- The `.dat` files hold no heating data: a search of `New/trains/*.dat` for `steam heat`, `ETH`, `ETS`,
  `boiler` and `train heat` returns boiler-pressure notes, boiler-examination overhaul comments and one range
  comment naming the Class 47/4 and 47/7 sub-classes. The pakset holds no banana van, fruit van, train-heating
  van, heating instruction van or ETHEL (Electric Train Heating Ex-Locomotive), so no inventory vehicle heats
  goods traffic.
- Objects that already carry an auxiliary role: `BR-489[GLV]` (`New/trains/br-489-glv-ic.dat`),
  `BR-499[TLV]` (`New/trains/br-499.dat`), `BR-Mk3-DVT` and `BR-Mk4-DVT` (`New/trains/br-mk3-dvt.dat`,
  `New/trains/br-mk4-dvt.dat`), `LNER-ClassEM1` and `LNER-ClassEM2` (`New/trains/lner-em1.dat`,
  `New/trains/lner-em2.dat`), and `BR-Class43` with `BR-Class43Rear` (`New/trains/br-cl43.dat`).
- Tags: `[LITERATURE:<url>]` for a published external source; `[UNVERIFIED]` for inference and for any claim
  resting on a specialist forum post alone. Wikipedia pages are cited as pointers only. Pages on
  modelraildatabase.com were excluded: the content shows signs of machine generation and cites no source.
  Two books were read through third-party online copies, so no page references are given for them.

## 2 Steam heating: when each company adopted it

| Company | Date | Claim | Source |
|---|---|---|---|
| Great Western | 1893; 1899 to 1936 | "Steam heating of carriages was introduced"; Locomotive Magazine records "the first corridor train was introduced in 1890; steam heating came from 1893"; the 1892 corridor train had steam heating and the 1893 Cornishman stock was heated "by steam from the engine"; thermometers were fitted to all steam-heated trains from January 1899, and the 1936 carriage and wagon instructions fixed the heating season | [LITERATURE:http://www.greatwestern.org.uk/m_in_gwr_history3.htm] [LITERATURE:https://steamindex.com/locomag/lcwr30.htm] [LITERATURE:https://www.nrmfriends.org.uk/post/heat-and-light] |
| Midland | 1901; July 1903 | Sleeping cars built by the Pullman Company were "fitted with steam heating and oil gas lighting"; "The Johnson & Bain steam heating system, using locomotive boiler steam reduced to 30psi, was standardised on in July 1903", citing S. Summerson, *Midland Railway Locomotives* (Irwell Press, 2000) | [LITERATURE:https://steamindex.com/locomag/locomag6.htm] [UNVERIFIED] (https://www.rmweb.co.uk/topic/157767/towards-pre-grouping-carriages-in-4mm-%E2%80%93-the-d508-appreciation-thread/page/3/) |
| London & North Western | 1900 to 1913 | Wolverton drawing 5705 of 23 November 1900, "Arrangement of consolidated steam heating as applied to guards vans"; drawing 8425 of 14 December 1905, steam-heating couplings between two corridor vehicles; 1911 "Wolverton pattern heater"; 1912 drip pocket for the train pipe | [LITERATURE:https://www.railwaymuseum.org.uk/sites/default/files/2018-07/Wolverton-Archive-Carriage-Wagon-Drawings-List-WOLV_3_2.pdf] |
| Great Eastern | 1904 to 1911; 1921 suburban | The 1904 Hook of Holland train was the first with steam heating "extending throughout most of the train"; the 1906 York to Harwich and 1907 Norfolk Coast Express trains were similarly fitted; in 1910 it was resolved that all new main-line carriages be steam heated from new, and royal carriages were fitted from 1911; suburban trains were heated from 1921 and four-wheel suburban stock stayed unheated until replaced by Quint-Arts | [LITERATURE:https://gersociety.org.uk/rolling-stock/carriages/developments] |
| Great Northern | 1911 | The Doncaster-built suburban twin sets of 1911 were "steam-heated"; the GNR invalid saloon was "heated by the non-storage steam heaters" | [LITERATURE:https://steamindex.com/locomag/locomag17.htm] [LITERATURE:https://railwaywondersoftheworld.com/invalids.html] |
| London, Brighton & South Coast | 1911 | Wolverton holds LBSCR drawing G14 of 29 November 1911, "Pintsch low pressure steam heating apparatus"; the 1898 to 1901 bogie block trains had "no form of carriage heating" and some were later steam heated | [LITERATURE:https://www.railwaymuseum.org.uk/sites/default/files/2018-07/Wolverton-Archive-Carriage-Wagon-Drawings-List-WOLV_3_2.pdf] [LITERATURE:https://bloodandcustard.com/LSWR-3carmotorunits.html] |
| Lancashire & Yorkshire | 1917 | "Instructions as to Heating of Trains" (April 1917) govern engine, stationary-boiler and staff duties and state the marshalling and coupling rules quoted in sections 3 and 4 | [LITERATURE:https://lyrs.org.uk/new/wp-content/uploads/2022/04/Document_1917_Heating_Of_Trains.pdf] |
| London & South Western | by 1935 | Invalid saloons were "fitted with the latest arrangement of steam heating" | [LITERATURE:https://railwaywondersoftheworld.com/invalids.html] |
| LNER | 1927 | "Instructions for working the steam heating apparatus on passenger trains" (September 1927) covered "contingencies such as the presence of an incompatible 'foreign' vehicle in the train"; the booklet itself was not read | [LITERATURE:https://gersociety.org.uk/files-emporium-home/rr052-steam-heating-instructions-lner-1927] |
| All companies | 1880s to 1914 | "Steam heating of passenger rolling stock supplied by the locomotive was patented in the 1850's but only appeared on British built coaches in the 1880's"; "By WWI, most carriages were lit by gas and heated by steam" | [LITERATURE:https://www.igg.org.uk/gansg/1-hist/hist-d.htm] [LITERATURE:https://oro.open.ac.uk/83637/13/FINAL%20THESIS%20REDACTED.pdf] |
| LMS, SR, NER, SECR, LTSR, GCR | not established | No adoption date was found for these companies | - |
| British Railways | 1951 to 1962 | Standard Mark 1 requirements included "steam heating"; the North Eastern Operating Area General Appendix of 1955 states the heating season; the November 1962 Railway Magazine describes steam heat beside electric heat on the London Midland Region | [LITERATURE:https://oro.open.ac.uk/83637/13/FINAL%20THESIS%20REDACTED.pdf] [LITERATURE:https://docslib.org/doc/8229713/no-supplement-general-north-eastern-operating] [LITERATURE:https://railtalk.ca/from-the-archive-how-british-railways-kept-passengers-warm-in-1962/] |

Christian Wolmar's *Fire and Steam* states that steam heating became universal on locomotive-hauled trains by
the end of the 1920s; that text was read only through a third-party copy.

## 3 Steam heating: how it was worked

All L&YR references are sections of the April 1917 instructions
[LITERATURE:https://lyrs.org.uk/new/wp-content/uploads/2022/04/Document_1917_Heating_Of_Trains.pdf].

- Supply and pressure: the driver opened a steam valve, a reducing valve under the footplate limited the
  pressure, and the gauge read "about 40 lbs. per square inch" (sections 13 to 15).
- Coupling standards: "The standard heating couplings are of a different type to those in use by other
  Companies, and when a vehicle is handed to another Company, or vice versa, it must be accompanied by
  adaptors"; "Many vehicles working regularly on foreign Companies' lines are fitted with both types of
  heating couplings" (sections 7 and 9). Whether the 1923 grouping or the Railway Clearing House standardised
  the coupling afterwards is not established.
- Season and temperature: trains were heated from 1 October "when the outside temperature is below 50", and
  the stationary boilers supplied no steam above 50 degrees Fahrenheit (section 1). British Railways in 1955 required all steam
  heater pipes "fitted and coupled for use by 25th August", heat applied to sleeping-car trains from
  1 September, to other express trains "while running after 5.0 p.m. and before 10.0 a.m.", and to all other
  passenger trains from 1 October.
  [LITERATURE:https://docslib.org/doc/8229713/no-supplement-general-north-eastern-operating]
- The pipes were left uncoupled outside the season: photographs of coupled coaches note that "the steam
  heating pipes are not" connected, "given the weather". [LITERATURE:https://sremg.org.uk/coach/fittings.shtml]
- Fixed boilers replaced absent engines: the L&YR listed the stations where "Trains are heated from Boilers",
  and a modern account records that "when no engine was present, the vehicles were warmed by a static steam
  boiler" [LITERATURE:https://railengineer.co.uk/feeding-the-train-intelligent-shore-supply]. Under British
  Railways, redundant steam locomotives worked as stationary boilers until 1969 (Cowlairs) and 1972 (Red
  Bank), and four Class 15 locomotives became electric pre-heating units from 1969; that article was read
  as a preview excerpt. [LITERATURE:https://pocketmags.com/pt/model-rail-magazine/sep-24/articles/heat-on] 

## 4 Through steam pipes on unheated vehicles

- Marshalling rule, 1917: "Vehicles not fitted with heating pipes must be marshalled in the rear of Trains,
  vehicles not intended for passengers' use, must be similarly marshalled, whenever practicable" (L&YR 1917,
  section 10). [LITERATURE:https://lyrs.org.uk/new/wp-content/uploads/2022/04/Document_1917_Heating_Of_Trains.pdf]
- Marshalling rule, BR 1955: "Four-wheeled vehicles should not be placed next to the engine during the
  period when steam heating is in operation, unless the vehicle or vehicles are fitted with steam pipes."
  [LITERATURE:https://docslib.org/doc/8229713/no-supplement-general-north-eastern-operating]
- Goods vehicles: "Wagons likely to be marshalled with passenger trains often had a flexible connection for
  the supply of steam from the loco ... Only banana vans and a few fruit vans actually used this steam
  heating supply themselves, other stock just had a through pipe." Loaded banana vans were marshalled next
  to the locomotive so that the pipes could be connected. Banana vans were fitted with steam heating pipes;
  from the mid-1950s steam heat was removed from some vans while pipes were retained, and BR vans built
  without steam heat carried through steam pipes.
  [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock2b.htm] [LITERATURE:https://igg.org.uk/rail/7-fops/fo-traintype.htm]
  [LITERATURE:https://ebmrs.org/wp-content/uploads/2026/02/bananas-by-rail.pdf]
- Passenger-rated tank chassis: Southern Railway milk tanker 4430 (1933) had "vacuum braking and a through
  steam-heat pipe". [LITERATURE:https://glostransporthistory.visit-gloucestershire.co.uk/1950S_KYT.html]
- Non-passenger carrying coaching stock (NPCCS): "few N.P.C.S. vehicles carried steam heating pipes and
  there was, therefore, no way of connecting the guard to the steam heat from the engine", so stove-fitted
  brake vans were built. [LITERATURE:https://www.lmssociety.org.uk/topics/npcs.shtml]
- BR vans: GUVs, CCTs and PMVs had through steam pipes, and a Far North container flat was "air braked,
  vacuum piped and had a through steam pipe". Both claims rest on forum posts. [UNVERIFIED] (https://www.rmweb.co.uk/topic/127818-would-a-short-parcels-train-need-a-guards-van/page/2/ and https://www.rmweb.co.uk/topic/82879-mixed-train-formations/)
- The evidence conflicts on frequency: LMS-era coaching stock rarely carried pipes, while BR-era vans and
  goods vehicles marshalled with passenger trains commonly did. No count of fitted vehicles was found.

## 5 What supplied steam heat

### 5.1 Locomotives and multiple units

| Pakset object(s) | Real fitment | Source |
|---|---|---|
| Steam locomotives (`engine_type=steam`) | Boiler steam through a reducing valve; "shunting and pilot engines ... which are fitted with heating apparatus" implies that not every engine was fitted | [LITERATURE:https://lyrs.org.uk/new/wp-content/uploads/2022/04/Document_1917_Heating_Of_Trains.pdf] [LITERATURE:https://railtalk.ca/from-the-archive-how-british-railways-kept-passengers-warm-in-1962/] |
| `BR-Class09`, `BR-Class15` to `BR-Class17`, `BR-Class20`, `BR-Class30`, `BR-Class56`, `BR-Class58`, `BR-Class60`, `BR-Class62`, `BR-Class66` to `BR-Class70`, `BR-Class88`, `BR-Class93`, `BR-Class99`, `SR-1-Co-Co-1`, NER electric locomotives | Absent from the RCTS list of locomotives fitted with steam heat generators (whose "Class 70" entry covers 20001 to 20003, prototypes the pakset does not model); "Locomotives intended for freight were generally not fitted with heating boilers" | [LITERATURE:https://rcts.org.uk/features/diesel-dilemmas/steam-heat-generators/] [LITERATURE:http://igg.org.uk/rail/00-app3-4/ap4-d.htm] |
| `BR-Class21`, `BR-Class28`, `BR-Class29`, `BR-Class31`, `BR-Class35`, `BR-Class41`, `BR-Class52`, `BR-Class55` | Whole class built with a steam heat generator (Spanner Mark I, II or III, Stone-Vapor or Clayton); boilers later removed from some members | [LITERATURE:https://rcts.org.uk/features/diesel-dilemmas/steam-heat-generators/] |
| `BR-Class24`, `BR-Class25`, `BR-Class26`, `BR-Class27`, `BR-Class37`, `BR-Class40`, `BR-Class42`, `BR-Class45`, `BR-Class47` | Part of the class built with a steam heat generator, with an RCTS query over D5002 to D5006; removal dates are listed locomotive by locomotive to 1980 (Class 31 to 1982) | [LITERATURE:https://rcts.org.uk/features/diesel-dilemmas/steam-heat-generators/] |
| `LNER-ClassEM1`, `LNER-ClassEM2` | Bastian & Allen electrically heated steam boilers: Class 76 to E26000, E26020 and E26046 to E26057, Class 77 to all seven | [LITERATURE:https://rcts.org.uk/features/diesel-dilemmas/steam-heat-generators/] |
| `BR-Class33`, `BR-Class50`, `BR-Class71`, `BR-Class73`, `BR-Class74`, `BR-Class81` to `BR-Class87` | Electric train heating rather than steam | [LITERATURE:https://pocketmags.com/pt/model-rail-magazine/sep-24/articles/heat-on] |
| `BR-Class43`, `BR-Class43Rear` | Three-phase supply from the power car to its own rake | [LITERATURE:https://www.railmagazine.com/trains/current-trains/making-the-mk-3s-even-better] |
| Diesel multiple units (`trains/br-1xx.dat`, `trains/br-2xx.dat`, `trains/ac-railbus.dat`) | Each vehicle carries a diesel-fired warm-air combustion heater with its own fuel and control; no through-train service | [LITERATURE:https://www.railcar.co.uk/technology/heaters/principles] [LITERATURE:https://preserved.railcar.co.uk/documentation/wr-heater.pdf] [LITERATURE:https://www.keymodelworld.com/article/last-knockings-class-101s] |
| Southern electric multiple units (`trains/sr-*.dat`, `trains/br-3xx.dat`, `trains/br-4xx.dat`, `trains/br-5xx.dat`, `trains/br-7xx.dat`) | Heaters fed from the traction supply: "Train heating is by totally enclosed heaters fed from the traction supply"; 4-COR heating "worked at 660V from the third rail supply" | [LITERATURE:https://sremg.org.uk/RlyMag/RebuiltElectricSuburbanTrains.pdf] [LITERATURE:https://www.southernelectric.org.uk/preservation/4-cor-history/] |

RCTS removal detail: Class 37 lost boilers from D6755 to D6938 in about 1964 and from D6701 to D6710 in
1967 to 1968 (those transferred to D6947 and D6960 to D6968); Class 25 lost D7592's boiler in about 1973;
Class 26 lost D5300 to D5306 in 1967; Class 45 lost D1 to D10 in 1962 and the fifty that became Class 45/1 in
1973 to 1975; Classes 27 and 47 lost theirs when electric train supply was fitted. The same page records that
equipment was sometimes left in place and isolated, and that official records and physical fitment
disagreed. [LITERATURE:https://rcts.org.uk/features/diesel-dilemmas/steam-heat-generators/]

### 5.2 Steam heat on a multiple unit

No British Railways multiple unit that took steam heat from a separate vehicle was found: diesel units
heated themselves and Southern electric units took heat from the traction supply. The L&YR instructions of
1917 include a section "HEATING OF ELECTRIC TRAINS" for the Central and Western Electrified Lines. Push-pull
and auto-coach formations worked with a steam locomotive at one end, which is the candidate supply for those
trailers; per-family evidence was not found.
[LITERATURE:https://lyrs.org.uk/new/wp-content/uploads/2022/04/Document_1917_Heating_Of_Trains.pdf]
[LITERATURE:https://www.railcar.co.uk/technology/heaters/principles]

## 6 Withdrawal of steam heat

- Locomotives: removals are listed by class to 1980 and to 1982 for Class 31; equipment was often isolated
  rather than removed. [LITERATURE:https://rcts.org.uk/features/diesel-dilemmas/steam-heat-generators/]
- Coaching stock: no date for the removal of steam apparatus from Mark 1 coaches was found; the specialist
  history states "I believe it was the 1990s before the last steam heated Mk 1 coaches were finally
  withdrawn, although by this time there were few locomotives left with the boiler fitted".
  [LITERATURE:https://www.igg.org.uk/gansg/1-hist/hist-d.htm]
- End of regular use: a Railway Executive decision in April 1981 to eliminate steam heat, with elimination
  in England by May 1986 and in Scotland by May 1987, and last workings by 47109 on 21 March 1987 and 47117
  on 2 May 1987, rest on forum posts only. [UNVERIFIED] (https://www.railforums.co.uk/threads/when-did-vacuum-braking-steam-heating-cease-on-b-r.241644/ and https://www.rmweb.co.uk/topic/93662-last-days-of-steam-heating/)
- Dated corroboration: ETHELs supplied electric heat to Mark 3 sleepers on the Fort William route until
  enough Class 37/4 locomotives reached Scotland in summer 1986, then heated steam-hauled charter trains
  from autumn 1986 to May 1987. [LITERATURE:https://www.derbysulzers.com/97250.html]

## 7 Electric train heating and electric train supply

### 7.1 Supply systems

| System | Where | Claim | Source |
|---|---|---|---|
| 800 V, 50 c/s from a transformer winding | London Midland Region, from 1960 | "Existing steam-heated coaches are being converted to include electric heaters, and new vehicles are having both types of heating built in"; elements "designed to operate on 800 to 1,000 volts" | [LITERATURE:https://railtalk.ca/from-the-archive-how-british-railways-kept-passengers-warm-in-1962/] |
| Interlock | Same | "The electrical heating control circuit is interlocked throughout the train to ensure all plugs and sockets are mated correctly before the 800-volt supply can be switched on by the driver"; the circuit closes when the last plug enters a dummy receptacle | [LITERATURE:https://railtalk.ca/from-the-archive-how-british-railways-kept-passengers-warm-in-1962/] |
| 750 V to 1,050 V, ac or dc | Mark 4 rake | Two single-pole jumpers rated 600 A; "It may, therefore be ac or dc and vary between 750-1050 volts with a bottom limit of 520V under emergency conditions"; each jumper carries an interlock wire that must complete a loop | [LITERATURE:https://www.steane.com/images/documents/GEC%20ALSTHOM/Mark%20IV%20Coaches%20for%20British%20Rail%20Intercity.pdf] |
| 700 V to 1,000 V ac or dc | Loco-hauled Mark 3 | "Mk3 coaches are powered from the locomotive Electric Train Supply (ETS) at approximately 700V-1000V ac or dc"; a Brush motor alternator converts it to 415 V three-phase; "There is no cross feeding of power between vehicles apart from the central door locking system" | [LITERATURE:http://img4.wikia.nocookie.net/__cb20150324084528/obts/images/d/d7/1975.2xx2~WPxx.AARx_1m435~0023m00_BREL.Mrk3_Ref0.PDF] |
| 415 V three-phase | HST rake | HST coaches take a three-phase supply from the power-car alternator and loco-hauled Mark 3 coaches take the 1,000 V train supply; "The vehicles are not compatible in traffic" | [LITERATURE:https://www.railmagazine.com/trains/current-trains/making-the-mk-3s-even-better] |
| 660 V to 750 V dc | Southern Region | Southern stock was heated from the traction supply; hauled Mark 1 stock received electric train heating from 1959 and air brakes with electric heat from 1963 | [LITERATURE:https://sremg.org.uk/proto/BRSCarriages1_5.pdf] |
| Locomotive fitment | Southern, London Midland, modern | Classes 33, 71, 73 and 74 had electric train heating from new; Classes 81 to 85 had it from new and could not heat air-conditioned stock because of the earthing of their transformer windings; Classes 86 and 87 removed that limit; the first twenty Class 47s were dual heat and about 112 locomotives had been converted to electric or dual heat by August 1973; modern rakes take a supply "derived from a separate ETS winding on the main transformer of an electric locomotive or from an ETS alternator or generator on a diesel electric locomotive" | [LITERATURE:https://pocketmags.com/pt/model-rail-magazine/sep-24/articles/heat-on] [LITERATURE:https://www.steane.com/images/documents/GEC%20ALSTHOM/Mark%20IV%20Coaches%20for%20British%20Rail%20Intercity.pdf] |

Southern Region rakes were classified by brake and heating combination from March 1967: "VB-SH" (vacuum
braked, steam heat), "AB-EH" (air braked, electric heat) and "VB-DH" (vacuum braked, dual heat); the same
document uses "SRE" for Southern electric train heating, "UIC" for UIC/BR electric train heating and "VBL"
for UIC heating plus steam. [LITERATURE:https://sremg.org.uk/proto/BRSCarriages1_5.pdf]

### 7.2 Coaching stock builds

| Stock | Built | Heating as built | Source |
|---|---|---|---|
| Mark 1 | 1951 to 1975 | Steam heat; electric heat added to converted and later-built vehicles | [LITERATURE:https://www.prestonanddistrictmrs.org.uk/articles/coaching-stock-in-the-eighties/] [LITERATURE:https://railtalk.ca/from-the-archive-how-british-railways-kept-passengers-warm-in-1962/] |
| Mark 2 to Mark 2C | 1964 to 1970 | Steam and electric heat | [LITERATURE:https://www.midnorfolkrailway.co.uk/mark2carriages] [LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Mark_2] (pointer) |
| Mark 2D to Mark 2F | 1971 to 1975 | Electric heat only, with air conditioning | [LITERATURE:https://www.midnorfolkrailway.co.uk/mark2carriages] [LITERATURE:https://www.prestonanddistrictmrs.org.uk/articles/coaching-stock-in-the-eighties/] |
| Mark 3 (loco-hauled) | 1975 to 1988 | Electric train supply only | [LITERATURE:https://www.railmagazine.com/trains/current-trains/making-the-mk-3s-even-better] |
| Mark 4 | 1989 | Electric train supply from the locomotive or shore supply; each coach and the DVT converts it to 415 V three-phase, and heat banks run on that supply | [LITERATURE:https://www.steane.com/images/documents/GEC%20ALSTHOM/Mark%20IV%20Coaches%20for%20British%20Rail%20Intercity.pdf] |
| Mark 5A | 2019 | Not established; modern locomotive-hauled coaches take a three-phase supply generated on the locomotive | [LITERATURE:http://www.railway-technical.com/trains/rolling-stock-index-l/train-equipment/] |

### 7.3 Vehicles that supply electric train supply other than a locomotive

- Class 489 GLV: "the GLV does provide traction current to the class 488 trailers for conversion by a motor
  alternator to provide air conditioning and lighting, etc, supplies". [LITERATURE:https://www.sremg.org.uk/emu/class489.shtml]
- ETHELs and heater vans: Class 25 locomotives converted to mobile electric heat sources in 1983, out of use
  on the West Highland by summer 1986, and Mark 1 BSK 35469 converted to an electric generator vehicle. [LITERATURE:https://www.derbysulzers.com/97250.html]
- Driving van trailers: the Mark 4 DVT converts the locomotive supply and does not generate it
  [LITERATURE:https://www.steane.com/images/documents/GEC%20ALSTHOM/Mark%20IV%20Coaches%20for%20British%20Rail%20Intercity.pdf];
  the Mark 3 DVT (Class 82) is not established as built, and later operators fitted diesel generators "to
  provide Electric Train Supply to the coaches when the locomotive was not running"
  [LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Mark_3] (pointer)
- Shore supply: depot and terminal supplies at 1,000 V or 415 V keep coaches heated while off traction
  power, and "Many systems have standardised around a 400V three-phase three-wire system". [LITERATURE:https://railengineer.co.uk/feeding-the-train-intelligent-shore-supply]

### 7.4 Vehicles that pass electric train supply without using it

- Class 499 (TLV): six luggage vans converted from Mark 1 BGs in 1968 to work in electric multiple unit
  formations; the comment in `New/trains/br-499.dat` describes them as "through-wired Mk. I BGs with their
  gangways plated up", and the through-wiring was not confirmed in an independent source.
  [LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_499_(Luggage_Van)] (pointer)
- Through-wired GUVs coded NJV and NJA, with no heating of their own: a forum claim citing the RCTS coaching
  stock books. [UNVERIFIED] (https://www.railforums.co.uk/threads/electric-train-heat-question.104318/)

## 8 What happened when a vehicle ran without its supply

- A steam-heated coach without steam was cold, and no rule prohibiting the arrangement was found. The rules
  that exist concern marshalling position and the season (section 4), and the LNER issued instructions for
  "contingencies such as the presence of an incompatible 'foreign' vehicle in the train".
  [LITERATURE:https://docslib.org/doc/8229713/no-supplement-general-north-eastern-operating]
  [LITERATURE:https://gersociety.org.uk/files-emporium-home/rr052-steam-heating-instructions-lner-1927]
- Documented unheated working: a December 1968 Paddington to Taunton express behind a Class 52 left frost on
  the inside of the window although the locomotive carried steam heating equipment. [LITERATURE:https://www.nrmfriends.org.uk/post/heat-and-light]
- Electric stock without supply: Mark 3 sleepers on the Fort William route first ran behind steam-heat Class
  37 locomotives and were supplied by ETHELs, and steam locomotives hauled the charter trains that the
  ETHELs then heated. [LITERATURE:https://www.derbysulzers.com/97250.html]
- The interlock shows the limit of the constraint: electric supply could not be energised until every jumper
  was mated, which is a train-length condition rather than a coupling prohibition. [LITERATURE:https://www.steane.com/images/documents/GEC%20ALSTHOM/Mark%20IV%20Coaches%20for%20British%20Rail%20Intercity.pdf]
- Consequence for the pakset: a hard "needs" rule would forbid workings the sources show happened (summer
  operation with pipes uncoupled, isolated or removed boilers, ETHELs and generator vans). A provided-service
  rule keeps those workings and loses the marshalling rules of section 4.

## 9 Other through-train auxiliary services

- Through lighting jumpers: coaches carried "through lighting connections" so that "the Guard may switch the
  lights on and off"; the lighting current came from each vehicle's own dynamo and battery, so this is a
  control wire rather than a supply. [LITERATURE:https://sremg.org.uk/coach/fittings.shtml]
- Within a diesel multiple unit, a guard's through-control panel starts and stops every heater when all
  vehicles have automatic heaters. [LITERATURE:https://preserved.railcar.co.uk/documentation/wr-heater.pdf]
- Brake pipes and multiple-working jumpers belong to the coupling and braking categories, and water-tank filler
  pipes at coach ends are a depot facility. No other through-train service that needs its own auxiliary
  category was found. [LITERATURE:https://sremg.org.uk/coach/fittings.shtml] 

## 10 Pakset classification by family

Declarations: "steam" (uses steam heat and passes it on), "steam-through" (carries the pipe without
heating), "dual" (steam and electric), "ETS" (uses electric train supply), "ETS provider", "none",
"not established".

### 10.1 Hauled passenger stock

| Family (files) | Pakset dates | Declaration | Evidence |
|---|---|---|---|
| Four-, six- and eight-wheel stock to about 1905 (`trains/4-wheel-1860s.dat`, `trains/4wheel-*.dat`, `trains/6wheel-*.dat`, `trains/*-4wheel-*.dat`, `trains/lnwr-*radials.dat`, `trains/mr-*arc-carriages.dat`, `trains/lbscr-*.dat`, `trains/ltsr-4wheel.dat`, `trains/ltsr-6wheel.dat`, `trains/mr-31ft-*.dat` and the similar pre-1900 files) | 1836 to 1918 | none; per-file confirmation not established | Foot warmers and stoves into the 1890s and later; steam heat spread from the 1890s (section 2) |
| Great Western corridor stock (`trains/gwr-clerestory-corridor.dat`, `trains/gwr-toplight-corridor.dat`, `trains/gwr-bow-ended-corridor.dat`, `trains/gwr-sunshine-corridor.dat`, `trains/gwr-hawksworth-corridor.dat`, `trains/gwr-super-saloon.dat`) | 1893 to 1951 | steam | Company adoption in 1893 and the 1899 and 1936 instructions (section 2) |
| Great Western non-corridor and suburban stock (`trains/gwr-clerestory-suburban.dat`, `trains/gwr-toplight-non-corridor.dat`, `trains/gwr-bow-ended-non-corridor*.dat`, `trains/gwr-non-cor-1930s.dat`, `trains/gwr-hawksworth-non-corridor.dat`, `trains/gwr-collett-autocoach.dat`, `trains/gwr-churchward-autotrailer.dat`, `trains/gwr-hawksworth-autocoach.dat`) | 1894 to 1954 | not established | The GER heated its suburban stock only from 1921; no Great Western suburban date was found |
| LNWR and Midland corridor stock (`trains/lnwr-*cor.dat`, `trains/lnwr-60ft-6in-diner*.dat`, `trains/mr-48ft-clerestory-corridor-carriages.dat`, `trains/mr-54ft-clerestory-corridor-carriages.dat`, `trains/mr-54ft-eliptical-corridor-carriages.dat`, `trains/mr-54ft-clerestory-carriages.dat`, `trains/mr-50ft-arc-carriages.dat`) | 1893 to 1924 | steam; per-file confirmation not established | Wolverton steam-heating drawings 1900 to 1913; Pullman cars fitted by 1901; 1903 standardisation unverified (section 2) |
| Great Eastern teak stock (`trains/teak-clerestory-*.dat`) | 1896 to 1913 | not established | GER fitted through-train steam heat from 1904 and required it on new main-line stock from 1910 |
| Great Northern corridor stock (`trains/gnr-clerestory-cor.dat`, `trains/gnr-gresley-cor.dat`, `trains/gnr-non-cor-elliptical.dat`, `trains/gnr-howlden-bogie.dat`) | 1895 to 1925 | not established | GNR twin sets of 1911 were steam heated |
| LSWR, LTSR and LBSCR stock (`trains/lswr-*.dat`, `trains/ltsr-*.dat`, `trains/lbscr-*.dat`) | 1855 to 1926 | not established | LBSCR block trains were unheated as built; the LBSCR Pintsch apparatus drawing dates from 1911 |
| LNER stock (`trains/lner-*.dat`) | 1921 to 1951 | steam | 1927 instructions and the GER resolution of 1910 (section 2) |
| LMS and Southern Railway hauled stock (`trains/lms-*.dat`, `trains/sr-maunsell-carriages.dat`, `trains/sr-bullied-corridor-carriages.dat`) | 1923 to 1952 | steam; per-family confirmation not established | "By WWI, most carriages were ... heated by steam"; no company-specific source was found |
| Pullman cars (`trains/pullman-1908.dat`, `trains/pullman-elliptical-8-wheel.dat`, `trains/pullman-k-type.dat`, `trains/pullman-1928.dat`, `trains/pullman-1951.dat`) | 1906 to 1961 | steam; per-file confirmation not established | Midland Pullman sleeping cars of 1901 were steam heated |
| Pullman cars (`trains/pullman-open-platform.dat`, `trains/pullman-vestibule.dat`, `trains/pullman-vestibule-12-wheel.dat`) | 1874 to 1908 | not established | - |
| Push-pull trailers (`trains/lms-push-pull.dat`, `london-underground/met-push-pull.dat`, `trains/lbscr-balloon-push-pull.dat`, `trains/sr-augmentation-trailers.dat`) | 1916 to 1952 | not established | Push-pull working with a steam locomotive is the candidate supply |
| Mark 1 passenger stock (`trains/br-mk1-*.dat` except the files in section 10.2) | 1951 to 1975 | steam as built; dual for converted and later-built vehicles, with dates not established | Railway Magazine 1962 and the SREmG Southern Region history (section 7.1) |
| `BR-Mk1-PFP`, `BR-Mk1-PSP`, `BR-Mk1-PFK` (`trains/br-mk1-pullman.dat`) | 1960 | not established | - |
| `BR-Mk2-PFP`, `BR-Mk2-PFK`, `BR-Mk2-PFB` and `BR-Mk2a-*` (`trains/br-mk2-pullman.dat`, `trains/br-mk2a-*.dat`) | 1964 to 1966 | dual | Mark 2 and Mark 2A were built with both systems (section 7.2) |
| `BR-Mk2-*` (`trains/br-mk2-*.dat`) | 1973 | ETS if the pakset models Mark 2D to 2F, dual otherwise | The pakset dates match the air-conditioned builds; the files do not name the variant |
| `BR-Mk2-DBSO` (`trains/br-mk2-dbso.dat`) | 1979 | ETS | Air-conditioned Mark 2 stock |
| Mark 3 (`trains/br-mk3-*.dat` except the DVT) | 1975 | ETS | Loco-hauled Mark 3 takes its supply from the locomotive |
| Mark 4 (`trains/br-mk4-*.dat` except the DVT) | 1989 | ETS | Watts 1989 |
| Mark 5A (`trains/br-mk5a.dat`) | 2019 | not established | Modern locomotive-hauled stock takes a three-phase supply from the locomotive |

### 10.2 Non-passenger coaching stock and goods vehicles

| Family (files) | Declaration | Evidence |
|---|---|---|
| `BR-Mk1-BG`, `BR-Mk1-GUV` (`trains/br-mk1-bg.dat`, `trains/br-mk1-guv-b.dat`) | steam-through | Forum claim that BR GUVs, CCTs and PMVs had through steam pipes (section 4) |
| `BR-Mk1-TPO`, `BR-Mk1-POS` (`trains/br-mk1-tpo.dat`, `trains/br-mk1-pos-rm.dat`) | not established | Sorting vehicles needed heat for staff; no source found for their heating system |
| `BR-491[TC]` (`trains/br-491[tc].dat`) | ETS | The pakset comment cites a Class 438 4-TC model; the 7-TC set of 1963 was "re-wired to enable the hauling diesel locomotive to provide the electric train heating" [LITERATURE:https://www.bloodandcustard.com/SR-2BIL.html] |
| `BR-499[TLV]` (`trains/br-499.dat`) | ETS-through, on the pakset comment | Section 7.4 |
| Goods wagons and brake vans (`trains/wagon-*.dat`) | none, with steam-through for vehicles that ran with passenger trains | Section 4; no pakset wagon consumes steam heat |
| Refrigerated and insulated vans (`trains/wagon-cool-*.dat`, `trains/wagon-piece-*.dat`) | not established | No source was found that these vehicles used train steam |

### 10.3 Self-contained formations

| Family (files) | Declaration | Evidence |
|---|---|---|
| Diesel multiple units (`trains/br-1xx.dat`, `trains/br-2xx.dat`, `trains/ac-railbus.dat`) | none | Combustion heaters in each vehicle (section 5.1) |
| Southern and other electric multiple units (`trains/sr-*.dat`, `trains/br-3xx.dat`, `trains/br-4xx.dat`, `trains/br-5xx.dat`, `trains/br-7xx.dat`) | none | Heaters fed from the traction supply (section 5.1) |
| Pre-1940 electric multiple units (`trains/lyr-emu.dat`, `trains/mersey-emu*.dat`, `trains/msja-emu.dat`, `trains/ner-tyneside-emu.dat`) | none; per-family confirmation not established | L&YR 1917 instructions include "HEATING OF ELECTRIC TRAINS" |
| London Underground multiple units (tube, District, Metropolitan and Docklands Light Railway stock in `london-underground/`) | none | Metropolitan electric multiple units had "electric lighting and heating" [LITERATURE:https://en.wikipedia.org/wiki/London_Underground_carriages] (pointer) |
| Metropolitan and District locomotive-hauled carriages (`london-underground/district-4-wheel.dat`, `met-ashbury-1863.dat`, `met-jubilee.dat`, `met-bogie.dat`, `met-dreadnought.dat`) | not established, except Dreadnought as steam with electric heat added in 1922 (pointer only) | Dreadnoughts of 1910 were "fitted with ... steam heating" and had "electric heaters ... added in 1922" [LITERATURE:https://en.wikipedia.org/wiki/London_Underground_carriages] |
| Trams (`trams/*.dat`) and maglev (`maglev/*.dat`) | none | No through-train auxiliary service found |
| Narrow gauge (`narrowgauge/*.dat`) | none | Ffestiniog coaches use self-contained gas or diesel-fired heating, and Victorian trains used foot warmers [LITERATURE:https://www.festipedia.org.uk/wiki/Train_heating] |

## 11 Recommended auxiliary categories

### 11.1 Categories

Four categories distinguish every case in the inventory, provided the engine also records a role per face and
per service (provides, needs, neither):

| Category | Meaning |
|---|---|
| `AUX_NONE` | The face carries no steam pipe and no electric train supply jumper |
| `AUX_STEAM` | The face carries the steam-heat pipe |
| `AUX_ELECTRIC` | The face carries the electric train supply jumper |
| `AUX_STEAM_ELECTRIC` | The face carries both |

Roles: a steam source provides steam on its train face. A heated vehicle needs steam on its front face and
passes it on its rear face, because steam travels through every heated vehicle. A through-pipe vehicle needs
steam on its front face and passes it on its rear face. The last vehicle in a train provides nothing, which
matches the dummy receptacle of 1962 and the 1917 instruction to close the rear cock.

The pakset does not model the difference between the Southern 660 V to 750 V supply and the 800 V to 1,050 V
supply used elsewhere. The evidence for making that a compatibility rule is a forum thread, so splitting
`AUX_ELECTRIC` would spend two of the sixteen categories on unverified material.

### 11.2 Compatibility matrix

| Face A below, Face B right | `AUX_NONE` | `AUX_STEAM` | `AUX_ELECTRIC` | `AUX_STEAM_ELECTRIC` |
|---|---|---|---|---|
| `AUX_NONE` | couple | couple | couple | couple |
| `AUX_STEAM` | couple | couple | **block** | couple |
| `AUX_ELECTRIC` | couple | **block** | couple | couple |
| `AUX_STEAM_ELECTRIC` | couple | couple | couple | couple |

The blocked cell is the junction between a steam-only face and an electric-only face: no heating service
crosses it in either direction. That cell reproduces the Southern Region practice of forming rakes as VB-SH,
AB-EH and VB-DH, and the use of dual-fitted vehicles and through-wired vans as the bridge. An ETHEL coupled
between a steam-only locomotive and an electric-only rake works under this matrix whether its
locomotive-facing face is `AUX_NONE` or `AUX_STEAM`; which of the two it was is not established.

### 11.3 Hard requirement or provided service

Both services should be provided capabilities rather than hard requirements on a neighbour.

- Steam heat: the heating season was fixed and the pipes were left uncoupled outside it; boilers were
  removed or isolated while the vehicles continued to work; no rule prohibiting the combination was found
  (sections 3, 4, 6 and 8).
- Electric train supply: the sources show loss of supply rather than prohibition. The interlock prevented
  energising rather than coupling, and shore supply, ETHELs and generator vans existed because the supply
  could be absent (sections 7 and 8).
- A hard requirement would buy the 1917 and 1955 marshalling rules at the price of forbidding documented
  workings, and the pakset holds one heating state for a year-round vehicle.

### 11.4 Engine questions this design depends on

- Does a "needs" flag on a front face propagate through a chain of pass-through faces to the nearest
  provider? The documented practice of a through-pipe van between a locomotive and a heated coach depends on
  it.
- Are role flags per face and per service, so that one `AUX_STEAM_ELECTRIC` face can need one service and
  provide the other?
- Does a provider vehicle need a source itself? An ETHEL and a generator van do not.

## Open questions

- Adoption dates for the LMS, SR, NER, SECR, LTSR and Great Central, and for suburban stock on the Great
  Western, LMS and SR.
- Which steam locomotives carried steam-heating apparatus, per class and per company, and when it was
  removed; whether all BR standard locomotives had it.
- Whether the 1923 grouping or the Railway Clearing House standardised the steam-heat coupling; the L&YR
  document shows incompatible company couplings in 1917.
- A published source for the April 1981 decision to eliminate steam heat, for the England (May 1986) and
  Scotland (May 1987) dates and for the last workings; forum threads give different last dates.
- Dates at which steam apparatus was removed from Mark 1 coaches, and how many were dual heated from new.
- Which Mark 2 sub-variant the pakset's `BR-Mk2-*` files model; the files do not name it.
- Heating of `BR-Mk1-TPO`, `BR-Mk1-POS` and the Mark 1 Pullman cars, of the Metropolitan Dreadnought and
  Metropolitan Pullman cars (pointer only), and of the push-pull families.
- Whether the Class 82 Mark 3 DVT supplied electric train supply as built, and which of the pakset's modern
  locomotive objects (`BR-Class57`, `BR-Class68`, `BR-Class88`, `BR-Class90`, `BR-Class92`, `BR-Class93`,
  `BR-Class99`) provide it.
- Heating of the Mark 5A rake: the pakset models it with an introduction of 2019 and no locomotive.
- Whether the Southern and other-region supplies were mutually usable; all evidence is from forum posts.
- Through-wiring of `BR-499[TLV]`: the pakset comment asserts it and the source page could not be fetched.
- Whether an ETHEL or a heater van retained a through steam pipe on its locomotive-facing face.
- Which pakset locomotive objects correspond to which historic sub-class (for example Class 47/0 against
  47/4, Class 37/0 against 37/4, Class 31/1 against 31/4); the pakset has one object per class.
- This document is not yet keyed from [index](../index.md); the key must be added when the file is
  committed.
