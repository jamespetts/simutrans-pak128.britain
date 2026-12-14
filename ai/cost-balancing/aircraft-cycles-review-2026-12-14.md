---
status: draft
verified: New ex-15 working tree, 2026-12-14; simutrans-extended ex-15 working tree (air_vehicle.cc, vehicle.cc, vehicle_writer.cc, vehicle_reader.cc), 2026-12-14
---
# Aircraft Flight-Cycle (`max_takeoffs`) Reference

**Covers**: the `max_takeoffs` structural flight-cycle overhaul limits across all `231` live compiled aircraft sections (`124` merged Physical Asset Families in `New/air/`, `New/air/air192/`, and `New/air/air256/`), their conversion to the Simutrans-Extended time scale, the Shared Pressure Fuselage Rule, Tie Sector checks, primary regulatory and manufacturer sources, and open questions. Read before editing `max_takeoffs` on any aircraft or updating `New/ai/cost-balancing/build_overhaul_water_air_2026-12-14.py`.

## Terms

- **Major Overhaul**: the heavy structural airframe overhaul — D-check, C6–C8 structural closure, complete airframe overhaul, or safe-life principal-structural-element renewal — represented by `max_distance_between_overhauls`, `max_months_between_overhauls`, and `max_takeoffs` ([overhaul-redesign-pass-2026-12-14](overhaul-redesign-pass-2026-12-14.md#terms); `[USER-DIRECTION:2026-12-13]`). Routine C-checks and line checks belong to routine maintenance.
- **Game Takeoff**: the unit stored in `max_takeoffs`, equal to `round_half_up(historical_cycles / 76.0917)` for positive values, where `76.0917` is the ratio of one real active year (`5,843.84` hours) to one Simutrans-Extended game year (`76.8` hours) at `bits_per_month=22` ([time-model](../time-model.md)).
- **Tie Sector**: `max_distance_between_overhauls / max_takeoffs` in kilometres. Because both fields divide the same historical overhaul event by `76.0917`, the ratio equals the historical stage length in kilometres at which the distance limit and the flight-cycle limit fall due together. On sectors shorter than the Tie Sector, `max_takeoffs` triggers the overhaul first; on longer sectors, `max_distance_between_overhauls` or `max_months_between_overhauls` triggers first.
- **Design Service Goal (DSG)**: the manufacturer's structural fatigue life target in flight cycles or flight hours during which primary structure remains essentially free of widespread fatigue damage (FAA Order 8300.13A). It is a whole-life benchmark, distinct from a single Major Overhaul interval.
- **Limit of Validity (LOV)**: the regulatory limit of the engineering data supporting an aircraft's structural maintenance programme under `14 CFR 26.21` and `14 CFR 121.1115`. `Table 1` lists active transport models subject to `§ 26.21`; `Table 2` lists conservative U.S. exclusion defaults for out-of-production models lacking a U.S. Part 121 Design Approval Holder submission in 2010.
- **Physical Asset Family**: one merged airframe group in `New/ai/cost-balancing/vehicle-families.csv` combined via `FAMILY_MERGES` in `build_overhaul_water_air_2026-12-14.py` so passenger, high-density, cargo, and mail configurations of one airframe carry identical structural limits ([asset-families](../vehicle-cost/asset-families.md)).
- **Shared Pressure Fuselage Rule**: variants that share one pressure-cabin structure and structural certification standard carry one identical `max_takeoffs` value. Freighter conversions and long-range variants sharing the same pressure fuselage and structural DSG carry the same pressure-cycle limit as their passenger counterparts; differences across variants arise only from documented structural or cabin-pressure-differential differences.
- **Evidence Grade**: `STATED` (direct published heavy-check cycle limit, safe-life renewal, mandated pressure-boundary inspection threshold, or verified unpressurised non-cycle regime), `DERIVED` (computed by explicit formula from a published flight-hour overhaul interval, published C-check multiple, or published structural LOV), or `ESTIMATE` (reasoned structural value inside a documented evidence band) ([evidence-standards](../evidence-standards.md)).

## Engine Behaviour and Scaling

- `descriptor/writer/vehicle_writer.cc` and `descriptor/reader/vehicle_reader.cc` store and load `max_takeoffs` verbatim as an unscaled `uint32`.
- `vehicle/air_vehicle.cc` (`air_vehicle_t::number_of_takeoffs`) increments by `1` on each literal in-game takeoff.
- `vehicle/vehicle.cc` (`vehicle_t::is_any_overhaul_limit_reached()`) treats `max_distance_between_overhauls`, `max_months_between_overhauls`, and `max_takeoffs` as alternative overhaul triggers; `0` disables a trigger.
- `vehicle/air_vehicle.cc` (`air_vehicle_t::get_availability()`) decays aircraft availability across `[availability_decay_start_takeoffs, max_takeoffs]` whenever `max_takeoffs > 0`, falling back to distance-based decay when `max_takeoffs == 0`.
- Because `air_vehicle_t::number_of_takeoffs` counts literal takeoffs on the compressed game calendar, dividing historical structural flight cycles by `76.0917` places `max_takeoffs` on the same timescale as `max_distance_between_overhauls` (`historical_km / 76.0917`) and `max_months_between_overhauls` (game calendar months).

## Fleet Summary (`231` Live Sections)

- **Positive `max_takeoffs` (`182` sections across `31` distinct positive values)**: all `177` pressurised aircraft sections plus `5` unpressurised `bristol-type-170*` sections that carry a measured `9,000`-landing safe-life wing-spar renewal.
- **Zero `max_takeoffs` (`49` sections)**: strictly unpressurised aircraft and rigid airships whose structural inspection regimes are flight-hour or calendar based (`6` rigid airships, `33` pre-1945 unpressurised aircraft including `Douglas_DC3*` and `douglas-dc-4`/`c54`, and `10` postwar unpressurised utility/piston/turboprop sections: `vickers-vc1b-viking`, `aero-commander-500`, `aero-commander-520`, `aero-commander-680`, `dhc3-otter`, `twin-otter-300`, `dornier-do-228`, `dornier-do-228-mail`).
- **Evidence grades across all `231` `max_takeoffs` rows**: `125` `STATED`, `47` `DERIVED`, `59` `ESTIMATE`.

## Per-Airframe Structural Flight-Cycle Table

### 1. Narrowbody and Regional Jets (`72` sections)

| Physical Asset Family | Sections | Historical FC | `max_takeoffs` | Tie Sector (km) | Grade | Evidence Basis |
|---|---:|---:|---:|---:|---|---|
| `dh-comet-1` | 1 | 1,000 | 13 | 1,757 | STATED | CAP 127 Court of Inquiry pressurisation fatigue limit |
| `dh-comet-4`, `4b`, `4c` | 6 | 6,000 | 79 | 1,584–1,708 | ESTIMATE | ARB 30,000 FH certified safe life (100,000 h tank test); shared Mk 4 pressure cabin and stub wing (band 4,500–8,000 FC) |
| `caravelle`, `super-caravelle` | 4 | 8,000 | 105 | 961–1,011 | DERIVED | Sud-Aviation 100,000-cycle tank test; Flight 1997 fleet mean 1.60 FH/FC (`12,956 FH / 1.60`) |
| `hs-trident-3b` | 2 | 10,000 | 131 | 835 | ESTIMATE | 40,000-flight tank test (`0.25` ratio); stretched 3B required 1977 fatigue-crack modifications (`Flight International`, 1 Oct 1977) |
| `convair-cv880`, `cv990` | 4 | 11,000 | 145 | 998–1,012 | ESTIMATE | Shared narrowbody pressure fuselage; `~14,500 FH / 1.32 FH/FC` (band 8,000–14,000 FC) |
| `hs-trident-1c`, `2e` | 4 | 11,500 | 151 | 702–774 | ESTIMATE | 40,000-flight Hatfield water-tank test (`0.29` ratio, `Aircraft Engineering`, Aug 1963) |
| `erj-145` | 1 | 16,000 | 210 | 813 | STATED | `Aircraft Commerce` Issue 61 C4 structural closure (`60,000` FC LOV) |
| `bac-1-11-200`, `500` | 2 | 16,500 | 217 | 439–493 | ESTIMATE | `14 CFR 121.1115 Table 2` shared `85,000` FC LOV; 40,000-flight crack-free design aim (Bentley 1963; 45-min design sector) |
| `airbus-a318`, `a319`, `a320`, `a321` | 11 | 18,000 | 237 | 926 | STATED | `Aircraft Commerce` Issue 44 shared A320 MPD C8/D structural cycle multiple (`48,000` FC LOV, `60,000` FC ESG) |
| `boeing-727-100`, `200`, `200-advanced` | 10 | 18,000 | 237 | 474–494 | STATED | FAA Order 8300.13A Appendices C–D: `60,000` FC DSG and D-checks at `36,000 / 54,000 / 72,000` flights (`18,000` FC spacing) |
| `boeing-737-100`, `200` | 4 | 19,000 | 250 | 654 | DERIVED | `Aircraft Commerce` Issue 38 `20,000` FH D-check / `1.05` FH/FC typical operator duty; NTSB AAR-89-03 Aloha Flight 243 (`75,000` FC DSG) |
| `embraer-e-175`, `e-190` | 2 | 20,000 | 263 | 581–595 | STATED | `Aircraft Commerce` Issue 64 and Embraer MPD-4197 Rev 25 Bas-4 structural threshold (`80,000` FC DSG) |
| `boeing-737-300`, `400` | 4 | 24,000 | 315 | 480–492 | STATED | `Aircraft Commerce` Issue 40 C6/D check (`6 x 4,000` FC; `75,000` FC DSG) |
| `bae-146-100`, `300` (+QT) | 5 | 30,000 | 394 | 605 | STATED | BAE Systems PM 047 B5 six-C heavy structural check (`6 x 5,000` FC; `50,000 / 40,000` FC LOV) |
| `boeing-737-700`, `800`, `900er` | 6 | 36,000 | 473 | 611–619 | STATED | `Aircraft Commerce` Issue 70 top structural group (`36,000` FC / 10–12 yr; `75,000` FC LOV) |
| `boeing-737-max-7`, `8`, `9` | 6 | 36,000 | 473 | 615 | ESTIMATE | Inherited from 737NG-derived fuselage structure (band 30,000–36,000 FC) |

### 2. Widebody, Long-Haul, and Supersonic Jets (`37` sections)

| Physical Asset Family | Sections | Historical FC | `max_takeoffs` | Tie Sector (km) | Grade | Evidence Basis |
|---|---:|---:|---:|---:|---|---|
| `aerospatiale-bac-concorde` | 1 | 3,500 | 46 | 6,181 | STATED | *Mach 2* Issue 48 and Air France Annex 3: G-BOAA first Major D-check at `12,000` FH and `3,500` supersonic cycles |
| `boeing-707-120`, `320c`, `420` | 5 | 6,000 | 79 | 2,033–2,120 | ESTIMATE | FAA Order 8300.13A App C and `14 CFR 121.1115` shared `20,000` FC DSG (`0.30` heavy-check ratio, matching 747 Classic) |
| `boeing-747-100`, `200`, `200f` | 7 | 6,000 | 79 | 3,232 | STATED | FAA AD 2004-07-22 preamble (Boeing 747 SSID): D-check is approximately `6,000` FC (`20,000` FC DSG, `35,000` FC LOV) |
| `vickers-vc10`, `super-vc10` | 4 | 6,500 | 85 | 1,691–1,711 | ESTIMATE | Shared 1964 integrally machined fuselage designed for hot-and-high multi-stop routes (band 5,000–8,500 FC) |
| `boeing-747-400`, `400f` | 5 | 7,200 | 95 | 2,880–3,200 | DERIVED | `Aircraft Commerce` Issue 51: `30,000 / 25,000 x 6,000` FC SSID (`35,000` FC LOV) |
| `douglas-dc-8-10` | 1 | 8,500 | 112 | 1,484 | ESTIMATE | `14 CFR 121.1115 Table 1` `50,000` FC default LOV (`40,000` FC DSG, `56,000` FC Boeing LOV; `0.21` ratio) |
| `boeing-747-8i`, `8f` | 3 | 9,200 | 121 | 3,240 | DERIVED | Boeing 747-8 8-yr (`38,400` FH) D-check: `38,400 / 30,000 x 7,200` FC (`35,000` FC LOV) |
| `tristar-1`, `200`, `500` | 6 | 10,000 | 131 | 1,730–1,816 | DERIVED | `14 CFR 121.1115 Table 1` shared `36,000` FC LOV; 4C/D = `4 x 2,500` FC C-check cycle limb (`0.28` of LOV) |
| `boeing-787-8`, `9`, `10` | 5 | 24,000 | 315 | 1,777 | STATED | `Aircraft Commerce` Issue 92 shared 787 MPD 12-yr / `24,000` FC structural check (CFRP composite fuselage; `66,000` FC LOV) |

### 3. Pressurised Turboprops, Commuters, Pressurised Pistons, and Cycle-Limited Unpressurised Aircraft (`73` sections)

| Physical Asset Family | Sections | Historical FC | `max_takeoffs` | Tie Sector (km) | Grade | Evidence Basis |
|---|---:|---:|---:|---:|---|---|
| `boeing-307-stratoliner` | 1 | 3,500 | 46 | 587 | DERIVED | First pressurised airliner (`2.5` psi); `7,615` FH complete overhaul / `2.18` FH/FC |
| `boeing-377` | 1 | 3,600 | 47 | 1,006 | DERIVED | High-differential `6.55` psi double-bubble fuselage; `9,550` FH / `2.65` FH/FC |
| `lockheed-l1049-c`, `l1049-g`, `l1649` | 6 | 3,900 | 51 | 936–1,118 | DERIVED | Shared `5.5` psi Super Constellation / Starliner pressure cabin; `~10,000` FH complete overhaul (band 2,500–6,500 FC) |
| `douglas-dc7`, `dc7c` | 4 | 4,000 | 53 | 1,030–1,046 | DERIVED | Shared `5.46` psi cabin (FAA AD 67-13-02); `~9,700` FH complete overhaul / `2.4` FH/FC |
| `lockheed-l049-constellation` | 2 | 4,200 | 55 | 895 | DERIVED | Lower-differential `4.1` psi early Constellation cabin; `9,543` FH / `2.27` FH/FC |
| `douglas-dc-6`, `6a`, `6b` | 6 | 4,500 | 59 | 905–918 | DERIVED | Shared `4.16` psi cabin (FAA AD 67-13-02); `~10,350` FH complete overhaul / `2.3` FH/FC |
| `airspeed-ambassador` | 1 | 4,500 | 59 | 749 | DERIVED | BEA pressurised `4.2` psi cabin (contemporary with `4.16` psi DC-6); `10,308` FH complete overhaul |
| `bristol-britannia` | 1 | 5,000 | 66 | 788 | ESTIMATE | Long-range `8.3` psi turboprop; `0.50` ratio of `10,000` FC FAA Table 2 LOV (`8,827` FH / `1.77` FH/FC) |
| `vickers-vc2-viscount-757`, `802` | 2 | 7,000 | 92 | 749–780 | STATED | ATSB 196800001 (VH-RMQ): DTD 363 inner wing main-spar lower-boom safe life reduced from `11,400` to `7,000` flights |
| `aero-commander-681` | 1 | 8,000 | 105 | 304 | ESTIMATE | Pressurised `4.2` psi Hawk Commander turboprop (FAA TCDS 2A4); `0.80` factor against King Air 200 `10,000` FC anchor |
| `bristol-type-170` (+cargo/mail) | 5 | 9,000 | 118 | 221 | STATED | Unpressurised airframe with measured `9,000`-landing safe-life wing-spar retirement (Australian DCA VH-TBB / ZK-AYH) |
| `lockheed-electra-l188` (+C) | 4 | 9,000 | 118 | 575 | DERIVED | `14 CFR 121.1115 Table 1` `26,600` FC LOV (`0.34` heavy-check ratio; `11,000` FH / `1.22` FH/FC) |
| `vickers-vanguard-952`, `953` | 6 | 9,500 | 125 | 573–610 | ESTIMATE | Shared Vanguard integrally machined fuselage (VC10 / One-Eleven lineage; `~10,800` FH / `1.14` FH/FC) |
| `king-air-200` (+mail) | 2 | 10,000 | 131 | 284 | STATED | CASA AD/BEECH 200/67 Amdt 6: `10,000` FC rear pressure bulkhead structural inspection threshold |
| `fairchild-metroliner` (+cargo/mail) | 4 | 10,500 | 138 | 258 | ESTIMATE | `7.0` psi pressurised circular fuselage (US DOT/Volpe SID, `35,000` FH economic life; `7,000` FH / `0.67` FH/FC) |
| `beechcraft-1900c`, `1900d` (+mail) | 4 | 12,000 | 158 | 213–237 | ESTIMATE | Shared FAR 23 Commuter Category derivative of King Air 200 (`1.20` commuter factor over `10,000` FC anchor; `45,000` FH tail life) |
| `fokker-f27-100`, `200`, `500` | 5 | 16,500 | 217 | 216–262 | ESTIMATE | Shared Redux metal-bonded high-cycle structure (`60,000` FC original goal extended to `90,000` FC; `0.275` ratio) |
| `bae-atp` | 2 | 21,000 | 276 | 258 | ESTIMATE | HS 748 derivative with FAA AD 2007-14134 / AMM 05-10-12 structural limits (`15,877` FH / `0.76` FH/FC) |
| `fokker-f50` | 2 | 24,000 | 315 | 232 | ESTIMATE | Fokker 50 `90,000` FC maximum structural life (`0.27` ratio for 8-yr / `15,710` FH major cycle) |
| `atr-42-*`, `atr-72-*` | 14 | 36,000 | 473 | 225–230 | STATED | `Aircraft Commerce` Issue 49 measured C8 heavy structural check (`36,000` FC / 12 yr) |

### 4. Unpressurised Aircraft and Rigid Airships (`49` sections, `max_takeoffs = 0`)

- **Rigid airships (`6`)**: `zeppelin-lz6`, `Zeppelin_LZ10`, `Zeppelin_LZ10_Mail`, `zeppelin-lz127`, `zeppelin-lz127-mail`, `zeppelin-lz-129` (calendar envelope and gas-cell renewal).
- **Pre-1945 unpressurised fixed-wing aircraft (`33`)**: `MailMonoPlane`, `HandleyPageO400*` (`2`), `HandleyPageW8b*` (`2`), `junkers-f13*` (`2`), `ford-trimotor*` (`2`), `junkers-w34*` (`2`), `lockheed-vega*` (`2`), `ju-52`, `lockheed-orion*` (`2`), `boeing-247*` (`2`), `Douglas_DC2*` (`2`), `dragon-rapide*` (`2`), `lockheed-10-electra`, `Douglas_DC3*` (`4`, FAA AD 90-05-08 / SID L26-013 strictly flight-hour based), `beechcraft-18*` (`2`), `dh-91-albatross*` (`2`), `douglas-c54*` (`3`, CASA AD/DC4/37 flight-hour based), `douglas-dc-4`.
- **Postwar unpressurised utility and piston aircraft (`10`)**: `vickers-vc1b-viking`, `aero-commander-500`, `aero-commander-520` (FAA TCDS 6A1 confirms unpressurised piston models), `aero-commander-680` (1955 Model 680 Super unpressurised piston per FAA TCDS 2A4), `dhc3-otter`, `twin-otter-300` (`50,000` FC design life, flight-hour and 5-year corrosion inspections), `dornier-do-228` and `dornier-do-228-mail` (`62,500` FC design life, flight-hour and calendar inspections).

## Open Questions and Incidental Data Findings

1. **`aero-commander-680fl` ("Courser") future variant**: whether to add the stretched 1963 11-seat unpressurised piston `aero-commander-680fl` alongside the 1955 7-seat `aero-commander-680` Super and 1969 11-seat pressurised turboprop `aero-commander-681` Hawk Commander remains open (`[USER-DIRECTION:2026-12-14]`).
2. **`boeing-737-100` and `boeing-737-200` class label**: `New/ai/cost-balancing/air-overhaul-proposal-2026-12-14.csv` places these 1967–1968 airframes under `modern narrowbody`; their measured `20,000` FH / `96`-month D-check values are unaffected, though the class label warrants review in a future overhaul-proposal edit.
3. **Boeing 737 MAX LOV**: no public MAX Airworthiness Limitations document is included in `14 CFR 121.1115` (`36,000` FC is inherited from the 737NG).
4. **Archival British, French, and commuter schedules**: BA/BEA engineering schedules, CAA BCAR files, Fokker SIP Document 27438 / Report SE-622, and BAe ATP AMM 05-10-12 would replace the `ESTIMATE` rows on British 1950s–60s jets and turboprops, Fokker F27/F50, ATP, Metroliner, and Beech 1900 with direct `STATED` values.

## Primary Sources

- 14 CFR 121.1115 and 14 CFR 26.21, Limit of Validity Tables 1 and 2 `[LITERATURE:https://www.ecfr.gov/current/title-14/chapter-I/subchapter-G/part-121/subpart-AA/section-121.1115]`
- FAA Order 8300.13A CHG 1, *Repair Assessment Program*, Appendices C–D (707/727/737/747 DSG and 727 D-checks at 36k/54k/72k flights) `[LITERATURE:https://www.faa.gov/documentLibrary/media/Order/8300.13A_CHG_1.pdf]`
- NTSB AAR-89-03 and FAA Lessons Learned, Aloha Airlines Flight 243 (`N73711`) `[LITERATURE:https://www.faa.gov/lessons_learned/transport_airplane/accidents/N73711]`
- FAA AD 2004-07-22 preamble (Boeing 747 SSID `6,000` FC D-check) `[LITERATURE:https://www.govinfo.gov/content/pkg/FR-2004-04-07/pdf/04-7449.pdf]`
- FAA AD 67-13-02 (DC-6 `4.16` psi / DC-7 `5.46` psi cabin differentials) `[LITERATURE:https://openairdocs.org/ad/67-13-02]`
- FAA TCDS 2A4 Rev 50 (Commander 681 pressurised, 1969) and TCDS 6A1 Rev 49 (Commander 500/520 unpressurised) `[LITERATURE:http://tctcds.seaplaneops.com/2a4r46.pdf]`
- CASA AD/BEECH 200/67 Amdt 6 (`10,000` FC rear pressure bulkhead threshold) `[LITERATURE:https://cdn.sprinkle.com/library/pdfs/2be7fa4a-ef0c-4f72-b4c6-c714831ea18b.pdf]`
- ATSB Investigation Report 196800001, Vickers Viscount 720C `VH-RMQ` (`7,000`-flight DTD 363 spar boom safe life) `[LITERATURE:https://www.atsb.gov.au/sites/default/files/investigation-reports/196800001.pdf]`
- US DOT / Volpe, *Supplemental Inspection Report for Fairchild Metro SA226/SA227* (`7.0` psi, `35,000` FH economic life) `[LITERATURE:https://rosap.ntl.bts.gov/view/dot/93938]`
- *Aircraft Commerce* Maintenance Analysis & Budget Guides: Issue 38 (737-200), Issue 40 (737 Classic), Issue 44 (A320), Issue 49 (ATR 42/72), Issue 51 (747-400), Issue 61 (ERJ-145), Issue 64 (E-Jets), Issue 70 (737NG), Issue 92 (787) `[LITERATURE:https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/Maintenance/2014/92_MTCE_B.pdf]`
- BAE Systems, *BAe 146 General Data*, PM 047 (`30,000` FC B5 six-C check) `[LITERATURE:https://www.yumpu.com/en/document/view/11572645/bae-146-general-data-regional-servicescom]`
- Embraer 170/175 MPD-4197 Rev 25 (`20,000` FC Bas-4 structural threshold) `[LITERATURE:https://studylib.net/doc/28603668/170-mpd-4197-rev25]`
- *Mach 2* Issue 48 and Air France Concorde Return-to-Flight Annex 3 (`12,000` FH / `3,500` cycles Major check on `G-BOAA`) `[LITERATURE:https://mach-2-magazine.co.uk/wp-content/uploads/2025/11/Mach-2-magazine-Nov-2025.pdf]`
- de Havilland Comet 4 ARB `30,000` FH safe-life certification and `100,000`-hour tank test (`Cometra` and `DH Aircraft`) `[LITERATURE:https://cometra.uk/?page_id=19844]` `[LITERATURE:https://dh-aircraft.co.uk/aircraft/dh106/comet4/]`
- *Flight International*, "Ageing airliner census" (1997, 1999) and Trident 3B fatigue-crack report (1 Oct 1977) `[LITERATURE:https://www.flightglobal.com/ops-safety/1999/07/ageing-airliner-census-1999/]`
- Fokker Services Group, *Fokker 50 Information Booklet* (`90,000`-landing structural life) `[LITERATURE:https://fokkerservicesgroup.com/media/3vcjom4m/fsg_fokker-50.pdf]`
- K. P. Bentley, "Structural Design" (BAC One-Eleven / Vanguard / VC10), *Aircraft Engineering and Aerospace Technology*, May 1963 `[LITERATURE:https://doi.org/10.1108/eb033730]`
- Sud-Aviation, *Fatigue Tests of the Caravelle: 100,000 Flights in the Water Tank*, 1960 `[LITERATURE:https://raes.soutron.net/Portal/Default/en-GB/RecordView/Index/70741]`
