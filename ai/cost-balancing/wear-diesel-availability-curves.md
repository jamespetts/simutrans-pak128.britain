---
status: draft
verified: New ex-15 working tree, 2026-11-30; the age points read from
  wear-rows-availability.csv, wear-modern-diesel-availability-research.md and
  wear-rail-traction-availability-research.md
---
# Diesel availability curves

**Covers**: the age points for British diesel locomotives, the availability curve each class
supports, the transferable age slope by generation, and what part of the curve the engine can
represent. It builds on [wear-modern-diesel-availability-research](wear-modern-diesel-availability-research.md)
and [wear-rail-traction-availability-research](wear-rail-traction-availability-research.md).

## Terms

- **Age**: years since the locomotive was new. A rebuild or re-engine does not reset the age for
  this purpose unless the source says it does.
- **Fleet availability**: the share of a homogeneous fleet available at an instant, converted to a
  per-locomotive time share by `field = 100 × (1 − f)`, where `f` is the fleet fraction unavailable.
- **Time-budget availability**: active service hours divided by active service hours plus downtime,
  as defined in [evidence-standards](../evidence-standards.md). It is the engine's field quantity.
- **Curve**: the fitted relation between age and availability for one class.
- **Slope**: the change in availability points a year, from the fitted line.
- **Anchor**: the life stage a point represents: `new`, `mid-life`, `end-of-life` or `fleet-average`.

## The comparable age points

Only points that measure the same quantity can be fitted together. The table records the measure of
each point.

| Class | Year | Age (years) | Value | Measure | Grade | Source |
|---|---:|---:|---:|---|---|---|
| Class 47 | 1965 | 3 | 75 | Fleet availability, 402 locomotives, 25% out of traffic | DERIVED | [wear-report-availability](wear-report-availability.md) |
| Class 47 (EWS) | 1996-2007 | 39.5 (midpoint) | 65 | Average daily fleet availability, "less than 65%" | STATED | modern diesel report |
| Class 50 | 1968-1976 | 0 | 84 | Manufacturer's guarantee, not an outturn | STATED | availability register |
| Class 59/0 | 1986-1987 | 1 | 99.3 | Fleet availability, first year | MEASURED | modern diesel report |
| Class 59/0 | 1986-1996 | 5.5 (midpoint) | 99.8 | Ten-year fleet average | MEASURED | modern diesel report |
| Class 66 | 1998 | 0 | 95 | Guarantee, a floor and forecast, not an outturn | STATED | modern diesel report |
| Class 66 | 2023 | 25 | 92 | Workshop headline availability | STATED | modern diesel report |
| Class 66 (geography) | 2023 | 25 | 70 | The same fleet with the load location counted | STATED | modern diesel report |

The Class 50 84 and Class 60 95 are guarantees at new; they have no second point and are not fitted.
The Class 66 70 is the same age as the 92 and a different measure; it is a lower bound, not a point
on the curve.

## The curves

### Class 47

Two fleet-availability points: 75 at age 3 and 65 at age 39.5. The fitted line is:

```
A(age) = 75.82 - 0.274 × age
```

| Age | 0 | 3 | 7 | 10 | 15 | 20 | 25 | 30 | 35 | 40 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Class 47 | 75.8 | 75.0 | 73.9 | 73.1 | 71.7 | 70.3 | 69.0 | 67.6 | 66.2 | 64.9 |

The first point is a 1965 fleet count, three years after introduction; the second is the EWS fleet
after three decades and deferred overhauls. The line is an ESTIMATE rung 4: two points, one of them
an upper bound ("less than 65").

### Class 66

The guarantee and the 2023 headline give a shallow line:

```
A(age) = 95 - 0.12 × age
```

| Age | 0 | 5 | 10 | 15 | 18 | 20 | 25 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Class 66 | 95.0 | 94.4 | 93.8 | 93.2 | 92.8 | 92.6 | 92.0 | 91.4 |

The 70 geographic figure is not on this line; it is the same fleet at the same age with a different
denominator. The line is an ESTIMATE rung 4: a guarantee is a floor, not an outturn, and the 92 is a
workshop headline.

### Class 59

The first year is a shakedown at 99.3; the ten-year average is 99.8. The curve is flat to slightly
rising, and the honest fit is a constant:

```
A(age) = 99.5
```

with a first-year shakedown of 99.3. The class is the upper anchor of the diesel range. Confidence is
medium for the first ten years and unavailable beyond them: no source read follows the class after
1996.

## The transferable age slope

The two fitted lines give a generation slope:

| Generation | Slope (points a year) | Basis | Confidence |
|---|---:|---|---|
| 1960s diesel (Class 47) | -0.27 | 75 at age 3 to 65 at age 39.5 | low: two points, one an upper bound |
| Modern diesel (Class 66) | -0.12 | 95 guarantee to 92 at age 25 | low: a guarantee and a headline |
| Class 59 generation | 0.00 | 99.3 first year to 99.8 ten-year average | medium for ten years, then unavailable |

The shape, not the level, is what transfers. The absolute level of a time-budget class value comes
from that class's own component budget; the slope adjusts it for age. A 1960s class at age 20 is
about 5 points below its new value; a modern class at age 20 is about 2.4 points below.

## Applying the slope to the time-budget classes

The rail-traction report's D classes are time-budget values, not fleet counts. Their absolute level
is not the fleet curve's level: D4b's 84 and the Class 47's 75 at age 3 are different measures. The
slope is applied only as a relative age adjustment, and the row states the anchor.

| Class | Time-budget point | Anchor age | New-equivalent | At 20 years | At 30 years |
|---|---:|---:|---:|---:|---:|
| D1 Type 1 | 82 | 10 | 84.7 | 79.3 | 76.5 |
| D3 Type 3 | 81 | 12 | 84.3 | 78.8 | 76.1 |
| D4b Type 4 | 84 | 13 | 87.6 | 82.1 | 79.3 |
| D5 Type 5 | 87 | 13 | 90.6 | 85.1 | 82.3 |
| D7 modern Type 5 | 92 (Class 66) | 12 | 93.4 | 91.0 | 89.8 |

The new-equivalent is the curve's intercept after removing the anchor age; it is the value for a new
locomotive of the class. The at-20 and at-30 columns are the same class late in life. The engine's
`starting_availability` takes the new-equivalent when the object represents a new-build class; a
class whose only data are end-of-life takes the end-of-life value as a lower bound, not the starting
value.

## The engine limitation

`vehicle_t::overhaul()` resets `km_since_last_overhaul` and `last_overhaul_month`; the descriptor's
`starting_availability` is static. The engine therefore models a **within-cycle** decline from
`starting_availability` to `minimum_availability`, repeated at every overhaul. It does not model the
**lifetime** decline the curves show across decades and overhauls.

The whole curve is still useful:

- it sets the class value at the right life stage for interpolation;
- it gives the within-cycle endpoints if a start/minimum pair is ever measured;
- it records the lifetime decline as an engine gap for a future `overhauls`-count or age term.

If the lifetime decline is to affect the game, the engine needs a term in
`vehicle_t::get_availability()` that reduces the starting value with the `overhauls` count or with
vehicle age. That is a feature request, not a pakset change; the current pakset can carry only the
flat or within-cycle pair.

## What remains unavailable

- No second age point for the Class 50, 55, 56, 58, 60, 67, 68, 70 or 43. Their curves cannot be
  fitted; they take the generation slope as an interpolation, with a low confidence.
- The Class 59 record ends in 1996. The class's later life is not measured.
- The Class 66 70 geographic figure is a different measure; it bounds the curve from below but is
  not a point on it.
- No source measures the shape of the decline between overhauls, so `availability_decay_start_km`
  and the start/minimum pair remain uncalibrated.

## Confidence

| Item | Confidence | Why |
|---|---|---|
| Class 47 curve | low | Two fleet points; the second is an upper bound |
| Class 66 curve | low | A guarantee and a workshop headline, not a pair of outturns |
| Class 59 flat curve | medium for 1986-1996 | Operator's ten-year record; no later data |
| Generation slopes | low | One class per generation; transfer to another class is an assumption |
| New-equivalent of a D class | low | The anchor age is the era midpoint, not a measured age |

## Sources

- [wear-report-availability](wear-report-availability.md) and
  [wear-rows-availability.csv](wear-rows-availability.csv): the Class 47 1965 and EWS points.
- [wear-modern-diesel-availability-research](wear-modern-diesel-availability-research.md):
  the Class 59, Class 66 and Class 50 points.
- [wear-rail-traction-availability-research](wear-rail-traction-availability-research.md):
  the D-class time-budget points and their era anchors.
