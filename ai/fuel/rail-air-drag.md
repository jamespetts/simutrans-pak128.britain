---
status: draft
verified: New working tree @ 2026-12-04, parsed from the .dat files on that date; engine aggregation from
  simutrans-extended-sources/ai/ex-15/consist-drag.md, 2026-12-04; first version derived and applied
  2026-12-04; streamlined classes recalibrated 2026-12-04
---
# Air drag for rail vehicles

**Covers**: every live vehicle object whose `waytype` is `track`, `tram_track`,
`narrowgauge_track` or `maglev_track` in `New/trains/`, `New/trams/`, `New/narrowgauge/`,
`New/maglev/` and `New/london-underground/`: 2,391 objects. It states the `air_resistance`
value each object should carry, the arithmetic that produces it, and the checks against
published measured train drag. The values are in [rail-air-drag.csv](rail-air-drag.csv).

The CSV also contains 124 rows for `New/livery-trains/`, which is **fully deprecated**
`[USER-DIRECTION:2026-12-04]`: it is not in `New/Makefile`, is not compiled, and is not
included in the live coverage count. Those rows are retained only as a record and must not be
applied to a live build.

**Status**: the first version was applied to the pakset. This revision changes 30 rows - the nine
Class 390 cars, the Class 91 and its three livery variants, the nine Mk4 coaches and the eight
driving van trailers. At the time of writing, those 30 objects in the `.dat` files carried an
**intermediate** set of values (390, 405, 412, 390 and 367) that match an earlier draft of this
revision rather than the final values in the CSV (396, 401, 417, 387 and 373); the other 2,485
objects matched the CSV. The final values are therefore **not yet applied**, and the 30 rows need
re-applying from [rail-air-drag.csv](rail-air-drag.csv).

## 1. What the field is

`air_resistance` is a per-vehicle pak key read by both the movement code and the fuel charge. It
holds an integer in hundredths of a newton per metre per second squared; the engine multiplies it
by `0.01` and uses the result as the coefficient `cf` of a quadratic speed term
`F = ... + cf * v^2`, with `v` in metres per second. The field is the **drag area**:

```
cf     = 0.5 * rho * Cd * A = 0.6125 * CdA       [N / (m/s)^2]
stored = round(cf * 100) = round(61.25 * CdA)
```

`rho` is 1.225 kg/m3, `Cd` the dimensionless drag coefficient and `A` the frontal area in square
metres; the product `CdA` has the unit m2. A stored 306 is `cf 3.06`, a drag area of 5.00 m2. A
consist's coefficient is the **leading** vehicle's value plus 20 per cent of the sum of every
**trailing** vehicle's value, `cf_consist = cf_lead + 0.20 * sum(cf_trailing)`, where the factor is
`trailing_drag_percent_track = 20` in `simuconf.tab` and models wake interference. The rule and the
setting are specified in `simutrans-extended-sources/ai/ex-15/consist-drag.md`; the field's
registered definition is in [evidence-standards](../evidence-standards.md).

**What the value is not.** It is not the vehicle's share of a formation's drag and it is not a
movement tuning value. Every value below is a **standalone drag area**: the drag the vehicle would
have running alone as a complete one-vehicle train, with a leading face and a trailing wake. The
consist formula reads that value in full when the vehicle leads and at one fifth when it trails.

## 2. Method

### 2.1 The decomposition

The class value is the aerodynamic resistance term of the Davis equation computed by the
**Armstrong and Swift** method (Armstrong and Swift 1990, as reproduced in Rochard and Schmid 2000,
equation 4b):

```
cf = 0.6125  * Cx * S          head and tail pressure drag
   + 0.00197 * p * L           skin friction over the body
   + 0.0021  * p * l_g         one inter-vehicle gap
   + 0.2061  * Cx_b * N_b      bogie and underfloor drag
   + 0.2566  * N_p             pantograph
```

| symbol | meaning | how it was set |
|---|---|---|
| `Cx` | head and tail drag coefficient, on the frontal area | class value by nose and body shape; the weakest input, see section 9 |
| `S` | frontal area, m2 | `0.85 * w * h`, the envelope for width `w` and height `h` with a rounded roof |
| `p` | wetted perimeter, m | `0.92 * 2 * (w + h)` |
| `L` | body length, m | the class's published length |
| `l_g` | inter-vehicle gap, m | 0.6 m, a gangwayed British coupling |
| `Cx_b` | bogie drag coefficient | 0.60 pre-1970, 0.45 to 0.55 later; Rochard and Schmid give 0.6 as typical of British suburban EMUs and 0.1 to 0.6 as the range |
| `N_b` | bogies | 1 for a four-wheel wagon, 2 for bogie stock, 3 for a six-wheel coach |
| `N_p` | pantographs | 1 for an electric locomotive, 0 elsewhere |

The five coefficients are published and reproduced in two independent places (Rochard and Schmid
2000; Mariscotti and Boschetti 2012). The method was written for British loading-gauge electric
multiple units and validated against full-scale run-down data for the Class 373 Eurostar; Rochard
and Schmid report that it over-predicts that train by 10 to 20 per cent, depending on the bogie
coefficient used.

`w`, `h` and `L` are the class's nominal body dimensions. Only the Mk1 coach has its dimensions read
from a fetched primary record here: 2.82 m overall width, 3.90 m overall height, 19.66 m body length
(BR Vehicle Diagram Book 200 as transcribed by the LTSV design record, and the Wikipedia Standard
Corridor infobox). Every other class takes the published bodyshell figures for the type; those are
part of the estimate, not a measurement of the object, and a 5 per cent error in `w` or `h` moves
the stored value by about 5 per cent.

### 2.2 Class assignment

Each object is placed by its own `.dat` fields, so the rules reproduce every row from the
checked-out files:

| test | class |
|---|---|
| `waytype=tram_track`, no engine | trailer; `Name=` containing `double` is a horse pair, else a single horse |
| `waytype=tram_track`, steam or electric | steam tram engine; electric modern light-rail end or articulation section by `Name=` and `intro_year`, else early tram |
| `waytype=narrowgauge_track` | narrow-gauge locomotive, coach or wagon by engine type, `freight` and size |
| `waytype=maglev_track` | cab end, intermediate car, mail car, or the 1980s M-Class |
| `london-underground/` | DLR car; tube-gauge driving or intermediate car; sub-surface driving or intermediate car; LUL locomotive; 4-wheel coach |
| `Name=` contains `Tender`, `DVT` | steam tender; driving van trailer |
| `Name=` contains `br-390` | Class 390 driving car if `FrontCab` or `RearCab` (the only cars with `driver[0]=1` in `br-390.dat`), otherwise intermediate car |
| `Name=` contains `class91` | Class 91: the 225 km/h streamlined locomotive class |
| powered, `freight=Passagiere`, or `Post` with a multiple-unit name | multiple-unit driving or intermediate car, by `intro_year` |
| powered, other | locomotive, by engine type, and by weight for steam |
| unpowered, `Passagiere` / `Post` | coach by mark name then era and size; parcels or mail vehicle by size and era |
| unpowered, goods | wagon by `freight` code and size; brake van where `payload=0` and `Name=` contains `Brake` |

**Grade.** `DERIVED` (625 objects) where the class is anchored on a published measured train drag
area and reproduces that formation within the tolerance in section 4, or the published EMU method is
applied to EMU stock. `ESTIMATE` (1,890) where no measured drag area exists for the body type and
`Cx` is the engineering value for that shape. The grade records the absence of a measurement, not a
gap in the working: every row states its arithmetic.

## 3. The class table

`w`, `h` and `L` are in metres, `S` is the frontal area, and `CdA`, `cf` and `stored` follow from
section 2.1. The CSV repeats the class arithmetic in full on every object row.

| class | objects | w | h | L | Cx | Cx_b | CdA m2 | cf | stored | grade |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| brake-van | 9 | 2.59 | 3.35 | 6.4 | 1.15 | 0.60 | 8.93 | 5.47 | 547 | ESTIMATE |
| coach-4wheel | 137 | 2.59 | 3.66 | 9.0 | 1.05 | 0.60 | 9.22 | 5.65 | 565 | ESTIMATE |
| coach-6wheel | 51 | 2.59 | 3.71 | 11.0 | 1.00 | 0.60 | 9.21 | 5.64 | 564 | ESTIMATE |
| coach-bigfour | 187 | 2.67 | 3.81 | 19.0 | 0.85 | 0.60 | 8.51 | 5.21 | 521 | ESTIMATE |
| coach-mk1 | 26 | 2.82 | 3.90 | 19.7 | 0.85 | 0.60 | 9.16 | 5.61 | 561 | DERIVED |
| coach-mk2 | 16 | 2.74 | 3.80 | 20.0 | 0.80 | 0.55 | 8.25 | 5.05 | 505 | DERIVED |
| coach-mk3 | 36 | 2.74 | 3.71 | 23.0 | 0.72 | 0.50 | 7.46 | 4.57 | 457 | DERIVED |
| coach-mk4 | 9 | 2.73 | 3.71 | 23.2 | 0.62 | 0.10 | 6.31 | 3.87 | 387 | DERIVED |
| coach-modern | 4 | 2.78 | 3.80 | 23.0 | 0.75 | 0.45 | 7.96 | 4.87 | 487 | ESTIMATE |
| coach-pregrouping-bogie | 315 | 2.67 | 3.81 | 17.0 | 0.90 | 0.60 | 8.86 | 5.43 | 543 | ESTIMATE |
| diesel-hst-powercar | 22 | 2.74 | 3.91 | 17.8 | 0.60 | 0.60 | 6.59 | 4.04 | 404 | DERIVED |
| diesel-loco-mainline | 38 | 2.74 | 3.91 | 19.0 | 1.00 | 0.60 | 10.28 | 6.30 | 630 | DERIVED |
| diesel-loco-shunter | 2 | 2.74 | 3.85 | 10.0 | 1.15 | 0.60 | 11.13 | 6.82 | 682 | ESTIMATE |
| dlr | 6 | 2.65 | 3.20 | 14.0 | 0.85 | 0.55 | 7.00 | 4.29 | 429 | ESTIMATE |
| dvt | 8 | 2.74 | 3.71 | 18.9 | 0.61 | 0.10 | 6.08 | 3.73 | 373 | DERIVED |
| electric-loco-225 | 4 | 2.74 | 3.91 | 19.0 | 0.61 | 0.10 | 6.81 | 4.17 | 417 | DERIVED |
| electric-loco-early | 7 | 2.74 | 3.91 | 15.0 | 1.05 | 0.60 | 11.00 | 6.74 | 674 | ESTIMATE |
| electric-loco-modern | 14 | 2.74 | 3.91 | 19.0 | 0.95 | 0.55 | 10.21 | 6.26 | 626 | ESTIMATE |
| electric-loco-streamlined | 4 | 2.74 | 3.91 | 19.0 | 0.65 | 0.50 | 7.45 | 4.56 | 456 | DERIVED |
| electro-diesel-loco | 4 | 2.74 | 3.91 | 19.0 | 1.00 | 0.55 | 10.25 | 6.28 | 628 | ESTIMATE |
| lul-4wheel-coach | 10 | 2.60 | 3.60 | 9.0 | 1.05 | 0.60 | 9.11 | 5.58 | 558 | ESTIMATE |
| lul-loco | 13 | 2.70 | 3.30 | 10.0 | 1.15 | 0.60 | 9.49 | 5.81 | 581 | ESTIMATE |
| maglev-early | 1 | 2.80 | 3.40 | 18.0 | 0.60 | 0.55 | 5.91 | 3.62 | 362 | ESTIMATE |
| maglev-end | 8 | 2.90 | 3.45 | 24.0 | 0.45 | 0.55 | 5.12 | 3.14 | 314 | ESTIMATE |
| maglev-freight | 3 | 2.90 | 3.60 | 24.0 | 0.55 | 0.55 | 6.20 | 3.80 | 380 | ESTIMATE |
| maglev-inter | 10 | 2.90 | 3.45 | 24.0 | 0.50 | 0.55 | 5.55 | 3.40 | 340 | ESTIMATE |
| mu-390-driving | 2 | 2.78 | 3.80 | 23.0 | 0.61 | 0.10 | 6.47 | 3.96 | 396 | DERIVED |
| mu-390-inter | 7 | 2.78 | 3.80 | 23.0 | 0.62 | 0.10 | 6.56 | 4.01 | 401 | DERIVED |
| mu-driving-br | 93 | 2.80 | 3.86 | 20.0 | 0.85 | 0.60 | 9.03 | 5.53 | 553 | DERIVED |
| mu-driving-early | 52 | 2.67 | 3.81 | 17.5 | 1.00 | 0.60 | 9.75 | 5.97 | 597 | ESTIMATE |
| mu-driving-modern | 145 | 2.78 | 3.80 | 23.0 | 0.65 | 0.45 | 7.06 | 4.32 | 432 | DERIVED |
| mu-inter-br | 80 | 2.80 | 3.86 | 20.0 | 0.90 | 0.60 | 9.49 | 5.81 | 581 | DERIVED |
| mu-inter-early | 45 | 2.67 | 3.81 | 17.5 | 1.00 | 0.60 | 9.75 | 5.97 | 597 | ESTIMATE |
| mu-inter-modern | 130 | 2.78 | 3.80 | 23.0 | 0.70 | 0.45 | 7.51 | 4.60 | 460 | DERIVED |
| ng-coach | 14 | 1.90 | 2.65 | 9.0 | 1.10 | 0.60 | 5.37 | 3.29 | 329 | ESTIMATE |
| ng-coach-bogie | 15 | 2.20 | 3.00 | 12.0 | 1.05 | 0.60 | 6.68 | 4.09 | 409 | ESTIMATE |
| ng-loco-diesel | 3 | 2.00 | 3.00 | 7.0 | 1.10 | 0.60 | 6.24 | 3.82 | 382 | ESTIMATE |
| ng-loco-steam | 19 | 1.90 | 2.95 | 6.0 | 1.15 | 0.60 | 6.07 | 3.72 | 372 | ESTIMATE |
| ng-wagon | 7 | 1.80 | 2.40 | 4.5 | 1.20 | 0.60 | 4.74 | 2.90 | 290 | ESTIMATE |
| ng-wagon-bogie | 12 | 2.00 | 2.60 | 8.0 | 1.15 | 0.60 | 5.72 | 3.50 | 350 | ESTIMATE |
| parcels-van-br | 5 | 2.82 | 3.90 | 19.7 | 0.90 | 0.60 | 9.62 | 5.90 | 590 | DERIVED |
| parcels-van-early | 66 | 2.67 | 3.81 | 17.0 | 0.95 | 0.60 | 9.29 | 5.69 | 569 | ESTIMATE |
| parcels-van-short | 52 | 2.59 | 3.66 | 9.0 | 1.05 | 0.60 | 9.22 | 5.65 | 565 | ESTIMATE |
| steam-loco-early | 16 | 2.10 | 3.40 | 5.0 | 1.20 | 0.60 | 7.67 | 4.70 | 470 | ESTIMATE |
| steam-loco-heavy | 41 | 2.74 | 4.15 | 18.0 | 1.15 | 0.60 | 12.28 | 7.52 | 752 | ESTIMATE |
| steam-loco-medium | 191 | 2.64 | 4.00 | 13.0 | 1.15 | 0.60 | 11.26 | 6.90 | 690 | ESTIMATE |
| steam-loco-small | 103 | 2.44 | 3.70 | 9.0 | 1.15 | 0.60 | 9.38 | 5.74 | 574 | ESTIMATE |
| steam-loco-streamlined | 9 | 2.74 | 4.05 | 21.0 | 0.75 | 0.60 | 8.35 | 5.11 | 511 | ESTIMATE |
| steam-tender | 121 | 2.74 | 3.85 | 8.0 | 1.00 | 0.60 | 9.71 | 5.95 | 595 | ESTIMATE |
| subsurface-driving | 37 | 2.70 | 3.60 | 17.0 | 1.00 | 0.60 | 9.32 | 5.71 | 571 | ESTIMATE |
| subsurface-inter | 56 | 2.70 | 3.60 | 17.0 | 0.95 | 0.60 | 8.91 | 5.46 | 546 | ESTIMATE |
| tram-early | 34 | 2.20 | 3.30 | 9.0 | 1.10 | 0.60 | 7.51 | 4.60 | 460 | ESTIMATE |
| tram-modern-end | 21 | 2.65 | 3.40 | 9.0 | 0.75 | 0.55 | 6.46 | 3.96 | 396 | ESTIMATE |
| tram-modern-middle | 21 | 2.65 | 3.40 | 7.0 | 0.85 | 0.55 | 7.15 | 4.38 | 438 | ESTIMATE |
| tram-steam | 6 | 2.20 | 3.30 | 6.0 | 1.20 | 0.60 | 8.03 | 4.92 | 492 | ESTIMATE |
| tram-trailer | 7 | 2.20 | 3.30 | 8.0 | 1.15 | 0.60 | 7.78 | 4.77 | 477 | ESTIMATE |
| tube-driving-early | 21 | 2.64 | 2.90 | 16.0 | 1.05 | 0.60 | 7.78 | 4.77 | 477 | ESTIMATE |
| tube-driving-modern | 25 | 2.64 | 2.90 | 17.5 | 0.95 | 0.55 | 7.15 | 4.38 | 438 | ESTIMATE |
| tube-inter-early | 12 | 2.64 | 2.90 | 16.0 | 1.05 | 0.60 | 7.78 | 4.77 | 477 | ESTIMATE |
| tube-inter-modern | 15 | 2.64 | 2.90 | 17.5 | 1.00 | 0.55 | 7.47 | 4.58 | 458 | ESTIMATE |
| wagon-bogie-flat | 1 | 2.67 | 3.85 | 18.0 | 1.15 | 0.60 | 11.17 | 6.84 | 684 | ESTIMATE |
| wagon-bogie-open | 2 | 2.67 | 3.70 | 12.0 | 1.10 | 0.60 | 10.12 | 6.20 | 620 | ESTIMATE |
| wagon-bogie-tank | 1 | 2.67 | 3.85 | 14.0 | 0.90 | 0.60 | 8.83 | 5.41 | 541 | ESTIMATE |
| wagon-bogie-van | 11 | 2.67 | 3.90 | 14.0 | 1.00 | 0.60 | 9.82 | 6.02 | 602 | ESTIMATE |
| wagon-car-carrier | 8 | 2.67 | 4.10 | 20.0 | 1.20 | 0.60 | 12.40 | 7.59 | 759 | ESTIMATE |
| wagon-short-flat | 7 | 2.59 | 2.95 | 6.5 | 1.25 | 0.60 | 8.55 | 5.24 | 524 | ESTIMATE |
| wagon-short-open | 7 | 2.59 | 3.10 | 6.0 | 1.20 | 0.60 | 8.62 | 5.28 | 528 | ESTIMATE |
| wagon-short-tank | 2 | 2.59 | 3.05 | 7.0 | 0.95 | 0.60 | 6.84 | 4.19 | 419 | ESTIMATE |
| wagon-short-van | 34 | 2.59 | 3.35 | 6.5 | 1.05 | 0.60 | 8.20 | 5.02 | 502 | ESTIMATE |
| tram-horse-single | 9 | - | - | - | - | - | 1.04 | 0.64 | 64 | ESTIMATE |
| tram-horse-pair | 3 | - | - | - | - | - | 1.16 | 0.71 | 71 | ESTIMATE |
| ng-horse-single | 3 | - | - | - | - | - | 1.04 | 0.64 | 64 | ESTIMATE |

The three horse rows take the road table's horse and pair drag areas, because a horse is a horse on
either waytype: [road-air-drag](road-air-drag.md) section 3.

### 3.1 The arithmetic, worked once

For the Mk1 coach, `Cx = 0.85`, `S = 0.85 * 2.82 * 3.90 = 9.35 m2`, `p = 0.92 * 2 * (2.82 + 3.90)
= 12.36 m`, `L = 19.66 m`:

```
head   0.6125  * 0.85  * 9.35   = 4.868
skin   0.00197 * 12.36 * 19.66  = 0.479
gap    0.0021  * 12.36 * 0.6    = 0.016
bogie  0.2061  * 0.60  * 2      = 0.247
sum    cf                       = 5.610 N/(m/s)^2   stored 561   CdA 9.16 m2
```

## 4. Formation checks against measured drag areas

Baker (2014) table 1 compiles measured and fitted train drag coefficients on a reference area of
10 m2, so its `CD` multiplied by 10 is the formation drag area in m2. Its loco-hauled rows are
internally consistent up to nine coaches: the 1, 5 and 9-coach rows are reproduced exactly by a
leading value of 9.88 m2 and an increment of 1.63 m2 per coach. Each row below is built from pakset
objects, taking the leading object's stored value plus 20 per cent of each trailing object's.

| formation (pakset objects) | n | cf | CdA m2 | measured m2 | ratio | drag force |
|---|---:|---:|---:|---:|---:|---:|
| HST: Class 43 + 7 Mk3 + Class 43 | 9 | 11.25 | 18.36 | 19.2 | 0.96 | 34.7 kN at 200 km/h |
| Class 390, the nine cars in `br-390.dat` | 9 | 10.37 | 16.92 | 16.9 | 1.00 | 40.5 kN at 225 km/h |
| Class 91 + 9 Mk4 + DVT (no published row) | 11 | 11.88 | 19.40 | - | - | 46.4 kN at 225 km/h |
| Class 47 + 1 Mk1 | 2 | 7.42 | 12.12 | 11.5 | 1.05 | 14.7 kN at 160 km/h |
| Class 47 + 5 Mk1 | 6 | 11.91 | 19.44 | 18.0 | 1.08 | 23.5 kN at 160 km/h |
| Class 47 + 9 Mk1 | 10 | 16.40 | 26.77 | 24.5 | 1.09 | 32.4 kN at 160 km/h |
| Class 47 + 18 Mk1 | 19 | 26.50 | 43.26 | 31.0 | 1.40 | 52.3 kN at 160 km/h |

**How the streamlined classes were calibrated.** The method's free parameters are `Cx` and `Cx_b`,
and one measured formation total fixes only their combination: no single formation can separate the
head term from the bogie term. The pair was therefore chosen in two steps. First `Cx_b` was set to
**0.10**, the bottom of the 0.1 to 0.6 range that Rochard and Schmid give; they record 0.6 as typical
of a British *suburban* EMU and that omitting the term brings the method within 10 per cent of the
Class 373 run-down data, so 0.10 is the lowest figure the published range allows and the right end of
it for stock with faired bogies. Second, `Cx` was solved so that the class reproduces the measured
formation: **0.61** for a body with one streamlined cab end (the Class 91, the driving van trailer
and the Class 390 driving car) and **0.62** for a body with two flat gangwayed ends (the Mk4 coach
and the Class 390 intermediate). The ordering is physical; the small size of the difference is a
property of the model, which applies a formation-level coefficient to a standalone vehicle, and the
split between the two values is not resolvable from one formation total.

The Class 390 row is the anchor and reproduces its measurement to 0.1 per cent: the nine cars are
`mu-390-driving` (stored 396) and `mu-390-inter` (stored 401), and the formation arithmetic is
`1.2 * 3.96 + 1.4 * 4.01 = 10.37`, because the set is one leading cab car, one trailing cab car and
seven intermediates. The first version gave 18.61 m2 (ratio 1.10) from `Cx` 0.65 and 0.70 with
`Cx_b` 0.45; that pair sat at the top of the method's ranges, and the measurement shows it was 10
per cent high for this train.

**The Class 91 formation has no published measurement.** Baker's table, Rochard and Schmid's
comparison set and the searches run for this revision contain no measured drag area for a Class 91
with Mk4 coaches, and no measured figure for any other British 225 km/h 11-car formation. The value
is therefore the **lower bound of the Armstrong and Swift method for a streamlined 225 km/h
formation**: `Cx_b` at 0.10 and `Cx` at the values the Class 390 measurement requires for the
equivalent bodies - 0.61 for the locomotive, which has one streamlined cab end, and 0.62 for the
Mk4 coach, which has two flat gangwayed ends. The driving van trailer takes 0.61, the cab end of a
Mk4 body. The formation total falls from 21.74 to 19.40 m2, 10.8 per cent below the first version.

Two checks support that level without measuring it. The formation is 247 m long, so its drag area per
metre is `19.40 / 247 = 0.0785 m2/m`. The measured Class 390 is `16.9 / 218 = 0.0775 m2/m` and the
measured HST `19.2 / 220 = 0.0873 m2/m`. The Class 91 therefore sits 1.3 per cent above the
Pendolino and 10 per cent below the HST, which is where a 225 km/h train less streamlined than a
Pendolino and more streamlined than an HST belongs; the first version, at `21.74 / 247 = 0.0880`,
was above the HST. The uncertainty remains the method's stated 10 to 20 per cent, so the defensible
band is **17.5 to 22 m2**, and the value is carried at `medium` confidence.

The Class 390 classes keep the generic 23.0 m modern-multiple-unit body rather than the 24.2 m of
the real Pendolino car. That length moves only the split between the skin and head terms, not the
calibrated formation total; a class with the true length would carry `Cx` about 0.01 lower for the
same 16.9 m2.

Five of the six rows with a measured comparator lie within 10 per cent of it. The 18-coach row is
40 per cent high because the measured increment per coach falls from 1.63 m2 in the 1-to-9-coach
range to 0.72 m2 between 9 and 18 coaches: the wake fills and the rear coaches add less. The engine
applies one constant 20 per cent fraction, so a long train is over-predicted, and the same effect
explains why a 400 m, 18-car Eurostar measures 20.0 m2 while these multiple-unit values would give
about 33 m2. These measurements are the **calibration anchor**: `Cx` for the coach, multiple-unit and
locomotive classes was chosen so that these formations land on the measurement within the published
method's own accuracy. No value was fitted to a fuel check or to any gate.

## 5. How the 20 per cent trailing rule was applied

The stored value is the vehicle's standalone drag area computed from its own body. The engine applies
it in two proportions: **leading**, in full, because the leading face sets the pressure field and the
wake; **trailing**, at 20 per cent, because the vehicle behind another is shielded and adds only the
gap, the exposed bogies, the skin friction and the tail. Worked on the nine-coach train, where the
Class 47 stores 630 (`cf 6.30`) and each Mk1 stores 561 (`cf 5.61`):

```
cf_consist = 6.30 + 0.20 * 9 * 5.61 = 6.30 + 10.10 = 16.40    CdA = 26.77 m2
```

No formation total is written into any object's field. The per-coach increment this table produces is
`0.20 * 5.61 = 1.12 cf`, or 1.83 m2, against the 1.63 m2 per coach that the loco-hauled rows fit
exactly; the increments are therefore at the top of the measured band, which is why the formations
come out 5 to 10 per cent high rather than low. One value serves both roles because the field holds
one number: a coach that leads has no tail, so its true in-train drag is below its standalone value
by the tail term, the two errors partly cancel, and section 4 measures the residual. The same
compromise is recorded for road combinations in [road-air-drag](road-air-drag.md) section 5.3.

## 6. What the change does

The present pakset declares `air_resistance` on 71 track-family objects (60 in `New/trains/`, 11 in
`New/maglev/`), with values from 103 to 162; the other 2,444 take the waytype default, which
`vehicle_desc_t::get_air_default` sets at 160 for track and tram_track, 120 for narrowgauge_track and
145 for maglev_track. Those are movement tuning values. This table replaces them with 63 distinct
values from 64 to 759, median 546. The nine-car Class 390 shows what changes: under the present data
and the present lead-only aggregation its leading car charges `cf 1.08`, which at 225 km/h is
**4.2 kN**; under this table and the 20 per cent aggregation the same train charges `cf 10.37`, which
at 225 km/h is **40.5 kN**, within 0.1 per cent of the published 16.9 m2. In stored units, single
objects move from 160 to 561 (a Mk1 coach), 630 (a Class 47), 528 (a 16 t mineral wagon) and 401 (a
Class 390 coach). At 160 km/h a lone Mk1 coach now pays 11.1 kN of air drag and a lone Class 390
coach 7.9 kN; at 225 km/h the Class 390 coach pays 15.7 kN. The movement consequence and the
timetable check it needs are in `consist-drag.md` section 7.

## 7. Sources

| key | source and what it supplies |
|---|---|
| AS90 | J. Armstrong and P. Swift, *Lower Energy Technology, Phase 2: Economic Definition and Evaluation of Vehicle Design Options*, British Rail Research report CR/RT/008, 1990. The train aerodynamic resistance decomposition and its five coefficients. Not read directly; reproduced in RS2000 and IMEKO12. |
| RS2000 | B. P. Rochard and F. Schmid, "A review of methods to measure and calculate train resistances", *Proc. IMechE Part F* 214(4), 2000, pp. 185-199, doi 10.1243/0954409001531306. Equation 4b with the coefficients used here, the 0.6 typical bogie coefficient and the 0.1 to 0.6 range, and the finding that the method over-predicts the Class 373 by 10 to 20 per cent. |
| IMEKO12 | A. Mariscotti and G. Boschetti, "The parameters of motion mechanical equations as a source of uncertainty for traction systems simulation", IMEKO TC3, 2012, doi 10.5281/zenodo.3604806. Reproduces the same five coefficients and is the independent check on RS2000. https://hal.science/hal-02916809v1/file/IMEKO-WC-2012-TC3-P20__Electromechanical-Equations.pdf |
| BAKER14 | C. J. Baker, "A review of train aerodynamics Part 2 - Applications", *The Aeronautical Journal* 118(1202), 2014, table 1. Measured and compiled drag coefficients on a 10 m2 reference area for 19 formations, including the loco-plus-coach, HST, APT-P, Class 390 and Eurostar rows used in section 4. https://pure-oai.bham.ac.uk/ws/files/16022328/Baker_2014b_Aeronautical_Journal.pdf |
| DIM | BR Vehicle Diagram Book 200 for locomotive-hauled coaches: Mk1 overall width 9 ft 3 in (2.82 m), overall height 12 ft 9.5 in (3.90 m), length over headstocks 63 ft 5 in. Transcribed at https://www.ltsv.com/rd/design_detail.php?id=DBCD-071; the 19.66 m body length and the same width and height appear in the Wikipedia Standard Corridor infobox. All other class dimensions are the type's published bodyshell figures and are part of the estimate. |
| road | [road-air-drag](road-air-drag.md) section 3, for the horse drag areas. |
| engine | `simutrans-extended-sources/ai/ex-15/consist-drag.md` for the field meaning, the 20 per cent factor and the aggregation; `descriptor/vehicle_desc.h` `get_air_default` and `get_air_resistance` for the waytype defaults and the centi scaling; [evidence-standards](../evidence-standards.md) for the field register entry. |

A search result is not evidence. The Armstrong and Swift formula and coefficients were read in the
full text of RS2000 and IMEKO12; the Baker values were read in the fetched full text of BAKER14.
`Cx` and `Cx_b` are class choices and are not measured for any individual vehicle in this pakset.

## 8. Coverage

| folder | vehicle objects | | confidence | objects |
|---|---:|---|---|---:|
| `New/trains/` | 2,006 | | `high` | 96 |
| `New/london-underground/` | 195 | | `medium` | 529 |
| `New/trams/` | 95 | | `low` | 1,816 |
| `New/narrowgauge/` | 73 | | `very low` | 74 |
| `New/maglev/` | 22 | | `DERIVED` | 625 |
| **live total** | **2,391** | | `ESTIMATE` | 1,890 |

Every live object in the five compiled folders is in the CSV. `New/livery-trains/` is
**fully deprecated** `[USER-DIRECTION:2026-12-04]`: its 124 objects are retained in the CSV
only as a record, are not compiled, and are excluded from the live total.

**One object left out.** `New/boats/holds/railway-mail-locker.dat` is `obj=vehicle`,
`waytype=track`, `freight=Post`, `payload=120`, `length=0`, with no `weight`. It is a capacity hold
that adds mail space to a mail coach, not a body, and its comment says so; its frontal area is the
coach's, which the coach object already carries, so a value for it would count the coach's drag
twice. It keeps the engine default and is never a leading vehicle because it has no length, the
treatment given to `boats/holds/mail-boot.dat` in [road-air-drag](road-air-drag.md) section 8.

## 9. Open questions

1. **The nine-coach formation total.** `consist-drag.md` section 3 works a nine-coach train at about
   13 m2 of drag area and 31 kN at 225 km/h. This table now gives 16.92 m2 for the Class 390, within
   0.1 per cent of the published measurement, and 26.8 m2 for a Class 47 and nine Mk1 coaches
   against a published 24.5 m2. The 13 m2 figure appears to assume a five-square-metre leading coach,
   which is below every measured formation of that length in BAKER14; the engine note's figure
   should be corrected to the measured Class 390 value.
2. **The Class 91 drag area is a lower bound, not a measurement.** At 19.40 m2 it lies inside the
   method's 10 to 20 per cent band and agrees with the per-metre trend of the measured Class 390 and
   HST within 1.3 and 10 per cent, but no measured figure exists for the formation. A full-scale
   coasting or run-down test of a Class 91 with Mk4 coaches is the evidence that would replace it.
   Whether the revised 19.40 m2 returns check 6 of
   [gate4-comparative-checks](gate4-comparative-checks.md) to its target is a separate question for
   the calibration probe, and the check must not be used to move the value.
3. **The other 225 km/h and 300 km/h units.** Only the Class 390 is anchored on a measured formation.
   The Class 395, Class 397 and Class 374 remain in the generic `mu-driving-modern` and
   `mu-inter-modern` classes at 432 and 460, which are 9 to 15 per cent above the calibrated 390
   values although those units are at least as streamlined. A measured formation for any of them
   would let the same calibration be applied.
4. **The two driving van trailer types share one class.** `dvt` covers both the Mk3 DVT, which runs
   with Mk3 coaches behind a Class 91, and the Mk4 DVT, which runs with Mk4 coaches. Both are 225
   km/h cab-ended vans and the difference in body between them is small, but a separate value for
   each would be more precise if a formation measurement for the Mk3 set were available.
5. **`Cx` is the weakest input.** Only the coach, Class 390 and multiple-unit values are anchored on a
   measured formation. Steam locomotives, wagons, trams, narrow-gauge and maglev stock have no
   measured drag area in the sources found, and their `Cx` is an engineering value for the shape; a
   coasting or wind-tunnel figure for a steam locomotive or a loaded mineral wagon would move those
   classes by 20 per cent or more.
6. **Wagon values may be 20 to 30 per cent high.** The increment this table produces is 1.7 m2 for a
   16 t mineral wagon, against 1.63 m2 in the coach rows and 0.72 m2 in the 9-to-18-coach range,
   where the wake has filled; a 30-wagon container train at 120 km/h then needs about 99 per cent of
   a Class 66's power. Reducing the wagon `Cx` to about 0.95 would fit that trend better but would
   break the single 20 per cent factor's fit to the coach formations, which is why it was not done.
7. **Long trains and the leading tail.** The 18-coach row is 40 per cent high because the factor is
   constant; a length-dependent factor is an engine design question recorded in `consist-drag.md`
   section 9. Related is that a leading vehicle has no tail, so its in-train drag is 2 to 3 m2 below
   the standalone value written here. One value per object cannot represent both.
8. **Gap, pantograph and horse terms.** The 0.6 m gap and the single pantograph on electric
   locomotives are class constants worth under 0.5 m2 per vehicle, so they move no stored value by
   more than 20. The three horse rows copy the road table's drag area; a horse pulling a tram adds
   about 2.2 m2 in total, which at 16 km/h is 70 N and does not matter.
