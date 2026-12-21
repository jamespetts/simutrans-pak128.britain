---
status: draft
verified: New working tree, 2026-12-21 (coaching-stock category 16 and diesel heating variants applied; uncommitted)
---
# Coaching-stock constraint and modernisation-plan diesel heating variants

**Covers**: the `coaching_stock` category (bit 16) applied to passenger coaching stock up to
and including Mark 1, the brake-at-both-ends rule it restores, the heating-fit variants of
the modernisation-plan diesel locomotive classes, and the evidence and open questions behind
them. Terms are defined in [engine mechanics](engine-mechanics.md#terms); the category table
is in [categories](categories.md).

## Direction

`[USER-DIRECTION:2026-12-21]`

1. A locomotive without steam heat can physically haul a steam-heated carriage, but
   passenger comfort is calibrated on the assumption that the heating or air conditioning
   works; a railway would not put a non-heat-fitted locomotive on a train requiring heat, so
   steam heat and ETS are hard coupling requirements (recorded in
   [follow-up-2026-12-21](follow-up-2026-12-21.md)).
2. The carriage constraint proposed for the 2026-12-20 coupling pass is applied to
   locomotive-hauled passenger coaching stock up to and including Mark 1 stock, and not to
   Mark 2 and later stock, reflecting the position before the pass when bespoke partner
   lists enforced it. The engine mask is widened to 32 bits.
3. Modernisation-plan diesel locomotives need variants for the steam, electric and no-heat
   fits they carried over their lives: Class 47/0 (steam), 47/3 (no heat), 47/4 (electric,
   purchasable new and upgradeable from 47/0 and 47/3) and 47/8 (electric and extended range,
   upgrade-only); Class 31/4 (electric conversion from steam, with the haulage-power loss
   reflected in its stats); and the other classes with multiple heat types (Classes 45, 37
   and 27).

## Coaching-stock category 16 (`coaching_stock`)

Every standard-gauge passenger coaching vehicle (`kind=coach`, `waytype=track`) provides
`coaching_stock` on both faces. This includes Mark 2 and later stock and multiple-unit
trailers, so that a Mark 1 or earlier coach can couple to a later coach or brake carriage.

A non-brake coaching vehicle up to and including Mark 1 stock whose two faces are decided by
categories (no named partner list on either face) also requires `coaching_stock` on both
faces and carries `Constraint[Prev][0]=any` and `Constraint[Next][0]=any`. The 442 objects
are ordinary, mail, parcels, dining, Pullman and postal coaches whose faces the 2026-12-20
pass converted from long lists to categories, including converted vacuum duplicates. Brake
carriages (which carry guard accommodation) provide `coaching_stock` but do not require it,
so they may stand next to a locomotive or tender and at the tail. Ordinary coaches cannot
stand next to a locomotive, tender or non-coaching vehicle while the rule applies; they sit
between coaching vehicles and cannot stand at either end of a consist.

Objects whose faces still use a named partner list keep that list deciding the face; the old
lists on those objects already enforce the historical restriction. Mark 2 and later coaching
vehicles carry no requirement and no added `any` placement. Trains of Mark 1 or earlier
coaches therefore need a brake carriage at both ends, where previously one sufficed.

The rule is a static face-category rule. It is applied to the stock that the old lists
covered rather than to a game date; after the 1970s no stock is exempted dynamically. The
trade-off was accepted by the user direction above and is recorded as an open question for a
future dated-rule layer.

### Open questions on the coaching rule

- Whether a later dated formation rule should relax the requirement after the 1970s for all
  older carriages, as the rule ceased to be an operating requirement; the static categories
  cannot express that relaxation.
- Whether the remaining partner-list faces on pre-Mark 2 coaching stock should be converted
  to category decisions; today their old lists already enforce the restriction.
- Whether a guard-cost rule is needed after the brake-carriage requirement is relaxed: the
  guard is currently declared on brake carriages, so a train without one would pay no guard
  before driver-only operation existed.

## Heating-fit variants

The classification records 7 new objects; the base objects remain and change to the
steam-heat or no-heat identity shown. All reuse the existing sprite sets and livery images
of their base class; no new graphics were rendered.

| Object | Base | Heat provided (category) | Dates | Upgrade | Key differences |
|---|---|---|---|---|---|
| `BR-Class47` (47/0) | existing | steam (14) | existing 1962-09 to 2000-05 | to `BR-Class57`, `BR-Class47-4` | electric supply removed from the former dual declaration |
| `BR-Class47-3` | `BR-Class47` | none | 1964-01 to 2000-05 | to `BR-Class57`, `BR-Class47-4` | weight 114 t (RailwayCentre) |
| `BR-Class47-4` | `BR-Class47` | electric (15) | 1972-01 to 2000-05 | to `BR-Class47-8` | purchasable new and upgrade target from 47/0 and 47/3 |
| `BR-Class47-8` | `BR-Class47` | electric (15) | 1989-01, upgrade only | none | weight 124 t; range 2,019 km derived from 1,295/850 imp gal x 1,325 km |
| `BR-Class31-1` (31/1) | existing | steam (14) | existing 1964-03 to 1975-09 | to `BR-Class31-4` | existing steam-heat base object retained |
| `BR-Class31-4` | `BR-Class31-1` | electric (15) | 1971-01, upgrade only | none | power 1,097 kW retained; `power_output_ratio=70` (DERIVED 70.8% from 1,097-320 kW ETH load) |
| `BR-Class45` (45/0) | existing | steam (14) | existing 1960-03 to 1963-01 | to `BR-Class45-1` | electric supply removed from the former dual declaration |
| `BR-Class45-1` | `BR-Class45` | electric (15) | 1973-01, upgrade only | none | weight 135 t; no multiple working (`Constraint[Prev][0]=none`, no `multiple_working_type`) |
| `BR-Class37` (37/0) | existing | steam (14) | existing 1960-06 to 1968-03 | to `BR-Class37-4` | base object is 37/0 |
| `BR-Class37-4` | `BR-Class37` | electric (15) | 1985-01, upgrade only | none | range 3,680 km derived from 1,690/890 imp gal x 1,938 km |
| `BR-Class27` (27/0) | existing | steam (14) | existing 1961-04 to 1969-01 | to `BR-Class27-2` | base object is 27/0 |
| `BR-Class27-2` | `BR-Class27` | electric (15) | 1974-01, upgrade only | none | separate Deutz auxiliary engine; traction power and weight unchanged |

Blue Star partner lists naming `BR-Class31-1`, `BR-Class37` and `BR-Class27` were extended
with `BR-Class31-4`, `BR-Class37-4` and `BR-Class27-2`; Class 47's Green Circle lists were
extended with all four 47 variants. Class 45/1 is excluded because it had no multiple
working.

### Sources

The full source list is in the research record that the variant notes cite:
`New/ai/coupling/research-heating-variants-2026-12-21.md`. The main external sources were
Wikipedia articles for Classes 27, 31, 33, 37, 45, 47 and 50; the archived RailwayCentre
Class 27, 31, 37, 45 and 47 technical pages; the RCTS steam-heat-generator lists for Classes
31, 37 and 47; Accurascale and Rails of Sheffield pages for the Class 31/4 320 kW Brush
BL100-30 alternator and conversion batches; Cavalex Models and the Stratford 47 Group
technical page for the 47/3, 47/4 and 47/8 data. The variant rows are marked `STATED` for the
heat fit and `DERIVED` for the Class 31/4 power ratio and the 47/8 and 37/4 ranges.

### Open questions and conflicts

- **Class 31 naming.** The 31/4 conversion was historically made from the steam-heat 31/1
  production subclass, not from the 20-locomotive 31/0 pilot batch. The existing pakset
  object is `BR-Class31-1`; the new ETH object is `BR-Class31-4` and upgrades from it. A
  separate `BR-Class31-0` pilot-batch object, and a `BR-Class31-0` to `BR-Class31-4` link,
  was not added because it would need additional measured pilot-batch fields and conflicts
  with the published subclass record. The user direction calls the steam base 31/0; this is
  recorded here.
- **Class 47/4 identity and dual heat.** The first twenty 47/4s were built with dual heat in
  1962-63 and some early ETH conversions kept their steam boiler. The single 47/4 object
  provides electric supply only, dated from the 1972 conversion programme, and is purchasable
  new as well as an upgrade from 47/0 and 47/3. The 47/8 is upgrade-only from 47/4.
- **Class 31/4 power.** The published engine rating stays `power=1097` kW; the ETH load is
  encoded in `power_output_ratio=70` as a derived service derate, not in the measured power
  field. Whether a dedicated engine field for ETH load is preferable is an engine question.
- **Weights and speeds.** Published Class 47 weights conflict (47/0 111-121 t or 115-118
  tons; 47/4 118-125 t; the existing base weight 127.0 t is left unchanged for 47/0 and
  47/4; 47/3 uses 114 t and 47/8 uses 124 t); Class 45/1 uses 135 t while the base remains
  136; Class 37/4 retains base speed 145 km/h and TE 247 kN rather than the CP7-geared
  129 km/h and 257 kN alternatives. These conflicts are left for a physical-evidence pass.
- **Unmodelled variants.** Class 31/0 pilot batch, 31/5 and 31/6; Class 37's boiler-less
  37/0s and 37/3; Class 27/1; Class 47/2, 47/6 and 47/7; and Class 50's missing ETS
  declaration (the research found ETH index 61 from new) are not changed here.
- **Upgrade prices.** The new variant objects inherit the base cost fields; no new
  upgrade-price target rows were written. The engine default therefore applies
  `upgrade_price = cost` unless an existing object already carried `upgrade_price`.
