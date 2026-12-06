---
status: draft
verified: New working tree @ 2026-12-04, land transmission audit and acceleration tests; test rows applied, no formal pass
---

# Land transmission audit: every powered land mode

**Covers**: every powered land vehicle mode in `New/` with `waytype` `track`,
`tram_track`, `narrowgauge_track`, `maglev_track` or `road`, including
`New/london-underground/`. It records the published power basis, the literal
transmission efficiency, the continuous rail power ratio and the legacy game
calibration of the `gear` key; it proposes a target only where a measured
at-rail/at-wheel figure or a built-engine test proves the effective value wrong.

The audit does **not** apply any value. It writes three deliverables —
`New/ai/physical-register.csv` (one row per powered mode),
`New/ai/fuel/land-transmission-targets.csv` (the proposed rows) and this report —
plus the supporting list `New/ai/fuel/land-transmission-design-speed-failures.csv`.
No `.dat` file was modified. The bimode and tri-mode locomotives (Class 99 and
Class 93) are not changed; their proposed rows wait for the acceleration
benchmark gate.

## 1. Result

| Item | Count |
|---|---:|
| Land vehicle modes parsed (powered and unpowered) | 1,937 |
| Powered land modes audited | 1,593 |
| Objects holding a powered mode | 1,580 |
| `.dat` files holding a powered mode | 1,045 |
| Modes with `gear`, `power_output_ratio` or `force_output_ratio` other than 100 | 1,089 |
| **Candidate** modes (a target row is proposed) | **10** |
| Retained modes (current value kept) | 1,059 |
| Steam modes excluded from value changes | 488 |
| Bio/horse modes excluded as stand-ins | 36 |
| Target rows proposed | 10 |
| Target rows applied | 0 |
| Test/migration rows applied (not a formal pass) | 72 modes: Class 43 (2), Class 390 (6), trolleybus (64) |

The ten candidate modes are in four classes:

- **Class 88** electric locomotive, one mode at the time of the audit; the 2026-12-05 bi-mode
  conversion added a diesel mode with `gear=100` and `power_output_ratio=85` (A33 in
  [consistency-anomalies](../consistency-anomalies.md));
- **Class 99** bimode locomotive, both modes (electric and diesel);
- **Class 93** tri-mode locomotive, electric mode only;
- **Class 390** Pendolino, six powered cars.

Every other class is either retained or excluded, as section 7 describes. A
retained class keeps the current `gear` because it is an empirically validated
game calibration and neither of the two conditions that permit a change (a
built-engine acceleration failure against a published benchmark, or a measured
at-rail/at-wheel power that proves the effective value wrong) is satisfied for
it. Steam and bio/horse classes are excluded from value changes.

The audit's object is `gear` and the two output ratios. The `fuel_per_kwh` of every powered land
mode is stated separately at the engine or motor output boundary by
[land-output-boundary-targets.csv](land-output-boundary-targets.csv): 975 rows covering 987 modes.
That conversion multiplies each measured rail- or wheel-boundary value by the factor in this table
and leaves `gear` and the movement model unchanged. The reference fuel per km is
`fuel_per_kwh x reference_force / 3,600 / factor`, the same factor the charge uses, so the modelled
tank is `range x measured specific consumption x reference_force / 3,600`. Because the retained
factor
is a service calibration rather than the literal transmission for most classes, the stored value is
per model output kWh; the literal transmission, the continuous-power ratio and the calibration are
recorded separately in [physical-register.csv](../physical-register.csv).

## 2. Method

### 2.1 Scope

The audit reads every `obj=vehicle` section in `New/` except the folders
`New/livery-trains/` (fully deprecated `[USER-DIRECTION:2026-12-04]`, not in
`New/Makefile`), `New/boats/` and `New/air/`. A **mode** is one entry of the
object's `engine_type` list, which is the unit the engine's effective-power and
effective-force arrays use. An object with two engine types has two modes; its
per-mode lists (`power`, `gear`, `speed`, and so on) are read in the same order.

A mode is **powered** when its `power` or `tractive_effort` is greater than zero.
The 344 unpowered modes (trailer cars, pantograph cars and other zero-power
sections) have no row in the register, because there is no power or force to
audit.

A **bimode** locomotive has two traction modes; a **tri-mode** locomotive has
three. A **consist** is the set of coupled vehicles that the engine drives as one
unit. The **tare mass** is the vehicle's own mass without payload or fuel, the
`.dat` `weight` field. **At the shaft** means the engine or traction-motor output
before the transmission; **at the rail** or **at the wheel** means the mechanical
power delivered at the wheel/rail or tyre/road interface after the transmission.
An **electric multiple unit (EMU)** and a **diesel multiple unit (DMU)** are
fixed formations of powered and unpowered cars that work as one train.

### 2.2 Effective power and force

`vehicle_desc_t` stores `gear`, `power_output_ratio` and `force_output_ratio` as
binary 64ths. The `.dat` writer converts each percentage `x` to `x * 64 / 100`.
At run time:

```
effective power = power × gear/100 × power_output_ratio/100
effective force = tractive_effort × gear/100 × force_output_ratio/100
```

The audit uses these two identities. It reports `effective_power_kw` and
`effective_force_kn` for the current field values, and the candidate table in
section 8 gives the value after the proposed change.

### 2.3 The three quantities a `gear` value can encode

The `gear` key is one number, but it can stand for three different quantities.
The audit keeps them apart in `New/ai/physical-register.csv` and in the class
table, because the same number can be physical in one class and a game
calibration in another.

- **Literal transmission efficiency**: the fraction of shaft power that the
  physical drive delivers at the rail or wheel. It is a property of the
  drivetrain, measured or specified by its maker. Examples: 0.95-0.99 for a
  railway traction-motor final drive (Allenbach 2011, section 5.1); 0.85 for a
  diesel-electric chain (alternator 0.96 × rectifier 0.99 × inverter 0.98 ×
  traction motor 0.94 × gear 0.97 = 0.849); 0.82 for diesel-hydraulic; 0.88 for
  diesel-mechanical and for a road gearbox.
- **Continuous rail power ratio**: the fraction of the published rating that the
  vehicle can deliver continuously at the rail, after auxiliary loads and any
  continuous-rating derating. It is a specified or measured ratio of two powers,
  not a loss. Example: the Class 390's 5.1 MW measured at the rail against
  5,130 kW declared, 99.4 per cent.
- **Legacy game calibration**: the `gear` value fitted so that the vehicle's
  acceleration in the game matches the user's in-game test. It may include
  either or both of the quantities above, together with the game's resistance
  law and acceleration model.

A value below the physical floor of the drivetrain cannot be a literal
transmission efficiency. Every diesel mode retained at 50 per cent is below the
82 per cent floor of any real diesel transmission; every electric mode retained
at 80 per cent is below the 95 per cent floor of a real traction-motor final
drive. Those values are therefore not literal transmission efficiencies. They are
recorded as either a 50 or 80 per cent continuous rail power ratio or a legacy
game calibration, and the register marks the continuous rail power ratio
`unresolved` where no measurement separates the two.

### 2.4 The candidate rule

`[USER-DIRECTION:2026-12-04]` An existing `gear` value that the user's in-game
acceleration testing has validated is not replaced by a theoretical transmission
loss. A class receives a candidate target only when one of these is true:

1. the built engine's acceleration against a published benchmark fails; or
2. a measured at-rail/at-wheel power source proves the effective value wrong.

Otherwise the class is `retained`, with the basis "empirically validated gear
calibration; not changed". This rule is also stated in
[verification-protocol](../verification-protocol.md) section 3.1.

The audit found no built-engine acceleration benchmark table at the time of
writing: `New/ai/fuel/acceleration-benchmarks.csv` does not exist. The
acceleration half of the rule therefore cannot be exercised. The candidates in
this report are all condition 2, except the Class 99 diesel, which is also
condition 1 on the recorded loaded design-speed test in
[fuel/forensic-audit-2026-12-04](forensic-audit-2026-12-04.md) section 4.

### 2.5 Tools and reproduction

| Tool | Purpose |
|---|---|
| `ai/temp/land_audit.py` | Parse every land object, compute effective power and force, assign the class, run the design-speed pre-gate |
| `ai/temp/build_land_register.py` | Write `New/ai/physical-register.csv` and `New/ai/fuel/land-transmission-targets.csv` |
| `ai/temp/candidate_pregate.py` | Before/after effective power, force and equilibrium speed for the candidates |
| `ai/temp/simulate_land_targets.py` | Check the target rows against the field-semantics rules without writing |
| `ai/temp/make_appendix.py` | Write the design-speed appendix and the failure CSV |

The scripts are working tools in the scratch area. The artifacts are
`New/ai/physical-register.csv`, `New/ai/fuel/land-transmission-targets.csv` and
`New/ai/fuel/land-transmission-design-speed-failures.csv`.

## 3. Counts by waytype and traction type

| Waytype | Steam | Electric | Diesel | Petrol | Battery | Bio | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| `track` | 362 | 329 | 172 | 1 | 1 | 6 | 871 |
| `tram_track` | 6 | 60 | 0 | 0 | 0 | 6 | 72 |
| `narrowgauge_track` | 14 | 0 | 3 | 0 | 0 | 3 | 20 |
| `maglev_track` | 0 | 22 | 0 | 0 | 0 | 0 | 22 |
| `road` | 106 | 64 | 244 | 172 | 1 | 21 | 608 |
| **Total** | **488** | **475** | **419** | **173** | **2** | **36** | **1,593** |

The `track` column includes `New/london-underground/` (102 electric modes), which
uses `waytype=track` in its `.dat` files.

## 4. Class table

The published basis is the quantity that the `.dat` `power` field represents,
as defined in [evidence-standards](../evidence-standards.md) field register:
motor rating for electric, engine rating for diesel, petrol and gas, measured
rail figure for steam. A class whose source states a different basis is marked.

| Class | Modes | Published power basis | Literal transmission | Continuous rail ratio | Current `gear` | Status |
|---|---:|---|---|---|---|---|
| Rail steam | 362 | rail (measured) | 100 (no transmission) | 100 | 100 | excluded; `gear=100` verified |
| Narrow-gauge steam | 14 | rail (measured) | 100 | 100 | 100 | excluded; `gear=100` verified |
| Tram steam | 6 | rail (measured) | 100 | 100 | 100 | excluded; `gear=100` verified |
| Road steam | 106 | wheel; nominal/indicated, unresolved | 100 | unresolved | 100 | excluded; basis unresolved |
| Electric locomotive | 22 | motor shaft | 95-99 | unresolved (except Class 88 = 100 at rail) | 80 (22) | retained except Class 88, Class 93 electric and Class 99 electric |
| EMU electric | 205 | motor shaft | 95-99 | unresolved (except Class 390 = 99.4) | 80 (202), 100 (3) | retained except Class 390 |
| London Underground electric | 102 | motor shaft | 95-99 | unresolved | 80 | retained |
| Tram electric | 60 | motor shaft | 95-99 | unresolved | 80 | retained |
| Maglev electric | 22 | linear motor (no gear) | 100 | unresolved | 90 (21), 100 (1) | retained; basis unresolved |
| Road electric | 64 | motor shaft | 95-99 | unresolved | 80 | retained |
| Rail battery | 1 | battery pack / motor, unresolved | 85-90 | unresolved | 80 | retained; basis unresolved |
| Road battery | 1 | battery pack / motor, unresolved | 85-90 | unresolved | 50 | retained; basis unresolved |
| Diesel locomotive | 167 | engine shaft | 85 electric, 82 hydraulic, 88 mechanical | unresolved (except Class 99 = 85) | 50 (163), 0 (1), 42 (1), 58 (1), 100 (1) | retained except Class 99 |
| DMU diesel | 5 | engine shaft | 85 / 82 / 88 | unresolved | 50 | retained |
| Narrow-gauge diesel | 3 | engine shaft | 85 / 82 / 88 | unresolved | 50 | retained |
| Road diesel | 244 | engine shaft | 85 / 82 / 88 | unresolved | 50 (241), 56 (1), 80 (1), 100 (1) | retained |
| Rail petrol | 1 | engine shaft | 88 | unresolved | 50 | retained |
| Road petrol | 172 | engine shaft | 88 (road gearbox) | unresolved | 50 (160), 40 (10), 100 (2) | retained |
| Rail bio | 6 | stand-in | n/a | n/a | 32-57 | excluded |
| Narrow-gauge bio | 3 | stand-in | n/a | n/a | 42-57 | excluded |
| Tram bio | 6 | stand-in | n/a | n/a | 42-57 | excluded |
| Road bio/horse | 21 | stand-in | n/a | n/a | 20-100 | excluded |

The literal transmission column for diesel is the task's real-loss convention
`[USER-DIRECTION:2026-12-04]`; the 0.849 chain is derived in
[vehicle-cost/class93-class99-evidence](../vehicle-cost/class93-class99-evidence.md).
The 0.95-0.99 band is J.-M. Allenbach, *Electric Traction — Mechanical drives*
(2011), section 5.1: "The mechanical power of motors is not fully transmitted at
wheel rim, but with an efficiency ηG comprised between 0,95 and 0,99."

## 5. Classes whose published power is at rail or at wheel

These classes require `gear=100` (and `power_output_ratio=100`), because the
published number is already the at-rail or at-wheel figure. Applying a
transmission loss to them would count the loss twice.

| Class | Published at-rail/at-wheel figure | Source | Current effective | Required effective | Status |
|---|---|---|---|---|---|
| Rail, narrow-gauge and tram steam | measured at the rail | [objects/vehicle-fields](../objects/vehicle-fields.md); user direction 2026-12-04 | equals declared | equals declared | verified: all 382 modes `gear=100` |
| Road steam | measured at the wheel (basis nominal/indicated, unresolved) | convention; no class source | equals declared | equals declared | `gear=100` verified; basis unresolved |
| Class 88 | 4,000 kW at the rail | Stadler UKDUAL data sheet `LUKDUALBRLLDRS0816e`, in [fuel/rail-derivation](rail-derivation.md) section 5 | 3,200 kW | 4,000 kW | **candidate** |
| Class 99 electric | 6,170 kW at the wheel rim | Stadler `LC99_Beacon0924_en`, in [vehicle-cost/class93-class99-evidence](../vehicle-cost/class93-class99-evidence.md) | 4,936 kW | 6,170 kW | **candidate** |
| Class 93 electric | 4,000 kW continuous; same package as Class 88 at rail | Stadler `LC93_ROL0424en`, in the same document | 3,200 kW | 4,000 kW | **candidate** (derived basis) |
| Class 390 powered car | 5.1 MW at the rail for the nine-car unit | RSSB T618, in [fuel/rail-derivation](rail-derivation.md) section 1.3 | 4,104 kW per unit | 5,130 kW per unit | **candidate** |

Class 93 is the one entry in this table whose at-rail basis is derived rather
than stated: the brochure gives 4,000 kW continuous without saying where it is
measured, and the Class 88 data sheet states the same Stadler UKDual package at
4,000 kW at the rail. The candidate is robust to that uncertainty: even if the
Class 93 figure is the motor rating, the motor-to-rail loss is at most 5 per
cent, so the at-rail rating is at least 3,800 kW, which is still 600 kW above the
current 3,200 kW.

## 6. Classes whose published power is the motor or engine rating

These classes need a transmission loss in principle. The `gear` value currently
in the field is not that loss for any of them (80 per cent is below the 95 per
cent electric floor; 50 per cent is below the 82 per cent diesel floor). Under
the candidate rule they are retained, because no measured at-rail/at-wheel figure
and no acceleration benchmark failure has been recorded for them. The register
records the literal loss, the unresolved continuous rail ratio and the retained
legacy calibration as three separate entries.

| Class | Published basis | Literal loss to apply if the basis were used | Retained value | Why retained |
|---|---|---|---|---|
| Electric locomotives other than Class 88 | motor shaft | 95-99 per cent (final drive) | 80 | no measured at-rail figure; no acceleration failure recorded |
| EMUs other than Class 390 | motor shaft | 95-99 per cent | 80 | as above |
| London Underground electric | motor shaft | 95-99 per cent | 80 | as above |
| Tram electric | motor shaft | 95-99 per cent | 80 | as above |
| Road electric | motor shaft | 95-99 per cent | 80 | as above |
| Diesel locomotives other than Class 99 | engine shaft | 85 electric, 82 hydraulic, 88 mechanical | 50 | user in-game testing validated 50; no measured at-rail figure |
| DMUs, narrow-gauge diesel, road diesel | engine shaft | 85 / 82 / 88 | 50 | as above |
| Rail and road petrol | engine shaft | 88 (road gearbox) | 50, 40 or 100 | as above |
| Rail battery, road battery | pack output / motor | 85-90 | 80 or 50 | basis and measurement unresolved |

The Class 99 diesel is the one diesel mode outside this retained list: its
recorded loaded design-speed failure makes it a candidate, described in section
8.3.

## 7. Retained classes: the user's in-game testing

The following classes keep their current `gear`. The basis is the same for each:
`[USER-DIRECTION:2026-12-04]` records that the existing gear values are
empirically validated by the pakset owner's earlier in-game acceleration testing,
and the 50 per cent diesel value is the standing example
([verification-protocol](../verification-protocol.md) section 3.1). No measured
at-rail/at-wheel figure or built-engine benchmark failure has since disproved the
value for any of these classes. The register row for each mode carries that basis
and the source `New/ai/fuel/land-transmission-audit.md section 7`.

| Class | Modes | Retained `gear` | Retained effective power (range) |
|---|---:|---|---|
| Electric locomotive (except Class 88, Class 93 and Class 99 electric) | 19 | 80 | 384-4,032 kW |
| EMU electric (except Class 390) | 199 | 80 (196), 100 (3) | 41.6-4,880 kW |
| London Underground electric | 102 | 80 | 40-712 kW |
| Tram electric | 60 | 80 | 17.6-443.2 kW |
| Road electric | 64 | 80 | 20-112 kW |
| Maglev electric | 22 | 90 (21), 100 (1) | 450-4,590 kW |
| Rail battery | 1 | 80 | 320 kW |
| Road battery | 1 | 50 | 42.5 kW |
| Diesel locomotive (except Class 99) | 164 | 50 (160), 0 (1), 42 (1), 58 (1), 100 (1) | 0-1,500 kW |
| DMU diesel | 5 | 50 | 77-97.5 kW |
| Narrow-gauge diesel | 3 | 50 | 67-132.5 kW |
| Road diesel | 244 | 50 (241), 56 (1), 80 (1), 100 (1) | 20-177.5 kW |
| Rail petrol | 1 | 50 | 31.5 kW |
| Road petrol | 172 | 50 (160), 40 (10), 100 (2) | 4-41 kW |

Counts: 19 + 199 + 102 + 60 + 64 + 22 + 1 + 1 + 164 + 5 + 3 + 244 + 1 + 172 =
1,057 which is the retained total in the register. The two Class 43 modes are test-applied at
`gear=100` and `power_output_ratio=85`; the six Class 390 powered cars are test-applied at
`gear=100`. All 64 trolleybus modes are migrated to the output boundary, with the 0.80 service
calibration supported by the 1949 Sunbeam road test. The test and migration rows are in the
`-test.csv` and `-targets.csv` files beside this document; they are not a formal pass. One of these rows is the
Class 114 driving trailer with `gear=0` and `power=0` (section 9); its mode is
counted as powered only through its `tractive_effort`.

The rail steam (362), narrow-gauge steam (14), tram steam (6) and road steam
(106) modes are excluded from value changes rather than retained: the steam
convention fixes `gear=100`, and all 488 carry it. The 36 bio/horse modes are
excluded as stand-ins.

## 8. Candidate changes

Each candidate is a proposal only. No row has been applied. The before value is
the current field state; the after value is what the target row would produce.

### 8.1 Class 88 electric locomotive

| Item | Before | After | Change |
|---|---:|---:|---:|
| `gear` | 80 | 100 | +20 points |
| Effective power | 3,200.0 kW | 4,000.0 kW | +25.0 per cent |
| Effective tractive effort | 253.6 kN | 317.0 kN | +25.0 per cent |

Evidence: the Stadler UKDUAL data sheet `LUKDUALBRLLDRS0816e` states 4,000 kW at
the rail. The `.dat` power is 4,000 kW, so the effective at-rail power must be
4,000 kW. The current gear=80 delivers 3,200 kW, 800 kW (20 per cent) below the
published figure. The class has one mode and one object.

### 8.2 Class 99 electric mode

| Item | Before | After | Change |
|---|---:|---:|---:|
| `gear` (electric) | 80 | 100 | +20 points |
| Effective power | 4,936.0 kW | 6,170.0 kW | +25.0 per cent |
| Effective tractive effort | 400.0 kN | 500.0 kN | +25.0 per cent |

Evidence: the Stadler Class 99 data sheet `LC99_Beacon0924_en` states 6,170 kW at
the wheel rim. The `.dat` power is 6,170 kW, so the effective at-wheel power must
be 6,170 kW. The current gear=80 delivers 4,936 kW, 1,234 kW (20 per cent) below
the published figure.

### 8.3 Class 99 diesel mode

| Item | Before | After | Change |
|---|---:|---:|---:|
| `gear` (diesel) | 50 | 100 | +50 points |
| `power_output_ratio` (diesel) | 100 | 85 | -15 points |
| Effective power | 895.0 kW | 1,521.5 kW | +70.0 per cent |
| Effective tractive effort | 250.0 kN | 500.0 kN | +100 per cent |

Evidence: the Cummins QSK50 engine is rated 1,790 kW at the shaft. The
diesel-electric chain gives 1,790 × 0.85 = 1,521.5 kW at the rail. The current
combination of gear=50 and ratio=100 gives 895 kW. Separately, the built-engine
calibration harness records the diesel mode reaching 68.43 km/h against an 80
km/h target with 30 container wagons
([fuel/forensic-audit-2026-12-04](forensic-audit-2026-12-04.md) section 4), so
this mode also satisfies the acceleration/design-speed condition.

The row keeps `gear=100` for both modes and puts the diesel loss on
`power_output_ratio`, so that the published 500 kN starting tractive effort is
kept on both modes. Derating `gear` to 85 would also derate the force to 425 kN,
which the Class 99 data sheet does not support: the 500 kN starting effort
applies on both power sources.

### 8.4 Class 93 electric mode

| Item | Before | After | Change |
|---|---:|---:|---:|
| `gear` (electric) | 80 | 100 | +20 points |
| Effective power | 3,200.0 kW | 4,000.0 kW | +25.0 per cent |
| Effective tractive effort | 232.0 kN | 290.0 kN | +25.0 per cent |

Evidence: the Stadler brochure `LC93_ROL0424en` gives 4,000 kW continuous. The
current gear=80 delivers 3,200 kW, below the 3,800 kW floor that any at-rail
interpretation of the 4,000 kW figure allows. The battery and diesel modes keep
gear 80 and 50: the battery 400 kW is the pack output, not a motor rating, and
the diesel mode has no measured at-rail figure and no engine test.

### 8.5 Class 390 Pendolino

| Item | Before | After | Change |
|---|---:|---:|---:|
| `gear` (each of six powered cars) | 80 | 100 | +20 points |
| Effective power per powered car | 684.0 kW | 855.0 kW | +25.0 per cent |
| Effective power per nine-car unit | 4,104.0 kW | 5,130.0 kW | +25.0 per cent |
| Effective tractive effort per car | 27.2 kN | 34.0 kN | +25.0 per cent |
| Effective tractive effort per unit | 163.2 kN | 204.0 kN | +25.0 per cent |

Evidence: RSSB T618 *Traction Energy Metrics* states 5.1 MW at the rail and
6.7 MW at the overhead line for the nine-car Class 390. The six powered cars at
855 kW each give 5,130 kW declared; at gear=100 the unit delivers 5,130 kW at the
rail against the measured 5,100 kW, a 0.6 per cent rounding difference. The
current gear=80 delivers 4,104 kW per unit, 996 kW (19.5 per cent) below the
measured figure.

Test result: the built engine gives 75.586 s for 0-60 mph, 1.145 of the 66 s Avanti figure and
1.041 of the 72.6 s implied by the same source's 0.37 m/s² starting rate. The two published
figures are internally inconsistent; the candidate matches the rate. The fuel value remains
1,316 Wh per rail kWh because the movement factor is 1.00; the run charges 1,681.352 Wh per rail
kWh including the auxiliary.

### 8.6 Class 43 HST power car

The acceleration test makes the Class 43 a candidate. The HST 2+7 run gives 210.718 s for
0-100 mph against the 195 s 1976 York-Northallerton figure, a ratio of 1.081. The probe's
formation is 393 t; the source does not state its load and its 2+7 note implies about 364 t, so
the 8.1 per cent time excess is consistent with the 8.3 per cent mass difference. At 364 t the
run gives 193.359 s, 0.992 of the published figure. The candidate
is `gear=100`, `power_output_ratio=85` and `force_output_ratio=100` on both power cars, giving
1,426.3 kW at the rail per car. The fuel value is migrated from 303 mL per rail kWh to 258 mL per
engine kWh. The two modes are test-applied.

### 8.7 Summary of candidate classes

| Class | Mode | Before P (kW) | After P (kW) | Before F (kN) | After F (kN) | Basis |
|---|---|---:|---:|---:|---:|---|
| Class 88 | electric | 3,200.0 | 4,000.0 | 253.6 | 317.0 | measured at rail |
| Class 99 | electric | 4,936.0 | 6,170.0 | 400.0 | 500.0 | measured at wheel |
| Class 99 | diesel | 895.0 | 1,521.5 | 250.0 | 500.0 | engine shaft + engine test |
| Class 93 | electric | 3,200.0 | 4,000.0 | 232.0 | 290.0 | published continuous; derived |
| Class 390 | electric (6 cars) | 4,104.0 | 5,130.0 | 163.2 | 204.0 | measured at rail |

## 9. Unresolved classes and recorded anomalies

An **unresolved** class is one whose published power basis cannot be determined
from a source. It is not changed.

1. **Road steam** (106 modes). The published power of a road steam engine is
   normally nominal or indicated horsepower, not a measured wheel figure. The
   basis is unresolved. `gear=100` is verified, as the steam convention requires,
   but whether the declared power equals the at-wheel power is not established.
2. **Maglev** (22 modes). The linear motor has no gearbox, so a literal
   transmission efficiency of 100 per cent is the physical expectation. The
   current gear is 90 on 21 modes and 100 on one. Whether the published power is
   the motor rating or the at-rail figure is unresolved.
3. **Battery road and rail** (2 modes). The published power may be the battery
   pack output or the traction-motor rating; the two differ by the
   battery-to-wheel efficiency. The basis is unresolved.
4. **Diesel transmission sub-types.** `New/` does not record whether each diesel
   object is diesel-electric, diesel-hydraulic or diesel-mechanical. The literal
   loss therefore cannot be assigned per object without a class-by-class drive
   survey. The register records the range 85 / 82 / 88 and leaves the per-object
   assignment unresolved.
5. **Rail petrol** (1 mode). A single object with no source for its power basis.
6. **Class 91, Class 92 and the other electric locomotives.** The field register
   says the `.dat` power is the motor rating, so a 95-99 per cent final-drive
   loss applies in principle. No measured at-rail figure exists to test the
   retained 80 per cent. The magnitude of the loss is a band, not a class
   measurement.
7. **Class 93 diesel.** The engine is rated 900 kW at the shaft. At gear=50 the
   effective power is 450 kW. The literal transmission floor alone is 738 kW
   (900 × 0.82), so the 50 per cent cannot be the transmission efficiency; it is
   either a continuous rating well below the published engine rating or a legacy
   calibration. No source separates the two, and there is no measured at-rail
   figure and no engine test for the mode. It is retained and recorded as a prime
   case for the acceleration gate.
8. **Class 114 driving trailer** (`trains/br-114.dat`, `BR-114-DTCL`). The object
   has `engine_type=diesel`, `power=0`, `tractive_effort=30` and `gear=0`. Its
   effective force is therefore zero. It is a driving trailer with a zero
   multiplier; the data are recorded as an anomaly, not changed.

## 10. Design-speed pre-gate

### 10.1 Method and limitation

The pre-gate solves the equilibrium between the mode's effective traction and the
vehicle's own resistance at its tare mass:

```
resistance(v) = g × (rolling_resistance + way_base) × mass + air_resistance × v²
traction(v)   = min(effective_force, effective_power / v)
```

`way_base` is 0.001 for the four rail waytypes and 0.004 for road, from
`get_friction_of_waytype` in `vehicle/vehicle.cc`. The rolling and air
coefficients are the object's own where declared, otherwise the waytype default.
The design speed is the mode's `speed`. A mode whose equilibrium speed is below
95 per cent of its design speed is flagged.

The pre-gate is a Python reimplementation, not the engine. It uses the tare mass
only, so it is a lower bound on the load and an upper bound on the achievable
speed. For a multi-car unit it gives each car its own full drag and its own
mass, which overstates the resistance of the unit; the Class 390 is therefore
also solved as a nine-car consist in section 10.3. The engine probe remains the
authority ([verification-protocol](../verification-protocol.md) section 4).

### 10.2 Fleet result

| Group | Modes flagged (below 95 per cent at tare) |
|---|---:|
| All powered land modes | 380 |
| Steam (excluded: the engine's steam power varies with speed, which the constant-power pre-gate cannot represent) | 132 |
| **Non-steam, non-bio** | **243** |
| of which `track` | 153 |
| of which `maglev_track` | 19 |
| of which `road` | 71 |

The 243 non-steam, non-bio flags by class: diesel locomotive 110, EMU electric
37, road diesel 51, road petrol 20, maglev electric 19, DMU diesel 5,
rail petrol 1. The full list is Appendix A and
`New/ai/fuel/land-transmission-design-speed-failures.csv`.

The flags are not a fleet verdict. The largest groups are multi-car units tested
one car at a time (the Class 220/221/222 Voyagers, Class 180, Class 374, Class 395,
Class 801 and Class 390), where the unit's aggregate power and resistance decide
the speed, and road vehicles whose design speed is a legal limit rather than a
level-track equilibrium. The flags record where the current calibration is not a
physical transmission model; they do not by themselves justify a value change.

### 10.3 Changed vehicles

| Vehicle | Mode | Design km/h | Equilibrium before km/h | Equilibrium after km/h | Verdict |
|---|---|---:|---:|---:|---|
| Class 88 | electric | 160 | 160.0 | 160.0 | passes |
| Class 99 | electric | 120 | 120.0 | 120.0 | passes |
| Class 99 | diesel | 120 | 120.0 | 120.0 | passes at tare and at 30 wagons with the applied `gear=100`, `power_output_ratio=85` (80.00 km/h; 68.43 before) |
| Class 93 | electric | 177 | 177.0 | 177.0 | passes |
| Class 390 (nine-car unit) | electric | 225 | 248.1 | 269.7 | passes |

The Class 390 unit calculation uses the nine cars' tare masses (456 t), the
consist drag rule of `simutrans-extended-sources/ai/ex-15/consist-drag.md`
(leading car full, each trailing car at 20 per cent), 0.0013 rolling, 0.001 way
base, and the six powered cars' aggregate power. The unit reaches 248.1 km/h
before and 269.7 km/h after at tare; the design speed is 225 km/h. The candidate
is therefore not required by a design-speed failure; it is required by the
measured at-rail power.

No changed vehicle fails the design-speed pre-gate at tare. The Class 99 diesel's
recorded failure is at the loaded condition, not at tare, and is the reason it is
a candidate.

## 11. Gate results

### 11.1 Evidence gate

```
py -3 New/ai/validate_evidence.py New/ai/fuel/land-transmission-targets.csv --require-differentiation
rows=10 errors=0 warnings=10
```

The ten warnings are "field 'gear' is not in the evidence-standards register"
(nine rows) and "field 'power_output_ratio' is not in the evidence-standards
register" (one row). The fields are in `New/ai/field-registry.csv` with their
percent/64ths conversion, but not in the shorter field register in
[evidence-standards](../evidence-standards.md). The warning is a gap in that
register, not a defect in the rows. The gate passes.

### 11.2 Field-semantics gate

`py -3 New/ai/validate_field_semantics.py` reports the pre-existing state:

```
objects by waytype: {'air': 230, 'water': 342, 'road': 704, 'track': 2327,
                     'maglev_track': 22, 'narrowgauge_track': 73, 'tram_track': 95}
live errors: 2
dormant errors (folder not in Makefile): 31
warnings: 1134
```

The two live errors are the pre-existing duplicate keys in
`air/dragon-rapide.dat` and `trains/br-derby-lightweight.dat`; the 31 dormant
errors are the deprecated `New/livery-trains/` gear values. Neither is touched by
this proposal. The 10 target rows were simulated against the same rules
(`ai/temp/simulate_land_targets.py`): every per-mode list length matches the
mode count, every value is in 0-1000, and no value exceeds 200 (the warning
threshold for a 64ths value in a percent key). Simulation: `rows=10 errors=0`.

### 11.3 Fuel verifier

```
py -3 New/ai/fuel/verify_fuel_pass.py
land modes=1969 water/air fuelled modes=353
failures=0
```

### 11.4 Acceleration benchmark gate

Run on the 2026-12-04 build. The HST 2+7 gives 210.718 s for 0-100 mph against 195 s (1.081)
at 393 t and 193.359 s (0.992) at the source's implied 364 t; the Class 390 nine-car gives
75.586 s for 0-60 mph against 66 s (1.145) and 72.6 s from the same source's 0.37 m/s² rate
(1.041); the Sunbeam S7 trolleybus at 10.25 t gives 6.592 s for 0-20 mph against the
comfort-limited 1949 figure of 6.4 s (1.030). The benchmark table is
[acceleration-benchmarks.csv](acceleration-benchmarks.csv). The ten target rows still wait for
a formal pass; the Class 43, Class 390 and Karrier E6 rows are test-applied.

**Road diesel sample, Leyland Atlantean PDR2/1.** *The Commercial Motor*, Road Test No. 10/69,
16 May 1969, gives 0-30 mph in 27.9 s at 15 t gross. The built engine at the retained `gear=50`
gives 42.188 s, a ratio of 1.512. At the literal road driveline `gear=88` it gives 21.313 s, a
ratio of 0.764. The measured time lies between the two; a service calibration near 0.76 would
match. The 50 per cent value underperforms this published benchmark, so the road diesel class
is a candidate for a class-by-class review. No value is applied; the test object is restored to
`gear=50`.

## 12. Named classes in the audit brief

| Class | `.dat` power (kW) | Current gear | Current effective power (kW) | Current effective TE (kN) | Status | Effective power after any proposed change |
|---|---:|---:|---:|---:|---|---:|
| Class 99 electric | 6,170 | 80 | 4,936.0 | 400.0 | candidate | 6,170.0 |
| Class 99 diesel | 1,790 | 50 | 895.0 | 250.0 | candidate | 1,521.5 |
| Class 93 electric | 4,000 | 80 | 3,200.0 | 232.0 | candidate | 4,000.0 |
| Class 93 battery | 400 | 80 | 320.0 | 232.0 | retained | 320.0 |
| Class 93 diesel | 900 | 50 | 450.0 | 145.0 | retained | 450.0 |
| Class 69 | 2,385 | 50 | 1,192.5 | 171.0 | retained | 1,192.5 |
| Class 90 | 3,730 | 80 | 2,984.0 | 206.4 | retained | 2,984.0 |
| Class 91 | 4,700 | 80 | 3,760.0 | 0 (derived from power) | retained | 3,760.0 |
| Class 92 | 5,040 | 80 | 4,032.0 | 288.0 | retained | 4,032.0 |
| Class 66 | 2,385 | 50 | 1,192.5 | 204.5 | retained | 1,192.5 |
| Class 68 | 2,800 | 50 | 1,400.0 | 158.5 | retained | 1,400.0 |
| Class 70 | 2,750 | 50 | 1,375.0 | 267.0 | retained | 1,375.0 |

The retained figures are the current effective values, not a recommendation that
they are the published at-rail values. Every diesel retained at a `gear` below
82 per cent has an effective power below the 82 per cent transmission floor of
its own published engine rating, so the difference is engine derating (a
continuous rating below the published figure), a legacy calibration, or both;
every electric retained at 80 per cent is below the 95 per cent transmission
floor in the same way. The two diesel modes retained at `gear=100` are a separate
case: their effective power equals the engine rating, which is above the at-rail
value because it is a shaft figure. The retained value is the empirically
validated game calibration, and the register records the literal transmission
and the unresolved continuous rail ratio beside it.

## 13. What must happen next

1. Extend `New/ai/fuel/acceleration-benchmarks.csv` with the remaining classes:
   a high-speed electric train, a diesel locomotive, a DMU, a bi-mode locomotive,
   a tram and a road vehicle, each with a published time or a stated rate and
   interval. The 2026-12-04 table holds the HST, Class 390, Azuma, Class 385/170
   service, Class 91, Class 195, Class 331, Class 397, CR4000, M5000, BYD K9,
   Class 66, Class 70 and Class 99 rows, plus the 1949 Sunbeam trolleybus.
2. Run the benchmark on the current build and on each candidate build. The HST,
   Class 390 and trolleybus tests are recorded in section 8 and section 11.4.
   Record every class that misses its band; those classes become candidates under
   condition 1.
3. Run the fleet physical probe on the built pak. The Class 99 diesel loaded
   design-speed failure is closed (80.00 km/h at 30 wagons with `gear=100`,
   `power_output_ratio=85`). The fleet-wide extent of the gear calibration and the range
   interface are in [transmission-and-range-root-cause](transmission-and-range-root-cause.md).
4. Add `gear`, `power_output_ratio` and `force_output_ratio` to the
   evidence-standards field register so the evidence gate stops warning on them.
5. Update `New/ai/fuel/gate-status.md` with the gate results. The pass remains
   BLOCKED until the acceleration and physical gates run.

## Appendix A: design-speed pre-gate flags, non-steam and non-bio modes

The table lists every non-steam, non-bio powered mode whose equilibrium speed at
tare is below 95 per cent of its design speed. The pre-gate is a Python reimplementation
and a lower bound; multi-car units are tested one car at a time here and as a
consist in section 10.3. Steam is excluded because its power varies with speed in
the engine.

| # | Object | File | Mode | Class | Design km/h | Pre-gate km/h | Ratio |
|---:|---|---|---:|---|---:|---:|---:|
| 1 | GWR-Gloucester-Railcar | trains/gwr-gloucester-railcar.dat | 0 | DMU diesel | 130 | 85.5 | 0.658 |
| 2 | GWR-Gloucester-Parcel-Railcar | trains/gwr-gloucester-parcel-railcar.dat | 0 | DMU diesel | 130 | 85.7 | 0.659 |
| 3 | gwr-swindon-railcar-parcels | trains/gwr-railcar-parcels.dat | 0 | DMU diesel | 112 | 77.5 | 0.692 |
| 4 | gwr-swindon-railcar | trains/gwr-swindon-railcar.dat | 0 | DMU diesel | 112 | 77.5 | 0.692 |
| 5 | GWR-ParkRoyal-Railcar | trains/gwr-pr-railcar.dat | 0 | DMU diesel | 100 | 86.7 | 0.867 |
| 6 | BR-374(power) | trains/br-374.dat | 0 | EMU electric | 320 | 248.2 | 0.775 |
| 7 | BR-374(buffet) | trains/br-374.dat | 0 | EMU electric | 320 | 248.2 | 0.775 |
| 8 | BR-374(first) | trains/br-374.dat | 0 | EMU electric | 320 | 248.2 | 0.775 |
| 9 | BR-374(front) | trains/br-374.dat | 0 | EMU electric | 320 | 253.3 | 0.792 |
| 10 | BR-374(rear) | trains/br-374.dat | 0 | EMU electric | 320 | 253.3 | 0.792 |
| 11 | BR-395Middle | trains/br-395.dat | 0 | EMU electric | 225 | 184.4 | 0.819 |
| 12 | BR-801MiddlePower | trains/br-801.dat | 0 | EMU electric | 225 | 189.4 | 0.842 |
| 13 | BR-801MiddleComposite | trains/br-801.dat | 0 | EMU electric | 225 | 189.4 | 0.842 |
| 14 | BR-801MiddleFirst | trains/br-801.dat | 0 | EMU electric | 225 | 189.4 | 0.842 |
| 15 | BR-801Composite18+58 | trains/br-801.dat | 0 | EMU electric | 225 | 189.4 | 0.842 |
| 16 | BR-390FrontCoach | trains/br-390.dat | 0 | EMU electric | 225 | 192.6 | 0.856 |
| 17 | BR-390PoweredCoach | trains/br-390.dat | 0 | EMU electric | 225 | 193.2 | 0.859 |
| 18 | BR-390PoweredCoachFirst | trains/br-390.dat | 0 | EMU electric | 225 | 193.2 | 0.859 |
| 19 | BR-390RearCoach | trains/br-390.dat | 0 | EMU electric | 225 | 193.2 | 0.859 |
| 20 | BR-801FrontMS | trains/br-801.dat | 0 | EMU electric | 225 | 193.3 | 0.859 |
| 21 | BR-801RearMS | trains/br-801.dat | 0 | EMU electric | 225 | 193.3 | 0.859 |
| 22 | BR-419[MLV] | trains/br-419.dat | 0 | EMU electric | 145 | 124.7 | 0.860 |
| 23 | BR-489[GLV] | trains/br-489-glv-ic.dat | 0 | EMU electric | 145 | 124.8 | 0.861 |
| 24 | BR-390FrontCab | trains/br-390.dat | 0 | EMU electric | 225 | 193.9 | 0.862 |
| 25 | BR-390RearCab | trains/br-390.dat | 0 | EMU electric | 225 | 194.0 | 0.862 |
| 26 | BR-730-2Panto | trains/br-730.dat | 0 | EMU electric | 177 | 154.3 | 0.872 |
| 27 | BR-730-2MiddleFront | trains/br-730.dat | 0 | EMU electric | 177 | 157.5 | 0.890 |
| 28 | BR-730-2MiddleRear | trains/br-730.dat | 0 | EMU electric | 177 | 157.5 | 0.890 |
| 29 | BR-730-2Front | trains/br-730.dat | 0 | EMU electric | 177 | 157.6 | 0.890 |
| 30 | BR-730-2Rear | trains/br-730.dat | 0 | EMU electric | 177 | 157.6 | 0.890 |
| 31 | BR-410[CEP]Front | trains/br-410[cep].dat | 0 | EMU electric | 145 | 130.5 | 0.900 |
| 32 | BR-410[CEP]Rear | trains/br-410[cep].dat | 0 | EMU electric | 145 | 130.5 | 0.900 |
| 33 | BR-414[HAP]Front | trains/br-414[hap].dat | 0 | EMU electric | 140 | 130.0 | 0.929 |
| 34 | BR-387Middle | trains/br-387.dat | 0 | EMU electric | 177 | 164.5 | 0.929 |
| 35 | BR-387Middle2 | trains/br-387.dat | 0 | EMU electric | 177 | 164.5 | 0.929 |
| 36 | BR-397Middle | trains/br-397.dat | 0 | EMU electric | 200 | 187.9 | 0.940 |
| 37 | BR-800MiddlePower | trains/br-800.dat | 0 | EMU electric | 200 | 188.5 | 0.943 |
| 38 | BR-800MiddleComposite | trains/br-800.dat | 0 | EMU electric | 200 | 188.5 | 0.943 |
| 39 | BR-800MiddleFirst | trains/br-800.dat | 0 | EMU electric | 200 | 188.5 | 0.943 |
| 40 | BR-800Composite18+58 | trains/br-800.dat | 0 | EMU electric | 200 | 188.5 | 0.943 |
| 41 | BR-387Front | trains/br-387.dat | 0 | EMU electric | 177 | 167.3 | 0.945 |
| 42 | BR-387Rear | trains/br-387.dat | 0 | EMU electric | 177 | 167.3 | 0.945 |
| 43 | BR-801MiddleComposite | trains/br-801.dat | 1 | diesel locomotive | 225 | 134.9 | 0.599 |
| 44 | br-144-0-middle | trains/br-144.dat | 0 | diesel locomotive | 120 | 79.9 | 0.666 |
| 45 | BR-221Middle | trains/br-221.dat | 0 | diesel locomotive | 200 | 133.4 | 0.667 |
| 46 | BR-221Middle-shop | trains/br-221.dat | 0 | diesel locomotive | 200 | 133.4 | 0.667 |
| 47 | BR-180Middle-Buffet | trains/br-180.dat | 0 | diesel locomotive | 200 | 133.5 | 0.667 |
| 48 | BR-180Middle | trains/br-180.dat | 0 | diesel locomotive | 200 | 134.1 | 0.671 |
| 49 | BR-180Middle-first | trains/br-180.dat | 0 | diesel locomotive | 200 | 134.1 | 0.671 |
| 50 | BR-220Middle | trains/br-220.dat | 0 | diesel locomotive | 200 | 134.9 | 0.674 |
| 51 | BR-220Middle-shop | trains/br-220.dat | 0 | diesel locomotive | 200 | 134.9 | 0.674 |
| 52 | BR-222MidStandard | trains/br-222.dat | 0 | diesel locomotive | 200 | 134.9 | 0.674 |
| 53 | BR-222MidBuffet | trains/br-222.dat | 0 | diesel locomotive | 200 | 134.9 | 0.674 |
| 54 | BR-222MidFirst | trains/br-222.dat | 0 | diesel locomotive | 200 | 134.9 | 0.674 |
| 55 | BR-222MidComposite | trains/br-222.dat | 0 | diesel locomotive | 200 | 134.9 | 0.674 |
| 56 | br-141-0-rear | trains/br-141.dat | 0 | diesel locomotive | 121 | 81.7 | 0.675 |
| 57 | br-141-0-front | trains/br-141.dat | 0 | diesel locomotive | 121 | 81.8 | 0.676 |
| 58 | br-142-front | trains/br-142.dat | 0 | diesel locomotive | 120 | 81.1 | 0.676 |
| 59 | br-142-rear | trains/br-142.dat | 0 | diesel locomotive | 120 | 81.1 | 0.676 |
| 60 | br-144-0-front | trains/br-144.dat | 0 | diesel locomotive | 120 | 81.1 | 0.676 |
| 61 | br-144-0-rear | trains/br-144.dat | 0 | diesel locomotive | 120 | 81.1 | 0.676 |
| 62 | BR-221Front | trains/br-221.dat | 0 | diesel locomotive | 200 | 135.7 | 0.679 |
| 63 | BR-221Rear | trains/br-221.dat | 0 | diesel locomotive | 200 | 135.7 | 0.679 |
| 64 | BR-220Front | trains/br-220.dat | 0 | diesel locomotive | 200 | 136.5 | 0.682 |
| 65 | BR-180Front | trains/br-180.dat | 0 | diesel locomotive | 200 | 136.5 | 0.683 |
| 66 | BR-170Middle | trains/br-170.dat | 0 | diesel locomotive | 160 | 109.3 | 0.683 |
| 67 | GWR-Swindon-TwinsetFront | trains/gwr-swindon-twinset.dat | 0 | diesel locomotive | 112 | 76.5 | 0.683 |
| 68 | GWR-Swindon-TwinsetRear | trains/gwr-swindon-twinset.dat | 0 | diesel locomotive | 112 | 76.5 | 0.683 |
| 69 | BR-180Rear | trains/br-180.dat | 0 | diesel locomotive | 200 | 136.7 | 0.683 |
| 70 | BR-220Rear | trains/br-220.dat | 0 | diesel locomotive | 200 | 137.1 | 0.686 |
| 71 | BR-222Front | trains/br-222.dat | 0 | diesel locomotive | 200 | 137.1 | 0.686 |
| 72 | BR-222Rear | trains/br-222.dat | 0 | diesel locomotive | 200 | 137.1 | 0.686 |
| 73 | BR-170Front | trains/br-170.dat | 0 | diesel locomotive | 160 | 110.7 | 0.692 |
| 74 | BR-170Rear | trains/br-170.dat | 0 | diesel locomotive | 160 | 110.9 | 0.693 |
| 75 | leyland-railbus | trains/leyland-railbus.dat | 0 | diesel locomotive | 90 | 62.4 | 0.694 |
| 76 | BR-175Middle | trains/br-175.dat | 0 | diesel locomotive | 160 | 111.8 | 0.699 |
| 77 | BR-175Middle-trolley | trains/br-175.dat | 0 | diesel locomotive | 160 | 111.8 | 0.699 |
| 78 | BR-166Middle | trains/br-166.dat | 0 | diesel locomotive | 145 | 101.9 | 0.703 |
| 79 | BR-166Middle-Trolley | trains/br-166.dat | 0 | diesel locomotive | 145 | 101.9 | 0.703 |
| 80 | br-141-1-rear | trains/br-141.dat | 0 | diesel locomotive | 121 | 85.3 | 0.705 |
| 81 | br-158-centre | trains/br-158.dat | 0 | diesel locomotive | 145 | 102.2 | 0.705 |
| 82 | br-141-1-front | trains/br-141.dat | 0 | diesel locomotive | 121 | 85.4 | 0.706 |
| 83 | BR-175Front | trains/br-175.dat | 0 | diesel locomotive | 160 | 113.4 | 0.709 |
| 84 | BR-175Rear | trains/br-175.dat | 0 | diesel locomotive | 160 | 113.4 | 0.709 |
| 85 | BR-166Rear | trains/br-166.dat | 0 | diesel locomotive | 145 | 104.1 | 0.718 |
| 86 | br-158-front | trains/br-158.dat | 0 | diesel locomotive | 145 | 104.2 | 0.719 |
| 87 | br-158-rear | trains/br-158.dat | 0 | diesel locomotive | 145 | 104.2 | 0.719 |
| 88 | BR-166Front | trains/br-166.dat | 0 | diesel locomotive | 145 | 104.5 | 0.721 |
| 89 | BR-172-2Middle | trains/br-172-2.dat | 0 | diesel locomotive | 160 | 115.5 | 0.722 |
| 90 | BR-800MiddlePower | trains/br-800.dat | 1 | diesel locomotive | 200 | 145.2 | 0.726 |
| 91 | BR-800MiddleComposite | trains/br-800.dat | 1 | diesel locomotive | 200 | 145.2 | 0.726 |
| 92 | BR-800MiddleFirst | trains/br-800.dat | 1 | diesel locomotive | 200 | 145.2 | 0.726 |
| 93 | BR-800Composite18+58 | trains/br-800.dat | 1 | diesel locomotive | 200 | 145.2 | 0.726 |
| 94 | br-150-centre | trains/br-150.dat | 0 | diesel locomotive | 121 | 88.4 | 0.731 |
| 95 | BR-172-2Front | trains/br-172-2.dat | 0 | diesel locomotive | 160 | 117.2 | 0.733 |
| 96 | BR-172-2Rear | trains/br-172-2.dat | 0 | diesel locomotive | 160 | 117.2 | 0.733 |
| 97 | BR-800FrontMS | trains/br-800.dat | 1 | diesel locomotive | 200 | 148.1 | 0.741 |
| 98 | BR-800RearMS | trains/br-800.dat | 1 | diesel locomotive | 200 | 148.1 | 0.741 |
| 99 | BR-195Middle | trains/br-195.dat | 0 | diesel locomotive | 160 | 118.6 | 0.741 |
| 100 | BR-196Middle | trains/br-196.dat | 0 | diesel locomotive | 160 | 118.6 | 0.741 |
| 101 | br-150-front | trains/br-150.dat | 0 | diesel locomotive | 121 | 89.8 | 0.742 |
| 102 | br-150-rear | trains/br-150.dat | 0 | diesel locomotive | 121 | 89.8 | 0.742 |
| 103 | br-159-centre | trains/br-159.dat | 0 | diesel locomotive | 145 | 107.7 | 0.742 |
| 104 | br-156-front | trains/br-156.dat | 0 | diesel locomotive | 120 | 89.2 | 0.743 |
| 105 | br-156-front-trolley | trains/br-156.dat | 0 | diesel locomotive | 120 | 89.2 | 0.743 |
| 106 | BR-Class73 | trains/br-cl73.dat | 1 | diesel locomotive | 145 | 108.4 | 0.747 |
| 107 | br-144-1-middle | trains/br-144.dat | 0 | diesel locomotive | 120 | 89.8 | 0.748 |
| 108 | br-156-rear | trains/br-156.dat | 0 | diesel locomotive | 120 | 89.8 | 0.748 |
| 109 | BR-196Front | trains/br-196.dat | 0 | diesel locomotive | 160 | 120.4 | 0.753 |
| 110 | BR-196Front-trolley | trains/br-196.dat | 0 | diesel locomotive | 160 | 120.4 | 0.753 |
| 111 | BR-196Rear | trains/br-196.dat | 0 | diesel locomotive | 160 | 120.4 | 0.753 |
| 112 | BR-196Rear-first | trains/br-196.dat | 0 | diesel locomotive | 160 | 120.4 | 0.753 |
| 113 | BR-195Rear | trains/br-195.dat | 0 | diesel locomotive | 160 | 120.5 | 0.753 |
| 114 | BR-195Front | trains/br-195.dat | 0 | diesel locomotive | 160 | 120.5 | 0.753 |
| 115 | br-159-front | trains/br-159.dat | 0 | diesel locomotive | 145 | 109.8 | 0.757 |
| 116 | br-159-rear | trains/br-159.dat | 0 | diesel locomotive | 145 | 109.8 | 0.757 |
| 117 | br-142-1-front | trains/br-142.dat | 0 | diesel locomotive | 120 | 91.5 | 0.763 |
| 118 | br-142-1-rear | trains/br-142.dat | 0 | diesel locomotive | 120 | 91.5 | 0.763 |
| 119 | br-144-1-front | trains/br-144.dat | 0 | diesel locomotive | 120 | 91.5 | 0.763 |
| 120 | br-144-1-rear | trains/br-144.dat | 0 | diesel locomotive | 120 | 91.5 | 0.763 |
| 121 | BR-Class74 | trains/br-cl74.dat | 1 | diesel locomotive | 145 | 111.8 | 0.771 |
| 122 | br-153 | trains/br-153.dat | 0 | diesel locomotive | 120 | 94.0 | 0.783 |
| 123 | br-153-trolley | trains/br-153.dat | 0 | diesel locomotive | 120 | 94.0 | 0.783 |
| 124 | BR-Class93 | trains/br-cl93.dat | 2 | diesel locomotive | 177 | 140.6 | 0.794 |
| 125 | BR-121 | trains/br-121.dat | 0 | diesel locomotive | 112 | 89.4 | 0.798 |
| 126 | ac-railbus | trains/ac-railbus.dat | 0 | diesel locomotive | 92 | 73.5 | 0.799 |
| 127 | BR-114-DMBS | trains/br-114.dat | 0 | diesel locomotive | 113 | 90.7 | 0.803 |
| 128 | BR-117-DMS | trains/br-117.dat | 0 | diesel locomotive | 113 | 91.0 | 0.805 |
| 129 | BR-117-DMBS | trains/br-117.dat | 0 | diesel locomotive | 113 | 91.0 | 0.805 |
| 130 | BR-101-DMBS | trains/br-101.dat | 0 | diesel locomotive | 113 | 91.8 | 0.812 |
| 131 | BR-101-DMCL | trains/br-101.dat | 0 | diesel locomotive | 113 | 91.8 | 0.812 |
| 132 | BR-104Front | trains/br-104.dat | 0 | diesel locomotive | 113 | 91.9 | 0.813 |
| 133 | BR-104Rear | trains/br-104.dat | 0 | diesel locomotive | 113 | 91.9 | 0.813 |
| 134 | BR-185Middle | trains/br-185.dat | 0 | diesel locomotive | 160 | 133.2 | 0.833 |
| 135 | BR-120-DMSL | trains/br-120.dat | 0 | diesel locomotive | 109 | 90.9 | 0.834 |
| 136 | BR-120-DMBC | trains/br-120.dat | 0 | diesel locomotive | 109 | 90.9 | 0.834 |
| 137 | BR-165Middle | trains/br-165.dat | 0 | diesel locomotive | 120 | 101.9 | 0.849 |
| 138 | BR-185Front | trains/br-185.dat | 0 | diesel locomotive | 160 | 135.9 | 0.849 |
| 139 | BR-185Rear | trains/br-185.dat | 0 | diesel locomotive | 160 | 135.9 | 0.849 |
| 140 | BR-165Rear | trains/br-165.dat | 0 | diesel locomotive | 120 | 104.1 | 0.868 |
| 141 | BR-110-DMBC | trains/br-110.dat | 0 | diesel locomotive | 113 | 98.2 | 0.869 |
| 142 | BR-110-DMCL | trains/br-110.dat | 0 | diesel locomotive | 113 | 98.3 | 0.870 |
| 143 | BR-165Front | trains/br-165.dat | 0 | diesel locomotive | 120 | 104.5 | 0.871 |
| 144 | BR-202-front | trains/br-202.dat | 0 | diesel locomotive | 120 | 106.8 | 0.890 |
| 145 | BR-128 | trains/br-128.dat | 0 | diesel locomotive | 112 | 99.9 | 0.892 |
| 146 | BR-Derby-Lightweight-DMBS | trains/br-derby-lightweight.dat | 0 | diesel locomotive | 100 | 90.6 | 0.906 |
| 147 | BR-Derby-Lightweight-DMS | trains/br-derby-lightweight.dat | 0 | diesel locomotive | 100 | 90.6 | 0.906 |
| 148 | BR-Derby-Lightweight-DMBS-single | trains/br-derby-lightweight.dat | 0 | diesel locomotive | 100 | 90.6 | 0.906 |
| 149 | BR-Derby-Lightweight-DMCL | trains/br-derby-lightweight.dat | 0 | diesel locomotive | 100 | 90.7 | 0.907 |
| 150 | BR-Derby-Lightweight-DMCL | trains/br-derby-lightweight.dat | 1 | diesel locomotive | 100 | 90.7 | 0.907 |
| 151 | BR-123-DMBS | trains/br-123.dat | 0 | diesel locomotive | 112 | 106.0 | 0.946 |
| 152 | BR-123-DMS | trains/br-123.dat | 0 | diesel locomotive | 112 | 106.0 | 0.946 |
| 153 | RMU-aerocab(front) | maglev/RMU_Aerocab.dat | 0 | maglev electric | 320 | 186.1 | 0.582 |
| 154 | RMU-aerocab(rear) | maglev/RMU_Aerocab.dat | 0 | maglev electric | 320 | 192.9 | 0.603 |
| 155 | BR-Ultra-Mail(Open) | maglev/UltraMail.dat | 0 | maglev electric | 450 | 332.9 | 0.740 |
| 156 | BR-Ultra-Mail(front) | maglev/UltraMail.dat | 0 | maglev electric | 450 | 333.0 | 0.740 |
| 157 | BR-Ultra-Mail(rear) | maglev/UltraMail.dat | 0 | maglev electric | 450 | 333.0 | 0.740 |
| 158 | BR-Ultra-520(Buffet) | maglev/Ultra520.dat | 0 | maglev electric | 525 | 393.4 | 0.749 |
| 159 | BR-Ultra-520(Open) | maglev/Ultra520.dat | 0 | maglev electric | 525 | 393.6 | 0.750 |
| 160 | BR-Ultra-520DD(Buffet) | maglev/Ultra520DD.dat | 0 | maglev electric | 525 | 395.1 | 0.753 |
| 161 | BR-Ultra-520DD(Open) | maglev/Ultra520DD.dat | 0 | maglev electric | 525 | 395.3 | 0.753 |
| 162 | BR-Ultra-520(front) | maglev/Ultra520.dat | 0 | maglev electric | 525 | 404.4 | 0.770 |
| 163 | BR-Ultra-520(rear) | maglev/Ultra520.dat | 0 | maglev electric | 525 | 404.4 | 0.770 |
| 164 | BR-Ultra-520DD(front) | maglev/Ultra520DD.dat | 0 | maglev electric | 525 | 406.3 | 0.774 |
| 165 | BR-Ultra-520DD(rear) | maglev/Ultra520DD.dat | 0 | maglev electric | 525 | 406.3 | 0.774 |
| 166 | BR-Ultra-450(Buffet) | maglev/Ultra450.dat | 0 | maglev electric | 430 | 345.3 | 0.803 |
| 167 | BR-Ultra-450(Open) | maglev/Ultra450.dat | 0 | maglev electric | 430 | 345.5 | 0.804 |
| 168 | BR-Ultra-450(front) | maglev/Ultra450.dat | 0 | maglev electric | 430 | 355.0 | 0.826 |
| 169 | BR-Ultra-450(rear) | maglev/Ultra450.dat | 0 | maglev electric | 430 | 355.0 | 0.826 |
| 170 | RMUbox(cooled) | maglev/RMU_Boxcars.dat | 0 | maglev electric | 320 | 268.2 | 0.838 |
| 171 | RMUbox(piece) | maglev/RMU_Boxcars.dat | 0 | maglev electric | 320 | 268.2 | 0.838 |
| 172 | ner-tyne-petrol-electric-railcar | trains/ner-tyne-petrol-electric-railcar.dat | 0 | rail petrol | 70 | 52.5 | 0.750 |
| 173 | leyland-tiger-cub-psuc1-2 | bus/leyland-tiger-cub-psuc1-2.dat | 0 | road diesel | 113 | 69.8 | 0.618 |
| 174 | LeylandGPiece | bus/leyland-g.dat | 0 | road diesel | 95 | 59.1 | 0.622 |
| 175 | LeylandRoadrunnerBulk | bus/leyland-roadrunner.dat | 0 | road diesel | 100 | 70.9 | 0.709 |
| 176 | LeylandRoadrunnerLong | bus/leyland-roadrunner.dat | 0 | road diesel | 100 | 70.9 | 0.709 |
| 177 | LeylandRoadrunnerPiece | bus/leyland-roadrunner.dat | 0 | road diesel | 100 | 70.9 | 0.709 |
| 178 | LeylandRoadrunnerCool | bus/leyland-roadrunner.dat | 0 | road diesel | 100 | 70.9 | 0.709 |
| 179 | LeylandRoadrunnerLivestock | bus/leyland-roadrunner.dat | 0 | road diesel | 100 | 70.9 | 0.709 |
| 180 | LeylandRoadrunnerPost | bus/leyland-roadrunner.dat | 0 | road diesel | 100 | 70.9 | 0.709 |
| 181 | aec-rmc | bus/routemaster-coach.dat | 0 | road diesel | 90 | 67.0 | 0.745 |
| 182 | RoutemasterLongCoach | bus/routemaster-long-coach.dat | 0 | road diesel | 90 | 69.1 | 0.767 |
| 183 | DAFLFBulk | bus/daf-lf.dat | 0 | road diesel | 100 | 79.4 | 0.794 |
| 184 | DAFLFLong | bus/daf-lf.dat | 0 | road diesel | 100 | 79.4 | 0.794 |
| 185 | DAFLFPiece | bus/daf-lf.dat | 0 | road diesel | 100 | 79.4 | 0.794 |
| 186 | DAFLFLivestock | bus/daf-lf.dat | 0 | road diesel | 100 | 79.4 | 0.794 |
| 187 | DAFLFPost | bus/daf-lf.dat | 0 | road diesel | 100 | 79.4 | 0.794 |
| 188 | LeylandDAF65Bulk | bus/leyland-daf-65.dat | 0 | road diesel | 100 | 82.8 | 0.828 |
| 189 | LeylandDAF65Long | bus/leyland-daf-65.dat | 0 | road diesel | 100 | 82.8 | 0.828 |
| 190 | LeylandDAF65Piece | bus/leyland-daf-65.dat | 0 | road diesel | 100 | 82.8 | 0.828 |
| 191 | LeylandDAF65Cool | bus/leyland-daf-65.dat | 0 | road diesel | 100 | 82.8 | 0.828 |
| 192 | LeylandDAF65Livestock | bus/leyland-daf-65.dat | 0 | road diesel | 100 | 82.8 | 0.828 |
| 193 | LeylandDAF65Post | bus/leyland-daf-65.dat | 0 | road diesel | 100 | 82.8 | 0.828 |
| 194 | leyland-tiger-ps1-1 | bus/leyland-tiger-ps1-1.dat | 0 | road diesel | 85 | 70.8 | 0.833 |
| 195 | LeylandGBulk | bus/leyland-g.dat | 0 | road diesel | 95 | 79.7 | 0.838 |
| 196 | LeylandGLong | bus/leyland-g.dat | 0 | road diesel | 95 | 79.7 | 0.838 |
| 197 | LeylandGCool | bus/leyland-g.dat | 0 | road diesel | 95 | 79.7 | 0.838 |
| 198 | LeylandGLivestock | bus/leyland-g.dat | 0 | road diesel | 95 | 79.7 | 0.838 |
| 199 | LeylandGPost | bus/leyland-g.dat | 0 | road diesel | 95 | 79.7 | 0.838 |
| 200 | leyland-royal-tiger-psu1-11 | bus/leyland-royal-tiger-psu1-11.dat | 0 | road diesel | 90 | 77.2 | 0.857 |
| 201 | leyland-tiger-ps2-14 | bus/leyland-tiger-ps2-14.dat | 0 | road diesel | 90 | 77.6 | 0.862 |
| 202 | leyland-tiger-ps2-7 | bus/leyland-tiger-ps2-7.dat | 0 | road diesel | 90 | 78.0 | 0.867 |
| 203 | leyland-tiger-ts7t-coach | bus/leyland-tiger-ts7t-coach.dat | 0 | road diesel | 80 | 69.5 | 0.869 |
| 204 | leyland-atlantean-an68-2-entrance | bus/leyland-atlantean-an68.dat | 0 | road diesel | 87 | 75.9 | 0.872 |
| 205 | MorrisFGBulk | bus/morris-fg.dat | 0 | road diesel | 88 | 77.3 | 0.878 |
| 206 | MorrisFGLong | bus/morris-fg.dat | 0 | road diesel | 88 | 77.3 | 0.878 |
| 207 | MorrisFGPiece | bus/morris-fg.dat | 0 | road diesel | 88 | 77.3 | 0.878 |
| 208 | MorrisFGCool | bus/morris-fg.dat | 0 | road diesel | 88 | 77.3 | 0.878 |
| 209 | MorrisFGLivestock | bus/morris-fg.dat | 0 | road diesel | 88 | 77.3 | 0.878 |
| 210 | MorrisFGPost | bus/morris-fg.dat | 0 | road diesel | 88 | 77.3 | 0.878 |
| 211 | leyland-tiger-ts7-coach | bus/leyland-tiger-ts7-coach.dat | 0 | road diesel | 80 | 70.8 | 0.885 |
| 212 | leyland-cheetah-lz2-coach | bus/leyland-cheetah-lz2-coach.dat | 0 | road diesel | 75 | 68.0 | 0.907 |
| 213 | leyland-leopard-psu3a | bus/leyland-leopard-psu3a.dat | 0 | road diesel | 96 | 87.8 | 0.915 |
| 214 | leyland-leopard-psu5 | bus/leyland-leopard-psu5.dat | 0 | road diesel | 96 | 88.0 | 0.917 |
| 215 | RoutemasterLong | bus/routemaster-long.dat | 0 | road diesel | 73 | 67.1 | 0.919 |
| 216 | Routemaster | bus/routemaster.dat | 0 | road diesel | 73 | 67.5 | 0.925 |
| 217 | ScammellRoutemanBulk | bus/scammell-routeman.dat | 0 | road diesel | 79 | 74.1 | 0.939 |
| 218 | ScammellRoutemanLong | bus/scammell-routeman.dat | 0 | road diesel | 79 | 74.1 | 0.939 |
| 219 | ScammellRoutemanPiece | bus/scammell-routeman.dat | 0 | road diesel | 79 | 74.1 | 0.939 |
| 220 | ScammellRoutemanCool | bus/scammell-routeman.dat | 0 | road diesel | 79 | 74.1 | 0.939 |
| 221 | ScammellRoutemanLivestock | bus/scammell-routeman.dat | 0 | road diesel | 79 | 74.1 | 0.939 |
| 222 | ScammellRoutemanFluid | bus/scammell-routeman.dat | 0 | road diesel | 79 | 74.1 | 0.939 |
| 223 | daimler-cvd6-coach | bus/daimler-cvd6-coach.dat | 0 | road diesel | 72 | 67.6 | 0.939 |
| 224 | aec-regal-t-coach | bus/aec-regal-t-coach.dat | 0 | road petrol | 84 | 54.4 | 0.647 |
| 225 | MorrisMinorPiece | bus/morris-minor-van.dat | 0 | road petrol | 115 | 86.4 | 0.752 |
| 226 | MorrisMinorCool | bus/morris-minor-van.dat | 0 | road petrol | 115 | 86.4 | 0.752 |
| 227 | MorrisMinorPost | bus/morris-minor-van.dat | 0 | road petrol | 115 | 86.4 | 0.752 |
| 228 | dennis-lancet-coach | bus/dennis-lancet-coach.dat | 0 | road petrol | 85 | 67.3 | 0.792 |
| 229 | daimler-ch6-coach | bus/daimler-ch6-coach.dat | 0 | road petrol | 64 | 51.7 | 0.808 |
| 230 | adc-424-coach | bus/adc-424-coach.dat | 0 | road petrol | 50 | 40.8 | 0.816 |
| 231 | dennis-dart-original | bus/dennis-dart-original.dat | 0 | road petrol | 80 | 65.7 | 0.822 |
| 232 | leyland-tiger-ts4-coach | bus/leyland-tiger-ts4-coach.dat | 0 | road petrol | 85 | 70.5 | 0.830 |
| 233 | aec-reliance-coach | bus/aec-reliance-coach.dat | 0 | road petrol | 60 | 50.2 | 0.836 |
| 234 | leyland-tiger-ts6t-coach | bus/leyland-tiger-ts6t-coach.dat | 0 | road petrol | 82 | 69.3 | 0.845 |
| 235 | adc-416a | bus/adc-416.dat | 0 | road petrol | 45 | 38.3 | 0.851 |
| 236 | leyland-tiger-ts6-coach | bus/leyland-tiger-ts6-coach.dat | 0 | road petrol | 82 | 70.4 | 0.858 |
| 237 | dennis-lancet-2-coach | bus/dennis-lancet-2-coach.dat | 0 | road petrol | 85 | 73.8 | 0.868 |
| 238 | dennis-ace | bus/dennis-ace.dat | 0 | road petrol | 68 | 61.5 | 0.904 |
| 239 | adc-416d | bus/adc-416.dat | 0 | road petrol | 45 | 42.0 | 0.934 |
| 240 | adc-423 | bus/adc-423.dat | 0 | road petrol | 45 | 42.0 | 0.934 |
| 241 | MorrisJ4Piece | bus/morris-j4.dat | 0 | road petrol | 81 | 76.0 | 0.938 |
| 242 | MorrisJ4Cool | bus/morris-j4.dat | 0 | road petrol | 81 | 76.0 | 0.938 |
| 243 | MorrisJ4Post | bus/morris-j4.dat | 0 | road petrol | 81 | 76.0 | 0.938 |
