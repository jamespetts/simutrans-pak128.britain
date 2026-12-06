---
status: draft
verified: 2026-12-05, fleet gear fix, DC third-rail fix, Class 88/93 tests and the tank audit
---
# Transmission and range root cause

**Covers**: the two defects behind the Class 99 gate failures and their extent across the pakset: the
movement multiplier (`gear` / `power_output_ratio` / `force_output_ratio`) and the fuel load and tank
derivation. The fleet gear fix is recorded in [pass-2026-12-04](pass-2026-12-04.md) section 3.6 and
section 6 below; the Class 99 in section 3.5; the completion record is [gate-status](gate-status.md).

## 1. Terms

- **Power basis** is the measurement point of a published `power` figure: at the rail, at the wheel,
  at the motor shaft, or at the engine shaft. The `.dat` `power` value is always the published
  figure, and its basis is recorded per mode in `New/ai/physical-register.csv` column `power_basis`.
- **Transmission factor** is the fraction of the declared power or force that reaches the rail or
  wheel of the model: `gear/100 × power_output_ratio/100` for power and
  `gear/100 × force_output_ratio/100` for force.
- **Literal transmission** is the physical driveline efficiency from the power basis to the rail or
  wheel: 85 per cent for a diesel-electric chain, 95 per cent for an electric final drive, 100 per
  cent when the published figure is already at the rail or wheel.
- **Service calibration** is a multiplier below the literal transmission that reproduces an
  in-service acceleration. It is a game calibration, not a physical loss.
- **Reference fuel per km** is the engine's `get_reference_fuel_per_km(mode)`: the fuel a mode burns
  per kilometre at the vehicle's own reference mass (the full loading weight unless
  `fuel_ref_weight` is set) and its design speed, on level track. It is the rate the engine uses to
  size the tank and the fuel loaded for a leg.
- **Service rate** is the fuel a mode burns per kilometre on its intended duty, with its train, at
  its working speed. It is the rate at which the 2026-11-30 range pass computed every `range`.

## 2. Root cause 1: `gear` carried a service calibration, not the transmission

`descriptor/vehicle_desc.cc` builds the movement tables as:

```
g_power = power x gear x power_output_ratio / 64
g_force = tractive_effort x gear x force_output_ratio / 64
```

The same `gear x power_output_ratio` divides the fuel charge in
`vehicle_t::calc_fuel_consumption`. One field therefore set the effective power, the effective force
and the fuel boundary.

The project rule ([verification-protocol](../verification-protocol.md) section 3.1) requires the
effective power at the rail or wheel to equal the published at-rail/at-wheel figure: multiplier 1.00
when the published figure is at the rail or wheel, and the literal transmission when the published
figure is a shaft rating. The pakset instead applied a type-wide value: diesel 50, electric 80,
steam 100.

At the audit date, measured against the register's own `power_basis`, **1,035 of the 1,593 powered
modes failed that identity** (1,037 before the Class 99 fix):

| Basis | Modes | Required multiplier | Applied then | Effective as a share of the required |
|---|---:|---:|---:|---:|
| Engine shaft (diesel and petrol) | 589 | 0.85 | 0.50 | 58.8 per cent |
| Motor shaft (electric) | 443 | 0.95 | 0.80 | 84.2 per cent |
| At rail (Class 88, Class 93 electric) | 2 | 1.00 | 0.80 | 80.0 per cent |
| Motor shaft (a test row) | 1 | 0.95 | 0.80 | 84.2 per cent |

The fleet fix in section 6 applies the literal transmission to every registered mode. The register
now reports 0 mismatches beyond the two measured calibrations, and
`New/ai/fuel/audit_power_basis.py` regenerates the check.

### 2.1 The Class 99: the proven case

The Class 99 is the case where the published basis is unambiguous and the design duty failed:

- The electric mode declares 6,170 kW, the Stadler data sheet's at-wheel figure.
- The diesel mode declares 1,790 kW, the Cummins QSK50 shaft rating; the at-rail figure is
  1,790 x 0.85 = 1,521.5 kW.
- The published starting tractive effort is 500 kN on both modes.

The object carried `gear=80, 50`, copied from `New/trains/br-cl73.dat`; the evidence record states
that origin ([vehicle-cost/class93-class99-evidence](../vehicle-cost/class93-class99-evidence.md)).
With those values the model delivered 4,936 kW and 400 kN electric, and 895 kW and 250 kN diesel.
The diesel fuel rate was nevertheless derived with the 0.85 transmission: the movement and the fuel
used two different transmissions on one object, the finding
[verification-protocol](../verification-protocol.md) section 4.2 records.

The built engine, 300 km level route at 80 km/h with 30 container wagons (1,346 t):

| Value | Diesel peak speed | 300 km time | 0-80 km/h |
|---|---:|---:|---:|
| `gear=50` (copied) | 68.43 km/h | 266.96 min | not reached in 400 km |
| `gear=100`, `power_output_ratio=85` | **80.00 km/h** | 227.46 min | 451.538 s |

The electric mode also reaches 80.00 km/h and gives 78.003 s for 0-80 km/h with the same load. The
fix is applied: `gear=100, 100`, `power_output_ratio=100, 85`, and `fuel_per_kwh=1316, 240`,
reconverted from the measured rail values 1,316 Wh and 282 mL per rail kWh. The charge per rail kWh
is unchanged; the hand check reads 1.0063 electric and 1.0001 diesel.

### 2.2 Why the gates did not catch it

- The whole-vehicle physical probe checks design speed on 132 sampled formations at tare mass. The
  Class 99 passes at tare, solo, in both modes; it fails only with its design train. The protocol
  had no per-class reference load, so a tare-only check could not catch a power shortfall.
- The tare pre-gate in [land-transmission-audit](land-transmission-audit.md) section 10 flags 380
  powered land modes; 243 are non-steam and non-bio. The Class 99 is not among them because it
  passes at tare.
- The fuel comparative checks read the charge per rail kWh, which the gear preserves exactly. A
  gear error changes the movement and the fuel per kilometre on gradients and acceleration, but not
  the specific charge, so the fuel gate passed while the vehicle was underpowered.
- The physical register marked 1,056 rows `retained` on a class-wide statement that the gear was an
  in-game-validated calibration. The statement is recorded per row, but the test behind it is not,
  and for the Class 99 it was false: the value had been copied.

## 3. Root cause 2: the fuel load and tank are sized by the light reference rate

### 3.1 The two rates

A vehicle burns fuel at two different rates, and the engine uses one of them where it needs the
other.

- The **service rate** is the fuel a mode burns per kilometre on its intended duty: its train, its
  load, at its working speed. For the Class 99 diesel that is 2,961 mL/km, derived from the shaft
  power at 120 km/h and the 0.85 transmission.
- The **reference rate** is `vehicle_desc_t::get_reference_fuel_per_km`: the fuel per kilometre at
  the vehicle's own reference mass (its tare plus payload, or `fuel_ref_weight` where set) and its
  design speed, on level track. For the Class 99 diesel it is 746 mL/km.

The 2026-11-30 range pass set `range = usable_fuel_capacity / fuel_per_km`, and `fuel_per_km` was
the service rate ([cost-balancing/range-replenishment-pass-2026-11-30](../cost-balancing/range-replenishment-pass-2026-11-30.md)).
The one-force engine derives the tank as `range x reference_rate`, and it sizes the fuel loaded for
a leg as `reference_rate x leg_length` plus reserves (`vehicle_t::refuel_for_leg`). So the same
`range` value stands for the service endurance, but the engine converts it to capacity and to leg
fuel with the light reference rate. For the Class 99 the two rates differ by a factor of 3.97.

### 3.2 What that does in the game

For the Class 99, `range=1,013` (the correct service endurance: 3,000 litres / 2,961 mL/km):

- the tank capacity is `1,013 x 746 = 756 litres`, not 3,000;
- the fuel loaded for a 1,013 km leg is `746 mL/km x 1,013 km = 756 litres`, capped by the same
  tank;
- at the service rate, 756 litres lasts 255 km, so the vehicle runs the last 758 km of the leg with
  the fuel mass at zero;
- the charge is by work, not by tank, so the fuel cost is right. The vehicle is not stopped when the
  mass reaches zero; the mass clamps at zero and it continues.

The capacity and the leg fuel are therefore the same number, and both are wrong by the ratio of the
reference to the service rate. Changing `range` alone cannot fix it: raising `range` to 4,021 km to
model 3,000 litres also raises the refuelling interval to 4,021 km and the leg fuel to 3,000
litres, and the vehicle then runs 3,008 km dry instead of 758.

### 3.3 The extent

The engine dump joined to the pre-recalibration `fuel_per_km` in the `HEAD` tree, for the 1,080 land
fuelled modes with a range (output `ai/temp/tank-audit.csv`, regenerated by
`New/ai/fuel/audit_tank.py`):

| Modelled tank / capacity the range pass used | Modes |
|---|---:|
| within 10 per cent | 102 |
| 10 to 25 per cent off | 158 |
| 25 to 100 per cent off | 784 |
| more than 100 per cent off | 36 |

The median ratio is 0.641, the minimum 0.037 and the maximum 2.978. 978 of the 1,080 modes are
outside 10 per cent.

### 3.4 The significance

The fuel is part of the live mass, but on land the moving mass is dominated by the vehicle and its
train. The correct and modelled fuel masses for representative vehicles, with the error expressed as
a share of the formation mass used in the comparative checks:

| Vehicle | Tare (kg) | Correct fuel (kg) | Modelled (kg) | Fuel of tare | Fuel of formation | Error of formation |
|---|---:|---:|---:|---:|---:|---:|
| Class 66 diesel locomotive | 126,000 | 6,832 | 1,318 | 5.4% | 0.50% | +0.41% |
| LMS Black Five (coal only) | 72,000 | 9,095 | 4,333 | 12.6% | 2.44% | +1.28% |
| Class 99 diesel locomotive | 113,000 | 2,505 | 637 | 2.2% | 0.19% | +0.14% |
| Routemaster bus | 7,470 | 110 | 102 | 1.5% | 1.05% | +0.08% |
| 40 t articulated lorry | 12,000 | 313 | 157 | 2.6% | 0.78% | +0.39% |
| Sanspareil, 1829 locomotive | 4,800 | 1,032 | 105 | 21.5% | 21.5% (solo) | +19.31% |

The formations are those of the comparative checks: Class 66 with 30 containers 1,359 t, Black Five
with 7 coaches 372 t, Class 99 with 30 containers 1,346 t, Routemaster 10.5 t, lorry 40 t. The
Sanspareil is shown alone because its formation mass is its own. The performance effect of the
error is the last column: 0.08 to 1.28 per cent of the moving mass for the vehicles in the checks.
The 19.31 per cent maximum is a 4.8 t 1829 locomotive with a 1 t bunker running alone. No
acceleration or design-speed gate changes at the smaller magnitudes.

**Steam is coal only in the model.** The pakset records no tender water capacity and no water range
([cost-balancing/range-steam-research](../cost-balancing/range-steam-research.md) section 1), so the
engine captures the coal part of the historical fuel-and-water load. The tank error changes the
modelled coal from 12.6 to 6.0 per cent of a Black Five's tare, inside the range of coal loads the
class carried. The historical mass effect was larger than the model's because water is absent; that
is a model gap, not a tank defect.

**Aircraft are the case where fuel mass dominates.** The 747-400's take-off fuel is a large share of
its mass, which is why its comparative check is sensitive to the fuel load and why the land figures
above do not carry over.

The tank defect's significance is therefore in the refuelling state and the data identity, not in
performance. The fuel bill is right. `range x reference_rate` does not equal the documented capacity
for 978 of 1,080 modes, which is the evidence behind the gate-3 residual in
[gate-status](gate-status.md) section 5.

### 3.5 The interface gap

`range x reference_rate` cannot equal a measured tank when the service rate differs from the
reference rate, and the engine has no capacity-primary field. Resolving it needs an engine change:
a `tank_capacity` field, and a leg fuel load and refill sized by the tank or by the service rate
rather than by the light reference rate. The pakset cannot state both a measured tank and the
service range with the current interface. The completion record accepts this as an engine-model
residual with a review date.

## 4. Remote implications

1. **Movement.** The fleet fix applies the literal transmission to every registered land mode. Two
   classes keep a measured service calibration in `power_output_ratio` (road passenger diesel
   0.6512, trolleybus 0.798). The acceleration benchmarks pass: HST 1.081 and 0.992, Class 390
   1.145, trolleybus 1.030, Atlantean 0.961, and the Class 99 reaches 80.00 km/h at 30 containers.
2. **Fuel per kilometre.** The charge per rail or wheel kWh is the measured figure and is
   preserved. The comparative checks move because the higher power raises the speed and the drag
   work on their fixed-distance proxies; each residual is classified in
   [gate-status](gate-status.md) section 4.
3. **The fuel boundary's meaning.** `fuel_per_kwh` is per real engine or motor output kWh for every
   class whose factor is the literal transmission. For the two calibrated classes the stored value
   is per model output kWh: it is the measured value multiplied by the calibration, and it is not a
   brake-specific fuel consumption. The register and [fuel-consumption](../fuel-consumption.md)
   record this.
4. **Fuel load and tank.** Every fuelled land mode loads fuel and sizes its tank with the light
   reference rate while burning at the service rate. The modelled tank is outside 10 per cent of the
   range-pass capacity for 978 of 1,080 modes; the resulting performance effect is 0.08 to 1.28 per
   cent of the moving mass for the comparative formations. Section 3.
5. **Refuelling interval.** The `range` field is the service endurance and also the replenishment
   interval. The engine loads the light-reference fuel for the leg, so a vehicle empties its tank
   early in the interval and runs the rest with zero fuel mass. The cost is unaffected; the mass
   state and the displayed fuel state are wrong.
6. **Any future gear change forces a fuel re-conversion.** The charge divides by
   `gear x power_output_ratio`, so a gear or ratio change without a fuel re-conversion changes the
   charge. There is no engine or validator guard; the `.dat` comment is the only marker.

## 5. Decisions

The pass was completed on 2026-12-05 with the range and tank interface and the constant specific
consumption accepted as engine-model residuals ([gate-status](gate-status.md) section 5). The
decisions recorded there:

1. **Range and tank interface.** Accepted as a residual: the engine has no capacity-primary field;
   the performance effect is 0.08 to 1.28 per cent of the moving mass for the comparative
   formations. The pakset changes when the engine gains the field are the `range` values of the
   modes whose tank is measured, the Class 99 first.
2. **Comparative check duty.** The 18 checks are recorded with each residual classified as a
   measurement boundary or a model limitation; the five model-limitation cases are accepted with
   the constant-consumption residual.
3. **The two measured calibrations.** Road passenger diesel 0.6512 and trolleybus 0.798 are applied
   and recorded against their road tests; a further road test would replace them.

## 6. What is applied

### 6.1 The fleet gear fix

[land-gear-literal-targets.csv](land-gear-literal-targets.csv) holds 3,135 applied rows for 1,045
objects in 630 files, covering every registered land mode whose multiplier was not the literal
transmission. The rule, generated by `New/ai/fuel/apply_literal_gear.py` and recorded by
`New/ai/fuel/record_literal_gear.py`:

| Basis | Gear | power_output_ratio | Modes |
|---|---:|---:|---:|
| Rail or wheel published figure | 100 | 100 | 2 |
| Motor shaft (electric, London Underground, tram) | 95 | 100 | 380 |
| Engine shaft, diesel-electric | 85 | 100 | 107 |
| Engine shaft, diesel-hydraulic | 82 | 100 | 23 |
| Engine shaft, diesel-mechanical (DMU and narrow gauge included) | 88 | 100 | 41 |
| Road gearbox (diesel and petrol) | 88 | 100 | 253 |
| Linear motor (maglev) | 100 | 100 | 21 |
| Road passenger diesel, measured calibration | 88 | 74 (0.6512) | 163 |
| Trolleybus, measured calibration | 95 | 84 (0.798) | 64 |

`fuel_per_kwh` is reconverted by `new_factor / old_factor` for every changed mode, so the charge per
rail or wheel kWh is preserved. The physical register's 1,056 rows across the 1,045 objects are
`approved` and carry the old and new factors in their `test` column;
`New/ai/fuel/audit_power_basis.py` reports 0 mismatches beyond the two calibrations.

**The two calibrations are measured, not retained by default.** The 1969 Leyland Atlantean PDR2/1
road test (15 t gross, 0-30 mph in 27.9 s) gives 26.807 s at 0.6512 (0.961); the literal 0.88 gives
23.511 s, outside the band. The 1949 Sunbeam F4.SD road test gives 6.592 s for 0-20 mph at 0.798
against the comfort-limited 6.4 s (1.030); the literal 0.95 gives about 5.3 s. The calibration
applies to the class each test covers.

### 6.2 The Class 99

`gear=100, 100`, `power_output_ratio=100, 85`, `fuel_per_kwh=1316, 240`. The diesel mode reaches
80.00 km/h with 30 container wagons (68.43 before) and the 0-80 km/h times are 451.538 s diesel and
78.003 s electric. Target rows: [class99-transmission-targets.csv](class99-transmission-targets.csv).

### 6.3 The DC third-rail classes

The six plain third-rail DC classes (375, 376, 378, 379, 387, 465) now carry 1,079 Wh per
motor-output kWh, from the measured 1,136 Wh per rail kWh x 0.95: 22 rows in six files,
[dc-third-rail-targets.csv](dc-third-rail-targets.csv). The dual-voltage Class 375 and the Class 357
already carried the DC value.

### 6.4 The Class 88 and Class 93

The fleet fix applied the literal 4,000 kW at rail to both and reconverted their fuel (Class 88
1,316 Wh; Class 93 1,316 Wh, 941 Wh battery unchanged and 240 mL per output kWh). The engine, solo
at design speed over 100 km, gives Class 88 160.00 of 160 km/h; Class 93 electric 176.95 of 177,
diesel 170.52 (96.3 per cent) and battery 100 of 100. No loaded published duty exists for either
class, so the tare design-speed test is the recorded evidence. The old candidate rows in
`land-transmission-targets.csv` are `withdrawn` because the fleet record supersedes them.

### 6.5 What the fixes changed

The acceleration benchmarks after the fixes: HST 210.718 s (1.081), HST at 364 t 193.359 s (0.992),
Class 390 75.586 s (1.145), trolleybus 6.592 s (1.030), Atlantean 26.807 s (0.961). The engine
identity probe passes 2,398 checks (2,316 pass, 0 fail, 82 not applicable). Fuel coverage has 0
failures and the field-semantics gate 0 live errors and warnings.

The 18 comparative checks record 6 outright passes (2, 10, 14 on its steady-state restatement, 15,
16, 17), 7 documented measurement boundaries and 5 model limitations; the classification is in
[gate-status](gate-status.md) section 4. The tank result is unchanged by the gear fix, because the
reference fuel per km is preserved by the reconversion: 102 of 1,080 modes within 10 per cent,
median 0.641.
