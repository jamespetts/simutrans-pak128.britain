---
status: draft
verified: New working tree @ 75ff24008, 2026-12-02
---
# Consistency and equilibrium of derived pakset values

**Covers**: every value in `New/` that is not a direct measurement of the exact field on the exact
object, way type or other thing: every calculated, converted, extrapolated, interpolated,
inherited, estimated, averaged or borrowed value in `.dat`, `.tab` and configuration files, across
every object type.

This is a first-order rule. It applies before the evidence hierarchy of
[evidence-standards](evidence-standards.md) and before any balancing pass. A value that passes the
field-quantity test but fails this rule is not applied.

## Terms

- **Direct measurement**: an observation of the field quantity itself, on the exact object, way
  type or thing, over the population and period to which the value applies. A published
  specification of the exact object is a direct measurement for a field it states. A measurement
  of a different variant, a sister class, a type average or a comparable service is not.
- **Derived value**: every value that is not a direct measurement. This includes a value obtained
  by calculation, unit conversion, extrapolation, interpolation, inheritance, estimation,
  analogy, class average, type average or expert judgement.
- **Connected values**: values that share at least one of: the same physical object or asset
  family; the same way type, traction type or object type; the same formula or conversion chain;
  the same evidence base; the same game mechanic; or a documented dependency. A change to one
  connected value can change the correct value of another.
- **Local anomaly**: an error whose cause is confined to a boundary that has been proved by
  checking every connected value that shares the suspect input, formula, class, conversion or
  evidence. The boundary is part of the finding, not an assumption.
- **Fundamental anomaly**: an error in a shared model, formula, conversion, assumption or
  evidence chain. It is not confined to the object where it was found.
- **Equilibrium**: the state in which every derived value has a provenance chain, every connected
  check passes within its stated uncertainty, and every known exception has a proved boundary and
  a recorded reason.

## The rule

1. **Derive, do not choose.** Every derived value must come from a documented model applied to
   documented inputs. A value chosen because it makes one object look right is not acceptable,
   even when it passes a local check.
2. **Check every connected value.** Local consistency is necessary but not sufficient. A value
   that agrees with its immediate neighbour and disagrees with a connected value elsewhere is a
   defect. The connected-value graph below defines the minimum check set.
3. **A fix must not create a new inconsistency.** If a change resolves one anomaly and creates
   another, the change is rejected and the shared model is revised. A local patch that leaves a
   connected value wrong is not a fix.
4. **Every new anomaly restarts the process.** If fixing one anomaly reveals another anomaly,
   whether related to the first or not, the new anomaly enters the same process. There is no limit
   on the number of regression steps. A fix is not complete while any newly discovered anomaly is
   unresolved or has not been proved local.
5. **Classify every anomaly.** An anomaly must be proved local or treated as fundamental. If it
   cannot be proved local, the check expands through the connected graph without an arbitrary
   limit: same object, then same asset family, then same class, then same way type or traction
   type, then same sector, then all sectors, then the whole pakset. The only valid stopping point
   is a proved boundary.
6. **Evidence grades are subordinate to consistency.** The hierarchy is measured, derived,
   interpolated, inherited, extrapolated, unavailable. A lower grade must be consistent with the
   higher-grade anchors in its connected set. A type average is never a class value.
7. **Record the chain.** Every derived value records its formula, inputs, sources, uncertainty,
   and the connected checks it has passed. A value with no chain is not applied.

## The connected-value graph

The graph is the set of relationships that a value must be checked against. It includes at least:

- **Asset families.** Variants of one physical vehicle, building or way must agree on every field
  that the physical asset fixes. A difference must be explained by a documented variant
  difference, not by a separate estimation.
- **Vehicle modes.** Modes of one vehicle that serve the same train and speed must imply the same
  work at the rail. Source energy may differ only by the documented efficiency chain. Modes that
  serve different services must be declared as such and calibrated to their own service.
- **Conversion chains.** A value converted through a chain and back must close within rounding.
  Examples: power to fuel to cost to running cost; weight to capacity to axle load; speed to
  journey time to crew cost; purchase price to overhaul cost to depreciation.
- **Way types and traction types.** The same unit convention, efficiency basis and price basis
  must apply to every object that shares the way type or traction type, unless a documented
  exception states why the physics or the price differs.
- **Classes and eras.** A class is a group of like objects sharing the factors that determine the
  field. A value that covers most of a way type or traction type is a type average, not a class
  value. Where the evidence says a quantity is monotonic in time or technology, the derived
  values must be monotonic unless a documented exception is recorded.
- **Cross-sector work.** Comparable services must use the same definition of work and the same
  price basis. Freight is compared per gross tonne-km, passenger service per seat-km, and vehicle
  consumption per vehicle-km as appropriate. Differences in cost must come from physics, prices
  or service, not from different calibration conventions.
- **Game mechanics.** Capacity, weight, speed, power, tractive effort, availability, maintenance,
  overhaul, range, replenishment, comfort, fares and every other field that interacts with the
  value must be checked where the interaction is material.

## The anomaly protocol

1. **Record the anomaly.** Object, field, applied value, expected value, evidence, date and the
   person or process that found it.
2. **Identify the suspect model.** Is the cause a formula, a conversion, an input parameter, a
   class assignment, an asset-family mismatch, a way-type assumption or a price basis?
3. **List the connected values.** Use the graph above to list every value that shares the suspect
   input, formula, class, conversion or evidence, and the checks that would detect propagation.
4. **Classify the anomaly.**
   - **Local**: prove the boundary by checking every value that shares the suspect input, formula
     or class, and show that they are unaffected. Record the boundary and the proof.
   - **Fundamental**: the cause is in a shared model. The boundary cannot be proved without
     changing the model; treat the anomaly as fundamental.
5. **Resolve at the root.** Fix the model or the input, not the symptom. A special-case value is
   allowed only when the anomaly has been proved local and the special case is recorded.
6. **Re-run every connected check.** If a new anomaly appears, whether related to the original or
   not, record it as a new anomaly and repeat from step 1. Do not close the original anomaly until
   every anomaly discovered in the regression chain is resolved or proved local. There is no limit
   on the number of regression steps.
7. **Record the resolution.** The root cause, the change, the checks run, the proved boundary and
   the residual uncertainty.

If the boundary cannot be proved, the check has no preset limit. It continues until the root
cause is found and the connected system passes, or until the whole pakset has been checked and
the residual uncertainty is recorded as an open question. The same applies to every anomaly
discovered while fixing another: it enters the same process, and the regression chain continues
until every discovered anomaly is resolved or proved local.

The working record of open anomalies is [consistency-anomalies](consistency-anomalies.md). It
carries each finding, its scope, its classification and its next check. This document is the
rule; the register is the state.

## Acceptance tests

A derived value is accepted only when all applicable tests pass:

- **Field quantity.** The value measures the field's defined quantity in the field's unit (the
  rule of [evidence-standards](evidence-standards.md)).
- **Variant agreement.** Two objects of one physical asset do not disagree on a field that the
  asset fixes.
- **Mode work.** Modes of one vehicle on the same service imply the same rail work; their source
  energy differs only by the documented efficiency chain.
- **Conversion closure.** A value converted through a chain and back returns to the same value
  within rounding.
- **Monotonicity.** Where the evidence requires monotonicity in time, power, size or technology,
  the derived values are monotonic or the exception is documented.
- **Cross-sector work.** Comparable services use the same work unit and price basis; differences
  are explained by physics, prices or service.
- **Evidence grade.** The value names its grade and uncertainty. A type average is flagged and is
  not applied as a class value.
- **Connected check set.** The value records the connected values it was checked against and the
  result.

## Change control

- No derived value is applied unless it passes the field-quantity rule and the connected checks.
- A change that fixes one object and breaks a connected value is rejected.
- If a change reveals a new anomaly, whether related to the original or not, the new anomaly
  enters the same process. The change is not complete until the regression chain is closed.
- An exception requires a proved boundary and a recorded user direction. It is not a precedent
  for other objects.
- The check set is recorded with the change so that later changes can re-run it.
- A change that cannot satisfy the connected checks is a signal that the shared model is wrong,
  not that the check should be relaxed.

## Open questions

- What tolerance defines a pass for each quantity? The tolerance must be stated per field and
  must be tighter than the smallest difference the game can display or the balance can detect.
- Which parts of the connected-value graph can be automated, and which need a written check?
- Which values are direct measurements today, and which are derived? The answer is a register,
  not an assumption.
- How should an unresolved anomaly be carried in the knowledge base so that it is not mistaken
  for an accepted value?
