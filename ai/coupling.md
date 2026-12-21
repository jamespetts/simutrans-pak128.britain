---
status: draft
verified: New working tree, 2026-12-21 (coupling pass, conversions, EP/steam-heat/ETS hard constraints, coaching_stock category 16, diesel heating variants and closed-end audit applied)
---
# Coupling categories and per-consist staff

**Covers**: the coupling categories this pakset declares on every rail vehicle face, the
per-consist staff declarations that pay a guard once per train, the per-vehicle
classification behind both, and the research on which they rest.

## Read when

- You are changing a `coupling_constraint_*` or `consist_staff[N]` key, or deciding which
  vehicles may stand next to which: start with [categories](coupling/categories.md).
- You are writing the key for the first time, or need to know what the engine does when a
  key is omitted: read [engine mechanics and `.dat` parameters](coupling/engine-mechanics.md).
- You are reviewing, extending or re-running the 2026-12-20 pass: read the
  [pass record](coupling/pass-2026-12-20.md), the
  [coaching-stock reconciliation](coupling/research-brakes-coaching-stock.md) and
  [tools](coupling/tools.md).
- You are changing EP control wires, steam heating, electric train supply or the hard
  service requirements: read the
  [2026-12-21 follow-up](coupling/follow-up-2026-12-21.md).
- You are changing the `coaching_stock` rule, Mark 1 brake-carriage constraints or the
  modernisation-plan diesel heating variants: read the
  [2026-12-21 coaching and heating record](coupling/coaching-constraint-and-heating-variants-2026-12-21.md).
- You are reviewing a `Constraint[Prev][0]=none` or `Constraint[Next][0]=none` face, or
  changing whether two locomotives or unit ends may couple: read the
  [closed-end audit](coupling/closed-end-audit-2026-12-21.md).
- You are changing a vehicle's guard, brake system or coupler: read
  [vehicle classification](coupling/vehicle-classification.csv) for the object's row and the
  rule, evidence grade and source that produced it.

## Documents

- [categories](coupling/categories.md) — the seventeen categories, the declaration of each
  face by vehicle role, the pairing result for couplers and brakes, what the rule produces
  in a train, and what the categories cannot express.
- [engine mechanics and `.dat` parameters](coupling/engine-mechanics.md) — the pairing rule,
  which face decides, meeting faces and orientation, the `.dat` keys and their defaults, the
  per-consist staff count, serialisation and the windows that show the categories.
- [pass record](coupling/pass-2026-12-20.md) — scope, method, results, verification, the
  effect on existing games and the open questions of the 2026-12-20 pass.
- [follow-up 2026-12-21](coupling/follow-up-2026-12-21.md) — the audit and completion of
  `ep`, `steam_heat` and `electric_supply`, the hard heating, supply and EP requirements,
  the evidence corrections, forbidden workings, gates and remaining engine questions; the
  SR-CC brake and double-heading corrections.
- [coaching-constraint-and-heating-variants-2026-12-21](coupling/coaching-constraint-and-heating-variants-2026-12-21.md)
  — the `coaching_stock` category 16, the Mark 1 and earlier brake-at-both-ends rule, the
  modernisation-plan diesel heating variants and the open questions.
- [research-heating-variants-2026-12-21](coupling/research-heating-variants-2026-12-21.md)
  — the sources and figures for the diesel heating variants.
- [closed-end-audit-2026-12-21](coupling/closed-end-audit-2026-12-21.md) — the audit of every
  sole `Constraint[...][0]=none` face: the locomotives and Class 370/373 cab ends opened,
  the push-pull, tail, tube, maglev and tram closed ends retained, and the verification run.
- [vehicle classification](coupling/vehicle-classification.csv) — one row per rail vehicle
  (2,494 rows): the categories of both faces, the role, the guard declaration, the rule that
  produced the row, the evidence grade and the source. Auxiliary declarations are on 841
  vehicles; 114 fitted EP vehicles carry the engine-side EP requirement; 7 heating variants
  are recorded.
- [tools](coupling/tools.md) — the scripts that build the classification, apply it, verify
  the applied files, run the design tests and compute the before-and-after pairing
  comparison.

## Research

Each report is a research reference with source URLs. Claims in the pakset docs that rest on
a report carry the report's grade. The reports cite the vehicle inventory they were written
against; that inventory is kept as `coupling/tools/rail-inventory-2026-12-20.csv`.

- [research-couplings](coupling/research-couplings.md) — British coupling types, when each
  was used and by whom, physical compatibility, and a first set of nine coupler categories.
- [research-couplers-round-2](coupling/research-couplers-round-2.md) — the coupler of each
  multiple-unit, locomotive and coaching-stock family in the pakset, with the sources and
  the families that remain not established.
- [research-brakes](coupling/research-brakes.md) — continuous braking systems, the company
  and date table, compatibility, and the fitted, through-piped and unfitted distinction.
- [research-brakes-round-2](coupling/research-brakes-round-2.md) — the brake system of each
  family in the pakset at class level, the steam-locomotive apparatus by company, and the
  freight table.
- [research-brakes-coaching-stock](coupling/research-brakes-coaching-stock.md) — the first-hand
  continuous-brake evidence for every Mark 1, Mark 2, Mark 2a, Mark 3, Mark 4, Mark 5a and
  Pullman coaching-stock family in `New/trains/`, with the system as built, later changes,
  evidence grades, source quotations and unresolved questions.
- [research-marshalling-and-guards](coupling/research-marshalling-and-guards.md) — the law
  and rule books on fully fitted, partly fitted and unfitted trains, and on the number of
  guards.
- [research-auxiliaries](coupling/research-auxiliaries.md) and
  [research-auxiliaries-round-2](coupling/research-auxiliaries-round-2.md) — steam heating
  and electric train supply by company, era and family. The client follow-up of 2026-12-21
  made these hard coupling requirements; the reports' provided-capability recommendation is
  superseded by user direction.
- [research-narrow-gauge-trams-maglev](coupling/research-narrow-gauge-trams-maglev.md) —
  couplers and brakes of the narrow-gauge, tram and maglev objects.

## Related documents

- [objects/coupling-constraints](../objects/coupling-constraints.md) — the partner lists and
  placement flags, and which faces they still decide.
- [objects/vehicle-fields](../objects/vehicle-fields.md) — the field reference, including the
  new keys.
- [staff-wages/crew-complements](../staff-wages/crew-complements.md) — the guard rule and
  every other crew declaration.
- [pakset-compatibility](../pakset-compatibility.md) — vehicle descriptor versions 21, 22
  and 23, the makeobj and engine each requires, and the network checksum.
