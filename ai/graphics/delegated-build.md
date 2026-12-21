---
status: draft
verified: none
---
# Delegated geometry build

**Covers**: the division of AI-authored visual-asset work between an
orchestrating agent and a delegated geometry Builder, for every asset class.
Parent: [graphics-pipelines](../graphics-pipelines.md). Mandatory visual
controls: [visual-asset-controls](visual-asset-controls.md). Stage detail:
[ai-pipeline](ai-pipeline.md). Model evidence:
[model-selection](model-selection.md). Car-specific application:
[car-batch-production](car-batch-production.md).

## Why the work is divided

Geometry authoring needs the strongest available model. The surrounding
research, integration and arithmetic work is cheap by comparison. The Orchestrator keeps the
research pack, the build brief, file routing, `.dat` and text entries, Stage B
rendering, compilation and the first review of the gate evidence. The Builder
keeps the photograph self-test, Stage A geometry, Gate B comparisons, the
metres master and the pak-scale `.dae`. The maintainer judges appearance at
Gate C and decides any escalation.

The recorded failure class is code that runs and builds the wrong shape, most
often from poor geometric foresight in otherwise correct code
([model-selection](model-selection.md#where-failures-come-from)). Supplying the
Builder with the reference images themselves and requiring comparison against
them addresses that failure class.

## Terms

- **Orchestrator**: the agent that researches the subject, writes the brief,
  integrates the result into the pakset and reports to the maintainer.
- **Builder**: the delegated agent that builds the Stage A geometry in one
  live Blender 4.5 MCP session.
- **Build brief**: the single message from the Orchestrator to the Builder
  that carries the reference files, the calibration measurements, the output
  paths and the gates.
- **Reference pack**: the local folder of photographs, drawings and source
  notes that the Orchestrator supplies to the Builder.
- **Metres master**: the Blender 4.5 `.blend` that stores the asset at real
  dimensions. The pak-scale `.dae` is exported from it without changing the
  stored dimensions.
- **Gate A, Gate B, Gate C**: the reference gate, shape-match gate and human
  acceptance gate defined in
  [visual-asset-controls](visual-asset-controls.md#control-system).

## Hard rule: the brief carries images, not shape

**The Builder must receive the reference image files and must view them before
any geometry.** A brief that conveys shape in words -- a profile description,
a proportion list or a named body feature -- is refused however detailed it
is. The images are the only authority on shape; published dimensions calibrate
scale and supply dates, weights and performance figures.

The Builder may not delegate the geometry further. Research and build stay in
one Builder session so that the images measured at the start remain in context
while the geometry is built. Gate A is satisfied twice: the Orchestrator
establishes the images and basic measurements before writing the brief, and
the Builder views each image and states what it shows before modelling. A
Builder that cannot see the images stops and reports that.

These rules bind every delegated geometry run, including aircraft, ships,
rail vehicles and road vehicles. Car-specific mechanics are in
[car-batch-production](car-batch-production.md).

## Builder selection

The default Builder is `opencode/gpt-6.2-sol`, dispatched as the `general`
subagent with that model set. The `blender-geometry` subagent runs a headless
Blender 2.79 measure-render loop; the `general` subagent is the dispatch route
for this workflow. The Sol family is the only model family recorded as
successful on this project's Blender MCP work, which is the reason for
retaining it
([model-selection](model-selection.md#local-blender-mcp-model-experience)).
`[USER-DIRECTION:2026-11-18]`

Effort is set on the model string:

| Asset | Effort |
|---|---|
| Motorcycles, small cars, small vans | `#low` |
| Cars with complex or multi-plane glazing, lorries, buses | `#medium` |
| Aircraft and ships | `#high` |

`[USER-DIRECTION:2026-11-16]`

Builds are serial: one live Blender session drives one Blender instance. Keep
the session open across a family of assets to avoid reloading references. Do
not spend Builder tokens on research, `.dat` writing, text entries or
compilation.

## Build brief

The brief is one message, in this order:

```
TASK: build the <subject> <variant> for pak128.Britain-Ex, Stage A only.

1. REFERENCE OWNERSHIP
   Read visual-asset-controls.md and geometry-pitfalls.md first. Open every
   image in the reference pack. Before any modelling, state one line per image
   describing what it shows and its angle. Stop if an image does not show the
   subject, or if an image cannot be viewed.

2. REFERENCE FILES
   <absolute path> -- <what it shows, angle>
   <absolute path> -- <what it shows, angle>
   <absolute path> -- <drawing, if any>

3. MEASUREMENTS (calibration only; shape comes from the images)
   Overall dimensions and other published figures, with sources. Measure
   proportions from the images and reconcile them; report disagreements
   instead of choosing silently.

4. WHAT TO BUILD
   Object prefix. Absolute paths for the metres master and the pak-scale
   .dae. The scale factor and axis convention for the asset class. Material
   names and values, including the required pure-black shadeless glazing.
   The detail budget at the sprite's actual size.

5. GATES
   Gate B: capture the model at each reference angle beside the photograph;
   iterate until silhouettes match. Then capture a full turn and check for
   gaps, floating parts and surfaces that contradict a matched view. Keep
   every comparison image under ai/temp/.
   Escalation: a shape-defining feature that the Builder cannot express is a
   stop condition, reported to the Orchestrator.

6. RETURN
   Metres master, pak-scale .dae, comparison images, object list with world
   bounds, material names and values, and a compliance section stating what
   each reference image shows and which Gate B comparison was made from it.
```

Rules for the brief: name parts and materials rather than describing shape;
give absolute paths; state the colour or livery list once where the asset has
discrete liveries; name one asset or one family sharing a shell per brief.

## Orchestrator checks after the return

1. Open every comparison image and judge it against the photograph. A
   Builder's statement that the silhouette matches is not evidence; agents
   have accepted plainly wrong shapes after looking at them
   ([visual-asset-controls](visual-asset-controls.md#what-a-run-actually-needs)).
2. A mismatch goes to the maintainer with the photograph, the same-angle
   capture and the specific faults. It does not go back to the Builder
   automatically.
3. A first pass that passes this check proceeds to Stage B. Stage B is
   translate-only, uses the class's verified render rig, and writes 128 x 128
   RGBA views with non-empty alpha. Blender 2.79 can exit 1 after a complete
   render, so inspect the files rather than the exit code.
4. Install the images, write the `.dat` and text entries, compile, run the
   field and evidence gates, and present the sprites for Gate C.

## Correction rounds

A delegated build gets one paid geometry pass by default. The Orchestrator
reports a mismatch; the maintainer chooses acceptance, one correction round,
or dropping the asset. An authorised round goes back to the same Builder
session with the authorised faults only. This rule prevents automatic rounds
on differences that the maintainer would accept at once.
`[USER-DIRECTION:2026-11-15]`

Raise a fault when the outline fails to read as the subject at the sprite's
size, a defining feature is missing or mirrored, parts float or intersect, or
the model contradicts a reference photograph in a way a viewer would notice
at that size. Do not spend a round on detail invisible at that size. The
size-based strictness scale is in
[visual-asset-controls](visual-asset-controls.md#strictness-scales-with-the-objects-size).

## Failure guards

| Failure | Guard |
|---|---|
| Brief states shape in prose and the Builder never opens the images | The brief orders the Builder to describe each image before modelling; a report without that section is rejected |
| Builder accepts its own render | The Orchestrator views every comparison before Stage B |
| Orchestrator sends repeated corrections | Every mismatch goes to the maintainer; one round by default |
| Metres master saved at pak scale | Export applies the scale to temporary copies and restores the metres state |
| Wrong model or effort chosen | Use `general` with `opencode/gpt-6.2-sol` and the effort for the asset class |
| Builder loses the Blender connection | Reopen 4.5 with the saved master, verify the connection and continue the same session ([blender-mcp](blender-mcp.md)) |

## Open questions

- Does the one-pass default suit modify-existing work as well as new builds?
- Which effort level is appropriate for buildings, signs and other non-vehicle
  assets?
- Does a fresh Builder session with the same reference pack hold the same
  quality as a continued session?
- Should the Builder return the `.dae`, or should the Orchestrator re-export it
  from the metres master to keep the scaling step under one owner?
