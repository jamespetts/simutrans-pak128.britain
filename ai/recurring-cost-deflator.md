---
status: draft
verified: New ex-15 working tree, 2026-12-07; simutrans-extended ex-15 working tree, 2026-12-07
---
# The recurring-cost deflator: engine price indexing

**Covers**: how the Simutrans-Extended engine indexes recurring maintenance values stored in `.dat`
files, which price series in `New/config/prices.tab` apply to each object type, and the single
empirical limitation of sharing one index between construction and upkeep. Read before converting
a measured recurring cost from its source year to 1900 pounds sterling (`GBP1900`).

Companions: [conversion-chains](conversion-chains.md),
[maintenance-not-a-share-of-capital](maintenance-not-a-share-of-capital.md),
[prices-config](prices-config.md).

## The engine path

Every way, bridge, tunnel, way-object, pier and building `maintenance` value (plus tunnel
`subsea_maintenance` and `subwaterline_maintenance`) is stored in `.dat` files in `GBP1900` raw
units. The engine accumulates raw monthly maintenance and applies the timeline price index at the
month change in `finance_t::get_maintenance_with_bits` (`player/finance.cc`):

- Infrastructure objects (ways, bridges, tunnels, way-objects, piers, roadsigns and power lines)
  scale by the `infrastructure` series in `New/config/prices.tab`.
- Buildings (depots, stations, platforms, signalboxes, harbours and headquarters) scale by the
  `buildings` series in `New/config/prices.tab`.
- Vehicle `runningcost` and `fixed_cost` scale by `general` (vehicle maintenance uses the general
  fallback in `New/config/prices.tab`).
- Building and vehicle staff salaries live in `New/config/staff.tab` as nominal annual series and
  are not deflated to 1900.

`[CODE simutrans-extended ex-15 working tree, 2026-12-07]`

## Conversion rule

Both construction prices and recurring maintenance are mixes of labour and materials. Convert any
measured nominal maintenance cost from its source year `Y` to `GBP1900` by dividing by the
object's `New/config/prices.tab` index at year `Y` (`index(Y) / 100`), then apply the raw
multiplier from [conversion-chains](conversion-chains.md). When the engine runs in year `Y`,
multiplying by `index(Y) / 100` reproduces the measured nominal cost exactly.

## Empirical limitation

`New/config/prices.tab` uses one series (`infrastructure` or `buildings`) for both capital
construction and recurring maintenance of that object family. Real maintenance cost does not
always track real construction cost across centuries, because maintenance regimes, mechanisation
and safety standards change independently of new-build prices. Any residual gap between two eras
reflects real regime differences or index divergence and is documented on the affected class
rather than corrected with an unmeasured labour-share factor.

## Open questions

- Should the engine support a dedicated `infrastructure maintenance` or `building maintenance`
  series in `New/config/prices.tab` if a reliable long-run British maintenance price index becomes
  available?
