---
status: draft
verified: New ex-15 working tree, 2026-12-14; simutrans-extended ex-15 (descriptor/vehicle_desc.cc)
---
# Comfort calibration

**Covers**: how passenger comfort is calibrated for vehicles and for waiting at stops: what the
numbers mean, the anchor vehicles, the line that relates maximum comfortable and maximum tolerable
journey times, the method per vehicle type, the stop waiting method, and the register of calibrated
vehicles.
Children: [private cars](comfort/private-cars.md), [player vehicles](comfort/player-vehicles.md)
(rail, road, air and sea), [stop waiting](comfort/stop-waiting.md), and the
[register](comfort/comfort-table.md).

## What the number means

- **This pakset does not use legacy `comfort` or `comfort[i]` points (`[USER-DIRECTION:2026-12-14]`).**
  Every passenger vehicle and private car calibrates and writes explicit journey times directly:
  `maximum_comfortable_journey_minutes` and `maximum_tolerable_journey_minutes` (indexed `[i]` on
  multi-class vehicles, or their `_tenths` forms). Omit legacy `comfort` / `comfort[i]` keys on new
  vehicles and derive adjustments directly in minutes rather than through the deprecated 0–255 point
  scale.
- Comfort is a pair of **journey times in minutes**: the maximum comfortable journey time and the
  maximum tolerable journey time for that accommodation. Revenue falls once the journey exceeds the
  passengers' tolerance; above tolerance a luxury bonus applies ([class](class.md)).
- **Private cars** (`Obj=citycar`) declare `maximum_comfortable_journey_minutes` and
  `maximum_tolerable_journey_minutes` (or their `_tenths` forms). Omitted or 0 gives the engine
  defaults: 180 comfortable minutes and three times the comfortable time as tolerable
  ([citycar](objects/citycar.md#fields-one-objcitycar-per-colour)). Citycars carry explicit values on
  the line below.
- **Player vehicles** (`Obj=vehicle`, `freight=Passagiere`) declare explicit
  `maximum_comfortable_journey_minutes` and `maximum_tolerable_journey_minutes` (indexed `[i]` on
  multi-class vehicles) across all 2,130 live passenger vehicles (2,469 passenger-carrying classes)
  ([player vehicles](comfort/player-vehicles.md), [vehicle-fields](objects/vehicle-fields.md)).
  The engine (`descriptor/vehicle_desc.cc`, `get_maximum_comfortable_journey` and
  `get_maximum_tolerable_journey`) reads those explicit `uint16` tenths-of-minute fields (supporting
  up to `6,553` minutes / `65,530` tenths) directly and ignores legacy `comfort[i]` whenever both
  explicit fields are non-zero.

## Anchors

| Vehicle | Comfortable | Tolerable | Role |
| --- | --- | --- | --- |
| BMC Mini | 40 | 390 | **Low-end anchor, not a floor.** Motorcycle outfits and older or less comfortable cars sit below it. `[USER-DIRECTION:2026-11-15]` |
| Ford Sierra | 120 | 510 | Middle-of-the-road comfortable car. `[USER-DIRECTION:2026-11-15]` |

The Mini and Sierra are calibration points, not limits. A vehicle harsher than the Mini is
expected, and its value records how much harsher.

## The line

`tolerable ≈ 330 + 1.5 × comfortable` minutes, rounded to the nearest minute and capped at 600.

Both anchors lie on it (Mini 390, Sierra 510). It is the default for every motor vehicle.
Horse-drawn passenger carriages use `tolerable ≈ 240 + 4 × comfortable`, capped at 600; working
carts use `tolerable ≈ 180 + 6 × comfortable`, capped at 300. A closed landau is a private
carriage, not a lowly cart: coaching passengers travelled six to ten hours a day, so its limit is
passenger endurance, not the horse. A motor vehicle that deviates records the reason in its note:
an open motorcycle outfit takes a flat −30, a luxury saloon or a sleeper may take a bonus. The
2026-11-15 values (Mini 240, Sierra 360) are superseded by the 2026-11-20 recalibration; the
evidence is in the private-car audit of that date.

## Method per type

- [Private cars](comfort/private-cars.md) — citycars, including motorcycle outfits.
- [Player vehicles](comfort/player-vehicles.md) — rail, road, air, sea and maglev; the 24-category
  explicit journey-time calibration, category caps and spot checks.
- [Stop waiting](comfort/stop-waiting.md) — the three waiting-comfort fields on passenger
  buildings, the maximum-tolerance method and the per-object values.
- [Register](comfort/comfort-table.md) — every calibrated vehicle, with intro and retire years
  and the reason for its values.

## Open questions

- Does the raised tolerance (`330 + 1.5 x comfortable`, cap 600) make citycars too competitive on
  long trips? They carry no running cost, so comfort is currently the only brake. Test on a
  large map before treating the line as final.
- Should ocean liners exceed the 6,553-minute (`uint16` tenths) engine ceiling once the binary
  field is widened (recorded in `simutrans-extended-sources/ai/known-bugs.md`)?
- What dedicated sleeper category should govern overnight rail sleeper carriages once sleeper
  stock is added to `New/trains/` ([consistency-anomalies](consistency-anomalies.md) `A89`)?
