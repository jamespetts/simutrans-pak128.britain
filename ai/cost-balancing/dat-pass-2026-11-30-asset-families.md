---
status: draft
verified: New ex-15 @ e5f6a6f84 + asset-family, water-class, oil-fit and trailer-floor passes
  (working tree), 2026-11-30; simutrans-extended ex-15 working tree, 2026-11-30
---
# Asset-family and lineside-signal `.dat` pass

**Covers**: the vehicle maintenance and overhaul values written at the physical-asset level,
the aircraft class rates, the general-freight trailer line, the water class model, and the
railway signal and lineside-sign prices. The asset rule and the tool contract are in
[asset-families](../vehicle-cost/asset-families.md). The research is
[research-water-maintenance-composition](research-water-maintenance-composition.md),
[research-aircraft-maintenance-rate](research-aircraft-maintenance-rate.md),
[research-trailer-wagon-body-maintenance](research-trailer-wagon-body-maintenance.md) and
[research-signal-lineside-prices](research-signal-lineside-prices.md).

## The fault

The cost workbook estimated each `Obj=vehicle` section independently. A hull, airframe or trailer
body sold in several cargo, mail, passenger or livery fits could therefore receive different
capitals, different annual maintenance figures and different overhaul events. The water re-base
carried the old per-payload provision share into the new per-gross-ton world; aircraft used a
seat-based hedonic capital for maintenance while the purchase price used the measured price; one
trailer fit fell back to the generic 5%-of-capital rule. Railway signals used the whole Kent Coast
scheme cost per running signal for one lineside object.

The correction makes the physical asset the unit of estimation. The registry
`vehicle-families.csv` assigns every vehicle object to one family. One capital, one annual
maintenance figure, one overhaul event and one upgrade share are selected per family and assigned
to every member. The gate is `validate_vehicle_families.py`; `dat_pass.py --check-variants`
simulates the target before writing. The full tree reports **0 family defects across 121 families**
and **0 trailer-floor defects across 8 trailer stems**.

## Vehicle values

The target file is `New/ai/temp/vehicle-family-targets.csv` (2,512 fields, 129 files). It is the
full audit record: every field the pass writes for every `OK` family, including fields whose value
already matches the `.dat`. `dat_pass.py` reports the matching rows as unchanged, so a repeat run
applies nothing. It passed `validate_evidence.py` and the simulated family gate.

### Aircraft

| Class | Annual maintenance | Light C-check | Source |
|---|---:|---|---|
| Early jet | 14.5% of measured capital (band 13-16%) | 0.3% first, 2.5% maximum, four events | BOAC VC10 1969/70 pair; Aircraft Commerce |
| Narrow-body turbofan | 5.5% of measured capital (band 4-7%, provisional) | 0.3% first, 2.5% maximum, four events | A320-family budget; price from the pakset capital sheet |
| Wide-body | 3.5% of measured capital (band 2.3-4.7%) | 0.3% first, 1.2% maximum, six events | 777-200/-300 budget |
| Piston and turboprop | 22% of measured capital (normal band 19-25%) | 7.5% first / 15% maximum of capital at the 1,050,000 km Check IV interval (provision 13.8%, head 8.2%); the measured total includes overhaul | BEA FY1956-57 and BOAC FY1956-58 pairs; Select Committee 1959; [research-piston-turboprop-maintenance](research-piston-turboprop-maintenance.md) |

The overhaul event is the light C-check at the existing 4.2m km interval. The previous 2.5%/5%
pair was the heavy-check share charged at the light-check interval, so it overcharged the annual
provision by a factor of two to six and double-counted works already inside the engineering head.
Freighter and mail fits use the passenger variant's rate at the same duty; the seat-based scaling
is rejected.

### Road trailers

The measured Freight Transport Association (FTA) line applies to the general-freight bodies
(flatbed/platform, curtain-sided, box/van). The `Piece` fits take the general-freight line of their
trailer stem, in place of the generic 5% rule that their notes carried. A trailer stem is the family
name with its trailing body-number suffix removed, for example `eagletrailer` for `eagletrailer-3`.

Refrigerated, tanker, car-carrier and livestock bodies carry plant that the FTA line excludes. Their
body add-on is `UNAVAILABLE` with direction up, so each special body takes the general-freight line
for the same trailer stem as a floor. With **A** the annual maintenance figure defined in
[asset-families](../vehicle-cost/asset-families.md):

```
A(special body)     = max(A(existing special body), A(general-freight body))
event(special body) = max(event(existing special body), event(general-freight body))
event(general body) = 0.33 x capital at 11 years
```

The pass writes every member of each special family at that floor. The excess of the special body's
**A** above the floor is the legacy placeholder, not a measured body cost. The corrected files are
`bus/scammell-crusader.dat`, `bus/lorry-trailers-early.dat`, `bus/large-artics.dat`,
`bus/lorry-trailers-5t.dat`, `bus/scammell-1955-artic.dat`, `bus/standard-artics.dat`,
`bus/scammell-mechanical-horse.dat` and `bus/eagle-trailers.dat`. The trailer-floor check in
`validate_vehicle_families.py` asserts the rule for every road trailer stem.

The Eagle stem's general line is the legacy 5%-of-capital allowance, which
[research-trailer-special-bodies](research-trailer-special-bodies.md) verdict 1 records as having no
source. Its eleven-year trigger is set from its 10,000 km a year duty, 1,446 game km; the 40,000 km
trailers keep their 5,782 game km trigger.

### Water

| Class | Annual maintenance | Overhaul event | Source |
|---|---:|---|---|
| Powered deep-sea | 5% of capital (head 3%) | 5%/15% of capital at five years | Martin 1924; Kirkaldy 1914 |
| Sailing inshore/coastal | 2% refit provision (head 0) | 5%/15% at five years | refit estimate; routine `UNAVAILABLE` |
| Sailing deep-sea | 1.3% refit provision (head 0) | 3%/10% at five years | refit estimate; routine `UNAVAILABLE` |
| Powered coastal | 2% of capital (provision 1.314%, head 0.686%) | 20% first / 26% maximum of capital at 17.5 years | *Earl of Essex* 1877 event; the existing coastal class estimate |
| Inland motor | 2% of capital (provision 2%, head 0) | 5% first / 15% maximum of capital at five years | the 2% overhaul provision; the event split is the water provisioning shape |
| Ferry/fast craft | 2% of capital (provision 2%, head 0) | 2% of capital at each annual docking | CalMac absolute band; 6.4% per-docking bound |

The 2 per cent is an annual overhaul-and-refit provision, not total upkeep. The old treatment
subtracted that provision from a figure that already contained it, which double-charged the
overhaul; the sailing zero head was the arithmetic symptom. The deep-sea and sailing classes carry
the research model.

The coastal, inland and ferry classes take the 2 per cent as the provision. Coastal charges the
existing 20-26 per cent coastal event at the midpoint 17.5 years, leaving a 0.686 per cent head.
Inland charges 5-15 per cent at five years, leaving a zero head. Ferry charges 2 per cent at each
annual docking, leaving a zero head; the zero head is a routine level that
[research-water-coastal-inland-ferry](research-water-coastal-inland-ferry.md) records as
`UNAVAILABLE`, not a measured zero. The applied share is an `ESTIMATE`; the CalMac absolute band has
no capital denominator, so the pass records the measured money and applies the 2 per cent
placeholder share. Every water family is written, including single-member families, from the class
rules in `WATER_CLASS_RULES` in `recompute_families.py`. The overhaul interval follows the class
years: 26,450 game km for the 17.5-year coastal cycle, 7,557 for the five-year inland cycle and
1,511 for the annual ferry cycle.

`SRInvictaOil` is the oil-cargo fit of the same hull as `SRInvicta` in
`boats/boats192/sr-invicta.dat`; both sections carry `cost=308,121,107`. The capital workbook carries
a same-hull `SRInvictaOil` row at the `SRInvicta` capital of 152,639.73 GBP at 1900, so the oil fit
takes the coastal rule and, like the dry-cargo fit, fixed 88,035, initial overhaul 61,624,221,
maximum overhaul 80,111,488 and a 26,450 game km interval. Its upgrade price also follows the stem's
row.

## Lineside signals

The target file is `New/ai/temp/signal-targets.csv` plus the `retb-ng-board` correction; 212 fields
in five files. The class values are real 1900 GBP per lineside object:

| Class | Value | Band |
|---|---:|---:|
| Simple semaphore | 23 | 20-30 |
| Complete automatic semaphore | 95 | 85-110 |
| Early colour light (before 1945) | 120 | 95-150 |
| Conventional colour light | 95 | 55-140 |
| LED colour light | 95 | 55-140 |
| ETCS / Seltrac beacon | 20 | 5-50 |
| Marker board | 2 | 1-5 |
| Small sign | 2 | 1-5 |
| Large sign | 45 | 40-80 |
| Level-crossing gate, apparatus only | 220 | 160-285 |

The colour-light value is the measured lineside components (head, post, cable, proving circuits)
plus installation labour, not the whole-scheme Kent Coast GBP 12,000 per running signal. The
whole-scheme figure includes track circuits, point machines, interlocking, control, power, civils
and project management, which the signalbox and the way carry. The gate is the apparatus-only
scope; the road surface and crossing works belong to the way. The workbook `Signals` and
`Roadsigns` class prices and bases were updated so a later rebuild uses the same values.

## Validation

- `validate_evidence.py`: 0 errors, 0 warnings on the vehicle target file and the signal target.
- `dat_pass.py --require-evidence --check-variants --write`: the passes wrote; the simulated vehicle
  gate reported 0 equality defects and 0 trailer-floor defects. A repeat dry run of the 2,512-row
  target reports 0 changed fields and 2,512 unchanged rows.
- `validate_vehicle_families.py`: 121 families checked, 0 equality defects; 8 trailer stems checked,
  0 floor defects after the pass. Before the pass the trailer-floor check reported 41 defects.
- `recompute_signals.py --summary`: 167 classified roadsign objects, 0 remaining target rows.
- The changed folders `air`, `air/air192`, `air/air256`, `boats`, `boats/boats192`,
  `boats/boats224`, `bus` and `ways` built with `makeobj` into the debug pakset folder. The full
  `make` was attempted but exceeded the session time limit at `air/air256`; the changed folders
  were built separately. The `-generate_map` check was started but did not return within the
  session; it should be rerun before release.

## Gaps

- Powered coastal, inland motor and ferry/fast craft carry the 2 per cent annual overhaul-and-refit
  provision as their class rate, graded `ESTIMATE`. The routine/refit split is `UNAVAILABLE` for all
  three classes. The ferry class has measured CalMac fleet repair money (GBP 0.45-1.45m per
  vessel-year, anchor GBP 1.04m at 2018-25 prices) and a 6.4% of new annual docking event, with the
  scheduled element below 3.2%; the fleet capital denominator is `UNAVAILABLE`, so no measured ferry
  share is applied. The powered coastal event is the *Earl of Essex* 1877 overhaul at 26.5% of new
  with new boilers at an unrecorded interval, applied as 20-26% over 17.5 years. The inland event is
  the water provisioning shape of 5 per cent first and 15 per cent maximum over five years; the
  modern pleasure-craft budget is the only measured inland figure and is not a working-craft class
  value. A coastal operator's repair account that separates running repairs, surveys and overhauls,
  and a working narrowboat or wide barge repair account, would replace the estimates. Every water
  vehicle is written; the remaining water gaps are the class levels and the routine/refit split,
  not missing objects.
- Refrigerated, tanker, car-carrier and livestock trailer body add-ons are `UNAVAILABLE` with
  direction up. Each special body carries the general-freight line for its trailer stem as a floor.
  The measured add-on components are the refrigerated ATP examination (GBP 50-59 a unit a year) and
  the tanker ADR vehicle certification (GBP 116 a unit a test); the refrigeration-unit upkeep, the
  tanker inspection prices and plant upkeep, the hydraulic-deck upkeep and the livestock-pen upkeep
  are unmeasured. A refrigeration-unit service contract, a tanker inspection quotation or a
  car-carrier or livestock operator account would close the add-on. The only quantified multi-body
  comparison remains within the existing 2.10x source spread, so the general-freight bodies keep one
  line.
- The piston/turboprop rate is now measured at the fleet level (22% central, normal band 19-25%),
  but the two observations are mixed-fleet and the piston-only/turboprop-only split is
  `UNAVAILABLE`. The overhaul event share is also unmeasured; the applied 7.5%/15% is an
  `ESTIMATE` at the lower bound of the research ceiling (15-36% of capital per Check IV), with the
  first event half the maximum. It preserves the 22% annual total: provision 13.8%, head 8.2%. A
  measured Check IV invoice would replace it.
- Refrigerated, tanker, car-carrier and livestock trailer body add-ons are `UNAVAILABLE`. The
  further research in [research-trailer-special-bodies](research-trailer-special-bodies.md) measured
  the refrigerated ATP examination at GBP 50-59 a unit a year and the tanker ADR vehicle
  certification at GBP 116 a unit a test, and the dominant refrigeration-unit and tanker-plant
  upkeep is unmeasured. The special bodies carry the general-freight floor; the add-on remains a
  gap. The general-freight bodies keep one line: the only quantified multi-body comparison is within
  the existing 2.10x source spread.
- The milk tank wagon overhaul interval is `UNAVAILABLE`; it is a separate body family.
- The signal research has no direct British lineside colour-light price for 1920-80 and no
  British balise price; the early colour-light and beacon values are estimates.
- The full pakset build and the `MAP-GEN: PASS` check remain to be completed.
