---
status: draft
verified: New working tree (uncommitted) @ 2026-12-05; the Class 88 bi-mode conversion applied; auxiliary-rates-land.csv generated from the same tree
---
# Auxiliary fuel rates for land vehicles

**Covers**: every powered, fuelled vehicle in `New/trains/`, `New/trams/`, `New/narrowgauge/`,
`New/bus/`, `New/maglev/` and `New/london-underground/`; the target file
`New/ai/fuel/auxiliary-rates-land.csv`; the derivation of each rate; and the live coverage
count. `New/livery-trains/` is fully deprecated `[USER-DIRECTION:2026-12-04]`; its 33 rows are
retained only as a record and are excluded from the live count. The pass that produced the
2026-12-04 report did not edit a `.dat` file; the 2026-12-05 Class 88 bi-mode conversion edited
`New/trains/br-cl88.dat` (section 5).

## 1. The field

`aux_fuel_per_hour` is the fuel or energy a vehicle draws per hour for everything except
propulsion: idling, cooling, heating, lighting, catering, boiler standby and hotel load (the
electrical load for lighting, heating, ventilation, catering and passenger information). The
engine charges it per unit time in every active service state, including standing at a platform,
loading and waiting for a clearance; it charges nothing in a depot, in layover, in schedule
editing or when the vehicle is mothballed. The field is a per-mode array: one value per traction
mode, in the same order as `engine_type`. The engine's hard-coded default is 0, which charges
nothing; a mode with no value therefore burns no auxiliary. The field definition is in
[evidence-standards](../evidence-standards.md) and the charge is specified in
`simutrans-extended-sources/ai/ex-15/standing-auxiliary.md`.

The unit is the mode's own fuel unit per hour:

| Traction | Unit | Meaning |
|---|---|---|
| steam | g/h | grammes of coal per hour |
| diesel, petrol | mL/h | millilitres of liquid fuel per hour |
| electric, battery, maglev | Wh/h | watt-hours of electricity per hour |

A steam rate is the coal burnt to keep the fire and boiler hot, not the full firing rate. A diesel
rate is idle fuel plus any hotel load. An electric rate is the hotel or auxiliary load in kW,
written as Wh/h. A road rate is idle fuel plus the saloon lighting and heating load.

## 2. Method

The land fleet divides into four physical cases, and each case uses the characteristic that sets
its standing loss:

| Case | Determining characteristic | Form of the rate |
|---|---|---|
| Steam | grate area (the area of the firebed) | coal per hour per square foot of grate, multiplied by the object's own grate |
| Diesel locomotive | rated engine power | measured idle rate against engine rating, fitted as a power law |
| Diesel and petrol road engine, and diesel multiple-unit car | rated power and era | measured road-engine idle band, scaled by the square root of the power ratio to the band anchor |
| Electric, battery, maglev | vehicle role, era and floor area | hotel load in kW per car or per section |

A class is a group of like vehicles inside a waytype and traction type that share the duty, era
and technology that determine the auxiliary load. The class table in section 3 names the members,
the count and the formula. Where a class has no measurement, the row is an `ESTIMATE` whose basis
names the anchor and the arithmetic; where a measurement exists for the same quantity, the row is
`DERIVED` or `MEASURED`. The evidence grades and their meanings are in
[claim-tags](../claim-tags.md).

## 3. The classes

Counts are vehicle blocks in the target file.

| Class | Scope | Blocks | Formula (unit per hour) | Anchor | Grade |
|---|---|---:|---|---|---|
| `steam.rail` | steam locomotives on `track` | 370 | `1000 x G x (1.65 + 0.0125 x G)` g/h, G = grate sq ft | tram standby 1.5-2.0 kg/h/sq ft; Cricklewood 61.2 kg/h | DERIVED |
| `steam.narrowgauge` | steam locomotives on `narrowgauge_track` | 14 | same | same | DERIVED |
| `steam.road` | steam wagons, lorries, traction engines | 106 | same, with the class grate 1.8-3.5 sq ft | same | DERIVED |
| `steam.tram` | the six steam tram engines | 6 | the `aux_fuel_per_hour` already in the `.dat` | 1.75 kg/h/sq ft | MEASURED |
| `diesel.rail.loco` | diesel locomotives and shunters | 53 | `1000 x 0.2856 x P^0.5474` mL/h, blended to the road law below 800 kW | NYSERDA Table 2, six engines 746-2237 kW | DERIVED |
| `diesel.rail.mu` | DMU and railcar motor cars | 129 | road diesel band x sqrt(P/P0) + saloon allowance | ORNL/WVU road idle data | DERIVED |
| `petrol.rail.mu` | the one petrol-electric railcar | 1 | road petrol band x sqrt(P/P0) + 0.5 L/h | ANL/WVU road idle data | ESTIMATE |
| `diesel.road.bus` | diesel buses and coaches | 163 | band x sqrt(P/P0), 1.8-2.8 L/h at 70-180 kW | four measured road diesel rates | DERIVED |
| `diesel.road.goods` | diesel lorries and vans | 81 | band x sqrt(P/P0), 1.5-2.1 L/h at 70-180 kW | same | DERIVED |
| `petrol.road.bus` | petrol buses and coaches | 99 | band x sqrt(P/P0), 1.1-1.2 L/h at 40-50 kW | three measured petrol rates | DERIVED |
| `petrol.road.goods` | petrol lorries and vans | 73 | band x sqrt(P/P0), 0.85-0.9 L/h at 40-50 kW | same | DERIVED |
| `electric.rail.loco` | electric locomotives | 28 | `1000 x (0.008 x P + 3)` Wh/h | Class 91 30 kWh/h default; IMechE hotel band | ESTIMATE |
| `electric.rail.mu` | EMU motor cars | 295 | hotel kW per car by era, 4 to 40 kW | IMechE 200 kWe for a 4-car unit | ESTIMATE |
| `electric.tram` | tram sections and single trams | 60 | tram hotel load 1.5-50 kW, apportioned across powered sections | Melbourne 50 kW per modern tram | ESTIMATE |
| `electric.trolleybus` | trolleybuses | 64 | 4 kW per vehicle | IMechE hotel band scaled to a bus | ESTIMATE |
| `battery.road` | the battery bus | 1 | 2 kW per vehicle | IMechE hotel band scaled to a bus | ESTIMATE |
| `electric.maglev` | maglev cars | 22 | 150 kW per car | Transrapid 150 kW per section | ESTIMATE |
| `bimode.rail` | bi-mode and tri-mode rail vehicles | 12 | one value per mode, see section 5 | the values above | mixed |

## 4. Steam: the grate-area law

The measured tram standby firing is 1.5 to 2.0 kg of coal per hour per square foot of grate with
the damper shut ([steam-tram-derivation](steam-tram-derivation.md) section 3.3). The only measured
main-line standby found is a 1940s goods locomotive that stood for eight hours twenty minutes with
steam up and burnt 10 cwt of coal (10 hundredweight, 508 kg), which is **61.2 kg/h**; on a 27-30
sq ft grate that is 2.0 to 2.3 kg/h/sq ft ([Hansard, Mineral Train Delay, Cricklewood](#sources)).

A constant rate per square foot across the whole grate range (1.75 to 50 sq ft) does not fit both
ends: the tram measurement is 1.5-2.0 at 3.7-8.8 sq ft and the Cricklewood measurement is 2.0-2.3
at 27-30 sq ft. The rate is therefore written as a slowly rising function of the grate:

```
standby (kg/h) = G x (1.65 + 0.0125 x G),  G = grate area in square feet
```

The function reproduces the six measured tram rates within 3.1 per cent, so it is consistent with
the values already in the six `.dat` files: 8,865 against 9,048 for `kitson-standard-1`, 10,350
against 10,500 for `kitson-standard-2`, 15,488 against 15,400 for `kitson-standard-3`, 6,800
against 7,000 for `merryweather-standard-1`, 6,276 against 6,475 for `merryweather-standard-2` and
8,562 against 8,750 for `wilkinson-engine`, all in g/h. It also gives 61.6 kg/h at 29 sq ft, which
is the Cricklewood measurement.

The six tram values are retained unchanged. Every other steam object takes the formula with the
grate recorded for its class in `New/steam-physics-calcs.ods`, sheet `Extrapolation`, column G.
The `Applied` tab of that workbook leaves the grate cell blank on 33 rows; 30 of those rows name
their `Extrapolation` row, and the grate is read from it. Three objects have no sheet row at all:
`SR-Bulleid-Leader` takes its own 25.5 sq ft grate (recorded in [steam](steam.md)), and the two
LNER steam railmotors take the 11.54 sq ft grate of the GWR railmotor, which is the same boiler
class.

The resulting range is 2.9 kg/h for the smallest narrow-gauge quarry engine and 6.8 kg/h for the
earliest 4 sq ft main-line grate up to 113.8 kg/h for a 50 sq ft Pacific or Garratt grate; the
median of the 353 rail locomotives is 35.9 kg/h.

**Steam road vehicles.** The grate is a measured boiler specification for four classes and a
contemporary analogue for the rest:

| Object file | Grate, sq ft | Basis |
|---|---:|---|
| `sentinel-standard.dat`, `sentinel-standard-6t.dat` | 2.6 | Sentinel Standard boiler: 56.5 sq ft heating surface, 2.6 sq ft grate, 900 lb/h evaporation |
| `super-sentinel.dat`, `super-sentinel-pneumatic.dat` | 3.26 | Super Sentinel boiler: 48.44 sq ft heating surface, 3.26 sq ft grate |
| `sentinel-dg4.dat`, `sentinel-dg6.dat` and the pneumatic pair | 3.2 | Sentinel DG boiler: 66.5 sq ft heating surface, 3.2 sq ft grate |
| `foden-compound.dat` | 2.1 | *Commercial Motor*, 10 February 1910: "21 sq ft of grate area", printed for 2.1 sq ft against about 3 sq ft on other makes |
| `sentinel-s4.dat`, `sentinel-s6.dat` | 3.5 | enlarged DG boiler, interpolated to the 4.27 sq ft Garrett undertype |
| `yorkshire-steam-wagon-wh.dat` | 3.2 | DG-class boiler |
| `leyland-class-b.dat` | 2.25 | Garrett 3-ton wagon grate |
| `leyland-class-h.dat`, `leyland-class-f.dat` | 2.5 | Garrett 5-ton wagon grate |
| `leyland-class-f2.dat` | 2.6 | 5-6 ton class |
| `thornycroft-wagon.dat` | 2.2 | 3-ton class |
| `thornycroft-steam-van.dat` | 1.8 | smallest class, extrapolated below 2.25 |
| `road-locomotives.dat` | 2.5 | small road traction engine, 8-10 kW |

## 5. Diesel and petrol

**Rail locomotives.** The measured locomotive idle rates are a six-engine table from the New York
State Energy Research and Development Authority demonstration. Five distinct ratings are used in
the fit; the two 3,000 hp engines share one rating. The table is reproduced below in its own units
and converted at 3.785411784 L per US gallon:

| Engine | Rating, hp | Rating, kW | Idle, gal/h | Idle, L/h |
|---|---:|---:|---:|---:|
| Alco 539 6L | 1,000 | 746 | 3.0 | 11.36 |
| Alco 251B | 1,800 | 1,342 | 3.5 | 13.25 |
| GE FDL-12 | 2,250 | 1,678 | 4.0 | 15.14 |
| Alco 16-251C | 2,500 | 1,864 | 5.0 | 18.93 |
| EMD 16-645-E3 | 3,000 | 2,237 | 5.5 | 20.82 |

A least-squares fit in logarithms gives `idle (L/h) = 0.2856 x P^0.5474`, P in kW. The fit
reproduces the five points within -6.0 to +11.1 per cent. The US Environmental Protection Agency
gives the same band independently: locomotives consume 3 to 5 gal/h (11.4 to 18.9 L/h) when
idling. The implied idle fraction is 3.6 to 6.1 per cent of full-load fuel at an assumed 0.21 kg
per kWh, which is the physical check on the fit.

The power law is a locomotive-engine law. A 134 kW industrial shunter is not a scaled 2,237 kW
locomotive engine, so below 800 kW the rate blends linearly to the road-engine band, and at 300 kW
and below it takes the road-engine band plus 0.3 L/h. The effect is that a Class 09 shunter reads
3.2 L/h and a Class 66 reads 20.2 L/h.

**DMU and railcar motor cars.** British DMU engines are bus and lorry engines (Leyland 680, AEC,
Rolls-Royce C6), so the class takes the road-engine band with the saloon allowance added. The
saloon allowance is 0.7 L/h before 1980 and 0.9 L/h from 1980, for lighting and heating drawn from
the engine; 3.0 L/h from 2000, for air-conditioned stock. It is the electrical hotel load
converted at 0.35 L/h per kW, which is 0.30 kg of fuel per kWh at 840 g/L.

**The Class 88 diesel mode (2026-12-05).** `BR-Class88` became a two-mode electric/diesel
locomotive on 2026-12-05 `[USER-DIRECTION:2026-12-05]`. The diesel is a Caterpillar C27 rated
708 kW at the engine shaft (Stadler UKDUAL data sheet LUKDUALBRLLDRS0816e). The rate uses the
locomotive law and the same linear blend to the road band below 800 kW:

- road band, 1990 onwards goods: 2.1 L/h at 180 kW; 2.1 x sqrt(708 / 180) + 0.3 = 4.465 L/h;
- locomotive law: 0.2856 x 708^0.5474 = 10.372 L/h;
- blend weight: (708 - 300) / (800 - 300) = 0.816;
- rate: 4.465 + 0.816 x (10.372 - 4.465) = 9.285 L/h = **9,285 mL/h**.

The method reproduces the two applied bi-mode diesel rates and two Type 1 diesel locomotives:
Class 93 11,830 mL/h at 900 kW, Class 99 17,240 mL/h at 1,790 kW, Class 17 8,680 mL/h at
671 kW and Class 20 10,050 mL/h at 746 kW. The Class 88 value is therefore `DERIVED` on the
same class law, not copied from either locomotive. The row is
`trains/br-cl88.dat,BR-Class88,bimode.rail,"electric, diesel","35000,9285","Wh/h,mL/h"` in
[auxiliary-rates-land.csv](auxiliary-rates-land.csv).

**Class 88 diesel range (2026-12-05).** The tank is 2,500 L. Direct Rail Services claims up to
500 miles (805 km) on diesel; that is the real-duty service range, and it is the value
`range[diesel]` carries. With the 2,500 L tank it implies a **3,106 mL/km service rate**, the same
convention the Class 99 uses (3,000 L divided by 2,961 mL/km gives 1,013 km). The full-power rate
at 160 km/h is 708 kW x 240 mL/kWh = 169,920 mL/h, or 1,062 mL/km, which would be 2,354 km; that
is the reference-condition endurance, not the service range. The engine has no tank-capacity field
and derives the tank from `range x reference fuel per km`, so the modelled tank is smaller than
2,500 L; this is the accepted range/tank residual recorded in
[pass-2026-12-04](pass-2026-12-04.md) section 3.2, not a data error. The auxiliary rate adds
9,285 mL/h.

**Fuel-tank conflict.** The published capacities are 2,498 L (loco-info,
<https://loco-info.com/locomotive/16368?lng=en>), 2,500 L (660 US gallons, Model Rail Database,
<https://www.modelraildatabase.com/classes/details/566/british-rail-class-88/>) and 3,200 L
(MainlineDiesels, <https://www.mainlinediesels.net/index.php?lang=en&nav=1001094>). 660 US
gallons is 2,498.4 L, so the first two agree within their rounding and the 3,200 L figure is the
outlier. The field uses 2,500 L. At 2,498 L the range would be 2,352 km, a 2 km difference.

**Road vehicles.** Five studies give measured idle rates with no accessories running: a 2.0 L
petrol car 0.61 L/h, a 4.6 L petrol car 1.48 L/h, a 5-7 L petrol truck 3.18 L/h, a diesel medium
truck 1.67 L/h, a diesel transit bus 3.67 L/h, a diesel delivery truck 3.18 L/h and a
tractor-semitrailer 2.42 L/h. The bands take a value inside that measured range, placed by era,
and scale it by the square root of the object's power ratio to the band anchor, where the anchor
is the power at which the band value applies:

| Band | Buses, L/h at anchor | Goods, L/h at anchor | Anchor, kW |
|---|---|---|---:|
| to 1947 | 1.8 | 1.5 | 70 |
| 1948-1964 | 2.0 | 1.6 | 90 |
| 1965-1989 | 2.4 | 1.9 | 120 |
| 1990 onwards | 2.8 | 2.1 | 180 |

Petrol: 1.2 L/h at 40 kW to 1947, 1.1 L/h at 50 kW from 1948 for buses; 0.9 L/h at 40 kW to 1947,
0.85 L/h at 50 kW from 1948, 0.9 L/h at 50 kW from 1965 for goods. The passenger bands include
saloon lighting and the heater load; the goods bands are engine idle only.

## 6. Electric, battery and maglev

**EMU motor cars.** The published hotel load is 15 to 25 kWe per vehicle for a train without air
conditioning, and 200 kWe for a four-car Class 385, which is 50 kW per car with air conditioning
(IMechE, 2020). A 1931 Manchester-Altrincham electric train had a 25 kW auxiliary transformer for
lighting and heating, which is about 8 kW per car if the set was three cars.

| Era | kW per car | Basis |
|---|---:|---|
| to 1919 | 4 | lighting and control, no electric heating |
| 1920-1947 | 8 | 25 kW per three-car train, 1931 |
| 1948-1979 | 12 | lighting and electric heating, no air conditioning |
| 1980-1999 | 20 | lighting, heating, passenger information, no air conditioning |
| 2000 onwards | 40 | air-conditioned stock; between the Class 385's 50 kW per car and the 33 kW per car implied by the Class 357's 92 kWh auxiliary total over 70 km, quoted in gate4 check 3 |

**Electric locomotives.** A locomotive has no passenger accommodation, so its auxiliary load is
traction cooling, the compressor, control and lighting. Traction cooling scales with installed
power, and the rate is `0.008 x P + 3` kW, which gives 32.8 kW for a Class 90 and 40.6 kW for a
Class 91. The Class 91's 30 kWh/h engine default in
[gate4-comparative-checks](gate4-comparative-checks.md) section 5.3 is the cross-check.

**Trams.** The auxiliary load is per tram, and the pakset models an articulated tram as several
vehicle sections, so the tram total is apportioned across the powered sections: two powered
sections of a five-section tram each take half the total. The total is 50 kW for a modern
air-conditioned tram (the maximum auxiliary draw quoted for the Melbourne new rolling stock; the
CAF Urbos AXL's two 50 kVA auxiliary converters are the rated capacity above that draw), 6 kW for
1948-1989, 4 kW for 1900-1947 and 1.5 kW before 1900. The 1990-onward total is divided by the
number of powered sections in the file, so a Flexity 2 reads 25 kW on each of its two powered
sections and the tram total is 50 kW.

**Trolleybus and battery bus.** A trolleybus draws 4 kW for saloon lighting, windscreen and saloon
heating and the compressor; it has no engine idle. The battery bus draws 2 kW from its traction
battery.

**Maglev.** The Transrapid consumes about 150 kW per section to maintain the support and guidance
function and to run the air conditioning (IMAB, 2005). The pakset maglev car is treated as one
Transrapid section and takes 150 kW. The Japanese SCMaglev's designed onboard supply of 25 kW is
the hotel-only lower bound; the difference is the levitation load, which no other field
represents.

**Bi-mode and tri-mode rail vehicles.** The twelve bi-mode blocks take one value per mode, in the
order of `engine_type`. An electric mode of a multiple unit takes the EMU hotel load; an electric
mode of a locomotive takes `0.008 x P + 3`; a battery mode takes 2 kW; a diesel mode takes the
locomotive law or the DMU law as its role requires. The Class 88's electric mode takes 35,000 Wh/h
and its diesel mode 9,285 mL/h (section 5). The row's `unit` field lists the units in the
same order.

## 7. How the rate is split across motor cars

- An EMU (electric multiple unit) or DMU (diesel multiple unit) **motor car** — the powered car of
  the unit — carries its own car's hotel load or idle load. A trailer car carries
  none, because this pass covers powered vehicles only. The unit total is therefore low by the
  trailer cars' share; section 10 records this as an open question.
- An **articulated tram** is one vehicle modelled as several sections. The tram total is divided
  by the number of powered sections in the file, and each powered section carries its share.
- A **maglev car** carries 150 kW; every maglev car in the pakset is powered.
- A **locomotive** carries its own auxiliary load only. Train heating and the hotel load of hauled
  coaches are not charged; section 10 records this.

## 8. Coverage

| Folder | Powered fuelled blocks | Rows written | Classes |
|---|---:|---:|---|
| `New/trains/` | 740 | 740 | 7 |
| `New/trams/` | 66 | 66 | 2 |
| `New/narrowgauge/` | 17 | 17 | 2 |
| `New/bus/` | 587 | 587 | 6 |
| `New/maglev/` | 22 | 22 | 1 |
| `New/london-underground/` | 111 | 111 | 3 |
| **Live total** | **1,543** | **1,543** | **18** |
| `New/livery-trains/` (deprecated) | 33 | 33 | 4 |

Every powered, fuelled vehicle block in the six compiled folders has exactly one row; there are no
duplicates, no gaps and no non-integer values. The 33 rows for `New/livery-trains/` are retained
only as a record: the folder is **fully deprecated** `[USER-DIRECTION:2026-12-04]`, is not in
`New/Makefile`, is not compiled, and is excluded from the live total. The grades are 6
`MEASURED` (the six steam trams), 1,070 `DERIVED` and 480 `ESTIMATE`, with the twelve bi-mode
rows carrying one grade per mode. The CSV is reproducible from `ai/temp/aux_build.py` (first
five folders) and `ai/temp/aux_extend.py` (the two added folders) while the scratch area survives.

The six live folders use 18 classes; `london-underground/` introduces no new class. Section 9
gives its counts and the object-to-class mapping.

Objects deliberately not covered:

- **36 bio objects** (21 in `bus/`, 6 in `trains/`, 6 in `trams/`, 3 in `narrowgauge/`): horses,
  the man on a bicycle, the livestock drover, the post boy and the pack horses. They are powered
  but not fuelled: `fuel[bio]` is zero in `New/config/fuel.tab` and their fodder is charged through
  `fixed_cost`, so there is no fuel unit for a rate.
- **Every block with `power = 0`**: coaches, wagons, tenders, the middle and rear units of
  Garratts, tram trailers, EMU trailer cars, and the unpowered carriage stock in
  `london-underground/` (the District and Metropolitan four-wheel and bogie coaches, the
  Ashbury and Dreadnought coaches). The deprecated `livery-trains/` folder is excluded.

## 9. London Underground and the deprecated livery folder

`london-underground/` carries 111 live rows. `livery-trains/` carries 33 rows retained only as
a record; that folder is **fully deprecated** `[USER-DIRECTION:2026-12-04]`, is not compiled,
and is excluded from the live total. Every row reuses a class from section 3; no new class,
formula or source is introduced.

### 9.1 London Underground

The 111 powered blocks divide by role:

| Class | Blocks | Count by value | How the class is applied |
|---|---|---:|---|
| `electric.rail.mu` | 96 | 4 kW: 26; 8 kW: 19; 12 kW: 18; 20 kW: 23; 40 kW: 10 | the EMU hotel table of section 6 by introduction year |
| `electric.rail.loco` | 6 | 3.68, 4.20, 7.77, 8.12 (twice), 10.12 kW | `0.008 x P + 3` kW with each object's own power |
| `steam.rail` | 9 | 29.6 to 49.06 kg/h | the grate law of section 4 with each class's grate |

The nine steam locomotives are the Metropolitan A, B, C, E, F, G, H and K classes and the Burnett
tank. All nine already have a row in `New/steam-physics-calcs.ods`, sheet `Extrapolation`, so the
grate is the same measured sheet figure the main-line locomotives use: A 19.0, B 16.0, C 16.0
(sheet row `Met C Class`), E 17.0, F 18.0, G 21.4, H 21.4, K 25.0 (sheet row `Metropolitak K
Class`) and Burnett 22.5 sq ft. The two sheet rows whose spelling differs from the object name are
matched by the alias table in `ai/temp/aux_extend.py`.

The six electric locomotives are `1890TubeStockLoco` (85 kW), `1900TubeLoco` (150 kW),
`DistrictElectricLoco` (596 kW), `MetBTHLoco` (640 kW), `MetCamelbackLoco` (640 kW) and
`Metropolitan-Vickers` (890 kW). Each takes its own power in the locomotive formula.

The 96 motor cars take the per-car hotel value of their era. A tube car carries 26 to 58 seats
against 60 to 80 in the main-line EMU cars the anchor was derived from, so the per-car value is an
upper bound for tube stock; the Docklands Light Railway cars carry 42 to 52 seats and take the same
class value. The class is kept unchanged because the published band it rests on is per vehicle and
cannot distinguish the floor areas, and the note on each row states the bound.

### 9.2 Livery stock

The 33 powered blocks are livery variants of five classes already in the table. Each row copies the
value of the object it duplicates and names it:

| Livery objects | Blocks | Source row | Value |
|---|---:|---|---|
| `BR-Class43(...)` | 10 | `trains/br-cl43.dat` `BR-Class43` | 16,640 mL/h |
| `BR-Class43Rear(...)` | 10 | `trains/br-cl43.dat` `BR-Class43Rear` | 9,670 mL/h |
| `BR-Class90(...)` | 2 | `trains/br-cl90.dat` `BR-Class90` | 32,840 Wh/h |
| `BR-Class91(...)` | 3 | `trains/br-cl91.dat` `BR-Class91` | 40,600 Wh/h |
| `LNER-A1(...)` | 3 | `trains/lner-a3.dat` `LNER-A3` | 88,660 g/h |
| `LNER-A4(...)` | 5 | `trains/lner-a4.dat` `LNER-A4` | 88,660 g/h |

The livery Class 43 power cars are identical in the `.dat` to `trains/br-cl43.dat`: 1,678 kW,
70 t, 200 km/h, introduced 1976. The livery A1/A3 and A4 objects carry different `power` and
`speed` values from their main-table counterparts, but the auxiliary rate depends on the boiler
grate, which is the class property (41 sq ft for both), so the value is the same. The livery file
`lner-a3.dat` names its objects `LNER-A1`, the pre-rebuild class name; the A1 and A3 share the
41 sq ft grate, so the mapping to `trains/lner-a3.dat` `LNER-A3` holds.

**A defect in the existing table.** `trains/br-cl43.dat` `BR-Class43Rear` holds 9,670 mL/h,
the DMU-car value, while `BR-Class43` holds 16,640 mL/h, the locomotive value; the two are
identical 1,678 kW power cars. The rear car's name contains `Rear`, which was read as a
multiple-unit car marker. The existing row is left unchanged in this pass, as instructed, and the
livery rear rows reproduce its value so that the table stays consistent with the object it
duplicates. Both should be corrected to the locomotive value in a later pass.

## 10. Open questions

- **Trailer cars and hauled coaches carry no rate**, so a multiple unit's or a hauled train's
  hotel load is under-charged by the share of its unpowered vehicles. Charging the unit total on
  the motor cars, or allowing a rate on unpowered stock, is a decision for the engine and the
  pakset owner.
- **Train heating and electric train heating supply (ETH) are not charged.** A diesel or electric
  locomotive supplying steam heat or 415 V to its coaches burns fuel that no field represents. The
  locomotive rows carry their own auxiliary load only.
- **No measured British DMU idle rate was found.** The class rests on the road-engine band. A
  Leyland 680 or Rolls-Royce C6 data sheet stating idle fuel in L/h would raise the class from
  `DERIVED` to `MEASURED`.
- **The Sentinel boiler grates are secondary transcriptions** from preservation sources, not
  manufacturer specification sheets read directly. The Commercial Motor and steamwagon.com figures
  are stronger; the Sentinel Standard, Super Sentinel and DG figures would benefit from a Sentinel
  catalogue or Boiler Inspectorate record.
- **The pre-1920 tram and EMU hotel loads are estimates.** No measured auxiliary load for an early
  electric tram or an early EMU was found; the 1931 Manchester-Altrincham 25 kW transformer is the
  nearest anchor.
- **The maglev load is a Transrapid section figure applied to a fictional car.** If the pakset
  maglev is meant to be a smaller vehicle, the value scales with floor area.
- **No load is given to unpowered rail vehicles, but the engine charges every vehicle in a
  consist.** A future pass could split a unit total across the motor cars, which needs the unit
  formation for each class.

## Sources

1. NYSERDA, *Demonstration of Idle Reduction Technology for Short-Line Railroads*, August 2012, Table 2: <https://www.nyserda.ny.gov/-/media/Project/Nyserda/Files/Publications/Research/Transportation/Demonstration-Idle-Reduction-Technology.pdf>
2. US EPA, *Rail Facility Best Practices to Improve Air Quality* ("3 to 5 gallons per hour"): <https://www.epa.gov/ports-initiative/rail-facility-best-practices-improve-air-quality>
3. Oak Ridge National Laboratory, *Transportation Energy Data Book*, Fact of the Week 861, 23 February 2015: <https://tedb.ornl.gov/fotw/861/>
4. Khan, Clark, Gautam et al., "Idle Emissions from Medium Heavy-Duty Diesel and Gasoline Trucks", *J. Air & Waste Manage. Assoc.* 59:3 (2009) 354-359: <https://doi.org/10.3155/1047-3289.59.3.354>
5. F. Schmid, "Train operators juggle comfort and efficiency as phones and cooling gobble energy", *IMechE News*, 16 April 2020: <https://www.imeche.org/news/news-article/train-operators-juggle-comfort-and-efficiency-as-charging-and-phones-gobble-energy>
6. Atkins/AusRAIL 2019, *New Traction Power Technologies to Improve the Melbourne Tram Network*: <https://www.atkinsrealis.com/~/media/Images/S/SNC-Lavalin/content-images/events/AusRAIL2019_Technical%20Paper-New%20Tram%20Technologies-Final%20AC-DEA1.pdf>
7. CAF, *URBOS AXL for Stockholm Lokaltrafik A36 Tram Units*, Environmental Product Declaration: <https://api.environdec.com/api/v1/EPDLibrary/Files/EPDs/0530b2c9-3345-4c2d-93b5-4c318b373190/Documents>
8. IMAB, *Jahresbericht 2005*, "Bordenergieversorgung des Transrapid": <https://www.tu-braunschweig.de/index.php?eID=dumpFile&f=30414&t=f&token=a048d9668b6a5dce38dfbae1d6f141a26837bd06>
9. *RTRI Quarterly* 47:1, "Development of Linear Generator System Combined with Magnetic Damping Function" (SCMaglev 25 kW): <https://www.jstage.jst.go.jp/article/rtriqr/47/1/47_1_18/_pdf/-char/en>
10. Hansard, "Mineral Train Delay, Cricklewood", question by Mr Piratin (10 cwt in 8 h 20 min with steam up): <https://hansard.parliament.uk/debates/GetDebateAsText/71af3aed-5870-4cb5-83a0-2d341573059a>
11. [steam-tram-derivation](steam-tram-derivation.md) section 3.3, from D. Kinnear Clark, *Tramways: Their Construction and Working*, 1894.
12. *Commercial Motor*, 10 February 1910, "Boilers for Steam Wagons and Tractors" (Foden grate): <https://archive.commercialmotor.com/article/10th-february-1910/3/boilers-for-steam-wagons-and-tractors>
13. *Commercial Motor*, 6 June 1912, "Record Low Coal Consumption by a Garrett" (Garrett grates): <https://archive.commercialmotor.com/article/6th-june-1912/17/record-low-coal-consumption-by-a-garrett>
14. Steamwagon.com, "Garrett Undertype Wagon Boilers": <https://steamwagon.com/garrett-undertype/garrett-undertype-wagon-boilers>
15. Sentinel boiler data, transcribed in a preservation forum thread: <https://www.practicalmachinist.com/forum/threads/steam-lorries-photos.115478/>. Secondary transcription; used with that caveat.
16. `New/steam-physics-calcs.ods`, sheet `Extrapolation` column G and tab `Applied`; read directly from the file.
17. [gate4-comparative-checks](gate4-comparative-checks.md) section 5.3 (engine auxiliary defaults) and 5.1 (Class 390 split).
18. [engine-one-force-handoff](engine-one-force-handoff.md) section 2 (field defaults) and 3.3 (land action list).
