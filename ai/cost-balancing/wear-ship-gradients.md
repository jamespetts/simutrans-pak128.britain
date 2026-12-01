---
status: draft
verified: New ex-15 working tree, 2026-12-01; external sources fetched and read 2026-12-01,
  no `.dat` value asserted
---
# Availability gradients: ships and inland craft

**Covers**: `New/ai/cost-balancing/wear-ship-gradients.md`,
[availability-gradient-water-targets](availability-gradient-water-targets.csv) and
[wear-rows-ship-gradients](wear-rows-ship-gradients.csv). The report answers the research brief
`ai/temp/research-brief-availability-gradients.md` for the water area: the within-cycle
availability gradient (the pair `starting_availability` / `minimum_availability`) of every ship and
inland-craft class in `New/boats`, `New/boats/boats192` and `New/boats/boats224`. Class time
budgets: [wear-ship-availability-research](wear-ship-availability-research.md); age-curve method:
[wear-availability-curves](wear-availability-curves.md); field definition and works-overhaul
netting: [evidence-standards](../evidence-standards.md). No `.dat` file is changed.

## Terms

**Availability** (the `.dat` field): the share of a vessel's *active service time* for which it is
fit for revenue traffic, per cent of `active service hours / (active service hours + downtime
hours)`, excluding the scheduled works overhaul, which the engine charges through
`overhaul_month_tenths`; for ships the netted component is the four-yearly special survey.
**Off-Hire Days**: the shipping measure behind every modern source here: days a vessel is not at
the charterer's disposal (dry dockings, surveys, major repairs, positioning, yard waiting).
**Ownership days**: calendar days owned in the period; **operating days** = ownership days −
off-hire days (Danaos and Teekay definitions), with idle-but-fit days counted as available, which
matches the field denominator. **Special survey**: the four- or five-yearly complete survey of hull
and machinery (the engine's overhaul); **docking survey**: the drydocking examination, two per
five-year period in the modern rules, one coinciding with the special survey. **Within-cycle
segment**: the curve between two overhauls that `starting_availability` (cycle start) and
`minimum_availability` (value at `max_distance_between_overhauls`, also held while an overhaul is
deferred) represent; the **lifetime curve** (new to withdrawal) is an engine gap (static
descriptor). **Donor slope**: a rate of change with age borrowed from another class; permitted only
within the same type, traction and generation. **Type maturity**: reliability gain from in-service
development of a young design, not hull ageing; never fitted as an age curve (the 787 trap in
[wear-availability-curves](wear-availability-curves.md)). **Defect-ramp**: the within-cycle shape
assumption accepted by the user on 2026-12-01 for classes with no measured curve, taken exactly
from [wear-tram-bio-gradients](wear-tram-bio-gradients.md) "Method: the defect-ramp": the budget's
downtime splits into `D_c` (scheduled: annual refit, surveys, docking, blackings, stoppage and the
waiting charged on scheduled work) and `D_w` (unscheduled repairs and breakdowns only), and
`D_w(u) = D_w × (0.5 + u)` over the cycle, `u` = 0 at the works exit and 1 at the next works event.

## 1. Scope

`New/boats` holds 345 sections with availability fields: 129 cargo holds in `New/boats/holds`
(excluded: vehicle parts with no maintenance regime) and 216 sections, of which `TowpathTractor` is
a tractor on the towpath and not a vessel ([wear-ship-availability-research](wear-ship-availability-research.md)
§3). The 215 in-scope sections fall in **27 classes**, shown below; membership corrects three
misassignments of the 2026-11-30 pass (§7).

## 2. The class table

"Current" is the flat pair in the `.dat` files (identical start and minimum, applied 2026-11-30);
"Proposed" is `starting_availability` / `minimum_availability` with `availability_decay_start_km` 0
everywhere. "Budget" gives `H`, `D_c`, `D_w` in service days a year, with the netted works term `W`
already removed; "Mean" is the pair mean against the applied class value. The formula and the full
arithmetic are in every row of the target file; §5 states the method.

| Class (key) | Members (scope) | n | Current | Budget H / D_c / D_w | Proposed | Mean | Basis | Grade | Conf. | Anchor | Source |
|---|---|---:|---|---|---|---|---|---|---|---|---|
| Motor cargo 1976-2026 (`motor-cargo-1976`) | `POSuperEuropeanFreight` | 1 | 97/97 | measured (§3) | **100/99** | 99.5 (netted) | two measured Off-Hire anchors, curve 99.7/99.3 | DERIVED / ESTIMATE | medium / low | new, 0-5 y | 2020 Bulkers; Danaos 20-F |
| Motor cargo 1945-1976 (`motor-cargo-1945`) | `Handysize*`, `TTEuropeanFreight` | 8 | 95/95 | 350 / 14.0 / 6.0 (W 5.25) | 95/94 | 94.5 vs 95 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Diesel ferry 1945-1976 (`diesel-ferry-1945`) | `MerseyFerry`, `Island`, `MVLochfyne`, `MVBalmoral`, `TyneFerry`, `BTCLordWarden`, `SealinkHorsa` | 7 | 91 | 340 / 30.0 / 5.0 (W 5.25) | 91/90 | 90.5 vs 91 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Diesel ferry 1976-2026 (`diesel-ferry-1976`) | `Loch`, `Super-Loch`, `River-Runner*`, `ThameslineRiverbus`, `POSuperEuropeanMixed`, `POPride`, `POSpirit` | 8 | 93 | 340 / 23.0 / 3.0 (W 4.2) | 94/92 | 93.0 vs 93 | defect-ramp; outward rounding (§5) | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Fast craft (`interp:Fast craft`) | `HSS-*`, `Incat*`, `MDV-1200*`, `FBM-Hydrocat` | 14 | 92/92 | 365 / 28.1 / 3.7 (reconstructed) | 93/91 | 92.0 vs 92 | defect-ramp on a reconstructed budget (§5) | ESTIMATE r5 | very low | new → cycle end | interpolations register; user 2026-12-01 |
| Hovercraft (`interp:Hovercraft`) | `SR-N4-*`, `SR-N6-*`, `BHC-AP1-88*`, `BHT-*` | 9 | 91/91 | 365 / 31.9 / 4.2 (reconstructed) | 92/90 | 91.0 vs 91 | defect-ramp on a reconstructed budget (§5) | ESTIMATE r5 | very low | new → cycle end | interpolations register; user 2026-12-01 |
| Passenger liner (`passenger-liner`) | `SSGreatWestern`, `SSGreatBritain`, `SSGreatEastern`, `RMSColumba` + mail variants | 7 | 89/89 | 340 / 37.0 / 5.0 (W 7.0) | 90/88 | 89.0 vs 89 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Deep-sea cargo steamer (`deep-sea-cargo-1914`) | `ClanLineSteamer*` | 7 | 95/95 | 350 / 12.0 / 5.0 (W 7.0) | 96/95 | 95.5 vs 95 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Coastal passenger 1850 (`coastal-passenger-1850`) | `PSComet`, `PSIndustry*`, `ClydeSteamer`, `PSPremier*`, ... 16 sections | 16 | 94/94 | 280 / 10.7 / 8.0 (W 7.0) | 95/93 | 94.0 vs 94 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Coastal passenger 1914 (`coastal-passenger-1914`) | `TSSQueenMary`, `SRInvicta`, `SRIsleOfThanet` | 3 | 94/94 | 280 / 10.7 / 7.0 (W 7.0) | 95/93 | 94.0 vs 94 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Coastal passenger 1945 (`coastal-passenger-1945`) | `SRInvictaOil` | 1 | 93/93 | 280 / 14.0 / 6.0 (W 5.25) | 94/92 | 93.0 vs 93 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Coastal cargo 1850 (`coastal-cargo-1850`) | `ClydePuffer*`, `ClydeCargoSteamerHull`, `SeineNetterSteam` | 8 | 94/94 | 330 / 10.7 / 10.0 (W 7.0) | 95/93 | 94.0 vs 94 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Coastal cargo 1914 (`coastal-cargo-1914`) | `SeineNetterDiesel` | 1 | 94/94 | 330 / 10.7 / 9.0 (W 7.0) | 96/93 | 94.5 vs 94 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Sailing vessel deep-sea (`sailing-1750`) | `BrigHull`, `SchoonerHull`, `ClipperHull`, `WindjammerHull`, `EastIndiamanHull`, `BlackwallFrigateHull`, `Dogger`, `Fifie` | 8 | 94/94 | 340 / 14.0 / 8.0 (W 6.25) | 95/93 | 94.0 vs 94 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| River steamer (`river-steamer`) | `IronRiverSteamer`, `SteelRiverSteamer`, `LargeSteelRiverSteamer`, `WoodenRiverSteamer` | 4 | 94/94 | 300 / 10.7 / 8.0 (W 7.0) | 95/93 | 94.0 vs 94 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Narrowboat horse and butty (`narrowboat-horse`) | `Wooden/Composite/SteelHullUnpoweredNarrowboat*`, `MarketNarrowboat` | 19 | 94/94 | 300 / 15.0 / 4.0 | 95/93 | 94.0 vs 94 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Narrowboat steam (`narrowboat-steam`) | `SteamNarrowboat*`, `SteamNarrowboatTug` | 7 | 93/93 | 300 / 15.0 / 6.0 (W 5.0 boiler) | 94/93 | 93.5 vs 93 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Narrowboat diesel (`narrowboat-diesel`) | `SemiDieselNarrowboat*`, `DieselNarrowboat*` | 12 | 93/93 | 300 / 16.55 / 6.0 | 94/92 | 93.0 vs 93 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Wide barge motor (`wide-barge-motor`) | `DieselBarge*`, `LightweightDieselBarge*` | 12 | 93/93 | 310 / 16.3 / 7.0 | 94/92 | 93.0 vs 93 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Wide barge sail (`wide-barge-sail`) | `ThamesSailingBarge*` | 5 | 93/93 | 280 / 15.0 / 6.0 | 94/92 | 93.0 vs 93 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Keel (`keel`) | `HumberKeel*` | 6 | 93/93 | 280 / 15.0 / 6.0 | 94/92 | 93.0 vs 93 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Wherry (`wherry`) | `NorfolkWherry*` | 7 | 93/93 | 270 / 13.0 / 8.0 | 94/92 | 93.0 vs 93 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Skiff wherry (`interp:Skiff wherry`) | `skiff-wherry-*` (rowed) | 6 | 95/95 | 270 / 1.2 / 13.0 (reconstructed) | 97/93 | 95.0 vs 95 | defect-ramp on a reconstructed budget (§5) | ESTIMATE r5 | very low | new → cycle end | interpolations register; wear-bio; user 2026-12-01 |
| Dumb barge wide (`dumb-barge-wide`) | `WoodenHullDumbBarge*`, `SteelHullDumbBarge*`, `TugBarge*` | 18 | 94/94 | 320 / 11.3 / 8.0 | 95/93 | 94.0 vs 94 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Dumb barge canal (`dumb-barge-canal`) | `BoxBoat*`, `TubBoat*`, `Flyboat*`, `MarketBarge`, `PacketBarge` | 14 | 93 (MarketBarge 94) | 300 / 15.0 / 6.0 | 94/93 | 93.5 vs 93 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Tug (`tug`) | `WoodenPaddleTug`, `IronSteamTug`, `SteamBargeTug`, `DieselTug`, `BantamPusher` | 5 | 93 (three sections 94) | 340 / 15.7 / 8.0 | 95/92 | 93.5 vs 93 | defect-ramp | ESTIMATE r5 | very low | new → cycle end | §5 budget; user 2026-12-01 |
| Canal boat horse (`bio.canal`) | `BoatHorsesSingle`, `BoatHorsesFly` | 2 | 96/96 | 300 / 0.9 / 10.0 (sick days assumed) | 98/95 | 96.5 vs 96 | defect-ramp on the wear-bio budget (§5) | ESTIMATE r5 | very low | new → cycle end | wear-bio; user 2026-12-01 |

Every pair mean is within 0.5 points of the applied class value (six sit at exactly 0.5, the
tram-bio TR1 precedent). `motor-cargo-1976` keeps its measured pair 100/99 unchanged.

## 3. The one measured curve: modern deep-sea motor cargo

The brief's first lead. **Measure**: Off-Hire Days per vessel-day; **conversion**:
`field = operating days / ownership days`, `operating days = ownership days − off-hire days` (the
Danaos TCE definition). The five-year special survey event is netted to the works overhaul the
engine charges through `overhaul_month_tenths` (4 tenths ≈ 12 calendar days per cycle; game months
run with the calendar, the Class 47 note's method).

| Age (years) | Point | Measure | Value | Years | Grade |
|---|---|---|---|---|---|
| 0-5 | new-build first cycle, netted | Off-Hire Days | 99.7 (0-1.2 downtime days a year) | 2020-2025 | DERIVED |
| 15.2 | mid-life, netted (Danaos TCE table) | Off-Hire Days | 98.0-99.0 | 2024-2025 | DERIVED |
| 5 / 10 / 15 | works duration at the survey point | days per special survey | 13 / 16 / 19 | 2015-2025 | STATED |
| 22 | end of life | average scrapping age (Capesize) | no availability measured | 2025 | STATED |

Arithmetic. New-build: the 2020 Bulkers Newcastlemax cohort (eight vessels delivered Aug 2019-Jun
2020) reported **zero** fleet off-hire days in 2022 and 2023 (fleet operational days 2,920 = 8 ×
365; ages 1.5-4.5) and about 6 fleet-total days at ages 0-1; over the five-year first cycle at most
6 downtime days against 1,825 service days: `100 × 1819/1825 = 99.7`. Mid-life: the Danaos
container segment TCE table (stated fleet age 15.2 years) gives 2025 ownership 27,039, scheduled
off-hire 430, other 44 and 2024 ownership 25,684, scheduled 525, other 198; netting the
survey-coincident docking (two docking events per vessel per five-year period at about 14 days
each, Lloyd's July 2007 rule 3.5.3) leaves `(430−215)+44 = 259/27,039 = 0.96%` and
`(525−213)+198 = 510/25,684 = 1.99%` downtime, field **99.0** and **98.0**. Lifetime slope
`(98.5 − 99.7)/15.2 = −0.079` points a year (band −0.05 to −0.11). The within-cycle shape is
measured and is **not** a ramp: non-survey off-hire is zero at cycle ages 2-4 and the downtime falls
in a single 13-24-day event at the survey (ages 4.5-5.2), the excess being "yard congestion and
long sailing distances from discharge ports to yard in China". The pair follows the Class 47
method: `A(age) = 99.7 − 0.079 × age`, first cycle `A(0) = 99.7`, `A(5) = 99.3`, mean 99.5;
integers **100/99**. The split is ESTIMATE (rung 5): the measured shape is flat-then-step and the
step is charged separately, so the ramp carries the measured lifetime drift over one cycle. The
pair 99.7/98.1 of [wear-ship-aircraft-curves-research](wear-ship-aircraft-curves-research.md) §6 is
not applied: its mean 98.9 includes the survey event and would count the 13-24-day event twice
(0.7-1.3 points).

## 4. The other leads

**4.1 The 2020 Bulkers series.** Off-Hire Days per vessel, 2020-2025, one newbuild cohort: a
**new-build value** (99.7 netted at ages 0-5), a **shape** (flat non-survey downtime, step at the
five-year survey) and **no end-of-life value** (the cohort stops at age 5.2; average scrapping age
is 22).

**4.2 The survey ladder.** Interval: four years, Lloyd's rule books 1871-72 to 1976
([wear-rows-ships-aircraft](wear-rows-ships-aircraft.csv) rows 2-8); five years from the 2005+ rules
(July 2007 edition 3.5.9) and in practice ("a class survey once every five years", 2020 Bulkers AR
2024). Teekay Tankers dry dock "every two and a half years to five years depending on the age of
the vessel" — the interval *shortens* with age. Availability at the survey point: 13 days per
vessel at age 5 (24 measured with positioning and congestion), 16 at 10, 19 at 15; in the survey
year annual availability is **87.0** against **98.0** the following year (Danaos Capesize, ages
14-15, 2024-2025). The engine charges the event through `overhaul_month_tenths`; annual surveys,
intermediate docking surveys and their waiting stay in.

**4.3 Off-hire series by segment.** Container: Danaos TCE 2023-2025, 97.7/97.2/98.2 un-netted (§3
for netting). Dry-bulk: the 2020 Bulkers cohort; Danaos Capesize 80.8/87.0/98.0 per cent operating
shares 2023-2025, the low years being secondhand acquisition years. Tanker: Teekay 20-F FY2024 —
478 off-hire days for 13 drydockings in 2024 (36.8 per vessel), 304 for 7 in 2023 (43.4), 561 for 9
plus three ballast-water-treatment installations in 2022 (62.3). Euronav publishes operating days
(23,807 in 2022; 24,474 in 2023) and fleet ages (9.1 and 11.7) but no off-hire counts. Maersk
publishes slot utilisation, idle share and schedule reliability — commercial and per-sailing
measures that do not convert; COSCO publishes fleet capacity only; no International Chamber of
Shipping figure was located.

**4.4 Ferries.** CalMac's CHFS3 contract publishes monthly **Vessel Availability %** (target 96 or
above): 94.8 (Oct 2025), 96.8 (Dec 2025), 93.2 (Mar 2026), 91.8 (Apr 2026), 96.0 (Jul 2026), and
**Fleet Availability % (including overhaul overruns)** of 92.1-93.9. The KPI definition sits in the
contract and was not read; the figures are fleet shares at unstated vessel ages ("ageing fleet"),
so they bracket the applied 93 but give no split. Per-sailing reliability (actual 90.3-92.7 per
cent, fiscal 2024-2026) needs the average days lost per technical cancellation to convert.

**4.5 Fast craft.** Stena HSS 1500 events only: Stena Discovery out of service 12 weeks in H1 1998;
Stena Explorer refits of 26 days (2006) and 49 days (2007); Stena Line's "almost 100 per cent
reliability" claim for Stena Voyager (Oct 1997) after gas-turbine modifications. No annual time
budget or age series.

**4.6 Hovercraft.** Challis (1976) reports SR.N4 cross-Channel "down time due to engineering
problems" falling from 28.6 per cent (1968) to 1.98 per cent (1974) — two age points on one
measure, but the fall is attributed to in-service development: type maturity, the 787 trap. Not
fitted; it would move the class *level*, not the gradient.

**4.7 Liner and tramp; the age effect.** No source measures a maintained liner against a neglected
tramp. The anchors bound the spread: 0-1.2 non-survey downtime days a year for a maintained modern
cohort at ages 0-5 against 33-47 days in the survey-and-repair years of other fleets (Danaos
Capesize 2024; the *Farmer* coaster's 45-50-day repair of 1867 is the pre-1914 upper anchor). The
measured age effect: works duration 13 → 16 → 19 days at ages 5 → 10 → 15; the docking interval
shortens from five to two-and-a-half years; non-survey downtime drifts −0.05 to −0.11 points a
year (§3); average scrapping age 22. All but the first sit outside the engine's static fields and
are recorded as engine gaps.

## 5. Method: the defect-ramp (user-accepted, 2026-12-01)

The user accepted the defect-ramp of
[wear-tram-bio-gradients](wear-tram-bio-gradients.md) "Method: the defect-ramp" for the classes
with no measured curve and directed it for the 26 classes above. `motor-cargo-1976` keeps its
measured pair. For every other class the budget splits into `D_c` (scheduled: annual refit,
surveys, docking, blackings, stoppage and the waiting charged on scheduled work) and `D_w`
(unscheduled repairs and breakdowns only), and:

```
start = 100 x H / (H + D_c + 0.5 x D_w)
min   = 100 x H / (H + D_c + 1.5 x D_w)
```

The pair mean equals the class mean. The special survey stays netted out and charged through
`overhaul_month_tenths` (`W` per class in the table, as in
[availability_classes](availability_classes.py), which reproduces the applied values). The split
rule for the report's component strings: the "unscheduled repairs" term is `D_w`; the remainder of
the netted budget is `D_c`; where a row carries an annual refit, the refit absorbs the annual
survey and docking and the row's last two terms are repairs and yard waiting.
`availability_decay_start_km` stays 0: no source measures a flat period before the fall, and a
non-zero decay start would be a second unmeasured assumption (the tram-bio rationale).

**Rounding.** Endpoints round to the nearest integer, as in the tram-bio rows. Three pairs compute
below one integer point — diesel-ferry-1976 (93.28/92.52), fast craft (92.43/91.58) and hovercraft
(91.48/90.53) — and would round flat; their pairs are rounded **outward** (ceil the start, floor
the minimum), which preserves the pair mean exactly at the applied value and expresses the ramp on
the integer field. The unrounded values are in each row's basis.

**Reconstructed budgets.** Four classes have no component budget. `bio.canal` uses the
wear-bio canal boat horse budget (300 service days; farriery 0.9 days as `D_c`; 10 assumed sick
days as `D_w`, the breakdown term). Fast craft, hovercraft and skiff wherry are interpolated
classes: their downtime is reconstructed at the applied level
(`D = H × (100 − applied) / applied`) and split by the nearest budgeted class's unscheduled share —
the diesel-ferry-1976 budget (3 of 26) for fast craft and hovercraft, the canal boat horse
sick-day share (10 of 10.9, the budget that supplies the skiff's interpolated level) for the skiff
wherry. These four are labelled policy constructions on policy levels (rung 5, very low).

## 6. What remains `UNAVAILABLE` and the route

The evidence gaps of §4 are unchanged by the policy ramp and the routes stand: Fellows, Morton &
Clayton docking book BW118 and Polesworth Dock ledger BW153/56/2 (canal narrowboats); Grand Union
Canal Carrying Company accounts BW58/3/1/7 (motor craft); Royal Museums Greenwich *Eleanor Dodson*
AMS/36 and *Burns* MSS/77/063 (sailing vessels); the Maryport coaster study (coastal cargo); a
Clyde or Channel operator's days-off-service return (coastal passenger); a dock company tug log
(tugs); Thames or Murray docking records (river steamers); per-vessel off-hire logs at two stated
ages (modern classes); the CHFS3 KPI definition (ferries); the full Challis 1976 article
(hovercraft). A measurement replaces the defect-ramp pair wherever it arrives; each register row
carries its own route.

## 7. Conflicts for the parent

1. **Misassigned sections in the 2026-11-30 pass.** `SealinkHorsa`, `POPride`, `POSpirit` carry the
   wide dumb barge budget (94) instead of the ferry budgets (91/93); `WoodenPaddleTug`,
   `IronSteamTug`, `DieselTug` carry 94 instead of the tug budget (93); `MarketBarge` carries 94
   instead of 93. The table above uses the membership of
   [wear-ship-availability-research](wear-ship-availability-research.md) §3.
2. **Integer rounding.** `motor-cargo-1976` derives 99.7/99.3 and writes 100/99; if the engine
   accepts decimals, write the decimals. The three outward-rounded pairs are named in §5.
3. **The `D_w` reading of the budget tails.** For the rows carrying an annual refit the second
   trailing term is read as unscheduled repairs (liner 5, ferries 5 and 3, sailing 8). If it is
   instead the annual survey, those four ramps halve and the pairs move one point closer together.

## 8. Open questions

1. **`minimum_availability` as the deferred floor.** The field is also the value held while the
   player defers the overhaul; a ship deferring its special survey loses class and cannot trade,
   and no source measures the deferred state. The Class 50 pair (84/50) took its floor from a user
   recollection; a similar direction would set a ship floor below the cycle-end value.
2. **The survey event's excess over the engine charge.** The measured event is 13-24 days against
   the 12 days `overhaul_month_tenths` = 4 carries; the 1-12-day excess is netted with the event
   here. Retaining it would lower the measured pair by 0.05-0.66 points.
3. **Ferry annual overhaul double count.** Ferries carry `max_distance_between_overhauls` = 1,511
   game km (about one year) and `overhaul_month_tenths` = 4, so the engine charges a 12-day
   overhaul yearly while the class budgets keep the 21-28-day annual refit inside the field.
4. **The CalMac KPI definition.** "Vessel Availability %" (excluding overhauls) looks like the
   field quantity; the CHFS3 definition would confirm it and upgrade the ferry evidence.
5. **The horse decay fields.** `BoatHorses*` carry `max_distance_between_overhauls` 0 (the overhaul
   is time-based, 84 months) while the decay fields are distance-based; whether the engine can
   express the ramp on those fields is unverified (the tram-bio report's own open question).

## 9. The three weakest rows

1. **`interp:Skiff wherry` 97/93** — a defect-ramp on a reconstructed budget (wherry duty row;
   canal boat horse sick-day share) under a human-analogue level; three layers of assumption.
2. **`bio.canal` 98/95** — the ramp rides the assumed 10-day sick count of the wear-bio budget and
   may be inert on the distance-based decay fields (§8.5).
3. **`interp:Fast craft` 93/91 and `interp:Hovercraft` 92/90** — reconstructed budgets at
   interpolated levels with sub-integer ramps expressed by outward rounding.

## Sources

- 2020 Bulkers Ltd, *Annual Report 2023* (2024-03-11), https://2020bulkers.com/content/uploads/2024/03/2020-Bulkers-Ltd.-Annual-report-2023.pdf; *Annual Report 2024* (2025-03-10), https://storage.mfn.se/95e6cdd4-ca1c-46b6-a74b-a609ed510cf8/2020-bulkers-ltd-annual-report-2024.pdf; *Board of Directors' Report Q2 2025* (2025-08-13), https://storage.mfn.se/f3b9cbcf-7b8c-48ca-b1c2-4ff6987ec012/2020-bulkers-board-of-directors-report-q2-2025.pdf (read 2026-12-01).
- Danaos Corporation, *Form 20-F FY2025*, filed 2026-02-27, https://www.sec.gov/Archives/edgar/data/1369241/000110465926021574/dac-20251231x20f.htm (TCE table and fleet ages, read 2026-12-01).
- Teekay Tankers Ltd, *Form 20-F FY2024*, filed 2025-03-14, https://www.sec.gov/Archives/edgar/data/1419945/000141994525000004/tnk-20241231.htm (read 2026-12-01; corrects the malformed URL in [wear-ship-availability-research](wear-ship-availability-research.md) §8).
- TS/CFL Contract Management Board, *Monthly Performance Reports* Oct 2025-Jul 2026, https://assets.calmac.co.uk/media/ry3an2e4/cfl-cmb-management-report-july-web-version.pdf and companions; CalMac Ferries Ltd, *Annual Report, year ended 31 March 2026*, https://assets.calmac.co.uk/media/p1shuom1/25-26-cfl-annual-report.pdf; CalMac letter to the Scottish Parliament 2023-01-31, https://www.parliament.scot/-/media/files/committees/net-zero-energy-and-transport-committee/correspondence/2023/20230131_calmac_response.pdf; *Scottish Transport Statistics No 29* (2010) table 9.16, https://www.gov.scot/publications/scottish-transport-statistics-29-2010-edition/pages/150/ (read 2026-12-01).
- Stena Line volume release 1998-10-13 (Cision); TradeWinds 1997-10-30, https://www.tradewindsnews.com/weekly/stena-voyager-fast-ferry-boosts-reliability/1-1-247251; Dover Ferry Photos, https://www.doverferryphotosforums.co.uk/hsc-stena-explorer-past-present/ (read 2026-12-01).
- Challis, H., "Cross Channel viability of SRN4 owes much to BR's in service development", *Engineering*, Feb 1976, pp. 92-95; abstract https://trid.trb.org/View/37224 (abstract read 2026-12-01; full text not obtained).
- Euronav NV *Annual Reports 2022-2023*, https://cmb.tech/public/; A.P. Møller-Mærsk A/S *Annual Reports 2024-2025*, https://investor.maersk.com/; COSCO SHIPPING Holdings *Annual Report 2024*, https://www.hkexnews.hk/ (read 2026-12-01, negative findings).
- [wear-tram-bio-gradients](wear-tram-bio-gradients.md) "Method: the defect-ramp" (the directed policy shape); [availability_classes](availability_classes.py) (the class budgets and the netted works terms); [wear-bio-availability-research](wear-bio-availability-research.md) (the canal boat horse budget).

**Access.** Web search (Exa) was restored on 2026-12-01 after the HTTP 402 failures of 2026-11-30.
The Danaos FY2025 20-F exceeds the `webfetch` 5 MB limit and the Jina reader returns 403 for SEC;
its text was fetched and regex-extracted in-process. PDFs were read through the Jina reader.

## 10. Validator

`py -3 New/ai/validate_evidence.py New/ai/cost-balancing/availability-gradient-water-targets.csv
--proposal` run 2026-12-01: `rows=54 errors=0 warnings=0`. Strict mode also passes: every
`ESTIMATE` row carries the user direction in `approved_by`. The register file is an evidence
register in the 20-column [wear-rows-availability](wear-rows-availability.csv) schema, not a target
file, so the validator does not apply to it.

## Theory-of-mind audit

Performed before writing. It found and corrected: "off-hire" used before definition; the survey
netting shown without the engine charge it replaces; the class table's current values given without
the three misassigned sections; the pairs given without the budget split and the mean check; and
the rounding rule stated after, rather than before, the rounded values.
