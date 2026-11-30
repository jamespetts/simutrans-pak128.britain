---
status: draft
verified: New ex-15 @ e5f6a6f84 + asset-family, water-class and trailer-floor passes (working tree),
  2026-11-30
---
# Vehicle asset families

**Covers**: the unit of estimation for vehicle capital, maintenance and overhaul; the asset-family registry; the recomputation and validation tools; and the rule that every configuration of one physical asset carries the same cost fields. Read before setting or changing a vehicle `cost`, `fixed_cost`, `runningcost`, overhaul or upgrade value, and whenever two vehicle objects that look like the same physical vehicle disagree.

## The problem

A vehicle object is one `Obj=vehicle` section in a `.dat` file, compiled into one purchasable vehicle type. A physical asset — a hull, an airframe, a locomotive, a trailer body — can be sold in several configurations: a cargo fit, a mail fit, a passenger fit, a livery. The pakset needs one object per configuration because an object carries one `freight=` and one `payload=`, but the configurations are alternative states of the same asset, not separate assets.

The cost model used to estimate each object independently. That let the same asset receive different capitals, different annual maintenance figures and different overhaul events. The Thames sailing barge had a monthly charge of 9, 11, 31 and 312 for the same hull. The DC-6 had 406,575 to 2,125,289 for the same airframe and the same purchase price. The Scammell Crusader trailer had 94 and 417 for the same trailer. The divergence was not estimation noise: it came from using the variant's payload or name as a cost driver, and from carrying old per-fit shares through a change of capital base.

The cost-generating unit is the asset. The variant determines capacity, cargo, livery and images; it does not determine what the asset costs to buy or maintain.

## Terms

- **Vehicle asset**: the physical thing that incurs capital and maintenance cost — a hull, airframe, locomotive, carriage body or trailer body.
- **Variant**: one `Obj=vehicle` object that sells an asset in one configuration. A variant is not a separate asset.
- **Asset family**: the set of variant objects that model one asset. Every member has the same physical specification and the same purchase price, and differs only in configuration.
- **Capital (K)**: the purchase price of the asset in 1900 pounds. It is one number per family.
- **Annual maintenance figure (A)**: the annual upkeep of the asset in 1900 pounds. It is one number per family.
- **Overhaul event (E)**: the cost of the periodic works event, as a share of K. The engine stores a first-event value and a maximum value.
- **Overhaul provision (P)**: the annualised cost of the event, `mean(E) / T`, where `T` is the interval in years.
- **Continuous head (H)**: `A − P`. It is the part of the annual upkeep charged through the monthly and per-kilometre fields.
- **Re-base**: a change of the capital base, for example from a per-payload ladder to a per-gross-ton ladder.

## The rule

1. **One capital per family.** Where a measured purchase price exists, it is K. Where it does not, K is the class value for the asset's physical size — gross tonnage, dimensions, power — never the variant's payload.
2. **One annual maintenance figure per family.** `A = rate x K` for a class rate, or the measured annual figure for the class. The rate is a property of the asset class, not of the fit.
3. **One overhaul event per family.** `E = share x K`, using the class shares and interval. The event belongs to the asset, not to the fit.
4. **Every variant carries the family values.** `cost`, `fixed_cost`, `runningcost`, `initial_overhaul_cost`, `max_overhaul_cost`, `upgrade_cost`, `max_distance_between_overhauls`, `overhauls_before_max_cost` and `overhaul_month_tenths` are identical across the family. A variant is not given its own estimate.
5. **A fit that changes the asset is a different family.** A different engine, boiler, body, refrigeration plant, hull or seating structure can change the capital and therefore the maintenance. The test is the physical specification plus the purchase price. A difference in cargo, payload, livery or images alone is not a different asset.
6. **Recompute derived values; never inherit them.** When K changes, recompute A, E, P and H from the class rates and the new K. Do not multiply an old event by a ratio, and do not carry an old provision share. The old share is a property of the old base, not of the class.
7. **A failed decomposition stops the pass.** If `P > A`, the class rate and the overhaul share are inconsistent for that asset. Report the family and the arithmetic; do not clamp the head to a token percentage.
8. **Test convergence.** Recompute each member independently from the asset-level inputs. A spread beyond rounding means the model is still using a non-asset input. Fail and name the input.

## How a family is defined

The registry is `New/ai/cost-balancing/vehicle-families.csv`, one row per vehicle object. The generator is `vehicle_families.py`. A family key is:

- the normalised name stem, after removing a livery suffix and a trailing cargo/fit suffix;
- the waytype, engine type, speed, power, weight, length and purchase cost.

The date of introduction and retirement is not part of the key: a cargo or mail fit introduced years after the passenger version is still the same asset. The purchase cost and the physical specification carry the identity. Role words (`dining`, `observation`, `brake`, `TPO`, `restaurant`) and multi-part words (`front`, `rear`, `middle`, `centre`, `tender`, `panto`, `bogie`) break the family: those objects are different vehicles or different sections of a consist. Zero-priced sections — holds, tenders, rear driving cars, articulated sections — are not assets; the leading unit carries the capital, and the validator skips them.

A family with one member is still registered. A new vehicle object must be registered before a cost pass; the validator refuses an unregistered object.

## The arithmetic

```
A  = rate x K
E  = (first_share x K, max_share x K)
P  = ((E_first + E_max) / 2) / T
H  = A - P
fixed_cost  = H x fixed_share
runningcost = H x (1 - fixed_share) / reference_km
upgrade     = upgrade_share x K
```

The `.dat` conversion at the pakset settings (`meters_per_tile = 125`, `bits_per_month = 22`) is:

- fixed: `GBP/yr x 84.109 = .dat fixed_cost`
- running: `GBP/km x 19,201.2 = .dat runningcost`
- capital, overhaul and upgrade: `GBP x 2,018.62 = .dat cost / initial_overhaul_cost / max_overhaul_cost / upgrade_cost`

The conversion is derived from the engine's own scaling in [vehicle-cost-model](../vehicle-cost-model.md) and the `Params` sheet of `cost-balancing-capital.xlsx`. The pass writes the GBP values into the workbooks and the `.dat` values through the target CSV, so the two records agree.

## The tools

- `vehicle_families.py --write` regenerates the registry. `--check` reports an object missing from it or a family whose physical specifications disagree.
- `recompute_families.py --summary` writes the family table. `--targets PATH` writes the target CSV: one row per field the pass writes for every `OK` family, including fields whose value already matches, so the file is the full audit record rather than a list of pending changes. `--write-workbooks` writes the source GBP values into the two workbooks. It refuses a family whose capital has a spread or whose provision exceeds A. It writes every water family and every road trailer family, including single-member families.
- `validate_vehicle_families.py` checks the `.dat` tree. `--targets PATH` applies the target CSV in memory first, so a target that would leave a family disagreeing is refused before anything is written. It also checks that every special-body trailer family's continuous fields and overhaul event are at least the general-freight sibling's for the same trailer stem.
- `dat_pass.py --check-variants` runs that simulated check before the pass, and refuses to write if it fails.
- `build_dat_targets.py` checks that the Overhauls sheet's capital target equals the capital the vehicle sheet selects. This is the check that would have caught the water re-base.
- `validate_evidence.py` checks the target rows against [evidence-standards](../evidence-standards.md).

## Scope and exceptions

The 2026-11-30 asset-family pass covers water vehicles, aircraft and the road trailers. It does not change rail vehicles or the non-trailer road vehicles: their overhaul profiles are outside the trailer rule, and the rail wagon ladder is a measured annual figure rather than a capital share. Those families remain in the registry and the validator checks them; a difference there is an open item, not a licence to copy a value.

The road-trailer line is the measured Freight Transport Association (FTA) curtain-sided semi-trailer figure. It applies to the general-freight bodies — flatbed/platform, curtain-sided and box/van — because the measured spread between sources on that one body class is larger than any resolvable body effect. A trailer stem is the family name with its trailing body-number suffix removed, for example `eagletrailer` for `eagletrailer-3`. Refrigerated, tanker, car-carrier and livestock bodies carry their own plant (refrigeration unit, pump and barrel, hydraulic decks, livestock pens), which the FTA line's scope excludes. Their body add-on is `UNAVAILABLE` with direction up. Each special body takes the general-freight line for the same trailer stem as a floor: its annual maintenance figure is the higher of its existing figure and the general-freight line, and its overhaul event is the higher of its existing event and the general sibling event, which is 0.33 of the general sibling's capital at 11 years. The pass writes every special-family member at that floor; any excess of the annual maintenance figure above the floor is a legacy placeholder. `validate_vehicle_families.py` checks the floor for every road trailer stem. The milk tank wagon is a separate body family, and its overhaul interval is `UNAVAILABLE`. The full evidence is in [research-trailer-wagon-body-maintenance](../cost-balancing/research-trailer-wagon-body-maintenance.md) and [research-trailer-special-bodies](../cost-balancing/research-trailer-special-bodies.md).

The aircraft line replaces the old universal 20 per cent with measured class rates: early jet 13–16 per cent (14.5 per cent applied), narrow-body turbofan 4–7 per cent (5.5 per cent, provisional), wide-body 2.3–4.7 per cent (3.5 per cent), and piston/turboprop 22 per cent of measured capital (normal band 19–25 per cent). The jet overhaul event is the light C-check, 0.3 per cent first and 2.5 per cent maximum over four events for early jets and narrow-bodies, or 1.2 per cent over six events for wide-bodies. The piston/turboprop measured total includes engine and component overhaul. Their Check IV event is an `ESTIMATE` at 7.5 per cent first and 15 per cent maximum of capital — the lower bound of the research ceiling of 15–36 per cent — at the 1,050,000 km interval, with the first event half the maximum; that is a provision of 13.8 per cent a year against the measured 22 per cent total, leaving an 8.2 per cent continuous head. The piston-only/turboprop-only split is `UNAVAILABLE`; the two measured pairs are mixed-fleet. The evidence is in [research-aircraft-maintenance-rate](../cost-balancing/research-aircraft-maintenance-rate.md) and [research-piston-turboprop-maintenance](../cost-balancing/research-piston-turboprop-maintenance.md).

An exception must be recorded with the family, the field, the reason and the evidence that the fit changes the asset. An undocumented difference is a defect.

## Open questions

- The 2 per cent water figure is an annual overhaul-and-refit provision. Every water class has a
  rule: deep-sea 5 per cent, sailing 2 or 1.3 per cent, powered coastal 2 per cent with the 20-26 per
  cent event over 17.5 years, inland motor 2 per cent with the 5 per cent first and 15 per cent
  maximum event over five years, and ferry 2 per cent charged at each annual docking. The coastal,
  inland and ferry shares are `ESTIMATE`; the routine/refit split is `UNAVAILABLE` for all three. The
  ferry class has measured CalMac fleet money and a 6.4 per cent annual docking event; the 1900
  capital denominator is `UNAVAILABLE`. See
  [research-water-coastal-inland-ferry](../cost-balancing/research-water-coastal-inland-ferry.md).
- Piston and turboprop aircraft now have a fleet-level measured rate (22 per cent central, normal band 19–25 per cent), but every measured pair is mixed-fleet and the piston-only/turboprop-only split is `UNAVAILABLE`. The Check IV event share is an estimate at the lower bound of the research ceiling; a per-type pair and a Check IV invoice would replace both.
- The narrow-body 4–7 per cent share rests on a measured numerator and a price that the aircraft research pass did not verify. The pakset capital sheet carries a measured price; a second source for that price would raise the confidence.
- Refrigerated, tanker, car-carrier and livestock trailer bodies carry plant that the FTA line excludes. They take the general-freight line for their stem as a floor and their body add-on is `UNAVAILABLE` with direction up; a refrigeration-unit service contract, a tanker inspection quotation or a car-carrier or livestock operator account would close it.
- Does a milk tank wagon need a longer overhaul than an open fast-freight wagon? The two are now separate body families and the milk wagon's interval is `UNAVAILABLE`.
