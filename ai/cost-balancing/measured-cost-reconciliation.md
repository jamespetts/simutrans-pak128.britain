---
status: draft
verified: New ex-15 working tree, 2026-12-01
---
# Measured-cost reconciliation

**Covers**: every measured vehicle maintenance figure recorded in the knowledge base, mapped to
the pakset object that carries it, compared with the applied `runningcost` and `fixed_cost` of
that object, and the corrections where the comparison fails. The full audit table is
[measured-cost-reconciliation](measured-cost-reconciliation.csv) (81 rows, one per measured
figure); the proposed corrections are
[measured-cost-corrections-targets](measured-cost-corrections-targets.csv) (10 rows). Parent
brief: reconcile every class to its measured maintenance figure, as the four TRB locomotive
classes were on 2026-12-01 ([trb-measured-cost-pass](trb-measured-cost-pass-2026-12-01.md)).

Evidence rules: [evidence-standards](../evidence-standards.md); claim tags:
[claim-tags](../claim-tags.md). Registers read:
[published-maintenance](../vehicle-cost/published-maintenance.md) (the 53-figure core register),
[base-maintenance](../vehicle-cost/base-maintenance.md),
[source-composition](../vehicle-cost/source-composition.md),
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md),
[mean-annual-distance](../vehicle-cost/mean-annual-distance.md),
[vehicle-cost-model](../vehicle-cost-model.md), and research reports 46, 49, 51 and 15. The core
register is [published-maintenance](../vehicle-cost/published-maintenance.md): 63 table rows in
file order (the brief's count of 53 figures excludes the non-cost rows); the audit table's row
citations count those 63 rows in file order, section by section.

## Terms

- **Applied pair**: the two maintenance fields of one `Obj=vehicle` section, `runningcost`
  (per-kilometre cost at the start of the overhaul cycle) and `fixed_cost` (monthly standing
  cost), as they stand in the `.dat` file on 2026-12-01.
- **Overhaul provision**: the applied overhaul fields (`initial_overhaul_cost`,
  `max_overhaul_cost`, `max_distance_between_overhauls`) amortised to one year:
  `mean event / (interval_km / duty_km)`, with the mean event `(initial + max) / 2`, the
  convention of [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md).
- **Applied annual**: the real cost the applied charges cover at the class duty, in 1900 pounds
  per vehicle-year: `fixed_cost / 84.105 + runningcost x duty_km / 19,201`, plus the amortised
  overhaul provision where the measured figure includes works overhauls and the pair carries
  them separately.
- **Money basis**: the comparison of applied annual with converted measured annual as defined in
  this section. It is the convention this pass uses for every verdict and every correction.
- **Converted measured annual**: the measured figure brought to 1900 pounds per vehicle-year by
  the `general` index of `New/config/prices.tab` at the figure's year (and, for dollar figures,
  the exchange basis of [research-pricing-report-46](research-pricing-report-46.md): US$1.745 to
  the pound), less the renewals provision where the source states renewals are inside the figure
  and the engine charges renewal through `cost`.
- **Anchor basis**: the alternative convention of the 2026-12-01 pass, in which the raw fields
  are summed as `runningcost x duty_km + fixed_cost x 12` and the measured figure is converted at
  a per-source scale set by the best-reconciled class of that source (37.348 raw per US dollar
  for TRB Special Report 180, anchored on the Class 47).
- **Era placement**: the calendar level at which an applied value sits. The 2026-11-29 cost pass
  set each vehicle row at its own introduction-year rung of the class cost ladder; a measured
  figure is dated at the year it was observed. The two dates differ for most measured classes.

## Method

Each measured figure was mapped to a `.dat` section, its scope read from
[source-composition](../vehicle-cost/source-composition.md) and
[published-maintenance](../vehicle-cost/published-maintenance.md), and compared as
`applied annual / converted measured annual`. The measure is the figure as its source states it.
Where a figure covers a company or a whole fleet rather than a class, the row is marked
`no pakset object`; where the measure is a component, a share, a rate or a figure whose content
the source does not define, the row is marked `not comparable` with the reason.

### The conversion constants, and why they are per field

The 2026-11-29 pass wrote the values through `recompute_families.py`, which converts the
workbook's 1900-pound figures to `.dat` units at two different rates:

| Field | `.dat` value | Engine charge | Real value of one `.dat` unit |
|---|---|---|---|
| `fixed_cost` | `GBP-year x 84.105` | `x 0.0025` SC per game month (tile scale 0.125 and month factor 2) | GBP 0.011889 a year (capital timescale) |
| `runningcost` | `GBP/km x 19,201` | `x 0.01` SC per km (no tile scale, no month factor) | GBP 0.00005208 a km (revenue timescale) |
| `initial_overhaul_cost`, `max_overhaul_cost` | `GBP x 2,018.2` | one-off, booked as vehicle maintenance | GBP 0.0004955 per event |

These rates follow the engine paths recorded in
[vehicle-cost-model](../vehicle-cost-model.md) and are the conversions the applied values were
built with, so inverting them is the only way to compare like with like.

### The gap in the raw-sum formula

The brief's comparison `runningcost x duty_km + fixed_cost x 12` sums `.dat` units across the two
rates above. In that sum one pound of distance-driven maintenance counts 19,201 raw while one
pound of standing maintenance counts 1,009 raw (84.105 x 12): the raw sum weights the distance
term 19.2 times the standing term. It is not a money total, so it is meaningful only within one
source at one scale, which is how the 2026-12-01 pass used it. Two consequences, both visible in
the audit table:

1. On the anchor basis the four corrected TRB classes match (ratios 0.99-1.02) while on the money
   basis they sit at 0.19-0.63 of their measured figures and are mutually inconsistent again
   (a 3.2x spread), because their fixed/distance mixes differ.
2. The same measured figure gives opposite corrections: for the Class 86 the anchor-basis solve
   gives `runningcost` 7 and the money-basis solve 76, purely from the rate weighting.
This pass therefore reports the money basis as the verdict and records the anchor basis beside it.
Which basis governs is the parent's and the user's decision; it is the first open question below.

## Results

81 measured figures audited: **6 match, 16 mismatch, 50 not comparable, 9 no pakset object**.
Ten correction rows are proposed (five locomotive classes x `runningcost` and `max_running_cost`),
all `status: proposed` with `approved_by` empty.

Matching rows (money basis, at the scope identity of the source):

| Figure | Object | Ratio | Identity used |
|---|---|---|---|
| Hill 1892 nineteen-company locomotive average (2.51d a train-mile) | gnr-766-class | 0.98 | pair + provision = measured less the 25% renewals |
| Hill 1892 nineteen-company carriage average (£33 6s) | GNR-6Wheel-Third | 0.96 | pair + provision = measured less the 35% renewals |
| 1948 26-seat bus (2.5d a mile) | RF | 0.98 | pair + provision = measured as stated (tyres excluded) |
| RDG 2013 diesel multiple unit (£0.80 a vehicle-mile) | BR-170Front | 1.00 | pair + provision = measured; the row was built from this figure |
| London horse keep 1876-97 (£45 a horse-year) | pack-horses (pair) | 0.95 | standing cost as measured |
| Carriage level 1950 (£121 a carriage-year, report 51) | BR-Mk1-TSO | 0.97 | pair + provision = measured less the 35% renewals |

These closes show that the applied values, the conversion constants and the scope identities are
mutually consistent wherever the workbook wrote a measured figure: the reconciliation method
reads 1.0 on faithful rows.

## Mismatches

Largest mismatches by ratio (money basis):

| Figure | Object | Ratio | Direction | Cause |
|---|---|---|---|---|
| TRB Class 55 US$135,500 at 226,000 km | BR-Class55 | 0.19 | applied low | era placement and duty spread |
| TRB Class 47 US$69,100 at 113,000 km | BR-Class47 | 0.33 | applied low | era placement (the applied level is the 1962 ladder rung; the measurement is 1976-77) |
| TRB Class 86/0 US$35,620 at 176,000 km | BR-Class86 | 0.40 | applied low | not reached by the 2026-12-01 pass; mismatches on the anchor basis too (1.29) |
| TRB Class 37 US$35,570 at 81,000 km | BR-Class37 | 0.51 | applied low | era placement |
| TRB Class 87 US$36,000 at 274,000 km | BR-Class87 | 0.63 | applied low | era placement; the fixed-heavy pair diverges most between the two bases |
| 1948 26-seat coach (1.5d a mile) | RFCoach | 1.71 | applied high | the applied level is at the bus level; tyres-in reading 1.03 |
| 1958 5-ton lorry (1.95d a mile at the source duty) | ScammellRoutemanBulk | 1.46 | applied high | the row's overhaul share (58.9%) exceeds the measured lorry band (44-56%) |
| 1955 7-ton oil lorry (1.80d a mile) | ScammellRoutemanBulk | 1.42 | applied high | tyre scope (tyres-in reading 0.67) |
| Hill 1892 wagon average (£4 4s) | Long12T | 2.11 net | applied high | the renewals composition conflict (below) |
| Keighley trolleybus (2.371d a vehicle-mile) | straker-squire-trolleybus | 1.46 | applied high | municipal head composition unrecorded (pair-only reading 0.93) |
| Class 66 £200,000 per 18 years (1998) | BR-Class66 | 1.55 | applied high | the applied level is the 1998 ladder rung, not the Class 66 generation level |
| Class 47 £400,000 per 7 years (1998) | BR-Class47 | 0.32 | applied low | same class as the 1977 row; the two independent figures agree within 3% |

### The corrections

Ten rows are proposed, all on the money basis, keeping each class's existing `fixed_cost` and
solving `runningcost = (measured head - fixed_cost / 84.105) x 19,201 / duty_km`, with
`max_running_cost = M x runningcost` at the class M of
[wear-ramp-dat-targets](wear-ramp-dat-targets.csv):

| Object | Applied | Proposed | max (M) | Anchor-basis alternative |
|---|---|---|---|---|
| BR-Class37 | 14 | 134 | 165 (1.23) | 14 (unchanged) |
| BR-Class47 | 21 | 249 | 286 (1.15) | 21 (unchanged) |
| BR-Class55 | 22 | 291 | 320 (1.10) | 22 (unchanged) |
| BR-Class87 | 4 | 31 | 36 (1.15) | 4 (unchanged) |
| BR-Class86 | 9 | 76 | 87 (1.15) | 7 |

Each row's basis carries the full arithmetic, and its comment carries the anchor-basis
alternative, so the parent can adopt either set. The Class 86 needs a correction on either basis
(the one measured class the 2026-12-01 pass did not reach). No correction is proposed for the
road rows or the wagon row: their correction direction depends on the two unsettled questions
below.

## Not comparable (50 rows)

- **Scope, whole-type**: 13 boiler-only figures (the Landau table rows and average), 2 component
  figures (the GER tyre line, the tyres-and-lubricants block), 3 index or share figures (the Cox
  index, the Webb end-of-life share, the LNER receipts share), 8 renewal-rate or event-price rows
  (the Hill renewal rate, the ship docking, dry-dock rent and funnel painting, the trailer
  refurbishment line).
- **Scope, undefined content**: the six 1955 Chambers bus figures and the municipal average
  (published-maintenance.md records them as a comparative index, not a definable cost), the 1952
  operator record, the Colchester wagon repair contract.
- **Scope, wrong subhead**: the 1950 lorry figure is the repairs-and-overhauls subhead (e) alone.
- **Composition recorded but the denominator missing**: the Keighley motorbus total.
- **Reserves inside**: the two 1947 United States ship costings (each carries an explicit repair
  reserve).
- **Duty base unrecorded**: the four Ministry of Transport tram per-car-mile figures (at the
  48,000 km class duty they are 2.2x the ladder rung; at the car-mileage their own returns imply,
  about 22,000-25,000 km a car-year, the identity closes at 0.98-1.06).
- **Class-size or era mapping owed**: the five 1963-1970 lorry anchors, the two 2016 FTA lorry
  figures, the Sheffield 1949-50 tram repairs figure, the 1920 carriage level, the 1924 ship
  working figure, the 1850 ship repair bill.
- **Not money**: the four aircraft figures (per-block-hour dollars, or labour man-hours) and the
  BEA overhaul life. The aircraft type has measured figures but none is an annual money figure
  comparable with the applied fields without a class utilisation figure, which
  [mean-annual-distance](../vehicle-cost/mean-annual-distance.md) records as unavailable.

## No pakset object (9 rows)

The seven pre-grouping company locomotive figures of Hill 1895 (NER, L&YR, LSWR, GSWR, NBR, GWR,
SER), the GER wagon half-yearly series, and the RDG electric multiple-unit rate (no mainline
electric multiple-unit class was located in this pass's searches of `New/trains`). The company
figures are the class-differentiation evidence: the spread 1.47-4.40d a train-mile is the input a
steam class ladder would use, and the GWR figure is 21 per cent above the nineteen-company
average.

## Open questions

1. **Which basis governs: the money basis or the anchor basis?** The raw-sum formula weights the
   distance term 19.2 times the standing term, so the two bases give different corrections (the
   Class 86: 7 against 76). This gap is not closable inside this pass; it needs the parent's
   decision or a second route (the escalation brief is in the return).
2. **Era placement.** Applied values sit at the row's introduction-year ladder rung; measured
   figures are dated observations (the TRB five at 1976-77). The corrections write the measured
   level, which leaves a measured class above its unmeasured siblings of the same introduction
   year. An alternative is to re-level each measured figure to the row's year along the class
   ladder, which would return the TRB four to their 2026-11-29 values; the choice is a design
   decision the evidence does not make.
3. **The wagon renewals conflict.** Hill states renewals are inside the wagon figure and the
   renewals provision for wagons is about 50 per cent, but
   [source-composition](../vehicle-cost/source-composition.md) records the wagon ladder's
   composition as unrecorded and the workbook writes the 1900 rung (Hill's figure) whole. The
   applied wagon rows are therefore 2.11x the renewals-net figure, or 1.06x the gross figure.
   One line in the composition table settles it: is the 1900 rung Hill's gross figure or a net
   figure?
4. **The road tyre content.** The applied road rows' tyre and lubricant content is not recorded
   anywhere; the measured Commercial Motor figures exclude tyres. The 1948 rows swing from 1.71
   to 1.03 (coach) and 0.98 to 0.76 (bus) depending on whether tyres are added. A reading of the
   maintenance workbook's road measured columns settles it; until then the road rows are
   two-sided and no correction is proposed.
5. **The tram car-mileage base.** The Ministry of Transport per-car-mile figures need the returns'
   car-miles and car counts recorded; at the class duty they contradict the per-car-year ladder
   built from the same returns by a factor of 2.2.
6. **The 1950-1989 tram rung and the modern classes** (the 1950-90 repairs-only rung, the modern
   lorry classes, the 2016 FTA rows) need their representative objects read; this pass read one
   representative per class and the class-size rows are marked accordingly.
7. **Class share of traction.D4** (the Class 47's power band) is not recorded in the class tables
   read in this pass; the corrections row leaves `class_share` empty.

## Sources

TRB Special Report 180, "Maintenance of Diesel and Electric Motive Power",
https://onlinepubs.trb.org/Onlinepubs/sr/sr180/180-011.pdf (Tables 1-2, via
[published-maintenance](../vehicle-cost/published-maintenance.md) and
[research-pricing-report-46](research-pricing-report-46.md) rows 17-19). Hill, A.J., "Repairs and
Renewals of Railway Rolling-Stock", *Min Proc ICE* 122 (1895), Appendix II Tables I-III,
https://doi.org/10.1680/imotp.1895.19704. *The Commercial Motor* articles of 6 February 1948,
10 February 1950, 28 November 1952, 24 July 1953, 9 December 1955, 3 January 1958 and 12/14
August 1928 (URLs in [published-maintenance](../vehicle-cost/published-maintenance.md)). Ministry
of Transport Tramways and Light Railway Returns via
[tram-maintenance](../vehicle-cost/tram-maintenance.md). London horse accounts 1876-97 via
[horse-keep-totals](../vehicle-cost/horse-keep-totals.md). FTA *Managers' Guide to Distribution
Costs* (October 2016) via [road-maintenance-1959-2016](../vehicle-cost/road-maintenance-1959-2016.md).
Rail Development Group and Direct Rail Services figures via
[modern-traction-multiple-units](../vehicle-cost/modern-traction-multiple-units.md) and
[research-pricing-report-46](research-pricing-report-46.md). The deflator is the `general` series
of `New/config/prices.tab` (1900 = 100). Applied values read from the `.dat` files in `New/` on
2026-12-01; conversion constants read from `New/ai/cost-balancing/recompute_families.py` and
[vehicle-cost-model](../vehicle-cost-model.md).
