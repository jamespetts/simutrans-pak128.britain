---
status: draft
verified: New working tree @ 2e423538d, 2026-12-04; the engine law read in
  simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md (sections 5, 12) and
  simutrans-extended-sources/ai/ex-15/cruise-altitude.md
---
# Air cruise altitude, ground fuel, air resistance and the recomputed fuel_per_km

**Covers**: the `cruise_altitude_meters`, `ground_fuel_km`, `air_resistance` and
`fuel_per_km` of the 230 aircraft and airship objects in `New/air/` (107 files),
`New/air/air192/` (16 files) and `New/air/air256/` (13 files) — 136 files in 112 type
groups.

**Companion files**: [air-altitude-ground.csv](air-altitude-ground.csv) holds one row per
object with the four values, the arithmetic, the source, the grade and a note.
[air-values.csv](air-values.csv) holds the applied `fuel_per_km` and `fuel_ref_weight` of
the 2026-12-03 pass, which this file starts from. [air-reaudit.md](air-reaudit.md) holds
the published sector burns, the reference masses and the engine law applied here.

**This pass wrote no `.dat` file.** The CSV is the proposal of record.

## Terms

- **Object**: one `obj=vehicle` block of a `.dat` file, identified by its `name`.
- **Type group**: the objects that share one airframe type and one published source.
  112 groups cover the 230 objects. A variant whose payload, reference mass or speed
  differs has its own CSV row inside the group; a variant that differs in none of them
  carries the group value.
- **Documented type**: a type with a published sector burn `b` in kilogrammes per
  kilometre over a stated sector `D` in kilometres, listed in air-reaudit section 4.
  23 groups, 49 objects.
- **Modelled type**: a type whose cruise burn was computed from the drag-thrust identity
  because no sector burn was published, listed in air-reaudit section 5. 85 groups, 175
  objects.
- **Airships**: 4 groups, 6 objects, all with `fuel_model=5` (lighter than air).
- **Reference mass** (`fuel_ref_weight`): the gross mass in tonnes at which `fuel_per_km`
  holds.
- **Fallback altitude**: the height the engine derives when no altitude key is present,
  `clamp(speed / 33, 5, 30) x 8` metres, where 8 is the pakset `tile_height` in
  `New/config/simuconf.tab`.

## 1. The four quantities and what the engine does with them

| `.dat` key | Quantity | Unit stored | When omitted |
|---|---|---|---|
| `cruise_altitude_meters` | Published typical cruising altitude of the type, not the service ceiling. Used for the visual flight level and for the climb fuel charge. | Metres, `uint16`. The feet key converts as `(feet x 3048 + 5000) / 10000`. | 0, and the engine uses the fallback altitude in both the drawing and the climb charge. |
| `ground_fuel_km` | Non-flying fuel — taxi out, take-off roll, landing roll, taxi in — expressed as the distance at which the reference cruise burn would consume the same fuel. Charged once, at departure. | Kilometres, stored in tenths, so one decimal is exact. | 0, and no ground charge is made. |
| `air_resistance` | Quadratic drag coefficient of the aircraft at the reference mass: the coefficient that makes `cf x v^2` equal the thrust required in cruise. | Hundredths of a newton per (metre per second) squared. A written 61 is 0.61 N/(m/s)^2. | 0. The engine then computes a reference force of 0, and the specific consumption derived from `fuel_per_km` divides by it: a non-zero value is required for an air object to charge any fuel. |
| `fuel_per_km` | Fuel burnt per kilometre in cruise at the reference mass. | Millilitres per kilometre: kerosene at 0.80 kg/L for `turbine`, aviation gasoline at 0.72 kg/L for `petrol`, diesel oil at 0.80 kg/L for the one diesel airship. | 0, and the object charges no fuel. |

The engine charges, over a sector of `D` kilometres:

```
q x D                       cruise, at the reference mass
+ q x K                     one climb charge
+ q x T                     one ground charge
K = 0.65 x (L/D)_engine x (h + v^2 / (2 g)) / 1000   kilometres
T = ground_fuel_km
```

`(L/D)_engine` is 17 for `engine_type=turbine` and 14 for every other engine type. It is
a fixed engine default, not the type's aerodynamic ratio, so it is also the value used in
the inversion of section 2.4. `h` is `cruise_altitude_meters`, `v` the type's `speed` in
metres per second and `g` 9.80665 m/s². A `fuel_model=5` object takes no climb charge.

The engine derives the specific consumption from `fuel_per_km` and the reference force:
`specific consumption = fuel_per_km x 3600 / (cf x v^2)`. Changing `air_resistance`
therefore does not change the fuel charge at the reference mass and speed; it changes
acceleration, the maximum-speed solve, braking distance and the charge at other speeds.

## 2. Method

### 2.1 Cruise altitude

The rule, applied in this order:

1. **Published cruise altitude** — an altitude the source states as a cruise condition
   (for example "cruise at 26,000 ft"). Written as published, converted to metres. Grade
   `DERIVED`, confidence `medium`, except Concorde at `high` (the published figure is the
   type's maximum cruising altitude, 18,300 m).
2. **Published service ceiling** — used when no cruise altitude is published for the
   type. Written as published, converted to metres. 150 objects. Grade `ESTIMATE`,
   confidence `low`, because a ceiling is a different quantity from a typical cruise
   altitude. The note on every such row says so. This is the fallback that
   `simutrans-extended-sources/ai/ex-15/cruise-altitude.md` section 2 permits, taken
   because the alternative — no key — leaves the object at the fallback altitude of a few
   hundred metres. The ATR 42 takes the 7,600 m ceiling published for the ATR 72, which
   shares its wing; the ATR 42 page states none.
3. **Family or type analogue** — where the type's own page states neither a cruise
   altitude nor a ceiling, the figure published for the type it was derived from: the
   747-400's 35,000 ft for the 747-100, -200 and -200F, the Caravelle's 11,500 m for the
   Super Caravelle, the DC-7's 6,584 m for the DC-7C, and the LZ 127's 198 m for the other
   three airships. 15 objects. Grade `ESTIMATE`, confidence `very low`.
4. **Nothing** — no key written. 17 objects.

The consequence of using a ceiling is bounded and does not corrupt a documented sector
burn: the inversion of section 2.4 uses the same `h` that the engine will use, so
`q x (D + K + T)` still equals the published sector burn. What changes is the split
between cruise and climb, and, for the modelled types, the sector total. A ceiling 2,000 m
above the true cruise altitude raises `K` by 22.1 kilometres at L/D 17 and by 18.2
kilometres at L/D 14 — 1.1 per cent of a 1,900 km sector, 0.2 per cent of an 11,000 km
sector.

### 2.2 Ground fuel

```
ground_fuel_km = 0.12 x v(km/h) x t_ground / 60
t_ground = 20 minutes for engine_type=turbine, 12 minutes for every other engine type
```

This is the air re-audit's formula: 0.12 is the cruise hourly burn as a fraction of the
per-kilometre burn at cruise speed, and the two ground times cover taxi out, take-off
roll, landing roll and taxi in. No measured taxi time or distance was found for any type,
so every row is the formula. Grade `DERIVED`, and the basis is a stated assumption about
ground time rather than a measurement.

### 2.3 Air resistance

```
air_resistance = 100 x (W_ref x g / (L/D)) / v^2
```

`W_ref` is the object's `fuel_ref_weight` in kilogrammes, `v` the object's `speed` in
metres per second, and `L/D` 17 for `turbine` and 14 for every other engine type, with one
type-specific value: 7.5 for Concorde, the published supersonic cruise ratio. The result is
the drag coefficient at the reference condition: `cf x v^2` equals the thrust required to
hold the reference mass at cruise speed. It includes the induced drag at that condition,
so it is the total-drag coefficient, not the bare zero-lift area; the engine's linear mass
scaling is its approximation of the induced part.

Four airship groups (six objects) take a different derivation, because a hull obtains no
lift from wings and the identity has no meaning for it: the coefficient is set from the
thrust that the object's own published cruise burn buys,

```
P(kW)       = (fuel_per_km x v(km/h) / 1000 x density kg/L) / 0.2736 kg/kWh
thrust(kN)  = P x 0.80 / v(m/s)
air_resistance = 100 x thrust / v^2
```

with 0.45 lb/hp/h (0.2736 kg/kWh), inside the 0.42-0.60 lb/hp/h band used in air-reaudit
section 1.2, 0.80 the propeller efficiency, and the fuel density 0.72 kg/L for petrol and
0.80 kg/L for diesel. The result is the drag that the fuel actually pays for, so the charge
and the movement agree. Grade `ESTIMATE`: no measured hull drag coefficient was located.

### 2.4 fuel_per_km for the real climb

For a documented type the engine's three terms must sum to the published sector burn,
`b x D` kilogrammes, or `b x D x 1250` millilitres at 0.80 kg/L. Hence

```
q_new = b x 1250 x D / (D + K_new + T)
```

`K_new` uses the published altitude of section 2.1 in place of the fallback altitude the
2026-12-03 values were inverted at. The applied value of each object already carries the
mass ratio `fuel_ref_weight_object / W_ref_type`, so the CSV rescales the applied value
directly:

```
q_new = q_old x (D + K_old + T) / (D + K_new + T)
```

`K_old` is the same expression evaluated at the fallback altitude. The two forms agree to
within the rounding of the whole-tonne `fuel_ref_weight` for 39 of the 49 objects. For the
other ten — the four ATR 42-500 objects, the two ATR 72-500 objects, the two Do 228 objects
and the two Beech 1900D objects — the applied value sits 1.2 to 2.5 per cent above the `b`
form, and the applied value is kept as the base so that this pass changes the climb term
only. Their preserved sector total is therefore 1.2 to 2.5 per cent above the published
burn; the reason is in open question 9.

**Modelled types are not inverted.** Their `fuel_per_km` is the drag-thrust cruise flow at
the reference mass, not an average over a sector: `b` does not exist for them, and treating
`q/1250` as `b` would return `q` unchanged by construction. Their sector total therefore
rises by `(K_new - K_old) x q` — the climb charge the old rendering-height model
understated — and no cruise value is reduced to make room for it. The CSV states that rise
per object.

## 3. Classes

The class codes are those of air-reaudit section 5.2. `obj` counts objects, `groups`
counts type groups.

| Class | Aircraft | obj | groups | Cruise altitude written, m |
|---|---|---:|---:|---|
| `LJ` | Large widebody jet, over 250 t | 15 | 6 | 10,668 (747-400, -400F, -100, -200, -200F); 13,137 (747-8) |
| `WJ` | Widebody jet, 120-250 t | 11 | 6 | 12,802 (TriStar 1); 13,106 (TriStar 200, 500); 13,137 (787) |
| `NJM` | Modern narrowbody jet, 45-120 t | 27 | 12 | 7,925 (737-300, -400); 11,887 (737-700, -800, -900); 11,918 (A318-A321); 12,497 (737 MAX) |
| `NJE` | Early jet, 20-160 t | 52 | 24 | 10,668 (BAC 1-11, BAe 146, Trident, CV-880, CV-990); 11,500 (Caravelle); 11,582 (VC10); 12,802 (707, Comet); none (727, DC-8) |
| `RJ` | Regional jet, 15-45 t | 3 | 3 | 11,278 (ERJ-145); 12,497 (E175, E190) |
| `SUP` | Supersonic | 1 | 1 | 18,300 (Concorde) |
| `TPL` | Large turboprop, over 15 t | 36 | 15 | 4,572 (Vanguard); 4,575 (ATP); 6,706 (Britannia); 7,600 (ATR 42, ATR 72); 7,620 (F50, Viscount); 8,656 (L-188); none (F27) |
| `TPS` | Small turboprop, 5-10 t | 10 | 4 | 7,620 (Beech 1900C/D, Metro, Do 228) |
| `TPLT` | Light turboprop, under 5 t | 4 | 3 | 5,730 (Otter); 7,620 (Twin Otter); 9,144 (King Air 200) |
| `P` | Piston airliner, 10-70 t | 33 | 16 | 1,524 to 9,754, type by type (section 5) |
| `PE` | Early piston, under 10 t | 32 | 18 | 914 to 7,925, type by type (section 5) |
| `AIR` | Airship, lighter than air | 6 | 4 | 198 |

## 4. The 23 documented types

`b` is the published sector burn and `D` the published sector, both from air-reaudit
section 4. `q` is the applied `fuel_per_km` of the objects in the group, before and after;
where a group has variants at different reference masses the pairs are listed in ascending
order.

| Type | obj | b kg/km | D km | altitude m | q old -> new | change |
|---|---:|---:|---:|---:|---|---:|
| Airbus A319 | 2 | 2.93 | 1900 | 11918 | 3523 -> 3305, 3727 -> 3497 | -6.2 |
| Airbus A320 | 5 | 3.13 | 1900 | 11918 | 3778 -> 3544, 3980 -> 3734, 4250 -> 3987, 4520 -> 4241 | -6.2 |
| Airbus A321 | 2 | 3.61 | 1900 | 11918 | 4371 -> 4101, 4573 -> 4290 | -6.2 |
| ATR 42-500 | 4 | 1.26 | 560 | 7600 | 1497 -> 1312, 1697 -> 1488 | -12.4 / -12.3 |
| ATR 72-500 | 2 | 1.55 | 560 | 7600 | 1843 -> 1616, 1945 -> 1705 | -12.3 |
| Beech 1900D | 2 | 1.00 | 419 | 7620 | 1096 -> 927, 1279 -> 1082 | -15.4 |
| Boeing 737-300 | 2 | 3.49 | 939 | 7925 | 4069 -> 3749, 4258 -> 3923 | -7.9 |
| Boeing 737-700 | 2 | 3.21 | 930 | 11887 | 3740 -> 3311, 3896 -> 3449 | -11.5 |
| Boeing 737-800 | 2 | 3.59 | 930 | 11887 | 4165 -> 3687, 4319 -> 3824 | -11.5 |
| Boeing 737-900ER | 2 | 3.83 | 930 | 11887 | 4477 -> 3964, 4705 -> 4166 | -11.5 |
| Boeing 737 MAX 7 | 2 | 3.39 | 1100 | 12497 | 4025 -> 3605, 4166 -> 3731 | -10.4 |
| Boeing 737 MAX 8 | 2 | 3.04 | 1220 | 12497 | 3587 -> 3244, 3773 -> 3413 | -9.6 / -9.5 |
| Boeing 737 MAX 9 | 2 | 3.30 | 1220 | 12497 | 3929 -> 3554, 4122 -> 3728 | -9.6 / -9.5 |
| Dornier Do 228 | 2 | 0.94 | 560 | 7620 | 1042 -> 912, 1251 -> 1094 | -12.5 |
| Embraer E175 | 1 | 2.80 | 1120 | 12497 | 3327 -> 2984 | -10.3 |
| Embraer E190 | 1 | 3.24 | 1124 | 12497 | 3863 -> 3467 | -10.3 |
| Embraer ERJ-145 | 1 | 1.55 | 1107 | 11278 | 1835 -> 1662 | -9.4 |
| Boeing 787-10 | 1 | 6.12 | 10240 | 13137 | 7584 -> 7480 | -1.4 |
| Boeing 787-8 | 2 | 5.38 | 8610 | 13137 | 6664 -> 6556, 6875 -> 6764 | -1.6 |
| Boeing 787-9 | 2 | 5.63 | 9208 | 13137 | 6987 -> 6881, 7357 -> 7246 | -1.5 |
| Boeing 747-400 | 2 | 11.11 | 11000 | 10668 | 13793 -> 13651, 14357 -> 14209 | -1.0 |
| Boeing 747-400F | 3 | 11.11 | 11000 | 10668 | 11212 -> 11096, 13790 -> 13648 | -1.0 |
| Boeing 747-8 | 3 | 10.54 | 11000 | 13137 | 13103 -> 12936, 17759 -> 17533 | -1.3 |

**The sector burn is preserved.** Three checks, each `q x (D + K + T)` against `b x D`:

| Type | q x (D + K + T) | published b x D | difference |
|---|---:|---:|---:|
| Airbus A320 | 5,938.6 kg | 5,947 kg | -0.14 per cent |
| Boeing 737-800 | 3,321.0 kg | 3,339 kg | -0.54 per cent |
| Boeing 747-400 | 122,202.7 kg | 122,210 kg | -0.01 per cent |

The residual is the whole-tonne rounding of `fuel_ref_weight` described in air-reaudit
section 2.3, not an error in the inversion.

**Why the values fall by 1 to 15 per cent.** The old values charged a climb at the fallback
altitude, a few hundred metres; the published altitude is 7,600 to 13,137 m, so the climb
term grows from 8-38 kilometres to 92-180 kilometres and the cruise term shrinks to keep
the sector total. The fall is largest on the shortest sectors — 15.4 per cent for the Beech
1900D on 419 km, 12.5 per cent for the Do 228 on 560 km — and smallest on the longest, 1.0
per cent for the 747-400 on 11,000 km.

**One group of the 23 does not preserve its published sector burn.** The two 747-400F
freight variants carry 13,648 and 11,096 mL/km at reference masses of 337 t and 274 t, where
`b x 1250 x D / (D + K + T) x W_ref / 269.02` gives 17,102 and 13,905. Both therefore
reproduce 0.80 of the published burn at their own reference mass, because the 2026-12-03
pass applied the passenger aircraft's sector burn to the freighter without the mass ratio,
a choice that air-reaudit section 4 describes and accepts. This pass rescales them for the
climb only, so the anomaly is preserved rather than silently changed; open question 10
states the corrected figures.

**One correction to air-reaudit section 3.3.** That table's physical-altitude column for
the ATR 42-500 uses L/D 14 (76.4 km) on a `turbine` type. The engine uses 17 for turbine,
so `K` at 7,600 m is 92.8 km and the fall is 12.3 per cent, not the 10.5 per cent stated
there. The A320, 737-800 and 747-400 rows of that table use 17 and are unaffected.

Five documented groups keep the `ESTIMATE` grade for `fuel_per_km` because their published
sector figures fail the range and installed-power test (air-reaudit section 8): E175, E190,
ERJ-145, Beech 1900D and Do 228. The other eighteen are `DERIVED`.

## 5. The 85 modelled types

`q` is unchanged for every row of this table, for the reason in section 2.4. `D` is the
design range used as the reference sector. In the last column, `p` marks a published cruise
altitude, `c` a published service ceiling, `f` a family or type analogue, `-` no value.

| Type | Class | obj | D km | altitude m | air_resistance | alt |
|---|---|---:|---:|---:|---|---|
| Mail monoplane | PE | 1 | 1000 | - | 142 | - |
| Aero Commander 500 | PE | 2 | 850 | 5913 | 26 | c |
| Aero Commander 681 | PE | 1 | 1480 | 5913 | 27 | c |
| Airbus A318 | NJM | 2 | 5700 | 11918 | 61-63 | c |
| Airspeed Ambassador | P | 1 | 885 | 6096 | 109 | p |
| ATR 42-300 | TPL | 4 | 885 | 7600 | 48-59 | c |
| ATR 72-200 | TPL | 4 | 1528 | 7600 | 66-78 | c |
| BAC One-Eleven 200 | NJE | 1 | 1340 | 10668 | 34 | c |
| BAC One-Eleven 500 | NJE | 1 | 2744 | 10668 | 50 | c |
| BAe 146 | NJE | 5 | 2909 | 10668 | 42-51 | c |
| British Aerospace ATP | TPL | 2 | 1480 | 4575 | 74-78 | p |
| Beechcraft Model 18 | PE | 2 | 2460 | 7925 | 41 | c |
| Beech 1900C | TPS | 2 | 707 | 7620 | 21 | c |
| Boeing 247 | PE | 2 | 1200 | 7742 | 49-59 | c |
| Boeing 307 Stratoliner | P | 1 | 2816 | 5334 | 136 | p |
| Boeing 377 Stratocruiser | P | 1 | 3650 | 9754 | 202 | c |
| Boeing 727-100 | NJE | 5 | 4300 | - | 60-69 | - |
| Boeing 737-100 | NJE | 2 | 2855 | 11278 | 44-46 | c |
| Boeing 737-200 | NJE | 2 | 3520 | 11278 | 49-51 | c |
| Boeing 737-400 | NJM | 2 | 3630 | 7925 | 59-60 | p |
| Bristol Britannia | TPL | 1 | 6037 | 6706 | 138 | p |
| Bristol 170 Freighter | P | 5 | 2140 | 1524 | 239-281 | p |
| Convair 880 | NJE | 2 | 4430 | 10668 | 43-44 | p |
| Convair 990 | NJE | 2 | 4430 | 10668 | 75-77 | p |
| Grumman Albatross | P | 2 | 1630 | 6553 | 95-111 | c |
| de Havilland Comet 1 | NJE | 1 | 2414 | 12802 | 54 | p |
| de Havilland Comet 4 | NJE | 2 | 5190 | 12802 | 58-62 | p |
| de Havilland Comet 4B | NJE | 2 | 4023 | 12802 | 49-52 | p |
| de Havilland Comet 4C | NJE | 2 | 6900 | 12802 | 67-70 | p |
| de Havilland Canada Otter | TPLT | 1 | 1520 | 5730 | 72 | c |
| Douglas DC-4 / C-54 | P | 4 | 4050 | 3048 | 211-259 | p |
| Douglas DC-2 | PE | 2 | 1750 | 2438 | 71-81 | p |
| Douglas DC-3 | PE | 2 | 2400 | 7071 | 106-127 | c |
| Douglas DC-3A | PE | 2 | 2400 | 7071 | 82-98 | c |
| Douglas DC-6 | P | 2 | 4800 | 6675 | 123-127 | c |
| Douglas DC-6A | P | 3 | 5460 | 6675 | 152 | c |
| Douglas DC-6B | P | 1 | 4830 | 7620 | 138 | c |
| Douglas DC-7 | P | 2 | 5737 | 6584 | 144-150 | p |
| Douglas DC-7C | P | 2 | 9012 | 6584 | 186-195 | f |
| de Havilland Dragon Rapide | PE | 2 | 895 | 5090 | 40 | c |
| Fairchild Metro | TPS | 4 | 1100 | 7620 | 17 | c |
| Fokker F27-100 | TPL | 2 | 2600 | - | 63-70 | - |
| Fokker F27-200 | TPL | 1 | 2600 | - | 50 | - |
| Fokker F27-500 | TPL | 2 | 1315 | - | 53 | - |
| Fokker 50 | TPL | 2 | 2055 | 7620 | 65-69 | c |
| Ford Trimotor | PE | 2 | 885 | 5029 | 93 | c |
| Handley Page O/400 | PE | 2 | 1120 | 2591 | 264 | c |
| Handley Page W.8b | PE | 2 | 1120 | 3962 | 242 | c |
| Hawker Siddeley Trident 1C | NJE | 2 | 3259 | 10668 | 43-44 | c |
| Hawker Siddeley Trident 2E | NJE | 2 | 4300 | 10668 | 48-51 | c |
| Hawker Siddeley Trident 3B | NJE | 2 | 3597 | 10668 | 54-56 | c |
| Junkers Ju 52 | PE | 1 | 950 | 914 | 129 | p |
| Junkers F 13 | PE | 2 | 1200 | 5000 | 35-71 | c |
| Junkers W 34 | PE | 2 | 900 | 6300 | 50 | c |
| Beechcraft King Air 200 | TPLT | 2 | 3658 | 9144 | 14-17 | c |
| Lockheed Model 10 Electra | PE | 1 | 1150 | 6477 | 39 | c |
| Lockheed L-188 Electra | TPL | 2 | 2709 | 8656 | 72-74 | c |
| Lockheed L-188C Electra | TPL | 2 | 3450 | 8656 | 74-78 | c |
| Lockheed L-049 Constellation | P | 2 | 6392 | 6888 | 197-205 | p |
| Lockheed L-1049C | P | 2 | 8288 | 6888 | 209-220 | p |
| Lockheed L-1049G | P | 2 | 8700 | 6888 | 170-179 | p |
| Lockheed L-1649 Starliner | P | 2 | 9945 | 7224 | 325-333 | c |
| Lockheed Orion | PE | 2 | 1159 | 6706 | 23 | c |
| Lockheed Vega | PE | 2 | 1165 | 5791 | 22 | c |
| Sud Aviation Caravelle | NJE | 2 | 1700 | 11500 | 44-45 | c |
| Super Caravelle | NJE | 2 | 2650 | 11500 | 49-50 | f |
| de Havilland Canada Twin Otter | TPLT | 1 | 1233 | 7620 | 39 | c |
| Vickers Vanguard | TPL | 6 | 2945 | 4572 | 88-107 | p |
| Vickers VC.1 Viking | P | 1 | 2740 | 7620 | 111 | c |
| Vickers Viscount 757 | TPL | 1 | 2220 | 7620 | 75 | c |
| Vickers Viscount 802 | TPL | 1 | 2220 | 7620 | 72 | c |
| Concorde | SUP | 1 | 7223 | 18300 | 42 | p |
| Boeing 707-120 | NJE | 2 | 5037 | 12802 | 78-81 | c |
| Boeing 707-320C | NJE | 1 | 5400 | 12802 | 96 | c |
| Boeing 707-420 | NJE | 2 | 6940 | 12802 | 94-97 | c |
| Boeing 727-200 | NJE | 5 | 3500 | - | 67-85 | - |
| Douglas DC-8-10 | NJE | 1 | 6960 | - | 85 | - |
| Lockheed TriStar 1 | WJ | 2 | 5760 | 12802 | 143-151 | c |
| Lockheed TriStar 200 | WJ | 2 | 6820 | 13106 | 151-160 | c |
| Lockheed TriStar 500 | WJ | 2 | 9905 | 13106 | 161-167 | c |
| Vickers VC10 | NJE | 2 | 8112 | 11582 | 83-85 | p |
| Vickers Super VC10 | NJE | 2 | 7600 | 11582 | 84-86 | p |
| Boeing 747-100 | LJ | 2 | 9800 | 10668 | 234-239 | f |
| Boeing 747-200 | LJ | 2 | 12690 | 10668 | 267-273 | f |
| Boeing 747-200F | LJ | 3 | 12690 | 10668 | 294-338 | f |

## 6. The airships

| Type | obj | altitude m | air_resistance | fuel_per_km |
|---|---:|---:|---:|---:|
| LZ 6 | 1 | 198 | 1145 | 571 |
| LZ 10 Schwaben | 2 | 198 | 1922 | 959 |
| LZ 127 Graf Zeppelin | 2 | 198 | 2760 | 3846 |
| LZ 129 Hindenburg | 1 | 198 | 2307 | 3852 |

`fuel_model=5` takes no wing-lift climb charge, so `K` is 0 and the `fuel_per_km` values of
air-reaudit section 6 stand unchanged. The altitude affects the drawing only for these
objects; 198 m is the LZ 127's published 650 ft normal cruising altitude, and the other
three take it as a class figure. The `air_resistance` derivation is in section 2.3. The
`fuel_ref_weight` of every airship is the engine mass (5 t plus payload), not the physical
mass, so the coefficient is derived from thrust and does not depend on it.

## 7. Grades and coverage

| Value | Rows | Grade | Confidence |
|---|---:|---|---|
| `cruise_altitude_meters` | 213 | 48 `DERIVED` (published cruise altitude), 150 `ESTIMATE` (ceiling), 15 `ESTIMATE` (analogue) | medium, low, very low |
| `ground_fuel_km` | 230 | `DERIVED` | medium |
| `air_resistance` | 230 | 224 `DERIVED`, 6 `ESTIMATE` (airships) | medium, low |
| `fuel_per_km` | 230 | 163 `DERIVED`, 67 `ESTIMATE` | medium, low |

The row `grade` is the lowest of its four values, so a row reads `ESTIMATE` when only its
altitude is one. Counts: 48 rows `DERIVED`, 165 `ESTIMATE`, 17 `UNAVAILABLE`.

`fuel_per_km` moves on 49 objects — every object of the 23 documented groups — and is
unchanged on 181. Of the 67 `ESTIMATE` rows, 7 are the five weak documented groups
(E175, E190, ERJ-145, Beech 1900D, Do 228), 54 are modelled types, and 6 are airships. The
modelled groups carry `ESTIMATE` where air-reaudit section 8 says so (the early piston
class, the Ford Trimotor, the Ju 52, the mail monoplane, and the piston airliners whose L/D
and BSFC are class estimates), and `DERIVED` elsewhere.

**The 17 objects with no altitude.** No key is written for them, the engine keeps the
fallback altitude, and their `fuel_per_km` is unchanged, so their sector burn is preserved
as it was:

| Type | obj | page |
|---|---:|---|
| Boeing 727-100 | 5 | `Boeing 727` states no cruise altitude and no ceiling |
| Boeing 727-200 | 5 | as above |
| Douglas DC-8-10 | 1 | `Douglas DC-8` states no ceiling |
| Fokker F27-100 | 2 | `Fokker F27 Friendship` states no ceiling |
| Fokker F27-200 | 1 | as above |
| Fokker F27-500 | 2 | as above |
| Mail monoplane | 1 | no published data of any kind |

## 8. Sources

Every row's `source` column carries the Wikipedia type page used, except the mail
monoplane, for which no published data of any kind exists. The figures taken from each page
are: the service ceiling from the specifications table or infobox; where present, the
altitude at which the page quotes the type's cruise speed ("cruise at 26,000 ft"), or the
"cruise altitude" row; and, for the 747-400, the 35,000 ft cruise altitude stated in the
article text. The pages used:

`Airbus A320 family`, `ATR 42`, `ATR 72`, `Aero Commander 500 family`,
`Airspeed Ambassador`, `BAC One-Eleven`, `Beechcraft 1900`, `Beechcraft King Air`,
`Beechcraft Model 18`, `Boeing 247`, `Boeing 307 Stratoliner`, `Boeing 377 Stratocruiser`,
`Boeing 707`, `Boeing 727`, `Boeing 737`, `Boeing 737 Classic`,
`Boeing 737 Next Generation`, `Boeing 737 MAX`, `Boeing 747`, `Boeing 747-400`,
`Boeing 747-8`, `Boeing 787 Dreamliner`, `Bristol Britannia`, `Bristol Freighter`,
`British Aerospace 146`, `British Aerospace ATP`, `Concorde`, `Convair 880`, `Convair 990`,
`De Havilland Comet`, `De Havilland Canada DHC-3 Otter`,
`De Havilland Canada DHC-6 Twin Otter`, `De Havilland Dragon Rapide`, `Dornier 228`,
`Douglas DC-2`, `Douglas DC-3`, `Douglas DC-4`, `Douglas DC-6`, `Douglas DC-7`,
`Douglas DC-8`, `Embraer E-Jet family`, `Embraer ERJ family`,
`Fairchild Swearingen Metroliner`, `Fokker 50`, `Fokker F27 Friendship`,
`Ford Trimotor`, `Grumman HU-16 Albatross`, `Handley Page Type O`, `Handley Page Type W`,
`Hawker Siddeley Trident`, `Junkers F 13`, `Junkers Ju 52`, `Junkers W 34`,
`Lockheed Constellation`, `Lockheed L-1011 TriStar`, `Lockheed L-1649 Starliner`,
`Lockheed L-188 Electra`, `Lockheed Model 9 Orion`, `Lockheed Model 10 Electra`,
`Lockheed Vega`, `LZ 127 Graf Zeppelin`, `Sud Aviation Caravelle`, `Vickers VC.1 Viking`,
`Vickers VC10`, `Vickers Vanguard`, `Vickers Viscount`.

The published sector burns, the reference masses, the class calibration and the engine law
come from [air-reaudit.md](air-reaudit.md) sections 2 to 6, which names its own sources.
The passenger mass of 70 kg is `New/goods/goods-128.dat`; the fuel densities and the
kilogrammes-to-millilitres factor of 1250 are air-reaudit section 3.1.

## 9. Open questions

1. **Where the ceiling stands in for a cruise altitude.** 150 objects carry a published
   ceiling and 15 a family analogue. If the user prefers the engine fallback to a ceiling,
   those rows are the ones to blank, and their `fuel_per_km` must then be re-inverted at
   the fallback altitude. The opposite — a published cruise altitude for each type — needs
   the type's flight manual or an operator document, which this pass did not find.
2. **The 17 objects with no altitude.** The Boeing 727, the Douglas DC-8 and the Fokker F27
   are the large gaps: their type pages state neither a cruise altitude nor a ceiling. A
   type certificate data sheet gives a maximum operating altitude for each, which is a
   ceiling and would take the same `ESTIMATE` grade as the other ceiling rows.
3. **The A320 family figure.** 11,918 m is the published 39,100 ft ceiling. The engine
   specification's worked level uses 11,300 m and the air re-audit's climb table 11,000 m.
   The difference raises `K` by 6.8 and 10.1 kilometres and the A320's `fuel_per_km` by
   0.34 and 0.51 per cent; the sector burn stays at 1.00 in every case.
4. **Type-specific L/D for air resistance.** Published values exist for five types
   (747-200 15.3, 747-400 15.5 and 17.7 in cruise, A320 16.3, L-1011 14.5) but all but the
   17.7 are maximum L/D rather than cruise ratios, so mixing them would make the fleet
   inconsistent. Only Concorde's 7.5 is used, because the supersonic ratio is far from the
   default and is quoted at the cruise condition.
5. **The airship drag coefficient.** Derived from thrust, not from a measured hull
   coefficient. A published `Cd` on hull volume to the two-thirds power for the LZ 127 or
   LZ 129 would replace the ESTIMATE.
6. **Ground time.** 20 and 12 minutes are the air re-audit's assumptions, not measurements.
   An airport's taxi-time statistics by type would replace them; the term is 1 to 5 per cent
   of a short sector's fuel.
7. **Modelled types and the climb charge.** The sector total of every modelled type rises by
   `(K_new - K_old) x q`: 0 to 11.7 per cent of the design-range sector fuel, the largest
   values on the short-range types (Beech 1900C 11.7 per cent on 707 km, ATR 42-300 9.4 per
   cent on 885 km) and 1.0 to 2.6 per cent on the widebodies. If the user wants the modelled
   types to keep their old sector totals instead, their `fuel_per_km` must be divided by
   `(D + K_new + T) / (D + K_old + T)`, which is a different reading of the same formula and
   is not applied here.
8. **The read-when key.** This document is a child of [consumption-recalibration](consumption-recalibration.md)
   section 7 and of [air-reaudit](air-reaudit.md); the index entry is for the user to
   approve with the rest of the document.
9. **Ten applied values sit above their own `b` inversion.** The four ATR 42-500, two
   ATR 72-500, two Do 228 and two Beech 1900D objects carry a `fuel_per_km` 1.2 to 2.5 per
   cent above `b x 1250 x D / (D + K_old + T)`. All four types are `ESTIMATE` rows with a
   published sector figure that fails the range test (air-reaudit section 8), so the
   discrepancy is inside their stated uncertainty. Re-deriving from `b` would move them and
   is not done here.
10. **The 747-400F reference mass.** At 337 t and 274 t the two freighter variants carry
    13,648 and 11,096 mL/km, which reproduce 0.80 of `b x D` at their own reference mass;
    the mass-scaled figures are 17,102 and 13,905. The discrepancy belongs to the engine's
    missing fuel mass (air-reaudit section 2.2), not to the climb, and correcting it here
    would move one group by 25 per cent while every other group stays put.
11. **The freight payloads.** The piece and cool variants of the A320, 727, 747-200F,
    747-400F and BAe 146 carry piece-goods capacities several times the published payload
    (air-reaudit section 8), so their `fuel_ref_weight` and therefore their fuel scale to a
    mass the airframe cannot carry. The values here inherit that; the capacity fields are
    outside this pass.
12. **Duplicate `air_resistance` on the Lockheed Orion.** The two objects of
    `air/lockheed-orion.dat` carry the key twice, 23 and an older 67. The older value is
    not the lift-to-drag coefficient of any plausible airframe at that mass and speed, and
    the duplicate must be removed before the next build; 23 is the value in this file.
