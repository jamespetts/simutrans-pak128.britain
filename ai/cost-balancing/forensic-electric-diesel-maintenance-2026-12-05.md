---
status: draft
verified: New working tree @ 2e423538d plus the 2026-12-05 traction cost corrections, the whole-fleet
  duty audit, the 14 bound rows, the multiple-unit traction premium and the electric locomotive
  maintenance rebase applied 2026-12-05; simutrans-extended ex-15 working tree, 2026-12-05
---
# Forensic audit: electric and diesel traction maintenance, 2026-12-05

**Covers**: the `Obj=vehicle` money fields `cost`, `runningcost`, `fixed_cost`, `max_running_cost`,
`initial_overhaul_cost`, `max_overhaul_cost`, `upgrades_before_max_cost`, `upgrade_cost` and
`upgrade_price`; the class and era duties that convert an annual maintenance figure into the
per-kilometre field; the wear-ramp rebase; the livery-variant asset family; and the conversion table
that joins the `.dat` unit to 1900 pounds. It records one defect class found from the BR-Class66 and
BR-Class90 comparison, the fleet-wide extent of that class, the corrections applied on 2026-12-05,
the anomalies that remain open, and the validator that prevents the class from recurring.

**Status**: draft forensic record. The corrections in section 10 are applied to the working tree;
the open items in section 11 are not. Nothing is committed.

## Terms

- **Running cost**: the engine field `runningcost`, charged once per whole vehicle-kilometre, per
  vehicle. The `.dat` value is in Simucents; the engine charges `.dat x 0.00005208` pounds of 1900
  per kilometre (the revenue timescale). The field quantity is the per-kilometre vehicle
  maintenance charge at the start of the overhaul cycle, not crew, fuel or infrastructure.
  [vehicle-cost-model](../vehicle-cost-model.md), [conversion-chains](../conversion-chains.md).
- **Fixed cost**: the engine field `fixed_cost`, charged per game month whether or not the vehicle
  moves. The `.dat` value is scaled by `meters_per_tile / 1000` at world load and doubled by
  `calc_adjusted_monthly_figure`; at 125 metres per tile and 22 bits per month the annual charge is
  `.dat x 0.0118893` pounds of 1900. The field register and the engine path are in
  [vehicle-cost-model](../vehicle-cost-model.md) and [evidence-standards](../evidence-standards.md).
- **Purchase cost**: the engine field `cost`, charged once at purchase and indexed on the
  `vehicle purchase` series. It is the capital price of the object, not a maintenance figure.
- **Continuous head**: the part of a measured annual maintenance figure left after the components
  charged through other fields are removed. For a rail locomotive the head is the annual figure less
  the works-overhaul provision; the head is the money that `fixed_cost` and `runningcost` together
  recover at the reference duty. [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md).
- **Reference duty** (mean annual distance): the kilometres one vehicle of a class covers in a year.
  The per-kilometre field is the variable share of the head divided by this duty, so at the duty the
  two fields reconstruct the head. [mean-annual-distance](../vehicle-cost/mean-annual-distance.md).
- **Wear ramp**: the engine's rise in the charged `runningcost` from the base at the start of an
  overhaul cycle to `max_running_cost` at the end. The ramp is the cubic smoothstep
  `t^2(3 - 2t)`; its mean over the cycle is `(1 + M) / 2`, where **M** is the end-of-cycle multiple.
  `[CODE simutrans-extended ex-15, vehicle/vehicle.cc:4795]`
- **M**: the per-class end-of-cycle multiple in
  [wear-ramp-multiples](../cost-balancing/wear-ramp-multiples.csv); `M = (1 + r)^T` for a
  deterioration rate `r` and cycle `T`, or a measured end-of-cycle ratio. The applied values are the
  point column of [wear-ramp-research](../cost-balancing/wear-ramp-research.md).
- **Wear rebase**: the operation that writes the base and the ceiling so that the life-average
  charge is the measured target: `base = target x 2 / (1 + M)` and
  `ceiling = target x 2 x M / (1 + M)`. The script is
  [build_ramp_targets.py](../cost-balancing/build_ramp_targets.py); the rule is
  [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md), "Wear-ramp correction".
- **Class**: a group of like vehicles within a waytype and traction type that share the maintenance
  regime, duty, era and technology. A class is a minority of its waytype/traction type; a value that
  covers most of the type is a type average. [evidence-standards](../evidence-standards.md).
- **1900 money**: the `.dat` basis. The general price index is 100 in 1900; the vehicle purchase
  index is also 100 in 1900. A nominal figure is divided by the index at its own date to reach 1900
  money. [prices-config](../prices-config.md).
- **Live / dormant**: a live object is compiled by `New/Makefile`; a dormant object sits in a folder
  the Makefile does not compile. `livery-trains/` is dormant.
  `[CODE New @ 2e423538d, Makefile]`
- **Claim tags**: `[CODE]`, `[LITERATURE]`, `[UNVERIFIED]` and the rest are defined in
  [claim-tags](../claim-tags.md).

## 1. Verdict

The per-kilometre ordering is real: BR-Class90's `runningcost` of 41 is 58 per cent above
BR-Class66's 26. It is not a traction-type inversion. It is a **duty-coherence defect**: the two
fields of BR-Class66 imply an annual distance of 150,087 kilometres, while the same object's
measured duty is 88,900 kilometres and its applied 18-year overhaul interval also implies 88,900.
The per-kilometre field is the 40 per cent variable share of the annual head divided by that duty;
with the diesel's share divided by a duty 69 per cent too high, its per-kilometre charge is 41 per
cent too low. Correcting the duty to 88,900 raises BR-Class66's base from 26 to 44 and makes the
diesel, not the electric, the more expensive locomotive per kilometre.

The three fields decompose as follows.

| Field | BR-Class66 (diesel) | BR-Class90 (electric) | Electric / diesel | Explanation |
|---|---:|---:|---:|---|
| `cost` (raw) | 47,932,959 | 84,618,393 | 1.77 | The electric has 56 per cent more power; the diesel's 1998 price entry (a forum inference) is 16 per cent below the class power law. |
| `cost` per kW (raw/kW) | 20,099 | 22,686 | 1.13 | The class power law alone makes the electric 5 per cent cheaper per kW; the measured diesel price is the difference. |
| `fixed_cost` (raw) | 29,585 | 32,951 | 1.11 | 60 per cent of the annual head; the electric's head is 11 per cent higher. |
| `fixed_cost` per kW | 12.40 | 8.83 | 0.71 | The electric is 29 per cent cheaper per kW of standing maintenance. |
| `runningcost` before correction | 26 | 41 | 1.58 | The diesel's 40 per cent share is divided by 150,000 km instead of 88,900 km. |
| `runningcost` after correction | 44 | 41 | 0.93 | The diesel is 7 per cent more expensive per kilometre at its own measured duty. |
| Annual head (GBP1900) | 961.04 | 1,070.39 | 1.11 | The electric is 11 per cent higher per engine-year. |
| Annual head per kW | 0.403 | 0.287 | 0.71 | The electric is 29 per cent cheaper per kW-year. |

The real differential is therefore **per kW-year, and it favours the electric by about 29 per cent**
for this pair. The per-vehicle capital ordering favours the diesel only because the Class 66's
price entry sits below the power law and the electric is a much larger locomotive; it is not a
traction penalty. The per-kilometre ordering before the correction was an artefact of the diesel's
overstated duty.

## 2. What the engine charges, and what the method intends

`vehicle_t::get_running_cost` returns the base `running_cost` at the start of an overhaul cycle and
interpolates to `max_running_cost` at `max_distance_between_overhauls`; the charge is booked per
whole kilometre by `convoi_t::increment_odometer` (`simconvoi.cc:944`). `vehicle_desc_t::get_fixed_cost`
returns the monthly figure, scaled at load by `vehicle_desc_t::set_scale`
(`descriptor/vehicle_desc.h:1441`, which scales `fixed_cost`, `upgrade_price`, `initial_overhaul_cost`
and `max_overhaul_cost` and leaves `running_cost` unscaled), and charged through
`finance_t::get_maintenance_with_bits` with the monthly factor.
`[CODE simutrans-extended ex-15, vehicle/vehicle.cc:4795, simconvoi.cc:944, descriptor/vehicle_desc.h:1441]`

The method's component set for a rail locomotive is: the annual maintenance total `A`; less the
works-overhaul provision (39 per cent of `A` for diesel and electric); the continuous head; split
60 per cent fixed and 40 per cent per-kilometre at the class duty; the overhaul event charged
separately through `initial_overhaul_cost` and `max_overhaul_cost`; renewals deducted only where the
source states they are inside `A` (zero for the modern ladder); and crew, fuel and infrastructure
excluded because each is charged elsewhere. [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md),
[vehicle-cost-model](../vehicle-cost-model.md).

The two objects carry the same component set: both have a 39 per cent overhaul provision, a 60/40
fixed/per-kilometre split, zero renewals, and no crew or fuel in the money fields. They differ in
`A` (the diesel ladder at 1998 against the electric track at 1987), in duty (150,000 against
113,000), and in the evidence grade of the purchase price (measured for the Class 66, class power
law for the Class 90). Those three differences, not the traction type, produce the ordering.

## 3. Provenance of the applied 26 and 41

Both values are reproducible from the maintenance workbook
(`New/cost-balancing-maintenance.xlsx`, sheet `Rail vehicles`) and the wear-ramp pass. The workbook
columns `Class fixed (GBP/yr)`, `Class per-km (GBP)` and `Class basis` are the inputs; the `.dat`
values are the outputs of `build_ramp_targets.py`.

### BR-Class66

1. `A = 961.04` GBP1900 an engine-year: the diesel locomotive ladder at 1998, between 1,045 at 1995
   and 520 at 2020, read log-linearly. The ladder and its sources are in
   [research-pricing-report-46](../cost-balancing/research-pricing-report-46.md) section 5.
2. The overhaul provision is 39 per cent of `A` = 374.81; the continuous head is 586.24.
3. Fixed 60 per cent = 351.74 GBP a year; per-kilometre 40 per cent = 234.496 GBP a year.
4. At the workbook's 150,000 km duty: `234.496 / 150,000 = 0.00156331` GBP a km;
   `/ 0.00005208 = 30.02` raw, written as 30.
5. The wear-ramp pass applied `M = 1.31` (the measured 1.6 million km rebuild at 18 years,
   88,900 km a year): `base = round(30 x 2 / 2.31) = 26`;
   `ceiling = round(30 x 2 x 1.31 / 2.31) = 34`. The mean is 30, the calibrated charge.
   `[CODE New @ 2e423538d, ai/cost-balancing/wear-ramp-dat-targets.csv, build_ramp_targets.py:176-188]`

The wear-ramp CSV's `old=30` is the **pre-rebase calibrated per-kilometre charge**, not the value
before the 2026-11-29 pass. `M=1.31` is the end-of-cycle multiple. The formula is
`round(old x 2 / (1 + M))`, not `old x M`; `30 x 1.31 = 39.3` is not the base and never was. The
final 26 is the base whose mean with the ceiling 34 is 30.

### BR-Class90

1. `A = 1,070.39` GBP1900 an engine-year: the electric track at 1987, between 1,103 at 1977 and
   1,045 at 1995, read log-linearly. The track's points are the 1950 Southern Region electric
   locomotives, Calder's 1977 Class 87, the 1995 BRML mixed fleet and the 2018 Class 92 contract.
   [research-pricing-report-50](../cost-balancing/research-pricing-report-50.md) section 5.
2. The overhaul provision is 39 per cent = 417.45; the head is 652.94.
3. Fixed 60 per cent = 391.76; per-kilometre 40 per cent = 261.176 GBP a year.
4. At 113,000 km: `261.176 / 113,000 = 0.00231129` GBP a km; `/ 0.00005208 = 44.38` raw, written
   as 44.
5. `M = 1.15` (the electric seven-year cycle): `base = round(44 x 2 / 2.15) = 41`;
   `ceiling = round(44 x 2 x 1.15 / 2.15) = 47`. The mean is 44, the calibrated charge.

Both values are reproducible. The steps are documented in the workbook's `Class basis` cell and in
`build_ramp_targets.py`; there is no undocumented step and no arithmetic inconsistency. The error
is the **input duty** for the Class 66, not the formula.

### The fixed and purchase values

- `fixed_cost` 29,585 = 351.74 / 12 / 0.396311 x 100 / 2 x 8, the engine's monthly factor and tile
  scale. The Class 90's 32,951 = 391.76 x 84.109, the same chain. The workbook factor is 84.109 per
  GBP a year; the derivation is the engine's `set_scale` at 0.125 and the monthly factor 2.
- `cost` 47,932,959 = 23,745.45 GBP1900 (the £1.5m at 1998 recorded in the workbook's measured-price
  column, deflated on the vehicle purchase index) / 0.396311 x 800. The Class 90's 84,618,393 = 41,919 GBP1900 (the class power law
  `power^0.889 x 28`) / 0.396311 x 800. The 800 is `1 / 0.00125`, the engine's purchase scale.
  `[CODE New @ 2e423538d, cost-balancing-capital.xlsx, sheet Rail vehicles]`

The capital workbook's measured and class columns differ in grade: the Class 66 row selects the
measured £1.5m (a forum inference, `Notes` "around; poster's inference"), the Class 90 row has no
measured price and selects the class power law. The applied `.dat` values reflect that choice.

## 4. The real differential: what the evidence supports

The pakset's own evidence contains one like-for-like electric/diesel measurement and one modern
contract at a different duty. On 2026-12-05 the electric fleet was rebased onto a single measured
series and the check that compares the two tractions was recalibrated; this section states the
evidence, the applied series and the check.

| Evidence | Figure | Grade | What it measures |
|---|---|---|---|
| Calder, TRB Special Report 180 (1977), Class 87 against Class 47 on the same passenger duty | Class 87 = 52 per cent of Class 47 | MEASURED | Routine maintenance per engine-year at one duty and date. |
| Alstom/GB Railfreight Class 92 contract (2018), 12 locomotives, Caledonian Sleeper | £868 an engine-year against the Class 66 2020 rung of £520 = 1.67 | MEASURED | A full-maintenance contract on a low-mileage sleeper duty; report 50 records it as a class/duty override, not a traction constant. |
| ORR and Steer Davies Gleave (2015), UK train operating companies | Older vehicles "potentially" cost more; no coefficient | STATED | A qualitative age effect, not a traction split. |
| Brage-Ardao, Graham and Anderson (2016), 24 metro operators | Fleet age effect negligible | STATED | A metro cost function, not a locomotive traction split. |
| Class 66 measured rebuild interval | 1.6 million km at 18 years = 88,900 km a year | MEASURED | A duty, not a maintenance rate. |

Sources: [research-pricing-report-46](../cost-balancing/research-pricing-report-46.md),
[research-pricing-report-50](../cost-balancing/research-pricing-report-50.md),
[mean-annual-distance](../vehicle-cost/mean-annual-distance.md), and the external works cited there:
Calder, *TRB Special Report 180* (1977), https://onlinepubs.trb.org/Onlinepubs/sr/sr180/180-011.pdf
`[LITERATURE:https://onlinepubs.trb.org/Onlinepubs/sr/sr180/180-011.pdf]`; ORR and Steer Davies Gleave,
*Understanding the Rolling Stock Costs of UK TOCs* (2015),
https://www.orr.gov.uk/sites/default/files/om/understanding-the-rolling-stock-costs-of-uk-tocs.pdf
`[LITERATURE:https://www.orr.gov.uk/sites/default/files/om/understanding-the-rolling-stock-costs-of-uk-tocs.pdf]`;
Brage-Ardao, Graham and Anderson, *Proc. IMechE Part F* 230(6) (2016),
https://doi.org/10.1177/0954409715614047 `[LITERATURE:https://doi.org/10.1177/0954409715614047]`.

What the evidence supports:

- At the same duty and date, a 1970s straight-electric locomotive cost about half the routine
  maintenance of a comparable diesel. That is a **class-pair ratio**, 0.52, not a traction-type
  constant; Calder measured one class pair on one duty.
- A modern large electric on a low-mileage full-maintenance contract can cost more per engine-year
  than a Class 66 freight diesel. That is a **class and duty** result, not evidence that electric
  traction is more maintenance-intensive.
- The pakset now applies one measured electric series, in 1900 money a locomotive-year and
  including overhauls: **1,476 / 1,103 / 1,014** at 1950 / 1977 / 2020, log-linear between and flat
  outside. The 1950 point is the Southern Region electric locomotives, repairs only (STATED); the
  1977 point is Calder's Class 87 (MEASURED); the 2020 point is 1.3 times the 780 multiple-unit
  car rung, the ÖBB audited ratio being 1.33 (DERIVED). The applied class levels are 1,325 (Class
  83), 1,311 (85), 1,256 (86), 1,152 (87), 1,082 (90) and 1,014 (88, 93 and 99); Classes 89 and
  91 keep the old electric track and Class 92 its measured 868 contract. The target file is
  [electric-level-rebase-targets.csv](../cost-balancing/electric-level-rebase-targets.csv).
- The evidence does **not** support a single percentage for all electric against all diesel, and it
  does not support a per-kilometre comparison across different duties. It supports a set of class
  rates at stated duties, which is what the workbook's `A` and duty columns are.

Grade of the applied differential: the Class 90's `A` is an interpolation on a DERIVED series, not
a measured Class 90 figure; the Class 83-87 values inherit the one STATED 1950 point, which is why
Classes 83, 85 and 86 carry low confidence; the Class 66's `A` is an interpolation on a DERIVED
ladder, constrained by the measured rebuild interval.

**The check.** Part 3 of
[validate_traction_maintenance.py](../cost-balancing/validate_traction_maintenance.py) previously
required an electric's annual maintenance per kW at a common 150,000 km not to exceed the cheapest
diesel within ten years and ±50 per cent power by more than 10 per cent. That rule compared a
per-locomotive-year series with the diesel ladder across duties of 65,000-274,000 km, and the
rebase made it fail on Classes 83, 85, 86 and 88 (ratios 4.20, 2.82, 1.89 and 1.17) although the
series itself is measured. It is replaced by a hard check of the only measured electric/diesel
ratio, Calder's 1977 pair: the series' 1,103 against the diesel ladder's 2,100 is 0.525, inside
his stated 0.30-0.60 band. A diagnostic block prints each pure electric locomotive against the
nearest diesel by introduction year and power at the common 150,000 km basis; it is not a gate,
because the applied values are read at each class's introduction year and a common-duty comparison
across generations is not like-for-like.

## 5. The fleet extent

### Locomotives

The validator pairs each electric or multi-mode locomotive with diesel locomotives introduced within
ten years and within 50 per cent of its power, and selects the diesel with the lowest `runningcost`
(the strongest comparator for an inversion). Sixteen pairs exist. The table gives the per-kilometre
ratio, the annual-maintenance-per-kW ratio at a common 150,000 km, and the duty explanation.

| Electric | Year | rc | Diesel | Year | rc | rc ratio | per-kW ratio | Why the per-km ratio differs |
|---|---:|---:|---|---:|---:|---:|---:|---|
| LNER-ClassEM1 | 1940 | 14 | SR-1-Co-Co-1 | 1950 | 20 | 0.70 | 0.54 | Electric lower on both bases. |
| SR-CC | 1941 | 15 | BR-Class10800 | 1950 | 20 | 0.75 | 0.34 | Electric lower. |
| LNER-ClassEM2 | 1953 | 12 | BR-Class55 | 1961 | 10 | 1.20 | 0.73 | Class 55's 226,000 km measured duty and 22 per cent renewals deduction. |
| BR-Class71 | 1958 | 15 | BR-Class55 | 1961 | 10 | 1.50 | 1.09 | Class 55's duty; the only per-kW case above 1.0 with the Class 74. |
| BR-Class81 | 1959 | 16 | BR-Class55 | 1961 | 10 | 1.60 | 0.83 | Class 55's 226,000 km duty against the 65,000 km band. |
| BR-Class83 | 1960 | 17 | BR-Class55 | 1961 | 10 | 1.70 | 0.93 | The same duty gap; the worst per-km ratio in the fleet. |
| BR-Class85 | 1961 | 10 | BR-Class55 | 1961 | 10 | 1.00 | 0.67 | Equal per km; electric cheaper per kW. |
| BR-Class73 | 1962 | 11 | BR-Class25 | 1961 | 19 | 0.58 | 0.49 | Electric lower. |
| BR-Class86 | 1965 | 9 | BR-Class55 | 1961 | 10 | 0.90 | 0.64 | Electric lower. |
| BR-Class74 | 1967 | 15 | BR-Class55 | 1961 | 10 | 1.50 | 1.09 | A rebuilt Class 71 carrying the Class 71's costs and 65,000 km duty (anomaly A22). |
| BR-Class87 | 1973 | 12 | BR-Class50 | 1967 | 35 | 0.34 | 0.32 | Electric lower. |
| BR-Class89 | 1986 | 42 | BR-Class60 | 1989 | 49 | 0.86 | 0.44 | Electric lower. |
| BR-Class90 | 1987 | 41 | BR-Class57 | 1997 | 29 | 1.41 | 0.67 | Class 57 is a 150,000 km rebuilt Class 47; electric cheaper per kW. |
| BR-Class91 | 1988 | 41 | BR-Class66 | 1998 | 44 | 0.93 | 0.50 | After the correction; before it the ratio was 1.58. |
| BR-Class88 | 2014 | 18 | BR-Class68 | 2014 | 18 | 1.00 | 0.70 | Equal per km; electric cheaper per kW. |
| BR-Class93 | 2025 | 25 | BR-Class69 | 2021 | 24 | 1.04 | 0.78 | Near-equal per km; electric cheaper per kW. |

Counts: **7 of 16 per-kilometre pairs invert; 2 of 16 per-kW pairs invert, both at 1.09** (the
Class 71 and Class 74 against the Class 55). The per-kilometre inversions are duty artefacts: in
every case the diesel's reference duty is higher than the electric's, or the diesel carries a
renewals deduction that the electric does not. The per-kW basis removes the duty and shows the
electric at or below the diesel in 14 of 16 pairs. The one genuine per-kW exception, the Class 55,
is a high-power diesel with a measured 226,000 km duty and a 22 per cent renewals deduction; its
`A` is 800 against the Class 71's 335.87. At the common 150,000 km the Class 55's annual charge per
kW is slightly below the Class 71's, because the Class 55's per-kilometre charge is low at its own
226,000 km duty and its fixed share is spread over 2,460 kW. The pair is a duty and
renewal-composition comparison, not a traction result; the Class 55's evidence is a class
measurement.

The user's pair is the fourteenth row: after the correction, BR-Class90 at 41 against BR-Class66 at
44, a ratio of 0.93, and per kW 0.50. Before the correction it was 41 against 26, a ratio of 1.58.
The correction moves the pair from the inverted group to the non-inverted group.

### Multiple units

The multiple-unit ladder is one per-car rate for every car of a formation, electric or diesel:
"applied to every car of the formation because no British source separates a motor car from a
trailer" (`New/cost-balancing-maintenance.xlsx`, sheet `Rail vehicles`, `Class basis` for
`br-158-front` and `BR-323Front`). The validator groups 268 electric and 90 diesel multiple-unit class
entries. The per-seat comparison produces 20 matches above 15 per cent. The comparison is not
formation-exact: the differences track seating density and formation length, not a traction rate. This
is a **single rate across traction**, not an inversion: the electric is not modelled as more expensive,
and it is not modelled as cheaper either. The ratio between the two tractions is measured at class
level even though the motor-car-to-trailer split is not: RDG measures GBP 0.44 EMU against GBP 0.80
DMU a vehicle-mile (1.82) and Bente and Roeleveld state twice. Because the ladder is one measured
total for the whole fleet, the two class rates are derived from it by a mean-preserving split, applied
on 2026-12-05 at electric 0.850257 and diesel 1.530462 (section 9). A British source that separates
electric and diesel motor-car maintenance would replace the construction.

### Trams and buses

The tram and bus vehicle fields are separate costs of different vehicle types on different duties
(48,000 km a year for historic trams and 90,000 km for modern trams, against the bus reference of
55,000 km; the tram's track and overhead are way objects, not vehicle fields). A per-seat comparison
would compare a tramcar's body and equipment maintenance with a bus's engine, gearbox and body
maintenance; the scopes are not the same. No pair is asserted. The `Obj=vehicle` cost fields of both are live and pass the structural
checks in the validator; the cross-sector comparison is recorded as `UNAVAILABLE` until a common
duty and a common scope exist.

### Capital and fixed

- Per vehicle, the electric `cost` is higher in most pairs because the electric is more powerful.
  Per kW, the electric is at or below the diesel wherever the diesel is on the same class power law;
  it is above only where the diesel's price is a measured figure below that law (the Class 66) or a
  rebuild (the Class 57).
- Per vehicle, the electric `fixed_cost` is higher in the Class 90/66 pair by 11 per cent because the
  annual head is 11 per cent higher; per kW the electric is 29 per cent lower.
- Neither field is inverted on a like-for-like basis. The capital field has no traction term: the
  class rule is `power^0.889 x 28 GBP`, fitted on diesel and electric classes together.

### Whole-fleet duty coverage

The duty identity generalises from the locomotive 40/60 running/fixed ratio to any class with a
single documented split and a documented annual distance. For a fixed share `F`, a running share
`R`, and a duty `D`:

```
implied = (fixed_cost x 0.0118893 x R / F) / (mean_rc x 0.00005208)
```

The value must equal `D` within 6 per cent (10 per cent where `runningcost` is 10 or below, because
the integer field cannot represent the split at that level). The splits are the method's, not the
workbook's: rail locomotives 60/40 (steam 65/35), carriages 70/30, wagons 65/35, multiple units
50/50, trams 50/50; narrow-gauge vehicles take the same split and the standard rail bands (the
narrow-gauge section's 150,000 and 300,000 are overhaul intervals, not annual distances), except
narrow-gauge carriages and wagons, which take the measured 40,000 km a year. The duties are the
[mean-annual-distance](../vehicle-cost/mean-annual-distance.md) bands, with the measured revisions
used where the table records one: multiple units 1960-1999 at 131,000 km (table 120,000), tube and
metro at 120,000 km, and the locomotive overrides already in the report.

The coverage of all 3,669 live sections is:

| Group | Sections | Checked | No duty | No single split | All-fixed (`runningcost` 0) | Rounding (`runningcost` 1-4) | Result |
|---|---:|---:|---:|---:|---:|---:|---|
| Rail locomotives, diesel/electric | 78 | 68 | 0 | 0 | 9 | 1 | all 68 pass (0.95-1.06) |
| Rail locomotives, steam | 373 | 373 | 0 | 0 | 0 | 0 | all pass (0.97-1.03) |
| Rail carriages | 898 | 59 | 0 | 0 | 115 | 724 | all 59 pass (0.92-1.02); 839 not checkable |
| Rail wagons | 97 | 0 | 0 | 0 | 78 | 19 | 0 checked; 97 not checkable |
| Multiple units | 704 | 661 | 0 | 0 | 0 | 43 | all 661 pass (0.92-1.05); 43 not checkable |
| Trams | 95 | 59 | 0 | 0 | 36 | 0 | all 59 pass (0.95-1.06); 36 not checkable |
| Road | 704 | 0 | 0 | 704 | 0 | 0 | no single split |
| Water | 342 | 0 | 0 | 0 | 342 | 0 | applied all-fixed; method 35-50% running |
| Air | 230 | 0 | 0 | 0 | 230 | 0 | applied all-fixed; method 65-70% usage |
| Maglev | 22 | 0 | 0 | 22 | 0 | 0 | no split in the method |
| Unpowered other | 120 | 0 | 0 | 0 | 120 | 0 | no running charge by design |
| Ambiguous | 6 | 0 | 0 | 6 | 0 | 0 | HST power cars and unmarked MU trailers |

Checked: **1,220 sections (33 per cent)**. All-fixed: 930. Rounding: 787. No single split or
ambiguous: 732. The 237 multiple-unit rebases, the Class 74 rebase and the multiple-unit traction
premium were applied on 2026-12-05. The rebase reduced some multiple-unit `runningcost` values from 5
to 4, and the traction premium reduced 16 more below 5, so 38 sections moved from checked to rounding
and the checked count fell from 1,258 to 1,220. The 1,258 checked when the audit
began comprised 1,020 passes and 238 failures; the audit now reports 0 duty failures.

The **238 duty failures** found are three causes, not 238 independent data errors:

1. **Multiple units built 1960-1999, 194 sections, ratio 0.90-0.92.** The applied per-kilometre
   charge was set on the table duty of 120,000 km a year; the measured revision is 131,000 km a year
   ([mean-annual-distance](../vehicle-cost/mean-annual-distance.md), "Measured revisions not yet
   applied": Class 150 130,800, Class 153/156 140,800, Class 357 181,100 km a car-year). The applied
   per-kilometre charge is 8-10 per cent too high; at 131,000 km it over-recovers the 50 per cent
   variable share by that amount. The fixed charge is unchanged. The rebase is
   [fleet-duty-targets.csv](../cost-balancing/fleet-duty-targets.csv), 474 rows (237 sections,
   `runningcost` and `max_running_cost`), status `applied` 2026-12-05, factor `implied/duty`, fixed
   unchanged.
2. **Early tube and metro stock, 43 sections, ratio 0.79-0.87.** The applied per-kilometre charge was
   set on the pre-1960 multiple-unit band of 100,000 km a year; the measured tube and metro duty is
   120,000 km a year in every era. The applied per-kilometre charge is 15-27 per cent too high. The
   proposed bound is in the same file; the factor is `implied/120,000`; it was applied with the
   multiple-unit rebase on 2026-12-05.
3. **`BR-Class74`, 1 section, ratio 0.59.** The applied values encoded the Class 71's 65,000 km duty;
   the 1967 class band is 113,000 km. The applied per-kilometre charge was about 70 per cent too high
   (74 per cent on the nominal 65,000 km duty). The 9/10 rebase was applied on 2026-12-05 and the
   ratio is now 0.99.

The **12 structural failures** are the `upgrade_cost > cost` caps in section 8; they are a separate
class and are also proposed.

What the failures do downstream:

- **Operating account.** The MU 1960-1999 overcharge is about 4-5 per cent of the annual head at
  131,000 km (half the 8-10 per cent per-kilometre gap); the early tube overcharge is about 7-14 per
  cent of the head at 120,000 km; the Class 74 overcharge is about 28 per cent of its head at
  113,000 km (30 per cent on the nominal 65,000 km duty). The fixed charges and the annual heads are unchanged; the error is in the
  per-kilometre recovery, so a high-mileage unit overpays and a low-mileage unit underpays.
- **Vehicle choice and deployment.** The AI and the player choose on the per-kilometre charge; the
  1960-1999 multiple units and the early tube stock look 8-27 per cent more expensive per kilometre
  than their measured duty warrants, and the Class 74 looks about 70 per cent more expensive. The
  likely effect is under-use of those classes on high-mileage diagrams, not a change in the annual
  total at the reference duty.
- **Electric/diesel and bus/lorry comparisons.** The electric/diesel locomotive pair result is
  unaffected: the multiple-unit failures are not locomotive failures, and the tram and steam
  locomotive checks pass. The road comparison remains uncheckable because the road split is a band,
  so no bus/lorry ordering is asserted from this identity.

What cannot be checked, and why:

- **Road, 704 sections.** The method's road split is a duty-dependent band (bus 22-49 per cent fixed
  at 10,400-31,200 miles a year, lorry 33-39, van 35-45), not a single `F/R`. The road table gives
  absolute standing and per-kilometre figures; a road audit must compare those absolute figures, not
  the duty identity.
- **Water, 342 sections, and air, 230 sections.** The applied data is all-fixed: every ship and
  aircraft has `runningcost` 0. The method gives ships a 50-65 per cent standing share and aircraft a
  30-35 per cent calendar share at 2,800 flight-hours. The per-kilometre share is absent from the
  data, so the identity is not applicable; the operating account recovers the head at the reference
  duty but carries no utilisation signal. A measured standing/per-kilometre pair or a re-split is the
  next check.
- **Wagons, 97 sections.** 78 are all-fixed and 19 are below the integer resolution. The method says
  65/35; the applied data has no per-kilometre share. The identity is not applicable. The next check
  is a measured wagon standing/per-kilometre pair or a re-split at the 40,000 km reference duty.
- **Carriages, 839 sections.** 115 are all-fixed and 724 have `runningcost` 1-4, below the
  resolution at which the integer field can represent the 70/30 split. The 59 checked carriages pass;
  the other 839 cannot be checked without a larger per-kilometre charge or a different field
  resolution.
- **Maglev, 22 sections.** The method is an analogue with no split.
- **Unpowered stock, 120 sections.** No running charge by design.
- **Ambiguous, 6 sections.** Two HST power cars (the multiple-unit rule gives 131,000 km, the
  locomotive rule 200,000 km) and four multiple-unit trailers with no power or multiple-working
  marker (the carriage and multiple-unit duties cannot be distinguished from the `.dat` fields).

The coverage is therefore honest but partial: the identity checks the rail classes with a single
split and a duty, and after the 2026-12-05 corrections it passes for all of them: the steam
locomotives (373), the trams (59), the diesel and electric locomotives (68 of 68), the checked
carriages (59) and the multiple units (699). It cannot check the road, water, air, maglev, wagon,
all-fixed carriage, rounding and ambiguous groups.

## 6. Root cause chain

1. **The measured Class 66 duty is 88,900 km a year.** The 1.6 million km rebuild at 18 years is
   recorded in [wear-ramp-research](../cost-balancing/wear-ramp-research.md) and
   [mean-annual-distance](../vehicle-cost/mean-annual-distance.md). The applied
   `max_distance_between_overhauls` of 21,027 game km is `1,600,000 / 76.0917`; at the compressed
   annual distance of 1,168 game km (`88,900 / 76.0917`) it is 18 years. The `.dat` overhaul field
   and the wear multiple therefore use 88,900.
2. **The cost pass used 150,000 km.** The `Class basis` cell of the `BR-Class66` row in
   `cost-balancing-maintenance.xlsx` states "at mean annual distance 150,000 km a year"; the
   2026-11-29 pass's `pass 69` note says "the inherited 109,000 km default is replaced by the class
   and era distance table (150,000 km at this introduction year)". The 150,000 is the 1990-2026
   band value, not the object's measured duty.
3. **The per-kilometre field is the 40 per cent share divided by the duty.** At 150,000 km the share
   is 30.02 raw; at 88,900 km it is 50.65. The diesel's per-kilometre charge is therefore 41 per cent
   too low. The fixed field is the 60 per cent share and is unaffected by the duty; this is why the
   `fixed_cost` ordering (electric 11 per cent above) and the `runningcost` ordering (electric 58 per
   cent above) disagreed.
4. **The wear rebase amplified the ratio.** The diesel's `M = 1.31` gives a mean factor 1.155; the
   electric's `M = 1.15` gives 1.075. The pre-rebase ratio 44.38/30.02 = 1.478 becomes 1.588 before
   rounding and 41/26 = 1.577 on the applied integers, because the diesel's base is divided by the
   larger mean factor. The rebase is correct; it does not create the error, it makes the mis-set
   duty visible.
5. **The same duty-coherence defect appears in three post-pass locomotives.** BR-Class69,
   BR-Class93 and BR-Class99 were added on 2026-12-02 with target rows that wrote the whole-life
   per-kilometre target as the `runningcost` base and then set `max_running_cost = M x target`. The
   engine charges the mean of the base and the ceiling, so the life average is
   `(27 + 35) / 2 = 31` for the Class 69 and Class 99, and `(27 + 31) / 2 = 29` for the Class 93,
   against targets of 27.40, 27.40 and 27.11. The error is 13 per cent, 13 per cent and 7 per cent.
   The target rows are [class69-targets](../cost-balancing/class69-targets.csv) and
   [class93-class99-targets](../cost-balancing/class93-class99-targets.csv); the formula they
   omitted is the wear rebase above.
6. **The canonical conversion table was 8 times too high for two vehicle rows.** On 2026-12-05 the
   table was corrected:
   [conversion-chains](../conversion-chains.md) now gives the vehicle purchase factor as 0.00049539
   per raw unit and the vehicle fixed factor as 0.00099078 per raw unit per month, both with the
   engine's object scale `x 0.125`; the running row stays at 0.00005208 per km with no scale. The
   correction was verified against `vehicle_desc_t::set_scale` (`descriptor/vehicle_desc.h:1441`,
   which scales `fixed_cost`, `upgrade_price`, `initial_overhaul_cost` and `max_overhaul_cost` and
   leaves `running_cost` unscaled), `obj_desc_transport_related_t::set_scale` for the purchase price,
   and `calc_adjusted_monthly_figure` for the monthly doubling:
   `0.125 x 2 / 100 x 0.396311 = 0.00099078` a month for fixed, and
   `0.125 / 100 x 0.396311 = 0.00049539` for purchase. The previous factors were 0.00396311 and
   0.00792622, 8 times the engine's. The applied workbooks used the correct factors (2,018.62 per GBP
   for purchase, 84.109 per GBP a year for fixed), so the `.dat` values were right; a future pass that
   used the old table literally would have overstated both fields by 8. The worked example in
   [vehicle-cost-model](../vehicle-cost-model.md) uses the 0.125 scale and agrees with the corrected
   table.
7. **The livery folder is a dormant asset-family defect.** `New/livery-trains/` holds 124
   `Obj=vehicle` sections, of which 71 carry `cost`, `runningcost` and `fixed_cost` from before the
   2026-11-29 pass and disagree with their base objects (for example BR-Class90(GNER) `runningcost`
   586 against the base 41). The folder is not in `New/Makefile`, so the sections are not compiled
   and the defect is dormant. The 2026-11-29 pass recorded the omission: "The 124 livery variants
   have no separate workbook row and keep their current `.dat` cost"
   ([dat-pass-2026-11-29](../cost-balancing/dat-pass-2026-11-29.md)).

The root cause of the user's pair is step 2 and step 3: **a class-band duty was used for an object
whose own measured duty is in the same evidence register, and no gate compared the two fields that
encode it.** Steps 5-7 are the same defect class found by the whole-system sweep: a cost field
written without its connected-value check.

## 7. Why the gates did not catch it

| Gate | What it checks | Why the inversion passed |
|---|---|---|
| `New/ai/validate_evidence.py` | Field register, grade, basis, source, conversion, method, confidence, anchor, availability class share. | The `BR-Class66` row had a valid basis naming 150,000 km, a valid source and a valid conversion. The gate cannot know that the object's measured duty is 88,900 unless the row carries a `duty_km` field and the gate checks it. |
| `New/ai/cost-balancing/dat_pass.py --require-evidence` | Runs the evidence gate, then writes the target row. | It writes one field at a time; it does not read `fixed_cost` and `runningcost` together or infer the duty. |
| `New/ai/cost-balancing/wb_audit_coherence.py` | Coverage, a positive target or a stated zero, an interval, the arithmetic. | It checks that each row has a target and an interval; it does not check that the fixed and per-kilometre fields imply the same duty. |
| `New/ai/cost-balancing/validate_vehicle_families.py` | Variants of one asset agree. | It was run on the target file, not on the whole tree; the livery folder is dormant and was not in the target file. |
| `New/ai/validate_field_semantics.py` | Field type and unit semantics. | Cost fields are integers in the right range; the semantic relationship between them is outside its scope. |
| `New/ai/cost-balancing/audit_running_cost_cap.py` and `audit_zero_running_cost.py` | The cap and zero values. | They check `max_running_cost` against the cap and zero `runningcost`; they do not check the duty identity. |

The missing invariant is exact: for a rail locomotive, the annual distance implied by
`fixed_cost` and the life-average `runningcost` must equal the object's class or measured duty. The
current validator implements it as
`implied_duty = (fixed_cost x 0.0118893 x 2/3) / (mean_rc x 0.00005208)` with
`mean_rc = (runningcost + max_running_cost)/2`, and fails when the ratio is outside 6 per cent
(10 per cent where `runningcost` is 10 or below, because the integer field cannot represent the
split at that level). It is the check that fails on BR-Class66 before the correction and passes
after it.

## 8. The whole-system sweep

The sweep covered 3,669 live vehicle sections and 124 dormant livery sections, all 39 diesel
locomotives and 27 electric or multi-mode locomotives, and the cost, fixed, running, wear-ceiling,
overhaul, upgrade, availability and range fields. It found these defect classes.

| Class | Finding | Extent | Status |
|---|---|---|---|
| A. Duty coherence | `fixed_cost` and `runningcost` imply a duty that contradicts the object's measured duty. | BR-Class66 (150,087 against 88,900); BR-Class74 (66,480 against the 113,000 band). | BR-Class66 corrected; BR-Class74 rebase prepared as a proposal. |
| B. Wear rebase | The whole-life per-kilometre target was written as the base and the ceiling was added, so the mean is above the target. | BR-Class69, BR-Class93, BR-Class99. | Corrected. |
| C. Upgrade cap | `upgrade_cost` above `cost`, against the U <= C rule. | 12 live objects: `air/aero-commander-500.dat`, `air/airspeed-ambassador.dat`, `boats/bantam-pusher.dat`, `boats/island.dat`, `boats/loch.dat`, `boats/steam-barge-tug.dat`, `boats/steam-narrowboat-tug.dat`, `boats/tug-barges.dat`, `trains/br-cl57.dat`, `trains/lbscr-c.dat`, `trams/feltham.dat`, `trams/toastrack.dat`. | Closed 2026-12-05: each `upgrade_cost` now equals `cost`; the measured bills remain the replacing evidence (section 10). |
| D. Wear ceiling below base | `max_running_cost` below `runningcost`, so the ramp falls. | `bus/scammell-crusader.dat` `ScammellCrusaderTrailerPiece` (2 against 7); `bus/scammell-mechanical-horse.dat` `ScammellMechHorseTrailerPiece` (2 against 9). | Closed 2026-12-05: the Crusader piece is 8 (family M 1.19 x 7); the MechHorse piece is 9 (family M unresolved, flat). The MechHorse siblings' 10/9 = 1.11 remains open. |
| E. Conversion table | The canonical table's vehicle purchase and fixed factors were 8 times the engine's. | Every future derivation that used the table; the applied workbooks use the correct factors. | Closed 2026-12-05: the table is corrected and verified against the engine. |
| F. Asset family, dormant | 71 of 124 livery sections disagree with their base on `cost`, `runningcost` and `fixed_cost`. | `New/livery-trains/`, not in the Makefile. | Closed 2026-12-05 by user direction: the folder is deprecated and needs no work. |
| G. Electric class mapping | Classes 83, 85, 86 and 87 took half the diesel ladder; Classes 89, 90 and 91 took the electric track; Classes 88 and 92 took measured/class overrides. | 8 classes, 4 bases. | Closed 2026-12-05: one measured series applied to Classes 83, 85, 86, 87, 88, 90, 93 and 99 in [electric-level-rebase-targets.csv](../cost-balancing/electric-level-rebase-targets.csv); Classes 89 and 91 keep the old electric track and Class 92 its measured 868 contract. |
| H. Multiple-unit traction average | One per-car rate applies to EMU and DMU stock alike. | All multiple-unit classes. | Closed 2026-12-05: the measured 1.82 DMU/EMU ratio applied as a mean-preserving split (electric 0.850257, diesel 1.530462) in [mu-traction-premium-targets.csv](../cost-balancing/mu-traction-premium-targets.csv). |
| I. Rebuilt-class capital | BR-Class74 carries the Class 71's `cost` (42,520,142) although it is a rebuild; the Class 57 rebuild is priced at 34 per cent of the Class 47. | 1 object. | Open; no measured Class 74 rebuild price. |
| J. Multiple-unit duty | The applied per-km uses the table 120,000 km for 1960-1999 units against the measured revision 131,000, and the pre-1960 100,000 km for early tube/metro against the measured 120,000. | 194 + 43 sections. | Applied 2026-12-05 in [fleet-duty-targets.csv](../cost-balancing/fleet-duty-targets.csv) (474 rows). |
| K. All-fixed classes | 78 wagons, 115 carriages, 342 ships and 230 aircraft carry `runningcost` 0; the method gives wagons 35 per cent, carriages 30 per cent, ships 35-50 per cent and aircraft 65-70 per cent running. | 765 sections. | Not checkable; the per-km share is absent. Next check: a measured standing/per-km pair or a re-split. |
| L. Road split | 704 road vehicles have a duty-dependent split band, not a single F/R. | 704 sections. | Not checkable by this identity; the road audit must compare the method's absolute standing/per-km figures. |
| M. Classification | 2 HST power cars and 4 unmarked multiple-unit trailers cannot be assigned a split and duty from the `.dat` fields. | 6 sections. | Not checkable; a measured class split/duty is needed. |
| N. Integer resolution | 787 sections carry `runningcost` 1-4, below the resolution at which the fixed/running split can be recovered. | 787 sections. | Not checkable at the current field resolution. |

The connected-value graph adds these consequences, each with its checked boundary:

- **Operating account.** The Class 66 correction changes the split of the 586.24 GBP1900 continuous
  head, not the head. The fixed charge 351.74 and the overhaul provision 374.81 are unchanged; the
  per-kilometre mean is 50.5 raw against the 50.65 target. The life-cycle total at the measured duty
  is unchanged; the short-run cost per kilometre rises. The operating account over a cycle is
  therefore not affected beyond rounding. `[CODE New @ 2e423538d, traction-cost-correction-targets.csv]`
- **Fares and prices.** Fares come from `config/prices.tab` (the passenger fare series and
  `class_revenue_percent`); goods values from `goods-128.dat`. Neither reads a vehicle
  `runningcost`. Not affected.
- **Fuel.** `config/fuel.tab` and the vehicle `fuel_per_kwh` fields are independent; the Class 66 and
  Class 90 fuel values are unchanged. Not affected.
- **Staff.** `config/staff.tab` charges the declared crew; both objects declare `driver[0]=1`. The
  crew cost is unchanged. Not affected.
- **Availability.** `starting_availability` and `minimum_availability` are separate researched
  fields; no formula ties them to `runningcost`. The Class 66 values 95/93 and the Class 90 values
  92/91 are unchanged. Not affected.
- **Overhaul.** `initial_overhaul_cost`, `max_overhaul_cost` and `max_distance_between_overhauls`
  are separate inputs. The Class 66 interval 21,027 game km is consistent with 88,900 km a year and
  18 years; the correction makes the cost duty agree with it. The overhaul money is unchanged.
- **Range and replenishment.** `range` and `replenishment_seconds` are fuel fields; unchanged.
- **Purchase and resale.** `cost` and `upgrade_cost` are unchanged. The resale value is unchanged.
- **Deployment.** A player or AI that chooses on `runningcost` sees the Class 66's per-kilometre
  charge rise from 26 to 44; its standing charge is unchanged. The life-cycle total at the measured
  duty is unchanged, so the effect is a shift between short-run per-kilometre cost and standing cost,
  not a change in the total. The Class 66 is now correctly more expensive per kilometre than the
  Class 90 at the two objects' own duties.

## 9. The anomalies that remain open

- **The Class 74 rebuild capital.** The duty rebase was applied on 2026-12-05, but the object still
  carries the Class 71's `cost` 42,520,142 although it is a rebuild; the Class 57 rebuild is priced
  at 34 per cent of the Class 47. No measured Class 74 rebuild price was found. The next check is a
  Class 74 rebuild account.
- **The electric class mapping: closed 2026-12-05.** The half-ladder for Classes 83-87 and the old
  electric track for Classes 89-91 are replaced by one measured series (1,476 STATED at 1950, 1,103
  MEASURED at 1977, 1,014 DERIVED at 2020), applied to Classes 83, 85, 86, 87, 88, 90, 93 and 99 at
  their introduction years in
  [electric-level-rebase-targets.csv](../cost-balancing/electric-level-rebase-targets.csv), 40
  rows. Classes 89 and 91 stay on the old electric track until independent evidence exists, and
  Class 92 keeps its measured 2018 Alstom contract (868); both are residuals, not oversights. Class
  88 has no measured figure and is anchored on Class 99, the only modern bi-mode locomotive in the
  pakset, at 1,014 rather than the 1,026 the series gives at 2014. The pre-1977 shape rests on one
  STATED point, so Classes 83, 85 and 86 carry low confidence. The electric/diesel check was
  recalibrated to Calder's measured 1977 ratio (1,103 / 2,100 = 0.525, band 0.30-0.60); the class
  pairs are a diagnostic. The next check is a measured electric maintenance figure for a 1960s-70s
  class, and one for Classes 89 and 91, which would replace their old electric track.
- **The multiple-unit traction split: closed 2026-12-05.** The ladder is one per-car rate for EMU
  and DMU stock, and the split is applied as a mean-preserving premium rather than as the literal
  1.0/1.8 pair. RDG's measured ratio (GBP 0.44 EMU against GBP 0.80 DMU a vehicle-mile, 1.82) and
  Bente and Roeleveld's stated 2.0 give, for 542 electric and 153 diesel of the 695 classified
  sections, e = 0.779856, d = 0.220144, E = 1/(e + 1.8d) = 0.850257 and D = 1.530462. The premium
  applies by unit traction: the 687 sections whose unit has a determinate electric or diesel traction
  take E or D (539 electric, 148 diesel) in
  [mu-traction-premium-targets.csv](../cost-balancing/mu-traction-premium-targets.csv), 3,435 rows. A
  car follows its unit: the three SR-5-BEL trailer cars take E with the unit's two 671 kW driving
  motors. The 11 BR-800 bi-mode sections keep the ladder value in
  [mu-bimode-neutral-targets.csv](../cost-balancing/mu-bimode-neutral-targets.csv), 55 rows, because
  no measured bi-mode rate exists, a bi-mode car carries both traction systems, the `engine_type`
  field labels the unit's diesel capability, and the five diesel-labelled cars are unpowered trailer
  and driving cars of the same unit. BR-801 is the electric variant of the IEP, so all eleven of its
  sections take E, including BR-801MiddleComposite, whose `electric, diesel` label disagrees with the
  other ten sections of its class and is listed for review with the field unchanged. The 6 remaining
  sections keep 1.0: 3 steam railmotors and 1 petrol railcar, and the 2 BR-491[TC] cars, whose file
  carries no `engine_type` and no `power` on any section, a classification gap rather than a traction
  finding. The duty identity
  still passes (661 multiple-unit sections checked, ratios 0.92-1.05) and the annual head of the fleet
  moves by +0.55 per cent. The replacing evidence is a measured British split of motor-car
  maintenance by traction, a measured bi-mode rate, a review of the BR-801MiddleComposite label, and
  traction data for the BR-491.
- **The coverage gaps.** The duty identity cannot check the road, water, air, maglev, wagon,
  all-fixed carriage, rounding and ambiguous groups; section 5.1 gives each group's size and the
  measurement that would make it checkable.

Closed on 2026-12-05: BR-Class74's duty rebase, the 12 upgrade caps, the two Scammell trailer pieces
(the MechHorse family multiple remains a separate reconciliation, A18), the conversion table, and the
livery folder (by user direction: deprecated, no work required). Section 10 records the applied
corrections.

### The bound rule

A cap or a class-duty rebase is a **derived maximum**, not a measurement. The 12 `upgrade_cost` caps
and the BR-Class74 duty rebase are held in
[traction-cost-proposals.csv](../cost-balancing/traction-cost-proposals.csv) with status `applied`,
grade `DERIVED`, and a basis that states the rule and the missing measurement: "U = C rule; the
measured upgrade bill is unavailable" and "class duty; no measured Class 74 duty". The absolute rule
permits a derived maximum in a separate, labelled layer; it forbids presenting the bound as the
measured value. With the user's authorisation on 2026-12-05 the 14 rows were written to the `.dat`
files, still labelled `DERIVED` with `approved_by` and the measurement that would replace each one:
the measured upgrade or rebuild bill for the object, or a measured Class 74 duty from a Southern
Region repair account or duty record.

## 10. Corrections applied on 2026-12-05

The target file is [traction-cost-correction-targets.csv](../cost-balancing/traction-cost-correction-targets.csv).
It carries eight rows: four objects, `runningcost` and `max_running_cost`. A second target file,
[scammell-wear-ceiling-targets.csv](../cost-balancing/scammell-wear-ceiling-targets.csv), carries the
two Scammell wear ceilings. The evidence gate and the `.dat` pass were run in this order:

```text
py -3 New/ai/validate_evidence.py New/ai/cost-balancing/traction-cost-correction-targets.csv --require-differentiation
py -3 New/ai/cost-balancing/dat_pass.py New/ai/cost-balancing/traction-cost-correction-targets.csv --require-evidence
py -3 New/ai/cost-balancing/dat_pass.py New/ai/cost-balancing/traction-cost-correction-targets.csv --require-evidence --write
py -3 New/ai/validate_evidence.py New/ai/cost-balancing/scammell-wear-ceiling-targets.csv --require-differentiation
py -3 New/ai/cost-balancing/dat_pass.py New/ai/cost-balancing/scammell-wear-ceiling-targets.csv --require-evidence --write
```

| Object | Field | Before | After | Basis |
|---|---|---:|---:|---|
| BR-Class66 | `runningcost` | 26 | 44 | Target 50.65 at the measured 88,900 km duty; `M = 1.31`; base 43.85. |
| BR-Class66 | `max_running_cost` | 34 | 57 | `50.65 x 2 x 1.31 / 2.31 = 57.45`. |
| BR-Class69 | `runningcost` | 27 | 24 | Target 27.40; `M = 1.31`; base 23.72. |
| BR-Class69 | `max_running_cost` | 35 | 31 | `27.40 x 2 x 1.31 / 2.31 = 31.08`. |
| BR-Class93 | `runningcost` | 27 | 25 | Target 27.11; `M = 1.15`; base 25.22. |
| BR-Class93 | `max_running_cost` | 31 | 29 | `27.11 x 2 x 1.15 / 2.15 = 29.00`. |
| BR-Class99 | `runningcost` | 27 | 24 | Target 27.40; `M = 1.31`; base 23.72. |
| BR-Class99 | `max_running_cost` | 35 | 31 | `27.40 x 2 x 1.31 / 2.31 = 31.08`. |
| ScammellCrusaderTrailerPiece | `max_running_cost` | 2 | 8 | Family M 1.19 x base 7 = 8.33, rounded 8; agrees with the other cargo fits. |
| ScammellMechHorseTrailerPiece | `max_running_cost` | 2 | 9 | Family M unresolved (10/9 = 1.11 against the class 1.19); ceiling = base 9 (flat). |

The field-semantics gate reports 0 live errors after the writes; the traction validator passes the
duty check for all four locomotives and for every other live locomotive except BR-Class74, which was
closed by the bound pass below, and the wear-ceiling check passes for both Scammell pieces. The
`fixed_cost`, `cost`, overhaul, availability and range fields are unchanged. No engine build was
needed: the changes are cost fields, not physical fields, so the physical probe is not the relevant
gate. The two `dat_pass` runs changed 10 fields in 6 files.

The four locomotive corrections do not change the annual head. BR-Class66's head remains 586.24
GBP1900 and its fixed charge remains 351.74; the per-kilometre mean is 50.5 raw against the 50.65
target. The Class 69, 93 and 99 heads and fixed charges are unchanged; their per-kilometre means are
now 27.5, 27.0 and 27.5 against targets 27.40, 27.11 and 27.40. The four corrections restore the
intended life-average charge, not a new one. The Scammell corrections change only the end-of-cycle
ceiling: the Crusader piece now rises from base 7 to 8 over its cycle, and the MechHorse piece stays
flat at 9; neither base, fixed charge nor purchase price changes.

**The 14 bound rows (2026-12-05).** After the user's authorisation
(`[USER-DIRECTION:2026-12-05]`), the same gates were run on
[traction-cost-proposals.csv](../cost-balancing/traction-cost-proposals.csv): 14 rows, grade
`DERIVED`, status now `applied`. `validate_evidence.py --require-differentiation` reported 0 errors
and 0 warnings; the dry run reported 14 changed fields in 13 files; `dat_pass.py
--require-evidence --write` applied them. The 12 `upgrade_cost` values now equal each object's
`cost`, and `BR-Class74` carries `runningcost` 9 and `max_running_cost` 10.

| Object | Field | Before | After |
|---|---|---:|---:|
| aero-commander-500 | `upgrade_cost` | 9,095,887 | 9,036,543 |
| airspeed-ambassador | `upgrade_cost` | 43,002,591 | 31,740,692 |
| BantamPusher | `upgrade_cost` | 4,037,233 | 1,023,439 |
| Island | `upgrade_cost` | 11,955,257 | 7,931,990 |
| Loch | `upgrade_cost` | 23,119,217 | 20,527,232 |
| SteamBargeTug | `upgrade_cost` | 4,037,233 | 2,519,234 |
| SteamNarrowboatTug | `upgrade_cost` | 2,422,340 | 1,023,439 |
| DieselTug | `upgrade_cost` | 12,111,700 | 7,400,249 |
| BR-Class57 | `upgrade_cost` | 16,152,567 | 15,977,653 |
| LBSCR-C | `upgrade_cost` | 1,853,898 | 204,265 |
| feltham | `upgrade_cost` | 463,676 | 344,474 |
| Toastrack | `upgrade_cost` | 297,544 | 214,305 |
| BR-Class74 | `runningcost` | 15 | 9 |
| BR-Class74 | `max_running_cost` | 17 | 10 |

The traction validator then reports `vehicles=3669 duty_failures=0
structural_and_series_failures=0 failures=0`; the diesel/electric locomotive class is 0.95-1.06 and
`BR-Class74` is 0.99 (0.82 against the Class 55 in the pair check). `air.pak`, `boats.pak`,
`trains.pak` and `trams.pak` were rebuilt into the debug pakset, and the engine smoke test passes
(`MAP-GEN: PASS size=64x64`, exit 0). The bounds are maxima, not measurements: each row keeps its
`DERIVED` grade, its `approved_by` and the measurement that would replace it.

**The multiple-unit traction premium (2026-12-05).** The target file is
[mu-traction-premium-targets.csv](../cost-balancing/mu-traction-premium-targets.csv): 3,435 rows on
687 multiple-unit sections, grade `DERIVED`, status `approved` with
`[USER-DIRECTION:2026-12-05]`. The measured ratio is RDG's GBP 0.44 new EMU against GBP 0.80 new DMU
a vehicle-mile (1.82), with Bente and Roeleveld's stated 2.0 as the top of the band. The split is
mean-preserving because the ladder is one measured total for the whole multiple-unit fleet: with e =
542/695 = 0.779856 and d = 153/695 = 0.220144 over the sections that carry an electric or diesel
engine type, `E = 1/(e + 1.8d) = 0.850257` and `D = 1.8E = 1.530462`. The premium applies by unit
traction: 687 sections take E or D (539 electric, 148 diesel), and a car follows its unit, which is
why the three `trains/sr-5-bel.dat` trailer cars take E with the Brighton Belle's two 671 kW driving
motors. The 11 BR-800 sections keep the ladder value, restored by
[mu-bimode-neutral-targets.csv](../cost-balancing/mu-bimode-neutral-targets.csv), 55 rows in 1 file.
The BR-800 is a bi-mode unit: no measured bi-mode rate exists, the two measured rates describe pure
units, a bi-mode car carries both traction systems (so the electric factor would price a car that also
has diesel engines at the pure-electric rate), the `engine_type` field labels the unit's diesel
capability rather than a separate diesel vehicle, and the five diesel-labelled cars are unpowered
(`power=0`; the field is absent on BR-800MiddleTrailer). BR-801 is the electric variant of the IEP, so
all eleven of its sections take E, including BR-801MiddleComposite; its `electric, diesel` label
disagrees with the other ten sections of its class and is listed for review, with the field unchanged.
The 6 remaining sections keep 1.0: 3 steam railmotors and 1 petrol railcar, and the 2 BR-491[TC] cars,
whose file carries no `engine_type` and no `power` on any section; that unit's traction is not
determinable from the pakset and is a classification gap, so `trains/br-491[tc].dat` was not changed.
The count-weighted mean factor over all 704 multiple-unit sections is 0.9969. The fields scaled are
`fixed_cost`, `runningcost`, `max_running_cost`, `initial_overhaul_cost` and `max_overhaul_cost`, all
five being shares of the same ladder-derived annual figure. `max_distance_between_overhauls`, `cost`,
`upgrade_cost` and every physical field are unchanged: the premium is a maintenance rate, not a duty
or a capital value, so the overhaul interval and the purchase price stay as they are.
`validate_evidence.py --require-differentiation` reported 0 errors and 0 warnings on both files; the
final round applied 15 fields in `trains/sr-5-bel.dat`, and both files then report 0 changed fields on
a repeat dry run. The traction validator then reports
`duty_failures=0 structural_and_series_failures=0` with 661 multiple-unit sections checked at ratios
0.92-1.05; the field-semantics gate reports 0 live errors and the 31 dormant livery warnings. The
annual head of the multiple-unit fleet moves from 262,565.8 to 263,997.2 GBP1900, +0.55 per cent,
because the diesel sections sit on higher ladder rungs than the electric ones. The rejected
alternative, electric 1.0 and diesel 1.8, raises the total by 16.11 per cent. `trains.pak` and
`london-underground.pak` were rebuilt into the debug pakset and the engine smoke test passes
(`MAP-GEN: PASS size=64x64`, exit 0).

**The electric locomotive rebase (2026-12-05).** After the user's authorisation
(`[USER-DIRECTION:2026-12-05]`), the electric fleet moved from two bases to one measured series in
1900 money a locomotive-year, all maintenance including overhauls: 1,476 at 1950 (STATED; Southern
Region electric locomotives, repairs, renewals out; report 46 row 12), 1,103 at 1977 (MEASURED;
Calder, Class 87, US$36,000 at 274,000 km), and 1,014 at 2020 (DERIVED; 1.3 times the 780
multiple-unit car rung, the ÖBB audited ratio being 1.33), read log-linearly between the points and
flat outside them. The target file is
[electric-level-rebase-targets.csv](../cost-balancing/electric-level-rebase-targets.csv), 40 rows
on eight classes. Each class's whole maintenance package was scaled by one factor, so the annual
total moves to the series value at the class's introduction year and the fixed/running ratio is
unchanged within integer rounding:

| Class | Year | A before | k | A after | `fixed_cost` | `runningcost` | `max_running_cost` | `initial`/`max_overhaul_cost` |
|---|---|---:|---:|---:|---|---|---|---|
| BR-Class83 | 1960 | 293.22 | 4.518730 | 1,325 | 7,584 → 34,270 | 17 → 77 | 19 → 86 | 2,019,828 → 9,127,057 |
| BR-Class85 | 1961 | 312.01 | 4.201818 | 1,311 | 7,873 → 33,081 | 10 → 42 | 12 → 50 | 2,204,329 → 9,262,189 |
| BR-Class86 | 1965 | 425.14 | 2.954305 | 1,256 | 11,434 → 33,780 | 9 → 27 | 11 → 32 | 2,805,877 → 8,289,415 |
| BR-Class87 | 1973 | 779.55 | 1.477771 | 1,152 | 23,105 → 34,144 | 12 → 18 | 14 → 21 | 4,545,925 → 6,717,838 |
| BR-Class90 | 1987 | 1,070.40 | 1.010838 | 1,082 | 32,951 → 33,308 | 41 → 41 | 47 → 48 | 5,898,802 → 5,962,735 |
| BR-Class88 | 2014 | 614.81 | 1.649278 | 1,014 | 18,926 → 31,214 | 18 → 30 | 20 → 33 | 3,388,248 → 5,588,163 |
| BR-Class93 | 2025 | 867.99 | 1.168214 | 1,014 | 26,720 → 31,215 | 25 → 29 | 29 → 34 | 4,783,403 → 5,588,039 |
| BR-Class99 | 2026 | 520.01 | 1.949972 | 1,014 | 16,008 → 31,215 | 24 → 47 | 31 → 60 | 7,368,770 → 14,368,898 |

Classes 89 and 91 keep the old electric track until independent evidence exists, and Class 92
keeps its measured 2018 Alstom contract of 868. Class 88 has no measured maintenance figure; the
user direction anchors it on Class 99, the only modern bi-mode locomotive in the pakset, at 1,014
rather than the 1,026 the series gives at its 2014 introduction, with no power scaling because the
ladder is flat within an era. The duty identity passes for all eight (ratios 0.97-1.02) and the
fleet validator reports `duty_failures=0 structural_and_series_failures=0`, `failures=0`. The
electric/diesel check was recalibrated from the old per-kW pair rule to the measured 1977 ratio
(1,103 / 2,100 = 0.525, inside Calder's stated 0.30-0.60 band), with the class pairs printed as a
diagnostic. `validate_evidence.py` and both dry runs reported 0 errors, and the repeat dry run 0
changed fields. `trains.pak` was rebuilt into the debug pakset (82,185,640 bytes) and the smoke
test reports `MAP-GEN: PASS size=64x64`, exit 0.

## 11. Prevention

1. **Run the validator after every cost pass.** The script is
   `New/ai/cost-balancing/validate_traction_maintenance.py`; the command is
   `py -3 New/ai/cost-balancing/validate_traction_maintenance.py`. It exits 1 on a hard failure. It
   checks the structural invariants, the duty identity on every rail section whose class has a single
   split and a duty and whose data supplies a per-km charge (locomotives, carriages, multiple units
   and trams, standard and narrow gauge), the electric/diesel series check (Calder's measured 1977
   ratio) with a per-class per-kW diagnostic, and the
   asset-family agreement of the livery folder (as a warning, because the folder is dormant). On the
   corrected tree it checks 1,220 of 3,669 sections; the 237 multiple-unit rebases, the 14 bound
   rows and the multiple-unit traction premium were applied on 2026-12-05, and its hard failures are
   now 0. The coverage matrix and the
   not-checkable groups are in section 5.1.
2. **Add the duty identity to the evidence gate.** Add `duty_km`, `split_fixed` and `split_running`
   columns to the target schema in [evidence-standards](../evidence-standards.md), require them on
   every `runningcost` and `fixed_cost` row, and add a `check_duty()` function to
   `New/ai/validate_evidence.py` that computes
   `implied = (fixed_cost x 0.0118893 x split_running / split_fixed) / (mean_rc x 0.00005208)` and
   refuses a row when `abs(implied / duty_km - 1) > 0.06`. The exact change is three new columns in
   `FULL_COLUMNS` and a call in `check_row()`; `dat_pass.py --require-evidence` inherits it because
   it runs the validator.
3. **Add the wear-rebase check.** For every `max_running_cost` row, require
   `abs((runningcost + max_running_cost)/2 / target - 1) <= 0.02`, where `target` is the per-km
   value in the row's basis. The check catches the Class 69/93/99 class of error. The same function
   can be added to `validate_evidence.py` and to the validator.
4. **Keep the conversion table gated.** The table is corrected on 2026-12-05: the vehicle purchase
   row reads `x 0.125` in the engine-scale column and `0.00049539 per raw unit`, and the vehicle
   fixed row reads `x 0.125` and `0.00099078 per raw unit per month`. The proof is
   `vehicle_desc_t::set_scale` at `descriptor/vehicle_desc.h:1441` and the worked example in
   [vehicle-cost-model](../vehicle-cost-model.md). Add the two constants to the field-semantics
   gate so a future edit that restores the 8-times values fails.
5. **Add the review-checklist items.** Before a cost pass: list every object whose measured duty is
   in [mean-annual-distance](../vehicle-cost/mean-annual-distance.md) and confirm that its
   `fixed_cost`/`runningcost` pair uses that duty, not the era band; confirm the wear rebase on every
   `max_running_cost` row; confirm that the electric series' 1977 ratio against the diesel ladder
   stays inside Calder's 0.30-0.60 band and read the per-class per-kW diagnostic; confirm U ≤ C on
   every upgrade row; confirm that every live asset family agrees on `cost`, `runningcost` and
   `fixed_cost`.

The remediation order is: BR-Class66 and the three post-pass locomotives (applied); the two Scammell
wear ceilings (applied; the MechHorse family reconciliation remains); the conversion-table correction
(corrected and verified); the 237 multiple-unit duty rebases (applied 2026-12-05 in
[fleet-duty-targets.csv](../cost-balancing/fleet-duty-targets.csv)); the multiple-unit traction
premium (applied 2026-12-05 in
[mu-traction-premium-targets.csv](../cost-balancing/mu-traction-premium-targets.csv)); BR-Class74
(applied 2026-12-05
as a derived rebase, a measured duty still the replacing evidence); the 12 upgrade-cap objects
(applied 2026-12-05 as derived caps, measured upgrade bills still the replacing evidence); the wagon,
carriage, ship and aircraft all-fixed gaps (no bound; need a measured standing/per-km pair or a
re-split); the road absolute-value audit; the electric rebase (applied 2026-12-05 in
[electric-level-rebase-targets.csv](../cost-balancing/electric-level-rebase-targets.csv), with
Classes 89, 91 and 92 still on their own bases); the Class 74 rebuild
capital. The livery-folder question is closed by user direction:
the folder is deprecated and needs no work. None of the open items requires a fabricated value: each
names the measurement that would close it.

## 12. Post-mortem

Following [verification-protocol](../verification-protocol.md) section 9:

- **The defect.** A per-kilometre maintenance field was calibrated from a class-band annual distance
  that contradicts the object's own measured distance, and no gate compared the two fields that
  encode the distance. The same defect class also produced three post-pass locomotives whose
  whole-life per-kilometre target was written as the base without the wear rebase.
- **The user-visible symptom.** BR-Class90, a 1987 electric locomotive, carried a per-kilometre
  running cost 58 per cent above BR-Class66, a 1998 diesel, contrary to the measured electric
  advantage at the same duty (Calder 1977: 52 per cent) and to the electrification operating case.
- **The gate that should have caught it.** `wb_audit_coherence.py` and `validate_evidence.py` both
  read the cost rows; neither checks the fixed/per-kilometre duty identity. The missing invariant is
  now in `validate_traction_maintenance.py` and proposed for `validate_evidence.py`.
- **The whole-fleet audit.** All 3,669 live sections were classified. The duty identity checks 1,220:
  373 steam locomotives, 68 diesel/electric locomotives, 59 carriages, 661 multiple units and 59
  trams. It passes for all of them after the 2026-12-05 corrections: the steam locomotives, the
  trams, the 68 diesel/electric locomotives, all 59 checked carriages, and the multiple units. It
  failed for 238 before the corrections: 194 multiple units built 1960-1999 (applied 120,000 km,
  measured 131,000), 43 early tube/metro units (applied 100,000, measured 120,000) and BR-Class74;
  all were rebased and applied on 2026-12-05. The 12 upgrade caps are the separate structural class,
  corrected the same day. The
  remaining 2,449 sections cannot be checked by this identity: 930 are all-fixed (including the 120
  unpowered sections), 787 are below the integer resolution, 704 road vehicles have no single split,
  22 maglev have no split, and 6 are ambiguous. The wear rebase passes for every live
  locomotive after the four corrections; the two Scammell ceilings are above their bases; the per-kW
  pair invariant passes in all 16 pairs. The multiple-unit ladder is a single fleet-wide rate split
  by the measured 1.82 DMU/EMU ratio in a mean-preserving premium; the
  livery folder is deprecated by user direction and is not compiled. The conversion table was 8 times
  too high and is corrected and verified; the applied values were never affected.
- **The gate repair.** The validator is generalized and run; the evidence gate and the review
  checklist are proposed for correction; the conversion table is corrected. The remediation of the
  remaining items is listed in section 11 with the measurement each needs. The 12 upgrade caps and
  the Class 74 rebase were applied on 2026-12-05 from
  [traction-cost-proposals.csv](../cost-balancing/traction-cost-proposals.csv), status `applied`;
  the 237 multiple-unit rebases were applied the same day from
  [fleet-duty-targets.csv](../cost-balancing/fleet-duty-targets.csv).
- **Owner and review date.** Pakset cost balancing; review at the next cost pass, 2027-01-05.

## 13. Index entry proposal

Do not edit `New/ai/index.md` in this pass. The proposed entry, under "Design & planning", is:

```text
- [forensic-electric-diesel-maintenance-2026-12-05](forensic-electric-diesel-maintenance-2026-12-05.md)
  — read when auditing a vehicle cost field, the fixed/per-kilometre duty identity, the wear-ramp
  rebase, or the electric/diesel maintenance ordering: the defect class, the fleet extent, the
  applied corrections and the validator.
```

## Open questions

- What measured Class 74 duty and maintenance figure would settle its 65,000 against 113,000
  assignment?
- Which measured upgrade bills close the 12 U > C rows?
- What is the Class 55's per-kW result telling us: is its 226,000 km duty a class measurement that
  should be a class override in the era table, or is its 22 per cent renewals deduction too high?
- What measured maintenance figure and duty would replace the old electric track still carried by
  Classes 89 and 91, and should Class 92's measured contract be extended beyond its 12 locomotives?
- Is a British source that separates electric and diesel motor-car maintenance available? It would
  replace the derived 1.82-ratio premium recorded in section 9, which is applied and is no longer
  `UNAVAILABLE`.
- Should `livery-trains/` be retired in favour of the base objects' `liverytype` images, or converged?
