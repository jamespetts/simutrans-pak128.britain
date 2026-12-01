---
status: draft
verified: New ex-15 working tree, 2026-12-01 (class membership, applied values and flat pairs read from `New/air/` and the flatness registers); external sources fetched and read 2026-12-01
---
# Aircraft availability gradients: the within-cycle question, 1909-2026

**Covers:** `New/ai/cost-balancing/wear-aircraft-gradients.md`, [wear-aircraft-gradients-rows.csv](wear-aircraft-gradients-rows.csv)
(32-row evidence register) and [availability-gradient-air-targets.csv](availability-gradient-air-targets.csv) (24 target rows). This
pass asks whether any aircraft class has evidence for a within-cycle availability gradient — a value at the start of an overhaul
cycle and a different value at its end — to replace the flat `starting_availability`/`minimum_availability` pairs now applied to the
230 aircraft and airship objects in `New/air/`. It writes no `.dat` value. The field quantity, the class rule and the anchor rules
are in [evidence-standards](../evidence-standards.md); the class levels and their time budgets are in
[wear-aircraft-availability-research](wear-aircraft-availability-research.md) §10; the prior age search is in
[wear-aircraft-age-escalation](wear-aircraft-age-escalation.md).
## Terms

- **Field Availability**: the quantity `starting_availability` and `minimum_availability` hold: the
  share of *active service time* for which the vehicle is fit for revenue traffic, per cent,
  `active service hours / (active service hours + downtime hours)`. The scheduled heavy works event
  is carried by `overhaul_month_tenths` and excluded from this field.
- **Within-cycle gradient**: the change in Field Availability between the start of an overhaul cycle
  (new or freshly overhauled) and `max_distance_between_overhauls` or `max_takeoffs`; the engine
  encodes it as `starting_availability` → `minimum_availability`, with a smoothstep that may begin
  at `availability_decay_start_km` or its takeoff equivalent. **Flat policy**: using one whole-cycle
  value as both endpoints; permitted by evidence-standards when the measured quantity is a
  whole-cycle average and no shape is measured, and the row must state it.
- **Dispatch Reliability**: the share of *scheduled departures* not delayed beyond an on-time
  threshold or cancelled for technical reasons (Avianca and Boeing both use 15 minutes). A departure
  measure: a planned check removes the departure from the denominator. **Operational Reliability**:
  the share of flights completed without a technical cancellation or a delay above a threshold.
  **Fleet Availability**: an operator or manufacturer percentage with no stated time denominator.
- **Technical Grounding (TG)**: IATA's measure: days per aircraft-year on ground in a non-airworthy
  condition for technical reasons, planned and unplanned; `Availability time = Total time −
  Unavailability time` `[LITERATURE:https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/aoa-2nded-2022.pdf]`.
- **AOG (aircraft on ground)**: an aircraft temporarily unairworthy and unable to continue in
  service. **FH** and **FC**: flight hours and flight cycles; one cycle is one takeoff.
- **Class**: a group of like aircraft inside the aircraft waytype sharing the maintenance regime,
  duty, era and technology; the classes are those of
  [wear-aircraft-availability-research](wear-aircraft-availability-research.md#the-classes-and-their-shares).
  **Anchor**: the life stage a value represents (`new`, `mid-life`, `end-of-life`, `fleet-average`).
  **Donor**: a class of the same type, traction and generation whose measured slope is borrowed; the
  research brief permits a donor only within one measure.
## 1. The answer

**No aircraft class has a measurable within-cycle gradient.** No source read states Field Availability at the cycle start and at the
cycle end for any class. The new evidence of this pass is dispatch-reliability series, man-hour and check-ladder components, an AOG
event record, and the R100/R101 airship flight logs; none is the field quantity at two points of one cycle.

**What the pass delivers.** (a) Class-relevant dispatch-reliability points at stated type ages for the first-generation and
wide-body classes (727, 707/720, 747-400, 777, VC10), showing that dispatch reliability rises with *type maturity* and falls with
*duty intensity*, not with time since overhaul. (b) The first measured AOG days per aircraft-year (21.9 days, a business-jet fleet
with a broken parts pipeline) — the conversion link the earlier passes named as missing, measured for the wrong population. (c) The
piston-class heavy works event that [wear-aircraft-availability-research §10.6](wear-aircraft-availability-research.md) recorded as
missing: Sabena's airframe overhaul at about 10,000 hours (1951). (d) Measured airship shed-versus- flight records for R100 and R101
(1929-30). (e) The answer to the takeoff-versus-distance question: for the cycle-limited classes a takeoff-indexed decay is better
evidenced, but no source measures the decay shape in either index (§7). **What the pass proposes.** Under the user direction of
2026-12-01 `[USER-DIRECTION:2026-12-01]` the **defect-ramp** — the method of
[wear-tram-bio-gradients](wear-tram-bio-gradients.md#method-the-defect-ramp) — replaces the flat pairs for the eight classes that
have a class time budget or an inherited split; §5 gives the formula, the arithmetic and the mean check. Every dispatch-reliability
slope found is type maturity or duty intensity (§3-4), so no class qualifies for a measured slope instead. The **airship** class
stays `UNAVAILABLE`: it has no class time budget, so no unscheduled-repair component supports a pair (§3.8).
## 2. The class table

Counts and shares are from the class table in
[wear-aircraft-availability-research](wear-aircraft-availability-research.md#the-classes-and-their-shares); the recount in
[availability-flatness-classes](availability-flatness-classes.csv) differs slightly (turboprop 37 not 36; pre-1945 23 not 24) and
should be reconciled at expansion. All rows are `status: proposed`, `approved_by` "user, 2026-12-01: accepted the defect-ramp for
classes with no measured curve" (§5, §10).

| Class | Members (count, share) | Current | Start | Min | Decay start | Basis | Grade | Conf. | Anchor | Source |
|---|---|---:|---:|---:|---|---|---|---|---|---|
| Piston airliner | dc2/dc3/dc4/c54/l049/ambassador/bristoltype170/viking (19, 8.3%) | 91/91 | 91.5 | 90.1 | 0 | defect-ramp on the class budget (H 1,710 h; D_c 144.2; D_w 28.5) | ESTIMATE | low | new / end-of-life of the cycle | §5; [§10.2](wear-aircraft-availability-research.md) |
| Large piston | dc6/dc7/l1049/l1649/boeing377 (17, 7.4%) | 88/88 | 88.4 | 86.9 | 0 | defect-ramp (H 2,790; D_c 337.6; D_w 55.8) | ESTIMATE | low | new / end-of-life of the cycle | §5; [§10.2](wear-aircraft-availability-research.md) |
| Turboprop | viscount/fokkerf27/fokkerf50/baeatp/atr/vanguard/britannia/electral188 (36, 15.7%) | 95/95 | 95.0 | 94.1 | 0 | defect-ramp (H 2,400; D_c 113.6; D_w 24.0) | ESTIMATE | low | new / end-of-life of the cycle | §5; [§10.2](wear-aircraft-availability-research.md) |
| Narrow-body jet, first generation | comet/caravelle/convaircv/boeing727/trident/bac111/dc8 (34, 14.8%) | 94/94 | 94.5 | 93.1 | 0 | defect-ramp (H 2,250; D_c 111.8; D_w 37.5) | ESTIMATE | low | new / end-of-life of the cycle | §5; [§10.2](wear-aircraft-availability-research.md) |
| Narrow-body jet, modern | airbusa3/boeing737/bae146/embraer/erj145 (39, 17.0%) | 98/98 | 98.4 | 97.9 | 0 | defect-ramp (H 2,804; D_c 37.7; D_w 15.8) | ESTIMATE | low | new / end-of-life of the cycle | §5; [§10.2](wear-aircraft-availability-research.md) |
| Wide-body jet | boeing707/boeing747/boeing787/tristar/vc10/concorde (36, 15.7%) | 95/95 | 95.2 | 94.0 | 0 | defect-ramp (H 3,840; D_c 171.6; D_w 48.0) | ESTIMATE | low | new / end-of-life of the cycle | §5; [§10.2](wear-aircraft-availability-research.md) |
| Pre-1945 | intro_year < 1945, unmatched (24, 10.4%) | 88/88 | 88.8 | 87.2 | 0 | defect-ramp on an inherited split (D_w share 0.1447 from the anchor budgets) | ESTIMATE | very low | new / end-of-life of the cycle | §5; [wear-availability-interpolations](wear-availability-interpolations.csv) |
| Light | beechcraft/aerocommander/otter/do228/metroliner/kingair (19, 8.3%) | 92/92 | 92.6 | 91.4 | 0 | defect-ramp on an inherited split (D_w share 0.1692 from the anchor budgets) | ESTIMATE | very low | new / end-of-life of the cycle | §5; [wear-availability-interpolations](wear-availability-interpolations.csv) |
| Airship | zeppelin LZ 6/10/127/129 + mail (6, 2.6%) | 58/58 | **UNAVAILABLE** | **UNAVAILABLE** | — | no class time budget, so no unscheduled-repair component supports a pair; withdrawal of 58 recommended | UNAVAILABLE | — | — | §3.8 |
## 3. The evidence, class by class

Every measure below is named; only Field Availability at two cycle points could set the pair.
### 3.1 Narrow-body jet, modern
The Croatia Airlines A320 fleet series (2002-2008, one operator, one definition) is technical dispatch reliability at 99.20-99.61
(winter) and 98.85-99.24 (summer), against daily utilisation of 5.42-6.89 h (winter) and 8.03-9.10 h (summer): the ~0.3-point
winter-summer gap tracks duty intensity, not time since overhaul `[LITERATURE:https://hrcak.srce.hr/file/122138]`. The Aircraft
Commerce A320 budget (355 operating days, 10 downtime days a year) and IATA's 9 TG days per aircraft-year over a 12-year example
remain the level evidence, both whole-cycle averages ([§10.2](wear-aircraft-availability-research.md)). The ATR GMA pages promise
improved availability qualitatively and give no number (negative; register rows 26-27).
### 3.2 Narrow-body jet, first generation
Boeing stated 707/720 dispatch reliability at "approximately 96%" in 1964 and the 727 at 94% initial, with a design objective of 98%
after 18 months; the 1963 design paper reports 98.02% from 82,187 707/720 departures `[LITERATURE:https://doi.org/10.4271/640160 ;
https://doi.org/10.4271/630401]`. The 4-point rise over 18 months is type maturity (teething faults fixed), the same shape as the
787 series in [wear-aircraft-age-escalation §2.2](wear-aircraft-age-escalation.md); it is not an airframe cycle effect and cannot
set either endpoint.
### 3.3 Wide-body
VC10/707 (BOAC, 1965): engineering time 22-27 man-hours per flying hour; utilisation 3,250-3,650 h a year; VC10 major-overhaul
interval raised from 4,000 to 6,000 h within the first year of service
`[LITERATURE:https://web.archive.org/web/20160305022951/http:/www.flightglobal.com/pdfarchive/view/1965/1965%20-%202000.html]`.
747-400 (Lufthansa, 2002): dispatch reliability raised to "more than 98%"
`[LITERATURE:https://boeing.mediaroom.com/2002-10-25-Boeing-Lufthansa-Work-Together-To-Improve-747-Dispatch-Reliability]`. 777
(United and BA, 1996): 97.9% at type age 1, BA about 96%, Boeing stating the 777 "about two years ahead of the 767"
`[LITERATURE:https://www.flightglobal.com/ops-safety/1996/09/earning-its-upkeep/]`. Concorde: 22 maintenance man-hours per flying
hour (747 about 7), overhauled twice a year, design life 6,700-8,500 reference flights, measured utilisation about 680 h a year
(register rows 12-15). The Concorde members' twice-yearly overhauls and the VC10's 6,000-hour limb are member-specific constraints
that belong to the overhaul fields, not to the class availability value.
### 3.4 Turboprop
No numeric availability with a stated denominator: the ATR GMA route is closed (negative). The Conair Q400AT airtanker fleet reports
98.5% dispatch reliability over 8,000 hours since 2006 — special-mission, departure-based
`[LITERATURE:https://skiesmag.com/features/conair-blazing-new-trail-firefighting-q400/]`. The ATR GMA brochure corroborates the
cycle-driven structural ladder (fatigue inspections at 18,000/24,000/36,000 cycles)
`[LITERATURE:https://www.atr-aircraft.com/wp-content/uploads/2020/07/brochure_gma_y_lectronique_113.pdf]`.
### 3.5 Piston and large piston
Sabena (1951): DC-3 on a 125/500/1,000-hour ladder with a special major inspection at 3,000 h; DC-6 on 75/150 h with a major at
2,400 h; **airframe overhaul on all types at about 10,000 h** `[LITERATURE:https://doi.org/10.1108/eb032044]`. This is the heavy
works event that §10.6 of the class report recorded as missing: the overhaul fields should be calibrated to it, and Check IV-type
work stays in the availability budget. 1930s US engine overhaul lives were 300-700 h (register rows 22-23), below the budget's
assumed 800 h for pre-war members. Neither is a two-point availability measure.
### 3.6 Pre-1945
TWA (1937-38): one minor mechanical delay per 37,000 schedule miles over one million miles, with a 50/100-hour inspection ladder
`[LITERATURE:https://scholar.smu.edu/cgi/viewcontent.cgi?article=4011&context=jalc]` — a delay measure, not a time fraction. Pan Am
Pacific-Alaska (1945): prewar utilisation 6-8 h a day, 10 h normal by 1945
`[LITERATURE:https://resolver.caltech.edu/CaltechES:8.9.Wickett]`, above the class duty assumption of 3.6 h a day. The class remains
an interpolation between two measured class levels; its endpoints stay equal.
### 3.7 Light
The only measured AOG record found is the SAUDIA Special Flight Services fleet (13 Gulfstreams, 2 Falcons): 232 AOG situations in
one year, mean duration 1.42 days → **21.9 AOG days per aircraft-year** (arithmetic in register rows 16-18)
`[LITERATURE:https://www.wseas.us/e-library/transactions/economics/2008/28-402.pdf]`. It is the missing conversion link measured
once, for business jets in a documented parts-supply failure (149-day repair cycle), so it bounds the unscheduled term but cannot
set a class value.
### 3.8 Airship
The Airship Heritage Trust flight logs are the first measured shed-versus-flight records: R100 flew 10 flights (294 h 10 min, 11,135
miles) between 16 December 1929 and 16 August 1930 while spending 197 of those 244 calendar days in the shed, including 87 days out
of action from two gust/structural damage events; R101 flew 12 flights (127 h 20 min) in a 357-day career with about 300 days in
shed (register rows 25-31) `[LITERATURE:https://airshipsonline.com/library/r-100-flight-log/]`
`[LITERATURE:https://airshipsonline.com/library/r-101-flight-log/]`. These are trial careers with scheduled refits, so the shed
share is not the field quantity (refits are the works event; winter lay-up is layover), but they bound the scale and replace the
earlier report's unsourced illustration. No revenue-service denominator exists for any airship, so the class is `UNAVAILABLE`; the
applied 58/58 (from the 45-71% illustration) should be withdrawn or kept only under a recorded user direction.
## 4. Why no two-point curve exists: the measures do not convert

Dispatch Reliability excludes scheduled checks by construction and counts a two-hour delay like a cancellation; converting it to the
field quantity needs both the share of delayed departures that become AOG days and the mean AOG duration by age — no source gives
either pair. The WSEAS AOG record supplies an event rate and a duration for one business-jet fleet but has no dispatch denominator.
IATA states that unavailability is "cyclical depending on the maintenance events ... and the unplanned events (aging effect over
time)" and that crack and corrosion findings raise "the costs of individual repairs ... as does the downtime", but publishes no
magnitude; its worked-example trend of +3.24% a year is "for illustration only"
`[LITERATURE:https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/mcaa-1sted-2018.pdf]`. The lifetime age effect is
also closed: charging it into `minimum_availability` would double-count the reserve-cost ramp ([wear-aircraft-age-escalation
§3](wear-aircraft-age-escalation.md)).

**Shape evidence, for the record.** Two findings point in opposite directions within the cycle and neither is transport downtime:
maintenance-error accidents cluster in the first 10 flight hours after maintenance (about 21%), i.e. post-maintenance infant
mortality `[LITERATURE:https://doi.org/10.1371/journal.pone.0211424]`, while the United Airlines component study found 89% of items
show no wear-out period `[LITERATURE:https://commons.erau.edu/publication/1538]`. A monotone decay is therefore not established even
in sign.
## 5. Method: the defect-ramp (user-accepted, 2026-12-01)

The user accepted the defect-ramp for classes with no measured curve `[USER-DIRECTION:2026-12-01]`: the method of
[wear-tram-bio-gradients](wear-tram-bio-gradients.md#method-the-defect-ramp). Over the overhaul cycle `u` runs from 0 at the works
exit to 1 at the overhaul interval. The class time budget's routine downtime splits into `D_c` — the fixed-interval terms: base (C)
checks, scheduled engine removals, A and line checks, and waiting on scheduled work (inside the check-duration point estimates,
[§10.2](wear-aircraft-availability-research.md) §3) — and `D_w`, the unscheduled-repair and AOG term, the only wear-driven
component. The ramp sets `D_w(u) = D_w x (0.5 + u)`:

```
start = 100 x H / (H + D_c + 0.5 x D_w)
min   = 100 x H / (H + D_c + 1.5 x D_w)
```

`availability_decay_start_km` is 0: no source measures a flat period before the fall, and a non-zero start would be a second
unmeasured assumption. No class has a directly measured within-cycle slope — every dispatch-reliability series moves with type
maturity or duty intensity (§3-4) — so the ramp applies to all eight classes and is labelled the user-accepted policy shape in every
target row. Bands carry the ramp-factor sensitivity (0.3/1.7 to 0.7/1.3). Anchors follow the tram-bio convention: `new` at u = 0 and
`end-of-life` (the overhaul interval) at u = 1.

### Arithmetic by class (hours a year; works overhaul netted in every row)

| Class | H | D_c | D_w | Cycle mean | Start u=0 | Min u=1 | Mean vs applied |
|---|---:|---:|---:|---:|---|---|---|
| Piston airliner | 1,710 | 144.2 | 28.5 | 90.83 | 1,710/1,868.5 = 91.5 | 1,710/1,897.0 = 90.1 | 91 → 0.17 |
| Large piston | 2,790 | 337.6 | 55.8 | 87.65 | 2,790/3,155.5 = 88.4 | 2,790/3,211.3 = 86.9 | 88 → 0.35 |
| Turboprop | 2,400 | 113.6 | 24.0 | 94.58 | 2,400/2,525.6 = 95.0 | 2,400/2,549.6 = 94.1 | 95 → 0.42 |
| Narrow-body first generation | 2,250 | 111.8 | 37.5 | 93.79 | 2,250/2,380.5 = 94.5 | 2,250/2,418.0 = 93.1 | 94 → 0.21 |
| Narrow-body modern | 2,804 | 37.7 | 15.8 | 98.13 | 2,804/2,849.6 = 98.4 | 2,804/2,865.4 = 97.9 | 98 → 0.13 |
| Wide-body | 3,840 | 171.6 | 48.0 | 94.59 | 3,840/4,035.6 = 95.2 | 3,840/4,083.6 = 94.0 | 95 → 0.41 |
| Pre-1945 | 900 | 105.0 | 17.8 | 88.01 | 900/1,013.9 = 88.8 | 900/1,031.6 = 87.2 | 88 → 0.01 |
| Light | 500 | 36.1 | 7.4 | 92.00 | 500/539.8 = 92.6 | 500/547.2 = 91.4 | 92 → 0.00 |

Every cycle mean is within 0.5 points of the applied class value and within 0.05 of its own budget mean; the turboprop and wide-body
show 0.42 and 0.41 only because their applied integers were rounded up from 94.6. Pre-1945 and light have no class time budget:
their applied levels are the interpolations of [wear-availability-interpolations](wear-availability-interpolations.csv), and their
`D_w` shares (0.1447 and 0.1692) are inherited from the anchor classes' budgets at the same weights as the level interpolation, so
those four rows are `very low` confidence.

## 6. What was searched (negative record)

Type-by-age dispatch reliability for the 737/747/757/767/A320/ATR/Dash 8/Concorde/VC10/DC-3/airship fleets; ATR and Bombardier
availability guarantees (no numeric figure with a stated denominator); technical grounding and AOG days by age (IATA MCX public
edition stops before the age-band section 2.4; IATA MCAA publishes method only); within-check-interval reliability trends
(post-maintenance infant mortality found, wrong population and measure); R101/R100 and DELAG/DZR serviceability (flight logs found,
no revenue-service denominator); Imperial Airways flying boats (route in §8). Access failures this pass: none; `websearch` and
direct fetches with the r.jina.ai PDF reader all answered on 2026-12-01.
## 7. Takeoff-based decay: the answer to the engine question

The structural drivers are cycle-indexed for the narrow-body modern (A320 family 4,500 FC C-check parameter, 18,000 FC heavy limit),
the turboprop (ATR fatigue inspections at 18,000/24,000/36,000 FC, all groups at 36,000 FC), the Comet 1 (about 1,000 pressurisation
cycles) and the Concorde member (6,700-8,500 reference flights). They are hour- or calendar-indexed for the 737-200 (D check at
20,000 FH), the 737 Classic (C6/D at 18-19k FH), the piston and large-piston classes (Check IV-type ladders in hours) and most
wide-body members (747/787 C and D limbs in FH and years). So With the accepted defect-ramp `availability_decay_start_km` is 0 (§5),
which is index-invariant: the fall covers the whole cycle in kilometres or takeoffs alike, so the ramp pairs apply unchanged
whatever index the engine counts. **No source measures the within-cycle shape in either index**; if a delayed decay start is ever
directed in the Class 50 manner, `availability_decay_start_takeoffs` is the better-evidenced index for the narrow-body modern,
turboprop and Comet 1 members and `availability_decay_start_km` for the rest.

## 8. What remains `UNAVAILABLE` and the routes

1. **Every class minimum.** Days unserviceable or technical grounding days per aircraft-year split
   by time since the last heavy check. Routes: the IATA MCX member version (age-band tables); an
   airline engineering return; a lessor technical report recording check and AOG days per tail.
2. **Airship class level.** Revenue-season serviceability for one airship. Routes: Luftschiffbau
   Zeppelin / DELAG / DZR operating statistics (Friedrichshafen); Air Ministry AIR 2 and AIR 5 at
   The National Archives; Airship Heritage Trust fleet histories. The R100/R101 logs now bound the
   trials-era scale.
3. **Pre-1945 class level.** Route identified: Peter Wingent, *Movements of Aircraft on Imperial
   Airways' African Route 1931-1940* (2nd ed., 2026), whose tables reproduce the airline's movement
   charts with delay causes in six categories
   `[LITERATURE:https://www.wasc.org.uk/NewFiles/Aircraft%20Movements%202nd%20edition.pdf]`; the PDF
   was located but not read this pass — no figure is taken from it. A count of mechanical/aircraft-
   trouble delays over stated seasons would give the first pre-1945 dispatch-reliability equivalent.
4. **Light class level.** A CAA light-aircraft maintenance schedule or an operator's engineering
   return; the SFS AOG record is a business-jet problem-state upper bound.
5. **Conversion link.** AOG days per delayed departure, for any type: the SFS fleet gives AOG days
   with no dispatch denominator; Croatia Airlines gives the reverse.
## 9. Open questions

1. The defect-ramp shape is accepted (2026-12-01). If the user prefers a different ramp factor for
   any class, the sensitivity bands in the target rows show the 0.3/0.7 range; a Class 50-style
   floor would supersede the ramp.
2. Should the applied airship 58/58 be withdrawn to the engine default, or kept as a labelled
   policy value? The class report already calls 58 an illustration.
3. The Sabena 10,000-hour airframe overhaul (§3.5) settles the §10.6 double-count question in
   favour of calibrating the piston overhaul fields to it; the parent should schedule that pass.
4. Class counts differ between the class report (turboprop 36, pre-1945 24) and
   [availability-flatness-classes](availability-flatness-classes.csv) (37 and 23); and the pre-1945
   duty assumption (900 h a year) is below the measured prewar 6-8 h a day range (§3.6). Expansion
   should use one recount, and a European short-haul utilisation return would settle the duty.
## 10. Rows added and validation

[wear-aircraft-gradients-rows.csv](wear-aircraft-gradients-rows.csv) holds 32 rows: 25 `STATED`, 5 `DERIVED`, 2 `UNAVAILABLE`; by
quantity: 7 `dispatch_reliability_pct`, 5 `shape_direction`, 3 `overhaul_interval_hours`, 2 `utilisation_hours_per_year`, 2
`trigger_basis`, 3 AOG rows, and 1 each of `maint_hours_per_flying_hour`, `utilisation_hours_per_day`, `event_sequence`,
`overhaul_interval_takeoffs`, `miles_per_mechanical_delay`, `routine_interval_hours`, `availability_start_pct`,
`availability_min_pct`. [availability-gradient-air-targets.csv](availability-gradient-air-targets.csv) holds 24 rows (8 classes x
`starting_availability` + `minimum_availability` + `availability_decay_start_km = 0`): all `ESTIMATE`, `method: derived`, confidence
`low` for the six budget classes and `very low` for pre-1945 and light, `approved_by` "user, 2026-12-01: accepted the defect-ramp
for classes with no measured curve". Every basis carries the defect-ramp formula and its arithmetic (§5). `py -3
New/ai/validate_evidence.py New/ai/cost-balancing/availability-gradient-air-targets.csv
--proposal` returns `rows=24 errors=0 warnings=0` (verified 2026-12-01); strict mode also passes.
The parent applies after review; no `.dat` file is touched by this pass.
## Sources

- Marušić, Alfirević & Pita, *Maintenance Reliability Program as Essential Prerequisite of Flight Safety*, Promet 21(4), 269-277, 2012 (Croatia Airlines A320 data 2002-2008). https://hrcak.srce.hr/file/122138
- IATA, *Aircraft Operational Availability*, 2nd ed., 2022 (TG/UTG definitions and worked examples). https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/aoa-2nded-2022.pdf
- IATA, *Maintenance Costs for Aging Aircraft*, 1st ed., 2018 (aging parameters and method). https://www.iata.org/contentassets/bf8ca67c8bcd4358b3d004b0d6d0916f/mcaa-1sted-2018.pdf
- Abed, S. Y., *Development of New System for Spare Parts Repair to Reduce AOG Situations in SAUDIA Special Flight Services Division*, WSEAS Trans. Business and Economics 5(8), 439-448, 2008. https://www.wseas.us/e-library/transactions/economics/2008/28-402.pdf
- Frieze & Hiatt (Boeing), *Producing Jet Transport Reliability*, SAE 640160, 1964; Plewes (Boeing), *Airplane Design for Reliability*, SAE 630401, 1963. https://doi.org/10.4271/640160 ; https://doi.org/10.4271/630401
- Boeing, *Boeing 757-300 Sets First-Year Reliability Record*, 11 April 2000. https://boeing.mediaroom.com/2000-04-11-Boeing-757-300-Sets-First-Year-Reliability-Record
- Boeing, *Boeing, Lufthansa Work Together To Improve 747 Dispatch Reliability*, 25 October 2002. https://boeing.mediaroom.com/2002-10-25-Boeing-Lufthansa-Work-Together-To-Improve-747-Dispatch-Reliability
- Norris & Kingsley-Jones, *Earning its upkeep*, Flight International/FlightGlobal, 25 September 1996 (777 first-year reliability). https://www.flightglobal.com/ops-safety/1996/09/earning-its-upkeep/
- *The Super VC10*, Flight, 1 April 1965, p.494 (BOAC man-hours, utilisation, overhaul interval). https://web.archive.org/web/20160305022951/http:/www.flightglobal.com/pdfarchive/view/1965/1965%20-%202000.html
- Ramesh, *Ailing Concorde will have to keep flying for another 20 years*, The Independent, 3 April 1997. https://www.independent.co.uk/news/ailing-concorde-will-have-to-keep-flying-for-another-20-years-1264849.html
- FlightGlobal, *Ageing airliner census 1998*, 17 June 1998. https://www.flightglobal.com/fleets/1998/06/ageing-airliner-census-1998/
- BBC News, *The cracks in Concorde*, 25 July 2000. http://news.bbc.co.uk/2/hi/uk_news/848775.stm
- Strang & McKinlay, *Concorde in service*, The Aeronautical Journal 83(818), 39-52, February 1979. https://www.cambridge.org/core/journals/aeronautical-journal/article/abs/concorde-in-service/D58C10B6B586C04C050B8AA06098249B
- *Maintenance and Overhaul at Sabena*, Aircraft Engineering and Aerospace Technology, June 1951. https://doi.org/10.1108/eb032044
- Hamilton (T&WA), *Safety in Airline Maintenance*, Journal of Air Law and Commerce 9(2), 275-, 1938. https://scholar.smu.edu/cgi/viewcontent.cgi?article=4011&context=jalc
- Sheehan, *Air Freight for the United States*, Journal of Air Law and Commerce 10(4), 454-, 1939. https://scholar.smu.edu/cgi/viewcontent.cgi?article=3220&context=jalc
- Willgoos (Pratt & Whitney), *Reduced Maintenance of Aircraft Engine Power Plants*, J. Aeronautical Sciences, May 1937. https://doi.org/10.2514/8.407
- Wickett, Tedrick & Moy, *Turning Them Around*, Engineering and Science Monthly / Caltech Magazine, September 1945. https://resolver.caltech.edu/CaltechES:8.9.Wickett
- Saleh et al., *Maintenance and inspection as risk factors in helicopter accidents*, PLOS ONE 14(2), e0211424, 2019. https://doi.org/10.1371/journal.pone.0211424
- *Aviation Maintenance Management* (Kinnear et al.), 2004 (United Airlines / Nowlan & Heap failure patterns). https://commons.erau.edu/publication/1538
- ATR, *The Global Maintenance Agreement* brochure, June 2015, and GMA press releases 2015-2026. https://www.atr-aircraft.com/wp-content/uploads/2020/07/brochure_gma_y_lectronique_113.pdf
- Swartz, *Conair: Blazing a new trail*, Skies Magazine, 9 June 2021. https://skiesmag.com/features/conair-blazing-new-trail-firefighting-q400/
- Airship Heritage Trust, R100 and R101 flight logs, read 2026-12-01. https://airshipsonline.com/library/r-100-flight-log/ ; https://airshipsonline.com/library/r-101-flight-log/
- Wingent, *Movements of Aircraft on Imperial Airways' African Route 1931-1940*, 2nd ed., 2026 (route identified; PDF not read this pass). https://www.wasc.org.uk/NewFiles/Aircraft%20Movements%202nd%20edition.pdf

**Theory-of-mind audit.** Performed on this report and the target CSV. It found and corrected: the superseded flat-policy proposal,
replaced by the user-accepted defect-ramp with §5 now carrying the formula, the D_c/D_w splits and the class-mean check; "dispatch
reliability" used before its definition; the SFS AOG figure quoted without its problem-state population caveat; the Sabena overhaul
announced without naming the question it settles (§3.5 names §10.6 of the class report); and a first build of the target CSV that
wrote the ramp-factor sensitivity bands high-to-low on the start rows, which the validator's band check caught and the generator
script fixed. Every derived figure shows its arithmetic; every target basis carries the formula.
