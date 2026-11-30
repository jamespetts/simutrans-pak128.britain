# Water range research: bunker and tank capacity by class

**Status:** draft for user review, 2026-11-30. Research register: [range-water-classes.csv](range-water-classes.csv).
No `.dat` file is changed by this pass. Scope was extended mid-pass (user decision, 2026-11-30) from
the 59 vessels without `range` to **all 123 fuelled vessels**, and from capacity alone to capacity,
full-bunker endurance and the full-bunker replenishment dwell (`dwell_seconds`).

**Terms.**

- `range` is the vehicle `.dat` field, uint16, in game kilometres (0 = no limit). The user has
  decided (2026-11-30) that for every fuelled ship it carries the **full-bunker endurance**: the
  distance the vessel travels on one full load of its own fuel at the calibrated service
  consumption. The earlier pakset convention — a **service interval**, the distance between
  bunkering ports — is retired; where a class carries a legacy `range` under that convention it is
  recorded below for reference and marked legacy.
- **Full-bunker endurance** = `capacity / fuel_per_km`, rounded to the nearest whole game km.
  `fuel_per_km` is the pakset consumption already in every powered ship's `.dat`: grams of coal per
  game km for `engine_type=steam`, millilitres of liquid per game km for diesel, petrol and turbine
  (oil-fired steam included). Capacity conversions: tonnes of coal x 1,000,000 = grams; litres x
  1,000 = millilitres; UK gallons x 4.54609 = litres.
- **Service interval** = the distance between bunkering ports in service. It is recorded in the
  register's `notes` with its source, never in the capacity columns.
- `dwell_seconds` = the **full-bunker replenishment time**: capacity divided by a documented
  bunkering rate, in seconds. This replaces the top-up dwells in
  [wear-report-bunkering](wear-report-bunkering.md), whose full-bunker times and rates
  ([wear-rows-bunkering.csv](wear-rows-bunkering.csv)) are the source for the rates used here.
- **Class** = a group of like vessels sharing the fuel system, duty and era that determine the
  capacity. Cargo-body variants of one vessel (the six *DieselBarge* bodies) are one class and take
  one capacity. A class is a minority of its waytype/traction type; a type average is not applied.
- **Grades** per [claim-tags](../claim-tags.md) and the range brief: `MEASURED` (direct observation
  from a manual, handbook, trial report or reputable technical reference), `STATED` (a secondary
  source names the class and the figure), `DERIVED` (arithmetic on observed quantities), `ESTIMATE`
  (inference, with a rung), `UNAVAILABLE` (no source; range stays as it is).
- `matching_rule` uses only the mechanical syntax: `file=`, `name=` (exact `Name=`), `name_regex=`
  (Python regex on `Name=`), `file_regex=`, `intro_year=`, `>=`, `<=`, joined by ` and `.

## Method

Evidence rules per [evidence-standards](../evidence-standards.md) and the range research brief in
`ai/temp/`. Every source was fetched and read; a search result is not evidence. Prior evidence is
reused, not re-researched: `fuel_per_km` and the legacy `range` values from the model table in
[fuel/water-derivation](../fuel/water-derivation.md) §2 (values checked against `New/boats`), the
bunkering rates and full-bunker times from [wear-rows-bunkering.csv](wear-rows-bunkering.csv), and
the vessel prototypes from [research-pricing-report-57](research-pricing-report-57.md) §3. No
analogue or type average is applied; analogues appear only as routes in the notes.

In the register, `method=measured` marks a figure taken directly from its source with no
transformation, while the `grade` column records what kind of source stated it (`STATED` = a
publication names the class and the figure); `method=inherited` marks a figure taken from a related
class (the SR.N4 Mk.III row). For `UNAVAILABLE` rows the method and confidence columns are left
empty and the route to the missing source is in `notes`.

## 1. Classes with capacity values

Twelve of 75 classes have a sourced capacity (`STATED`; the SR.N4 Mk.III remains an `ESTIMATE`
by inheritance). Arithmetic shown for each. The first five are the anchors found before the Exa
top-up; the seven after the table were added when search was restored.

| Class | Capacity | Grade | Full-bunker endurance (capacity / fuel_per_km) | `dwell_seconds` (capacity / rate) | Service interval (source) |
|---|---|---|---|---|---|
| SSGreatWestern (1838-1856) | 800 t coal | STATED | 800,000,000 g / 59,990 g/km = 13,336 km | 240,000 s (800 t at 12 t/h) | one Bristol-New York crossing per bunkering (Farr 1963) |
| SSGreatBritain (1844-1886) | 1,200 t coal | STATED | 1,200,000,000 g / 72,495 g/km = 16,553 km | 360,000 s (1,200 t at 12 t/h) | one Liverpool-New York crossing (Wikipedia/Claxton 1845) |
| SSGreatEastern (1858-1889) | 10,000-15,000 t coal (design, upper bound) | STATED | 15,000,000,000 g / 303,325 g/km = 49,452 km | 400,000 s (15,000 t at 135 t/h, Piraeus grab rate) | one Atlantic crossing in service (Wikipedia: 5,000 t taken at Annapolis 1860) |
| SR-N4-Mountbatten-Mk1 (1968-1990) | 36,680 L (8,068 imp gal; source's "about 29 tons") | STATED | 36,680,000 ml / 41,328 ml/km = 888 km | 2,610 s (29 t at 40 t/h) | ~150 miles (240 km) before refuelling (same source) |
| SR-N4-Mountbatten-Mk3 (1976-2000) | 36,680 L inherited | ESTIMATE (rung 3) | 36,680,000 ml / 41,328 ml/km = 888 km | 2,610 s | ~150 miles (240 km) (same source) |
| Handysize (1958-) | 1,245,000 L fuel oil | STATED | 1,245,000,000 ml / 39,214 ml/km = 31,749 km | 29,280 s (1,220 t at 150 t/h) | sale particulars of *Wave Friend*, *Bao Sheng* and *Unico Sienna* |
| ClanLineSteamer (1912-1961) | 466 t coal (smallest turret ship, lower bound) | STATED | 466,000,000 g / 47,476 g/km = 9,815 km | 27,960 s (466 t at 60 t/h) | *Clan Ranald* bunker account, 1909 enquiry |
| IronSteamTug (1841-1946) | 25 t coal | STATED | 25,000,000 g / 6,698 g/km = 3,732 km | 3,750 s (25 t at 24 t/h) | *Portwey* NHS register 54; *Eppleton Hall* HAER CA-63 |
| SeineNetterSteam (1864-1927) | 31 t coal | STATED | 31,000,000 g / 3,518 g/km = 8,812 km | 4,650 s (31 t at 24 t/h) | Cellardyke Trust interview, 1986 |
| DieselNarrowboat (1920-) | 500 L (110 imp gal) | STATED | 500,000 ml / 500 ml/km = 1,000 km | 900 s (500 L at 130 L/min plus connection) | *Stork* NHS register 1441 |
| BantamPusher (1948-) | 909 L (200 imp gal) | STATED | 909,000 ml / 1,860 ml/km = 489 km | 1,200 s (909 L at 130 L/min plus connection) | *Enterprise No 1* NHS register 1832 |
| ChannelScrewSteamship (1886-1903) | 150 t coal | STATED | 150,000,000 g / 38,762 g/km = 3,870 km | 9,000 s (150 t at 60 t/h) | GER *Amsterdam* (1894) |

**Range span of the computed values: 888-49,452 km (888-31,749 km excluding the *Great Eastern*
design upper bound).** Every figure is the full-bunker endurance, not a service interval; the
pakset's legacy ship ranges (30-400 km) are service intervals and are recorded in section 4.

**Read-mode caveat.** The Handysize and Clan Line figures rest on pages fetched and read in full.
The *Portwey*, *Stork*, *Enterprise No 1*, Cellardyke and *Amsterdam* figures were first read as
verbatim full-page text extracted by the Exa search tool, before the credit top-up; the
re-fetch of the *Eppleton Hall* HAER PDF was not possible with the available fetch tool. Those rows
are `STATED` at medium/low confidence and should be re-fetched directly before a future pass
changes them.

Sources and caveats:

- **SS Great Western.** Grahame Farr, *The Steamship Great Western*, Bristol Branch of the
  Historical Association Local History Pamphlets no. 8, 1963 (3rd printing 1988), ship data block
  [LITERATURE:https://archive.org/details/bha008]: "Bunkers: 800 tons capacity, estimated as
  sufficient for 25 days at full speed." The maiden voyage accounts in the same pamphlet are
  internally consistent: 600 t taken (about 80 t left behind), 456 t 12 cwt used in 15 d 5 h
  ("about 30 tons per day"), 392 t on the homeward passage. **Correction for
  [fuel/water-derivation](../fuel/water-derivation.md) §1.3 (recorded here; that doc is not edited
  by this pass):** that validation states "400 of her 600 tons"; the fetched primary chain gives
  456 t 12 cwt, i.e. 30.0 t/day against the model's 28.3 t/day (agreement 6%, so the validation
  stands). The current Wikipedia article (revid 1378152469) says she "arrived ... with 200 tons of
  coal still aboard", which reconciles with neither; the capacity figure (800 t) is unaffected.
  Dwell rate: the measured manual unit rate of 1 ton per heaver-hour (Zimmerman, *Mechanical
  Handling* 1922 p.4) for a 12-man basket gang = 12 t/h; band 12-24 t/h (the 24 t/h Zimmerman
  twelve-man gang includes steam winches, not fitted in 1838), so 120,000-240,000 s.
- **SS Great Britain.** Wikipedia, *SS Great Britain*, "Description - General description" (revid
  1381104141) [LITERATURE:https://en.wikipedia.org/wiki/SS_Great_Britain]: "fitted to accommodate a
  total of 360 passengers, along with 1,200 tons of cargo and 1,200 tons of coal for fuel", citing
  Christopher Claxton, *The Great Britain Iron Steam Ship* (1845) p.3. The Wikipedia sentence
  carries a "better source needed" tag; Claxton 1845 itself was not read in this pass, so the row is
  `STATED`, confidence medium.
- **SS Great Eastern.** Wikipedia, *SS Great Eastern*, "History - Concept" (revid 1377756816)
  [LITERATURE:https://en.wikipedia.org/wiki/SS_Great_Eastern]: "With a planned capacity of 15,000
  tons of coal, Great Eastern was envisioned as being able to sail halfway around the world without
  taking on coal." The same page records that the operating company later "cut the ship's coal
  capacity" for the American service (amount not stated), so 15,000 t and the 49,452 km range are
  design upper bounds. Sensitivity: the class's `fuel_per_km` (303,325 g/km = 189 t/day at the coded
  26 km/h) is flagged in [fuel/water-derivation](../fuel/water-derivation.md) §4.6 as the least
  reliable large figure in the pakset; a consumption of 190-430 t/day would give an endurance of
  35-79 steaming days.
- **SR.N4 (both marks).** Wikipedia, *SR.N4*, "Design" (revid 1387179444)
  [LITERATURE:https://en.wikipedia.org/wiki/SR.N4]: "Maximum fuel capacity was 8,068 imp gal
  (36,680 L); about 29 tons", citing Liang Yun and Alan Bliault, *Theory and Design of Air Cushion
  Craft* (Elsevier, 2000) p.13. The same paragraph gives the operational service interval - "before
  refuelling with an approximate range of 150 miles (240 km)" - and the consumption already used for
  `fuel_per_km` (1,000 imp gal/h at 50 kn). Internal check: 36,680 L at 110 km/h and 4,546 L/h =
  8.07 h = 888 km, matching the derived range. The source does not distinguish marks: the figure is
  the class as designed (Mk.I, 1968-1976) and is applied to Mk.I as `STATED`; the 1976 Mk.III
  stretch (39.68 m to 56.38 m, 165 t to 320 t gross) may have changed tankage, so the Mk.III row is
  `ESTIMATE` rung 3 (inherited across marks of one type) and needs the BHC Mk.III specification or
  the Hovercraft Museum's *Princess Anne* records before application.

## 2. Class table summary

75 classes covering all 123 fuelled vessels (the 59 of `ai/temp/range-inventory-water.csv` plus the
64 legacy-range objects named in the 2026-11-30 scope extension). Sail, bio and unpowered stock
remain out of scope. By grade **after the estimate ladder in section 7 and the Exa-top-up
additions**: **12 `STATED`, 63 `ESTIMATE`, 0 `UNAVAILABLE`, 0 `MEASURED`, 0 `DERIVED`**. The Status
column below records the position before the ladder; every `UNAVAILABLE` row there now carries an
`ESTIMATE` or `STATED` value in the class table. Objects covered: 123 of 123 (every object appears
in exactly one class).

| Group | Classes | Objects | With capacity | Status |
|---|---|---|---|---|
| A Canal narrowboats | 3 | 18 | 0 | `UNAVAILABLE` |
| B Inland barges | 2 | 12 | 0 | `UNAVAILABLE` |
| C Inland and harbour tugs, small craft | 7 | 7 | 0 | `UNAVAILABLE` |
| D Fishing vessels | 2 | 2 | 0 | `UNAVAILABLE` |
| E River steamers | 4 | 4 | 0 | `UNAVAILABLE` |
| F Coastal paddle steamers | 10 | 13 | 0 | `UNAVAILABLE` |
| G Coastal turbine and later steamers | 5 | 5 | 0 | `UNAVAILABLE` |
| H Coastal cargo steamers and colliers | 2 | 7 | 0 | `UNAVAILABLE` |
| I Channel steamers | 3 | 3 | 0 | `UNAVAILABLE` |
| J Conventional ferries, diesel | 7 | 7 | 0 | `UNAVAILABLE` |
| K Cross-Channel and sea ferries, motor | 7 | 7 | 0 | `UNAVAILABLE` |
| L Fast ferries and hovercraft | 18 | 21 | 2 (SR.N4 marks) | 2 `STATED`/`ESTIMATE`, 16 `UNAVAILABLE` |
| M Ocean passenger steamers | 3 | 3 | 3 | 3 `STATED` |
| N Ocean cargo steamers | 1 | 7 | 0 | `UNAVAILABLE` |
| O Motor ships | 1 | 7 | 0 | `UNAVAILABLE` |
| **Total** | **75** | **123** | **5** | |

## 3. Resulting ranges

Where a direct capacity exists the applied `range` is capacity / `fuel_per_km` (section 1). Where the
class had no capacity, section 7 applies a class estimate and the class table now carries the
capacity; the object's legacy range is replaced by the full-bunker value. Sail remains excluded.

## 4. Legacy service-interval record (64 objects, 53 classes)

These are the pakset's existing `range` values under the retired convention (interval between
bunkering ports), recorded for reference from [fuel/water-derivation](../fuel/water-derivation.md)
§2 and the `.dat` files [CODE New/boats, New/boats/boats192, New/boats/boats224]. They are not
full-bunker endurances and are not the applied values.

- **Steam (20 classes):** ChannelPaddleSteamerHull 250; ChannelScrewSteamship 275;
  ClydeCargoSteamerHull 150; ClydePuffer 180; ClydeSteamer 150; IronPaddleSteamer 100;
  WoodenPaddleSteamer 100; WoodenRiverSteamer 100; PSChevalier 65; PSComet 60; PSIndustry 100;
  PSMadgeWildfire 120; PSPremier class (PSPremier + ps-premier-covered) 50; PSWaverley2 135;
  RMSColumba 130; SECRQueen 260; TSSKingEdward 120; TSSQueenMary 140; SRInvicta 250;
  SRIsleOfThanet 200.
- **Diesel (30 classes):** MerseyFerry 60; TyneFerry 60; Island 50; Loch 80; Super-Loch 100;
  MVLochfyne 135; MVBalmoral 120; BTCLordWarden 400; SealinkHorsa 300; TTEuropeanFreight 320;
  POPride 300; POSpirit 350; POSuperEuropeanFreight 360; POSuperEuropeanMixed 360; SRInvictaOil
  250; HSS-1500 300; Incat74m 250; Incat96m 300; Incat112m 350; MDV-1200 350; FBM-Hydrocat 200;
  HSC-FastCat 200; HSC-Our-Lady 250; HSC-WightRyder 85; River-Runner-150 30; River-Runner-200 30;
  ThameslineRiverbus 40; SR-N4-Mountbatten-Mk1 90; SR-N4-Mountbatten-Mk3 110; SR-N6-Winchester 110.
- **Petrol (3 classes):** BHC-AP1-88 100; BHT-130 100; BHT-150 125.

The 59 vessels of the original inventory carry no `range` (range = 0), so no legacy interval exists
for their 22 classes. Two documented real-world service intervals were found in the valued sources
and are recorded per class in the register: one Atlantic crossing per bunkering for the three Great
steamers, and "about 150 miles (240 km) before refuelling" for the SR.N4.

## 5. Full-bunker dwell rates used

Rates are the documented rates of [wear-rows-bunkering.csv](wear-rows-bunkering.csv); each valued
row states its arithmetic in `notes`.

| Rate | Documented source | Used for |
|---|---|---|
| 1 t/h per heaver; 12 t/h for a 12-man basket gang | Zimmerman, *Mechanical Handling* (1922) p.4 | the three Great steamers (pre-winch era; band 12-24 t/h where a winch gang's 24 t/h could apply) |
| 40 t/h (slowest documented oil rate) | Lloyd's *Guide to Port Entry* 1971-72, Kandla entry | SR.N4 marks (29 t; band 696-803 s at the Halifax barge rates 130-150 t/h) |

## 6. Gaps and routes

70 classes have no capacity source. Routes by group (named archives and records; each row of the
register carries its own short route):

- **A-B Canal narrowboats and barges (5 classes, 30 objects).** Route: Fellows Morton & Clayton and
  British Waterways fleet records, Canal & River Trust archive (`collections.canalrivertrust.org.uk`,
  BW series - the same archive supplied the *Mayflower* engineer's reports);
  Neil J. Ratcliffe, *Steam Narrow Boat "President": The First Hundred Years* (2009) for the steam
  narrowboat's coal; preserved-boat records for the prototypes *Kangaroo*, *Malvern* (1928),
  *Bletchley*, *Southam* (1936) and *Ironclad* (1933) via National Historic Ships
  (`nationalhistoricships.org.uk`); period articles in *The Motor Boat* on archive.org. Checked and
  failed this pass: Wikipedia (*President*, *Birchills* - dimensions only), the CanalWorld diesel
  consumption thread (consumption only, no tank sizes).
- **C Tugs and small craft (7 classes, 7 objects).** Route: A. King, *Steam tug Mayflower 1861*
  (Bristol Museums & Art Gallery, 1990) and BIAS Journal 16 (PDF at `b-i-a-s.org.uk`);
  J. H. F. Proud, *150 Years of the Maltese Cross* (1993) pp.211-214 for Tyne tugs;
  Scott Newhall, *The Eppleton Hall* (1971); Historic American Engineering Record CA-63 data pages
  for *Eppleton Hall* (PDF, not readable by this tooling); the *Portwey* trust; Canal & River Trust
  archive for the Bantam pushers and towpath tractors. Checked and failed: Wikipedia
  (*Mayflower*, *Eppleton Hall (1914)*) and the NPS *Eppleton Hall* page - no bunker figures.
- **D Fishing (2 classes, 2 objects).** Route: Lydia Eva & Mincarlo Charitable Trust
  (`lydiaevamincarlo.com`) and herring-drifter histories for *Lydia Eva*/*Feasible* coal; National
  Historic Ships for *Veronica* (1932). Checked and failed: Wikipedia (*Lydia Eva*).
- **E River steamers (4 classes, 4 objects).** Route: named British river and lake steamer
  particulars (Clyde and Thames steamer fleet histories). The *Marine Review* April 1930 vessel
  tables give a 28-150 t band across named US ferries and river towboats
  [LITERATURE:https://archive.org/details/marine-review_1930-04]; that band is a type band and an
  analogue, recorded as a route only.
- **F-I Coastal and channel steamers (20 classes, 29 objects).** Route: builders' particulars and
  company histories per class; the Clyde and Channel steamer preservation trusts (Waverley,
  Kingswear Castle, Medway Queen); Lloyd's Register and Board of Trade returns; the *Light in the
  Glens* (1996) route for Clyde puffer/collier bunkers already recorded in
  [wear-report-bunkering](wear-report-bunkering.md) §6 remains open (lending-restricted).
- **J-K Ferries (14 classes, 14 objects).** Route: operator and builder records - Mersey Ferries,
  Tyne ferry operators, David MacBrayne/BLP fleet records (*Lochfyne*, *Balmoral*: National Historic
  Ships entries), Sealink and British Rail shipping records (*Horsa* 1972), Townsend/Thoresen/P&O
  fleet specifications.
- **L Fast ferries and hovercraft (16 remaining classes).** Route: builder specifications -
  Incat Tasmania hull specifications (`incat.com.au`) for the 74/96/112 m wavepiercers; Stena/HSS
  specifications for the HSS 1500; Fjellstrand/Aluminium Marine for the HSC catamarans; British
  Hovercraft Corporation AP.1-88 and BHT brochures; the Hovercraft Museum and BHC records for
  SR.N6 tankage; Italian operator records for MDV-1200.
- **N-O Ocean cargo and motor ships (2 classes, 14 objects).** Route for the Clan Line class:
  Cayzer, Irvine & Co. papers (University of Glasgow Archive, GB 249), Clan Line company histories,
  and Lloyd's Register-derived particulars for named Clan Line steamers (the class's `fuel_per_km`
  was derived from *Clan Alpine*). Route for the Handysize class: the named bulkers *Christina*
  (IMO 9584188) and *Tuloma* (IMO 8123731) identified in
  [research-pricing-report-57](research-pricing-report-57.md) §3 - their bunker capacities sit
  behind member-only vessel databases (Vessel Hunter's engine tab; `rynda.io` blocks automated
  access); a sale listing, class record or casualty report stating "bunker capacity"; Lloyd's
  Register.

## 7. Class estimates applied on 2026-11-30

The direct capacities above cover 5 of the 123 fuelled vessels. The user directed a class-estimate
ladder on 2026-11-30 so that every fuelled vessel receives a full-bunker range and a full-bunker
dwell: where no class-specific bunker figure exists, the class takes a documented anchor from the
same vessel type and era, at a stated rung and confidence. The class table now carries 12 `STATED`
and 63 `ESTIMATE` rows, and every row carries `dwell_seconds`. The anchors are the 12.6 t puffer
bunker, the 100 t coaster, the 1,590 t tramp, the 5,625 t liner, the 28 t ferry, the 800/1,200/
15,000 t Atlantic liners, the 36,680 L SR.N4 tank, and the seven Exa-top-up figures in section 1.
Each estimate names its anchor in `basis` and keeps the measured-value route in `notes`; the
estimates are not measurements. `[USER-DIRECTION:2026-11-30]`

## 8. Escalation

19 of the 59 originally in-scope classes (and 70 of 75 after the extension) returned no data, which
is materially unsatisfactory. The `general` subagent was called once with a specific brief (the
class list above, the named prototypes, and the instruction to use archive.org and PDF extraction
because Exa is out of credit). The call was refused: `Subagent depth limit reached (1)`. It was not
retried. The brief is reproduced in the return to the parent session for the parent to launch.

## 9. Access record

- Exa search and REST API: **HTTP 402, credits exhausted** (account-level; `websearch` tool error
  2026-11-30). All searches this pass used direct fetches instead.
- Internet Archive full-text search API (`ia-pub-fts-api.archive.org`): transport error; item text
  download worked (`archive.org/download/bha008/bha008_djvu.txt` supplied the Farr pamphlet).
- `rynda.io` vessel page (*Tuloma*): bot check ("no automated data collection").
- PDF fetch unsupported by the tool (HAER CA-63 *Eppleton Hall* data pages not readable).
- Google Books was not used (the 2026-11-30 pass recorded HTTP 429, zero daily quota).

## Theory-of-mind audit

Re-read as a reader who has not seen this session: every special term (`range`, full-bunker
endurance, service interval, `dwell_seconds`, class, the grades) is defined at first use; each
figure names its source, its arithmetic and its unit; the two conventions (retired service interval,
applied full-bunker endurance) are separated wherever both exist; the inheritance of the SR.N4
figure to the Mk.III is named as an estimate with its rung, not smoothed into a measurement; the
correction to `fuel/water-derivation.md` §1.3 is recorded rather than silently applied.
