---
status: draft
verified: none
---
# Knowledge base index

Retrieval protocol: choose docs from the **read when** keys below; load only what the task
needs; never bulk-load this folder. Claim tags and doc rules: [conventions](conventions.md).
Agent hard rules: [../../AGENTS.md](../../AGENTS.md).

## Structure

This knowledge base is a hierarchy of markdown documents. Only top-level documents are listed
here. A listed document may itself key nested child documents; follow those keys to descend.
The folder is placed in `New/ai/` so that the `New/` git repository tracks and backs it up. It
is deliberately not placed in a root-level `ai/`, which holds only scratch space (`ai/temp/`).
Filenames are lowercase-kebab-case. Inside the knowledge base, use relative markdown links;
do not use line-number references to files that change. Never edit a document's status to
`reviewed` without an interactive user review.

## Orientation

- [project-overview](project-overview.md) — read when context is needed on what this pakset is, where it came from, and how it relates to Standard pak128.Britain and Simutrans-Extended.
- [glossary](glossary.md) — read when Simutrans or pakset vocabulary is unclear in data files, comments, or conversation.
- [repo-map](repo-map.md) — read before navigating the tree; tells real pakset source apart from clutter, historical folders, and out-of-scope repositories.
- [conventions](conventions.md) — read before writing or updating any doc.
- [verification-protocol](verification-protocol.md) — read before any balancing pass: the mandatory gate chain, the symptom regression, the field-semantics gate, the whole-vehicle physical gate, the subagent rule and the completion status.
- [claim-tags](claim-tags.md) — read before interpreting claims or statuses.
- [fuel/forensic-audit-2026-12-04](fuel/forensic-audit-2026-12-04.md) — read when auditing the 2026-12-04 fuel pass or any escaped physical-data defect: the fundamental process failure and the established findings.
- [fuel/forensic-audit-2026-12-08](fuel/forensic-audit-2026-12-08.md) — read when auditing Issue #179 or any fleet-wide rolling-resistance, water-hold, non-displacement, maglev or literal-transmission defect: root cause, repaired Gate 2 invariants, fleet equilibrium pre-gate and the 783-row applied correction set.
- [fuel/gate-status](fuel/gate-status.md) — read before trusting or quoting the 2026-12-04 fuel pass: the current gate status, the field-semantics errors and the open physical findings.
- [project-notes](project-notes.md) — read at the start of most tasks: short cross-cutting notes that are easy to miss.
- [known-bugs](known-bugs.md) — read when starting any bug-fix task or after fixing a bug (the list must be updated); open bugs only, priority-ranked.
- [engine-bugs](engine-bugs.md) — read before investigating a discrepancy between an engine-reported cost or distance and the value the pakset data implies; open engine defects and decisions that block pakset balancing, with the evidence to fix them.
- [documentation-architecture](documentation-architecture.md) — read before authoring or restructuring any doc: what belongs in docs and the size, nesting and canonical-location rules.

## Design & planning

- [high-level-design-goals](high-level-design-goals.md) — read before any design or balancing work: the amended design goals that govern pakset assets and data.
- [pakset-roadmap](pakset-roadmap.md) — read when planning what assets or features to add in what order; registry of planned work. Check after completing work to close its entry.
- [balancing](balancing.md) — read when tuning prices, costs, capacities, speeds, or intro/retire dates, or when judging economic and historical realism.
- [consistency-equilibrium](consistency-equilibrium.md) — read before any calculation, conversion, extrapolation, interpolation, inheritance or estimation of a pakset value, and whenever an anomaly is found: the first-order consistency rule, the connected-value graph, the anomaly protocol and the acceptance tests.
- [consistency-anomalies](consistency-anomalies.md) — read when starting or continuing work on a known consistency anomaly: the register, the scope, the classification and the next check for each open item.
- [evidence-standards](evidence-standards.md) — read before any balancing research or `.dat` pass: the field quantities, the ban on proxies, analogues and type averages as field values, the class definition, the target-row schema and the application gate. The field-quantity rule is subordinate to [consistency-equilibrium](consistency-equilibrium.md).
- [maintenance-not-a-share-of-capital](maintenance-not-a-share-of-capital.md) — read before deriving or changing any `maintenance`, `fixed_cost` or `fixed_maintenance` value, and before accepting a research report that expresses one as a percentage of a capital value: the field quantities, the "would this value change if the capital changed?" test, the 2026 proportional-derivation failure across 148 rows, the evidence that falsifies the proportional premise, and the detector `cost-balancing/audit_capital_proportional.py`.
- [recurring-cost-deflator](recurring-cost-deflator.md) — read before converting any measured recurring cost from its source year to 1900 pounds: the engine's monthly index path in `finance_t::get_maintenance_with_bits`, the `New/config/prices.tab` series per family, and the single-index limitation.
- [industry-rebalance-interim](industry-rebalance-interim.md) — read before changing industry demand, the dairy/milk/packaged-food chain, or merging further industry work: the 15.x interim merge, the dairy model, and the deferred issues.
- [time-model](time-model.md) — read before deriving any wage, maintenance rate, replenishment interval or other per-day, per-month or per-head figure: the 16-hour active day, the 6.4-hour month, the engine's monthly normalisation, and what a staff head means.
- [cost-balancing-register](cost-balancing-register.md) — read when starting or tracking cost-balancing work on any class or item: the coverage status (balanced? class data? individual data? extrapolation feasible?) for every costed class, keyed to the cost-balancing spreadsheets.
- [cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md) - read before changing a signal, signalbox, station or depot price, or the lineside maintenance rate: the price-series and capacity errors, the applied values and the cross-check.
- [cost-balancing/roadsign-capital-unit-error-2026-12-06](cost-balancing/roadsign-capital-unit-error-2026-12-06.md) - read before changing any signal, sign, beacon or gate `cost` or `signal_upgrade_cost`: the roadsign `.dat` credit unit, the 20.186 conversion, the applied correction and its verification.
- [cost-balancing/way-cost-and-maintenance-pass-2026-12-07](cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md) - **superseded** by [cost-balancing/ways-tunnels-depots-rebalance-2026-12-07](cost-balancing/ways-tunnels-depots-rebalance-2026-12-07.md).
- [cost-balancing/spurious-linkage-audit-2026-12-07](cost-balancing/spurious-linkage-audit-2026-12-07.md) - read before changing a recurring cost in any family other than ways, or an `upgrade_cost`, `signal_upgrade_cost` or ship and aircraft `fixed_cost`: the pakset-wide audit of values computed from capital or capacity without an evidenced scaling law, the legitimate linkages that must not be changed, and the prioritised fix list.
- [cost-balancing/recurring-cost-pass-2026-12-07](cost-balancing/recurring-cost-pass-2026-12-07.md) - **superseded** for tunnels, stations, depots, piers, trams and maglev by [cost-balancing/ways-tunnels-depots-rebalance-2026-12-07](cost-balancing/ways-tunnels-depots-rebalance-2026-12-07.md) and [cost-balancing/infrastructure-stations-depot-staff-rebalance-2026-12-07](cost-balancing/infrastructure-stations-depot-staff-rebalance-2026-12-07.md); retained for the vehicle `upgrade_cost` removal record.
- [cost-balancing/ways-tunnels-depots-rebalance-2026-12-07](cost-balancing/ways-tunnels-depots-rebalance-2026-12-07.md) - read before changing any ground way `cost` or `maintenance`, `forge_cost_*`, or depot `cost`, `maintenance` or `max_vehicles_under_maintenance`: the applied 2026-12-07 rebalance across 84 ways, forge settings and 27 depots, with primary research archives and verification results.
- [cost-balancing/infrastructure-stations-depot-staff-rebalance-2026-12-07](cost-balancing/infrastructure-stations-depot-staff-rebalance-2026-12-07.md) - read before changing maglev renewal/`way_only_cost`, any tunnel `maintenance`/`subsea_maintenance`/`subwaterline_maintenance`, electrification way-objects, live bridges (`PowerBridge`, `BeamBridge`, concrete/steel/iron/masonry/timber), piers (deck vs pure pillar), station `cost`/`maintenance`, or depot `staff[N]`: the applied 536-row rebalance, primary research archives and verification results.
- [cost-balancing/anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md) - read before changing grid substation settings (`cost_transformer`, `cost_maintain_transformer`), headquarters `level` or `maintenance`, human-powered/mounted road vehicles, horse carts, wagons, stage wagons, Eagle/Thornycroft trailers, road-vehicle chassis variants or specialist bodies (`New/bus/`), any aircraft `cost`/`fixed_cost`/`runningcost`/overhaul, any water-vessel upkeep or hull price, or `capital-share-explanations-2026-12-07.csv`: the applied 4,600-row closure pass across all seven validated CSVs, links to all eight primary research reports, and gate outputs.
- [cost-balancing/depot-maintenance-capacity-2026-12-07](cost-balancing/depot-maintenance-capacity-2026-12-07.md) - read before changing a depot's `cost`, `maintenance` or `max_vehicles_under_maintenance` or adding a depot: engine behaviour, physical archetypes, BMI/BCIS per-m2-year upkeep, and simultaneous active maintenance positions across all 27 depots.
- [cost-balancing/signalbox-fixed-variable-2026-12-06](cost-balancing/signalbox-fixed-variable-2026-12-06.md) - read before changing a power or modern signalbox price: the inferred fixed building, the marginal rate, the applied values and the cross-checks that close A42.
- [cost-balancing/way-only-cost-audit-2026-12-07](cost-balancing/way-only-cost-audit-2026-12-07.md) - read before touching any way's `way_only_cost`, or when auditing the 2026-11-29 cost pass: the field's elevated-way function, the 107-section audit, the 88-section ground-level group, the restored elevated values and the field correction.
- [cost-balancing/way-and-forge-cost-status](cost-balancing/way-and-forge-cost-status.md) - read before any work on a way `cost`, `forge_cost_<waytype>` or way maintenance value: the applied status, the corrected forge definition (measured from a component account that separates the formation from the way), what the earlier renewal-versus-creation method got wrong, and what remains unverified.
- [cost-balancing/way-cost-method](cost-balancing/way-cost-method.md) - read before deriving or changing any way `cost`, `forge_cost_<waytype>` or way maintenance value: the field scopes, the evidence hierarchy, the per-object rule, the conversion chain and the gate set.
- [cost-balancing/way-cost-rederivation-2026-12-07](cost-balancing/way-cost-rederivation-2026-12-07.md) - **superseded**: retained only as the record of the withdrawn first-pass track table. Do not use it; the applied values are in [cost-balancing/way-cost-and-maintenance-pass-2026-12-07](cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md).
- [cost-balancing/forensic-electric-diesel-maintenance-2026-12-05](cost-balancing/forensic-electric-diesel-maintenance-2026-12-05.md) - read before any vehicle cost pass: the duty-coherence defect, the Class 66/90 inversion, the applied fleet corrections, the 14 applied bounds and the traction validator.
- [cost-balancing/modern-electric-maintenance-research](cost-balancing/modern-electric-maintenance-research.md) - read before setting or checking a modern electric locomotive maintenance value or the locomotive-to-multiple-unit-car ratio: the 2014-2026 contracts, the ÖBB 1.33 ratio, the Class 802 correction, the Class 92 anchor and the applied electric series.
- [cost-data-coverage](cost-data-coverage.md) - read when judging how good the historical cost data is for a class of objects before setting any price: the per-class coverage quality, what each class's data can support, and the gaps.
- [cost-balancing/negative-findings](cost-balancing/negative-findings.md) - read before commissioning a research pass: the searches that found nothing, the sources checked, and the archive routes that remain.
- [calibration-sources](calibration-sources.md) — read before entering any historically derived value in a config file or `.dat`: the source-recording rule and the dataset registry.
- [prices-config](prices-config.md) — read when editing or extending `config/prices.tab`: the price types, the index method, the unit conversion and the outstanding series.
- [conversion-chains](conversion-chains.md) — read before converting any cost, fare, wage or fuel price between `.dat` units and pounds: the canonical table for every category, with its timescale, monthly factor and status.
- [vehicle-cost-model](vehicle-cost-model.md) — read before setting or changing any vehicle `cost`, `runningcost`, `fixed_cost` or `upgrade_cost`: what each field is charged for, and how `bits_per_month` and `meters_per_tile` scale it.
- [asset-families](vehicle-cost/asset-families.md) — read before setting or changing a vehicle cost, maintenance or overhaul value, or when two variants of one physical vehicle disagree: the asset-family registry, the recomputation and the convergence gate.
- [vehicle-cost-method](vehicle-cost-method.md) — read before comparing vehicle prices across eras or classes: how to hold the specification constant, how to estimate a 1900 base level, and the traps in matched-model evidence.
- [vehicle-cost-evidence](vehicle-cost-evidence.md) — read when a measured historical vehicle price or maintenance figure is needed: the evidence by class and era, the conversion question it exposes, and what it does not support.
- [fuel-evidence](fuel-evidence.md) — read before setting or checking a fuel price in `config/fuel.tab`: the published coal, oil, petrol, electricity and aviation series by year, the long coal series, and the resolved unit convention for steam.
- [fuel-consumption](fuel-consumption.md) — read before setting or checking any vehicle's `fuel_per_km`, `calibration_speed`, `cut_off_speed` or `range`: the engine's fuel model, the unit convention, and the researched figures by sector.
- [fuel-charge-model-brief](fuel-charge-model-brief.md) — read when deciding or reviewing the engine's fuel charge model, or when a fuel calibration cannot be made coherent: the defect, the measured evidence, the options examined and the acceptance criteria for a replacement.
- [fuel/air-reaudit](fuel/air-reaudit.md) — read before applying or reviewing any aircraft `fuel_per_km`, `fuel_ref_weight`, `weight` or `fuel_model` value: the cruise mass, the exact climb-charge inversion, the twenty-three documented types, the eighty-five modelled types and the airships.
- [fuel/engine-one-force-handoff](fuel/engine-one-force-handoff.md) — read before applying any one-force physics data to a vehicle: the implemented engine model, the exact water, air and land actions, the field defaults and their consequences, the pak version and the remaining balance gate.
- [fuel/pass-2026-12-04](fuel/pass-2026-12-04.md) - read to check what the 2026-12-04 data pass applied, the engine physics result and the 18 comparative checks: the applied values, the 10 passes, the eight measurement-boundary and model residuals, and the open decisions.
- [fuel/land-transmission-audit](fuel/land-transmission-audit.md) - read before changing or reviewing any land vehicle's `gear`, `power_output_ratio` or `force_output_ratio`: the published power basis of every powered land mode, the retained and candidate classes, the three quantities a gear value can encode, and the design-speed pre-gate.
- [fuel/transmission-and-range-root-cause](fuel/transmission-and-range-root-cause.md) - read before changing any powered land vehicle's `gear` or any fuelled vehicle's `range`: the two root causes, the 1,037-mode gear extent, the 975-mode tank extent, the Class 99 proof and the decisions required.
- [fuel/water-resistance](fuel/water-resistance.md) — read before changing a displacement hull's `water_resistance` or checking the water charge: the three-term hull model, the 191 derived coefficients, the documented waterline lengths and the limits.
- [fuel/water-nondisplacement-drag](fuel/water-nondisplacement-drag.md) — read before changing a hovercraft or fast ferry's `air_resistance` or `fuel_model`: the 20 non-displacement craft, the on-cushion and above-water drag estimates, and the sources.
- [fuel/rail-air-drag](fuel/rail-air-drag.md) — read before changing a rail vehicle's `air_resistance`: the Armstrong-Swift decomposition, the 69 classes, the formation checks against Baker 2014, the 20 per cent trailing rule and the uncertainty.
- [fuel/auxiliary-rates-land](fuel/auxiliary-rates-land.md) — read before changing a land vehicle's `aux_fuel_per_hour`: the grate, engine-idle and hotel-load methods, the class table, the 1,576 rows and the sources.
- [fuel/auxiliary-rates-water-air](fuel/auxiliary-rates-water-air.md) - read before changing a water or air auxiliary rate: the EEDI auxiliary default, the steam auxiliary-engine rates, the APU formula and the 353 rows.
- [fuel/duty-implementation-2026-12-05](fuel/duty-implementation-2026-12-05.md) - read before changing a `fuel_duty[engine,waytype]` key: the full duty matrix, the rebated gas-oil and avgas series, the gas-oil steps from 1933, the avgas half rate and free-standing rate, the validator and the open questions.
- [fuel/regen-audit-2026-12-06](fuel/regen-audit-2026-12-06.md) — read before changing any vehicle's `regen_braking_percent` or checking auxiliary and regenerative coverage: the per-class regenerative evidence, the 36 applied corrections, the powered-mode convention and the open questions.
- [fuel/air-altitude-ground](fuel/air-altitude-ground.md) — read before changing an aircraft's `cruise_altitude_meters`, `ground_fuel_km`, `air_resistance` or `fuel_per_km`: the 23 documented and 85 modelled types, the real-climb inversion, the 17 unavailable altitudes and the sources.
- [balance-synthesis](balance-synthesis.md) — read before changing any cost or revenue value: the whole-pakset operating account against Acworth, the conversion challenge that affects every absolute figure, the four standing hypotheses and the decisions outstanding.
- [cost-of-capital](cost-of-capital.md) — read before changing starting money, borrowing, the credit limit or the interest rate: what the engine already does and the proposed founding credit facility.
- [equity-finance-design](equity-finance-design.md) — read before implementing or changing outside equity, the dividend policy, the market rating or the equity facility: the founder's stake, ordinary capital, the policy waterfall, the rating and the facility.
- [equity-finance-engine](equity-finance-engine.md) — read before implementing the equity layer: the pakset data, the founding capital in Simucredits, the default prior series, the engine fields and commands, the takeover and administration rules, and the acceptance tests.
- [railway-founding-capital](railway-founding-capital.md) — read when sizing the founding credit facility or pricing a first line: what the Liverpool and Manchester (1830) and Great Western (1841) railways raised, spent and borrowed before they opened and first paid a dividend, in the year's money and in 1900 money.
- [railway-finance-structure](railway-finance-structure.md) — read before designing the borrowing or share-capital mechanism: why British canals and railways were financed mainly by equity rather than debt (the three hypotheses tested against banks, capital supply and construction-stage risk), the statutory loan cap, the Exchequer Bill Loan Commissioners, the debenture market's timing, shareholder numbers and liquidity, who bore construction overruns, limited liability, and the three design routes for a game with one player and no stock market.
- [railway-finance-guaranteed-dividend](railway-finance-guaranteed-dividend.md) — read when designing a fixed-dividend or guaranteed-return instrument, or when testing how a fixed return interacted with construction risk and investment incentives: the London, Tilbury and Southend Railway's guaranteed 6 per cent (a 21-year lease of the line to its contractors, 1854-1875), who bore the risk, where the earning power went, the deferred investment and the 1875-81 catch-up cost (including the absolute block signalling), the judgements, and the assessment of the game design in [railway-finance-structure](railway-finance-structure.md) §15.
- [borrowing-rates](borrowing-rates.md) — read before setting any interest rate, bond coupon or credit-rating loading: the rates at which British companies and railways actually borrowed, 1830-2026.
- [commercial-rates-1945-2026](commercial-rates-1945-2026.md) — read before setting a modern borrowing rate: corporate bond yields by credit quality and bank borrowing costs for British companies, 1945-2026.
- [transport-finance-1945-2026](transport-finance-1945-2026.md) — read when financing a road fleet, ship or aircraft: hire purchase, leasing, ship mortgages, aircraft finance and sector evidence.
- [borrowing-land-transport-1750-1948](borrowing-land-transport-1750-1948.md) — read before setting a pre-1948 borrowing rate for a canal, omnibus or tramway company: the rates those companies actually paid.
- [borrowing-docks-shipping-1750-1948](borrowing-docks-shipping-1750-1948.md) — read for a dock, shipping or general industrial benchmark rate before 1948, and for Bank Rate and bill rates.
- [staff-wages](staff-wages.md) - read before setting or checking a crew wage in `config/staff.tab`, or before reading or changing a vehicle's crew complement: the published wage rates by grade and era, 1750-2050, the reconstructed series, the gaps, and [crew complements](staff-wages/crew-complements.md). The multiple-working codes and their integer allocation are in [multiple-working-codes](staff-wages/multiple-working-codes.md). Building staff headcounts and the building grades added on 2026-11-29 are in [building staff](staff-wages/building-staff.md).
- [prices-forum-fragments](prices-forum-fragments.md) — read when a single building or structure price is needed for an era, or before setting the station, depot and platform multipliers: what the forum pricing thread supplies and what it does not.
- [prices-goods-rate](prices-goods-rate.md) — read when building, reviewing or amending the `goods rate` series in `config/prices.tab`: the 1900 anchor, the series path by block, the method and the traps.
- [goods-rate-evidence](goods-rate-evidence.md) — read when a historical goods freight rate figure or source is needed: the measured evidence by block, canal era to the present, with source records.
- [infrastructure-cost-evidence](infrastructure-cost-evidence.md) — read before rebalancing any infrastructure object, or when a measured historical cost is needed: the evidence behind the cost recommendations, by domain, with sources.
- [infrastructure-cost-synthesis](infrastructure-cost-synthesis.md) — read when deciding what an infrastructure object should cost: the scaling map, the cross-cutting maintenance finding, current against recommended values, and the decisions taken or outstanding.
- [class](class.md) — read when touching passenger or mail classes, accommodation, comfort, catering, or fare-dependent revenue; keyed from [balancing](balancing.md).
- [comfort-calibration](comfort-calibration.md) — read before setting or changing any comfort value: what the number means, the anchors, the line, the per-type methods, stop waiting comfort and the register of calibrated vehicles.

## Build, data & infrastructure

- [build-and-toolchain](build-and-toolchain.md) — read when compiling `.pak` files, touching the build files, or dealing with makeobj and its versions.
- [pak-format-and-objects](pak-format-and-objects.md) — read when creating or editing `.dat` objects, choosing an object type, or working out which folder compiles into which `.pak`.
- [pakset-compatibility](pakset-compatibility.md) — read before changing capacities, constraints, prices, or other save/load-relevant `.dat` values, to avoid breaking savegames or network compatibility.
- [engine-feature-gaps](engine-feature-gaps.md) — read before starting pakset work on a 15.x engine feature, or when checking which `.dat` fields a class still lacks: the maintenance, replenishment, depot-capacity, per-object depot price, automatic-upgrade and livery fields, their defaults, and the outstanding work.

## Object types

- [object-types](object-types.md) — read before creating or editing any object; the entry point to the per-type docs, one for each `Obj=` type the pakset uses (vehicles, buildings, ways, bridges, tunnels, signals, crossings, industries, piers, ground, trees, private cars, pedestrians, UI, and the rest). Each type's doc is keyed from there.

## Graphics & presentation

- [graphics-pipelines](graphics-pipelines.md) — read when producing or changing images; keys the Blender rendering, image layout, and livery child docs.
- [scaling-conventions](scaling-conventions.md) — read when deciding model or image scale, dimensions, or multi-tile sizes.

## Content, text & community

- [translations-and-text](translations-and-text.md) — read when touching user-facing text: `text/` `.tab` files, city name lists, simutranslator, or object names.
- [releases-and-versioning](releases-and-versioning.md) — read when making a release or incrementing the pakset version.
- [research-and-forum](research-and-forum.md) — read when sourcing historical or balancing data; how to use and cite the Simutrans forum and research material.
