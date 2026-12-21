---
status: draft
verified: New ex-15 working tree, 2026-12-08 (313 freight/weight/axle/wear/maintenance rows applied across 61 .dat files; built and verified against Simutrans-Extended-debug-optimised.exe)
---
# Freight payload, UK road axle-load and tare-weight calibration (2026-12-08)

**Covers**: mass-based freight `payload`, UK statutory road `axle_load` and `way_wear_factor`, connected semi-trailer maintenance, road timeline coverage in `New/config/simuconf.tab`, cargo aircraft payloads, LSWR fruit van capacities, watercraft hold consistency and measured modern bus/heavy-rigid unladen `weight` values across `New/bus/`, `New/air/`, `New/trains/` and `New/boats/`.
Machine-readable target table: [issue179-freight-and-weights-targets-2026-12-08.csv](issue179-freight-and-weights-targets-2026-12-08.csv). Generator: [build_issue179_freight_targets_2026-12-08.py](build_issue179_freight_targets_2026-12-08.py).

## Terms

- **Unit Mass**: the mass in kilogrammes of one transport unit of a good declared as `weight_per_unit` in `New/goods/goods-128.dat`: `Kohle`/`Bretter` `1,000 kg`, `Oel` `858 kg/kL`, `Bucher` (piece goods) `810 kg`, `fruit` `730 kg`, `vegetables` `700 kg`, `meat`/`fish` (cooled goods) `410 kg`, `milk` `385 kg`, `livestock` `120 kg`, `Autos` `1,800 kg`, `Post` `1 kg`.
- **Mass-Based Payload Convention**: computing a vehicle's `payload` count as rated payload mass divided by Unit Mass, rounded to whole units (with a floor of `1` where a light van's rated payload sits below one crate). Used by road freight vehicles and cargo aircraft.
- **Equal-Count Hold Convention**: holding one unit count across cargo categories for the same hull or wagon body. Retained on conventional rail wagons and watercraft unless an individual file breaks its own sibling/pair consistency.
- **Standard Axle Load**: `8 t` (`standard_axle_load=8` in `New/config/simuconf.tab`), feeding the engine's fourth-power road-wear formula `way_wear_factor = axles x (axle_load / 8)^4 x 10000` (`descriptor/vehicle_desc.h`, `set_scale()`).

## UK statutory road weight limits and articulated semi-trailers

Modern UK default city and intercity roads in `New/ways/` (`city_road`, `hr-asphalt-road-medium`) carry `max_weight=12` t per axle; under `enforce_weight_limits=3` in `New/config/simuconf.tab`, vehicles exceeding `110%` of `max_weight` (`> 13.2 t`) are blocked. UK statutory limits under the Road Vehicles (Construction and Use) Regulations 1986 (Schedule 11) and Authorised Weight Regulations 1998 cap single axles at `10.5`–`11.5 t`, tandem trailer bogies at `20 t` (`10 t/axle`) and tri-axle trailer bogies at `24 t` (`8 t/axle`). Modern road vehicles therefore carry `axle_load <= 12 t` (enforced by [validate_field_semantics.py](../validate_field_semantics.py)).

| Family | Era / UK limit | Tare (t) | Bulk / Long (t) | Fluid (kL) | Piece (`810 kg`) | Cool (`410 kg`) | `axle_load` (t) | `way_wear_factor` | Trailer `fixed_cost` (general) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Scammell1955Trailer*` | 1955 / 24 t 4-axle | 5 | 15 | 16 | 18 | 34 | 8 (Bulk/Long/Fluid), 7 (Piece/Cool) | 20,000 / 11,724 | 296 |
| `ScammellCrusaderTrailer*` | 1968 / 32.52 t 4-axle | 5–7 | 20 | 22 | 24 | 46 | 9 | 32,036 | 350 |
| `StandardArticTrailer*` | 1978 / 38 t 5-axle | 5–7 | 23 | 25 | 28 | 52 | 10 | 48,828 | 369 |
| `LargeArticTrailer*` | 1987 / 44 t 6-axle | 5–7 | 27 | 30 | 33 | 60 | 9 | 48,054 | 390 |

Connected trailer maintenance (`fixed_cost`, `runningcost`, `max_running_cost`) uses the Freight Transport Association 35% trailer share on bulk tonnage synced in [build_road_maint_targets_2026-12-08.py](build_road_maint_targets_2026-12-08.py), plus researched specialist-body add-ons from [special-road-bodies-targets-2026-12-07.csv](special-road-bodies-targets-2026-12-07.csv). One coincidental 1.5% capital-ratio match (`ScammellCrusaderTrailerCool`, `fixed_cost=895 = 350 + 545`) is registered as `driver-rate` in [capital-share-explanations-2026-12-07.csv](capital-share-explanations-2026-12-07.csv).

`New/config/simuconf.tab` covers every year from `1700` to `2199` exactly once across `city_road`, `intercity_road` and `industry_road` (`city_road[3]` and `intercity_road[6]` terminate at `1997`, matching `city_road[4]` and `intercity_road[7]`). Engine automatic-renewal behaviour on equal-speed road upgrades is recorded in `simutrans-extended-sources/ai/known-bugs.md`.

## Rigid lorries, light vans and measured tare weights

- **Light vans** (18 families in `New/bus/`): piece and cooled `payload` counts derive from rated payload mass divided by `810 kg` (`Bucher`) and `410 kg` (`meat`), ranging from `1/1` on 5–10 cwt car-derived vans (`AustinSeven`, `MorrisEight`, `MorrisMinor`, `MorrisMarina`, `AustinMaestro`, `FordEscort`, `MorrisJ4`) to `2/4` on 1.5–1.78 t panel vans (`MorrisLD`, `AustinMorrisEA`, `FordTransit`, `ford-transit-mk1`, `dennis-30cwt-van*`). Stale van `axle_load` values (`2`–`4 t`) are reduced to gross mass / 2 axles (`1 t` on 5–10 cwt vans and `ThornycroftSteamVan`; `2 t`, `way_wear_factor=78` on `LeylandDAF200`).
- **Leyland Roadrunner** (`bus/leyland-roadrunner.dat`, 7.5 t 4x2): complete bodied tare `weight=3.9 t` derived from Commercial Motor (CM) 12 Jan 1989 (7.49 t gross vehicle weight (GVW) minus 3.57 t measured boxvan payload; corroborated by CM 29 Sep 1984 2,621 kg chassis-cab and CM 19 Apr 1986 4.84 t body/payload allowance); payloads `Bulk=4`, `Long=4`, `Piece=4`, `Cool=8`; `axle_load=4`, `way_wear_factor=1250`.
- **Four-axle heavy rigids** (`axle_load=8`, `way_wear_factor=40000`):
  - `bus/leyland-t45-constructor.dat` (30.49 t 1972 limit): `weight=9.6 t` derived from CM 14 Jul 1994 (1.5 t lighter than 11.1 t FAD85.330), CM 3 May 1990 (~21 t payload at 30.49 t) and CM 4 Oct 1980 (7.85 t chassis-cab); payloads `Bulk=20`, `Long=20`, `Fluid=24`.
  - `bus/leyland-daf-85-rigid.dat` (32.0 t limit): `weight=10.7 t` measured directly in CM 16 Dec 1993 (FAD85.330 weighed 10.70 t with WBS aluminium tipper body and Harsh gear); payloads `Bulk=21`, `Long=21`, `Fluid=24`.
  - `bus/daf-cf-rigid.dat` (32.0 t limit): `weight=10.5 t` derived from CM 16 Dec 1993 10.70 t minus CM 5 Oct 2000 DAF stated 140–160 kg CF kerbweight reduction; payloads `Bulk=21`, `Long=21`, `Fluid=25`.
- **Other rigid lorries** (`MorrisFG`, `LeylandG`, `LeylandDAF65`, `DAFLF`, `ScammellRouteman`, `MaudslayVan`, `Thornycroft*`, `ScammellMechHorseTrailer*`): piece, cooled and fluid counts match their declared bulk tonnage (`New/bus/*.dat`) divided by Unit Mass.
- **Measured modern bus unladen weights**: `VolvoB7TL` / `VolvoB7TL-1-door` `12.5 t` (median of 16 West Yorkshire Information Service weighings, 12,465 kg), `caetano-levante-3-axle` `15.7 t` (RouteOne Levante II 15,680 kg), `volvo-b10m-coach` `11.1 t` (IRU/NEA UK test 11,134 kg), `volvo-b12m-coach` `12.5 t` (IRU/NEA UK test 12,460 kg), and `MercedesCitaroG(Front)`/`(Rear)` `8.2 t` + `6.8 t` = `15.0 t` (`axle_load=10`, Mercedes-Benz Citaro G technical sheet 15,000 kg unladen, 29 t gross on 3 axles). Remaining modern buses lacking measured unladen weights are tracked in [consistency-anomalies](../consistency-anomalies.md) `A82`.

## Cargo aircraft, rail fruit vans and watercraft

- **Cargo aircraft** (11 files in `New/air/`, `New/air/air192/`, `New/air/air256/`): piece (`810 kg`) and cooled (`410 kg`) crate counts equal published structural payload divided by Unit Mass: `airbus-a320` `26/52` (21.4 t), `boeing-727-100` `23/46` (18.83 t), `boeing-727-200-advanced` `35/69` (28.23 t), `bae-146-300qt` `15/30` (12.15 t), `atr-72-200f` `9/18` (7.30 t), `atr-42-500f` `7/13` (5.45 t), `atr-42-300f` `6/12` (4.92 t), `boeing-747-200f` `137/271` (111.25 t), `boeing-747-400f` `139/275` (112.63 t), `boeing-747-8f` `165/327` (134 t), and `douglas-dc-6a` `16/31` (12.8 t). [validate_field_semantics.py](../validate_field_semantics.py) enforces `implied cargo mass <= 0.55 x fuel_ref_weight` across all live cargo aircraft.
- **LSWR fruit vans**: `lswr-30ft-fruit-brake-6-wheel-elliptical` carries `payload=10` (matching its identical LSWR Drawing 688 / SR Diagram 853 arc-roof twin `lswr-6-wheel-30ft-fruit-brake`), and `lswr-48ft-fruit-brake` carries `payload=20` (matching `lswr-48ft-arc-fruit-brake`).
- **Watercraft**: `ClydePufferBulk` carries `weight=75` (matching its five sibling variants and `fuel_ref_weight=147`); `CarferryAddCool1` carries `payload=12` (matching `CarferryAddCool0`); `skiff-wherry-*` carries `2` and `TubBoatPiece`/`TubBoatCool` carry `4` under the Equal-Count Hold Convention.

## Primary sources

- UK statutory weights: [GOV.UK HGV maximum weights](https://www.gov.uk/government/publications/hgv-maximum-weights/hgv-maximum-weights); [C&U 1986 Schedule 11](https://www.legislation.gov.uk/uksi/1986/1078/schedule/11); [Hansard 11 Jun 1986](https://api.parliament.uk/historic-hansard/written-answers/1986/jun/11/heavy-lorries).
- Commercial Motor Archive road tests and launches: Austin Seven (2 Sep 1930), BMC 10/12 cwt (29 Dec 1961), Marina 7/10 cwt (4 Aug 1972), Crusader 32 t (1 Oct 1971), Constructor 30.21 (4 Oct 1980), Roadrunner launch (29 Sep 1984 and 3 Nov 1984), Roadrunner 8.10 (19 Apr 1986), Roadrunner 8.15 boxvan (12 Jan 1989), Constructor 30.26 (3 May 1990), Leyland DAF FAD85.330 (16 Dec 1993 and 14 Jul 1994), DAF CF Euro-3 kerbweight (5 Oct 2000). Exact URLs are stored per row in [issue179-freight-and-weights-targets-2026-12-08.csv](issue179-freight-and-weights-targets-2026-12-08.csv).
- Aircraft and bus manufacturers: Airbus A320P2F, Boeing 2003 Freighter Reference Guide (727-100/-200, 747-200F/-400F), BAE Systems PM 047 (BAe 146-300QT), Aircraft Commerce issue 49 (ATR 42/72), West Yorkshire Information Service (Volvo B7TL), RouteOne (Caetano Levante II), IRU/NEA UK bus test (Volvo B10M/B12M), Mercedes-Benz Citaro G technical sheet, Roxey Mouldings (LSWR Drawing 688 / SR Diagram 853).

## Verification gates

- `validate_evidence.py --require-differentiation`: `313` rows, `0` errors, `0` warnings.
- `validate_field_semantics.py`: `0` live errors, `0` live warnings.
- `verify_fuel_pass.py`: `0` failures (`1,971` land modes, `353` water/air fuelled modes).
- `audit_fleet_equilibrium.py`: `0` consist failures, `0` stalls across `3,669` live vehicles.
- `validate_traction_maintenance.py`: `0` duty failures, `0` structural/series failures.
- `validate_vehicle_families.py`: `179` families, `0` defects; `8` trailer floor stems, `0` defects.
- `audit_capital_proportional.py`: `356` explained, `0` unexplained.
- `Makeobj-Extended` clean rebuild of all 31 targets and `Simutrans-Extended-debug-optimised.exe -generate_map`: `MAP-GEN: PASS`.

## Open questions

Open anomalies uncovered by this audit and left for future research passes are logged as `A82`–`A90` in [consistency-anomalies](../consistency-anomalies.md).
