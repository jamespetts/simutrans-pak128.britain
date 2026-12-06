---
status: draft
verified: 2026-12-04, after the bimode effective-power failure
---
# Verification protocol for pakset balancing passes

**Covers**: the mandatory gate chain for any pass that changes a `.dat`, `.tab` or
`config/` value; the artifacts each gate produces; the rule that no pass is complete
until every gate passes; and the post-mortem obligations when a defect escapes.

This protocol exists because the 2026-12-04 fuel pass verified data form and engine
arithmetic but did not verify the physical behaviour of each vehicle. The forensic record
is [fuel/forensic-audit-2026-12-04](fuel/forensic-audit-2026-12-04.md).

## 1. The gate chain

A pass runs the gates in this order. A later gate does not run until the earlier gate
passes. No gate may be skipped, sampled or waived without a recorded user direction.

| # | Gate | Question it answers | Artifact | Fails when |
|---|---|---|---|---|
| 0 | Symptom regression | Does the exact reported symptom have a test that fails before the pass and passes after it? | `ai/temp/regression-<name>.md` and a runnable test | The symptom has no test |
| 1 | Evidence | Is every target row a measured or derived value of the field's quantity, with source, grade and conversion? | target CSV and `validate_evidence.py` log | A row lacks evidence or uses a banned proxy |
| 2 | Field semantics | Does the `.dat` key mean what the engine actually reads? Are units, per-mode lists and defaults correct? | `New/ai/field-registry.csv` and `validate_field_semantics.py` log | A key has the wrong unit, list length, default or range |
| 3 | Whole-vehicle physical | Does each vehicle or mode produce the physical behaviour its declared values claim? | fleet physical probe output | Effective power, force, design speed, range/tank, fuel/aux identity or mass identity fails |
| 4 | Comparative and deployment | Do the independent measurements pass, or is each residual a documented measurement boundary? | gate 4 and gate 5 tables | A residual is neither inside its band nor restated with evidence |
| 5 | Documentation | Do the docs state the engine and pakset semantics correctly, and does the pass record state the true status? | updated docs and pass record | A doc contradicts the code or the pass status |
| 6 | Completion | Are all gates green, with no open exception? | `New/ai/fuel/gate-status.md` | Any gate is red, skipped or unrecorded |

## 2. Gate 0: the symptom regression

The symptom that motivates a pass becomes a test **before** any value is changed. For the
fuel pass the symptom was: a bimode shows a much higher cost for electric than diesel. The
required regression test would have run the same bimode over the same distance, speed and
load in both modes and checked:

- the mechanical work is the same;
- the effective power and force are the declared real values;
- the diesel mode reaches the design speed with the intended load;
- the fuel cost ratio is compared with the real vehicle's data, not with the old field values;
- the range and tank are consistent.

That test did not exist. The pass therefore could not detect the failure it was created to fix.

## 3. Gate 2: field semantics

`New/ai/field-registry.csv` is the register of every `.dat` key: `.dat` unit, engine unit,
conversion, default, per-mode or scalar, allowed range, engine consumer and required test.
`New/ai/validate_field_semantics.py` parses every vehicle and checks the registry.

The gate is mandatory because the `.dat` key and the engine field do not always use the same
unit. The `gear` case is the proof: the `.dat` key is a percentage (default 100), the binary
field is 64ths, and `objects/vehicle-fields.md` stated the binary convention as if it were the
`.dat` convention. A pass that reads the prose rather than the writer can multiply a vehicle's
power by the wrong factor.

### 4.2 Acceleration and fuel must imply the same transmission

`[USER-DIRECTION:2026-12-04]` The transmission efficiency implied by the movement model and
the one implied by the fuel charge must agree. The chosen boundary is the **engine or motor
output**, not the rail: `fuel_per_kwh` is per engine/motor kWh, and the engine converts the
rail work to output work through the same `gear`/output ratio used by movement. The movement
model gives `effective rail power = declared power × gear × power_output_ratio`. The fuel
model gives `fuel_per_kwh` per engine/motor kWh. For a diesel engine with a brake-specific
fuel consumption of `BSFC` grammes per shaft kWh and a fuel density of `rho` kilogrammes per
litre:

```
fuel_per_kwh_output = BSFC / rho
fuel = fuel_per_kwh_output × rail_work / transmission
```

At BSFC 200 g/kWh and density 0.835 kg/L, `fuel_per_kwh_output = 239.5 mL per engine kWh`.
At 85 per cent transmission that charges 282 mL per rail kWh; at 50 per cent it charges
479 mL per rail kWh.

The current diesel data pair `gear=50` and `fuel_per_kwh=282` therefore implies two different
transmissions, 50 per cent and 85 per cent. If 50 per cent reproduces the published
acceleration, the fuel figure cannot also be right unless the work used for the charge is not
the work used for movement, or the declared power/force or the resistance is compensating.
This is a blocking forensic finding, not a value to tune.

Every acceleration benchmark is paired with a fuel measurement on the same duty. If the two
imply different transmission efficiencies outside the stated uncertainty, the pass stops and
the cause is traced through the force, mass, resistance, power and fuel fields.

### 3.1 Power and gear convention

`[USER-DIRECTION:2026-12-04]` The `.dat` `power`, `tractive_effort`, `speed` and `weight`
values are the **published numbers**. `gear` and the output ratios are **transmission-loss
model parameters**, set so that the effective power at the rail (or at the wheel for road)
matches the published at-rail/at-wheel figure. Steam is measured at the rail and uses
`gear=100`. Never alter a published power value to compensate for a gear error; correct the
gear. Every mode that uses a gear other than 100 needs a physical register row with the
transmission basis.

**An existing gear value that has been validated by in-game acceleration testing is not
replaced by a theoretical transmission loss without a new in-game acceleration test.** The
50 per cent diesel value is the standing example: the user's earlier in-game tests found it
reproduced the known acceleration, so it may encode the continuous rail rating, the engine
derating and the legacy game physics together. The literal transmission efficiency, the
continuous-power ratio and the legacy calibration are recorded separately in the physical
register. A change is proposed only when the built engine's acceleration fails a published
benchmark or a measured at-rail/at-wheel power proves the effective value wrong.

### 3.2 Cost coherence gate

`[USER-DIRECTION:2026-12-05]` A pass that writes `cost`, `runningcost`, `fixed_cost`,
`max_running_cost`, `upgrade_cost`, an overhaul cost or a config price runs the cost coherence gate
in addition to gates 1 and 2. The gate is
`py -3 New/ai/cost-balancing/validate_traction_maintenance.py`; it exits 1 on a hard failure and
writes nothing. It checks:

1. **Duty identity.** A rail locomotive's `fixed_cost` and life-average `runningcost` encode one
   annual duty: `implied = (fixed_cost x 0.0118893 x 2/3) / (mean_rc x 0.00005208)` must equal the
   measured or class duty within 6 per cent. The method is in
   [vehicle-cost-model](vehicle-cost-model.md); the class bands are in
   [vehicle-cost/mean-annual-distance](vehicle-cost/mean-annual-distance.md).
2. **Wear rebase.** The engine charges the mean of `runningcost` and `max_running_cost`, so the
   mean must equal the whole-life per-km target within 2 per cent.
3. **Upgrade cap.** `upgrade_cost` must not exceed `cost`.
4. **Traction pair.** An electric locomotive's annual maintenance per kW at a common duty must not
   exceed the nearest diesel's by more than 10 per cent. The per-kW basis is required because the
   per-km field carries a duty-dependent share of the standing cost.
5. **Asset family.** A livery section in `New/livery-trains/` must agree with its base object on
   `cost`, `runningcost` and `fixed_cost`; the folder is dormant and the check is a warning.

A cap or a duty rebase is a **derived maximum, not a measurement**. It is written only in a
separate `proposed` proposal file, labelled with the replacing measurement, and needs the user's
direction before it is applied. The defect classes, the applied corrections and the open items are
in [cost-balancing/forensic-electric-diesel-maintenance-2026-12-05](cost-balancing/forensic-electric-diesel-maintenance-2026-12-05.md)
and [consistency-anomalies](consistency-anomalies.md) A14-A23.

## 4. Gate 3: whole-vehicle physical

The engine is the authority. This gate applies to a pass that changes the physics model, a physics
quantity used across objects, or a calibration; the 2026-12-04/05 charge-law pass is the reference
case. The instrument is a fleet probe that iterates every vehicle descriptor and every traction mode
and checks:

1. **Power and force.** Effective power after `gear`, `power_output_ratio` and
   `force_output_ratio` equals the declared rating for the mode, or the physical register
   states why it does not.
2. **Design speed.** The mode reaches its declared speed at its reference load against the
   one resistance force. A mode that cannot reach 95 per cent of its design speed fails.
3. **Range and tank.** `range × reference fuel per km` equals the documented tank capacity,
   or the object declares that the range is the measured quantity and the capacity is derived.
4. **Fuel and auxiliary.** Per-mode lists align; each mode states one fuel form; the auxiliary
   is in the mode's own unit.
5. **Mass.** The live mass is tare plus cargo plus fuel; the reference mass is a reference
   condition, not the live mass.
6. **Drag.** One active coefficient per vehicle; the consist aggregation is the one specified
   for the waytype; the field is in range.

The probe must run on the built pak, not on a Python reimplementation. The Python audit in
`ai/temp/audit_effective_traction.py` is a pre-gate only.

**Vehicle additions and single-object descriptor edits.** Adding a vehicle, or correcting one
vehicle's measured physical descriptors, is not a physics pass and does not require the probe. It
requires: (1) every value sourced and graded; (2) the field-semantics gate with 0 live errors;
(3) a successful build and pak load; (4) a functional in-game check that the object is buyable and
runs in each of its modes. No engine edit may be required to add a vehicle. The probe's scenario
matrix is the regression set for the charge-law class of error and does not grow with every vehicle.
`[USER-DIRECTION:2026-12-05]`

**Implementation status (2026-12-05).** `simutrans-extended-sources/physics_probe.cc` runs a
compiled scenario matrix, not a fleet iteration. For a physics pass the matrix must either cover the
affected classes or the probe must be generalised to a default pass over every powered descriptor
and mode; that generalisation is an engine-side task.

### 4.1 Acceleration benchmark gate

`[USER-DIRECTION:2026-12-04]` Before any transmission-loss value is applied, a sample of at
least eight land vehicles with published acceleration rates is run through the built engine
from a standing start at the benchmark's load and target speed. The engine's measured
0-60 mph or 0-100 km/h time is compared with the published time. The sample must include an
electric multiple unit, a high-speed electric train, a diesel locomotive, a diesel multiple
unit, a bi-mode locomotive, a tram and a road vehicle. It must also include the diesel High
Speed Train in the 2 x Class 43 + 7 Mk3 formation, which is the user's original manual
acceleration test. A value is applied only when the
measured time is inside the stated band or the difference is traced to a documented
measurement boundary. The benchmark table is
`New/ai/fuel/acceleration-benchmarks.csv`; the harness output is
`ai/temp/acceleration-results.csv`. This gate is in addition to the design-speed check, not a
substitute for it.

## 5. The per-vehicle physical register

Every mode whose effective power, force, range or fuel differs from its declared value must
have a row in `New/ai/physical-register.csv`:

```
dat_file, base_name, engine_type, mode, power_kw, tractive_effort_kn,
gear_pct, power_output_ratio_pct, force_output_ratio_pct,
effective_power_kw, effective_force_kn, status, basis, source, test
```

`status` is `approved` only when the basis states why the derating is physical (for example, a
continuous rating or a transmission efficiency) and the source records the measurement. A
row with `status=unreviewed` blocks the gate. This prevents a legacy multiplier from being
copied into a new object without a physical meaning.

## 6. Gate 5: documentation

A doc that states a field's unit or default is part of the data model. It must be checked
against the engine reader/writer, not written from memory. The `objects/vehicle-fields.md`
statement that `gear` uses 64 as 100 per cent is a binary-field statement in a `.dat`-field
document; it must say that the `.dat` key is a percentage with default 100, and that the
binary field stores 64ths.

A pass record may not say "complete", "coherent" or "balanced" while a gate is red. It must
say **blocked** and name the gate.

## 7. Subagent rule

A subagent output is a proposal, not evidence. Before any subagent target row is applied:

1. the orchestrator reads the source and recomputes a sample by hand;
2. the target row passes the evidence gate and the field-semantics gate;
3. the affected vehicle passes the whole-vehicle physical gate;
4. a second source or an engine test confirms any value that changes a declared physical
   quantity.

A subagent's own "completed" message is not a gate.

## 8. Completion status

`New/ai/fuel/gate-status.md` is the single completion record. A pass may be marked complete
only when every gate is `PASS` and no exception is open. An exception requires:

- the user's explicit direction;
- the gate it waives;
- the owner;
- the reason;
- the review date.

An exception is not a pass. The status remains `BLOCKED` until the exception is closed or the
user accepts the residual in writing.

## 9. Post-mortem obligation

When a defect escapes a gate, the pass stops. The response is:

1. record the defect and the exact user-visible symptom;
2. find the gate that should have caught it and prove why it did not;
3. add or repair that gate before any further value is applied;
4. audit the whole class of defect across the pakset, not only the object that exposed it;
5. record the audit in the knowledge base and update the gate status.

The 2026-12-04 bimode failure is the first case under this protocol. Its post-mortem is
[fuel/forensic-audit-2026-12-04](fuel/forensic-audit-2026-12-04.md).
