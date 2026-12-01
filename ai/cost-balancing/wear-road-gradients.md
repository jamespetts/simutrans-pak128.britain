---
status: draft
verified: New ex-15 working tree, 2026-12-01 (values computed from the checked-out registers and the sources read this date; no `.dat` value asserted or changed)
---
# Availability gradients for road vehicles

**Covers**: this report, [availability-gradient-road-targets](availability-gradient-road-targets.csv) (proposed target
rows, one row per class per field) and [wear-road-gradient-rows](wear-road-gradient-rows.csv) (the observation
register, the 20-column schema of [wear-rows-availability](wear-rows-availability.csv)). It supplies proposed
`starting_availability` and `minimum_availability` pairs for the 41 road classes of `New/bus` and records the negative
results that leave 12 classes flat. Field quantities are defined in [evidence-standards](../evidence-standards.md);
the engine mapping of the fields is in [wear-availability-curves](wear-availability-curves.md); the class levels this
pass preserves are in [wear-road-availability-research](wear-road-availability-research.md),
[wear-availability-interpolations](wear-availability-interpolations.csv) and
[dat-pass-2026-11-30](dat-pass-2026-11-30.md). This pass changes no level.

## Terms

**Class Level** (L) is the flat value a class's sections carry in the `.dat` files today, the same value in
`starting_availability` and `minimum_availability`. **Within-Cycle Pair** is the proposed two-value replacement: a
higher value at the start of the overhaul cycle and a lower one at its end. **Service-Day Equivalent** is the charging
unit of
[wear-road-availability-research](wear-road-availability-research.md#the-engines-denominator-and-the-two-percentages):
one day off the road costs one of the service days the vehicle would have worked. The **Duty** is that report's stated
service days a year (W): 320 for buses and coaches, 300 for lorries and steam wagons, 250 for vans. **Defect-Ramp** is
the user-accepted policy shape of [wear-tram-bio-gradients](wear-tram-bio-gradients.md#method-the-defect-ramp): the
budget splits into scheduled downtime `D_c` and unscheduled repairs `D_w`; across the cycle `D_w` ramps as `D_w(u) =
D_w x (0.5 + u)`, u = 0 at the works exit and 1 at the next works. **Split Share** (w) is `D_w / (D_c + D_w)`, the
unscheduled fraction of a budget. **Donor Slope** is a measured availability change per year of vehicle age taken from
another fleet of the same vehicle type, applied as the within-cycle fall of a class. **Works Interval** (T) is the
overhaul cycle in years. **Overhaul Rung** is an `overhaul_km` value of a section (in game kilometres; one game
kilometre is 76.0917 historical kilometres, [balance-synthesis](../balance-synthesis.md)). **Estimation Rung** is the
rung of the estimation protocol in
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md#estimation-protocol-used-when-no-measured-split-exists):
1 measured for the class, 2 transferred from a neighbouring class with a stated reason, 3 composed from named
components, 5 an analogical prior. **Unrounded Endpoints** are the pair values before integer rounding; the **Pair
Mean** is the mean of the rounded pair and is stated against L for every class below.## 1. Scope

The population is the 703 sections of `New/bus` in
[availability-flatness-sections](availability-flatness-sections.csv), 41 classes. This pass proposes pairs for 29
classes (60 target rows) and leaves 12 classes flat with the reasons recorded in section 2.
`availability_decay_start_km` is 0 for every proposed pair: no source read for the road area measures a flat period
before the fall, so the decay starts at the works exit (the engine mapping in
[wear-availability-curves](wear-availability-curves.md)). Every target row is graded `ESTIMATE`, because no source
measures a within-cycle fall for any road class.

## 2. The class table

Every row is `ESTIMATE`. Confidence is `low` for the two donor classes and the London-type diesel bus and `very low`
elsewhere. The last column gives the split donor and the Estimation Rung. `W` is service days a year; `D_c` and `D_w`
are days a year; "unrounded" gives the start and minimum before rounding.

| Class | n | L | W | D_c | D_w | Unrounded | Pair | Mean vs L | Split donor (Estimation Rung) |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| `road.london-bus` | 28 | 89 | 320 | 21.30 | 16.90 | 91.49 / 87.28 | 91/87 | 89 vs 89 | own budget, named components (3) |
| `road.brs-lorry` | 19 | 87 | 300 | 27.95 | 18.25 | 89.00 / 84.43 | 89/84 | 86.5 vs 87 | own budget; repair component transferred from the pre-1945 measurement (2) |
| `road.rigid-pre45` | 28 | 94 | 300 | 0.00 | 18.25 | 97.05 / 91.64 | 97/92 | 94.5 vs 94 | own budget, repair component only (3) |
| `interp:Early petrol double-deck bus` | 34 | 87 | 320 | 41.84 | 5.98 | 87.71 / 86.30 | 88/86 | 87 vs 87 | Morgan 1930 single-deck split (2) |
| `interp:Early petrol single-deck bus` | 62 | 88 | 320 | 38.18 | 5.45 | 88.66 / 87.34 | 89/87 | 88 vs 88 | Morgan 1930 single-deck split (2) |
| `interp:Provincial diesel double-deck bus` | 18 | 88 | 320 | 24.33 | 19.31 | 90.40 / 85.72 | 90/86 | 88 vs 88 | London-type diesel bus share 0.442 (2) |
| `interp:Provincial diesel single-deck bus` | 67 | 89 | 320 | 22.05 | 17.50 | 91.22 / 86.89 | 91/87 | 89 vs 89 | London-type diesel bus share 0.442 (2) |
| `interp:Coach` | 25 | 90 | 320 | 19.83 | 15.73 | 92.04 / 88.05 | 92/88 | 90 vs 90 | London-type diesel bus share 0.442; the road report records coaches share the bus workshop practice (2) |
| `interp:Modern double-deck bus` | 13 | 92 | 320 | — | — | 95.43 / 88.57 | 95/89 | 92 vs 92 | AC Transit donor slope (2) |
| `interp:Modern single-deck bus` | 48 | 93 | 320 | — | — | 96.43 / 89.57 | 96/90 | 93 vs 93 | AC Transit donor slope (2) |
| `interp:Rigid lorry, 1961-2026` | 34 | 91 | 300 | 17.95 | 11.72 | 92.65 / 89.41 | 93/89 | 91 vs 91 | BRS composed share 0.395 (2) |
| `interp:Articulated lorry` | 10 | 90 | 300 | 20.17 | 13.17 | 91.81 / 88.26 | 92/88 | 90 vs 90 | BRS composed share 0.395 (2) |
| `interp:Van` | 34 | 92 | 250 | 13.15 | 8.59 | 93.48 / 90.57 | 93/91 | 92 vs 92 | BRS composed share 0.395 (2) |
| `interp:Motor trailer` | 65 | 94 | 300 | 11.58 | 7.56 | 95.13 / 92.90 | 95/93 | 94 vs 94 | BRS composed share 0.395 (2) |
| `steam-road.road-locomotive-and-traction-engine` (`HeavyRoadLocomotive`) | 1 | 95 | 300 | 13.49 | 2.30 | 95.35 / 94.66 | 96/94 | 95 vs 95 | steam tram share 0.146 (2) |
| `steam-road.road-locomotive-and-traction-engine` (`LightRoadLocomotive`) | 1 | 88 | 300 | 34.96 | 5.95 | 88.77 / 87.24 | 89/87 | 88 vs 88 | steam tram share 0.146 (2) |
| The 14 steam road wagon classes at L = 88 | 103 | 88 | 300 | 34.96 | 5.95 | 88.77 / 87.24 | 89/87 | 88 vs 88 | steam tram share 0.146 (2) |

The 14 steam road wagon classes are `steam-road.foden-compound-overtype-steam-wagon`,
`steam-road.leyland-class-b-steam-wagon`, `steam-road.leyland-class-f-steam-wagon`,
`steam-road.leyland-class-f2-steam-wagon`, `steam-road.leyland-class-h-steam-wagon`,
`steam-road.sentinel-dg4-steam-wagon-solid-and-pneumatic-tyres`,
`steam-road.sentinel-dg6-steam-wagon-solid-and-pneumatic-tyres`, `steam-road.sentinel-s4-steam-wagon`,
`steam-road.sentinel-s6-steam-wagon`, `steam-road.sentinel-standard-steam-wagon-std-class`,
`steam-road.super-sentinel-steam-wagon-solid-and-pneumatic-tyres`, `steam-road.thornycroft-steam-van`,
`steam-road.thornycroft-steam-wagon-3-ton-overtype`, `steam-road.yorkshire-wh-steam-wagon`. Each class row of the
target file names every member of its class in `class_scope`, because the expansion tool the applying pass uses
(`ai/temp/expand_availability_targets.py`) narrows a class to the member names quoted in `class_scope`.

### Classes left UNAVAILABLE (12)

**Superseded 2026-12-01.** All twelve took a pair in the residual pass; the trolleybus was split by
era, the horses and human classes took the defect-ramp on their applied level, and the horse-drawn
vehicles took the wooden-wagon split. The values, donors and arithmetic are in
[wear-residual-gradients](wear-residual-gradients.md). The table below is the record of why this
pass stopped where it did.

| Class | n | L now | Why no pair is proposed | Route |
|---|---:|---:|---|---|
| `interp:Trolleybus` | 64 | 90 | The class is 64 of 64 electric road vehicles: the whole traction type, so a class value would be a type value ([evidence-standards](../evidence-standards.md), class rule). No within-cycle measurement exists and the diesel bus donor is a different traction type. | A London Transport or municipal trolleybus works return of vehicles available by position in the overhaul cycle |
| `bio.heavy` | 7 | 96 | Draught horses. The animal classes were closed by [wear-tram-bio-gradients](wear-tram-bio-gradients.md) and are not reopened here. | Cross-reference [wear-bio-availability-research](wear-bio-availability-research.md) |
| `bio.stage-coach` | 4 | 96 | Stage-coach horse teams; closed by the same report. | Same cross-reference |
| `interp:Pack horse`, `interp:Pony`, `interp:Bicycle`, `interp:Livestock drover`, `interp:Post boy` | 10 | 95-96 | Pack animals and human-powered classes; closed by the same report. | Same cross-reference |
| `bio.omnibus` | 5 | 80 | Horse-drawn omnibus bodies. The only figure (Gordon 1893, 20 per cent of a London omnibus fleet daily at rest or under repair) mixes spare vehicles with unfit ones and gives no scheduled/unscheduled split ([wear-bio-availability-research](wear-bio-availability-research.md)). | A carrier's return of omnibuses off the road by cause |
| `interp:Horse-drawn cart`, `interp:Horse-drawn passenger vehicle`, `interp:Horse-drawn vehicle (stage coach, hackney cab, wagon, narrowboat)` | 23 | 90 | Horse-drawn vehicle bodies have no time budget anywhere in the record: no duty row, no component split, and no donor short of a cross-technology transfer. | A carrier's stable and cart return, or railway cartage ledgers (the route the road research report names) |

## 3. The evidence

### 3.1 UK time budgets in the record

Three road budgets measure days off the road. Their components, conversions and sources are in
[wear-road-availability-research](wear-road-availability-research.md) and in the register rows of
[wear-road-gradient-rows](wear-road-gradient-rows.csv).

- **London-type diesel bus, early 1977**: 300 of 6,500 buses unavailable for mechanical reasons (4.62 per cent; x 365
  = 16.9 days a year, unscheduled), plus the assumed Aldenham overhaul 2.5 days a year (10 days at the four-year
  cycle) and assumed daily preparation 18.8 days a year (30 minutes of each 8.5-hour service day). The three
  components total 38.2 service-day equivalents and give a field value of 89.3, applied as 89. This is the only road
  budget with named components.
- **British Road Services, 1956**: an agreed allowance of 7.5 per cent of vehicles off the road at any one time (27.4
  days a year, all causes), plus assumed preparation 18.8. The pre-1939 measurement of repair (about 5 per cent off
  the road for repair = 18.25 days a year, Mr Pargiter, Hansard 9 February 1956) supplies the unscheduled component
  the allowance does not split.
- **Morgan 1930, a 500-vehicle single-deck PSV fleet**: five one-day dock overhauls at 10,000-mile intervals, two
  one-day painting visits and one day of minor repairs a vehicle-year = 8 days off the road; cross-check 2 per cent of
  the fleet off the road at a weekday date x 365 = 7.3 days a year. The measure is days off the road a vehicle-year;
  the age span of the fleet is not stated, so the anchor is the fleet's operating period (1930), not a life stage.
  Grade MEASURED for the counts; the split (scheduled 7, unscheduled 1) is the nearest measured split for the pre-war
  petrol stage-carriage classes.

### 3.2 The one road age curve: AC Transit (the donor)

Only one same-fleet, same-measure age pair exists in the record. Points fitted are the two diesel cohorts; the
fuel-cell and cross-fleet points are not fitted because they are different traction or different operators.

| Age (years) | Fleet and cohort | Measure | Value | Anchor |
|---:|---|---|---:|---|
| 1 | AC Transit Gillig diesel MY2013 (10 buses), evaluation 11/2013-12/2014 | fleet availability over the evaluation period | 88% | new |
| 4 | AC Transit Van Hool diesel MY2009 (4 buses), same evaluation | fleet availability over the evaluation period | 82% | early mid-life |

Fit: `A(age) = 90 - 2 x age` on the direct reading, or `89 - 1.7 x age` on the service-day reading, i.e. a slope of
(89 - 77) / 7 = 1.714 points a year; the seven-year span is the drivetrain rebuild cycle CARB/FTA record for transit
buses. Confidence `low`: two points, one fleet, and cross-fleet points scatter around the line by up to five points
([wear-road-bio-curves-rows](wear-road-bio-curves-rows.csv) records the full evidence and the scattered points). The
donor is applied only to the modern diesel bus classes, the only classes matching its type, traction and generation.

### 3.3 The steam split

The steam tram class budget ([wear-rail-traction-availability-research](wear-rail-traction-availability-research.md)
sections 4.4 and 5.2) is the only budget in the record with a steam boiler regime: 1,319.7 downtime hours a year =
preparation and washouts 1,092.0 + waiting 35.7 (charged on scheduled work) + unscheduled repairs 192.0. Its
unscheduled share, 192 / 1,319.7 = 0.146, is transferred to the steam road classes across waytypes but within the
traction type and the boiler washout regime. The lorry share would instead give 90/86 for the 88-level classes.

### 3.4 Recorded and not used

The UK age series that exists (DVSA vehicle initial test fail rate by age, PSV/HGV/trailer, and the 1982-84 PSV
testing statistics) measures condition at a scheduled test date; no stated conversion turns a test fail rate into the
share of active service time fit for revenue traffic, so no value uses it. Lost-mileage series (London Transport 1964:
7 per cent of scheduled Central bus mileage; NBC 1970s) measure scheduled mileage not operated, including traffic and
crew causes. The 1949 trolleybus article is direction only. The modern van downtime figures (FTA, Lex Autolease) read
during this pass's research were not captured with their pages and are recorded as leads. All are in
[wear-road-gradient-rows](wear-road-gradient-rows.csv) with the reasons.

## 4. Method and arithmetic

### 4.1 Donor slope centred on the class level (the two modern bus classes)

The donor-centring method used for the D1 shunting-locomotive class in
[availability-gradient-traction-targets](availability-gradient-traction-targets.csv): `starting = L + |slope| x T /
2`, `minimum = L - |slope| x T / 2`. Modern double-deck bus: L = 92, T = 4.0 years (the modal overhaul rung 2,891 game
km x 76.0917 = 220,000 km at the 55,000 km a year bus duty of
[mean-annual-distance](../vehicle-cost/mean-annual-distance.md)); starting = 92 + 1.714 x 4.0 / 2 = 95.43 and minimum
= 92 - 3.43 = 88.57, rounded 95/89. The direct reading of the donor curve (2.0 points a year) would give 96/88 and
sets the row's band. The per-object formula is the same with T = `overhaul_km` x 76.0917 / 55,000; the row value is at
the modal rung, so the seven `interp:Modern single-deck bus` members on the 5,257 rung (T = 7.3 years) would take
99/87.

### 4.2 The Defect-Ramp (the other 27 classes)

```
starting = 100 x W / (W + D_c + 0.5 x D_w)
minimum  = 100 x W / (W + D_c + 1.5 x D_w)
```

The pair mean equals L within rounding, which is why the pair is centred on the applied level and changes no level.
Where the class budget names its components (section 3.1), the split follows the components. Where no component budget
exists, the downtime is reconstructed at the applied level, `D = W x (100 - L) / L`, and split at the nearest budgeted
class's Split Share: 0.125 (Morgan 1930) for the pre-war petrol buses, 0.442 (London-type diesel bus) for the
provincial diesel buses and the coach, 0.395 (the BRS composition) for the goods classes and the trailer, 0.146 (the
steam tram) for the steam road classes. The reconstruction is scale-free in W: D is proportional to W, so W cancels in
the pair and the duty assumption does not move these rows.

Worked examples. **Provincial diesel double-deck bus**: D = 320 x 12 / 88 = 43.64; D_w = 0.442 x 43.64 = 19.31, D_c =
24.33; starting = 32,000 / (320 + 24.33 + 9.65) = 90.40, minimum = 32,000 / (320 + 24.33 + 28.96) = 85.72, rounded
90/86 (mean 88 = L). **Motor trailer**: D = 300 x 6 / 94 = 19.15; D_w = 7.56, D_c = 11.58; starting = 30,000 / 315.37
= 95.13, minimum = 30,000 / 322.93 = 92.90, rounded 95/93 (mean 94 = L). **Steam road wagon**: D = 300 x 12 / 88 =
40.91; D_w = 5.95, D_c = 34.96; starting = 88.77, minimum = 87.24, rounded 89/87 (mean 88 = L). **BRS lorry** (a named
budget with a transferred component): D_w = 18.25 (the pre-1939 repair days), D_c = 27.4 - 18.25 + 18.8 = 27.95;
starting = 30,000 / 337.08 = 89.00, minimum = 30,000 / 355.33 = 84.43, rounded 89/84. The BRS pair mean is 86.5
against the applied 87 because the budget's own level is 86.7; the drift is recorded in the row comment.

### 4.3 Rounding and bands

Each endpoint rounds to the nearest integer. Where the Unrounded Endpoints fall less than one point apart and would
round to the same integer, the pair rounds outward (the start up, the minimum down) so the fall stays visible: the
`HeavyRoadLocomotive` subgroup (95.35 / 94.66) rounds to 96/94. Every comment records the rounded Pair Mean against L
where they differ by half a point or more. `value_low` for the Defect-Ramp rows is the value less three points, the
sibling convention of [availability-gradient-water-targets](availability-gradient-water-targets.csv) and the size the
unmeasured components move a level (the preparation range in
[wear-road-availability-research](wear-road-availability-research.md#recommended-values) moves the bus level across
87-94). The donor rows carry the band between the two readings of the donor curve instead.

## 5. Conflicts for the parent

- **The trolleybus level.** The flatness pass applied 90 to `interp:Trolleybus`, the whole electric road traction
  type, while [wear-road-availability-research](wear-road-availability-research.md) records that the type carries no
  class value. This pass proposes no trolleybus pair and does not revisit the level.
- **A class with two levels.** `steam-road.road-locomotive-and-traction-engine` carries 95 on `HeavyRoadLocomotive`
  and 88 on `LightRoadLocomotive`; the two rows per subgroup are a workaround, and the class definition needs
  splitting or one level choosing.
- **Members in the wrong class.** Postal and mail goods vehicles sit in `interp:Modern single-deck bus` (`DAFLFPost`,
  `LeylandDAF200Post`, `FordTransitConnectPost`, the `*ArticMail` and `*Post` members, some on the 5,257 rung), two
  `caetano-levante` coaches sit there too, and one member of `interp:Early petrol single-deck bus` has
  `engine_type=steam`. The pairs follow the registered classes; the misassignments should be fixed first.
- **Mixed Overhaul Rungs within classes.** Pairs are stated at the modal rung (section 4.1 gives the per-object
  formula); for the Defect-Ramp rows the pair does not depend on the rung.
- **No trailer duty row.** `interp:Motor trailer` has no mean-annual-distance row; W = 300 is the goods duty of the
  road report, and the Defect-Ramp rows are scale-free in W (section 4.2).
- **The expansion tool had a name-matching bug.** `ai/temp/expand_availability_targets.py` matched member names in
  `class_scope` with `\b` word boundaries, which can never match a name ending in `)` or `-`;
  `MercedesCitaroG(Front)`, `MercedesCitaroG(Rear)`, `WrightStreetcar(Front)`, `WrightStreetcar(Rear)` and
  `Leyland_National_11(LC)` were silently dropped from expansion. The matcher now uses `(?<!\w)` and `(?!\w)`
  lookarounds (fix recorded here because the tool is shared pipeline scratch). A dry run expands the 60 class rows to
  1,180 object rows, 590 sections x 2 fields, every class key matching `availability-differentiated-targets.csv`; the
  `currently at 95` and `currently at 88` phrases in `class_scope` separate the two subgroups of the mixed-level
  class.
- **`approved_by` is empty in every target row** by the user's direction of 2026-12-01 to write the proposal now
  without an approver recorded. The strict write gate (`dat_pass.py --require-evidence`) refuses `ESTIMATE` rows
  without approval, so the rows cannot be applied until the user records approval in `approved_by`.

## 6. Open questions

1. **Does the engine charge the works overhaul separately for road vehicles?** The applied points charge all downtime,
including the Aldenham overhaul, to the availability field ("nothing is netted"). If road objects gain an overhaul
duration field (as ships charge the special survey through `overhaul_month_tenths` in
[wear-ship-gradients](wear-ship-gradients.md)), the overhaul term would be charged twice and every pair mean would
need restating on the netted basis. 2. **Is daily preparation in the field?** The 30-minute assumption is the only
unsourced component of the London-type diesel bus budget (the road report's open question 2). 3. **Which duty each
class works.** The W values are the road report's stated assumptions (its open question 3). The reconstructed rows are
scale-free in W; the three named budgets and the donor rows are not. 4. **Is the 7.5 per cent BRS allowance a
measurement?** It was agreed, not counted; the BRS pair inherits the doubt and additionally transfers a pre-war
recollection for its split.

## 7. The three weakest rows

1. **`road.brs-lorry` 89/84.** The total downtime is a negotiated allowance the Minister himself doubted, the split
transfers a pre-war recollection into it, and the pair mean (86.5) drifts half a point below the applied level because
the budget level is 86.7. 2. **`steam-road.road-locomotive-and-traction-engine` (`HeavyRoadLocomotive`) 96/94.** The
level 95 descends from a type interpolation shared with 88, the split share is transferred from tramway steam plants
across waytypes, and the unrounded fall (0.69 points) is smaller than the rounding that presents it. 3.
**`interp:Motor trailer` 95/93.** No duty row, no component budget in any source read, and a split share transferred
from powered goods vehicles to unpowered trailers; the level itself is the top of an interpolated road band.

## Sources

- Hansard, HC Deb 28 February 1977, vol 927 c136 (Mr John Cartwright).
  https://api.parliament.uk/historic-hansard/commons/1977/feb/28/london-transport-bill-by-order
- Hansard, HC Deb 16 April 1956, vol 551 cc695-716 (Transport (Disposal of Road Haulage Property) Bill, Clause 1).
  https://api.parliament.uk/historic-hansard/commons/1956/apr/16/clause-1-disposal-of-property-to
- Hansard, HC Deb 9 February 1956, vol 548 c1817 (Mr G. A. Pargiter).
  https://api.parliament.uk/historic-hansard/commons/1956/feb/09/transport-disposal-of-road-haulage
- Commercial Motor, 7 January 1930, p.63, "Maintaining public-service vehicles" (W. Lewis Morgan).
  https://archive.commercialmotor.com/article/7th-january-1930/63/maintaining-1-3-ublic-service-vehicles
- CARB (2020), Appendix G p.16, quoting NREL, *ZEBA Fuel Cell Bus Demonstration Results: Fourth Report* (July 2015).
  https://ww2.arb.ca.gov/sites/default/files/2020-06/Appendix%20G%20Literature%20Review%20on%20Transit%20Bus%20Maintenance%20Cost.pdf
- DVSA, *Commercial vehicle testing data for Great Britain* (DVSA/COM/05 fail rate by age), read this pass and not
  used. https://www.gov.uk/government/statistical-data-sets/commercial-vehicle-testing-data-for-great-britain
- Commercial Motor, 4 February 1949, "Fair to the trolleybus", read on the search surface and not used.
  https://archive.commercialmotor.com/article/4th-february-1949/14/fair-to-the-trolleybusspecial
- Knowledge-base sources: [wear-road-availability-research](wear-road-availability-research.md),
  [wear-road-bio-curves-research](wear-road-bio-curves-research.md) and its register
  [wear-road-bio-curves-rows](wear-road-bio-curves-rows.csv),
  [wear-rail-traction-availability-research](wear-rail-traction-availability-research.md),
  [wear-tram-bio-gradients](wear-tram-bio-gradients.md),
  [availability-gradient-traction-targets](availability-gradient-traction-targets.csv),
  [availability-gradient-water-targets](availability-gradient-water-targets.csv),
  [wear-availability-interpolations](wear-availability-interpolations.csv),
  [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md),
  [mean-annual-distance](../vehicle-cost/mean-annual-distance.md).

## Validator

`py -3 New/ai/validate_evidence.py New/ai/cost-balancing/availability-gradient-road-targets.csv --proposal` returns
`rows=60 errors=0 warnings=60`, exit 0. All 60 warnings are "ESTIMATE requires approved_by", expected because
`approved_by` is deliberately empty (section 5, last item); the `--proposal` mode reports that condition as a warning.

**Theory-of-mind audit.** Performed. It found and corrected three faults: "the class table" was used before the report
said which table it was; the rung label in the class table was undefined until the Terms section named the Estimation
Rung; and the BRS split description in the target rows said "named components" although its unscheduled component is
transferred from the pre-1945 measurement, which the target rows' `basis` now states in full.
