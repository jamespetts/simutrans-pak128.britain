---
status: draft
verified: New working tree, 2026-12-20 (coupling pass applied); simutrans-extended ex-15
  @ 2a60e66159 and 3a648db873 plus the 2026-11-28 and 2026-12-20 working trees; vehicle extended
  versions 14, 21, 22 and 23 read 2026-12-21; staff table addition read 2026-12-03; staff
  timescale correction read 2026-12-21; building extended version 11 read 2026-12-14
---
# Pakset compatibility

**Covers**: how changes to pakset `.dat` values interact with savegames and network
compatibility, and the restrictions on changing them.

## Notes

- AGENTS.md hard rule 9: do not change `.dat` fields, object capacities, constraints, or other
  save/load-relevant values in a way that breaks savegame or network compatibility without first
  reading the relevant docs and presenting the intended change to the user.
- The engine is the authority on which fields are save-relevant; this project must determine
  that from the engine source rather than assume it. `[UNVERIFIED]`

## Rename and replacement mechanism (`compat.tab`)

- `New/compat.tab` lists obsolete object names and their replacements. The file header states
  that an obsolete object is replaced by the object named in the next line. Each entry is an
  ordered pair: one obsolete `name=` value, followed by its replacement `name=` value.
  `[CODE New master @ 4fffcc19e]`
- Object identity uses the lowercase `name=` field in each `.dat` file. Example:
  `New/trains/4wheel-1850s-brake.dat` declares `name=4-wheel-1850s-brake`.
  `[CODE New master @ 4fffcc19e]`
- `compat.tab` is copied to the pakset root and used directly, not compiled; build handling is
  recorded in [build-and-toolchain](build-and-toolchain.md). `[CODE New master @ 4fffcc19e]`
- Procedure: when renaming, retiring, or replacing an object, append the obsolete `name=` value
  followed by the replacement `name=` value. `[CODE New master @ 4fffcc19e]`
- Scope limit: `compat.tab` contains name pairs only. It contains no capacity, constraint, price,
  or intro/retire date logic; value changes are outside its scope.
  `[CODE New master @ 4fffcc19e]`

## Land purchase cost split (Extended 15.15)

- `settings_t::cst_buy_city_land` is stored in saves from Extended 15.15. Older saves load
  with the city cost equal to the country cost. A pakset that sets only `cost_buy_land`
  mirrors it into the city cost. `[CODE simutrans-extended ex-15 @ 0d41455e]`
- The pakset sets `cost_buy_land=1500` and `cost_buy_city_land=2625` in `simuconf.tab`; the
  city value is the base before the engine's ×3/×4/×6 city-size multiplier.
  `[CODE New ex-15 @ 0a4be8077]`

## 64-bit cost fields

- `base_cost`, `price`, `base_way_only_cost` and `way_only_cost` are `sint64`; the vehicle `cost`,
  `upgrade_price`, `fixed_cost` and overhaul costs are 64-bit as well. The pak writers append the
  64-bit fields (way extended version 3; vehicle extended versions 12 and 13). A `.dat` value above
  2,147,483,647 is valid. `[CODE simutrans-extended ex-15 working tree, 2026-11-28]`
- A pak without the appended fields loads with the old 32-bit value. A pak with them requires the
  matching engine; network peers need the same engine and pakset, because the descriptor checksum
  includes `base_cost`. `[CODE simutrans-extended ex-15 working tree, 2026-11-28]`
- Build with a makeobj from the current ex-15 engine; an older makeobj writes only the 32-bit field.
  `[CODE simutrans-extended ex-15 working tree, 2026-11-28]`

## Vehicle extended version 14 and the months overhaul field

- `max_months_between_overhauls` is appended to the vehicle descriptor after the version 13 cost
  tail; the presence of the field makes the descriptor extended version 14. An engine that predates
  the field loads the pak and ignores the trailing `uint16`, so the time trigger is inert on that
  engine. An engine that reads version 14 applies the trigger. `[CODE simutrans-extended ex-15
  working tree, 2026-11-30]`
- The savegame does not gain or lose a field: `overhaul_time` and `last_overhaul_month` were already
  serialised, and `overhaul_time` is the clock for the months trigger. A vehicle bought before the
  pakset change therefore carries its existing `overhaul_time` into the new trigger. Network peers
  need the same engine and pakset. `[CODE simutrans-extended ex-15 working tree, 2026-11-30]`

## Vehicle extended versions 21, 22 and 23: coupling categories and per-consist staff

- The 2026-12-20 pass wrote `coupling_constraint_*` and `consist_staff[N]` keys on rail
  vehicles with six sixteen-bit coupling masks (version 21) and the staff tail (version 22).
  The 2026-12-21 engine change widens the six coupling masks to thirty-two bits in the single
  version 23 tail, which also carries the per-consist staff map (category 16,
  `coaching_stock`, uses bit 16). The reader retains versions 21 and 22 for older paks. A
  `.pak` with the version 23 tail requires an engine and a makeobj built from the source that
  reads and writes that version; an older engine rejects the pak at load with
  `Incompatible pak file version`.
  `[CODE simutrans-extended ex-15 working tree, 2026-12-20]`
- The coupling masks are inputs to `vehicle_desc_t::calc_checksum()`; the staff maps are not.
  A network game needs this pakset on every peer.
- The savegame gains no field: the pairing result and the staff headcount are functions of the
  descriptors and of the saved per-vehicle orientation.
- A saved consist is not re-validated on load. It is tested when it leaves a depot, so a
  consist that holds a pair the categories refuse must be re-marshalled; the conditions are
  in [coupling/categories](coupling/categories.md).
- `consist_staff[N]` changes what a train is charged for once the pakset loads: a continuously
  braked train pays one guard where it paid one per brake vehicle.

## Vehicle range and replenishment values

- `range` and `replenishment_seconds` are existing vehicle descriptor fields loaded at pak load.
  The 2026-11-30 range pass changes their values on 678 files; it does not change the descriptor
  layout or the savegame. `[CODE New working tree, 2026-11-30]`
- An existing savegame reads the new descriptor when the pakset loads. Raising a range cannot
  strand a running vehicle. Adding a range to a vehicle that had none introduces the engine's
  out-of-range guard: `convoi_t::prepare_for_routing()` compares the distance from the current
  position to the next halt or depot with the full range, and a leg longer than the range enters
  `OUT_OF_RANGE` and the depot recovery. The applied class ranges are hundreds of kilometres, so
  normal routes are unaffected; a route whose single leg exceeds the new range would fail.
  `[CODE simutrans-extended ex-15 working tree, 2026-11-30]`
- The ship replacement raises every existing ship range from 30-400 km to full-bunker endurance,
  so no running ship becomes out of range. The dwells become full-bunker times, which apply only
  when a replenishment point is selected. The pass record is
  [cost-balancing/range-replenishment-pass-2026-11-30](cost-balancing/range-replenishment-pass-2026-11-30.md).

## Building replenishment masks

- `replenish_type[N]` makes the building descriptor extended version 11. An engine built before
  version 11 rejects the pak at load, because `building_reader_t::read_node` treats a version above
  its supported maximum as incompatible. The pakset therefore requires an engine and a makeobj built
  from the source that reads and writes version 11. `[CODE simutrans-extended ex-15 working tree,
  2026-12-14]`
- A building without `replenish_type[N]` has extended version 10 or lower. The legacy
  `replenish_enable=1` without a list sets every Traction Type bit (defined in
  [engine-feature-gaps](engine-feature-gaps.md#range-stops-and-replenishment)); an explicit
  `replenish_type[N]` list is the form that produces a per-type mask.
- The mask is part of `building_desc_t::calc_checksum` when it is nonzero, so network peers need the
  same pakset. The savegame does not gain or lose a field.

## Staff table additions

- `config/staff.tab` is read at world load into `karte_t::salaries`. The salary table is also
  serialised in the savegame (`karte_t::staff_rdwr`, extended version 15 and above), and loading
  a save clears and replaces the table from the save unless `pak_overrides_savegame_settings = 1`
  in `simuconf.tab`. A grade added to the pakset after a save was written has an empty record in
  that save; `karte_t::get_staff_salary` returns 0 for an empty record. A vehicle that declares the
  new grade therefore pays no wage in an old save until the save is written again with the new
  pakset. The staff maps are not in the vehicle descriptor checksum, so there is no network
  mismatch. `[CODE simutrans-extended ex-15: simworld.cc, descriptor/vehicle_desc.cc]`
- Because the table is loaded from the save, an existing save keeps its stored salary series when
  `config/staff.tab` is edited. To apply a revised wage table to an existing save, either start a
  new game or enable `pak_overrides_savegame_settings = 1` before loading the save. The default
  setting is 0. `[CODE simutrans-extended ex-15: dataobj/settings.cc; simworld.cc]`
- The van driver grade (`staff[20]`, added 2026-12-03) is the first grade added after this
  behaviour was identified; the rule applies to every future grade. The grade's scope and
  evidence are in [staff-wages/van-driver](staff-wages/van-driver.md).

## Planned sections

- Which `.dat` fields and value changes are save/load-relevant and which are not.
- How existing savegames reference pakset objects (by name, index, or other key).
- Safe procedures for retiring, renaming, or replacing objects.

## Open questions

- Which engine files define savegame compatibility for pakset objects, and how should docs point
  to them?
- What is the safe procedure for changing an object's capacity or constraints without breaking
  existing games?
- What is the exact list of save/load-relevant `.dat` fields (as opposed to display-only
  fields)? Unresearched; do not assume.
