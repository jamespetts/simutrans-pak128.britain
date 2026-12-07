---
status: draft
verified: New working tree @ eca9ee48a, 2026-12-07
---
# Way objects

**Covers**: `Obj=way` objects; the track, road, tram, water, air, and power ways on which
vehicles run.

> **Re-derived and applied 2026-12-07.** The way and forge values and the
> maintenance values in this document are superseded by the applied pass; the
> measured evidence it records stands. The forge is measured from a component
> account that separates the formation from the way, not from a
> renewal-versus-creation residual. Model, applied values and residuals:
> [../cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md](../cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md).
> Routine maintenance is a rate on its own driver, never a share of capital:
> [../maintenance-not-a-share-of-capital.md](../maintenance-not-a-share-of-capital.md).


## Initial facts

- `waytype=` values present: `track` (railways), `road`, `narrowgauge_track`, `water`,
  `air`, `tram_track`, `power` (power lines), and `maglev_track`.
  `[CODE New master @ e36ec2321]`
- Source folder: `New/ways/`. `[CODE New master @ e36ec2321]`
- Elevated ways are also `Obj=way` objects distinguished by their name; see
  [elevated-ways](elevated-ways.md). `[CODE New master @ e36ec2321]`

## Way-only cost and the forge

The two capital cost fields of an `Obj=way` have different scopes.

- **`cost`** is the capital cost of the way object itself, per kilometre of route. For a
  ground-level way it is the way alone: the running surface and its immediate components.
  For an elevated way it includes the structure (deck, viaduct or trestle) as well as the
  way.
- **`way_only_cost`** is the cost of the way alone on an **elevated way** whose `cost`
  includes the structure. It exists so that renewing the track on an elevated structure
  does not rebuild the deck. It is not a general renewal cost and not a reopening cost.
  `way_desc_t::get_way_only_cost()` returns it; `descriptor/writer/way_writer.cc` defaults
  the key to `cost` when it is omitted
  (`sint64 way_only_cost = obj.get_int64_exact("way_only_cost", price);`).
  `weg_t::renew()` and `way_builder_t` charge it when the old and new ways share an
  `upgrade_group`; otherwise they charge `get_value()` (`cost`). `upgrade_group` is an
  integer `.dat` key; ways with the same value are treated as replaceable on the same
  formation.
- **`forge_cost_<waytype>`** is the cost of creating the formation on new ground: clearing,
  drainage, levelling, capping and fencing. It is measured from an account that separates
  the formation from the way, the land and the structures — the Liverpool & Manchester 1830
  component account for track, Telford's 1825 road account, the Gatwick 1960 airfield
  build-up and the Munich 2007 earthworks line. It is **not** measured from a
  renewal-versus-creation residual, because a new build and a renewal differ in ballast and
  in materials handling as well as in the formation. The measured values, the per-waytype
  forge and the residuals are in
  [way-cost-and-maintenance-pass-2026-12-07](../cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md);
  the method is in [way-cost-method](../cost-balancing/way-cost-method.md).

On an **active ground-level way**, `cost` is already the way alone, so `way_only_cost` must
be omitted. The engine then makes it equal to `cost`: renewal charges the way cost, and
construction charges the way cost plus the forge. Writing a smaller `way_only_cost` on an
active ground-level way creates an unrequested renewal discount and is a field-semantics
error.

A **mothballed way** keeps only its alignment. Its `cost` is 0, and the surface or track
must be renewed at the active way's `cost` before the way can be reopened.
`way_only_cost` is not the reopening-cost field and must be omitted from a mothballed way
as well.

The 2026-11-29 cost pass (`e01f6b504`) wrote `way_only_cost` to all 107 `Obj=way`
sections, including 88 ground-level sections, using a 51.76 per cent "renewal share"
derived from the North Eastern Railway 1878 relaying figure. The audit, the 19 elevated
sections and the 88-section group that must lose the field are in
[way-only-cost-audit-2026-12-07](../cost-balancing/way-only-cost-audit-2026-12-07.md). The
correct state is: the 19 elevated sections keep the field; the other 88 sections (84 active
ground-level ways and 4 mothballed ways) omit it.
`[CODE New working tree @ eca9ee48a, 2026-12-07]`

## Child docs

- [elevated-ways](elevated-ways.md) — read when touching ways built above ground level. Elevated ways are a subtype of `Obj=way`, so this doc is keyed here rather than from [object-types](../object-types.md).

## Related docs

- [bridge](bridge.md) — read when touching bridges.
- [tunnel](tunnel.md) — read when touching tunnels.
- [crossing](crossing.md) — read when touching level crossings.
- [way-object](way-object.md) — read when touching way-attached objects such as electrification.

## Planned sections

- Common way fields (speed, weight limits, maintenance, electrification).
- Relationship between way types and vehicle constraints.

## Open questions

- Which engine fields govern way behaviour and wear in Simutrans-Extended?
