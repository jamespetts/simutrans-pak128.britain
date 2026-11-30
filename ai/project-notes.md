---
status: stub
verified: New ex-15 @ e01f6b504 (cost-pass-2026-11-29), 2026-11-29
---
# Project notes

**Covers**: short cross-cutting notes that are easy to miss and apply to many tasks. Read at the
start of most tasks.

## Hard rule: photographic reference (2026-11-15)

**ALL visual asset creation MUST use direct reference photographs of the real subject (or
scale drawings if photographs cannot be found). This binds the agent actually driving the
Blender MCP session: that agent must work from the photographs itself — look at them,
measure the subject's proportions from them, and iterate the geometry against them. NEVER
build shape from text descriptions, dimension tables or memory: text cannot convey shape.
If reference photographs (or drawings) cannot be found, STOP and prompt the user to supply
them. No geometry is built without photographic (or drawing) reference in hand.**
`[USER-DIRECTION:2026-11-15]`

**Every 2D-image-to-.blend run also captures views of the model regularly during
construction, each from the same angle as one of the reference images, and matches the
model at those angles; views with no reference image are rendered too and must be coherent
with the matched ones (no gaps, no floating parts).** Full rule:
[graphics/visual-asset-controls](graphics/visual-asset-controls.md) (Gate B, same-angle
capture rule). `[USER-DIRECTION:2026-11-15]`

## Notes

- The base workspace root is not a git repository. Only `New/` and
  `Git Blends/Pak128.Britain-blends/` are in-scope repositories; do not interact with any other
  repository even where a `.git` directory exists. `[CODE base filesystem, 2026-09-19]`
- `.dat` files are text but may be reported as binary by some readers; read them as text.
  `[CODE New master @ e36ec2321]`
- Pakset `.dat` values are consumed by Simutrans-Extended. Changing capacities, constraints,
  prices or other save-relevant fields can affect existing savegames and network games; see
  [pakset-compatibility](pakset-compatibility.md) before doing so.
- Every number derived from historical data must name its source, in the header of the file
  that holds it and in the dataset registry. A number with no recorded source counts as an
  estimate and must be labelled as one. Rule and registry:
  [calibration-sources](calibration-sources.md). `[USER-DIRECTION:2026-11-15]`
- Translation texts are a required part of every new asset: each new object needs its
  `New/text/en.tab` entry as part of creation, not as a later follow-up
  ([translations-and-text](translations-and-text.md)). `[USER-DIRECTION:2026-11-15]`
- The pakset has two halves kept in two repositories: the compiled sources in `New/` and the
  Blender meta-sources in `Git Blends/Pak128.Britain-blends/`. A graphics change normally starts
  in the latter and ends as `.png` files in the former.
- AI `.blend` work runs in a live Blender 4.5 session through MCP; that is the only
  process shown to work to any extent, and the extent is still being established (2026-11-15).
  Under the superseded pre-MCP script pipeline, novel `.blend` creation was unstable while
  minor edits and the `.blend`→`.pak` pipeline were workable. AI readings of renders inform
  iteration but are not verification. Status and failure record:
  [graphics/blend-creation](graphics/blend-creation.md); procedure:
  [graphics/ai-pipeline](graphics/ai-pipeline.md).
  `[RECOLLECTION:2026-09-27]` `[USER-DIRECTION:2026-11-15]`
- Private cars are produced by a divided workflow: the orchestrating agent researches
  identity, photographs, dimensions, colour range and dates, writes a build brief that carries
  the image files, and does the `.dat`, text entry and compile; a delegated builder agent on
  GPT-6.1 Sol builds the geometry in the live Blender MCP session. The builder must view the
  photographs itself and measure shape from them — a brief that describes shape in words is
  forbidden. A badly wrong build is reported to the user, not sent back for automatic
  correction: correction rounds cost frontier tokens and are the user's decision. Roles, brief
  template and handover files:
  [graphics/car-batch-production](graphics/car-batch-production.md). `[USER-DIRECTION:2026-11-15]`
- Acceptance strictness follows the asset's size on screen: motorcycle outfits and the smallest
  cars are judged on their outline alone; cars get the outline plus defining features; trains,
  ships and aircraft get progressively stricter treatment, though all remain low-poly. Full
  scale: [graphics/visual-asset-controls](graphics/visual-asset-controls.md#strictness-scales-with-the-objects-size).
  `[USER-DIRECTION:2026-11-15]`
- Third-party research material — reference photographs, brochure scans, downloaded
  documents — stays local and is never committed or pushed. Both blends repositories are
  public; only material we hold rights to may be published. In the blends repository,
  `citycars/references/` and `*/references/` are gitignored for this reason.
  `[USER-DIRECTION:2026-11-15]`
- **Downloaded reference material is stored in `Research/` at the workspace root, never in
  `ai/temp/`.** `ai/temp/` is deliberately cleared at the end of every session, so anything placed
  there is disposable by design; `Research/` is not cleared and already holds the Matthews thesis
  and the BR facts and figures volumes. Every figure read from a source must in any case be
  transcribed into the committed knowledge base with its page reference, so that the loss of a
  local copy never loses the claim. `[USER-DIRECTION:2026-11-27]`
- Before selecting a model for Blender MCP, read the
  [local model experience](graphics/model-selection.md#local-blender-mcp-model-experience):
  the user identifies GPT 6.1 Sol as the only successful model so far and a Terra model
  (as offered, GPT-5.6 Terra) as worth trying; the unsuccessful models are recorded there.
  `[USER-DIRECTION:2026-11-15]` `[RECOLLECTION:2026-11-15]`
- Decomposition is a last resort, not a default. Subtract a component from a combined cost
  figure only where a source gives a confirmed combined total, the component is not stated
  separately, and the basis has been assessed against the data. Where a source gives a component
  individually for a vehicle, use it directly and never decompose. If data contradict a
  decomposition formula for any vehicle or set, reconsider the formula — discard, modify or
  limit it — rather than only flagging the row. Rule and treatments:
  [vehicle-cost/source-composition](vehicle-cost/source-composition.md). `[USER-DIRECTION:2026-11-25]`
- Maglev prices use the costs of overseas maglev systems adjusted for differing labour costs,
  because there are no mainline maglevs in Britain. Rule, evidence, conversion and open
  questions: [vehicle-cost/maglev-costs](vehicle-cost/maglev-costs.md). `[USER-DIRECTION:2026-11-25]`
- **The decomposition rule: complete every cost field and charge no component twice.** Where a
  data source has one combined figure covering several cost fields, and no obtainable source
  provides a breakdown, estimate a decomposition from inferences drawn from surrounding
  evidence, then cross-check the result for plausibility and coherency. An empty overhaul field
  means that the vehicle is never overhauled in game. The failure modes that motivated this rule
  are recorded in [pass-history](cost-balancing/pass-history.md). Full rule, worked examples and
  the acceptance test:
  [vehicle-cost/maintenance-decomposition](vehicle-cost/maintenance-decomposition.md) standing
  rule 0; automated check:
  [wb_audit_coherence](cost-balancing/wb_audit_coherence.py). `[USER-DIRECTION:2026-11-25]`
- **A depot's price is its `.dat` `cost`; `cost_depot_<waytype> × level` is the fallback.** The four
  settings cover rail (including tram, narrow gauge, maglev and monorail), road, water and air. A
  depot's `cost` is charged unscaled; `cost_depot_*` is a savegame setting. Depot maintenance is
  charged through the `.dat` `maintenance` field, unscaled at 0.00792622 GBP per raw per month.
  `level` is the depot size. Engine route:
  [engine-feature-gaps](engine-feature-gaps.md#per-object-depot-price); figures:
  [cost-balancing/research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §4 and
  [cost-balancing/dat-pass-2026-11-29](cost-balancing/dat-pass-2026-11-29.md).
  `[CODE simutrans-extended ex-15 working tree, 2026-11-29]`
- **Mean annual distance is a class and era table, not a per-row default.** The value converts an
  overhaul interval in years to the engine's kilometre field and sets the reference duty for the
  fixed/per-km split. The table, its evidence and the rows it applies to:
  [vehicle-cost/mean-annual-distance](vehicle-cost/mean-annual-distance.md); check:
  `cost-balancing/wb_distance_check.py`. `[CODE New ex-15 @ 70a098c64 (working tree)]`
- **Range and replenishment cover every fuelled vehicle.** A `range` and a
  `replenishment_seconds` value are written on every steam, diesel, petrol, turbine and battery
  vehicle and on horses; sail, electric, hydrogen, unpowered and human-powered stock carry neither.
  Ships use full-bunker endurance and a full-bunker dwell. Direct capacities exist for a minority
  of classes; the rest are class estimates with the anchor, rung and confidence in the row. The
  applied record is
  [cost-balancing/range-replenishment-pass-2026-11-30](cost-balancing/range-replenishment-pass-2026-11-30.md);
  the audit is `cost-balancing/audit_range_coverage.py`. `[USER-DIRECTION:2026-11-30]`
- **Estimates are per object, not per class.** An `ESTIMATE` value is a stated function of the
  object's own characteristics (power, weight, era, duty) and its class anchor, within the evidence
  band; the formula and arithmetic are in the row's basis. A constant is admissible only where the
  members are physically identical in the determining characteristic, or the evidence cannot
  distinguish them and the basis says so. The rule applies to every field and every object. Full
  statement and examples: [evidence-standards](evidence-standards.md#estimates-are-per-object);
  the gate is `validate_evidence.py`. `[USER-DIRECTION:2026-11-30]`
- **When the research subagent's provider blocks or censors a response, relaunch the same task as
  a `general` subagent.** Do not retry the blocked provider for that task. The provider block is
  recorded in the affected report; the `general` route has working search and write access.
  `[USER-DIRECTION:2026-11-30]`

## Planned sections

- Further cross-cutting facts as they are discovered.

## Open questions

- Are there other recurring facts that deserve to be here rather than in a domain doc?
