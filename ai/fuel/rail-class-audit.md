---
status: draft
verified: New working tree @ b5127b02f plus the 2026-12-03 audit changes; simutrans-extended
  ex-15 working tree, 2026-12-03
---
# Fuel consumption: rail class audit and journey harness

**Covers**: the 587 fuelled non-steam rail vehicle objects in `New/`, the charge law of
`vehicle_t::calc_fuel_consumption`, and the journey harness that evaluates that charge against
measured fleet consumption. The applied figures and their derivation are in [fuel/rail](rail.md);
the per-rating derivation is in [rail-derivation](rail-derivation.md). The register entries this
document answers are A1, A3 and A12 in
[consistency-anomalies](../consistency-anomalies.md).

The audit tool is [rail_audit.py](rail_audit.py); its per-object output is
[rail-class-audit.csv](rail-class-audit.csv). Run `py -3 New/ai/fuel/rail_audit.py --cases` to
reproduce the case table below.

## 1. Result

The fleet carries exactly two duty factors, not a class calibration: 0.60 for electric traction
on `track`, 1.00 for trams, 0.85 for diesel, and 0.60 for the hydrogen maglev. Every one of the
587 objects resolves to a documented efficiency or brake-specific consumption once its applied
duty is fixed. The fleet has no class values to audit.

The charge law itself is intentional and needs no change. What is wrong is the criterion by which
the duty factors were fitted: they were derived as the ratio of the full-output rate to measured
consumption, which sets `fuel_per_km` to approximately the measured average and ignores the
engine's full-power branch. The engine also charges that branch while a convoy accelerates, so
the total charge is the fitted flat rate multiplied by one plus the acceleration share. Where the
fitted rate is at the measured average, that is an overcharge equal to the acceleration share; the
share is small for long-distance services and large for stop-start services.

Measured against the anchors the figures were fitted to:

| case | stop spacing | total charge / measured |
|---|---:|---:|
| Class 170 3-car | 3 km | 2.04 |
| Class 170 3-car | 80 km | 0.96 |
| Blackpool Centenary tram | 0.5 km | 2.01 |
| Class 390 9-car | 80 km | 1.26 |

Fitting properly is a per-class calculation with three inputs: the measured or derived
consumption, the stop spacing of the intended service, and the gross train mass for a freight
class. Section 4 gives the formula and section 6 the procedure.

## 2. The fleet the audit measured

`New/` contains 2,517 rail vehicle objects. 587 carry both `power` and `fuel_per_km`: 383
electric, 182 diesel and 22 hydrogen maglev. The rest are steam (390, in [steam](steam.md)),
horse-drawn (15), or unpowered (carriages, wagons and trailer cars, which take `fuel_per_km=0`).

| engine | applied duty | objects | note |
|---|---:|---:|---|
| electric, `track` and narrow gauge | 0.60 | 323 | the fleet average |
| electric, `tram_track` | 1.00 | 60 | fitted to the flat charge only; see A12 |
| diesel | 0.85 | 182 | the fleet average |
| hydrogen maglev | 0.60 | 22 | times 0.85 linear-motor and 0.50 fuel-cell efficiency |

### The parameter check

Write the specific-energy ratio

    R = fuel_per_km x calibration_speed / (power x 1000)

For an electric object R = duty / eta; for a diesel object R = duty x BSFC / 835. Solving for the
parameter with the duty fixed recovers what the derivation used. Every electric object resolves
to eta in {0.76, 0.78, 0.80, 0.85, 0.88} and every diesel object to a brake-specific consumption
in {195, 200, 205, 210, 215, 228, 230, 235} g/kWh, within the rounding of an integer
`fuel_per_km`. There are no exceptions after the 2026-12-03 corrections to the Class 88 and the
Class 374.

The check is sensitive to exactly the defect it is for. An object whose `power` and
`fuel_per_km` were derived from different ratings resolves to a parameter outside both sets: the
Class 374 power cars resolved to eta 0.475 before the correction, and the Class 88 to eta 0.501.

## 3. The engine's charge law (intended design)

`vehicle_t::calc_fuel_consumption` (`vehicle/vehicle.cc`) computes, per vehicle and per
kilometre:

    base = fuel_per_km                       (at calibration_speed, full output)
    cal  = calibration_speed

    if v >= vmax_phys or v < v_soll:         charge per km = base x cal / v
    else:                                    charge per km = base x cal / max(vmax_phys, 1)

`vmax_phys` is the consist's maximum physical speed: the slower of the slowest vehicle's speed
limit and the speed at which traction power equals resistance. `v_soll` is the convoy's current
target speed. In the second branch the actual speed is floored at `cut_off_speed` before the
division, so at a steady cruise above that speed the two speed terms cancel and the charge per
kilometre is `base x cal / vmax_phys`.

This is deliberate. Both branches arrived with the fuel system itself in `ce30792ba7`
(2026-06-23), and the code comments state the intent: the first branch adjusts for speed
"assuming maximum power output", the second "for power output if not accelerating". The design is
a two-branch approximation with one tuning parameter, `fuel_per_km`; it is not a defect, and an
earlier note in the anomaly register that treated it as one was corrected on 2026-12-03
([engine-bugs](../engine-bugs.md), "Checked and not defects").

What the law means for the pakset, written as the total charge over a journey:

    total charge = base x distance + base x cal x t_accel

where `t_accel` is the time spent accelerating. With `calibration_speed` set to the vehicle's own
maximum speed, as the pakset does, the cruise term is exactly `base` per kilometre. The second
term is the design's "hard work" component: it charges the full-output rate for the time the
convoy spends at full power.

Three properties of the design matter when a figure is fitted:

1. **The cruise charge does not depend on the actual cruise speed** or on the gross mass. The
   only path for mass is `vmax_phys`, and that path is active only when the train is
   power-limited.
2. **A convoy limited by a slow vehicle is charged more.** A Class 90 (calibration 177 km/h) on
   120 km/h wagons is charged 16,210 x 177 / 120 = 23,910 Wh/km, 47 per cent above its own
   figure. This follows from the design's definition of "full power"; a fit for a class must
   therefore use the consist speed the class actually works.
3. **Acceleration is charged at `duty x rated power`, the full-power branch times the duty
   factor.** The physical traction work during acceleration is the full rated power, so a
   `fuel_per_km` below the full-output rate undercharges acceleration while overcharging cruise.
   The two errors are what the duty factor has to balance, and the balance depends on the
   service.

## 4. The charge against measured anchors

The harness evaluates the charge on a simulated service, so the measured anchors can be compared
at the stop spacing each class actually works. The sweep holds the class fixed and varies only
the service.

| case | spacing | engine charge | measured anchor | engine / measured |
|---|---:|---:|---:|---:|
| Class 170 3-car | 3 km | 2,776 mL/km | 1,362 mL/km | 2.04 |
| Class 170 3-car | 10 km | 2,056 mL/km | 1,362 mL/km | 1.51 |
| Class 170 3-car | 20 km | 1,629 mL/km | 1,362 mL/km | 1.20 |
| Class 170 3-car | 80 km | 1,310 mL/km | 1,362 mL/km | 0.96 |
| Blackpool Centenary tram | 0.5 km | 3,013 Wh/km | 1,500 Wh/km | 2.01 |
| Blackpool Centenary tram | 1 km | 2,811 Wh/km | 1,500 Wh/km | 1.87 |
| Class 390 9-car | 1.5 km | 64,688 Wh/km | 16,650 Wh/km | 3.89 |
| Class 390 9-car | 80 km | 21,062 Wh/km | 16,650 Wh/km | 1.26 |

Anchors: Class 170, RSSB T618 at 0.454 litres a vehicle-kilometre; Class 390, RSSB T618 at
1.85 kWh a vehicle-kilometre in service; tram, the UMIST Blackpool Centenary figure. The
Class 390 at a 1.5 km spacing is not a service the class works; it is included to show how the
full-power term grows as the spacing falls.

The pattern is the same for every class: the charge is closest to the measured rate on a
long-distance service and exceeds it by the acceleration share on a stop-start one. The figures
were fitted to a measured sample that is mostly long-distance, so the fit is best there and the
error grows with the stop frequency of the service actually worked. The residual error on a
long-distance service is the difference between the class's own computed/measured ratio and the
chosen fleet factor; the Class 390 is 26 per cent above, because its ratio is 1.80 and the factor
is 0.60, one over 1.667.

### The fitting formula

For a class with measured consumption `M` per kilometre, the `fuel_per_km` that reproduces `M`
over a service of stop spacing `d` is

    fuel_per_km = M / (1 + calibration_speed x t_accel / d)

where `t_accel` is the acceleration time of one stop-start cycle, from rest to the speed the
service reaches, and the speeds and distance are in consistent units (km/h and km, with
`t_accel` in hours). For a unit of several motor cars, `M` and `fuel_per_km` are the sums over
the motor cars, which is how the engine charges.

The same formula inverted is the check on an applied figure: the harness computes `t_accel` from
the consist and the service, and compares the resulting total with the anchor.

## 5. Findings

**F1. The two duty factors are the whole per-class content.** No class's figure was derived from
that class's own measured consumption. The Class 99 and Class 93 are the only classes with a
class-specific derivation (A3), and that derivation is from the diesel mode's power, not from
measured consumption.

**F2. The duty factors were fitted to the flat charge alone.** The 0.60 and 0.85 factors are the
ratio of the full-output rate to measured consumption. That reproduces the measurement only when
the full-power branch contributes nothing, which is true of a long-distance service and false of a
stop-start one. This is a calibration criterion, not an engine defect: the engine charges exactly
what its documented design says it charges.

**F3. The tram figures are a 2.01 times overcharge.** [fuel/rail](rail.md) records that the
Blackpool Centenary "computes at 1,430 Wh/km against 1,500 measured, and applying 0.60 would
understate by 43 per cent". That comparison sets the full-output rate against a measured service
average and ignores the full-power branch, so it should read: the flat rate should be about half
the measurement, and the branch supplies the rest. A duty of 0.50 gives 718 Wh/km and a total of
1,500 Wh/km at a 0.5 km spacing; at 1 km the fitted duty is 0.53. A12 records the decision.

**F4. Heavy electric freight is undercharged because the charge is per vehicle, not per tonne.**
The pakset Class 90 charge of 16,210 Wh/km is the Network Rail CP6 rate for a train of about
500 t gross. At 1,130 t the same rate gives 37,115 Wh/km. A freight class's figure must therefore
be fitted to its intended gross train mass, and a flow of a different mass will be charged
wrongly. This is a limitation of the per-vehicle charge, not an error in the Class 90's figure.

**F5. The speed denominator is not a difficulty measure, by design.** A locomotive limited by
its wagons is charged more per kilometre than the same locomotive at its design speed. The
design intends this as the "full power" condition, so it is not a defect; a fit for a class that
works at a lower consist speed must use that speed, or the class will be charged the penalty
instead of its service rate.

**F6. The diesel 0.85 reproduces its fitted flow.** The Class 66's total charge is 0.99 of the
measured intermodal rate at its own 120 km/h, so the factor is right for the service it was
fitted to once the full-power branch is counted. A diesel recalibration would move 182 objects on
the strength of one measured flow and is not justified by this audit.

**F7. One `fuel_per_km` cannot serve two services.** The Class 170 needs a duty of about 0.42 at
a 3 km spacing, 0.56 at 10 km and 0.88 at 80 km. A class that works several stop patterns will be
right for one of them. The class table must therefore record the intended service, and the fit
should use the pattern the class works most.

## 6. The class refit

The refit is a pakset task and needs no engine change.

1. Build the class table: for each class, the measured or derived consumption `M`, the stop
   spacing `d` of the intended service, the consist speed, and the gross train mass for freight.
2. Compute `t_accel` from the consist and the service (the harness does this).
3. Set `fuel_per_km` from the formula in section 4.
4. Record the inputs and the result in the class table, with the anchor and its source.
5. Re-run the parameter check and the measured comparison.

A12 (the trams) is the first case because its service and its anchor are both unambiguous. For
classes with no measured anchor, `M` comes from the full-output derivation and the duty factor
stays as the estimate; those rows must be marked as such.

A3 (the Class 99 and Class 93 correction) is not affected in its own terms: both modes were
anchored to the same rail power at the calibration condition, and the parameter check confirms
the result. Their totals should be re-checked against the refitted fleet figures once the class
table exists.

### What the refit cannot fix

The refit makes the total charge over the intended service equal the measurement. It does not
make the two components right. `fuel_per_km x calibration_speed` serves the engine as the hourly
rate both at full output (the full-power branch) and at ordinary running (the part-load branch),
so one field cannot be physically correct for both once the vehicle's design speed is below its
power-limited speed:

| calibration basis | cruise | acceleration | total |
|---|---|---|---|
| rated-output rate, uncorrected | too high by `P_rated / P_cruise` | right | too high on stop-start services |
| ordinary-running rate | right | too low by `P_cruise / P_rated` | too low on stop-start services |
| fitted to the measurement (this refit) | - | - | right for the fitted service |

A calibration that is right in both components needs the engine's part-load branch to use the
actual power fraction `P_actual / P_rated` instead of `v / vmax_phys`, with `fuel_per_km` left as
the rated-output rate. That is an engine design decision, not a defect and not part of this refit.

The scoping measurement that decides which classes need the refit is
[rail-scope](rail-scope.md): the overcharge fraction for a class is
`calibration_speed x t_accel / stop_spacing`, which is the ratio of the distance the class covers
while accelerating to the stop spacing.

## Open questions

- Which stop pattern should a class be fitted to when it works more than one? The fit can only
  serve one.
- Should a freight class's figure assume the heaviest flow it is likely to work, or a
  representative one? The CP6 evidence is per gross tonne-mile, so the choice is visible in the
  figure.
- Should the compressed formations of A11 be rescaled before the refit, since the refit's `M` for
  those units depends on the formation?
