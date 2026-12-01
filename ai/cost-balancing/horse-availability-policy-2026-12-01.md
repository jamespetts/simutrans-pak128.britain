---
status: draft
verified: New ex-15 working tree, 2026-12-01 (70 availability values and 35 overhaul
  distances written by `dat_pass.py`; the engine behaviour read at simutrans-extended
  42524aebf0)
---
# Horse availability: a flat pair, because a horse is not a machine

**Covers**: the target file [availability-gradient-horse-targets](availability-gradient-horse-targets.csv)
and the 35 horse sections it sets. This is the standing policy for every horse class: no horse type
carries a change in availability with time between overhauls. It supersedes the defect-ramp pairs
that [wear-residual-gradients](wear-residual-gradients.md) applied to the same sections earlier on
2026-12-01. The class time budgets that supply the levels are in
[wear-bio-availability-research](wear-bio-availability-research.md).

## The direction

`[USER-DIRECTION:2026-12-01]` A horse is biological, not mechanical. Its availability is the share
of the day it can work, and that share is set by two things: the time needed to replace its shoes
and the time it needs to sleep. Neither of those changes as the animal gets older, so there is no
within-cycle fall to model. A horse's overhaul is its death and replacement, charged at 100 per cent
of the capital cost of a new animal. **No horse type therefore carries a change in availability
between overhauls.** The percentage itself keeps the sick-day term, which the user confirmed
belongs in it.

This is the one exception to the policy that every vehicle section carries a curve. The general
policy exists because a mechanical vehicle deteriorates between works visits; a horse does not
deteriorate in the field that this pair measures. The distinction is recorded here so that a later
pass does not "restore" a ramp on a horse in the name of consistency.

## What the percentage contains, and what it does not

The level is a time budget, not a guess at a single number:

```
level = 100 x active service hours / (active service hours + sick hours + shoeing hours)
```

**Sleep is outside the denominator.** The pakset's active day is 16 hours after 8 hours of rest,
and the engine represents no time of day at all ([time-model](../time-model.md)). A horse's night
is therefore already excluded from `active_service_time`; charging it again as downtime would count
it twice and would turn the field into the duty fraction of the calendar rather than an
availability. A horse standing in its stable overnight is not an unavailable horse in this model.

**Sick days are inside it.** A lame or ill horse cannot take traffic and the day is lost, so the
lost day is a downtime term of exactly the kind the field measures. The count is assumed, not
measured: 10 days a year for the draught, coach and canal classes and 12 for the tram class.

**Shoeing is inside it.** The record gives the interval (four to six weeks) but not the duration;
one hour a shoeing is the assumption the research records.

## Terms

- **Availability** is the share of active service time for which the vehicle is fit for revenue
  traffic: `100 x active service hours / (active service hours + downtime hours)`.
- **Flat pair** is `starting_availability` equal to `minimum_availability`. The engine then returns
  the same value for the whole cycle.
- **Horse section** is one `obj=vehicle` section with `engine_type=bio` whose object is an animal.
  The 35 sections are the seven horse classes below.

## The class levels

The levels are the whole-life values from the bio time budget, unchanged from before the gradient
programme. The pass sets each section to its class level at both endpoints. `A` is active service
hours a year, `S` the assumed sick days, `F` the shoeings a year at one hour each; the level is
`100 x A / (A + S x hours a day + F)`.

| Class | n | Active hours | Sick days | Shoeings | Level | Where |
|---|---:|---:|---:|---:|---:|---|
| `bio.heavy` (draught horses) | 7 | 2,480 (310 d x 8 h) | 10 | 13 | 96 | `bus` |
| `bio.stage-coach` (coach and hackney teams) | 4 | 730 (365 d x 2 h) | 10 | 13 | 96 | `bus` |
| `bio.canal` (canal boat horses) | 2 | 3,600 (300 d x 12 h) | 10 | 11 | 96 | `boats` |
| `interp:Pack horse` | 5 | — | — | — | 96 | `bus` |
| `interp:Rail shunting horse` | 9 | — | — | — | 96 | `trains`, `narrowgauge` |
| `bio.tram` (tram horses) | 6 | 863 (332 d x 2.6 h) | 12 | 13 | 95 | `trams` |
| `interp:Pony` | 2 | — | — | — | 95 | `bus` |
| **Total** | **35** | | | | | |

Four levels are computed:

- Draught: `100 x 2,480 / (2,480 + 80 + 13) = 96.39` → **96**.
- Stage coach: `100 x 730 / (730 + 20 + 13) = 95.67` → **96**.
- Canal: `100 x 3,600 / (3,600 + 120 + 11) = 96.49` → **96**.
- Tram: `100 x 863 / (863 + 31 + 13) = 95.13` → **95**.

The tram class takes 12 sick days rather than 10 because the record gives it a four-year working
life against five for an omnibus horse. The other three classes have no duty or days-lost figure in
the record: their levels are the ones the availability programme placed on them, at the nearest
computed class, and are not re-derived here.

## The overhaul distance returns to 0

The residual pass set `max_distance_between_overhauls` to the distance the animal works in 84
months, so that a distance-driven ramp had somewhere to run. With a flat pair there is no ramp to
drive, and the distance would only serve to bring a hard-worked animal's death forward. The
direction is that the overhaul is the death and the replacement, which is a point in the animal's
working life, not a distance; the field therefore returns to **0** and the engine keeps the
`max_months_between_overhauls=84` trigger alone. A horse that works harder than its class duty is
not replaced sooner in the current model; that is a design choice the user may revisit.

`max_running_cost=0` stays on every horse: a zero running cost takes a zero maximum under the
separate direction of the same date ([running-cost-cap-pass-2026-12-01](running-cost-cap-pass-2026-12-01.md)),
and with the overhaul distance at 0 the running-cost ramp is inert in any case.

## What this does to the audit

The flat-availability audit counts a section as flat when the two endpoints are equal, so it now
reports **35 flat sections in 7 entirely flat classes**. Those 35 are the horses and they are flat
by this stated policy, not by omission. Every other section of the pakset carries a pair. The audit
document records the exception at its "finding" paragraph.

## Application record

| Item | Value |
|---|---|
| Target rows | 105 (35 starting values, 35 minimum values, 35 overhaul distances) |
| `.dat` files changed | 22 |
| Levels | 27 sections at 96, 8 sections at 95 |
| Grade | `ESTIMATE`, confidence `very low` — the level is the bio time budget, which rests on an assumed sick-day count |
| Gate | `validate_evidence.py --require-differentiation`: 0 errors, 0 warnings |
| Dry run and write | `dat_pass.py --require-evidence`: 105 changed fields, no problems |
| Audit after | 35 flat sections of 3,666, in 7 classes, all of them horses |
| Build | `New/mkpak.sh` to the debug pakset, 33 `.pak` files, 2026-12-01 |

The applied register
[availability-differentiated-targets](availability-differentiated-targets.csv) took the 105 new
rows in place of the residual pass's ramp rows. The residual target file now holds only the 471 rows
that still stand; its 105 horse rows were removed rather than marked withdrawn, because a target
file is the input to a pass and the validator accepts only `proposed`, `approved` and `applied`.

## Open questions

1. **The human-powered classes.** `interp:Livestock drover`, `interp:Post boy` and `interp:Bicycle`
   have the same zero-distance overhaul and the same 97/93 pair from the residual pass. The
   direction names horse types only. A drover and a post boy are people and the argument appears to
   apply to them as it does to a horse; a bicycle is a machine. If the user extends the policy, the
   change is the same 105-row shape for 3 sections.
2. **Whether a hard-worked horse should die sooner.** The distance trigger that would express it is
   withdrawn. If it is wanted, the value is the working distance in 84 months, already calculated in
   the residual report.
3. **The level itself.** 95 and 96 rest on an assumed sick-day count. A stud sick-book or a
   veterinary return of days lost per horse-year would replace it; the flat shape would not change.

## Theory-of-mind audit

Performed. It found and corrected four faults: the exception was stated without saying what the
general rule is and why the horse is outside it, so a later reader could take the flat pair for an
oversight; the overhaul-distance section did not say that the distance had been introduced earlier
the same day, which made its withdrawal look arbitrary; "horse section" was used before it was
defined, including for the narrow-gauge and rail horses whose files are not in `New/bus`; and the
first version of the `.dat` comment described the level as "shoeing and sleep time only", which was
wrong twice over, because sleep is outside the denominator and the level does include an assumed
sick-day count. The composition section above exists because of that last fault.
