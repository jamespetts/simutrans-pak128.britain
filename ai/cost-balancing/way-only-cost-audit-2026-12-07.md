---
status: draft
verified: New working tree @ eca9ee48a, 2026-12-07
---
# Way-only cost audit, 2026-12-07

**Covers**: every `Obj=way` section in `New/ways/*.dat` and its `way_only_cost` key.
The field's definition is in [objects/way](../objects/way.md#way-only-cost-and-the-forge).
The measured cost evidence is in [infrastructure-cost-evidence](../infrastructure-cost-evidence.md).

Companions: [dat-pass-2026-11-29](dat-pass-2026-11-29.md),
[way-cost-audit-2026-11-26](way-cost-audit-2026-11-26.md),
[consistency-equilibrium](../consistency-equilibrium.md),
[verification-protocol](../verification-protocol.md) section 9.

> **Re-derived and applied 2026-12-07.** The way and forge values and the
> maintenance values in this document are superseded by the applied pass; the
> measured evidence it records stands. The forge is measured from a component
> account that separates the formation from the way, not from a
> renewal-versus-creation residual. Model, applied values and residuals:
> [../cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md](../cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md).
> Routine maintenance is a rate on its own driver, never a share of capital:
> [../maintenance-not-a-share-of-capital.md](../maintenance-not-a-share-of-capital.md).


## Result

`audit_way_only_cost.py` parsed every `Obj=way` section in `New/ways/*.dat`:

| Measure | Count |
|---|---:|
| `Obj=way` sections | 107 |
| Sections carrying `way_only_cost` at the audit | 107 |
| Legacy elevated sections (2015 values) | 16 |
| Elevated sections added after 2015 | 3 |
| Ground-level sections that must lose the key | 88 |
| — active ground-level | 84 |
| — mothballed ground-level (3 nonzero, 1 zero) | 4 |

The full list is [way-only-cost-audit-2026-12-07.csv](way-only-cost-audit-2026-12-07.csv).
The current 19 users are in
[way-only-cost-users-2026-12-07.csv](way-only-cost-users-2026-12-07.csv).

The active ground-level group by waytype:

| Waytype | Active ground-level sections |
|---|---:|
| `track` | 26 |
| `road` | 18 |
| `water` | 16 |
| `air` | 8 |
| `tram_track` | 7 |
| `narrowgauge_track` | 5 |
| `maglev_track` | 3 |
| `power` | 1 |
| **Total** | **84** |

## The 16 legacy elevated sections

These are the only sections that should carry `way_only_cost`. The 2015 values are the
track-component values from commit `89e4821ae`; the 2026-11-29 values are what the pass
wrote before the correction. The pass overwrote every one of them.

| Name | Waytype | 2026-11-29 value | Restored 2015 value |
|---|---|---:|---:|
| BrickViaductEarlyElevated | track | 208,975 | 40,000 |
| BrickViaductElevated | track | 208,975 | 55,000 |
| ConcreteViaductElevated175 | track | 208,975 | 140,000 |
| ConcreteViaductElevated200 | track | 208,975 | 150,000 |
| ConcreteViaductElevated225 | track | 208,975 | 175,000 |
| ConcreteViaductElevatedHS | track | 208,975 | 250,000 |
| IronGirderElevated | track | 208,975 | 46,500 |
| WoodTrestleElevated | track | 208,975 | 30,000 |
| BrickViaductElevatedNarrow | narrowgauge_track | 208,975 | 12,000 |
| ConcreteViaductElevatedNarrow | narrowgauge_track | 208,975 | 15,500 |
| IronGirderElevatedNarrow | narrowgauge_track | 208,975 | 9,500 |
| WoodenTretleElevatedNarrow | narrowgauge_track | 208,975 | 6,000 |
| IronGirderElevatedRoad | road | 595,683 | 40,000 |
| WoodTrestleElevatedRoad | road | 595,683 | 2,000 |
| Concrete_Maglev_Track_Elevated | maglev_track | 39,867,680 | 600,000 |
| Economical_Concrete_Maglev_Track_Elevated | maglev_track | 39,867,680 | 400,000 |

These three elevated ways were added after 2015 and had no 2015 value. They are legitimate
users of the field, but their current values are ESTIMATEs from the nearest same-family
track component, not measurements:

| Name | Waytype | 2026-11-29 value | Restored estimate |
|---|---|---:|---:|
| MasonryViaductElevated | track | 208,975 | 55,000 |
| MasonryViaductElevatedNarrow | narrowgauge_track | 208,975 | 12,000 |
| ConcreteViaductElevatedRoad | road | 595,683 | 40,000 |

The maglev rows show the error most clearly: the 2026-11-29 pass set `way_only_cost = cost`
(100 per cent), so the guideway was not separated from the elevated structure at all. The
2015 value is restored for now; the maglev guideway value needs checking in the
elevated-way pass.

## Mothballed ways are not users

A mothballed way keeps only its alignment. Its `cost` is 0; the surface or track must be
renewed at the active way's `cost` before the way can be reopened. `way_only_cost` is not a
reopening-cost field, so the four mothballed rows now omit it. The 2026-11-29 pass wrote
the key here as well; the rail rows received 208,975 (51.76 per cent of the flat rail way
cost) and the tram row received the full `TramTrack-85lb` cost.

| Name | Waytype | 2026-11-29 value | Correct state |
|---|---|---:|---|
| rail-mothballed | track | 208,975 | key omitted; `cost=0` |
| rail-narrow-mothballed | narrowgauge_track | 208,975 | key omitted; `cost=0` |
| TramTrack-mothballed | tram_track | 657,888 | key omitted; `cost=0` |
| mothballed_road | road | 0 | key omitted; `cost=0` |

The rail and tram rows were briefly restored as reopening costs during the audit, then
removed on the direction that a mothballed way keeps only the alignment and the surface is
renewed at the active way cost. The only tentative exception is a mothballed canal, because
`forge_cost_water` is 0 and the whole channel is the way cost; no mothballed canal object
exists, so no value is applied and the point is recorded as an open question.

## What went wrong

This was not one bad value. It was a chain of five decisions, each of which looked
reasonable in isolation:

1. **The field name invited the confusion.** `way_only_cost` reads like "the cost of the
   way only", which is also a useful concept for every waytype. Its actual engine function
   is narrower: the way-alone component of an elevated way whose `cost` includes the
   structure. The 2015 commit and the `elevated-ways` doc both scoped it to elevated ways,
   but no field-register row stated the scope in the form the later cost pass read.
2. **The 2026-11-26 audit redefined the term.** In
   [way-cost-audit-2026-11-26](way-cost-audit-2026-11-26.md) §Terms, "Way-only value" was
   defined as "the audited total minus the forge" for every way row. That is a derived
   residual for a ground-level way. It is not the `.dat` key's meaning. The same word was
   now attached to two different quantities.
3. **The 2026-11-29 pass redefined the field itself.** `wb_fv_pass78.py` (2026-11-29)
   states: "`way_only_cost` = the renewal cost from the audit". It set rail and narrow
   gauge to 51.76 per cent of the new permanent way, road to 14.9/20/6.37 per cent, air to
   18-25 per cent, tram to 85.8-88.6 per cent, and water, maglev and power to 100 per cent.
   The commit message `e01f6b504` records the same. The field had been repurposed without
   an engine change, a user direction or a field-register entry.
4. **The class column collapsed the rail family.** `build_dat_targets.py` selected the
   measured value where present, otherwise the class value. The `Ways - rail` sheet has no
   measured per-object column; its class column carries one value, 1,600 GBP/km, for every
   rail row. `measured_infra.py` `way_rate` lines 315-317 return that one value for
   `ways/rail`, ignoring rail weight and introduction year. The pass therefore wrote the
   same `cost=403723` and the same 51.76 per cent `way_only_cost=208975` to the 1700
   waggonway, the 1767 plateway, the 1789 cast iron track, the 1973 `cssri-125` and the
   1981 TGV. The maintenance branch lines 865-886 did the same with the rejected 1966 £44
   anchor, giving `maintenance=70` to every rail way.
5. **The gates could not see it.** `field-registry.csv` had no `way_only_cost` row, so
   `validate_field_semantics.py` did not test the field's meaning. `validate_evidence.py`
   tested the value's source, not whether the field was the right quantity. The pak built
   and loaded, so the pass appeared complete. The commit message documented the
   repurposing, but the change was not presented to the user and no user direction exists
   for it.

The same pattern produced the flat rail values: a class column with one number, applied to
every member of a waytype that spans four centuries. The class rule in
[evidence-standards](../evidence-standards.md) §“Estimates are per object” and §“What a
class is” forbids that, but the cost pass did not run that rule against the way sheets.

## The correction

1. **Remove `way_only_cost` from the 88 ground-level sections** (84 active and 4
   mothballed). The engine default then makes `way_only_cost` equal to `cost`. This restores
   the ground-level accounting: renewal charges `cost`; construction charges `cost` plus
   `forge_cost_<waytype>` plus land and trees. A mothballed way keeps only its alignment and
   is renewed at the active way cost; the field is not a reopening cost.
2. **Restore the elevated values on the 19 elevated sections** (16 legacy 2015 values and 3
   post-2015 estimates).
3. **Re-derive `cost` and `forge_cost_<waytype>` from the existing research.** The
   evidence is in [infrastructure-cost-evidence](../infrastructure-cost-evidence.md),
   [research-pricing-report-3](research-pricing-report-3.md),
   [research-pricing-report-58](research-pricing-report-58.md) and
   [research-pricing-report-59](research-pricing-report-59.md). The method is in
   [way-cost-method](way-cost-method.md).
4. **Repair the gate.** Add `way_only_cost` to `field-registry.csv` with its engine
   function, default and allowed use; add the audit check that only the 19 elevated sections
   carry it; and add the audit entry to [consistency-anomalies](../consistency-anomalies.md).

**Applied 2026-12-07.** `remove_way_only_cost.py --write` removed the key from 89 sections
in 64 files; `restore_elevated_way_only_cost.py --write` restored the 19 elevated values in
15 files (16 legacy, 3 post-2015 estimates). The three nonzero mothballed rows were briefly
restored as reopening costs, then removed again on the direction that a mothballed way
keeps only its alignment. Two lowercase `obj=way` road files (`dirt-road.dat`,
`improved_road.dat`) were missed by the first case-sensitive pass and then corrected. The
final audit reports 107 `Obj=way` sections, 19 with `way_only_cost` (all elevated), and 88
ground-level sections with the key omitted. `ways.pak` rebuilt and
`validate_field_semantics.py` reports 0 live errors. Backups are under
`ai/temp/pre-way-only-cost-removal/`, `ai/temp/pre-elevated-restore/` and
`ai/temp/pre-mothballed-restore/`.

## Open questions

- The 2015 track-component values are the last recorded values, not a fresh measurement.
  They are the correct *scope* for the field; whether each value is right for its structure
  is a separate cost question, held for the elevated-way pass.
- The maglev elevated values were set to 100 per cent of `cost`; the 2015 values need
  checking against the maglev guideway evidence before restoration.
- A mothballed canal is the only tentative reopening-cost case, because `forge_cost_water`
  is 0 and the whole channel is the way cost. No mothballed canal exists. If one is added,
  the reopening/dredging cost needs a separate field or an explicit decision; it is not a
  precedent for rail, road, tram or maglev.
