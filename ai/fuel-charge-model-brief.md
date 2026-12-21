---
status: draft
verified: New working tree @ b5127b02f plus the 2026-12-03 analysis; simutrans-extended
  ex-15 working tree, 2026-12-03
---
# Fuel charge model: brief for an expert consultant

**Purpose**: to state, without reliance on any earlier conversation, a defect in the way the
Simutrans-Extended engine charges vehicle fuel, the evidence that it cannot be calibrated as it
stands, the options already examined, and the constraints and acceptance criteria for a
replacement. The reader is asked to decide the model and specify it.

**Covers**: the engine's fuel charge function, the pakset field it reads across every sector, the
measured evidence, and the pakset recalibration that would follow a model change.

## 1. The two systems

- **The engine**: the Simutrans-Extended game code, repository `jamespetts/simutrans-extended`,
  checked out at `C:\Users\James E. Petts\Documents\Development\Simutrans\simutrans-extended-sources`.
  It is the authority on what the pakset fields mean.
- **The pakset**: `pak128.Britain-Ex`, in the `New/` subdirectory of the working directory
  `C:\Users\James E. Petts\Documents\Development\Simutrans\PakBritain sources`. It supplies the
  data: `.dat` files compiled by makeobj into `.pak` files. About 1,924 objects carry a fuel
  value.

The two are separate repositories. Work on the pakset must not edit the engine repository.

## 2. The field

`fuel_per_km` is an optional integer field on a vehicle. Its unit depends on the fuel:
millilitres per kilometre for diesel, petrol and bio; watt-hours per kilometre for electric,
battery, fuel cell and hydrogen; grammes per kilometre for steam coal. A vehicle with more than
one traction mode carries a comma-separated value per mode.

Two companion fields matter:

- `calibration_speed`: the speed at which `fuel_per_km` was measured. The pakset sets it to the
  vehicle's own maximum speed on every object.
- `cut_off_speed`: a speed floor in the part-load branch, described in section 3.

## 3. What the engine charges

`vehicle_t::calc_fuel_consumption(sint32 steps)` in `vehicle/vehicle.cc` (line 4837 in the ex-15
working tree) is called as a vehicle travels one kilometre. In words:

    base = fuel_per_km for the current mode
    cal  = calibration_speed for the current mode
    v    = current speed in km/h

    vmax_phys = the maximum physical speed of the convoy with its present load,
                which is the lower of the slowest vehicle's speed limit and the
                speed at which available traction power equals resistance

    at_full_power = (v >= vmax_phys) or (v < the convoy's target speed)

    if at_full_power:  charge per km = base x cal / v
    otherwise:         charge per km = base x cal / max(v, cut_off) x v / vmax_phys

Above `cut_off_speed` the second expression reduces to `base x cal / vmax_phys`. With
`calibration_speed` equal to the vehicle's maximum speed, a vehicle at its maximum speed is
charged exactly `base` per kilometre in either branch.

The code comments state the intent: the first branch "adjust for speed assuming maximum power
output", the second "for power output if not accelerating". The function has no per-waytype
override; every sector uses it.

## 4. The two quantities

Define, for one vehicle and one mode:

- **rated output**: the traction motors at full power. `P_rated` is the `power` field.
- **R**: the fuel burned per hour at rated output.
- **F(v)**: the resistance force at speed `v`: `g x fr x m + cf x v²`, plus the grade component.
- **C(v)**: the fuel burned per hour at a steady speed `v`, which is `F(v) x v` divided by the
  efficiency chain from source energy to the rail.
- **eta**: the source-to-rail efficiency chain. For electric traction it is the line-to-rail
  efficiency; for diesel it is the brake-specific fuel consumption and the transmission
  efficiency; for steam it is the coal rate, which also varies with output.

The engine multiplies `base` by `cal` and uses the product as an hourly fuel rate in both
branches. So `base x cal` must equal **both** `R` (for the full-power branch) and `C(vmax_phys)`
(for the cruise branch). Those two are equal only when the vehicle reaches its maximum speed at
rated output.

Most modern stock does not. A Class 390, 456 t and 5,130 kW, has a design maximum of 225 km/h
and a power-limited maximum far above it; at 225 km/h the engine's own resistance model gives
about 750 kW of traction at the rail, 15 per cent of the rating. Its cruise fuel rate `C` is
therefore about 15 per cent of `R` under the engine's resistance, and about 40 per cent under a
realistic resistance. A Class 99 in electric mode is rated 6,170 kW and needs roughly 1,300 kW at
the rail on a 120 km/h freight duty.

The consequence is arithmetic. Let `c` be the true fuel per kilometre at the design speed and `r`
the true fuel per kilometre at rated output at that speed. The cruise branch requires
`base = c`; the full-power branch requires `base = r`. When `r > c` no single value can satisfy
both, and every value chosen reproduces one and distorts the other by `r / c`.

## 5. How the pakset responded, and why it cannot work

The pakset derived `fuel_per_km` as the full-output rate multiplied by a **duty factor**: 0.60
for electric traction, 0.85 for diesel, 1.00 for trams. A duty factor is the average power over a
journey divided by the rated power. The factors were chosen as the inverse of the ratio between
the computed full-output consumption and measured fleet consumption, so the resulting figure
approximates the measured **service average per kilometre**.

Because the engine then adds the full-power branch on top of that average, every class is charged
more than the figure it was fitted to. The overcharge is

    s = calibration_speed x t_accel / (3600 x d)

where `d` is the stop spacing in kilometres and `t_accel` the time spent accelerating in one
cycle. The measure is exact for the engine's own physics.

Measured over 307 rail class groups at a stop spacing typical of each type:

| type | overcharge | classes over 25 per cent |
|---|---:|---:|
| tram | 0.58 | 28 of 44 |
| underground | 0.73 | 45 of 45 |
| electric multiple unit | 1.18 | 89 of 90 |
| diesel multiple unit | 0.39 | 51 of 58 |
| electric locomotive | 0.26 | 11 of 21 |
| diesel locomotive | 0.36 | 31 of 41 |
| maglev | 0.11 | 2 of 8 |

257 of the 307 groups are more than 25 per cent above the rate their figures were fitted to; 298
are above 10 per cent.

The dual-mode case is the sharpest. The Class 99's electric and diesel modes currently imply
10,778 and 10,495 Wh per kilometre at the rail, so they agree within 2.7 per cent at cruise. But
the electric mode's acceleration is charged at `base x cal` per hour, which implies 1.29 MW at
the rail against a 6,170 kW rating: 4.8 times undercharged whenever it accelerates hard. No pair
of single values can satisfy both the cruise invariant and the rated-output invariant.

## 6. The basis of each sector's figures

The mismatch depends on what each sector's figure represents:

| sector | figure as derived | is it the quantity the engine reads? |
|---|---|---|
| rail diesel and electric | full-output rate x a fleet duty factor | no: it is a service average |
| steam rail | the coal sheet's figure at about half maximum speed | no: it is a test condition at part speed |
| steam tram | a fitted service average per mile | no: it is a service average |
| road | measured miles per gallon, pounds per mile, kWh per car-mile | no: road-test figures are service averages |
| water | rated power x a load factor / speed | no: the load factor is an average-power ratio |
| air | a sector burn converted to cruise by a climb-and-taxi correction | yes: it is a cruise rate |

Air is the one sector whose figures already measure what the engine reads. Its current charge is
also close to the sector average by accident: the engine's acceleration term, about 13 per cent
on a 2,000 km sector, approximates the climb correction that was removed from the figure.

## 7. Options examined

**(A) Recalibrate `fuel_per_km` per class to the service total**, using
`base = M / (1 + s)`. It makes the total charge over the fitted service equal the measurement.
It does not make the cruise and acceleration components right; the class is then wrong on any
other service of the same stock (a Class 170 needs a duty of about 0.42 at 3 km stops, 0.56 at
10 km and 0.88 at 80 km); the field becomes a fitting constant rather than a physical rate; and
on a dual-mode pair the different shares pull the modes about 12 per cent apart. A trial run
over 307 rail class groups, using type-typical stop spacings as placeholders, produced 588 target
rows with a median ratio of 0.74 to the current figures, range 0.19 to 1.87.

**(B) Charge the work done.** Replace the part-load factor `v / vmax_phys` with the actual power
fraction `P_used / P_available(v)`, keeping `base x cal = R`. The charge per kilometre then
becomes `R x F(v) / P_rated`, which is the work done multiplied by the fuel per joule at rated
output; acceleration is the case `P_used = P_available`; gradients enter through `F`; the
dual-mode invariant holds by construction.

This is physically correct for rail and road traction, and it fails elsewhere:

- it makes fuel proportional to the engine's resistance model. The engine models resistance as
  `fr x m x g + cf x v²`. `air_resistance` is set on 71 of 2,391 rail vehicle sections, and the
  track default `cf = 1.6` gives 12 kN for a Class 390 at 225 km/h against roughly 30 kN real;
- water has no hull resistance model: a 10,000 t ship at 10.3 m/s gets about 101 kN from the
  model against roughly 400 kN real, so ships would be undercharged about four times;
- air has no induced-drag term: the default `cf = 1.0` gives about 53 kN for a 70 t airliner at
  230 m/s against about 40 kN cruise drag, and low-speed and climb flight would be undercharged;
- steam coal is not proportional to work: part-load efficiency falls and the fire has fixed
  losses, so light running and standing would be undercharged;
- there is no idle or auxiliary term anywhere, so slow running and shunting would be charged
  almost nothing. A Class 66 at a steady 5 km/h would be charged about 5.4 litres an hour against
  an idle figure of roughly 10-15 [ESTIMATE].

**(C) Charge the field flat.** Remove the full-power branch and charge `fuel_per_km` per kilometre
unconditionally. The field then means one thing, the service average, and every rail, road and
water figure becomes correct as written with no recalibration. Air and steam would need re-basing
to service averages (air from cruise by adding the climb, steam from its half-speed test
condition). The cost is the loss of any penalty for gradients, overload or stop-start work.

**(D) Two fields per mode**, an ordinary-running rate and a rated-output rate. This needs a test
of when a vehicle is at full power, which requires the demand and therefore the resistance model,
so it inherits option (B)'s dependency.

## 8. Constraints on any solution

1. The engine is a separate repository. A proposed change must be specified, not applied, from
   the pakset workspace.
2. `fuel_per_km` is a descriptor field loaded from the pak, not savegame state. Changing it does
   not break a save's structure, but it changes the operating cost of every vehicle, so the
   effect on an existing game's economy must be stated.
3. The charge function runs per vehicle per kilometre and already performs a cubic solve for
   `calc_max_physical_speed`; any replacement must not be materially more expensive.
4. The pakset has about 1,924 fuelled objects in six sectors. A solution that requires a new
   measured quantity per object must say where that quantity comes from.
5. The engine's resistance fields are under-populated: `air_resistance` on 3 per cent of rail
   sections, `rolling_resistance` on most. A solution that depends on them must include their
   calibration, or state the error.
6. The pakset's design goals are economic and historical realism and emergent networks. A model
   that makes shunting, slow running or heavy freight free or nearly free conflicts with them.
7. Existing measurements are per-service or per-sector figures. Direct measurement of the
   rated-output fuel rate exists only through the parameter chain (power, brake-specific
   consumption, efficiency), which is itself an estimate for most classes.

## 9. Acceptance criteria

A proposed model is acceptable only if it satisfies all of these, and states the tolerance for
each:

1. **One meaning.** `fuel_per_km` measures one defined quantity, stated in the engine's
   documentation and in the pakset's, and every object's value measures it.
2. **Anchor agreement.** Over each class's reference service, the charge reproduces the measured
   consumption within the stated tolerance.
3. **Service independence.** A class that works more than one service is not systematically out
   by more than the tolerance on any of them, or the residual is quantified and accepted.
4. **Mode work.** The modes of a multi-mode vehicle imply the same rail energy at the same
   operating point, and differ in source energy only by the stated efficiency chain.
5. **Load and gradient.** The effect of gross mass and gradient is either modelled, or excluded
   with a stated bound.
6. **Sector coverage.** Rail, road, water, air and steam each have a stated error against their
   own evidence. A model that is right for one sector and wrong for another by an unstated factor
   is not acceptable.
7. **Idle and auxiliary.** Standing, shunting and very slow running are charged at a stated rate,
   or the omission is quantified.
8. **No hidden parameter.** Every input is a `.dat` field or derived from one; no constant is
   introduced without a stated derivation.
9. **Recalibration is reproducible.** A script derives every new value from the model and the
   evidence, with the gates in section 12.
10. **Migration.** The transition from the current figures to the new ones can be made in stages
    that each leave the pakset in a usable state, or the single step is justified.

## 10. Questions to answer

1. Which quantity should the field represent, and why that one rather than the others?
2. If a second quantity is needed, should it be a new `.dat` field, derived from `power` and an
   efficiency, or a per-waytype constant? State the consequence of each.
3. If a hard-work term is kept, how should demand be measured, and what does that cost?
4. Should the model be one rule for all sectors or one per energy converter, and on what
   principle is that choice made? A diesel-electric locomotive, a steam engine, a ship's hull and
   an aircraft wing do not share a part-load law.
5. How should idle and auxiliary load be represented?
6. What should happen to the existing figures: which are reused unchanged, which are re-derived,
   and by what method?
7. What tolerance is defensible for each criterion, given that the measured anchors themselves
   scatter by 10 to 30 per cent?
8. Can the pakset be left coherent with no engine change at all, and if so at what cost?

## 11. Deliverables

1. A short options paper: the candidate models, their predicted error by sector, and a
   recommendation with reasons.
2. For the recommended model: a precise specification — fields, formulas, defaults for omitted
   fields, edge cases (speed zero, cut-off, multi-mode, mode switching, standing), and the
   behaviour if a field is missing.
3. The recalibration method: the inputs, the formula, the evidence grade for each input, and the
   gates.
4. A risk register: every consequence of the change, with its magnitude, and what would detect it.
5. A statement of what cannot be made coherent and why.

## 12. Gates any applied change must pass

1. `py -3 New/ai/validate_evidence.py <targets.csv> --require-differentiation` reports no errors.
2. `py -3 New/ai/cost-balancing/dat_pass.py <targets.csv>` matches every section in a dry run.
3. The class table's ratio column lies within the range the model predicts for every class.
4. `make trains` and the map-generation smoke test pass after compilation.
5. The measured comparison is re-run and reported per class.

## 13. References

In the pakset workspace, `New/ai/`:

- `fuel-consumption.md` — the field definitions and the current calibration rule.
- `fuel/rail-class-audit.md` — the charge law, the measured anchors, the stop-spacing sweep and
  the refit formula.
- `fuel/rail-scope.md` — the overcharge per class and the counts by type.
- `fuel/rail.md`, `fuel/rail-derivation.md` — the rail figures and their derivation.
- `fuel/steam.md`, `fuel/steam-tram.md` — the steam basis.
- `fuel/road.md`, `fuel/road-derivation.md` — the road basis.
- `fuel/water.md`, `fuel/water-derivation.md` — the water basis.
- `fuel/air.md`, `fuel/air-derivation.md` — the air basis.
- `consistency-anomalies.md` — the anomaly register; A1 is this problem, A2 is the charge law.
- `simutrans-extended-sources/ai/known-bugs.md` — the engine-side registry of open engine defects
  and engine-side open questions.
- `evidence-standards.md` — the field register and the target-row schema.
- `fuel/rail_audit.py`, `fuel/rail_scope.py` — the reproducible measurement tools.

In the engine workspace:

- `vehicle/vehicle.cc`, `vehicle_t::calc_fuel_consumption`.
- `convoy.cc`, `convoy_t::calc_max_physical_speed` and the resistance summary.
- `descriptor/vehicle_desc.h`, `get_power_force_ratio`, `get_air_default`, `get_rolling_default`.
