---
status: stub
verified: New ex-15 @ b42b8dc1c, 2026-12-22 (coupling pass, conversion follow-up, EP/steam-heat/ETS hard constraints, coaching_stock category 16, diesel heating variants, indexed payload rule, staff wage timescale correction, release pipeline, development version string and operator-name rule recorded)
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

- **The base workspace root is not a git repository. Only `New/` and**
  `Git Blends/Pak128.Britain-blends/` **are the in-scope repositories.** Do not interact with any
  other repository even where a `.git` directory exists. `[CODE base filesystem, 2026-09-19]`
- `.dat` files are text but may be reported as binary by some readers; read them as text.
  `[CODE New master @ e36ec2321]`
- **Comments in `.dat` files occupy their own `#` lines above the key they annotate.** `makeobj`
  preserves trailing `#` text verbatim on string and cross-reference keys (such as `freight=`,
  `sound=`, `smoke=`, `constraint`, and `upgrade`), which causes unresolved cross-reference fatal
  errors or broken resource names. Place every comment on a standalone `#` line; never append an
  inline `#` comment to any `key=value` line. Automated checks: `New/ai/validate_field_semantics.py`
  (`STRING_XREF_KEYS`) and `New/ai/cost-balancing/dat_pass.py`. `[USER-DIRECTION:2026-12-08]`
  `[CODE simutrans-extended ex-15 descriptor/writer/vehicle_writer.cc]`
- **Indexed `.dat` keys are read from index 0 up to the first absent index.** The vehicle writer
  reads `payload[0]`, `payload[1]`, ... and stops at the first key that is absent. A vehicle with
  only `payload[3]=9` compiles without a diagnostic and has zero capacity, because the writer
  falls back to the unindexed `payload` key (default 0). Declare every lower index, including
  zeros, before the class that carries capacity. Details:
  [objects/vehicle-fields](objects/vehicle-fields.md#capacity-comfort-and-loading).
  `[CODE simutrans-extended ex-15 descriptor/writer/vehicle_writer.cc]`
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
- Geometry work uses a divided workflow: an orchestrating agent researches the subject and
  writes a brief that carries the image files, and a delegated builder builds Stage A geometry
  in the live Blender MCP session. The builder must view the photographs itself and measure
  shape from them; a brief that describes shape in words is forbidden. A badly wrong build is
  reported to the user, not sent back for automatic correction: correction rounds cost frontier
  tokens and are the user's decision. Roles, builder selection and brief template:
  [graphics/delegated-build](graphics/delegated-build.md); car-specific mechanics:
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
  `level` is the fallback price multiplier read by `simtool.cc:get_depot_price` only when a depot
  omits an explicit `cost`, while `max_vehicles_under_maintenance` sets simultaneous active
  maintenance positions. Engine route:
  [engine-feature-gaps](engine-feature-gaps.md#per-object-depot-price); current applied register:
  [cost-balancing/depot-maintenance-capacity-2026-12-07](cost-balancing/depot-maintenance-capacity-2026-12-07.md).
  `[CODE simutrans-extended ex-15 working tree, 2026-12-07]`
- **Mean annual distance is a class and era table, not a per-row default.** The value converts an
  overhaul interval in years to the engine's kilometre field and sets the reference duty for the
  fixed/per-km split. The table, its evidence and the rows it applies to:
  [vehicle-cost/mean-annual-distance](vehicle-cost/mean-annual-distance.md); check:
  `cost-balancing/wb_distance_check.py`. `[CODE New ex-15 @ 70a098c64 (working tree)]`
- **Vehicle cost fields are a duty-coherent pair.** `fixed_cost` carries 60 per cent of the annual
  maintenance head and `runningcost` 40 per cent, so the pair implies one annual duty:
  `(fixed_cost x 0.0118893 x 2/3) / (mean_rc x 0.00005208)`, which must equal the object's measured
  or class duty within 6 per cent. The engine charges the mean of `runningcost` and
  `max_running_cost`, so a wear rebase must set `runningcost = T x 2/(1+M)` and
  `max_running_cost = T x 2M/(1+M)`; setting the base to the target overcharges by 7-13 per cent.
  `upgrade_cost` must not exceed `cost`. Run
  `py -3 New/ai/cost-balancing/validate_traction_maintenance.py` after every cost pass; it exits 1 on
  a hard failure. The 2026-12-05 forensic audit records the defect this catches: the Class 66's pair
  implied a 150,087 km duty against its measured 88,900, while the Class 90 used the 113,000 km
  band, which inverted the per-kilometre ordering even though the electric was cheaper per kW.
  Method: [vehicle-cost-model](vehicle-cost-model.md); record:
  [cost-balancing/forensic-electric-diesel-maintenance-2026-12-05](cost-balancing/forensic-electric-diesel-maintenance-2026-12-05.md);
  anomalies: [consistency-anomalies](consistency-anomalies.md) A14-A23.
  `[USER-DIRECTION:2026-12-05]`
- **Range and replenishment cover every fuelled vehicle.** A `range` and a
  `replenishment_seconds` value are written on every steam, diesel, petrol, turbine and battery
  vehicle and on horses; sail, electric, hydrogen, unpowered and human-powered stock carry neither.
  Ships use full-bunker endurance and a full-bunker dwell. Direct capacities exist for a minority
  of classes; the rest are class estimates with the anchor, rung and confidence in the row. The
  applied record is
  [cost-balancing/range-replenishment-pass-2026-11-30](cost-balancing/range-replenishment-pass-2026-11-30.md);
  the audit is `cost-balancing/audit_range_coverage.py`. `[USER-DIRECTION:2026-11-30]`
- **Estimates are per object, with variation inside every estimated class.** An `ESTIMATE` value
  is a stated function of the object's own characteristics (power, weight, era, duty, qualitative
  reliability) and its class anchor, within the evidence band; the formula and arithmetic are in
  the row's basis. Where physical and qualitative evidence cannot distinguish two distinct vehicle
  classes in the same estimated class, apply deterministic seeded variation keyed on the physical
  family or diagram stem inside the class's evidence band. Identical values across objects require
  an evidence-based reason for identity — members of one physical asset family in
  `New/ai/cost-balancing/vehicle-families.csv`, cars of one fixed trainset, or a legally uniform
  statutory calendar limit. Full statement and examples:
  [evidence-standards](evidence-standards.md#estimates-are-per-object); the gate is
  `New/ai/validate_evidence.py`. `[USER-DIRECTION:2026-11-30]` `[USER-DIRECTION:2026-12-13]`
- **Passenger comfort uses explicit journey times, never legacy comfort points.** Every
  passenger vehicle (`Obj=vehicle`, `freight=Passagiere`) and private car (`Obj=citycar`) in
  Pak128.Britain-Ex calibrates and declares `maximum_comfortable_journey_minutes` and
  `maximum_tolerable_journey_minutes` (indexed `[i]` on multi-class vehicles, or their `_tenths`
  forms) directly in minutes. Legacy 0–255 `comfort` and `comfort[i]` keys are deprecated engine
  fallbacks (`descriptor/vehicle_desc.cc`) that this pakset does not use: omit them from new
  vehicles and leave them unused when calibrating or revising passenger comfort. Full rules:
  [comfort-calibration](comfort-calibration.md) and [comfort/player-vehicles](comfort/player-vehicles.md).
  `[USER-DIRECTION:2026-12-14]`
- **An overhaul is a major overhaul, never a routine maintenance check.** `max_distance_between_overhauls`
  (game km = `historical_km / 76.0917`), `max_months_between_overhauls` (game months), and
  `max_takeoffs` (aircraft heavy structural flight cycles, scaled to game takeoffs via
  `historical_cycles / 76.0917` because `air_vehicle.cc` counts literal in-game takeoffs) represent
  the major works overhaul
  (steam general repair with boiler lift, diesel/electric heavy general works overhaul, multiple-unit
  C6/heavy works overhaul, carriage C1/full renovation, wagon General Repair, tram major body/truck
  overhaul or mid-life refurbishment, road major chassis/engine rebuild, ship Special Survey,
  aircraft heavy D-check or complete airframe overhaul, and horse working-life replacement). Routine
  examinations, C-checks, annual dockings, and light periodical visits belong in routine maintenance
  (`maintenance_interval_months`, `fixed_cost`, `runningcost`, and availability). Zero-cost
  auxiliary sections (`cost=0`: steam tenders, unpowered Garratt sections, zero-cost articulated
  tram parts, cargo holds) carry `0` so the coupled paid vehicle owns the overhaul event without
  spurious zero-cost depot visits. `overhauls_before_max_cost` must be at least `1` whenever
  `max_overhaul_cost > initial_overhaul_cost` because `sigmoid(overhauls, 0)` returns `0` in
  `utils/simrandom.h`. Applied fleet-wide record:
  [cost-balancing/overhaul-redesign-pass-2026-12-14](cost-balancing/overhaul-redesign-pass-2026-12-14.md).
  `[USER-DIRECTION:2026-12-13]`
- **When the research subagent's provider blocks or censors a response, relaunch the same task as
  a `general` subagent.** Do not retry the blocked provider for that task. The provider block is
  recorded in the affected report; the `general` route has working search and write access.
  `[USER-DIRECTION:2026-11-30]`
- **Fuel is charged on mechanical work, and the pakset writes one measured form.** Every powered
  land mode carries a measured `fuel_per_kwh` and no `fuel_per_km`; water and air carry a measured
  `fuel_per_km` and no `fuel_per_kwh`. A direct `fuel_per_kwh` is per engine or motor output kWh;
  the charge divides the rail work by `gear * power_output_ratio`, so every land value is stated at
  that boundary by multiplying the measured rail- or wheel-boundary value by the factor. The
  conversion preserves the charge per rail or wheel kWh and makes the reference fuel per km and the
  modelled tank the measured values, because the charge and the reference use the same factor; the
  applied rows are [fuel/land-output-boundary-targets](fuel/land-output-boundary-targets.csv).
  Where the retained
  factor is a service calibration rather than the literal transmission, the stored value is per
  model output kWh and the two are recorded separately in `New/ai/physical-register.csv`. The old
  `fuel_per_kwh = 1` marker is removed from the 353 water and air modes; a fresh makeobj build
  rejects it.
  The one-force package, the field defaults and the water, air and land data actions are in
  [fuel/engine-one-force-handoff](fuel/engine-one-force-handoff.md). The 2026-12-04 data pass wrote
  `water_resistance` for 191 displacement hulls, `air_resistance` for every rail, road and air
  object, a measured `aux_fuel_per_hour` for every fuelled object, the aircraft altitude, ground
  fuel and drag, and the fuel densities; the engine physics probe passes 2,316 checks with 0
  failures. The pass record is [fuel/pass-2026-12-04](fuel/pass-2026-12-04.md). `fuel.tab` is net of
  duty, VAT and the Climate Change Levy; duty is a separate `fuel_duty[engine,waytype]` series in
  `prices.tab`. A game binary older than the version-17 reader rejects the pak with
  `Incompatible pak file version ... number 17`; rebuild the engine before running the smoke test.
  `[CODE New working tree, 2026-12-04]`
- **Movement power is the literal transmission; the tank is read against a rate the range was not
  computed with.** `gear` scales both power and force in `descriptor/vehicle_desc.cc`
  (`g_power = power × gear × power_output_ratio / 64`,
  `g_force = tractive_effort × gear × force_output_ratio / 64`) and also divides the fuel charge.
  Every registered land mode now carries its literal transmission (rail/wheel 100, motor shaft 95,
  diesel-electric 85, hydraulic 82, mechanical 88, road gearbox 88, linear motor 100), with two
  measured service calibrations in `power_output_ratio`: road passenger diesel at 0.6512 (1969
  Atlantean road test) and trolleybus at 0.798 (1949 Sunbeam road test). The fleet record is
  [fuel/land-gear-literal-targets](fuel/land-gear-literal-targets.csv); 1,056 register rows are
  `approved`. Separately, `range` is service endurance derived from measured capacity and service consumption,
  while the engine derives a mode's tank as `range × reference fuel per km` at the light reference
  condition (`vehicle_desc_t::get_tank_capacity()`). 978 of 1,080 land fuelled modes therefore model
  a tank outside 10 per cent of the capacity (median 0.641), and the Class 99's 3,000 litres models
  as 756. The performance effect is 0.08-1.28 per cent of the moving mass for the comparative
  formations; the fuel bill is unaffected because the charge is by work. Steam models coal only;
  the engine has no water capacity field. The model, extent and audits are in
  [fuel/transmission-and-range-root-cause](fuel/transmission-and-range-root-cause.md).
  `[CODE New working tree, 2026-12-04]`
- **The fuel and physics pass is complete.** It is recorded in
  [fuel/gate-status](fuel/gate-status.md) as **COMPLETE (2026-12-05)**. One fuel-charge model question
  remains open: one constant `fuel_per_kwh` per mode cannot express the part-load and duty-cycle rise
  measured by five comparative checks, and whether to charge from a load-dependent curve is an engine
  model decision recorded in `simutrans-extended-sources/ai/known-bugs.md`. The field-semantics gate
  reports 0 live errors and 0 live warnings; the 31 `gear` errors and 33 warnings in
  `New/livery-trains/` are dormant under the folder's deprecation. The gate chain, the physical
  register and the model record are [verification-protocol](verification-protocol.md),
  [fuel/transmission-and-range-root-cause](fuel/transmission-and-range-root-cause.md) and
  [fuel/gate-status](fuel/gate-status.md). A pass is complete only when every gate is green; an
  engine model question does not block a pakset pass.
  `[USER-DIRECTION:2026-12-05]`
- **`New/livery-trains/` is fully deprecated.** `[USER-DIRECTION:2026-12-04]` It is not in
  `New/Makefile`, is not compiled into the pak, and is not an authoritative source for any
  pass. Do not edit it, do not include it in coverage counts, and do not treat its objects as
  live. Its 31 `gear` errors are dormant; they block any future compile of that folder, not
  the current pak. [repo-map](repo-map.md) and [objects/vehicle](objects/vehicle.md) record
  the rule.
- **Published power and transmission ratio convention.** `[USER-DIRECTION:2026-12-04]` The
  `.dat` `power`, `tractive_effort`, `speed` and `weight` values are always the published
  numbers. `gear`, `power_output_ratio` and `force_output_ratio` are transmission-loss model
  parameters, set so the effective power at the rail (or at the wheel for road) matches the
  published at-rail/at-wheel figure. If the published figure is already at the rail or wheel,
  the ratio is 100 per cent; applying a transmission loss again double-counts it. If the
  published figure is the motor or engine rating, apply the real transmission loss. Steam is
  measured at the rail and uses `gear=100`. Never change a published power value to
  compensate for a gear error. An existing gear value validated by in-game acceleration
  testing is not replaced by a theoretical transmission loss without a new in-game
  acceleration test; the 50 per cent diesel value is the standing example. Full rule:
  [verification-protocol](verification-protocol.md) section 3.1 and
  [objects/vehicle-fields](objects/vehicle-fields.md).
- **A recurring cost is never a share of capital.** `maintenance`, `fixed_cost` and
  `fixed_maintenance` are rates per unit of their own driver (route-kilometre-year,
  square-metre-year, object-year); the drivers are extent, traffic, component count and
  maintenance regime, not construction price. A share of capital is admissible only with
  an evidenced scaling law for that asset type, or a stated inference after thorough
  analysis; no routine-maintenance row in the pakset currently meets that test, so the
  existing ratio-based rows are unverified estimates. Ask "would this value change if
  the capital changed, and should it?". Within a class with one measurement, small
  analytic adjustments for a named qualitative trait are permitted; fabricated
  resolution and false uniformity are both refused. Rule, failure record and detector:
  [maintenance-not-a-share-of-capital](maintenance-not-a-share-of-capital.md),
  `cost-balancing/audit_capital_proportional.py`, hard rule 21 in `AGENTS.md`.
  `[USER-DIRECTION:2026-12-07]`
- **The way `cost` is the way alone and the forge is the formation.** Construction on
  virgin ground charges `cost + forge`; renewal charges `cost`. The forge is measured
  from a component account that separates the formation (Liverpool & Manchester 1830,
  Telford 1825, Gatwick 1960, Munich 2007), not from a renewal-versus-creation residual.
  The applied values, the per-waytype forge table and the residuals are in
  [cost-balancing/way-cost-and-maintenance-pass-2026-12-07](cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md).
  `[CODE New working tree, 2026-12-07]`

- **A guard is paid once per continuously braked train.** A vehicle with guard accommodation and
  a continuous brake declares `consist_staff[2]=1`; a vehicle with guard accommodation and no
  continuous brake declares `staff[2]=1`. Which vehicles carry a continuous brake is settled by
  the coupling categories in [coupling](coupling.md). `[USER-DIRECTION:2026-12-20]`
- **A brake conversion is a separate vehicle.** For a company rule that changes brake system
  over time, a base object declares one continuous brake system, the first system in the rule
  whose dates overlap the object's dates; a later system is a converted object linked from the
  base by `upgrade[N]` and selected by `auto_upgrade_index=N`. A vehicle fitted with two
  working systems declares both. A conversion of a class still in production on the
  conversion date carries the base object's retire date and is purchasable new; a conversion
  of stock already out of production carries `available_only_as_upgrade=1` and no retire
  date. Rules, converted objects and open questions are in
  [coupling/categories](coupling/categories.md). `[USER-DIRECTION:2026-12-20]`
- **Mark 1 and earlier passenger coaches require a brake carriage at both ends.** Category 16
  (`coaching_stock`) is provided on every standard-gauge passenger coaching vehicle; every
  non-brake coaching vehicle up to and including Mark 1 whose faces are category-decided
  requires it on both faces and carries `Constraint[Prev/Next][0]=any`. Mark 2 and later
  stock carries no requirement. The rule is static, not date-bounded; see
  [coupling/coaching-constraint-and-heating-variants-2026-12-21](coupling/coaching-constraint-and-heating-variants-2026-12-21.md).
  `[USER-DIRECTION:2026-12-21]`
- **Modernisation-plan diesel locomotives carry separate heat-fit variants.** Class 47 has
  47/0 (steam), 47/3 (no heat), 47/4 (electric, upgradeable from 47/0 and 47/3) and 47/8
  (electric extended range, upgrade-only); Class 31 has 31/1 steam and 31/4 electric with
  `power_output_ratio=70` for the ETH load; Classes 45, 37 and 27 have electric 45/1, 37/4
  and 27/2 variants. The evidence and conflicts are in
  [coupling/coaching-constraint-and-heating-variants-2026-12-21](coupling/coaching-constraint-and-heating-variants-2026-12-21.md).
  `[USER-DIRECTION:2026-12-21]`
- **Heating, electric train supply and EP control wires are hard coupling requirements.**
  A fitted vehicle carrying `steam_heat` or `electric_supply` requires the service (either
  when dual-heat) on its engine-side face; a through-piped or through-wired vehicle requires
  and provides it; a powered provider or tender provides without requiring. A fitted EP
  vehicle requires `ep` with its air pipe. Air conditioning uses `electric_supply`. The rule,
  affected objects and forbidden workings are in
  [coupling/follow-up-2026-12-21](coupling/follow-up-2026-12-21.md).
  `[USER-DIRECTION:2026-12-21]`

- **Staff pay is hourly for every grade, not a monthly salary.** `config/staff.tab` stores an
  hourly wage multiplied by the 6.4 game hours of a game month on the revenue timescale; the
  hourly wage is annual pay divided by the hours one employee actually works in a year under the
  grade's era working pattern, not by the 5,843.84 active hours of the year. A declared head is a
  post, so the charge funds the shift cover needed to man it. Headquarters grades 14, 17, 18 and
  21 use business-hours-only patterns in the same model. No new staff grades are introduced. Rule,
  arithmetic and applied work hours: [staff-wages/work-hours](staff-wages/work-hours.md) and
  [staff-wages/work-hours-research](staff-wages/work-hours-research.md).
  `[USER-DIRECTION:2026-12-22]` `[CODE New ex-15 working tree, 2026-12-22]`
- **An operator's name is excluded from a vehicle's display name.** The English display name in
  `New/text/en.tab` is the manufacturer and model designation (for example `Avro Lancastrian
  C.1`); operator identity is a livery scheme. Rule:
  [objects/vehicle](objects/vehicle.md#naming-dates-and-era-coverage).
  `[USER-DIRECTION:2026-12-22]`
- **Pakset version string, releases and development builds.** The compiled version string is
  the `copyright` value in `New/pak1file/128/outside.dat`, compiled into `ground.Outside.pak`.
  `New/grounds/outside-old.dat` mirrors the value as a comment, and the commented
  `VERSION_STRING` line in `New/Makefile` is not read by any build rule. A release version
  string belongs to its published release: the working tree then carries a development string
  (`Pak128.Britain-Ex-1.0.0-beta.1.dev` after the `1.0.0-beta.1` release), written once by a
  `VERSION:` commit and unchanged by the intervening commits until the next release. Beta
  releases are staged from the debug build and published as GitHub pre-releases; the
  procedure and the development-string rule are in
  [releases-and-versioning](releases-and-versioning.md). `[CODE New ex-15 @ 586a35d23, 2026-12-22]`
- **The debug pakset folder can hold runtime-only test scenarios.**
  `simutrans-extended-sources/simutrans/pak128.Britain-Ex/scenario/` can contain
  `automated-tests` and `pending-runtime-*` scenarios outside `New/scenario/`.
  `make clean DESTDIR=...` deletes the whole `pak128.Britain-Ex/` directory including those
  scenarios; run `make DESTDIR=...` without `clean`, or preserve and restore `scenario/`, when
  the runtime test scenarios are needed. `[CODE New ex-15 @ fe31167f6, 2026-12-21]`

## Planned sections

- Further cross-cutting facts as they are discovered.

## Open questions

- Are there other recurring facts that deserve to be here rather than in a domain doc?
