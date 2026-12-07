---
status: stub
verified: none
---
# Elevated ways

**Covers**: `Obj=way` objects that carry traffic above ground level, such as viaducts and
trestles.

## Initial facts

- Elevated ways are `Obj=way` objects (not a distinct object type) distinguished by their
  names, which contain `Elevated`; examples include `brick-viaduct-elevated.dat`,
  `concrete-viaduct-elevated.dat`, `iron-girder-elevated.dat`, `wood-trestle-elevated.dat`, and
  the `-elevated-road` and `-elevated-narrow` variants in `New/ways/`.
  `[CODE New master @ e36ec2321]`
- Each elevated way exists alongside a corresponding `Obj=bridge` object of the same style
  (for example `brick-viaduct.dat` with `brick-viaduct-elevated.dat`).
  `[CODE New master @ e36ec2321]`

## The three ways of carrying a way above the ground

Three mechanisms exist and they are not interchangeable:

1. **`Obj=bridge`**: a span across an obstruction. The way on top is a separate object and
   carries its own `cost` and `maintenance`; the bridge's fields cover the structure only.
2. **`Obj=pier`**: one tile of elevated structure with a deck (`grund_t::pierdeck`), placed
   under a normal way. The way on top carries the permanent way; the pier carries the structure
   and the deck. A pier and a bridge of one material are the same structure built with different
   tools and take the same measured rates; see [objects/pier](pier.md).
3. **An elevated way** (`*-elevated.dat`): a `Obj=way` whose `way_only_cost` carries the
   structure, kept for compatibility. The elevated ways and their `way_only_cost` are outside the
   2026-12-07 way and recurring-cost passes.

## Planned sections


- How elevated ways and bridges relate in the engine.
- Height and pillar conventions.

## Open questions

- What exactly distinguishes an elevated way from a bridge in Simutrans-Extended, and when is
  each required?
