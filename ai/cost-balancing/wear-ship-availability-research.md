---
status: draft
verified: none; external sources read 2026-11-30, no `.dat` value asserted
---
# Ship and inland-craft availability: class time budgets

**Covers:** `New/ai/cost-balancing/wear-ship-availability-research.md` and
`New/ai/cost-balancing/wear-ship-availability-rows.csv`. The report supplies the evidence for
`starting_availability` and `minimum_availability` on the water classes: coastal steamer, deep-sea
steamer, motor cargo ship, passenger liner, sailing vessel, diesel ferry, fast craft, hovercraft,
river steamer, narrowboat (horse, steam, diesel), wide barge, keel, wherry, dumb barge and tug. The
field definition is in [evidence-standards](../evidence-standards.md) and
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls). Survey intervals
already collected are in [wear-rows-ships-aircraft.csv](wear-rows-ships-aircraft.csv); bunkering
dwells in [wear-report-bunkering.md](wear-report-bunkering.md); docking costs in
[research-pricing-report-37](research-pricing-report-37.md) §7.

## Terms

**Availability** (the quantity the `.dat` field holds) is the share of a vessel's *active service
time* for which it is fit for revenue traffic. **Active service time** is the time the vessel is
scheduled to be in revenue service; it excludes depot storage, layover, maintenance and overhaul.
**Downtime** is every period in which the vessel cannot be used for revenue traffic: annual and
intermediate surveys, special surveys, drydocking, unscheduled repairs, waiting for a berth or yard,
and seasonal lay-up.

**Service days** are the days a year the vessel is scheduled to work. **Calendar availability** is
(365 − downtime) ÷ 365: it counts the days the vessel is fit but not scheduled as available. The
field value is service days ÷ (service days + downtime), so the field value is always the lower of
the two when the vessel has days it does not work.

**Class** is a group of like vessels inside the water waytype that share the maintenance regime,
duty, era and technology; it is a minority of the waytype and of its traction type. A **share** is
the class's objects as a percentage of all water objects, or of the traction group named.

**Works ceiling** is 100 × (1 − works days ÷ cycle days): the highest availability obtainable if
works time were the only cause of unavailability. **Rung** is the estimation-protocol level in
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md#estimation-protocol-used-when-no-measured-split-exists),
1 (measured split) to 5 (analogical prior).

## 1. The field quantity, and the two percentages

The field is consumed by `vehicle_t::get_maintenance_duration()`:

```
return ((sint64)active_service_time * (sint64)(100 - availability)) / 100ll;
```

`active_service_time` excludes depot storage, layover, maintenance and overhaul, so the engine
measures availability against service time, not against the calendar. The formula used throughout
this report is:

```
field    = service_days / (service_days + downtime_days)
calendar = (365 - downtime_days) / 365
```

**A ship's active day is the whole day.** The pakset's 16-hour active day in
[time-model](../time-model.md) is a labour convention for staff; a vessel at sea is manned in
watches and runs through the night, and a docking occupies the whole calendar day. Downtime is
therefore charged in whole days, not in 16-hour service-day equivalents. This is the one place where
the ship calculation differs from [wear-road-availability-research](wear-road-availability-research.md),
where a day off the road costs one service day rather than 24 hours. Every table states the duty in
service days a year; at 24 hours a day, service hours are 24 × service days and the ratio is
unchanged by the conversion.

Worked example, coastal passenger steamer, 1850-1914. Service 280 days; downtime 25.7 days
(special survey 28 days every four years 7.0; annual survey 2; docking 10 days every 18 months 6.7;
unscheduled repairs 8; waiting for yard 2). Field = 280 ÷ 305.7 = **91.6 per cent**. Calendar =
(365 − 25.7) ÷ 365 = **93.0 per cent**. The 1.4-point gap is the 85 days a year the steamer is fit
but not scheduled: the Clyde and excursion trade ran a summer season.

## 2. Why fleet, OPEX and spare-ratio figures are not availability

| Source and figure | What it measures | Why it is not the field |
|---|---|---|
| 2020 Bulkers, Q1 2025: 63 off-hire days for two ships, 31.5 each | Works duration for one docking, divided by the five-year cycle | A works ceiling, 98.3 per cent when spread over five years and 96.6 over 2.5. Excludes breakdowns, waiting and survey overruns. Applying it to sail, steam, canal and ferry craft assumes a 2025 bulk carrier's works regime for every hull. |
| Danaos, 2024: fleet utilisation 87 per cent | Revenue days ÷ available days | Utilisation measures employment. A vessel idle for want of cargo is fit. Danaos's own off-hire figure for the same year is 2.8 per cent, giving 97.2 per cent availability. |
| Drewry/OpCost repair and maintenance, 21-29 per cent of daily operating cost | Money spent per vessel-day | A cost ratio. It records spend, not time, and a vessel can spend heavily while remaining available. |
| London Underground C69/C77 spare ratio 12.3 per cent | Vehicles held above peak requirement | A fleet-sizing margin. Nothing in it records how long a spare is serviceable. |
| LB&SCR 1908: 108 of 541 locomotives awaiting or under repair | A stock of vehicles at one date | One cause, one date, and it counts idle vehicles as available. Recorded in [wear-report-availability](wear-report-availability.md) as inadmissible for the same reason. |
| Class 66 guarantee, 95 per cent | A contractual floor | A specification, not an outturn. |
| The applied 98 per cent on every water object | A modern bulker works ceiling | The previous pass used one 2025 fleet's docking time as if it were a time budget for the whole water type. It ignores the 4-year special survey, the annual drydocking of 1948-75, boiler work on steam craft, blacking on canal craft and yard waiting. |

The measured modern off-hire figures are used here only for the class they describe (deep-sea motor
cargo, 1976-2026). They are not extended to steam, sail or inland craft.

## 3. The class table

Counts are `.dat` objects in `New/boats`, `New/boats/boats192` and `New/boats/boats224`: 215 water
objects. A **hull** is a distinct vessel after removing the cargo and mail variants that share one
hull (`Bulk`, `Cool`, `Long`, `Oil`, `Livestock`, `Piece`, `Cars`, `Mail`, `Passenger`, `AddMail`).
The unpowered variants of a powered hull are counted in the powered class. `TowpathTractor` is
excluded: it is a tractor on the towpath, not a vessel. The table's 213 objects plus the two towing
horses (`BoatHorsesSingle`, `BoatHorsesFly`, which are animals, not vessels) make up the 215.

| Class | Era | Duty and technology | Members (matching rule) | Objects / hulls | Share of water | Share of traction group | Value |
|---|---|---|---|---|---:|---|---:|
| Passenger liner | 1850-1914 | Deep-sea scheduled passenger, steam, annual refit | `SSGreatWestern`, `SSGreatBritain`, `SSGreatEastern`, `RMSColumba` and their mail variants | 7 / 4 | 3.3% | steam 4/52 = 7.7% | 87 |
| Deep-sea cargo steamer | 1912-1961 | Ocean cargo liner, steam, 4-year special survey | `ClanLineSteamer*` | 7 / 1 | 3.3% | steam 7/52 = 13.5% | 94 |
| Coastal passenger steamer | 1812-1976 | Estuary, excursion and short-sea passenger; paddle, screw and turbine steam | `PSComet`, `IronPaddleSteamer`, `WoodenPaddleSteamer`, `PSPremier`, `ps-premier-covered`, `PSIndustry*`, `ChannelPaddleSteamer`, `ClydeSteamer`, `PSChevalier`, `PSMadgeWildfire`, `PSWaverley2`, `SECRQueen`, `ChannelScrewSteamship`, `TSSKingEdward`, `TSSQueenMary`, `SRIsleOfThanet`, `SRInvicta` | 20 / 17 | 9.3% | steam 19/52 = 36.5% | 92 |
| Coastal cargo steamer | 1856-1975 | Puffer and coaster, steam, year-round cargo | `ClydePuffer*`, `ClydeCargoSteamer`, `SeineNetterSteam` | 9 / 4 | 4.2% | steam 8/52 = 15.4% | 92 |
| Motor cargo ship | 1958-2026 | Diesel, ocean cargo, container and ro-ro | `Handysize*`, `TTEuropeanFreight`, `POSuperEuropeanFreight` | 9 / 3 | 4.2% | diesel 9/64 = 14.1% | 93 / 97 |
| Sailing vessel, deep-sea | 1650-1945 | Square and fore-and-aft rig, no engine | `BrigHull`, `SchoonerHull`, `ClipperHull`, `WindjammerHull`, `EastIndiamanHull`, `BlackwallFrigateHull`, `Dogger`, `Fifie` | 8 / 8 | 3.7% | sail 8/26 = 30.8% | 92 |
| Diesel ferry | 1931-2026 | Ro-pax, estuarine and island ferry | `MerseyFerry`, `Island`, `Loch`, `Super-Loch`, `TyneFerry`, `SealinkHorsa`, `MVBalmoral`, `MVLochfyne`, `BTCLordWarden`, `ThameslineRiverbus`, `River-Runner*`, `POPride`, `POSpirit`, `POSuperEuropeanMixed` | 15 / 15 | 7.0% | diesel 15/64 = 23.4% | 89 / 92 |
| Fast craft | 1986-2026 | High-speed catamaran and monohull | `HSC-*`, `Incat*`, `MDV-1200*`, `HSS-1500*`, `FBM-Hydrocat` | 14 / 14 | 6.5% | diesel 9/64 = 14.1% | UNAVAILABLE |
| Hovercraft | 1965-2026 | Air-cushion | `SR-N4-*`, `SR-N6-*`, `BHC-AP1-88*`, `BHT-*` | 9 / 9 | 4.2% | petrol 6/6 = 100%; diesel 3/64 = 4.7% | UNAVAILABLE |
| River steamer | 1812-1960 | Inland river, steam, shallow draft | `IronRiverSteamer`, `SteelRiverSteamer`, `LargeSteelRiverSteamer`, `WoodenRiverSteamer` | 4 / 4 | 1.9% | steam 4/52 = 7.7% | 92 |
| Narrowboat, horse and butty | 1750-1918 | Horse tow or unpowered butty, canal | `WoodenHullUnpoweredNarrowboat*`, `CompositeHullUnpoweredNarrowboat*`, `SteelHullUnpoweredNarrowboat*`, `MarketNarrowboat` | 19 / 4 | 8.8% | unpowered 19/59 = 32.2% | 94 |
| Narrowboat, steam | 1889-1920 | Steam, canal | `SteamNarrowboat*`, `SteamNarrowboatTug` | 7 / 2 | 3.3% | steam 7/52 = 13.5% | 92 |
| Narrowboat, diesel | 1905-2026 | Semi-diesel and diesel, canal | `SemiDieselNarrowboat*`, `DieselNarrowboat*` | 12 / 2 | 5.6% | diesel 12/64 = 18.8% | 93 |
| Wide barge, motor | 1930-2026 | Diesel, wide canal and river | `DieselBarge*`, `LightweightDieselBarge*` | 12 / 2 | 5.6% | diesel 12/64 = 18.8% | 93 |
| Wide barge, sail | 1810-1950 | Thames sailing barge | `ThamesSailingBarge*` | 5 / 1 | 2.3% | sail 5/26 = 19.2% | 93 |
| Keel | 1750-1900 | Humber keel, sail | `HumberKeel*` | 6 / 1 | 2.8% | sail 6/26 = 23.1% | 93 |
| Wherry | 1750-1920 | Norfolk wherry and rowed skiff | `NorfolkWherry*`, `skiff-wherry-*` | 13 / 2 | 6.0% | sail 7/26 = 26.9%; bio 6/8 = 75.0% | 93 |
| Dumb barge, wide | 1750-2026 | Unpowered, wide beam | `WoodenHullDumbBarge*`, `SteelHullDumbBarge*`, `TugBarge*` | 18 / 3 | 8.4% | unpowered 18/59 = 30.5% | 94 |
| Dumb barge, canal | 1750-1918 | Box, tub, fly, market and packet boats | `BoxBoat*`, `TubBoat*`, `Flyboat*`, `MarketBarge`, `PacketBarge` | 14 / 6 | 6.5% | unpowered 14/59 = 23.7% | 93 |
| Tug | 1816-2026 | Harbour and river tug, steam then diesel | `WoodenPaddleTug`, `IronSteamTug`, `SteamBargeTug`, `DieselTug`, `BantamPusher` | 5 / 5 | 2.3% | steam 3/52 = 5.8%; diesel 2/64 = 3.1% | 93 |

No class reaches half of the water type or of its traction group except two, both explained by the
pakset's traction coding rather than by a shared regime:

- **Hovercraft, 100 per cent of the `turbine` group.** The three turbine objects are all SR.N
  hovercraft because no other turbine water craft exists in the pakset. The class is 9 of 215 water
  objects (4.2 per cent) and 9 of the 156 powered water objects (5.8 per cent). The row is
  `UNAVAILABLE`, so no value is spread from it.
- **Wherry, 75 per cent of the `bio` group.** The `bio` group contains two towing horses
  (`BoatHorsesSingle`, `BoatHorsesFly`) and six rowed skiffs; a horse is an animal, not a vessel.
  The class is 6.0 per cent of the water type and 26.9 per cent of the sail group.

Five classes exceed a quarter of their traction group and are reviewed against the regime test:

- **Coastal passenger steamer, 36.5 per cent of steam.** Every member is a passenger-carrying
  steamer on a short-sea or excursion duty with an annual survey, a four-year special survey and an
  annual refit. The other steam classes differ in regime: cargo coasters run year-round without a
  seasonal refit, river steamers are shallow-draft inland hulls, narrowboat steamers are canal
  craft, tugs have no passenger certificate and no seasonal lay-up, and the liner runs an ocean
  schedule.
- **Deep-sea sailing vessel, 30.8 per cent of sail.** Every member is an ocean-going rigged vessel
  with no engine. The other sail objects are inland hulls (Thames barge, Humber keel, Norfolk
  wherry) with a different docking and blacking regime.
- **Narrowboat horse and butty, 32.2 per cent of unpowered.** Every member is a narrow-beam canal
  hull with no machinery; the wide-beam dumb barges are the other unpowered group and are counted
  separately. The two groups differ in hull width, dock and trade, not in machinery.
- **Dumb barge, wide, 30.5 per cent of unpowered.** Every member is a wide unpowered hull with no
  machinery; the regime is a hull docking and repair cycle with no engine, boiler or electrical
  maintenance. The other two unpowered groups are the narrowboat hulls (32.2 per cent) and the canal
  dumb boats (23.7 per cent), both narrower and docked at different yards.
- **Wherry, 26.9 per cent of sail.** Every member is a shallow-draft inland hull under sail or oars
  with a two-year bottom refit and no engine. The other sail classes are sea-going (deep-sea
  sailing vessel) or estuarine cargo craft (Thames barge, Humber keel) with a different docking
  cycle and a different trade.

The CSV `class` column uses these keys, in the same order as the table: `passenger-liner`,
`deep-sea-cargo-steamer`, `coastal-passenger-steamer`, `coastal-cargo-steamer`, `motor-cargo-ship`,
`sailing-vessel`, `diesel-ferry`, `fast-craft`, `hovercraft`, `river-steamer`, `narrowboat-horse`,
`narrowboat-steam`, `narrowboat-diesel`, `wide-barge-motor`, `wide-barge-sail`, `keel`, `wherry`,
`dumb-barge-wide`, `dumb-barge-canal`, `tug`. Each row's `basis` begins with the key and the share.

## 4. Component evidence

### 4.1 Survey and docking ladder

| Period | Special survey | Docking | Source |
|---|---|---|---|
| 1850-1914 | 4 years for classed iron and steel ships (1872, 1892, 1910 rules); wooden ships on a half-time survey within 4-7 years | No annual docking rule; bottom examination at the special surveys | Lloyd's Register 1871-72 p.82; 1891-92 pp.20-21; 1909-10 p.10 `[LITERATURE:https://archive.org/details/HECRAR1872]` |
| 1914-1945 | 4 years (1929-30 rule) | Annual or occasional survey "when practicable" | Lloyd's Register 1929-30 p.10 `[LITERATURE:https://archive.org/details/HECRAR1930]` |
| 1945-1976 | 4 years (1948-49 rule) | Dry dock "at intervals of approximately one year"; maximum two years from 1969 | Lloyd's Register 1948-49 p.11; 1969 B802 `[LITERATURE:https://archive.org/details/HECRAR1949]` |
| 1976-2026 | 4 years to 2004; 5 years from the July 2007 rules | Two docking surveys in each five-year period, no more than three years apart; in-water survey may replace the intermediate docking | Lloyd's Register 1976 B805; July 2007 3.5.3 `[LITERATURE:https://archive.org/details/lloyds-register-rules-and-regulations-for-the-classification-of-ships-july-2007]` |

These intervals are MEASURED from the rule books and are the strongest part of every sea-going
budget. The durations are weaker, and section 4.2 gives what exists. The **intermediate survey** is
charged inside the annual-survey allowance: from 2005 it replaces the second or third annual survey
and is assumed to take the same surveyor time, and in the 1948-75 regime it is assumed to be carried
out during the annual drydocking. The allowance is therefore 2 days a year for the annual and
intermediate survey combined, not 2 days for each.

### 4.2 Docking durations actually measured

| Case | Duration | Grade | Source |
|---|---|---|---|
| Baltic Exchange standard five-year drydocking, 2012 | 12 days at the yard, 5 in dock | STATED | [research-pricing-report-37](research-pricing-report-37.md) §7, S35 |
| 2020 Bulkers, two ships, Q1 2025 | 63 off-hire days for two ships = 31.5 days each | MEASURED | [research-pricing-report-37](research-pricing-report-37.md) §7, S33 |
| Teekay Tankers, 2024 | 13 vessels drydocked, 478 off-hire days = 36.8 days each | MEASURED | Teekay Tankers 20-F 2024 `[LITERATURE:https://www.sec.gov/Archives/edgar/data/1419945/000141994500004/tnk-20241231.htm]` |
| Teekay Tankers, 2023 and 2022 | 7 vessels, 304 days = 43.4 each; 9 vessels, 561 days = 62.3 each (2022 includes ballast-water treatment installation) | MEASURED | same |
| Danaos container fleet, 2024 | 525 scheduled off-hire days on 25,684 ownership days = 2.04 per cent; 198 other off-hire days = 0.77 per cent; total 2.82 per cent, availability 97.2 | MEASURED | Danaos 20-F 2024 `[LITERATURE:https://www.sec.gov/Archives/edgar/data/1369241/000141057825000277/dac-20241231x20f.htm]` |

The gap between the 12-day standard and the 31.5-36.8 days actually taken is the positioning,
waiting and overrun time the field definition names. A budget built from the 12-day standard alone
understates downtime by a factor of about 2.6 on the measured modern fleets.

No measured docking duration exists for any ship before 2012 in the sources read. The 19th-century
durations used below (14-28 days for a special survey, 10-14 for a routine docking) are ESTIMATEs
anchored on the modern yard time and on the greater work a wooden hull required (caulking, sheathing,
bottom painting).

### 4.3 Repair durations

| Case | Duration | Grade | Source |
|---|---|---|---|
| Coastal steamer *Farmer*, Maryport, 1867 | Under repair January and much of February, about 45-50 days | MEASURED | Maryport coaster study 1855-1889, recorded in [ship-maintenance](../vehicle-cost/ship-maintenance.md) §A7 |
| RMS *Mauretania*, 1914 | "In the middle of annual refit" on 26 January | STATED (existence of the refit) | Wikipedia, *RMS Mauretania (1906)*, section "Explosion during annual refit" |

The *Farmer* case is one vessel in one year and is used as the upper anchor for unscheduled repair,
not as an annual rate. The Cunard source establishes that the annual refit existed and fell in
January; it gives no duration, so 21-42 days is an ESTIMATE.

### 4.4 Inland components

| Component | Figure | Grade | Source |
|---|---|---|---|
| Hull blacking | Every two to three years; three-yearly docking with blacking and anode replacement, £700 to over £4,000 | STATED | [inland-boat-maintenance](../vehicle-cost/inland-boat-maintenance.md) F48, F50 |
| Boat Safety Scheme examination | Every four years, from about £150 | STATED | same, F51 |
| General maintenance | £600 a year on a 50-foot narrowboat | STATED | same, F49 |
| Canal winter stoppage | The modern network closes lengths for repair each winter; the historic companies did their heavy maintenance in the winter slack | STATED (practice), duration ESTIMATE | Wikipedia, *Narrowboat*, "Continuous cruiser" |

No record of the days a working narrowboat spent in dock was found. The budget uses 10 days of
blacking or docking in the year it falls, plus a 10-day stoppage allowance.

## 5. Computed availability by class and era

Downtime in days a year; `field` and `calendar` as defined in section 1. Components are given in the
order annual refit (where used), special survey, annual survey, docking, unscheduled repairs, yard
waiting and stoppage (inland).

| Class | Era | Service days | Components (days a year) | Downtime | Field | Calendar | Grade |
|---|---|---:|---|---:|---:|---:|---|
| Passenger liner | 1850-1914 | 340 | refit 35 + 7.0 + 5 + 2 | 49.0 | 87.4 | 86.6 | ESTIMATE |
| Deep-sea cargo steamer | 1914-1945 | 350 | 7.0 + 2 + 7 + 5 + 3 | 24.0 | 93.6 | 93.4 | ESTIMATE |
| Deep-sea cargo steamer | 1945-1961 | 350 | 5.25 + 2 + 10 + 5 + 2 | 24.25 | 93.5 | 93.4 | ESTIMATE |
| Coastal passenger steamer | 1850-1914 | 280 | 7.0 + 2 + 6.7 + 8 + 2 | 25.7 | 91.6 | 93.0 | ESTIMATE |
| Coastal passenger steamer | 1914-1945 | 280 | 7.0 + 2 + 6.7 + 7 + 2 | 24.7 | 91.9 | 93.2 | ESTIMATE |
| Coastal passenger steamer | 1945-1976 | 280 | 5.25 + 2 + 10 + 6 + 2 | 25.25 | 91.7 | 93.1 | ESTIMATE |
| Coastal cargo steamer | 1850-1914 | 330 | 7.0 + 2 + 6.7 + 10 + 2 | 27.7 | 92.3 | 92.4 | ESTIMATE |
| Coastal cargo steamer | 1914-1945 | 330 | 7.0 + 2 + 6.7 + 9 + 2 | 26.7 | 92.5 | 92.7 | ESTIMATE |
| Coastal cargo steamer | 1945-1975 | 330 | 5.25 + 2 + 10 + 8 + 2 | 27.25 | 92.4 | 92.5 | ESTIMATE |
| Motor cargo ship | 1945-1976 | 350 | 5.25 + 2 + 10 + 6 + 2 | 25.25 | 93.3 | 93.1 | ESTIMATE |
| Motor cargo ship | 1976-2026 | 365 | measured off-hire 2.82% of ownership days | 10.3 | 97.2 | 97.2 | DERIVED |
| Sailing vessel, deep-sea | 1750-1914 | 340 | refit 12 + 6.25 + 8 + 2 | 28.25 | 92.3 | 92.3 | ESTIMATE |
| Sailing vessel, deep-sea | 1914-1945 | 340 | refit 12 + 6.25 + 8 + 2 | 28.25 | 92.3 | 92.3 | ESTIMATE |
| Diesel ferry | 1945-1976 | 340 | refit 28 + 5.25 + 5 + 2 | 40.25 | 89.4 | 89.0 | ESTIMATE |
| Diesel ferry | 1976-2026 | 340 | refit 21 + 4.2 + 3 + 2 | 30.2 | 91.8 | 91.7 | ESTIMATE |
| River steamer | 1812-1960 | 300 | 7.0 + 2 + 6.7 + 8 + 2 | 25.7 | 92.1 | 93.0 | ESTIMATE |
| Narrowboat, horse and butty | 1750-1918 | 300 | blacking 5 + repairs 4 + stoppage 10 | 19.0 | 94.0 | 94.8 | ESTIMATE |
| Narrowboat, steam | 1889-1920 | 300 | boiler 5 + blacking 5 + repairs 6 + stoppage 10 | 26.0 | 92.0 | 92.9 | ESTIMATE |
| Narrowboat, diesel | 1905-2026 | 300 | blacking 3.3 + engine 3 + BSS 0.25 + repairs 6 + stoppage 10 | 22.6 | 93.0 | 93.8 | ESTIMATE |
| Wide barge, motor | 1930-2026 | 310 | blacking 3.3 + engine 3 + repairs 7 + stoppage 10 | 23.3 | 93.0 | 93.6 | ESTIMATE |
| Wide barge, sail | 1810-1950 | 280 | refit 5 + repairs 6 + stoppage 10 | 21.0 | 93.0 | 94.2 | ESTIMATE |
| Keel | 1750-1900 | 280 | refit 5 + repairs 6 + stoppage 10 | 21.0 | 93.0 | 94.2 | ESTIMATE |
| Wherry | 1750-1920 | 270 | refit 5 + repairs 8 + stoppage 8 | 21.0 | 92.8 | 94.2 | ESTIMATE |
| Dumb barge, wide | 1750-2026 | 320 | docking 3.3 + repairs 8 + stoppage 8 | 19.3 | 94.3 | 94.7 | ESTIMATE |
| Dumb barge, canal | 1750-1918 | 300 | docking 5 + repairs 6 + stoppage 10 | 21.0 | 93.5 | 94.2 | ESTIMATE |
| Tug | 1816-2026 | 340 | 7.0 + 6.7 + 8 + 2 | 23.7 | 93.5 | 93.5 | ESTIMATE |

The liner is the lowest: the evidence is an annual refit of 21-42 days plus a four-year special
survey, and no other class carries a scheduled refit of that length as well as its survey. The
modern motor cargo ship is the highest at 97.2, which is a measured figure and is still below the
98 per cent previously applied to every water object.

## 6. Recommended values

**Applied 2026-11-30.** The points below include the four-yearly special survey. The `.dat` field
excludes it, because the engine charges it separately through `overhaul_month_tenths`, so the
applied value nets out the special-survey component of the table in section 5; the netted value for
each class is in `wear-availability-targets.csv` and the record is
[dat-pass-2026-11-30](dat-pass-2026-11-30.md).

The `.dat` fields are `starting_availability` and `minimum_availability`, set equal so that the
engine returns a flat level (`minimum_availability >= starting_availability` gives no decay). Low and
high are the ends of the component bands, not a confidence interval.

| Class | Era | Low | Point | High | Grade | Basis |
|---|---|---:|---:|---:|---|---|
| Passenger liner | 1850-1914 | 84 | 87 | 92 | ESTIMATE | Refit 21-42 days plus 4-year special survey |
| Deep-sea cargo steamer | 1914-1945 | 90 | 94 | 96 | ESTIMATE | 4-year special survey, docking every 12-24 months |
| Deep-sea cargo steamer | 1945-1961 | 90 | 94 | 96 | ESTIMATE | Annual drydocking plus 4-year special survey |
| Coastal passenger steamer | 1850-1914 | 86 | 92 | 95 | ESTIMATE | 4-year survey, 18-month docking, repairs 4-14 days |
| Coastal passenger steamer | 1914-1945 | 87 | 92 | 95 | ESTIMATE | as above, lower repair band |
| Coastal passenger steamer | 1945-1976 | 88 | 92 | 95 | ESTIMATE | Annual drydocking from 1948 |
| Coastal cargo steamer | 1850-1914 | 87 | 92 | 95 | ESTIMATE | Year-round cargo, 18-month docking |
| Coastal cargo steamer | 1914-1945 | 88 | 93 | 95 | ESTIMATE | as above |
| Coastal cargo steamer | 1945-1975 | 89 | 92 | 95 | ESTIMATE | Annual drydocking |
| Motor cargo ship | 1945-1976 | 90 | 93 | 96 | ESTIMATE | Diesel machinery, 4-year survey |
| Motor cargo ship | 1976-2026 | 96 | 97 | 98 | DERIVED | Danaos 2024 off-hire 2.82 per cent |
| Sailing vessel, deep-sea | 1750-1914 | 90 | 92 | 95 | ESTIMATE | Refit every 2-3 years, 4-year survey |
| Sailing vessel, deep-sea | 1914-1945 | 90 | 92 | 95 | ESTIMATE | as above |
| Diesel ferry | 1945-1976 | 86 | 89 | 92 | ESTIMATE | Annual refit 28 days |
| Diesel ferry | 1976-2026 | 89 | 92 | 95 | ESTIMATE | Annual refit 21 days |
| River steamer | 1812-1960 | 87 | 92 | 95 | ESTIMATE | As coastal passenger, inland hull |
| Narrowboat, horse and butty | 1750-1918 | 90 | 94 | 97 | ESTIMATE | Hull only: blacking and stoppage |
| Narrowboat, steam | 1889-1920 | 88 | 92 | 95 | ESTIMATE | Boiler survey and blacking |
| Narrowboat, diesel | 1905-2026 | 89 | 93 | 96 | ESTIMATE | Blacking 3-yearly, BSS 4-yearly, stoppage |
| Wide barge, motor | 1930-2026 | 89 | 93 | 96 | ESTIMATE | as narrowboat diesel, wider hull |
| Wide barge, sail | 1810-1950 | 89 | 93 | 96 | ESTIMATE | Sail, refit every 2 years |
| Keel | 1750-1900 | 89 | 93 | 96 | ESTIMATE | Sail, refit every 2 years |
| Wherry | 1750-1920 | 89 | 93 | 96 | ESTIMATE | Sail and oar, refit every 2 years |
| Dumb barge, wide | 1750-2026 | 91 | 94 | 97 | ESTIMATE | Hull only: docking and repairs |
| Dumb barge, canal | 1750-1918 | 89 | 93 | 96 | ESTIMATE | Hull only: docking and stoppage |
| Tug | 1816-2026 | 89 | 93 | 96 | ESTIMATE | Year-round duty, no seasonal lay-up |
| Fast craft | 1986-2026 | — | UNAVAILABLE | — | UNAVAILABLE | No downtime figure; no component measured |
| Hovercraft | 1965-2026 | — | UNAVAILABLE | — | UNAVAILABLE | Skirt life 500 h is an interval, not a downtime |

## 7. What would move each row

- **Passenger liner.** A Cunard, White Star or P&O refit ledger stating the days a liner spent in
  annual refit, or a builder's drydock occupancy record. It would replace the 21-42 day band, the
  largest single component in the row.
- **Deep-sea cargo steamer.** A tramp company's repair account, or a Lloyd's survey report giving
  the days a special survey took between 1912 and 1961.
- **Coastal passenger steamer.** A Clyde or Channel operator's "days off service" return. The
  36.5 per cent share of the steam group makes this the highest-value single measurement in the
  report.
- **Coastal cargo steamer.** A puffer or collier repair account. The *Farmer* case is one year of
  one vessel; a series would replace the 8-10 day repair band.
- **Motor cargo ship.** A bulker operator's off-hire table to match `Handysize`; the Danaos figure
  is a container fleet. A per-type table from a mixed fleet would settle the difference.
- **Sailing vessel, deep-sea.** A barque or clipper's refit account from Royal Museums Greenwich
  (*Eleanor Dodson* AMS/36, *Burns* MSS/77/063). It would replace the 30-day refit and the
  2.5-year interval.
- **Diesel ferry.** A ferry operator's annual refit duration and any return of days off service.
  CalMac and the Isle of Man Steam Packet both publish reliability by sailing, not by vessel-day.
- **Fast craft.** An operator's technical availability return, or a builder's guarantee with an
  outturn. No source read gives one.
- **Hovercraft.** A Hoverlloyd or Seaspeed availability return. The 500-hour skirt life bounds the
  maintenance interval, not the downtime.
- **River steamer.** A Thames or Murray river company's docking record.
- **Narrowboat, horse and butty.** A carrying company's docking book: the Canal & River Trust holds
  the Fellows, Morton & Clayton docking book for the 1940s (BW118) and the Polesworth Dock ledger
  1921-1941 (BW153/56/2).
- **Narrowboat, steam and diesel; wide barge, motor.** The Grand Union Canal Carrying Company
  account books (BW58/3/1/7) would give days off service per boat-year and replace the 6-7 day
  repair allowance.
- **Wide barge, sail; keel; wherry.** A barge or keel owner's refit account, or a harbour
  authority's docking register.
- **Dumb barge, wide and canal.** A carrier's hull repair record; no machinery, so the row turns on
  docking frequency alone.
- **Tug.** A dock company's tug log giving days off service; tugs are the class with the highest
  annual hours and the least seasonal relief.

## 8. Open questions

1. **How long did a pre-1914 special survey take?** No source read states it. The 14-28 day band is
   an assumption, and it is the second-largest component after the refit.
2. **Was the annual refit counted as free time?** In the historic seasonal trades much of the refit
   fell in the closed season and cost no service days. The pakset runs vessels year-round, so this
   report charges it in full. If the engine's `active_service_time` follows a seasonal schedule, the
   liner and ferry rows would rise by 3-5 points.
3. **Does the engine model yard waiting?** The measured modern gap between the 12-day standard and
   the 31.5-36.8 days taken shows that waiting is a real component. If the engine already models a
   queue at the depot, the 2-3 day allowance here is double-counted.
4. **Should the hovercraft and fast craft be `UNAVAILABLE` or given a user-directed convention?**
   They are the two classes with no time evidence at all.

## Sources

- Lloyd's Register of British and Foreign Shipping, *Rules and Regulations*, editions 1871-72,
  1891-92, 1909-10, 1929-30, 1948-49, 1969, 1976 and July 2007, as recorded in
  [wear-rows-ships-aircraft.csv](wear-rows-ships-aircraft.csv).
- Baltic Exchange standard five-year drydocking specification (2012), as recorded in
  [research-pricing-report-37](research-pricing-report-37.md) §7.
- 2020 Bulkers quarterly disclosure, Q1 2025, as recorded in the same report.
- Teekay Tankers Ltd, Form 20-F for 2024, filed 2025-03-14,
  https://www.sec.gov/Archives/edgar/data/1419945/000141994500004/tnk-20241231.htm.
- Danaos Corporation, Form 20-F for 2024, filed 2025-03-05,
  https://www.sec.gov/Archives/edgar/data/1369241/000141057825000277/dac-20241231x20f.htm.
- Maryport coaster study, 1855-1889, as recorded in
  [ship-maintenance](../vehicle-cost/ship-maintenance.md) §A7.
- Wikipedia, *RMS Mauretania (1906)*, section "Explosion during annual refit", read 2026-11-30.
- Wikipedia, *Narrowboat*, section "Continuous cruiser", read 2026-11-30.
- Wikipedia, *SR.N6*, on the 500-hour skirt life, read 2026-11-30.
- [inland-boat-maintenance](../vehicle-cost/inland-boat-maintenance.md) F48-F51, the modern
  narrowboat blacking, docking and Boat Safety Scheme figures.

**Access.** The built-in `websearch` returned HTTP 402, "You have exceeded your credits limit", on
2026-11-30. `ia-fts.archive.org` did not resolve. Evidence came from direct fetches of SEC filings,
Wikipedia's API and the sources already recorded in the knowledge base.

**Theory-of-mind audit.** Performed on both files. It found and corrected: the report used "service
day" before defining it; the class table gave counts without saying whether cargo variants counted
as separate vessels, now stated as objects and hulls; and the hovercraft and wherry shares were
given without the explanation that the petrol group is entirely hovercraft and the bio group is
mostly animals and rowed skiffs.
