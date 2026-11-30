---
status: draft
verified: external sources read 2026-11-29; applied `.dat` availability values checked against
  New ex-15 working tree, 2026-11-30
---
# Availability: how much of a fleet was fit for traffic, and how it fell between overhauls

**Covers:** the evidence for the percentage of a vehicle fleet available for traffic, by class and
era, and the shape of availability decline between overhauls. It answers the availability questions
in [wear-research-brief](wear-research-brief.md) and supplies the rows in
[wear-rows-availability.csv](wear-rows-availability.csv). The engine fields and their defaults are
defined in [engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls);
maintenance and overhaul evidence already collected is in
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md).

**Status: evidence record, not the field values.** The figures below are fleet availability anchors:
a spare ratio, a single-date count of vehicles under repair, and a modern fleet average. They do not
measure the quantity `starting_availability` represents, which is the share of **active service time**
for which a vehicle is fit for revenue traffic (defined in
[evidence-standards](../evidence-standards.md) and
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls)). The flat
percentages derived from them are withdrawn, and the `.dat` fields are returned to the engine default
of 100 with the gap recorded as `UNAVAILABLE`. The time-budget research that replaces them is being
prepared in this folder: `wear-steam-availability-research.md`,
`wear-road-availability-research.md`, `wear-rail-traction-availability-research.md`,
`wear-rail-unpowered-availability-research.md`, `wear-ship-availability-research.md`,
`wear-aircraft-availability-research.md` and `wear-bio-availability-research.md`. The consolidated
class values and interpolations are in
[wear-availability-synthesis](wear-availability-synthesis.md); the age-curve method is in
[wear-availability-curves](wear-availability-curves.md).

**Terms.** *Availability* is the percentage of a fleet fit for traffic on a typical day, not
reliability per mile and not daily utilisation. A *fleet average* covers a whole class over a whole
overhaul cycle with no position inside the cycle. The *overhaul point* is where
`km_since_last_overhaul` reaches `max_distance_between_overhauls`. The *works ceiling* is the
highest availability a fleet could have if overhaul visits were the only cause of unavailability:
100 × (1 − works time ÷ overhaul interval). A *spare ratio* is the vehicles held above the peak
requirement divided by the fleet, so 100 − spare ratio is an upper bound on availability. A *rung*
is an estimation-protocol level from 1 (measured) to 5 (analogical prior), defined in
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md#estimation-protocol-used-when-no-measured-split-exists).

## Access limit, recorded so the next pass does not repeat it

The built-in `websearch` returned no results for any query and the Exa REST API answered
`NO_MORE_CREDITS`, so sources came from the Wikipedia and Internet Archive APIs. The Internet
Archive search-inside endpoint returns HTTP 403 on lending-restricted items, which blocks every
digitised *Modern Railways* issue from 1966 to 1985, the most likely printed source of a British
fleet-average series.

## 1. Fleet availability by class and era

| Class and fleet | Date | Available | Grade | Source |
|---|---|---:|---|---|
| Steam, LB&SCR | 1908 | 80.0% | MEASURED | Urie investigation: 108 of 541 awaiting or under repair `[LITERATURE:https://en.wikipedia.org/wiki/Brighton_railway_works]` |
| Steam, SECR | 1908 | 92.8% | MEASURED | same investigation: 7.2% under repair |
| Steam, British Railways national fleet | 1948-68 | — | UNAVAILABLE | §5 |
| Diesel, Class 17 | 1962-71 | 60% | STATED | `[LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_17]` |
| Diesel, Class 22 | mid-1960s | 85% | STATED | `[LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_22]` |
| Diesel, Class 47 | Oct 1965 | 75% | DERIVED | 25% of 402 out of traffic; [report 21](research-pricing-report-21.md) §4.4 |
| Diesel, Class 47, EWS fleet | 1996-2007 | 65% | STATED | "less than 65%" `[LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_66]` |
| Diesel, Class 50 | 1968-76 | 84% | STATED | manufacturer's guarantee; [report 21](research-pricing-report-21.md) §4.4 |
| Diesel, Class 66 | 1998-2005 | 95% | STATED | guarantee `[LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_66]` |
| Diesel, Class 60, stored fleet | 2004-07 | 25-50% | STATED | 50-75% out of action `[LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_60]` |
| Multiple unit, LU C69/C77 | 1974 | 87.7% | DERIVED | 12.3% spare ratio; [report 26](research-pricing-report-26.md) |
| Multiple unit, Class 150 family | 1985-92 | 85% | STATED | forecast `[LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_158]` |
| Bus, Leyland PD2/PD3 | 1950-75 | ≥90% | DERIVED | spare ratio "10% or less"; [report 22](research-pricing-report-22.md) §4 |
| Bus, Leyland Atlantean | 1960-80 | 75-80% | DERIVED | spare ratios 20-25%; same source |
| Ship, 2020 Bulkers | 2025 | 96.6-98.3% | DERIVED | 63 off-hire days for two ships; [report 37](research-pricing-report-37.md) |
| Aircraft, A380 | 2014-21 | 98.5% | STATED | `[LITERATURE:https://en.wikipedia.org/wiki/Airbus_A380]` |

The measured steam figures are high; the lower of the two is a works backlog, not a normal year.
The diesel range, 60 to 95 per cent, is ordered by cause rather than by era: 60 is a
defective class, 65 a 30-year-old fleet with deferred overhauls, 84 a contractual floor, and 95 a
new-build guarantee that the Class 60 requirement calls "far higher than any locomotive to have
been operated by British Rail at that time". Carriages, trams, coaches, lorries and vans are
recorded UNAVAILABLE.

## 2. Was availability flat across the cycle, or did it fall?

No source read measures availability against distance since the last overhaul, so the shape is
unmeasured: every figure above is a fleet average or a single-date count. Two observations
constrain it indirectly. The Class 60 entry states that locomotives reaching the
20,000-operating-hour overhaul point were not authorised for overhaul and were "rotated instead",
and that the fleet then ran at 25-50 per cent available: availability collapses when the overhaul
point passes without works. The Class 47 entry pairs a seven-year overhaul interval with "16 days
between major failures" at below 65 per cent. Neither gives a decay start.

`availability_decay_start_km` therefore cannot be calibrated. The defensible setting is a flat
level, which the engine gives when `minimum_availability` equals `starting_availability`; a decay
from 0 km with a minimum from §3 is the alternative, and 0 there means the whole cycle rather than
no decay. `[UNVERIFIED]`

## 3. A credible minimum at the overhaul point

The engine interpolates with a cubic smoothstep from `availability_decay_start_km` to
`max_distance_between_overhauls`, whose mean over its range is exactly half. A decay
covering the whole cycle therefore averages to the midpoint: **minimum = 2 × average −
starting_availability**. With a 100 per cent start that is 2A − 100 — LB&SCR 60 from 80, Class 47
EWS 30 from 65 — and with the start set to the best measured anchor it returns the worst anchor,
which builds the steam and diesel pairs in §6. These are ESTIMATEs at rung 4: no fleet was measured
from one endpoint to the other.

Two direct figures bracket the estimates: Class 17 at 60 per cent is a defective class's whole-life
average, and the stored Class 60 fleet at 25-50 per cent shows a 30 per cent end-of-cycle level is
reachable. No source supports a minimum below 25 per cent.

## 4. Availability is not works duration

The works ceilings are far above the observed availabilities, so the overhaul visit explains only a
minority of lost availability. Brighton took 43 days per general overhaul in 1908, a 5.9 per cent
ceiling at an assumed two-year interval, against 20 per cent measured unavailability; Ashford took
21 days, 2.9 per cent, against 7.2 per cent. The LNER A4 took 35 days at 19.6 months, 5.9 per cent,
and a 2025 drydocking 31.5 days on a five-year cycle, 1.7 per cent. Aircraft dispatch reliability of
97 per cent excludes scheduled checks, so the gap between it and a fleet availability figure is the
check burden. `[LITERATURE:https://en.wikipedia.org/wiki/Brighton_railway_works]`,
[report 21](research-pricing-report-21.md) §7.1, [report 37](research-pricing-report-37.md).

Record those ceilings in `notes`, not as a measured availability: setting `minimum_availability`
from `works_months / interval_months` would understate the loss up to sevenfold.

## 5. What remains unavailable, and the route

| Sought | Remaining route |
|---|---|
| British Railways national steam availability, 1948-68 | BRB annual reports at The National Archives or British Library; a subscriber read of *Modern Railways* |
| Carriage fleet availability | A carriage availability return, or a works day-book of vehicles waiting and under repair |
| Tramcar availability, 1900-50 | A tramways manager's annual report of cars in service against cars owned; do not re-search the sources in [negative-findings](negative-findings.md) |
| Coach, lorry and van availability | An FTA or RHA survey of vehicles off the road |
| Availability by distance since overhaul | A depot return by vehicle and date since overhaul |
| Takeoff-based aircraft decay | An operator's reliability report by cycles since heavy check |

## 6. What this would set

Two settings exist; the evidence supports only the first. **Flat:** `minimum_availability`
equal to `starting_availability`, which the engine returns unchanged through its `min >= base`
branch. **Decay:** `availability_decay_start_km` 0, which starts the smoothstep at the overhaul and
runs it across the whole cycle rather than switching decay off (see the Correction).

Proposed flat levels, each the mean of the anchors in §1 and each ESTIMATE rung 4 because no class
was measured across a cycle: steam 86 (92.8 and 80.0); diesel locomotive 73 (85 and 60); multiple
unit 86 (87.7 and 85); bus 84 (90 and 77.5); ship 97; aircraft 98; carriage and tram unset. The decay
alternative uses the same anchors as endpoints (93/80, 85/60, 88/85, 90/78) with a decay start of 0.

## Conflict with the unsourced values

The applied values are the flat class levels in [dat-pass-2026-11-30](dat-pass-2026-11-30.md):
88/88 for the eight 4-wheel carriages in `New/trains/4wheel-1870s.dat` and 86/86 for
`GNR-Stirling8Foot` in `New/trains/gnr-stirling-8foot.dat`, with `availability_decay_start_km` 0.
The evidence conflicts with a 95 → 70 or 65 → 40 pair on those sections:

- A carriage start of 95 is consistent with the steam locomotive measurements, but a fall to 70 is
  steeper than any measured fleet, and 7,000 km is 3.3 per cent of a 210,000 km overhaul interval,
  which puts almost the whole fall in the first weeks after works.
- The GNR Stirling 8-foot start of 65 sits below both 1908 measurements, including the LB&SCR
  backlog figure. No source read supports it.

## Sources

- W.A.T. Aves, "The Locomotives built at the Southern Railway Works, 2 – Brighton, Part 1
  1871-1906", *Locomotives Illustrated* 159 (2005), pp. 5-6, read via
  https://en.wikipedia.org/wiki/Brighton_railway_works.
- *RAIL* 85 (October 1988), "Why the 50s triumphed in class struggle", quoted in
  [research report 21](research-pricing-report-21.md) §4.4.
- Chris Leigh, *Railway World annual 1980*, pp. 114-119, read via
  https://en.wikipedia.org/wiki/British_Rail_Class_22.
- *Underground News* 154 (October 1974), quoted in [research report 26](research-pricing-report-26.md).
- SELNEC company history, quoted in [research report 22](research-pricing-report-22.md) §4.
- 2020 Bulkers quarterly disclosure, Q1 2025, quoted in
  [research report 37](research-pricing-report-37.md).
- Wikipedia articles read on 2026-11-29: *British Rail Class 17*, *British Rail Class 22*,
  *British Rail Class 60*, *British Rail Class 66*, *British Rail Class 158*, *Airbus A380*,
  *Brighton railway works*.

**Theory-of-mind audit.** Performed on both files. It checked that every term with a special
meaning is defined before first use or linked, and found four faults, all corrected before writing:
"works ceiling" and "spare ratio" were used before definition, a bare "row 1" cross-reference in the
CSV `basis` column resolved only inside this session, and the applied values were described by count
rather than by file name.

## Correction, 2026-11-29: what `availability_decay_start_km` 0 does

A code check after the first draft found that the draft, and the field table in
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls), describe the
decay switch wrongly. In `vehicle_t::get_availability()` (engine working tree,
`vehicle/vehicle.cc`), a vehicle whose `km_since_last_overhaul` is at or below
`availability_decay_start_km` returns `starting_availability`; one at or above
`max_distance_between_overhauls` returns `minimum_availability`; between the two it interpolates
with `sigmoid()`, the cubic smoothstep `t²(3 − 2t)` in `utils/simrandom.h`, whose mean over its range
is exactly half. So with a non-zero `max_distance_between_overhauls`, **`availability_decay_start_km`
0 starts the decay at the overhaul and runs it across the whole cycle**. It does not switch decay
off. A vehicle with no overhaul interval returns `minimum_availability` beyond zero distance, which
is flat only because that default is 100. The engine also returns `starting_availability` unchanged
whenever `minimum_availability` is at or above it, which is the only way to obtain a flat level with
a non-zero overhaul interval.

Corrected in this report: §2 and §6 no longer describe 0 as "no decay"; §3 now says the ramp is a
smoothstep whose mean is half the range, not a straight line, so the midpoint arithmetic survives and
its justification is stated; §6 now gives the flat policy as `minimum_availability` equal to
`starting_availability`, and the decay policy as a decay start of 0 with stated endpoints; and the
steam pair is relabelled. Corrected in the CSV: the `basis` and `notes` cells of the LB&SCR minimum
row, the Class 47 EWS minimum row and the decay-shape row.

**Steam pair.** The 92.8 per cent SECR figure and the 80.0 per cent LB&SCR figure are two companies'
fleet averages in one year, not the two ends of one class's cycle. They are now labelled the best and
worst measured anchors. The flat proposal is their mean, 86; the decay proposal takes 93 as the start
and 80 as the minimum, which by the midpoint arithmetic implies an 86.5 per cent cycle average. Both
are ESTIMATEs at rung 4, because no fleet was measured from one endpoint to the other.
