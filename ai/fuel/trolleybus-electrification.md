---
status: draft
verified: New working tree @ 2026-12-04, trolleybus probe run; engine ex-15 working tree @ 95dcd9caa5
---
# Trolleybus electrification

**Covers**: the 64 road-electric trolleybus modes in `New/bus/`, their `power`, `gear`,
`fuel_per_kwh` and `aux_fuel_per_hour` values, the measured consumption and acceleration
evidence, and the output-boundary value that the engine's transmission rule requires. The
general road fuel derivation is in [road-derivation](road-derivation.md); the transmission
efficiency bands are in [transmission-losses](../objects/transmission-losses.md); the engine
rule is in [verification-protocol](../verification-protocol.md) section 4.2.

A **trolleybus** is a road passenger vehicle that draws electric power from overhead wires
through a trolley pole. The **trolley-pole-to-wheel boundary** is the current collector at the
wires to the tyre contact. **Motor output** is the mechanical output at the traction-motor shaft,
before the final drive. The **output boundary** is the engine or motor shaft at which
`fuel_per_kwh` is defined. A **service calibration** is the fraction of the published motor
rating that the game uses for movement, chosen so the built engine reproduces the vehicle's
in-service acceleration rather than its short-term maximum.

## 1. The class values

All 64 trolleybus modes share one published motor rating per object and one `gear` value:

| Field | Value | Meaning |
|---|---:|---|
| `fuel_per_kwh` (measured, per wheel-kWh) | 1,389 Wh per wheel-kWh | the measured wire energy per wheel-kilowatt-hour at the trolley-pole-to-wheel boundary; the reciprocal of the 0.72 trolley-pole-to-wheel efficiency |
| `gear` | 80 per cent | the service calibration: the game uses 80 per cent of the published motor rating for movement |
| `aux_fuel_per_hour` | 4,000 Wh/h | saloon lighting, windscreen and saloon heating, and the compressor; no engine idle |

The engine field is per motor-output kWh, so the value written to `fuel_per_kwh` is 1,111; section
2 gives the arithmetic.

The 1,389 Wh per wheel-kWh is the class value in [road-derivation](road-derivation.md) section 2: the
1920s and early 1930s undertaking returns give 1.65 to 1.69 units per car-mile, about
1,025 to 1,050 Wh/km, and the large 1930s London fleet gives 2.75 units per car-mile at the
substation, about 1,709 Wh/km. The Karrier E6 row applies 1,150 Wh/km, the value used by
comparative check 13. The 1,389 Wh per wheel-kWh is the reciprocal of 0.72, the central
trolley-pole-to-wheel efficiency for the class in
[transmission-losses](../objects/transmission-losses.md): the pre-1960 band is 0.70 to 0.78,
and 0.72 is the duty average that the 1930s rheostatic controller produces over a stop-start
cycle.

The published `power` values are the traction-motor ratings. The period sources state the rating
basis as the **one-hour rating**, not a continuous rating:

- *The Commercial Motor*, 10 February 1933: a Sunbeam trolleybus motor gives 75 hp at the
  one-hour rating at 1,020 rpm, 130 A at 500 V, and 90 hp at 600 V.
- *The Commercial Motor*, 24 December 1937: the Belfast Sunbeam-B.T.H. MS2 motor is 95 hp at the
  one-hour rating, with a 9.33 to 1 worm final drive.
- *The Commercial Motor*, 29 April 1949, Road Test No. 370: the Sunbeam F4.SD motor is 115 hp at
  the one-hour rating, 173 A at 550 V, with a 9.67 to 1 worm final drive.
- *The Commercial Motor*, 9 February 1934: the Leyland-G.E.C. range uses 65 bhp and 80 bhp
  motors and an 8-in-centre worm final drive.

The one-hour rating is a short-term rating. A trolleybus in service does not accelerate at the
one-hour rating continuously, and the maker can limit the rate through the circuit-breaker
setting. The 80 per cent service calibration represents that in-service fraction. It is not a
literal transmission efficiency: a trolleybus worm final drive is a mechanical component, and
the `gear` field carries the combined service calibration, as
[physical-register.csv](../physical-register.csv) records.

## 2. The engine's transmission rule

`vehicle_desc_t::get_transmission_factor(mode)` returns `gear × power_output_ratio` in 64ths.
For a mode with a direct `fuel_per_kwh`, `vehicle_t::calc_fuel_consumption` divides the rail or
wheel work by that factor before multiplying by the specific consumption. The field is therefore
per **motor-output kWh**, not per wheel-kWh. The full rule and the diesel arithmetic are in
[verification-protocol](../verification-protocol.md) section 4.2.

For a trolleybus the movement factor is `0.80 × 1.00 = 0.80`. The output-boundary value that
preserves the measured wire-to-wheel charge is:

```
fuel_per_kwh(output) = fuel_per_kwh(wheel) × transmission
                     = 1,389 × 0.80
                     = 1,111.2 Wh per motor-output kWh, rounded to 1,111
```

The charge per wheel-kWh is then `1,111 / 0.80 = 1,389 Wh`, the measured value. All 64
trolleybus modes carry 1,111; the target rows are
[trolleybus-transmission-targets.csv](trolleybus-transmission-targets.csv), and the single-object
test record is [trolleybus-transmission-test.csv](trolleybus-transmission-test.csv).

## 3. The acceleration evidence

The strongest period acceleration measurement found is Road Test No. 370 in *The Commercial
Motor*, 29 April 1949, page 332. The test vehicle is a Sunbeam F4.SD long-wheelbase, 8-ft-wide
single-decker chassis with a 115 hp motor at the one-hour rating and a 9.67 to 1 worm final
drive. The test weights are:

| Item | Tons | Cwt | Qrs |
|---|---:|---:|---:|
| Chassis and resistances | 4 | 0 | 3 |
| Load | 5 | 16 | 3 |
| Driver, observers, etc. | 0 | 7 | 2 |
| **Gross as tested** | **10** | **5** | **0** |

The gross mass is 10.25 t. The measured acceleration is 0-20 mph in 6.4 s and 0-30 mph in
20.7 s, with 10-20 mph in 4.4 s and 10-30 mph in 18.7 s. The article states that "the
acceleration rate could be greater, according to the setting of the circuit breakers, but the
maker has put passenger comfort before high performance". The 6.4 s and 20.7 s are therefore
upper bounds on the full-power times: the real vehicle could accelerate faster at a different
circuit-breaker setting. The benchmark rows are in
[acceleration-benchmarks.csv](acceleration-benchmarks.csv).

The built-engine test uses `sunbeam-s7`, which carries an 86 kW motor, the same rating as the
115 hp test vehicle within rounding, and a 10.1 t tare. A 0.15 t payload brings the consist to
the test's 10.25 t gross. The
test cases are in `calibration_probe.h` as `TROLLEY20` and `TROLLEY30`; the source is the 1949
road test.

| Case | `gear` | Model 0-20 mph | Published 0-20 mph | Ratio | Model 0-30 mph | Published 0-30 mph | Ratio |
|---|---:|---:|---:|---:|---:|---:|---:|
| Service calibration | 80 | 6.592 s | 6.4 s | 1.030 | 16.260 s | 20.7 s | 0.786 |
| Full motor rating | 100 | 5.054 s | 6.4 s | 0.790 | 12.305 s | 20.7 s | 0.594 |

The 80 per cent service calibration reproduces the published 0-20 mph time to 3 per cent. The
100 per cent rating is 21 per cent faster than the published time. Because the published time is
comfort-limited, the real full-power time is shorter than 6.4 s; the 100 per cent model is a
plausible full-power time, while the 80 per cent model is the in-service time. The 0-30 mph
published time is much longer than either model because the real controller limits acceleration
at higher speed; the engine's constant-power law cannot express that controller curve. The
0-30 mph mismatch is a model limitation, not a reason to change the service calibration.

The test therefore supports keeping `gear=80`. It is the value that reproduces the service
acceleration the pakset models.

## 4. The fuel test

Comparative [check 13](gate4-comparative-checks.md) runs the Karrier E6 over a 0.4 km stop cycle
at 48 km/h with a 2.1 t payload (30 passengers at 70 kg) and compares the charge with the
1,150 Wh/km measured figure. After the output-boundary migration the model charges:

| Term | Value |
|---|---:|
| Mechanical work | 0.9419 kWh/km |
| Specific consumption at the wheel | 1,389 Wh/kWh |
| Work charge | 1,308.0 Wh/km |
| Auxiliary at 4,000 Wh/h and 34.9 km/h | 114.7 Wh/km |
| Booked after the engine's step rounding | 1,436.8 Wh/km |
| Measurement | 1,150 Wh/km |
| Ratio | 1.249 |

The gate target for check 13 is 1.14 with a plus or minus 10 per cent band, so the model is
inside the band at 1.249. The residual is the stop-cycle work, not the specific consumption:
the model's work is 0.9419 kWh/km, while the measurement implies 0.828 kWh/km at 1,389 Wh per
wheel-kWh. The measured 1,150 Wh/km is an undertaking return over a 0.4 km stop cycle; the
model's cycle is harsher than the average the return represents. Changing the measured 1,389 to
fit the duty would violate the absolute rule in `AGENTS.md`.

If the field carried 1,389 per motor-output kWh, the same run would book 1,765.6 Wh/km, a ratio
of 1.535, because the engine divides the wheel work by 0.80 and the 1,389 already contains that
factor. The 1,111 value is the correction; the specific consumption itself is unchanged.

## 5. Decision and applied values

1. Keep `gear=80` on the trolleybus class. The 1949 service-acceleration match is the
   acceleration-benchmark evidence for the value, and the physical register records it as a
   service calibration.
2. All 64 trolleybus modes carry `fuel_per_kwh=1111`. The target rows are
   [trolleybus-transmission-targets.csv](trolleybus-transmission-targets.csv); the class
   arithmetic is the same for every object.
3. Check 13 uses the Karrier E6 at 1,111 and the probe result is in section 4.
4. Keep the 4,000 Wh/h auxiliary. It is a measured class estimate for the saloon and compressor
   load, not part of the traction specific consumption.
5. Record the 1949 road test in the acceleration benchmark table; it is the only measured
   trolleybus acceleration found.

## Open questions

- What is the continuous rating of the period trolleybus motors as a fraction of the one-hour
  rating? The 80 per cent service calibration is consistent with the 1949 service acceleration,
  but no source states the continuous rating directly.
- What is the mechanical efficiency of the period underslung worm final drive? The 0.95 to 0.99
  band in [transmission-losses](../objects/transmission-losses.md) describes a railway
  traction-motor final drive; a worm drive may be lower, and the 0.72 trolley-pole-to-wheel
  efficiency is the value that the fuel evidence constrains.
- Does the 1949 single-decker body have the same drag area as the pakset double-decker bodies?
  The 0-20 mph comparison is dominated by mass and low-speed resistance, so the body difference
  has little effect there; the 0-30 mph comparison is more sensitive to it.
- Should the engine model a controlled acceleration curve for trolleybuses, rather than the
  constant-power law? The 0-30 mph published time is 21 per cent longer than the 80 per cent
  model and 41 per cent longer than the 100 per cent model.
