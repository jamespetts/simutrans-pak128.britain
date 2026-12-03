---
status: draft
verified: New ex-15 @ b5127b02f plus the working tree; simutrans-extended ex-15 @ 57e06b3232
  plus the working tree
---
# Fuel calibration specification

**Covers**: calibration of `fuel_per_km`, `calibration_speed`, `cut_off_speed` and the optional
rated-flow and regenerative-braking values on fuelled vehicles in `New/`.

The engine formula, descriptor defaults, migration behaviour and acceptance tests are specified in
`simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md`. The field definitions and evidence
rules are [fuel-consumption](../fuel-consumption.md) and
[evidence-standards](../evidence-standards.md). The consistency rule is
[consistency-equilibrium](../consistency-equilibrium.md).

**Status**: planned. No pakset value is authorised by this document. The engine implementation and
the charge-preserving migration tests precede any calibration pass.

## 1. Calibration objective

The pakset supplies one intrinsic ordinary-running calibration per vehicle and Traction Mode. A
vehicle keeps that calibration across passenger, freight, stopping, long-distance, loaded and graded
work. Current operating conditions determine the charge through the engine's Reference Physical
Speed and Full Output branch.

A measured service average is evidence for an empirical ordinary-running coefficient. It is not a
direct measurement of rated full-output fuel flow, and it does not need to be assigned to an invented
reference duty.

The calibration must preserve:

- agreement with available evidence within its uncertainty;
- common mechanical work between comparable Traction Modes;
- sensible responses to gross load, gradient and Full Output;
- relative vehicle-choice and electrification incentives;
- a reproducible derivation and an explicit uncertainty for every estimated value.

## 2. Quantities and fields

For each Traction Mode:

```text
H = fuel_per_km x calibration_speed
R = resolved rated fuel flow
C = cut_off_speed
```

`H` is the empirical ordinary-running coefficient. `R` is fuel per simulated hour at Full Output.
The engine's Reference Physical Speed (`V_ref`) is calculated from the consist, current gross load,
current gradient and a fixed Reference Traction Mode for each powered vehicle. It is not a pakset
field and does not follow the Active Traction Mode.

The engine charges, per kilometre at current speed `v`:

```text
Full Output:       R / v
Ordinary Running:  min(R, (H / V_ref) x max(v, C)) / v
```

The rated-flow cap prevents Ordinary Running from exceeding `R` per hour.

### Existing fields

- `fuel_per_km` and `calibration_speed` jointly define `H`. Changing either while holding `H` fixed
  changes the displayed source rate but not the planned charge.
- `cut_off_speed=0` supplies no minimum moving hourly flow. A nonzero value retains the existing
  cutoff behaviour subject to the rated-flow cap.
- Omitted `fuel_per_km`, `calibration_speed` or `cut_off_speed` retain the existing zero defaults.
  A zero `fuel_per_km` remains correct for unpowered vehicles and other deliberately zero-fuel
  objects.

### Optional rated-flow override

`fuel_rated_per_hour` is fuel units per simulated hour: ml/hour, g/hour or Wh/hour according to the
mode. It accepts one value for every mode or one value per mode in `engine_type` order.

If the key is omitted, the engine resolves:

```text
R = H
```

This is the legacy estimate and preserves the existing Full Output rate. It is not evidence of a
measured rating. For a powered mode, `H` and resolved `R` are either both zero or both greater than
zero. An unpowered mode has both zero.

General derivations from power and technology-specific efficiency belong in the calibration tooling.
An optional override is written only where a vehicle-specific derivation or measurement is reviewed;
it is not a second hand-edited source of a general relationship.

### Regenerative-braking fields

- `regenerative_braking`: `0` or `1`, default `0`;
- `regenerative_braking_efficiency`: integer percentage `0..100`, default `0`.

Each key accepts one value for every mode or one value per mode. A mode with
`regenerative_braking=1` must declare an efficiency greater than zero. Only `electric` and `battery`
modes may declare the capability. A multi-mode vehicle can regenerate in one mode and not another.

`H` and `R` are gross consumption before regeneration. A net service measurement from a capable
vehicle must not be treated as gross consumption while also applying a separate Regeneration Credit.
Where the gross/net split is unknown, the efficiency and resulting credit are bounded estimates with
an approval record under [evidence-standards](../evidence-standards.md).

## 3. Ordinary-running calibration

### Existing baseline

The first migration keeps every existing `fuel_per_km`, `calibration_speed` and `cut_off_speed`
value and omits every new key. For a single-mode vehicle with unchanged Reference Physical Speed
inputs, the planned formula then reproduces the current continuous charge.

This is a compatibility baseline, not acceptance of every existing value. A cutoff at or above the
reference `V_ref` is reviewed separately because it does not have the ordinary below-cap migration
behaviour. The first calibration report records the current predicted charge and its evidence grade
before proposing a change.

### Service evidence

Where a source gives MPG, fuel per mile, electrical energy per vehicle-mile, fuel per day at a stated
speed, or a comparable total:

1. Convert the observation to the mode's fuel unit using the existing sector document.
2. Record the source's stated speed, load and operating conditions where available.
3. Where the source does not state complete conditions, evaluate a plausible operating envelope
   rather than inventing a reference duty.
4. Treat the result as an estimate of the empirical ordinary-running coefficient, with the source
   conditions and uncertainty recorded.
5. Do not apply a stop-spacing refit formula to a service average. Stop-start services need not have
   the same consumption per kilometre as the service from which an average was measured.

An observation is consistent with the model when it lies within the predicted range for the
operating conditions that the source can plausibly cover. An observation outside that range enters
the anomaly protocol in [consistency-equilibrium](../consistency-equilibrium.md).

### Rated engineering derivation

Where evidence supports a separate `R`, derive it once in the calibration table:

```text
liquid fuel:  rated ml/hour = 1000 x power_kW x BSFC_g_per_kWh / density_g_per_litre
electric:     rated Wh/hour = 1000 x power_kW / efficiency
steam:        rated g/hour  = 1000 x power_kW /
                              (calorific_value_kWh_per_kg x efficiency)
```

A documented full-firing rate or a rated thrust-specific fuel consumption can replace the relevant
power formula where it measures the same Full Output condition. The row must identify the mechanical
boundary and state whether transmission, auxiliary loads and `gear` are included. Do not include one
loss twice.

If no rated or class-specific engineering evidence exists, omit the override. The legacy `R = H`
fallback is preferable to an unsupported precise value.

## 4. Multi-mode calibration

For modes that can be compared at the same speed, gross load and gradient, the engine supplies the
same `V_ref`. Ordinary Running therefore has a common mechanical-work invariant when the modes'
ordinary coefficients satisfy the efficiency conversion.

Define `kappa_m` as the effective mechanical energy obtained from one unit of the mode's fuel,
including the unit conversion and documented efficiency chain. For a reference mode `r`, derive:

```text
H_m = H_r x kappa_r / kappa_m
```

Then write:

```text
fuel_per_km_m = H_m / calibration_speed_m
```

This makes `H_m x kappa_m` equal for every comparable mode. The agreement persists as load, gradient
and Active Traction Mode change because `V_ref` is shared, while every compared mode is below its
rated-flow cap. A mode that reaches its cap enters the rated-output-limited regime; report and
validate that transition rather than claiming ordinary-rate agreement beyond it.

Rules:

- Choose the calibration reference mode `r` from the strongest sustained-traction evidence. This
  evidence anchor need not be the engine's Reference Traction Mode used to calculate `V_ref`. Record
  the choice and absolute anchor in the calibration row.
- Derive each mode's `R` independently from its own rated evidence, or leave it at the legacy
  fallback.
- Lower power, top speed and nominal range restrict a mode's practical use; they do not justify a
  different implied mechanical quantity at the same operating point.
- A light-operation estimate for a battery or auxiliary mode must be re-derived on the common
  mechanical basis before it can be described as comparable with a main-line mode. If the evidence
  supports only a bounded light-operation approximation, record that limitation explicitly.
- A mode change must not change the ordinary mechanical-work result merely because the active mode
  has a different power rating.

## 5. Mixed-traffic and consist behaviour

A mixed-traffic locomotive has one `H` and one resolved `R` per mode. It does not receive passenger
and freight variants of those values.

The engine changes `V_ref` with current gross load and gradient. A heavier or more steeply graded
working therefore changes the ordinary charge and can also increase the share of Full Output. The
same calibration applies to every service.

For a multiple unit or a locomotive with trailing stock, evaluate the complete consist. Allocate a
train-level ordinary-running total to its powered vehicles in proportion to their existing ordinary
coefficients. If those coefficients have no usable common basis, use their effective rated-power
shares as an explicitly approved estimate. Record the allocation rule. The Reference Traction Mode
calculation determines `V_ref`; it is not an evidence-allocation rule.

A per-vehicle range or capacity calculation uses that vehicle's allocated ordinary consumption, not
the whole train's total.

## 6. Sector application

| Sector | Ordinary-running evidence | Optional rated-flow derivation |
|---|---|---|
| Diesel and electric rail | Existing class and service evidence, with the parameter chain as an estimate where needed | Existing power, BSFC, density and efficiency records |
| Steam rail and tram | Existing coal sheet and company service accounts | Full-firing/grate evidence where available; otherwise omit |
| Road | Existing MPG, coal-per-mile and electrical service observations | Power and era- or engine-specific BSFC/efficiency where supported |
| Water | Existing service-speed and load-factor derivations | Installed power and specific consumption at rated output where supported |
| Air | Existing cruise and sector evidence | Rated shaft-power/BSFC or thrust/TSFC evidence where supported |
| Horse, sail and unpowered stock | Existing zero-fuel convention | Zero |

The ordinary-running formula remains empirical in every sector. A sector-specific instantaneous work
model is outside this pass. Water and air therefore retain their existing ordinary-running evidence
without acquiring a new direct dependency on an uncalibrated hull or flight model.

## 7. Range, prices and displays

- `range` remains a static nominal descriptor value. It is not calculated from `R` and does not
  become a dynamic fuel-inventory simulation.
- Review a range derived from service consumption only when the corresponding ordinary-running
  calibration changes. Record the capacity and nominal service basis.
- Battery charging losses remain in the existing fuel-price/efficiency boundary. Do not apply the
  same round-trip loss to both consumption and price.
- Fuel-price defects and traction-specific price bases are connected checks under
  [consistency-equilibrium](../consistency-equilibrium.md), not parameters to hide inside `H` or `R`.
- Depot empty/loaded and Full Output figures are display conditions computed from the potential
  consist. They are not historical calibration duties and exclude regeneration savings.

## 8. Migration and change control

1. Implement the engine defaults and pak format with every new key omitted.
2. Reproduce the current continuous charge for representative single-mode objects in every sector.
3. Add fractional accounting and the effective-target correction, with numerical and network tests.
4. Produce per-class before-and-after reports before changing Reference Physical Speed to current
   gross load and gradient.
5. Enable reviewed multi-mode ordinary coefficients and rated-flow overrides.
6. Enable regenerative braking only after its energy-balance, save/load and network tests pass.
7. Run the evidence and build gates before any broader calibration pass.

Descriptor changes alter operating costs in existing games. Present the expected per-class economic
effect before applying them. New synced remainders and Regeneration Credits require the engine's
reviewed savegame and network version procedure.

## 9. Calibration gates

Before applying a target CSV:

1. Add every new field and its omitted behaviour to the field register in
   [evidence-standards](../evidence-standards.md).
2. `py -3 New/ai/validate_evidence.py <targets.csv> --require-differentiation` reports no errors.
3. `py -3 New/ai/cost-balancing/dat_pass.py <targets.csv> --require-evidence` matches every target in
   a dry run.
4. Every derived row reproduces its value from the recorded formula and inputs.
5. Every comparable multi-mode row passes the common-work check and the rated-flow cap check.
6. Every regenerative-braking row identifies the vehicle capability, efficiency basis and gross/net
   boundary.
7. The actual-engine comparison covers light and heavy loads, level and graded operation, Ordinary
   Running, Full Output, coasting, braking and mode switching.
8. Historical anchors are reported with uncertainty ranges. A source with unknown operating
   conditions is not assigned a false exact residual.
9. Pairwise vehicle-choice tests cover diesel/electric, regenerative/non-regenerative and
   mixed-traffic/specialist choices. A reversal of an expected optimal choice requires an explained
   physical or economic cause.
10. The relevant `make` targets and the map-generation smoke test pass with the matching makeobj.

The existing `fuel/rail_audit.py` journey harness is not a validation oracle for this model. Use an
instrumented actual-engine trace that includes `gear`, current Reference Physical Speed, replacement
of Ordinary Running by Full Output, and retained fractional accounting.

## 10. Accuracy and incentive limits

The model can establish internal consistency and preserve the structure of vehicle-choice
incentives. It cannot establish historically exact consumption or an exact electrification payback
from sparse service averages.

For each material comparison, record a low, central and high estimate from the evidence. The
absolute annual incentive to electrify also depends on annual distance, fuel prices, vehicle costs,
performance and electrification infrastructure. If the plausible range changes the optimal choice,
record that result as unresolved rather than selecting a parameter merely to force the expected
answer.

## Open questions

- Whether standing or auxiliary hourly consumption can be supported by useful class evidence remains
  outside this specification.
- What numerical tolerance and vehicle-choice sensitivity band should govern acceptance for each
  evidence class need user review before the first calibration pass.
