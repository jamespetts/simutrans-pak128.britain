---
status: draft
verified: New ex-15 working tree, 2026-12-01 (availability gradient audit; uncommitted)
---
# Flat availability audit

**Covers**: every `obj=vehicle` section in `New/`, its `starting_availability`,
`minimum_availability` and `availability_decay_start_km`, joined to
[availability-differentiated-targets](availability-differentiated-targets.csv). The per-section
record is [availability-flatness-sections](availability-flatness-sections.csv); the class
summary is [availability-flatness-classes](availability-flatness-classes.csv). The Class 50
correction is [availability-gradient-class50-pass-2026-12-01](availability-gradient-class50-pass-2026-12-01.md).
The last pass is [wear-residual-gradients](wear-residual-gradients.md).

## The finding

At the audit, **3,535 of 3,666 vehicle sections (96.4 per cent)** set
`minimum_availability` equal to `starting_availability`, and **174 of 177 classes were entirely
flat**. Only two sections carried a genuine curve: the Class 47 (76/71) and the Class 66 (95/93).
The twelve area passes and the Class 50 correction reduced that to 253 sections and 15 classes; the
residual pass of 2026-12-01 gave a pair to the last 253, and the horse policy of the same date then
made the 35 horse sections deliberately flat. **35 of 3,666 sections now has a flat pair, in 7
classes, and all 35 are horses**; every other section carries a pair. Every section has
`availability_decay_start_km` at 0 or omitted; the nine legacy non-zero starts were cleared in the
withdrawn 2026-11-30 pass, and the Class 50's 5,198 km is the first researched non-zero start.

**The horse exception.** A flat pair on a horse is a research result, not an omission. A horse is
biological: its availability is the time to shoe it and the time to sleep, neither of which changes
with age, and its overhaul is its death and replacement at 100 per cent of a new animal's capital.
`[USER-DIRECTION:2026-12-01]` No horse type carries a within-cycle fall. The policy, the levels and
the arithmetic are in
[horse-availability-policy-2026-12-01](horse-availability-policy-2026-12-01.md). The audit counts
those 35 sections as flat because the two endpoints are equal; that is the intended state.

A flat pair is not a research result. It selects the engine's no-decay branch:
`vehicle_t::get_availability()` returns `starting_availability` for the whole cycle, so the
vehicle never becomes less available when the overhaul is deferred, and the availability
feature is bypassed. The 2026-11-30 pass adopted the flat policy explicitly because no source
measured the shape ([dat-pass-2026-11-30](dat-pass-2026-11-30.md), "Availability"). That is a
documented absence of evidence, not evidence of flatness. The same applies to the decay start:
zero is the engine default, not a finding.

## Passes applied

| Pass | Classes | Sections | Fields | Basis |
|---|---|---:|---:|---|
| Class 50 | 1 | 1 | 4 | Anecdotal 50% deferred floor, decay from 50% of the cycle |
| Tram and light rail | 4 | 82 | 164 | Defect-ramp; TR4 cross-checked against Metrolink M5000 |
| London Underground | 3 | 14 | 28 | Measured MDBF slopes (U7, U8, U10) |
| Unpowered rail | 25 groups | 995 | 1,989 | Measured wagon curve; donor spreads for carriages and wagons |
| Mainline traction | 6 | 180 | 360 | Same-traction donor slopes (Class 47, Class 66) |
| Electric MU/EMU | 5 | 407 | 814 | Defect-ramp on the class time budget |
| Steam | 38 | 376 | 752 | Defect-ramp on the class time budget |
| Air | 8 | 224 | 448 | Defect-ramp; narrow-body modern at the 1-point resolution |
| Water | 28 | 213 | 426 | Defect-ramp; motor-cargo-1976 and bio.canal held |
| London Underground (rest) | 10 | 118 | 236 | Defect-ramp on the remaining flat stock |
| Diesel remainder | 7 | 19 | 38 | Reconstructed defect-ramp plus qualitative class notes |
| Reliability revisions | 6 | 25 | 50 | Qualitative level revisions: Classes 15/16/17, 10800, LMS 10000, SR 1Co-Co1, 42, 52, 303 and the Pacers |
| Nine non-road classes | 6 | 44 | 88 | Reconstructed budgets: hopper/container wagons, EL1, M1/M2, airship, motor-cargo-1976 |
| Road | 29 | 590 | 1,180 | Measured AC Transit donor plus defect-ramp; 12 classes UNAVAILABLE |
| Residual classes and unregistered objects | 25 | 253 | 576 | Donor inheritance and defect-ramp on the remaining 15 classes and 123 objects; 35 horse overhaul distances and the 35 running-cost caps they need |
| Horse policy | 7 | 35 | 140 | Flat pairs at the class level and the overhaul distance back to 0; 105 residual rows withdrawn |
| **Total** | **187** | **3,541** | **7,153** | |

The Class 50 pass changed four fields: `minimum_availability`, `availability_decay_start_km`,
`runningcost` and `max_running_cost`; `starting_availability` stayed at 84.

The Total row's class figure is the audited class count, not the sum of the rows: the twelve area
passes recorded 176 class rows across a register of 177 audited classes, and the residual pass split
the trolleybus into three era classes, which takes the register to 187.

The defect-ramp is the labelled policy shape accepted by the user on 2026-12-01: scheduled
downtime is constant through the cycle, and the unscheduled-repair component runs at 0.5 times its
cycle mean just after works and 1.5 times just before. It preserves the class mean. The tram pass
defines it in [wear-tram-bio-gradients](wear-tram-bio-gradients.md) section "Method: the
defect-ramp".

**Reliability revisions.** The 1960s reliability table in
[research-pricing-report-21](research-pricing-report-21.md) section 6.2 records explicit
availability penalties for Classes 15 (-10 per cent), 16 (-15) and 17 (-15, with 60 per cent
availability stated outright), and qualitative faults for Classes 42 (Maybach cooling and
cylinder heads), 52 (transmission and bearings) and 303/305 (transformer and rectifier). The
defect-ramp pass used the interpolated class level and did not apply those penalties. The
revision pass moves the level by the recorded penalty and adds the user's 2026-12-01 qualitative
cases: Class 15 84/76, Class 16 75/65, Class 17 65/55, LMS 10800 65/55, LMS 10000 78/68, SR
1Co-Co1 78/68, Class 42 82/75, Class 52 82/75, Class 303 88/84 and the Pacer family 80/70. The
ordering is deliberate: Class 17 and the LMS 10800 at level 60, Class 16 at 70, the LMS twins and
the Bulleid diesel at 73, Class 15 at 80, the Pacers at 75, and the reliable Class 20 at 90.
These are `ESTIMATE`, low confidence; the basis names the source, the direction and the amount.
Class 17's 60 per cent is the only direct figure in the set and produces the largest revision,
from 91/89 to 65/55.

## Why it matters

The engine charges routine maintenance time as
`active_service_time x (100 - availability) / availability`. At 84 per cent the charge is 19 per
cent of active service time; at 50 per cent it is 100 per cent. A flat 84 therefore costs the
same whether the vehicle is new or long overdue for works. The player can set `do_not_overhaul`
on a vehicle; with a flat pair the only penalty is the running-cost ramp (`max_running_cost`),
and the availability model never responds. The entire point of a steam washout, a diesel D
examination or a carriage C4 repair is lost.

The problem is largest where the level itself is high: a bus at 93 flat, an airliner at 98 flat
or a carriage at 96 flat is modelled as never deteriorating, which is the opposite of the
physical behaviour the level is meant to summarise.

## By folder

| Folder | Sections | Flat | Share |
|---|---:|---:|---:|
| `trains` | 2,003 | 6 | 0.3% (the six rail horses) |
| `bus` | 703 | 18 | 2.6% (the road horses and ponies) |
| `boats` | 345 | 2 | 0.6% (the canal horses; the other 129 are ship holds with no fields) |
| `air` | 230 | 0 | 0% |
| `london-underground` | 195 | 0 | 0% |
| `trams` | 95 | 6 | 6.3% (the tram horses) |
| `narrowgauge` | 73 | 3 | 4.1% (the narrow-gauge horses) |
| `maglev` | 22 | 0 | 0% |

Every flat section in the table is a horse, and flat by the policy above.

The 129 sections with no `starting_availability` or `minimum_availability` are all ship holds in
`New/boats/holds/`; they are vehicle parts whose downtime is carried by the parent ship. They
run at the engine default of 100 per cent. The residual pass decided to leave them there and
recorded why: a hold is a cargo compartment of the hull, and giving each hold the hull's pair would
multiply the convoy's depot time because the depot releases a convoy only when every section's
maintenance job has finished. The decision and the route to a different one are in
[wear-residual-gradients](wear-residual-gradients.md) section "The 129 ship holds: decision".

## The largest flat classes at the audit

These are the pre-pass counts; the applied passes have since converted the carriage, wagon,
traction and tram rows. What remains flat is led by `traction.MU4`-`MU6` (electric multiple
units), the steam classes, the bus classes and the air classes.

| Class | Flat sections | Current pair | Method |
|---|---:|---|---|
| Victorian main-line carriage | 352 | 96/96 | interpolated |
| `traction.MU6` (modern DMU/bi-mode) | 164 | 88/88 | derived |
| Edwardian main-line carriage | 155 | 96/96 | interpolated |
| `traction.MU5` | 129 | 93/93 | derived |
| Parcel and milk wagon | 123 | 93/93 or 94/94 | interpolated |
| `traction.MU4` (first-generation EMU) | 104 | 91/91 | derived |
| Grouping main-line carriage | 86 | 96/96 | interpolated |
| `steam.new.mixed.pre1923` | 85 | 47/47 | derived |
| Provincial diesel single-deck bus | 67 | 89/89 | interpolated |
| Motor trailer | 65 | 94/94 | interpolated |
| Trolleybus | 64 | 90/90 | interpolated |
| Early petrol single-deck bus | 62 | 88/88 | interpolated |
| `traction.MU2` (BR-era DMU) | 58 | 91/91 | derived |
| `steam.new.mixed.pre1870` | 57 | 47/47 | extrapolated |
| `traction.MU3` | 57 | 89/89 | derived |

The full list is in
[availability-flatness-classes](availability-flatness-classes.csv). The method column is the
2026-11-30 method, not a curve method: `interpolated` means a class point placed between two
other class points, and `derived` means a class time budget. Neither is a statement that the
class is flat over its cycle.

## The exceptions

- **Class 47**: 76/71. The only diesel with two measured age points (the October 1965 fleet
  count and the EWS 1996-2007 average). Its own fitted curve
  `A(age) = 75.82 - 0.274 x age` gives 73.9 at the seven-year overhaul, not 71. The data and
  [wear-availability-curves](wear-availability-curves.md) disagree (76/74 against 76/71).
  This is an open defect.
- **Class 66**: 95/93 over an 18-year cycle, from the 95 guarantee and the 92-95 per cent
  workshop figures.
- **Class 50**: now 84/50 with decay from 5,198 km. The 50 is an anecdotal deferred-overhaul
  floor, not a measured curve. [wear-availability-curves](wear-availability-curves.md) still
  lists an 85/83 Class 47 analogue; that entry is stale and the applied pair is authoritative.

## Steam: no measured curve

The steam evidence pass is complete ([wear-steam-gradients](wear-steam-gradients.md)). All 38
steam classes (376 sections) are `UNAVAILABLE` for a **measured** endpoint pair: no source gives
a steam locomotive's availability at any age, or at any stated point in its overhaul cycle. The
only age slope in the steam record, Bond's Table IV works-interval slope for four LNER Pacific
classes (-517 miles a year, band -300 to -520), measures a works interval, not availability, and
converts to about **-0.04 availability points a year, under 0.1 points across the whole cycle**.
It cannot supply a donor slope. The BR 1956-61 stock-and-under-repair returns (79.0-85.2 per cent
available) are whole-type counts with no age tag, and the boiler lives of 15-25 years are renewal
anchors, not availability points.

The flat pair was therefore the evidence result for the first pass. The user's 2026-12-01
decision accepts the labelled defect-ramp where no measured curve exists; the steam classes were
re-run with that shape and applied on 2026-12-01 (A4 69/64, 9F 70/66, the pre-1923 mixed band
50/45). The negative remains the evidence record and the route to a measured curve (a shed time
book, or the light-repair dates on the full record cards; TNA RAIL 254/509-510, open but not
digitised).

**The nine non-road classes.** The 50 entirely flat classes outside road were reduced to three.
Six took reconstructed budgets: hopper wagon **97/91**, container and flat wagon **97/91** (the
unpowered report's donor spread, previously omitted from its target CSV), EL1 **92/90** (EL3
budget), M1/M2 **88/87** (U6 budget; the formula gap is sub-resolution), airship **60/56**
(pre-1945 budget) and motor-cargo-1976 **98/97** (motor-cargo-1945 budget). The three horse
classes — rail shunting horse, bio.tram and bio.canal — were estimated but **not applied** by that
pass: their `max_distance_between_overhauls` was 0 because the overhaul is time-based, and
`vehicle_t::get_availability()` returns the minimum for any km above the decay start when the
distance limit is 0, which would have collapsed the horse to the floor instead of ramping it.

**The residual pass and the horse exception.** The residual pass gave a pair to the last 253
sections, including the seven horse classes, by setting a positive overhaul distance so that a ramp
could act. The horse policy of the same date then withdrew all 35 ramps and restored the flat pairs
and the zero distance, on the ground that a horse does not deteriorate in this field with age. The
current state is 35 flat sections and 0 other flat sections.

**Road.** The 29 mechanised classes took the measured AC Transit donor pair (88 per cent at age 1,
82 per cent at age 4; 90/76 direct at a seven-year rebuild) and the defect-ramp for the classes
without a measured curve: 590 sections, 1,180 fields. Twelve classes were left UNAVAILABLE: the
trolleybus (64 sections; a single value would be a type value across the electric road type), the
five animal and human classes, and the horse-drawn vehicles (28 sections; no days-off-work series).
The residual pass converted the trolleybus (by era), the horse-drawn vehicles (wooden-wagon split)
and the human-powered classes; the horses themselves ended flat by policy.

**The residual pass.** The last 253 sections took a pair on 2026-12-01: 113 road, 17 horse, and 123
objects that had no row in the applied register at all (93 unpowered steam parts, 22 maglev, 6 tram
trailers, the Sheffield Roberts car and the NER petrol-electric railcar). The horses also needed a
positive `max_distance_between_overhauls`, without which the engine's distance ramp is a step to
the floor, and that in turn needed a `max_running_cost` cap on each of them so that the engine's
running-cost ramp does not take a zero-rate horse to 65,535 raw a kilometre. 576 fields across 213
files. The report is [wear-residual-gradients](wear-residual-gradients.md); the target file is
[availability-gradient-residual-targets](availability-gradient-residual-targets.csv). The cap then
exposed a pakset-wide defect: 981 sections have a zero running cost, and 944 of them carried no
`max_running_cost`, so their running cost ramped to the 65,535 default. All 944 took a zero cap in
[running-cost-cap-pass-2026-12-01](running-cost-cap-pass-2026-12-01.md).

**The horse policy.** The same day the user directed that no horse type carries a within-cycle
availability fall: a horse's availability is the time to shoe it and the time to sleep, neither of
which changes with age, and its overhaul is its death and replacement at full capital. The 35 horse
sections returned to flat pairs at their class levels (96 or 95) and to `max_distance_between_overhauls`
0, and 105 residual rows are marked withdrawn. The policy is
[horse-availability-policy-2026-12-01](horse-availability-policy-2026-12-01.md); the target file is
[availability-gradient-horse-targets](availability-gradient-horse-targets.csv).

**Tooling.** The class-to-object expander must match member names with lookarounds
(`(?<!\w)...(?!\w)`), not `\b`: a `\b` fails after a name ending in `)` or `-` and silently drops
the object. The fixed tool is
[expand_availability_targets](expand_availability_targets.py). The unpowered re-expansion with
the fixed matcher produced the same 1,989 object rows, so no earlier under-expansion was found;
the road pass was the first to use the fixed matcher.

## The research programme

Eight area briefs were issued on 2026-12-01 under
`ai/temp/research-brief-availability-gradients.md`. Each agent researches two points per class
(start and overhaul/end-of-life), a decay shape where the evidence supports one, and writes a
report plus a target CSV. A class with no evidence is left `UNAVAILABLE` with the route stated;
it is not given another flat pair.

| Area | Scope | Flat sections | Classes | Result |
|---|---|---:|---:|---|
| Steam rail | `trains`, `narrowgauge`: steam locomotives | 376 | 38 | applied defect-ramp |
| Traction and MU | `trains`, `narrowgauge`: diesel/electric locos and MU | 601 | 13 | applied all diesel classes; EL1/EL2 UNAVAILABLE |
| London Underground | `london-underground` | 195 | 18 | applied measured U7/U8/U10 and defect-ramp for the rest |
| Unpowered rail | carriages, wagons, parcels, milk, tank | 1,125 | 36 | applied 25 groups |
| Road | `bus`: buses, coaches, lorries, vans, trailers | 703 | 41 | applied 29 classes; 12 UNAVAILABLE (trolleybus, bio/horse-drawn) |
| Water | `boats`, excluding holds | 216 | 26 | applied 28 classes; motor-cargo-1976 and bio.canal held |
| Air | `air` | 230 | 6-9 | applied 8 classes; airship UNAVAILABLE |
| Trams, maglev, bio | `trams`, `maglev`, horse and human | 141 | 10 | applied 4 tram classes; trailers, maglev and bio UNAVAILABLE |
| Residual | the 15 flat classes and the 123 unregistered objects | 253 | 25 | applied every one |

The counts overlap where a class spans folders (for example the Victorian carriage class is
used on the Underground and the narrow gauge as well as the main line); they are class totals,
not a partition of the 3,534.

## Open questions

- **The 129 ship holds** have no availability fields and stay at the engine default 100/100. The
  decision and the depot-capacity reason are in
  [wear-residual-gradients](wear-residual-gradients.md) section "The 129 ship holds: decision".
- The Class 47 76/71 pair needs correcting to 76/74 if its own curve is right.
- The Class 50's 50 per cent floor makes its cycle average 75.5, close to the Class 47's 73.5.
  If the intended contrast is a clearly better Class 50 when well maintained, move the decay
  start later or raise the floor.
- **D4b resolved.** The Class 43/45/52 objects take the D4b reconstructed pair (89/84 for the
  HST power cars, 84/78 for the 45 and 52); the Class 50 keeps its own 84/50 delayed pair. The
  qualitative notes and the reconstruction are in
  [availability-gradient-diesel-remainder-targets](availability-gradient-diesel-remainder-targets.csv).
- **Water held.** The measured `motor-cargo-1976` pair (100/99) rests on 2020s Newcastlemax and
  container-ship off-hire data, not on a 1976 motor cargo ship. It is a cross-era analogue and is
  not applied. The defect-ramp follow-up covers the other 26 ship classes.
- `research-pricing-report-40.md` section 1.6 records a maintenance-against-age curve (0.4 when
  new, 1.0 at six years, 1.2 at twelve) without attributing it. The steam pass identifies it as a
  RAND aircraft **cost** curve, not a steam or availability curve. The correction is proposed,
  not applied.
