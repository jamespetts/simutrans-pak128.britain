---
status: draft
verified: simutrans-extended ex-15 @ 9fdefa153; get_maintenance_duration read in the ex-15
  working tree, 2026-11-30
---
# Engine bugs

**Covers**: open defects and decisions in the Simutrans-Extended engine, repository
`jamespetts/simutrans-extended`, that block pakset work. Fixed engine defects are removed from this
doc; their fix history is in the engine repository's `FIX:` commit messages and its `ai/` knowledge
base.

Pakset defects live in [known-bugs](known-bugs.md).

## Notes

- Read this before investigating a discrepancy between a cost or distance the engine reports
  and the value the `.dat` or `config/` file implies.
- The engine repository is a separate workspace. Do not edit it from this one.
- Each entry gives the function, the exact code as found, the intended behaviour, the history,
  the effect measured against the pakset's own settings, and a test that distinguishes the two
  behaviours. That is enough for an agent with no other context to act on.

## 1. Vehicle upgrade price follows the maintenance index, not the purchase index

Decision needed, not a confirmed defect. Recorded here because it changes what the
`vehicle purchase` and `vehicle maintenance` series in `config/prices.tab` control.

- `vehicle_desc_t::get_upgrade_price()` applies the `vehicle maintenance` price type.
  `vehicle_desc_t::get_value()` and `get_base_price()` apply `vehicle purchase`; `running_cost`,
  `max_running_cost`, `fixed_cost` and `upgrade_price` all apply `vehicle maintenance`.
  `[CODE simutrans-extended ex-15 @ 9fdefa153]`
- An upgrade is capital expenditure, so indexing it by maintenance is unexpected. The likely
  reason it is deliberate is that the same field also prices overhauls:
  `vehicle_t::` overhaul handling takes the cost from `get_upgrade_price()` when an upgrade is
  involved, and an overhaul is maintenance. Splitting the two uses would need a separate field.
  `[CODE simutrans-extended ex-15 @ 9fdefa153]`
- Consequence for balancing: any change to the relative level of the two series moves upgrade
  and overhaul costs with maintenance, not with purchase. Do not "correct" this without deciding
  what should index an overhaul.

## Checked and not defects

Recorded so that the same ground is not re-investigated.

- The two vehicle price types are applied. `price_type::vehicle_purchase` and
  `price_type::vehicle_maintenance` appear in `descriptor/vehicle_desc.cc`, not only in the
  naming switch in `simworld.h` and the display in `prices/gui`. `[CODE simutrans-extended ex-15
  @ 9fdefa153]`
- The price interpolation is correct. `get_inflation_adjusted_price` compares a month index with
  the record's year field, and `price_record_t`'s constructor multiplies the parsed year by 12,
  so both sides are in months. `[CODE simutrans-extended ex-15 @ 9fdefa153]`
- Running costs are booked as negative amounts, consistently with the rest of the finance code.
  `convoi_t::add_running_cost` accumulates the negated per-vehicle running cost before booking
  it, and the toll calculation relies on that sign. `[CODE simutrans-extended ex-15 @ 9fdefa153]`

## Open questions

- Should `increment_way_distance` receive the charged distance or the full accumulator?
- Should overhauls and upgrades share one price type, and if so which?
