---
status: draft
verified: New working tree 2026-12-07; engine simutrans-extended ex-15 working tree, 2026-12-07
---
# Bridges

**Covers**: `Obj=bridge` objects: their engine role, their fields, how a bridge tile
relates to the way laid on it, and how their `cost` and `maintenance` are derived. Read
before changing a bridge value or adding a bridge object.

## What a bridge is

A bridge is **one tile of a span carrying a way across an obstruction**. The way on top
is a separate object with its own `cost` and `maintenance`; a bridge's fields cover the
structure only. `[USER-DIRECTION:2026-12-07]`

Bridge objects exist for the `track`, `road`, `narrowgauge_track`, `water` and
`maglev_track` waytypes, in `New/ways/`. Examples are `beam-bridge.dat`,
`brick-viaduct.dat`, `iron-girder-bridge.dat`, `steel-truss.dat`,
`concrete-viaduct.dat`, `wooden-trestle.dat`, and the `aqueduct` objects for water.

## A bridge and a pier of one material are one class

**A bridge and a pier of the same material are the same structure built with different
tools.** The pakset separates them because the engine needs a span object across an
obstruction and a deck object on an elevated route, not because a brick arch over a
river differs from a brick arch under a way. The two object types therefore take the
same measured per-metre rates, and a bridge and a pier of one material carry identical
`cost` and `maintenance` values.

The class table, the measured rates and the arithmetic are stated once, in
[objects/pier](pier.md#a-pier-and-a-bridge-of-one-material-are-one-class), and applied
in [cost-balancing/recurring-cost-pass-2026-12-07](../cost-balancing/recurring-cost-pass-2026-12-07.md).
Do not restate the rates here.

## Fields

| Field | Meaning |
|---|---|
| `cost` | The construction price of one bridge tile, GBP1900 per metre of structure times 125 metres. Raw = GBP a metre x 252,327 (`125 / 0.00049539`) |
| `maintenance` | Structure upkeep per metre-year: inspection, re-pointing, painting, drainage and bearing attention. For timber bridges and piers, `maintenance` also includes annualised periodic timber-deck renewal because `bridge_writer.cc` and `pier_writer.cc` write no `wear_capacity` (`[USER-DIRECTION:2026-12-07]`). Raw = GBP a metre-year x 10,513.6, the `.dat` value per tile |
| `topspeed`, `max_weight` | The load the span carries |
| `pillars_every`, `pillars_asymmetric` | How the span graphics and piers are drawn |
| `intro_year`, `retire_year` | Availability |

## Open questions

- Should a bridge take the same measured class as a pier of its material in every case,
  or does a major river crossing need a class of its own? The measured range for major
  crossings is about ten times an ordinary underbridge.
- Should the timber upkeep remain Cudworth's deck renewal, given that a bridge object
  has no wear cycle that would otherwise charge it?
