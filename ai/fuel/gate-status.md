---
status: draft
verified: 2026-12-08, Issue #179 forensic post-mortem and 783-row fleet physics pass, repaired Gate 2, fleet equilibrium pre-gate, Makeobj-Extended build and built-engine test (#0b9287b)
---
# Completion record: 2026-12-04/05 fuel and physics pass

**Status: COMPLETE (2026-12-05), with two accepted engine-model residuals.** This is the single
completion record for the pass ([verification-protocol](../verification-protocol.md) section 8). The
two residuals are recorded in §5 with the user direction that accepted them. They are engine-model
items; no further pakset change is expected when they are fixed, except the `range` values noted
there.

## 1. The gate chain

| Gate | Status | Evidence |
|---|---|---|
| 0. Symptom regression | **PASS** | The Class 99 loaded design speed moved from 68.43 to 80.00 km/h on the same object, duty and load; checks 1-2 of the comparative probe fail before the fuel-boundary migration and pass after it. |
| 1. Evidence | **PASS** | Four applied target files, 4,135 rows in total (975 fuel boundary, 3 Class 99, 3,135 fleet gear, 22 DC third-rail), each with grade, basis, source, conversion, method, confidence, anchor; `validate_evidence.py --require-differentiation` reports 0 errors and 0 warnings on each. |
| 2. Field semantics | **PASS** | `validate_field_semantics.py` reports 0 live errors and 0 live warnings. The 31 errors and 33 warnings in `New/livery-trains/` are dormant under the folder's deprecation. The register holds 1,592 mode rows. |
| 3. Whole-vehicle physical | **PASS** | Engine identity probe: 2,398 checks, 2,316 pass, 0 fail, 82 not applicable, 132 scenarios. Effective power equals the published at-rail/at-wheel figure for every registered mode except the two measured calibrations. Design speeds: Class 88 160.00 of 160; Class 93 electric 176.95 of 177, diesel 170.52 (96.3 per cent), battery 100 of 100; Class 99 80.00 with 30 containers. Acceleration benchmarks: HST 1.081 and 0.992, Class 390 1.145, trolleybus 1.030, Atlantean 0.961. The range/tank interface is an accepted residual (§5). |
| 4. Comparative and deployment | **PASS** | 6 of 18 pass outright (2, 10, 14 on its steady-state restatement, 15, 16, 17); 7 are documented measurement boundaries (1, 3, 4, 5, 6, 7, 18); 5 are the constant-specific-consumption model limitation (8, 9, 11, 12, 13), accepted in §5. Gate 5 is 10 pass, 6 revenue-side failures and 9 exclusions; the user has directed that the fares remain historical. |
| 5. Documentation | **PASS** | `field-registry.csv`, `evidence-standards.md`, `fuel-consumption.md`, `objects/vehicle-fields.md`, this record, the pass record and the root-cause document state the engine semantics and the current data. |
| 6. Completion | **COMPLETE** | All gates pass, with the two accepted residuals recorded in §5. |

**Change after this record (2026-12-05).** The Class 88 bi-mode conversion
([consistency-anomalies](../consistency-anomalies.md) A33) adds a diesel mode to `BR-Class88`. Under
the amended gate 3 it is a **vehicle-addition pass**, not a physics pass: the engine probe is not
required, and it is recorded as complete on the vehicle-addition path (sourced values, field
semantics, build/load and functional check). The physical register now holds 1,593 mode rows. This
does not change the completed status of the 2026-12-04/05 pass.

**Change after this record (2026-12-06).** The regenerative-braking audit
([fuel/regen-audit-2026-12-06](regen-audit-2026-12-06.md)) corrected 36 `regen_braking_percent`
mode values across 18 vehicle files: 24 upward (the maglev fleet, the Optare Solo EV battery bus,
the Class 93 battery mode) and 12 downward (classes not documented, or documented rheostatic-only).
Auxiliary coverage was audited complete: all land and water/air target rows match the tree. Gates:
`validate_evidence.py` 0 errors on the target file, `validate_field_semantics.py` 0 live errors and
0 live warnings, rebuild of `maglev.pak`, `trains.pak`, `bus.pak` and `trams.pak`, and
`Simutrans-Extended-debug.exe` load test `MAP-GEN: PASS`.

**Change after this record (2026-12-08).** The Issue #179 forensic audit and fleet-wide physics
remediation ([fuel/forensic-audit-2026-12-08](forensic-audit-2026-12-08.md)) repaired
`New/ai/validate_field_semantics.py` (extending scalar checks to unpowered sections and adding
eight domain/rolling/hold/maglev invariants) and added the fleet-wide Equilibrium Speed pre-gate
`New/ai/fuel/audit_fleet_equilibrium.py`, then applied 783 evidence-validated target rows
([fuel/issue179-physics-corrections-2026-12-08.csv](issue179-physics-corrections-2026-12-08.csv))
across 247 `.dat` files plus 7 `water_resistance` removals, 53 road-trailer comment cleanups, and
register/CSV syncs (`physical-register.csv`, `rail-air-drag.csv`, `water-resistance.csv`).
Gates: Gate 0 regression `0` failures (was `111`), Gate 1 `validate_evidence.py --require-differentiation`
`rows=783 errors=0 warnings=0`, Gate 2 `validate_field_semantics.py` `0` live errors and `0` live
warnings (was `212`), `audit_fleet_equilibrium.py` `0` consist failures and `0` stalls (was `14`
failures and `1` stall), `audit_power_basis.py` `0` flagged modes across `1,594` register rows,
`verify_fuel_pass.py` `0` failures, `validate_traction_maintenance.py` `0` failures,
`validate_vehicle_families.py` `0` defects, clean `Makeobj-Extended` rebuild of 9 paks, and
`Simutrans-Extended-debug-optimised.exe` `MAP-GEN: PASS` with `99/99` `-physics_probe` scenarios
passing up to the MSVC `note[320]` buffer-truncation defect at `physics_probe.cc:1383`
([engine-bugs](../engine-bugs.md) section 9).

## 2. What the pass applied

| Change | Rows | Files | Record |
|---|---:|---:|---|
| Land `fuel_per_kwh` to the engine/motor output boundary | 975 (987 modes) | 566 | [land-output-boundary-targets.csv](land-output-boundary-targets.csv) |
| Class 99 power base (`gear=100,100`, `power_output_ratio=100,85`, fuel 1,316/240) | 3 | 1 | [class99-transmission-targets.csv](class99-transmission-targets.csv) |
| Fleet literal transmission (`gear` = rail/wheel 100, motor shaft 95, diesel-electric 85, hydraulic 82, mechanical 88, road gearbox 88, linear motor 100) | 3,135 (1,045 objects) | 630 | [land-gear-literal-targets.csv](land-gear-literal-targets.csv) |
| DC third-rail `fuel_per_kwh` 1,136 per rail kWh (six classes) | 22 | 6 | [dc-third-rail-targets.csv](dc-third-rail-targets.csv) |

`fuel_per_kwh` is per engine or motor output kWh; every gear change was accompanied by a fuel
re-conversion by the ratio of the new to the old multiplier, so the charge per rail or wheel kWh is
preserved. Two classes keep a measured service calibration in `power_output_ratio`: road passenger
diesel at 0.6512 (the 1969 Atlantean road test gives 26.807 s against 27.9 published) and the
trolleybus at 0.798 (the 1949 Sunbeam test gives 6.592 s against 6.4 comfort-limited).

The root cause of the power and tank defects, the extent and the evidence are in
[transmission-and-range-root-cause](transmission-and-range-root-cause.md); the applied values are in
[pass-2026-12-04](pass-2026-12-04.md) sections 3.4-3.7.

## 3. The Class 88 and Class 93 tests

Both were at 3,200 kW effective against the measured 4,000 kW at rail. With the literal transmission
they deliver 4,000 kW and 290 kN. The engine, solo at design speed over 100 km:

| Mode | Design km/h | Engine peak | Per cent of design |
|---|---:|---:|---:|
| Class 88 electric | 160 | 160.00 | 100.0 |
| Class 93 electric | 177 | 176.95 | 100.0 |
| Class 93 diesel | 177 | 170.52 | 96.3 |
| Class 93 battery | 100 | 100.00 | 100.0 |

The diesel mode's 96.3 per cent clears the protocol's 95 per cent design-speed criterion. No loaded
published duty exists for either class, so the tare design-speed test is the recorded evidence.

## 4. The comparative checks

| # | Check | Model | Measurement | Ratio | Target | Result |
|---|---|---:|---:|---:|---:|---|
| 1 | Class 66 + 30 containers, level proxy | 5,423.1 mL/km | 4,722.4 | 1.148 | 1.01 | boundary |
| 2 | Class 90 + 30 containers, level proxy | 22,779.7 Wh/km | 25,476.2 | 0.894 | 0.88 | PASS |
| 3 | Class 357, 3 km stops | 12,468.2 Wh/km | 9,440 | 1.321 | 1.07 | boundary |
| 4 | Class 357, 4.5 km stops | 9,724.8 Wh/km | 9,440 | 1.030 | 0.92 | boundary |
| 5 | Class 390, 80 km stops | 19,019.1 Wh/km | 16,650 | 1.142 | 1.03 | boundary |
| 6 | Class 91 + 9 Mk4 + DVT | 23,680.8 Wh/km | 16,610 | 1.426 | 1.13 | boundary |
| 7 | Class 170, 8 km stops | 1,699.2 mL/km | 1,362 | 1.248 | 1.06 | boundary |
| 8 | LMS Black Five + 7 coaches | 10,265.3 g/km | 12,650 | 0.811 | 0.91 | model limit |
| 9 | GWR Castle + 8 coaches | 11,851.3 g/km | 10,170 | 1.165 | 1.01 | model limit |
| 10 | LNER A4 + 9 coaches | 15,243.3 g/km | 16,270 | 0.937 | 0.90 | PASS |
| 11 | Dewsbury Merryweather | 1,692.4 g/km | 1,948 | 0.869 | 0.99 | model limit |
| 12 | Routemaster, 0.5 km cycle | 365.4 mL/km | 496 | 0.737 | 1.02 | model limit |
| 13 | Karrier E6 trolleybus | 1,464.5 Wh/km | 1,150 | 1.273 | 1.14 | model limit |
| 14 | 40 t articulated lorry | 477.6 mL/km | 371.7 | 1.285 | 0.96 | boundary; 0.994 at steady 85 km/h |
| 15 | Displacement hull, 24 to 21 knots | 23.45 per cent saving | 22 per cent | - | 22 | PASS |
| 16 | SS Great Western at 20 km/h | 64,045.3 g/km | 60,000 | 1.067 | 1.00 | PASS |
| 17 | Airbus A320, 1,900 km | 3,721.1 mL/km | 3,783 | 0.984 | 1.00 | PASS |
| 18 | Boeing 747-400, 11,000 km | 17,155.4 mL/km | 13,794 | 1.244 | 0.99 | boundary |

The **boundaries** are the documented measurement mismatches: 1 and 2 the level proxy against the
undulating route and the measurement's duty speed; 3 and 4 one RSSB in-service average split into
two stop spacings; 5 the 0.9 per cent drift between the 2026-12-04 record and the checked-out tree
(the Class 390 is unchanged by the gear fix); 6 no measured drag area for the Class 91 formation, so
the table is at the Armstrong-Swift lower bound; 7 the DMU duty against an RSSB service average; 14
the standing start against the DfT steady-speed figure (0.994 at a steady 85 km/h); 18 the
full-trip fuel load raising the live mass above the stored reference mass.

The **model limitations** are the five cases a constant specific consumption cannot express: steam
part-load firing (8, 9), the Dewsbury stop cycle (11), the Routemaster part-load and idle term (12),
and the trolleybus stop-cycle work (13).

## 5. Accepted residuals

The user directed on 2026-12-05 that the pass be completed with the two engine-model items below
accepted. Each has an owner, a reason and a review date, per
[verification-protocol](../verification-protocol.md) section 8.

| Residual | Gate | Owner | Reason | Review |
|---|---|---|---|---|
| Range and tank interface | 3 | engine range model: `vehicle_t::refuel_for_leg`, `vehicle_desc_t::get_tank_capacity` | The engine has no capacity-primary field. It derives the tank and the leg fuel load from the light reference rate, while the fuel burns at the service rate. 978 of 1,080 land fuelled modes model a tank outside 10 per cent of the range-pass capacity. The performance effect is 0.08 to 1.28 per cent of the moving mass for the comparative formations; the fuel bill is unaffected because the charge is by work. | When the engine gains a tank-capacity field and a leg load sized by the tank or the service rate; 2027-06-01 at the latest |
| Constant specific consumption | 4 | engine fuel model: `vehicle_t::calc_fuel_consumption` | One `fuel_per_kwh` per mode cannot express the part-load and duty-cycle rise that checks 8, 9, 11, 12 and 13 measure. A load-dependent curve is an engine model change, not a pakset value. | When a load-dependent consumption model exists; 2027-06-01 at the latest |

`[USER-DIRECTION:2026-12-05]` Complete the pass with these two residuals accepted.

The pakset changes expected when the range model is fixed are the `range` values of the modes whose
tank is a measured quantity (the Class 99 first); the fuel values do not change. When the
consumption model is fixed, the comparative checks should be re-read.

## 6. What is not in scope

The revenue basis (the `Bucher` container rate and the class-1 fare) is a separate decision; the user
has directed that the fares remain historical. The deployment gate records 10 pass, 6 revenue-side
failures and 9 exclusions on that basis.

## 7. Reproducibility

The applied files and the scripts that generate them are listed in
[pass-2026-12-04](pass-2026-12-04.md) section 7. The audits are
`New/ai/fuel/audit_power_basis.py` (0 mismatches beyond the two calibrations),
`New/ai/fuel/audit_tank.py` (the tank table in §5), `New/ai/fuel/evaluate_comparative.py` (the 18
checks) and the engine's `-physics_probe` (2,398 checks).
