---
status: draft
verified: New working tree @ 75ff24008 plus the uncommitted Class 93 and Class 99 objects;
  engine ex-15 @ e11022f203 plus working tree, 2026-12-02
---
# Fuel consumption: diesel and electric rail

**Covers**: the `fuel_per_km` and `calibration_speed` values of every rail-guided vehicle that is not
steam — locomotives, multiple units and their motor cars, trams, London Underground stock, narrow-gauge
diesel and the maglev. Engine semantics and the unit convention: [fuel-consumption](../fuel-consumption.md).
Steam locomotives are in [steam](steam.md).

`fuel_per_km` is millilitres of diesel per kilometre for `diesel`, `petrol` and `bio`; watt-hours per
kilometre drawn from the line for `electric`, and from the tank or battery for `battery`,
`fuel_cell` and `hydrogene`. `calibration_speed` is the vehicle's own maximum speed. Trailer cars and
unpowered vehicles carry no figure.

## Method

Every figure is derived from the object's own `power` and top speed:

- **Diesel, petrol and bio**: `fuel per km = power × brake-specific fuel consumption ÷ 835 g/L ÷ speed`.
  Brake-specific consumption is 228 g/kWh for the EE 12CSVT, substantiated by a Sulzer 12LDA28 type
  test, 210 g/kWh from a 1987 British Rail engine survey and 195 g/kWh for the Mirrlees MB275; the
  remaining ratings are estimates between 200 and 235 g/kWh. `[LITERATURE:Modern Railways, 2019]`
- **Electric**: `watt-hours per km = power × 1000 ÷ line-to-rail efficiency ÷ speed`. The efficiency
  of 0.76 is measured for the Class 390, whose traction equipment draws 6.7 MW at the overhead line
  for 5.1 MW at the rail; `[LITERATURE:RSSB T618]` every other efficiency in the sequence is an
  estimate.
- **Hydrogen maglev**: the same as electric, from the fuel-cell power.

That model produces the **full-output** rate at line speed. The engine charges `fuel_per_km` per
kilometre at part load, so the figure has to be the average over a journey, not the full-output rate.
Measured fleet consumption from RSSB T618 supplies the correction:

| unit | computed at full output | measured | computed ÷ measured |
|---|---:|---:|---:|
| Class 170, 3-car | 1,414 mL/km | 1,362 | 1.04 |
| HST, 2+8 | 4,320 mL/km | 4,210 | 1.03 |
| Class 222, 9-car | 4,024 mL/km | 4,684 | 0.86 |
| Class 180, 5-car | 3,353 mL/km | 2,626 | 1.28 |
| Class 220, 4-car | 2,683 mL/km | 2,256 | 1.19 |
| Class 357, 4-car | 14,205 Wh/km | 9,440 | 1.50 |
| Class 91 + Mk4 | 27,485 Wh/km | 16,610 | 1.65 |
| Class 390, 9-car | 29,982 Wh/km | 16,650 in service | 1.80 |

Diesel therefore needs little correction and electric a large one: a diesel unit's engines work near
rated output at line speed, while an electric unit's installed power is used only while accelerating.
The applied correction is **0.85 for diesel, petrol and bio**, and **0.60 for electric traction on
`waytype=track`**. Trams are left uncorrected, because their installed power is matched to a
stop-start duty: the one measured tramcar, the Blackpool Centenary, computes at 1,430 Wh/km against
1,500 measured, and applying 0.60 to it would understate by 43 per cent.

That tram comparison is like-for-like only for the flat part of the charge. The engine also
charges its full-power branch while the tram accelerates, so at the tram's own 0.5 km stop spacing
the total is 3,013 Wh/km, twice the measured rate. The 1.00 tram duty is therefore a two-fold
overcharge, recorded as A12 in [consistency-anomalies](../consistency-anomalies.md) and awaiting a
decision. The 0.60 and 0.85 factors were fitted the same way, but since their samples are
mostly long-distance services, the uncounted full-power term is small for them.
[rail-class-audit](rail-class-audit.md) section 4 measures both effects and gives the refit
formula.

Three different quantities have been in play under the one field name:

- the **rated-output rate** at the calibration speed, which is how the derivation defines it and
  how the engine's full-power branch uses `base x calibration_speed`;
- the **ordinary running rate** at the calibration speed, which is what the engine's part-load
  branch charges at cruise and therefore what the engine reads the field as;
- the **service average**, which includes acceleration and gradients, and which the 0.60, 0.85 and
  1.00 factors actually fit.

The applied figures are service averages. The field-quantity test of
[evidence-standards](../evidence-standards.md) fails because they do not measure either quantity
the engine uses. The refit in [rail-class-audit](rail-class-audit.md) restores a charge that
matches measurement, but the resulting value is a calibrated parameter, not a physical rate; see
A1 in [consistency-anomalies](../consistency-anomalies.md).

Two independent checks from the Simutrans forum agree with the diesel figures before correction: a
102 hp Gardner railcar returning 12 mpg at 45 mph is 235 mL/km against 272 computed, and the
late-1950s railbuses at 9 mpg are 314 mL/km against 326.
`[FORUM:https://forum.simutrans.com/index.php?topic=6521.35]`
`[FORUM:https://forum.simutrans.com/index.php?topic=6521.280]`

A measured Class 66/5 rate of 7.6 litres a mile (4,722 mL/km) on an intermodal flow sits within
3 per cent of the full-output Class 66 figure of 4,879 mL/km at 120 km/h
`[LITERATURE:https://www.railpartners.co.uk/images/documents/Steer_Rail%20v%20Road%20Cost%20Analysis%20Report%20for%20Rail%20Partners_January%202025.pdf]`.

### Multi-mode vehicles

The 0.60 and 0.85 corrections are traction-type fleet averages. A duty factor is the average
power over a journey divided by a mode's rated power. It is a derivation term used in this
document, not an engine field and not a value the game displays; the engine reads only
`fuel_per_km`, `calibration_speed`, `cut_off_speed` and the mode's fuel price. A vehicle with
more than one traction mode can have modes whose rated powers differ by a large factor, and the
engine charges each mode its own `fuel_per_km`; it cannot make the modes agree. Where the modes serve the same train at the
same speed, the invariant is the average power at the rail, not the duty factor of each rating.
The comparison is therefore like-for-like at the rail: rail power against rail power, or rail
energy per kilometre against rail energy per kilometre. Duty factors can only be compared
between modes with the same rated power. If the diesel engine is the sustained power source,
its service power is the anchor:

    P_rail [kW] = P_diesel_shaft [kW] x diesel duty x transmission efficiency
    electric fuel_per_km [Wh/km] = P_rail [kW] x 1000 / line-to-rail efficiency / calibration_speed [km/h]

The 0.85 transmission efficiency is an estimate from the diesel-electric chain: alternator 0.96
x rectifier 0.99 x inverter 0.98 x traction motor 0.94 x gear 0.97 = 0.849. `[ESTIMATE]` The
0.85 diesel duty is the applied correction above. The Class 99 applies the rule to a 1,790 kW
diesel engine and gives 14,181 Wh/km; the Class 93 applies it to a 900 kW engine and gives
4,834 Wh/km.
The full derivation is in
[class93-class99-evidence](../vehicle-cost/class93-class99-evidence.md#common-service-power-and-the-fuel-reconciliation).

The rule applies only where both modes are the sustained source for the same service. A
low-power auxiliary diesel (Classes 73, 74 and 801) or a pair of modes with nearly equal ratings
(Class 800) keeps its own service calibration; forcing such a pair to one power would understate
the electric service.

### Electric-only classes

The 0.60 is not a per-class calibration for every electric locomotive. Network Rail's CP6
Traction Electricity Modelled Consumption Rates List gives 52.848 kWh per electrified thousand
gross tonne-miles (kgtm) for a Class 90/0 and 40.523 for a Class 92/0
`[LITERATURE:https://www.networkrail.co.uk/wp-content/uploads/2019/03/Traction-Electricity-Modelled-Consumption-Rates-List.xlsx]`.
A gross tonne-mile is one mile travelled by one tonne of the train's total mass; the rate is
multiplied by the train's gross mass in thousands of tonnes to give kWh a mile. Those rates
match the pakset Class 90 at about 500 t and the Class 92 at about 1,130 t. The
Rail Partners/Steer cost report independently gives 41 kWh a mile for a Class 90/0 intermodal
flow with 513 t of payload
`[LITERATURE:https://www.railpartners.co.uk/images/documents/Steer_Rail%20v%20Road%20Cost%20Analysis%20Report%20for%20Rail%20Partners_January%202025.pdf]`,
which is 58 per cent above the pakset Class 90 figure for that load. The 0.60 is therefore a
compromise, not evidence that high-power electric freight classes are overcharged. A
class-specific pass needs the intended gross train mass for each class; the measured rates are
the evidence base for that pass.

The full per-object derivation, one row per traction rating: [rail-derivation](rail-derivation.md).

## Result

Applied figures: Class 47 2,916 mL/km at 153 km/h, Class 55 (Deltic) 3,568 mL/km at 160 km/h, Class
91 16,069 Wh/km at 225 km/h, Class 390 3,000 Wh/km per motor car at 225 km/h, Class 88 19,737
Wh/km at 160 km/h, Blackpool Centenary
tram 1,429 Wh/km at 70 km/h. The bi-mode Class 99 and tri-mode Class 93 carry 14,181 and
4,834 Wh/km in electric mode, anchored to their diesel service power; their diesel modes carry
2,961 and 1,035 mL/km. The Class 374 power cars carry 4,934 Wh/km at 320 km/h.

The fleet check in [rail-class-audit](rail-class-audit.md) covers all 587 fuelled non-steam
objects. Every one carries one of the two factors (or 1.00 on trams) and resolves, with that
factor held fixed, to an efficiency in {0.76, 0.78, 0.80, 0.85, 0.88} or a brake-specific
consumption in {195, 200, 205, 210, 215, 228, 230, 235} g/kWh. An object whose `power` and
`fuel_per_km` came from different ratings fails that check; the Class 88 and the Class 374 power
cars did, and were corrected on 2026-12-03.

595 objects carry a figure; 1,476 are zero. Of the zero objects, 1,170 declare no `engine_type` at
all — carriages, wagons and trailer cars — and 291 declare an engine but have `power=0`, which is how
this pakset marks a non-motorised car of a multiple unit. The remaining 15 are horse-drawn.

## Gaps and doubts

- **Calibration status: the 0.60 and 0.85 are type averages, not class values.** They are central
  estimates from a small measured sample. The diesel sample spans 0.86-1.28 and the electric
  sample 1.50-1.80 in computed/measured ratio; the applied values are the chosen corrections, not
  per-class measurements. The factors were also fitted against the flat charge alone, so the
  engine's full-power branch is uncounted: [rail-class-audit](rail-class-audit.md) measures the
  same Class 170 at 2.04 times its measured rate on a 3 km stop spacing and 0.96 on 80 km. A
  class-specific refit is the next step, and section 4 of that document gives the formula. The
  Class 99 and Class 93 correction is a class-specific exception at one condition.
- **Hydrogen is not priced.** `fuel[hydrogene]` is commented out in `config/fuel.tab`, so the 22
  maglev objects will be charged nothing whatever figure they carry. Either uncomment the series or
  accept that hydrogen maglev is free to run.
- **Power figures that are wrong** were left alone and flagged: the Class 357 and the London
  Underground 1995 and 2009 stocks are overstated, and the Sheffield Supertram middle car carries
  554 kW where its siblings have far less, which makes the articulated tram figure three times the
  measured value. These are performance fields, not fuel fields, and a change to them is a change
  to acceleration.
- **Diesel locomotive consumption** has one measured benchmark: the Rail Partners/Steer cost
  report gives 7.6 litres a mile (4.72 L/km) for a Class 66/5, against the pakset Class 66's
  4.15 L/km (12 per cent lower)
  `[LITERATURE:https://www.railpartners.co.uk/images/documents/Steer_Rail%20v%20Road%20Cost%20Analysis%20Report%20for%20Rail%20Partners_January%202025.pdf]`.
  The rest of the diesel fleet still rests on the parameter chain.
- No measured energy data exists for electric stock before 1990.
- The 0.60 and 0.85 corrections are the largest uncertainty in this sector. They are single numbers
  standing for a duty cycle that differs between a metro and an express. The 0.60 is a fleet
  average, not a per-class calibration; it is retained for electric-only classes, while a
  multi-mode locomotive whose diesel is the sustained source is anchored to the diesel service
  power. A class-specific electric pass needs the intended gross train mass for each class.

## Open questions

- Should a hydrogen price be added to `config/fuel.tab`? The series is present but commented out, and
  it copies the electricity series, which is the wrong basis for hydrogen bought as a fuel.
- Should the electric correction be varied by class rather than by traction type? The measured
  ratios range from 0.91 to 1.80, and the measured freight rates range from a match at 500 t to a
  large undercharge at 1,130 t for the Class 90. [rail-class-audit](rail-class-audit.md) gives the
  refit formula and the class-table inputs; the answer is a per-class pass, not a new fleet
  factor. The open part is which stop pattern a class that works several services should be
  fitted to.
