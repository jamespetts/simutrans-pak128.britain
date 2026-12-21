---
status: stub
verified: none
---
# Pakset user interface

**Covers**: pakset-specific interface objects: symbols, menus, cursors, and miscellaneous UI
images, including button graphics.

## Initial facts

- Source folder: `New/gui/`. Object types used there are `symbol`, `menu`, `cursor`, and `misc`.
  `[CODE New master @ e36ec2321]`
- `New/gui/gui128/` contains `BigLogo.dat`, `misc_images-128.dat`, `new_cursor.dat`, and
  `OTRP_Arrow.dat`. `New/gui/gui64/` contains `evaluation-icons.dat`, `goods-category.dat`,
  `gui_extended_symbols.dat`, `new_menus.dat`, `skins-64.dat`, and `symbols-64.dat`.
  `[CODE New master @ e36ec2321]`

## Coupling-constraint glyphs

Each of the 17 coupling categories has an `Obj=menu` image in
`New/gui/gui64/coupling_constraint_glyphs.dat`, keyed by the
`coupling_constraint_<n>_glyph` translation value in `New/text/en.tab`. The sheet
`New/gui/gui64/coupling_constraints.png` is 6 x 3 cells of 64 pixels, with each
16 x 16 glyph at the top-left of its cell; the generator is
`New/ai/coupling/tools/make_coupling_glyphs.py`. The engine displays the glyph in
the depot specification, vehicle details and Fleet Management constraint rows.

## Planned sections

- Symbols, menus, cursors, and skins: what each controls.
- Button graphics and theme images.

## Open questions

- Which UI image slots does Simutrans-Extended require or allow a pakset to supply, and how are
  they documented?
