---
status: superseded
verified: New working tree 2026-12-07; superseded by ways-tunnels-depots-rebalance-2026-12-07.md
---
# Way cost and maintenance pass, 2026-12-07

> **Superseded (2026-12-07).** Ground-level ways, `forge_cost_maglev`/`monorail`, and `river.dat`
> have been superseded by [ways-tunnels-depots-rebalance-2026-12-07](ways-tunnels-depots-rebalance-2026-12-07.md).
> Do not use the figures in this file as current state.

**Covers**: every ground-level `Obj=way` `cost` and `maintenance` value in `New/ways/`,
and every `forge_cost_<waytype>` and `parallel_ways_forge_cost_percentage_<waytype>`
setting in `New/config/simuconf.tab`. The 19 elevated ways are outside this pass.

Companions: [way-cost-method](../cost-balancing/way-cost-method.md) (the rules),
[maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md) (the
recurring-cost rule and the 2026 failure), [infrastructure-cost-evidence](../infrastructure-cost-evidence.md)
(the measured figures), [conversion-chains](../conversion-chains.md) (the unit arithmetic).

## The model applied

- **`cost`** is the way alone: the full permanent way on an existing formation. It is
  what renewal charges. It excludes the formation.
- **`forge_cost_<waytype>`** is the formation creation cost. It is charged once, on
  ground that does not already carry a way.
- **Construction on virgin ground** is `cost + forge`. So the measured whole
  construction of an object, less the forge, is its `cost`.
- Where the stored value is already the way alone, the forge is not subtracted. The
  tram value is the complete street track less the 1911 bed; the maglev value is the
  Munich guideway line, whose earthworks are a separate line item; the motorway and
  tarmac road values are pavement- or surface-only rates.

## Forge settings

| Waytype | Setting before | Setting now | GBP1900/km | Derivation |
|---|---:|---:|---:|---|
| track | 88,000 | **76,400** | 302.9 | Liverpool & Manchester 1830 formation £338.1 + fencing £167.7 = £505.8 per route km for a double-track formation. The Arup Stratford-Honeybourne 2012 bill of quantities prices a double-track formation at 1.667 times a single-track formation, so the single-track forge is 505.8 / 1.667 = 302.9. Cross-check: 302.9 x 1.67 = £505.8, the measured double-track figure. |
| narrowgauge | 95,000 | **54,300** | 215.0 | Track forge x 0.71: the Welsh Highland 1922 contract specifies a 10 ft bank top against a 14 ft standard single-track formation, and Lewis 1882 gives 11 ft against 14 ft for a 3 ft gauge. |
| road | 20,000 | **20,000** | 79.0 | Telford 1825 bed preparation £110.1/km over a 32 ft formation, scaled to a 7 m carriageway. Unchanged from the previous derivation, which is sound. |
| tram | 89,000 | **89,000** | 352.7 | 1911 trench and concrete bed, £600 a mile. The Glasgow 1879 contract prices excavation £62.5 and concrete £178.5 per track km, a lower bound; the 1911 figure is the direct statement of the forge scope. |
| water | 0 | **0** | 0 | Canals carry the whole channel in the way cost; user direction 2026-11-24. |
| air | 110,000 | **124,600** | 493.8 | 76 per cent of the drained-and-stabilised grass taxiway: £2.50/m2 over 23 m at the 2024 index, £649.7/km, of which 76 per cent is levelling, drainage and stabilisation. The cheapest object's whole construction is the ceiling. |
| maglev | 108,000 | **3,682,800** | 14,595.3 | Munich Transrapid 2007 earthworks line, EUR 1.18m per track-km at grade, deflated at index 5,530 and EUR 1 = GBP 0.684. |
| monorail | 108,000 | **3,682,800** | 14,595.3 | No monorail objects in the pakset; set to the maglev earthworks value so the setting is not a leftover. |

`parallel_ways_forge_cost_percentage_track` changes from 35 to **67**: the Arup bill
prices the double-track formation at £250/m against £150/m for single, a marginal
second track at 66.7 per cent of the first. The other parallel percentages are
unchanged: no measurement distinguishes them.

## Capital

Every value is GBP1900 per route kilometre, single track; the `.dat` raw value is
GBP x 252.327.

### Track

- **Pre-1830** (waggonway, plateway, cast iron): the previous class estimates for the
  way alone, £416.1, £772.8 and £653.9. `ESTIMATE`; there is no measured installed cost
  for a wooden, plate or cast-iron way.
- **Standard gauge 1820-1948**: installed permanent way = the Mills 1898 materials
  schedule plus the fixed laying and ballast component measured at Dewsbury 1881-82.
  Materials = (11.2 x rail lb/yard - 20) x 100/95; laying and ballast = £650.68. So a
  28 lb way is £959.7, a 55 lb way £1,278.0, an 86 lb way £1,643.5 and a 109 lb way
  £1,914.7. The two rows that the previous pass gave an era default now use the rail
  weight stated in their own `.dat` comment: 75 lb and 82 lb.
- **Modern 1968-1992**: ORR CP5/CP6 full plain-line replacement, £1,451 and £1,411 per
  track metre at 2021 prices, midpoint £1,431; deflated at index 7,409 = £19,314/km;
  raw 4,870,000. The ORR costs earthworks and drainage as separate disciplines, so this
  is the permanent way. The TGV and Channel Tunnel slab track have no measured cost and
  take the same anchor as an `ESTIMATE`.

### Narrow gauge

Narrow-gauge way = 40 per cent of the standard-gauge installed way at the same rail
weight. The Welsh Highland 1922 contract gives £409 GBP1900/km at 40 lb against £1,101
for the standard 40 lb way, 37 per cent; its component arithmetic gives narrow sleepers
at 38 per cent and ballast at 39 per cent of the standard sections, with rail the same
per ton. A 16 lb way is £384, a 40 lb way £440, a 60 lb way £535. The previous flat
£1,600 for every narrow-gauge row was a type average and is gone.

### Road

Complete construction less the forge, using the rates in
[cost-balancing/research-pricing-report-58](../cost-balancing/research-pricing-report-58.md):
unsurfaced £20.99 (whole construction £100 less forge), MacAdam £754.0, granite setts
£5,921.0, tarmac £1,072 (surface only, no forge subtraction), tarmac city £1,875
(surface only), modern asphalt and SMA £15,765, concrete £23,687, city road £26,327,
motorway £26,377 (pavement only, no forge subtraction).

### Air

Rebuilt on the measured build-ups. Grass £353.7 (runway) and £155.9 (taxiway); tarmac
and asphalt runway £19,453.4, taxiway £9,702.1; concrete runway £38,270.3, taxiway
£19,319.0. The concrete runway falls from £98,004 to £38,270 because the previous value
deflated a 2024 Valuation Office rate with the 2010 index; the Gatwick 1960 measured
build-up is the anchor for the 1962 object.

### Tram

Unchanged. The stored value is already the complete street track less the 1911 forge.

### Maglev

Unchanged. The stored value is the Munich guideway line, which excludes earthworks; the
new forge carries the earthworks.

### Water and power

Unchanged. The canal values are the measured whole-channel construction; the power line
is the measured 1959 275 kV rate.

## Maintenance

Rebased on a measured rate per driver-year; no value is a share of capital. A class with
one measurement or a band takes a class central value, and each object then takes a
small analytic adjustment for a named qualitative trait, staying inside the measured
band. See [maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md).

| Class | Driver rate and source | Result |
|---|---|---|
| Rail pre-1830 | Surrey Iron Railway 1820s £8.6/km-year | £8.6-9.6 |
| Rail 1820-1948 | North Eastern Railway 1878, £29-60/km-year, midpoint £44.5 | £42.2-48.0 |
| Rail 1968-1992 | ORR 2015-16 routine, £334/km-year | £314-344 |
| Narrow gauge | 0.60 x the standard classic rate, from Festiniog £74.3 against Cambrian £125.7 combined in 1901 | £25.4-29.4 |
| Road unsurfaced | measured band £2-4/km-year | £2.6-3.4 |
| Road MacAdam | £5-15 | £10.0 |
| Road tarred | £45-65 | £55.0 |
| Road urban Victorian | £60-150 | £89-126 |
| Road asphalt | £30-90 | £51-72 |
| Road motorway | 1982 age ladder £125-310 | £196-218 |
| Road concrete | no measured band; the previous value retained as `ESTIMATE` | £59.0 |
| Air | measured £/m2-year: asphalt 0.0034, concrete 0.0020, grass 0.0040; overlay excluded | £46-153 |
| Tram | Glasgow 1903-04 outturn £64/track-km-year, renewals excluded, band 10-64 | £44.8-55.6 |
| Canal | 1938 £62/km-year, £33.9 at 1900 | £25.4-42.4 |
| Maglev | published 0.15 per cent of the guideway structure | £192 and £237 |

## What was wrong before

1. **The forge was the wrong quantity.** The 2026-12-07 handoff took the
   renewal-versus-creation residual as the forge. That residual includes the difference
   between new and renewed materials and ballast, not only the formation. The
   measured formation line items are the right anchor: the Liverpool & Manchester
   component account, the Telford road account, the Gatwick airfield build-up and the
   Munich earthworks line.
2. **The LTSR lead case does not support the weight placed on it.** The 1876-81
   permanent-way renewal of £22,524 against a 79-route-mile system is £89 per track km
   if the system was double track, about 13 per cent of the measured relay cost of the
   same date. It is a capitalised fragment of a relay that was otherwise charged to
   revenue, not a full renewal, and it cannot yield a formation.
3. **The compositions were mixed.** Some way values were the way alone, some were the
   whole construction including the formation, and the forge was charged on all of them.
   The tram, maglev, motorway and tarmac values were already the way alone.
4. **Maintenance was a share of capital.** 148 rows across the pakset; the rule, the
   evidence and the detector are in
   [maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md).

## Applied

`dat_pass.py --write` changed **134 fields in 50 files**. `simuconf.tab` changed eight
settings: seven forge values and the track parallel percentage. The target file is
`New/ai/cost-balancing/way-cost-targets-2026-12-07.csv`.

## Gates

- `validate_evidence.py` on the target file: 134 rows, 0 errors, 0 warnings.
- `validate_field_semantics.py`: 0 live errors; the only findings are the dormant
  `livery-trains/` gear errors, which the folder's deprecation covers.
- `cost-balancing/audit_way_only_cost.py`: 107 way sections, 19 elevated users, 0
  ground-level users, 0 delinquent.
- `cost-balancing/audit_capital_proportional.py`: the way families now report only the
  rows listed below as residuals.
- Pak build: `makeobj-extended` and `Makeobj-Extended.exe` fail on this machine with a
  missing DLL (`STATUS_DLL_NOT_FOUND`); `Makeobj-Extended-debug-ex-15.exe` compiles the
  ways folder, exit 0, and writes `ways.pak` (57.8 MB). The game then starts in the
  debug build, prints `Pak found: pak128.Britain-Ex/`, and runs for 35 s with no load
  error. The full in-game check — build a classic track, a concrete runway and a
  narrow-gauge track and read the tooltip — remains a human check.

## Residuals

- **Elevated ways** are outside this pass. Their `cost` is a structure calibration and
  their `way_only_cost` is still the legacy amount; the forge is not charged on them.
- **The modern track era mismatch.** The ORR anchor is 2021 and the objects are
  1968-1992. Applying the 2021 real cost to a 1968 object overstates 1968-1990 play by
  up to ten times; applying the 1958 measured level would understate 1995-2050 play by
  the same factor. The engine has one base price per object, so the anchor matches the
  longer part of the object's service life and the early-life overstatement is recorded.
- **Road maintenance** is now on measured bands, but the concrete road has no measured
  band and keeps its previous value as an `ESTIMATE`.
- **Power line maintenance** is 70 raw (£6.66/km-year) against its own evidence of about
  110 raw (£10.5). It is outside this pass and is recorded.
- **The airfield routine rates are American** (AAPTP and the DoD sustainment manual).
  No British measured routine rate was found.

## Open questions

- Is a per-object `forge_cost=` engine field authorised? It would remove the entire
  one-forge-per-waytype compromise, including the air and modern-track residuals.
- Which source would give a British airfield routine-maintenance rate per square metre?
- Which source would give measured routine upkeep for tunnels and electrification, so
  that their current capital shares can be replaced?
