---
status: draft
verified: New ex-15 @ 96f459812, 2026-12-22 (Lancastrian added; coupling pass applied)
---
# Pakset roadmap

**Covers**: the registry of planned pakset work: assets to add, gaps to fill, and changes needed
for new engine features.

## Notes

- Read this when planning what to add in what order. Check it after completing work and close the
  relevant entry ([conventions](conventions.md), "Adding assets and features").
- The project's current long-term priorities are listed in [../../AGENTS.md](../../AGENTS.md):
  supporting the forthcoming 15.x engine version, historical balancing, new vehicles and objects,
  filling gaps, and matching new engine features.

## Planned work

- Implement the cost of capital as planned in the engine's `ai/project-roadmap.md`: a player starts
  with little or no money and borrows through dated instruments — bonds of one to ten years, or
  instalment loans — issued against a credit rating, with interest and repayment shown in the
  finance window. Today there is only a starting windfall and an untimed overdraft. The pakset must
  supply the term structure and the historical railway borrowing yields. Specification, state of
  play and acceptance tests: [cost-of-capital](cost-of-capital.md). Engine work, for the next
  release. `[USER-DIRECTION:2026-11-17]`

- `vehicle maintenance` in `config/prices.tab` is the only price type still falling back to
  `general`, and the decision is to leave it there: no UK maintenance or repair price index
  exists before January 1987, and the later series measure private motor cars. Revisit only if a
  rail or engineering repair price series is found. Method and sources:
  [prices-config](prices-config.md), [vehicle-cost-evidence](vehicle-cost-evidence.md).
  `[USER-DIRECTION:2026-11-17]`

- **Building staff: done, with a decision outstanding.** The engine now has a building staff field
  and charge path, and the pakset declares it on 112 player-owned buildings: depots, stops, station
  extensions, signalboxes, headquarters and harbours. `config/staff.tab` gained workshop and
  maintenance (12), signalling (13) and station and office (14) grades. The outstanding decision is
  whether the labour share already inside the measured vehicle maintenance figures should be
  removed, because depot staff is charged again on the building. Evidence and the per-type table:
  [staff-wages/building-staff](staff-wages/building-staff.md). `[OPEN:2026-11-29]`
- **Vehicle crew complements: rail, road, tram, sea and air declared.** Every powered rail, air and
  water vehicle now declares a crew complement, and `config/staff.tab` has nineteen grades: the
  seven land grades, ship's officer (7), ship's rating (8), ship's catering (9), aircraft flight
  deck (10) and cabin crew (11), and the seven building grades (12-18). 521 rail vehicles carry a
  guard, 204 vessels carry sea crew and 230
  aircraft carry flight-deck crew; 449 objects carry a multiple-working code, now the real coupling
  code rather than a single shared number. The role map, the rules and the engine limitations are
  in [staff-wages/crew-complements](staff-wages/crew-complements.md). The remaining item is that
  the cost-balancing workbooks exclude crew, so the balanced vehicle targets sit below actual
  running cost. `[OPEN:2026-11-23]`
- **Vehicle fuel consumption: declared on every powered vehicle.** 1,924 objects carry `fuel_per_km`
  and `calibration_speed`, so the engine charges fuel on top of maintenance: 390 steam rail, narrow
  gauge and tram objects, 595 diesel and electric rail, 587 road, 230 air and 122 water. The unit
  convention in `config/fuel.tab` is resolved and verified (192 × pence per unit; `fuel_per_km` in
  thousandths of a unit), and the model, the researched figures and the calibration decision for each
  sector are in [fuel-consumption](fuel-consumption.md). Open: `fuel[hydrogene]` is still commented
  out, so hydrogen maglev is free; marine bunker fuel has no price series of its own; and the 1968
  point of the coal series is about half what it should be. `[OPEN:2026-11-23]`
- **Steam locomotive coal range applied.** `range` is set on the steam locomotives as the coal range
  at full bunker; the 176 measured classes run 144-924 km with a median of 360, and the 2026-11-30
  range pass completes the rest of the fuelled fleet. Recorded with the figures in
  [fuel/steam](fuel/steam.md#range). What is still wanted is a water range, which no source in the
  pakset supplies. `[OPEN:2026-11-30]`
- **15.x engine-feature data: maintenance, replenishment and depot capacity.** The 15.x engine
  reads maintenance and overhaul fields, range and replenishment fields, depot maintenance
  capacity and automatic-upgrade fields. The field-by-field requirements, defaults and
  consequences are in [engine-feature-gaps](engine-feature-gaps.md). The 2026-11-30 range pass
  applies a range and a replenishment dwell to every fuelled vehicle (1,461 of them, excluding
  sail, electric, hydrogen, unpowered and human-powered stock); ships use full-bunker endurance.
  Air and water replenishment facilities carry per-era Traction Type masks (defined in
  [engine-feature-gaps](engine-feature-gaps.md#range-stops-and-replenishment)) in `New/stations/`: the
  air aprons replenish petrol and turbine, the harbours carry the masks of the watercraft available
  during each building's life, and the water quays replenish bio. The outstanding work is to set a
  per-class maintenance and overhaul policy, review road and rail halt facilities outside depots,
  and set depot maintenance capacity. The pass record is
  [cost-balancing/range-replenishment-pass-2026-11-30](cost-balancing/range-replenishment-pass-2026-11-30.md).
  `[OPEN:2026-11-30]`
- **Steam tram fuel and power re-based on measured company accounts.** The six tram engines now carry
  1,600-3,100 g of coke per km from Kinnear Clark's reproduction of the tramway companies' coal
  returns, not the sheet's unsourced grate-area guess. The finding is that a tram engine's fire is
  demand-limited rather than grate-limited, and that the true burn rate is about 5-7 kg/h per square
  foot against the sheet's 2.5-3.0. Their `power` rose from 2-6 kW to 11-31 kW from the class duty
  ratings, which is what the tractive efforts always implied. Coke still has no price series of its
  own. Method, evidence and confidence: [fuel/steam-tram](fuel/steam-tram.md). `[OPEN:2026-11-24]`
- Research each cost domain to the depth of the infrastructure study before deriving balance
  implications, and only then take the balancing decisions. Infrastructure and vehicles are
  complete: [infrastructure-cost-synthesis](infrastructure-cost-synthesis.md) and
  [vehicle-cost-evidence](vehicle-cost-evidence.md) hold the findings, and
  [balance-synthesis](balance-synthesis.md) holds the cross-domain account against Acworth.
  Fuel evidence is in [fuel-evidence](fuel-evidence.md) and staff wages in
  [staff-wages](staff-wages.md); corporate overheads are recorded in the headquarters section of
  the infrastructure synthesis. The conversion is settled and the `.dat` pass is applied; the pass
  record, field map, way-only rebase, infrastructure values and the applied engine settings are in
  [dat-pass-2026-11-29](cost-balancing/dat-pass-2026-11-29.md).
- **Citycar build programme: complete.** The 2026-11-15/16 register ran to order 51 and closed on
  2026-11-20 at 436 models / 1,767 objects: 425 cars, 7 outfits and 4 horse-drawn vehicles. All
  named P1, P2 and P3 gaps are closed; the pre-1920 audit is closed; the outfits are built. The
  current coverage audit and the remaining segment, marque, body-style and luxury-richness gaps
  are in [objects/citycar-asset-gaps](objects/citycar-asset-gaps.md). Produce any new car by the
  divided workflow in [graphics/delegated-build](graphics/delegated-build.md), with the
  car-specific mechanics in [graphics/car-batch-production](graphics/car-batch-production.md):
  orchestrator research, frontier-model geometry, orchestrator `.dat` and compile.
  Photograph-first per [graphics/visual-asset-controls](graphics/visual-asset-controls.md).
  `[USER-DIRECTION:2026-11-15]` `[EXECUTION-VERIFIED:2026-11-21]`
- Re-do citycar geometry that was built from text descriptions (dimension tables) using
  direct photographic reference, per the hard rule and
  [graphics/visual-asset-controls](graphics/visual-asset-controls.md): Ford Fiesta Mk1–Mk7,
  `BMC1100`, Ford Escort Mk2, and the Vauxhall Corsa family (`VauxhallNova`–`VauxhallCorsaF`).
  Deferred 2026-11-15 by the user as acceptable at low resolution for now — flagged to be
  redone later. The Anglia rework is complete; see the completed-work entry below.
  `[USER-DIRECTION:2026-11-15]`
- Rebase all private-car `DistributionWeight` values to the anchor principle (most popular car
  on the road at a given time = 100, assuming 5 colourways; inverse scaling for fewer
  colourways), using the parc research in
  [objects/citycar-parc-anchors](objects/citycar-parc-anchors.md). The anchor models the research
  identified are now present: Ford Fiesta Mk1–Mk7, BMC 1100/1300, the Vauxhall Cavalier and
  Astra, VW Beetle and VW Golf. The Morris Cowley is represented by the Oxford twins, pending
  ratification. `[USER-DIRECTION:2026-11-15]` `[EXECUTION-VERIFIED:2026-11-21]`
- Convert all remaining graphics from the old special-colour background to anti-aliased alpha
  transparency. Many graphics still use the old system, and the aim is to convert all of them. See
  [image-layout](graphics/image-layout.md) and [blender-rendering](graphics/blender-rendering.md).
  `[RECOLLECTION:2026-09-19]`
- Recreate missing `.blend` source files for existing graphics that lack them, so that those
  graphics can be converted and maintained. This notably applies to most London Underground
  vehicles; there is no `london-underground` folder in the blend repository.
  `[RECOLLECTION:2026-09-19]` `[CODE GitBlends master @ 1c1acf58]`
- GER S69 4-6-0 and B12/3 graphics (in progress, uncommitted at time of entry). S69: five
  livery blends replicate the user-corrected golden `ger-s69-ww1-human-fix.blend` plus recorded
  deltas, assertion battery passing; known remaining defects: no coupling-rod objects (a black
  mass stands in), no tender in any engine blend, cab-side number plates deleted everywhere,
  one `Vermillion`-lineage material (`Vermillion.008`) renders black unexplained, and model
  absolute scale is inconsistent (~7–25% across axes). Pre-B12 backups live in the blends
  repository at `trains/Locomotives/S69-preB12-backup/`; tier-1 references at
  `trains/Locomotives/GER-S69/`. B12/3: the three blends carry the known-wrong v1 front board;
  rebuild the board to the v2 profile (top 0.95 falling to 0.87, meeting the band's dipped tip
  at 0.915) and re-import. `[RECOLLECTION:2026-09-27]`

- **Aircraft asset gaps: UK short-haul passenger types.** The coverage audit of `New/air/`
  identifies the missing passenger aircraft significant on UK domestic and near-European routes up
  to roughly 3,000 km, ranked by UK operator evidence. The leading candidates are the Boeing
  757-200, Bombardier Dash 8/Q400 family, BAe Jetstream 31/41, Hawker Siddeley/Avro/BAe 748 and
  Airbus A320neo/A321neo; the Britten-Norman BN-2 Islander is sixth if island and small-regional
  coverage matters. Full register, evidence and open questions:
  [objects/aircraft-asset-gaps](objects/aircraft-asset-gaps.md).

- **A wider variety of freight wagons, including through-piped wagons.** Through-piped wagons
  carry the brake pipe at both ends, have no train brake and declare `brake_force` 0, so that the
  pipe can run through them to a fitted head. The coupling categories allow such a wagon: it
  provides the pipe and requires nothing. The pakset has none, because the coupling pass of
  2026-12-20 added only three through-piped brake vans, which keep the guard's hand brake and its
  brake force. Categories and rule: [coupling](coupling.md). Not in the current release.
  `[USER-DIRECTION:2026-12-20]`

## Completed work

- **Avro 691 Lancastrian C.1 and C.3: added (2026-12-21).** `New/air/avro-lancastrian.dat`
  defines two aircraft objects; sixteen 128 x 128 RGBA views are in `New/air/images/`, and
  `New/text/en.tab` carries the names. Capital cost is the Hansard 1946 new-build price of
  GBP 42,000 deflated at the pakset vehicle-purchase index; fields with no type-specific
  source are labelled `ESTIMATE` with their formulas and the user direction.
  `max_takeoffs` is `0` under the unpressurised regime in
  [aircraft-cycles-review](cost-balancing/aircraft-cycles-review-2026-12-14.md).
  Geometry was built in Blender 4.5 by the delegated Sol builder in the gear-up configuration and
  rendered through the verified Blender 2.79 rig. Evidence gate, field-semantics gate,
  `make air` and headless map generation pass. `[USER-DIRECTION:2026-12-21]`
  `[EXECUTION-VERIFIED:2026-12-21]`
- **Coupling categories and per-consist guards: applied (2026-12-20).** Every rail vehicle
  declares coupling categories on both faces, and a continuously braked guard vehicle is paid
  once per train. Applied and uncommitted, with the in-game depot check outstanding. Record:
  [coupling/pass-2026-12-20](coupling/pass-2026-12-20.md). `[USER-DIRECTION:2026-12-20]`

- **Class 99, Class 93 and Class 69 locomotives: complete (2026-12-02).** The first rail use of
  the photograph-first AI asset pipeline (user assessment: a success,
  `[USER-DIRECTION:2026-12-02]`): `BR-Class99` (Stadler bi-mode, GBRf, intro 2026-07),
  `BR-Class93` (Stadler tri-mode, Rail Operations Group, intro 2025-10) and `BR-Class69`
  (Class 56 rebuild, GBRf, intro 2021-12, obtainable only as an upgrade of `BR-Class56` via
  `available_only_as_upgrade=1`). Evidence: [vehicle-cost/class93-class99-evidence](vehicle-cost/class93-class99-evidence.md)
  and [vehicle-cost/class69-evidence](vehicle-cost/class69-evidence.md), with the approved
  target rows in [cost-balancing/class93-class99-targets](cost-balancing/class93-class99-targets.csv)
  and [cost-balancing/class69-targets](cost-balancing/class69-targets.csv). Pipeline findings
  and tooling work: [graphics/rail-pipeline-trial-2026-12-02](graphics/rail-pipeline-trial-2026-12-02.md).
  Livery palettes pinned in [graphics/liveries-and-special-colours](graphics/liveries-and-special-colours.md).
  Open: the Class 93's `cost` rests on a 2020 concept-stage price (re-point when a signed-order
  price surfaces); the Class 69's three weakest rows are named in its evidence report; the
  trimode engine counters it depends on landed in the engine working tree the same day.
  `[EXECUTION-VERIFIED:2026-12-02]`

- `vehicle purchase` price series added to `config/prices.tab`, 1900 = 100, 1750-2050. A
  three-block chain: Feinstein railway rolling stock 1856-1938, Feinstein plant and machinery
  1938-1965 as a war-bridging proxy, and Blue Book 1997 vehicles, ships and aircraft 1965-1997;
  the 1997 real level is held thereafter. The Blue Book 2026 pair and ONS CPI D7CO were tested
  as tails and rejected. Method and caveats: [prices-config](prices-config.md).
  `[EXECUTION-VERIFIED:2026-11-17]`

- Engine land base split: `cost_buy_city_land` added for city land, the ×6 capital branch
  corrected and city wayleaves moved to the city base by the other agent. The pakset carries
  `cost_buy_land=1500` and `cost_buy_city_land=2625`; see [prices-config](prices-config.md).
  `[CODE simutrans-extended ex-15 @ 0d41455e]` `[USER-DIRECTION:2026-11-15]`
- `city land` and `country land` price series added to `config/prices.tab`. Country land uses
  the Savills England farmland series 1900-2024; city land uses the ONS UK land under
  dwellings series 1995-2025 chained to the JST UK house price index for 1900-1995. Method,
  sources and first-pass limitations: [prices-config](prices-config.md) and
  [calibration-sources](calibration-sources.md). `[EXECUTION-VERIFIED:2026-11-15]`
- `buildings` price series added to `config/prices.tab`, 1900 = 100, 1750-2050. A four-block
  chain: Mitchell's building cost index 1845-1938, Holmans's construction cost index 1939-1954,
  the BIS output price index for all new construction 1955-2013, and the ONS construction output
  price index for all new work 2014-2026. Sources, link periods and limitations:
  [prices-config](prices-config.md), [calibration-sources](calibration-sources.md).
  `[CODE New ex-15, working tree 2026-11-15]`
- BSA M21 600 cc side-valve motorcycle with Watsonian Maxstoke sidecar: the first of the
  motorcycle-and-sidecar series, accepted by the user and installed 2026-11-15. Three
  colourways (Black, Maroon, BSA Light Green) in `New/citycars/bsa-m21-combo.dat`; the
  citycars pak compiles with the outfit included. The `.dat` header carries the dimensions,
  parc reasoning, colour sources and image credits; the reference images are in the blends
  repository under `citycars/references/bsa-m21-watsonian/`. The build also produced the
  divided-workflow rules now in [graphics/delegated-build](graphics/delegated-build.md),
  including the no-automatic-correction-round rule.
  `[USER-DIRECTION:2026-11-15]` `[EXECUTION-VERIFIED:2026-11-15]`
- BSA 557 cc outfit (1923 Model H with Type 1 sidecar): the second of the motorcycle series,
  built lean (nine objects, low effort, one comparison and a four-view check) and installed
  2026-11-15 under the size-based leniency rule. Two colourways (Green, Black) in
  `New/citycars/bsa-557-combo.dat`; references and sources in the `.dat` header.
  `[USER-DIRECTION:2026-11-15]` `[EXECUTION-VERIFIED:2026-11-15]`
- Vauxhall Cavalier family (Mk1, Mk2, Mk3): built as separate shells with four documented
  factory colourways each and installed 2026-11-16. Mk1 180 total weight (Signal Yellow, Signal
  Red, Polar White, Regatta Blue); Mk2 300 (Helios Blue, Carmine Red, Astro Silver, White Gold);
  Mk3 320 (Star Silver, Satin Red, Diamond Black, Nautilus Blue). Comfort follows the register:
  85/458, 100/480, 110/495.
  `[USER-DIRECTION:2026-11-16]` `[EXECUTION-VERIFIED:2026-11-16]`

- Ford Anglia 100E/105E photographic geometry rework: the user accepted the replacement
  models and colour renders, including the corrected 100E boot. The replacement sprites
  are installed in the source tree and compiled into the local citycars pak. Accepted
  source files and maintenance procedure:
  [graphics/anglia-sources](graphics/anglia-sources.md).
  `[USER-DIRECTION:2026-11-15]` `[EXECUTION-VERIFIED:2026-11-15]`

- Stop waiting comfort: the ex-15 fields `maximum_comfortable_wait_minutes`,
  `maximum_tolerable_wait_minutes` and `comfort_capacity` added to the 51 passenger-enabled
  buildings in `New/stations/`, calibrated to maximum tolerated waiting. Method, per-object
  values and evidence: [comfort/stop-waiting](comfort/stop-waiting.md) and
  [comfort/stop-waiting-evidence](comfort/stop-waiting-evidence.md).
  `[CODE New ex-15, working tree 2026-11-27]` `[EXECUTION-VERIFIED:2026-11-27]`

## Open questions

- What other work items should be entered, and in what order?
