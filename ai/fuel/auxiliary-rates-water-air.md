---
status: draft
verified: New working tree, 2026-12-14 (hovercraft traction types); engine note
  simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md and the
  New/ working tree, 2026-12-04; the applied state re-audited against the working tree on
  2026-12-06 by ai/temp/audit_aux_regen.py (353 of 353 target rows present in the `.dat`
  files, 0 value mismatches)
---
# Auxiliary fuel rates: water and air

**Covers**: the `aux_fuel_per_hour` value of the 123 fuelled water objects in `New/boats/`,
`New/boats/boats192/` and `New/boats/boats224/`, and of the 230 aircraft and airship objects in
`New/air/`, `New/air/air192/` and `New/air/air256/`. One row per object is in
[auxiliary-rates-water-air.csv](auxiliary-rates-water-air.csv).

**Status**: applied. The 353 target rows were written to the `.dat` files on 2026-12-05
(uncommitted working tree) and re-audited on 2026-12-06: every water and air object listed here
carries the value below in the file, with no mismatch.

## 1. The field quantity

`aux_fuel_per_hour` is the fuel or energy drawn per hour by everything except propulsion: boiler
standby, auxiliary engines, lighting, heating, ventilation, catering and the parked auxiliary power
unit. The non-propulsion electrical and thermal load of a vessel or aircraft is called the **hotel
load** throughout this note. The field is defined in the register of
[evidence-standards](../evidence-standards.md) and the engine charge is specified in
`fuel-consumption-model.md` section 7.

Three properties of the engine fix what the value represents.

1. **The default is zero.** A mode with no `aux_fuel_per_hour` burns no auxiliary. There is no
   derived passenger, steam, water or hotel default in the engine.
2. **The charge is per vehicle and per hour of active service.** `vehicle_t::charge_standing_aux`
   is called for every vehicle in an active service state. Loading, waiting and replenishing are
   included; `INITIAL`, `EDIT_SCHEDULE`, `LAYOVER`, `MAINTENANCE` and `OVERHAUL` are excluded.
3. **The unit is the mode's own fuel unit.** Grammes of coal per hour for `steam`, millilitres of
   diesel or petrol per hour for the liquid fuels, and millilitres of kerosene per hour for
   `turbine` aircraft.

The value is additional to the movement charge. A water or air vehicle's `fuel_per_km` is the burn
at the reference mass `fuel_ref_weight` (the mass at which that burn holds) and at the vehicle's
`speed`, and it contains no auxiliary term; the two charges are summed. `fuel_per_km`,
`fuel_ref_weight` and the water and air laws are defined in
[consumption-recalibration](consumption-recalibration.md) and in
[water-reaudit](water-reaudit.md) and [air-reaudit](air-reaudit.md).

The engine previously split a fixed auxiliary share out of the reference burn: five per cent for a
freight hull and ten per cent for a passenger hull on water, and 0.12 of the cruise hourly burn for an
aircraft on the ground. Those defaults are gone; the values here replace them.

## 2. Water: method

### 2.1 Auxiliary power

The auxiliary power of each vessel is the default auxiliary engine power of the EEDI (Energy
Efficiency Design Index) calculation guidelines, Resolution MEPC.245(66), as reproduced in the IMO
train-the-trainer Module 2 slide "Attained EEDI: Parameters":

```
power < 10,000 kW :  PAE = 0.05 x power
power >= 10,000 kW:  PAE = 0.025 x power + 250
```

`PAE` is the auxiliary engine power in kilowatts and `power` is the vessel's installed propulsion
power in kilowatts, which is the `.dat` `power` field. `[LITERATURE: IMO Res. MEPC.245(66) 2014 EEDI Calculation Guidelines; IMO TTT Module 2 presentation, https://wwwcdn.imo.org/localresources/en/OurWork/Environment/Documents/Air%20pollution/M2%20Energy%20Efficiency%20Regulations%20-%20IMO%20TTT%20course%20presentation%20final1.pdf]`

The formula represents the normal maximum sea load: accommodation, navigation, machinery pumps and
cargo-handling systems, excluding propulsion. A vessel at berth usually draws less, except a tanker
running cargo pumps, so the single rate written here is at or above the berth load. It is a
regulatory default rather than a measurement, and it is applied to every era (section 5).

### 2.2 Conversion to the fuel unit

The auxiliary power is converted to fuel with the specific fuel consumption of the auxiliary plant.
The bands are the era bands of [water-derivation](water-derivation.md) section 1.5, moved to the
auxiliary-engine end of each band because an auxiliary generator set is less efficient than a
propulsion engine of the same date. Diesel takes 300 g/kWh for 1905-1919, 280 for 1920-1929, 250 for
1930-1949, 215 for 1950-1979, 200 for 1980-1999 and 195 for 2000 onwards, converted at 0.84 kg/L;
petrol takes 300 g/kWh converted at 0.74 kg/L. The 1980 and later diesel bands sit within the
190-217 g/kWh auxiliary band quoted in that section; the petrol figure is its 1980s-2000s
spark-ignition figure.

**Steam.** A coal-fired steamer's auxiliaries were steam-driven. The coal burnt per kilowatt-hour
of auxiliary power is

```
kg coal/kWh = (lb steam per ihp-hour x 0.4536 / 0.7457) / 8
```

where `ihp` is indicated horsepower, 1 ihp is 0.7457 kW, and 8 kg of water evaporated per kg of coal
is the trial ratio stated in the 1899 USNI note on the cruiser *Minneapolis* ("At 8 pounds of water
evaporated per pound of coal"). The steam rates are the auxiliary-engine rows of the Handbook of
Ship Calculations table: single non-condensing 30, single condensing 20, compound condensing 15,
triple-expansion condensing 12 lb steam per ihp-hour. The applied rates are 30 lb/ihp-h before 1880
(2.281 kg coal/kWh), 20 lb/ihp-h for 1880-1919 (1.521) and 15 lb/ihp-h for 1920-1950 (1.141).
`[LITERATURE: Handbook of Ship Calculations, Construction and Operation (Hughes), https://archive.org/stream/handbookofshipca00hughrich/handbookofshipca00hughrich_djvu.txt; USNI Proceedings 1899, "Professional Notes", https://www.usni.org/magazines/proceedings/1899/july/professional-notes]`

The 8 kg water per kg coal is an 1890s figure. Later boilers evaporated more water per kg of coal, so
the later rows overstate the coal in the same proportion; the 15 lb steam rate used for those rows
partly offsets that, and both effects are inside the confidence of a `DERIVED` conversion.

**Oil-fired steam coded diesel.** `BTCLordWarden` and `SRInvictaOil` are oil-fired steam plants coded
`engine_type=diesel` so that they buy the oil price series; see [water.md](water.md), section "Two
corrections made while applying the figures". A diesel generator set's specific consumption is not
the right conversion for them. They take the steam auxiliary rate of 15 lb steam/ihp-h with an
oil-fired boiler evaporating 13 kg of water per kg of oil, from the standard fuel-oil calorific value
of 40.5 MJ/kg, a boiler efficiency of 80 per cent and steam at 2.4 MJ/kg (40.5 x 0.80 / 2.4 = 13.5).
The arithmetic is

```
15 x 0.4536 / 0.7457 = 9.13 kg steam/kWh
9.13 / 13 = 0.702 kg oil/kWh
0.702 / 0.84 = 836 mL/kWh
```

### 2.3 Water classes and result

Each row is a function of that object's own installed power. A class is a conversion band for the
era's auxiliary machinery, not one number written to every member.

| class | objects | conversion | value range | grade | confidence |
|---|---:|---|---:|---|---|
| steam, pre-1880 | 29 | 2.281 kg coal/kWh | 342-680,422 g/h | DERIVED | medium |
| steam, 1880-1919 | 20 | 1.521 kg coal/kWh | 1,521-323,212 g/h | DERIVED | medium |
| steam, 1920-1950 | 3 | 1.141 kg coal/kWh | 113,187-467,810 g/h | DERIVED | medium |
| oil-fired steam | 2 | 836 mL/kWh | 342,637-457,546 mL/h | DERIVED | medium |
| diesel, 1905-1919 | 6 | 300 g/kWh | 536 mL/h | DERIVED | medium |
| diesel, 1920-1929 | 7 | 280 g/kWh | 500-3,333 mL/h | DERIVED | medium |
| diesel, 1930-1949 | 17 | 250 g/kWh | 744-11,652 mL/h | DERIVED | medium |
| diesel, 1950-1979 | 15 | 215 g/kWh | 1,024-136,615 mL/h | DERIVED | medium |
| diesel, 1980-1999 | 11 | 200 g/kWh | 3,571-464,286 mL/h | DERIVED | medium |
| diesel, 2000+ | 7 | 195 g/kWh | 11,607-243,750 mL/h | DERIVED | medium |
| diesel hovercraft (AP1-88, BHT) | 6 | 300 g/kWh | 18,122-18,243 mL/h | ESTIMATE | low |

The auxiliary rate is 2.8 to 15.1 per cent of the object's own hourly main-engine burn at its
`fuel_per_km` and `speed`. For the coal steamers the range is 4.7 to 15.1 per cent, median 9.6; for
the liquid-fuelled hulls 2.8 to 13.0 per cent.

Worked rows:

- `ClanLineSteamerBulk`, 1,870 kW, 1942: PAE = 93.5 kW; 93.5 x 1.521 kg/kWh = 142,214 g/h.
- `HSS-1500`, 68,000 kW, 1995: PAE = 0.025 x 68,000 + 250 = 1,950 kW; 1,950 x 200 / 0.84 =
  464,286 mL/h.

## 3. Air: method

### 3.1 The APU evidence

Two published sources give the fuel burnt by an aircraft auxiliary power unit at a stand.

- The EUROCONTROL Project GAES report (EEC/SEE/2006/006) Table 7, from the ALAQS airport local air
  quality emissions database, gives APU fuel rates by aircraft category: 2.1 kg/min (126 kg/h) for a
  regional jet and for a small jet, 3.3 kg/min (198 kg/h) for a medium jet and 5.8 kg/min (348 kg/h)
  for a large jet. The same table states that turboprop aircraft are not equipped with an APU.
- *Aircraft Commerce* issue 139 states APU fuel consumption of 120 kg/h for a narrowbody and
  230-300 kg/h for a widebody, for an APU supplying air conditioning and electrical power.
  `[LITERATURE: https://www.eurocontrol.int/sites/default/files/library/036_Environmental_Impact_of_Delay.pdf, Table 7; https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/General%20Articles/2021/139_MTCE_A.pdf]`

A third figure, 2 kg/min (120 kg/h) for an A320-size APU, appears in D. Scholz, "An optional APU for
passenger aircraft" (CEAS 2015), and agrees with the narrowbody value. `[LITERATURE: https://www.fzt.haw-hamburg.de/pers/Scholz/Airport2030/Airport2030_PUB_CEAS_15-09-07_Scholz.pdf]`

### 3.2 The per-object function

The class rates are four steps, so a step value would give a 12 t regional jet the same rate as a
50 t narrowbody. The value is instead a continuous function of the object's published operating empty
weight (OEW), fitted through two of the published points:

```
aux (kg/h) = 9.086 x OEW (t) ^ 0.7035
```

The anchors are the Airbus A320 at 42 t and 126 kg/h and the Boeing 747-400 at 178 t and 348 kg/h.
The exponent 0.7035 is the value that makes both anchors exact; it is a model parameter, not a
measurement. The OEW is the `.dat` `weight` field, which the 2026-12-04 restoration set to the
published OEW ([air-reaudit](air-reaudit.md) section 2.2).

The result is converted to millilitres at the kerosene density of 0.80 kg/L used throughout
[air-derivation](air-derivation.md):

```
mL/h = kg/h x 1250
```

The function's limits are stated rather than hidden. An APU is chosen by aircraft family, so the
747-8 receives 403.9 kg/h although it carries the same PW901 family APU as the 747-400 at 348.0 kg/h;
a freighter's cabin load is smaller than a passenger variant's at the same OEW, so the freighter rows
are upper bounds. At the regional end the ALAQS table gives a regional jet a narrowbody's rate, while
the function gives an ERJ-145 52 kg/h, consistent with its 35-40 kVA (kilovolt-ampere) APU.

### 3.3 Types with no auxiliary power unit

122 of the 230 objects carry no APU and take zero. The evidence differs by group.

| group | objects | basis |
|---|---:|---|
| turboprop | 49 | ALAQS Table 7 states that turboprops are not equipped with an APU; electrical power and conditioned air come from external ground equipment |
| piston | 66 | no APU is fitted to these types; ground power is external |
| airship | 6 | no APU; the engines are stopped at the mast and the hotel load is carried by batteries |
| Concorde | 1 | no APU was fitted: "No auxiliary power unit, as Concorde would visit only large airports where ground air start carts were available" (Wikipedia, *Concorde*) |

A turboprop at a stand without ground power can run one engine in hotel mode with the propeller
braked. That is a low-power ground-idle condition, not taxi, and its fuel flow is not measured in any
source found; the ATR flight plan quoted in a report by CENIPA, the Brazilian aeronautical accident
investigation centre, carries 37 kg for "the hotel" per ground stop, but the stop duration is not
stated, so no rate can be derived. The 49 turboprop rows are therefore zero, and the hotel-mode
alternative is recorded in section 7.

### 3.4 Air classes and result

| class | objects | rule | value range | grade | confidence |
|---|---:|---|---:|---|---|
| jet, OEW under 30 t | 16 | 9.086 x OEW^0.7035 | 52.2-92.3 kg/h | ESTIMATE | medium |
| jet, OEW 30-70 t | 66 | as above | 99.4-171.3 kg/h | ESTIMATE | medium |
| jet, OEW 70-150 t | 11 | as above | 246.4-286.5 kg/h | ESTIMATE | low |
| jet, OEW over 150 t | 15 | as above | 328.5-403.9 kg/h | ESTIMATE | low |
| turboprop, no APU | 49 | no APU | 0 | ESTIMATE | medium |
| piston, no APU | 66 | no APU | 0 | ESTIMATE | medium |
| airship | 6 | no APU | 0 | ESTIMATE | low |
| jet, Concorde | 1 | no APU | 0 | ESTIMATE | medium |

The A320 and 747-400 rows, which are the two anchors, carry grade `DERIVED` because their applied
value is the published figure itself; every other jet row is `ESTIMATE`.

## 4. Coverage

| group | objects | rows | nonzero | zero |
|---|---:|---:|---:|---:|
| water, steam | 52 | 52 | 52 | 0 |
| water, diesel | 65 | 65 | 65 | 0 |
| water, petrol | 6 | 6 | 6 | 0 |
| air, turbine | 158 | 158 | 108 | 50 |
| air, petrol | 71 | 71 | 0 | 71 |
| air, diesel | 1 | 1 | 0 | 1 |
| **total** | **353** | **353** | **231** | **122** |

Every fuelled water object and every aircraft and airship object has a row, so no object is uncovered.
Unpowered holds, dumb barges and sail objects have no engine and no fuel system, and have no row.

## 5. Connected values and warnings

1. **The air `fuel_per_km` still contains a taxi term.** The inversion in [air-reaudit](air-reaudit.md)
   section 3.1 solved `q x (D + K + T) = b x 1250 x D`, where `T = 0.12 x v x t_ground / 60` is the
   old ground term. When `ground_fuel_km` (engine note section 11) is written, `T` must be removed
   from `fuel_per_km`, or taxi fuel is charged twice. The rates here exclude taxi.
2. **The water `range` ignores the auxiliary burn.** `range = tank capacity / fuel_per_km` charges the
   whole tank to propulsion, so endurance falls by the auxiliary share of the total burn, 2.7 to 13.1
   per cent. `range` and `fuel_per_km` are outside this pass and are not changed.
3. **`SSGreatWestern` fails the total-fuel check once the auxiliary is added.** The documented
   crossing burnt 400 long tons of coal in 15 days 5 hours, 26.7 t/day. The derivation's main-engine
   figure is 28.8 t/day and the auxiliary adds 1.53 t/day, 30.3 t/day, 13.5 per cent above the log.
   The main figure alone is already 8 per cent above the log, so the excess is in the main
   derivation, not in the auxiliary rate. The object is not corrected here.
4. **The EEDI auxiliary power is a modern regulatory default applied to every era.** A 1927 diesel
   seiner of 200 kW receives 10 kW of auxiliary load; a vessel of that date with oil lamps and no
   generating set burned less. The 1905-1949 diesel rows and the pre-1880 steam rows are upper bounds.
5. **The diesel auxiliary specific consumption is a main-engine band.** An auxiliary generator set is
   typically 10 to 15 g/kWh worse than the propulsion engine of the same date; the bands used here
   sit at the top of each era band for that reason.
6. **The hovercraft rate uses a ship formula.** A hovercraft's electrical and hydraulic load is not
   measured in any source found. The EEDI default gives 44.7 kW for the six diesel craft, which may be
   high for auxiliaries that are engine-driven; those rows are `ESTIMATE`, low confidence. The same
   proxy applies to the three turbine hovercraft, where the auxiliary is under 3 per cent of the main
   burn.

## 6. Provenance

| item | source | read | tag |
|---|---|---|---|
| `aux_fuel_per_hour` definition, default 0, charged states | `simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md` sections 7 and 12 | 2026-12-04 | CODE |
| Installed power, intro year, OEW and object counts | `New/boats/**.dat`, `New/air/**.dat` | 2026-12-04 | CODE |
| Auxiliary power formula | IMO Res. MEPC.245(66); IMO TTT Module 2 presentation | 2026-12-04 | LITERATURE |
| Diesel and petrol specific consumption bands | [water-derivation](water-derivation.md) section 1.5 | 2026-12-04 | LITERATURE |
| Steam rate per ihp-hour | Handbook of Ship Calculations (Hughes), steam-consumption table | 2026-12-04 | LITERATURE |
| Boiler evaporation, 8 lb water per lb coal | USNI Proceedings 1899, "Professional Notes" | 2026-12-04 | LITERATURE |
| APU fuel rates by category; A320 2 kg/min | EUROCONTROL GAES report EEC/SEE/2006/006, Table 7 (ALAQS); *Aircraft Commerce* 139; Scholz, CEAS 2015 | 2026-12-04 | LITERATURE |
| Concorde has no APU | Wikipedia, *Concorde* | 2026-12-04 | LITERATURE |
| Kerosene and avgas densities | [air-derivation](air-derivation.md); [water-derivation](water-derivation.md) section 1.6 | 2026-12-04 | CODE |

## 7. Open questions

1. **Turboprop hotel mode (49 objects at zero).** Should a hotel-mode rate be written for turboprops
   that operate without ground power? The route is an operator figure for one engine at ground idle
   with the propeller brake engaged, or the ATR flight-plan allowance of 37 kg per ground stop with
   its stated duration. A measured rate would move these rows from zero to `DERIVED`.
2. **Piston cabin heaters (66 objects at zero).** The Douglas DC-6, DC-7 and Lockheed Constellation
   families carried combustion heaters burning avgas for cabin heat. No rate was found; if one is
   found it applies only to those types and only while heating is selected.
3. **Early jet APU fit and within-family scaling.** The Comet 1, Caravelle and 707-120 rows assume an
   APU; if those types relied on external ground power, their values are upper bounds. The 747-8 and
   747-400 share an APU family but receive 403.9 and 348.0 kg/h; a type-by-type APU list would settle
   both questions.
4. **Water auxiliary power before 1950.** The EEDI default is a modern value. Lloyd's Register or
   builder's trials would give the dynamo and auxiliary engine sizes of the early steamers and motor
   ships, which would replace the power-based default with a measured auxiliary load.
5. **Passenger-ship hotel load.** Catering and ventilation are not separately represented. The EEDI
   guidelines give a cruise-ship approximation, `PAE = 0.1193 x GT + 1814.4` with GT in gross tonnage,
   13,700 kW for a 100,000 GT ship; no pakset object is a cruise ship, so it is not used, but a large
   ferry may warrant a passenger adder.
6. **The `SSGreatWestern` check and the hovercraft proxy** (section 5 items 3 and 6) need a correction
   to the main-engine specific consumption and a measured electrical load respectively, not a change
   to the auxiliary rate.
