---
status: draft
verified: none
---
# Fuel consumption recalibration for the work-based charge

**Covers**: every `fuel_per_kwh`, `aux_fuel_per_hour`, `regen_braking_percent`, `fuel_ref_weight`, `fuel_model` and `fuel_air_resistance` value in `New/`, the retirement of `fuel_per_km`, `calibration_speed` and `cut_off_speed` on land vehicles, the net fuel price series in `New/config/fuel.tab`, the duty series in `New/config/prices.tab`, and the `range` values that depend on them.

**Status**: implemented on 2026-12-03. The applied values, the gates that were run and the
open items are in [pass-2026-12-03](pass-2026-12-03.md). The specification below is kept as the
derivation record; where the implementation corrected it, the correction is stated in place and
in the pass document.

## Sequencing

The engine change is implemented first. No `.dat` value is written until it lands, for three reasons: the pakset figures are expressed in fields that do not exist yet; the net price series in `New/config/fuel.tab` and the duty series in `New/config/prices.tab` are read differently under the new engine, so writing them early would change the present balance; and the gates in section 10 depend on a built binary.

Research and derivation are not blocked by that and may run in parallel, because they produce target rows rather than applied values: the historical fuel duty series and the Climate Change Levy scope in section 12, the water and air re-audits in sections 6 and 7, and the `fuel_per_kwh` derivation tables in section 3. Every one of those rests on published specifications or on evidence already in the knowledge base, not on the engine.

**Re-read the engine note's final state before the first target row is written.** Field names, units and defaults are the engine's to fix, and this document quotes them as they stand in the specification. If the implementation settles a different name or a different default for `fuel_ref_weight`, `fuel_model`, `aux_fuel_per_hour` or the duty key, this document must be corrected first, so that the values are not written against a field that does not exist.

Two further consequences for a later agent. First, the 22 maglev objects in `New/maglev/` must not be touched until the maglev electrification requirement in section 11 of the engine note is implemented; until then an `electric` maglev cannot leave its depot. Second, `New/steam-physics-calcs.ods` and the `.dat` figures derived from it should be corrected in the same pass, not separately, so that the spreadsheet and the data never disagree about which row a value came from.

Read [fuel-consumption](../fuel-consumption.md) for the charge in the checked-out engine and [evidence-standards](../evidence-standards.md) for the row schema and the application gate.

## 1. What changes and why

The checked-out engine charges one hourly fuel rate divided by a speed, first by the current speed while accelerating and then by an uncapped power-limited speed at cruise. The rate is fixed per vehicle, so the same value must serve a locomotive on a fast express and on a slow freight, and the cruise branch makes fuel depend on installed power rather than on the work done. No choice of `.dat` values resolves this, for the reasons recorded in [consistency-anomalies](../consistency-anomalies.md) and [fuel/calibration-feasibility](calibration-feasibility.md).

Under the replacement charge, a land vehicle's fuel follows the mechanical work the consist performs, converted by one figure per traction mode, plus a per-hour auxiliary rate. Water and air keep a cruise figure scaled by mass, speed and, for water, hull resistance. This note states what the pakset must write for each of those quantities and how each is derived from evidence already on disk.

**No existing `fuel_per_km` value for a land vehicle is carried over.** Every one of them was fitted under the charge being replaced, either as a service average or as a rated-power duty, so each is a number about a different quantity. The water and air `fuel_per_km` values were derived without that fitting, but they still require the audit in sections 6 and 7 before they can be applied.

## 2. Terms

- **Specific consumption** (`fuel_per_kwh`): fuel or energy per kilowatt-hour of positive mechanical work at the wheels.
- **Auxiliary rate** (`aux_fuel_per_hour`): fuel or energy per hour for everything except propulsion: idling, cooling, heating, lighting, catering, boiler standby.
- **Reference state**: the speed and gross mass at which a water or air vehicle's `fuel_per_km` holds.
- **Brake-specific fuel consumption**: grammes of fuel per kilowatt-hour of shaft work, for a compression-ignition or spark-ignition engine.
- **Thermal efficiency**: the fraction of the coal's calorific value delivered as work at the drawbar, for a steam engine.
- **Class**: a group of like vehicles inside a waytype and traction type sharing the factors that determine the quantity, as defined in [evidence-standards](../evidence-standards.md).

## 3. Values to write on land vehicles

Set `fuel_per_km`, `calibration_speed` and `cut_off_speed` to `0` on every powered land vehicle. A non-zero `fuel_per_km` makes the engine prefer it over `fuel_per_kwh` when it computes the reference figure used for delivery cost and consist orders, which would reintroduce the retired quantity.

### 3.1 Electric traction

`fuel_per_kwh = 1000 / eta`, where `eta` is the efficiency from the pantograph or shoe to the rail at rated output. The only published figure stating both ends is the Class 390 in RSSB T618, 5.1 MW at the rail against 6.7 MW at the overhead line, giving `0.76`.

| Class | `eta` | `fuel_per_kwh` | Basis |
|---|---:|---:|---|
| 25 kV AC, introduced 1990 or later | 0.76 | 1316 | RSSB T618, Class 390 |
| 25 kV AC, introduced before 1990 | 0.78 | 1282 | estimate: transformer, rectifier and DC motors, worse than a modern converter drive |
| DC, introduced 1990 or later | 0.88 | 1136 | estimate: chopper or inverter drive with no transformer |
| DC, introduced 1930 to 1989 | 0.72 | 1389 | estimate: series-resistance control in circuit at rated speed and DC motors |
| DC, introduced before 1930 | 0.80 | 1250 | estimate: DC motors and gearing at rated speed |
| Tram, introduced before 1990 | 0.72 | 1389 | as DC 1930-1989 |
| Tram, introduced 1990 or later | 0.78 | 1282 | estimate: modern tram traction chain without a transformer |
| Trolleybus, introduced before 1960 | 0.72 | 1389 | as DC 1930-1989 |

`fuel/rail-derivation.md` §1.3 assigned pre-1970 DC stock a higher efficiency than modern AC stock, because it took the AC figure from a measured whole-chain ratio and the DC figure from motor and gear losses alone. That ordering is withdrawn: the series-resistance losses of pre-1970 DC control are part of the chain and must be charged.

Set `regen_braking_percent = 35` on electric stock introduced from 1990 that is documented as regenerative, including the Classes 390, 395, 700, 720, 745 and 800, the modern tram and metro classes, and the electric and battery buses. Leave it `0` on everything else, including all resistor-controlled stock.

### 3.2 Diesel and petrol traction

`fuel_per_kwh = BSFC / density / eta_transmission`, where `BSFC` is brake-specific fuel consumption in grammes per shaft kilowatt-hour, density is `835` grammes per litre for rail diesel and `720` for rail petrol, `840` for road diesel and `735` for road petrol, and `eta_transmission` is `0.85` for diesel-electric, `0.82` for diesel-hydraulic, `0.88` for diesel-mechanical and `0.88` for a road gearbox. The two road densities are the ones in [fuel/road-derivation](road-derivation.md) §1.4; the values in the table below are reproduced exactly by them (400 / 735 / 0.88 = 618, 340 / 735 / 0.88 = 526, 315 / 735 / 0.88 = 487).

| BSFC | Applies to | `fuel_per_kwh`, diesel-electric mL | Basis in [fuel/rail-derivation](rail-derivation.md) §1.2 |
|---:|---|---:|---|
| 195 | Class 60, Classes 68 and 70 | 275 | Mirrlees MB275 benchmark |
| 200 | Diesel rail introduced 1995 or later | 282 | 1987 best new engine |
| 205 | Class 66 | 289 | anchored on the 1987 band |
| 210 | Diesel rail introduced 1985 to 1994 | 296 | 1987 survey, 198 to 216 |
| 215 | HST power car, Classes 56 and 58 | 303 | estimate for 1970s high-speed four-strokes |
| 228 | Classes 37, 44 to 47 and 50 | 321 | Sulzer 12LDA28 and English Electric 12CSVT measurements |
| 235 | Diesel rail introduced before 1955 | 331 | estimate: pre-war and immediate post-war engines |

Road diesel uses the era bands already stated in [fuel/road-derivation](road-derivation.md) §1.4: `260` before 1960, `235` to 1990 and `210` after, giving `352`, `318` and `284` millilitres per wheel-kilowatt-hour at `eta_transmission` `0.88` and density `840`. Road petrol uses `400` before 1930, `340` to 1960 and `315` after, giving `618`, `526` and `487`. Edwardian petrol vehicles introduced before 1920 take `800` to `1100`, because their overall wheel efficiency was about 10 to 14 per cent; that band is an estimate anchored on the 4 to 6 miles per gallon recorded in `fuel/road-derivation.md` sources `S5` and `S9`.

`fuel/road-derivation.md` states that a road figure was capped against "the flow the engine could physically deliver at full output". That cap belonged to the retired charge and is withdrawn with it.

### 3.3 Steam traction

`fuel_per_kwh = 1000 / (calorific_value × thermal_efficiency)`, where calorific value is in kilowatt-hours per kilogramme and thermal efficiency is the fraction delivered at the drawbar.

Calorific values come from `New/steam-physics-calcs.ods`, sheet `Theoretical figures`: `8.08` for coke, `8.115` for bituminous coal, `9.078` for Welsh steam coal, `6.784` for sub-bituminous and `6.053` for American coal. Thermal efficiency comes from sheet `Extrapolation`, column `Therm. Effic.`, which the checked-out workbook carries for 359 of its 372 locomotive rows and which runs from 1.1 per cent in 1813 to 6.6 per cent in 1957.

Examples: a bituminous class at 5.8 per cent is `1000 / (8.115 × 0.058) = 2125`; a Welsh-coal class at 6.0 per cent is `1000 / (9.078 × 0.060) = 1836`; a coke-fired engine at 2.2 per cent is `1000 / (8.08 × 0.022) = 5626`.

Steam trams take `4420` grammes per wheel-kilowatt-hour, from the measured 2.8 per cent thermal efficiency on coke at 8.08 kilowatt-hours per kilogramme recorded in [fuel/steam-tram-derivation](steam-tram-derivation.md).

Boiler standby and radiation loss are charged through the engine's derived auxiliary default of one fifth of the full-firing rate, so no `aux_fuel_per_hour` value is needed unless a class has a measured standby figure of its own.

### 3.4 Battery and fuel cell

`fuel_per_kwh` is battery-to-wheel: `1000 / eta_battery_to_wheel`, with `0.85` for battery and `0.40` for fuel cell, giving `1176` and `2500` watt-hours per wheel-kilowatt-hour. Do not also deduct the round-trip loss in the object: `vehicle_desc_t::get_fuel_cost_per_unit` applies it once when it divides the electricity price by the same efficiency.

### 3.5 Auxiliary rate

Omit `aux_fuel_per_hour` on every vehicle except one with a measured figure of its own. The engine derives a default from the traction type, waytype and passenger capacity, as stated in the engine note section 5. Write it explicitly on the six steam tram engines, whose measured standby firing is recorded in [fuel/steam-tram-derivation](steam-tram-derivation.md), and on any vehicle whose measurement is better than the default.

## 4. Rolling resistance and fuel air resistance

The charge uses the existing `rolling_resistance` field, whose defaults are in `vehicle_desc_t::get_rolling_default`. It is a real coefficient, so the pakset may recalibrate it, and road needs era values: `0.015` before 1928 for solid tyres, `0.0095` to 1964 for cross-ply, `0.007` for later cross-ply and light commercial vehicles, and `0.0055` for articulated lorries on radial tyres. Rail, tram and narrow-gauge values already in the tree need no change.

The charge uses a separate air-drag coefficient from the `air_resistance` field that the movement code reads, so that acceleration, hill-climbing speed and timetables do not change. The engine supplies waytype and body-class defaults for that separate coefficient. Write `fuel_air_resistance` only where a vehicle's aerodynamics differ materially from its class default, for example a streamlined locomotive or a vehicle with a large frontal area for its mass. Record the basis for each override.

## 5. Prices: one net series per product, and separate duty

**`New/config/fuel.tab` holds net-of-tax prices.** Every series in it is the price of the fuel itself, excluding fuel duty, value added tax and the Climate Change Levy. The pakset agent must ensure that no tax is left inside a `fuel[...]` value. This is a user direction; record it in the pass document.

**There is one series per product and no waytype dimension.** A difference between two users of the same product is small relative to the price itself and is difficult to research, so a separate series per user is not written. One basis per product is chosen, and where the choice departs from one user's true price the departure is recorded with its magnitude.

Duty is a separate additive series in `New/config/prices.tab` under keys of the form `fuel_duty[engine,waytype]`, defaulting to `0`. The `0` default is the correct value for coal and steam, sail, bio, jet kerosene (avtur), electric traction, battery and fuel-cell modes that fall back to electric, and every year before the duty existed. A duty of 52.95 pence per litre is stored as `10166`, which is the same unit as the corresponding `fuel[...]` series. The non-zero keys are road petrol and road diesel at the full hydrocarbon-oil duty; rail, narrow-gauge, marine and diesel-air vehicles at the rebated gas-oil rate; petrol rail and marine vehicles at the light-oil rate; and petrol aircraft at the aviation gasoline rate, which is one half of the light-oil rate from 9 March 1982 to 31 October 2008 and a free-standing rate from 1 November 2008. The waytype dimension survives in the duty keys alone, because a duty is defined by who pays it and removing it would charge railway and marine diesel the road rate. Source and decision: [duty-series-research](duty-series-research.md) sections 6, 6.1 and 7.

### 5.1 The product series

| Key | Product and basis | Source | Status |
|---|---|---|---|
| `fuel[steam]` | coal, delivered basis where available, pithead otherwise | [fuel/coal](coal.md) | measured for the 1750s to 1860s, 1913 to 1944 and 1993 to 2025; the 1861 to 1912 gap is interpolated and must be marked as such |
| `fuel[diesel]` | gas oil net of duty, one series for road, rail and water | QEP table 4.1.2 excluding duty and VAT from 1990; duty subtracted from the gross series before 1990; table 3.1.3 delivered industrial gas oil from 1993 | the net value before 1990 is `DERIVED` from the published duty rate, not measured |
| `fuel[petrol]` | motor spirit net of duty, one series for road and piston aircraft | QEP table 4.1.2 excluding duty and VAT from 1990; duty subtracted before 1990 | as above |
| `fuel[turbine]` | jet kerosene | IATA and Platts series already in the file | refinery-gate assessment, already net of duty |
| `fuel[electric]` | **industrial bulk electricity**, one series for rail, tram, metro, trolleybus and battery or fuel-cell charging | QEP table 3.1.3 manufacturing electricity | replaces table 3.4.1, which is a small non-domestic basis |
| `fuel[bio]`, `fuel[sail]` | zero | already zero | no change |

The `fuel[electric]` basis changes from QEP table 3.4.1 to table 3.1.3. Every electricity user in the pakset is a bulk traction user drawing from a depot or a traction supply, so the manufacturing series is the correct single basis and the small non-domestic series is not. The two differ by about 15 per cent in 2000 and about 47 per cent in 2025, so this is a change of substance, and it moves electrification economics in the correct direction.

### 5.2 Accepted approximations

Record each of these in the pass document with its magnitude, because each is a known departure from the true price of one user's fuel.

1. **Marine fuel.** Ships buy the `fuel[diesel]` series. Heavy fuel oil per litre was close to distillate in 2025 and about half its price in 2000, so shipping fuel is overstated in eras when heavy fuel oil was cheap, which is most of the period before about 2005. No British bunker price series was located, so a proxy of some kind is unavoidable.
2. **Aviation gasoline.** Piston aircraft buy the `fuel[petrol]` series. Avgas is a different grade with a higher octane rating. Net of duty the product difference is the smaller part of the price gap, so the approximation is closer than a comparison of gross prices suggests.
3. **Oil-fired steam ships and locomotives** are coded `engine_type=diesel` and so buy the gas oil series, which is the intended treatment recorded in [fuel/water](water.md).
4. **Coke.** Coke costs 1.5 to 2.5 times coal per tonne as [fuel/coke](coke.md) records, and the single coal series cannot charge the premium. The steam trams and the pre-1842 locomotives that burned coke therefore pay the coal price, so their fuel cost is understated.

### 5.3 Duty series

Write `fuel_duty[diesel,road]` and `fuel_duty[petrol,road]` for the road fuels; `fuel_duty[diesel,track]`, `fuel_duty[diesel,narrowgauge_track]`, `fuel_duty[diesel,water]` and `fuel_duty[diesel,air]` for the rebated gas oil of railway, marine and diesel-air vehicles; `fuel_duty[petrol,track]` and `fuel_duty[petrol,water]` for petrol rail and marine vehicles; and `fuel_duty[petrol,air]` for aviation gasoline. Leave `fuel_duty[electric,...]` and `fuel_duty[turbine,air]` absent: electric traction is exempt from the Climate Change Levy and aviation turbine fuel is fully rebated. The rates and their sources are in [duty-series-research](duty-series-research.md) sections 6, 6.1 and 7. The `fuel[diesel]` product series is one gas-oil price for road, rail and water; the waytype difference is carried only by the duty series.

The duty series is a research task. Two routes exist and both are obtainable:

- 1990 onwards: the tax-exclusive counterpart published beside each QEP series gives the duty directly as the difference.
- Before 1990: hydrocarbon oil duty rates are published in the Finance Acts and the annual abstracts, so the duty is the difference between the gross series and the published rate. Record those rows as `DERIVED` with the statute or table named.

**A pakset that leaves the road duty at `0` is not balanced.** Duty is about 54 per cent of the 2025 retail diesel price in the evidence file, and a substantial share of the gross price in every year the duty existed. Charging net fuel with no duty makes road haulage and motoring far cheaper than they were and overstates their return on capital, in an era-dependent way. The duty series is part of the calibration, not an optional extra.

### 5.4 Existing defects corrected in this pass

The 1968 `fuel[steam]` value of `55` implies GBP 2.91 a ton between neighbours of GBP 4.55 and GBP 5.73, and interpolation gives about `103`. The series has no 1920 spike, although average pithead proceeds reached 48s 7d against 29s 4d in 1919.

### 5.5 Hydrogen and maglev

**Decision.** `maglev_track` is electrified by construction and the 22 objects in `New/maglev/` are modelled as `engine_type=electric`. There is no overhead-line object on a guideway, because the guideway itself is the power supply.

**Blocking prerequisite.** The objects cannot be switched by changing the engine type alone. `maglev_rail_vehicle_t` derives from `rail_vehicle_t`, so `rail_vehicle_t::check_next_tile` requires `sch->is_electrified()` whenever the consist needs electrification, and `convoi_t::select_traction_mode_for_way` skips an electric mode when the way is not electrified. `weg_t::is_electrified()` is a flag set only where an overhead-line way object has been placed (`wayobj_t::finish_rd`), and `New/ways/electrification.dat` is the only way-object file in the tree, covering `road`, `track` and `tram_track`. A maglev switched to `electric` today would therefore refuse to leave its depot. The engine must treat `maglev_track` as electrified before the 22 objects are changed; the requirement is in the engine note.

**Admission is not affected.** `New/depots/maglev-depot.dat` declares no `traction_type` list, so it admits any traction suited to its waytype, and `New/depots/modern-train-depot.dat` lists `electric` at index 0. No depot change is needed.

**No savegame migration is needed.** `weg_t::rdwr` reads the saved flag byte but restores only `HAS_SIDEWALK`, so `IS_ELECTRIFIED` is discarded on load and recomputed from the way objects. Electrification is derived state.

**Why the objects were on hydrogen.** Git records the whole of it, and the user's recollection is correct on both points.

- Before 2017-02-23 every object in `New/maglev/` was **`engine_type=battery`**.
- Commit `a71b7f047` on 2017-02-23 changed all of them to `engine_type=hydrogene`. Its message reads: "CHANGE: The maglev vehicles are now encoded as `hydrogene` (which is not useful given that there is a separate `fuel cell` option, and no hydrogen propulsion system that is not fuel cell based is likely) **to allow for battery operated vehicles such as the Optare Solo EV**".
- Fuel data did not exist until commit `934edfdbc` on 2022-06-23, over five years later.

So the maglev was moved off `battery` to vacate that traction type for the Optare Solo EV, `electric` was unavailable because no way object could electrify a guideway, and `hydrogene` was the fallback. The author recorded at the time that the label was not useful. No hydrogen design intent exists, and none was ever recorded.

This also corrects the earlier reading of the vehicle's own model. A maglev carrying its own energy store, which is what `battery` meant and what `hydrogene` continued to mean, is not how a maglev works: the guideway supplies the power. `electric` on an electrified guideway is the first representation of these vehicles that matches the machine.

The fuel side is a later retrofit onto an arbitrary label. `New/config/fuel.tab` holds the disabled `fuel[hydrogene]` series as a byte-for-byte copy of `fuel[electric]` under the header "Not specified: use the default efficiency based fallback", the pakset's cost tooling groups `hydrogene` with `electric` as current collection (`New/ai/cost-balancing/build_range_targets.py`, `New/ai/cost-balancing/audit_range_coverage.py`, [evidence-standards](../evidence-standards.md)), and only [fuel/rail-derivation](rail-derivation.md) §1.4 treated the label as a real fuel, inventing a `0.50` fuel-cell efficiency described there as "ESTIMATE for a 2030s unit".

The consequence for this pass: the `0.50` factor in the present figures is an artefact of that retrofit and is discarded when the 22 objects are re-derived as electric traction.

**Fuel figures.** These 22 objects must be derived as electric traction, not as hydrogen. The present figures embed a fuel-cell factor of `0.50` on top of the `0.85` linear-motor factor and a `0.60` duty; for example `BR-Ultra-450(front)` carries `11163` Wh per kilometre at 430 km/h, which is not an electric figure. Under the work-based charge they take a `fuel_per_kwh` derived from the linear-motor and converter efficiency, and no `fuel[hydrogene]` series is written.

## 6. Water

Keep `fuel_per_km` as the cruise burn at the object's `speed`, and write `fuel_ref_weight`.

**Set `fuel_per_kwh` to `1` on every fuelled water mode.** A zero value selects the legacy
per-kilometre charge and bypasses the water law altogether. The value cancels in the charge because
the propulsive term is expressed as the equivalent force `q_prop_per_km × 3600 / fuel_per_kwh`, so
any non-zero value reproduces the same fuel per kilometre. It is kept at `1` because the derived
steam auxiliary rate is `0.20 × power × fuel_per_kwh`; a physical coal figure there would add a
second boiler-standby charge on top of the water law's own five or ten per cent auxiliary split.

1. **Re-audit all 75 models.** `fuel/water-derivation.md` derived each figure from real installed power, published era marine specific consumption and a service load factor, and did not fit them to the retired charge. Three defects must be repaired before applying any value:
   - Twenty vessels carry a `.dat` `power` that disagrees with the power used in the derivation by three to thirteen times, for example `ClydeCargoSteamerHull` at 4,550 kW against 522 kW used.
   - `SSGreatEastern` carries a `.dat` `weight` of 3,000 tonnes against a real displacement of roughly 27,000 to 32,000 tonnes.
   - `HSS-1500`, `PSWaverley2` and `RMSColumba` have implied Admiralty coefficients outside the band that displacement hulls of their type occupy; `fuel/water.md` already records that the `HSS-1500` figure may be about twice too high.
2. **Write `fuel_ref_weight` as the laden displacement at which the figure holds.** Every vessel that carries cargo on separate `...Add*` hold objects, and every tug, must state it, because the engine cannot see a hold's payload from the hull and would otherwise scale from the bare hull weight. For a tug, state the documented towing displacement, so that running light falls and towing barges rises according to the two-thirds power law.
3. **Write `aux_fuel_per_hour` only where the derivation used a hotel or auxiliary share that is known separately.** The engine's water law splits a fixed five or ten per cent auxiliary share itself, so a value here replaces that split rather than adding to it.
4. **Set `fuel_model = 3` on the six diesel hovercraft**, whose resistance rises approximately linearly with speed rather than with its square.

## 7. Air

Keep `fuel_per_km` as the cruise burn at the object's `speed`, and write `fuel_ref_weight`.

**Set `fuel_per_kwh` to `1` on every aircraft for the same reason as water.** A zero value selects
the legacy per-kilometre charge and ignores the air law, `fuel_ref_weight` and `fuel_model`. The
value cancels in the charge; it is kept at `1` so that the passenger hotel term, `0.4 kW ×
fuel_per_kwh` per seat, is not multiplied by a physical fuel figure and added on top of the sector
burn.

1. **Set `fuel_ref_weight` to the cruise mass at which the figure holds**, normally operating empty weight plus half the trip fuel plus a representative payload. Every aircraft needs it, because the `.dat` `weight` field mixes operating empty weight, mid-cruise weight and maximum take-off weight between types, and the charge scales fuel by live mass divided by this figure.
2. **Re-derive the 23 documented types from the published sector burns** in `fuel/air-derivation.md` §2, using the inverse of the engine's climb charge rather than the ad-hoc climb-removal factors of `0.97`, `0.93`, `0.90` and `0.85` that the derivation used. The two must cancel exactly for the documented sector to reproduce its published burn.
3. **Re-derive the 85 modelled types** from published operating empty weight and maximum take-off weight, engine cruise thrust-specific fuel consumption and lift-to-drag ratio, calibrated so that the group reproduces the 23 documented types. The checked derivation understated every small and regional type by 18 to 24 per cent and overstated the 747-400 by 20 per cent.
4. **Set `fuel_model = 5` on the four airships**, which obtain lift from gas rather than from wings and take no wing-lift climb charge.

## 8. Range

`range` remains the distance on one full load of fuel. `New/ai/cost-balancing/audit_range_coverage.py` and [evidence-standards](../evidence-standards.md) currently divide usable capacity by `fuel_per_km`. Land vehicles no longer carry a meaningful `fuel_per_km`, so the audit must divide by the documented reference service consumption instead, and the row must name that reference. Water and air ranges are unchanged.

## 9. Order of work

1. Clean the source defects: the 22 post-1940 rows in `New/steam-physics-calcs.ods` carrying the sub-bituminous calorific value, the 18 stale cached cells, the 14 early rows with no grate area, the six steam tram rows, and the two mis-matched class rows.
2. Write `fuel_per_kwh`, `regen_braking_percent` and `fuel_model` for the 1,572 land modes from the tables in section 3.
3. Re-audit and write the water and air values per sections 6 and 7.
4. Write the net fuel series and the duty series per section 5, and confirm that no tax remains inside any `fuel[...]` value.
5. Recompute `range` per section 8.
6. Run the gates in section 10.

## 10. Gates

Each of these must pass before a target file is written, and the results are recorded in the pass document.

1. `validate_evidence.py` and `dat_pass.py --require-evidence` pass on every target row.
2. No powered land vehicle retains a non-zero `fuel_per_km`, `calibration_speed` or `cut_off_speed`.
3. Every water and air vehicle has a non-zero `fuel_ref_weight`, and every tug and hold-based ship has one that names its laden or towing displacement.
4. The comparative checks reproduce their measurements within the band stated beside each. Every figure below is the model divided by the measurement, and every measurement is independent of the values being written.

   | Check | Target |
   |---|---|
   | Class 66 with 30 container wagons, 60 km undulating (Steer 2025) | 1.01 |
   | Class 90 with 30 container wagons, 60 km undulating (Steer 2025) | 0.88 |
   | Class 357 four-car, 3 km stops (RSSB T618) | 1.07 |
   | Class 357 four-car, 4.5 km stops (RSSB T618) | 0.92 |
   | Class 390 nine-car, 80 km stops (RSSB T618) | 1.03 |
   | Class 91 with nine Mk4 coaches, 80 km (RSSB T618) | 1.13 |
   | Class 170 three-car, 8 km stops (RSSB T618) | 1.06 |
   | LMS Black Five with seven coaches (published coal per mile) | 0.91 |
   | GWR Castle with eight coaches (published coal per mile) | 1.01 |
   | LNER A4 with nine coaches (published coal per mile) | 0.90 |
   | Dewsbury steam tram, level line (Kinnear Clark 1894) | 0.99 |
   | Routemaster on a 0.5 km stop cycle (London Transport) | 1.02 |
   | 1930s trolleybus, 0.4 km stops (Ministry of Transport returns) | 1.14 |
   | 40-tonne articulated lorry at 85 km/h (DfT road freight statistics) | 0.96 |
   | 8,000 TEU container ship slowing from 24 to 21 knots (IMO guidance) | saving of 22 per cent per mile |
   | SS Great Western at 20 km/h (Farr, maiden crossing) | 60.0 kg/km against 26.3 tonnes a day |
   | Airbus A320 on a 1,900 km sector (published sector burn) | 1.00 |
   | Boeing 747-400 on an 8,000 km sector (published sector burn) | 0.99 |

5. Fuel as a share of gross revenue falls inside the historical band for each of the twenty-five deployments constructed in [deployment-fuel-shares](deployment-fuel-shares.md), computed from `New/goods/goods-128.dat` values and `New/config/prices.tab`, and with the duty series applied and the fuel figure taken net of duty, so that the share is comparable with a historical fuel-cost share. One case needs a user decision rather than a band: the 2025 passenger fare level makes an airliner's fuel share read about 2.8 per cent against a real yield share of 12 to 25 per cent. The hydrogen maglev objects are excluded from this gate until section 5.5 is settled.
6. The map-generation smoke test in [build-and-toolchain](../build-and-toolchain.md) passes after compilation, and a saved game loads and runs with the new prices.

## 11. Out of scope

Whole-company return on capital also depends on two matters that this pass must not distort to compensate for: ship `runningcost` values are near zero and mutually inconsistent, as `fuel/water-derivation.md` §1.8 records; and `New/config/prices.tab` goods and fare rates diverge from real freight and airline yields. Each is a separate pass. The staff-wage timescale was corrected separately on 2026-12-21 ([cost-balancing/staff-wages-timescale-2026-12-21](../cost-balancing/staff-wages-timescale-2026-12-21.md)).

## 12. Research tasks

These are commissioned and not yet done. Each names the question, the output, and the candidate sources. Do not write a value from either task until the evidence is recorded per [evidence-standards](../evidence-standards.md).

### 12.1 The historical fuel duty series

**Question.** What was the hydrocarbon oil duty, in pence per litre of petrol and of diesel, for every year from its introduction to 2026?

**Status (2026-12-05).** Done. The applied series are in `config/prices.tab`: the road fuels, the rebated gas oil for rail, narrow-gauge, marine and diesel-air vehicles (including the 1947-1968 steps), the light-oil series for petrol rail and marine, and avgas for petrol air (the statutory half rate from 9 March 1982 to 31 October 2008 and the free-standing rate from 1 November 2008). See [duty-series-research](duty-series-research.md), its sections 6.1 and 7, and [duty-implementation-2026-12-05](duty-implementation-2026-12-05.md).

**Output.** A `year,value` series for `fuel_duty[petrol,road]` and for `fuel_duty[diesel,road]`, in the same unit as `fuel[...]`, which is 192 times the decimal pence per litre. Target rows carry `DERIVED` with the statute or table named and the arithmetic shown.

**Method.** Use the rate itself, not a difference, wherever the rate is published, because the rate is the field quantity and a difference propagates the error of the gross series into the duty. Reconcile against the difference between the gross and the tax-exclusive QEP series for the years where both exist, 1990 onward, and state the reconciliation.

**Candidate sources.** The Finance Acts and the annual Finance (No. 2) Acts that set the rate; the Hydrocarbon Oil Duties Act 1979 and its predecessors; the annual `Tax and Price Index` and `Annual Abstract of Statistics` tables of hydrocarbon oil duty rates; the `Monthly Digest of Statistics`; HMRC's historical duty rate tables; and the Hansard Budget statements that announce each change. The QEP table 4.1.2 gross and tax-exclusive pair gives the check for 1990 onward.

**Known shape of the answer, to be verified rather than assumed.** The duty does not exist before the twentieth century, so every earlier year is `0`. The pre-1990 values are nominal cash per unit and must not be inflated.

### 12.2 The scope of the Climate Change Levy

**Question.** Which fuels and which uses in the pakset bear the Climate Change Levy, from which year, and at what rate?

**Output.** Either a `fuel_duty[electric]` series with its scope stated, or a recorded decision that the levy is not modelled in this pakset, with the reason. If the levy reaches solid fuel, it also affects `fuel[steam]`, and that must be stated.

**Sub-questions to settle from the legislation rather than from memory.**

1. Which fuels are within the levy and which are outside it because a different duty already applies to them.
2. Whether electricity supplied for railway or tramway traction is exempt, partly exempt, or fully liable, and whether the answer changed at any point since the levy began.
3. Whether an electricity supplier's renewable-source exemption or a climate change agreement discount applies to any user in the pakset, and whether the pakset models either.
4. Whether the levy is charged per kilowatt-hour or as a percentage of the supply price, because only the former can be expressed as an additive series in the same unit as `fuel[...]`.

**Candidate sources.** The Finance Act 2000 and the Climate Change Levy (General) Regulations 2001 as amended; HMRC's Climate Change Levy guidance for business; the HMRC `CXL` notices; the annual `Digest of UK Energy Statistics` chapter on prices, which states whether the levy is included in each published price series; and the DESNZ QEP table 3.1.3 notes, which state that the manufacturing electricity series excludes the levy.

**Why this matters to the calibration.** The manufacturing electricity series in table 3.1.3 excludes the levy. If any electricity user in the pakset bears it, the net electricity price is understated by the levy, and the electrification break-even moves. If no user bears it, `fuel_duty[electric]` stays absent.

## 13. Open questions

- Settled by user direction: `config/fuel.tab` holds net-of-tax prices with one series per product and no waytype dimension; duty is a separate additive `fuel_duty[engine,waytype]` series in `config/prices.tab` defaulting to `0`, booked to its own account and grouped with corporation tax in the accruals window. Hydrogen is an ordinary engine type but is not used by this pakset.
- Is the manufacturing electricity series the right single basis for every electricity user, given that it is about 47 per cent below the small non-domestic series in 2025?
- Should `fuel_air_resistance` be written per vehicle by class, or left to the engine default everywhere?
