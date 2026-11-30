---
status: draft
verified: New ex-15 working tree, 2026-11-30; the ten area reports and the class table read
  2026-11-30
---
# Availability differentiation: per-object values from the class time budgets

**Covers**: the rebuilt availability target
[availability-differentiated-targets](availability-differentiated-targets.csv), in which every
object's `starting_availability` and `minimum_availability` is derived from its class time budget
and the object's own duty, era and annual distance, and the class table, formulas and gap register
behind it. This is a **proposal for parent review**: no `.dat` file, no applied target and no
existing document is changed by this pass.

**Terms.** **Availability** is the share of active service time for which a vehicle is fit for
revenue traffic, per cent of `active service hours / (active service hours + downtime hours)`, with
the scheduled works overhaul excluded because the engine charges it separately through
`overhaul_month_tenths` ([evidence-standards](../evidence-standards.md) "Overhaul double counting").
A **class** is a group of like vehicles inside one waytype and traction type sharing the
maintenance regime, duty, era and technology that determine the field quantity
([evidence-standards](../evidence-standards.md) "What a class is"). A **class time budget** is the
report's component budget: `A` active service and `D` downtime in hours (or service days) a year,
with `W` the works overhaul component that is netted out. **Scaled components** are the budget
parts the reports construct per kilometre or per working day and that therefore move with annual
distance; **calendar-fixed components** are the parts constructed per calendar interval or per
calendar year. The **annual-distance ratio** `r` is the object's own annual distance divided by the
class reference duty — the distance at which the class budget was computed. An **interpolated
class** has no budget of its own; its value is placed between named anchor classes in
[wear-availability-interpolations](wear-availability-interpolations.csv) and shifted with them for
the netted works overhaul. A **constant** is a class value applied unchanged to its members; per
[evidence-standards](../evidence-standards.md) "Estimates are per object" it needs a reason: the
members are physically identical in the determining characteristic, or no source distinguishes
them. **UNAVAILABLE** means the research found no admissible evidence and no value is written.

## The per-object formulas

Budget classes (the classes with component budgets in the area reports or in
[availability_classes](availability_classes.py)):

```
value = 100 x A x r / (A x r + S x r + F)          [W netted out of the budget]
```

where `S` is the distance-scaled downtime and `F` the calendar-fixed downtime, and the worked
overhaul `W` is removed because `overhaul_month_tenths` carries it. At `r = 1` this reproduces the
class value `100 x A / (A + D - W)` exactly.

Interpolated classes:

```
d = (100 - Vc) / Vc;   s = phi x d;   f = (1 - phi) x d
value = 100 x r / (r x (1 + s) + f)
```

where `Vc` is the applied class value (the register point shifted by the anchor netting movement),
and `phi` is the scaled share of netted downtime taken from the anchor class's component budget
(the mean where several anchors are named). At `r = 1` this returns `Vc` exactly.

Both results are bounded by the class band (`value_low`/`value_high`). `minimum_availability`
equals `starting_availability` except for the two measured age-curve pairs, the Class 47 (76/71)
and the Class 66 (95/93), where the curve sets the minimum at the overhaul interval.
`availability_decay_start_km` stays 0 and is not written.

## Scaled and fixed components, by area

| Area | Scaled with r (S) | Calendar-fixed (F) | Netted (W) | Source |
|---|---|---|---|---|
| Steam locomotive | preparation and disposal per rostered day; retained waiting (tied to the distance-triggered works cycle) | washouts (365-day counts), shed examinations, unscheduled repairs (% of 8,760 h) | the general overhaul `O` | wear-steam-availability-research.md 3.1-3.5 |
| Rail traction | the running-hour examination ladder; retained waiting; TR preparation per working day | the annual repair count | the works visit (`Works`) | wear-rail-traction-availability-research.md 4-5 |
| Rail carriages | unscheduled repairs | examinations (monthly rungs) and waiting | the coded works visit (`works`) | wear-rail-unpowered-availability-research.md 3-5 |
| Rail wagons | none (the measured under-or-awaiting-repair share is a calendar stock fraction) | the measured repair share | none | wear-rail-unpowered-availability-research.md 4.2 |
| Ships and craft | unscheduled repairs | refits, annual survey, docking, yard waiting, stoppage | the four-yearly special survey | wear-ship-availability-research.md 4-5 |
| Aircraft | every routine component (base checks, engine removals, unscheduled, A and line) | none | the D or structural check | wear-aircraft-availability-research.md 10 |
| London Underground | preparation per service day; unscheduled repairs | the 14/28-day examinations; the annual programme lift | the heavy overhaul (`Heavy`) | wear-underground-availability-research.md 4-5 |
| Trams 1950-1989 | unscheduled repairs | the annual examination; the bogie overhaul | the body overhaul | wear-tram-1950-1989-availability-research.md |
| Road | unscheduled repair and preparation days | the overhaul allowance | none (the road budgets carry no separate works term) | wear-road-availability-research.md "Evidence by class" |
| Horse and human | none (no annual distance applies) | farriery, illness and rest days | none | wear-bio-availability-research.md |

## Annual-distance rules (K_ref and K_own)

`K_ref` is the class reference duty, taken from the area report's duty table where it states one.
`K_own` is the object's own annual distance from
[mean-annual-distance](../vehicle-cost/mean-annual-distance.md) (class-and-era table) or from the
object's duty row. Where the class is duty-homogeneous — the class rule — the two coincide and
`r = 1.00`; the row still records the object's own duty and distance.

| Area | K_ref | K_own rule |
|---|---|---|
| Steam (named and new) | the section 3.6 duty row of the class family and service era | the same duty row for the object's family and era; miles x 1.609344 |
| Rail diesel/electric locos | the section 4 duty (D1 10,000; D3 81,000; D4b 113,000; D5 150,000; EL3 176,000; EL4 274,000 km) | the class duty, except D1 where the shunting members take 10,000 and the light mixed-traffic members (Classes 15, 16, 17, 20) take 48,600 km (the measured Bond revision) |
| Multiple units | the section 4.3 duty (100,000 / 131,000 / 161,000; tube 120,000) | the class duty |
| Carriages | the class era band of mean-annual-distance.md | the era band of the object's own introduction year (35,000 / 36,000 / 55,000 / 88,000 / 120,000 / 113,000) |
| Wagons | 40,000 | 40,000 (the table has one wagon row) |
| Parcel and mail vans | 35,000 (the class opening band) | the carriage era band of the object's introduction year |
| Vans (road) | 40,000 | 25,000 for the short-duty name list (Minor, Marina, Maestro, Escort, Sherpa, J4, LD, 15-cwt), 40,000 otherwise |
| Buses/coaches | 55,000 | 55,000 |
| Lorries and steam road wagons | 120,000 (the road report duty) | 120,000 |
| Ships | 115,000 (one assumption for all eras) | 115,000 |
| Aircraft, animals, people | none stated | no annual distance applies; r held at 1.00 and the gap recorded |

## The classes added, rewired or split (177 classes)

The 144 classes of the current target keep their values, grades, methods, bands and anchors. This
pass adds or wires 19 classes, then splits the steam road wagon into 15 maker/era classes (a net
+14), so the target has 177 classes.

**Seventeen steam classes** for the 341 steam locomotive sections the current pass left at 100,
composed from the same component rules as the 21 named budgets (washout regime, preparation,
examinations, unscheduled percentage and waiting multiplier by era and family; the overhaul from
35 boiler days at the Bond Paper 520 median interval of 78,000 miles at the family duty). Duty
family and era per object are assigned from the object's own name, waytype, `speed` and `weight`
against the named classes of the report's class table; before 1870 the speed anchors do not
separate duty, so the name sets the family and the mixed-traffic family is the fallback.

| Class (family, era) | n | A (h) | D netted (h) | W (h) | Value | Band | Method |
|---|---:|---:|---:|---:|---:|---|---|
| Express, pre-1870 | 11 | 2,700 | 2,855.9 | 232.6 | 49 | 36-61 | extrapolated |
| Express, 1870-1922 | 33 | 2,700 | 2,855.9 | 232.6 | 49 | 36-61 | derived |
| Express, 1923-1947 | 16 | 2,700 | 1,771.7 | 358.6 | 60 | 52-71 | derived |
| Express, 1948-1968 | 2 | 2,700 | 1,427.3 | 436.2 | 65 | 57-76 | derived |
| Mixed-traffic, pre-1870 | 57 | 2,400 | 2,686.4 | 164.8 | 47 | 36-60 | extrapolated |
| Mixed-traffic, 1870-1922 | 85 | 2,400 | 2,686.4 | 164.8 | 47 | 36-60 | derived |
| Mixed-traffic, 1923-1947 | 13 | 2,400 | 1,836.6 | 203.5 | 57 | 45-68 | derived |
| Mixed-traffic, 1948-1968 | 3 | 2,400 | 1,301.3 | 184.2 | 65 | 55-73 | derived |
| Heavy freight, pre-1870 | 12 | 3,000 | 2,589.4 | 126.0 | 54 | 43-67 | extrapolated |
| Heavy freight, 1870-1922 | 28 | 3,000 | 2,589.4 | 126.0 | 54 | 43-67 | derived |
| Heavy freight, 1923-1947 | 15 | 3,000 | 1,766.9 | 145.4 | 63 | 51-72 | derived |
| Shunting and tank, pre-1870 | 9 | 3,000 | 1,914.7 | 63.0 | 61 | 46-69 | extrapolated |
| Shunting and tank, 1870-1922 | 36 | 3,000 | 1,914.7 | 63.0 | 61 | 46-69 | derived |
| Shunting and tank, 1923-1947 | 15 | 3,000 | 1,525.8 | 63.0 | 66 | 56-75 | derived |
| Shunting and tank, 1948-1968 | 4 | 3,000 | 1,235.7 | 63.0 | 71 | 56-75 | derived |
| Industrial and narrow gauge, pre-1870 | 1 | 2,000 | 1,698.5 | 84.8 | 54 | 44-65 | extrapolated |
| Industrial and narrow gauge, 1870-1922 | 1 | 2,000 | 1,698.5 | 84.8 | 54 | 44-65 | derived |

`D netted` excludes the works overhaul `W`, which the engine charges through
`overhaul_month_tenths`. The band is the union of the shifted bands of the named classes of the
same family and era (for shunting 1948-1968, which has no named class, the 1923-1947 shunting
band). All 17 are `ESTIMATE`, confidence `very low`; the pre-1870 rows are `extrapolated` below
the 1870 component evidence, with the monotonic trend rule making the 1870-1922 family value an
upper bound.

**Grouping main-line carriage** (86 sections: LMS, LNER and SR main-line blocks introduced
1923-1947, not in `gwr-*` files, not suburban or catering). The unpowered report records this
class as `UNAVAILABLE` and its route is a works standing count for Derby, Doncaster or Eastleigh;
the interpolation direction of 2026-11-30 places it at the Grouping suburban register point 94,
0.5 below the Swindon-measured GWR class 94.5, and the applied value 96 carries the gwr-main
netting shift +2. `interpolated`, low confidence.

**EL2 Underground electric locomotive** (6 sections: the 1890 and 1900 tube locos and the District
and Metropolitan electric locos): the interp register already carried this class at 88; the
current pass left the objects at 100 because the classifier skips `london-underground` electric
locomotive files. The 1890 stock trailer car joins `U1-U5 pre-1959 tube stock` (88), which is its
own class in the unpowered report's taxonomy.

**traction.EL1** gains the dual-powered `BR-Class73` and `BR-Class74` (`engine_type=electric,
diesel`, which the kind classifier cannot split). The EL1 class scope names Class 73; Class 74 is
its pooled electro-diesel sister and inherits the class under the 2026-11-30 inheritance
direction. `BR-Class73` keeps the value the current target already carries.

**Steam road wagon, split into 15 maker/era classes** (105 sections). The road report refuses a
single class value because the sections are 99% of the steam road traction type. The user directed
on 2026-11-30 to split them by maker/era and differentiate by power. The 15 classes are the
steam-wagon classes in `range-road-classes.csv` (Sentinel DG4, DG6, S4, S6, standard and
Super-Sentinel; Foden; Leyland B, F, F2 and H; Thornycroft van and wagon; Yorkshire WH; and the
road locomotive). Each class is 1.9-11.3% of the 106 steam road sections, below half. The 88%
interpolation anchor is moved by the square root of the object power over the class anchor power,
clamped 0.85-1.15 and to 80-95%: 104 sections take 88 and one takes 95. All members share the steam
wagon boiler, coal and water regime. `[USER-DIRECTION:2026-11-30]`

## The 687 sections the current pass left at 100

| Category | n | Outcome |
|---|---:|---|
| Steam locomotive sections outside the 21 named classes | 341 | filled from the 17 new steam classes |
| Grouping main-line carriage blocks (non-GWR) | 86 | filled from the new Grouping class |
| London Underground electric locomotive sections (including the 1890 stock trailer) | 7 | filled from EL2 and U1-U5 |
| BR-Class74 (the dual-powered Class 73 sister) | 1 | filled from EL1 |
| Maglev sections | 22 | `UNAVAILABLE` (register below) |
| NER Tyne petrol-electric railcar | 1 | `UNAVAILABLE` (register below) |
| Sheffield Roberts tram | 1 | `UNAVAILABLE` (register below) |
| Cargo holds (`boats/holds/`) | 129 | excluded from scope |
| Locomotive tenders | 93 | excluded from scope |
| Horse-tram trailer sections | 6 | excluded from scope |

**435 of the 687 are filled.** The excluded 228 are unpowered parts with no maintenance regime of
their own: a tender is maintained with its locomotive, a cargo hold with its ship, and the six
horse-tram trailers with their horse (the bio class `bio.tram` covers the animal). The engine
still reads the field on every vehicle; these objects keep the engine default and no row is
written for them, per the brief's scope rule.

## Differentiation results

3,414 objects and 6,828 rows carry the per-object formula with the object's own duty, era and
annual distance in the basis. 219 objects have `r != 1.00`; 30 of them take a value different
from the class anchor value (the 29 below plus one steam road wagon at 95, whose duty ratio is 1
but whose power moves it within its class band):

- **24 parcel and mail van sections** introduced 1923 or later rise from 93 to 94 (the class band
  top): their carriage-era duty (55,000-120,000 km) against the class reference 35,000 km.
- **4 D1 Type 1 diesel sections** (Classes 15, 16, 17, 20) rise from 83 to 90 (the class band
  top): light mixed-traffic duty at 48,600 km against the shunting reference 10,000 km.
- **1 Mk 3a catering section** (`BR-Mk3a-TRFB-pullman`, introduced 1975) rises from 96 to 97: its
  1975-1999 carriage duty (120,000 km) against the Mk 1/2 reference 88,000 km.
- **1 steam road wagon** (the high-power maker class) rises from 88 to 95: the 88% interpolation
  anchor moved by the square root of its power over the class anchor, clamped at the 95% band top.

The remaining 190 objects with `r != 1.00` move inside the integer rounding (for example the
1890-1899 Victorian carriage blocks at `r = 36,000/35,000 = 1.029`, value 96.07 -> 96). Every
other object evaluates at `r = 1.00` because its class is duty-homogeneous and the class budget's
reference duty is the members' shared duty; those rows carry the constant justification — the
members share the duty row, era and maintenance regime, power and weight were checked as
differentiators and no source distinguishes the members' annual distance — with what was checked
stated per row. **Power and weight are checked and not applied in the budget classes**: the
transcribed boiler-day figures behind the steam works terms show no monotonic relation to power
(Merchant Navy 53 boiler days at 649 kW against A4 35 days at 687 kW, wear-steam-availability-
research.md 3.4), the traction examination ladders are class regime quantities, and no report
scales any retained component by weight. The one exception is the steam road wagon split, where the
88% interpolation anchor is moved by the class power ratio because the road report has no time
budget and power is the only per-object characteristic available.

## Register: UNAVAILABLE (20-column schema of wear-rows-availability.csv)

```csv
area,class,subclass,era_from,era_to,quantity,value_low,value_point,value_high,value_text,unit,grade,basis,source_title,source_ref,source_date,kb_location,rung,what_would_move_it,notes
maglev,Maglev rolling stock,22 sections (RMU9000 / RMU-Aerocab / RMU-Boxcars / RMU-Flatcars / Ultra450 / Ultra520 / Ultra520DD / Ultra-Mail),2004,2022,starting_availability and minimum_availability,,, ,UNAVAILABLE,per cent,UNAVAILABLE,No area report covers the maglev waytype and no maglev availability contract or test record was found; borrowing a diesel or electric value is barred.,—,—,2026-11-30,availability-differentiation-research.md,—,A maglev operator availability contract or a TRANSRAPID test-track availability record.,The engine default of 100 stands; the gap is recorded.
rail,NER Tyne petrol-electric railcar,ner-tyne-petrol-electric-railcar,1903,1903,starting_availability and minimum_availability,,, ,UNAVAILABLE,per cent,UNAVAILABLE,Petrol rail traction falls in no area report class; the rail-traction report covers diesel electric and steam regimes only.,—,—,2026-11-30,availability-differentiation-research.md,—,The NER works history or the maintenance record of the 1903 Tyne railcar.,The engine default of 100 stands.
tram,Sheffield Roberts,Sheffield-Roberts,1950,1960,starting_availability and minimum_availability,,, ,UNAVAILABLE,per cent,UNAVAILABLE,wear-tram-1950-1989-availability-research.md records no time budget and no fleet count for the class.,wear-tram-1950-1989-availability-research.md,Class table and "Recommended values",2026-11-30,availability-differentiation-research.md,—,A Sheffield tramways fleet return or works record.,The engine default of 100 stands; the report already records this negative.
```

The horse-tram trailers, tenders and holds are out of scope (no maintenance regime), not
`UNAVAILABLE`; they are listed in the scope table above.

## Grades, methods and confidence (6,828 rows)

| Grade | Rows | | Method | Rows | | Confidence | Rows |
|---|---:|---|---|---:|---|---|---:|
| ESTIMATE | 5,478 | | interpolated | 3,264 | | low | 5,530 |
| DERIVED | 1,348 | | derived | 3,174 | | very low | 1,192 |
| STATED | 2 | | extrapolated | 390 | | medium | 106 |

Anchors: mid-life 6,656; fleet-average 168 (the three road classes, with `anchor_years`);
new 4 (the two age-curve pairs).

## Validator result

```
py -3 New/ai/validate_evidence.py New/ai/cost-balancing/availability-differentiated-targets.csv --require-differentiation
rows=6828 errors=0 warnings=2218   (exit 0)
```

Every warning is the class-share review notice for a class over a quarter of its waytype/traction
type (13 classes: MU1 27.7%, MU2 36.5%, MU3 35.8%, MU4 26.2%, MU5 32.5%, MU6 41.3%, EL1 37.5%,
TR2 30.3%, TR4 47.2%, U1-U5 33.8%, Victorian main-line carriage 38.3%, Tank wagon 36.4%, Wooden
wagon 33.6%). **No class exceeds half of its type**; the largest is TR4 at
47.2 per cent of tram sections, which is the report's own class (electric trams and light rail
vehicles introduced 1990 or later, one modern light-rail regime). Each over-a-quarter class is a
named class of its area report with its own regime statement; the regime test is recorded in the
report named in the row's `source`.

## The three weakest rows and what would move them

1. **The 17 new steam classes, duty-family assignment.** The duty family of each unnamed steam
   object is read from its name, waytype, `speed` and `weight` against the named classes' families;
   branch-line tank engines at mixed-traffic speed take the mixed-traffic family with the
   main-line washout regime although the report evidences the tank washout rule only for the
   shunting and industrial tank classes (about 1.5 points), and the pre-1870 fallback is the
   mixed-traffic family. A duty classification from the locomotive history of each class (a
   works or shed allocation study) would replace the rule.
2. **traction.D1, the light mixed-traffic sub-regime.** The class budget is the Class 08/09
   shunting ladder at 10,000 km; the Classes 15/16/17/20 duty ratio of 4.86 saturates the formula
   at 96.1 and the class band bound gives 90. Splitting D1 into shunting and light mixed-traffic
   classes with their own ladders would give the sub-regime a budget of its own.
3. **The new steam classes, overhaul interval and boiler days.** The interval uses the Bond Paper
   520 median 78,000 miles and the works term 35 boiler days (the value the named-class figures
   imply). A measured general-repair mileage for the unnamed classes, or a Landau-style boiler
   table covering them, would replace both; the class values move 2-5 points either way.

## Conflicts and notes for the parent

- **Steam road wagon — resolved.** The road report refuses a single class value for the 105
  sections (99% of the steam road traction type). The user directed on 2026-11-30 to split them into
  the 15 maker/era classes from the range table and differentiate the 88% anchor by power. Each
  class is 1.9-11.3% of the 106 steam road sections; 104 sections take 88 and one takes 95. The
  split is recorded in the section above. `[USER-DIRECTION:2026-11-30]`
- **Count reconciliation.** The checked-out tree has 3,666 vehicle sections; the current target
  covers 2,979 of them and 687 sit at 100 (the brief's count). `BR-Class73` is in the current
  target through a rule the rebuild inherits; `BR-Class74` is the 687th.
- **Power and weight** were checked as differentiators in every class and are not applied; each
  row's basis records the check. **Duty and era** carry the differentiation through the annual
  distance; **passenger or freight** and the **maintenance regime** are already class-defining.

## Sources

The ten area reports (`wear-steam-availability-research.md`, `wear-road-availability-research.md`,
`wear-rail-traction-availability-research.md`, `wear-rail-unpowered-availability-research.md`,
`wear-ship-availability-research.md`, `wear-aircraft-availability-research.md`,
`wear-bio-availability-research.md`, `wear-modern-diesel-availability-research.md`,
`wear-tram-1950-1989-availability-research.md`, `wear-underground-availability-research.md`),
[wear-availability-synthesis](wear-availability-synthesis.md),
[availability_classes](availability_classes.py),
[range-road-classes](range-road-classes.csv) (the steam-wagon maker/era split and the .dat power),
[mean-annual-distance](../vehicle-cost/mean-annual-distance.md) (including the measured Bond
revision used for the D1 sub-duty), and [evidence-standards](../evidence-standards.md). Bond
Paper 520 (R. C. Bond, *J. Instn Loco. Engrs* 43 (1953), Table IV, via
https://www.steamindex.com/jile/jile43.htm) supplies the median 78,000-mile interval; the Landau
boiler-day figures are transcribed in research-pricing-report-36 §3.1. No new external source was
needed and no access failure occurred.

## Theory-of-mind audit

Every special term is defined at first use; each row's basis names its own class budget, the
object's duty and distance, the ratio and the arithmetic; the class table names the anchors the
interpolated values sit between; the register gives the route for each `UNAVAILABLE` class.
