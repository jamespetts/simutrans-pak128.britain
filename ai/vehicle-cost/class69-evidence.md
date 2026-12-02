---
status: draft
verified: New working tree, 2026-12-02 (applied objects New/trains/br-cl56.dat,
  br-cl66.dat, gwr-aberdare.dat, gwr-aberdare-superheated.dat, New/config/prices.tab, and the
  treatments in [cost-balancing/handoff](../cost-balancing/handoff.md)); external sources fetched
  and read 2026-12-02
---
# BR-Class69, the GB Railfreight Class 69 rebuild of the Class 56: balancing evidence

**Covers**: the evidence, derivations and intended values for one new pakset object, `BR-Class69`
(object file `New/trains/br-cl69.dat`), obtainable only as an upgrade of the existing object
`BR-Class56` (`New/trains/br-cl56.dat`), which gains the upgrade link. The target rows are
[cost-balancing/class69-targets](../cost-balancing/class69-targets.csv). The evidence rules are
[evidence-standards](../evidence-standards.md); claim tags are [claim-tags](../claim-tags.md); the
method follows the sibling report [class93-class99-evidence](class93-class99-evidence.md).

Terms with a special meaning, defined at first use. **Upgrade-only object**: an object the player
cannot buy, only obtain by upgrading an existing vehicle; the pakset mechanism is
`available_only_as_upgrade=1` on the target plus `upgrade[i]` on the source
(`New/trains/gwr-aberdare-superheated.dat` is the applied example). **1900 money** and **raw**: a
`.dat` cost value is expressed in 1900 pounds ("raw" units); the engine re-inflates it at charge
time on a per-field price series (`cost` on `vehicle purchase`; `upgrade_price`, `fixed_cost` and
`runningcost` on `general` — [vehicle-cost-model](../vehicle-cost-model.md)). **Ladder**, **rung**,
**track**: the dated rail-locomotive maintenance ladder (215 / 306 / 800 / 2,100 / 1,045 / 520 GBP
an engine-year in 1900 money at 1900 / 1950 / 1961 / 1977 / 1995 / 2020, log-linear between and
flat outside) with its modern diesel/freight and electric tracks
([cost-balancing/handoff](../cost-balancing/handoff.md), "Current treatments"). **Provision**: the
share of that annual level set aside for heavy works events (39 per cent for diesel and electric
locomotives); the **routine head** is the level less the provision, split 60 fixed / 40 per-km for
diesel and electric ([maintenance-decomposition](maintenance-decomposition.md), "Rail
locomotives"). **Class-override heavy event**: the mapping of a class's own heavy works interval
onto `max_distance_between_overhauls` and `max_months_between_overhauls`
([wear-report-rail-locomotives](../cost-balancing/wear-report-rail-locomotives.md) section 4).
**Within-cycle pair**: the availability reading at the two ends of an overhaul cycle, written
`starting_availability` / `minimum_availability`. **Anchor**: the life stage a value represents
(`new`, `mid-life`, `end-of-life`, `fleet-average`) per
[evidence-standards](../evidence-standards.md) ("Interpolation, extrapolation and inheritance").
**Class**: a group of like vehicles within a waytype and traction type sharing the maintenance
regime, duty, era and technology that determine the field quantity. **BSFC token**: a
brake-specific fuel-consumption rate from [fuel/rail-derivation](../fuel/rail-derivation.md).
**Game km**: historical kilometres divided by 76.0917, the time-model compression factor
([time-model](../time-model.md)). Grades are the claim-tag grades: `MEASURED`, `STATED`,
`DERIVED`, `ESTIMATE`; `UNAVAILABLE` marks a figure no source read provides.

## Identity and programme

**What it is.** The Class 69 is GB Railfreight's (GBRf) repower of surplus British Rail Class 56
heavy-freight locomotives: the Ruston-Paxman RK3 engine and Brush control gear are removed and an
EMD 12N-710G3B-T2 engine with Class 66-type electronic controls is fitted. GBRf announced the
contract with Progress Rail on 2 April 2019, following its June 2018 purchase of 16 Class 56s from
UK Rail Leasing (UKRL).
`[LITERATURE:https://www.gbrailfreight.com/gb-railfreight-signs-contract-with-progress-rail-for-class-56-and-69-repowers/]`
(GBRf press release, 2 April 2019) `[LITERATURE:https://www.railjournal.com/locomotives/progress-rail-to-repower-class-56-locomotives-for-gb-railfreight/`
(International Rail Journal, 3 April 2019). Eighteen Class 56s were obtained in total: 16 for
rebuilding plus 56106 (incomplete, for spares) and 56128 (from metal recycler CF Booth); the
contract was for ten locomotives with an option for six, and the option was exercised, so 16 were
rebuilt between 2020 and 2025.
`[LITERATURE:https://www.railengineer.co.uk/566669-or-56-plus-66-equals-69/]` (Rail Engineer, 26
August 2021) `[LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_69]` (read 2026-12-02;
donor list sourced to RAIL 964, 24 August 2022) `[LITERATURE:https://www.railmagazine.com/news/gb-railfreight-class-69-programme-nears-its-end]`
(RAIL, 31 July 2025: "The four-year programme"; the 16th and final locomotive, 69015, test-ran 14
July 2025).

**Who does the work and where.** Progress Rail (Electro-Motive Diesel, EMD) at Longport,
Stoke-on-Trent, performs the conversion; bodyshells are shot-blasted and prepared by Marcroft
Engineering (Stoke-on-Trent); bogies are overhauled by Pullman Rail at Cardiff Canton; painting is
by Arlington Fleet Services at Eastleigh Works; certification was by TÜV Rheinland, with ORR
accepting the work as a **repower** rather than a new build (the gauge, braking characteristics and
dynamics are retained). GBRf holds a ten-year maintenance contract with Progress Rail/EMDL covering
its Class 66 fleet, which "prepares the ground" for the Class 69s.
`[LITERATURE:https://www.railmagazine.com/news/fleet/exclusive-the-gb-railfreight-class-69-project-explained]`
(RAIL 919, 30 December 2020) `[LITERATURE:https://www.railengineer.co.uk/566669-or-56-plus-66-equals-69/`
`[LITERATURE:https://www.progressrail.com/en/company/news/press-releases/2021-gbrf-extends-contract-with-emdl]`
(Progress Rail, 26 March 2021).

**Numbers rebuilt (donor to new identity).** 69001←56031, 69002←56311, 69003←56018, 69004←56069,
69005←56007, 69006←56128, 69007←56037, 69008←56038, 69009←56060, 69010←56065, 69011←56032,
69012←56077, 69013←56312, 69014←56104, 69015←56009, 69016←56097 (69001-69016 authorised as one
batch by ORR on 26 May 2021).
`[LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_69]` `[LITERATURE:https://www.orr.gov.uk/sites/default/files/2021-05/2021-05-26-class-69-locomotive-authorisation-letter-for-new-rolling-stock-subsystems.pdf]`
(ORR letter IN No: UK/51/2021/0039, 26 May 2021).

**First outshop and first traffic.** 69001 (ex-56031) was the first locomotive completed; it ran
load-bank tests at Longport, was towed to the Severn Valley Railway on 15 February 2021 for
type-testing (traction package, slow-speed equipment, automatic sanding, standing starts on
gradients with an 833-tonne test train) through 12 March 2021, then returned to Longport for
rectification and moved to Eastleigh for painting. 69002 was unveiled at Eastleigh on 4 May 2021,
the first out of the paint shop. ORR authorisation followed on 26 May 2021.
`[LITERATURE:https://www.svrlive.com/blmar21]` (SVR *Branch Lines*, March 2021)
`[LITERATURE:https://www.railadvent.co.uk/2021/05/class-69-locomotive-unveiled-in-br-large-logo-another-special-livery-is-coming.html]`
(RailAdvent, 6 May 2021) `[LITERATURE:https://www.modernrailways.com/article/large-logo-69]`
(Modern Railways, 20 May 2021). The first revenue working is pinned in the intro-dates section
below (16 December 2021). In February 2023 GBRf temporarily withdrew the fleet for eight weeks
after driver-reported faults (water egress and louder-than-usual engine noise); it returned in
April 2023.
`[LITERATURE:https://www.railmagazine.com/news/network/2023/02/02/technical-issues-cause-gbrf-to-withdraw-class-69s]`
(RAIL, 2 February 2023).

**Intended duty.** General-purpose freight from one operating area (Tonbridge, West Yard) for crew
and maintenance concentration, not a dedicated flow: the regular work in 2021-2025 was the weekday
Mountfield-Southampton Docks gypsum turn (4Y19/6Y83), the 0815 Middleton Towers-Monk Bretton sand
train, Network Rail work (RHTT ice-clearing trains, weed-killing), and occasional charters. GBRf
anticipated fitting some with Dellner couplers for rail-services work on speed and weight grounds.
`[LITERATURE:https://www.railmagazine.com/news/fleet/exclusive-the-gb-railfreight-class-69-project-explained]`
`[LITERATURE:https://www.modernrailways.com/article/69s-being-prepared-service-entry]` (Modern
Railways, 18 October 2021) `[LITERATURE:https://www.videoscene.co.uk/big-freight-27]` (Train Crazy
*Big Freight 27*, released November 2022) `[LITERATURE:https://www.railmagazine.com/news/fleet/2025/04/17/converted-gbrf-69s-all-in-traffic-by-end-of-summer]`
(RAIL, 28 April 2025).

## Verified technical specification

Single traction mode (diesel), so one ordinary scalar line per field. Derivation formula (from
[fuel/rail](../fuel/rail.md), the pakset's rail fuel method):
`fuel_per_km [mL/km] = P[kW] x BSFC[g/kWh] / 835[g/L] / v[km/h] x 1000 x 0.85`, where `P` is the
rated shaft power and `v` the object's `calibration_speed` (its top speed; `cut_off_speed` 0 per
the design rule in [fuel-consumption](../fuel-consumption.md)). `range = usable fuel capacity /
fuel_per_km` in the fuel's own unit (litres x 1,000 = millilitres).

| Mode | power kW | tractive_effort kN | gear | speed km/h | calibration_speed | cut_off_speed | fuel_per_km | range km |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| diesel | 2,385 | 342 `ESTIMATE` (band 275-409) | 50 | 130 | 130 | 0 | 3,829 mL/km | 1,358 |

Inputs and sources. Engine EMD 12N-710G3B-T2, 12-cylinder two-stroke, "just under 2,400 kW
(3,200 HP) at 900rpm", EU Stage IIIA; identical to the power units of later Class 66s (66752-66779).
`[LITERATURE:https://www.railengineer.co.uk/566669-or-56-plus-66-equals-69/` (Rail Engineer, 26
August 2021) `[LITERATURE:https://www.railmagazine.com/news/fleet/exclusive-the-gb-railfreight-class-69-project-explained]`
(GBRf modification list: "New EMD 12N-710G3B-T2 Engine stage 3A emissions 3200HP"). The applied
power is **2,385 kW**, the rating of the identical engine on `New/trains/br-cl66.dat`
(`power=2385`), so 3,200 hp (2,386 kW) and "just under 2,400 kW" agree within rounding and the two
EMD objects carry one rating `[CODE New working tree, 2026-12-02]`. Maximum speed **80 mph (130
km/h)**: ORR authorisation "Maximum Service Speed 80mph (130km/h)"
`[LITERATURE:https://www.orr.gov.uk/sites/default/files/2021-05/2021-05-26-class-69-locomotive-authorisation-letter-for-new-rolling-stock-subsystems.pdf]`,
corroborated by GBRf's fleet page (80 mph)
`[LITERATURE:https://www.gbrailfreight.com/locomotives/]` (read 2026-12-02). Fuel capacity **5,200
litres** (GBRf modification list: "Fuel capacity 5,200 litres", RAIL 919; also Wikipedia's infobox
citing that article).

Tractive effort is `UNAVAILABLE` as a published figure. GBRf's engineering strategy director Bob
Tiller states the retained, overhauled Class 56 motors "are capable of delivering more performance
than the original engine", that he "expects a maximum tractive effort somewhere between that of the
Class 56 and Class 66", and that "the peak tractive effort is not quite as good as a Class 66 but,
under test, there was significant improvement beyond expectations".
`[LITERATURE:https://www.railengineer.co.uk/566669-or-56-plus-66-equals-69/]` The pakset anchors
are 275 kN (`New/trains/br-cl56.dat` `tractive_effort=275`) and 409 kN
(`New/trains/br-cl66.dat` `tractive_effort=409`); the applied 342 kN is the midpoint of that
stated band, `ESTIMATE`, and is a physical-spec figure outside the target CSV.

Derivation arithmetic (shown end to end):

- `fuel_per_km = 2,385 x 205 / 835 / 130 x 1000 x 0.85`:
  2,385 x 205 = 488,925 g/h; / 835 = 585.5389 L/h; / 130 = 4.504146 L/km; x 1,000 = 4,504.1 mL/km
  at full output; x 0.85 (diesel service-duty correction) = 3,828.5 -> **3,829 mL/km**. BSFC token
  `D205` (205 g/kWh, `ESTIMATE`): the Class 69's engine is literally the Class 66's EMD 710 unit
  ("engines identical to those installed on Class 66s", RAIL 2 February 2023), so the per-class
  token the pakset applies to the Class 66 (`New/ai/fuel/rail-derivation.md`, model M167) applies
  unchanged. The token band is uncertain by about 5 per cent.
- `range = 5,200,000 mL / 3,829 mL/km = 1,358.1` -> **1,358 game km** (usable tank 5,200 l).
- gear 50: the diesel-electric factor every pakset diesel carries (`New/trains/br-cl56.dat`
  `gear=50`, `New/trains/br-cl66.dat` likewise).

**What changes against the pakset `BR-Class56` values** (`New/trains/br-cl56.dat`, read
2026-12-02): power 2,420 -> 2,385 kW (Ruston 16RK3CT replaced by the EMD 12N-710G3B-T2);
`fuel_per_km` 4,074 -> 3,829 mL/km (a new engine on the same 0.85-corrected formula at the same
130 km/h calibration speed); `range` 1,283 -> 1,358 km (tank 5,227 implied -> 5,200 l published);
`tractive_effort` 275 -> 342 kN `ESTIMATE` (new traction control, EMD CP5 drives and EM2000;
published figure none); speed 130 km/h unchanged in the pakset (the real donor was 75 mph = 121
km/h but the pakset donor object already carries 130; the Class 69's ORR maximum service speed is
80 mph = 130 km/h, so the value is now measured for the field); `cost` 57,599,209 -> 36,528,241
(see the price section); the bodyshell, underframe, bogies, wheelsets, traction motors and brake
system are retained (overhauled), so length and axle count are unchanged; the cab is new inside
with a Class 66-style power controller, TPWS4/AWS/DSD, and a redesigned cab front.

## Dimensions and weights

| Quantity | BR-Class69 | Source |
|---|---|---|
| Length over buffers | 19.355 m (63 ft 6 in); `.dat` `length=11` kept from the donor | BR Vehicle Diagram Book No. 100 (1981), diagram 56-aA, via `[LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_69]` |
| Width | 2.792 m | the same |
| Height | 3.960 m | the same |
| Weight | **128 t** `STATED` (GBRf fleet page) | `[LITERATURE:https://www.gbrailfreight.com/locomotives/]` |
| Axle load | 21.3 t `DERIVED` (128 / 6) | arithmetic |
| Bogies | two three-axle (Co-Co), Class 56 Commonwealth bogies retained and overhauled by Pullman Rail | `[LITERATURE:https://www.railengineer.co.uk/566669-or-56-plus-66-equals-69/]` |
| Wheel diameter / bogie wheelbase | 1,143 mm / 4.100 m; total wheelbase 14.580 m | BR Diagram Book 100 via Wikipedia (link above) |
| Route Availability | 7 | ORR letter (link above); GBRf modification list |

Weight carries a recorded conflict: GBRf's fleet page states 128 t; the ORR authorisation letter
constrains "Maximum load 125 Tonnes"; the donor Class 56 is 126 t (the pakset object `weight=126`),
and Rail Engineer records that the rebuild must "maintain the vehicle dynamic weight". No weighing
certificate was located. The applied proposal is 128 t (the operator's own fleet figure, and RA7 is
consistent with about 21.3 t per axle); the conflict is in the gaps table. Note also that GBRf's
page states 127 t for the Class 66 where the pakset applies 126, so the page may round up.

## Rebuild price and stock value (`upgrade_price`, `upgrade_cost`, `cost`)

**The one stated per-loco price.** Bob Tiller, GBRf engineering director (then engineering strategy
director), Young Rail Professionals North East webinar, **30 March 2021**: "i basically told them
this was half the cost of a new locomotive and i'd get 30 years life out of them ... The cost of
these locos each is about 2.1 million pounds cost of a new loco brand spanking new if i bought one
if i could would be about four million so they're about half the price of buying brand spanking
new."
`[LITERATURE:https://www.youtube.com/watch?v=5RMVIrWVrSQ]` (video of the talk; the YouTube listing
is dated 23 April 2021 in Wikipedia's citation of it, and the talk itself refers to "this balmy
evening ... it might be march"). The talk date is pinned to **30 March 2021** by Modern Railways:
"Mr Tiller told a Young Rail Professionals webinar on 30 March".
`[LITERATURE:https://www.modernrailways.com/article/gbrf-69-debut-may]` (Modern Railways, 14 April
2021). So the price year is 2021. The figure is "about" £2.1m, so the rows carry a ±10 per cent
band.

**What the figure covers.** It is the cost of "these locos each" — the whole per-loco cost of a
rebuilt Class 69 against "buying brand spanking new". It is not stated whether the donor purchase
is inside it; GBRf bought the Class 56s in 2018 and the rebuild contract in 2019, and no published
source splits the two (RAIL 919 says only "The cost of all this remains lower than buying brand new
locomotives"). For `upgrade_price` this reading is the engine's own quantity: "The old vehicle is
deleted with no resale credit, so `upgrade_price` is the whole net cost of the replacement, not a
supplement to a trade-in" ([vehicle-cost-model](../vehicle-cost-model.md), "Overhauls and
upgrades"). For `cost` (the stock value of the upgrade-only target) the same figure is the asset's
creation cost, which is the capitalised value in the Progress Rail sale-and-leaseback
([vehicle-cost-model](../vehicle-cost-model.md) records `upgrade_price`'s default as `cost`;
[engine-feature-gaps](../engine-feature-gaps.md) defines `upgrade_price` as the "price charged when
the vehicle is bought as an upgrade", read on the target object).

**Deflation chains.** The two fields are charged on different price series, so the same nominal
£2.1m deflates to two different 1900-money values; the difference between the rows is the index
series, not a different price.

- `cost` (charged on `vehicle purchase`): 2,100,000 / 116.05 (`vehicle purchase` index at 2021 =
  11,605, `New/config/prices.tab`) = **18,095.65 GBP in 1900 money**; x 2,018.62 =
  **36,528,241** raw (band 32,875,417-40,181,065).
- `upgrade_price` and `upgrade_cost` (charged as vehicle maintenance on `general`): 2,100,000 /
  128.32 (`general` index at 2021 = 12,832) = **16,365.34 GBP in 1900 money**; x 2,018.62 =
  **33,035,396** raw (band 29,731,856-36,338,936).

Raw factors are the [asset-families](asset-families.md) conversions (capital, overhaul and upgrade
`GBP x 2,018.62`; `fixed_cost` `GBP/yr x 84.109`; `runningcost` `GBP/km x 19,201.2`). Cross-checks:
Tiller's "about four million" for a new locomotive at the same deflation gives about 69.6m raw,
twice the proposed 36.5m ("half the cost of a new locomotive"), and sits beside the sibling
`BR-Class99` row of 68,526,645 raw (£4.7m at 2024); the applied `BR-Class66` `cost=47932959` is a
1998 £1.5m price on the same chain, so the rebuilt 2021 locomotive is cheaper in 1900 money than
the 1998 new-build, as its price index growth (x1.66 from 1998 to 2021) exceeds its nominal price
rise (x1.4).

The applied upgrade-only example `New/trains/gwr-aberdare-superheated.dat` carries a full `cost`
(its stock value) with `upgrade_price`/`upgrade_cost` at the rebuild price (32.5 per cent of that
cost). Here no separate rebuild-only price is published, so both fields rest on the single stated
£2.1m figure on their own index chains; the difference in raw terms is the deflator.

## Maintenance and overhaul

The treatments are the current rail-locomotive treatments
([cost-balancing/handoff](../cost-balancing/handoff.md), "Current treatments", row "Rail
locomotives"; [maintenance-decomposition](maintenance-decomposition.md), "Rail locomotives"):
dated ladder, 39 per cent provision for diesel/electric, events scaled to the provision, 60/40
fixed/per-km split of the routine head, mean annual distance from the row's own duty, and the
game-kilometre conversion (historical km / 76.0917). Conversions to raw units are the
[asset-families](asset-families.md) factors quoted above.

**Rung choice: the diesel/freight track at the 2020 rung, A = 520 GBP an engine-year.** Each class
takes the rung of the track whose duty and regime it shares, at its introduction year, flat outside
the rung years. The Class 69 enters service in 2021-12 on GBRf general freight duties maintained
under the EMDL full-service arrangement — the same regime as the Class 66 fleet that sets the 2020
rung. Rejected alternatives: the 1977 rung of 2,100 (the donor's build era — the ladder is dated
by the era of service, and the class's regime from first traffic is the modern freight fleet's) and
614.82 (the Class 88's Class 68 level, a freight-shed duty). `ESTIMATE`, rung 5.

Arithmetic (P = provision, H = routine head):

| Step | BR-Class69 |
|---|---|
| A (ladder) | 520 |
| P = 0.39 x A | 202.80 GBP/yr |
| H = A - P | 317.20 GBP/yr |
| fixed = 0.6 x H x 84.109 | 190.32 x 84.109 = **16,008** |
| running = 0.4 x H / duty x 19,201.2 | 126.88 / 88,900 x 19,201.2 = **27** |
| event E = P x T x 2,018.62 | 202.80 x 18 x 2,018.62 = **7,368,770** |

Duty = 88,900 km a vehicle-year, the measured Class 66 freight fleet duty
([mean-annual-distance](mean-annual-distance.md); "1.6 million km between major rebuilds at about
18 years"), applied by duty identity: the Class 69 works GBRf general freight duties of the Class
66 kind. `ESTIMATE` for this object.

**Overhaul mapping: the class-override heavy event inherited from `BR-Class66`.** The rebuild
replaced the power unit, traction alternators and auxiliaries, cooler group, compressor, control
system (EM2000 with CP5 drives), wiring, cab and lighting, and overhauled the bogies, wheelsets,
traction motors, brakes and body structure to as-new condition
`[LITERATURE:https://www.railmagazine.com/news/fleet/exclusive-the-gb-railfreight-class-69-project-explained]`.
The maintenance regime is the Class 66's (GBRf's EMDL full-service contract). The class's own heavy
works history does not exist (first locomotive delivered 2021), so the heavy event is **inherited**
from the contemporary class with the same regime, duty, era and technology: the Class 66 design
interval of 1,600,000 km / 18 years
([modern-traction-locomotives-and-wagons](modern-traction-locomotives-and-wagons.md), Railway
Gazette International 1 April 1998 — a design/contract figure, not an outturn) -> **21,027 game km**
(1,600,000 / 76.0917); duty cross-check 18 x 88,900 / 76.0917 = 21,030, agreeing within rounding.
`max_months_between_overhauls=216` (18 x 12). `overhaul_month_tenths=8` (the applied rail-locomotive
treatment). `initial_overhaul_cost = max_overhaul_cost = 7,368,770` (one cost level, so the sigmoid
is inert and `overhauls_before_max_cost=1` is cost-equivalent to the `=0` on the applied Class 66
row). `max_running_cost = M x runningcost` with M = 1.31, the `BR-Class66` per-vehicle wear-ramp
override at an 18-year cycle ([wear-ramp-research](../cost-balancing/wear-ramp-research.md)): 27 x
1.31 = 35.37 -> **35**. `maintenance_interval_km=0` (the sentinel for the engine's default yearly
interval, the convention commented in `New/trains/4wheel-1870s.dat`; no first depot-examination
rung is measured for the class). `increase_maintenance_after_years=30` (the engine default made
explicit; Tiller's own expectation "i'd get 30 years life out of them" corroborates a 30-year
working life).

**The Class 56 basis, researched as directed.** No measured Class 56 heavy-works interval was
found in the sources read. The class's maintenance history is qualitative: the type's "maintenance
needs were relatively high even amongst its contemporaries"; roof panels had to be lifted for
engine access; the Romanian batch was withdrawn for extensive rebuilding within a few years of
building; Fastline's three survivors needed "comprehensive overhaul" at Brush Traction in 2006
before returning to traffic. `[LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_56]`
(read 2026-12-02) `[LITERATURE:https://tauntontrains.co.uk/oldsite/GRIDS.htm]`. The pakset donor
object carries the D5-era treatment: `max_distance_between_overhauls=10395` game km (about 791,000
historical km) on a five-year works cycle (`New/trains/br-cl56.dat` comments), matching the D5
class row "5 yr, 24.3 d (Class 55 English Electric contract)"
([wear-rail-traction-availability-research](../cost-balancing/wear-rail-traction-availability-research.md)
section 4). That short-cycle, high-maintenance regime is precisely what the Class 69 rebuild
removed (a new power unit and controls for "reliability ... standardisation ... reduced fuel
consumption", GBRf press release and RAIL 919), so the donor interval is not carried over; it is
recorded as the lower bound of the row's band (10,395-21,027 game km) and in the gaps table. What
would move the row: the class's first heavy works event, or a GBRf/EMDL Class 69 maintenance
schedule.

## Availability

Field quantity: the share of active service time for which the vehicle is fit for revenue traffic,
excluding the scheduled works overhaul ([evidence-standards](../evidence-standards.md), field
register). Method: the interpolation rules of [evidence-standards](../evidence-standards.md)
("Interpolation, extrapolation and inheritance"), with the class table of
[wear-rail-traction-availability-research](../cost-balancing/wear-rail-traction-availability-research.md)
section 3 and the within-cycle pairs of
[wear-availability-synthesis](../cost-balancing/wear-availability-synthesis.md).

**Placement.** The class divides on maintenance regime, duty, era and technology. The Class 69's
regime is the GBRf/EMDL full-service freight arrangement (the Class 66's); its duty is the D7
modern heavy-freight duty (88,900 km a vehicle-year); its era is 2021 onward; its determining
technology (engine, alternators, cooler group, controls) is the Class 66's, on a retained 1976-84
body, underframe and bogies whose age clock the rebuild reset (body structural overhaul, bogies
and wheelsets overhauled to as-new). The class is therefore **D7 (modern heavy freight Type 5)** at
anchor `new`, not D5 (the donor's 1961-1990 class) and not D6 (modern Type 4). The D6 Class 57
precedent ("the rebuilt Class 47 at mid-life: D4b 84 less the rebuild penalty") is noted: a rebuild
does not automatically buy the top of its band.

**Value: the within-cycle pair 93/91 (`ESTIMATE`, method interpolated, confidence low).** The D7
anchor pairs are BR-Class66 95/93 (the Class 66 curve, fitted to the EWS 95 per cent guarantee and
the 2023 headline), BR-Class68 94/92 and BR-Class70 93/91 at anchor `new`. The monotonic rule (a
newer class takes equal or better availability than its anchors) is offset by qualitative evidence
of the same kind that placed the Class 70 at the lower bound "for the early cooling problems": the
Class 69's documented early-reliability episode — the whole six-locomotive fleet withdrawn for
eight weeks in February-April 2023 for water egress (a bodyshell matter, the retained structure)
and louder-than-usual engine noise
`[LITERATURE:https://www.railmagazine.com/news/network/2023/02/02/technical-issues-cause-gbrf-to-withdraw-class-69s]`.
The pair is therefore the **D7 lower bound 93/91**, the same treatment the Class 70 received for
its early problems. Bands 93-96 and 91-94 cover the D7 anchor range and the monotonic headroom.
`availability_decay_start_km=0` (no flat period is measured for any D7 class).

Not applied: John Smith's statement that "headline availability from the workshop of 92% can be
more like 70% when the location of the load is taken into account"
`[LITERATURE:https://www.railengineer.co.uk/whole-life-cost-optimisation-main-line-passenger-and-freight/]`
(Rail Engineer, 15 February 2024, IMechE seminar November 2023) — that is workshop availability of
the GBRf Class 66 fleet and a location-adjusted variant, not the share of active service time this
field measures. What would move the row: a GBRf/EMDL availability outturn or contract target for
the class, or a post-2023 reliability record showing the early faults were cured (the pair could
then move toward 95/93 under the monotonic rule).

## Operating profile

88,900 km a vehicle-year (`ESTIMATE`, duty identity with the measured Class 66 freight fleet duty
as above). The documented work (gypsum, sand, aggregates, Network Rail trains) is general freight
of the Class 66 kind; no measured Class 69 duty exists.

## Crew and multiple working

`driver[0]=1` ([crew-complements](../staff-wages/crew-complements.md), "Rail locomotives").
`multiple_working_type=17`, the AAR system: the class is fitted with AAR multiple working, and the
pakset's AAR group already lists the Class 69 ("59, 66, 67, 68 (008-015), 69, 70, 73/9",
[multiple-working-codes](../staff-wages/multiple-working-codes.md))
`[LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_69]` (MU working: AAR system, citing
Modern Railways, 21 January 2021). The constraint group should match `New/trains/br-cl66.dat`
(`Constraint[Prev]` BR-Class66/67/70 and the rest of the AAR list).

## Intro date

**Intro 2021-12: the first documented revenue working was 16 December 2021** (69003 and 69001 on
the 4Y19 13:12 Tonbridge-Southampton Western Docks empty gypsum service and the 6Y83 18:22 loaded
return; the record notes "this was the first occasion that class 69's have been used on this
service").
`[LITERATURE:https://www.locoscene.co.uk/spotting_sessions/VLAxbkpQ]` and
`[LITERATURE:https://www.locoscene.co.uk/spotting_sessions/GY1RnPAg]` (dated spotting records, 16
December 2021). The surrounding chain: as of 18 October 2021 GBRf was still "aiming for its Class
69s to enter service by the end of the year", with only 69001/69002 on the main line and the
September 2021 charity railtour marking "the first passenger haulage for the class"
`[LITERATURE:https://www.modernrailways.com/article/69s-being-prepared-service-entry]`; 69003
moved to Tonbridge "for trials in service" in November 2021 and worked ice-clearing trains in
January 2022 before "regular service"
`[LITERATURE:https://rcts.org.uk/features/56018-2/]`; by autumn 2022 "the much delayed Class 56
rebuild programme had reached six locos in traffic - 69001 to 69006", working the Mountfield
gypsum turn `[LITERATURE:https://www.videoscene.co.uk/big-freight-27]`.

**Correction to the brief.** The research brief asked for the first revenue working month "2023-2025".
The evidence does not support that window: the class was in revenue traffic from December 2021,
six locomotives were in traffic by autumn 2022, and the 2023 event was the temporary fleet
withdrawal (February-April 2023). The pinned value is **2021-12**; an undocumented November 2021
first working cannot be excluded (the November records are moves and trials), so the true first
revenue working lies in 2021-11 or 2021-12.

## Replenishment

`replenishment_seconds=1500`, the diesel-locomotive refuelling dwell convention of
[wear-report-replenishment](../cost-balancing/wear-report-replenishment.md) section 5, the value
carried by `New/trains/br-cl66.dat` and `New/trains/br-cl56.dat`. The convention is calibrated on
a 3,000-4,500 l tank at a depot pump; the Class 69's 5,200 l tank is above that band, so 1,500 s
is a lower bound on the dwell. The difference is one to two minutes on a fifteen-to-twenty-five
minute event and is not worth a second convention; noted here rather than as a gap.

## Intended `.dat` lines

`New/trains/br-cl69.dat` (new object; balancing fields from
[cost-balancing/class69-targets](../cost-balancing/class69-targets.csv)):

```
obj=vehicle
name=BR-Class69
engine_type=diesel
smoke=Diesel
speed=130                # ORR: maximum service speed 80 mph (130 km/h)
gear=50
power=2385               # EMD 12N-710G3B-T2, 3,200 hp; identical to BR-Class66
fuel_per_km=3829
calibration_speed=130
cut_off_speed=0
tractive_effort=342      # ESTIMATE, band 275-409 kN; see the technical-specification section
range=1358
replenishment_seconds=1500
intro_year=2021
intro_month=12
waytype=track
length=11                # 19.355 m over buffers; donor sprite length
weight=128               # GBRf fleet page; ORR "Maximum load 125 Tonnes" conflict recorded
axles=6
cost=36528241
upgrade_price=33035396
upgrade_cost=33035396    # alias of upgrade_price, same value (the applied example's pattern)
runningcost=27
fixed_cost=16008
initial_overhaul_cost=7368770
max_overhaul_cost=7368770
overhauls_before_max_cost=1
max_distance_between_overhauls=21027
max_months_between_overhauls=216
starting_availability=93 # availability: 93/91 within-cycle pair; D7 lower bound on the Class 70
                         # early-problems precedent; interpolated, low confidence; decay start 0
minimum_availability=91  # availability: 93/91 within-cycle pair; as above
availability_decay_start_km=0
maintenance_interval_km=0
max_running_cost=35
overhaul_month_tenths=8
increase_maintenance_after_years=30
available_only_as_upgrade=1
```

Upgrade-mechanic lines (the brief's prescription):

- On `BR-Class69`: `available_only_as_upgrade=1`, `upgrade_price=33035396`,
  `upgrade_cost=33035396`.
- On `BR-Class56` (the only change to that object): `upgrade[0]=BR-Class69`,
  `upgrade_price=33035396`, `auto_upgrade_index=255` (255 = no automatic upgrade, so the player
  upgrades manually — [engine-feature-gaps](../engine-feature-gaps.md)).

Three mechanic notes. (1) The engine charges the **target** vehicle's price: `upgrade_price` is the
"price charged when the vehicle is bought as an upgrade" ([engine-feature-gaps](../engine-feature-gaps.md))
and `vehicle_builder_t` books `upgrade->get_upgrade_price()`
([vehicle-cost-model](../vehicle-cost-model.md)). The `BR-Class56` line is therefore belt-and-braces;
its existing `upgrade_cost=20159723` is an alias of `upgrade_price` and would override the new
value **on that object** if anything read it there; the brief keeps the source object's other
fields unchanged, so this is recorded as an open question, not fixed here. (2) The applied example
`New/trains/gwr-aberdare-superheated.dat` also carries `upgrade[0]=<itself>` on the target; the
brief's mechanic lines do not, and this report does not add one — recorded as an open question for
the object author. (3) `cut_off_speed=0` is written to match the sibling report's multi-traction
convention; the applied single-mode diesels (`br-cl56.dat`, `br-cl66.dat`) omit the line and the
engine default applies.

## Gaps and what would move each value

| Gap | Status | What would move it |
|---|---|---|
| Rebuild-only (conversion contract) price, as distinct from the all-in £2.1m per loco | `UNAVAILABLE`; Tiller's figure is the whole per-loco cost and no source splits donor from conversion | Companies House accounts of the GB Railfreight and UK Rail Leasing entities for 2018-2025; the Progress Rail contract or lease schedules; a GBRf statement |
| Donor Class 56 purchase price (UKRL, June 2018) | `UNAVAILABLE` | The same accounts; RAIL 862/1408-era news reports (price not printed) |
| Starting and continuous tractive effort | `UNAVAILABLE` as published; applied 342 kN `ESTIMATE` at the midpoint of Tiller's stated "somewhere between" Class 56 (275) and Class 66 (409) | A GBRf or Progress Rail data sheet; a drawbar test record |
| Weight: 128 t (GBRf fleet page) vs "Maximum load 125 Tonnes" (ORR authorisation) vs 126 t donor | conflict, unresolved | A weighing record or the UKDV Technical File `GBRF/TF/0069`; clarification of the ORR "Maximum load" term |
| Class 69 heavy-works interval (first overhaul) | `ESTIMATE` inherited from BR-Class66 (1,600,000 km / 18 years); the Class 56 five-year basis recorded as the lower bound | The class's first heavy works event; GBRf/EMDL Class 69 maintenance schedules |
| Availability outturn or contract target | `UNAVAILABLE`; the pair is an interpolation at the D7 lower bound | GBRf/EMDL performance data; ORR performance publications; the post-2023 reliability record |
| Exact first revenue working (November vs December 2021) | pinned 2021-12 on the first documented working | GBRf's own records; the RAIL/MR "in traffic" news item of the time |
| First depot-level examination interval (`maintenance_interval_km`) | `UNAVAILABLE`; sentinel 0 used | A GBRf/EMDL maintenance schedule (the D7 exam rung is open in [wear-rail-traction-availability-research](../cost-balancing/wear-rail-traction-availability-research.md) too) |

**Access failure recorded.** The shell tool is denied in this research session ("Permission denied:
shell"), so `validate_evidence.py` could not be executed here. Every row was instead checked by hand
against the validator's source (`New/ai/validate_evidence.py`, read 2026-12-02): the simulation
reports errors=0 with 10 expected warnings (9 "ESTIMATE requires approved_by" in proposal mode and
one "field `increase_maintenance_after_years` is not in the evidence-standards register", the same
register warning the sibling `class93-class99-targets.csv` rows carry). The parent session should
run `C:\WINDOWS\py.exe -3 New\ai\validate_evidence.py New\ai/cost-balancing/class69-targets.csv
--proposal --require-differentiation` to confirm.

## Open questions

- The brief's intro window "2023-2025" is not supported; the evidence pins 2021-12 (see the intro
  section). Should the object's `intro_year`/`intro_month` follow the evidence (2021-12)?
- Should `upgrade_cost` carry its own target row? The brief's field list names `upgrade_price` only;
  the intended `.dat` line duplicates it as `upgrade_cost` per the applied example.
- The applied example's target carries `upgrade[0]=<itself>`; the brief's mechanic lines omit it.
  Which pattern should the object author follow?
- On `BR-Class56`, the pre-existing `upgrade_cost=20159723` is an alias that would override the new
  `upgrade_price` if the source object's price were ever read; aligning it (or withdrawing it) is
  outside this brief's "do not change" scope and needs a decision.
- The donor object's `retire_year=1984` and the target's 2021 intro interact with the engine rule
  that "upgrades to a retired type stop being offered"
  ([vehicle-fields](../objects/vehicle-fields.md)); the upgrade window needs a check at the object
  pass.
- Does £2.1m include the donor locomotive? Both money fields are applied on the all-in reading with
  the engine's "whole net cost of the replacement" convention; a rebuild-only price would lower
  `upgrade_price` and leave `cost` unchanged.
