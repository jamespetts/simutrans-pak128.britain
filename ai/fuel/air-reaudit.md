---
status: draft
verified: New working tree @ 2e423538d (2026-12-03); engine ex-15 @ 95dcd9caa5
---
# Air fuel re-audit: reference mass, climb inversion and the aircraft values

**Covers**: the `fuel_per_km`, `fuel_ref_weight`, `weight` and `fuel_model` values of the 230 aircraft and airship objects in `New/air/`, `New/air/air192/` and `New/air/air256/`, and the derivation of each from the published type data and the published sector burns in [air-derivation](air-derivation.md) section 2.

**Companion file**: [air-values.csv](air-values.csv) holds the target rows in the schema of [evidence-standards](../evidence-standards.md). This note states the method, the arithmetic, the changed rows and the weak evidence. Neither file changes a `.dat` file. The specification that binds this work is [consumption-recalibration](consumption-recalibration.md) section 7; the engine law is `simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md` sections 4.2, 4.7 and 5.

**Status 2026-12-04.** The values in this note are applied. The real-climb `fuel_per_km`, the
`cruise_altitude_meters`, `ground_fuel_km` and `air_resistance` values are in
[air-altitude-ground](air-altitude-ground.md); the parked APU and hotel rates are in
[auxiliary-rates-water-air](auxiliary-rates-water-air.md). The aircraft `weight` remains the
published operating empty weight; the fuel mass is the engine's per-mode state.

## 1. The quantities written, and the engine that reads them

`fuel_per_km` is the fuel burnt per kilometre in cruise at the object's `speed` and at the gross mass `fuel_ref_weight`. The unit is millilitres of fuel per kilometre: jet kerosene for `engine_type=turbine`, aviation gasoline for `petrol`, diesel oil for the one diesel airship.

`fuel_ref_weight` is the gross mass at which that `fuel_per_km` holds, in whole tonnes (the engine stores it as a 32-bit integer number of tonnes; `vehicle_desc_t::get_fuel_ref_weight_kg` multiplies it by 1,000).

In flight the engine charges

```
q_cruise_per_km = fuel_per_km x (m_live / fuel_ref_weight)
```

as work at the mid-step speed. On the transition from `departing` to `flying` it adds one climb charge

```
q_climb = fuel_per_km x (m_live / fuel_ref_weight)
        x 0.65 x lift_to_drag x (h + v^2 / (2 g)) / 1000
```

where `lift_to_drag` is 17 for `turbine` and 14 for every other engine type, `h` is the cruise altitude in metres, and `v` is the aircraft's `speed` in metres per second. While the aircraft is not flying, the auxiliary term is 0.12 times the cruise hourly burn. A `fuel_model=5` aircraft takes no wing-lift climb charge.

Two properties of the implementation control everything below.

1. **The engine's live mass contains no fuel.** `vehicle_t::get_cargo_weight` sums the loaded cargo, and `vehicle_t::sum_weight` is that cargo plus `desc->get_weight()`. There is no tank mass. The live mass is therefore `weight + payload` for every step of a flight, and it does not fall as fuel is burnt.
2. **The air law is reached only when the mode's `fuel_per_kwh` is non-zero.** `vehicle_t::calc_fuel_consumption` returns `calc_legacy_fuel_consumption` when `desc->get_fuel_per_kwh(mode_index) == 0`. No aircraft in the pakset sets `fuel_per_kwh`, so at present every aircraft is on the legacy charge and would ignore `fuel_ref_weight`, the climb charge and the taxi term. The applying step must write a non-zero `fuel_per_kwh` on every aircraft for the air law to run. The value cancels algebraically between `convoi_t::get_fuel_medium_force` (which divides by it) and `vehicle_t::calc_fuel_consumption` (which multiplies by it), so any non-zero value produces the same fuel; a physically meaningful choice is the effective consumption per kilowatt-hour of propulsive work, about 1.4 mL/kWh for a turbofan at cruise and 400 to 500 mL/kWh for a piston engine. `fuel_per_kwh` is outside the field set this note is permitted to emit, so it is recorded here as a required accompaniment, not written in [air-values.csv](air-values.csv).

## 2. The reference mass

### 2.1 Definition

For every type,

```
fuel_ref_weight = OEW + 0.5 x F_ref + payload_ref
```

where

- **OEW** is the published operating empty weight of the type;
- **F_ref** is the trip fuel burnt on the reference sector, in tonnes: the published sector burn on the sector used for the fuel figure (`b kg/km x D km`), or, for a modelled type with no measured sector, the fuel burnt over the type's design range at its own modelled cruise burn;
- **payload_ref** is the representative payload: for a passenger type, the pakset's standard-layout seat count times 70 kg, which is the `weight_per_unit` of `Passagiere` in `New/goods/goods-128.dat`; for a freighter, the published maximum payload, capped at 30 per cent of MTOW where no published figure was found.

The half-trip-fuel term represents the mid-cruise mass: the aircraft leaves with `F_ref` and lands with none, so the mean mass over a sector whose burn is linear in distance is OEW + payload + half the trip fuel.

The **reference sector** is the published sector for the 23 documented types (for example 1,900 km for the Airbus A320) and the design range for the 85 modelled types. It is stated in every row of [air-values.csv](air-values.csv).

### 2.2 The `.dat` `weight` is not written (withdrawn 2026-12-04)

The engine computes the live mass as `weight + payload`. For `fuel_per_km` to be the burn at
`fuel_ref_weight`, the engine would need `weight + payload_ref = fuel_ref_weight` at the reference
load. The existing `weight` values do not satisfy that, because the field mixes four different
quantities: the operating empty weight (the Boeing 787-8 at 119.9 t against an OEW of 119.95 t),
the OEW plus half the maximum fuel (the Airbus A320 at 51 t against OEW 42.6 t plus half of 18.7 t
of fuel, 51.95 t), a weight below the published empty weight (the Lockheed L-049 at 28.8 t against
an OEW of 36.15 t), and a loaded weight (the Boeing 707-120 at 84 t against an OEW of 55.6 t).

The first version of this pass responded by writing

```
weight = fuel_ref_weight - payload_ref
```

which is OEW plus half the reference-sector fuel, rounded to 0.1 t. **That is withdrawn.** It
replaced a measured physical property with a computed mass, and it changed the mass used by the
movement code. The absolute rule in `AGENTS.md` forbids it. On 2026-12-04 the 220 fixed-wing
`weight` values were restored to their **published operating empty weights**, taken from the basis
of each `weight` row in [air-values](air-values.csv); the pre-pass values were not used because
they were themselves a mixture of the four quantities above.

Consequence: the engine’s live mass is now the tare plus payload, without the fuel mass, so the
charge scales from a mass below `fuel_ref_weight` and under-reads at the reference load — about
23 per cent for the 747-400 and 5 per cent for the A320. The correct fix is engine-side: the charge
must use tare + payload + current fuel, or scale by `fuel_ref_weight` independently. Do not restore
the overwrite to make the ratio equal one.

The engine fix is specified in
`simutrans-extended-sources/ai/ex-15/aircraft-fuel-mass.md`: a fuel-mass state computed from the leg
distance, the engine's own burn model and a reserve set in `simuconf.tab`, included in the movement
mass and the charge mass alike. The note also records that `fuel_ref_weight` must use the same
reference sector as `fuel_per_km`; the 747-400's 11,000 km reference and the gate's 8,000 km sector
are not the same sector, and the gate row must be restated before the air checks are read.

The airships are a pre-existing exception: their `weight` is 5 t, because the LZ 127 file records
that the realistic mass does not work with contemporary grass airfields, and their `fuel_ref_weight`
is the engine mass (5 t plus payload) rather than the physical mass. That is a gameplay compromise
already in the file, not a value written by this pass; it is recorded as an open item.

### 2.3 Representative values

The twenty-three documented types, at their published sector, with the resulting reference mass:

| type | OEW t | payload t | sector km | F_ref t | W_ref t | fuel_ref_weight |
|---|---:|---:|---:|---:|---:|---:|
| 747-8 | 220.13 | 25.48 | 11000 | 115.94 | 303.58 | 304 |
| 747-400 | 178.80 | 29.12 | 11000 | 122.21 | 269.02 | 269 |
| 747-400F | 164.00 | 112.00 | 11000 | 122.21 | 337.11 | 337 |
| 787-10 | 135.50 | 17.43 | 10240 | 62.67 | 184.26 | 184 |
| 787-9 | 128.82 | 15.12 | 9208 | 51.84 | 169.86 | 170 |
| 787-8 | 119.95 | 14.98 | 8610 | 46.32 | 158.09 | 158 |
| A321 | 48.50 | 12.95 | 1900 | 6.86 | 64.88 | 65 |
| 737 MAX 9 | 46.27 | 12.46 | 1220 | 4.03 | 60.74 | 61 |
| 737-900 | 44.68 | 12.39 | 930 | 3.56 | 58.85 | 59 |
| 737 MAX 8 | 45.07 | 11.34 | 1220 | 3.71 | 58.26 | 58 |
| 737 MAX 7 | 45.07 | 9.66 | 1100 | 3.73 | 56.59 | 57 |
| 737-800 | 41.41 | 11.20 | 930 | 3.34 | 54.28 | 54 |
| A320 | 42.60 | 10.50 | 1900 | 5.95 | 56.07 | 56 |
| A319 | 40.80 | 8.68 | 1900 | 5.57 | 52.26 | 52 |
| 737-700 | 37.65 | 8.96 | 930 | 2.98 | 48.10 | 48 |
| 737-300 | 32.82 | 8.82 | 939 | 3.28 | 43.28 | 43 |
| E190 | 27.84 | 7.00 | 1124 | 3.64 | 36.66 | 37 |
| E175 | 21.89 | 5.46 | 1120 | 3.14 | 28.92 | 29 |
| ERJ-145 | 12.59 | 3.50 | 1107 | 1.72 | 16.95 | 17 |
| ATR 72-500 | 12.95 | 4.90 | 560 | 0.87 | 18.28 | 18 |
| ATR 42-500 | 11.55 | 3.36 | 560 | 0.71 | 15.26 | 15 |
| Beech 1900D | 4.93 | 1.33 | 419 | 0.42 | 6.47 | 6 |
| Do 228 | 3.90 | 1.33 | 560 | 0.53 | 5.49 | 5 |

The seat counts differ from `air-derivation.md` because that report used the maximum variant capacity in some rows; the figures above use the standard layout, which is the object `airbus-a320` rather than `airbus-a320-high-density`, and so on. A variant with more seats has a higher reference mass and a higher `fuel_per_km` for the same type; section 5.3 states the scaling.

`fuel_ref_weight` is stored as a whole number of tonnes, so an aircraft below about 10 t takes a reference mass rounded by up to half a tonne. The `weight` is set so that the engine's live mass equals the rounded reference, and the recorded `fuel_per_km` is the burn at that mass. The proportional effect is 5 per cent at 10 t and about 25 or 30 per cent at 1 to 2 t; the smallest types are therefore the least precise, and section 8 records them as weak evidence.

## 3. The climb-charge inversion

### 3.1 The equation

For a documented sector of `D` kilometres with a published burn of `b` kilogrammes per kilometre, the total fuel is `b x D` kilogrammes, or `b x D x 1250` millilitres at the jet-fuel density of 0.80 kg/L used throughout `air-derivation.md`.

The engine's total over that sector is

```
q x D          cruise, at the reference mass
+ q x K        one climb charge, at the reference mass
+ q x T        the non-flying auxiliary term
```

where

```
K = 0.65 x L/D_default x (h + v^2/(2g)) / 1000   kilometres
T = 0.12 x v x t_ground / 60                      kilometres
```

`L/D_default` is 17 for turbine and 14 for petrol, because the engine uses a fixed default and not the type's aerodynamic ratio. `h` is `clamp(speed/33, 5, 30) x 8` metres, the altitude the engine derives from the aircraft's speed and the pakset's `tile_height = 8` in `New/config/simuconf.tab`. `t_ground` is the assumed non-flying time per sector: 20 minutes for turbine types and 12 minutes for petrol types, covering taxi out, take-off roll, landing roll and taxi in.

Solving for the cruise figure:

```
q = b x 1250 x D / (D + K + T)
```

and that `q` is the `fuel_per_km` of the type at `fuel_ref_weight`. Because the engine's live mass equals `fuel_ref_weight` at the reference load (section 2.2), the mass ratio in the climb charge is exactly one, and the three terms sum to the published sector burn with no residual:

```
q x (D + K + T) = b x 1250 x D
```

### 3.2 Worked example: Airbus A320, 1,900 km sector

Inputs: `b = 3.13 kg/km`, `D = 1,900 km`, `v = 828 km/h = 230.0 m/s`, OEW 42.6 t, 150 seats at 70 kg = 10.5 t payload, `F = 3.13 x 1900 / 1000 = 5.947 t`.

```
h = floor(828/33) x 8 = 25 x 8 = 200 m
K = 0.65 x 17 x (200 + 230.0^2 / 19.613) / 1000
  = 0.65 x 17 x (200 + 2697) / 1000
  = 32.01 km
T = 0.12 x 828 x 20/60 = 33.12 km
q = 3.13 x 1250 x 1900 / (1900 + 32.01 + 33.12)
  = 7,433,750 / 1,965.13
  = 3,783 mL/km
```

The reference mass is `42.6 + 10.5 + 0.5 x 5.947 = 56.07 t`, so `fuel_ref_weight = 56` and `weight = 56 - 10.5 = 45.5`. The object value is `3,783 x 56 / 56.07 = 3,778 mL/km`.

Check in the engine: `3,778 x (1900 + 32.01 + 33.12) = 7,423,700 mL = 7,423.7 L = 5,939 kg`, against the published `3.13 x 1900 = 5,947 kg`. The 8 kg difference is the rounding of `fuel_ref_weight` from 56.07 to 56.

### 3.3 The cruise altitude the engine uses is not the aircraft's cruise altitude

The engine's `h` is 200 m for the A320, 204 m for the 737-800, 220 m for the 747-400 and 109 m for the ATR 42-500, because `altitude_level` is a game-world height of a few hundred metres and `TILE_HEIGHT_STEP` is 8. The physical cruise altitude of these types is 7,600 to 11,000 m. The climb term in the engine is therefore about one fiftieth of the energy of a real climb. The consequence for the inversion is material on short sectors:

| type | `h` used, m | K engine, km | K at physical altitude, km | q from K engine | q from K physical | difference |
|---|---:|---:|---:|---:|---:|---:|
| Airbus A320, 1,900 km | 200 | 32.0 | 151.4 | 3,783 | 3,566 | -5.7% |
| Boeing 737-800, 930 km | 204 | 33.2 | 152.4 | 4,186 | 3,739 | -10.7% |
| Boeing 747-400, 11,000 km | 220 | 38.2 | 157.3 | 13,794 | 13,647 | -1.1% |
| ATR 42-500, 560 km | 109 | 8.2 | 76.4 | 1,523 | 1,363 | -10.5% |

This note inverts the engine's implemented charge, not the physical climb, because the binding condition is that the engine's climb charge and cruise charge sum to the published sector burn. The physical column is recorded so that the cost of that choice is visible: on short sectors about a tenth of the real climb fuel stays inside `fuel_per_km`, and a later engine change that gives `cruise_altitude_m` a physical value would require every documented value to be recomputed from the physical column.

**Finding for the engine.** The local `cruise_altitude` in `air_vehicle_t::hop` is
`altitude_level x TILE_HEIGHT_STEP`, a rendering height, not a pressure altitude. If the climb charge is meant to
represent the energy of climbing to cruise, the engine needs a real cruise altitude per aircraft. The
feature is now specified in `simutrans-extended-sources/ai/ex-15/cruise-altitude.md`.

## 4. The twenty-three documented types

The table gives the published sector, the published burn, the inverted cruise figure, the value the pakset held before this audit, and the ratio of the inverted figure to the uncorrected drag model of section 5.1 evaluated at the same mass (that is, before the class factor of section 5.2 is applied). **Block fuel** here means all the fuel burnt from engine start to engine shutdown on the sector, including taxi; **trip fuel** means block fuel less the taxi component; **reserves** means the contingency, alternate and holding fuel that is carried but not burnt on the sector. A published figure that includes reserves is larger than a sector burn, and the ratio column exposes it.

| model | sector km | kg/km | q_doc mL/km | old mL/km | change | q_model mL/km | q_doc/q_model |
|---|---:|---:|---:|---:|---:|---:|---:|
| 747-8 | 11000 | 10.54 | 13085 | 12780 | +2.4% | 12201 | 1.07 |
| 747-400 | 11000 | 11.11 | 13794 | 13471 | +2.4% | 12676 | 1.09 |
| 747-400F | 11000 | 11.11 | 13794 | 13471 | +2.4% | 15884 | 0.87 |
| 787-10 | 10240 | 6.12 | 7595 | 7421 | +2.3% | 6875 | 1.10 |
| 787-9 | 9208 | 5.63 | 6981 | 6826 | +2.3% | 6264 | 1.11 |
| 787-8 | 8610 | 5.38 | 6668 | 6523 | +2.2% | 5830 | 1.14 |
| A321 | 1900 | 3.61 | 4363 | 4197 | +4.0% | 3276 | 1.33 |
| 737 MAX 9 | 1220 | 3.30 | 3912 | 3712 | +5.4% | 3017 | 1.30 |
| 737-900 | 930 | 3.83 | 4466 | 4309 | +3.6% | 3417 | 1.31 |
| 737 MAX 8 | 1220 | 3.04 | 3604 | 3420 | +5.4% | 2894 | 1.25 |
| 737 MAX 7 | 1100 | 3.39 | 3996 | 3814 | +4.8% | 2811 | 1.42 |
| 737-800 | 930 | 3.59 | 4186 | 4039 | +3.7% | 3155 | 1.33 |
| A320 | 1900 | 3.13 | 3783 | 3639 | +4.0% | 2831 | 1.34 |
| A319 | 1900 | 2.93 | 3541 | 3406 | +4.0% | 2639 | 1.34 |
| 737-700 | 930 | 3.21 | 3748 | 3611 | +3.8% | 2829 | 1.32 |
| 737-300 | 939 | 3.49 | 4095 | 3926 | +4.3% | 2933 | 1.40 |
| E190 | 1124 | 3.24 | 3828 | 3645 | +5.0% | 2212 | 1.73 |
| E175 | 1120 | 2.80 | 3317 | 3150 | +5.3% | 1843 | 1.80 |
| ERJ-145 | 1107 | 1.55 | 1829 | 1744 | +4.9% | 1102 | 1.66 |
| ATR 72-500 | 560 | 1.55 | 1872 | 1744 | +7.3% | 1683 | 1.11 |
| ATR 42-500 | 560 | 1.26 | 1523 | 1418 | +7.4% | 1405 | 1.08 |
| Beech 1900D | 419 | 1.00 | 1182 | 1063 | +11.2% | 737 | 1.60 |
| Do 228 | 560 | 0.94 | 1145 | 940 | +21.8% | 547 | 2.09 |

The values are 2.2 to 21.8 per cent above the old ones. The increase has one cause: the old derivation removed a fixed share of the sector burn for climb and taxi (0.97, 0.93, 0.90 or 0.85), while the engine's implemented climb charge is much smaller than that share on every sector (section 3.3). The difference is therefore largest on the shortest sectors, which is why the Do 228 rises by 21.8 per cent and the 747-400 by 2.4 per cent.

**The ratio column is a data-quality test, not a calibration.** A ratio near 1.0 means the published sector burn is consistent with the type's own drag and engine data. The jet rows sit at 1.25 to 1.42, which is the known understatement of the ideal drag model at cruise thrust fractions below the engine's design point (section 5.2). The 747-400F row at 0.87 is an artefact of applying the passenger aircraft's sector burn to a freighter whose reference mass is 337 t; the freighter's own figure should be 1.09 x 337/269 = 1.37 times the passenger figure, and the mass scaling in `fuel_per_km x m_live/fuel_ref_weight` delivers that in service.

The three regional-jet rows and the two small-turboprop rows at 1.60 to 2.09 are not consistent with the types' range and installed power. For the E175, the published 2.80 kg/km over 1,120 km implies 2,234 kg/h, against 1,175 kg/h from the type's drag at its cruise mass and about 1,250 kg/h from its published range and fuel capacity; the published figure is a block figure that includes reserves. The same test on the Beech 1900D gives 533 kg/h against 314 kg/h from the drag model, with an installed power of about 2,500 hp on a 7.8 t aircraft. These five rows keep the documented value because section 7 of the specification requires the published sector burn to be reproduced, but they are graded `ESTIMATE` and are listed in section 8 as weak evidence. The other eighteen are `DERIVED`.

## 5. The eighty-five modelled types

### 5.1 Method

For each type the cruise burn is the drag-thrust identity at the reference mass:

```
D_force = W_ref x g / (L/D)
jets:      FF_kg_h = D_force x SFC_thrust x 0.102
prop:      P_kW = D_force x v / eta_prop
           FF_kg_h = P_kW / 0.7457 x BSFC x 0.4536
fuel_per_km = 1250 x FF_kg_h / v
```

`SFC_thrust` is the engine's cruise thrust-specific fuel consumption in lb/(lbf h); `BSFC` is the brake-specific fuel consumption in lb/(hp h); `eta_prop` is 0.78 for a piston engine and 0.80 for a turboprop. `W_ref` is OEW + payload + half the fuel burnt over the design range, solved by iteration because the fuel term depends on the burn.

The **reference sector** of a modelled type is its design range, which is the distance in the pakset's `range` field. This is a stated convention: it gives a well-defined mid-mission mass, and it is the sector on which the type's published range is quoted.

### 5.2 The class calibration

No model of this kind reproduces measured cruise flows without a correction, because three effects are outside the identity: the engine's cruise specific fuel consumption is quoted near its design thrust, while cruise thrust is a small fraction of it; the installed engine has intake and bleed losses; and the lift-to-drag ratio at the cruise lift coefficient is below the type's maximum. The correction is measured on the documented types and applied by class. A class is a group of like aircraft within the waytype and engine type that share the regime that determines the correction: engine generation, cruise thrust fraction and airframe class.

| class | members in this audit | documented members | ratio of each documented member | factor applied | basis of the factor |
|---|---|---|---:|---:|---|
| Large widebody, over 250 t | 747-100/200/200F/400/400F/8 | 747-400, 747-400F, 747-8 | 1.09, 0.87, 1.07 | 1.07 | median of the documented ratios |
| Widebody, 120-250 t | 787-8/9/10, TriStar 1/200/500 | 787-8, 787-9, 787-10 | 1.14, 1.11, 1.10 | 1.11 | median of the documented ratios |
| Modern narrowbody, 45-120 t | 737-300/400/700/800/900/MAX, A318-A321 | the ten 737 and A320 rows | 1.25 to 1.42 | 1.33 | median of the documented ratios |
| Early jet, 20-160 t | 707, 727, 737-100/200, 1-11, Trident, Comet, Caravelle, VC10, CV-880/990, DC-8, BAe 146 | none | - | 1.15 | published cruise flow of the 707-120, 727-100, Comet 4 and DC-8-10 |
| Regional jet, 15-45 t | E175, E190, ERJ-145 | E175, E190, ERJ-145 | 1.80, 1.73, 1.66 | 1.06 | published cruise flow of the E175, E190 and ERJ-145 |
| Large turboprop, over 15 t | ATR 42/72, F27, F50, ATP, Viscount, Vanguard, Britannia, L-188 | ATR 42-500, ATR 72-500 | 1.08, 1.11 | 1.08 | median of the documented ratios |
| Small turboprop, 5-10 t | Beech 1900C/D, Do 228, Metro | Beech 1900D, Do 228 | 1.60, 2.09 | 1.30 | published cruise flow of the Beech 1900C and Metro |
| Light turboprop, under 5 t | King Air 200, Twin Otter, Otter | none | - | 1.30 | published cruise flow of the King Air 200 and Twin Otter |
| Piston airliner, 10-70 t | DC-4/6/7, Constellation family, Stratocruiser, Viking, Ambassador, Bristol 170 | none | - | 1.20 | published cruise flow of the DC-3, DC-6, DC-7 and L-049 |
| Early piston, under 10 t | 1909-1935 types | none | - | 1.10 | published cruise flow and capacity/range checks |
| Supersonic | Concorde | none | - | 1.00 | model gives 18,584 kg/h against about 20,000 kg/h published |

The factor is the median of the documented ratios in the classes that have documented members whose figures pass the range and installed-power test. The regional-jet and small-turboprop classes have documented members whose published figures fail that test (section 4), so their factor is set from the published cruise flows of the types themselves rather than from the medians of figures that are not cruise burns: 1.06 for the regional jets and 1.30 for the small turboprops. This is a deliberate departure from "reproduce the documented row" and it is the reason those five rows are graded `ESTIMATE`.

The classes with no documented member take the factor that reproduces the published cruise flow of their representative types. For the DC-3 the model at factor 1.10 gives 242 kg/h against about 273 kg/h published; the DC-6 at 1.20 gives 1,388 kg/h against about 1,300; the L-049 at 1.20 gives 2,367 kg/h against about 2,300; the 707-120 at 1.15 gives 5,934 kg/h against about 5,500; the Viscount 802 at 1.08 gives 1,140 kg/h against about 1,000; the King Air 200 at 1.30 gives 316 kg/h against about 300.

### 5.3 The modelled types

The reference mass is at the standard-layout payload. A variant with a different payload takes `fuel_per_km` scaled by its own reference mass divided by this one, because the drag model is linear in mass.

| model | class | OEW t | MTOW t | payload t | ref sector km | W_ref t | weight t | fuel_per_km |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 747-100 | LJ | 170.1 | 333.0 | 24.6 | 9800 | 258.1 | 233.5 | 16174 |
| 747-200 | LJ | 175.0 | 377.8 | 25.6 | 12690 | 294.1 | 268.5 | 18417 |
| 747-200F | LJ | 164.0 | 377.8 | 90.0 | 12690 | 372.4 | 282.4 | 23318 |
| BAC 1-11-200 | NJE | 22.1 | 39.5 | 6.2 | 1340 | 29.7 | 23.4 | 2466 |
| BAe 146 | NJE | 24.6 | 44.2 | 5.7 | 2909 | 34.3 | 28.5 | 3393 |
| BAC 1-11-500 | NJE | 24.8 | 47.4 | 8.3 | 2744 | 36.8 | 28.5 | 3364 |
| Caravelle | NJE | 24.8 | 48.0 | 5.0 | 1700 | 32.4 | 27.4 | 3773 |
| Trident 1C | NJE | 30.3 | 48.5 | 6.2 | 3259 | 40.7 | 34.5 | 3254 |
| 737-100 | NJE | 25.9 | 49.2 | 6.0 | 2855 | 35.9 | 29.9 | 3538 |
| Comet 1 | NJE | 31.0 | 50.0 | 2.5 | 2414 | 38.3 | 35.8 | 4926 |
| 737-200 | NJE | 27.4 | 52.4 | 6.8 | 3520 | 39.7 | 32.9 | 3913 |
| Super Caravelle | NJE | 30.0 | 58.0 | 7.3 | 2650 | 42.0 | 34.7 | 4476 |
| Trident 2E | NJE | 31.8 | 58.1 | 8.1 | 4300 | 46.2 | 38.2 | 3693 |
| Trident 3B | NJE | 33.2 | 64.6 | 10.5 | 3597 | 49.5 | 39.0 | 4044 |
| Comet 4 | NJE | 34.2 | 68.0 | 3.9 | 5190 | 50.2 | 46.3 | 5807 |
| Comet 4B | NJE | 34.2 | 72.0 | 5.0 | 4023 | 47.5 | 42.6 | 5191 |
| Comet 4C | NJE | 34.2 | 72.0 | 5.5 | 6900 | 58.4 | 52.8 | 6750 |
| 727-100 | NJE | 39.8 | 76.7 | 8.5 | 4300 | 58.0 | 49.4 | 5597 |
| CV-880 | NJE | 39.6 | 83.7 | 6.2 | 4430 | 54.6 | 48.5 | 5008 |
| 727-200 | NJE | 45.7 | 95.0 | 10.8 | 3500 | 65.3 | 54.5 | 6306 |
| 707-120 | NJE | 55.6 | 112.0 | 9.6 | 5037 | 82.1 | 72.5 | 8382 |
| CV-990 | NJE | 60.3 | 114.8 | 6.4 | 4430 | 80.3 | 73.8 | 7643 |
| DC-8-10 | NJE | 55.0 | 123.0 | 10.1 | 6960 | 90.5 | 80.4 | 9138 |
| VC10 | NJE | 63.3 | 141.5 | 7.6 | 8112 | 95.7 | 88.1 | 7636 |
| 707-320 | NJE | 64.7 | 151.3 | 17.8 | 5400 | 100.9 | 83.1 | 8526 |
| 707-420 | NJE | 64.7 | 151.3 | 9.9 | 6940 | 98.2 | 88.3 | 8507 |
| Super VC10 | NJE | 65.0 | 151.9 | 9.7 | 7600 | 98.5 | 88.8 | 7816 |
| A318 | NJM | 39.5 | 68.0 | 7.5 | 5700 | 56.4 | 49.0 | 4145 |
| 737-400 | NJM | 34.8 | 68.0 | 10.3 | 3630 | 51.7 | 41.4 | 4552 |
| Albatross | P | 9.7 | 13.4 | 1.5 | 1630 | 12.0 | 10.5 | 1278 |
| Viking | P | 10.4 | 15.4 | 1.7 | 2740 | 14.0 | 12.4 | 1790 |
| Boeing 307 | P | 13.6 | 19.1 | 2.3 | 2816 | 18.5 | 16.1 | 2258 |
| Bristol 170 | P | 12.2 | 20.0 | 3.1 | 2140 | 17.2 | 14.1 | 2186 |
| Ambassador | P | 16.3 | 23.6 | 4.2 | 885 | 21.4 | 17.2 | 2514 |
| C-54/DC-4 | P | 19.6 | 33.1 | 5.6 | 4050 | 30.9 | 25.3 | 3497 |
| DC-6 | P | 23.8 | 44.1 | 3.4 | 4800 | 33.8 | 30.4 | 3463 |
| DC-6B | P | 25.1 | 48.5 | 6.2 | 4830 | 39.1 | 32.8 | 4000 |
| DC-6A | P | 20.8 | 48.6 | 12.8 | 5460 | 43.3 | 30.5 | 4433 |
| L-1049C | P | 31.3 | 54.4 | 4.5 | 8288 | 55.2 | 50.7 | 5855 |
| L-1049G | P | 31.3 | 62.0 | 4.3 | 8700 | 56.5 | 52.1 | 5990 |
| L-049 | P | 36.1 | 62.4 | 4.2 | 6392 | 55.4 | 51.2 | 5882 |
| DC-7 | P | 33.0 | 64.9 | 4.5 | 5737 | 49.0 | 44.5 | 5018 |
| DC-7C | P | 35.0 | 64.9 | 4.9 | 9012 | 63.2 | 58.3 | 6463 |
| Boeing 377 | P | 37.9 | 67.1 | 5.9 | 3650 | 51.8 | 45.9 | 5504 |
| L-1649 | P | 41.6 | 70.8 | 4.7 | 9945 | 78.0 | 73.3 | 7965 |
| Mail monoplane | PE | 0.5 | 0.7 | 0.1 | 1000 | 0.6 | 0.5 | 212 |
| Junkers F 13 | PE | 1.0 | 1.6 | 0.3 | 1200 | 1.4 | 1.1 | 256 |
| Lockheed Vega | PE | 1.2 | 1.8 | 0.4 | 1165 | 1.7 | 1.3 | 262 |
| Junkers W 34 | PE | 1.3 | 2.0 | 0.4 | 900 | 1.8 | 1.4 | 349 |
| Dragon Rapide | PE | 1.5 | 2.3 | 0.6 | 895 | 2.2 | 1.6 | 370 |
| Lockheed Orion | PE | 1.6 | 2.4 | 0.4 | 1159 | 2.2 | 1.8 | 336 |
| Aero Commander 500 | PE | 2.1 | 3.1 | 0.5 | 850 | 2.7 | 2.2 | 398 |
| Beech 18 | PE | 2.5 | 3.9 | 0.6 | 2460 | 3.5 | 3.0 | 515 |
| Lockheed 10 | PE | 2.9 | 4.0 | 0.7 | 1150 | 3.8 | 3.1 | 559 |
| Aero Commander 681 | PE | 2.6 | 4.3 | 0.8 | 1480 | 3.7 | 3.0 | 518 |
| Ford Trimotor | PE | 3.0 | 4.5 | 0.8 | 885 | 4.1 | 3.2 | 740 |
| HP W.8b | PE | 3.9 | 5.5 | 0.8 | 1120 | 5.2 | 4.3 | 960 |
| HP O/400 | PE | 3.9 | 6.1 | 0.6 | 1120 | 4.9 | 4.3 | 1080 |
| Boeing 247 | PE | 4.0 | 6.2 | 0.7 | 1200 | 5.1 | 4.4 | 674 |
| DC-2 | PE | 5.6 | 8.4 | 1.0 | 1750 | 7.2 | 6.2 | 879 |
| Ju 52 | PE | 5.7 | 10.5 | 1.2 | 950 | 7.4 | 6.2 | 1356 |
| DC-3 | PE | 7.7 | 11.4 | 1.5 | 2400 | 10.2 | 8.8 | 1146 |
| DC-3A | PE | 7.7 | 11.4 | 1.5 | 2400 | 10.2 | 8.8 | 1146 |
| Concorde | SUP | 78.7 | 185.1 | 7.0 | 7223 | 116.6 | 109.6 | 10705 |
| ATR 42-300 | TPL | 10.3 | 16.9 | 3.4 | 885 | 14.1 | 10.8 | 1406 |
| F27-100 | TPL | 11.2 | 19.8 | 3.1 | 2600 | 16.1 | 13.0 | 1730 |
| F27-200 | TPL | 11.5 | 20.8 | 3.1 | 2600 | 16.4 | 13.3 | 1765 |
| F27-500 | TPL | 12.0 | 20.8 | 3.6 | 1315 | 16.6 | 12.9 | 1783 |
| F50 | TPL | 13.4 | 20.8 | 3.5 | 2055 | 18.5 | 15.0 | 1907 |
| ATR 72-200 | TPL | 12.4 | 22.0 | 4.9 | 1528 | 18.4 | 13.5 | 1831 |
| ATP | TPL | 13.6 | 22.9 | 4.5 | 1480 | 19.2 | 14.7 | 1944 |
| Viscount 757 | TPL | 18.7 | 30.6 | 4.9 | 2220 | 25.9 | 21.0 | 2586 |
| Viscount 802 | TPL | 19.0 | 32.8 | 5.6 | 2220 | 27.0 | 21.4 | 2696 |
| L-188 | TPL | 26.0 | 51.3 | 5.2 | 2709 | 34.6 | 29.4 | 3181 |
| L-188C | TPL | 26.0 | 51.3 | 5.2 | 3450 | 35.7 | 30.5 | 3281 |
| Vanguard | TPL | 38.6 | 64.0 | 8.9 | 2945 | 52.5 | 43.6 | 4217 |
| Britannia | TPL | 39.2 | 83.9 | 9.7 | 6037 | 60.7 | 51.0 | 4881 |
| Otter | TPLT | 1.9 | 3.6 | 1.1 | 1520 | 3.3 | 2.2 | 569 |
| King Air 200 | TPLT | 3.1 | 5.4 | 0.7 | 3658 | 5.0 | 4.3 | 767 |
| Twin Otter | TPLT | 2.6 | 5.7 | 1.4 | 1233 | 4.4 | 3.0 | 782 |
| Metro | TPS | 3.9 | 6.4 | 1.3 | 1100 | 5.6 | 4.2 | 782 |
| Beech 1900C | TPS | 4.9 | 7.5 | 1.3 | 707 | 6.5 | 5.2 | 968 |
| TriStar 1 | WJ | 109.6 | 195.0 | 19.0 | 5760 | 151.0 | 132.0 | 9712 |
| TriStar 200 | WJ | 112.7 | 211.4 | 19.0 | 6820 | 159.8 | 140.7 | 10275 |
| TriStar 500 | WJ | 111.3 | 231.3 | 16.9 | 9905 | 171.7 | 154.9 | 10992 |

The residual band of the class calibration, measured on the documented members of the classes that take a factor, is 1.25 to 1.42 for the modern narrowbody class around 1.33, 1.08 to 1.14 for the widebody classes around 1.07 and 1.11, and 1.08 to 1.11 for the large turboprop class around 1.08.

### 5.4 Sanity checks on individual modelled rows

- **DC-3.** Model 1,146 mL/km at 293 km/h is 242 kg/h of avgas at 0.72 kg/L against a published cruise flow of about 273 kg/h, and the capacity/range ceiling in `air-derivation.md` is 1.27 L/km.
- **Lockheed L-049.** 5,882 mL/km at 503 km/h is 2,367 kg/h, against a published cruise flow of about 2,300 kg/h for the Wright R-3350 installation.
- **Vickers Vanguard.** 4,217 mL/km at 663 km/h is 2,237 kg/h, against about 2,000 kg/h published.
- **Concorde.** 10,705 mL/km at 2,170 km/h is 18,584 kg/h, against about 20,000 kg/h. The old figure of 13,996 mL/km was 24 per cent higher because it used a cruise mass of 171 t; the reference mass of 116.6 t is the correct mid-sector mass for a 7,223 km sector.
- **Ford Trimotor and Ju 52.** These are the weakest modelled rows. The model gives 740 and 1,356 mL/km; the capacity/range ceilings in `air-derivation.md` are 983 and 1,880 mL/km. The Trimotor's L/D of 8.0 and the Ju 52's L/D of 8.0 are class estimates for corrugated, fixed-gear airframes, and both rows are graded `ESTIMATE`.

## 6. The airships

Four airship types are in the pakset, in six objects:

| type | objects | `engine_type` | speed km/h | old and new `fuel_per_km` | fuel_ref_weight | `fuel_model` |
|---|---|---|---:|---:|---:|---:|
| LZ 6 | `zeppelin-lz6` | petrol | 70 | 571 | 6 | 5 |
| LZ 10 | `Zeppelin_LZ10`, `Zeppelin_LZ10_Mail` | petrol | 73 | 959 | 6 | 5 |
| LZ 127 | `zeppelin-lz127`, `zeppelin-lz127-mail` | petrol | 117 | 3846 | 6 | 5 |
| LZ 129 | `zeppelin-lz-129` | diesel | 135 | 3852 | 8 | 5 |

`fuel_model=5` means lighter than air: the engine applies the aerodynamic drag scaling but adds no wing-lift climb charge, which is correct because these aircraft obtain lift from gas, not from wings.

The `fuel_per_km` values are retained unchanged. They were derived in `air-derivation.md` from installed power, brake-specific fuel consumption and a cruise power fraction; the installed-power derivation is the only evidence available for LZ 6 and LZ 10. The `fuel_ref_weight` is the engine mass, 5 t (the `.dat` `weight`, retained deliberately; the LZ 127 file records that the realistic mass does not work with contemporary grass airfields) plus the payload. The physical operating mass is about 87 t for LZ 127 and 242 t for LZ 129 at maximum load; it is recorded here but not written, because writing it while the `weight` stays at 5 t would make the engine charge about one sixteenth of the intended fuel.

## 7. Changed rows

[air-values.csv](air-values.csv) holds 920 rows: four fields for each of the 230 objects, with a blank value where no change is proposed.

| field | rows with a value | rows changed from the `.dat` |
|---|---:|---:|
| `fuel_per_km` | 224 | 224 |
| `fuel_ref_weight` | 230 | 230 |
| `weight` | 0 | 0 — withdrawn 2026-12-04; the 220 `.dat` values are the published OEW |
| `fuel_model` | 6 | 6 |

The `weight` rows in [air-values.csv](air-values.csv) are the withdrawn mid-cruise values. **Do not
apply them.** The `.dat` `weight` fields were restored to the published operating empty weights on
2026-12-04; the fuel charge now under-reads at the reference load until the engine accounts for the
fuel mass, as section 2.2 states.

The six airship `fuel_per_km` values are not changed and are therefore blank in the CSV; section 6 records the values for reference.

The largest `fuel_per_km` increases are the Junkers F 13 mail (+101 per cent, because the mail variant carries 650 kg on a 1.36 t aircraft and its reference mass therefore nearly doubles), the Douglas DC-7C (+80 per cent), the Lockheed L-049 (+77 per cent), the Boeing 747-200F piece and cool variants (+78 per cent, because the pakset piece-goods capacity of 715 units times 810 kg per unit was capped at the published 90 t payload, so the reference mass is 372 t against a 164 t empty weight) and the Douglas DC-7 (+73 per cent). Those piston types were previously given a cruise mass of 1.25 times a `weight` that was below their published empty weight, so the new reference mass and the piston class factor both raise the figure. The largest decreases are the Douglas DC-2 (−24 per cent), the Ford Trimotor (−24 per cent), Concorde (−23 per cent), the Vickers Vanguard (−20 per cent) and the Boeing 747-400F mail variant (−17 per cent).

The largest `weight` increases are the Lockheed L-049 (+66 per cent, from 28.8 t to 47.8 t; the published OEW is 36.15 t, so the old value was below the empty weight), the Douglas DC-7 and DC-7C (+61 per cent), the L-1049 (+49 per cent) and the L-1649 (+43 per cent). The largest decreases are the Junkers F 13 (−36 per cent, from a loaded weight to the empty weight plus half fuel), the Vickers Super VC10 (−32 per cent), the VC10 (−31 per cent) and the Lockheed Orion mail variant (−32 per cent). The `weight` change is a movement-physics change as well as a fuel change: it alters acceleration and the mass used by the movement code. It is emitted because the engine's live mass must equal `fuel_ref_weight` at the reference load; if it is not applied, every `fuel_per_km` must be multiplied by `fuel_ref_weight / (weight_old + payload)` to preserve the fuel charge.

## 8. Weak evidence and unavailable quantities

| type or group | quantity | why the evidence is weak | what is written |
|---|---|---|---|
| E175, E190, ERJ-145 | `fuel_per_km` | published sector figures imply 1.66 to 1.80 times the drag model and 1.6 to 1.8 times the flow implied by the type's range and fuel capacity; they include reserves | documented value, `ESTIMATE`; model value with factor 1.06 used for the class |
| Beech 1900D, Do 228 | `fuel_per_km` | short-sector figures imply 533 and 349 kg/h against 314 and 162 kg/h from the drag model; the Do 228 value is 21.8 per cent above the old figure | documented value, `ESTIMATE`; class factor 1.30 |
| 747-400F | `fuel_per_km` | no independent freighter sector burn; the passenger 747-400 burn is applied at a 337 t reference mass, giving a ratio of 0.87 to the model | documented value, `DERIVED`; the mass scaling supplies the freighter's higher burn in service |
| Early piston types (class PE) | all fields | L/D and BSFC are class estimates; no measured cruise flow exists; the Trimotor and Ju 52 models are 25 and 28 per cent below their capacity/range ceilings | model values, `ESTIMATE` |
| LZ 6 and LZ 10 | `fuel_per_km`, `fuel_ref_weight` | no published empty weight, fuel capacity or measured fuel burn; installed power and BSFC only | installed-power values, `ESTIMATE` |
| LZ 127 and LZ 129 | `fuel_ref_weight` | published OEW is available, but the payload and fuel load at the reference condition are not | engine-mass value, `ESTIMATE` |
| Mail monoplane | OEW, MTOW, cruise flow | no published data of any kind; the only figures are the pakset's own 0.7 t weight and 0.1 t payload, and the whole-tonne `fuel_ref_weight` cannot represent a 0.6 t reference mass | 334 mL/km and 1 t, `ESTIMATE` |
| Fokker F27-200 and F27-500 | OEW, MTOW | variant weights interpolated within the F27 family; the type page gives only the -100 | `ESTIMATE` |
| Comet 1, Comet 4B, Comet 4C | OEW, MTOW | OEW is a family estimate; only MTOW is published per variant | `ESTIMATE` |
| DC-8-10, 707-320, 707-420, 727-200 | OEW, MTOW | variant values from the family tables, not from a variant-specific datasheet | `DERIVED` with the family table named |

**Unavailable, no value written.**

- **Freighter piece-goods capacity.** The pakset piece-goods capacities of the freight variants are several times the aircraft's payload. `boeing-747-400f-piece` carries 850 units of `Bucher` at 810 kg per unit, 688.5 t, against a published payload of 112 t. The engine will load that mass, and the fuel charge will scale to it. The fuel consequence cannot be computed until the capacity is corrected; the capacity fields are outside this pass. The same defect affects the A320, 727, 747-200F and BAe 146 freight variants.
- **A physical climb correction.** The difference between the engine's climb charge and the physical
  climb is quantified in section 3.3. It is not applied yet; the engine feature that supplies the
  physical cruise altitude is specified in
  `simutrans-extended-sources/ai/ex-15/cruise-altitude.md`.
- **A freighter-specific 747-400F sector burn.** No published freighter figure was located.

## 9. Provenance

| group | OEW and MTOW | engine SFC | L/D | sector burn |
|---|---|---|---|---|
| Boeing 707, 727, 737, 747, 787 | Wikipedia type pages: `Boeing 707`, `Boeing 727`, `Boeing 737`, `Boeing 737 Classic`, `Boeing 737 Next Generation`, `Boeing 737 MAX`, `Boeing 747`, `Boeing 747-400`, `Boeing 747-8`, `Boeing 787 Dreamliner` | Wikipedia `Thrust-specific fuel consumption`, civil-engine table, and the engine-specific values stated in `air-derivation.md` section 1.2 | Wikipedia `Lift-to-drag ratio` for 747-200 (15.3), 747-400 (15.5, but 17.7 in cruise from the same page), A320 (16.3), L-1011 (14.5), Concorde (7.5 at M2); class estimates elsewhere | Wikipedia `Fuel economy in aircraft` |
| Airbus A318-A321 | `Airbus A320 family` specifications table | as above | 16.3 from the same table | `Fuel economy in aircraft` |
| ATR 42, ATR 72, BAe 146, BAC 1-11, Trident, Caravelle, Comet, CV-880/990, F27, F50, ATP | the type pages named in the `source` column of [air-values.csv](air-values.csv) | as above | class estimates | `Fuel economy in aircraft` for the ATR rows; none for the others |
| Douglas, Lockheed, Convair, Boeing piston types | the type pages | BSFC 0.45 to 0.55 lb/hp/h, the band stated in `air-derivation.md` section 1.2, with 0.58 for 1910s engines | class estimates | none |
| Airships | `LZ 127 Graf Zeppelin`, `LZ 129 Hindenburg`, `LZ 10 Schwaben`; LZ 6 has no page | BSFC 0.42 to 0.60 lb/hp/h from `air-derivation.md` | not applicable | capacity/range cross-check for LZ 127 and LZ 129 only |

Every `source` cell in [air-values.csv](air-values.csv) carries the page URL for the type, and every documented row also names `Fuel economy in aircraft`. The fuel density is 0.80 kg/L for kerosene and 0.72 kg/L for aviation gasoline, as in `air-derivation.md`. The passenger mass is 70 kg from `New/goods/goods-128.dat`. The pakset `tile_height` is 8 from `New/config/simuconf.tab`.

The engine behaviour was read in `vehicle/vehicle.cc` (`calc_fuel_consumption`, `get_fuel_aux_rate`, `get_cargo_weight`), `simconvoi.cc` (`get_fuel_medium_force`), `convoy.cc` (`calc_move`), `vehicle/air_vehicle.cc` (the climb charge and `calc_altitude_level`), `descriptor/vehicle_desc.cc` (`get_reference_fuel_per_km`, `get_fuel_ref_weight_kg`) and `descriptor/vehicle_desc.h` (the field types).

## 10. Application requirements and open questions

1. **Write a non-zero `fuel_per_kwh` on every aircraft.** Without it the engine uses the legacy charge and ignores every value in this note (section 1, finding 2). The value cancels; 1 is sufficient, and a physical value near 1.4 mL/kWh for a turbofan is equivalent.
2. **Apply the `weight` rows with the `fuel_per_km` rows, or rescale.** The two are calculated as a set (section 7).
3. **Do not apply the values before the engine's air law is confirmed on a built binary.** The gate in `consumption-recalibration.md` section 10 is the test: the A320 on a 1,900 km sector must read 1.00 and the 747-400 on an 11,000 km sector 0.99.
4. **The climb charge's altitude is now specified for the engine.** The feature is in
   `simutrans-extended-sources/ai/ex-15/cruise-altitude.md`: the `cruise_altitude_meters` and
   `cruise_altitude_feet` pak keys (the feet converted to metres in makeobj at 0.3048 m per foot),
   mapped to the visual level and used unabridged in the climb term. When it lands, the documented
   values fall by 1 to 11 per cent (section 3.3) and every row in this note must be recomputed from
   the physical column. Do not pre-apply the fall: the field does not exist yet and the present values
   are inverted from the rendering height.
5. **Open question: are the published regional-jet and small-turboprop sector figures block fuel?** The range and installed-power checks say they are. If the user confirms it, those five rows should move to the model value and the class factors become uniform.
6. **Open question: should the freighter piece-goods capacities be corrected in the same pass?** The fuel charge cannot be right while a 747-400F loads 688 t of books.
