---
status: draft
verified: New ex-15 working tree and Git Blends Pak128.Britain-blends working tree,
  2026-12-02 (three locomotives built, rendered, installed and compiled this day)
---
# Rail pipeline trial, 2026-12-02

**Covers**: the first use of the AI asset pipeline (photographs -> Blender 4.5 MCP geometry ->
headless Blender 2.79 render -> pakset integration) on rail vehicles, and the tooling findings
it produced. Parent: [ai-pipeline](ai-pipeline.md). Procedure controls:
[visual-asset-controls](visual-asset-controls.md). User assessment: the pipeline is a success
with rail. `[USER-DIRECTION:2026-12-02]`

## What was built

Three locomotives in one day, each photograph-referenced, Gate B matched against the
photographs by the orchestrator, rendered, installed and compiled into
`trains.pak`:

| Object | Type | Master (`Git Blends/.../trains/Locomotives/4.5/`) | Sprites (`New/trains/locomotives/`) | Data |
|---|---|---|---|---|
| `BR-Class99` | Stadler Class 99 bi-mode (electric, diesel), GBRf | `br-cl99-gbrf.blend`, 48 objects | `br-cl99-gbrf_*.png` | `New/trains/br-cl99.dat` |
| `BR-Class93` | Stadler Class 93 tri-mode (electric, battery, diesel), ROG | `br-cl93-rog.blend`, 33 objects | `br-cl93-rog_*.png` | `New/trains/br-cl93.dat` |
| `BR-Class69` | Class 56 rebuild (diesel), GBRf; upgrade-only from `BR-Class56` | `br-cl69-gbrf.blend`, 33 objects | `br-cl69-gbrf_*.png` | `New/trains/br-cl69.dat` |

Sprite framing was measured against the shipped convention: the Class 66 sprite (21.4 m)
carries 55 x 38 px of content in the 128 px canvas; the three new sprites measure 55 x 37,
53 x 37 and 49 x 34 for 21.5, 20.5 and 18.3 m bodies. All sprites share one isometric
orientation and canvas placement (checked by montage and by content bounding boxes).

## Findings (tooling work these produce)

1. **`stageA_export.py` does not serve the 4.5 pipeline.** It targets Blender 2.79 and does
   not apply the pak axis factors (X/Z 0.70942, Y 0.56754). All three builds exported with
   `anglia_mesh.py::export_pak()` in Blender 4.5 instead. Either teach `stageA_export.py` the
   scale-and-restore step or retire it in favour of the `export_pak` route.
2. **The Stage B attachment check is hull-centric.** `stageB_car_prepare.py` tests every
   object's bounding box against `<ObjectPrefix>_Hull`, which flags bogies, cab steps, ploughs,
   couplers and springs on any locomotive, because they attach to the underframe, not the body
   shell. Its no-hull mode (pass `-`) replaces the test with a connectivity check (every
   object overlaps at least one other), which is the right default for rail; all three
   locomotives passed it (40/48, 33 and 33 objects).
3. **The 2.79 Collada import greys glazing.** It retains `ambient = 1` and
   `use_shadeless = False` on imported materials regardless of the master's values. A small
   per-session fix pass setting the glazing material to shadeless with `ambient = 0` is
   required before every render (the masters themselves carry the correct state, per
   [visual-asset-controls](visual-asset-controls.md) Gate B). A future `sprite_render.py`
   should force this itself, as `stageB_car_render.py` does for its paint path.
4. **`dat_pass.py` cannot express multi-traction per-mode rows.** The engine's version 15
   encoding takes assembled list lines (`range=0, 28, 3092`); the target schema names the mode
   in the field (`range[battery]`), and the pass would insert literal bracketed keys. The
   mode lists are assembled by hand: the Class 99/93 target file verifies 32 of 42 rows
   unchanged with 10 per-mode rows as the documented exception; the single-mode Class 69 file
   verifies 20 of 20 unchanged through `dat_pass.py --write`. Teaching the pass to assemble
   mode lists would close this.
5. **Scene separation is not file separation.** A builder instructed to start "a new scene"
   built the Class 69 inside the open Class 93 master file; one save would have overwritten
   the finished Class 93 master (caught by the user). The rule now stated: every build starts
   in a NEW FILE, saved to its own master path before any geometry is created; a previous
   master on disk is never reopened for saving. The recovery removed the prior build's objects
   from memory (their masters were safe on disk) and saved under the new name; the Class 93
   master's timestamp and SHA-256 were verified unchanged.
6. **Windows path length rejected one reference file** (a long Wikimedia Commons name under a
   long workspace path). Local reference copies may need shortened names; the download keeps
   the source URL in the session record.
7. **`New/text/en.tab` is a key-line/value-line pair file**, not `key<TAB>value`:
   `translator::load_language_file_body` (`dataobj/translator.cc`) reads two lines per entry
   and skips pairs whose lines are equal. New entries are two-line pairs.
8. **Lettering policy at sprite scale, settled by the user this day.** Large, distinctive
   livery lettering is modelled (the Class 99's "GBRf" reads as an orange mark at 55 x 38 px;
   the individual letters merge and the numbers do not resolve — physically, 0.98 m letters are
   about 2.5 px tall). Small wordmarks ("GB Railfreight", "STADLER", "Rail Operations Group")
   are not modelled. `[USER-DIRECTION:2026-12-02]`
9. **Livery colours are a register, not a per-object sample.** The GBRf and ROG palettes are
   pinned in [liveries-and-special-colours](liveries-and-special-colours.md) and every future
   object of those liveries reuses the values verbatim, including elements that photograph
   differently (the Class 69's yellow-photographing nose takes the registered orange).
   `[USER-DIRECTION:2026-12-02]`

## What went through unchanged

The photograph-first method itself: every build ran the same loop — view all references, state
what each shows, measure from the images, build, same-angle Gate B captures beside the
photographs, sprite-size trial, orchestrator review of the comparisons, render, install. No
build needed an escalation; the fault classes that remained (angular cab shoulders, simplified
running gear, flat windscreen panels) were invisible or minor at sprite scale and are the same
class the user accepted on the first object.

## Engine-side items

- The trimode per-consumable-mode counters requested in
  `ai/temp/engine-note-trimode-counters.md` (per-mode `km_since_last_replenish[]`,
  `get_remaining_range()` combined-range planning, `replenish_from_electric_way()`) landed in
  the engine working tree on 2026-12-02 and are verified present; `BR-Class93` ships as a true
  tri-mode. `[EXECUTION-VERIFIED:2026-12-02]`
- The ASan debug build crashes in static initialisation, which blocks the `-generate_map`
  smoke test on that binary; the test passes on `Simutrans-Extended-ex-15-sdl3.exe`
  (`MAP-GEN: PASS size=64x64`). Recorded in `simutrans-extended-sources/ai/known-bugs.md`.

## Open questions

- Should `sprite_render.py` force the glazing material state itself (finding 3), removing the
  per-session fix pass?
- Should `dat_pass.py` grow multi-traction mode-list assembly (finding 4)?
- Should the Stage B preparation script take the connectivity check as its rail default
  (finding 2)?
