---
status: draft
verified: New ex-15 working tree, 2026-12-01 (availability values and overhaul fields read this date); external sources fetched and read 2026-12-01; user decisions 2026-12-01 recorded (defect-ramp accepted for classes with no measured curve; D4b resolved); no `.dat` value asserted
---
# Traction availability gradients: mainline diesel and electric locomotives and multiple units

**Covers**: the availability gradient (`starting_availability`, `minimum_availability`, `availability_decay_start_km`) for the 13 traction classes of `New/trains` and `New/narrowgauge` listed in [availability-flatness-classes](availability-flatness-classes.csv) — 601 vehicle sections: `traction.D1`, `D3`, `D4b`, `D5` (diesel locomotives), `traction.EL1`, `EL3`, `EL4` (electric locomotives) and `traction.MU1`-`MU6` (diesel and electric multiple units) — and the target rows in [availability-gradient-traction-targets](availability-gradient-traction-targets.csv). London Underground stock is outside this file. The class levels and ladders are in [powered rail traction](wear-rail-traction-availability-research.md); the donor slopes are in [diesel curves](wear-diesel-availability-curves.md); the earlier donor pass is [rail urban curves](wear-rail-urban-curves-research.md); the engine field definitions are in [evidence-standards](../evidence-standards.md).

**Terms.** *Availability* is the share of active service time for which the vehicle is fit for revenue traffic, `100 x active service hours / (active service hours + downtime hours)`, the works overhaul excluded and carried by `overhaul_month_tenths`. A *level* is a class's applied flat value, which is its works-netted regime time budget (or, for EL1, a fleet-return mean). A *donor slope* is an age slope in points a year fitted on another class of the same traction and transferred to move a level; it never sets a level. The *within-cycle pair* is the `starting_availability`/`minimum_availability` pair, where `minimum_availability` is the value at `max_distance_between_overhauls` and also the hold value while an overhaul is deferred. A *works interval* (`T`) is the researched years between heavy works events for the class regime. A *sub-regime* is a duty split inside one class whose level differs by duty. An *anchor* is the life stage a value represents: `new`, `mid-life`, `end-of-life` or `fleet-average` with its years. A *rung* is the estimation-protocol level from 1 (measured) to 5 (analogical prior) in [wear-research-brief](wear-research-brief.md). Grades follow [claim-tags](../claim-tags.md).

## 1. What the pass found

1. **No class in this area has two age points of one measure.** The only fitted traction curves in the knowledge base remain the diesel locomotive curves Class 47 (`A(age) = 75.82 - 0.274 x age`) and Class 66 (`95 - 0.12 x age`). The 2026-12-01 direction therefore governs: diesel classes without a curve take those slopes as same-traction donor slopes, pre-1990 regimes the Class 47 slope and post-1990 regimes the Class 66 slope, marked `interpolated`; the Class 50 is the explicit anchor for the D4b group.
2. **Two new measured fleet returns were found** in *The Railway Gazette* of 11 August 1961: on 18 June 1961, 8.1 per cent of diesel multiple units were out of order (91.9 per cent available) and 10.4 per cent of electric multiple-unit vehicles (89.6 per cent available), with 759 diesel and electric vehicles "held in store for future use" outside the counts. These extend the MU fleet series to four dates (June 1957, June 1960, March 1961, June 1961; mean 90.7 per cent). They are fleet counts at dates, not age points, so they cross-check the MU1 level and do not fit a curve.
3. **The digitised run of *The Railway Gazette* ends in December 1961.** The Internet Archive holds complete runs for 1960-1961 and partial earlier runs, and only cumulative indexes for 1964 and 1966-67 (archive.org advanced-search API, identifier `sim_railway-gazette-international_196*`, 112 items, checked 2026-12-01). The post-1961 returns are print-only, confirming the route recorded in [electric era escalation](wear-electric-era-escalation.md) section 8.
4. **The within-cycle shape is unmeasured.** No source read states when, within a works cycle, a maintained vehicle begins to lose availability. `availability_decay_start_km` is therefore a labelled policy choice in every row (section 6). On 2026-12-01 the user accepted the defect-ramp of [tram and bio gradients](wear-tram-bio-gradients.md) "Method: the defect-ramp" as that policy choice for classes with no measured curve.
5. **The defect-ramp now supplies the gradient for EL3, EL4, MU4, MU5 and MU6**, the classes with a class time budget and no age slope. Each budget splits into `D_c`, the fixed-interval components, and `D_w`, the unscheduled-repair component, and the pair is `start = 100 x H / (H + D_c + 0.5 x D_w)` and `min = 100 x H / (H + D_c + 1.5 x D_w)`, decay start 0 (section 4). The donor pairs for D1, D3, D5, MU1, MU2 and MU3 are unchanged. The D4b question was resolved on 2026-12-01: the Class 50 keeps 84/50, and the four other members take the reconstructed D4b pair (43 and 43Rear 89/84; 45 and 52 84/78). The D2, D4a, D6 and D7 classes, which have no component budget, take a reconstructed defect-ramp with qualitative class notes; the target file is [availability-gradient-diesel-remainder-targets](availability-gradient-diesel-remainder-targets.csv).
6. **Two named classes have no basis at all**: EL1 and EL2 have no class time budget (EL1's level is a fleet-return mean, EL2's an interpolation of the Underground range), so the defect-ramp cannot be built for them (section 7).

## 2. Class table

Counts and current pairs are read from `New/trains` and `New/narrowgauge` on 2026-12-01 via [availability-flatness-sections](availability-flatness-sections.csv). Shares are of the class's own traction type: diesel locomotives 43 sections (40 in `New/trains`, 3 in `New/narrowgauge`), electric locomotives 25, diesel multiple units 159, electric multiple units 397 outside London Underground. `BR-Class47` (76/71) carries its own fitted curve and `BR-Class50` (84/50, decay from 5,198 km) is applied and is the D4b anchor; neither is a target of this pass.

| Class | Scope (n, share) | Now | Start | Min | Decay start | Basis | Grade | Conf | Anchor |
|---|---|---|---:|---:|---|---|---|---|---|
| D1 shunt | 09, 10800, Hibberd-Planet, Baguely-Drewery-0-6-0, Funkey-Deisel (5, 11.6%) | 83/83 | 84 | 82 | 0 | Class 47 slope over the 4-yr works cycle, centred on the level 83 | ESTIMATE | low | mid-life 1949-1990 |
| D1 mixed | 15, 16, 17, 20 (4, 9.3%) | 90/90 | 91 | 89 | 0 | as above, centred on the duty-differentiated level 90 (budget 96.1, band-capped) | ESTIMATE | low | mid-life 1949-1990 |
| D3 | 10000, SR-1-Co-Co-1, 28-2, 33, 35, 37, 40 (7, 16.3%) | 83/83 | 83 | 82 | 0 | Class 47 slope over the 2.75-yr works cycle, centred on 83 | ESTIMATE | low | mid-life 1947-1968 |
| D4b flat | 43, 43Rear, 45, 52 (4 of 5, 9.3%) | 84/84 | 89 / 84 (43, 43Rear); 84 / 78 (45, 52) | 84 / 78 (45, 52) | 0 | Reconstructed D4b defect-ramp; the Class 50 keeps its own 84/50 pair | ESTIMATE | very low | mid-life |
| D5 | 55, 56, 58, 60, 62 (5, 11.6%) | 88/88 | 89 | 87 | 0 | Class 47 slope over the 5-yr works cycle, centred on 88 | ESTIMATE | low | mid-life 1961-1989 |
| MU1 | first-generation DMU, `intro_year` before 1960 (44, 27.7%) | 89/89 | 89 | 88 | 0 | Class 47 slope (cross-type) over the 2-yr works cycle, centred on 89 | ESTIMATE | very low | mid-life 1933-1959 |
| MU2 | BR-era DMU, `intro_year` 1960-1999 (58, 36.5%) | 91/91 | 92 | 90 | 0 | Class 47 slope (cross-type) over the 4-yr C4 cycle, centred on 91 | ESTIMATE | very low | mid-life 1960-1999 |
| MU3 | modern DMU and bi-mode, `intro_year` 2000+ (57, 35.8%) | 89/89 | 89 | 88 | 0 | Class 66 slope (cross-type) over the 2.6-yr 950-day cycle, centred on 89 | ESTIMATE | very low | mid-life 2000-2026 |
| EL1 | DC electric locos ES1, EF1, EE1, EM1, EM2, SR CC, 71, 73, 74 (9, 36.0%) | 91/91 | — | — | — | no basis: no class time budget, so no defect-ramp; level stands as the fleet-return mean | — | — | fleet mean 1956-1959 |
| EL2 | LU electric locomotives, in `New/london-underground` (6; named in the 2026-12-01 direction, outside the 13-class area) | 88/88 | — | — | — | no basis: no class time budget (level is an interpolation of the Underground range) | — | — | — |
| EL3 | AC tap-changer 81, 83, 85, 86 (4, 16.0%) | 89/89 | 90 | 88 | 0 | defect-ramp on the class time budget (H 1,956 h; D_c 181.7; D_w 60.0) | ESTIMATE | very low | new / end-of-cycle |
| EL4 | AC thyristor 87, 88, 89, 90, 91, 92 (6, 24.0%) | 92/92 | 92 | 91 | 0 | defect-ramp (H 2,740 h; D_c 193.2; D_w 60.0) | ESTIMATE | very low | new / end-of-cycle |
| MU4 | first-generation EMU, `intro_year` before 1960 (104, 26.2%) | 91/91 | 92 | 90 | 0 | defect-ramp (H 2,222 h; D_c 166.9; D_w 60.0) | ESTIMATE | very low | new / end-of-cycle |
| MU5 | BR-era EMU 1960-1999 (129, 32.5%) | 93/93 | 94 | 92 | 0 | defect-ramp (H 2,382 h; D_c 134.1; D_w 50.0) | ESTIMATE | very low | new / end-of-cycle |
| MU6 | modern EMU 2000+ (164, 41.3%) | 88/88 | 89 | 86 | 0 | defect-ramp (H 1,610 h; D_c 165.4; D_w 60.0) | ESTIMATE | very low | new / end-of-cycle |

**Regime test for the classes over a quarter of their type.** MU1 (27.7 per cent) shares the pre-1960 14/42/84-day ladder with a two-year works visit; MU2 (36.5 per cent) shares the C4 coded repair at 325,000 miles; MU3 (35.8 per cent) shares the 10-day and 50-day examinations with the 950-day heavy; MU4 (26.2 per cent) shares the pre-1960 DC EMU regime; MU5 (32.5 per cent) and MU6 (41.3 per cent) share the C4 and the modern 10/50-day regimes respectively ([powered rail traction](wear-rail-traction-availability-research.md) section 3). None exceeds half its type. The six shares above one quarter raise validator warnings, explained here.

## 3. Evidence

**The donors.** Class 47: 75 per cent fleet availability at age 3 (October 1965 count) and "less than 65" at age 39.5 (EWS 1996-2007), fit `A(age) = 75.82 - 0.274 x age`, rung 4 ([diesel curves](wear-diesel-availability-curves.md)). Class 66: the 95 guarantee at age 0 and the 92 workshop headline at age 25, fit `95 - 0.12 x age`, rung 4. Both are same-traction diesel locomotive slopes; the 2026-12-01 direction permits their use as donor slopes for diesel classes and no other. For the diesel multiple units the donor is same-traction but cross-type (locomotive to multiple unit); the direction's phrase "same-traction donor slopes" is read as carrying that transfer, and every such row names it and is graded very low.

**The D4b anchor.** `BR-Class50` carries 84/50 with decay from 5,198 km, half its 10,395 km cycle ([Class 50 pass](availability-gradient-class50-pass-2026-12-01.md)). The 84 is the English Electric guarantee at new and the D4b time budget; the 50 is an anecdotal deferred-overhaul floor `[RECOLLECTION:2026-12-01]`, the top of the only measured deferred band (Class 60 stored fleet 25-50 per cent). The first pass proposed the same pair for the four flat members. On 2026-12-01 the wider D4b question was resolved: the Class 50 keeps its own 84/50 pair, and the other four take the reconstructed D4b defect-ramp (43 and 43Rear 89/84; 45 and 52 84/78), which is a class-budget estimate rather than the Class 50's anecdote. Section 9 records the readings.

**New this pass: the 18 June 1961 returns.** *The Railway Gazette*, 11 August 1961, reviewing the Regions' working to 18 June 1961: "At June 18 the percentage of locomotives of all types under repair was 18.5, against 17.6 at the end of 1959 and nearly 20 per cent in March. The percentage of diesel multiple units out of order dropped to 8.1 per cent, but the ratio for electric multiple units rose from 7.3 in 1959 to 10.4 per cent. The number of diesel and electric units held in store for future use has fallen by 176 since March, but 759 are still on hand..." `[LITERATURE:https://archive.org/details/sim_railway-gazette-international_1961-08-11_115_6]`. The 7.3 per cent confirms the 1959 EMU point of [electric era escalation](wear-electric-era-escalation.md) section 2 from a second text. The DMU and EMU percentages are converted by the steady-state rule `field = 100 x (1 - u)`, `u` the share out of order: DMU 91.9 and EMU 89.6 per cent available, `DERIVED`. The stored vehicles are the category the January 1961 return called "waiting the start of new schemes" and sit outside both counts; adding them would lower the EMU figure by about ten points, as at January 1961.

| Fleet | Date | Available | Measure | Grade | Use |
|---|---|---:|---|---|---|
| DMU | mid-June 1957 | 90.6% | fleet count, 9.4% out of order | DERIVED | MU1 cross-check |
| DMU | 19 June 1960 | 90.6% | fleet count, 9.4% out of order | DERIVED | MU1 cross-check |
| DMU | 26 March 1961 | 89.8% | fleet count, 10.2% out of order | DERIVED | MU1 cross-check |
| DMU | 18 June 1961 | 91.9% | fleet count, 8.1% out of order | DERIVED | MU1 cross-check |
| EMU | 18 June 1961 | 89.6% | fleet count, 10.4% out of order | DERIVED | mixed first-generation and new AC stock; not a class value |
| All locomotives | 18 June 1961 | 81.5% | fleet count, 18.5% under repair, no traction split | DERIVED | context only |

The DMU mean of 90.7 per cent runs 1.7 points above the MU1 time budget of 89. The budget stays the level: the returns are stock counts on a mixed-age fleet and cannot be netted of the works overhaul ([evidence-standards](../evidence-standards.md), overhaul double counting). The tension is recorded because EL1's level *is* a fleet-return mean (90.7, applied 91); section 9 asks whether MU1 and MU4 should be aligned on the same convention.

**Also read and rejected.** *The Railway Gazette*, 29 September 1961 reports Mr. Harrison's slide "Summary of rolling stock, End of 1954 / Mid-1961" (steam locomotives 18,420 to 12,676; electric locomotives to 147; DMU 70 to 3,978; EMU 4,632 to 6,743) and "the steam locomotive fleet was 18,420 and the overall availability was as high as 86 per cent" in 1954 — the 86 per cent is a steam figure and belongs to the steam area `[LITERATURE:https://archive.org/details/sim_railway-gazette-international_1961-09-29_115_13]`. *The Railway Gazette*, 15 September 1961 carries a General Motors GMDH-1 advertisement claiming "better than 95 per cent availability": a manufacturer's claim for a United States demonstrator fleet, not a British Rail class, rejected.

## 4. Method and arithmetic

The convention is the one published in [rail urban curves](wear-rail-urban-curves-research.md) section 4, applied to the applied levels:

1. **Level `L`** is the class's applied value: the works-netted regime time budget (the value in the tree), which charges the annual examination ladder and repair rate in steady state and is a mid-life anchor at an unstated age.
2. **Slope `s`**: Class 47 `-0.274` for pre-1990 regimes, Class 66 `-0.12` for post-1990 regimes. The D4b group takes the Class 50 anchor pair instead.
3. **Works interval `T`**: the researched heavy-works interval in years — D1 4 (Class 08/09 ladder E rung), D3 2.75 (Hansard 1996), D4b 7 (Class 47 ladder F rung), D5 5 (Class 55 English Electric contract), MU1 2 (first-generation works visit), MU2 4 (C4 at 325,000 miles), MU3 2.6 (950 days).
4. **Pair**: `starting = L + |s| x T/2`, `minimum = L - |s| x T/2`, so the cycle average equals the class level. `availability_decay_start_km` 0: the decline runs across the whole cycle.
5. **Rounding**: the starting value to the nearest point, the minimum rounded down. Nearest-point rounding of both ends returns flat pairs for D3, MU1 and MU3 although a fall of 0.3 to 1.1 points is computed; the rule keeps every computed fall representable in integer per cent, never overstates it by more than one point, and holds the cycle average within half a point of `L`.

| Class | L | s | T | unrounded pair | applied pair |
|---|---:|---:|---:|---|---|
| D1 shunt | 83 | -0.274 | 4 | 83.548 / 82.452 | 84 / 82 |
| D1 mixed | 90 | -0.274 | 4 | 90.548 / 89.452 | 91 / 89 |
| D3 | 83 | -0.274 | 2.75 | 83.377 / 82.623 | 83 / 82 |
| D5 | 88 | -0.274 | 5 | 88.685 / 87.315 | 89 / 87 |
| MU1 | 89 | -0.274 | 2 | 89.274 / 88.726 | 89 / 88 |
| MU2 | 91 | -0.274 | 4 | 91.548 / 90.452 | 92 / 90 |
| MU3 | 89 | -0.12 | 2.6 | 89.156 / 88.844 | 89 / 88 |
| D4b | 84 | — | 7 | 43/43Rear 89/84; 45/52 84/78 (reconstructed) | 89/84; 84/78 |

### The defect-ramp for the classes without an age slope (accepted 2026-12-01)

The method is the one in [tram and bio gradients](wear-tram-bio-gradients.md) section "Method: the defect-ramp", applied exactly. Over the cycle `u` runs from 0 at the works exit to 1 at the next heavy works event. The works-netted budget splits into `D_c`, the components recurring on fixed intervals (examinations and the waiting charged on scheduled work), and `D_w`, the unscheduled-repair component: `D(u) = D_c + D_w x (0.5 + u)`, so `start = 100 x H / (H + D_c + 0.5 x D_w)` and `min = 100 x H / (H + D_c + 1.5 x D_w)`, with `availability_decay_start_km` 0. The rows are `ESTIMATE`, `method: derived`, confidence `very low`, approved by the user on 2026-12-01 ("accepted the defect-ramp for classes with no measured curve"). Ramp-factor sensitivity (0.3/1.7 to 0.7/1.3) is one to two points at each end and is carried in `value_low`/`value_high`.

| Class | H, h/y | D_c | D_w | Class mean | Start u=0 | Min u=1 | Pair mean |
|---|---:|---:|---:|---:|---|---|---:|
| EL3 | 1,956 (176,000 km at 90 km/h) | 181.7 (exams 160.9 + waiting 20.8) | 60.0 (6 x 10 h) | 89.0 (applied 89) | 1,956/2,167.7 = 90.23 | 1,956/2,227.7 = 87.80 | 89.0 |
| EL4 | 2,740 (274,000 km at 100 km/h) | 193.2 (169.6 + 23.6) | 60.0 (6 x 10 h) | 91.5 (applied 92) | 2,740/2,963.2 = 92.47 | 2,740/3,023.2 = 90.63 | 91.5 |
| MU4 | 2,222 (100,000 km at 45 km/h) | 166.9 (148.4 + 18.5) | 60.0 (6 x 10 h) | 90.7 (applied 91) | 2,222/2,418.9 = 91.86 | 2,222/2,478.9 = 89.64 | 91.0 |
| MU5 | 2,382 (131,000 km at 55 km/h) | 134.1 (119.7 + 14.4) | 50.0 (5 x 10 h) | 92.8 (applied 93) | 2,382/2,541.1 = 93.74 | 2,382/2,591.1 = 91.93 | 93.0 |
| MU6 | 1,610 (161,000 km at 100 km/h) | 165.4 (147.3 + 18.1) | 60.0 (6 x 10 h) | 87.7 (applied 88) | 1,610/1,805.4 = 89.18 | 1,610/1,865.4 = 86.31 | 87.5 |

**Class-mean check.** The rounded pairs move no applied class mean by more than 0.5 points: EL3 (90+88)/2 = 89.0 against 89 applied; EL4 (92+91)/2 = 91.5 against 92; MU4 (92+90)/2 = 91.0 = applied; MU5 (94+92)/2 = 93.0 = applied; MU6 (89+86)/2 = 87.5 against 88.

The alternative convention in [diesel curves](wear-diesel-availability-curves.md) ("applying the slope") backs a new-build value out of the level at an era-midpoint anchor age and would raise the D1, D3 and D5 starts by two to four points. This pass does not use it: the regime budgets are age-independent rates and their anchor age is unmeasured. Section 9 records the choice.

## 5. The applied overhaul intervals do not match the researched works intervals

`minimum_availability` sits at `max_distance_between_overhauls`, so the pair must be read against that field. On 2026-12-01 the locomotive intervals embed the 113,000 km/yr reference duty (1,485 game km per reference year) rather than each class's own duty, and the multiple-unit intervals are about eight years at the class duty against researched works events of two to four years:

| Class | Intervals in the tree (game km) | Years at the class duty | Researched works interval |
|---|---|---|---|
| D1 shunt | 5,980 / 10,395 | 45.5 / 79.1 at 10,000 km/yr | 4 yr (526 km) |
| D1 mixed | 5,980 / 10,395 | 9.4 / 16.3 at 48,600 km/yr | 4 yr (2,555 km) |
| D3 | 3,680-10,395 | 3.5-9.8 at 81,000 km/yr | 2.75 yr (2,928 km) |
| D4b | 5,980-10,395 | 4.0-7.0 at 113,000 km/yr | 7 yr (791,000 km = 10,395 km) |
| D5 | 10,395 / 20,791 | 5.3 / 10.5 at 150,000 km/yr | 5 yr (9,857 km) |
| MU1 | 10,514 | 8.0 at 100,000 km/yr | 2 yr (2,629 km) |
| MU2 | 12,616 | 7.3 at 131,000 km/yr | 4 yr (6,874 km) |
| MU3 | 16,927 | 8.0 at 161,000 km/yr | 2.6 yr (5,504 km) |

The proposed pairs span the researched works cycle, so they remain correct if the interval fields are corrected to the class duty. If instead the pair is to span the applied interval at the class duty, recompute `minimum = starting - |s| x (max_distance_between_overhauls x 76.0917 / class annual km)`: the fall becomes 12.5 points (D1 shunt at 5,980 km), 2.6 (D1 mixed), 1.9 (D3 at 7,452 km), 1.4 (D5 at 10,395 km), 2.2 (MU1), 2.0 (MU2) and 1.0 (MU3). The conversion factor 76.0917 historical km per game km is the one in `trains/br-cl66.dat`.

## 6. The within-cycle shape

No source read measures when a maintained vehicle begins to lose availability inside a cycle. This pass searched the digitised *The Railway Gazette* 1960-61 run for shape statements and found none; the Manchester-Sheffield-Wath depot note (5, 30 and 60-day servicing, "Availability has been of the order of 96 per cent") describes the examination ladder, not a trend. Two labelled policy choices exist, and neither is a measurement:

- `availability_decay_start_km` **0**, continuous decline across the cycle: the evidence-standards default, used for the eight donor-slope rows.
- `availability_decay_start_km` **50 per cent of the object's `max_distance_between_overhauls`**: the user's Class 50 direction of 2026-12-01 ("a moderate delayed decay from about 50 per cent of the overhaul distance"), used for the four D4b rows through the Class 50 anchor. On BR-Class43, BR-Class43Rear and BR-Class52 that is 5,198 km of 10,395 km; on BR-Class45, 2,990 km of 5,980 km.

On 2026-12-01 the user accepted the defect-ramp of [tram and bio gradients](wear-tram-bio-gradients.md) — the same decay start 0 with a 0.5/1.5 ramp on the unscheduled-repair term — as the policy shape for classes with no measured curve. The five budgeted classes in section 4 carry it; the eight donor-slope rows keep the continuous decline at decay start 0. The measurement that would settle the shape is a depot return of availability, defect count or examination-condition grading by months since the last overhaul.

## 7. What remains without a measured gradient, and the routes

| Class | Sought | Route |
|---|---|---|
| EL1 (9), EL2 (6) | **a class time budget at all** — the active-service hours and an unscheduled-repair rate. Neither class has one, so the defect-ramp cannot be built and the flat levels (91, 88) stand with no gradient | EL1: build the budget from the Manchester-Sheffield-Wath depot regime (5, 30 and 60-day servicing at 2 h and 8 h, IEE 1954) plus an unscheduled-repair rate from a depot defect return (TNA RAIL/AN, NRM); the BRB annual report rolling-stock table at the British Library would confirm the level's fleet mean. EL2: London Transport Museum LTM 36370, *The Overhaul of Underground Rolling Stock* (1934) and Met and District locomotive maintenance instructions; EL2 also sits in `New/london-underground`, which the Underground area agent covers |
| EL3 (4), EL4 (6) | a measured within-cycle gradient or a second age point to replace the defect-ramp | the BRB annual report table for 1962-1993 at the British Library or Kew (the *Railway Gazette* run is print-only after 1961, checked 2026-12-01); *Modern Railways* motive-power surveys in print (Internet Archive run is lending-restricted); SR/LMR electric depot returns (TNA/NRM); operator and ROSCO contract schedules for Classes 86-92; ORR and Network Rail performance data |
| MU4 (104) | a second point of the 1959-1960 fleet-return measure at a stated age, or a measured within-cycle gradient | Southern Region EMU depot returns by stock type; the BRB annual report tables 1955-1965; the 1962 Ministry of Transport EMU report's stock tables as printed |
| MU5 (129) | a measured gradient or a second age point | the BRB annual report tables 1962-1999; *Modern Railways* EMU surveys in print; TOC/ROSCO fleet returns |
| MU6 (164) | a measured gradient, contract target or outturn | IEP/Agility Trains maintenance schedules (DfT); the Thameslink and Elizabeth line rolling-stock contracts (TfL); the Class 395 TSSSA terms; GOV.UK contract notices |

Outside the 13-class area, the flat `interp:` diesel-locomotive classes (`interp:D2` 9 sections at 82, `interp:D4a` 2 at 82, `interp:D6` 2 at 82 and 90, `interp:D7` 2 at 93 and 92) now take a **reconstructed** defect-ramp. Their levels are interpolations between class values ([wear-availability-interpolations](wear-availability-interpolations.csv)), not time budgets, so the total downtime is reconstructed as `D_total = H x (100 / A - 1)` and split at a donor class's unscheduled share; a qualitative class note then moves the pair within the class band (Class 21 80/73, Class 28 80/73, Class 29 83/77, Class 41 87/81, Class 52 84/78). The rows are in [availability-gradient-diesel-remainder-targets](availability-gradient-diesel-remainder-targets.csv); the direction and amount of each qualitative move is in the row basis.

## 8. Application notes

- **Running-cost re-base.** The decay start is shared by the availability ramp and the running-cost ramp. The applied D4b remainder pairs use `availability_decay_start_km` 0, so their running-cost ramp and life-average charge are unchanged and no re-base is needed. The withdrawn 84/50/5,198 proposal for the D4b group would have required one, as the Class 50 pass did ([Class 50 pass](availability-gradient-class50-pass-2026-12-01.md), "The running-cost re-base").
- **Validation.** `py -3 New/ai/validate_evidence.py New/ai/cost-balancing/availability-gradient-traction-targets.csv --proposal` reports 24 rows, 0 errors and 12 warnings. The warnings are twelve over-a-quarter class-share checks (MU1, MU2, MU3, MU4, MU5 and MU6, two rows each); the regime evidence for each is in the row scope and in section 2. The file carries the 14 donor rows unchanged, 10 defect-ramp rows, and no D4b rows; the D4b remainder is in [availability-gradient-diesel-remainder-targets](availability-gradient-diesel-remainder-targets.csv).
- **Rows are per class per field**, with the representative object's values; the D1 rows carry two sub-regimes because the applied level differs by duty (the 2026-11-30 differentiation pass scaled the budget by each object's own annual distance and capped the light mixed-traffic result at the class band). The parent expands each row to the members named in `class_scope`.
- **The three weakest rows** are the MU1-MU3 donor pairs (cross-type donor, rung 5), the D1 mixed pair (its level is a band cap from a saturating duty ratio, so the start 91 sits above the cap of 90), and the defect-ramp minima (the 0.5/1.5 ramp factors are unmeasured policy, so each minimum rests on the shape assumption rather than on any observation). The D4b remainder rows are reconstructed estimates, not measurements.

## 9. Open questions

1. **D4b resolved, 2026-12-01.** The Class 50 keeps its 84/50 anchor pair; the other four members take the reconstructed D4b defect-ramp (BR-Class43 and BR-Class43Rear 89/84; BR-Class45 and BR-Class52 84/78), not the Class 50's anecdotal floor. The rows are in [availability-gradient-diesel-remainder-targets](availability-gradient-diesel-remainder-targets.csv). The three readings considered in the first pass — [A] the Class 50 pair for the group, [B] 84/82, [C] 85/83 — are not applied.
2. **Level placement.** The pairs are centred on the applied level so the cycle average equals the regime budget. The alternative (diesel curves, "applying the slope") places the start at a new-build equivalent and would raise D1, D3 and D5 starts two to four points. Which placement does the engine's `starting_availability` want: the fresh-overhaul state, or the new-build state?
3. **Level provenance across classes.** EL1's level is a fleet-return mean (90.7) while MU1 and MU4 keep time budgets (89 and 91) despite fleet-return means of 90.7 and 92.5. Should MU1 and MU4 move to the fleet means, or should EL1 revert to a budget?
4. **Cross-type donor scope.** If "same-traction donor slopes" was meant for diesel locomotives only, the six MU1-MU3 rows are withdrawn and those classes stay flat until an MU age series exists.
5. **The Class 47 pair defect.** `trains/br-cl47.dat` carries 76/71 while its own curve gives 76/74 at the seven-year overhaul ([flatness audit](availability-flatness-audit.md), "The exceptions").
6. **Interval fields.** Section 5 records the interval-versus-duty mismatch; correcting `max_distance_between_overhauls` to the class duty would make the engine's cycle match the researched works interval on which these pairs are built.
7. **Integer resolution.** The engine takes integer per cent. If it accepts fractional values, D3 and MU1 should carry 83.4/82.6 and 89.3/88.7 instead of the rounded pairs.

## Sources

- [wear-rail-traction-availability-research](wear-rail-traction-availability-research.md), [wear-diesel-availability-curves](wear-diesel-availability-curves.md), [wear-rail-urban-curves-research](wear-rail-urban-curves-research.md), [wear-modern-diesel-availability-research](wear-modern-diesel-availability-research.md), [wear-electric-era-escalation](wear-electric-era-escalation.md), [wear-electric-availability-research](wear-electric-availability-research.md), [wear-availability-curves](wear-availability-curves.md), [availability-flatness-audit](availability-flatness-audit.md), [availability-gradient-class50-pass-2026-12-01](availability-gradient-class50-pass-2026-12-01.md): method, levels, ladders and the applied curves.
- [availability-flatness-classes](availability-flatness-classes.csv) and [availability-flatness-sections](availability-flatness-sections.csv): class counts, current pairs and overhaul intervals, generated from the working tree on 2026-12-01; spot-checked against `trains/br-cl47.dat`, `br-cl50.dat`, `br-cl66.dat`, `br-cl09.dat`, `br-cl20.dat` and `br-cl31.dat`.
- *The Railway Gazette*, 11 August 1961, review of the Regions' working to 18 June 1961 (DMU 8.1, EMU 10.4, all locomotives 18.5 per cent under repair; 759 units stored), https://archive.org/details/sim_railway-gazette-international_1961-08-11_115_6 (OCR text read 2026-12-01).
- *The Railway Gazette*, 29 September 1961, Mr. Harrison's address and the rolling-stock summary (the 1954 steam availability of 86 per cent), https://archive.org/details/sim_railway-gazette-international_1961-09-29_115_13 (read 2026-12-01).
- *The Railway Gazette*, 15 September 1961, General Motors GMDH-1 advertisement (rejected), https://archive.org/details/sim_railway-gazette-international_1961-09-15_115_11 (read 2026-12-01).
- Internet Archive advanced-search API, `identifier:sim_railway-gazette-international_196*`, 112 items, and the full-text search of the 24 digitised issues from 9 June to 29 December 1961 for "Ineffective", "motor power", "under repair", "laid aside" and "availability": no continuation of the 2 June 1961 "Ineffective railway motor power" article and no post-1961 issue (checked 2026-12-01).
- [evidence-standards](../evidence-standards.md), [claim-tags](../claim-tags.md), [wear-research-brief](wear-research-brief.md) and the parent brief `ai/temp/research-brief-availability-gradients.md` (the 2026-12-01 direction).

**Theory-of-mind audit.** Performed. It checked that every term with a special meaning is defined before first use (level, donor slope, within-cycle pair, works interval, sub-regime, anchor, rung, `D_c`, `D_w`), that every definite reference has an antecedent, that each table states its denominator or its class, and that no statement depends on having watched this session. It found three faults, corrected before writing: the D4b rows were described without saying which reading of the anchor direction they follow; the rounding rule was used before it was stated; and the 18 June 1961 EMU figure was presented without saying that the fleet mixes first-generation and new AC stock. The 2026-12-01 update re-checked the same points and defined `D_c` and `D_w` before use.
