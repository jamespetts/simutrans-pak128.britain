---
status: draft
verified: New ex-15 @ a02c20bda plus working tree; simutrans-extended ex-15 @ d61933558f, 2026-12-07
---
# Roadsign capital: the `.dat` credit unit and the applied correction

**Covers**: the `cost` and `signal_upgrade_cost` values of every `Obj=roadsign` object (signals,
signs, beacons and level-crossing gates) and the conversion that produces them. The engine
references are `roadsign_writer_t::write_obj` in `descriptor/writer/roadsign_writer.cc`,
`obj_desc_transport_related_t::set_scale` in `descriptor/obj_base_desc.h`,
`set_scale_generic` in `simtypes.h`, `karte_t::get_inflation_adjusted_price` in `simworld.cc`,
and `tool_build_roadsign_t::build_tooltip` in `simtool.cc`.

## Terms

- **Roadsign object**: an object whose `.dat` block begins `Obj=roadsign`. Signals are roadsign
  objects with `is_signal=1`; signalboxes are `Obj=building` objects with `type=signalbox`.
- **Field quantity `cost`**: the purchase and construction price of one lineside signal, sign,
  beacon or gate, including its installation labour, in pounds of 1900 purchasing power, the
  `.dat` basis that `New/config/prices.tab` sets at index 100 for 1900
  ([prices-config](../prices-config.md)). The general
  signalling infrastructure (track circuits, point machines, interlocking, control, power,
  civils, testing and project management) is carried by the signalbox, not by the roadsign
  object, by the decision of 2026-11-24.
- **Field quantity `signal_upgrade_cost`**: the price of replacing the object in place during an
  upgrade. The pakset sets it equal to `cost` for every roadsign object.
- **The `.dat` credit unit**: the unit of a roadsign `cost` or `signal_upgrade_cost` in the
  `.dat` file. `roadsign_writer_t::write_obj` stores `cost × 100` Simucents, so the `.dat`
  credit unit is one whole Simucredit. One Simucredit is 100 Simucents.
- **Scaled object**: an object whose descriptor price is multiplied at load by
  `meters_per_tile / 1000`, here 0.125 at 125 metres per tile.
- **Engine price**: the amount `roadsign_desc_t::get_value()` returns for the object at the
  current game year, in Simucredits. `tool_build_roadsign_t::build_tooltip` shows it as the Cost
  line of the build tooltip.

## The conversion

The engine applies this chain to a roadsign `cost`:

    .dat cost (whole Simucredits)
    x 100                        roadsign_writer_t::write_obj       -> Simucents
    x 125/1000                   obj_desc_transport_related_t::set_scale, rounded half up
    x index/100                  karte_t::get_inflation_adjusted_price, truncated
    / 100                        display                            -> Simucredits

At the 1900 index of 100 the displayed price is therefore `.dat cost × 0.125` Simucredits. `index`
in the chain is the `infrastructure` price series of `New/config/prices.tab` at the game year
([prices-config](../prices-config.md)); the series is 100 in 1900. One
Simucredit is GBP 0.396311 in 1900 capital money, so the GBP 1900 value of a roadsign is

    .dat cost x 0.125 x 0.396311 = .dat cost x 0.04953888

and the conversion from GBP 1900 to `.dat` is its reciprocal, **20.186 `.dat` per GBP**. The
factor is 2,018.6 for an object whose writer stores the value unchanged; the roadsign writer's
`x 100` makes it 20.186. `maintenance` is not multiplied by 100, so the roadsign maintenance
conversion is the scaled-object conversion, `.dat maintenance x 0.01188936 = GBP a year at 1900`.

## The evidence

Issue 715 of the Simutrans-Extended tracker (`jamespetts/simutrans-extended`) reports a
colour-light signal at about GBP 1,000,000 in 1995 money and an automatic semaphore at 24,929.97
Simucredits in 1910. The semaphore object carried `cost=191769`. The chain above reproduces the
reported figure exactly:

    191769 x 100            = 19,176,900 Simucents
    x 125/1000              = 2,397,113 Simucents
    x 104/100 (1910 index)  = 2,492,997 Simucents
    / 100                   = 24,929.97 Simucredits

At the 1999 index of 4,622 the same value is 1,107,945.62 Simucredits, the price the issue
describes as roughly GBP 1,000,000. The reporter's expected 1,994.39 is `cost / 100` raised by
the index, so the engine price is 12.5 times the reporter's expectation. The engine applies the
data as written; the pakset conversion was wrong by 100.

The `1,917.69` in the issue is `cost / 100`, which is the whole-credit `.dat` value at the 1900
index of 100. It is a reading of the file, not a price in any engine unit.

## The applied correction

Every roadsign `cost` and `signal_upgrade_cost` was divided by 100 and rounded to the whole
credit, which re-encodes the same approved GBP target in the object's own unit. The GBP targets
and the maintenance values are unchanged. The pass applied 420 fields in 7 files:

| File | Objects |
|---|---:|
| `ways/signals.dat` | 126 |
| `ways/signals-narrow.dat` | 42 |
| `ways/speedsignal.dat` | 24 |
| `ways/roadsign.dat` | 8 |
| `ways/signals_maglev.dat` | 8 |
| `ways/roadsign-old.dat` | 1 |
| `ways/runway.dat` (`airport_oneway`) | 1 |
| Total | 210 |

The target rows are [roadsign-capital-targets-2026-12-07.csv](roadsign-capital-targets-2026-12-07.csv),
generated by [roadsign_capital_targets.py](roadsign_capital_targets.py) from the `capital_dat` and
`capital_gbp` columns of [measured-infrastructure.csv](measured-infrastructure.csv). The applied
values are:

| Object class | GBP 1900 | `.dat` `cost` | Engine price at 1900 | Real 1900 |
|---|---:|---:|---:|---:|
| Simple semaphore, underground mechanical, vane station signal | 23 | 464 | 58.00 SC | GBP 22.99 |
| Automatic semaphore | 95 | 1,918 | 239.75 SC | GBP 95.02 |
| Early colour-light (introduced before 1945) | 120 | 2,422 | 302.75 SC | GBP 119.99 |
| Colour-light and LED | 95 | 1,918 | 239.75 SC | GBP 95.02 |
| ETCS and Seltrac beacon | 20 | 404 | 50.50 SC | GBP 20.01 |
| Marker board and small sign | 2 | 40 | 5.00 SC | GBP 1.98 |
| Large sign (`MotorwaySign`) | 45 | 908 | 113.50 SC | GBP 44.98 |
| Level-crossing gate (`Railgate`) | 220 | 4,441 | 555.13 SC | GBP 220.00 |
| Traffic signal, 1963 crossroads | 528 | 10,658 | 1,332.25 SC | GBP 527.98 |
| Traffic signal, 1932 Mellor | 256 | 5,168 | 646.00 SC | GBP 256.02 |
| Traffic signal, modern LED | 871 | 17,582 | 2,197.75 SC | GBP 871.00 |
| Speed restriction sign, 1935 class | 1 | 20 | 2.50 SC | GBP 0.99 |
| Speed restriction sign, modern class | 2 | 40 | 5.00 SC | GBP 1.98 |
| Illuminated one-way sign (`airport_oneway`, `RailOneWay-maglev`) | 8 | 161 | 20.13 SC | GBP 7.98 |

The 14 objects in the simple-semaphore group that are not named `*-semaphore-*` (the underground
mechanical, vane station and electro-pneumatic types) carry the class value of GBP 23. Their
`measured_infrastructure.signal_rate` fallback would give GBP 23.15, the unrounded 1912 midpoint;
the class value of GBP 23 is the value the 2026-12-06 pass applied and the pass keeps it.

## The conversion code and the record

- `New/ai/cost-balancing/measured_infra.py`: `PER_OBJECT_ROADSIGN = PER_OBJECT_SCALED / 100` is
  the factor in the `signal` and `roadsigns` branches of `capital()`. `PER_OBJECT_SCALED` remains
  the factor for signalboxes, stations and depots.
- `New/ai/cost-balancing/recompute_signals.py`: `COST_FACTOR = 1 / (0.00125 x 0.396311 x 100)`.
- `New/ai/cost-balancing/build_workbooks.py` and `New/cost-balancing-capital.xlsx`: the Params
  cell `FACTOR_ROADSIGN` (row 29) is `=B12*100`; the Signals and Roadsigns sheets use it for the
  in-game and suggested `.dat` columns. The forge rows in Params keep their rows 21 to 28.
- `New/ai/cost-balancing/audit_applied.py`: compares each roadsign `capital_gbp × 20.186` with
  the applied `.dat` as well as the `.dat` to `.dat` comparison, so a CSV and a `.dat` written
  with the same wrong factor are still caught.
- `New/ai/cost-balancing/roadsign_price.py` computes the engine price from a `.dat` value; its
  `--self-test` reproduces the issue's 24,929.97 Simucredits from `cost=191769` and checks the
  corrected `cost=1918` at 249.34 Simucredits in 1910.

## Verification

- `roadsign_price.py --self-test`: PASS, 24,929.97 SC for the pre-correction value at 1910,
  249.34 SC for the corrected value, 239.75 SC and GBP 95.02 at 1900.
- `dat_pass.py --require-evidence`: evidence gate 0 errors and 0 warnings on 420 rows; 210
  objects and 420 fields applied, 0 problems.
- `audit_applied.py`: 0 capital mismatches and 0 maintenance mismatches. The negative test in
  which the CSV's GBP column is multiplied by 100 reports 164 mismatches, so the roadsign unit
  check detects the defect it exists for.
- `ways.pak` rebuilt with `makeobj-extended`. `pak_roadsign_prices.py` reads the pak node table
  and finds 210 roadsign data nodes with the stored prices 2,000 to 1,758,200 Simucents,
  matching `.dat cost × 100` for every object; the colour-light class stores 191,800 Simucents.
- `validate_field_semantics.py`: 0 live errors, 0 live warnings.
- `Simutrans-Extended-debug.exe -generate_map`: `MAP-GEN: PASS`.
- `New/cost-balancing-capital.xlsx`, recalculated: the suggested `.dat` value of all 210 roadsign
  objects equals the applied value within one credit.

## Open questions

- **Electro-pneumatic tunnel signals.** The class table in
  [research-signal-lineside-prices](research-signal-lineside-prices.md) places the
  electro-pneumatic tunnel signal with the automatic semaphore (GBP 95). The 2026-12-06 pass
  applied the simple-post rate (GBP 23) to the stop and distant objects, and the `-choose`
  variant falls through the class order to the small-sign class (GBP 2). The correction keeps all
  four applied values. The class of the electro-pneumatic signal and the `-choose` variant is an
  open pricing question.
- **`signal_upgrade_cost`.** The pakset sets it equal to `cost` for every roadsign object. That
  is a convention with no measurement; the field quantity is stated in the Terms section above.
- **Lineside scope.** The class values are lineside apparatus only. Whether a signal object should
  carry a share of the interlocking and track circuits is settled in favour of the signalbox
  (decision 2026-11-24); the signalbox carries the per-post maintenance of the whole system.

## Do not change the engine

`roadsign_writer_t`'s `x 100` is the long-standing Standard Simutrans roadsign pak convention,
documented in the roadsign paragraph of the pak-node section in the engine repository's
`ai/data-and-pak.md`. Removing it would reprice every existing pakset's roadsigns by 100 and break
compatibility. The correction is pakset-side.
