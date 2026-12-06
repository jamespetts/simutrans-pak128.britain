---
status: draft
verified: external sources read 2026-12-04; New working tree read only 2026-12-04
---
# Transmission losses: application to the pakset

**Covers**: the current `fuel_per_kwh` values and the boundary each one actually represents, the
declared and effective power of the classes used in the acceleration benchmarks, and the findings
that follow for the next balancing pass. It is the application half of
[transmission-losses](transmission-losses.md); the efficiency evidence, boundaries and sources are
there.

This document changes no `.dat`, `.tab` or `config/` value.

## 1. Current values and their boundaries

The 2026-12-03 pass ([pass-2026-12-03](../fuel/pass-2026-12-03.md)) wrote these `fuel_per_kwh`
values. They are reproduced here as the current state, not as approved values.

| Class | `fuel_per_kwh` | Implied efficiency | Boundary the value actually represents |
|---|---:|---:|---|
| 25 kV AC, 1990 or later | 1,316 Wh/kWh | 0.760 | Pantograph to wheel; at or near the including-auxiliaries boundary, but the RSSB source does not state whether the 6.7 MW includes the auxiliary load |
| 25 kV AC, before 1990 | 1,282 | 0.780 | Pantograph to wheel, traction only (estimate) |
| DC, 1990 or later | 1,136 | 0.880 | Shoe to wheel, traction only |
| DC, 1930-1989 | 1,389 | 0.720 | Shoe to wheel, stop-start duty average |
| DC, before 1930 | 1,250 | 0.800 | Shoe to wheel, traction only |
| Tram, before 1990 | 1,389 | 0.720 | Pantograph to wheel, duty average |
| Tram, 1990 or later | 1,282 | 0.780 | Estimate; consistent with a 0.87 traction-only chain × 0.90 auxiliaries, but the derivation does not state the boundary |
| Trolleybus, before 1960 | 1,389 Wh per wheel-kWh; 1,111 Wh per motor-output kWh | 0.720 at the wheel; 0.80 service calibration | Trolley pole to wheel, duty average; the engine field is per motor output, so the wheel value is multiplied by the 0.80 service calibration. The 1949 Sunbeam road test supports the 0.80; see [fuel/trolleybus-electrification](../fuel/trolleybus-electrification.md). |

The table shows the boundary inconsistency. The modern AC value is at or near the
including-auxiliaries boundary; the modern tram value is an estimate consistent with an
including-auxiliaries chain, but the derivation does not state the boundary; the DC and pre-1990
values are traction-only or duty averages. The engine charges `aux_fuel_per_hour` on every one of
these modes. A single `fuel_per_kwh` column therefore cannot be compared across the rows without
stating which convention each row uses.

## 2. Declared and effective power of the benchmark classes

These are the `.dat` values in the checked-out tree. `[CODE New working tree @ 2026-12-04]` The
effective figure is `power × gear / 100`; it is not the published at-rail figure.

| Class | Declared `power` | `gear` | Effective power | Published at-rail or at-wheel figure | Benchmark consequence |
|---|---:|---:|---:|---:|---|
| Class 43 power car | 1,678 kW | 50 | 839 kW per car; 1,678 kW for two | No primary at-rail rating used; the engine rating is 1,678 kW and the benchmark time is the test | A 2+7 HST at 1,678 kW effective will not reproduce 0-100 mph in 195 s |
| Class 390 motor car | 855 kW | 80 | 684 kW per car; 4,104 kW for six | 5,100 kW at rail for the nine-car unit | 0-60 mph in 66 s is a direct test of the 996 kW shortfall |
| Class 91 | 4,700 kW | 80 | 3,760 kW | 4,700 kW at rail | The 0.21 m/s² planning rate is a test of the 940 kW shortfall |
| Class 800/801 power car | 904 kW electric | 80 | 723 kW per car | About 1,000 kW per car at wheel in electric mode (Rail Engineer 2019) | A five-car set at 2,169 kW will not reproduce the published Azuma run |
| Class 99 | 6,170 kW electric; 1,790 kW diesel | 80; 50 | 4,936 kW; 895 kW | 6,170 kW at wheel; 1,521 kW at rail after 0.85 transmission | The loaded 80 km/h test already fails in diesel mode at 68.43 km/h |

The benchmark times are sensitive to these multipliers. A benchmark that passes with a `gear` of
50 or 80 is not a test of the published vehicle; it is a test of a different vehicle. This is why
the benchmarks belong in the same gate as the effective-power check, not in a separate
documentation note.

## 3. Findings

1. **The modern AC value 0.76 is at or near the including-auxiliaries boundary.** The traction-only
   band is 0.84-0.87. The RSSB report does not state whether the 6.7 MW includes the auxiliary
   load, so the double count is possible, not proven. The next pass must establish the boundary
   from the source or a direct measurement, then either use the traction-only figure or set the
   auxiliary rate to zero and state that the auxiliary is inside `fuel_per_kwh`.
2. **The DC era ordering is inverted.** The pre-1930 value 0.80 is above the 1930-1989 value 0.72.
   The pre-1930 chain is 0.72-0.78; the 1930-1989 rated-speed chain is 0.77-0.82, and only the
   stop-start average is 0.65-0.75. The values are estimates and the ordering should be reversed or
   the duty should be stated on each row.
3. **The diesel figures are estimates, not measurements.** The IMechE 10% loss gives 0.90 at rated
   output before the hotel load; the EMD power division and component losses give about 0.80
   including auxiliaries. The pakset values 0.85, 0.82 and 0.88 are inside those bands, but none is
   a measurement and none has a physical register row.
4. **The fuel-cell value 0.40 is a full-load figure.** The measured peak system efficiency is
   0.60-0.64 DC, and 0.48-0.55 tank-to-wheel at peak. The value is not wrong at full load, but the
   load condition must be recorded.
5. **The battery treatment is consistent.** Battery-to-wheel 0.85 and the separate 0.85 round-trip
   division give 0.72 grid-to-wheel, inside the measured 0.60-0.73 band.
6. **The maglev value is a 200 km/h block-section value.** At converter output the same point is
   0.62, and the maximum at 480 km/h is 0.87. Applying 0.85 at every speed and at every boundary
   does not represent the machine.

## Open questions

- Which boundary does the Class 390 6.7 MW figure use? The RSSB report does not state whether the
  auxiliary load is inside it. A direct measurement on the same run would settle it.
- Should the modern AC `fuel_per_kwh` be the traction-only 0.84-0.87 with the measured auxiliary
  rate, or the including-auxiliaries 0.76-0.80 with the auxiliary rate set to zero?
- Does the pre-1930 value 0.80 represent a rated-speed chain or a duty average? The evidence in
  [transmission-losses](transmission-losses.md) supports 0.72-0.78 at rated speed.
