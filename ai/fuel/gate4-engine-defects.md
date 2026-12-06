---
status: draft
verified: New working tree @ 2e423538d plus the 2026-12-03 fuel pass; engine ex-15 @ 95dcd9caa5 plus the 2026-12-04 corrections, probe run 2026-12-04
---
# Engine defects exposed by gate 4

**Covers**: the four defects in the checked-out engine that the gate-4 comparative run
([gate4-comparative-checks](gate4-comparative-checks.md)) exposed. All four are now corrected in the
engine working tree; sections 1 to 4 keep each defect as it was found, and section 6 records the
corrections, the post-correction run and the defect that remains. Paths are relative to
`C:\Users\James E. Petts\Documents\Development\Simutrans\simutrans-extended-sources`.

The charge the defects act on is described in the engine note
`ai/ex-15/fuel-consumption-model.md`; the pakset values it converts are in
[consumption-recalibration](consumption-recalibration.md).

## 1. Water medium force uses a speed in the wrong unit

`convoi_t::get_fuel_medium_force` in `simconvoi.cc`, water branch:

```
const float32e8_t v_ref = speed_to_v(reference_speed);
```

`reference_speed` is `desc->get_mode_topspeed(engine_mode)`, in kilometres per hour. `speed_to_v`
expects the internal vehicle speed unit, which is 64/5 times kilometres per hour, so `v_ref` is
12.8 times too small. The displacement hull squares the speed ratio and the non-displacement hull
uses it linearly, so the charge is **163.84 times too high** for `fuel_model` 2 and **12.8 times
too high** for `fuel_model` 3. The error is a constant multiplier at every speed, so it does not
change the speed response: slowing from 24 to 21 knots still saves 23.45 per cent per mile.

Evidence. At 20 km/h and the 2,300 t reference mass the SS Great Western's intended medium force
is `59,990 × 0.9 × 3,600 = 194.4 MN`; `get_fuel_medium_force` returns 31.845 GN, exactly 163.84
times larger. Dividing the propulsive term by 163.84 and keeping the auxiliary share gives
`53,991 + 6,002 = 59,993 g/km`, which is the 60.0 kg/km the gate expects. Raw:
`ai/temp/gate4-raw/calibration-hand-arithmetic.csv` and `calibration-water-law.csv`.

Consequence. Every fuelled water object is charged 164 times its intended fuel. The pakset water
values cannot be validated through the engine until this is fixed. The auxiliary rate is not
affected, because `vehicle_t::get_fuel_aux_rate` multiplies the same field by `fuel_per_km` and
reads it as kilometres per hour, which is correct.

## 2. Aircraft climb uses a speed in the wrong unit

`air_vehicle_t::hop`, the `departing` case, on the transition to `flying`:

```
const float32e8_t cruise_speed = speed_to_v(desc->get_mode_topspeed(mode_index));
const float32e8_t climb_height = cruise_altitude
    + cruise_speed * cruise_speed / (float32e8_t::two * fuel_g_accel);
```

The same unit error applies. For the A320 `cruise_speed` is 17.97 m/s instead of 230.0 m/s, so the
kinetic part of the climb height is 16.5 m instead of 2,697 m and the climb charge is 2.39 km
equivalent instead of 32.01. The 747-400's is 2.60 instead of 38.1.

Consequence. The climb charge is 13 to 15 times too small. On the two air checks this moves the
sector figure by 1.6 and 0.5 per cent, inside the measurements' precision, so it does not affect
the gate result; it does understate every short sector in the game.

## 3. The distance-share cap loses work when a frame moves less than a step

`vehicle_t::calc_fuel_consumption`:

```
const float32e8_t distance_share = fl_min(float32e8_t::one, travelled / step_distance);
```

`travelled` is the whole number of steps `do_drive` moved this call; `step_distance` is
`meters_to_steps(fuel_step.distance)` for the *same* call. `calc_move` sets the work for the
frame, but `do_drive` moves only whole steps, so a frame in which the step count rounds down
charges a fraction of its work, and a frame in which accumulated steps exceed one frame's distance
charges no more than one frame's work. The remainder of the work is never carried.

Measured loss, from the ratio of booked to the arithmetic charge on a steady run:

| Speed | Loss |
|---:|---:|
| 900 km/h (air) | 0.2% |
| 225 km/h (rail) | 0.6% |
| 90 km/h (rail) | 1.9% |
| 20 km/h (ship) | 10% |
| 9.7 km/h (tram) | 14% |

Consequence. Slow vehicles are systematically undercharged. The effect is the engine's rounding,
not a pakset value, and it is part of why the Dewsbury tram reads 1,291 g/km.

## 4. A braking frame cannot produce a negative charge

`vehicle_t::add_fuel_remainder` clamps `milli < 0` to zero. A braking frame's charge is
`sfc × (0 − regen × braking_work) / 3.6e6 + aux × dt / 3600`; when the regenerative credit exceeds
the frame's auxiliary charge the whole frame books zero, so the credit is discarded rather than
carried to the next frame.

Measured effect, as booked divided by the arithmetic charge: 1.207 for the Class 357 at 3 km stops
and 1.060 for the Class 390 at 80 km stops. The declared 35 per cent recovery is therefore not
realised in full on stop-start duties.

## 5. What would change if each were fixed

| Defect | Checks that would move | Direction |
|---|---|---|
| 1. Water speed unit | 16 | 7,682.8 kg/km to 60.0 before the distance cap; ratio 128 to about 0.99 against the crossing |
| 2. Air climb unit | 17, 18 | +1.6% and +0.5% on the sector figure |
| 3. Distance-share cap | all, most at low speed | +0.2% to +14% |
| 4. Negative-charge clamp | 3, 4, 5 | −1% to −17% on stop-start checks |

None of these is a pakset value, and none of the four is caused by the 2026-12-03 pakset pass.

## 6. The corrections and the run that verifies them

The engine working tree now converts the water reference speed with `kmh_to_speed` before squaring,
converts the aircraft cruise speed the same way, uses `travelled / step_distance` without a cap and
carries the sub-step remainder, and stores a signed `fuel_remainder_milli[]` so a braking frame's
credit offsets later charges. The probe was rebuilt against the corrected engine and re-run on
2026-12-04.

| Check | Before | After | Effect |
|---|---:|---:|---|
| 16, SS Great Western at 20 km/h | 7,682.8 kg/km (140.2) | 58.36 kg/km (1.065) | the pakset water values are right; the unit was the whole error |
| 14, 40-tonne lorry, 85 km/h | 628.3 mL/km (1.690) | 445.5 mL/km (1.199) | engine corrections plus the physical road drag; 0.994 steady once both the tractor and the trailer are read, 0.913 while only the tractor is |
| 5, Class 390, 80 km stops | 15,996 Wh/km (0.961) | 8,800.5 Wh/km (0.529) | the regen credit is now booked; the model no longer matches the service average |
| 3, Class 357, 3 km stops | 14,656 Wh/km (1.553) | 14,334.4 Wh/km (1.518) | little change |

Every check's `charge_ratio` (booked divided by the harness's arithmetic) is 1.000 to 1.03 except
the three stop-start electric rows, 3, 4 and 5, which read 1.13 to 1.25 because the leg ends with an
unconsumed regenerative credit. The remaining gaps are the model, not a booking error. Three of the
eighteen checks pass.

**The defect that remains: rail drag.** `convoy.cc` sets `adverse_summary_t::cf` from the leading
vehicle only, in `adverse_summary_t::add_vehicle(const vehicle_desc_t &b, bool is_leading)`. A
coach's `air_resistance` is therefore read by nothing. The pakset's physical drag table can be
written for vehicles that lead a fixed formation, such as a road tractor, but not for a locomotive
whose train length varies. Checks 5 and 6, the two high-speed electric services, are the two that
halved. The engine needs either an accumulation of a leading drag plus a per-trailing-vehicle
increment, or a documented rule that the leading object's value is a whole-train total. The pakset
must not invent the second: the whole-train drag is a property of the formation, not of the
locomotive.
