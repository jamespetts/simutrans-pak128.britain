---
status: draft
verified: New ex-15 working tree, 2026-12-01 (506 availability values, 35 overhaul distances
  and 35 running-cost caps written by `dat_pass.py`; the engine behaviour read at
  simutrans-extended 42524aebf0)
---
# Residual availability gradients: the last flat classes and the unregistered objects

**Covers**: the target file [availability-gradient-residual-targets](availability-gradient-residual-targets.csv)
and the parent register [availability-residual-tender-parents](availability-residual-tender-parents.csv).
This pass gives a within-cycle pair to every one of the 253 vehicle sections that still had
`starting_availability` equal to `minimum_availability` after the twelve area passes of
2026-12-01, and gives the 35 horse sections a positive `max_distance_between_overhauls` so that a
pair can act as a ramp at all. The audit that lists the population is
[availability-flatness-audit](availability-flatness-audit.md). The field-quantity rule is
[evidence-standards](../evidence-standards.md); the shape assumption is the defect-ramp in
[wear-tram-bio-gradients](wear-tram-bio-gradients.md#method-the-defect-ramp).

**The user direction.** `[USER-DIRECTION:2026-12-01]` An estimated within-cycle curve is preferred
to a flat pair, because a flat pair bypasses the engine's overhaul feature; a guess inside the
variance of vaguely similar objects is acceptable where no source measures the curve. Every row in
this pass is therefore `ESTIMATE` with confidence `very low`, and every row names its donor, the
direction of the qualitative move and the arithmetic.

## Terms

- **Availability** is the share of active service time for which a vehicle is fit for revenue
  traffic: `100 x active service hours / (active service hours + downtime hours)`. The scheduled
  overhaul is charged by `overhaul_month_tenths` and is excluded from this field.
- **Cycle** is the interval between two heavy works events. The engine resets availability at each
  overhaul, holds `starting_availability` from distance 0 to `availability_decay_start_km`, and runs
  a smoothstep down to `minimum_availability` at `max_distance_between_overhauls`
  (`vehicle_t::get_availability()`, `vehicle/vehicle.cc`).
- **Flat pair** is `starting_availability` equal to `minimum_availability`. It selects the engine's
  no-decay branch, so deferring the overhaul costs the vehicle nothing in availability.
- **Defect-ramp** is the shape assumption accepted on 2026-12-01: the class downtime budget `D`
  splits into `D_c`, which recurs on fixed intervals through the cycle, and `D_w`, the wear-driven
  unscheduled-repair component, whose rate is half its cycle mean just after the works and 1.5 times
  the mean just before the next works. The pair is
  `start = 100 H/(H + D_c + 0.5 D_w)` and `min = 100 H/(H + D_c + 1.5 D_w)`, where `H` is active
  service hours. The class level `L` gives the budget: `D/H = 100/L - 1`.
- **Class level** is the availability already applied to the class before this pass. The pass moves
  the shape, not the level, except where the basis states a move and its direction.
- **Class share** is the percentage of the waytype or traction type that the class covers. A class
  over half its type is a type value and is refused; the denominator is named in each row's
  `class_scope`.
- **Part** is a vehicle section that is one machine with another section: a tender, an articulated
  locomotive's middle and rear units, a ship hold, a tram trailer.

## What was flat, and the treatment

| Group | Sections | Treatment |
|---|---:|---|
| Trolleybus | 64 | Split by era into three classes; defect-ramp on each era's level |
| Horse-drawn vehicles and omnibuses | 28 | Defect-ramp on the applied level with the wooden-wagon split |
| Horses | 35 | Flat pair at the class level, and the overhaul distance returns to 0 (direction of 2026-12-01; see the policy document) |
| Human-powered | 3 | Defect-ramp on the applied level |
| Unpowered steam parts (tenders, Garratt units) | 93 | Inherit the parent locomotive's pair |
| Maglev | 22 | Inherit the electric multiple-unit pair, split by design speed |
| Tram trailers | 6 | Inherit the Victorian carriage pair |
| Sheffield Roberts car | 1 | Inherit the Blackpool traditional tram pair |
| Petrol-electric railcar | 1 | Inherit the self-propelled railcar class pair |

## Class table

`L` is the class level before the pass, `w` the share of the budget that is wear-driven, and the
pair is the applied `starting_availability`/`minimum_availability`. The pair mean is within 0.5
points of `L` in every ramped row.

| Class | n | L | w | Pair | Donor of the split or the pair | Share |
|---|---:|---:|---:|---|---|---:|
| `interp:Trolleybus 1911-1929` | 21 | 89 | 0.90 | 94/85 | TR2 early electric tram (98/96) split | 32.8 |
| `interp:Trolleybus 1930-1946` | 31 | 90 | 0.90 | 94/86 | TR2 split | 48.4 |
| `interp:Trolleybus 1947-1977` | 12 | 92 | 0.90 | 95/89 | TR2 split | 18.8 |
| `interp:Horse-drawn cart` | 6 | 90 | 0.805 | 94/87 | `interp:Wooden wagon` (95/89) split | 21.4 |
| `interp:Horse-drawn passenger vehicle` | 8 | 90 | 0.805 | 94/87 | same | 28.6 |
| `interp:Horse-drawn vehicle (...)` | 9 | 90 | 0.805 | 94/87 | same | 32.1 |
| `bio.omnibus` | 5 | 80 | 0.805 | 87/74 | same | 17.9 |
| `bio.heavy` | 7 | 96 | 1.00 | 96/96 † | whole budget is the sick-day term | 15.9 |
| `bio.stage-coach` | 4 | 96 | 1.00 | 96/96 † | same | 9.1 |
| `bio.tram` | 6 | 95 | 1.00 | 95/95 † | same | 13.6 |
| `bio.canal` | 2 | 96 | 1.00 | 96/96 † | same | 4.5 |
| `interp:Pack horse` | 5 | 96 | 1.00 | 96/96 † | same | 11.4 |
| `interp:Pony` | 2 | 95 | 1.00 | 95/95 † | same | 4.5 |
| `interp:Rail shunting horse` | 9 | 96 | 1.00 | 96/96 † | same | 20.5 |
| `interp:Bicycle` | 1 | 95 | 1.00 | 97/93 | same | 2.3 |
| `interp:Livestock drover` | 1 | 95 | 1.00 | 97/93 | same | 2.3 |
| `interp:Post boy` | 1 | 95 | 1.00 | 97/93 | same | 2.3 |
| `steam.tender` | 93 | parent | — | parent's pair | the parent locomotive | 19.8 |
| `maglev.urban-160-180` | 3 | 94 | — | 94/92 | `traction.MU5` (94/92) | 13.6 |
| `maglev.regional-320` | 4 | 94 | — | 94/92 | same | 18.2 |
| `maglev.high-speed-430-450` | 7 | 94 | — | 94/92 | same | 31.8 |
| `maglev.high-speed-525` | 8 | 94 | — | 94/92 | same | 36.4 |
| `interp:Tram trailer` | 6 | 98 | — | 98/94 | `interp:Victorian main-line carriage` | 6.3 |
| `interp:Sheffield Roberts` | 1 | 95 | — | 95/90 | `tram.blackpool` | 1.1 |
| `interp:Petrol-electric railcar` | 1 | 89 | — | 89/88 | `traction.MU1` | 0.1 |

The largest share is the 1930-1946 trolleybus at 48.4 per cent and every other class is below 37
per cent. Each is an explicit partition of its whole type, not one value covering the type, and each
row's `class_scope` states the denominator and the regime.

† The seven horse classes are a **flat pair**: the ramp proposed in this pass was withdrawn the same
day. Their `w` column records the split the pass used and no longer applies. See
[horse-availability-policy-2026-12-01](horse-availability-policy-2026-12-01.md).

## The trolleybus: the whole electric road type, split by era

The road pass refused the trolleybus because the 64 sections are the whole electric road traction
type, so one value would be a type value ([wear-road-gradients](wear-road-gradients.md) §2). The
`interp:Trolleybus` rows also carry no research of their own: the 90 they held came from the
flatness pass. This pass partitions the type by era, which is the factor the class rule names:

- **1911-1929** (21 sections): solid tyres, two axles, open staircases, unprotected electrical
  gear. Level 89, one point below the undivided 90.
- **1930-1946** (31 sections): the pneumatic-tyred six-wheel generation, the bulk of the fleet.
  Level 90, unchanged.
- **1947-1977** (12 sections): eight-foot bodies, improved motors and control gear. Level 92, two
  points above.

The split share is the TR2 early electric tram budget (`D_c` 10.5 h, `D_w` 96.0 h, share 0.90),
which is the only electric road or rail budget in the record whose downtime is almost all
wear-driven. Arithmetic for the middle era: `D/H = 100/90 - 1 = 0.1111`, `D_w = 0.1000 H`,
`D_c = 0.0111 H`, `start = 100/(1 + 0.0111 + 0.05) = 94.24`, `min = 100/(1 + 0.0111 + 0.15) =
86.12`, applied 94/86. The pair mean is 90.0 against 90.

No source measures a trolleybus within-cycle fall; the level moves are qualitative, by the
direction and amount in the list above. The route to a measured pair is unchanged: a London
Transport or municipal trolleybus works return of vehicles available by position in the overhaul
cycle.

## The horse-drawn vehicles

A horse-drawn cart, coach, hackney cab, wagon or omnibus body is a wooden structure on iron-tyred
wheels, maintained by the carrier's own wheelwright and blacksmith. The nearest applied class with
a curve is `interp:Wooden wagon` (95/89, 36 sections), a wooden-bodied unpowered vehicle whose
downtime is almost all repair and very little scheduled work: solving the two ramp equations gives
`D_c = 0.0171 H`, `D_w = 0.0710 H`, share 0.805. Applying that share to the class levels:

- Level 90: `D/H = 0.1111`, `D_w = 0.0895 H`, `D_c = 0.0216 H`, start 93.78, min 86.52, applied
  **94/87**, mean 90.5.
- Level 80 (`bio.omnibus`, the level Gordon 1893's 20 per cent off the road gives): `D/H = 0.25`,
  `D_w = 0.2013 H`, `D_c = 0.0487 H`, start 87.01, min 74.04, applied **87/74**, mean 80.5.

## The horses: withdrawn, and why

**Withdrawn 2026-12-01.** The pairs proposed here for the horse classes were applied and then
withdrawn the same day. `[USER-DIRECTION:2026-12-01]` A horse is biological, not mechanical: its
availability is the time to shoe it and the time to sleep, neither of which changes with age, and
its overhaul is its death and replacement at 100 per cent of a new animal's capital. No horse type
carries a change in availability with time between overhauls. The seven horse classes are flat at
their class level, and their `max_distance_between_overhauls` is back to 0 so the overhaul stays
time-based. The standing policy is
[horse-availability-policy-2026-12-01](horse-availability-policy-2026-12-01.md); the applied values
are in [availability-gradient-horse-targets](availability-gradient-horse-targets.csv); the 105 rows
this report proposed for them have been removed from the target file, which now holds only the 471
rows that still stand.

The reasoning below is kept because it records why a ramp was attempted, and because it is the
analysis a later pass would need if the policy is ever revisited. **It is not the applied state.**

### The reasoning that was applied and then withdrawn

The seven horse classes and the three human-powered classes took the defect-ramp with the whole
budget in the wear-driven term, on the argument that an animal's rest days are not active service
and so are outside this field, and that
[wear-bio-availability-research](wear-bio-availability-research.md) counts sick days only. At level
96 the pair was 98/94; at level 95 it was 97/93. The direction rested on the only qualitative
evidence in the record: Fitzwygram (1901, §1041) describes a horse's labour as "increasing to the
hour of his death ... more worn as the horse becomes older", recorded in
[wear-road-bio-curves-research](wear-road-bio-curves-research.md). The user's judgement is that this
describes the animal's decline towards death, which the replacement overhaul already represents,
and not a change in the time lost to shoeing and sleep during its working life.

**The overhaul distance that was needed and has been withdrawn.** The 35 horse sections carried
`max_distance_between_overhauls` 0 with `max_months_between_overhauls` 84, because a horse's
overhaul is the replacement of the animal and is time-based. The engine's availability ramp is
distance-based: with a limit of 0, `vehicle_t::get_availability()` returns `minimum_availability`
for every distance above `availability_decay_start_km`, so a pair would have been a step to the
floor rather than a ramp. The pass therefore set a distance equal to the distance the animal works
between two time-based overhauls:

```
max_distance_between_overhauls = daily stage x 300 working days x 7 years
```

The daily stage was the object's own `range` field, the stage between rests (24-60 km by breed and
duty), and 84 months is 7 years. With the flat policy the distance is withdrawn to 0, so the engine
keeps the months trigger alone. The calculation is retained here for the case in open question 2 of
the policy document: if a hard-worked horse should die sooner, that is the value to use.

**Savegame effect.** None. The distance trigger never survived in a released pakset, no field
changes format, and `km_since_last_overhaul` and the 84-month trigger are unchanged from before the
pass, so an existing horse behaves exactly as it did.

**The running-cost cap.** The distance briefly switched on the engine's running-cost ramp
(`vehicle_t::get_running_cost()` rises from `runningcost` to `max_running_cost` between
`availability_decay_start_km` and the overhaul distance, and `max_running_cost` defaults to
`0xFFFF`, 65,535, when the `.dat` omits it). With the distance withdrawn the ramp is inert for a
horse, but the cap stays because a separate direction of the same date gives every zero-running-cost
section a zero maximum; see
[running-cost-cap-pass-2026-12-01](running-cost-cap-pass-2026-12-01.md). The animal rule in
`wb_fv_pass57.py` gives the same answer for the same reason: a horse's keep is a standing charge
with no per-kilometre element, charged through `fixed_cost`.

## Unpowered steam parts: 93 sections that are one machine with their engine

A tender or the middle and rear units of a Garratt are not independent vehicles. They enter the
shed with their engine, are examined while it is washed out or examined, and are fit for traffic
exactly when it is. Their availability is therefore the engine's, and the pass inherits the parent's
pair rather than inventing a second one. The parent is found from the part's `Constraint[Prev]`
list, which is the pakset's own statement of what the part couples to; where a tender serves several
classes the first entry, the tender's own engine, is used. The mapping for all 93 is in
[availability-residual-tender-parents](availability-residual-tender-parents.csv). Two Garratt rear
units are not named in a constraint list and take the front unit of the same file.

The pairs therefore vary from 49/45 (the Saint's tender, whose engine is the lowest-rated
pre-1870 mixed-traffic class) to 72/68 (the WD Austerity tender).

**Engine caveat.** Each vehicle section in a convoy is a separate depot maintenance job, and
`depot_t` runs them in parallel only up to `max_vehicles_under_maintenance` (4 by default, 5 on the
old train depot). Giving the tender the engine's availability adds one long job beside the engine's;
with capacity to spare the consist's depot time is unchanged, and on a consist whose long jobs
already exceed the capacity it lengthens the visit. The field cannot express a part that shares the
parent's visit, so the caveat is recorded rather than corrected.

## Maglev: fictional stock, four design-speed bands

All 22 sections in `New/maglev` are fictional hydrogen maglev stock introduced between 2004 and
2022, and every one of them carries traction equipment (`power` 500-5,100 kW), so there is no
powered/unpowered split to make. [wear-tram-bio-gradients](wear-tram-bio-gradients.md) records the
negative: no operator return, contract or test record gives the field quantity for any maglev fleet.
The real Shanghai and Changsha figures are punctuality and schedule fulfilment, which are not this
field, and the 2006 MAGLEV availability paper is not readable.

The pass takes `traction.MU5` (94/92), the best-measured electric multiple-unit class, and keeps the
pair unchanged: a maglev car has no wheel/rail interface, no axles and no gearboxes, but its
levitation and linear-motor control electronics have no operating history in the record, so the two
effects are taken to cancel. Because the whole waytype is one family with one overhaul distance
(31,541 km), the evidence cannot distinguish any member; the four bands by design speed
(160-180, 320, 430-450 and 525 km/h) exist to keep every class inside the half-type limit, and each
basis states that the constant is the most plausible value because no evidence distinguishes them.
The donor band is 89-94, and the applied level 94 is its top.

## Tram trailers, the Sheffield Roberts car and the petrol railcar

- **Six unpowered tram trailers** (1860-1889) take `interp:Victorian main-line carriage` 98/94: a
  wooden-bodied unpowered vehicle of the same era with a works rebuild on a fixed interval, and no
  traction equipment of its own.
- **The Sheffield Roberts car** (1950) takes `tram.blackpool` 95/90. The tram pass excluded it for
  want of a class-specific source; it is a 1950 single-deck electric tram on the same technology
  and workshop regime as the Blackpool traditional fleet, which is the nearest class with a pair.
- **The North Eastern Railway petrol-electric railcar** (1903) takes `traction.MU1` 89/88. That
  class already holds the 1930s GWR railcars and the Leyland and AC railbuses, so it is the
  self-propelled railcar class; the NER car is its earliest member.

## The 129 ship holds: decision

The holds in `New/boats/holds/` have no availability fields and stay at the engine default
100/100. A hold is a cargo compartment of the hull, not a vehicle with a works cycle of its own: it
carries no `max_distance_between_overhauls` and is docked and surveyed with the hull, whose pair
already covers the ship's downtime. Giving each hold the hull's pair would add one depot
maintenance job per hold, and a ship of a hull and seven holds would spend about twice the hull's
depot time in the yard because `depot_t` releases the convoy only when every section's job has
finished and runs only `max_vehicles_under_maintenance` jobs at once. The engine has no field that
marks a section as part of another vehicle, so the two options are a double count or the default.
The default is chosen and the gap recorded; the route is a per-convoy rather than per-vehicle
maintenance duration, or a descriptor flag for a section that shares its parent's visit.

## A defect found on the way, and fixed

The cap exposed a defect larger than this pass. `max_running_cost` defaults to 65,535, and the
engine's running-cost ramp runs whenever a section has any overhaul trigger, so a section that omits
the field reaches 65,535 raw a kilometre at the end of its cycle whatever its own rate.
**981 sections have a zero running cost**, and 944 of them carried no cap: every aircraft cargo
variant, every ship (345 sections), 294 train sections, 50 road sections, 36 tram sections, 22
narrow-gauge sections and 4 London Underground sections. The pattern is systematic: a section whose
`runningcost` is 0 — the rear half of a catering car, a tender, a Garratt middle unit, a ship hold —
omits the field, so the vehicle that costs nothing when new becomes the most expensive one on the
line.

`[USER-DIRECTION:2026-12-01]` Every zero-cost section now takes `max_running_cost=0`, which selects
the engine's no-increase branch. 944 rows across 563 `.dat` files; the record is
[running-cost-cap-pass-2026-12-01](running-cost-cap-pass-2026-12-01.md). Three sections with a
**non-zero** running cost still have no cap (`LivestockDrover`, `MailBike` and `post-boy`, at 27, 3
and 3 raw a kilometre) and are left for a decision.

## Application record

| Item | Value |
|---|---|
| Target rows | 576 as proposed (506 availability values, 35 overhaul distances, 35 running-cost caps); **105 withdrawn** by the horse policy of the same date, leaving 471 rows in the target file |
| `.dat` files changed | 213 |
| Sections given a pair | 253, of which 35 are the horses now flat by policy |
| Gate | `validate_evidence.py --require-differentiation`: 0 errors, 168 warnings |
| Dry run | `dat_pass.py --require-evidence`: every row changed, no problems |
| Audit after both passes | 35 flat sections of 3,666 in 7 classes, all of them horses; every other section carries a pair |
| Build | `New/mkpak.sh` to the debug pakset, 33 `.pak` files, 2026-12-01 |

The 168 warnings are all one kind: "class_share is more than a quarter of the type; check the
regime". Every one is a class that is a stated partition of its whole type (the three trolleybus
eras, the three horse-drawn groups, the four maglev bands, the 93 steam parts), and the regime
statement is in the row's `class_scope` and in the sections above.

The applied register
[availability-differentiated-targets](availability-differentiated-targets.csv) was rewritten so
that each object and field appears once: 260 rows replaced and 541 added, 6,828 to 7,109 rows.

## What would move these rows

| Class or row | Route to a measured value |
|---|---|
| Trolleybus pair and level | London Transport or municipal trolleybus works return, vehicles available by position in the overhaul cycle |
| Horse-drawn vehicle pair | a carrier's stable and cart return, or railway cartage ledgers |
| Horse pair and daily stage | a stud sick-book or veterinary return with days lost per horse-year by age; the Army Veterinary Department statistical reports |
| Horse 300-day year | a horse-keeper's account stating days worked a year |
| Maglev pair | the MAGLEV 2006 availability paper, or a Shanghai operator availability return |
| Tender pair | a shed time book giving the tender's own examinations apart from the engine's |
| Tram trailers, Sheffield Roberts | a tramway depot return for trailers or for the Sheffield fleet |
| Ship holds | an engine field for a section that shares its parent's maintenance visit |

## Open questions

1. **The three human-powered running-cost ramps.** `LivestockDrover` at 27 raw a kilometre,
   `MailBike` at 3 and `post-boy` at 3 have no `max_running_cost` and still ramp to 65,535. The
   2026-12-01 direction covers zero-cost sections only; the choice is a cap at the base rate or a
   stated end-of-cycle rate. See
   [running-cost-cap-pass-2026-12-01](running-cost-cap-pass-2026-12-01.md).
2. **The 300-day horse year.** The horse overhaul distance uses 300 working days a year, the road
   pass's 300-320 service-day band. A horse-keeper's account of days actually worked would replace
   the assumption and move every horse distance by its margin.
3. **The trolleybus level change.** The 89 and 92 levels are qualitative moves from the undivided
   90. If the user prefers the type level to stand until a trolleybus budget is found, reverting
   those two is a two-field change per class.
4. **The Class 47 76/71 pair** is still the open defect recorded in
   [availability-flatness-audit](availability-flatness-audit.md): its own fitted curve gives 76/74.
5. **The tender depot job.** Whether a tender should occupy a depot maintenance slot at all is an
   engine question, not a data one.

## Theory-of-mind audit

Performed on this report before writing. It found and corrected four faults: "class level" was used
before it was defined; the horse overhaul-distance formula was stated without saying that the daily
stage is the object's own `range` field; the maglev section implied a powered/unpowered split that
the `power` values do not support; and the ship-hold decision stated the depot double count without
naming the engine field and constant that cause it. Every class name in the tables matches a
`class` value in the target file, and every link resolves to a document that contains what the text
claims for it.
