---
status: draft
verified: New ex-15 working tree, 2026-12-07; simutrans-extended ex-15 build #52489a5, 2026-12-07
---
# Open consistency anomalies

**Covers**: the known anomalies found while applying the first-order consistency rule of
[consistency-equilibrium](consistency-equilibrium.md). This is the working register for the
anomaly protocol. It records the finding, the scope, the classification and the next check. It is
not a list of approved values.

## How to work an entry

Read [consistency-equilibrium](consistency-equilibrium.md) first. An entry is closed only when
the cause is fixed at the root and every connected check passes, or when the anomaly is proved
local with a checked boundary. If a fix reveals another anomaly, whether related or not, that
anomaly is added to this register and the same process applies. There is no limit on the number
of regression steps.

Do not change a value merely to make one entry disappear. A local patch that leaves a connected
value wrong is a new anomaly, not a fix.

## Register

| ID | Anomaly | Scope | Classification | Status |
|---|---|---|---|---|
| A1 | Fuel figures were fitted as service averages or rated-power duties, while the engine reads the field as the ordinary running rate and adds its full-power branch. Rail, road, water and steam are affected; air converts its figures to cruise and is consistent | every fuelled object in those sectors | fundamental, shared calibration | closed 2026-12-03 by the work-based charge and the fuel pass; no land mode carries a service-average duty |
| A2 | Rail fuel charge law | all fuelled objects | not an anomaly: intentional design since `ce30792ba7` (2026-06-23) | closed 2026-12-03 |
| A3 | Class 99 and Class 93 electric rates were 2.9x and 3.7x the rail power implied by their diesel modes | two locomotives | local cross-mode error, fixed | closed with A1: the modes now share the work law and differ only by fuel_per_kwh |
| A4 | `BR-Class88` had `power=4700` and `fuel_per_km=14704`, the 2,980 kW rate; neither was the class's rating | one electric locomotive | local data error, proved | closed 2026-12-03 |
| A5 | Five `BR-374` power cars had `power=2000` but `fuel_per_km=7895`, the 3,200 kW rate | one high-speed unit | local data error, proved | closed 2026-12-03 |
| A6 | Cross-sector calibration methods are independent: rail duty factors, water load factors, road power scaling, air cruise models and steam grate models | all fuelled objects | fundamental, shared calibration | closed 2026-12-03: one charge law with medium-specific force laws; each mode has one efficiency chain |
| A7 | Fuel price bases differ by fuel and user: ships buy road diesel, hydrogen is unpriced, and coal, electricity, diesel and jet have different series | all fuel-cost comparisons | fundamental, price model | closed 2026-12-03: one net series per product plus a separate duty key; the four accepted approximations are recorded |
| A8 | The 0.85 diesel correction is about 9 per cent below the inverse mean (0.93) of the five measured diesel ratios | all diesel objects on the 0.85 correction | part of A1 | closed as a duty-factor issue; 0.85 is now a transmission efficiency in fuel_per_kwh, documented per transmission type |
| A9 | The 0.85 diesel-electric transmission efficiency is a component estimate, not a measurement | all diesel-electric objects | component estimate | open; the estimate is now stated in the class row and its effect is bounded by the 0.82-0.88 transmission band |
| A10 | The Class 93 battery-to-wheel 0.85 and light-move 0.60 are assumptions; the 28 km range depends on them | Class 93 battery mode; future battery vehicles | local estimate | open |
| A11 | High-speed units are modelled with compressed formations: Class 373 is 12 cars and 485 t against 20 cars and 752 t, Class 374 is 6 cars and 340 t against 16 cars and 921 t, while installed power is not reduced in proportion | two high-speed units; any other compressed formation | fundamental, representation convention | open |
| A12 | The 60 tram objects carry duty 1.00, which makes the engine's total charge twice the measured rate; the duty was fitted to the flat charge alone, as in A1 | 60 tram objects | local, proved against a measured anchor | closed 2026-12-03: trams take fuel_per_kwh from the traction chain; the duty is gone |
| A13 | Retire dates were set by an out-of-production convention. The user's no-gap retire policy of 2026-12-02 (recorded in [objects/vehicle-fields](objects/vehicle-fields.md)) makes every retire date a derived value on the production-end, replacement-intro and role-continuity chain. Only `BR-Class67` (2014-11) and `BR-Class70` (2026-10) have been converted; every other vehicle's retire date — or missing one where the policy implies one — is unchecked against its role's continuity, and the `BR-Class56` to `BR-Class69` upgrade graph connects the donor's retire date to the upgrade pool | every vehicle section with a retire date, every one missing one where a replacement chain exists, and the upgrade links | fundamental, shared policy model | open; next check: section-level inventory of intro/retire dates and upgrade links by sector, then production-end evidence and role chains for the classes the inventory flags (rail locomotives first) |
| A14 | `fixed_cost` and the life-average `runningcost` imply an annual distance that contradicts the object's measured duty. `BR-Class66` implies 150,087 km a year against the measured 88,900 km recorded in [mean-annual-distance](vehicle-cost/mean-annual-distance.md) and the 18-year overhaul interval applied in the same file. `BR-Class74` implies 66,480 km against the 113,000 km band | every rail locomotive with a measured duty; the electric/diesel per-kilometre ordering | fundamental, shared duty model | `BR-Class66` closed 2026-12-05 by [traction-cost-correction-targets](cost-balancing/traction-cost-correction-targets.csv); `BR-Class74` closed 2026-12-05 by the applied class-duty rebase, with a measured Class 74 duty still the replacing evidence |
| A15 | The post-pass locomotives `BR-Class69`, `BR-Class93` and `BR-Class99` wrote the whole-life per-kilometre target as the `runningcost` base and set `max_running_cost = M x target`, so the engine charges the mean of the base and the ceiling, 7-13 per cent above the target | three locomotives; the 2026-12-02 target rows | local, per-object wear rebase | closed 2026-12-05 by the same target file |
| A16 | [conversion-chains](conversion-chains.md) stated the vehicle purchase and fixed factors as 0.00396311 and 0.00792622 per raw unit, 8 times the engine's factors (0.00049539 and 0.00099078 per raw unit; 0.00099078 a month for fixed), because `vehicle_desc_t::set_scale` scales both fields by 0.125 at load | every derivation that uses the canonical table; the applied workbooks use 2,018.62 and 84.109 and are correct | fundamental, documentation/conversion | closed 2026-12-05: the table is corrected to 0.00049539 and 0.00099078 with the x 0.125 object scale and verified against the engine; the running row is unchanged |
| A17 | Twelve live vehicles carry `upgrade_cost` above `cost`, against the U <= C rule of [maintenance-decomposition](vehicle-cost/maintenance-decomposition.md) | `air/aero-commander-500.dat`, `air/airspeed-ambassador.dat`, `boats/bantam-pusher.dat`, `boats/island.dat`, `boats/loch.dat`, `boats/steam-barge-tug.dat`, `boats/steam-narrowboat-tug.dat`, `boats/tug-barges.dat`, `trains/br-cl57.dat`, `trains/lbscr-c.dat`, `trams/feltham.dat`, `trams/toastrack.dat` | local data, 12 objects; derived cap | closed 2026-12-05: the user authorised the cap and all 12 now have `upgrade_cost` equal to `cost`; the measured upgrade bills remain the replacing evidence |
| A18 | `max_running_cost` is below `runningcost`, so the wear ramp falls instead of rising | `bus/scammell-crusader.dat` `ScammellCrusaderTrailerPiece` (2 against 7); `bus/scammell-mechanical-horse.dat` `ScammellMechHorseTrailerPiece` (2 against 9) | local data, 2 objects | closed 2026-12-05: the Crusader piece is 8 (family M 1.19 x 7); the MechHorse piece is 9 (family M unresolved, flat). The MechHorse siblings' 10/9 = 1.11 remains a separate family reconciliation |
| A19 | Seventy-one livery sections in `livery-trains/` carry pre-pass `cost`, `runningcost` and `fixed_cost` that disagree with the base object; the folder is not in `New/Makefile` | `New/livery-trains/`, 124 sections, 71 with a cost difference | local, asset family, dormant | closed 2026-12-05 by user direction: the folder is deprecated and needs no work; it is not compiled, so the differences are not player-visible |
| A20 | The electric locomotive fleet used two maintenance bases: Classes 83, 85, 86 and 87 took half the diesel ladder; Classes 89, 90 and 91 took the electric track; Classes 88 and 92 took measured or class overrides | 8 electric classes, 4 bases | fundamental, class mapping | closed 2026-12-05 by user direction: one measured series (1,476 stated 1950 / 1,103 measured 1977 / 1,014 derived 2020) applied to Classes 83 (1,325), 85 (1,311), 86 (1,256), 87 (1,152), 90 (1,082), 88 (1,014 on the Class 99 anchor), 93 (1,014) and 99 (1,014) in [electric-level-rebase-targets.csv](cost-balancing/electric-level-rebase-targets.csv), 40 rows; Classes 89 and 91 stay on the old electric track until independent evidence, and Class 92 keeps its measured 2018 contract; the pre-1977 shape rests on one STATED point (low confidence for 83/85/86); the electric/diesel pair check was recalibrated to Calder's 1977 0.30-0.60 band |
| A21 | The multiple-unit ladder applies one per-car maintenance rate to EMU and DMU stock alike, because no British source separates the motor car from the trailer | all multiple-unit classes | fundamental, class split across traction | closed 2026-12-05: the measured 1.82 DMU/EMU ratio applied as a mean-preserving split by unit traction (electric 0.850257, diesel 1.530462) to 687 sections in [mu-traction-premium-targets.csv](cost-balancing/mu-traction-premium-targets.csv), 3,435 rows; the 11 BR-800 bi-mode sections keep the ladder value in [mu-bimode-neutral-targets.csv](cost-balancing/mu-bimode-neutral-targets.csv), 55 rows; the annual head moves by +0.55 per cent; the 2 BR-491[TC] sections stay neutral as a classification gap; the replacing evidence is a measured British split of motor-car maintenance by traction, a measured bi-mode rate, a review of the BR-801MiddleComposite `engine_type` label, and traction data for the BR-491 |
| A22 | `BR-Class74` is a rebuilt Class 71 carrying the Class 71's `cost` (42,520,142), `runningcost` (15), `fixed_cost` (6,989) and 65,000 km duty, while its 1967 introduction falls in the 113,000 km band | one object | local, class assignment; derived rebase | closed 2026-12-05 for the duty rebase: `runningcost` 9 and `max_running_cost` 10 applied from [traction-cost-proposals.csv](cost-balancing/traction-cost-proposals.csv), and the duty identity passes at 0.99; the Class 71 `cost` remains as the rebuild capital, a separate open item, and a measured Class 74 duty remains the replacing evidence |
| A23 | The 12 upgrade caps and the BR-Class74 rebase are derived bounds, not measurements; they were prepared as a proposal before being written | 14 rows in [traction-cost-proposals.csv](cost-balancing/traction-cost-proposals.csv) | derived bounds | closed 2026-12-05: the user authorised the 14 rows and they are applied, each still labelled a derived bound with the measurement that would replace it |
| A24 | Multiple units built 1960-1999 use the table duty 120,000 km a year; the measured revision is 131,000 km, so the applied per-km is 8-10 per cent too high | 194 sections | fundamental, class duty revision | closed 2026-12-05: rebased to 131,000 km and applied in [fleet-duty-targets.csv](cost-balancing/fleet-duty-targets.csv) (474 rows, `runningcost` and `max_running_cost`); fixed unchanged |
| A25 | Early tube and metro stock uses the pre-1960 multiple-unit band 100,000 km a year; the measured tube/metro duty is 120,000 km, so the applied per-km is 15-27 per cent too high | 43 sections | fundamental, class duty revision | closed 2026-12-05: rebased to 120,000 km in the same applied file |
| A26 | 78 wagons are all-fixed (`runningcost` 0) although the method gives wagons a 65/35 fixed/running split at 40,000 km; 19 more are below the integer resolution | 97 sections | fundamental, method-vs-data gap | open; no measured standing/per-km pair; a re-split is a method proposal |
| A27 | 115 carriages are all-fixed and 724 have `runningcost` 1-4 below the resolution; the method gives carriages a 70/30 split | 839 sections | fundamental, method-vs-data gap and integer resolution | open; the 59 checked carriages pass; a larger per-km charge or a different field resolution is needed |
| A28 | Ships (342) and aircraft (230) were all-fixed with no per-kilometre utilisation charge | 572 sections | fundamental, method-vs-data gap | closed 2026-12-07: all 230 aircraft carry calendar `fixed_cost` plus per-kilometre `runningcost`/`max_running_cost` from measured Direct Maintenance Cost benchmarks, and all 123 powered water vessels carry a 60/40 fixed/running split; sailing ships, unpowered barges, rowed skiffs, boat horses and zero-cost holds (219 sections) remain 100% fixed by design ([cost-balancing/anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md)) |
| A29 | 704 road vehicles have a duty-dependent split band, not a single fixed/running ratio | 704 sections | fundamental, split model | open; the road audit must compare the method's absolute standing/per-km figures |
| A30 | 22 maglev, 120 unpowered, 6 ambiguous and 787 rounding sections cannot be checked by the duty identity | 935 sections | coverage gaps | open; each group's reason and next check are in the forensic report section 5.1 |
| A31 | `fuel_duty[petrol,air]` charged the full light-oil rate in 1982-2007 and held 31.03 ppl in 2009-2012, although HODA 1979 s.6(3) charged avgas at one half of the light-oil rate from 9 March 1982 and the free-standing amount changed to 33.34, 38.35 and 37.70 in 2009-2011. The duty pass recorded "no separate avgas rate before 1 November 2008" | one series; every petrol aircraft bears about twice the statutory duty in 1982-1986 | local, statutory series error; the gate passed because the series was checked against a prose premise, not the statute | closed 2026-12-05: the half rate and the 2009-2012 amounts applied from [fuel/duty-series-research](fuel/duty-series-research.md) section 7; the validator now tests every half-rate year |
| A32 | The rebated gas-oil series held 18 units (1d per gallon) from 1933 through 1968. Gas oil was duty-free in 1947-1960 and paid 2d in 1961-1966 and 2.2d in 1967-1968 | four series (rail, narrow gauge, marine, diesel air); every diesel vehicle that operates in 1947-1968 | local, statutory series error; the hold was labelled but not sourced | closed 2026-12-05: the steps from HC Deb 22 April 1947, HC Deb 17 April 1961 and Finance Act 1967 s.1(3)(b) applied; the validator tests 1933, 1947, 1961, 1967 and 1969 |
| A33 | `BR-Class88` was electric-only although the class is a dual-mode electric/diesel locomotive; the diesel mode, its auxiliary, range and per-mode catenary constraint were absent | one locomotive | local, missing traction mode | closed 2026-12-05 `[USER-DIRECTION:2026-12-05]` under the amended vehicle-addition path: field semantics, build/load and functional check; the range is the operator's 805 km; the range/tank gap is the accepted engine residual, of which the Class 99 is the reference case |
| A34 | The seven modern signalboxes carried the whole GBP 2m 488-route Euston box price as the price of one object, although each controls 25-175 signals; every signalbox row also used the `infrastructure` deflator instead of `buildings` | 21 signalbox objects | local, class-value scope and deflator series | closed 2026-12-06: `cost = capacity x` the buildings-deflated rate (GBP 33.708 a lever at 1909, GBP 601.762 a route at 1965) applied to 18 files; power and modern maintenance already `capacity x GBP 28`, mechanical keep GBP 6; evidence 0 errors, field semantics 0 live errors, build and `MAP-GEN: PASS` |
| A35 | Lineside roadsign capital was 100 times the GBP target: `roadsign_writer_t::write_obj` stores `cost` and `signal_upgrade_cost` multiplied by 100, so a roadsign `.dat` price is in whole Simucredits, while the conversion used the 2018.6 `.dat`-per-GBP factor of an object whose writer stores the value unchanged | 210 signal, sign, beacon and gate objects in 7 files | local, unit conversion; the engine applies the data as written | closed 2026-12-07: 420 values re-encoded at 20.186 `.dat` per GBP, GBP targets and maintenance unchanged; evidence 0 errors, field semantics 0 live errors, `ways.pak` stores 191,800 Simucents for the colour-light class, `MAP-GEN: PASS`; record in [cost-balancing/roadsign-capital-unit-error-2026-12-06](cost-balancing/roadsign-capital-unit-error-2026-12-06.md) |
| A36 | The Westinghouse early signalboxes and the 1905 TCB cabin are power boxes, but the `signalbox_rate` name test sends them to the mechanical lever rate and the basis string says "1909 mechanical installation" | 4 objects: `westinghouse-early-signalbox-large`, `westinghouse-early-signalbox-small`, `westinghouse-lms-box`, `underground-signal-cabin-tcb` | local, classification gap; no measured 1902-34 power-box capital rate | open; the mechanical rate is a stated fallback; the next check is a measured pre-1951 power-box capital figure |
| A37 | Mechanical signalbox maintenance is GBP 6 a year for every box, the Spetisbury 9-lever whole-box figure, while capital is per lever; a 4-lever box and a 28-lever box carry the same maintenance | 11 mechanical objects | local, measured whole-box figure applied to a capacity-varying class | open; the current value is the measured whole-box figure, and the next check is a per-lever apparatus maintenance figure or a second measured box |
| A38 | `measured_infra.to1900()` defaulted to the `infrastructure` series; `station_rate` and the depot rates are building-class objects, so their non-1900 sources were deflated with the wrong series; the depot family rates also used the wrong index year for three families | station and bus-stop rows whose source year is not 1900, and all 27 depots | fundamental for those classes; boundary proved to exclude ways, signals, roadsigns, bridges, tunnels, piers, way objects and the signalboxes corrected by A34 | closed 2026-12-06 by the building-class pass: stations and depots rebuilt on source-year `buildings`; applied values and cross-check in [cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md) |
| A39 | The standard and modern station class rates used the wrong index year: 1938 for a 1932 source and 1950 for a 1954 source | 11 standard and modern station buildings | local, class-rate deflator | closed 2026-12-06: standard GBP 16.4352 a place, modern GBP 20.1097 a place |
| A40 | The eight goods and mail extension buildings used a passenger-place rate for a goods or mail capacity | 8 station extensions | local, method mismatch | closed 2026-12-06: report 59 floor-area ladder, GBP 225-1,800, maintenance 1.5-5 per cent |
| A41 | Marker boards and beacons carried the colour-light or semaphore maintenance rate, and signs carried GBP 0.03 a year against a stated GBP 3 | 210 signal and roadsign objects | local, maintenance-capital mismatch | closed 2026-12-06: signals keep the measured apparatus rates; a balise takes the LED rate; an unpowered board or sign takes 1.5 per cent of its own capital |
| A42 | The modern signalbox capital applied a linear `capacity x rate` model, which assumed the fixed building and telecommunications share of the Euston box was zero; the GBP 2m Euston figure includes a building and a 3,000-line telephone exchange | 7 modern signalboxes; the 3 power rows used the same linear rate | model limitation; fixed share not measured | closed 2026-12-06: `cost = GBP 5,824.57 + GBP 589.879 x capacity` applied to the 10 power and modern rows; the fixed term is a 375 m2 minimum building at the Basingstoke 2013 rate, the marginal rate preserves the 488-route Euston total; mechanical rows proved a checked boundary; evidence and pass in [cost-balancing/signalbox-fixed-variable-2026-12-06](cost-balancing/signalbox-fixed-variable-2026-12-06.md) |
| A43 | `way_only_cost` was repurposed from the track component of an elevated way to a ground-level renewal share. The 2026-11-29 pass wrote the key to all 107 `Obj=way` sections, set rail to 51.76 per cent of the new permanent way and overwrote the 19 elevated values | all 107 `Obj=way` sections; 88 ground-level sections and 19 elevated sections | fundamental, field semantics and process | field corrected 2026-12-07: key removed from the 88 ground-level sections (including the mothballed rows, which keep only their alignment), 19 elevated values restored, `field-registry.csv` row added; audit in [cost-balancing/way-only-cost-audit-2026-12-07](cost-balancing/way-only-cost-audit-2026-12-07.md). The ground-level `cost` and `forge_cost_*` re-derivation remains open under A44-A45 |
| A44 | Ground-level rail and other waytypes carried single class-column `cost` and `maintenance` values in place of per-object permanent-way rates | 84 ground-level way sections | fundamental, class average | closed 2026-12-07 by [cost-balancing/ways-tunnels-depots-rebalance-2026-12-07](cost-balancing/ways-tunnels-depots-rebalance-2026-12-07.md) and [cost-balancing/infrastructure-stations-depot-staff-rebalance-2026-12-07](cost-balancing/infrastructure-stations-depot-staff-rebalance-2026-12-07.md) |
| A45 | `forge_cost_<waytype>` and way `cost` were derived as residuals of one another, mixing formation and permanent-way accounts | every waytype with a forge setting | fundamental, method | closed 2026-12-07 for the pakset settings: all `forge_cost_*` values in `New/config/simuconf.tab` are set from component bed-preparation accounts ([cost-balancing/ways-tunnels-depots-rebalance-2026-12-07](cost-balancing/ways-tunnels-depots-rebalance-2026-12-07.md)); an optional per-object `forge_cost=` engine feature remains an open enhancement |
| A46 | Recurring `maintenance`, `fixed_maintenance` and `fixed_cost` fields derived as a round percentage of purchase/construction `cost` across ways, buildings, depots, stations, tunnels, piers, transformers, headquarters, horse carts/wagons/trailers, aircraft and water vessels | pakset-wide recurring-cost fields | fundamental, field-quantity error (hard rule 21) | closed 2026-12-07: all recurring-cost fields re-derived on independent physical drivers; `audit_capital_proportional.py` reports 387 explained coincidences (`282 measured-absolute`, `105 driver-rate`) and 0 unexplained rows ([cost-balancing/anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md)) |
| A47 | Road freight, bus and trailer same-chassis variants disagreed on `cost`, `fixed_cost`, `runningcost` and overhauls because raw non-tonne `payload` counts were passed to tonnage formulas, `Bucher` piece-goods bodies on lorries and steam wagons were routed to the light-van ladder, multi-door buses were discounted by seat count, and articulated buses carried only front-section seat counts plus stray rear overhauls | 85 files (193 sections) plus 140 specialist-body sections in `New/bus/` | fundamental, payload-unit and variant-family mismatch | closed 2026-12-07 by [cost-balancing/road-vehicle-consistency-targets-2026-12-07.csv](cost-balancing/road-vehicle-consistency-targets-2026-12-07.csv) (1,070 rows) and [cost-balancing/special-road-bodies-targets-2026-12-07.csv](cost-balancing/special-road-bodies-targets-2026-12-07.csv) (644 rows): all general-freight, mail, bus and articulated chassis unified and all 140 refrigerated, tanker, livestock and car-carrier road sections differentiated by researched body capital and physical-driver upkeep add-ons; `validate_vehicle_families.py` 179 families checked, 0 defects; `audit_capital_proportional.py` 392 explained, 0 unexplained; `bus.pak` rebuilt and `MAP-GEN: PASS` ([cost-balancing/anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md)) |

## What the 2026-12-03 fuel pass closed

A1, A3, A6, A7, A8 and A12 were one anomaly seen from six angles: the retired charge read one
per-kilometre figure as both a running rate and a rated-output rate, so every sector's derivation
had to embed a duty or load factor that was really a statement about the service, and the price
series carried different tax bases. The work-based charge removes the root: fuel follows mechanical
work, each traction mode carries one specific consumption, and every price series is net of tax with
duty in its own key. The applied values are in [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md).

A9 and A10 survive because they are component estimates, not calibration fits: the diesel-electric
transmission efficiency and the Class 93 battery chain are still estimates, now stated in the class
row rather than hidden in a duty factor. A11 is untouched.

## A1 — Rail type-average duty factors (closed 2026-12-03)

The audit is [fuel/rail-class-audit](fuel/rail-class-audit.md). Its result: 587 fuelled
non-steam rail objects carry exactly two duty factors (0.60 electric, 0.85 diesel; trams 1.00),
and every object resolves to a documented efficiency or brake-specific consumption. The fleet has
no class values to audit.

The anomaly is not confined to rail. The field and `vehicle_t::calc_fuel_consumption` are
waytype-agnostic; there is no per-waytype override. The error follows the derivation basis, so it
appears in every sector whose figures were fitted on the same reading:

| sector | figure as derived | affected? |
|---|---|---|
| rail diesel and electric | full-output rate x fleet duty (0.60, 0.85) | yes |
| road | measured miles per gallon and kWh per car-mile from road tests | yes, these are service averages |
| water | rated power x load factor / speed | yes, the load factor is an average-power ratio |
| steam rail | the sheet's coal per kilometre at about half maximum speed | yes, that is a hard-working test condition, not a cruise rate |
| steam tram | the fitted service average per mile | yes |
| air | a sector burn converted to cruise by a climb-and-taxi correction | no, the field is a cruise rate |

Air is the one sector whose method already produces the quantity the engine reads. Whether the
engine's full-power branch then reproduces a climb or an acceleration is a second question, which
[engine-bugs](engine-bugs.md) does not record as a defect.

The cause of the anomaly is now known and it is a calibration criterion, not an engine defect.
The engine charges `fuel_per_km` per kilometre at cruise and adds the full-power branch while
accelerating (A2, intentional). The 0.60 and 0.85 factors were derived as the ratio of the
full-output rate to measured consumption, which sets `fuel_per_km` to approximately the measured
average and ignores the full-power branch. The total charge is therefore the fitted rate
multiplied by one plus the acceleration share. That share is small for long-distance services and
large for stop-start services:

- Class 170, 3 km stops: 2.04 times the measured 1,362 mL/km;
- Class 170, 80 km stops: 0.96 times;
- Blackpool Centenary tram, 0.5 km stops: 2.01 times the measured 1,500 Wh/km.

The applied figures also fail the field-quantity test of
[evidence-standards](evidence-standards.md). As the engine uses the field, `fuel_per_km` is the
rate at the calibration speed when the convoy is **not** at full power, that is the ordinary
running rate; the engine derives the above-base rate from it. The applied values measure a
measured **service average**, which includes acceleration and gradients. They are therefore not
the quantity the engine reads, and they are not the quantity [fuel/rail](fuel/rail.md) defines
either (the rate at rated output). Three different quantities have been in play.

The refit in the audit document sets the field so that the engine's total charge over the
intended service equals the measurement. That restores the total, but the field then carries the
engine's full-power term inside its value, so it is a calibrated parameter rather than a physical
rate. That is the best the current engine allows: one field serves as both the ordinary running
rate and the rated-output rate, so a value that is physically correct as one cannot also be
correct as the other. The limitation is recorded in
[fuel/rail-class-audit](fuel/rail-class-audit.md) section 6.

Fitting properly means choosing `fuel_per_km` so that

    charge = fuel_per_km x distance x (1 + calibration_speed x t_accel / distance)

equals measured consumption for the service the class works. That is

    fuel_per_km = measured / (1 + calibration_speed x t_accel / distance)

per unit of distance, where `t_accel` is the acceleration time of one stop-start cycle.

Next check: build the class table with three inputs per class — the measured or derived
consumption, the stop spacing of the intended service, and the intended gross train mass for
freight classes. Refit `fuel_per_km` from that formula. The measured spread that made this an
anomaly (diesel 0.86-1.28, electric 1.50-1.80 in computed/measured terms) is the spread of the
acceleration share plus the genuine class differences.

The scope is measured in [fuel/rail-scope](fuel/rail-scope.md). The overcharge for a class is
`calibration_speed x t_accel / (3600 x stop spacing)`, and the spacing at which it falls to
10 per cent is the class's `d10`. At a spacing typical of its type, 257 of the 307 fuelled class
groups are more than 25 per cent above the rate their figures were fitted to; 298 are more than
10 per cent. Every type is affected: trams 28 of 44 over 25 per cent, underground 45 of 45,
electric multiple units 89 of 90, diesel multiple units 51 of 58, locomotives 42 of 62 at a
1,000 t load, maglev 2 of 8. The refit is therefore a whole-fleet pass, not a tram fix.

The scoping covers rail only. Road, water and steam need the same measurement before their refit:
the same share applies, with `t_accel` from the sector's own acceleration and the spacing or
voyage length of its service. Water's share is expected to be small, because a ship accelerates
over minutes and voyages for days; road's may be large, because a bus or lorry accelerates for a
significant share of a short stop-to-stop run. Neither has been measured.

The freight half of A1 is separate: the charge is per vehicle, so it cannot follow gross tonnage.
The Class 90 charge of 16,210 Wh/km equals the Network Rail CP6 rate for a train of about 500 t;
at 1,130 t the CP6 rate is 37,115 Wh/km. A freight class's figure must therefore be fitted to its
intended gross train mass, and a flow of a different mass will be charged wrongly.

## A2 — Rail fuel charge law (closed, not an anomaly)

Closed 2026-12-03. `vehicle_t::calc_fuel_consumption` charges `base x calibration_speed / v`
while accelerating or at the physical limit, and `base x calibration_speed / vmax_phys` at
cruise. Both branches arrived with the fuel system in `ce30792ba7` (2026-06-23), and the code
comments state the intent: the first branch adjusts for speed "assuming maximum power output",
the second "for power output if not accelerating". `fuel_per_km` is the single tuning parameter
of a deliberate two-branch approximation.

An earlier note in this register classified the charge law as an engine defect on the ground that
the acceleration energy was charged twice. The design is intentional, so the entry was wrong: the
duplication is relative to the *fitting criterion* used for the 0.60 and 0.85 factors, not
relative to the engine's intent. The consequence belongs to A1, and the engine needs no change.
The record is in [engine-bugs](engine-bugs.md), "Checked and not defects".

The design's known asymmetries, recorded so that a class fit accounts for them:

- a convoy limited by a slow vehicle is charged more per kilometre than the same traction at its
  own speed: a Class 90 on 120 km/h wagons pays 47 per cent more than at 177 km/h;
- the cruise charge does not depend on gross mass, so a freight class is tuned for one load;
- acceleration is charged at `fuel_per_km x calibration_speed` per hour, which is the duty factor
  times the rated power. A duty below 1 therefore undercharges acceleration while the cruise rate
  overcharges it. The net depends on the service, and the residual at long spacing is the gap
  between the class's own computed/measured ratio and the fleet factor.

## A3 — Class 99 and Class 93

Fixed on 2026-12-02: electric rates 14,181 Wh/km (Class 99) and 4,834 Wh/km (Class 93), both
anchored on the diesel service power. The 2026-12-03 audit confirms both resolve to eta 0.76
against their own power fields, so the mode pair is internally consistent.

The correction remains a calibration at one condition. It cannot be compared with the 0.60
fleet average until the class refit under A1 is done, because the fleet figure and the class
figure are fitted to different service mixes.

## A4 — `BR-Class88` (closed)

Found: `power=4700` and `fuel_per_km=14704`. The derivation had used 2,980 kW, on the belief
that the class rating is "4,000 hp"; the class rating is 4,000 kW, and 4,700 kW is the Class 91's
rating, which had been copied into the file.

The manufacturer's data sheet (Stadler, UKDUAL locomotive, LUKDUALBRLLDRS0816e) states 4,000 kW
at the rail in electric mode, 708 kW diesel, 317 kN starting tractive effort, 160 km/h and 86 t.
The file's 317 kN, 160 km/h and 86 t already matched the data sheet, so the power field alone was
wrong, and the fuel figure shared its error.

Resolution: `power=4000`, `fuel_per_km=19737` (4,000 x 1000 / 0.76 / 160 x 0.60). Boundary
proved: the class is a single object; its sister Class 68 shares the bodyshell and the 317 kN
tractive effort; the implied eta is now 0.76, in the documented set. The diesel mode is still not
modelled (`TODO` in the file).

## A5 — `BR-374` (closed)

Found: five power cars at `power=2000` and `fuel_per_km=7895`, the 3,200 kW rate. The 3,200 kW
came from dividing the real 16-car train's 16,000 kW by five power cars, but the modelled unit is
six cars and 340 t, and its own rating is 2,000 kW per car.

Resolution: `fuel_per_km=4934` (2,000 x 1000 / 0.76 / 320 x 0.60), so the fuel follows the
object's own power field. Boundary proved: the sixth car (`BR-374(panto)`) has `power=0` and no
fuel; the other five are identical; the implied eta is now 0.76. The result puts the unit at
24,671 Wh/km, 73 Wh per gross tonne-km, against the Class 373's 66 Wh per gross tonne-km for a
comparable modelled unit.

The formation question is not closed by this: it is A11.

## A11 — Compressed formations inflate fuel per tonne

Two high-speed units are modelled at part length while keeping most of the real installed power:

| unit | real | modelled | power per tonne | fuel per gross tonne-km |
|---|---|---|---|---|
| Class 373 | 20 cars, 752 t, 12,200 kW | 12 cars, 485 t, 12,200 kW | 25.2 against 16.2 kW/t | 66 Wh/gtkm |
| Class 374 | 16 cars, 921 t, 16,000 kW | 6 cars, 340 t, 10,000 kW | 29.4 against 17.4 kW/t | 73 Wh/gtkm |

Under a charge based on installed power, a compressed formation is charged 1.55 to 1.69 times the
real train's energy per gross tonne-km. The two units agree with each other (73 against 66), so
they are consistent; the bias is against the real vehicle.

Classification: fundamental, representation convention. It is not confined to the fuel field: the
same compression raises acceleration and payload per metre. Next check: decide whether compressed
formations are intended, and if so whether the fuel charge should be scaled by the formation's
mass ratio. Record the answer here before changing either unit.

## A12 — Tram duty is twice the measured rate

The 60 tram objects carry duty 1.00, the only non-fleet value in the rail sector.
[fuel/rail](fuel/rail.md) records that the Blackpool Centenary "computes at 1,430 Wh/km against
1,500 measured, and applying 0.60 would understate by 43 per cent", so the full-output rate was
kept.

That sets `fuel_per_km` to the measured average and leaves the engine's full-power branch
uncounted, as in A1. [fuel/rail-class-audit](fuel/rail-class-audit.md) section 4 measures the
total charge at the tram's own 0.5 km spacing: 3,013 Wh/km, 2.01 times the measured rate. At 1 km
spacing it is 2,811 Wh/km, still 1.87 times.

The refit gives `fuel_per_km = 1,500 / (1 + 70 x 28 / 3600 / 0.5) = 718` Wh/km, a duty of 0.50
against the 1,430 full-output rate. The fleet's 0.60 gives 857, whose total charge is about
1,790 Wh/km, 1.19 times the measurement.

Boundary: the anomaly is local to the tram figures. The service is unambiguous (stops every 0.4
to 0.8 km) and the anchor is measured, so no class-table input is in doubt.

Status: open and ready to fix. Either 0.50 (fitted to the 0.5 km service) or 0.60 (the fleet
factor, 1.19 times measured). Awaiting the user's choice; do not change silently as part of
another pass.

## A14-A23 — The traction cost sweep (2026-12-05)

The full record is [cost-balancing/forensic-electric-diesel-maintenance-2026-12-05](cost-balancing/forensic-electric-diesel-maintenance-2026-12-05.md). The closed items A14 (BR-Class66) and A15 (BR-Class69, BR-Class93, BR-Class99) were corrected by [cost-balancing/traction-cost-correction-targets.csv](cost-balancing/traction-cost-correction-targets.csv); A18's two ceilings by [cost-balancing/scammell-wear-ceiling-targets.csv](cost-balancing/scammell-wear-ceiling-targets.csv); A16 by the corrected [conversion-chains](conversion-chains.md). A17 and A22 were applied on 2026-12-05 from [cost-balancing/traction-cost-proposals.csv](cost-balancing/traction-cost-proposals.csv) after the user's authorisation (`[USER-DIRECTION:2026-12-05]`); A21 by [cost-balancing/mu-traction-premium-targets.csv](cost-balancing/mu-traction-premium-targets.csv) the same day; A20 by [cost-balancing/electric-level-rebase-targets.csv](cost-balancing/electric-level-rebase-targets.csv), 40 rows, the same day. The validator that catches the class is [cost-balancing/validate_traction_maintenance.py](cost-balancing/validate_traction_maintenance.py).

- **A14, the duty identity.** A rail locomotive's `fixed_cost` and life-average `runningcost` encode one annual distance. The check is `(fixed_cost x 0.0118893 x 2/3) / (((runningcost + max_running_cost)/2) x 0.00005208)`. BR-Class66's ratio to its measured 88,900 km was 1.69 before the correction; BR-Class74's ratio to the 113,000 km band was 0.59 before the rebase and is 0.99 after it. The Class 74 rebase was applied on 2026-12-05. Next check: a Southern Region repair account or a Class 74 duty record; the class is a low-duty electro-diesel rebuilt from the Class 71 and may legitimately take 65,000 km, in which case the era band needs a documented exception.
- **A15, the wear rebase.** The engine charges the mean of `runningcost` and `max_running_cost`. The correct chain is `base = target x 2/(1+M)` and `ceiling = target x 2M/(1+M)`; [build_ramp_targets.py](cost-balancing/build_ramp_targets.py) implements it. The 2026-12-02 target rows for Classes 69, 93 and 99 wrote the target as the base and the ceiling as `M x target`. Closed by the correction file; the same check must run on every later `max_running_cost` row.
- **A16, the conversion table.** Closed 2026-12-05. The vehicle purchase and fixed rows now read 0.00049539 per raw unit and 0.00099078 per raw unit per month, both with the engine's `x 0.125` object scale; the running row is unchanged at 0.00005208 per km. Verified against `vehicle_desc_t::set_scale` at `descriptor/vehicle_desc.h:1441` and `obj_desc_transport_related_t::set_scale`. The applied workbooks already used the correct 2,018.62 and 84.109.
- **A17, the upgrade cap.** The U <= C rule is in [maintenance-decomposition](vehicle-cost/maintenance-decomposition.md). The 12 rows are listed in the register table. The capped values were applied on 2026-12-05 with the user's authorisation: each object's `upgrade_cost` now equals its `cost`. The next check is the measured upgrade bill for each object, starting with `LBSCR-C` (1,853,898 against 204,265).
- **A18, the wear ceiling below the base.** Closed 2026-12-05. `ScammellCrusaderTrailerPiece` is 8: the family multiple 1.19 times the base 7 is 8.33, rounded 8, and the other cargo fits carry 8. `ScammellMechHorseTrailerPiece` is 9: the family multiple cannot be resolved because the other fits carry 10 for base 9 (1.11) while the class point 1.19 gives 11, so the ceiling is the base itself (flat). The MechHorse siblings' 10/9 = 1.11 remains a separate family reconciliation.
- **A19, the dormant livery family.** Closed 2026-12-05 by user direction: the folder is deprecated and needs no work. It is not in the Makefile, so the 71 differences are not player-visible.
- **A20, the electric class mapping: closed 2026-12-05.** The fleet carried four bases: half the
  diesel ladder for Classes 83, 85, 86 and 87; the old electric track for Classes 89, 90 and 91;
  and measured or class overrides for Classes 88 and 92. By user direction of 2026-12-05 it now
  carries one measured series, in 1900 money a locomotive-year, all maintenance including
  overhauls: **1,476 at 1950 (STATED; Southern Region electric locomotives, repairs, renewals out,
  report 46 row 12), 1,103 at 1977 (MEASURED; Calder, Class 87, US$36,000 at 274,000 km) and 1,014
  at 2020 (DERIVED; 1.3 times the 780 multiple-unit car rung, the ÖBB audited ratio being 1.33)**,
  read log-linearly between the points and flat outside them. Each class takes the series at its
  introduction year, and the whole maintenance package (`fixed_cost`, `runningcost`,
  `max_running_cost`, `initial_overhaul_cost`, `max_overhaul_cost`) is scaled by one factor so the
  annual total moves to the target while the fixed/running ratio is unchanged: Class 83 1,325
  (k 4.518730), Class 85 1,311 (k 4.201818), Class 86 1,256 (k 2.954305), Class 87 1,152
  (k 1.477771), Class 90 1,082 (k 1.010838), Class 88 1,014 (k 1.649278), Class 93 1,014
  (k 1.168214) and Class 99 1,014 (k 1.949972), in
  [electric-level-rebase-targets.csv](cost-balancing/electric-level-rebase-targets.csv), 40 rows,
  applied 2026-12-05. Three exceptions are deliberate. Classes 89 and 91 keep the old electric
  track until independent evidence exists, and Class 92 keeps its measured 2018 Alstom contract of
  868. Class 88 has no measured maintenance figure; the user direction anchors it on Class 99, the
  only modern bi-mode locomotive in the pakset, at 1,014 rather than the 1,026 the series gives at
  its 2014 introduction, with no power scaling because the ladder is flat within an era. The
  pre-1977 shape rests on a single STATED point, so Classes 83, 85 and 86 carry low confidence and
  the 1950-1977 segment is the residual. The electric/diesel check was recalibrated the same day.
  The old rule (an electric's annual maintenance per kW at a common 150,000 km must not exceed the
  cheapest nearby diesel's by more than 10 per cent) compared a per-locomotive-year series with
  the diesel ladder across 65,000-274,000 km duties and could not hold. The hard check is now
  Calder's measured 1977 ratio, 1,103 / 2,100 = 0.525 inside his stated 0.30-0.60 band; the class
  pairs print as a diagnostic only. It is part 3 of
  [validate_traction_maintenance.py](cost-balancing/validate_traction_maintenance.py).
- **A21, the multiple-unit traction split.** The ladder is one per-car rate for EMU and DMU stock
  alike, because no British source separates the motor car from the trailer. The class-level ratio
  is measured: RDG, *LTPRSS* 3rd edition (February 2013, Table 5) measures a new EMU at GBP 0.44 and
  a new DMU at GBP 0.80 a vehicle-mile, a ratio of 1.82, and Bente and Roeleveld (2005) state that
  the DMU unit cost is twice the EMU cost. The ladder carries one measured total for the whole
  multiple-unit fleet, and its 1961 anchor already carries that year's DMU proportion, so the two
  class rates are derived from it mean-preservingly rather than set at 1.0 and 1.8: with e =
  542/695 = 0.779856 and d = 153/695 = 0.220144 over the 695 multiple-unit sections that carry an
  electric or diesel engine type, the electric factor is E = 1/(e + 1.8d) = 0.850257 and the diesel
  factor is D = 1.8E = 1.530462. The premium applies by **unit traction**, not by the `engine_type`
  string of an individual car: every car of a unit takes the unit's factor; where the unit's
  traction is known from its powered cars, the unlabelled cars follow them; where the file has no
  traction data at all, the sections stay neutral. It is applied to 687 sections (3,435 rows,
  [mu-traction-premium-targets.csv](cost-balancing/mu-traction-premium-targets.csv)): 539 electric
  and 148 diesel. The three `trains/sr-5-bel.dat` trailer cars take E with the unit's two 671 kW
  driving motors, which is the rule in action: the Brighton Belle is a third-rail electric multiple
  unit, and the ladder is charged per car. The 11 BR-800 sections keep the ladder value (55 rows,
  [mu-bimode-neutral-targets.csv](cost-balancing/mu-bimode-neutral-targets.csv)): the unit is
  bi-mode, no measured bi-mode rate exists, the RDG and Bente and Roeleveld rates describe pure
  units, a bi-mode car carries both traction systems, the `engine_type` field labels the unit's
  diesel capability rather than a separate diesel vehicle, and the five diesel-labelled cars are
  unpowered (`power=0`, the field absent on BR-800MiddleTrailer) trailer and driving cars of the
  same unit. BR-801 is the electric variant of the IEP, so all eleven of its sections take the
  electric factor, including BR-801MiddleComposite; that section's `electric, diesel` label
  disagrees with the other ten sections of its own class and should be reviewed when the bi-mode
  data arrives, with the field itself unchanged. The 6 remaining sections keep 1.0: 3 steam
  railmotors and 1 petrol railcar, whose traction is neither electric nor diesel, and the 2
  BR-491[TC] cars, whose file carries no `engine_type` and no `power` on any of its five sections,
  so the traction of that unit is not determinable from the pakset. That is a **classification
  gap**: the file is recorded here and left neutral, and it is not a traction finding. The
  count-weighted mean factor over all 704 multiple-unit sections is 0.9969.
  The factors were applied on 2026-12-05 to
  `fixed_cost`, `runningcost`, `max_running_cost`, `initial_overhaul_cost` and `max_overhaul_cost`
  in 687 sections (3,435 rows) and restored in the 11 BR-800 sections (55 rows). The annual
  maintenance head over the multiple-unit fleet moves from 262,565.8 to 263,997.2 GBP1900, +0.55 per
  cent, because the diesel sections sit on higher ladder rungs than the electric ones (34.8 per cent
  of the head is diesel against 22.0 per cent of the sections).
  `max_distance_between_overhauls`, `cost`,
  `upgrade_cost` and every physical field are unchanged. The rejected alternative, electric 1.0 and
  diesel 1.8, raises the multiple-unit total by 16.11 per cent and is not applied. The replacing
  evidence is a measured British split of motor-car maintenance by traction, a measured bi-mode rate,
  a review of the BR-801MiddleComposite `engine_type` label, and traction data for the BR-491.
- **A22, the rebuilt Class 74.** The Class 74 carries the Class 71's cost and 65,000 km costs although it is a rebuild; the Class 57 rebuild is priced at 34 per cent of the Class 47. The class-duty rebase (`runningcost` 9, `max_running_cost` 10) was applied on 2026-12-05; the duty identity ratio is now 0.99. The Class 71 `cost` remains as the rebuild capital, a separate open item. The next checks are a measured Class 74 duty and a Class 74 rebuild price.
- **A23, the bound rule.** The 12 upgrade caps and the Class 74 rebase are derived maxima, not measurements. They were applied on 2026-12-05 (`[USER-DIRECTION:2026-12-05]`) and remain labelled `DERIVED` in the CSV with `approved_by` and the basis that names the missing measurement. The absolute rule permits a labelled derived bound in a separate layer; it forbids presenting the bound as the measured value. A measured bill or duty replaces the bound when it is found.

## A24-A30 — The whole-fleet duty audit (2026-12-05)

The validator now applies the duty identity to every rail class with a single documented split and a duty. Coverage: 1,220 of 3,669 sections; 1,020 passed and 238 failed when the audit began, and the 237 multiple-unit rebases, the BR-Class74 rebase and the multiple-unit traction premium bring the failures to 0; 930 are all-fixed, 787 are below the integer resolution (43 multiple units, 16 of them moved into this group when the traction premium reduced their `runningcost`), 704 road vehicles have no single split, 22 maglev have no split, 6 are ambiguous and 120 are unpowered. The full matrix is in [cost-balancing/forensic-electric-diesel-maintenance-2026-12-05](cost-balancing/forensic-electric-diesel-maintenance-2026-12-05.md) section 5.1.

**What the duty identity tests.** A vehicle's maintenance is carried by two fields: `fixed_cost`, a
standing charge per vehicle-period, and `runningcost`, a charge per kilometre. The method fixes the
share of the annual bill that each field should carry (for example 60/40 for a locomotive) and the
class has a measured annual distance. From the fixed charge, the split and the mean per-kilometre
charge, the identity recovers the annual distance the pair implies:

```
implied km = (fixed_cost x 0.0118893 x running share / fixed share)
             / (mean runningcost x 0.00005208)
```

If the implied distance equals the measured duty, the two charges encode one coherent annual bill.
If it does not, the split or one of the two charges is wrong.

**What "not checkable" means.** The inversion needs three inputs: a single documented fixed/running
split, a documented annual distance, and a `runningcost` large enough for the integer field to carry
the per-kilometre charge. A section lacking any one of the three is not tested: the identity says
nothing about it, and the section is not thereby correct. "1,220 of 3,669 checked" is therefore a
statement about the reach of this one test, not a claim that the other 2,449 sections are right. They
still recover the annual head through `fixed_cost` at the reference duty; what is unverified is the
split between standing and per-kilometre cost, and therefore whether a busy vehicle is charged more
than an idle one. The five reasons a section is outside the test's reach are A26-A30.

- **A24, multiple units 1960-1999.** 194 sections imply 118,000-120,000 km against the measured revision 131,000 km; the applied per-km is 8-10 per cent too high. The rebase was applied on 2026-12-05 in [fleet-duty-targets.csv](cost-balancing/fleet-duty-targets.csv), 474 rows (237 sections), status `applied`; the factor is implied/duty and the fixed charge is unchanged. The replacing evidence is a measured per-class duty; the C4 data give 130,800-181,100 km by class.
- **A25, early tube and metro.** 43 sections imply 94,000-105,000 km against the measured 120,000 km; the applied per-km is 15-27 per cent too high. The rebase was applied in the same file on 2026-12-05. The replacing evidence is a measured duty for the early tube stock; the 120,000 km is a fleet measure, not a per-class measurement.
- **A26, wagons.** 78 sections are all-fixed and 19 are below the integer resolution. The method says 65/35 at 40,000 km; the applied data has no per-km share. The next check is a measured wagon standing/per-km pair or a re-split; the split is an estimate, so a re-split is a method proposal, not a measured value.
- **A27, carriages.** 115 are all-fixed and 724 carry `runningcost` 1-4; the 59 checked carriages pass (0.92-1.02). The next check is a larger per-km charge or a different field resolution; the integer field cannot represent the 70/30 split at the low end.
- **A28, ships and aircraft.** All 342 ships and 230 aircraft are all-fixed; the method gives ships a 50-65 per cent standing share and aircraft a 30-35 per cent calendar share. The per-km share is absent, so the identity is not applicable and the operating account carries no utilisation signal. The next check is a measured standing/per-km pair for each class.
- **A29, road.** 704 vehicles have a duty-dependent split band, not a single F/R. The road audit must compare the method's absolute standing and per-km figures; the duty identity cannot check them.
- **A30, coverage gaps.** 22 maglev (no split), 120 unpowered (no running charge by design), 6 ambiguous (2 HST power cars, 4 unmarked MU trailers) and 787 rounding (runningcost 1-4). Each is not checkable for the reason stated in the report section 5.1; a measured class split/duty or a different field resolution is the next check.

## A31-A32 — The fuel-duty series correction (2026-12-05)

Two statutory series in `New/config/prices.tab` were wrong after the first duty pass. Both escaped
the same way: the pass checked each series against a prose premise in its own research note instead
of against the statute in force for the year.

- **A31, avgas.** The first pass recorded that "there was no separate avgas rate before 1 November
  2008" and charged the full light-oil rate. That was correct before 1982 but double the duty from
  9 March 1982: section 6(3) of HODA 1979, inserted by the Finance Act 1982 s.4(2)(b) and deemed in
  force at 6 p.m. on 9 March 1982 by s.4(7), charged aviation gasoline at one half of the light-oil
  rate. The HMRC historical table's "Aviation
  gasoline" column is exactly that half rate for 1989-2008 (10.22 against 20.44 in 1989). The
  free-standing rate also changed on 1 May 2009, 1 September 2009 and 1 April 2010, so the
  applied series' single 31.03 ppl for 2009-2012 was wrong. Fixed: the half rate for 1982-2007 and
  30.03, 33.34, 38.35, 37.70, 37.70 for 2008-2012.
- **A32, rebated gas oil.** The first pass held 18 units (1d per gallon) from 1933 through 1968
  and labelled the hold as an open question. The 1947 resolution removed the 1d duty from "fuel,
  diesel and gas oils"; the 1961 Budget reinstated it at 2d from 17 April 1961; the Finance Act
  1967 s.1(3)(b) set the heavy-oil rebate at 2.2d from 11 April 1967; and the 1969 Budget set
  2.4d. Fixed: 18 in 1933-1946, nil in 1947-1960, 35 in 1961-1966, 39 in 1967-1968, 42 from 1969.

The class audit re-read every `fuel_duty` series against its own authority year by year: the road
petrol and diesel series against HMRC and QEP (section 5 of
[fuel/duty-series-research](fuel/duty-series-research.md)), the rebated gas oil against TBRM table
4.11c and the Budget statements, and avgas against HODA 1979 s.6 and the HMRC table. No other series
carries an unsourced hold. The remaining duty questions are the 1 November 2026 rises and the
mid-year convention, both recorded in the implementation record.

## A33 — Class 88 bi-mode conversion (applied 2026-12-05)

`New/trains/br-cl88.dat` was an electric-only object, although the class is a dual-mode
electric/diesel locomotive. The engine has supported per-mode arrays since the 15.x work, so the
electric-only representation was a data gap, not an engine limit. The user directed the conversion
on 2026-12-05 `[USER-DIRECTION:2026-12-05]`.

| Field | Before | After |
|---|---|---|
| `engine_type` | `electric` | `electric, diesel` |
| `power` | `4000` | `4000, 708` |
| `gear` | `100` | `100, 100` |
| `power_output_ratio` | `100` | `100, 85` |
| `speed` | `160` | `160, 160` |
| `fuel_per_kwh` | `1316` | `1316, 240` |
| `aux_fuel_per_hour` | `35000` | `35000, 9285` |
| `range` | absent (0) | `0, 805` |
| `regen_braking_percent` | `35` | `35, 0` |
| `smoke` | absent | `Diesel-light` |
| catenary constraint | `way_constraint_permissive[2]=2` | `way_constraint_permissive_mode[0][2]=2` |

The maintenance, cost, weight, tractive effort, length, axle and image fields are unchanged; A20
remains closed on its 2026-12-05 direction.

**Measured basis.** Stadler UKDUAL data sheet LUKDUALBRLLDRS0816e: E 4,000 kW at rail, D 708 kW,
317 kN, 160 km/h, 25 kV AC, Bo'Bo'. Direct Rail Services: 500 miles on diesel, 100 mph.

**Derivations.**

- Diesel auxiliary 9,285 mL/h: road band 2.1 L/h at 180 kW x sqrt(708/180) + 0.3 = 4.465 L/h;
  locomotive law 0.2856 x 708^0.5474 = 10.372 L/h; blend (708-300)/500 = 0.816;
  4.465 + 0.816 x (10.372 - 4.465) = 9.285 L/h. The method reproduces Class 93 (11,830 at
  900 kW), Class 99 (17,240 at 1,790 kW), Class 17 (8,680 at 671 kW) and Class 20 (10,050 at
  746 kW).
- Diesel range 805 km: the operator's real-duty range (500 miles, Direct Rail Services). With
  the 2,500 L tank that is a 3,106 mL/km service rate, the same convention the Class 99 uses
  (3,000 L divided by the 2,961 mL/km service rate gives 1,013 km). The full-power rate is
  1,062 mL/km, whose 2,354 km is the reference-condition endurance, not the service range.
- Diesel fuel rate 240 mL/kWh: 200 g/kWh / 0.835 kg/L = 239.5 mL/kWh, rounded to 240; this is
  the `D200-electric` value Classes 93 and 99 carry.

**Tank conflict.** 2,498 L (loco-info), 2,500 L (660 US gallons, Model Rail Database) and
3,200 L (MainlineDiesels). 660 US gallons is 2,498.4 L, so the first two agree and 3,200 L is the
outlier. The field uses 2,500 L; the 2 L difference does not affect the operator's 805 km range.

**Gates.**

- Field semantics: PASS, live errors 0, warnings 0.
- Build: `trains.pak` rebuilt into the debug pakset with
  `make DESTDIR=../../simutrans-extended-sources/simutrans trains`.
- Engine smoke test: PASS, `MAP-GEN: PASS`, exit 0, with
  `build/msys2-sdl3/Simutrans-Extended.exe` (4 December 2026 22:10:45). The
  `Simutrans-Extended-debug.exe` build aborted at startup with an AddressSanitizer out-of-memory
  error, so the permitted 4 December build was used.
- Physics probe: not required. Under the amended gate 3 (`[USER-DIRECTION:2026-12-05]`), adding a
  vehicle is a vehicle-addition pass, not a physics pass; it needs sourced values, field semantics,
  build/load and a functional check. The probe is the regression instrument for the charge-law
  class of error, and its compiled matrix does not grow with every vehicle. The descriptor
  arithmetic is 4,000 kW electric at rail, 708 x 0.85 = 601.8 kW diesel at rail, 317 kN in both
  modes, 160 km/h and 805 km diesel service range.
- Traction maintenance validator: `duty_failures=0 structural_and_series_failures=0`.

**Range/tank residual.** The engine has no tank-capacity field. It derives the tank from
`range x reference fuel per km`, so a range stated at the reference condition models the measured
tank while a range stated at the service duty models a smaller one. The Class 88's 805 km and the
Class 99's 1,013 km both use the service rate; the engine therefore models tanks smaller than the
measured 2,500 L and 3,000 L (about 900 L for the 88 at its 1,121 mL/km reference charge, and
756 L for the 99 at 746 mL/km). This is the accepted engine range-model residual recorded in
[pass-2026-12-04](fuel/pass-2026-12-04.md) section 3.2 and [gate-status](fuel/gate-status.md)
section 5. The Class 99 is the residual's reference case, not a separate data error.

## A34 — Signalbox class price was a whole 488-route box and the wrong deflator series

The seven modern signalling centres (`etrms-centre-large`, `etrms-centre-small`,
`mini-signalling-centre`, `retb-cabin`, `seltrac-control-centre`, `signalling-centre` and
`tvm-signalling-tower`) carried `.dat` `cost=635785532`. That value is the whole GBP 2,000,000
Euston power box at 1965 prices for 488 routes, deflated to 1900. The `.dat` field is the price of
one object, and these objects control between 25 and 175 signals. The 6.3 million figure in the
issue is `635785532 / 100`, which is `.dat`/100 and eight times the in-game 1900 price.

The `Signalboxes` sheet in `New/cost-balancing-capital.xlsx` prices the power rows at GBP 4,098 a
route, and the maintenance rows at GBP 28 a controlled post-year. The modern rows omitted the
capacity multiplication. The class price is now `capacity` times the era's rate, with the rate
deflated by the `buildings` series that the engine applies to a building's `cost`
(`building_desc_t::get_price`): GBP 33.708 a controlled lever for the 1909 mechanical rows and
GBP 601.762 a controlled route for the 1965 power and modern rows. The 2026-11-29 values had used
the `infrastructure` series, which understated the 1909 rows by 13.6 per cent and overstated the
1965 rows by 7.2 per cent.

| Object | capacity | class GBP 1900 | `.dat` `cost` |
|---|---:|---:|---:|
| `etrms-centre-large` | 175 | 105,308 | 212,576,487 |
| `etrms-centre-small` | 25 | 15,044 | 30,368,070 |
| `mini-signalling-centre` | 40 | 24,070 | 48,588,104 |
| `retb-cabin` | 45 | 27,079 | 54,662,121 |
| `seltrac-control-centre` | 80 | 48,141 | 97,178,226 |
| `signalling-centre` | 75 | 45,132 | 91,104,209 |
| `tvm-signalling-tower` | 65 | 39,115 | 78,958,192 |

The in-game 1900 price of `signalling-centre` falls from 794,731.92 SC (GBP 314,961 real 1900) to
113,880.26 SC (GBP 45,132 real 1900); at the 1989 `buildings` index 7,160 the fall is from
56,902,805 SC to 8,153,827 SC. The target rows are
[cost-balancing/signalbox-capacity-series-targets-2026-12-06](cost-balancing/signalbox-capacity-series-targets-2026-12-06.csv).
The root cause is fixed at both sources: `measured_infra.py` `signalbox_rate` multiplies the modern
branch by `capacity` and deflates every signalbox row with the `buildings` series, and the
workbook's `Class price (GBP)` cells carry the corrected values. All 21 signalbox objects in 18
files are corrected. The capacity normalisation is linear in controlled posts; A42 records the
fixed-share limitation and the applied values are a lower bound. The cross-check against stations,
depots and signals is in
[cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md).

## A35 — Lineside roadsign capital was 100 times the GBP target

Game issue 715 reported a colour-light signal at about GBP 1,000,000 in 1995 money and an
automatic semaphore at 24,929.97 Simucredits in 1910. The semaphore object carried
`cost=191769`. `roadsign_writer_t::write_obj` stores `cost x 100` in Simucents, so the engine
price is `.dat x 100 x 0.125 x index / 100` Simucents. At the 1910 index of 104 that is
24,929.97 Simucredits, which is the reported figure: the engine applied the data as written.

The 1,917.69 in the issue is `cost / 100`, the whole-credit `.dat` value at the 1900 index of
100; it is a reading of the file, not an engine price. The reporter's expected 1,994.39 is
1,917.69 raised by the 1910 index, so the engine price was 12.5 times the expectation, and the
real GBP value was 100 times the GBP 95 class target.

The correction re-encoded all 210 roadsign `cost` and `signal_upgrade_cost` values at 20.186
`.dat` per GBP 1900. After the correction the automatic semaphore stores `cost=1918` and prices
at 249.34 Simucredits in 1910; the colour-light stores `cost=1918` and prices at 239.75
Simucredits, GBP 95.02 real, at 1900. The engine price chain, the applied values, the conversion
code and the gates are in
[cost-balancing/roadsign-capital-unit-error-2026-12-06](cost-balancing/roadsign-capital-unit-error-2026-12-06.md).

The earlier report of a signal post above GBP 1m in game is the same defect. The early
colour-light carried `cost=242234` before the correction and now carries `cost=2422`, which is
302.75 Simucredits at 1900 and 28,019.51 at the 2026 index of 9,255.

`signal_upgrade_cost` shares the `.dat` credit unit and was re-encoded with `cost`. The pakset
sets it equal to `cost` for every roadsign, a convention with no measurement; the field quantity
and the replacing evidence are in
[cost-balancing/research-signal-lineside-prices](cost-balancing/research-signal-lineside-prices.md)
"Terms and field quantities".

## A36-A37 — The signalbox sheet's remaining capacity inconsistencies

The seven modern signalboxes are corrected, and the sheet now has two capital rates: GBP 29.17 a
controlled lever for the mechanical rows and GBP 645.354 a controlled route for the power and
modern rows. Two classifications remain open.

**A36.** `signalbox_rate` chooses the rate from the object's `.dat` base name. The names
`westinghouse-early-signalbox-large`, `westinghouse-early-signalbox-small` and
`westinghouse-lms-box` describe power boxes but contain no `power` token, so they take the
mechanical lever rate; `underground-signal-cabin-tcb` is the 1905 track-circuit-block cabin and
also takes the mechanical rate. The basis string for these four rows says "1909 mechanical
installation at GBP 28-30 a lever", which misstates their technology. A measured pre-1951
power-box capital figure would replace the fallback; until then the rows carry the mechanical
rate as a stated fallback.

**A37.** The mechanical maintenance class value is GBP 6 a year for every mechanical box. That is
the measured Spetisbury 9-lever whole-box apparatus figure, not a per-lever rate, while the
mechanical capital is per lever. A per-lever rate of GBP 0.70 a lever-year would give GBP 2.80 for
a 4-lever box and GBP 19.60 for a 28-lever box. The measured evidence is one box, so the flat
figure remains the recorded value; a second measured box or a per-lever apparatus figure is the
replacing evidence.

## A38 — The other building classes use the infrastructure deflator (closed 2026-12-06)

`measured_infra.to1900()` defaults to the `infrastructure` series. The function now accepts a
`series` argument, and every building-class caller passes `buildings`: `signalbox_rate` (A34),
`station_rate` and the depot family. The station and depot objects are buildings whose `.dat`
`cost` the engine indexes with `buildings` (`building_desc_t::get_price`).

The affected station rows were those whose source year is not 1900: the bus stop (2010), the
modern and 1910 shelters, the bus terminals (2001), the twelve truck stops (2014) and the two
control towers (2005), 23 rows in all. Their correction factor was:

| Source year | `infrastructure` index | `buildings` index | Current / correct |
|---|---:|---:|---:|
| 2001 | 4,702 | 9,859 | 2.10 |
| 2005 | 5,118 | 12,157 | 2.37 |
| 2010 | 5,897 | 13,069 | 2.22 |
| 2014 | 6,364 | 14,573 | 2.29 |
| 1910 | 104 | 92 | 0.88 |

Every station and depot object has a 1x1 footprint, checked in the `.dat` files, so the
per-object class value is also the per-tile `.dat` value; the per-tile division feared in the
first draft is not needed for this pakset. The depot family values are nominal source totals
deflated at the source year with `buildings`: Barrow Hill 1870, Monument Road 1955, Coventry 1954,
Hyde Road 1915, the 1892 horse midpoint and the 1832 patent slip. The applied values and the
cross-check are in
[cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md).

The boundary is the set of callers: `signalbox_rate`, `station_rate` and the depot family are
building objects; `roadsign_rate` correctly uses `infrastructure`; ways, bridges, tunnels, piers
and way objects are length-based infrastructure. The maglev, narrow-gauge, electric, steam-wagon
and horse-tram depot rows remain stated proxies, and the slip and stable nominals remain
ambiguous; both groups are recorded in the pass document.

## A39 — The standard and modern station rates used the wrong index year

The standard rate was `GBP 26.625 x 100/180 = 14.8` and the modern rate
`GBP 110 x 100/429 = 25.6`. The source years are 1932 (Southend East) and 1954 (Grays), so the
correct indices are 162 and 547: `GBP 16.4352` and `GBP 20.1097` a place. The 11 standard and
modern station buildings now use the corrected rates; the place divisors (640 and 300) are
recorded in the pass document as conditional.

## A40 — The goods and mail extensions used a passenger-place rate

Eight `type=extension` buildings carry a goods or mail capacity, but were priced at the passenger
rate: GBP 3,700 for a goods bunker and GBP 24,320 for a modern post office. The report 59
floor-area method gives GBP 225-1,800 and maintenance of 1.5-5 per cent of capital. The eight
values are `ESTIMATE`; the floor areas are inferred from function.

## A41 — Lineside maintenance had drifted from the applied capital

Marker boards carried the semaphore rate (GBP 5 a year on a GBP 2 board), beacons carried the
colour-light rate (GBP 15 a year on a GBP 20 beacon), and signs carried GBP 0.03 a year against a
stated GBP 3. The 210 signal and roadsign rows now use the measured signal rates where the object
has a lamp (GBP 5 semaphore, GBP 15 incandescent, GBP 1.10 LED), the LED rate as the upper bound
for a passive balise (GBP 1.10), and 1.5 per cent of capital for an unpowered board, sign or gate.

## A42 — The modern signalbox fixed share (closed 2026-12-06)

The power and modern signalboxes now take `cost = GBP 5,824.57 + GBP 589.879 x capacity` at 1900,
where `capacity` is the controlled-post count. The fixed term is the minimum building: 375 m2 at
the Basingstoke 2013 rate of GBP 2,205.88 a square metre, deflated with the `buildings` index
14,202 to GBP 15.5322 a square metre at 1900. The marginal rate is the Euston total (GBP 2,000,000
at 1965, GBP 293,685.76 at 1900 with the `buildings` index 681) less the fixed term, divided by
488 routes. The 488-route total is preserved exactly.

The earlier sensitivity table treated the *whole* Euston total's fixed share as a constant and
applied it to every box. That was wrong: it would give a 25-post box the whole 488-route building
and telephone exchange. The fixed term is the small-centre building; the rest of the Euston
building is area that grows with the box and stays in the marginal rate. At 25 per cent of the
Euston total the fixed amount would be GBP 73,421, 31.6 times the ROC per-box share of GBP 2,323.62
at 1900; the applied fixed term is GBP 5,824.57, 2.5 times that share.

The eleven mechanical rows are unchanged. The 1909 whole installation at GBP 28-30 a lever and the
GBP 300 small box with signals and instruments leave the building share inside the measured band,
so a separate term would double-count it. The mechanical building is recorded as an open residual.

The applied values, the nominal-at-introduction cross-check and the gates are in
[cost-balancing/signalbox-fixed-variable-2026-12-06](cost-balancing/signalbox-fixed-variable-2026-12-06.md).
The fixed building area and the telephone-exchange split are the residuals: a measured small-centre
price or exchange cost would replace the inference.

## A46 — Recurring costs derived as a share of capital (closed 2026-12-07)

**Class**: field-quantity error, pakset-wide. **Scope**: recurring `maintenance`,
`fixed_maintenance` and `fixed_cost` fields across ways, buildings, depots, stations, tunnels,
piers, grid transformers, headquarters, horse-drawn carts/wagons/trailers, aircraft and water
vessels ([maintenance-not-a-share-of-capital](maintenance-not-a-share-of-capital.md)).

**Resolution**: every affected class has been re-derived on its own physical driver (route-km-year,
square-metre-year, aircraft Direct Maintenance Cost, gross-tonnage or all-up-weight vessel curve,
or per-vehicle-year upkeep) in
[cost-balancing/ways-tunnels-depots-rebalance-2026-12-07](cost-balancing/ways-tunnels-depots-rebalance-2026-12-07.md),
[cost-balancing/infrastructure-stations-depot-staff-rebalance-2026-12-07](cost-balancing/infrastructure-stations-depot-staff-rebalance-2026-12-07.md)
and [cost-balancing/anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md).
`New/ai/cost-balancing/audit_capital_proportional.py` scans all three recurring fields across live
`.dat` files and exits 0 with 387 explained coincidences (`282 measured-absolute`,
`105 driver-rate`) and 0 unexplained rows.

## A47 — Road vehicle same-chassis variant splits (closed 2026-12-07)

**Class**: payload-unit and variant-classification mismatch. **Scope**: 85 files (193 sections) in
`New/bus/`.

**Resolution**: applied 1,070 validated target rows in
[cost-balancing/road-vehicle-consistency-targets-2026-12-07.csv](cost-balancing/road-vehicle-consistency-targets-2026-12-07.csv)
(described in [cost-balancing/anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md)):

- 17 steam-wagon lorry files (101 sections) and 14 rigid petrol/diesel lorry files (80 sections)
  unified to each chassis's true-tonne `Bulk` (`Kohle`, 1,000 kg/unit) capital, upkeep and
  overhaul profile; `New/bus/thornycroft-steam-van.dat` unified to its 1.0-ton steam-van profile.
- 17 light petrol/diesel van files (51 sections) unified across `Piece`, `Cool` and `Post` to each
  van's calibrated 25,000 km light-van profile.
- 5 articulated mail tractors (`large-artics.dat`, `standard-artics.dat`) unified to their
  matching base articulated tractor units.
- `CartCool`, `WagonPiece`, `WagonCool`, all six `EagleTrailer*` sections, all 14 Thornycroft
  articulated semi-trailers and `ScammellMechHorseTrailerPiece` (`max_running_cost=10`, closing
  the `A18` reconciliation note) unified to their physical-chassis profiles.
- 24 1-door/2-door bus pairs, `leyland-national.dat` (`Leyland_National_11(LC)` and its 2-door
  sibling), and `leyland-national-2-standee.dat` unified to their 1-door full-seat chassis
  profiles; articulated buses `MercedesCitaroG` (49 combined seats) and `WrightStreetcar`
  (42 combined seats) rebased on the leading section with rear-section overhauls zeroed.
- **Specialist road bodies (140 sections across 63 files, 644 rows in
  [cost-balancing/special-road-bodies-targets-2026-12-07.csv](cost-balancing/special-road-bodies-targets-2026-12-07.csv))**:
  differentiated refrigerated/insulated (`Cool`, 60 sections), road tankers (`Tanker`/`Fluid`/`Oil`,
  31 sections), livestock carriers (`Livestock`, 38 sections) and car transporters (`Cars`, 11
  sections) above each chassis's general-freight base using primary UK body differentials and
  physical-driver upkeep add-ons from
  [cost-balancing/research-special-bodies-reefer-tanker-2026-12-07](cost-balancing/research-special-bodies-reefer-tanker-2026-12-07.md)
  and [cost-balancing/research-special-bodies-livestock-carcarrier-2026-12-07](cost-balancing/research-special-bodies-livestock-carcarrier-2026-12-07.md);
  extended `body_type()` in `New/ai/cost-balancing/vehicle_families.py` to all road vehicles so
  each specialist body forms its own distinct asset family. Transport Refrigeration Unit
  donkey-engine diesel and pre-1950 ice remain excluded from maintenance fields per the
  single-source rule.

## A6 — Cross-sector calibration

Rail, water, road, air, steam and tram values are derived by different methods and have not been
cross-checked on a common work unit. The next check is a sample audit: freight per gross tonne-km,
passenger service per seat-km, and vehicle consumption per vehicle-km, for comparable services in
each sector. Differences must be explained by physics, prices or service, not by the calibration
convention. Do not harmonise the methods by copying one sector's factor into another.

## A7 — Fuel price bases

The fuel price series are a separate layer from the consumption figures. Marine bunker fuel has
no series and ships buy road diesel; hydrogen is unpriced; coal, electricity, diesel and jet have
different bases. The next check is a price-basis table: fuel, user, series, year, unit and
conversion. A proxy price is allowed only with a stated conversion.

## A8, A9 and A10 — Sub-issues of the rail and battery calibration

A8 is the choice of the diesel correction; A9 is the diesel-electric transmission estimate; A10
is the battery chain. They are part of the same root as A1/A3 and should be resolved in the same
class audit, not as separate patches. Record the sensitivity of each result to the estimate.

The 2026-12-03 audit bears on A8: the Class 66's total charge is 0.99 of its measured intermodal
rate, so the 0.85 factor reproduces its fitted flow once the full-power branch is counted. The
9 per cent gap to the inverse mean is not by itself grounds for a change.

## Starting order

1. A12, the tram duty: a proved local error with an unambiguous service and a measured anchor.
2. A1, the rail class refit: build the class table with consumption, stop spacing and gross mass,
   then refit `fuel_per_km` from the formula in the A1 section.
3. A1 for the other sectors: scope road, water and steam with the same `d10` measure, then refit.
   Air needs no change to its basis.
4. A11: decide the compressed formation convention.
5. A3, A8, A9 and A10: re-derive on the new class figures.
6. A6 and A7: the cross-sector work unit and the price basis.

## Open questions

- What tolerance defines a pass for each field? The answer belongs in the acceptance tests of
  [consistency-equilibrium](consistency-equilibrium.md).
- Which parts of the connected-value graph can be automated? The rail fuel check now is:
  [fuel/rail_audit.py](fuel/rail_audit.py).
- Which values are direct measurements today, and which are derived? The answer is the register
  that this document is the first part of.
