# Maintenance and wear research brief

**Status:** draft working brief for the 2026-11-29 maintenance-and-wear research pass.
**Scope:** the evidence needed to set the Simutrans-Extended vehicle maintenance, overhaul,
availability and wear fields for the pak128.Britain-Ex pakset. This brief defines the output
schema and the rules for the research subagents; it is not itself an evidence document.

## Engine fields in scope

The fields are defined in [engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls)
and their cost mechanics in [vehicle-cost-model](../vehicle-cost-model.md). In plain terms:

- **Routine maintenance interval**: the distance or time between ordinary depot maintenance
  visits. The vehicle field is `maintenance_interval_km`; when it is 0 the global
  `maintenance_interval_months` in `New/config/simuconf.tab` applies (12 months, extended 18).
- **Overhaul interval**: the distance after the last overhaul at which a major works event is
  due. The field is `max_distance_between_overhauls`; 0 means no overhauls.
- **Overhaul duration**: the time a vehicle is out of service for an overhaul, entered as
  `overhaul_month_tenths` (tenths of a game month).
- **Availability**: the percentage of a vehicle's active service time for which it is fit for
  revenue traffic. The denominator is active service time, not calendar time and not fleet size:
  `vehicle_t::get_maintenance_duration()` returns `active_service_time × (100 − availability) /
  100`, and `active_service_time` excludes depot storage, layover, maintenance and overhaul. The
  fields are `starting_availability`, `minimum_availability` and `availability_decay_start_km`
  (aircraft also have takeoff-based equivalents). Compute it from a time budget: boiler washouts,
  preparation and disposal, scheduled examinations, overhauls, unscheduled repairs and waiting,
  divided by active service time plus those hours. A fleet spare ratio, a fleet average, or a count
  of vehicles under repair on one date is a different quantity; each counts idle vehicles as
  available and overstates the active-service percentage.
- **Class**: a group of like vehicles within a waytype and traction type that share the maintenance
  regime, duty, era and technology that determine the field quantity. A class is a subset of the
  waytype/traction type, not the whole type. A value that covers most of a waytype/traction type is
  a type average, not a class estimate. The research produces a class table: class name, era, duty
  and technology, member objects, count, share of the type, and the value.
- **Wear**: the rise in the charged running cost as kilometres accumulate between overhauls.
  The field is `max_running_cost` (default three times the base running cost).
- **Replenishment time**: the dwell a vehicle needs at a replenishment stop. The field is
  `replenishment_seconds` (default 60); the convoy waits for the longest value among its vehicles
  with `range > 0`.
- **Mean annual distance**: the distance one vehicle of a class covers in a year. It converts
  an overhaul interval in years into kilometres and sets the reference duty for the
  fixed/per-kilometre split. The table is [mean-annual-distance](../vehicle-cost/mean-annual-distance.md).

## What has already been researched

Read these before searching, so that a closed question is not paid for twice:

- [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md) — the class rules,
  the overhaul interval and share table, the steam archetypes, the carriage era table, the
  open questions.
- [research-pricing-report-40](research-pricing-report-40.md) — the measured overhaul and exam
  ladders for diesel/electric locomotives, multiple units, steam locomotives, carriages, wagons
  and buses.
- [research-pricing-report-44](research-pricing-report-44.md) — the carriage overhaul evidence.
- [research-pricing-report-45](research-pricing-report-45.md) — multiple units.
- [research-pricing-report-47](research-pricing-report-47.md) and
  [research-pricing-report-49](research-pricing-report-49.md) — trams.
- [research-pricing-report-52](research-pricing-report-52.md) — wagons.
- [research-pricing-report-21](research-pricing-report-21.md) — early diesel classes.
- [negative-findings](negative-findings.md) — searches that found nothing and the archive
  routes that remain. Do not repeat a listed web search.
- [archive-visit-kew](archive-visit-kew.md) — the orderable archive documents.
- [mean-annual-distance](../vehicle-cost/mean-annual-distance.md) — the distance table and its
  gaps.
- [time-model](../time-model.md) — the 16-hour active day and the 6.4-hour game month, which
  govern the conversion of real days and months into game time.

The checked-out `.dat` files and the two workbooks are the authority on what is currently
applied. Do not treat a doc's stated value as the applied value without checking it.

## Output files

Each research area writes two files, and only these files:

- `New/ai/cost-balancing/wear-rows-<area>.csv` — the evidence register, one row per distinct
  measurement or stated interval. Header and example: `wear-rows-TEMPLATE.csv`.
- `New/ai/cost-balancing/wear-report-<area>.md` — the findings, with the source record and the
  remaining gaps.

Raw notes, downloads and intermediate tables go in `ai/temp/wear/<area>/`. Do not edit any
`.dat` file, any existing workbook, any existing knowledge-base document, or any file outside
these locations. Do not run git commands and do not commit.

## CSV schema

One header row, then one row per measurement. Use the exact column order:

```
area,class,subclass,era_from,era_to,quantity,value_low,value_point,value_high,value_text,unit,grade,basis,source_title,source_ref,source_date,kb_location,rung,what_would_move_it,notes
```

- `area`: `availability`, `wear`, `routine-maintenance`, `overhaul-interval`,
  `overhaul-duration`, `mean-annual-distance`, `trigger` or `replenishment`.
- `class`: `rail-steam-loco`, `rail-diesel-loco`, `rail-electric-loco`, `rail-mu`,
  `rail-carriage`, `rail-wagon`, `tram`, `bus`, `coach`, `lorry`, `van`, `ship`, `aircraft`,
  `narrow-gauge`, `horse`, `maglev` or `road-other`.
- `subclass`: the named class or fleet, for example `BR Class 47` or `London County Council E/1`.
- `era_from`, `era_to`: four-digit years; leave both blank for "all eras".
- `quantity`: one of `availability_start_pct`, `availability_min_pct`,
  `availability_decay_start_km`, `availability_decay_start_takeoffs`,
  `running_cost_multiple_at_max_wear`, `routine_interval_days`, `routine_interval_months`,
  `routine_interval_km`, `overhaul_interval_years`, `overhaul_interval_km`,
  `overhaul_interval_takeoffs`, `works_days`, `works_months`, `mean_annual_km`,
  `replenishment_seconds`, `trigger_basis` or `event_sequence`.
- `value_low`, `value_point`, `value_high`: numbers, in the unit stated. A point value may sit
  outside a stated range only if the basis says why. Leave blank where the source gives no
  number.
- `value_text`: text for `trigger_basis` or `event_sequence`, otherwise blank.
- `unit`: `%`, `km`, `years`, `months`, `days`, `seconds`, `takeoffs`, `multiple` or `text`.
- `grade`: `MEASURED`, `STATED`, `DERIVED`, `ESTIMATE` or `UNAVAILABLE`. `MEASURED` means read
  from an account, record card or return; `STATED` means a publication or official statement
  gives the figure; `DERIVED` means arithmetic on measured inputs; `ESTIMATE` means an
  inference or analogue; `UNAVAILABLE` means the search found no figure.
- `basis`: the source's wording or the arithmetic, in one or two sentences. State the scope
  (what the figure includes and excludes).
- `source_title`: full citation.
- `source_ref`: URL, archive piece reference, or book and page.
- `source_date`: the publication or measurement year.
- `kb_location`: the existing knowledge-base document and section, or `new`.
- `rung`: the estimation-protocol rung from 1 (measured split) to 5 (analogical prior); leave
  blank for `MEASURED` or `STATED`.
- `what_would_move_it`: the source that would replace the estimate.
- `notes`: caveats, unit conversions, and whether the figure is applied or proposed.

## Rules

1. **A search result is not evidence.** Fetch the page and read it before recording a figure.
   If the page cannot be read, record `UNAVAILABLE` with the route, not a guess.
2. **One search per turn.** The query names the subject, the constraint, the time window and the
   source preference; it does not name the fields to be returned. Use `websearch`; use
   `webfetch` for a known URL rather than a second search.
3. **Record the source.** Every row carries a title, a reference and a date. No uncited figure.
4. **Prefer measured and stated figures over estimates.** Where only an estimate is possible,
   use the nearest measured anchor and record the rung and the direction.
5. **Do not re-run a dead end.** Check [negative-findings](negative-findings.md) first. A new
   attempt needs a changed access route: an archive visit, a digitisation, a different
   repository, or a new publication.
6. **Do not confuse the event ladders.** Record the event the figure refers to: daily or
   periodic exam, light works visit, intermediate repair, heavy general, rebuild, or
   replacement at end of life. The engine has only two events (routine maintenance and
   overhaul), so the mapping matters.
7. **Do not change values.** The deliverable is evidence, not a `.dat` pass. Record the applied
   value only as context in `notes`, never as the research target.
8. **Say what is missing.** A negative result is a result. Record the sources checked and the
   route that remains.

## Report format

The markdown report states: the area and the questions; the findings by question with claim
tags; a summary table of the rows added; what remains unavailable and the route; and the
implication for the engine fields (which field a figure would set, and whether it is a
replacement or a new value). Keep it under 1,500 words plus the source list. Do not restate the
whole knowledge base.
