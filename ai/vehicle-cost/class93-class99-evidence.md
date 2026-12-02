---
status: draft
verified: New working tree @ 75ff24008 plus the uncommitted Class 93 and Class 99 objects,
  2026-12-02 (applied multi-traction objects `New/trains/br-cl73.dat`, `br-800.dat`, `br-cl66.dat`,
  `br-cl88.dat`, `br-cl92.dat`, `New/config/prices.tab`, and the cost treatments in
  [cost-balancing/handoff](../cost-balancing/handoff.md)); external sources fetched and read
  2026-12-02
---
# Class 93 and Class 99 multi-traction locomotives: balancing evidence

**Covers**: the evidence, derivations and intended values for two new pakset locomotives —
`BR-Class99` (object file `New/trains/br-cl99.dat`) and `BR-Class93` (object file
`New/trains/br-cl93.dat`) — which use the engine's multi-traction feature (one locomotive with
several traction modes, each with its own power, tractive effort, gear, speed, range,
`fuel_per_km` and `calibration_speed`). The target rows are
[cost-balancing/class93-class99-targets](../cost-balancing/class93-class99-targets.csv). The
evidence rules are [evidence-standards](../evidence-standards.md); claim tags are
[claim-tags](../claim-tags.md).

Grades used below are the claim-tag grades: `MEASURED` (direct observation of the field quantity),
`STATED` (a published figure states it), `DERIVED` (a stated formula on measured or stated inputs),
`ESTIMATE` (an interpolated or assumed value). `UNAVAILABLE` marks a figure no source read
provides. The engine's multi-traction descriptor encoding is recorded in the engine handover note
`ai/temp/engine-note-trimode-counters.md`: per-mode `power`, `tractive_effort`, `gear`, `speed`,
`range`, `fuel_per_km` and `calibration_speed` lines, values in mode order — for `BR-Class99`
electric, diesel; for `BR-Class93` electric, battery, diesel (the writer's mode-priority rules fix
this order).

## Identity and orders

**BR-Class99** — Stadler Class 99 bi-mode Co'Co' electro-diesel freight locomotive, a British
loading-gauge development of the Stadler EURODUAL, built at Stadler Rail Valencia. Order signed
April 2022 by Stadler, Beacon Rail (owner) and GB Railfreight (lessee): 30 locomotives with spare
parts and an option for 20 more; the order value is reported as "GBP 150 million" for the 30
locomotives. `[LITERATURE:https://www.railengineer.co.uk/electrified-freight-with-class-99s/]`
(13 February 2025) `[LITERATURE:https://www.railjournal.com/freight/british-operator-unveils-stadler-locomotives/]`
(25 July 2025). A 16-year full-service maintenance contract with Stadler Rail Service UK was signed
13 April 2023, starting on handover of the first locomotive, with a new depot at Leicester.
`[LITERATURE:https://www.stadlerrail.com/api/docs/7367fa3cb0/stadler-signs-service-contract-with-gb-railfreight-april-2023.pdf]`
ORR authorised the class on 21 October 2025 (authorisation `IN UK/51/2025/0003`).
`[LITERATURE:https://www.orr.gov.uk/sites/default/files/2025-10/stadler-class-99-orr-authorisation-letter-2025-10-21.pdf]`
The diesel engine will run on hydrotreated vegetable oil (HVO). The last 10 locomotives carry
electric train supply (ETS) for the Belmond `Royal Scotsman` and `Britannic Explorer` workings from
2027. `[LITERATURE:https://www.railjournal.com/freight/british-operator-unveils-stadler-locomotives/]`

**BR-Class93** — Stadler Class 93 tri-mode Bo'Bo' locomotive (electric / battery / diesel), a
development of the Stadler Class 88 built at Stadler Rail Valencia. Concept announced 2018; a
"deal worth more than GBP 40 million" for ten locomotives with Beacon Rail leasing was reported in
December 2018 but no contract was then signed. `[LITERATURE:https://www.railwaymagazine.co.uk/7722/coming-up-in-the-january-issue-of-the-rm-rail-operations-group-and-stadler-in-tri-mode-loco-plan/]`
The signed order is the Stadler–Rail Operations (UK) Ltd contract of 14 January 2021 (a framework
for 30 locomotives; the first ten numbered 93001-93010); no unit price was published.
`[LITERATURE:https://www.stadlerrail.com/media/pdf/2021_0114_media_release_class_93_order_en.pdf]`
All ten were accepted by August 2025. `[LITERATURE:https://www.modernrailways.com/article/big-big-train]`
The locomotives are leased by Angel Trains to Rail Operations Group.
`[LITERATURE:https://railmarket.com/news/rolling-stock/40641-class-93-begins-commercial-operation-after-loaded-trials]`

## Verified per-mode technical specification

Derivation formulas (from [fuel/rail](../fuel/rail.md), the pakset's rail fuel method):

- diesel, petrol, bio: `fuel_per_km [mL/km] = P[kW] x BSFC[g/kWh] / 835[g/L] / v[km/h] x 1000 x 0.85`,
  where `P` is the rated shaft power, `BSFC` is the brake-specific fuel consumption (the fuel
  mass burned per unit of shaft work, a shaft figure) and `v` is that mode's
  `calibration_speed`. BSFC tokens from `New/ai/fuel/rail-derivation.md`: `D200` = 200 g/kWh for
  1995-and-later engines, `D195` = 195 g/kWh for modern benchmark engines (CAT C175, GE GEVO).
- electric: `fuel_per_km [Wh/km] = P_rail[kW] x 1000 / 0.76 / v[km/h]`, where 0.76 is the
  measured line-to-rail efficiency and `P_rail` is the common service power at the rail (see
  "Common service power" below). The 0.60 electric fleet correction is not used for these two
  locomotives: it would apply the electric multiple-unit duty to a freight service whose power
  is set by the diesel engine.
- battery: the electric formula with a battery-to-wheel efficiency in place of 0.76 and a
  light-move duty in place of the common service power (see the Class 93 battery row below).
- `range = usable fuel capacity / fuel_per_km`, both in the fuel's own unit (litres x 1,000 =
  millilitres; kWh x 1,000 = watt-hours) ([evidence-standards](../evidence-standards.md), "Range
  convention"). Electric mode draws from the way and writes `range=0`.
- `calibration_speed` equals the mode's maximum speed and `cut_off_speed` is 0
  ([fuel-consumption](../fuel-consumption.md), "The design rule").

### BR-Class99 — modes electric (0), diesel (1)

| Mode | power kW | tractive_effort kN | gear | speed km/h | calibration_speed | cut_off_speed | fuel_per_km | range km |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| electric | 6,170 | 500 | 80 | 120 | 120 | 0 | 14,181 Wh/km | 0 |
| diesel | 1,790 | 500 | 50 | 120 | 120 | 0 | 2,961 mL/km | 1,013 |

Inputs and sources: electric power at wheel rim 6,170 kW and diesel engine power 1,790 kW (Cummins
QSK50, Stage V); starting tractive effort 500 kN, continuous 430 kN; maximum speed 120 km/h; fuel
tank 3,000 l (urea tank 300 l); AC/AC transmission with one IGBT inverter per axle.
`[LITERATURE:https://stadlerrail.com/api/docs/x/c52016d4e5/lc99_beacon0924_en.pdf]` (Stadler vehicle
data sheet `LC99_Beacon0924_en`, 2024) `[LITERATURE:https://www.railengineer.co.uk/electrified-freight-with-class-99s/]`
The same starting tractive effort applies on both power sources. `[LITERATURE:https://www.modernrailways.com/article/class-99-future-rail-freight]`
(GBRf chief executive John Smith: "both on diesel and electric the starting tractive effort is
500kN"). A pre-production estimate that only 1,600 kW would reach the rail in diesel mode is
recorded and not applied: the derivation uses the rated shaft figure, as [fuel/rail](../fuel/rail.md)
requires. `[LITERATURE:https://www.railengineer.co.uk/the-future-role-of-rail-a-strategic-freight-network/]`
(21 December 2022)

Derivation arithmetic (each figure shown end to end):

- `fuel_per_km[diesel] = 1,790 x 195 / 835 / 120 x 1000 x 0.85 = 2,961.0` -> 2,961 mL/km (BSFC
  token `D195`: the QSK50 Stage V is a 2025 engine of the same generation as the C175 and GEVO
  engines the token covers; the token range is 195-205 g/kWh, so the rate is uncertain by about
  5 per cent).
- `fuel_per_km[electric] = 1,790 x 0.85 x 0.85 / 0.76 / 120 x 1000 = 14,180.6` -> 14,181 Wh/km.
  The first 0.85 is the diesel service duty, the second the diesel-electric transmission
  efficiency, and 0.76 the line-to-rail efficiency. The electric rate is anchored on the
  diesel's common service power at the rail, not on 6,170 kW x the electric fleet duty. See
  "Common service power" below.
- `range[diesel] = 3,000,000 mL / 2,961 mL/km = 1,013.2` -> 1,013 km. `range[electric] = 0`.
- gear 80 electric / 50 diesel follows the applied multi-traction object `New/trains/br-cl73.dat`
  (`gear=80, 50`).

### BR-Class93 — modes electric (0), battery (1), diesel (2)

| Mode | power kW | tractive_effort kN | gear | speed km/h | calibration_speed | cut_off_speed | fuel_per_km | range km |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| electric | 4,000 | 290 | 80 | 177 | 177 | 0 | 4,834 Wh/km | 0 |
| battery | 400 | 290 | 80 | 100 | 100 | 0 | 2,824 Wh/km | 28 |
| diesel | 900 | 290 | 50 | 177 | 177 | 0 | 1,035 mL/km | 3,092 |

Inputs and sources: electric power 4,000 kW continuous, with a boost of up to 4,600 kW limited to
about 30 minutes (the engine's `power` field carries the continuous rating; the boost is not
representable and is noted here); diesel engine 900 kW (Caterpillar C32, Stage V, V12); battery
400 kW peak from two 40 kWh lithium-titanate packs (80 kWh total); starting tractive effort 290 kN
on all modes; maximum speed 110 mph (177 km/h) per the ORR authorisation `IN UK/51/2025/0001` of
15 April 2025; fuel tank 3,200 l. `[LITERATURE:https://stadlerrail.com/api/docs/x/1ab17d5502/tri-mode-class93-rog-en.pdf]`
(Stadler brochure `LC93_ROL0424en`) `[LITERATURE:https://www.railengineer.co.uk/re-engineering-rail-freight/]`
(1 September 2020) `[LITERATURE:https://www.modernrailways.com/article/big-big-train]`
(28 August 2025: 4,000/900/400 kW, boost 4,600 kW limited to 30 minutes, 290 kN, ETS 500 kW)

Derivation arithmetic:

- `fuel_per_km[diesel] = 900 x 200 / 835 / 177 x 1000 x 0.85 = 1,035.2` -> 1,035 mL/km (BSFC token
  `D200`: the C32 platform is a 2000s design meeting Stage V by aftertreatment, so the 1995-and-later
  token applies rather than `D195`; the rate is uncertain by about 5 per cent).
- `fuel_per_km[electric] = 900 x 0.85 x 0.85 / 0.76 / 177 x 1000 = 4,833.9` -> 4,834 Wh/km. The
  first 0.85 is the diesel service duty, the second the diesel-electric transmission efficiency,
  and 0.76 the line-to-rail efficiency. The electric rate is anchored on the diesel's common
  service power at the rail, not on 4,000 kW x the electric fleet duty. See "Common service
  power" below.
- `fuel_per_km[battery] = 400 x 1000 / 0.85 / 100 x 0.60 = 2,823.5` -> 2,824 Wh/km. The chain:
  battery-to-wheel efficiency 0.85 (assumed: lithium-titanate discharge efficiency about 0.95
  times inverter-and-motor efficiency about 0.90), a 0.60 light-move duty at the motor, and
  `calibration_speed` 100 km/h. The 0.60 here is not the electric freight duty: it represents
  a last-mile move at 100 km/h, for which 240 kW at the motor (0.60 x 400 kW) is the estimated
  average. The efficiency factor is an assumption, not a measurement; the uncorrected
  full-output chain would give 4,706 Wh/km and a range of 17 km.
- `range[battery] = 80,000 Wh / 2,824 Wh/km = 28.3` -> 28 km. `range[diesel] = 3,200,000 mL /
  1,035 mL/km = 3,091.8` -> 3,092 km. `range[electric] = 0`.
- Battery `speed` and `calibration_speed` 100 km/h: the only documented battery-only running is
  "on the flat at 60mph" (97 km/h) on a light stock move
  `[LITERATURE:https://www.railmagazine.com/news/class-93s-makes-their-commercial-debut]` (9 October
  2025, ROG operations manager Robin Hicks). The 400 kW pack cannot sustain line speed with any
  load, so the battery mode is a low-speed last-mile and emergency mode; 100 km/h is the nearest
  round speed at or above the documented running speed. `ESTIMATE`.
- gear 80 / 80 / 50: the battery mode drives through the same AC inverter and traction-motor chain
  as the line-supplied electric mode (only the energy source differs), so it takes the electric
  gear; the diesel mode takes the diesel-electric factor used by every diesel in the pakset
  (`New/trains/br-cl73.dat` `gear=80, 50`).

## Common service power and the fuel reconciliation

**Definition.** *Common service power* is the average power at the rail that the locomotive
delivers on its intended service. It is one value for a given train and speed and does not
depend on which traction mode supplies the power. *Duty factor* is the average power divided
by a mode's rated power; it changes when the rating changes, even though the service power
does not. It is a bookkeeping term used in this evidence record, not an engine field and not a
value the game displays; the engine reads only `fuel_per_km`, `calibration_speed`,
`cut_off_speed` and the mode's fuel price. *Transmission efficiency* is the fraction of
engine-shaft power delivered at the rail by the diesel-electric chain.

The engine charges each mode's own `fuel_per_km` (`vehicle_t::calc_fuel_consumption` in
`vehicle/vehicle.cc`) and cannot detect an inconsistency between the modes of one vehicle.
The pakset therefore has to make the modes represent the same service.

The 0.60 electric correction in [fuel/rail](../fuel/rail.md) is a fleet average measured on
three electric multiple units (Class 357, Class 91 with Mk4 stock, and Class 390). It is not
the duty factor of a freight locomotive whose electric rating is much larger than the diesel
engine that limits the train. For the Class 99 and Class 93 the intended duty is a train that
the diesel can move on non-electrified track; the electric mode is calibrated to that same
train, because its service power is set by the train and speed, not by the electric rating.

**Diesel-electric transmission.** The diesel fuel rate is a shaft figure: it is derived from the
brake-specific fuel consumption (BSFC) at the engine. To compare it with the electric rate at
the rail, convert the shaft power with the transmission efficiency.
The component estimate is alternator 0.96 x rectifier 0.99 x inverter 0.98 x traction motor
0.94 x gear 0.97 = 0.849, applied as 0.85. The 0.85 diesel service duty is the applied
correction of [fuel/rail](../fuel/rail.md). The five measured diesel ratios in that document
average about 1.08, whose inverse is 0.93, so 0.85 is about 9 per cent below the mean of those
five measurements; it is retained as the pakset convention so the Class 99 and Class 93 stay
comparable with every other diesel object. The transmission factor is `ESTIMATE`; the
arithmetic is shown so a measured transmission figure can replace it.

| Class | Diesel shaft kW | Service duty | Transmission | Service power at rail kW | Electric Wh/km | Diesel mL/km |
|---|---:|---:|---:|---:|---:|---:|
| BR-Class99 | 1,790 | 0.85 | 0.85 | 1,293 | 14,181 | 2,961 |
| BR-Class93 | 900 | 0.85 | 0.85 | 650 | 4,834 | 1,035 |

The former electric rates were 40,592 and 17,841 Wh/km. At the calibration speeds they
implied 3,702 and 2,400 kW at the rail, 2.9 and 3.7 times the diesel service power. At the
2026 `fuel.tab` prices (electric 24 p/kWh, diesel 165 p/litre) they made the electric mode
cost GBP 9.74 and GBP 4.28 a km against GBP 4.89 and GBP 1.71 for diesel. The corrected
values cost GBP 3.40 and GBP 1.16 a km, so electric is cheaper per kilometre, as the fuel
prices imply.

The engine's speed correction charges `fuel_per_km` at the calibration speed when the convoy
can reach it, and scales the figure up when the train is power-limited below that speed. The
base values now agree at the calibration condition. The engine still cannot represent a
heavier or faster electric-only service than the diesel-limited train; that is a service
model question, not a data defect.

### Battery mode

The Class 93 battery is a 400 kW supplement and standalone last-mile source, not the freight
service. The documented battery-only running is "on the flat at 60mph" (97 km/h) on a light
stock move. At `calibration_speed` 100 km/h the 2,824 Wh/km rate corresponds to 240 kW at the
motor (0.60 x 400 kW), which is a plausible average for that light move, and 282 kW at the
battery after the 0.85 battery-to-wheel chain. The engine also divides the electricity price
by the 0.85 round-trip efficiency (`vehicle_desc_t::get_fuel_cost_per_unit`), so the cost
includes charging losses. The full-output rate would be 4,706 Wh/km and the range 17 km; the
2,824 Wh/km and 28 km are retained as the light-move estimate. The 0.60 here is a light-move
duty, not the electric freight duty.

### Other multi-mode objects

| Object | Modes | Implied rail power, electric / diesel kW | Disposition |
|---|---|---:|---|
| BR-Class73 | electric, diesel | 635 / 323 | Retain. The 447 kW diesel is a shunting and gap engine, not the sustained power source for the electric service; the modes represent different duties. |
| BR-Class74 | electric, diesel | 1,032 / 350 | Retain, for the same reason. |
| BR-800 motor cars | electric, diesel | 542 / 505 | Retain. The two modes already imply nearly the same rail power. |
| BR-801 middle composite | electric, diesel | 542 / 405 | Retain. The 560 kW diesel is an emergency engine, not the sustained source for the 225 km/h electric service. |

The test is applied only where both modes are the sustained source for the same train. A
low-power auxiliary diesel and a high-power electric mode are allowed to represent different
services; forcing them to one power would understate the electric service.

### Electric-only classes

The global 0.60 remains a fleet average, not a per-class measurement. The measured freight
evidence does not support a uniform reduction. Network Rail's CP6 Traction Electricity
Modelled Consumption Rates List gives 52.848 kWh per electrified thousand gross tonne-miles
(kgtm) for a Class 90/0 and 40.523 for a Class 92/0
`[LITERATURE:https://www.networkrail.co.uk/wp-content/uploads/2019/03/Traction-Electricity-Modelled-Consumption-Rates-List.xlsx]`.
A gross tonne-mile is one mile travelled by one tonne of the train's total mass; the rate is
multiplied by the train's gross mass in thousands of tonnes to give kWh a mile. For a 500 t
train the Class 90 rate is 26.4 kWh a mile, which matches the pakset Class 90's 26.1 kWh a
mile; for a 780 t intermodal train it is 41.2 kWh a mile, 58 per cent above the pakset. The
Class 92 rate matches the pakset at about 1,130 t. The Rail Partners/Steer cost report
independently gives 41 kWh a mile for a Class 90/0 intermodal flow with 513 t of payload
`[LITERATURE:https://www.railpartners.co.uk/images/documents/Steer_Rail%20v%20Road%20Cost%20Analysis%20Report%20for%20Rail%20Partners_January%202025.pdf]`.
The 0.60 is therefore a compromise that fits a light Class 90 duty and a heavy Class 92
duty; it is not evidence that every high-power electric freight class is overcharged, and
for a heavy Class 90 flow it undercharges. A class-specific pass needs the intended gross
train mass for each class; the measured rates are the evidence base for that pass. Until
then the fleet average is retained and the check is recorded here.

## Dimensions and weights

| Quantity | BR-Class99 | BR-Class93 |
|---|---|---|
| Length over buffers | `UNAVAILABLE` (see below) | 20,500 mm `[LITERATURE:https://stadlerrail.com/api/docs/x/1ab17d5502/tri-mode-class93-rog-en.pdf]` |
| Width | `UNAVAILABLE` | `UNAVAILABLE` |
| Height | `UNAVAILABLE` | `UNAVAILABLE` |
| Weight | 113 t `[LITERATURE:https://www.railengineer.co.uk/electrified-freight-with-class-99s/]` | 86 t `[LITERATURE:https://www.railengineer.co.uk/re-engineering-rail-freight/]` |
| Axle load | 18.8 t (`DERIVED`: 113 / 6 axles) | 21.5 t (`DERIVED`: 86 / 4 axles) |
| Bogies | two three-axle (Co'Co'); primary coil springs, secondary rubber-metal `[LITERATURE:https://stadlerrail.com/api/docs/x/c52016d4e5/lc99_beacon0924_en.pdf]` | two two-axle (Bo'Bo') |
| Bogie wheelbase | `UNAVAILABLE` | `UNAVAILABLE` |
| Wheel diameter | `UNAVAILABLE` | `UNAVAILABLE` |

The Class 99 length over buffers is `UNAVAILABLE` from every primary source read (the Stadler data
sheet gives no dimensions at all; the Beacon Rail fleet page gives none). Two secondary sources
conflict: an unsourced enthusiast table gives 21,500 mm long, 2,650 mm wide, 3,860 mm high, bogie
wheelbase 3,600 mm (1,800 + 1,800) and wheel diameter 1,100 mm
`[LITERATURE:https://dieselalmanac.uk/99.html]`, while a rail dictionary gives 23 m
`[LITERATURE:https://ledicoferroviaire.mediarail.be/class-99-gbrf-en/]`. Neither is applied as
evidence. For model calibration the orchestrator should obtain the Stadler dimensional drawing
(route: request from Stadler Rail Valencia or Beacon Rail) or the ORR technical file
`BB25507000002` behind authorisation `IN UK/51/2025/0003`. If a working figure is needed before
then, 21,500 mm is the more plausible of the two (it matches UK loading-gauge main-line practice;
23 m is the length of the continental EURODUAL) and must carry `UNVERIFIED`. The `.dat` `length`
field follows the sprite calibration of the existing objects (`New/trains/br-cl66.dat`
`length=12` at about 21.4 m): 21.5 m would be `length=12`; the Class 93 at 20.5 m would be
`length=11`, matching `New/trains/br-cl88.dat` (`length=11`, the same 20.5 m platform length).

## Capital cost

**BR-Class99 — `STATED`, medium confidence.** "Costing around GBP 4.7 million each" (GBRf asset
strategy director Bob Tiller, IMechE Railway Division seminar November 2023).
`[LITERATURE:https://www.railengineer.co.uk/whole-life-cost-optimisation-main-line-passenger-and-freight/]`
(15 February 2024; page re-fetched and read 2026-12-02). Corroboration at order level: "30
dual-mode locomotives at a cost of GBP 150m" financed by Beacon Rail = GBP 5.0m each (2025).
`[LITERATURE:https://www.railjournal.com/freight/british-operator-unveils-stadler-locomotives/]`
Arithmetic: 4,700,000 / 138.45 (the `vehicle purchase` price index at 2024 = 13,845,
`New/config/prices.tab`) = GBP 33,947.27 in 1900 money; x 2,018.62 raw = **68,526,645**. The
target row's band 68,526,645-70,605,806 carries the 2025 order-value corroboration. The deflator
choice is verified against the applied Class 66: the same chain on its GBP 1.5m (1998) price
reproduces `New/trains/br-cl66.dat` `cost=47932959` exactly.

**BR-Class93 — `ESTIMATE`, low confidence.** The order-history chain, stated plainly:

1. RAIL, 19 December 2018: ten tri-mode locomotives "in a deal worth more than GBP 40 million"
   (Beacon Rail leasing). The deal was never signed.
   `[LITERATURE:https://www.railmagazine.com/news/network/rail-operations-fuels-its-ambitions-with-tri-mode-class-93s]`
2. Rail Engineer, 1 September 2020: "at a cost of around GBP 4 million per locomotive" (concept
   stage). `[LITERATURE:https://www.railengineer.co.uk/re-engineering-rail-freight/]`
3. The signed order (Stadler, 14 January 2021) publishes no value.
   `[LITERATURE:https://www.stadlerrail.com/media/pdf/2021_0114_media_release_class_93_order_en.pdf]`

The row rests on the 2020 concept figure, the only stated unit price. Arithmetic: 4,000,000 /
113.23 (the `vehicle purchase` index at 2020 = 11,323) = GBP 35,326.33 in 1900 money; x 2,018.62 =
**71,310,430** (band 64,179,387-78,441,473, the "around" range at plus or minus 10 per cent). Note
the artefact plainly: this makes the smaller Class 93 slightly more expensive in game than the
Class 99, because its price evidence predates the Class 99's by four years and the price index
rises between them. The user may re-point the row at the spec checkpoint; that would be an
adjustment by direction, not evidence.

## Maintenance and overhaul

The treatments applied are the current rail-locomotive treatments
([cost-balancing/handoff](../cost-balancing/handoff.md), "Current treatments", row "Rail
locomotives"; [maintenance-decomposition](maintenance-decomposition.md), "Rail locomotives"): the
dated ladder 215 / 306 / 800 / 2,100 / 1,045 / 520 GBP an engine-year in 1900 money at
1900 / 1950 / 1961 / 1977 / 1995 / 2020, log-linear between and flat outside; the measured electric
track 1,476 / 1,103 / 1,045 / 868 at 1950 / 1977 / 1995 / 2018; a 39 per cent heavy-works
provision for diesel and electric classes with the events scaled to the provision; a 60/40
fixed/per-kilometre split of the routine remainder; mean annual distance from the row's own duty;
and the game-kilometre conversion (historical km / 76.0917,
[time-model](../time-model.md)). Conversions to raw `.dat` units are those of
[asset-families](asset-families.md): GBP/yr x 84.109 = `fixed_cost`; GBP/km x 19,201.2 =
`runningcost`; GBP x 2,018.62 = `cost` / `initial_overhaul_cost` / `max_overhaul_cost`.

**Rung and track choice.** Each new class takes the rung of the track whose duty and regime it
shares, at its introduction year, flat outside the rung years:

- **BR-Class99: the diesel/freight track at the 2020 rung, A = 520 GBP an engine-year.** The class
  is ordered for the Class 66's intermodal freight duty (GBRf describes it as "the new Class 66"),
  so its maintenance regime is the modern freight fleet's. The 0.5 electric factor does not apply
  to a post-1995 dual-mode locomotive (the Class 88 treatment: the full modern diesel level).
  Rejected alternatives: 614.82 (the Class 88's Class 68 level, 2014) and 868 (the electric
  track). `ESTIMATE`, rung 5.
- **BR-Class93: the electric track at the 2018 measured point, A = 868 GBP an engine-year.** The
  class is a high-duty AC mixed-traffic locomotive of the Class 87-92 family (fast freight and
  passenger work), and 868 is the most recent measured contract figure for a mixed-traffic AC
  locomotive (the 2018 GBRf/Alstom contract for 12 Class 92 locomotives). Rejected alternatives:
  614.82 (the Class 88's Class 68 level; the Class 88's duty is a freight-shed duty) and 520 (the
  freight track). `ESTIMATE`, rung 5.

Arithmetic per class (P = provision, H = routine head):

| Step | BR-Class99 | BR-Class93 |
|---|---|---|
| A (ladder) | 520 | 868 |
| P = 0.39 x A | 202.80/yr | 338.52/yr |
| H = A - P | 317.20/yr | 529.48/yr |
| fixed = 0.6 x H x 84.109 | 190.32 x 84.109 = **16,008** | 317.688 x 84.109 = **26,720** |
| running = 0.4 x H / duty x 19,201.2 | 126.88 / 88,900 x 19,201.2 = **27** | 211.792 / 150,000 x 19,201.2 = **27** |
| event E = P x T x 2,018.62 | 202.80 x 18 x 2,018.62 = **7,368,770** | 338.52 x 7 x 2,018.62 = **4,783,403** |

The BR-Class93 line reproduces the applied `New/trains/br-cl92.dat` rows to rounding
(`fixed_cost=26721`, `initial_overhaul_cost=4783314`), which is the intended convergence: the
Class 93 sits on the Class 92's rung and duty treatment.

Overhaul mapping ([wear-report-rail-locomotives](../cost-balancing/wear-report-rail-locomotives.md)
section 4, "Diesel and electric, class override"): the class's own heavy event with
`overhauls_before_max_cost=1`.

- **BR-Class99**: the heavy event at the Class 66 design interval of 1,600,000 km
  (`[LITERATURE:https://www.railwaygazette.com/news/1998/04/01/ews-workhorses-will-deliver-savings/]`,
  1 April 1998) -> 21,027 game km (1,600,000 / 76.0917); the duty cross-check 18 x 88,900 /
  76.0917 = 21,030 agrees within rounding. `max_months_between_overhauls=216` (18 x 12).
  `initial_overhaul_cost = max_overhaul_cost`, so the sigmoid is inert and `overhauls_before_max_cost=1`
  (the class-override mapping) is cost-equivalent to the `=0` carried by the applied Class 66, 73,
  88 and 92 rows.
- **BR-Class93**: the heavy event at the Class 92 mixed-traffic override interval of 1,050,000 km
  (7 years at 150,000 km a year) -> 13,799 game km; `max_months_between_overhauls=84`.
- `overhaul_month_tenths=8` on both (the applied rail-locomotive treatment).
- `max_running_cost` = M x `runningcost` (the wear-ramp method,
  [wear-ramp-research](../cost-balancing/wear-ramp-research.md)): BR-Class99 takes M = 1.31 (the
  `BR-Class66` per-vehicle override at an 18-year cycle) -> 27 x 1.31 = **35**; BR-Class93 takes
  M = 1.15 (the electric-locomotive class at a 7-year cycle) -> 27 x 1.15 = **31**.
- `maintenance_interval_km=0`: the applied sentinel meaning the engine's default yearly interval
  (`New/trains/4wheel-1870s.dat` comments the value "Use default yearly interval"); no
  first-examination interval is measured for either class (the D7 exam rung is recorded as
  `UNAVAILABLE` in [wear-rail-traction-availability-research](../cost-balancing/wear-rail-traction-availability-research.md)).
- `increase_maintenance_after_years=30`: the engine's obsolescence-ramp start is
  `retire_date + 12 x increase_maintenance_after_years`
  (`descriptor/vehicle_desc.cc`), and the track default is 30 years
  (`dataobj/settings.cc`), not overridden in `New/config/simuconf.tab`; the value makes the default
  explicit. No support-decay profile is measured for either class.

## Availability

Field quantity: the share of active service time for which the vehicle is fit for revenue traffic,
excluding the scheduled works overhaul ([evidence-standards](../evidence-standards.md), field
register). Method: the interpolation rules of [evidence-standards](../evidence-standards.md)
("Interpolation, extrapolation and inheritance"), with the class table of
[wear-rail-traction-availability-research](../cost-balancing/wear-rail-traction-availability-research.md)
section 3 and the within-cycle pairs applied in
[cost-balancing/availability-flatness-classes.csv](../cost-balancing/availability-flatness-classes.csv).
Both locomotives are 2025-2026 new builds at anchor `new`; the monotonic trend rule gives a newer
class equal or better availability than its anchors unless qualitative evidence says otherwise.

**BR-Class99: class `interp:D7 Class 99`, pair 95/93 (`ESTIMATE`, method interpolated, confidence
low).** Placement rule: the class divides on maintenance regime, duty, era and technology. The
Class 99's duty is the Class 66's intermodal freight duty at 88,900 km a vehicle-year, its era is
1998-2026 onward, and its regime is the modern freight fleet's, now under a Stadler full-service
contract at Leicester. The EL4 class time budget is an express-electric budget (274,000 km a year
on the SR180 electric examination ladder) and does not describe a freight locomotive, so the class
is placed in D7 (modern heavy freight Type 5: Class 66 95/93, Class 68 94/92, Class 70 93/91 at
anchor new). The value is equal to the best D7 anchor pair (the Class 66 curve pair 95/93, fitted
to the EWS 95 per cent guarantee and the 2023 headline), at the top of the D7 range, per the
monotonic rule; the dual-mode complexity is offset by contract-managed maintenance, so no upward
adjustment is claimed. Bands 93-96 and 91-94 cover the D7 anchor range.

**BR-Class93: class `interp:EL4 Class 93`, pair 92/91 (`ESTIMATE`, method interpolated, confidence
very low).** Placement rule: the same four factors. The Class 93 is an AC-electric-priority
mixed-traffic locomotive of the Class 87-92 family (its dual-mode predecessor, the Class 88, is an
EL4 member), and its intended duty includes fast passenger and intermodal work. The value is equal
to the EL4 within-cycle pair (92/91 on the EL4 class time budget, the defect-ramp reading applied
to `BR-Class87`, `BR-Class88`, `BR-Class89`, `BR-Class90`, `BR-Class91` and `BR-Class92`); the
tri-mode battery and diesel complexity offsets the recency gain, so the pair is not moved upward.
Bands 90-93 and 89-92 cover the EL4 class value (90) and the pair sensitivity.

What would move either row: a Stadler/GBRf or Rail Operations Group availability outturn or
contract target for the class. None is published: the Stadler service contract release of 13 April
2023 states only an intention of "high availability and reliability", and the 2018 GBRf/Alstom
Class 92 contract (GBP 15m over 12 years for 12 locomotives) publishes no target. These routes are
closed as documented negatives in
[wear-electric-availability-research](../cost-balancing/wear-electric-availability-research.md)
section 2.4.

## Operating profile

- **BR-Class99: 88,900 km a vehicle-year.** The measured Class 66 freight fleet duty (the measured
  revision in [mean-annual-distance](mean-annual-distance.md); the Class 66 rebuild interval of 1.6
  million km over 18 years), applied to the Class 99 by duty identity: the class is ordered for the
  same GBRf intermodal work. For the Class 99 object the figure is `ESTIMATE`.
- **BR-Class93: 150,000 km a vehicle-year.** The rail-locomotive 1990-2026 row of
  [mean-annual-distance](mean-annual-distance.md) (`ESTIMATE`, modern main-line central duty); the
  class works mixed traffic (rolling stock movements, intermodal trials, passenger charters), between
  the freight duty and the 274,000 km express-electric reference duty of EL4.

## Crew and multiple working

- Crew: `driver[0]=1` on both objects
  ([crew-complements](../staff-wages/crew-complements.md), "Rail locomotives": diesel and electric
  locomotives take one driver).
- Multiple working: `multiple_working_type=75` on `BR-Class99` and `76` on `BR-Class93` — each
  class its own integer, per the rule that a class with no documented compatibility gets its own
  integer ([multiple-working-codes](../staff-wages/multiple-working-codes.md)); the integers 32-74
  are taken and 75 and 76 are the next free labels. The Class 93 brochure documents
  multiple-unit operation with another locomotive (master cab control), so same-class working is
  documented. Class 99 compatibility with GBRf Class 66 locomotives is claimed by forum
  practitioners (the class is fitted with AAR multiple working through a translator box; its native
  control is the European train-wire bus shared with Classes 68, 88 and 93)
  `[FORUM:https://www.railforums.co.uk/threads/could-class-99-locomotives-be-modified-for-multiple-working-with-previous-classes-of-diesel-locomotive.291335/]`
  (25 August 2025), but no GBRf or Stadler source read documents compatibility, so the claim is
  not applied. If the user accepts the forum evidence, `BR-Class99` could take the AAR integer 17
  (the classes 59, 66, 67, 68 008-015, 69, 70 and 73/9) and `BR-Class93` could share the Class 88's
  integer 68.

## Intro dates

- **BR-Class99: intro 2026-07.** The first revenue-earning working ran on 28 July 2026, a container
  train from London Gateway to Hams Hall
  `[LITERATURE:https://www.railbusinessuk.com/gb-railfreight/2026/07/29/gb-railfreights-class-99-electro-diesel-locos-begin-entering-commercial-service/]`
  (29 July 2026), corroborated by
  `[LITERATURE:https://www.railvolution.net/news/gbrf-s-class-99-enters-commercial-service]`
  (31 July 2026).
- **BR-Class93: intro 2025-10.** The first revenue-earning working ran on 9 October 2025 (93002 and
  93006 at each end of a pair of Class 175 diesel multiple units from Ely Papworth Sidings to
  Wolverton, for Angel Trains)
  `[LITERATURE:https://www.railmagazine.com/news/class-93s-makes-their-commercial-debut]`
  (9 October 2025).

## Replenishment

- `replenishment_seconds=1500` on both objects: the diesel-locomotive refuelling dwell convention
  of [wear-report-replenishment](../cost-balancing/wear-report-replenishment.md) section 5 (a
  3,000-4,500 l locomotive tank at a depot pump), the value carried by the applied
  `New/trains/br-cl66.dat`.
- The Class 93 battery recharge rate is `UNAVAILABLE`. The engine recharges the battery-mode
  counter on electrified track at the standard replenishment rate
  (`ai/temp/engine-note-trimode-counters.md`), so no separate recharge dwell is written. Route to
  evidence: Rail Operations Group or Stadler charging-rate data for the two 40 kWh lithium-titanate
  packs.

## Intended `.dat` physical-spec lines

Written in the engine's mode order (see
`ai/temp/engine-note-trimode-counters.md`); the balancing fields come from
[cost-balancing/class93-class99-targets](../cost-balancing/class93-class99-targets.csv).

`New/trains/br-cl99.dat`:

```
obj=vehicle
name=BR-Class99
engine_type=electric, diesel
speed=120, 120
gear=80, 50
power=6170, 1790
fuel_per_km=14181, 2961
calibration_speed=120, 120
cut_off_speed=0
tractive_effort=500, 500
range=0, 1013
replenishment_seconds=1500
length=12        # 21.5 m working value; see the dimensions section
weight=113
axles=6
driver[0]=1
multiple_working_type=75
```

`New/trains/br-cl93.dat`:

```
obj=vehicle
name=BR-Class93
engine_type=electric, battery, diesel
speed=177, 100, 177
gear=80, 80, 50
power=4000, 400, 900
fuel_per_km=4834, 2824, 1035
calibration_speed=177, 100, 177
cut_off_speed=0
tractive_effort=290, 290, 290
range=0, 28, 3092
replenishment_seconds=1500
length=11        # 20,500 mm over buffers
weight=86
axles=4
driver[0]=1
multiple_working_type=76
```

**Per-mode field naming in the target CSV.** The multi-traction descriptor carries one value per
mode on `power`, `tractive_effort`, `gear`, `speed`, `range`, `fuel_per_km` and
`calibration_speed`, while the target-row schema of
[evidence-standards](../evidence-standards.md) carries one field per row. The rows therefore name
the mode in the field — `range[battery]`, `range[diesel]`, `fuel_per_km[electric]` and so on — and
the `.dat` pass assembles the per-mode list lines in mode order. A field name with a bracketed mode
suffix is outside the evidence-standards field register and the validator reports it as a warning;
the report and the row both name the register field it instantiates (`range`, `fuel_per_km`).

## Gaps and what would move each value

| Gap | Status | What would move it |
|---|---|---|
| Class 99 length over buffers, width, height, bogie wheelbase, wheel diameter | `UNAVAILABLE`; two conflicting secondary figures (21,500 mm vs 23 m length) | The Stadler dimensional drawing (request from Stadler Rail Valencia or Beacon Rail), or ORR technical file `BB25507000002` (authorisation `IN UK/51/2025/0003`) |
| Class 93 width, height, bogie wheelbase, wheel diameter | `UNAVAILABLE` | The Stadler brochure dimensional drawing (`LC93_ROL0424en` states length only) |
| Class 99 full-service contract value (30 locomotives, 16 years, from 2023) | `UNAVAILABLE`; no value published and no TED/OJEU notice found (a private procurement) | A direct request to Beacon Rail or GB Railfreight, or the contract provisions in the Companies House accounts of the Beacon Rail and GBRf entities |
| Availability targets or outturns for either class (and for the Class 92 and Class 88 comparison contracts) | `UNAVAILABLE`; only qualitative statements ("high availability and reliability") | The Stadler/GBRf service contract schedules; FOI where a public body (Network Rail, Serco Caledonian Sleeper) is a party; ORR performance data |
| Class 93 battery recharge rate | `UNAVAILABLE` | Rail Operations Group or Stadler charging data for the two 40 kWh lithium-titanate packs |
| Class 93 signed order price (2021 contract) | `UNAVAILABLE`; the row rests on the 2020 concept figure of about GBP 4m each | Stadler or Rail Operations Group disclosure of the signed price; the 2021 contract in a company filing |
| Class 99 diesel power at rail (1,600 kW pre-production estimate vs 1,790 kW shaft rating) | The shaft rating is applied per [fuel/rail](../fuel/rail.md); the 0.85 transmission conversion gives 1,293 kW at the common service power | A measured diesel-mode power test and a measured transmission efficiency |
| Battery-mode service speed and consumption | `ESTIMATE` (100 km/h from one documented 60 mph battery-only run; the 0.85 battery-to-wheel chain and the 0.60 light-move duty are assumptions) | A measured battery-only run with energy data from Rail Operations Group or Stadler |
| Multiple-working compatibility of the Class 99 with Class 66 and other AAR-fitted classes | Forum claim only | A GBRf or Stadler statement of fitted multiple-working systems; a driver's notice |

One date correction carried into this report: the DB Cargo UK trial of Class 93 No. 93006 on the
Seaforth-Mossend intermodal ran on **10 February 2026**, not 10 March 2026 as an earlier session
note recorded (`[LITERATURE:https://www.railmagazine.com/news/db-cargo-uk-trials-class-93-on-intermodal-service]`,
12 February 2026; the working is also reported as the second intermodal trial, after a Freightliner
Daventry-Mossend working in November 2025).

## Open questions

- Should the `BR-Class93` capital row be re-pointed at the Class 99 price evidence? The concept
  figure's 2020 date makes the smaller locomotive the more expensive in game.
- Should the Class 99 take the AAR multiple-working integer 17 on the strength of the forum
  evidence, or keep its own integer until a GBRf or Stadler statement is obtained?
- Does the engine's `calibration_speed` design rule (one value at the vehicle's maximum speed)
  need a per-mode variant for the Class 93's battery mode, whose maximum speed is a modelling
  choice? The rows follow the per-mode reading recorded in
  `ai/temp/engine-note-trimode-counters.md`.
- Should the 0.85 diesel-electric transmission efficiency be replaced with a measured figure?
  It would move both corrected electric rates; the component estimate is recorded in the
  common-service-power section.
- Should the electric-only fleet take class-specific duties from the Network Rail CP6 rates?
  The Class 90 heavy-intermodal check suggests the 0.60 is low for that duty and about right for
  a 500 t passenger duty; the Class 92 matches a heavy freight load. A class-specific pass needs
  the intended gross train mass for each class.
