---
status: current
verified: New working tree 2026-12-07; the applied values are in
  cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md
---
# Way cost method

**Covers**: the derivation of every `Obj=way` `cost`, `way_only_cost`, `maintenance` and
`upgrade_group` value, and of every `forge_cost_<waytype>` setting in
`New/config/simuconf.tab`.

Companions: [way-cost-and-maintenance-pass-2026-12-07](way-cost-and-maintenance-pass-2026-12-07.md)
(the applied values and the forge table), [maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md)
(the recurring-cost rule), [evidence-standards](../evidence-standards.md) (the evidence
rule), [conversion-chains](../conversion-chains.md) (the unit arithmetic),
[consistency-equilibrium](../consistency-equilibrium.md) (the connected-value rule).

## Terms

- **Way object**: one `Obj=way` section in a `New/ways/*.dat` file. Its `cost` and
  `way_only_cost` are per kilometre of route; its `maintenance` is per kilometre-year.
- **Way cost**: the capital cost of the running surface and its immediate components —
  rails, sleepers, fastenings and ballast for track; pavement layers for a road; the
  channel lining for a canal; the pavement for a runway. It is the **full permanent way
  on an existing formation**. It is what the engine charges when a way is renewed.
- **Formation**: the prepared ground — clearing, drainage, levelling, capping and
  fencing. Bulk earthworks (cuttings and embankments) are land alteration, not
  formation, and are made with the raise/lower land tool.
- **Forge**: the `forge_cost_<waytype>` setting. It is the cost of creating the
  formation, charged once when a way is built on ground that does not already carry a
  way.
- **Construction**: `cost + forge` on virgin ground. That identity is the test of the
  whole model: the measured whole construction of an object, less the forge, is its
  `cost`.
- **Way-only cost**: `way_only_cost`. It is the way-alone component of an elevated way
  whose `cost` also includes the structure. It is not a renewal-share field and must be
  absent on ground-level ways; the engine then defaults it to `cost`.
- **Class**: a group of like way objects within a waytype sharing the technology, era
  and construction standard that determine the cost. A class is a subset of the
  waytype, not the whole type.

## Field scopes

| Field | Quantity | Unit | Charged when |
|---|---|---|---|
| `cost` | capital cost of the way alone on an existing formation; includes the structure on an elevated way | raw Simucents per route km | construction, and renewal on a ground-level way |
| `way_only_cost` | capital cost of the way alone on an elevated way whose `cost` includes the structure | raw Simucents per route km | renewal on an elevated way in the same `upgrade_group` |
| `maintenance` | routine upkeep excluding renewal, per unit of its own driver | raw Simucents per route km-year | every month through `calc_adjusted_monthly_figure` |
| `forge_cost_<waytype>` | formation creation | raw Simucents per route km | construction on virgin ground only |

The `.dat` `cost` and `way_only_cost` are per **kilometre**, not per tile. The engine
scales them by `meters_per_tile / 1000` to the 125 m tile. The conversion is
`raw × 0.00396311 = GBP at 1900 prices per km`; maintenance is
`raw × 0.09511464 = GBP at 1900 prices per km-year`. The full chain is in
[conversion-chains](../conversion-chains.md).

## The renewal model: a full renewal

The engine's `weg_t::renew()` replaces the way object. The object is the full permanent
way, including ballast: the graphics show it and the measured renewal anchors are full
plain-line replacements. Renewal therefore charges the full way cost, and the way cost
is the full permanent way on an existing formation, not a relay that reuses the ballast.

The measured modern anchor is the ORR CP5/CP6 full plain-line replacement, £1,451 and
£1,411 per track metre at 2021 prices. The ORR costs earthworks and drainage as separate
disciplines — it reports the track renewal work types separately from earthworks and
civils — so the figure is the permanent way and excludes the formation. That is exactly
the field scope.

The older "relay" figure (North Eastern Railway 1878, £661/km against £1,277/km new) is
a relay that reuses the ballast. It is a real physical quantity but it is not the event
the engine charges, so it is not the way cost. Recording it as one was the 2026-11-29
error.

## The forge: measured from a component account

The forge is the cost of creating the formation. It is measured from an account that
separates the formation from the way, the land and the structures:

- **Track**: the Liverpool & Manchester 1830 component account gives formation of the
  road £20,568 and fencing £10,202 for 35 route miles, £505.8 per route km at 1900
  prices for a double-track formation. The Arup Stratford-upon-Honeybourne 2012 bill of
  quantities prices a double-track formation at £250/m against £150/m single, so a
  single-track formation is 1/1.667 of the measured double-track figure, £302.9. The
  engine's parallel-way percentage is the measured marginal ratio, 67 per cent.
- **Narrow gauge**: the same forge scaled by the formation width. The Welsh Highland
  1922 contract specifies a 10 ft bank top against 14 ft for a standard single line,
  and Lewis 1882 gives 11 ft against 14 ft for a 3 ft gauge. The applied factor is 0.71.
- **Road**: Telford's 1825 Holyhead Road account prices forming, drains and sodding
  separately from the road-making: £110.1/km at 1900 prices over a 32 ft formation,
  scaled to a 7 m carriageway.
- **Air**: the Gatwick 1960 build-up separates earthworks and subgrade (37.7 per cent)
  from the pavement; the grass-strip formation is the drained-and-stabilised share of
  the Valuation Office grass rate. The forge is the formation of the cheapest class, so
  that no object can take a negative way cost; the excess formation of the higher
  classes sits in their way cost.
- **Maglev**: the Munich Transrapid 2007 estimate prices earthworks as a separate line,
  EUR 1.18m per track-km.
- **Tram**: the 1911 trench and concrete bed, £600 a mile. The Glasgow 1879 contract
  itemises excavation and concrete at £241 per track-km as a lower bound.
- **Water**: 0. A canal carries its whole channel in the way cost, by user direction
  2026-11-24.

### Why the renewal-versus-creation residual is not the forge

The 2026-12-07 handoff proposed taking the difference between the new-build way cost and
the renewal cost as the formation. That difference is not the formation. A new build and
a renewal differ in the ballast and in the handling of new materials as well as in the
formation, so the residual is an upper bound on the formation, not a measurement of it.
The London, Tilbury and Southend Railway, offered as the lead case, does not supply the
comparison: its 1876-81 permanent-way renewal of £22,524 against a 79-route-mile system
is about £89 per track km if the system was double track, roughly 13 per cent of the
measured relay cost of the same date. It is a capitalised fragment of a relay that was
otherwise charged to revenue, not a full renewal, and it cannot yield a formation.

## The rules

1. **One field, one quantity.** `cost` is the way alone on an existing formation;
   `forge_cost_*` is the formation; `way_only_cost` is the elevated-way way-alone
   component. No field is derived as the residual of another field.
2. **Measure the exact scope.** A source must state whether it is single or double
   track, materials only or including labour, and whether it includes ballast, formation,
   fencing or land. The permanent-way rows are the standing example: Leicester 1877
   (47 lb, single, including labour), Leeds 1881 (85 lb, double, materials only),
   Dewsbury 1881-82 (55 lb, way only) and Mills c.1898 (65-90 lb, materials only, no
   labour, laying, ballast or fencing). The Leeds double-track price is not a
   single-track price; the Mills price is not an installed price.
3. **Define the class, then derive per object.** A class value is an anchor, not a
   licence to write one number to every member. The value for each object is a stated
   function of its own characteristics: rail weight for track, pavement type and width
   for road, layer depth and width for air, channel cross-section for water, rail weight
   plus base for tram. Where the evidence gives a band with no per-member resolution,
   the class takes a central value and each object takes a **small analytic adjustment**
   for a named qualitative trait — a tunnel is damper, granite setts need re-setting — and
   the result stays inside the band. Fabricated resolution (spreading a band by
   introduction year or by capital) and false uniformity are both refused. See
   [evidence-standards](../evidence-standards.md) §"Estimates are per object" and
   [maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md).
4. **The forge is measured from a component account**, never from a
   renewal-versus-creation residual. Where no account separates the formation, the class
   forge is `UNAVAILABLE` and the excess is recorded rather than invented.
5. **One forge per waytype is a known limitation.** The engine has one forge setting per
   waytype. It cannot be the formation of a 1700 waggonway, an 1830 main line and a 2021
   high-speed line at once. The rule is: set the forge to the formation of the cheapest
   class, so that no object can take a negative way cost, and let every other class carry
   its excess formation inside its way cost. The excess is recorded on the pass record.
   A per-object `forge_cost=` field is an engine change, not a data workaround.
6. **Maintenance excludes renewal and is never a share of capital.** The measured
   routine-only anchors are Surrey Iron Railway 1820s £8.6/km-year, North Eastern 1878
   £29-60, ORR 2015-16 £334 for track; the measured bands by class for road; the measured
   per-square-metre rates for air; the Glasgow 1903-04 outturn of £64/track-km-year for
   tram. The rule and the evidence are in
   [maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md).
7. **Elevated ways are a separate structure class.** An elevated way's `cost` is the
   structure plus the way; its `way_only_cost` is the way alone; its maintenance is the
   structure upkeep plus the way upkeep. The structure capital is `cost − way_only_cost`.
   The 19 elevated sections are the only valid users of `way_only_cost`. Their amounts
   are a structure-cost calibration and were not re-derived in the 2026-12-07 pass.
8. **No invented shares.** A ratio such as "renewal is 50-60 per cent of the new
   permanent way" is a measured physical ratio. It is not a `.dat` key. Do not write a
   ratio into a field that represents a cost.
9. **Record the chain.** Every applied value names its class, measured source, source
   year, scope, conversion, formula, grade and the connected checks it passed. A value
   with no chain is not applied.

## Evidence adequacy by waytype

| Waytype | Class data | Item data | Adequacy |
|---|---|---|---|
| track | yes: installed permanent-way band 1830-1900; ORR full replacement 2021 | yes: Leicester, Leeds, Dewsbury, Mills, L&M, rail weights in the object comments | adequate for 1830-2021; weak below 1830 and for slab track |
| narrow gauge | yes: Welsh Highland 1922 contract; Lewis 1882 | yes: rail weights in the object comments | adequate; the maintenance ratio rests on one same-year pair |
| tram | yes: Glasgow 1879-94 contracts; the 1911 bed rate | yes: rail weights in the object comments | adequate |
| road | yes: turnpike to motorway 1819-2021 | partial: HS2 2011 rates, 2005 motorway, Telford 1825 | adequate for the main classes; the concrete road has no rate |
| water | yes: seven named canals 1724-1905; Leeds & Liverpool estimate | yes: per-class channel construction | adequate |
| air | yes: Gatwick 1960, Valuation Office 2024, 1906 tarmac | partial: widths assumed | adequate for modern; weak for 1929-1938 asphalt |
| maglev | yes: Munich 2007 estimate | partial: Shanghai, Changsha | adequate overseas; no British mainline |
| monorail | no British basis | no | inadequate; no objects |
| power | yes: 132/275/400 kV 1959-2012 | partial: the line rates | adequate |

## Derivation procedure

1. List the `Obj=way` sections and group them into classes by technology, era and
   construction standard.
2. For each class, select the measured value whose scope matches the way-alone field. If
   the source includes the formation, subtract the measured formation once and record
   the arithmetic; if the source is already way-alone, do not subtract it.
3. Fit the per-object function from the object's determining characteristic and the class
   anchor. State the formula, the anchor, the factor, the arithmetic and the uncertainty.
   Where the evidence has no per-member resolution, use a small named qualitative
   adjustment inside the band.
4. Derive the forge from a component account that separates the formation. Set the
   single forge per waytype to the cheapest class and record the excess for every other
   class.
5. Derive maintenance from a measured rate on its own driver. Do not use a share of
   capital, and do not use a combined maintenance-and-renewal figure.
6. Convert to `.dat` units with the canonical factor. Apply the engine price index only
   at run time; the `.dat` value is at 1900 prices.
7. Check the connected values: construction total, renewal, maintenance, `wear_capacity`,
   parallel-way discount, elevated structure share and upgrade groups.
8. Run the gates: evidence (`validate_evidence.py`), field semantics
   (`validate_field_semantics.py` and the `way_only_cost` audit), the capital-proportional
   screen (`audit_capital_proportional.py`), the build and pak load, and an in-game cost
   check on a representative object of each class.

## Open questions

- The per-object forge field is an engine change. Is it authorised for the 15.x cycle?
- Is there a measured installed permanent-way cost for a wooden waggonway, a plateway or
  a cast-iron edge railway? The pre-1830 rows remain estimates.
- What is a measured modern formation cost for a plain-line railway, to replace the
  1900-scale forge on the 1968-1992 track objects?
- Which source would give measured routine upkeep per kilometre-year for tunnels and
  per track-kilometre-year for electrification?
- Should a separate per-object renewal provision be added to the engine, so that overlay
  and relaying cycles are charged at the right event?
