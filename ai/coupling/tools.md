---
status: draft
verified: New working tree, 2026-12-21 (coupling pass, conversions, EP/steam-heat/ETS hard constraints, coaching_stock category 16, heating variants and closed-end audit applied)
---
# Coupling pass tools

**Covers**: the scripts in `New/ai/coupling/tools/` that build the vehicle classification,
apply it to the pakset, verify the applied files, run the design tests and compute the
before-and-after pairing comparison.

The Python scripts are Python 3 and run from the workspace root with `py -3`. They share
`coupling_lib.py`, which reimplements the engine's pairing rule from
`dataobj/coupling_constraints.h`, `descriptor/vehicle_desc.h` and the makeobj flag
derivation in `descriptor/writer/vehicle_writer.cc`. The in-game check consists of the
Squirrel scenario `in_game_check.nut` and the Python runner `run_in_game_check.py`.

| Script | What it does | Input | Output |
|---|---|---|---|
| `inventory_rail.py` | lists every rail `Obj=vehicle` in `New/trains`, `New/narrowgauge`, `New/london-underground`, `New/maglev` and `New/trams` | the `.dat` files | `rail-inventory.csv` and `brake-comments.txt` in the directory given as the first argument, `ai/temp` by default |
| `build_classification.py` | applies the family rules and the company and date windows to every vehicle and writes the classification, preserving existing `status`, `approved_by` and `approved_date` values; conversion rows carry `new_retire` and `available_only_as_upgrade`; `AUX_RULES` applies the auxiliary-service overrides from the round-2 family table, and `masks()` builds the hard engine-side requirements for heating/supply and `ep` | `rail-inventory-2026-12-20.csv` | `New/ai/coupling/vehicle-classification.csv` |
| `apply_pass.py` | writes the category keys, moves the guard key, adds the first converted and through-piped vehicles, replaces the partner lists that the categories express and adds the display names | the classification and the pakset tree | the `.dat` files and `New/text/en.tab`; a dry run prints the report and writes nothing |
| `apply_conversions.py` | adds any converted or dual-brake vehicle in the classification that is absent from the `.dat` files, sets each conversion's new-build retire date or `available_only_as_upgrade=1` flag from the classification, links each base to its conversion with `upgrade[N]` and `auto_upgrade_index=N`, and adds missing display names; running it again changes nothing | the classification and the pakset tree | the `.dat` files and `New/text/en.tab`; a dry run prints counts and writes nothing |
| `verify_pass.py` | reads the `.dat` files as written and compares every object's categories, guard key and consistency gates with the classification; checks that each auxiliary category appears in the provides masks of both faces and in the row's `aux`, that every fitted vehicle requires its single service in `requires` or its two dual services together in `requires_any` on the engine-side face, that no non-fitted vehicle requires an auxiliary service, that every fitted EP vehicle requires `ep` with its air pipe on the engine-side face, and that the seventeen numbered category names, descriptions and glyphs exist in `text/en.tab`, each glyph names an `Obj=menu` image with a cell inside the glyph sheet; checks each conversion's intro date, new-build retire date or `available_only_as_upgrade=1` flag, equivalence of its physical fields with the base object, and the matching base `upgrade[N]` and `auto_upgrade_index`; checks the seven heating variants' intro dates, availability, retire dates and donor upgrade links | the `.dat` files and the classification | a problem count by kind; counts of auxiliary-service vehicles and fitted EP vehicles with an engine-side EP requirement |
| `test_coupling_design.py` | runs twelve brake/coupler formations, three coaching-stock formations C1–C3, six auxiliary-service formations A1–A6 and variants V1–V6 (including the SR-CC double-head) through the pairing rule, checks the wider closed-end audit (the eighteen bidirectional locomotives, the Class 370/373 cab-end pairs and the retained front-only push-pull ends), and checks the hard masks for EP, steam heat, ETS, through pipe, through wiring and coaching stock and the unmet-mask result against a non-EP locomotive | the current inventory and the classification | one line per test and a failure count |
| `make_coupling_glyphs.py` | generates the 17 coupling-constraint glyphs in `New/gui/gui64/coupling_constraints.png` and their `Obj=menu` definitions in `New/gui/gui64/coupling_constraint_glyphs.dat`; names match the `coupling_constraint_<n>_glyph` translation keys in `New/text/en.tab` | none | the glyph sheet and menu dat file |
| `apply_coach_stock.py` | adds `coaching_stock` (category 16) to every standard-gauge passenger coaching vehicle, and the both-face requirement and `any` placement to the 442 non-brake Mark 1 and earlier vehicles whose faces are category-decided; idempotent | the current classification and `.dat` files | the `.dat` files and classification; a dry run prints counts and writes nothing |
| `heating_variants.py` and `apply_heating_variants.py` | define and apply the seven modernisation-plan diesel heating variants, their heat categories, dates, weights, ranges, partner-list additions and display names; idempotent | the variant definitions and classification | the `.dat` files, classification and `New/text/en.tab`; a dry run prints counts and writes nothing |
| `update_categories.py` | rewrites the category keys and the guard key of every object from the classification, touching only the objects that differ; use it after the first full pass | the `.dat` files and the classification | the `.dat` files; a dry run prints the list and writes nothing |
| `pairing_differential.py` | compares the pairing rule on the pakset before the pass with the rule on the current pakset, by orientation | `rail-inventory-2026-12-20.csv`, the current inventory and the classification | counts by role pair and `ai/temp/canonical-refusals.csv` |
| `audit_partner_lists.py` | checks every `Constraint` list against the categories and against the lists before the pass | the inventory before the pass, the current inventory and the classification | entries never honoured, entries honoured before and refused after, and faces whose list the pass replaced |
| `in_game_check.nut` | runs the twelve formations of `test_coupling_design.py` and the six auxiliary-service formations A1–A6 against the built pak through the engine's descriptor predicates, checks self-coupling for the eighteen bidirectional locomotives and the Class 370/373 rear-to-front cab pairs, assembles the valid formations in a rail depot, checks the guard headcounts (one guard on T12's two continuously braked brake carriages, two on the partly braked freight train and on two unfitted brake vans), assembles double-headed SR-CC and Class 52 pairs and checks their two drivers, assembles a double-headed Class 69 pair and checks its one driver, checks the Consist Order window compatibility predicate (`consist_order_t::vehicle_fits` and `get_constraint_state_color`), reads back the mask bits for EP, steam heat and ETS and their hard requirements (including the through-pipe GUV, through-wired 499, Southern air-only and ETS units, Class 73/74/66/90/47/21/67, Mark 1 Sub/RB and tube stock), and checks the coupling masks and formations of the Great Eastern dual-brake and Great Northern and Metropolitan automatic-vacuum conversions | the built pak and the engine's `tests/empty-16x16.sve` fixture | `COUPLING-INGAME` lines |
| `run_in_game_check.py` | stages `in_game_check.nut` with the fixture in the built pak's scenario directory, runs the engine with `-timeline 0` and removes the staged files | `in_game_check.nut`, the engine executable and the fixture | printed `COUPLING-INGAME` result and `ai/temp/coupling-in-game.log` |

`rail-inventory-2026-12-20.csv` is the inventory of the pakset as it stood before the pass.
`build_classification.py` and `pairing_differential.py` read it, because the classification
was built from that state and the comparison needs the earlier lists. The other scripts
read the current inventory, which `inventory_rail.py` regenerates.

`apply_pass.py` adds vehicles and removes lists, so it is run against a tree in the state
of the pakset before the pass. Running it twice adds the vehicles twice.
`apply_conversions.py --apply` runs on the tree after `apply_pass.py`: it adds the later
converted vehicles and sets the new-build retire date or `available_only_as_upgrade` flag,
`upgrade` link and `auto_upgrade_index` from the classification. It is idempotent. The
classification carries `new_retire` and `available_only_as_upgrade` on conversion rows: 45
conversions are purchasable new and carry the base object's retire date, and 48 conversions
are upgrade-only.

The 2026-12-21 follow-up changed the auxiliary declarations through `AUX_RULES` and the
`masks()` function in `build_classification.py`; `update_categories.py --apply` rewrote the
masks of the 543 affected objects. The follow-up record is
[follow-up-2026-12-21](follow-up-2026-12-21.md). The later 2026-12-21 work applied category
16 and the seven diesel heating variants with `apply_coach_stock.py` and
`apply_heating_variants.py`; the record is
[coaching-constraint-and-heating-variants-2026-12-21](coaching-constraint-and-heating-variants-2026-12-21.md).

## Open questions

- Whether every verification should read the guard and staff totals from an engine run rather
  than from the files and the pairing rule; `run_in_game_check.py` checks the design
  formations, auxiliary-service formations, guard headcounts and mask read-back on the built
  pak, while `verify_pass.py` checks all 2,487 objects and 93 conversions from the files.
- Whether the engine should let a face with a partner list enforce its category
  requirements, and whether it should support more than one any-of set per face; the
  verification gates read the masks, while the engine pairing rule does not test the
  requirements on a partner-list face (`tools/in_game_check.nut` reads those masks instead).
