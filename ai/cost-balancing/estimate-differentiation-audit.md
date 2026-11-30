# Estimate differentiation audit, 2026-11-30

**Covers**: the application of the rule that an estimate is per object, not a class constant, to the
values already in the pakset. It records the method, the current pass's result, the estimated fields
that still fail, and the route for each. The rule itself is in
[evidence-standards](../evidence-standards.md#estimates-are-per-object).

## The rule

An `ESTIMATE` value is a stated function of the object's own characteristics and its class anchor,
within the evidence band; the formula, anchor and arithmetic are in the row's basis. A constant is
admissible only where the members are physically identical in the determining characteristic, or
the evidence cannot distinguish them and the basis says so. `[USER-DIRECTION:2026-11-30]`

## The check

```
py -3 New/ai/validate_evidence.py <target.csv> --require-differentiation
py -3 New/ai/cost-balancing/dat_pass.py <target.csv> --require-evidence
```

The second command now passes `--require-differentiation` to the first, so a `.dat` pass cannot
write an `ESTIMATE` row that gives no differentiation formula or constant justification.

The check looks for a differentiating term (power, weight, ratio, factor, sqrt, nearest, median,
band, interpolated, inherited, extrapolated, per kW or per tonne) or a constant justification
(physically identical, no evidence/source/time book distinguishes, most plausible, cannot
distinguish). It is deliberately mechanical: a row can pass with a weak sentence, so the review
checklist still requires the arithmetic to be read.

## Results

| Field / target file | Rows | Result |
|---|---:|---|
| `range-dat-targets.csv` (range and replenishment) | 2,103 | **0 errors**. Every `ESTIMATE` row states a formula or a constant justification. |
| `availability-differentiated-targets.csv` (`starting_availability`, `minimum_availability`) | 6,828 | **0 errors**. The per-object rebuild supersedes the class-value target; the old `wear-availability-targets.csv` had 4,610 errors. |
| `wear-availability-targets.csv` (class values, superseded) | 5,958 | 4,610 errors before the differentiated rebuild; retained as the class-anchor record, not applied. |
| `wear-dat-targets.csv` (availability, overhaul, replenishment, pre-schema) | 11,228 | Cannot run the full check: the file predates the target-row schema. It needs a schema migration before the audit. |
| `wear-ramp-dat-targets.csv` (`max_running_cost`) | 1,728 | Cannot run the full check: pre-schema. |
| cost and price target files (`individual-price-rows.csv`, `vehicle-adjustments.csv`, workbook passes) | — | Not yet in the target-row schema; the audit is deferred until they are. |

## What the range pass did

- **Steam coal capacity.** 206 classes: 70 `STATED` from named class capacities; 136 `ESTIMATE`
  tied to the nearest measured class by duty, tank/tender, era and power, scaled by the square root
  of the power ratio and bounded by the band. Narrow-gauge classes use a 0.04 t/kW relation anchored
  on the Garratt and the small quarry tanks. All 206 rows carry a coal capacity in tonnes. The 136
  estimates produce 102 distinct capacities, not one band value.
- **Road tank.** 132 estimates moved within their era/duty band by the square root of the class
  power ratio to the band anchor; 94 distinct capacities.
- **Rail tank.** 40 classes upgraded to named-class capacities; the remaining 49 estimates are
  moved within their power bands, giving 20 distinct capacities.
- **Water bunker.** 63 estimates moved within their type/era band by the class weight relative to
  the nominal displacement, power 0.75; 41 distinct capacities.
- **Horses.** Draught and pack horses are separate classes from coach horses: the draught horse
  walks 36-40 km with a 40-minute midday water and feed; the coach horse keeps its installed
  19-30 km and 90-minute full rest. The installed coach values are unchanged. The canal horse keeps
  its 24 km and overnight rest.

## Defect found during the audit

The road fill's 1960-1979 van band used the Ford Transit Mk1 35 L tank as its anchor but wrote the
number as 35 UK gallons. Four classes were affected (Morris J4, Morris Marina, Austin/Morris EA,
Leyland Sherpa); their ranges were about 1,446 km instead of about 318 km. They were corrected to
litres on 2026-11-30. The example matters: a range-only check passes a unit error, and the
per-object audit is what exposed it.

## The availability rebuild — resolved

The 4,610 availability errors were the largest block. The 2026-11-30 class-value pass applied 144
class values to 2,979 sections. The correction was not a blanket "the class value is the most
plausible" sentence: the 2026-11-30 failure was that broad classes were treated as homogeneous when
their duties differed.

The differentiated pass [availability-differentiated-pass-2026-11-30](availability-differentiated-pass-2026-11-30.md)
rebuilds every object from its class time budget and its own annual distance, duty and era:
6,828 rows, 177 classes, 0 differentiation errors. It fills 435 of the 687 sections the class pass
left at 100 and records 24 `UNAVAILABLE` revenue objects with routes. The remaining constants are
class-homogeneous by construction, and each row states what was checked. The steam road wagons,
which the road report refused as a 99%-of-type class, are split into 15 maker/era classes and
differentiated by power. `[USER-DIRECTION:2026-11-30]`

Classes whose members genuinely share the regime (for example the six body variants of one wagon)
keep a constant with the reason stated. Classes that span express, freight, shunting and industrial
duties do not.

## The cost and wear backlog

The cost and wear target files predate the target-row schema. The first step is to migrate them to
the schema (grade, basis, source, conversion, method, confidence, anchor, class, class scope and
share); the second is to apply the same differentiation test. The measured cost rows are `MEASURED`
or `STATED` and are not the problem; the `ESTIMATE` rows are. The vehicle cost model already has
per-object characteristics (power, weight, capacity, mean annual distance) that a differentiation
formula can use; the work is to state the formula per class rather than copy a class figure.

## Open questions

- Should the differentiation gate be an error or a warning for a legacy target file? It is an error
  for a new pass and is skipped by `--legacy` for a pre-schema file.
- The check is lexical. A row can satisfy it with a formula that is not the right quantity; the
  review checklist and the sample audit remain mandatory.
- The availability classes that cover most of a waytype need splitting before differentiation, not
  just a factor; the class-share warning in `validate_evidence.py` is the first screen.
