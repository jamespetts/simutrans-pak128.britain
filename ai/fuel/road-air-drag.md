---
status: draft
verified: New working tree @ 2e423538d plus the 2026-12-03 fuel pass; engine ex-15 @ 95dcd9caa5 plus the 2026-12-04 corrections; derived and applied 2026-12-04
---
# Air drag for the road fuel charge

**Covers**: every one of the 703 road vehicle objects in `New/bus/`, the `air_resistance` value each
carries, and the arithmetic that produces it. The values are in
[road-air-drag.csv](road-air-drag.csv) and were applied on 2026-12-04.

The field is described in the engine note
`simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md` sections 4.2 and 5. The charge it
feeds is the work-based charge specified in [consumption-recalibration](consumption-recalibration.md)
section 4. The rolling-resistance values it is paired with are those applied by
[pass-2026-12-03](pass-2026-12-03.md) section 1.1.

## 1. What the field is

`air_resistance` is a per-vehicle pak key. Both the movement code and the fuel charge read it: it
sets the resistance used for acceleration, gradient speed and braking distance, and it is the drag
coefficient in the fuel force. It holds an integer in **hundredths of a newton per metre per second
squared**. The engine multiplies it by `0.01` and uses the result as the coefficient `cf` of a
quadratic speed term:

```
F_land = 9.81 * sum(rolling_resistance_k * m_k) + cf * v * v
```

with `m_k` in kilogrammes and `v` in metres per second.

**Only the leading vehicle's value is read.** `convoy_t::update_adverse_summary` and
`adverse_summary_t::add_vehicle` in `convoy.cc` set `cf` from the front vehicle and ignore every
trailing vehicle. This derivation was written for a design in which the charge summed
`cf_lead + sum(cf_trailing)`, and the values for a tractor and its semi-trailer are a split of the
combination's drag on that assumption. Under the engine as it now stands the semi-trailer's 61 is
read by nothing, so a 40-tonne combination is charged 2.59 rather than the physical 3.20. Section
5.5 states the requirement: `adverse_summary_t::add_vehicle` must accumulate the leading value and
every trailing value for the split to work. Rail has the same requirement, for the same reason.

### 1.1 The physical quantity

The coefficient is the standard drag-area form:

```
cf = 0.5 * rho * Cd * A        [N / (m/s)^2]
```

with `rho = 1.225 kg/m3`, `Cd` the dimensionless drag coefficient and `A` the frontal area in square
metres. The product `Cd * A` (written `CdA` below) has the unit m2 and is called the **drag area**.
Substituting `rho`:

```
cf = 0.6125 * CdA
stored value = round(cf * 100) = round(61.25 * CdA)
```

So a stored value of `320` means `cf = 3.20 N/(m/s)^2`, which is `CdA = 5.22 m2`.

### 1.2 What the value is not

It is not the measured fuel consumption of the vehicle, and it is not a balancing dial. It is a
geometric and aerodynamic property, and every value below is traceable to a drag coefficient and a
frontal area.

For a trailing vehicle the value is the **increment** that vehicle adds behind the leading one, not
its standalone drag: that is why the semi-trailer carries 61 (1.00 m2) rather than a whole lorry's
6 to 7 m2. The leading object carries its own full drag.

## 2. Method

1. **Classify each object by body type and era.** The class is taken from the object's own `.dat`:
   `is_tall` separates a double-deck body from a single-deck one; `freight=Passagiere` separates a
   passenger body from a goods body; `weight` (tare, tonnes) separates a car-derived van from a panel
   van and a light lorry from a heavy one; `length` separates a short from a long variant; and
   `intro_year` sets the era band, which controls `Cd`. The model name confirms the class where the
   fields are ambiguous (for example a coach whose `Name=` does not contain the word "coach").
2. **Assign `Cd` and `A` for the class.** `A` is the product of a stated body width and height, not a
   number chosen to fit a fuel figure. `Cd` is taken from the published range for the body shape in
   that era.
3. **Convert to the stored integer** with `round(61.25 * Cd * A)`, and record the arithmetic.
4. **Grade the row.** `DERIVED` where both `Cd` and `A` come from a published measurement for the
   class; `ESTIMATE` where the body has no published drag measurement and the class values are
   engineering values for the shape.
5. **Check the class values against the six measured road figures** in section 4.

Frontal area is width times height. It does not change with vehicle length, so two lengths of the
same body and era carry the same value; length is used to place the object in the right class, and
for trailers, where the length changes the incremental drag behind the towing vehicle.

The `length` field is in car units of 1/16 of a tile: `VEHICLE_STEPS_PER_CARUNIT` is
`VEHICLE_STEPS_PER_TILE / CARUNITS_PER_TILE`, that is 256/16. That unit is the game's space
allocation in a consist, not a physical dimension, so `length` was used only to rank an object
against its own variants (short against long wheelbase, 11 m against 13 m trailer) and to separate a
car-derived van from a light lorry. No frontal area was computed from it.

## 3. The class table

`bodies` is the number of objects in `New/bus/` that take the row. `CdA` is `Cd x A`; `value` is
`round(61.25 x CdA)`. The source keys are expanded in section 7.

| class | bodies | Cd | A m2 | CdA m2 | value | grade | source |
|---|---:|---:|---:|---:|---:|---|---|
| bicycle with rider and mail | 1 | 0.90 | 0.55 | 0.50 | 30 | ESTIMATE | brief |
| car or taxi | 2 | 0.60 | 2.20 | 1.32 | 81 | ESTIMATE | SAE |
| car-derived van, pre-1970 | 9 | 0.55 | 2.40 | 1.32 | 81 | ESTIMATE | SAE |
| car-derived van, 1970 or later | 12 | 0.38 | 2.70 | 1.03 | 63 | DERIVED | SAE |
| panel van, pre-1970 | 12 | 0.48 | 4.20 | 2.02 | 123 | ESTIMATE | SAE |
| panel van, 1970 or later | 9 | 0.42 | 4.50 | 1.89 | 116 | DERIVED | SAE |
| van or light lorry, 1900-1929 | 21 | 0.80 | 4.00 | 3.20 | 196 | ESTIMATE | UNT |
| box van, 7-8 m | 6 | 0.55 | 5.40 | 2.97 | 182 | DERIVED | SAE |
| minibus | 2 | 0.50 | 4.80 | 2.40 | 147 | ESTIMATE | SAE |
| single-deck bus, pre-1930 | 36 | 0.80 | 5.60 | 4.48 | 274 | ESTIMATE | UNT |
| single-deck bus, 1930-1969 | 53 | 0.68 | 7.40 | 5.03 | 308 | ESTIMATE | SAE |
| single-deck bus, 1970 or later | 49 | 0.62 | 7.70 | 4.77 | 292 | DERIVED | SAE |
| double-deck bus, pre-1930 | 25 | 0.85 | 8.20 | 6.97 | 427 | ESTIMATE | UNT |
| double-deck bus, 1930-1979 | 52 | 0.70 | 10.60 | 7.42 | 454 | ESTIMATE | SAE |
| double-deck bus, 1980 or later | 18 | 0.64 | 11.10 | 7.10 | 435 | ESTIMATE | SAE |
| single-deck trolleybus | 23 | 0.68 | 7.50 | 5.10 | 312 | ESTIMATE | SAE |
| double-deck trolleybus | 41 | 0.68 | 10.80 | 7.34 | 450 | ESTIMATE | SAE |
| articulated bus, front section | 2 | 0.62 | 7.90 | 4.90 | 300 | ESTIMATE | SAE |
| articulated bus, rear-section increment | 2 | 1.00 | 1.00 | 1.00 | 61 | ESTIMATE | brief |
| coach, pre-1970 | 20 | 0.60 | 8.40 | 5.04 | 309 | ESTIMATE | NRC |
| coach, 1970 or later | 4 | 0.55 | 9.20 | 5.06 | 310 | DERIVED | NRC |
| rigid lorry, pre-1930 | 7 | 0.80 | 6.40 | 5.12 | 314 | ESTIMATE | UNT |
| rigid lorry, under 8 t | 40 | 0.65 | 7.50 | 4.88 | 299 | ESTIMATE | SAE |
| rigid lorry, 8-15 t | 13 | 0.53 | 9.40 | 4.98 | 305 | DERIVED | ICCT |
| rigid lorry, 15 t and over | 7 | 0.60 | 9.80 | 5.88 | 360 | ESTIMATE | ICCT |
| articulated tractor unit, 1920-1949 | 2 | 0.70 | 7.00 | 4.90 | 300 | ESTIMATE | UNT |
| articulated tractor unit, 1950-1969 | 3 | 0.60 | 8.60 | 5.16 | 316 | ESTIMATE | COST |
| articulated tractor unit, 1970 or later | 10 | 0.44 | 9.60 | 4.22 | 259 | DERIVED | ICCT |
| mechanical-horse tractor unit | 3 | 0.80 | 3.40 | 2.72 | 167 | ESTIMATE | brief |
| semi-trailer increment, 1920s | 7 | 1.50 | 1.00 | 1.50 | 92 | ESTIMATE | brief |
| semi-trailer increment, 1930s | 7 | 1.40 | 1.00 | 1.40 | 86 | ESTIMATE | brief |
| semi-trailer increment, 1950-1969 | 14 | 1.30 | 1.00 | 1.30 | 80 | ESTIMATE | COST |
| semi-trailer increment, 11-12 m, 1967 or later | 12 | 1.00 | 1.00 | 1.00 | 61 | DERIVED | ICCT |
| semi-trailer increment, 13-14 m, 1967 or later | 4 | 1.15 | 1.00 | 1.15 | 70 | DERIVED | ICCT |
| drawbar trailer increment, pre-1930 | 5 | 1.60 | 1.00 | 1.60 | 98 | ESTIMATE | brief |
| drawbar trailer increment, 5 t | 5 | 1.90 | 1.00 | 1.90 | 116 | ESTIMATE | brief |
| drawbar trailer increment, 1857 | 6 | 1.40 | 1.00 | 1.40 | 86 | ESTIMATE | brief |
| mechanical-horse trailer increment | 5 | 1.10 | 1.00 | 1.10 | 67 | ESTIMATE | brief |
| steam van, 1896 | 3 | 0.90 | 3.90 | 3.51 | 215 | ESTIMATE | UNT |
| steam wagon, 1896-1918 | 47 | 0.90 | 5.00 | 4.50 | 276 | ESTIMATE | UNT |
| steam wagon, 1919-1939 | 54 | 0.85 | 6.20 | 5.27 | 323 | ESTIMATE | UNT |
| steam road locomotive | 2 | 0.95 | 6.60 | 6.27 | 384 | ESTIMATE | UNT |
| horse, single | 5 | 0.80 | 1.30 | 1.04 | 64 | ESTIMATE | brief |
| horse, pair abreast | 8 | 0.80 | 1.45 | 1.16 | 71 | ESTIMATE | brief |
| pack horse | 5 | 0.85 | 1.60 | 1.36 | 83 | ESTIMATE | brief |
| mounted post boy | 1 | 0.85 | 1.30 | 1.10 | 68 | ESTIMATE | brief |
| drover with livestock | 1 | 0.85 | 1.20 | 1.02 | 62 | ESTIMATE | brief |
| hansom cab or hackney carriage | 2 | 0.90 | 1.10 | 0.99 | 61 | ESTIMATE | brief |
| two-wheel or small four-wheel cart | 4 | 1.00 | 1.40 | 1.40 | 86 | ESTIMATE | brief |
| large mail cart | 2 | 1.00 | 1.70 | 1.70 | 104 | ESTIMATE | brief |
| four-wheel wagon | 4 | 1.00 | 2.00 | 2.00 | 123 | ESTIMATE | brief |
| stage wagon | 3 | 1.00 | 2.20 | 2.20 | 135 | ESTIMATE | brief |
| coach or mail coach body | 8 | 0.90 | 2.90 | 2.61 | 160 | ESTIMATE | brief |
| horse omnibus body | 5 | 0.90 | 3.60 | 3.24 | 198 | ESTIMATE | brief |
| **total** | **703** | | | | | | |

Counts: 119 `DERIVED` and 584 `ESTIMATE`. The values run from 30 to 454; 46 distinct values are
used because several classes share a value.

### 3.1 The arithmetic, worked once

Every row uses the same two steps. For the double-decker of 1930-1979, `Cd = 0.70` and
`A = 2.44 m x 4.34 m = 10.60 m2`:

```
CdA  = 0.70 * 10.60 = 7.420 m2
cf   = 0.6125 * 7.420 = 4.545 N/(m/s)^2
key  = round(4.545 * 100) = 454
```

The check in the other direction: a Routemaster at 45 km/h (12.5 m/s) with `cf = 4.54` pays
`4.54 * 12.5 * 12.5 = 709 N` of air drag. Its rolling term at the probe's 10.5 t and 0.0095 is
979 N, so air is 42 per cent of its resistance at that speed. At its 73 km/h top speed (20.3 m/s)
air drag is 1870 N against 979 N rolling, or 66 per cent.

### 3.2 Departures from the brief's anchor bands

The task brief that commissioned this note supplied class drag areas to use as anchors. Four classes
sit outside them, each for a stated reason:

- **Articulated tractor unit, 1970 or later, 4.22 m2 against the brief's 5.5-7.0.** The value is the
  unit's share of a combination, not its drag run alone; section 5 explains the decomposition. Run
  solo, the same tractor would be about 4.9 m2.
- **Rigid lorry under 8 t, 4.88 m2 against the brief's 5.5-8.0.** The measured drag area of a rigid
  lorry in the ICCT test was 4.99 m2, and a 6 to 7.5 t body is smaller than that test vehicle.
- **Minibus, 2.40 m2 against the brief's 2.5-3.2.** A 16 to 20 seat body on a 2.0 m by 2.4 m
  envelope is smaller than the anchor, which describes a full-size minibus of 3.0 m height.
- **Horse-drawn cart, 1.40 m2 against the brief's 1.5-2.5.** The cart is the trailing object; the
  horse in front of it carries the other 1.04 m2, so the combination is 2.44 m2, inside the band.

## 4. Calibration against the measured road figures

Six measured fuel figures are named in that brief. For each, the method is: take the applied
`rolling_resistance`, the object's speed and its `fuel_per_kwh` (written `sfc`, the specific fuel
consumption per wheel-kilowatt-hour, from here on); divide the measured fuel per kilometre by `sfc`
and convert to a force; subtract the rolling force; divide the remainder by `v * v` to obtain the
`cf` the fuel figure implies; compare with the `cf` written.

`F = fuel_per_km * 3600 / sfc`. The conversion behind it is `F * 1000 m / 3.6e6 J per kWh = F / 3600`
kilowatt-hours per kilometre, so inverting that for a known fuel per kilometre gives the force.

| vehicle | gross t | km/h | sfc | measured | F total N | F roll N | cf implied | CdA implied | CdA written | model fuel | ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Routemaster, 0.5 km stop cycle | 10.5 | 45 | 352 | 496 mL/km | 5073 | 979 | 26.20 | 42.8 | 7.41 | 165 | 0.33 |
| Dennis Enviro400 | 23.0 | 75 | 284 | 380 mL/km | 4817 | 1579 | 7.46 | 12.2 | 7.10 | 274 | 0.72 |
| 40 t articulated lorry | 40.0 | 85 | 284 | 371.7 mL/km | 4712 | 3120 | 2.86 | 4.66 | 5.22 | 387 | 1.04 |
| Leyland Comet | 20.9 | 61 | 352 | 235 mL/km | 2403 | 1948 | 1.59 | 2.59 | 4.98 | 276 | 1.17 |
| Sentinel S4 | 12.4 | 65 | 2176 | 1500 g/km | 2482 | 1156 | 4.07 | 6.64 | 5.27 | 1335 | 0.89 |
| Karrier E6 trolleybus | 9.2 | 48 | 1389 | 1150 Wh/km | 2981 | 857 | 11.94 | 19.5 | 7.34 | 639 | 0.56 |

`model fuel` is the steady speed figure the written value produces; `ratio` is model divided by
measurement.

**What the table shows.** Four of the six measurements imply a drag area that no vehicle of the class
can have: 42.8 m2 for a Routemaster, 19.5 m2 for a trolleybus, 12.2 m2 for an Enviro400 and 2.59 m2
for a Leyland Comet. They are **duty-cycle averages, not steady-speed resistances**. The Routemaster
figure is a controlled 0.5 km stop cycle, the trolleybus figure is an undertaking return over a
0.4 km stop cycle, the bus figure is a Zemo service average, and the Comet figure is a service
average from the DfT statistics. Each contains acceleration work, idling and the auxiliary load,
which the steady-speed force law does not. Fitting `CdA` to them would give a Routemaster a drag area
four times its frontal area.

Only two of the six can calibrate a drag coefficient. The articulated lorry is one, and it is the
one that matters because air drag is 36 per cent of its resistance at 85 km/h; section 5 uses it. The
Sentinel S4 is the other: its implied 6.64 m2 is a plausible box body of 2.2 m by 2.9 m at `Cd 1.04`,
and the written 5.27 m2 under-reads its coal figure by 11 per cent, which is the expected direction
for a coal figure measured at about 40 km/h and scaled to 65 km/h by a 0.7 power law.

**Which was used, and why.** The published drag area was used for every class, and the two usable
measurements were used as checks rather than as fits. The alternative, fitting each class to its
measured fuel figure, was rejected because it would make the coefficient depend on the duty cycle
rather than on the body, and because for four of the six the implied area is physically impossible.

## 5. The 40-tonne articulated lorry

This is the case the engine default failed. The case is check 14 of the fuel pass's comparative-check
gate, a set of eighteen measured comparisons whose results are in
[gate4-comparative-checks](gate4-comparative-checks.md); "the gate" below means that check. The
engine's road default was `380` on the tractor and `320` on the trailer. Under the split-field design
the charge read both, a sum of `700`, which is `cf 7.00` or `CdA 11.4 m2`; no 40 t lorry has that
drag area. Under the present single-field design only the tractor's value is read, so the same
default charged `cf 3.80`. The gate probe charged 628.3 mL/km against the DfT figure of 371.7, a
ratio of 1.69; that figure includes the other engine overcharges of the time as well as the drag.

The arithmetic below computes the **combination's** drag. Section 5.5 states what the engine charges
today and what it must do to use the split.

### 5.1 The combination arithmetic

The formation used is `DAFXFArtic` (tare 12 t, `rolling_resistance=55`, so 0.0055) with
`LargeArticTrailerBulk` (tare 7 t, no `rolling_resistance`, so the engine default 0.009) and 21 t of
payload: 40 t gross. The probe puts the payload on the leading section, so the tractor carries 33 t
and the semi-trailer 7 t.

```
rolling sum  = 33 * 0.0055 + 7 * 0.009 = 0.1815 + 0.063 = 0.2445 t
F_roll       = 9.81 * 244.5 = 2399 N
v            = 85 / 3.6 = 23.61 m/s, v^2 = 557.5
F_total      = 371.7 * 3600 / 318 = 4208 N
F_air        = 4208 - 2399 = 1809 N
cf implied   = 1809 / 557.5 = 3.25, CdA 5.30 m2
```

The measured figure implies `cf 3.25`, or `CdA 5.30 m2`, for the combination as the pakset's fields
stand. That is within 1.5 per cent of the published values for the class: 5.21 to 5.53 m2 (ICCT
measured 40 t tractor and semi-trailer). The written values take the ICCT measurement:

```
tractor  259 = 0.6125 * (0.44 * 9.60) * 100 = 0.6125 * 4.224 * 100 = 258.7
trailer   61 = 0.6125 * (1.00 * 1.00) * 100 = 0.6125 * 1.000 * 100 = 61.2
sum      320, cf 3.20, CdA 5.22 m2
```

If both objects' values are read, at 85 km/h the combination then pays `3.20 * 557.5 = 1784 N` of
air drag and `2399 N` of rolling, 4183 N in total, which is `318 * 4183 / 3600 = 369.5 mL/km`. That
is **0.994** of the DfT figure and the centre of the plus or minus 10 per cent band the gate applies.
The old split-field default gave `7.00 * 557.5 = 3903 N` of air drag, 6302 N in total and 556.7
mL/km, which is 1.498 of the figure at a steady 85 km/h.

**The choice between 3.25 and 5.22.** The fuel-implied `cf 3.25` would reproduce 371.7 mL/km exactly
at 85 km/h; the published 5.22 m2 gives 0.994. The two agree to 1.5 per cent. The written 5.22 m2 is
preferred because it is a published measurement of the class, and a value fitted to one fuel figure
would be a calibration, not a measurement. The earlier version of this note compared 2.86 with 5.22
and rejected the published figure; that 2.86 came from putting the 21 t payload on the semi-trailer,
which the probe does not do. With the payload on the tractor the two agree.

### 5.2 Why the gate's 1.69 cannot be the acceptance test

The probe's 1.69 compares a run that accelerates from rest to 85 km/h with a fuel figure that
contains no acceleration component. Accelerating 40 t to 23.61 m/s takes `0.5 * 40000 * 557.5 =
11.15 MJ`, or 3.10 kWh; spread over the 10 km leg that is **0.310 kWh/km**, which at 318 mL/kWh is
**98.6 mL/km** of the booked charge. The DfT 7.6 mpg is a steady motorway figure and contains none of
it.

At a steady 85 km/h the same fields give 3,695 mL per 10 km, or 369.5 mL/km, **0.994** of the
measurement (section 5.1). The from-rest leg books 445.5 mL/km, 1.199, and the difference is the
standing start. A check that starts from rest therefore cannot be compared directly with a steady
fleet average; it should either be run at constant speed or use a duty cycle whose mean speed and
stop pattern match the measurement's.

An earlier version of this note argued that the check could not discriminate drag at all, because it
put the payload on the semi-trailer and so made rolling resistance supply almost the whole figure.
With the payload on the tractor, as the probe does, air drag is 1,784 N of the 4,183 N total at
85 km/h, or 43 per cent, and the check discriminates it well.

### 5.3 The decomposition, and why the tractor is below the class anchor

The engine sums one coefficient per object, so the combination's 5.22 m2 must be split between two
objects. The split used is the one the ICCT measurement supports: a lead share of 4.22 m2 and a
trailer increment of 1.00 m2. This assumes the engine adds the two values; under the present
leading-only rule section 5.5 applies.

The tractor's 4.22 m2 is its **share of the combination**, and the `Cd 0.44` in the table is that
share expressed on the tractor's own 9.6 m2 frontal area. Run alone, the same unit would present
about 4.9 m2, because the semi-trailer fills the wake behind the cab. Every tractor unit in the
pakset names a semi-trailer in `Constraint[Next]`, so the pakset cannot build a bobtail combination
(a tractor unit running without its semi-trailer). The value is therefore correct for every formation
the pakset can build, and would undercharge a bobtail tractor if one were ever allowed.

An alternative that holds the sum at the fuel-implied 4.66 m2 was rejected. Keeping the ICCT tractor
share of 4.22 m2 leaves the trailer 0.44 m2, below any published semi-trailer increment; keeping the
trailer at 1.00 m2 leaves the tractor 3.66 m2, below what the ICCT measurement implies once the
trailer is allowed 1.0 m2.

### 5.4 The trailer rule

A trailer is never given a second full frontal area. Its value is the **additional** drag it creates
behind the towing vehicle:

| trailer | increment m2 | why |
|---|---:|---|
| semi-trailer, 11-12 m, 1967 or later | 1.00 | front shielded by the tractor; the increment is the gap, the trailer sides and the rear |
| semi-trailer, 13-14 m | 1.15 | 2 m more body, so more side and base area |
| semi-trailer, 1950-1969 | 1.30 | boxier body and a larger gap |
| semi-trailer, pre-1950 | 1.50 | large gap, flat front, no cab fairing |
| drawbar trailer, 5 t | 1.90 | towed behind a rigid lorry, so it presents most of its own frontal area |
| drawbar trailer, pre-1930 | 1.60 | smaller body |
| mechanical-horse trailer | 1.10 | close-coupled and small |

The same rule applies to the two rear sections of articulated buses. `MercedesCitaroG(Rear)` and
`WrightStreetcar(Rear)` carry `61`, the increment for the articulation gap and the rear body, not a
second bus frontal area.

### 5.5 What the engine charges today

`adverse_summary_t::add_vehicle` sets `cf` only from the leading vehicle, so the applied combination
charges the tractor's `259` and ignores the trailer's `61`. At 85 km/h that is 1,444 N of air drag
against the physical 1,784 N: the air term is understated by 340 N, which at 85 km/h is 0.094
kWh/km of work, or 30 mL/km at 318 mL/kWh. The steady 85 km/h charge is therefore 339.5 mL/km,
0.913 of the DfT figure, instead of the 369.5 mL/km and 0.994 of section 5.1. The probe's
`calibration-sections.csv` records `air_cf=2.5900` for the combination, which confirms that the
trailer's value is not read.

The per-object values are right; the aggregation is not. The engine model is specified in
`simutrans-extended-sources/ai/ex-15/consist-drag.md`: a leading value plus a proportion `k` of each
trailing vehicle's standalone drag, with `k` set by `trailing_drag_percent` in `simuconf.tab`, and the
same value used by the movement code and the fuel charge. `[USER-DIRECTION:2026-12-04]` one drag for
both, never a fuel-only field.

That model requires this table to hold **standalone** drag on every object. This table is written in
the **increment** convention, so if the engine adopts the proportion, every trailer and
articulated-bus rear section must be re-expressed before the switch: the semi-trailer's 61 becomes
about 306 (5.0 m²), which `k = 0.2` turns back into 61. Until then the pakset must not put the
combination's 320 on the tractor. 320 is the drag of a tractor and semi-trailer, not of a tractor,
and the absolute rule in `AGENTS.md` forbids writing a derived combination total into a field that
holds the object's own measurement.

## 6. How each object was placed

The rules below reproduce every row of the CSV from the object's own `.dat` fields. The `note`
column of the CSV records the fields that placed each object.

| body | test used | class |
|---|---|---|
| taxi | `Name=` contains `Taxi` | car |
| car-derived van | tare 1.3 t or less, or `Name=` contains `Connect` | car-derived van, era by `intro_year` |
| panel van | tare above 1.3 t and 3.2 t or less | panel van, era by `intro_year` |
| early van | the same, with `intro_year` before 1930 | van or light lorry, 1900-1929 |
| box van | `Name=` starts `MorrisFG` | box van |
| minibus | tare 3.6 t or less, payload 20 or less, and 1950 or later or `Name=` contains `minibus` | minibus |
| coach | `Name=` contains `coach` or `levante`, and `is_tall` is not set | coach, era by `intro_year` |
| double-decker | `is_tall=1` | double-deck bus, era by `intro_year` |
| single-decker | `freight=Passagiere`, not tall, not a coach | single-deck bus, era by `intro_year` |
| trolleybus | `engine_type=electric` and `freight=Passagiere` | trolleybus, deck by `is_tall` |
| articulated bus | `Name=` ends `(Rear)` or starts `MercedesCitaroG(Front)` or `WrightStreetcar` | front or rear section |
| tractor unit | `Name=` contains `Artic`, `Tractor`, `Roadtrain`, `Crusader`, `Handyman`, `Highwayman`, `MechanicalHorse`, `Scarab` or `Townsman` | tractor, era by `intro_year` |
| rigid lorry | other goods body | pre-1930, under 8 t, 8-15 t, 15 t and over, by `intro_year` and tare |
| steam | `engine_type=steam` | van, wagon by era and tare, or road locomotive by file |
| horse-drawn body | no engine, not a motor trailer | cart, wagon, coach, omnibus or cab by name |
| horse | `engine_type=bio`, `Name=` starts `road-horse` | single or pair by the `-single` or `-double` suffix |
| trailer | no engine, `Name=` starts with a trailer family | increment by family, length and era |

## 7. Sources

| key | source and what it measures |
|---|---|
| ICCT | ICCT and TU Graz, *Comparison of fuel consumption and emissions for representative heavy-duty vehicles in Europe*, 2018, Table 4. Constant-speed track tests: a 40 t tractor and semi-trailer measured `CdxA` 5.21 and 5.53 m2 at 88 to 90 km/h, on a frontal area of 10.20 m2, giving `Cd` 0.51 and 0.54; a rigid truck measured 4.99 m2 on 9.435 m2, `Cd` 0.528. https://theicct.org/sites/default/files/publications/HDV-EU-fuel-consumption_TU-Graz_ICCT-Consultant-Report_27022018_vF.pdf |
| COST | COST 346 final report, as reported in G. Leduc, *Longer and Heavier Vehicles: An overview of technical aspects*, JRC EUR 23949 EN, 2009, section 2.2. Drag coefficients for heavy goods vehicles of 0.5 to 0.9, frontal areas of 8 to 12 m2 for European trucks, and a drag area of about 4.5 m2 for a standard 35-40 t truck. https://publications.jrc.ec.europa.eu/repository/bitstream/JRC52392/jrc52392.pdf |
| SAE | *Heavy-Duty Diesel Vehicle Fuel Consumption Modeling Based on Road Load and Power Train Parameters*, SAE 2005-01-3549, Table 2. Coastdown drag areas: tractor and semi-trailer 4.8 to 7.5 m2; buses 4.2 and 5.4 m2; box trucks and vans of 5 to 6 m 2.4 m2 and of 7 to 8 m 3.2 m2; cars 1.2 m2. |
| NRC | National Research Council of Canada, *Review of Aerodynamic Drag Reduction Devices for Heavy Trucks and Buses*, 2012. A highway coach `Cd` as low as 0.384, a German intercity coach at 0.35, and North American buses above 0.50. https://www.comt.ca/english/programs/trucking/Environment/NRC%20-%20Review%20of%20Aerodynamic%20Drag%20Reduction%20Devices%20for%20Heavy%20Trucks%20and%20Buses%202012.pdf |
| UNT | *Systematic approach to analyzing and reducing aerodynamic drag of heavy vehicles*, 1997. Drag coefficients of typical large trucks fell from 0.8 to 1.0 to 0.5 to 0.7 in the twenty years before the paper; used for the era split of boxy bodies. https://digital.library.unt.edu/ark:/67531/metadc696445 |
| brief | The class drag-area ranges supplied in the task brief, used where no published drag area exists for the body: horse-drawn vehicles, steam vehicles, trailers and articulated-bus sections. |
| engine | `descriptor/vehicle_desc.h` `get_air_default` and `get_rolling_default`; `descriptor/vehicle_desc.cc` `get_air_resistance`; `convoy.cc` `adverse_summary_t::add_vehicle`, which takes `cf` from the leading vehicle only; `ai/ex-15/fuel-consumption-model.md` sections 4.2 and 5. |
| measured | The six fuel figures are from [road-derivation](road-derivation.md), [calibration-feasibility](calibration-feasibility.md) and [gate4-comparative-checks](gate4-comparative-checks.md). |

A search result is not evidence. The ICCT, JRC and NRC numbers above were read in the search
extracts that reproduce their tables and figures; the PDF bodies were not text-extracted in this run,
and the three measurements quoted for the ICCT 40 t test should be re-checked against the PDF before
the values are committed. The engine behaviour was read directly from the source files named in the
table.

## 8. Objects left out

None of the 703 objects in `New/bus/` is left out. Every object was classified from its own fields
and every row is in the CSV.

One road vehicle object lies outside `New/bus/` and is **not** written:

- `boats/holds/mail-boot.dat`, `Name=mail-boot`, `waytype=road`, `obj=vehicle`. It has `length=0` and
  no `weight`: it is a capacity hold that adds mail space to a mail coach, not a body. Its frontal
  area is the coach's, which the `MailCoach` object already carries. Writing a value for it would
  count the coach's drag twice. It keeps the engine default, which is `120` because its weight is
  below 2.5 t, and that default is harmless because the object contributes no length and is never
  the front vehicle of a consist.

Three objects required a judgement that the `.dat` does not state, and are recorded here so a later
reader can challenge them:

- `MercedesCitaroG(Rear)` and `WrightStreetcar(Rear)` carry `fuel_per_kwh=0` and are the rear
  sections of articulated buses. They are treated as trailing increments, not as bodies.
- `LeylandT45Roadtrain`, `ScammellHandyman`, `ScammellHighwayman` and `ScammellCrusader` are tractor
  units whose `Name=` does not contain the word "Artic". They were identified from the file they sit
  in and from the `Constraint[Next]` entries that name a semi-trailer.
- `dennis-15cwt-omnibus` (1904, `is_tall=1`, tare 2.2 t) is a small double-deck body. It takes the
  pre-1930 double-deck class even though its frontal area is nearer 6 m2 than 8 m2. At its 20 km/h
  top speed the air term is 132 N against 324 N of rolling on solid tyres; taking the single-deck
  class instead would lower its fuel by about 10 per cent.

## 9. Provenance

- Objects read from `New/bus/*.dat`, 389 files, 703 `obj=vehicle` blocks, parsed directly. The
  counts by engine type (246 diesel, 172 petrol, 106 steam, 93 with no engine, 64 electric, 21 bio,
  1 battery) match [road-derivation](road-derivation.md) section 1.
- Engine behaviour read from the checked-out ex-15 tree at `95dcd9caa5` plus the 2026-12-04
  corrections: `get_air_default` returns 380 for a tall or 12 t road vehicle, 320 at 6 t, 220 at
  2.5 t and 120 below; `get_rolling_default(road_wt)` returns 90, that is 0.009; and
  `adverse_summary_t::add_vehicle` sets `cf` from the front vehicle only, ignoring every trailing
  vehicle.
- Rolling-resistance values as applied by [pass-2026-12-03](pass-2026-12-03.md): 150 before 1928,
  95 to 1964, 70 later, 55 for articulated lorries on radial tyres.
- Fuel conversion factors as applied by the same pass: road diesel 352 mL/kWh before 1960, 318 to
  1990 and 284 after; road petrol 618, 526 and 487; steam from the workbook; electric 1389 Wh/kWh;
  battery 1176.
- The build script is `ai/temp/road_air_derive.py`, which writes the classification, and
  `ai/temp/road_air_csv.py`, which writes the CSV. Both are scratch and disposable; the CSV is the
  record.

## 10. Open questions

1. **The probe's 40 t formation.** `ai/temp/gate4-raw/calibration-journeys.csv` records
   `fuel_rolling_kg` 244.5 for the 40 t run. The `DAFXFArtic` and `LargeArticTrailerBulk` fields at
   40 t give 318 kg only if the payload sits on the trailer. The probe puts the 21 t on the tractor,
   so 244.5 kg is correct: 33 t at 0.0055 plus 7 t at 0.009. Resolved 2026-12-04.
2. **The trailer's rolling coefficient.** The semi-trailers carry no `rolling_resistance`, so the
   engine gives them 0.009, the cross-ply default. A 1987 to 2000 semi-trailer runs on radial tyres,
   for which the tractor already carries 0.0055. This derivation does not change the field, because
   rolling resistance is a measured tyre property rather than a value to tune. If the trailers are
   later given 55, the same drag area reproduces 311 mL/km rather than 387 at 85 km/h, and the
   residual 16 per cent is the part-load and duty-cycle gap that a steady-speed law cannot close.
3. **Whether the charge should include an acceleration term for road vehicles.** Four of the six
   measured figures are duty-cycle averages. No drag coefficient can reproduce them, and the gate's
   check 12 and 13 failures are mostly the auxiliary default, as
   [gate4-comparative-checks](gate4-comparative-checks.md) section 5.3 already records.
4. **Pre-1930 drag coefficients.** No wind-tunnel data was found for a 1900 to 1930 bus, lorry or
   steam wagon. The values used (0.80 to 0.95) are the top of the published heavy-vehicle range and
   are marked `ESTIMATE`. They matter little: at 20 km/h the whole air term for a 7 t steam wagon is
   100 N against 652 N of rolling.
