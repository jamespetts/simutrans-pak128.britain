---
status: stub
verified: none
---
# Signals and signs

**Covers**: `Obj=roadsign` objects; signals and traffic signs.

## Initial facts

- Source folder: `New/ways/`. Examples include `signals.dat` (`retb-board`), `signals-narrow.dat`,
  `signals_maglev.dat`, `speedsignal.dat`, `roadsign.dat` (`OneWay`), and `roadsign-old.dat`.
  `[CODE New master @ e36ec2321]`
- Signalboxes are `Obj=building` objects with `type=signalbox`, not roadsign objects; see
  [public-buildings](buildings/public-buildings.md). `[CODE New master @ e36ec2321]`
- `cost` and `signal_upgrade_cost` are in whole Simucredits: `roadsign_writer_t::write_obj`
  multiplies both by 100 before the descriptor scale. The conversion to real 1900 GBP, the
  applied values and the verification are in
  [cost-balancing/roadsign-capital-unit-error-2026-12-06](../cost-balancing/roadsign-capital-unit-error-2026-12-06.md).
  `[CODE simutrans-extended ex-15 @ d61933558f]`

## Planned sections

- Signal and sign fields, including signal aspects and speed signs.
- Relationship between signals and signalboxes.

## Open questions

- Which signalling behaviours are supported by Simutrans-Extended, and how should pakset signals
  cover them?
