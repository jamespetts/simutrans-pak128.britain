---
status: draft
verified: external sources read 2026-12-04; New working tree read only 2026-12-04
---
# Transmission losses and acceleration benchmarks

**Covers**: the efficiency from each traction energy boundary to the rail or wheel, by mode,
drive type and era; the engine fields that depend on it (`power`, `gear`, `power_output_ratio`,
`force_output_ratio`, `fuel_per_kwh`, `aux_fuel_per_hour`); and the published acceleration
benchmarks used to test effective power in the built engine. This document changes no `.dat`,
`.tab` or `config/` value. The field definitions are in [vehicle-fields](vehicle-fields.md) and
[evidence-standards](../evidence-standards.md).

## 1. Why this document exists

The 2026-12-04 fuel pass ([pass-2026-12-04](../fuel/pass-2026-12-04.md)) left powered modes with a
`gear` or output-ratio multiplier below 100 per cent and no physical register row. The `gear`
convention is systematic: electric 80 per cent, diesel 50, petrol 50, steam 100. The pass records
that this multiplier may represent a continuous rating, a transmission loss or a legacy tuning
factor, and that the pakset has no record of which. The Class 390 figure of 0.76 was used as a class
token for modern 25 kV AC traction, and the diesel figures of 0.85, 0.82 and 0.88 were applied to
diesel-electric, diesel-hydraulic and diesel-mechanical transmission. None of those values carried a
stated boundary. This document supplies the boundary and the evidence for each.

The rule that governs every value here is in [verification-protocol](../verification-protocol.md)
section 3.1: the `.dat` `power` value is the published number, and `gear` and the output ratios are
transmission-loss model parameters. The effective power at the rail or wheel must match the
published at-rail or at-wheel figure. A transmission loss applied to a power figure that is already
at the rail double-counts the loss. A measured loss applied at the wrong boundary is a different
error with the same effect.

## 2. Boundaries

Every efficiency in this document states one of these boundaries. A value is not comparable with a
value at another boundary.

| Boundary | What is included | What is excluded |
|---|---|---|
| Pantograph or shoe to wheel | The contact strip or shoe, the on-train transformer, rectifier, converter, traction motors, gearing and, where stated, the train auxiliary load | The traction supply upstream of the pantograph or shoe: substation, feeder, catenary resistance |
| Motor terminals to wheel | The traction motor terminals, the motor and the gearing | Transformer, rectifier, converter, contact loss, auxiliary load |
| Engine shaft to rail or wheel | The diesel or petrol engine output shaft, the generator or gearbox, the final drive and the traction motors where fitted | The engine's fuel conversion (thermal efficiency), the hotel load unless stated |
| Battery terminals to wheel | The battery direct-current terminals, the inverter, the motor and the gearing | The charger, the grid, the battery's charging and discharging losses unless stated |
| Tank to wheel | The fuel or hydrogen tank, measured as lower heating value (LHV), the engine or fuel cell, the transmission and the final drive | Fuel production and delivery |
| Cylinder to drawbar | The steam locomotive cylinders, the motion, the bearings and the locomotive's own running resistance | The boiler and firebox thermal efficiency, the train resistance |
| At rail or at wheel | The wheel-rail or tyre-road contact | Everything upstream |

The engine field boundaries are:

- `power` is the published rated output of the traction equipment: the motor rating for an electric
  vehicle, the engine rating for a diesel, petrol or gas vehicle, and the measured rail figure for
  steam. `gear` and the output ratios then set the effective at-rail or at-wheel figure.
- `fuel_per_kwh` is fuel or energy per kilowatt-hour of positive mechanical work at the wheels.
  For electric traction its source boundary is the pantograph or shoe. For diesel and petrol it is
  the tank. For battery it is the battery terminals. For a fuel cell it is the hydrogen tank. For
  steam it is the coal's calorific value.
- `aux_fuel_per_hour` is the non-propulsion load. It must not be included in `fuel_per_kwh` as well,
  or the auxiliary is charged twice.

## 3. Grades and method

- **MEASURED**: both ends of the stated boundary are measured on the same machine at the same
  operating point, or the source reports a measured whole-chain ratio.
- **DERIVED**: the arithmetic product of sourced component efficiencies, or a ratio of two
  published quantities at the same boundary. The components and the arithmetic are stated.
- **STATED**: a published figure whose measurement basis is not stated, such as a manufacturer's
  nominal acceleration or an operator's specification. It is not a measurement.
- **ESTIMATE**: a band inferred from a class or era, or a component chain with estimated
  components. The direction of the estimate is stated.
- **CONVENTION**: fixed by the field definition, not measured. Steam at rail is the only case here.
- **UNAVAILABLE**: no figure was found. The sources checked are recorded.

A single value is given only where the evidence gives one value. Where the evidence gives a band,
the table gives the band and the central value in the note, not a false point.

## 4. Electric rail traction

The modern AC chain is the best-evidenced case. Steimel gives the partial efficiencies of a
line-fed electric locomotive as: catenary 0.95, transformer 0.95, control (inverters) 0.975,
traction motor 0.95, gearbox 0.96, auxiliaries 0.95. The product is 0.762, which the book rounds to
0.76 from the pantograph. `[LITERATURE:https://www.iqytechnicalcollege.com/Electric%20Traction%20-%20Motion%20Power%20and%20Energy%20Supply_%20Basics%20and%20Practical%20Experience.pdf]`
(Steimel, *Electric Traction: Motive Power and Energy Supply*, Oldenbourg 2008, Figure 1.12, p.12.)
The sector sources are the Rail Safety and Standards Board (RSSB) and the International Union of
Railways (UIC).

| Drive and era | Efficiency | Boundary | Source | Grade | Uncertainty and note |
|---|---:|---|---|---|---|
| 25 kV AC, IGBT, 1990 or later, traction only | 0.80-0.87 (central 0.85) | Pantograph to wheel, auxiliaries excluded | UIC 2016 p.66: electric traction overall about 85%; MÁV AC commuter 12.7% traction loss, which is 86.0% traction-only; Steimel chain with contact loss 0.80 | DERIVED | ±0.04. The upper end excludes the contact loss and uses a modern transformer; the lower end includes both. |
| 25 kV AC, IGBT, 1990 or later, including auxiliaries | 0.76-0.80 | Pantograph to wheel, auxiliary and hotel load included | RSSB T618: 5.1 MW at rail against 6.7 MW at the overhead line = 0.761; Steimel 0.762; MÁV AC commuter 78.1% to the wheels including 9.3% auxiliaries | MEASURED | ±0.02. The RSSB pair is the only measurement found that states both power ends for one train, but the report does not state whether the 6.7 MW includes the auxiliary load. The MÁV figure is a second measured anchor at the including-auxiliaries boundary. |
| 25 kV AC, pre-1990 (transformer, tap changer or rectifier, DC motors) | 0.76-0.82 (central 0.79) | Pantograph to wheel, traction only | Component chain: transformer 0.93-0.95, rectifier or tap changer 0.98, DC motor 0.88-0.92, gear 0.96. Steimel's modern components give the upper end; the older transformer and motor give the lower end | ESTIMATE | ±0.04. No measured pre-1990 whole-chain figure was found. |
| DC third rail, 1990 or later (chopper or inverter) | 0.84-0.88 | Shoe to wheel, traction only | Component chain: shoe 0.98, chopper or inverter 0.975, motor 0.95, gear 0.96. Modern chopper efficiency near 98%, first choppers under 95% (Allenbach, *DC-Motor: chopper control*, §4.3) | DERIVED | ±0.03. The MÁV DC sample reports only 3.0% traction loss, which is an outlier and is not used as the central value. |
| DC third rail, 1930-1989, rated speed (starting resistance out) | 0.77-0.82 | Shoe to wheel, traction only | Component chain: shoe 0.98, cam controller 0.98, DC motor 0.88-0.90, gear 0.96 | ESTIMATE | ±0.04. At rated speed the starting resistance is shorted out; the loss is then motor and gear loss. |
| DC third rail, 1930-1989, stop-start duty average | 0.65-0.75 (central 0.72) | Shoe to wheel, average over acceleration and coasting | IET 1978 Jubilee line study: chopper control saved 15% at peak and 9% off-peak against rheostatic control; US DOT 1979: rheostatic control is "very inefficient" and the energy flow figure puts 51% of input to the trains | ESTIMATE | ±0.05. The value depends on stop spacing and controller notching. The current pakset value 0.72 is a duty average, not a rated-speed figure. |
| DC, pre-1930 | 0.72-0.78 | Shoe to wheel, traction only | Component chain: shoe 0.97, controller 0.95, DC motor 0.86-0.88, gear 0.95 | ESTIMATE | ±0.05. The current pakset value 0.80 is above the 1930-1989 value 0.72 and above this band; the era ordering is not supported. |
| Tram, 1990 or later | 0.84-0.87 traction only; 0.76-0.81 including auxiliaries | Pantograph to wheel | DC modern chain; no tram-specific whole-chain measurement found. The CR4000 and M5000 data give acceleration, not efficiency | ESTIMATE | ±0.04. A tram has a larger auxiliary share than a main-line EMU because of heating and air conditioning. |
| Tram, pre-1990 | 0.68-0.78 (central 0.72) | Pantograph to wheel, duty average | DC 1930-1989 chain; pakset value 0.72 | ESTIMATE | ±0.05. The lower end applies to resistance control with frequent stops. |
| Trolleybus, pre-1960 | 0.70-0.78 | Trolley pole to wheel | DC 1930-1989 chain; no trolleybus whole-chain measurement found | ESTIMATE | ±0.06. The trolleybus has no rail return loss but the same motor and controller. |
| Trolleybus, 1990 or later | 0.82-0.86 | Trolley pole to wheel | DC modern chain | ESTIMATE | ±0.04. No measured trolleybus figure was found. |
| Maglev, long-stator linear synchronous motor, 200 km/h | 0.85 at the block-section terminals; 0.62 at converter output | Block-section terminals (0.85) and converter output (0.62) to vehicle; the maximum at converter output is 0.87 at 480 km/h | Sandia 2004, TR07 LSM: 85% at the block-section terminals at 200 km/h, 62% at converter output at 200 km/h, 87% maximum at converter output at 480 km/h | MEASURED | ±0.03. The efficiency is strongly speed- and boundary-dependent. The 0.85 value is not a design-speed value and is not a converter-output value. |
| Electric motor terminals to wheel, modern AC or DC | 0.90-0.92 | Motor terminals to wheel | Steimel Figure 1.12: motor 0.95, gearbox 0.96; product 0.912 | DERIVED | ±0.02. This is the part of the chain downstream of the converter. |

### 4.1 The Class 390 0.76 figure

RSSB report T618 states: "The installed power is 5.1 MW at the rail or 6.7 MW at the overhead
line." The ratio is 5.1 / 6.7 = 0.761. The report is *Traction Energy Metrics*, T618, Roger Kemp,
20 December 2007, page 20.
`[LITERATURE:https://www.rssb.co.uk/SiteCollectionDocuments/pdf/reports/research/T618_traction-energy-metrics_final.pdf]`
A readable copy of the same text is at
`[LITERATURE:https://kipdf.com/research-programme-engineering-traction-energy-metrics_5ac4bba31723dd375738e8f7.html]`.

What the figure measures. It is a ratio of two installed-power ratings for a nine-car Class 390:
5.1 MW at the rail and 6.7 MW at the overhead line. It is a whole-chain ratio from the pantograph
to the rail. The 6.7 MW figure includes the on-train transformer and converter, and possibly the
auxiliary load; the report does not itemise the 1.6 MW difference. The 5.1 MW figure is the traction
power at the rail. It is not a simultaneous measurement of input and output at one operating point,
and the report does not state the speed at which the two ratings apply.

What supports it. Steimel's component product is 0.762 for the same chain including the catenary
contact and the auxiliaries. The MÁV (Hungarian State Railways) AC commuter data in the 2024
Europe's Rail survey give 78.1% of input energy to the wheels, with 12.7% lost in the traction
system and 9.3% in auxiliaries; that is a measured whole-train figure at the including-auxiliaries
boundary.
`[LITERATURE:https://rail-research.europa.eu/wp-content/uploads/2024/07/ERSIPB-EDSIPB-B-S2R-219-01_-_20240314_Energy_saving_measures_in_rail_report_changes__2_.pdf]`
(Europe's Rail, *Energy saving in Rail: overview report*, 2024, p.27, Figure 16.) The MÁV figure is
close to 0.76, which is consistent with the 6.7 MW including the auxiliary load; it does not prove
that it does.

What contradicts it as a general modern-AC value. The UIC gives the overall efficiency of electric
traction as about 85%, and the same MÁV data give 86.0% for the traction chain alone (78.1 / (78.1
+ 12.7)). A calibrated simulation of a suburban EMU with four 500 kW induction motors and IGBT
inverters gives an equivalent drive-train efficiency of 82.0-82.9%, depending on the route.
`[LITERATURE:https://www.mostwiedzy.pl/pl/publication/download/1/constant-vs-variable-efficiency-of-electric-drive-in-train-run-simulations_36343.pdf]`
(Jakubowski and Jarzębowicz, *Constant vs. Variable Efficiency of Electric Drive in Train Run
Simulations*.) If the 6.7 MW includes the auxiliary load, 0.76 is at the including-auxiliaries end
of the modern AC band; if it does not, 0.76 is a traction chain with a larger loss than the
component product. Either way it is not a general traction-only value for modern 25 kV AC.

Consequence for the pakset. The engine charges `aux_fuel_per_hour` separately from
`fuel_per_kwh`. If the 6.7 MW includes the auxiliary load, a `fuel_per_kwh` derived from 0.76
charges the auxiliary twice: once inside the 0.76 and once through the auxiliary rate. The
traction-only band is 0.84-0.87, and the including-auxiliaries band is 0.76-0.80. The present
pakset uses 0.76 and also writes auxiliary rates, so the double count is possible. The next pass
must establish from the RSSB source or a direct measurement whether the 6.7 MW includes the
auxiliary load before choosing between the two bands. This is a finding for the next pass, not a
value changed here.

## 5. Diesel traction

Diesel efficiency has two separate questions: the engine's thermal efficiency, which is charged
through the brake-specific fuel consumption, and the transmission efficiency, which is the
engine-shaft-to-rail figure in this table. The engine thermal efficiency is 0.36-0.43 at
200-235 g/kWh, using the standard diesel lower heating value of 42.7 MJ/kg; it is not repeated
here. The Institution of Mechanical Engineers (IMechE) is the source of the at-rail power
definition below.

Steimel's Figure 1.13 is a diesel-hydraulic chain: the components are a flow converter (0.82) and
a gearbox (0.97), with auxiliaries at 0.96. The figure caption says diesel-hydraulic; the body text
on page 12 says diesel-electric. The component labels identify the hydraulic chain, and this
document uses it as such. `[LITERATURE:https://www.iqytechnicalcollege.com/Electric%20Traction%20-%20Motion%20Power%20and%20Energy%20Supply_%20Basics%20and%20Practical%20Experience.pdf]`

| Drive and era | Efficiency | Boundary | Source | Grade | Uncertainty and note |
|---|---:|---|---|---|---|
| Diesel-electric, engine shaft to rail, rated output, hotel load excluded | 0.80-0.90 (central 0.85) | Engine shaft to rail | IMechE 2021 p.67: at-rail power is engine power less 25 kW per coach hotel load and 10% for auxiliary machines and generator/transmission losses, which is 0.90 before the hotel load. EMD application guide: 1,500 hp to the generator against 1,625 hp engine, 7.7% for auxiliaries, plus generator, motor and gear losses | ESTIMATE | ±0.05. The upper end is the IMechE 10% loss; the lower end includes the auxiliaries and the component losses. The pakset value 0.85 is the midpoint. |
| Diesel-electric, engine shaft to rail, including hotel and auxiliary load | 0.67-0.85 | Engine shaft to rail | MÁV diesel commuter: 72.0% to the wheels, 7.9% traction loss, 20.1% auxiliaries; MÁV diesel freight: 66.9%, 6.5%, 26.6% | ESTIMATE | ±0.06. The auxiliary share depends on the duty; the freight locomotive with cooling fans and train supply is at the low end. |
| Diesel-hydraulic, engine shaft to transmission output, full load | 0.875 | Engine shaft to transmission output | Voith L620 reU2: 87.5% at full load, 86.2% at half load, 84.4% at 30% load. Railway Gazette International, 2 July 2007 | MEASURED | ±0.02. Manufacturer's figure for the transmission alone; the final drive is not included. |
| Diesel-hydraulic, engine shaft to wheel, including auxiliaries | 0.76-0.85 | Engine shaft to wheel | Voith 87.5% × final drive 0.97 = 0.849; 86.2% × 0.97 = 0.836; 84.4% × 0.97 = 0.819. Steimel Figure 1.13: auxiliaries 0.96 × flow converter 0.82 × gearbox 0.97 = 0.764 | DERIVED | ±0.04. Full load is 0.82-0.85; part load with the Steimel auxiliary and converter chain is 0.76-0.84. The pakset value 0.82 is inside the band. |
| Diesel-mechanical, engine shaft to wheel | 0.88-0.94 | Engine shaft to wheel | Mechanical gearbox 0.90-0.97 (Naunheimer et al., *Automotive Transmissions*, Table 2.12; passenger car 0.92-0.97, commercial vehicle 0.90-0.97) × final drive 0.975 (NHTSA 2012) | ESTIMATE | ±0.03. The gearbox source is a road and industrial source; the rail application is an analogue, not a rail measurement. |

The era effect in diesel traction is in the engine, not in the transmission. The pakset
brake-specific fuel consumption series runs from 235 g/kWh before 1955 to 195-200 g/kWh after 1995,
which is an engine thermal efficiency of about 0.36 to 0.43; the series and its sources are in
[consumption-recalibration](../fuel/consumption-recalibration.md). The evidence does not
distinguish a pre-1955 diesel-electric from a 2010s diesel-electric at the transmission boundary;
both are inside the 0.80-0.90 band above, and the difference in fuel burn is mostly the engine.

A controlled comparison supports the diesel-electric advantage qualitatively. A Vossloh G2000
diesel-hydraulic used 2,000 L against 1,850 L for a Siemens ER20 diesel-electric on the same trains,
drivers and track. `[LITERATURE:https://www.railwaygazette.com/news/2007/07/02/thrusting-forward-in-a-changing-diesel-market/]`
The engines differ (Caterpillar against MTU), so the 8 per cent difference is not a transmission
efficiency and is not used as a value.

## 6. Road vehicle driveline

The road driveline boundary is the engine output shaft to the tyre contact. It excludes the
engine's thermal efficiency and the accessories driven by the engine.

| Vehicle and era | Efficiency | Boundary | Source | Grade | Uncertainty and note |
|---|---:|---|---|---|---|
| Passenger car, manual gearbox, modern | 0.90-0.95 | Engine shaft to wheel | Gearbox 0.92-0.97 (Naunheimer Table 2.12) × final drive 0.975 (NHTSA 2012, Table 4); NHTSA uses 0.92 for a 5- or 6-speed and 0.96 for an 8-speed gearbox | DERIVED | ±0.02. The top of the range assumes a direct-drive gear and a warm transmission. |
| Passenger car, automatic, modern | 0.84-0.94 | Engine shaft to wheel | NHTSA 2012: 0.92 gearbox × 0.975 final drive = 0.897; National Academies 2015: conventional automatic 0.86-0.94, 2010 four-speed about 0.90, high-efficiency automatic up to 0.96; a dual-clutch transmission (DCT) 0.96 × 0.975 = 0.936 | DERIVED | ±0.03. The torque converter and open clutches dominate at low speed; a locked converter at cruise is at the top, and a DCT is at the top of the range. |
| Passenger car, automatic, 1960s to 1980s | 0.78-0.86 | Engine shaft to wheel | National Academies 2015: 2010 four-speed automatic about 0.90; older three-speed units with a torque converter are lower. No measured historical figure found | ESTIMATE | ±0.04. The direction is certain (older automatics are less efficient); the size is an estimate. |
| Passenger car, manual, pre-1960 | 0.85-0.92 | Engine shaft to wheel | Gearbox 0.92-0.97 × final drive 0.95-0.97; plain bearings and poorer lubricants reduce the upper end | ESTIMATE | ±0.04. No measured pre-1960 driveline figure found. |
| Heavy lorry, modern | 0.85-0.92 | Engine shaft to wheel | Commercial vehicle gearbox 0.90-0.97 (Naunheimer Table 2.12) × final drive 0.975 | DERIVED | ±0.03. A many-stage gearbox in a low gear is at the low end; a direct-drive top gear at the high end. |
| Bus, automatic | 0.82-0.90 | Engine shaft to wheel | Automatic chain as above; the bus duty has more low-speed torque-converter operation | ESTIMATE | ±0.03. A hydrodynamic automatic's converter loss at low speed is the main term. |

The US DOE figure that only 12-30% of gasoline fuel energy reaches the wheels is a tank-to-wheel
figure. It is not a driveline efficiency and is not used here.
`[LITERATURE:https://www.fueleconomy.gov/feg/atv.shtml]`

## 7. Battery and fuel cell

| Drive | Efficiency | Boundary | Source | Grade | Uncertainty and note |
|---|---:|---|---|---|---|
| Battery electric | 0.80-0.85 | Battery terminals to wheel | US DOE: the electric drive system is responsible for a 15-20% energy loss | MEASURED | ±0.03. The pakset value 0.85 is at the top of the band. |
| Battery electric | 0.60-0.73 | Grid to wheel | US DOE: 60-66% in city driving, 71-73% on the highway | MEASURED | ±0.05. Includes charging losses; the highway figure is the upper end. |
| Fuel cell, tank to direct current | 0.50-0.64 | Hydrogen LHV to fuel-cell system DC output | US DOE Fuel Cells Fact Sheet: fuel-cell systems up to 60% electrical efficiency, PEM 60% on direct hydrogen; ANL 2017 Toyota Mirai test: 66.0% stack peak, 63.7% system peak, about 50% at full load | MEASURED | ±0.05. Peak efficiency occurs at part load; full-load efficiency is at the low end. |
| Fuel cell, tank to wheel | 0.48-0.55 | Hydrogen LHV to wheel | Fuel-cell system 0.50-0.64 × electric drive 0.80-0.85 | DERIVED | ±0.05. The pakset value 0.40 is just below the full-load end of this band, not at the peak. |

The pakset applies the battery round-trip efficiency once, by dividing the electricity price by
0.85, and writes `fuel_per_kwh` as battery-to-wheel. The combined grid-to-wheel figure is therefore
0.85 × 0.85 = 0.72, inside the DOE 0.60-0.73 band. That treatment is consistent and is not a double
count. The fuel-cell value has no separate round-trip term, so 0.40 is a tank-to-wheel figure at
full load; the measured peak band is 0.48-0.55 tank-to-wheel. The object's load condition must be
stated if 0.40 is retained.

## 8. Steam

Steam is measured at the rail by convention. The `.dat` `power` value is the measured rail figure
and `gear=100`. The transmission efficiency from the rail to the wheel is therefore 1.00 by
definition, not by measurement. `[USER-DIRECTION:2026-12-04]` The convention is recorded in
[vehicle-fields](vehicle-fields.md) and [verification-protocol](../verification-protocol.md)
section 3.1.

The real mechanical efficiency inside that boundary is not 1.00. Gass (1919) reports 95.0 and
96.5 per cent for two goods engines at starting, measured as the ratio of drawbar to indicated
power with the locomotive's internal resistance included.
`[LITERATURE:http://www.lyrs.org.uk/images/uploads/Paper_-_Gass_1919_-_I.Loco.E_-_Relation_of_Cylinder_and_Boiler_Power_to_Locomotive_Rating.pdf]`
Kaptein (2022) reports a range of 70-95% from French tests before the Second World War, falling
from about 95% at full load to about 70% at half load.
`[LITERATURE:https://advanced-steam.org/wp-content/uploads/2022/10/2-pp-hendrik-kaptein-for-astt-15-10-2022-Automatisch-opgeslagen.pdf]`
These figures are cylinder-to-drawbar, not rail-to-wheel, and include the locomotive's own running
resistance. They explain why the rail figure is not the cylinder figure; they are not applied to
`gear`.

| Case | Efficiency | Boundary | Source | Grade | Uncertainty |
|---|---:|---|---|---|---|
| Steam locomotive, as modelled | 1.00 | At rail | Field convention: `power` is the measured rail figure and `gear=100` | CONVENTION | 0 by definition |
| Steam locomotive, cylinder to drawbar, context only | 0.70-0.95 | Indicated cylinder power to drawbar | Gass 1919: 95.0 and 96.5% at starting; Kaptein 2022: 70-95%, load-dependent | MEASURED | ±0.10; the range is real and is not a single class value |

## 9. Maglev

The maglev objects are electric and use a long-stator linear synchronous motor (LSM). The Sandia
comparison of linear synchronous and induction motors models the Transrapid TR07: 98% at the
terminals of the motor immediately below the vehicle at 200 km/h, 85% at the terminals of the
block section, 62% at the converter output at 200 km/h, and 87% maximum at the converter output at
480 km/h. `[LITERATURE:https://www.osti.gov/servlets/purl/1694405]` (Kaye and Masada, *Comparison
of Linear Synchronous and Induction Motors*, SAND2004-2734P, 2004.) The pakset value 0.85 is the
block-section figure at 200 km/h, not a design-speed figure. At converter output the same point is
0.62, and the maximum at 480 km/h is 0.87. A maglev object that spends time at 200 km/h is not well
represented by 0.85 at all speeds, and a converter-output value would be lower. The levitation and
guidance power is a separate auxiliary load and is not in the 0.85.

## 10. Application to the pakset

The current `fuel_per_kwh` values mix boundaries: the modern AC value is at or near the
including-auxiliaries boundary, the modern tram value is an estimate consistent with an
including-auxiliaries chain but its derivation does not state the boundary, and the DC and pre-1990
values are traction-only or duty averages. The engine charges `aux_fuel_per_hour` on all of them.
The table of current values, the declared and effective power of the benchmark classes, and the six
findings are in [transmission-losses-pakset](transmission-losses-pakset.md). The HST consequence is
in section 11.2.

## 11. Acceleration benchmarks

### 11.1 The benchmark table

The machine-readable table is [acceleration-benchmarks.csv](../fuel/acceleration-benchmarks.csv).
It records the formation, the load, the exact speed interval, the published time or rate, the
source, the grade and the confidence. DMU is a diesel multiple unit; EMU is an electric multiple
unit. The conversions used are: 0-60 mph = 0-96.6 km/h; 0-100 km/h = 0-62.1 mph; 0-100 mph =
0-160.9 km/h. A rate in m/s² is not a time; the CSV leaves `published_seconds` empty for a rate-only
row and states the rate and the interval in `note`.

| Vehicle | Formation | Load | Interval | Published figure | Source | Grade |
|---|---|---|---|---|---:|---|
| BR Class 43 HST | 2 × Class 43 + 7 Mk3 | Not stated | 0-100 mph | 195 s over 3.5 miles | Barnett 1992, p.34 | STATED |
| BR Class 390 | 9-car | Tare 466 t | 0-60 mph | 66 s | Avanti West Coast specification | STATED |
| BR Class 390 | 9-car | Normal load 466 t | 0-100 km/h | "under 60 s" (claim) | Alstom 2005 brochure | STATED |
| LNER Azuma (Class 800/801) | Service formation not stated | Not stated | 29-100 mph up 1 in 200 | 125 s | Rail Engineer, 6 Sep 2019 | STATED |
| Edinburgh-Glasgow electric service (report Figure 11 lists Class 385) | Not stated | Not stated | 0-60 mph | 50 s | IMechE 2021, p.67 | STATED |
| BR Class 91 + Mk4 | Class 91 + Mk4 stock | Not stated | Maximum rate; interval not stated | 0.21 m/s² | Eversholt Class 91 page | STATED |
| BR Class 195 | 3-car DMSL-MS-DMS | Not stated | Maximum rate; interval not stated | 0.83 m/s² | Eversholt Class 195 page | STATED |
| BR Class 331 | 3- or 4-car | Not stated | Maximum rate; interval not stated | 1.30 m/s² | Eversholt Class 331 page | STATED |
| BR Class 397 | 5-car | Not stated | Maximum rate; interval not stated | 0.92 m/s² | Eversholt Class 397 page | STATED |
| Bombardier CR4000 tram | 3-module, 30.1 m | 2/3 load; mass at 2/3 load not stated; 36.3 t empty, 50.8 t at 4 passengers/m² | Medium acceleration; end speed not stated | 1.20 m/s² | Bombardier fact sheet, 2006 | STATED |
| Bombardier M5000 tram | 3-module, 28.4 m | Fully loaded; 39.7 t empty | Medium acceleration; end speed not stated | 1.08 m/s² | LRTA M5000 page | STATED |
| BYD K9 electric bus | 12 m city bus | Not stated | 0-50 km/h | 23 s | Chalmers 2020, Table 2.2 | STATED |
| BR Class 66 | — | — | No published time found | — | Sources checked | UNAVAILABLE |
| BR Class 70 | — | — | No published time found | — | Sources checked | UNAVAILABLE |
| BR Class 99 | — | — | No published time found | — | Sources checked | UNAVAILABLE |

### 11.2 The diesel HST benchmark

The diesel HST benchmark is the user's original manual in-game test: two Class 43 power cars and
seven Mk3 carriages. HST is the High Speed Train, the InterCity 125. The published figure is from
Roger Barnett, *British Rail's InterCity 125 and 225*, University of California Transportation
Center Working Paper 114, June 1992, page 34:

> "From a standing start these trains regularly reached 100 mph in 3 minutes, 15 seconds, and in a
> distance of 3.5 miles."

The sentence refers to the first production-series seven-car sets on the 1976 trials between York
and Northallerton. The formation is therefore 2+7, not 2+8. The source does not state the load; the
run was a trial, not a booked passenger service. No published 0-60 mph or 0-100 km/h time for the
2+7 formation was found; the 0-100 mph interval is the published one. The figure is a report of a
trial, not a laboratory measurement, and Barnett states earlier on the same page that the official
maximum acceleration rates were not available to him.

The formation difference matters. A 2+8 set adds one Mk3 carriage of about 32 t to a set of about
364 t (2 × 70 t power cars + 7 × 32 t coaches), a 9 per cent mass increase, and the time to 100 mph
rises. If the engine test uses 2+8, the row must say so and the comparison must be against a 2+8
figure; a 2+8 result compared with this 2+7 figure is not a like-for-like test. No published 2+8
0-100 mph time was found, so the 2+7 row stands alone.

The pakset's Class 43 carries `power=1678` and `gear=50`, which gives 839 kW per power car against
the published engine rating of 1,678 kW. No primary at-rail rating is used in this comparison; the
published acceleration time is the test. The HST benchmark will therefore fail unless the `gear`
value is corrected or the benchmark is run at the pakset's effective power and the shortfall is
recorded as a defect. The benchmark is a test of the transmission model, and the model currently
fails it.

### 11.3 What the benchmarks test

A benchmark is useful only if the engine is run with the same formation, the same load and the same
interval. The CSV states each of those where the source states it and records "not stated" where it
does not. The rates in m/s² are maxima published by the manufacturer or the rolling-stock owner;
they are not average rates over the full speed range, and they are not directly comparable with a
0-60 mph time. The tram data make the distinction explicit: the CR4000 declares 1.2 m/s² at
two-thirds load, while Megna and Bracciali report that this maximum is held only to 30-40 km/h and
that the full-range fully loaded mean is about 0.7 m/s².
`[LITERATURE:https://link.springer.com/article/10.1007/s40864-021-00163-6]`

The Class 390 pair is the clearest example of a published inconsistency. Avanti West Coast gives
0.37 m/s² and 66 s to 60 mph for the 466 t nine-car set. Alstom's 2005 brochure gives 0.368 m/s² at
normal load and "under 60 seconds" to 100 km/h. A constant 0.368 m/s² gives 75.5 s to 100 km/h, not
under 60 s; the 66 s figure itself implies an average of 0.406 m/s², above the stated starting
rate. The two published times cannot both describe the same run at the same load. The CSV records
both and marks the Alstom claim low confidence. The engine test should use the Avanti 66 s figure
because it states the formation, the mass and the interval, and it should record the Alstom claim
as a contradicting source.

## 12. Gaps and open questions

- No measured whole-chain efficiency was found for a pre-1990 AC locomotive, a 1930-1989 DC
  multiple unit, a trolleybus, or a diesel-hydraulic locomotive on rail. Those rows are ESTIMATE.
- The Class 43 has no primary at-rail rating in this document. A secondary-source at-rail figure
  needs a primary source and a continuous-versus-maximum boundary before it is used; the benchmark
  time is the test in the meantime.
- The Class 390 0.76 pair is described as installed power, not as a simultaneous input/output
  measurement. A direct measurement of pantograph power and rail power on the same run would move
  the row from MEASURED to a stronger measurement.
- The diesel-electric range 0.80-0.90 is wide because the sources disagree on whether the
  auxiliaries are inside the boundary. A measured engine-shaft-to-rail test on a preserved
  locomotive would narrow it.
- No published acceleration time was found for Class 66, Class 70 or Class 99. The engine test for
  those classes must use the published tractive-effort curve, not an acceleration time invented
  from power and mass.
- The 2+8 HST formation has no published 0-100 mph time in the sources checked. A 2+8 test cannot
  be compared with the 2+7 figure without stating the difference.

## Sources

1. RSSB, *Traction Energy Metrics*, T618, R. Kemp, 20 December 2007, p.20. https://www.rssb.co.uk/SiteCollectionDocuments/pdf/reports/research/T618_traction-energy-metrics_final.pdf (readable copy: https://kipdf.com/research-programme-engineering-traction-energy-metrics_5ac4bba31723dd375738e8f7.html).
2. A. Steimel, *Electric Traction: Motive Power and Energy Supply*, Oldenbourg 2008, ISBN 978-3-8356-3132-8, Figures 1.12 and 1.13, p.12. https://www.iqytechnicalcollege.com/Electric%20Traction%20-%20Motion%20Power%20and%20Energy%20Supply_%20Basics%20and%20Practical%20Experience.pdf
3. UIC, *Technologies and potential developments for energy efficiency and CO2 reductions in rail systems*, December 2016, p.66. https://www.wecanfigurethisout.org/ENERGY/Web_notes/Energy_Consumption/Transportation_Supporting_Files/Technologies%20and%20Potential%20Developments%20for%20Energy%20Efficiency%20and%20CO2%20Reductions%20in%20Rail%20Systems%20-%20UIC%202016.pdf
4. Europe's Rail, *Energy saving in Rail: overview report*, 2024, p.27, Figure 16. https://rail-research.europa.eu/wp-content/uploads/2024/07/ERSIPB-EDSIPB-B-S2R-219-01_-_20240314_Energy_saving_measures_in_rail_report_changes__2_.pdf
5. IMechE, *Why rail electrification?*, April 2021, p.67 and Appendix 3. https://www.imeche.org/docs/default-source/1-oscar/industries-and-specialisms/why-rail-electrifcation.pdf?sfvrsn=2
6. Railway Gazette International, "Thrusting forward in a changing diesel market", 2 July 2007 (Voith L620 reU2 efficiencies). https://www.railwaygazette.com/news/2007/07/02/thrusting-forward-in-a-changing-diesel-market/
7. R. J. Kaye and E. Masada, *Comparison of Linear Synchronous and Induction Motors*, SAND2004-2734P, June 2004. https://www.osti.gov/servlets/purl/1694405
8. J.-M. Allenbach, *DC-Motor: chopper control*, section 4.3. https://www.traction-electrique.ch/documents/ResuTE43e.pdf
9. B. Mellitt, C. J. Goodman and R. I. M. Arthurton, "Simulation studies of energy saving with chopper control on the Jubilee line", *Proceedings of the IEE*, 125(4), 1978. https://digital-library.theiet.org/doi/10.1049/piee.1978.0076
10. US Department of Transportation, *The Status of Advanced Propulsion Systems for Urban Rail Vehicles*, May 1979. https://libraryarchives.metro.net/DPGTL/usdot/1979-the-status-of-advanced-propulsion-systems-for-urban-rail-vehicles-may.pdf
11. NHTSA, *Effect of Transmission Technologies on Fuel Efficiency*, DOT HS 811 667, 2012, Tables 4 and 9. https://static.nhtsa.gov/nhtsa/downloads/p2017-documents/Effect_of_Transmission_Technologies-8116667.pdf
12. National Academies, *Cost, Effectiveness, and Deployment of Fuel Economy Technologies for Light-Duty Vehicles*, 2015, Chapter 5. https://www.nationalacademies.org/read/21744/chapter/7
13. H. Naunheimer, B. Bertsche, J. Ryborz and W. Novak, *Automotive Transmissions*, 2nd ed., Springer 2011, Table 2.12.
14. US Department of Energy, *Where the Energy Goes: Electric Cars*. https://www.fueleconomy.gov/feg/atv-ev.shtml
15. US Department of Energy, *Fuel Cells Fact Sheet*, November 2015. https://unfccc.int/sites/default/files/resource/DOE%20Fuel%20Cell%20Tech%20Office%20FC%20%20Fact%20Sheet.pdf
16. H. Lohse-Busch, *Technology Assessment of a Fuel Cell Vehicle: 2017 Toyota Mirai*, US DOE Annual Merit Review, 2018. https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/review18/tv149_lohsebusch_2018_p.pdf
17. E. M. Gass, "The relation of cylinder and boiler power to locomotive rating", Institution of Locomotive Engineers, Paper 73, 1919. http://www.lyrs.org.uk/images/uploads/Paper_-_Gass_1919_-_I.Loco.E_-_Relation_of_Cylinder_and_Boiler_Power_to_Locomotive_Rating.pdf
18. H. Kaptein, *Mechanical Efficiency of Reciprocating Steam Locomotive Engines*, ASTT Darlington Conference, 15 October 2022. https://advanced-steam.org/wp-content/uploads/2022/10/2-pp-hendrik-kaptein-for-astt-15-10-2022-Automatisch-opgeslagen.pdf
19. Avanti West Coast, *Our Pendolino Trains*, technical specification table, accessed 2026-12-04. https://www.avantiwestcoast.co.uk/about-our-trains/pendolino
20. Alstom, *A high-speed solution for the UK's West Coast Main Line*, 2005, technical details. https://www.steane.com/images/documents/Alstom/A%20High-Speed%20Solution%20for%20the%20UK's%20West%20Coast%20Main%20Line.pdf
21. R. Barnett, *British Rail's InterCity 125 and 225*, University of California Transportation Center Working Paper 114, June 1992, p.34. https://escholarship.org/content/qt7rp0g3k3/qt7rp0g3k3_noSplash_74fa03b518e171db4d835997f7723ba1.pdf
22. D. Shirres, "Azuma from Edinburgh", *Rail Engineer*, 6 September 2019. https://www.railengineer.co.uk/azuma-from-edinburgh/
23. Eversholt Rail fleet pages: Class 91, Class 195, Class 331 and Class 397. https://eversholtrail.co.uk/fleet/class-91/ ; https://eversholtrail.co.uk/fleet/class-195/ ; https://eversholtrail.co.uk/fleet/class-331/ ; https://eversholtrail.co.uk/fleet/class-397/
24. Bombardier Transportation, *FLEXITY Swift London-Croydon*, fact sheet 0965/LRV/02-2006. https://foi.tfl.gov.uk/FOI-4043-2324/FLEXITY_Swift_Croydon_0965_LRV_Feb06_en.pdf
25. Light Rail Transit Association, *Bombardier M5000, New Vehicles for Metrolink*. https://lrta.info/archive/Manchester/lrv_m5000.html
26. G. Megna and A. Bracciali, "Technical Comparison of Commercially Available Trams and Review of Standardization Frame and Design Principles", *Urban Rail Transit*, 2022. https://link.springer.com/article/10.1007/s40864-021-00163-6
27. E. A. Grunditz, *Traction Motor for a Battery Electric City Bus*, Chalmers report 2020:1, Table 2.2. https://research.chalmers.se/publication/524620/file/524620_Fulltext.pdf
28. GEC Alsthom, *Class 91 25 kV Bo-Bo Locomotives for British Rail*, technical data. https://www.steane.com/images/documents/GEC%20Traction/Class%2091%2025kV%20BoBo%20Locomotives%20for%20British%20Rail%20240%20kph%204530%20kW.pdf
29. Electro-Motive Division, *Pull: Tractive Effort of Diesel Locomotives*. https://utahrails.net/pdf/EMD_Pull_Tractive-Effort-of-Diesel-Locomotives.pdf
30. General Electric, *Diesel-Electric Locomotives: Application Guide*. https://heritagerail.org/wp-content/uploads/2022/09/GE-LOCOMOTIVE-APPLICATION-GUIDE.pdf
