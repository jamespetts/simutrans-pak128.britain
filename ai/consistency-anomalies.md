---
status: draft
verified: New ex-15 working tree, 2026-12-08; simutrans-extended ex-15 @ 39db47c223 plus staged working tree (convoy.cc Option-A vessel-grouped scaling, physics_probe.cc), 2026-12-08
---
# Consistency anomalies

**Covers**: the working register for the first-order consistency rule in
[consistency-equilibrium](consistency-equilibrium.md). It lists every currently open anomaly in
`New/` with its exact scope, classification, live counts and next check, followed by the closed
anomaly index (`A1`–`A76`) for traceability.

## Terms

- **Conversion-only vehicle**: a vehicle section in `New/` carrying `available_only_as_upgrade=1`,
  meaning players obtain it solely by upgrading a donor vehicle listed with `upgrade[n]=<target>`.
- **Duty-coherence identity**: the check in
  [cost-balancing/validate_traction_maintenance.py](cost-balancing/validate_traction_maintenance.py)
  that recovers implied annual kilometres from `fixed_cost`, the class fixed/running split and mean
  running cost `(runningcost + max_running_cost) / 2`, and tests agreement with the documented class
  duty in [vehicle-cost/mean-annual-distance](vehicle-cost/mean-annual-distance.md).
- **GBP1900**: the pakset's real-money unit, pounds sterling deflated to the 1900 base (`100` in
  `New/config/prices.tab`); one `GBP1900` equals `2,018.617` raw capital or upgrade units.
- **Self-upgrade loop**: a `.dat` vehicle section whose `upgrade[n]` field names its own `name`.

## How to work an entry

Read [consistency-equilibrium](consistency-equilibrium.md) before changing any value. Close an entry
only when the root cause is fixed and every connected validator passes, or when the boundary is
proved local. When a fix reveals another anomaly, add it to the Open Anomalies table and work it
through the same process.

## Open anomalies (6 live entries)

Zero actionable `.dat` or tooling defects remain open. Every remaining entry is an unread primary-research source (`A9`, `A10`), a remaining sector-migration phase (`A13`), or a structural integer-field resolution or validator-coverage boundary (`A26`, `A27`, `A30`).

### Primary-research and sector-migration items (`A9`, `A10`, `A13`)

| ID | Anomaly | Scope | Classification | Status |
|---|---|---|---|---|
| A9 | The `0.85` diesel-electric transmission efficiency in `fuel_per_kwh` is a component estimate (bounded `0.82`–`0.88`) awaiting British class-level dynamometer measurements | all diesel-electric vehicles | component estimate | open |
| A10 | `BR-Class93` battery-to-wheel efficiency (`0.85`) and light-move factor (`0.60`) are estimates governing its 28 km battery range | `trains/br-cl93.dat`; future battery rail vehicles | local estimate | open |
| A13 | Non-locomotive vehicle sectors remain to be checked against the retire-date policy in [objects/vehicle-fields](objects/vehicle-fields.md) (standard-gauge and London Underground locomotive role-continuity gaps are closed) | multiple units, carriages, road, water, air, tram and narrow-gauge sections | shared policy model, remaining sectors | open |

### Integer-field resolution and validator-coverage limits (`A26`, `A27`, `A30`)

| ID | Anomaly | Scope | Classification | Status |
|---|---|---|---|---|
| A26 | Rail freight wagons carry the 65/35 split at 40,000 km where integer resolution permits, leaving 23 early/light wagons truncated to `runningcost=0` (`<0.5` raw/km) and 70 at `runningcost` 1–4 below the 5-unit duty-identity threshold (`4` wagons duty-checked, passing `0.96`–`1.05`) | 97 wagon sections in `New/trains/` and `New/narrowgauge/` | integer-field resolution limit | open |
| A27 | Rail carriages carry the 70/30 split across all 896 real carriages (`183` duty-checked, passing `0.92`–`1.04`), leaving 713 carriages at `runningcost` 1–4 below the 5-unit duty-identity threshold | 896 carriage sections in `New/trains/` and `New/narrowgauge/` | integer-field resolution limit | open |
| A30 | Duty-identity validator covers 1,359 of 3,669 live sections (0 failures, 0 ambiguous); the remaining 2,310 sections fall outside a single-split check due to duty-dependent band splits or zero-fixed design (1,078 sections: 703 road, 230 air, 123 powered water, 22 maglev), all-fixed design (410 sections: 249 unpowered-other including holds and tenders, 93 all-fixed water, 36 tram horses and zero-cost LRV sections, 23 early/light wagons truncated to `runningcost=0`, 9 rail horses) and integer rounding at `runningcost` 1–4 (822 sections: 713 carriages, 70 wagons, 33 multiple units, 6 trams) | 2,310 live vehicle sections across `New/` | validator coverage boundaries | open |

---

## Detailed notes for open anomalies

### A9 and A10 — Remaining fuel/battery component estimates

- **`A9`**: the `0.85` diesel-electric transmission efficiency in `fuel_per_kwh` is stated as an AC-AC component estimate (`0.849`, bounded `0.82`–`0.88`) in [fuel/pass-2026-12-04](fuel/pass-2026-12-04.md). The Jet Propulsion Laboratory locomotive study (JPL Publication 8M01, 1981) measures 88%–90% peak transmission efficiency on US alternator-rectifier DC-motor locomotives; British class-level dynamometer measurements sit in the unread British Transport Commission Performance and Efficiency Test Bulletins recorded in [cost-balancing/negative-findings](cost-balancing/negative-findings.md).
- **`A10`**: `BR-Class93` battery-to-wheel efficiency (`0.85`) and light-move factor (`0.60`) govern its 28 km battery range in `New/trains/br-cl93.dat`. No public Stadler or Rail Operations Group battery trial consumption or efficiency measurement exists yet; the route is recorded in [cost-balancing/negative-findings](cost-balancing/negative-findings.md).

### A13 — Fleet-wide `retire_year` role-continuity pass

The retire-date policy in [objects/vehicle-fields](objects/vehicle-fields.md) (`[USER-DIRECTION:2026-12-02]`, clarified `[USER-DIRECTION:2026-12-08]`) sets each vehicle's retire date to its out-of-production date unless that would leave a multi-year gap with no purchasable vehicle of that type, in which case retirement extends by a random 1–4 months past the replacement class's introduction. Shunting is abstracted in the game, so trip-freight classes such as `BR-Class09` do not create a shunting gap, and a donor retiring before a later conversion introduces is not a gap.

Standard-gauge rail and London Underground locomotives are complete (`BR-Class47` -> `2000-05`, `BR-Class58` -> `1989-11`, `BR-Class67` -> `2014-11`, `BR-Class70` -> `2026-10`, `BR-Class73` -> `2014-05`, `BR-Class90` -> `2014-04`, `SR-CC` -> `1958-11`, `Metropolitan-B-Class` -> `1891-07`), with zero multi-year type gaps remaining in standard-gauge, London Underground or narrow-gauge locomotives.

**Next check**: audit multi-year type gaps in non-locomotive sectors (multiple units, carriages, road, water, air, trams and narrow-gauge stock) using the same policy rule.

### A26, A27 and A30 — Integer `runningcost` resolution and validator coverage

Live [cost-balancing/validate_traction_maintenance.py](cost-balancing/validate_traction_maintenance.py) coverage across all 3,669 live sections (`duty_failures=0`, `structural_and_series_failures=0`, `ambiguous=0`):

| Class group | Total | Duty-checked | All-fixed | Rounding (`rc` 1–4) | Band / no single split |
|---|---:|---:|---:|---:|---:|
| `loco-steam` | 373 | 373 | 0 | 0 | 0 |
| `loco-diesel` (incl. electric) | 71 | 71 | 0 | 0 | 0 |
| `horse-rail` | 9 | 0 | 9 | 0 | 0 |
| `mu` | 708 | 675 | 0 | 33 | 0 |
| `carriage` | 896 | 183 | 0 | 713 (`A27`) | 0 |
| `tram` | 95 | 53 | 36 (horses + 30 zero-cost LRV) | 6 | 0 |
| `wagon` | 97 | 4 | 23 (`A26`) | 70 (`A26`) | 0 |
| `road` | 703 | 0 | 0 | 0 | 703 (band split; audited in `A47`–`A49`) |
| `water` | 216 | 0 | 93 (sail/unpowered/horses) | 0 | 123 (60/40 band; `A28`, `A53`) |
| `air` | 230 | 0 | 0 | 0 | 230 (DMC calendar/km band; `A28`, `A54`) |
| `maglev` | 22 | 0 | 0 | 0 | 22 (`fixed_cost=0`; `A50`) |
| `unpowered-other` | 249 | 0 | 249 (tenders/Garratt/holds) | 0 | 0 |
| **Total** | **3,669** | **1,359** | **410** | **822** | **1,078** |

Because 1 raw `runningcost` unit equals `0.00005208` GBP1900/km, low-upkeep carriages (`A27`) and freight wagons (`A26`) cannot represent a precise fixed/running ratio below `runningcost=5` without changing engine field resolution; they still recover their full annual maintenance envelope through `fixed_cost`.

---

## Closed anomalies register (`A1`–`A76`)

| ID | Summary | Closed | Resolution record |
|---|---|---|---|
| A1 | Fuel rates fitted as service averages while the engine adds its full-power acceleration branch | 2026-12-03 | [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md) (work-based `fuel_per_kwh` charge) |
| A2 | Two-branch rail fuel charge law (`vehicle_t::calc_fuel_consumption`) | 2026-12-03 | Intentional engine design since `ce30792ba7`; recorded in [engine-bugs](engine-bugs.md) |
| A3 | `BR-Class99` and `BR-Class93` electric vs diesel fuel-rate mismatch | 2026-12-03 | Closed with `A1` in [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md) |
| A4 | `BR-Class88` carried `power=4700` (Class 91 rating) and 2,980 kW fuel rate | 2026-12-03 | Corrected to `4000` kW; diesel mode added in `A33` |
| A5 | Five `BR-374` power cars carried `power=2000` with a 3,200 kW fuel rate | 2026-12-03 | Aligned to `2000` kW |
| A6 | Divergent cross-sector fuel calibration methods | 2026-12-03 | Unified under the work-based charge in [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md) |
| A7 | Mixed tax bases across fuel price series | 2026-12-03 | Net series plus separate `fuel_duty` keys in [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md) |
| A8 | `0.85` diesel duty factor vs measured ratio | 2026-12-03 | Re-expressed as transmission efficiency in `fuel_per_kwh` (estimate tracked in `A9`) |
| A11 | Compressed formations on `BR-373` and `BR-374` | 2026-12-08 | Closed under `[USER-DIRECTION:2026-12-08]`: intentional under the work-based `fuel_per_kwh` charge law and repeatable intermediate cars; underlying coupling and cost/drag defects split to `A62` and `A63` |
| A12 | 60 trams carried duty `1.00`, doubling total fuel charge | 2026-12-03 | Migrated to work-based `fuel_per_kwh` in [fuel/pass-2026-12-03](fuel/pass-2026-12-03.md) |
| A14 | `BR-Class66` and `BR-Class74` duty-identity mismatch | 2026-12-05 | [cost-balancing/traction-cost-correction-targets.csv](cost-balancing/traction-cost-correction-targets.csv) and [cost-balancing/traction-cost-proposals.csv](cost-balancing/traction-cost-proposals.csv) |
| A15 | `BR-Class69`, `BR-Class93`, `BR-Class99` wear ramp centred above target | 2026-12-05 | [cost-balancing/traction-cost-correction-targets.csv](cost-balancing/traction-cost-correction-targets.csv) |
| A16 | [conversion-chains](conversion-chains.md) vehicle purchase/fixed factors off by 8x | 2026-12-05 | Corrected to `0.00049539` and `0.00099078` with `x 0.125` object scale |
| A17 | Twelve live vehicles had upgrade price exceeding `cost` | 2026-12-05 | Capped at `<= cost` (`0` violations live; further superseded by sourced prices in `A51`–`A55` and `A58`) |
| A18 | `max_running_cost < runningcost` on two Scammell trailers | 2026-12-05 | [cost-balancing/scammell-wear-ceiling-targets.csv](cost-balancing/scammell-wear-ceiling-targets.csv) and `A47` |
| A19 | 71 dormant sections in `New/livery-trains/` disagreed with base objects | 2026-12-05 | Folder deprecated and excluded from `New/Makefile` by user direction |
| A20 | Electric locomotive fleet split across four maintenance bases | 2026-12-05 | Unified electric series in [cost-balancing/electric-level-rebase-targets.csv](cost-balancing/electric-level-rebase-targets.csv) and `A55`; Calder 1977 gate `0.525` in `0.30`–`0.60` |
| A21 | EMU and DMU cars shared one flat per-car maintenance rate | 2026-12-05 | Mean-preserving traction split in [cost-balancing/mu-traction-premium-targets.csv](cost-balancing/mu-traction-premium-targets.csv) and [cost-balancing/mu-bimode-neutral-targets.csv](cost-balancing/mu-bimode-neutral-targets.csv) |
| A22 | `BR-Class74` carried 65,000 km duty rates against 113,000 km band | 2026-12-05 | Duty rebased in [cost-balancing/traction-cost-proposals.csv](cost-balancing/traction-cost-proposals.csv) and `A55`; `BR-Class71` link and rebuild price closed in `A57` |
| A23 | Derived-bound authorisation for `A17` and `A22` | 2026-12-05 | Authorised `[USER-DIRECTION:2026-12-05]` in [cost-balancing/traction-cost-proposals.csv](cost-balancing/traction-cost-proposals.csv) |
| A24 | 1960–1999 multiple units used 120,000 km duty instead of measured 131,000 km | 2026-12-05 | [cost-balancing/fleet-duty-targets.csv](cost-balancing/fleet-duty-targets.csv) |
| A25 | Early tube/metro stock used 100,000 km duty instead of measured 120,000 km | 2026-12-05 | [cost-balancing/fleet-duty-targets.csv](cost-balancing/fleet-duty-targets.csv) |
| A28 | All 342 ships and 230 aircraft were all-fixed with no per-km utilisation charge | 2026-12-07 | [cost-balancing/anomaly-closure-pass-2026-12-07](cost-balancing/anomaly-closure-pass-2026-12-07.md) (refined in `A53` and `A54`) |
| A29 | 704 road vehicles unaudited on absolute standing/per-km figures | 2026-12-08 | Audited and rebased across `A47`, `A48` and `A49`; split-band validator coverage tracked in `A30` |
| A31 | `fuel_duty[petrol,air]` missed 1982–2007 avgas half-rate and 2009–2011 changes | 2026-12-05 | [fuel/duty-series-research](fuel/duty-series-research.md) section 7 |
| A32 | Rebated gas-oil duty held flat 1933–1968 instead of statutory 1947/1961/1967 steps | 2026-12-05 | [fuel/duty-series-research](fuel/duty-series-research.md) |
| A33 | `BR-Class88` modelled electric-only instead of dual-mode electric/diesel | 2026-12-05 | Dual-mode applied `[USER-DIRECTION:2026-12-05]`; verified in [fuel/gate-status](fuel/gate-status.md) |
| A34 | Modern signalboxes priced as a whole 488-route Euston box using `infrastructure` index | 2026-12-06 | [cost-balancing/signalbox-capacity-series-targets-2026-12-06.csv](cost-balancing/signalbox-capacity-series-targets-2026-12-06.csv) |
| A35 | Lineside roadsign capital 100x target (`roadsign_writer_t::write_obj` x100 unit error) | 2026-12-07 | [cost-balancing/roadsign-capital-unit-error-2026-12-06](cost-balancing/roadsign-capital-unit-error-2026-12-06.md) |
| A36 | Four pre-1951 power signalboxes took mechanical capital and flat `maintenance=541` | 2026-12-08 | Measured Derby 1908 electro-pneumatic upkeep (`156.44` raw/lever) in [cost-balancing/signalbox-maintenance-rebalance-2026-12-08.csv](cost-balancing/signalbox-maintenance-rebalance-2026-12-08.csv) and user-directed multi-source capital `ESTIMATE` (`123.42` GBP1900/lever) in [cost-balancing/signalbox-early-power-capital-2026-12-08.csv](cost-balancing/signalbox-early-power-capital-2026-12-08.csv); synced in `measured-infrastructure.csv` and `capital-share-explanations-2026-12-07.csv`; unread archive routes logged in [cost-balancing/negative-findings](cost-balancing/negative-findings.md) |
| A37 | Mechanical signalbox maintenance flat `541` regardless of lever capacity | 2026-12-08 | Lever-proportional Spetisbury 1901 rate (`60.08` raw/lever, lever scaling corroborated by LNWR 1884 £1.38/lever-yr in ICE 1885) applied across all 7 mechanical boxes in [cost-balancing/signalbox-maintenance-rebalance-2026-12-08.csv](cost-balancing/signalbox-maintenance-rebalance-2026-12-08.csv) and synced in `measured-infrastructure.csv` |
| A38 | Station and depot building-class rows deflated with `infrastructure` instead of `buildings` | 2026-12-06 | [cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md) |
| A39 | Standard and modern station class rates used wrong index years (1938/1950 vs 1932/1954) | 2026-12-06 | [cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md) |
| A40 | Eight goods/mail station extensions priced at passenger-place rate | 2026-12-06 | [cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md) |
| A41 | Marker boards, beacons and signs carried wrong signal maintenance rates | 2026-12-06 | [cost-balancing/building-class-pass-2026-12-06](cost-balancing/building-class-pass-2026-12-06.md) |
| A42 | Power and modern signalbox capital omitted fixed minimum building term | 2026-12-06 | [cost-balancing/signalbox-fixed-variable-2026-12-06](cost-balancing/signalbox-fixed-variable-2026-12-06.md) |
| A43 | `way_only_cost` written to 88 ground-level ways and overwrote 19 elevated values | 2026-12-07 | [cost-balancing/way-only-cost-audit-2026-12-07](cost-balancing/way-only-cost-audit-2026-12-07.md) |
| A44 | 84 ground-level ways carried single class-column rates instead of permanent-way accounts | 2026-12-07 | [cost-balancing/ways-tunnels-depots-rebalance-2026-12-07](cost-balancing/ways-tunnels-depots-rebalance-2026-12-07.md) |
| A45 | `forge_cost_*` and way `cost` derived as residuals of each other | 2026-12-07 | Rebased from bed-preparation accounts in [cost-balancing/ways-tunnels-depots-rebalance-2026-12-07](cost-balancing/ways-tunnels-depots-rebalance-2026-12-07.md) |
| A46 | Recurring costs derived as a percentage of capital across infrastructure and vehicles | 2026-12-07 | Re-derived on physical drivers per [maintenance-not-a-share-of-capital](maintenance-not-a-share-of-capital.md); `audit_capital_proportional.py` reports 360 explained, 0 unexplained |
| A47 | Road same-chassis variant splits and undifferentiated specialist freight bodies | 2026-12-07 | [cost-balancing/road-vehicle-consistency-targets-2026-12-07.csv](cost-balancing/road-vehicle-consistency-targets-2026-12-07.csv) and [cost-balancing/special-road-bodies-targets-2026-12-07.csv](cost-balancing/special-road-bodies-targets-2026-12-07.csv) |
| A48 | Road capital misrouting (`MercedesSprinter` vs artics) and 18 bus metadata errors | 2026-12-08 | [cost-balancing/road-capital-rebalance-targets-2026-12-08.csv](cost-balancing/road-capital-rebalance-targets-2026-12-08.csv), `vehicle-features-general.csv`, `vehicle-adjustments.csv` |
| A49 | Road upkeep/overhaul misrouting, steam road locomotives, and BEB/trolley/hybrid ratios | 2026-12-08 | [cost-balancing/road-maint-rebalance-targets-2026-12-08.csv](cost-balancing/road-maint-rebalance-targets-2026-12-08.csv), [cost-balancing/road-batch1b-rebalance-targets-2026-12-08.csv](cost-balancing/road-batch1b-rebalance-targets-2026-12-08.csv), [cost-balancing/research-gaps-2026-12-08](cost-balancing/research-gaps-2026-12-08.md) |
| A50 | Maglev standing `fixed_cost` double-charge, truncated `payload[3]`, non-monotonic pricing | 2026-12-08 | [cost-balancing/maglev-rebalance-targets-2026-12-08.csv](cost-balancing/maglev-rebalance-targets-2026-12-08.csv) |
| A51 | Tramway 1948–1950 `+92%` cliff, trailers, `Toastrack`/`feltham`/`Blackpool-Millenium`, LRV upkeep, stale zero-section overhauls | 2026-12-08 | [cost-balancing/trams-rebalance-targets-2026-12-08.csv](cost-balancing/trams-rebalance-targets-2026-12-08.csv), [cost-balancing/research-gaps-2026-12-08](cost-balancing/research-gaps-2026-12-08.md) |
| A52 | Narrow-gauge unanchored upkeep, 155.8% diesel overhauls, non-tonne wagon splits | 2026-12-08 | [cost-balancing/narrowgauge-rebalance-targets-2026-12-08.csv](cost-balancing/narrowgauge-rebalance-targets-2026-12-08.csv), [cost-balancing/research-gaps-2026-12-08](cost-balancing/research-gaps-2026-12-08.md) |
| A53 | Water cross-class misbindings, inverted 60/40 running split, overhaul routing, conversion `upgrade_price` | 2026-12-08 | [cost-balancing/water-rebalance-targets-2026-12-08.csv](cost-balancing/water-rebalance-targets-2026-12-08.csv), [cost-balancing/research-gaps-2026-12-08](cost-balancing/research-gaps-2026-12-08.md) |
| A54 | Aircraft L-049 `weight`, 11 metadata errors, heavy-check scaling, rigid airships, cabin/P2F `upgrade_price`, 2 Vanguard self-loops | 2026-12-08 | [cost-balancing/air-rebalance-targets-2026-12-08.csv](cost-balancing/air-rebalance-targets-2026-12-08.csv), `vehicle-features-general.csv`, `New/air/vickers-vanguard-952.dat` |
| A55 | SG rail 112 zero-cost `-rear` carriages, 27 zero-cost MU cars, `br-mk1/3/4` sign, `ford` leak, pre-1956 kW/hp, tank `0.86`, Class 66 18-yr overhaul, `BR-Class43` duty, qualitative upkeep, rebuild `upgrade_price`, wagon chassis | 2026-12-08 | [cost-balancing/sg-carriages-rebalance-targets-2026-12-08.csv](cost-balancing/sg-carriages-rebalance-targets-2026-12-08.csv), [cost-balancing/sg-wagons-rebalance-targets-2026-12-08.csv](cost-balancing/sg-wagons-rebalance-targets-2026-12-08.csv), [cost-balancing/sg-locos-mus-rebalance-targets-2026-12-08.csv](cost-balancing/sg-locos-mus-rebalance-targets-2026-12-08.csv), [cost-balancing/evidence_data.py](cost-balancing/evidence_data.py) |
| A56 | Three live `.dat` vehicle sections contained self-upgrade loops (`upgrade[0]=<self>`) | 2026-12-08 | Loops removed on `dennis-4t-bus-single-pneumatic` and `gwr-aberdare-superheated`; `LMR-4Wheel-mail-short-wheelbase` retargeted to `LMR-4Wheel-Mail`; automated self-upgrade check added to `validate_traction_maintenance.py` |
| A57 | Unreachable `LSWR-700-class-superheated` and unlinked `BR-Class71` -> `BR-Class74` | 2026-12-08 | Upgrade links added in `trains/lswr-700-class.dat` and `trains/br-cl71.dat`; `BR-Class74` `upgrade_price=18635681` (June 1967 GBP 62,500 forecast, `ESTIMATE [USER-DIRECTION:2026-12-08]`) in [cost-balancing/upgrade-price-estimated-targets-2026-12-08.csv](cost-balancing/upgrade-price-estimated-targets-2026-12-08.csv); unreachable-target check added to `validate_traction_maintenance.py` |
| A58 | Missing `upgrade_price` on conversion-only vehicles and exact-kind conversion siblings | 2026-12-08 | 54 verified rows in [cost-balancing/upgrade-price-verified-targets-2026-12-08.csv](cost-balancing/upgrade-price-verified-targets-2026-12-08.csv) and 106 user-directed bounded `ESTIMATE` rows in [cost-balancing/upgrade-price-estimated-targets-2026-12-08.csv](cost-balancing/upgrade-price-estimated-targets-2026-12-08.csv); 0 of 85 live `available_only_as_upgrade=1` sections (`cost > 0`) lack `upgrade_price < cost`; archive routes logged in [cost-balancing/negative-findings](cost-balancing/negative-findings.md) |
| A59 | `BR-Class769` Flex modelled diesel-only without electric mode; `BR-801MiddleComposite` emergency tank review | 2026-12-08 | `BR-769Motor` converted to bi-mode `electric, diesel` (`990, 780` kW; `speed=160, 137`; `range=0, 966`; `way_constraint_permissive_mode[0][2]=2`), `BR-769Pantograph` date aligned, `physical-register.csv` updated; `BR-801MiddleComposite` 1,550 L emergency AGU tank confirmed via LNER FOI |
| A60 | `upgrade_price` missing from `field-registry.csv`; family and traction validator misclassifications | 2026-12-08 | Registered `upgrade_price` in `field-registry.csv` and [evidence-standards](evidence-standards.md); fixed `validate_vehicle_families.py` (target-only `upgrade_price` check, `key=str`), `validate_traction_maintenance.py` (`horse-rail` rail-only scoping, `boats/holds/` routing, `BR-Class43*` 200,000 km duty, upgrade-graph and constraint checks) and `build_sg_locos_mus_targets_2026-12-08.py` |
| A61 | Non-UTF-8 bytes in 13 live `.dat` files | 2026-12-08 | All 13 files transcoded cleanly to UTF-8 and verified through `Makeobj-Extended` |
| A62 | Asymmetric/uncoupleable `Constraint[Prev]`/`Constraint[Next]` on `BR-374(first)` and `LNWR-Renown` / `LNWR-PrinceOfWales-Tender` | 2026-12-08 | Reciprocal coupling constraints added in `trains/br-374.dat`, `trains/lnwr-renown-class.dat` and `trains/lnwr-prince-of-wales.dat`; automated constraint check added to `validate_traction_maintenance.py` |
| A63 | Intermediate MU cars whose names contain `front`/`rear` (or `restaurant`) misclassified as driving cars on `cost` (17 rows) and `air_resistance` (39 rows) | 2026-12-08 | Reclassified across 16 files in [cost-balancing/mu-intermediate-reclass-targets-2026-12-08.csv](cost-balancing/mu-intermediate-reclass-targets-2026-12-08.csv), spurious `catering_level=4` removed from `BR-370BrakeFirstRear`, generator classifier fixed in `build_sg_locos_mus_targets_2026-12-08.py`, and 2 coincidental `BR-331` matches logged in `capital-share-explanations-2026-12-07.csv` |
| A64 | Eleven pre-1928 pneumatic-tyre road vehicles carried solid-tyre `rolling_resistance=110` | 2026-12-08 | Corrected to cross-ply pneumatic `rolling_resistance=55` in [fuel/pneumatic-rolling-correction-2026-12-08.csv](fuel/pneumatic-rolling-correction-2026-12-08.csv) |
| A65 | Five sibling metadata typos (`LMR-4Wheel-Mail-Guard-rear` weight, `1992TubeStockRear` weight, `lswr-30ft-fruit-brake-6-wheel-elliptical` retire month, `BR-491[TC]Buffet` axles, `available_only_as_upgrade=1` omitted on 3 conversion siblings) | 2026-12-08 | Corrected directly in the five `.dat` files (`trains/lmr-4wheel-mail.dat`, `london-underground/1992-tube-stock.dat`, `trains/lswr-30ft-fruit-brake.dat`, `trains/br-491[tc].dat`, `bus/super-sentinel-pneumatic.dat`, `trains/sr-augmentation-trailers.dat`) |
| A66 | Four unpowered EMU trailers (`BR-491[TC]`, `BR-499[TLV]`) carried carriage duty instead of 131,000 km/yr MU duty | 2026-12-08 | Rebased in [cost-balancing/br491-499-duty-targets-2026-12-08.csv](cost-balancing/br491-499-duty-targets-2026-12-08.csv), leaving 0 `AMBIGUOUS` sections in `validate_traction_maintenance.py` |
| A67 | `power-signalbox-deco` carried stale 2026-11-29 capital-proportional `maintenance=84782` | 2026-12-08 | Replaced with per-controlled-post rate `58931` (`36 x 1636.98`) in [cost-balancing/signalbox-maintenance-rebalance-2026-12-08.csv](cost-balancing/signalbox-maintenance-rebalance-2026-12-08.csv) and synced in `measured-infrastructure.csv` |
| A68 | Non-wheeled road biological traction (20 horse/drover/post-boy objects) and `MailBike` carried solid-tyre `rolling_resistance=110` (Issue #179) | 2026-12-08 | Restored `rolling_resistance=0` on 20 non-wheeled road `bio` objects and `15` on `MailBike` in [fuel/issue179-physics-corrections-2026-12-08.csv](fuel/issue179-physics-corrections-2026-12-08.csv); post-mortem in [fuel/forensic-audit-2026-12-08](fuel/forensic-audit-2026-12-08.md) |
| A69 | 12 solid-tyred 1928 Sentinel DG4/DG6 wagons carried `rolling_resistance=55`; 23 documented pre-1928 pneumatic buses/coaches/trolleybuses carried `110`; 2 `LeylandT45Roadtrain*` radial tractors carried `30` | 2026-12-08 | Reclassified by documented tyre equipment (`110`, `55` and `15`) in [fuel/issue179-physics-corrections-2026-12-08.csv](fuel/issue179-physics-corrections-2026-12-08.csv) |
| A70 | Towpath traction (`BoatHorsesSingle`, `BoatHorsesFly`, `TowpathTractor`) carried hull `water_resistance`; 134 water hold modules lacked `air_resistance=1` (triggering `25.0 N/(m/s)^2` fallback) or carried `water_resistance`; 3 zero-length land mail holds lacked `air_resistance=1` and host rolling resistance | 2026-12-08 | Moved towpath traction to `fuel_model=1` with land drag/rolling resistance; removed 7 erroneous `water_resistance` keys; set `air_resistance=1` across all 134 water holds and 3 land mail holds; logged engine defects in [engine-bugs](engine-bugs.md) sections 7–8 |
| A71 | `ThameslineRiverbus` misclassified as displacement hull (`water_resistance=1452649`); `TyneFerry` and `SeineNetterDiesel` carried undocumented excessive speeds (`25`/`30 km/h`); 24 water hulls in `water-resistance.csv` treated non-tonne payload units as tonnes | 2026-12-08 | Moved `ThameslineRiverbus` to `fuel_model=3`, `air_resistance=985`; updated `TyneFerry` and `SeineNetterDiesel` to documented particulars (`20 km/h`) and re-derived 24 mass-bugged hulls in [fuel/issue179-physics-corrections-2026-12-08.csv](fuel/issue179-physics-corrections-2026-12-08.csv), `water-resistance.csv` and `hull_model.py` |
| A72 | All 22 `New/maglev/*.dat` electric vehicles carried stale `fuel_per_kwh=2500` (fuel-cell) and `RMU-aerocab(rear)` omitted `gear=100` / `power_output_ratio=100` | 2026-12-08 | Set `fuel_per_kwh=1176` across all 22 maglev objects and `gear=100`, `power_output_ratio=100` on `RMU-aerocab(rear)`; synced `physical-register.csv` |
| A73 | 161 powered road passenger diesel buses remained at `power_output_ratio=86` instead of documented `74` (`0.6512`); `optare-solo-ev` (`gear=50`) and `BR-Class93` mode 1 battery (`gear=80`) were skipped by `apply_literal_gear.py` | 2026-12-08 | Completed `power_output_ratio=74` with charge-preserving `fuel_per_kwh` reconversion across all 161 buses; set battery literal `gear=85` and `fuel_per_kwh=1000` on `optare-solo-ev` and `BR-Class93`; synced 164 rows in `physical-register.csv` |
| A74 | 14 Thornycroft semi-trailers (`thornycroft-amazon.dat`, `thornycroft-q-artic.dat`) retained pre-20% incremental drag (`86`/`92`) and 53 converted trailers kept stale increment comments | 2026-12-08 | Converted 14 trailers to standalone drag (`429`/`459`) and updated 53 stale comments |
| A75 | `Blackpool-Millenium` (`aux=50000, ar=396, fk=1218`), `BR-139` (`aux=4670, ar=460`), 4 streamlined GWR railcars and `leyland-railbus` (`ar=597`) misclassified by `intro_year`/body class; zero-length `Garrett-*-middle` carried duplicate `air_resistance=372`; `rail-air-drag.csv` drifted from `.dat` by 39 `A63` rows | 2026-12-08 | Corrected all 9 objects in [fuel/issue179-physics-corrections-2026-12-08.csv](fuel/issue179-physics-corrections-2026-12-08.csv), synced 48 rows in `rail-air-drag.csv`, and repaired Gate 2 (`validate_field_semantics.py`) plus added `audit_fleet_equilibrium.py` |
| A76 | Six zero-payload sailing hull+holds ships (`BrigHull`, `SchoonerHull`, `EastIndiamanHull`, `BlackwallFrigateHull`, `ClipperHull`, `WindjammerHull`) omitted `fuel_ref_weight` and carried bare-hull `water_resistance`, inflating loaded hull drag under Option-A vessel-grouped scaling | 2026-12-08 | Whole-vessel laden `fuel_ref_weight` and re-derived `water_resistance` applied in [fuel/sailing-hull-ref-weight-2026-12-08.csv](fuel/sailing-hull-ref-weight-2026-12-08.csv), synced in [fuel/water-resistance.csv](fuel/water-resistance.csv), enforced in `validate_field_semantics.py` and verified in `audit_fleet_equilibrium.py` and engine `-physics_probe` |
