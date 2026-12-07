---
status: superseded
verified: New working tree 2026-12-07; superseded by ways-tunnels-depots-rebalance-2026-12-07.md and
  infrastructure-stations-depot-staff-rebalance-2026-12-07.md
---
# Recurring-cost pass, 2026-12-07

> **Superseded (2026-12-07).** The tunnel, station, depot, pier, tram and maglev values below have
> been superseded by [ways-tunnels-depots-rebalance-2026-12-07](ways-tunnels-depots-rebalance-2026-12-07.md)
> and [infrastructure-stations-depot-staff-rebalance-2026-12-07](infrastructure-stations-depot-staff-rebalance-2026-12-07.md).
> Retained only for the vehicle `upgrade_cost` removal record and the initial engine-reading notes.

**Covers**: the four recurring-cost families and the two derived-price families that the
[spurious-linkage audit](spurious-linkage-audit-2026-12-07.md) listed for repair and that the
previous way pass left open: tunnel upkeep, building and depot upkeep, pier capital and upkeep,
the maintenance of the tram permanent way and the maglev guideway, the upkeep of the railway
gates, and the vehicle `upgrade_cost`. It states the field quantities, the derivation of every
value, the engine readings that decided two of the families, the applied values and the
residuals.

Companions: [maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md) (the
rule and its test), [conversion-chains](../conversion-chains.md) (the money arithmetic),
[evidence-standards](../evidence-standards.md) (the field register and the application gate),
[way-cost-and-maintenance-pass-2026-12-07](way-cost-and-maintenance-pass-2026-12-07.md) (the
same treatment applied to ways), [objects/pier](../objects/pier.md) and
[objects/bridge](../objects/bridge.md) (the shared structure class).

## The rule this pass applies

A recurring cost is a rate on its own physical driver: per route-kilometre-year, per
square-metre-year, per place-year, per vehicle-space-year or per object-year. It is never a
share of the object's own capital, because a share moves whenever the capital moves and the
physical upkeep has not. The test is: *if this object cost 1.5 times as much to build and were
otherwise identical, would its upkeep rise by half?* For routine upkeep the answer is no.

Where the corpus has no measurement of the recurring quantity, the pass uses the **area
bridge**: if a class is homogeneous in capital per unit of the real driver, then
`upkeep = rate x driver` and `capital = class rate x driver`, so the upkeep rate is the class
capital rate multiplied by the class annual repair share. Both are measurements of their own
quantity, the driver is named, and the row is graded `ESTIMATE`. Once written, the value is a
constant per driver-unit-year and cannot move with a capital correction. Where no repair share
and no absolute rate exist, the row is not given a manufactured value.

## Two engine readings that changed the brief

### A vehicle's `upgrade_cost` is the price of the vehicle it is written on

The brief asked for `upgrade_cost` to be "the actual `cost` of the vehicle type that its
`upgrade[…]` entry points to". That is not what the engine charges. The field is read as
`sint64 upgrade_price = obj.get_int64_exact("upgrade_price", cost)` and then overridden by
`upgrade_cost`, so **the default is the vehicle's own `cost`**
(`descriptor/writer/vehicle_writer.cc`). Every path that charges it reads the field of the
**target** vehicle, not of the vehicle being converted:

- `player/simplay.cc`: `upgrade->get_upgrade_price()`, where `upgrade` is the first entry of the
  current vehicle's `upgrade[…]` list.
- `gui/replace_frame.cc`: `veh->get_upgrades(c)->get_upgrade_price()`, after which the old
  vehicle's `calc_sale_value()` is credited separately.
- `gui/components/gui_convoy_assembler.cc`: a vehicle with `available_only_as_upgrade` is bought
  at `get_upgrade_price()`.

So the field means "the price of obtaining this vehicle by conversion or purchase", and that is
its own `cost`. Writing half or 35 per cent of `cost` there, as the pakset did on 3,522 rows,
undercharged every conversion by that amount and gave the field a second, unsupported meaning.
`[CODE simutrans-extended ex-15 working tree, 2026-12-07]`

**Applied**: the 3,522 `upgrade_cost` and 406 `upgrade_price` lines were removed, in 1,672 files.
The engine default then applies, so `cost` is the only owner of the price (hard rule 14) and a
later correction to `cost` cannot leave a stale second price behind. No rebuild price, and no
discount for a vehicle that can only be obtained by upgrading, is evidenced in the corpus, so
none was invented.

### A depot's `cost` field is charged, and its `level` is not a size

The brief's premise that a depot's `cost` is never charged is out of date. `simtool.cc`
`get_depot_price` charges `desc->get_price()` when the descriptor carries a price and falls back
to `cost_depot_<waytype> x level` only when it does not. The pakset gives every depot its
measured class capital in `cost`, so the fallback settings are not used.

`level` is **not** a size. The engine reads it only as the fallback price multiplier, and the
depot's real capacity field, `max_vehicles_under_maintenance`, defaults to 4 and is set on one
depot only (`descriptor/building_desc.h`). The pakset records no road count, bay count or floor
area, so no per-space rate is derivable, and deriving one from `level` would present a price
scalar as a measured size. `[CODE simutrans-extended ex-15 working tree, 2026-12-07]`

**Applied**: each depot takes a per-object-year rate for its measured class, chosen by waytype
and traction type (the maintenance regime), never by `level`. The class is one measured depot
of a stated typical size.

## The field quantities

| Field | Quantity |
|---|---|
| Tunnel `maintenance` | Routine lining upkeep per route-kilometre-year: inspection, re-pointing, drainage, ventilation, lighting and portal work. Excludes renewal and excludes the permanent way, which is a separate way object laid inside the tunnel |
| Tunnel `subsea_maintenance` | The additional routine upkeep of a tunnel section under water: continuous pumping and watertightness. Charged in addition to `maintenance` on a tile on water |
| Building `maintenance` | Routine fabric and fixed-services upkeep per object-month: cleaning, repair, repainting, servicing, drainage and adjustment. Excludes renewal, and excludes the building's own staff wages, which the engine charges through `staff[N]` |
| Depot `maintenance` | As a building, including the fixed plant: turntables, inspection pits, cranes, heating and washing plant |
| Pier `cost` | The construction price of one pier tile, which is one tile of elevated structure carrying 125 m of the way laid on it |
| Pier `maintenance` | Routine structure upkeep per metre-year, as a bridge of the same material |
| Way `maintenance` (tram, maglev, gates) | Routine upkeep per track-km-year or per object-year |

## 1. Tunnels: 21 maintenance rows and 1 subsea row

The previous value was 1.0 per cent of the tunnel's capital. That made the Channel Tunnel's
upkeep GBP 9,618 a kilometre-year against a stone tunnel's GBP 595, a ratio of 16.2 produced
entirely by the capital, since the two structures need comparable inspection and drainage.

The new basis is a multiple of the **applied plain-line rate of the same waytype and era band**,
which is a measured absolute rate. The multiple is bounded 1.5-2.5, and the factor inside that
band is the lining, from the 1947 Institution of Civil Engineers paper "Tunnel Maintenance"
(research report 19 section 5.3): brick spalls and is the most expensive lining to repair; stone
fails at the joints but its face survives; cast iron is satisfactory for electrified lines;
concrete has no British record.

**Cross-check.** Network Rail's 2023-24 tunnels line is GBP 22m over 327 km, which is GBP 67.28 a
metre-year. At the 2023 infrastructure index of 8,670 that is GBP 776 a kilometre-year at 1900
prices, against the applied modern plain-line rate of GBP 334: **2.32 times plain line**, and
that aggregate *includes* renewals. A structure-only band of 1.5-2.5 times plain line is
therefore consistent with the only measured tunnel figure.

| Object | Plain line, GBP/km-year | Factor | Upkeep, GBP/km-year | Raw |
|---|---:|---:|---:|---:|
| RailTunnelStone | 44.51 | 1.75 stone | 77.89 | 819 |
| RailTunnelBrick | 44.51 | 2.25 brick | 100.15 | 1,053 |
| severn-tunnel | 44.51 | 2.50 wet brick | 111.27 | 1,170 |
| RailTunnelConcrete | 44.51 | 2.00 concrete | 89.02 | 936 |
| LightRailTunnelConcrete | 334.04 | 2.00 concrete | 668.08 | 7,024 |
| SubSurfaceRailTunnelBrick | 44.51 | 2.25 brick | 100.15 | 1,053 |
| SubSurfaceRailTunnelConcrete | 44.51 | 2.00 concrete | 89.02 | 936 |
| Channel_Tunnel | 334.04 | 2.00 concrete | 668.08 | 7,024 |
| RailTunnelHighSpeed | 334.04 | 2.00 concrete | 668.08 | 7,024 |
| NarrowTunnelBrick | 27.40 | 2.25 brick | 61.65 | 648 |
| NarrowTunnelStone | 27.40 | 1.75 stone | 47.95 | 504 |
| CanalTunnel | 33.86 | 2.25 brick | 76.19 | 801 |
| CanalTunnelNarrow | 33.86 | 2.25 brick | 76.19 | 801 |
| RoadTunnelStone | 9.99 macadam | 1.75 stone | 17.48 | 184 |
| RoadTunnelBrick | 72.00 urban road | 2.25 brick | 162.00 | 1,703 |
| RoadTunnelConcrete | 68.96 asphalt | 2.00 concrete | 137.92 | 1,450 |
| MaglevTunnelConcrete | 192.04 | 2.00 concrete | 384.08 | 4,038 |
| MaglevTunnelEco | 192.04 | 2.00 concrete | 384.08 | 4,038 |
| LT_Tunnel | 44.51 | 1.75 cast iron | 77.89 | 819 |
| LT_Tunnel_Fast | 44.51 | 1.75 cast iron | 77.89 | 819 |
| PowerTunnel | 6.66 | 2.00 concrete | 13.32 | 140 |

`RoadTunnelBrick` carries the engine's only subsea section. Its `subsea_maintenance` is the
difference between the wet-tunnel factor 2.5 and the dry brick factor 2.25, which is 0.25 times
the urban-road plain-line rate of GBP 72.00: GBP 18.00 a kilometre-year, raw 189. The Severn
Tunnel's Great Spring is the qualitative case — "many thousand pounds a year on pumping"
(Grierson, ICE 1932) — and no published figure exists, so the extra is graded `DERIVED` with
confidence low.

The Channel Tunnel's upkeep falls from GBP 9,618 to GBP 668 a kilometre-year and the stone
tunnel's from GBP 595 to GBP 78. Their ratio falls from 16.2 to 8.6, and that remainder is now
explained by era (modern against classic plain line) and lining, not by capital.

## 2. Buildings: 93 maintenance rows

The previous values were 1.15, 1.5, 2.0, 5.0 and 6.0 per cent of the object's own capital:
level coincidences, not measurements. Each row is now a constant rate on the quantity the
object's capital was derived from, so the two share one driver:

| Object group | Driver | Rows |
|---|---|---:|
| Passenger station and terminal buildings | passenger place-year | 20 |
| Goods, mail and service buildings | square-metre-year | 7 |
| Platform and station stop tiles | metre of platform face (28.8 m a tile) | 40 |
| Quays | metre of quay wall (125 m a tile) | 3 |
| Shelters, small roadside stops and lorry parks | object-year | 23 |

The class capital per driver is the measured ladder in
[research-pricing-report-59](research-pricing-report-59.md) section 5 and
[infrastructure-cost-evidence](../infrastructure-cost-evidence.md) section 6: GBP 4.20-20.11 a
passenger place by station class, GBP 2-4 a metre of timber, 4-8 brick-faced and 5-10 concrete
platform face plus GBP 9-30 a metre for a single-sided canopy and GBP 25-60 for an overall roof,
GBP 0.50-5.00 a square metre for goods and service buildings, and GBP 100-131 a metre for a
masonry quay wall. The annual repair share is the measured brick band 0.8-1.5 per cent
(midpoint 1.15), the estimated concrete band 1.5-2.5 (2.0) and the estimated timber band 4-8
(6.0).

Two consequences follow and are intended:

- A **concrete or steel** building now takes 2.0 per cent of its class capital, not 1.15. The
  pakset already used 2.0 per cent on the concrete platform and the small concrete station
  building, so the 1.15 per cent on the concrete station and terminal buildings was an
  inconsistency within one material class. Those values rise by about 1.7 times.
- A **timber** building takes 6.0 per cent. The old goods warehouse falls from 5.0 to 6.0 per
  cent of its class capital because report 59 treated it as timber; the old post office falls
  from 1.5 to 1.15 per cent because it is brick.

The largest reduction is the bulk goods bunker (raw 631 to 484). The old goods warehouse rises
from raw 2,628 to 3,154, because report 59 treated it as timber and the timber share is 6.0 per
cent rather than the 5.0 per cent used before. The largest rise is the control tower (79,564 to
138,379), because a concrete tower takes the concrete share.

## 3. Depots: 27 maintenance rows

See "Two engine readings" above: the `cost` field is charged, `level` is not a size, and the
pakset records no depot size. Each depot therefore takes a per-object-year rate for its measured
class:

| Class | Typical size | Class capital, GBP1900 | Repair share | Rate, GBP a depot-year | Raw |
|---|---|---:|---:|---:|---:|
| Rail steam | 4 roads (Barrow Hill 1870) | 3,011.90 | 1.75% | 52.71 | 554 |
| Rail diesel and electric | 6 roads (Monument Road 1955) | 3,292.50 | 1.75% | 57.62 | 606 |
| Road | 30 buses (Coventry 1954) | 4,387.60 | 1.75% | 76.78 | 807 |
| Road steam | 4 roads (wagon shed) | 3,011.90 | 1.75% | 52.71 | 554 |
| Tram | 20 cars (Hyde Road 1915) | 8,258.10 | 1.75% | 144.52 | 1,519 |
| Stable | 10 horses (1889-95) | 2,325.60 | 1.15% | 26.74 | 281 |
| Slip | 1 slip (patent slip 1832) | 1,304.00 | 1.15% | 15.00 | 159 |
| Hangar | 1 stand (report 9 ladder) | 13,889 at 1909, 26,676 at 1949 | 1.50% | 208.33, 400.14 | 2,190, 4,207 |

The 1.75 per cent is the upper half of research report 16's measured 1.0-2.0 per cent band,
which that report assigns to a running shed or garage with turntables, inspection pits, cranes,
heating and washing plant; 1.15 per cent is the lower half, for a simple stabling shed or an open
slipway. The values rise by 1.17 times on the running sheds, garages and tram depots and fall by
0.77 times on the stables and slips; the hangars are unchanged.

The four horse stables and the coach stable are now one class at GBP 26.74 a depot-year. The old
values differed by up to 4.6 times because each took its own stored capital, which was the
family constant of a quite different depot (a one-horse stable was priced as a 30-bus garage).

### This family is a single-point capital share, and is the weakest in the pass

The depot value is **one measured depot's capital multiplied by a borrowed building-repair
benchmark**. It is not a scaling law and it does not satisfy the rule that licenses a capital
share:

- There is **one observation for the class**, not the two or more in which capital changed and
  upkeep changed in proportion that the rule requires before capital may be a driver
  ([maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md) rule 3).
- The driver the evidence would need — roads, repair bays or floor area — **is not recorded in the
  pakset**, so the area bridge cannot be applied either: the bridge needs a per-unit driver, and a
  depot has none recorded.
- The repair share is a benchmark band from research report 16, drawn from Seeley, Building
  Maintenance Information and Constructing Excellence, plus the Midland Railway's own account. None
  of those measures a depot.

The value is kept, and every row says so in its basis, because the alternative is worse. The field
must carry a number, and the engine default for a depot without one is
`maintenance_building x level`, which derives a recurring cost from `level` — a price scalar with
no physical meaning. A single measured depot times a documented benchmark is a better-anchored
number than a price scalar times a 1990s Standard constant.

What the value does have is the property the 2026 failure lacked: it is a **constant per
depot-year** and does not move when the depot's capital is corrected. It is graded `ESTIMATE`
throughout. A measured per-road-year, per-bay-year or per-square-metre-year depot upkeep would
replace it, and none exists in the corpus.

## 4. Piers: 111 cost rows and 111 maintenance rows

This is the family the user directed to treat as one class with bridges. A pier tile carries a
deck and connects to its neighbours (`grund_t::pierdeck`), so it is a complete span of viaduct
carrying 125 m of the way laid on it, not an isolated column. A pier and a bridge of one
material are the same structure built with different tools; the pakset separates them because
the engine needs a deck object on an elevated route and a span object across an obstruction.
The two now share one class per material and carry identical values. The rule and the class
table are in [objects/pier](../objects/pier.md).

| Material | Capital, GBP/m | Upkeep, GBP/m-year | Pier rows |
|---|---:|---:|---:|
| Brick | 107.50 | 0.0500 | 52 |
| Iron | 164.00 | 0.2400 | 12 |
| Steel | 280.00 | 0.3000 | 3 |
| Concrete | 410.27 | 0.0500 | 29 |
| Timber | 48.00 | 0.5300 | 15 |

Four consequences, all recorded on the rows:

- The brick, concrete and timber pier **costs rise 5.3 times**. The old value was 19 per cent of
  the bridge cost, a substructure share that assumed the deck was charged somewhere else. It is
  not: the way on top carries the permanent way only. A pier tile is the whole structure, so it
  takes the whole structure rate, and elevated construction now costs what bridging costs.
- The **maintenance is not zero**. It is Cudworth's measured structure upkeep for the material,
  which is a rate per metre-year and is not a percentage of the capital.
- The **iron and steel piers rise** to the iron and steel bridge capital (raw 7,862,512 to
  41,381,642 for the light iron piers, and 13,423,801 to 70,651,584 for the heavy steel ones),
  because those classes take the priced bridge rate rather than the 19 per cent share.
- The legacy `ironPier` object, whose `cost` was raw 7,916 (GBP 0.03 a metre, three orders of
  magnitude below any measured structure), now takes the iron class.

## 5. Tram permanent way, maglev guideway and railway gates: 13 rows

**Tram permanent way, 7 rows.** The measured band is GBP 10-64 a track-km-year (Bradford GBP
10-23, Huddersfield GBP 31, Glasgow GBP 64) and the band's driver is service intensity, which
the pakset does not record. The previous per-rail-weight ladder reproduced the capital slope and
could not be distinguished from a capital share, so the seven rows now take one class value, the
urban midpoint GBP 47.50, raw 499. The loss of differentiation by rail weight is recorded.

**Maglev guideway, 4 rows.** The published figures are percentages of the guideway structure
(Transrapid 0.08, CIGGT Los Angeles-Las Vegas 0.12, Volpe 1992 0.215, Morgantown PRT measured
0.008-0.031). The guideway is a homogeneous structure class and the published rate is per
kilometre of guideway, so the per-km figure is the driver: 0.15 per cent of GBP 128,000 at grade
is GBP 192.00 a track-km-year (raw 2,019) and of GBP 158,000 elevated is GBP 237.00 (raw 2,492).
The values are unchanged and are now stated as constants per track-km-year; they do not move
when a guideway capital value is corrected.

**Railway gates, 2 rows.** The field is routine upkeep of one lineside gate per object-year:
inspection, oiling, hinge and locking adjustment. The measured component is the 1884 lever and
locking maintenance of GBP 1.30-1.50 a year, midpoint GBP 1.40, which is raw 118. The value falls
from raw 278 (GBP 3.31). The gate leaf's own painting and repair is not measured in the corpus
and is recorded as unavailable.

## What was applied

| Target file | Rows |
|---|---:|
| `tunnel-maintenance-targets-2026-12-07.csv` | 22 |
| `building-maintenance-targets-2026-12-07.csv` | 93 |
| `depot-maintenance-targets-2026-12-07.csv` | 27 |
| `pier-cost-and-maintenance-targets-2026-12-07.csv` | 222 |
| `small-family-targets-2026-12-07.csv` | 13 |
| `depot-capacity-targets-2026-12-07.csv` | 27 |
| **Total field writes** | **404** |

Plus the removal of 3,928 `upgrade_cost` / `upgrade_price` lines in 1,672 vehicle files
(`remove_upgrade_cost_2026-12-07.py`).

Generators, all in `New/ai/cost-balancing/`: `build_tunnel_targets_2026-12-07.py`,
`build_building_targets_2026-12-07.py`, `build_depot_targets_2026-12-07.py`,
`build_pier_targets_2026-12-07.py`, `build_small_family_targets_2026-12-07.py`,
`remove_upgrade_cost_2026-12-07.py`. Shared reader: `dat_helpers.py`.

## The detector now requires a classification

`audit_capital_proportional.py` flags a recurring value that is a round percentage of the
object's own capital. A constant rate on a physical driver coincides with a round percentage
whenever the capital is the same class-ladder value, and the detector cannot tell the two apart
from the numbers. It therefore now reads a reviewed register,
`capital-share-explanations-2026-12-07.csv`, built by
`build_capital_share_register_2026-12-07.py`, and reports every match as either explained or
unexplained. It exits 1 only while an unexplained match remains.

The register is a projection of the evidence, not a second opinion about it:

- A row written by one of the five target files is `driver-rate`, and its detail carries the
  driver and the target file.
- The signals and lineside boards, and the way families rebased by the way pass, are
  `measured-absolute`: the applied value is an absolute measured rate and the percentage is
  arithmetic.
- The electrification way objects are `out-of-scope-per-km`: a per-track-km component sum with no
  measured series, recorded as `UNAVAILABLE` in the audit and outside every pass.

Anything the three sources do not cover is left out of the register, so the detector reports it
as unexplained. The register may not be used to silence a row nobody has looked at.

## Gates

| Gate | Result |
|---|---|
| `validate_evidence.py --require-differentiation` on the five target files | 0 errors; 1 warning, `subsea_maintenance` not yet in the field register |
| `dat_pass.py --require-evidence --write` on the five target files | applied, 0 problems |
| `validate_field_semantics.py` | 0 live errors; 31 dormant errors, all in the deprecated `livery-trains/` folder, which is not in the Makefile |
| `audit_capital_proportional.py` | 94 matches, 94 explained (40 driver-rate, 51 measured-absolute, 3 out-of-scope-per-km), 0 unexplained, exit 0 |
| Build | `make MAKEOBJ=./Makeobj-Extended-debug-ex-15.exe DESTDIR=../../simutrans-extended-sources/simutrans -j8` exits 0 |
| Pak load | `Simutrans-Extended-debug.exe` started from the build's `simutrans/` folder; stdout reads `Parsed simuconf.tab for directory layout; multiuser = 1` then `Pak found: pak128.Britain-Ex/`, stderr is empty, and the process was still running after 45 s. The in-game tooltip check — build one object of each family and read the maintenance figure — remains a human check |

## Residuals

1. **The concrete repair share is an estimate and may be too high.** The concrete band 1.5-2.5
   per cent is estimated from qualitative evidence, and the measured pavement evidence points the
   other way: concrete costs more to build and needs less absolute upkeep per square metre than
   asphalt. The pass applies the recorded band, so concrete buildings and platforms carry a higher
   absolute upkeep than brick. What would settle it is a measured per-square-metre repair series
   for a concrete building.
2. **The timber upkeep is a deck renewal.** Cudworth's GBP 0.52-0.55 a metre-year is the cost of
   renewing a timber deck. A bridge and a pier object have no wear cycle that charges it
   separately, so it is carried as the recurring charge. This is a recorded engine gap, not a
   claim that it is routine upkeep.
3. **The pier and bridge values are now identical, and must move together.** The pier target
   generator reads the bridge class values so the two cannot drift. A future change to either
   must change both.
4. **A gate's leaf upkeep is unmeasured.** The applied value is the measured 1884 lever and
   locking component only.
5. **The electrification way objects are unverified.** They are per-track-km component sums with
   no measured series behind them and are outside this pass.
6. **Station stop tiles share one capital.** The goods sidings, loading bays, truck stops, harbour
   tiles and timing point all carry the brick-faced platform capital, so their maintenance takes
   the platform class rate. The capital is a separate defect, out of scope here.
7. **The bus terminals' capital per place is twice the measured ladder**, so their maintenance
   under the per-place rate is half what a share of their own capital would give. The capital is
   the residual.
8. **The control towers share one capital**, a modern one, so the 1909 deco tower carries a modern
   tower's class.
9. **The modern track era mismatch** recorded in the way pass applies to the tunnel rows as well:
   a 1954-1968 rail tunnel takes the classic plain-line rate because no applied rate covers that
   gap.
10. **`BasicApron` and `JetwayApron`** have `cost` 0 and `maintenance` 0, so they are free to
    build and to keep. Their capital is the defect; they are outside this pass.

## Open questions

- Which measured concrete-building repair series would replace the estimated 1.5-2.5 per cent
  band?
- Should a bridge or pier object acquire a wear cycle, so that a timber deck renewal is charged
  as renewal rather than as routine upkeep?
- Should the depot carry a size field, so that a 4-road and a 12-road shed differ? The engine has
  `max_vehicles_under_maintenance`, which is a maintenance-slot count, not a road count.
- Which measured series would give the tram permanent way a traffic driver, so that rail weight
  need not stand in for it?
