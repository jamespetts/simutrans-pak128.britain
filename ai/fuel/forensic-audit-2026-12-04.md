---
status: draft
verified: New working tree @ 2026-12-04; engine ex-15 working tree; calibration harness run 2026-12-04
---
# Forensic audit of the 2026-12-04 fuel and physics pass

**Covers**: the methodological failure behind the 2026-12-04 pass, the concrete defects
found so far, the fields and code paths still under audit, and the tests that must exist
before the pass can be called complete.

## 1. Executive finding

The pass verified that the data files were well formed and that the engine's arithmetic was
internally consistent. It did not verify that each vehicle's data produce the physical
behaviour the data claim. The acceptance gates were schema and arithmetic gates; the fleet's
physical behaviour was not a gate.

That is the fundamental methodological failure. It allowed a bimode locomotive whose diesel
mode cannot reach its design speed with a loaded train to pass every evidence and build gate.

## 2. The test that was missing

`simutrans-extended-sources/ai/ex-15/fuel-physics-completion.md` section 3 item 3 requires:
"Every vehicle moves. Every powered vehicle reaches its design speed with its installed power
under the physical resistance."

No such test existed for the fleet:

- `physics_probe.cc` checks the identity of force, work, charge, mass and drag on a scenario
  matrix. It does not iterate every vehicle descriptor and mode.
- The 18 comparative checks use fixed formations. None uses a bimode.
- `verify_fuel_pass.py` checks field presence and the one-fuel-form rule, not power, force,
  range or design speed.
- `validate_evidence.py` checks grade, basis, source and schema, not the physical effect of
  the value.
- `dat_pass.py` reports how many fields changed, not what the changes do to the vehicle.

The missing test is a **fleet-wide effective-traction and design-speed test**: for every
powered mode, compute the effective power and force after `gear`, `power_output_ratio` and
`force_output_ratio`, and solve the equilibrium speed against the object's own resistance at
its reference load.

## 3. Finding A: the effective power is not the declared power

The `.dat` `gear`, `power_output_ratio` and `force_output_ratio` keys are percentages.
`vehicle_writer.cc` parses `gear` with a default of 100 and writes
`(gear * 64) / 100` into the binary field. The engine then computes:

```
effective power = power × gear / 100 × power_output_ratio / 100
effective force = tractive_effort × gear / 100 × force_output_ratio / 100
```

The documentation `New/ai/objects/vehicle-fields.md` says "gear multiplies power and tractive
effort, with 64 meaning 100 percent". That statement describes the binary field, not the
`.dat` key. The `.dat` key is a percentage. The mismatch is a documentation trap.

The audit of 1,588 powered modes found:

- **1,080 modes** carry a `gear` or output-ratio multiplier below 100 per cent;
- **1,041 modes** therefore have an effective force below the declared `tractive_effort`.

The pakset convention is systematic:

| Traction | Modes | Most common `gear` |
|---|---:|---:|
| steam | 396 | 100 (394 modes) |
| electric | 274 | 80 (228 modes) |
| diesel | 288 | 50 (231 modes) |
| petrol | 164 | 50 (102 modes) |
| turbine | 87 | 100 (all) |
| bio | 26 | 20 to 57 |

The convention may represent a continuous rating, a transmission loss, or a legacy tuning
factor. The pakset has no register that states which. The engine note says `gear` is a legacy
combined multiplier and a new pak should leave it at 100 and use the output ratios. The bimode
objects do the opposite.

## 4. Finding B: the Class 99 diesel mode cannot do its job

The Class 99 data sheet gives 6,170 kW electric at the wheel, 1,790 kW diesel at the shaft,
500 kN starting tractive effort, 120 km/h and 113 t. The `.dat` carries those figures, but
`gear=80,50` gives:

| Mode | Declared power | Effective power | Declared TE | Effective TE |
|---|---:|---:|---:|---:|
| electric | 6,170 kW | 4,917 kW | 500 kN | 398 kN |
| diesel | 1,790 kW | 895 kW | 500 kN | 250 kN |

The diesel engine at the rail should be about 1,521 kW after the 0.85 transmission, not
895 kW. The electric at the wheel should be 6,170 kW, not 4,917 kW.

The calibration harness run with the Class 99 and 30 container wagons over 300 km at an 80
km/h target shows the consequence:

| Mode | Peak speed | Journey time | Work kWh/km |
|---|---:|---:|---:|
| electric | 80.00 km/h | 226.3 min | 14.91 |
| diesel | **68.43 km/h** | 267.0 min | 13.22 |

The diesel mode cannot reach the target speed and is 18 per cent slower over the route. The
fuel charge at a given work is coherent; the vehicle cannot perform the duty that the charge
is supposed to represent.

### 4.1 The separate livery-train folder is fully deprecated

`New/livery-trains/` held per-livery `.dat` variants such as `BR-Class43(FGW1)` and
`LNER-A4(Silver)`. It is **fully deprecated** `[USER-DIRECTION:2026-12-04]`: it is not in
`New/Makefile`, is not compiled into the pak, and is not an authoritative source. It is not a
live part of the running game.

The field-semantics gate found 31 `gear` values of 300, 320, 350 or 370 in that folder. They
are real data errors and would be catastrophic if the folder were compiled, but they are not
live. They are recorded separately from the live errors. `New/ai/fuel/gate-status.md` keeps
the live and dormant counts apart; the live rail drag count is 2,391 and the live land
auxiliary count is 1,543, excluding the 124 and 33 rows for this folder.

## 5. Finding C: the bimode range is not the real tank

The Class 99 has a 3,000-litre diesel tank. At the reference charge of 746 mL/km, that is
4,020 km, but the object carries `range=1,013`, derived as 3,000 litres divided by the
2,961 mL/km service rate. The engine derives the tank capacity as `range × reference fuel per
km`, so it models a 756-litre tank. The Class 93 has the same class of defect. This is an engine
range-model gap as well as a data defect: `range` cannot be both the physical tank endurance at the
light reference condition and the service range with a train.

## 6. Finding D: the electric efficiency classification is inconsistent

The 2026-12-03 pass assigned `fuel_per_kwh` by voltage and era. Several DC third-rail EMUs
carry the AC value 1,316 Wh/kWh instead of the DC value 1,136 Wh/kWh:

| File | Object | `fuel_per_kwh` | Expected DC value |
|---|---|---:|---:|
| `trains/br-375.dat` | BR-375Front | 1,316 | 1,136 |
| `trains/br-376.dat` | BR-376Front | 1,316 | 1,136 |
| `trains/br-378.dat` | BR-378Front | 1,316 | 1,136 |
| `trains/br-379.dat` | BR-379Front | 1,316 | 1,136 |
| `trains/br-387.dat` | BR-387Front | 1,316 | 1,136 |
| `trains/br-465.dat` | BR-465Front | 1,316 | 1,136 |

The same file family shows the inconsistency directly: `br-375.dat` carries 1,316 while
`br-375-dual-voltage.dat` carries 1,136 for the same physical class. The Class 357 was
corrected to 1,136 during this session, but the audit has found at least six more classes
with the same AC/DC assignment error. The exact count needs a voltage register for every
electric class.

## 7. Finding E: the gates that declared the pass complete

The pass document reports 10 of 18 comparative checks and lists the residuals as
measurement-boundary or model-limitation cases. That is true for those eight rows. It is not
a statement that the fleet's physical data are correct. The bimode defect was outside all
of the following:

- the 18 checks (no bimode formation);
- the physics probe (no bimode scenario);
- the evidence gate (the `.dat` rows have grade, basis and source);
- the build gate (the pak compiles and loads);
- the fuel verifier (the fuel forms are present and exclusive).

The pass should not have been called complete without the fleet-wide physical test. The
claim "bimode is coherent" in `pass-2026-12-04.md` section 3.1 is withdrawn pending the fix.

## 7A. Finding F: movement and fuel imply different transmissions

The movement model and the fuel charge currently use different transmission assumptions.

For diesel, the movement model applies `gear=50` to the declared engine power. The fuel field
`fuel_per_kwh=282` is derived from a 200 g/kWh brake-specific fuel consumption at 0.835 kg/L
and a **0.85** transmission:

```
200 / 0.835 / 0.85 = 281.8 mL per rail kWh
```

If the movement transmission is 50 per cent, the fuel per rail kWh would be:

```
200 / 0.835 / 0.50 = 479.0 mL per rail kWh
```

The pair `gear=50` and `fuel_per_kwh=282` therefore implies 50 per cent transmission for
movement and 85 per cent for fuel. They cannot both be right unless the work used for the
charge differs from the work used for movement, or another field (power, force, mass,
resistance) is compensating.

For electric, the same class of mismatch exists: `fuel_per_kwh=1,316` implies 76 per cent
line-to-rail, while `gear=80` implies 80 per cent motor-to-rail. The two are 5 per cent apart;
the bimode and the electric fleet need one boundary and one transmission.

This is the deeper issue behind the user's observation that 50 per cent may reproduce
acceleration while the fuel calibration assumes 85 per cent. The response is the paired
acceleration-and-fuel test in [verification-protocol](../verification-protocol.md) section
4.2, not a change to either value in isolation.

## 8. What is not invalidated

- The work-based charge equation is the correct form: specific consumption × positive work +
  auxiliary × time.
- The old Class 99 electric 40,592 Wh/km and Class 93 17,841 Wh/km were a genuine data error;
  they are gone, and the current `fuel_per_kwh` is per unit of work.
- The cross-mode work identity holds: the same Class 99 does the same mechanical work in both
  modes to within 0.1 per cent.
- The `fuel_per_kwh` values are still estimates, not measurements; the 0.76 electric
  efficiency and 200 g/kWh diesel BSFC are class tokens and full-load points.

## 9. Audit matrix still to complete

| Area | Check | Status |
|---|---|---|
| Power, TE, gear, output ratios | effective vs declared; design speed at reference load | finding A/B; fleet-wide engine test pending |
| Range and tank | `range × reference fuel per km` vs documented tank | finding C; all range rows pending |
| Electric voltage and efficiency | class voltage register vs `fuel_per_kwh` | finding D; full register pending |
| Diesel BSFC and part load | full-load vs service BSFC; HVO price | open |
| Fuel and auxiliary per-mode lists | length, order, unit, zero/absent | pending |
| Rolling resistance | vehicle-only vs total; way base double count | road corrected; rail pending |
| Air resistance and water resistance | field meaning, range, load scaling | initial pass; fast-ferry gap |
| Aircraft altitude, ground fuel, fuel mass | real climb, reference sector, tank load | check 18 open |
| Engine code | writer/reader percent conversions, fuel mass, range, charge | gear path found; rest pending |
| Harness | formations, mass, aux, regen, reference conditions | bimode case added; broader audit pending |
| Documentation | field semantics, pass claims, stale docs | `vehicle-fields.md`, `pass-2026-12-04.md` pending |

## 10. Required remediation

1. Add a fleet-wide engine test that iterates every descriptor and mode and checks effective
   power, effective force, design speed at reference load, fuel/aux list alignment and the
   reference-fuel/tank identity. This is the gate that was missing.
2. Build a per-vehicle physical register: gross or at-rail power, continuous rating,
   transmission, `gear` meaning, output ratios, reference mass/speed, tank capacity. No
   vehicle enters the pakset without a row.
3. Fix the bimode objects: `gear=100` for electric and battery, `power_output_ratio=85` for
   diesel, `force_output_ratio=100` to keep the 500 kN starting effort; then re-run the
   loaded design-speed test. The real power, TE, mass, speed and tank remain the Stadler
   figures.
4. Fix the range model: make tank capacity the primary quantity for a measured tank, or
   store a service reference mass and speed per mode. The current `range × light reference`
   derivation cannot represent a 3,000-litre tank and a loaded service range at once.
5. Audit every electric class against its voltage and drive era; correct the DC EMUs.
6. Audit every field changed in the 2026-12-03 and 2026-12-04 passes against the engine
   semantics, not only the evidence schema.
7. Add a regression test for the original symptom: a bimode at the same duty in both modes,
   with the real Class 99 data, checking effective power, speed, fuel cost and range.

## 11. Status

This audit is not complete. Findings A to D are established. Findings E and the matrix in
section 9 are the remaining work. The pass document `pass-2026-12-04.md` must not be treated
as a completion record until the fleet-wide test exists and passes.
