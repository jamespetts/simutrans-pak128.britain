---
status: draft
verified: New ex-15 working tree, 2026-11-30; the age points read from the availability
  reports, 2026-11-30
---
# Availability curves by vehicle type

**Covers**: how to use more than one age observation to fit an availability curve, how to normalise
observations taken at different ages before comparing them, and how to set the engine's
`starting_availability`, `minimum_availability` and `availability_decay_start_km` from the
within-cycle part of the curve. The method applies to every vehicle type. The diesel worked example
is in [wear-diesel-availability-curves](wear-diesel-availability-curves.md).

## Terms

- **Age**: years since the vehicle was new. A rebuild or re-engine does not reset the age unless the
  source says it does.
- **Observation age**: the age at which a source measures availability.
- **Curve**: the fitted relation between age and availability for a class.
- **Within-cycle segment**: the part of the curve between two overhauls.
- **Lifetime segment**: the part of the curve from new to the end of service.
- **Normalisation**: converting an observation at one age to a common age with the class or type
  curve, so that observations at different ages can be compared.
- **Anchor**: the life stage a value represents, as defined in
  [evidence-standards](../evidence-standards.md).

## Why the curve matters

A source may measure a class at three years old and another at forty. Comparing the two directly, or
averaging them, mixes the age effect with the class effect. The curve does four things:

1. it normalises every observation to a common age before comparison;
2. it lets a missing class be interpolated at the same age as the classes it is compared with;
3. it sets the engine's start and minimum availability from the within-cycle segment, instead of
   using a single flat value;
4. it records the lifetime decline that the current engine fields cannot represent.

## Method

1. **Tag every observation with its age and measure.** The measure is fleet availability,
   time-budget availability, a guarantee, or a dispatch-reliability figure. Only observations of the
   same measure are fitted together.
2. **Convert to the field measure.** A fleet fraction `f` becomes `100 × (1 − f)`; a time budget is
   already the field measure. State the conversion.
3. **Fit a class curve where two or more ages exist.** A linear fit is the default; an exponential
   fit is used where the decline is proportional. Report the points, the slope and the confidence.
4. **Use a donor slope where the class has one age point.** The slope comes from a class of the same
   type and generation with two or more points. The row is marked `interpolated` and names the donor.
5. **Normalise to the target age.** `A(target) = A(observed) + slope × (target − observed)`.
6. **Set the engine fields from the within-cycle segment.** The cycle starts at the new or
   freshly-overhauled state and ends at the overhaul interval.
7. **Record the lifetime curve and the engine gap.** The current descriptor is static; the lifetime
   decline is not representable and is recorded as an open engine question.

## The engine mapping

`vehicle_t::overhaul()` resets `km_since_last_overhaul` and `last_overhaul_month`; the descriptor's
`starting_availability` is static. The engine therefore models a **within-cycle** decline from
`starting_availability` to `minimum_availability`, repeated at every overhaul. Under the smoothstep
the cycle average is `(starting_availability + minimum_availability) / 2`.

The three fields map as:

| Field | Value from the curve |
|---|---|
| `starting_availability` | The curve at the start of the cycle, new or freshly overhauled |
| `minimum_availability` | The curve at the overhaul interval |
| `availability_decay_start_km` | 0, so the decline runs across the cycle, unless the source measures a flat period before it |

The **flat policy** sets both endpoints to the cycle average. It is correct only when the curve is
flat, or when the cycle average is the intended field value. The curve pair is more accurate where a
slope is known.

### Worked example: Class 47

The curve is `A(age) = 75.82 − 0.274 × age` (see the diesel curve document). The applied overhaul
interval is 10,395 game km, which is seven years at the 113,000 km a year class duty. The
within-cycle segment is therefore:

| Field | Value |
|---|---:|
| `starting_availability` | 76 |
| `minimum_availability` | 74 |
| `availability_decay_start_km` | 0 |
| Cycle average | 75 |

The lifetime point at age 39.5 is 65. The engine resets to 76 at every overhaul, so the lifetime
decline is lost; that is the engine gap, not a property of the curve.

### Worked example: Class 66

The applied `max_distance_between_overhauls` is 21,027 game km, which is 1,600,000 historical km at
the 88,900 km a year class duty, or 18 years. The interval was corrected from 13,799 game km on
2026-11-30 to match the measured 1.6 million km rebuild. The curve is `A(age) = 95 - 0.12 × age`:

| Field | Value |
|---|---:|
| `starting_availability` | 95 |
| `minimum_availability` | 93 |
| `availability_decay_start_km` | 0 |
| Cycle average | 94 |

The pre-correction interval, 13,799 game km or 11.8 years, would have given 95/94; the corrected
18-year cycle gives 95/93.

## Where each type has age points

| Type | Age points | What can be fitted | What is missing |
|---|---|---|---|
| Diesel locomotive | Class 47 3 and 39.5 years; Class 59 1 and 5.5; Class 66 0 and 25 | Class curves and the generation slopes | A second point for the Class 50, 55, 56, 58, 60, 67, 68, 70 and 43 |
| Steam locomotive | Bond Pacific interval slope -515 miles a year (negligible); A4 first overhaul at 2 years; renewals at 5-6 and 12-16 years | No availability curve; the interval slope cannot supply one | A repair return by locomotive age, TNA RAIL 254/509-510 |
| Road | AC Transit US bus pair at age 1 (88%) and age 4 (82%), same fleet; London bus 1975/1977 and BRS 1956 with ages not stated | One US analogue curve, low confidence | A UK operator's days off the road by vehicle age |
| Rail multiple unit | None; the class values are time-budget averages | Nothing; the class value is flat | New-build and end-of-life measurements |
| Carriage and wagon | BR 1966 coded-repair schedule: age bands 92.0 / 94.3 / 95.0, ESTIMATE rung 3; HAA 7-year General Repair with no duration | Three carriage age bands; the wagon curve is not fitable | Examination, unscheduled-repair and waiting days by age; a General Repair duration |
| Ship and canal | 2020 Bulkers off-hire series age 0-5; Danaos age 15; within-cycle pair 99.7/98.1 | One ship within-cycle curve; lifetime slope -0.10 a year, very low | A per-vessel age series across a class |
| Aircraft | A380 dispatch, fleet and operational reliability at different ages; RAND cost bands are a separate measure | Nothing fitable | Aircraft availability by age (escalation running) |
| Horse and human | Working-life anchors only (purchase at 5-6 years, 4-5 years service) | Nothing; no availability age points | A stud sick-book with days lost per horse-year by age |

The method is general; the data are not. The diesel locomotive is the only type with comparable age
points at present. Every other type's value is a time-budget average at an unstated age, and should
be recorded as such until an age series exists.

### Road

The only same-fleet, same-measure pair is AC Transit: a Gillig diesel at age 1 at 88 per cent and a
Van Hool diesel at age 4 at 82 per cent, in the same evaluation period. The direct fleet curve is
`A(age) = 90 − 2.0 × age`; on the engine's service-day basis at a 300-day duty it is
`A(age) = 89 − 1.7 × age`. At a seven-year rebuild the engine pair is 90/76 (direct) or 89/77
(service-day), with `availability_decay_start_km` 0.

Confidence is low: two points, one fleet, a US measure. The transfer to the pakset's UK bus classes
is an analogue and needs a user direction; it is not an applied value. No UK age series was found:
the London Transport 1975/1977 and BRS 1956 figures have no age tag. The file is
[wear-road-bio-curves-research](wear-road-bio-curves-research.md).

### Rail, Underground and trams: donor pairs

No class in the powered-rail, Underground or tram groups has two numeric points of one measure. The
Class 47 (-0.274 points a year) and Class 66 (-0.12) slopes are **diesel-locomotive evidence**. They
are a same-traction analogue for the other diesel locomotive classes only. They are not evidence for
an electric locomotive, an electric multiple unit, Underground stock or a tram: those have no engine,
fuel system or exhaust and run a different examination ladder. The donor pairs for those classes are
withdrawn; their electric-specific flat time-budget values stand until an electric age series exists.

| Class | Pair (start/minimum) | Donor | Status |
|---|---|---|---|
| Class 50 | 85/83 | Class 47 | same-traction diesel analogue, low |
| Class 55/58/60 | 88/86 | Class 47 | same-traction diesel analogue, low |
| Class 56 | 86/84 | Class 47, with a -2 qualitative adjustment | same-traction diesel analogue, low |
| Class 67/68/70 | 93/91 | Class 66 level | same-traction diesel analogue, very low |
| MU2 (DMU) | 91/90 | Class 47 | weak diesel-multiple-unit analogue; not applied without a user direction |

**Withdrawn:** EL3/EL4, MU1, MU3, MU4, MU5, MU6, U6-U12, S4, S5 and TR2-TR4. The diesel donor is not
evidence for electric traction; their flat time-budget values remain the class values.

An electric-specific pass found one measured return: the Metrolink M5000 at 88.5 per cent fleet-share
availability over the two 12-month periods to February and May 2021, both pandemic years on a fleet
aged 0-13, against a 90 per cent contract target, and "over 90 per cent" peak availability in 2026.
It is a fleet-share measure, not a time budget, and it gives a flat pair rather than a slope. The
ARUC Schedules 9-11 for the 1995/96 stock contain no availability target, a documented negative. The
BR-era electric classes remain `UNAVAILABLE`; the general escalation on BRB annual reports and the
motive-power surveys is running. The file is
[wear-electric-availability-research](wear-electric-availability-research.md).

The escalation completed. It found stock-and-under-repair returns for electric locomotives at nine
dates from 30 December 1956 to 26 March 1961: 91.5, 92.9, 91.7, 86.5, 90.6, 89.0, 85.0, 78.5 and
71.4 per cent. The four pre-AC returns give EL1 a mean of 90.7 per cent. The EMU returns at five
dates from 1959 to March 1961 give 92.7, 92.3, 92.2, 91.2 and 89.8 per cent, a mean of 92.5 for
MU4. The returns do not split DC from AC or build, so EL2-EL4, MU5 and MU6 remain `UNAVAILABLE`; the
1961 points are AC commissioning flux. The file is
[wear-electric-era-escalation](wear-electric-era-escalation.md).

These returns count vehicles under repair, which includes works overhauls. The engine charges the
overhaul separately through `overhaul_month_tenths`, so converting the whole under-repair share to
availability would count the overhaul twice. The convention in
[evidence-standards](../evidence-standards.md) excludes the scheduled overhaul from the availability
field unless the overhaul duration is 0; the electric values are not applied until the research
components are netted accordingly.

The file is [wear-rail-urban-curves-research](wear-rail-urban-curves-research.md), with the
withdrawal recorded in its correction section.

### Steam, carriages and wagons

The BR 1966 coded-repair manual gives a complete age schedule for carriages and the measured
durations of C1-C4. Combining them gives three age bands: 92.0 per cent at ages 1-14, 94.3 at 15-24
and 95.0 at 25-30, `ESTIMATE` rung 3. The planned-works component falls with age; the
unscheduled-repair slope is unmeasured, so the sign of the curve is not determined and the bands
bound it. Steam has no availability age points; the Bond Pacific interval slope is -515 miles a year,
which is about -0.025 availability points a year, negligible. The HAA seven-year General Repair has
an age tag but no duration. The file is
[wear-steam-unpowered-curves-research](wear-steam-unpowered-curves-research.md).

### Ships and aircraft

The 2020 Bulkers Newcastlemax cohort gives off-hire days by age: about 6 days at age 0-1, 0 at ages
2-4, 13 at age 4.5-4.6 for the special survey, and 24 at 4.5-5.8. Danaos gives age-15 fleet
availability of 97.2-98.3. The within-cycle pair is 99.7/98.1 (average 98.9); the observed downtime
is a step at the five-year survey, not a ramp, so the split is `ESTIMATE` rung 5. The lifetime donor
slope between ages 2.5 and 15 is -0.10 points a year, cross-class and very low confidence.

Aircraft has no fitable curve. The A380 points are dispatch reliability at age 0-1, fleet
availability at age about 8 and operational reliability as a career average over ages 0-14; the RAND
cost bands are a separate measure with no conversion to downtime. The general escalation added the
dispatch-reliability series: Avianca's fleet is flat at 99.4-99.6 from ages 5.3 to 7.3, and the 787
rises from 96.3 at type age 0.2 to 99.4 at 6.3, which is type maturity rather than airframe ageing.
DTIC ADA275701 contains no availability measure. No field-availability curve can be fitted; the
aircraft class values remain time budgets at an unstated age, with no minimum below the starting
value. The files are [wear-ship-aircraft-curves-research](wear-ship-aircraft-curves-research.md) and
[wear-aircraft-age-escalation](wear-aircraft-age-escalation.md).

## What to collect next

For each type, the observation that would make the curve possible is a pair of figures for the same
class and measure at two ages: one at new or within the first few years, one at or near the end of
service. The routes are the ones already in the area reports: shed time books for steam; operator
fleet returns for road, multiple unit and carriage; classification-society survey records for ships;
operator maintenance reserves by fleet age for aircraft; stud books for horses.

## Confidence

| Item | Confidence | Why |
|---|---|---|
| Diesel curves | low to medium | Two or three points; one is often a guarantee or an upper bound |
| Diesel generation slopes | low | One donor class per generation; transfer is an assumption |
| Every other type's curve | unavailable | No age series |
| Engine within-cycle mapping | high | Direct from the engine code |
| Engine lifetime decline | not representable | The descriptor is static; recorded as an engine gap |

## Sources

- [wear-diesel-availability-curves](wear-diesel-availability-curves.md): the diesel points and fits.
- [wear-report-availability](wear-report-availability.md) and
  [wear-rows-availability.csv](wear-rows-availability.csv): the Class 47 points.
- [wear-modern-diesel-availability-research](wear-modern-diesel-availability-research.md): the
  Class 59 and Class 66 points.
- [wear-steam-availability-research](wear-steam-availability-research.md),
  [wear-road-availability-research](wear-road-availability-research.md),
  [wear-rail-traction-availability-research](wear-rail-traction-availability-research.md),
  [wear-rail-unpowered-availability-research](wear-rail-unpowered-availability-research.md),
  [wear-ship-availability-research](wear-ship-availability-research.md),
  [wear-aircraft-availability-research](wear-aircraft-availability-research.md) and
  [wear-bio-availability-research](wear-bio-availability-research.md): the class values and their
  measures.
