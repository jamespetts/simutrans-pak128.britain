---
status: draft
verified: New ex-15 working tree, 2026-12-07
---
# British depot cost and capacity research, 2026-12-07

**Covers**: measured capital costs, floor areas and vehicle capacities for the seven depot
families represented by the 27 `type=depot` buildings in `New/depots/` — tram (old and modern),
railway (steam, diesel/electric, narrow gauge, maglev), road (motor bus, trolleybus, electric bus),
horse stable, boatyard/shipyard, aircraft hangar — and measured annual building upkeep rates in
pounds per square metre per year, for the depot `cost` and `maintenance` fields.

**Status**: research report only. No file under `New/` was edited. Every figure is nominal money
in the year stated. Nothing is deflated, indexed, converted to Simucredits or adjusted to the
pakset. Where a figure could not be read from a fetched page it is marked `UNAVAILABLE` and the
searches made are listed in section 9.

**Terms used in this report**:

- **pakset** — the Simutrans-Extended add-on data set in this repository (`New/`), whose `.dat`
  files define every in-game object. All 27 depot objects live in `New/depots/`.
- **Simucredit** — the in-game currency. No conversion to it is made here.
- **CORPUS** — a figure already recorded in `New/ai/cost-balancing/research-pricing-report-9.md`
  or `...-16.md` and not re-fetched in this pass. Every other figure was read from a URL listed in
  section 10.

---

## 0. How to read the tables

### 0.1 The three capacity scopes

Every depot row carries three separate capacity figures. They are not interchangeable, and mixing
them between eras is the error this report exists to prevent.

| Scope | Name | What it counts |
|---|---|---|
| **Scope 1** | Covered maintenance/servicing shed accommodation | Vehicles that fit **inside** the covered maintenance, inspection or servicing building: roads × vehicles per road, or pitted/servicing bays. |
| **Scope 2** | Heavy workshop / lifting / dock positions | Positions equipped specifically for lifting, wheel-drop, bogie drop, equipment drop or heavy overhaul — jacks, drop tables, lifting roads, heavy repair roads. |
| **Scope 3** | Total fleet allocated / total site stabling | Vehicles based at the depot and/or stabled on the whole site including open yard and sidings. |

An old tram shed normally had a pit under **every** stabling road, so its Scope 1 and Scope 2
counts coincide. A modern light-rail depot normally has one or two lifting roads and a much larger
number of plain stabling roads, so its Scope 1 and Scope 2 differ by a factor of four or more. A
comparison that puts an old depot's whole-shed pit count against a modern depot's lifting-road
count is invalid.

### 0.2 Grade of each figure

| Grade | Meaning |
|---|---|
| **MEASURED** | A number stated in the source: a contract sum, a stated capacity, a stated dimension. |
| **DERIVED** | Arithmetic on two or more MEASURED numbers, shown on the row. |
| **CORPUS** | Already recorded in `New/ai/cost-balancing/research-pricing-report-9.md` or `...-16.md`, not re-fetched in this pass. |
| **UNAVAILABLE** | Sought and not found in a form that could be read. |

### 0.3 The depot objects these figures serve

| Depot class | Objects in `New/depots/` | Current `max_vehicles_under_maintenance` |
|---|---|---|
| Rail steam | `OldTrainDepot`, `OldTrainDepotNarrow` | 8 |
| Rail diesel | `ModernTrainDepot`, `ModernTrainDepotNarrow`, `OldTrainDepotDiesel`, `MaglevDepot` | 6 |
| Rail electric | `ModernTrainDepotElectric`, `OldTrainDepotElectric` | 6 |
| Road | `ModernRoadDepot`, `ModernRoadDepotElectric`, `ModernRoadDepotMixed`, `OldRoadDepot`, `OldRoadDepot2`, `OldRoadDepotElectric` | 30 |
| Road steam | `OldRoadDepotSteam` | 8 |
| Tram | `ModernTramDepot`, `OldTramDepot`, `OldTramDepotSteam` | 20 |
| Stable | `CoachStable`, `OldTrainDepotHorse`, `OldTrainDepotNarrowHorse`, `OldTramDepotHorse` | 10 |
| Slip | `ModernBoatyard`, `OldBoatyard`, `OldBoatyardSteam` | 1 |
| Hangar | `AirHangarModern`, `AirHangarOld` | 1 |

---

## 1. British tram depots

### 1.1 Old depots, 1884–1926 (steam and electric)

| # | Depot | Year | Capital cost (nominal) | Scope of the cost | Floor area | Scope 1: covered shed | Scope 2: heavy/lifting | Scope 3: fleet | Grade |
|---|---|---|---|---|---:|---|---|---|---|
| 1 | Foleshill, Coventry & District Tramways (steam tram engines and trailers; electric from Dec 1895) | 1884 | UNAVAILABLE | — | UNAVAILABLE | **24+ cars**: 6 tracks, each with a pit running the length of the depot, each long enough for at least 4 electric cars | 6 pits (one per track, whole length); no separate heavy shop recorded | 24+ cars | MEASURED (capacity), UNAVAILABLE (cost) |
| 2 | Seaview Road, Wallasey (est.) | 1899 estimate, opened 1902 | **£5,129** (depot only, within a £72,821 total scheme estimate that includes £9,000 for cars and track at £2,189/mile) | Depot building, estimate not contract | UNAVAILABLE | UNAVAILABLE (20 cars planned for the system) | UNAVAILABLE | 20 cars planned | MEASURED (cost, estimate) |
| 3 | Queens Road, Manchester (first electric car shed) | 1901 | **£53,075** building contracts; **£90,000** stated total build cost | £53,075 = building contracts (Building News); £90,000 = whole depot (National Transport Trust) | Site 4 acres (16,187 m²); frontage 975 ft to Boyle Street × 330 ft to Queens Road | **252 cars** (14 bays × 18 cars); Building News says "room for 262 cars" | "Mechanics' shops and stores" — no position count stated | 252–262 cars | MEASURED |
| 4 | Newlands (Newlandsfield), Glasgow Corporation Tramways | 1910 | **about £35,000 including the ground** | Whole depot incl. land, halls, offices, pits | **12,000 sq yd = 10,033 m²** covered | **180 cars**, with inspection pits "for dealing with the whole of the cars" | Not separated from Scope 1; pits under the whole fleet | 180 cars | MEASURED |
| 5 | Govan, Glasgow Corporation Tramways | 1915 | **£46,000 including ground** | Whole depot | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | about 140 cars | CORPUS |
| 6 | Hyde Road extension, Manchester Corporation Tramways | 1915 | **£46,059** | 90-car shed plus three-storey stores block | UNAVAILABLE | UNAVAILABLE (90 cars) | UNAVAILABLE | 90 cars | CORPUS |
| 7 | Carter Gate, Nottingham Corporation Tramways | 1926 | UNAVAILABLE for the tram depot (the 1929 bus garage on a 400 ft × 400 ft site was about £100,000) | — | UNAVAILABLE | **80 cars**: 8 roads, all with pits, 10 cars to a road | Pits under every road | 80 cars | CORPUS |
| 8 | Wallshaw Street, Oldham | 1902 | UNAVAILABLE | — | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | 80 cars | CORPUS |

Derived rates, old electric tram depots:

| Depot | Year | Cost per car | Cost per m² covered |
|---|---|---:|---:|
| Queens Road, Manchester | 1901 | £203 (contracts) to £357 (total) | £3.28 (contracts ÷ 16,187 m²) |
| Newlands, Glasgow | 1910 | £194 (£35,000 ÷ 180) | £3.49 (£35,000 ÷ 10,033 m²) |
| Hyde Road extension | 1915 | £512 | — |
| Wallasey, Seaview Road | 1899 | £256 (£5,129 ÷ 20) | — |

The two clean per-square-metre figures, 1901 and 1910, agree within 6 per cent at **£3.28–3.49/m²**.
Both are wide-span single-storey sheds with pits, no heating and no fixed plant beyond the pits and
the roof-suspended washing platforms.

The Wallasey £256 per car is the weakest of these: the £5,129 is a depot estimate within a system
estimate, and the 20 is the committee's initial fleet requirement, not a stated shed capacity. It is
recorded because it is the only pre-1900 figure found, and it should not be used as a class rate.

### 1.2 Modern tram and light-rail depots, 1992–2024

| # | Depot | Opened | Capital cost (nominal) | Scope of the cost | Floor area | Scope 1: covered maintenance | Scope 2: lifting/heavy | Scope 3: fleet / stabling | Grade |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Queens Road, Manchester Metrolink | 1992; extended 2010 | **£10,500,000** depot extension (2010), completed on budget | Extension only: more stabling sidings, new stores building, new maintenance berths, workshop equipment for M5000 | UNAVAILABLE | "New maintenance berths" — count not stated | UNAVAILABLE | **44 trams** capacity after 2010, against a fleet rising 32→80 (remainder at Trafford) | MEASURED |
| 2 | Queens Road further stabling, Metrolink | 2021–22 | **£4,753,826.36** contract (Amey Rail) | Additional track stabling roads, relocation of track areas, access platforms, OLE, drainage, lighting, troughing, access roads | UNAVAILABLE | Additional stabling roads — count not stated | none | UNAVAILABLE | MEASURED |
| 3 | Trafford Park, Manchester Metrolink | 2010 | UNAVAILABLE | — | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | stabling roads installed by July 2010 | UNAVAILABLE |
| 4 | Wednesbury (Metro Centre), Midland Metro | 1999; expanded 2013–15; redeveloped from 2023 | **£13,800,000** expansion (2012–15); **£43,000,000** redevelopment (from 2023) | £13.8m: 42 m shed extension, additional maintenance berths, four more stabling sidings, separate testing and commissioning building, OLE/telecoms, new substation | UNAVAILABLE | additional maintenance berths — count not stated | UNAVAILABLE | **24 vehicles** stabling after 2013 phase; capacity "more than doubled" by the 2023 scheme against a fleet doubling from 21 to 42 | MEASURED |
| 5 | Starr Gate, Blackpool | 2011 | **£18,000,000** (contractor's stated value); £20,000,000 quoted in a steelwork supplier's description | Design and build of tram maintenance depot and covered stabling, fixed tram lifting equipment (monorail hoist and travelling crane), wheel lathe, access platforms, tram wash, sand system, 1,200 m of track and OLE, traction substation | Building 4 high-level + 4 low-level roof units; high-level unit 66 m span × 12 m wide; **derived footprint ≈ 66 m × 96 m ≈ 6,300 m²** | Covered stabling for "approximately 16" trams | Fixed lifting equipment: monorail hoist + travelling crane + wheel lathe — position count not stated | 16 trams | MEASURED (cost), DERIVED (area) |
| 6 | Wilkinson Street, Nottingham Express Transit | 2004; doubled for Phase 2 by 2015 | Part of a **£162,000,000** fixed-price turnkey contract (vehicles, track, power, signalling, depot, control centre, five park-and-ride sites, viaduct) — depot share not separable | — | UNAVAILABLE | **3 roads**: one sanding road (in a separate sanding shed), one pitted road with gantries, one unwired jacking road; plus tram wash | 1 jacking/lathe road (trams jacked up to 5 ft) + wheel lathe | **15 trams** (Phase 1); 4 stabling roads | MEASURED |
| 7 | Gogar, Edinburgh Trams | built Mar 2007–Nov 2012; opened 2014 | Part of the **£776,000,000** final project cost (infrastructure contract £220m) — depot share not separable | — | Site **68,500 m²** | Workshop "supports an effective operational capacity of **eight tram sets**" | UNAVAILABLE | **34 trams** of ~43 m total depot+stabling capacity; fleet 27 | MEASURED |
| 8 | Nunnery, Sheffield Supertram | 1993–94 | UNAVAILABLE | — | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |
| 9 | Therapia Lane, Croydon Tramlink | 2000 | UNAVAILABLE | — | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |
| 10 | Gosforth, Tyne & Wear Metro (new depot) | 2023 | UNAVAILABLE | — | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |

Derived modern rates:

| Depot | Year | Cost per covered/stabling place | Basis |
|---|---|---:|---|
| Starr Gate | 2011 | **£1,125,000** per tram | £18m ÷ 16 trams, the stated fleet the depot was built for |
| Wednesbury | 2013–15 | **£1,725,000** per additional stabling place | £13.8m ÷ 8, on the assumption that the 16-tram fleet was previously stabled on site and that "up to 24 vehicles" is the new figure. The former capacity is not stated, so this is DERIVED on an assumption. |
| Queens Road, Metrolink | 2010 | **£875,000** per additional tram place | £10.5m ÷ 12, on the assumption that the 32-tram fleet was previously stabled on site and that 44 is the new capacity. The former capacity is not stated, so this is DERIVED on an assumption. |

### 1.3 Tram unit length and sections

The capacity figures above are in trams, not cars. The unit length decides how many fit on a road,
so it is recorded here.

| Tram | Operator | Length | Sections/modules | Source |
|---|---|---:|---|---|
| T69 (Firema/Ansaldo) | Midland Metro | 24.36 m | 3 sections (two end sections, one 1,800 mm centre module) | Railway Gazette, 1 Apr 1998 |
| Incentro | Nottingham Express Transit | 33 m | 5 modules | Railway Gazette, 1 Jul 2001 |
| T68 / M5000 | Manchester Metrolink | UNAVAILABLE | UNAVAILABLE | — |
| Düwag/Siemens | Sheffield Supertram | 34.75 m | UNAVAILABLE | Railway Technology |
| CAF Urbos 3 | Edinburgh Trams | 42.8–43 m | 7 modules | Railway Gazette, 30 May 2014; City of Edinburgh Council, 2025 |
| Bombardier Flexity 2 | Blackpool | UNAVAILABLE | UNAVAILABLE | — |
| CAF Urbos 3 | West Midlands Metro | UNAVAILABLE | UNAVAILABLE | — |

The relevant arithmetic is that a 43 m tram is 30–75 per cent longer than a 24–33 m tram, so a shed
road that held ten 24 m cars (Carter Gate 1926) holds six or seven 43 m cars.

### 1.4 What the tram evidence says, and the scope warning

1. **Old tram depots were priced per car at £194–£512 (1899–1915) and per square metre at
   £3.28–£3.49 (1901–1910).** Modern light-rail depots are priced per place at £0.875–1.725
   million (2010–2015). The two series are 100 years apart in nominal money and cannot be compared
   without the price index.
2. **Scope 1 for an old depot is the whole fleet, and Scope 2 is the same pits.** Foleshill
   (6 tracks, all pitted, 24 cars), Newlands (180 cars, "inspection pits … for dealing with the
   whole of the cars") and Carter Gate (8 roads, all with pits, 80 cars) each provide pits for the
   whole fleet, so their Scope 1 and Scope 2 are the same number. A modern depot's lifting
   provision is one or two roads: Gogar's workshop supports eight tram sets, and no modern tram
   depot found states a pit under every stabling road.
3. **The only modern depot that states a covered maintenance capacity in vehicles is Gogar
   (eight tram sets)** and the only one that states a whole-site capacity is Gogar (34 trams)
   and Queens Road 2010 (44 trams). Nunnery, Therapia Lane and Gosforth yielded nothing readable
   in this pass.
4. **`ModernTramDepot`'s current value of 20 is between the measured old whole-fleet figures
   (80–180) and the measured modern covered-maintenance figure (8).** It matches neither scope.

---

## 2. British railway depots

### 2.1 Purpose-built diesel and electric traction maintenance depots, 1955–2024

This is the class the corpus previously lacked: before this pass the only figure was the £18,800
carriage-siding conversion at Monument Road in 1955 (CORPUS, report 9 section 2.3).

| # | Depot | Opened | Capital cost (nominal) | Scope of the cost | Floor area | Scope 1: covered maintenance | Scope 2: heavy/lifting | Scope 3: fleet | Grade |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Monument Road, Birmingham (DMU) | 1955 | **£18,800** | Conversion of carriage sidings: six roads with pits, fuelling points and tanks | UNAVAILABLE | 6 roads | Pits under every road | 48 vehicles (six roads × four two-car sets) | CORPUS |
| 2 | North Pole International, London | 1992 | **£75,000,000** project (1989 prices); written-down value **£77,500,000** at 31 Mar 1995 | Two main shed buildings either side of the West London Line, OLE, plus bogie-drop shed and wheel-lathe shed | Site about 1½ miles long | **6 roads, each ¼ mile long, each holding one whole 20-vehicle trainset** = 6 trainsets | **4-road heavy repair shed** (half-set length), one road with **26 hydraulic jacks** lifting a half-set to 2 m; bogie-drop shed 2 lines (40 ft drop); wheel-lathe shed 1 line, 2 lathes | 6 whole sets inside + 4 half-sets = 8 trainset-equivalents | MEASURED |
| 3 | Bedford (Thames Trains) | by 2004 | **£12,000,000** | Depot (stated by a transport minister as the comparator to Temple Mills) | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | MEASURED (cost only) |
| 4 | Central Rivers area, "for Virgin Trains near Birmingham" | by 2004 | **£45,000,000** | Depot | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | MEASURED (cost only) |
| 5 | Temple Mills, Stratford (Eurostar) | 2007 | **£402,000,000** maximum programme; **construction cost of the depot building itself "less than half of the sum"**; first phase estimated **about £140,000,000** (2002) | Programme includes land acquisition, relocation, access spur from Stratford International, infrastructure modifications, design, procurement and project management | Building "over 10 times the size of the Bedford depot" | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | MEASURED |
| 6 | Three Bridges, Crawley (Class 700) | 2015 | Part of **"over £300 million"** invested by Siemens for Three Bridges **and** Hornsey together — not separable per depot | Both depots: buildings, stabling, servicing roads, two carriage washes, wheel lathe, CET, underbridge widening | **Main Facilities Building 256 m × 40 m = 10,240 m²**; whole site 1.4 miles end to end | **5 roads, each a full 12-car train = 60 cars under cover** (one road has 25 kV for testing; Siemens and Rail Engineer give the shed as 256 m, Railway Gazette as 265 m) | 1 heavy maintenance road with **2 bogie drops**; tandem-head underfloor wheel lathe (Hegenscheidt); 2.5 t overhead crane over every road; 12.5 t and 20 t gantry cranes in stores/lathe | **11 stabling roads, 172 cars**; fleet maintained 115 units (60 × 8-car + 55 × 12-car) | MEASURED |
| 7 | Hornsey, London (Class 700) | 2016 rebuild | Same combined **£300m+** programme | As above | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | MEASURED (cost, combined) |
| 8 | Doncaster Carr (Class 800/801/802) | 2016–17 | **£80,000,000** | 11,000 m² maintenance and storage building, two-storey office/workshop/welfare, train wash building, wheel lathe building, underframe cleaning, bio-pit, signalling, OLE, road access | **11,000 m²** main building; site 7 ha (as built) to 13 ha (original planning) | **5 roads** in the main shed; 4 raised maintenance roads with OLE, monorail hoists and platform-level access | **1 lifting road** with Mechan jacks lifting a whole 10-car train; **2 turntables** feeding workshop areas; **3-road equipment drop**; **2 wheel lathes**; 10 roads inside the workshop (Rail Business UK) | **14 external stabling roads**; up to **24 five-car trains** stabled; 65 ECML IEP sets + 19 TPE Class 802 allocated to the depot group; 12½ sets return nightly | MEASURED |
| 9 | Stoke Gifford, Bristol (Class 800) | 2016 | UNAVAILABLE | Built Aug 2012–Mar 2016: ten-car storage maintenance depot, carriage wash building, three new connections to the GWML, 500 m culvert | UNAVAILABLE | ten-car maintenance depot (road count not stated) | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE (cost) |
| 10 | Reading Traincare | 2013–15 | UNAVAILABLE | — | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |
| 11 | Craigentinny, Edinburgh (IEP rebuild) | 2017– | UNAVAILABLE | — | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |
| 12 | Gosforth, Newcastle (Metro) | 2023 | UNAVAILABLE | — | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |

**Derived per-square-metre and per-road rates, modern rail:**

| Depot | Year | Cost per m² | Cost per covered road | Basis |
|---|---|---:|---:|---|
| Three Bridges | 2015 | ≤ £29,297/m² (upper bound: the whole £300m spread over this floor area alone, though it also paid for Hornsey) | ≤ £60m per road (same upper-bound basis) | £300m ÷ 10,240 m²; ÷ 5 roads |
| Doncaster Carr | 2017 | **£7,273/m²** (£80m ÷ 11,000 m²) | **£16,000,000 per road** (£80m ÷ 5 roads) | total building cost only, excluding the separate office/workshop block |
| Temple Mills | 2007 | UNAVAILABLE | UNAVAILABLE | building cost "< half" of £402m but floor area not stated |
| North Pole | 1992 | UNAVAILABLE | **£12,500,000 per road** (£75m ÷ 6 road-equivalents) | project cost ÷ 6 general-service roads |

The Doncaster £7,273/m² is the single most useful modern rail figure in this pass: a stated
capital cost, a stated floor area, a stated road count and a stated fleet, all from one project.
It is 2,200 times the 1901 Manchester tram shed's £3.28/m² in nominal money, which is the scale of
the nominal price path over 116 years and not a real-cost statement.

### 2.2 Steam running sheds, 1853–1958

These are CORPUS (report 9 section 2), repeated here because they are the measured basis for
`OldTrainDepot` and because the scope column matters for the next pass.

| Year | Shed | Roads | Cost | Per road | Notes on scope |
|---|---|---|---:|---:|---|
| 1853 | Malton, NER | 2 | £435 | £218 | plain shed |
| 1853 | Monument Lane, LNWR | 3 (12 engines) | £2,795 | £932 | — |
| 1858 | Monument Lane second shed, LNWR | 6 | £4,524 12s | £754 | — |
| 1870 | Barrow Hill, MR | 24 | £16,445 4s 9d | £685 | roundhouse; 22 tracks, 9 with service pits |
| 1872 | St John's, Northampton, MR | 2 | £4,825 | £2,412 | polychrome brick, clerestory |
| 1874 | St Blazey, CMR | 9 | £16,000 | £1,778 | roundhouse and works |
| 1882 | Scarborough, NER | 15 (11 usable) | £8,369 | £558 | 190 ft × 120 ft = 2,118 m² → £3.95/m² |
| 1898 | Accrington, L&YR | 8 | £38,840 tender / £52,859 final | £4,855 / £6,607 | includes wheel drop, lathe, smithy |
| 1922 | Rowsley, MR/LMS | 24 locomotives | £22,205 11s 8d | £925 | clean contract with stated capacity |
| 1958 | Thornaby, BR | 22-road roundhouse + repair shed | £1,250,000 | £56,818 | complete depot on 70 acres, upper bound |
| 2019 | Scarborough, TPE | 1 road | £7,000,000 | — | modern single-road depot |

Scope 2 for steam sheds, from the corpus evidence: Barrow Hill 9 pitted stalls of 22; Old Oak
Common 12-pit separate lifting and repair shop against 112 stalls; Attock's 1923-24 design paper
gives 2 roads (wheel drop and the adjoining lifting road) for a 90-engine allocation.

### 2.3 Narrow-gauge railway depots

| # | Depot | Year | Scope 1: covered shed | Scope 2: heavy/lifting | Scope 3: fleet | Cost | Grade |
|---|---|---|---|---|---|---|---|
| 1 | Pilton Yard (Barnstaple), Lynton & Barnstaple Railway | 1898 | **2-road locomotive shed**, each road with an inspection pit; the right-hand road ran through the shed into the workshop; a further wide inspection pit outside | 1 turntable (the railway's only one); workshop on one road | 5 locomotives owned | UNAVAILABLE | MEASURED (capacity) |
| 2 | Pilton carriage shed, L&B | 1898 | **2-road stone-built carriage shed**; an open siding between it and the loco shed was later enclosed as a paint shop and additional carriage storage | — | — | UNAVAILABLE | MEASURED |
| 3 | Douglas, Isle of Man Railway | 1873 | locomotive shed plus **3-road corrugated iron carriage shed** (1875); machine shop at the end of the platform | UNAVAILABLE | 3 ft gauge, 46 miles of network at maximum | UNAVAILABLE | MEASURED (roads) |
| 4 | Boston Lodge Works, Festiniog Railway | 1800s | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |
| 5 | Dinas, Welsh Highland Railway | 1922/2010s | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |

`OldTrainDepotNarrow` and `ModernTrainDepotNarrow` therefore rest on a **2-road** measured
standard-gauge-equivalent shed (Pilton) and a **3-road** carriage shed (Douglas). No narrow-gauge
shed cost was found.

### 2.4 Maglev depots

| # | Depot | Year | Scope 1 | Scope 2 | Scope 3 | Cost | Grade |
|---|---|---|---|---|---|---|---|
| 1 | Longyang Road maintenance area, Shanghai Maglev | 2003 | **3 maintenance and/or washing tracks inside a 220 m long maintenance hall** | 1 long-term maintenance track (inspection over several days); dedicated component test benches | **3 trains of 5 sections** in service (layout built for 8-car trains) | UNAVAILABLE | MEASURED |
| 2 | Linimo (Fujigaoka) depot, Japan | 2005 | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |
| 3 | Changsha maglev depot | 2016 | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |
| 4 | Transrapid Emsland test facility | 1984 | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |

The Shanghai hall is the only maglev depot measurement found anywhere in this pass. It confirms
Scope 1 = 3 for a 3-trainset fleet, which is consistent with the pakset's principle that a depot
holds the whole small fleet rather than a share of it.

---

## 3. British road garages: motor bus, trolleybus, electric bus, steam wagon

### 3.1 1905–1961 (CORPUS, report 9 section 4 and report 16 section 3.3)

| Year | Garage | Floor area | Cost | Cost/m² | Scope 1 (covered) | Scope 2 (pits/bays) | Scope 3 (fleet) |
|---|---|---|---:|---:|---|---|---|
| 1926 | Leicester, first portion | 1,450 sq yd (1,212 m²) | £15,786 | £13.02 | first portion of a garage built for later extension | UNAVAILABLE | UNAVAILABLE |
| 1928 | Lincoln | 1,625 m² | £13,987 (buildings) / £21,857 with land and offices | £8.61 | 50 buses; single-storey with pits, wash plant, repair shop | UNAVAILABLE | 50 |
| 1929 | Glasgow, Larkfield | 300 ft × 220 ft (6,132 m²) | £33,400 | £5.45 | UNAVAILABLE | **4 repair bays** | **128 buses** |
| 1929 | Nottingham | 400 ft × 400 ft (14,864 m², disputed: text also says one acre) | about £100,000 | £6.73 | UNAVAILABLE | UNAVAILABLE | about 200 buses and trams |
| 1930 | Leigh Corporation | repair shop 70 ft × 60 ft | UNAVAILABLE | — | — | 4 pits + 2 lubricating pits | 29 vehicles |
| 1932 | Perry Barr, Birmingham | about one acre of floor | UNAVAILABLE | — | UNAVAILABLE | 10 pits | 120 vehicles |
| 1937 | Ravenhill, South Wales Transport | UNAVAILABLE | UNAVAILABLE | — | — | 6 pits, four bays | UNAVAILABLE |
| 1938 | Alperton, London Transport | 27,000 sq ft (2,508 m²) | £40,000 | £15.95 | UNAVAILABLE | UNAVAILABLE | 83 buses |
| 1951 | Aintree, Ribble | UNAVAILABLE | UNAVAILABLE | — | 60 herringbone + 93 in line | 3 workshop pits + 1 inspection pit | 60–93 |
| 1951 | Camberwell (Warner Road), LT | UNAVAILABLE | UNAVAILABLE | — | — | 12 pits (dock block for two garages) | UNAVAILABLE |
| 1952 | Garston, London Transport | UNAVAILABLE | UNAVAILABLE | — | — | 10 pits (5 heavy, 5 secondary overhaul) | 150 buses |
| 1954 | Sandy Lane, Coventry | UNAVAILABLE | £120,000 | — | UNAVAILABLE | UNAVAILABLE | 150 vehicles |
| 1956 | Seacroft, Leeds | 5,238 sq yd (4,380 m²) all buildings | £167,000 | £38.13 | 50 housed | UNAVAILABLE | 50 housed + 48 in parking sheds |
| 1959 | Hatfield, London Transport | UNAVAILABLE | UNAVAILABLE | — | 49 covered | 3 maintenance pits | 65 buses (16 open) |
| 1961 | East Bank Road, Sheffield | UNAVAILABLE | UNAVAILABLE | — | — | 16 ready-access pits | 150 buses |

Measured ratio of repair positions to fleet, road garages: 0.031 (Larkfield), 0.046 (Hatfield),
0.067 (Aintree, Garston), 0.083 (Perry Barr), 0.107 (Sheffield), 0.138 (Leigh).

### 3.2 Modern bus depots and electric conversions, 2000–2024

| # | Depot | Year | Capital cost (nominal) | Scope of the cost | Scope 1 | Scope 2 | Scope 3 |
|---|---|---|---|---|---|---|---|
| 1 | Roundtree Way, Norwich (First Bus) | conversion Jul 2023–Mar 2024 | **£37,200,000** total investment in infrastructure and buses; £14,719,121 DfT ZEBRA + £21,038,479 First Bus; earlier statement £35,757,600 total | 70 electric buses (59 double-deck, 11 single-deck), **57 fast chargers**, removal of diesel infrastructure, grid upgrade | 70 buses | none stated | 70 |
| 2 | Bramley, Leeds (First Bus) | 2023–24 | **£29,000,000** scheme; £12,600,000 ZEBRA grant + £16,400,000 operator | Power charging and infrastructure for 57 electric buses (a third of the Bramley fleet); Heliox 150 kW rapid chargers | 57 electric buses | none stated | 57 electric of ~171 |
| 3 | Cowley / Watlington Road, Oxford (Oxford Bus Company) | 2023–24 | £43,700,000 operator consortium + £32,800,000 government + £6,000,000 county, across 159 buses system-wide | **104 charging points at 150 kW DC**, 8 MW electrical connection, EDF substation | 104 buses | none stated | 104 |
| 4 | Hoeford, Hampshire (First Bus) | 2023–24 | within the £82m First Bus / £63m ZEBRA programme | depot conversion and chargers | 62 electric buses | none stated | 62 |

In every modern case the published figure bundles vehicles with depot infrastructure, so a
**depot-only capital cost is UNAVAILABLE**. The measured component that is separable nowhere is the
charger and grid works; the only figures that isolate depot works are the tram and rail ones in
sections 1 and 2.

### 3.3 Trolleybus depots

**UNAVAILABLE.** Searches for Manchester Rochdale Road (1938), London Transport, Bournemouth and
Bradford trolleybus depots returned no page stating a construction cost, a capacity and a date
together. The `ModernRoadDepotElectric` and `OldRoadDepotElectric` objects therefore still rest on
the motor-bus garage evidence, which is a scope mismatch: a trolleybus depot needed a substation
and overhead-line access but the same shed and pits as a motor-bus garage.

### 3.4 Steam road-wagon garages, 1895–1935

**UNAVAILABLE.** No British steam-wagon depot or garage with a stated capital cost and a stated
number of vehicles was found in this pass or in report 9. `OldRoadDepotSteam`'s capacity of 8
remains an inherited ESTIMATE.

---

## 4. British horse stables

### 4.1 Measured construction costs (CORPUS, report 9 section 6)

| Year | Stable | Horses | Cost | Per horse | Scope notes |
|---|---|---:|---:|---:|---|
| 1889 | Fulham Vestry stables | 44 | £5,158 | £117 | tender for a defined building; includes loft, house and four loose boxes |
| 1895 | Wandsworth District Board of Works stables | 20 | £5,000 (LCC loan) | £250 | whole establishment incl. yard and fittings |

### 4.2 Capacity and the horse-to-vehicle relation

| Year | Stable | Stalls / horses | Loose boxes / forge | Vehicles served | Grade |
|---|---|---:|---|---:|---|
| before 1902 | Hollinwood, Manchester Carriage and Tramways Co. | **267 horse stalls** | UNAVAILABLE | 28 horse-tram cars | CORPUS |
| 1889 | Fulham Vestry | 44 horses | **4 loose boxes** | UNAVAILABLE | CORPUS |
| 1895 | Wandsworth | 20 horses | UNAVAILABLE | UNAVAILABLE | CORPUS |

The measured relations are: **9.5 horses per horse-tram car** (Hollinwood, 267 ÷ 28), and
**£117–£250 per horse** for a municipal stable in 1889–95. No source found states a farrier's or
forge's throughput in horses per day, which is the stable's equivalent of a repair bay, so the
stable class has **no Scope 2 measurement at all**.

### 4.3 Railway cartage and omnibus stables

**UNAVAILABLE.** No railway company cartage stable with a stated cost, stall count and floor area
was found. Searches are listed in section 9.

---

## 5. British boatyards and shipyards

The pakset boatyard object depicts a slipway or graving dock plus workshop buildings plus a crane.
The evidence is therefore collected in three parts: the slip or dock, the covered workshop, and the
modern combined facility.

### 5.1 Slips and covered slips (CORPUS, report 9 section 8)

| Year | Item | Capacity | Cost | Notes |
|---|---|---|---:|---|
| 1832 | Patent slip, small | vessels up to 100 tons | **£450** | Select Committee on Morton's patent; a slip cost about one tenth of a dry dock |
| 1832 | Patent slip, large | vessels up to 800 tons | **£1,900** | same |
| 1841 | Wooden covered slip roof, Pembroke Dockyard | — | **£7,500** | naval dockyard; the cover alone |
| 1928 | Small public quay slipways, Fowey | — | £48–£120 | — |
| 1939 | Fowey slipway extension | 1,200 tons | £1,200 (estimate) | — |

### 5.2 Modern British slipways and shiplifts (MEASURED this pass)

| # | Facility | Year | Cost (nominal) | Capacity | Scope |
|---|---|---|---:|---|---|
| 1 | Fraserburgh Harbour shiplift | 2000 | **£2,500,000** design and construct | fishing vessels **up to 1,070 tonnes**, moved between repair bays | first commercial shiplift in the UK; replaced the existing slipway; includes the lift plant and repair bay arrangement |
| 2 | Macduff Harbour slipway | 2008 | **£3,900,000** (£1,700,000 grant aid + £2,200,000 council capital) | **four vertical-arm boat handling cradles, each 350 tonnes**; widened slipway entrance and repair yard; new haulage carriage and winch in a purpose-built building; portable winch for side movement | whole slipway modernisation at a working shipyard |

Macduff is the closest measured analogue to the pakset boatyard: a slip with four cradles, a repair
yard, a winch house and side-movement plant. Its four cradles are a **Scope 2** count (four vessels
under repair simultaneously) and its capacity is 350 t per cradle.

### 5.3 Victorian and Edwardian steamship repair yards

**UNAVAILABLE.** No British graving dock or dry dock of 1830–1914 with a stated construction cost
and a stated capacity in tonnes or dimensions was found in a readable page. The searches are in
section 9. The pakset's `OldBoatyardSteam` therefore still rests on the 1841 Pembroke covered slip
roof, which is a naval dockyard cover and not a commercial repair yard.

---

## 6. British civil aircraft hangars

### 6.1 Early piston hangars, 1909–1949

| # | Hangar | Year | Cost (nominal) | Floor area | Scope 1: aircraft inside | Notes |
|---|---|---|---:|---|---|---|
| 1 | Grimsby (Waltham) municipal hangar | 1937 | **£2,526** | large gabled steel frame, asbestos | 1 (flying-club storage shed) | CORPUS |
| 2 | RAF standard hangar | 1938 | **£20,000–£30,000** per stand | UNAVAILABLE | 1 aircraft per stand | Hansard 20 July 1938; CORPUS |
| 3 | Croydon, planned large hangar | 1938 | **£120,000** (plan) | UNAVAILABLE | UNAVAILABLE | Hansard 20 July 1938; CORPUS |
| 4 | BOAC Heathrow maintenance base (Owen Williams) | 1940s–50s | UNAVAILABLE | **each of four hangars 102 m × 43 m = 4,386 m²**; engineering hall 264 m × 23.2 m clear spans; total depth 128 m | **each hangar designed to hold two of the largest aircraft in use in the 1950s** | four hangars around a cross-plan workshop block; folding doors 75 ft × 75 ft, 50 tons each |
| 5 | BOAC Heathrow Boeing 747 hangar | built from 1966, in use 1970 | UNAVAILABLE | hangar **106,000 sq ft (9,848 m²)** plus **124,000 sq ft (11,520 m²) ancillary** on four floors | 1 Boeing 747 at a time | roof grid 453 ft span × 275 ft depth, jacked in one piece (the source states both this and the 106,000 sq ft floor, which do not agree; the 106,000 sq ft is the floor area); about one third of total cost was engineering services; about 900 staff per shift |

The BOAC 1940s base is the cleanest early multi-aircraft measurement: **2 aircraft per hangar**,
four hangars, with the workshops in a separate central block.

### 6.2 Modern turbine hangars, 1949–2024

| # | Hangar | Year | Cost (nominal) | Floor area | Scope 1: aircraft inside | Notes |
|---|---|---|---:|---|---|---|
| 1 | Luton, Britannia Airways | 1968 | **£621,000** | 378 ft × 200 ft = **7,023 m²** | UNAVAILABLE | £88/m²; CORPUS |
| 2 | Cardiff, British Airways (Boeing 747 heavy maintenance) | 1994 | **£74,000,000** | **22,000 m² hangar** (double bay + single bay) + **6,000 m² mezzanine** + **15,000 m² support building** + **35,000 m² concrete apron** + ground run pen | **3 bays: 2 aircraft in the double bay, 1 in the single bay** = 3 Boeing 747 simultaneously | each bay equipped with full aircraft access docking, overhead cranage, undercarriage lifting platforms and specialist ground services |

Derived: Cardiff is **£3,364/m²** on the hangar alone (£74m ÷ 22,000 m²), or **£1,721/m²** on
hangar + mezzanine + support building (£74m ÷ 43,000 m²). Both include the apron, run pen, docking
and cranage, so they are upper bounds for the building fabric alone.

### 6.3 The scope difference between the eras

An early hangar held **2 light or piston aircraft** in 4,386 m² (2,193 m² per aircraft) because the
aircraft were small and the hangar was sized for a future larger type. A modern widebody bay holds
**1 Boeing 747 in about 7,300 m²** (22,000 m² ÷ 3 bays). The pakset hangar object holds 1 aircraft,
which matches the modern bay and understates the early hangar by half.

---

## 7. Measured annual building and depot upkeep, £/m²-year

This section exists to replace the withdrawn "1.5–1.75 per cent of capital" formula. It gives
measured annual building maintenance rates per unit of floor area, with staff wages and vehicle
repair excluded by construction (these benchmarks cover fabric, services, decorations and fixed
plant only).

### 7.1 Published benchmarks

| # | Source | Year of the money | Building type | Fabric | Services / M&E | Decorations | **Total** | Grade |
|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | **BCIS life cycle cost data**, published in *PBC Today*, 17 Aug 2018 | 4Q2017 | **Factories** | within £16/m² | within £16/m² | £2/m² | **£18/m²-yr** (maintenance £16 + decoration £2) | MEASURED |
| 2 | **BMI (Building Maintenance Information) 2002-03**, reproduced in Constructing Excellence, *Whole Life Costing*, Table 1 | 2002-03 | **Factories** | £4.00/m² | £5.00/m² | £1.50/m² | **£10.50/m²-yr** | MEASURED |
| 3 | Same table, for comparators | 2002-03 | Offices (air conditioned) | £9.00/m² | £17.50/m² | £2.50/m² | £29.00/m²-yr | MEASURED |
| 4 | Same table, for comparators | 2002-03 | Hospitals, general and acute | £10.00/m² | £13.50/m² | £2.50/m² | £26.00/m²-yr | MEASURED |
| 5 | BCIS data, same PBC table | 4Q2017 | Shops | within £23/m² | within £23/m² | £3/m² | £26/m²-yr | MEASURED |
| 6 | BCIS data, same PBC table | 4Q2017 | Universities | within £31.50/m² | within £31.50/m² | £2.50/m² | £34/m²-yr | MEASURED |
| 7 | BCIS data, same PBC table | 4Q2017 | Hospitals | within £37.50/m² | within £37.50/m² | £3.50/m² | £41/m²-yr | MEASURED |

Notes on scope:

- BCIS's "maintenance" line covers "maintenance and renewal of building fabric and services". The
  PBC table expresses each function as £/100 m² per annum: factories 1,600 maintenance and 200
  decoration per 100 m², that is £16 and £2 per m². The table's other columns (cleaning 1,200,
  utilities 1,850 per 100 m²) are operating costs and are excluded here.
- The BMI 2002-03 factory total of £10.50/m² is the sum of three stated lines (£4.00 + £5.00 +
  £1.50 per m²). It covers fabric maintenance, services maintenance and decorations, and excludes
  cleaning, utilities and administrative costs, which the same table lists separately.
- **The factory row is the right row for a depot.** A running shed, bus garage or hangar is a
  single-storey industrial envelope with fixed plant (pits, cranes, doors, heating, lighting,
  washing plant) and no occupied-office fit-out. The office and hospital rows are given only so
  that a depot with a large administrative block can be bounded above.

### 7.2 Modern measured depot maintenance contracts

These give a contract value for an estate of depots rather than a rate per square metre, because
the contracting notices do not state the floor area of the estate.

| # | Contract | Year | Value (nominal) | Scope | What it supports |
|---|---|---|---:|---|---|
| 1 | **Govia Thameslink Railway, Hard FM Services, Lot 1: Fleet Infrastructure Depots and Sidings Maintenance** (awarded to Hollywell Building Services) | contract concluded 3 Apr 2024 | **£25,000,000** total contract value (initial term plus options of 12 + 12 months) | Reactive maintenance, planned preventative maintenance and statutory inspections at depots and sidings: building fabric, M&E, drainage including interceptors, fall arrest, road sweeping, building inspections, CCTV, fire equipment, platform inspections, lift maintenance, PAT testing, solar panels, fire alarms, LEV/COSHH, HVAC, radiant heating, water systems, sanitary fittings, TM44 | A real all-in depot fabric-and-plant upkeep contract for the Three Bridges / Hornsey / Brighton / Selhurst / Bedford / Cricklewood estate. **Per-depot and per-m² rates UNAVAILABLE**: the notice does not state the term length or the number of sites. |
| 2 | **Transport for Wales**, VINCI Facilities hard FM | running to 2024-25 | not stated | Reactive hard FM at 248 stations, two corporate offices and **two depots**, later extended to planned hard FM and more sites | Confirms the scope of a depot hard-FM contract; **value UNAVAILABLE** |
| 3 | **West Midlands Combined Authority**, transport infrastructure planned and reactive maintenance (bus stations and park-and-ride sites, not depots) | 2026 | **£4,255,801.68** over 1 Sep 2026–31 Mar 2031 (4 yrs 7 months), extension to 2036 | PPM and reactive maintenance of building fabric and M&E plant, PAT testing, helpdesk, semi-skilled operative | A comparator rate for a public-transport building estate: about **£0.93m/year** for the whole portfolio; floor area not stated |

### 7.3 Published industrial-estate service charges (cross-check only)

These are landlord service charges for the **common parts** of an industrial estate, not for the
fabric of a unit. They are recorded because they are measured, published and annual, and because
they bound the estate-level element from below.

| # | Estate | Year | Rate | Scope |
|---|---|---|---:|---|
| 1 | Watford Business Centre, nine warehouses, 164,870 sq ft GIA | year to 31 Mar 2024 | **£0.76/sq ft = £8.18/m²-yr** (£125,597 total) | whole service charge: management, common-part maintenance, insurance |
| 2 | Fence Avenue Industrial Estate, Macclesfield | 2022 | **£1.03/sq ft = £11.09/m²-yr** apportioned to each unit. The whole budget of £41,565 at that rate implies about 40,350 sq ft, so the hard-services lines (M&E contract £6,500 + external fabric repairs £4,000 = £10,500) are about **£0.26/sq ft = £2.80/m²-yr** | management, cleaning, landscaping, M&E contract, external fabric repairs, insurance. The unit areas printed in the schedule sum to less than the area implied by the rate, so this area is DERIVED from the rate and is approximate. |

The hard-services element alone (M&E contract £6,500 + external fabric repairs £4,000) is about
£2.80/m²-yr in 2022 for a light-industrial estate, on the area derived from the estate's own rate.
That is a floor for a depot, because a depot's fixed plant (pits, cranes, lifting jacks, doors,
wash plant) is far heavier than an estate's.

### 7.4 The rates that follow

| Building class | Measured annual upkeep | Year | Use |
|---|---:|---|---|
| Simple industrial envelope, fabric and services | **£10.50/m²-yr** | 2002-03 | lower bound for a plain stabling shed with no plant |
| Industrial envelope, BCIS | **£16/m²-yr maintenance + £2/m²-yr decoration = £18/m²-yr** | 4Q2017 | central rate for a workshop, garage or depot with plant |
| Industrial estate common parts, hard services only | **£2.80/m²-yr** | 2022 | floor, excludes unit fabric |
| Depot estate hard FM, all-in contract | **£25m contract value** | 2024 | scope proof; per-m² rate not derivable |

**The derived capital ratio, as an outcome and not as an input.** BCIS's own capital cost data for
factories, rebased to the North West and last updated 1 November 2025, gives a **mean of £2,323/m²**
and a **median of £1,345/m²** (range £451–£4,705; 7 projects). Dividing the 4Q2017 upkeep rate of
£18/m²-yr by those gives **1.3 per cent of the median** and **0.8 per cent of the mean**. The
comparison mixes a 4Q2017 upkeep rate with 2025 capital data, so it is an order-of-magnitude check
and nothing more. No 2002-03 factory capital figure was found, so the BMI rate cannot be converted
to a ratio at all in this pass; that conversion is `UNAVAILABLE`.

What the exercise does establish is the direction of the rule. The **£/m²-yr rate is the
measurement**; a percentage of capital is the arithmetic consequence of dividing one measured
number by another. That consequence is only valid for the class of building whose capital per m²
was used, and it is not valid for a hangar, a tram shed or a dock, whose capital per m² differs
from a factory's by a factor of three or more.

**Excluded, as instructed**: depot staff wages (charged separately in `staff.tab`), vehicle repair,
fuel, cleaning and utilities. The BCIS and BMI "cleaning" and "utilities" columns are in the source
tables and are deliberately not carried into the rate above.

---

## 8. What the evidence now supports, by depot class

| Class | Capital evidence | Capacity evidence | Weakest point |
|---|---|---|---|
| Tram, old | 8 depots, £5,129–£90,000 (1884–1926); £3.28–3.49/m²; £194–£512/car | 4 depots with whole-fleet pit counts (24, 80, 180, 252) | no old tram depot states Scope 2 separately, because the pits served the whole fleet |
| Tram, modern | 3 projects with separable cost (£10.5m, £13.8m, £18m) | Gogar 8 tram sets covered, 34 total; Queens Road 44 | Nunnery, Therapia Lane, Gosforth unreadable |
| Rail, diesel/electric | 8 projects, £12m–£402m (1955–2017) | Three Bridges 5 roads × 12 cars = 60; Doncaster 5 roads, 14 stabling, 24 five-car; North Pole 6 + 4 roads | per-depot cost of Three Bridges and Hornsey not separable |
| Rail, steam | 11 sheds, £435–£1.25m (1853–1958) | Barrow Hill 22 tracks / 9 pits; Old Oak Common 112 stalls / 12 lifting pits | no shed states repair roads and allocation together |
| Rail, narrow gauge | none | Pilton 2-road loco shed + 2-road carriage shed; Douglas 3-road carriage shed | no cost at all |
| Maglev | none | Shanghai 3 tracks, 3 trainsets | no cost anywhere |
| Road, bus | 14 garages, £13,987–£167,000 (1926–1956); electric conversions £29m–£37.2m (2023-24) | 7 garages with pits and fleet | modern depot-only cost never separated from vehicles |
| Road, trolleybus | none | none | no source found |
| Road, steam wagon | none | none | no source found |
| Stable | 2 stables, £117–£250/horse (1889–95) | Hollinwood 267 stalls for 28 cars | no forge throughput anywhere |
| Boatyard | 5 slips (1832–1939), 2 modern (£2.5m, £3.9m) | Macduff 4 cradles × 350 t; Fraserburgh 1,070 t | no Victorian graving dock cost |
| Hangar | 6 hangars, £2,526–£74m (1937–1994) | BOAC 2 aircraft per hangar; Cardiff 3 × 747 | early hangar cost and capacity never stated together |
| Upkeep | 3 benchmarks, £2.80–£18/m²-yr | — | no per-m² rate for a depot specifically; the factory row is a class analogue |

---

## 9. Searches that found nothing

Recorded so that the same surface is not searched twice. "NO MEASUREMENT" means a page was read
and does not contain the figure; "UNAVAILABLE" means no readable page was found.

| Sought | Searches and sources checked | Result | Route that remains |
|---|---|---|---|
| Nunnery (Sheffield Supertram) depot cost, roads, capacity | Railway Technology project page; Railway Gazette knowledge hub; SYPTE/Stagecoach pages | NO MEASUREMENT: the system cost £240m is given, the depot's share is not | South Yorkshire PTE committee reports; Stagecoach Supertram engineering records |
| Therapia Lane (Croydon Tramlink) depot cost and capacity | Railway Gazette 1997 construction-phase article; TfL and Tramtrack Croydon pages | NO MEASUREMENT | Tramtrack Croydon concession agreement; TfL Board papers 1998-2000 |
| Gosforth (Tyne & Wear Metro) new depot 2023 cost | Nexus, Stadler and Railway Gazette searches | UNAVAILABLE | Nexus Board reports; Stadler press pack |
| Reading Traincare and Craigentinny IEP depot costs | Network Rail, Hitachi, DfT searches | UNAVAILABLE | Network Rail enhancement expenditure records; ORR determinations |
| Stoke Gifford IEP depot cost | VolkerFitzpatrick project page (dates and scope only) | NO MEASUREMENT: no cost on the contractor page | Hitachi Rail Europe accounts; Agility Trains West contract values |
| Hornsey depot cost as a separate figure | Siemens/VolkerFitzpatrick pages | NO MEASUREMENT: only the combined "over £300 million" for Hornsey and Three Bridges | Siemens project accounts |
| Trolleybus depot cost and capacity (Manchester Rochdale Road 1938, LT, Bournemouth, Bradford) | Commercial Motor archive search; Manchester transport histories | UNAVAILABLE | *Commercial Motor* 1937-39 bound volumes; Manchester Libraries tramways committee minutes |
| Steam road-wagon garage or depot with cost and fleet | Trade press and municipal account searches | UNAVAILABLE | Brewery and haulier company records; *The Commercial Motor* 1905-1925 |
| Railway cartage / omnibus stable with cost, stalls and floor area | Railway company record searches | UNAVAILABLE | TNA RAIL class company records; LGOC and railway cartage ledgers |
| Victorian or Edwardian graving dock with cost and capacity | ICE paper searches; dock company histories | UNAVAILABLE | ICE *Minutes of the Proceedings* 1830-1914 (paywalled landing pages); port authority archives |
| Boston Lodge Works and Dinas depot road counts and costs | Festiniog and Welsh Highland official pages | UNAVAILABLE | Ffestiniog Railway archives; WHR Society |
| Linimo, Changsha, Emsland maglev depot costs | Operator and government searches | UNAVAILABLE | Japanese Railway Statistics Annual; Hunan provincial tenders; German Bundestagsdrucksachen |
| BOAC Heathrow hangar construction cost | Hansard 14 Mar 1956 (answer truncated to the agreement, no sum); ICE 1959 and 1971 papers (paywalled) | UNAVAILABLE | ICE Virtual Library purchase of paper 1959/11945; Ministry of Civil Aviation works records at TNA |
| Early municipal aerodrome hangars with cost **and** capacity: Croydon, Heston, Barton, Speke (1920s–30s) | Aerodrome history pages, local authority and flying-club records searched | UNAVAILABLE: no page stating both a hangar's cost and the number of aircraft it held | Local authority aerodrome committee minutes; *Flight* 1925-1939 (archive available but not searched page by page) |
| A depot-specific measured £/m²-yr upkeep rate | BCIS OpX product pages (subscription only); CIBSE Guide M10 2023 (benchmarking method, no numeric table); Network Rail MDU design manual and Life Cycle Cost Manual (no rates) | NO MEASUREMENT: all four describe the method and none publishes the number | BCIS OpX subscription; a TOC or local authority depot estate budget with floor areas |

---

## 10. Sources, with the exact page read

All URLs were fetched and read on 2026-12-07 unless marked CORPUS (read in an earlier pass and
recorded in `New/ai/cost-balancing/`).

### Tram depots

1. Coventry Corporation transport society, "Foleshill Depot" — http://www.cct-society.org.uk/corporation/depots/depots_t01.htm
2. "History of Wallasey Tramways, 1902-1918, Part One" — https://www.historyofwallasey.co.uk/wallasey/Wallasey_Electric_Tramway_(1902-1918)_part_1/index.html
3. Architects of Greater Manchester, "Electric Tram Car Shed, Queens Road, Cheetham Hill" (quoting *Building News* 21 June 1901 p.825 and *The Builder* 7 July 1900 p.16) — https://www.manchestervictorianarchitects.org.uk/buildings/electric-tram-car-shed-queens-road-cheetham-hill
4. National Transport Trust, "Queens Road Tram depot, Manchester" — https://www.nationaltransporttrust.org.uk/heritage-sites/heritage-detail/queens-road-tram-depot---manchester
5. British Trams Online, "Manchester's original Queens Road Depot celebrates 125 years", 15 June 2026 — https://www.britishtramsonline.co.uk/news/?p=63412
6. Ian Semple, "Newlands Depot", quoting *Tramway and Railway World*, 10 March 1910 — https://iansemple.weebly.com/newlands-depot.html
7. LRTA Manchester area news 2010, "Queen's Road Depot Expansion, formal opening", 15 July 2010 — https://www.lrta.info/archive/Manchester/news/n10.html
8. Contracts Finder, "Metrolink Capacity Improvement Programme (MCIP) – Depot Expansion – Phase 1 – Queen's Road Depot Expansion", awarded 14 Oct 2021, £4,753,826.36 — https://www.contractsfinder.service.gov.uk/Notice/d691ac95-4379-46af-a7b8-be47aa389aac
9. Railway Gazette International, "Work begins on £128m Midland Metro expansion project", 22 Mar 2012 — https://www.railwaygazette.com/urban/2012/03/22/work-begins-on-128m-midland-metro-expansion-project/
10. Railway Gazette International, "Midland Metro opens refurbished depot", 6 Feb 2015 — https://www.railwaygazette.com/urban/2015/02/06/midland-metro-opens-refurbished-depot/
11. Railway Technology, "UK's Midland Metro tram depot opens after refurbishment", 10 Feb 2015 (24 vehicles stabling) — https://www.railway-technology.com/news/newsuks-midland-metro-tram-depot-opens-after-refurbishment-4509483/
12. Midland Metro Alliance, "Work started on £43m West Midlands Metro depot expansion", 26 Jan 2023 — https://metroalliance.co.uk/work-started-on-43m-west-midlands-metro-depot-expansion-as-more-new-trams-arrive/
13. VolkerFitzpatrick, "Starr Gate Blackpool Tram Depot" (£18m value) — https://www.volkerfitzpatrick.co.uk/en/projects/starr-gate-blackpool-tram-depot
14. Caunton Engineering, "Blackpool Tramway Starr Gate Depot" (£20m; 66 m spans; 4 high-level + 4 low-level roof units) — https://www.caunton.co.uk/project.aspx?id=213&sector=
15. TheTrams.co.uk, "Nottingham Express Transit: Wilkinson Street depot" — https://www.thetrams.co.uk/net/stops/Wilkinson_Street_depot
16. TheTram.net archive, "Tour of NET Tram Depot and Technical Information" (three roads, jacking to 5 ft) — https://web.archive.org/web/20101101225610/http:/www.thetram.net/about/depot.asp
17. Railway Gazette International, "NET construction in full swing", 1 Jul 2001 (£162m turnkey including depot) — https://www.railwaygazette.com/urban/2001/07/01/net-construction-in-full-swing/
18. Railway Gazette International, "Nottingham Express Transit Phase 2 opens", 25 Aug 2015 (depot doubled) — https://www.railwaygazette.com/urban/2015/08/25/nottingham-express-transit-phase-2-opens/
19. City of Edinburgh Council, "Trams to Granton, BioQuarter & Beyond: Technical Note No. 6 – Future Depot Requirements", July 2025 (68,500 m²; 8 tram sets in the workshop; 34 trams total; 43 m trams) — https://www.edinburgh.gov.uk/downloads/file/38061/tn06-future-depot-requirements-final-2
20. Railway Gazette International, "Edinburgh tramway opens", 30 May 2014 (£776m final cost; 27 trams) — https://www.railwaygazette.com/urban/2014/05/30/edinburgh-tramway-opens/
21. Railway Technology, "Edinburgh Tramway, United Kingdom", 12 Jun 2014 (£220m infrastructure contract) — https://www.railway-technology.com/projects/edinburghlightrail/
22. Railway Technology, "Sheffield Supertram" (£240m system; depot adjacent Nunnery Square) — https://www.railway-technology.com/projects/sheffield-tram/

### Railway depots

23. Kent Rail, "North Pole Depot" (£75m; 6 roads of ¼ mile; 4-road heavy repair; 26 jacks; 2-line bogie drop; lathe shed; opened 11 Nov 1992) — https://kentrail.org.uk/north_pole_depot.htm
24. Hansard, HC Deb 27 June 1990 vol 175 c207W (North Pole depot £75 million, 1989 prices) — https://api.parliament.uk/historic-hansard/written-answers/1990/jun/27/channel-tunnel
25. Hansard, HC Deb 13 Mar 1996 vol 273 cc606-7W (North Pole written-down value £77.5m at 31 Mar 1995) — https://api.parliament.uk/historic-hansard/written-answers/1996/mar/13/channel-tunnel-rail-link
26. Hansard, HL Deb 1 Dec 2004, cols WA9-WA10 (Temple Mills £402m maximum; depot building less than half; Bedford £12m; Virgin Trains near Birmingham £45m; Temple Mills over 10 times Bedford's size) — https://publications.parliament.uk/pa/ld200405/ldhansrd/vo041201/text/41201w02.htm
27. Hansard, HL debate "Temple Mills Maintenance Facilities" (first phase construction cost about £140 million) — https://hansard.parliament.uk/debates/GetDebateAsText/a4c718c3-933b-4c89-9d63-cc033c16acaa
28. *Rail* magazine, "250 staff to be employed at new £80m Doncaster depot", 10 Apr 2017 (11,000 m²; 5 roads; 24 five-car trains; wheel lathe) — https://www.railmagazine.com/news/network/250-staff-to-be-employed-at-new-80m-doncaster-depot
29. Rail Business UK, "Doncaster hub prepares to maintain Azuma fleet", 24 May 2019 (7 ha; 14 external stabling roads; 10 inside workshop; 2 wheel lathes; £80m) — https://www.railbusinessuk.com/news/2019/05/24/doncaster-hub-prepares-to-maintain-azuma-fleet/
30. Rail Engineer, "New Era at Doncaster Carr", 8 Jul 2019 (11,000 m² shed; lifting road with jacks for a 10-car train; 2 turntables; 3-road equipment drop; 13 ha site; £80m) — https://www.railengineer.co.uk/new-era-at-doncaster-carr/
31. VolckerFitzpatrick, "Doncaster Intercity Express depot" (Jul 2014–Mar 2017; 11,000 m²; carved scope) — https://www.volkerfitzpatrick.co.uk/en/projects/doncaster-intercity-express-depot
32. VolkerFitzpatrick, "Stoke Gifford intercity express depot" (Aug 2012–Mar 2016; ten-car depot; three GWML connections; no cost) — https://www.volkerfitzpatrick.co.uk/en/projects/stoke-gifford-intercity-express-depot
33. *Rail* magazine, "Inside Three Bridges", 13 May 2015 (5×12-car shed; 11 stabling roads; 172 vehicles; 2 bogie drops; tandem wheel lathe) — https://www.railmagazine.com/infrastructure/stations/inside-three-bridges
34. Rail Engineer, "The new Thameslink facilities at Three Bridges", 4 Nov 2015 (256 m × 40 m; 5 roads; one heavy maintenance road; 2.5 t cranes) — https://www.railengineer.co.uk/the-new-thameslink-facilities-at-three-bridges/
35. Siemens, "About Three Bridges…" factsheet (5 roads + 11 stabling roads; 256 m × 40 m; 150 staff; cranes; site 1.4 miles) — https://assets.new.siemens.com/siemens/assets/api/uuid:313905de-1d08-46df-9156-2f548714bc30/factsheet-three-bridges-e.pdf
36. VolkerFitzpatrick, "Three Bridges depot opens its doors", 15 Oct 2015 ("over £300 million" for Three Bridges and Hornsey) — https://www.volkerfitzpatrick.co.uk/en/news/three-bridges-depot-opens-its-doors
37. Railway Gazette International, "Predictive maintenance at the heart of Thameslink EMU depot", 15 Oct 2015 (265 m building; 11 sidings; 172 cars; 115 units) — https://www.railwaygazette.com/business/2015/10/15/predictive-maintenance-at-the-heart-of-thameslink-emu-depot/
38. Lynton & Barnstaple Railway, "L&B Map and Locations: Pilton Yard" (2-road loco shed with pits; workshop; turntable; 2-road stone carriage shed) — https://lynton-rail.org.uk/page/lb-map-and-locations
39. National Transport Trust, "Douglas Station, Isle of Man Railway" (3-road corrugated iron carriage shed, 1875) — https://www.nationaltransporttrust.org.uk/heritage-sites/heritage-detail/douglas-station-iom
40. E. Grossert, "Transrapid Shanghai: Construction of the First Commercial Operational Line", *PROMET – Traffic & Transportation* 15(3) 2003, 117-125 (220 m maintenance hall; 3 maintenance/washing tracks; 3 trains) — https://traffic2.fpz.hr/index.php/PROMTT/article/download/2025/903
41. Stellwerksdatenbank, "SMT Shanghai Centralised Control System CCS" (2.4 km branch to the Maintenance Area; three-track hall) — https://stellwerken.info/stw/stw.php?id=30257
42. R. Rampelmann and R. Köhler, "Service experiences Maglev vehicles Shanghai", *Transportation Systems and Technology* 4(3) 2018 (layout built for eight-car trains) — https://journals.eco-vector.com/transsyst/article/view/10427/en_US

### Road garages

43. First Bus, "First Bus completes transformation of Roundtree Way to all-electric bus fleet", 14 Mar 2024 (£37.2m; 70 buses; £14.7m ZEBRA + £22.5m operator) — https://news.firstbus.co.uk/news/first-bus-completes-transformation-of-roundtree-way-to-all-electric-bus-fleet
44. FirstGroup, "Electric transformation of First Bus Leeds depot gets underway", 24 Aug 2023 (£29m; 57 buses; £12.6m ZEBRA + £16.4m operator; Heliox 150 kW) — https://www.firstgroupplc.com/news-and-media/latest-news/2023/24082023.aspx
45. Norfolk County Council, "Electrifying £14.7 million funding will bring 70 zero emission buses to Norwich", 2 Mar 2023 (£35,757,600 total; 57 fast chargers) — https://www.norfolk.gov.uk/article/44287/Electrifying-14.7-million-funding-will-bring-70-zero-emission-buses-to-Norwich
46. The Go-Ahead Group, "The Go-Ahead Group creating world leading electric charging hub in Oxford", 17 Jul 2023 (104 × 150 kW chargers; 8 MW connection; £43.7m operator + £32.8m government + £6m county) — https://www.go-ahead.com/news/the-go-ahead-group-creating-world-leading-electric-charging-hub-in-oxford/
47. First Bus, "York and Norwich set to become first all-electric bus depots outside of London", 2 Mar 2023 (Hoeford 62 buses; £82m operator + £63m ZEBRA programme) — https://news.firstbus.co.uk/news/york-and-norwich-set-to-become-first-all-electric-bus-depots-outside-of-london-after-boosted-zebra-funding

### Boatyards

48. *Construction News*, "Ship shape", 2 Nov 2000 (Fraserburgh shiplift, £2.5m, vessels up to 1,070 tonnes) — https://www.constructionnews.co.uk/sections/news/ship-shape-8-02-11-2000/
49. *The Motorship*, "Macduff gets new slipway", 2 Sep 2008 (£3.9m; four 350-tonne cradles; widened slipway and repair yard; winch building) — https://www.motorship.com/news/general-news/macduff-gets-new-slipway/

### Hangars

50. Structurae record of S. Luke, "Aircraft Maintenance Hangar, Cardiff, Wales", *Structural Engineering International* 4(1) Feb 1994, 4-6 (£74m; 3 bays; 22,000 m² + 6,000 m² mezzanine + 15,000 m² support; 35,000 m² apron; Boeing 747) — https://structurae.net/en/literature/journal-article/aircraft-maintenance-hangar-cardiff-wales
51. National Transport Trust, "Heathrow Maintenance Base" (four hangars, each 102 m × 43 m; each to hold two of the largest 1950s aircraft; engineering hall 264 m; doors 75 ft × 75 ft, 50 tons) — https://www.nationaltransporttrust.org.uk/heritage-sites/heritage-detail/heathrow--maintenance-base
52. "Discussion: Structural aspects of the Boeing 747 hangar for BOAC at Heathrow Airport", *Proc. ICE* 49(4) 1971, 487+ (hangar 106,000 sq ft plus 124,000 sq ft ancillary; about one third of cost was engineering services; about 900 staff per shift; 453 ft span) — https://www.emerald.com/jpric/article-pdf/49/4/487/2782658/iicep_1971_6195.pdf

### Upkeep rates

53. *PBC Today*, "The varying costs of maintaining and operating buildings of different functions" (BCIS life cycle cost data, 4Q2017, £/100 m² per annum by building function) — https://www.pbctoday.co.uk/news/building-control-news/costs-maintaining-operating-buildings/45107/
54. Constructing Excellence, *Whole Life Costing* fact sheet, Table 1 "importance of maintenance and operational costs (based on 2002-3 typical cost figures by BMI)" (factories: fabric £400, services £500, decorations £150 per 100 m² per annum) — https://constructingexcellence.org.uk/wp-content/uploads/2015/03/wholelife.pdf
55. Find a Tender, "Govia Thameslink Railway (GTR) HARD FM SERVICES", award notice 2024/S 000-015773, published 17 May 2024 (Lot 1 Fleet Infrastructure Depots and Sidings Maintenance, £25,000,000; Lot 2 stations and offices, £50,000,000; full scope list) — https://www.find-tender.service.gov.uk/Notice/015773-2024/PDF
56. VINCI Facilities, "Transport for Wales" case study (248 stations, two offices, two depots; hard FM scope) — https://www.vincifacilities.com/downloads/case-studies/transport-for-wales-case-study.pdf
57. Find a Tender, "Transport Infrastructure Planned & Reactive Maintenance", West Midlands Combined Authority, published 7 Sep 2026 (£4,255,801.68, 1 Sep 2026–31 Mar 2031) — https://www.find-tender.service.gov.uk/Notice/084599-2026
58. Lewis Ellis, Watford Business Centre investment brochure (service charge budget to 31 Mar 2024, £125,597 per annum, £0.76/sq ft, 164,870 sq ft GIA) — https://www.lewisellis.co.uk/wp-content/uploads/2022/07/Watford-Business-Park-Brochure-Lewis-Ellis-Final.pdf
59. CBRE, "Service Charge Budget, Fence Avenue Industrial Estate, Macclesfield, 1 Jan–31 Dec 2022" (£1.03/sq ft; hard services £10,500) — https://b8-live-cdn.s3.eu-west-1.amazonaws.com/wp-content/uploads/2022/04/Service-Charge-Budget-YE-Dec-2022.pdf
60. Wigan Council, Local Plan Viability Assessment, Appendix 8 "BCIS Costs" (factories mean £1,345/m², range £451–£4,705, 7 projects, rebased to North West, last updated 1 Nov 2025) — https://www.wigan.gov.uk/Docs/PDF/Council/Consultations/Planning-for-the-future-2040/Appendix/Wigan-Local-Plan-Viability-Assessment-FINAL-Appendix8.pdf

### Consulted and carrying no figure

61. CIBSE, *Guide M10: Maintenance Costs 2023*, section 10 (method and benchmarking categories; no numeric benchmark table in the extract) — https://studylib.net/doc/28625806/cibse-guide-m10
62. Network Rail, Design Manual NR/GN/CIV/400/04 *Maintenance Delivery Units*, March 2021 (whole-life costing requirement; no rates) — https://www.networkrail.co.uk/wp-content/uploads/2021/06/NR_GN_CIV_400_04_Maintenance-Delivery-Units.pdf
63. Network Rail, *Life Cycle Cost Manual* (asset life-cycle profiles; no building rates) — https://safety.networkrail.co.uk/wp-content/uploads/2023/02/Life-Cycle-Cost-Manual.pdf
64. ORR, *PR18 final determination supplementary document: Other single till income*, Oct 2018 (Network Rail depots income £82m a year in CP6, 2017-18 prices, for the whole light-maintenance-depot portfolio; no depot count, so no per-depot rate derivable) — https://www.orr.gov.uk/sites/default/files/om/pr18-final-determination-other-single-till-income.pdf
