---
status: draft
verified: none
---
# Private-car batch production

**Covers**: the car-specific mechanics of producing `Obj=citycar` assets: the
research pack, the car build brief, Stage B rendering, colourways and
compilation. The general method, builder selection, gates and correction
rounds are in [delegated-build](delegated-build.md). Mandatory visual controls:
[visual-asset-controls](visual-asset-controls.md). Stage detail:
[photo-to-pak-pipeline](photo-to-pak-pipeline.md) and
[ai-pipeline](ai-pipeline.md). Car fields and conventions:
[citycar](../objects/citycar.md). Current car coverage:
[citycar-asset-gaps](../objects/citycar-asset-gaps.md).

Status: draft. The general delegated workflow applies to all asset classes and
lives in [delegated-build](delegated-build.md).

## General method

Read [delegated-build](delegated-build.md) before this document. It defines the
roles of orchestrator and builder, the rule that the brief carries images
rather than shape, the use of the `general` subagent on `opencode/gpt-6.2-sol`,
the effort levels, Gate B, the orchestrator's evidence check and the
one-round default. This document adds only the mechanics specific to cars.

## Research pack

One research pack per car, saved under
`Git Blends/Pak128.Britain-blends/citycars/references/<slug>/`. That folder is
gitignored: reference photographs and brochure scans are third-party research
material and are never committed or pushed. Every item records its source; the
rules are in [calibration-sources](../calibration-sources.md).

1. **Identity.** Maker, model and exact generation, with UK production years
   confirmed from the image page or a maker source. A wrong generation
   silently produces a wrong car.
2. **Photographs.** Normally 1-3, covering the angles needed: a level side
   profile with wheels visible, a front three-quarter, a rear three-quarter,
   and the view showing the model's defining feature. Real photographs first;
   scale drawings where no suitable photograph exists. Record the source URL,
   the licence and one line describing each image.
3. **Basic dimensions.** Overall length, width, height and wheelbase from a
   published source. These calibrate scale; they supply no shape.
4. **Colour range.** The UK paint names offered on that generation, with the
   years each was offered. Omit rare colours; keep the colours actually common
   on the road.
5. **Colour shares and weight.** Colour-split `DistributionWeight` from the
   measured shares, era-adjusted where the measured years are later than the
   car, and the model's total weight from the parc evidence against the era
   anchor. Method and anchors: [citycar](../objects/citycar.md#colour-rule)
   and [citycar-parc-anchors](../objects/citycar-parc-anchors.md).
6. **Game values.** Per-colour intro and retire dates, speed, comfort, class
   bands, object name and copyright, and the `New/text/en.tab` entry.
   Conventions: [citycar](../objects/citycar.md#fields-one-objcitycar-per-colour).

The research pack is complete when the brief can be written without further
searching.

## Car build brief additions

Sections 1, 2, 3, 5 and 6 follow the template in
[delegated-build](delegated-build.md#build-brief). Section 4 adds:

```
Object prefix: <ObjectPrefix>. Save the metres master to
<blends>/citycars/4.5/<slug>.blend. Export the pak-scale .dae to
<blends>/citycars/4.5/<slug>.dae using axis factors X/Z 0.70942 and Y 0.56754,
applied to temporary copies with the metres state restored before saving.
Parts: lower body, upper body and glazing, four wheels, bumpers, lamps, grille
and any trim the photographs show. One <ObjectPrefix>Paint material; the
render driver looks up that exact name and a .001 suffix breaks the lookup.
Detail budget: at 128 px the car reads by silhouette, roof line, wheel
position, lamp shapes and colour. Build to that size.
```

The colour list is fixed in the brief; the builder does not choose colours.
The builder returns the colour list as JSON in the form
`[["blue", [r,g,b]], ...]` at `<blends>/citycars/<slug>-colours.json`.

## Car-specific rules

- **Build the whole family in one run.** If a model is worth building, build
  every major mark or generation with a different shell: the Cavalier means
  Mk1, Mk2 and Mk3; the Astra means every major mark; the Sierra means Mk1-Mk3.
  A single mark is acceptable where the later marks share the shell or are
  already in the tree, or where the run is a deliberate pipeline sample.
  `[USER-DIRECTION:2026-11-15]`
- **Glazing sits proud of the body.** Build each window as a separate panel
  0.01-0.02 m outside the body surface, with the windscreen visible from the
  front. Embedded or intersecting glazing has failed Gate B repeatedly.
  `[EXECUTION-VERIFIED:2026-11-16]`
- **Glazing colour is pure black.** The glazing material's diffuse colour is
  exactly `(0.0, 0.0, 0.0)`, shadeless, with zero specular and zero ambient;
  state the material name and values in the brief and the report.
  `[USER-DIRECTION:2026-11-16]` `[USER-DIRECTION:2026-11-20]`

## Return and integration

1. Check the builder's comparison images against the photographs as described
   in [delegated-build](delegated-build.md#orchestrator-checks-after-the-return).
   The builder's own assessment is not acceptance evidence.
2. Run `stageB_car_prepare.py` and `stageB_car_render.py` in headless Blender
   2.79, translate-only, with the colour list. Verify the files actually
   written: expected count, 128 x 128 RGBA, non-empty alpha.
3. Copy the renders into `New/citycars/images/` under
   `<slug>-<colour>_<VIEW>.png`.
4. Write one `obj=citycar` per colour, with a header recording identity,
   dimensions, paint names, share years, weight reasoning and the metres
   master path. Add the `New/text/en.tab` entries in the same change.
5. Compile with `make citycars DESTDIR=.` through MSYS2; the `make` binary is
   `C:\msys64\usr\bin\make.exe` when absent from `PATH`. Without `make`,
   run `./makeobj-extended PAK128 pak128.Britain-Ex/citycars.pak citycars/`
   from `New/`. The folder argument ends in a forward slash: without it
   makeobj writes an empty pak and exits 0, so check the packed-object count
   or the pak size.
6. Report to the maintainer for Gate C with the renders and photograph
   comparisons. Compilation and file checks do not substitute for that.

## Open questions

- Does GPT-5.6 Terra complete a photograph-matched car to the standard Sol
  reached? One measured run would answer it; no run has been made.
- How many cars can one builder session hold before its context degrades
  enough to justify a fresh session?
