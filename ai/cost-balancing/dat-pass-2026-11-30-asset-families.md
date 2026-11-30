---
status: draft
verified: New ex-15 working tree, 2026-11-30 (asset-family and signal passes, uncommitted);
  simutrans-extended ex-15 working tree, 2026-11-30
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
simulates the target before writing. The full tree now reports **0 family defects across 121
families**.

## Vehicle values

The target files are `New/ai/temp/vehicle-family-targets-air_road.csv` (273 fields, 34 files) and
`vehicle-family-targets-water.csv` (174 fields, 16 files). Both passed `validate_evidence.py` and
the simulated family gate before writing.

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

The measured FTA line applies to the general-freight bodies (flatbed/platform, curtain-sided,
box/van). The `Piece` fit that had fallen back to the 5% rule now takes fixed 417 and running 7.
Refrigerated, tanker, car-carrier and livestock bodies carry plant that the FTA line excludes;
their body add-on is `UNAVAILABLE` with direction up and their existing values are not
overwritten. The trailer refurbishment remains 0.33 of capital at 11 years.

### Water

| Class | Annual maintenance | Overhaul event | Source |
|---|---:|---|---|
| Powered deep-sea | 5% of capital (head 3%) | 5%/15% of capital at five years | Martin 1924; Kirkaldy 1914 |
| Sailing inshore/coastal | 2% refit provision (head 0) | 5%/15% at five years | refit estimate; routine `UNAVAILABLE` |
| Sailing deep-sea | 1.3% refit provision (head 0) | 3%/10% at five years | refit estimate; routine `UNAVAILABLE` |
| Coastal, inland motor, ferry/fast craft | `UNAVAILABLE` | not changed | no measured class total |

The 2 per cent is an annual overhaul-and-refit provision, not total upkeep. The old treatment
subtracted that provision from a figure that already contained it, which double-charged the
overhaul; the sailing zero head was the arithmetic symptom. The deep-sea and sailing classes now
carry the research model. The coastal, inland and ferry classes have no measured class total, so
their families are equalised to the median of the existing per-fit estimates and the level gap is
recorded. This removes the variant disagreement without presenting those levels as measured.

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

- `validate_evidence.py`: 0 errors, 0 warnings on both vehicle target files and the signal target.
- `dat_pass.py --require-evidence --check-variants --write`: all three passes wrote; the simulated
  vehicle gate reported 0 defects in the touched families.
- `validate_vehicle_families.py`: 121 families checked, 0 defects after the pass.
- `recompute_signals.py --summary`: 167 classified roadsign objects, 0 remaining target rows.
- The changed folders `air`, `air/air192`, `air/air256`, `boats`, `boats/boats192`,
  `boats/boats224`, `bus` and `ways` built with `makeobj` into the debug pakset folder. The full
  `make` was attempted but exceeded the session time limit at `air/air256`; the changed folders
  were built separately. The `-generate_map` check was started but did not return within the
  session; it should be rerun before release.

## Gaps

- Powered coastal, inland motor and ferry/fast craft water maintenance levels are `UNAVAILABLE`;
  the families are structurally consistent but the level is the median of the old estimates. The
  further research in [research-water-coastal-inland-ferry](research-water-coastal-inland-ferry.md)
  found measured CalMac fleet repair money (GBP 0.45-1.45m per vessel-year, anchor GBP 1.04m at
  2018-25 prices), a 6.4% of new annual docking event, and capital anchors for the LCC steamers and
  the FMC *Owl*, but the routine/refit split, the ferry capital denominator and the working-craft
  repair spend remain unmeasured. The absolute modern ferry band is therefore recorded, not applied.
- The piston/turboprop rate is now measured at the fleet level (22% central, normal band 19-25%),
  but the two observations are mixed-fleet and the piston-only/turboprop-only split is
  `UNAVAILABLE`. The overhaul event share is also unmeasured; the applied 7.5%/15% is an
  `ESTIMATE` at the lower bound of the research ceiling (15-36% of capital per Check IV), with the
  first event half the maximum. It preserves the 22% annual total: provision 13.8%, head 8.2%. A
  measured Check IV invoice would replace it.
- Refrigerated, tanker, car-carrier and livestock trailer body add-ons are `UNAVAILABLE`. The
  further research in [research-trailer-special-bodies](research-trailer-special-bodies.md) measured
  the refrigerated ATP examination at GBP 50-59 a unit a year and the tanker ADR vehicle
  certification at GBP 116 a unit a test, but the dominant refrigeration-unit and tanker-plant
  upkeep remains unmeasured, so neither is applied as a whole `fixed_cost`. The general-freight
  trailer line is unchanged: the only quantified multi-body comparison is within the existing
  2.10x source spread.
- The milk tank wagon overhaul interval is `UNAVAILABLE`; it is a separate body family.
- The signal research has no direct British lineside colour-light price for 1920-80 and no
  British balise price; the early colour-light and beacon values are estimates.
- The full pakset build and the `MAP-GEN: PASS` check remain to be completed.
