---
status: research report (not applied)
prepared: 2026-12-07
scope: staffing evidence for four depot families and one cross-check
---

# Depot staff research, round 5: stables, boatyards, steam-wagon garages, aircraft hangars

**Prepared for**: the depot staffing audit flagged in
`New/ai/cost-balancing/depot-maintenance-capacity-2026-12-07.md` ("Open questions", final bullet) and
in `New/ai/staff-wages/building-staff.md` ("Horse depots and stables", "Water and air depots").

**Status**: research report only. No file under `New/` was edited. Every figure below was read from
a page or PDF that was fetched in full during this pass, except where a row is explicitly marked
`CORPUS` (already recorded in `New/ai/` and not re-fetched). Every claim carries a grade.

---

## 0. How to read this report

### 0.1 The field this report serves

In Simutrans-Extended a depot building's `staff[N]` line declares the number of people **at the
post** — the number at work in the building at one moment — and not the number employed over a week
of turns. The definition, the 6.4-hour game month, the 16-hour active day and the rule that an
establishment taken from a real staff return must be divided by its shift turns are in
`New/ai/staff-wages/building-staff.md` and `New/ai/time-model.md`.

Three consequences control every number in this report:

1. A published figure described as "employing N men", "a workforce of N", "N hands" or "N staff" is
   an **establishment**: the number on the books over the week.
2. A figure described as "the night staff", "the day men", "the shift" or "on duty" is an **on-duty
   headcount**: the number at the post during one turn.
3. A yard or garage that worked a **single day turn** has an on-duty headcount equal to its
   establishment. A yard or garage that worked **two or three turns** has an on-duty headcount of
   roughly the establishment divided by the number of turns.

Most of the Victorian and Edwardian evidence below is single-day-turn day work, so establishment and
on-duty headcount coincide. Horse stables and road garages are the exceptions, and they are treated
separately.

### 0.2 Grades used

| Grade | Meaning |
|---|---|
| **MEASURED** | A number stated in the source: a headcount, a horse count, a slip count, a pit count, a bay count. |
| **DERIVED** | Arithmetic on two or more MEASURED numbers, with the arithmetic shown on the row. |
| **PUBLISHED RATE** | A ratio or rate stated in the source as a rate ("one keeper to every dozen horses"). |
| **CORPUS** | Already recorded in `New/ai/` and not re-fetched in this pass. |
| **UNAVAILABLE** | Sought in this pass and not found in a readable form. |

### 0.3 Terms

- **Establishment** — the number of people employed at a workplace over a week, counting every turn.
- **On-duty headcount** — the number of people at work at the same moment, i.e. one turn's worth.
- **Turn** — one shift. A two-turn workplace runs a day turn and a night turn.
- **Slip** — an inclined track on which a vessel is drawn out of the water on a cradle.
- **Cradle** — the wheeled carriage that carries a vessel up a slip.
- **Graving dock** — a dry dock: an enclosed basin emptied of water so that a vessel sits on blocks.
- **Loose box** — an enclosed stable compartment for one horse, as distinct from an open stall.
- **Cartage** — the collection and delivery of goods by road on behalf of a railway or carrier.

---

## 1. Horse stables: coaching, omnibus, horse-tram and railway cartage

### 1.1 The governing ratios

The sources give the stable ratio in one of two forms: horsekeepers per horse, or men per horse
including the drivers. Both are shown, because they are different quantities and must not be
confused.

| # | Source | Year | Horses served | Stable staff stated | Ratio | Scope | Grade |
|---|---|---|---:|---|---|---|---|
| H1 | John Garwood, *The Million-Peopled City*, ch. 4, quoting London City Mission reports — https://www.victorianlondon.org/publications4/peopled-04.htm | 1853 | 330 (33 omnibuses × 10) | 33 horse-keepers, 11 washers, 5 chaff-cutters, in 8 yards | **1 horsekeeper per 10 horses**; 1 washer per 3 omnibuses; 5 chaff-cutters per 330 horses | Establishment, single long turn (men worked 6 a.m. to after midnight, seven days) | MEASURED |
| H2 | Edmund Yates, *The Business of Pleasure*, ch. 4 (London General Omnibus Company) — https://victorianlondon.org/publications5/business-04.htm | 1879 | 6,000 (600 omnibuses) | "to each is attached a stud of ten horses, under the care of a horsekeeper" | **1 horsekeeper per 10 horses** | Establishment; each horse worked 3–4 hours a day, so the stud was out in relays and the keeper covered the whole active day | PUBLISHED RATE |
| H3 | As H2 | 1879 | 6,000 | 25 farriers, paid £2 a month per stud of ten, i.e. contract shoeing | **1 farrier per 240 horses** | Contract, not on the company's books | MEASURED (count) / DERIVED (ratio) |
| H4 | As H2 | 1879 | 6,000 | 8 veterinary surgeons, paid four guineas a year per stud of ten | **1 veterinary surgeon per 750 horses** | Contract | MEASURED (count) / DERIVED (ratio) |
| H5 | As H2, on the Highbury depot | 1879 | 600 at one depot, 15 acres | "a veterinary surgeon and a farrier, each the servant of the company, being attached to the establishment" | **1 farrier per 600 horses in-house**, plus 1 veterinary surgeon | Establishment, in-house | MEASURED |
| H6 | W. J. Gordon, *The Horse World of London*, ch. 4 (McNamara, mail contractor to the Post Office) — https://www.victorianlondon.org/publications6/horse-04.htm | 1893 | 600 at Finsbury and the local branches | "at every stable there is a keeper to every dozen horses" | **1 keeper per 12 horses** | Establishment | PUBLISHED RATE |
| H7 | W. J. Gordon, *The Horse World of London*, ch. 3 (railway cartage) — https://www.victorianlondon.org/publications6/horse-03.htm | 1893 | — | "The average in the railway service is one man to every three horses; but this includes the driver and the boy, who do not properly belong to the horse department" | **1 man per 3 horses including driver and boy**; DERIVED stable-only share ≈ **1 stableman per 6 horses** if a two-horse van carried one driver and one boy | Establishment over the week; horses worked about 70 hours a week, some 18 hours in a day | PUBLISHED RATE / DERIVED |
| H8 | Medical Officer of Health for Fulham, annual report 1891, p. 65 — https://www.wellcomelibrary.org/moh/report/b19953616/70 | 1889–91 | 21 horses (1889–90), 32 horses (1890–91) | "2 horsekeepers, 2 chaffcutters and stablemen, and 2/3 of watchmen's wages"; separately "Farriers' wages from 25th October, 1889" | **2 horsekeepers for 21–32 horses** (1 per 10.5 to 1 per 16), plus 2 chaff-cutters/stablemen, plus 1 farrier | Establishment of a municipal (Vestry) stable with a farrier's shop on site | MEASURED |

**Reading of the band.** The horsekeeper ratio is stable across 40 years and three operators: one
keeper per 10 to 12 horses. The in-house farrier ratio is not stable: one farrier per 600 horses at
a company which contracted its shoeing, one per 21–32 horses at a small municipal stable which did
its own. The farrier count therefore follows the **decision to shoe in-house**, not the stud size.

### 1.2 Measured trade breakdowns at named stables

These rows exist to show which trades were present at all, and in what proportion, so that a grade
split can be built from evidence rather than assumption.

| # | Stable | Year | Capacity served | Staff by trade | Grade |
|---|---|---|---:|---|---|
| H9 | London General Omnibus Co., Highbury (the company's head depot) | 1879 | 600 horses; 15 acres; 10 districts fed from it | 1 in-house veterinary surgeon, 1 in-house farrier, 1 yard foreman (keeps the horse register), 1 horsekeeper per 10 horses; **separately** a coach-building department of **190 men** at the same site, and a provender depot of **26 men** at Iron-gate Wharf, Paddington | MEASURED |
| H10 | Pickford & Co., Camden Town stables | 1857–1942 | about 270 horses | Stabling on the basement and first floor, fodder and chaff-cutting on the second; the four-storey central service block held the steam engine and boiler in the basement and **the farriery and harness makers' shops on the first floor** | MEASURED (trades present) |
| H11 | London & North Western Railway, Curzon Street goods station | before 1914 | 600 horses (300 by 1933, 70 by 1945) | Base of the LNWR district horse superintendent with a **full-time veterinary surgeon**; three horse groups (cartage, parcels, breaking/training/treatment); infirmary stable block | MEASURED |
| H12 | London & North Western Railway, Camden goods depot | 1849–1900s | 427 horses in 1849; 700–800 at peak; about 6,000 horses nationally by the early 1900s | Four stable blocks of 168 stalls (1854–56), estimated 162 horses; a "Horse Hospital" of 92 stalls (1882–83) extended by 40 (1897) | MEASURED |
| H13 | Manchester Carriage & Tramways Co., in the whole system | 1900 | 515 trams and 5,244 horses in 19 depots organised into 8 divisions | No departmental headcount found (see §6) | MEASURED (fleet) / UNAVAILABLE (staff) |
| H14 | Manchester Carriage & Tramways Co., Rusholme depot | c.1900 | 85 trams and 720 horses on 3.3 acres | Stables behind the car shed | MEASURED (fleet) |
| H15 | Manchester Carriage & Tramways Co., Hollinwood depot | before 1901 | 28 cars; **267 horse stalls**; feed from the Newton Heath granary | — | MEASURED (fleet) |
| H16 | Manchester Carriage & Tramways Co., Ashton-under-Lyne depot | 1881–1903 | 10 trams and **145 horses**, trams on the ground floor, stables and workshops above | — | MEASURED (fleet) |
| H17 | Manchester Carriage Co., Chorlton Road stables | 1871–72 | "nearly 400 horses" on about two acres | Engine house (hay chopped by steam), hay loft, **shoeing forge**, **harness room**, covered omnibus shed 180 ft × 80 ft, manager's house | MEASURED (trades present) |

**Horses per car at a horse-tram depot.** Rusholme 720/85 = 8.5; Ashton 145/10 = 14.5;
Hollinwood 267 stalls for 28 cars = 9.5; system-wide 5,244/515 = 10.2. A horse-tram depot therefore
held roughly **9 to 15 horses per car**, and the staff followed the horses, not the cars.

### 1.3 A correction to the existing corpus

`New/ai/staff-wages/building-staff.md` states, in the section "Horse depots and stables":

> "its Highbury depot of 600 horses had twenty-six men on the strength"

The source says something different. In Yates (H2), the **26 men** are the men at the **provender
depot at Iron-gate Wharf, Paddington**, "each from six A.M., to six P.M." That is a feed-mixing and
distribution depot on the Regent's Canal, not the Highbury horse depot. The Highbury establishment
in the same passage is: 600 horses, one horsekeeper per stud of ten (about 60 keepers), one in-house
veterinary surgeon, one in-house farrier, a yard foreman, and a separate coach-building department
of 190 men.

The corpus sentence therefore understates the Highbury stable by a factor of about two and a half
and attributes to it a workforce belonging to a different building. This should be corrected
whichever way the depot totals are finally set.

### 1.4 What these anchors imply for the four horse stables

The stable sizes are taken from
`New/ai/cost-balancing/depot-maintenance-capacity-2026-12-07.md` (4, 4, 3 and 4 active places;
15–20, 15–20, 12–16 and 20–30 horses).

| Building | Horses | Horsekeepers at 1 per 10–12 | Farrier in-house | Harness / car repair | Foreman | Clerk | Implied on-duty total | Current declared | Direction |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `CoachStable` | 15–20 | 2 | 1 | 1 | 1 | 0–1 | **4–6** | 24 | overstated ≈ 4× |
| `OldTrainDepotHorse` | 15–20 | 2 | 1 | 1 | 1 | 0–1 | **4–6** | 24 | overstated ≈ 4× |
| `OldTrainDepotNarrowHorse` | 12–16 | 1–2 | 1 | 0–1 | 1 | 0 | **3–5** | 24 | overstated ≈ 5× |
| `OldTramDepotHorse` | 20–30 | 2–3 | 1 | 1 (car washer / car repairer) | 1 | 0–1 | **5–7** | 13 | overstated ≈ 2× |

Grade: DERIVED, from the PUBLISHED RATE in H1, H2 and H6 and the MEASURED trade presence in H9–H17.

**The one caution against reading this as a straight cut.** The measured stable ratio is expressed
per horse, and the in-game buildings are sized by loose boxes. A 400 m² stable with four loose boxes
is a small commercial or estate stable; the Highbury-type district depot that supported 600 horses
was a fifteen-acre site. If the depot pass intends `CoachStable` to stand for a district stable of
80–120 horses rather than 15–20, the horsekeeper count becomes 7–12 and the declared 24 moves from
"four times too high" to "about twice too high". The figure that must not survive is 24 for a
15–20-horse stable.

**A second caution.** The horse depots are the only family here where the whole establishment worked
one long turn rather than a shift rota. The 1853 testimony (H1) describes horsekeepers starting at
six or seven in the morning and finishing after midnight, seven days a week; the 1893 mail
contractor's men were on call from four on Sunday afternoon to half past ten the following Sunday.
There is therefore **no shift divisor to apply** to a stable: the on-duty count equals the
establishment. This is the opposite of the railway shed case in `building-staff.md`, where the
establishment is divided by three turns.

---

## 2. Boatyards and ship-repair yards

### 2.1 Wooden boatbuilding and repair yards, 1750–1900

All rows are small British yards with one to three building slips or one patent slip. The Royal
Dockyards are excluded, as instructed.

| # | Yard | Year | Slips / capacity | Headcount and trade split | Establishment or on duty | Grade |
|---|---|---|---:|---|---|---|
| B1 | Seaham Harbour, William Henzell (later Edward and Robert Potts) | 1851 census | one patent slip in the south-west corner of the harbour | **3 men and 9 apprentices** | Establishment | MEASURED |
| B2 | Greenodd, on the Leven, Samuel Schollick | 1851 census | one stone-lined "building slip for coasting vessels" | **11 men, of whom 5 apprentices** | Establishment | MEASURED |
| B3 | Polruan, Butson's yard, Cornwall | 1861 census | boatyard with quay; later a slipway at Brazen Island | **9 men and 3 boys** | Establishment | MEASURED |
| B4 | Polruan, Butson's yard | 1871 census | as B3 | **15 men and 5 boys** | Establishment | MEASURED |
| B5 | Dodbrooke (Kingsbridge), William Date, "Shipwrights Yard" | 1861 census | one yard on the New Quay | **20 men and 20 apprentices** | Establishment | MEASURED |
| B6 | Dodbrooke, William Date | 1881 census | as B5 | **15 men and 5 boys** | Establishment | MEASURED |
| B7 | Aberdeen, Footdee, William Stephen & Sons | 1824 yard diary | one yard; timber yard leased separately | **18 journeymen, 8 apprentices, 2 sawyers, 2 blacksmiths = 30 hands** | Establishment; single day turn | MEASURED |
| B8 | Peel, Isle of Man, Graves | 1864 (letter of condolence, 134 signatories) | two shipbuilding yards (lower and upper) on the Quay, plus a boatbuilding shop, sawmill, timber yard, blacksmith's shop and ropewalk | **21 in the lower shipbuilding yard; 26 in the upper shipbuilding yard; 7 boatbuilders and blockmakers; 7 sawmill; 15 timber yard; 5 blacksmiths; 8 sailmakers; 2 riggers; 23 ropework; 3 coachmen and carters; 8 masons; 9 carpenters = 134** | Establishment, whole firm | MEASURED |
| B9 | Ardrossan, Barr & Shearer | 1854 | old yard, later three building berths plus a graving dock of 1,000 tons and a repair slip of 400 tons | **over 300 men** | Establishment | MEASURED |
| B10 | Ardrossan, same yard | 1860 | as B9 | **100 apprentices and 60 journeymen** | Establishment | MEASURED |

**Reading of B1–B10.** A one-slip or two-slip wooden yard in the nineteenth century employed
**between 12 and 40 hands**: 3 men and 9 apprentices at Seaham, 11 at Greenodd, 12–20 at Polruan,
20–40 at Dodbrooke, 30 at Footdee. The shipbuilding trade content is shipwrights, apprentices,
sawyers and blacksmiths (B7 gives the split exactly), with caulkers appearing in the repair trade
rather than the building trade.

A yard that combined two building yards with a full supporting works — Peel in 1864 — reached 134
people, but only 47 of those were in the two shipbuilding yards; the other 87 were in the timber
yard, sawmill, ropewalk, sail loft, blacksmith's shop, masonry and carpentry that served a
shipbuilding and shipowning business, not a repair yard. **The 134 is not a boatyard headcount** and
must not be used as one.

### 2.2 Victorian and Edwardian steamship repair yards, 2–3 slips or small graving docks

| # | Firm and place | Year | Capacity | Headcount and trade split | Establishment or on duty | Grade |
|---|---|---|---:|---|---|---|
| B11 | E. Hanson & Co., Queen's Dock Repairing Works, Lancefield Street, Glasgow | 1891 | workshops at the Queen's Dock, with "a very large proportion of the firm's employees ... regularly engaged at the Graving Docks" | **"something like 100 hands"**; trades present: smithy, boat-builders' shop, joiners' shop, paint shop, spar sheds, yard and sawmills | Establishment; day work | MEASURED |
| B12 | W. D. Podesta, West Side East Dock Cardiff, with workshops at Penarth and Barry | 1893 | "large sheds and workshops of very large dimensions" | **"from seventy to eighty hands" in busy times**; trades: general ship repairers, spar and mast makers, shipwrights, shipsmiths, brass, copper and tinplate workers | Establishment; day work | MEASURED |
| B13 | Robinson's yard, Cork harbour | c.1860–64 | **two patent slips, each capable of holding a vessel of 500 tons**; steam sawmill; large stores | **about 500 men** in the shipyard, of whom **about 100 shipwrights worked on repairs** and **about 200 worked in the principal metal-working department** on furnaces, forges, punches and cutting machines; **600 men by early 1864** | Establishment | MEASURED |
| B14 | Hickson's yard, Water Street, Cork | mid-1840s | building yard | **about 100 workers** | Establishment | MEASURED |
| B15 | Lecky & Beale, Cork (iron shipbuilding) | 1845 | iron yard | **250 men** | Establishment | MEASURED |
| B16 | Brown's Victoria Dry Dock, Passage West, Cork | 1849–50s | one dry dock "capable of accommodating six vessels of about 250 tons each"; a second dock built in the early 1850s | No headcount; 183 vessels repaired in the ten years to 1850 | UNAVAILABLE (staff) / MEASURED (facility) |
| B17 | John Knight's patent slip, Cork | 1828 | 320 ft long, 120 ft carriage, **500 tons**, two ships accommodated | "it took a few men about an hour to draw a vessel from the water" | MEASURED (facility) |
| B18 | Ardrossan Dry Dock & Shipbuilding Co. | 1913 / 1920 / 1962 | 1913: old yard with three berths; 1920: new South Yard of 22 acres with five berths of 400–500 ft plus the 11-acre North Yard | **under 200 (1913); 2,300 (1920); 146 (1962 on takeover as a repair yard); 180–200 (December 1963)** | Establishment | MEASURED |

**Reading of B11–B18.** A **repair-only** firm with workshops serving several graving docks employed
**70 to 100 hands** (B12, B11). A firm that both built and repaired on two 500-ton slips employed
500–600 (B13), and of that total about 100 were shipwrights on repairs. The trade list at Ardrossan
in the 1920s (managers, foremen, chargehands, timekeepers, office staff, draughtsmen, shipwrights,
caulkers, platers, platers' helpers, riveters, rivet heaters, holders-on, burners, drillers,
boilermakers, blacksmiths, angle iron-smiths, hammermen, coppersmiths, fitters, joiners, millwrights,
patternmakers, painters, riggers, sailmakers, sheet metal workers, electricians, plumbers, laggers,
cranemen, storemen) is the full trade vocabulary of the period and is useful for deciding which
grades belong to `staff[12]`.

The ratio of men to repair berths is **not** published anywhere found. The nearest statement is B13:
500 men on two slips, i.e. 250 men per slip, but that figure includes new construction on the same
slips and cannot be applied to a repair-only yard.

### 2.3 Modern British 2–4 slip and cradle commercial repair yards, 1980–2026

| # | Yard | Year | Facilities | Headcount | Scope of the headcount | Grade |
|---|---|---|---:|---|---|---|
| B19 | Macduff Shipyards, Macduff | 2024 | **modern slipway with 4 hydraulic cradles for vessels up to 30 m × 10 m beam × 350 t displacement**; alongside berths to 40 m; two fabrication halls for new builds to 27 m; engineering workshops; carpenters' workshops | **180** | "directly employs 180 people in Macduff"; the same report states Macduff activity is 180 of the company's 200 direct workforce | MEASURED |
| B20 | Macduff Shipyards group | FY2025 / FY2024 / FY2023 / 2017 | Macduff, Fraserburgh, Buckie | **212 / 216 / 220 / 210**, including 35–40 apprentices | Group establishment; on duty not stated | MEASURED |
| B21 | Macduff Shipyards, Buckie (acquired 2017) | 2017 | boat hoist and dedicated slipways for vessels to 570 t; fabrication hall to 30 m; RNLI paint booth | **20 staff at the Commercial Road site** at the time of the acquisition | Site establishment | MEASURED |
| B22 | Macduff Shipyards, Fraserburgh | 2024 | ship lift with **6 berths** for vessels to 33 m and up to 900 t; dry dock to 66 m × 14 m; shed with engineering and plate cutting | No site headcount found | — | UNAVAILABLE |
| B23 | Parkol Marine Engineering, Whitby and Middlesbrough | 2020s | two yards; Whitby at Eskside Wharf since 1992 | **"over 70 people"** | Company establishment across both yards; began as a five-man repair business in the 1970s | MEASURED |
| B24 | Penzance Dry Dock | 2025 accounts / 2024 press / 2015 press | **one dry dock 75 m × 12 m**; oldest operational tidal dry dock in Europe, 1834 | **18 (2025 accounts; 21 in 2024); "17-strong workforce" (2024); 15 staff (2015)** | Company establishment; single dock | MEASURED |
| B25 | A&P Falmouth | undated directory entry | **three graving docks** to 100,000 dwt (252.8 m, 220.9 m, 172.5 m); machine, fabrication and pipe shops; 400 t press | **350 full-time personnel** | Site establishment | MEASURED |
| B26 | A&P Group (Falmouth, Tyne, Tees) | FY2025 | three yards | **640 average employees** | Group establishment | MEASURED |
| B27 | Sharpness Shipyard and Dry Dock Ltd | undated company-data aggregator entry | dry dock; ship repair, hydraulics, machining, electrical | **4 employees** | Company establishment, per a third-party aggregator, not the company | UNAVAILABLE as an anchor |

**Reading of B19–B27.** The measured modern band runs from 18 people at a single 75 m dock
(B24) through 70 for two yards (B23) and 180 at a four-cradle yard that also builds (B19) to 350 at
three large graving docks (B25). **There is no measured headcount for a repair-only British yard
with four cradles.** Macduff's 180 is the closest facility match — four hydraulic 350-tonne cradles,
exactly the capacity the depot pass used — but Macduff also has two fabrication halls building new
vessels and a carpenters' workshop building traditional wooden boats, so its 180 is a
build-and-repair figure, not a repair figure.

### 2.4 What these anchors imply for the three boatyards

| Building | Type | Slips / berths | Measured anchor | Implied on-duty total | Current declared | Direction |
|---|---|---|---:|---|---:|---:|---|
| `OldBoatyard` | wooden sailing/canal repair, from 1750 | 2 patent slips | 12–40 hands for a one- or two-slip wooden yard (B1–B7); 47 shipwrights across two yards at Peel (B8) | **30–50** | 101 | overstated ≈ 2–3× |
| `OldBoatyardSteam` | iron/steel steamship repair, from 1812 | 3 slip/dock berths | 70–100 hands for a repair-only firm serving graving docks (B11, B12); 100 shipwrights on repairs within a 500-man build-and-repair yard on two slips (B13) | **90–130** | 158 | overstated ≈ 1.2–1.7× |
| `ModernBoatyard` | modern commercial repair, from 1950 | 4 vertical-arm cradles to ~350 t | 180 at Macduff (build **and** repair, same cradle capacity, B19); 18 at one 75 m dock (B24); 70+ across two yards (B23) | **40–90, unmeasured**; the direct facility match is 180 | 51 | inside the unmeasured band; **3.5× below the direct facility match** |

Grades: DERIVED from MEASURED. The `ModernBoatyard` row is the weakest in this report: the only
four-cradle figure available includes new-build work, so neither 51 nor 180 can be called measured
for a repair-only four-cradle yard.

**A note on shift structure.** British ship repair was overwhelmingly **day work with overtime**, not
a three-turn rota. B11, B12 and B13 all describe the establishment and none describes a night turn.
The on-duty headcount therefore equals the establishment for all three boatyards, and no divisor
applies. This is the same convention as the workshops in `building-staff.md` and the opposite of the
running shed.

---

## 3. Steam road-wagon garages and haulage depots, 1900–1935

### 3.1 Measured evidence

The corpus at present records this family as `UNAVAILABLE` (see
`New/ai/cost-balancing/research-depots-2026-12-07.md` §3.4). The following rows close part of that
gap; the staffing gap is closed for one fleet only.

| # | Operator | Year | Fleet | Workshop staff stated | Shift structure | Grade |
|---|---|---|---:|---|---|---|
| S1 | Watney, Combe, Reid & Co., Mortlake brewery | 1921 | **75 motor vehicles: 46 petrol, 24 steam, 5 electric; plus 60 horses** | "The staff of the motor engineering shop at Mortlake consists of a **foreman, six mechanics, four mates, two learners, a works clerk, and one steam and one petrol driver**" = **16 people**, of whom 12 are workshop hands (6 mechanics + 4 mates + 2 learners). Separately "20 men in the coachbuilding department". One further clerk "employed on nothing else but the collection and collation of figures dealing with transport". | Not stated; one shop serves the whole fleet. No night turn mentioned. | MEASURED |
| S2 | London County Council Tramways, Camberwell depot | 1907 | **5 Foden 5-ton steam wagons** (4 in use, 1 spare) | "the wagons being taken in charge by the members of the **night staff**, who clean them, oil up the engine, and carry out the necessary lubrication. The fires are lighted by the **night men**" — no number given | Two turns: drivers by day, night staff by night. Each wagon stood in the shed one week in five, plus a "shed day" once a fortnight for washing out the boiler. | MEASURED (structure) / UNAVAILABLE (count) |
| S3 | Birmingham Public Works Department | 1925 | **19 steam wagons** (5 Aveling & Porter, 7 Foden, 3 Clayton, 4 Yorkshire) plus 2 steam tractors, 26 steam rollers, 4 motor rollers, 4 Ford trucks | "a **night staff** is responsible for keeping them in order, refuelling them and getting steam up for a start at 7.30 a.m. The **night foreman** makes out a duty card for each vehicle"; "the headquarters **works foreman** ... personally inspects the machine and decides whether it should go into dock"; no headcount | Two turns: night staff prepares, drivers work by day from 7.30. Garaging split: "one garage for 12 steamers and another for five", plus "some 20 depots" and a headquarters repairs depot. Each wagon inspected monthly on a Saturday morning with the boiler washed out; complete overhaul every second year if needed. | MEASURED (structure) / UNAVAILABLE (count) |
| S4 | Alley & MacLellan (Sentinel), 134 Grosvenor Road, London SW | 1912 | makers' repair depot | "standing room for **14 to 16 steam wagons**"; "a fitting shop, which is equipped with **an inspection pit** and the necessary tools and appliances for dismantling and re-assembling"; adjoining stores of built-up axles, springs and standard parts | Day work | MEASURED (facility) |
| S5 | Eastern Motor Wagon Co., Buttesland Street, Old Street, London | 1912 | **31 steam wagons** (28 Foden, 1 Straker, 2 Allchin), contract haulage for London breweries | "a good staff of capable men for maintenance purposes"; "our repairs now go so far as retubing our own boilers"; no headcount | Not stated | MEASURED (structure) / UNAVAILABLE (count) |
| S6 | G. Scammell & Nephew, Fashion Street, Spitalfields | 1926 | steam-wagon and boiler repair works | Boilermakers working over a pit with overhead cranes and pneumatic tools; "fireboxes can be renewed in less than a fortnight"; "retube a Foden wagon in a day, fit a new firebox in 14 days, or a new tube plate in two to three days" | Day work | MEASURED (process times) / UNAVAILABLE (count) |
| S7 | Commercial Motor, "The Management, Organisation, and Working Cost of a Public-service Garage" (paper to the Society of Road Traction Engineers) | 1907 | a **29-vehicle** system with 20 buses, 13 in daily service | Staff table ("Form 3") not reproduced in the available text, but the roles are listed: manager and engineer; general foreman over all shop and shed work; night foreman; fitters; one turner with an improver; blacksmith (also re-tyring); tinker; carpenter; day cleaner; **two ignition attendants; two brakesmen; one lamp attendant; body cleaners at about four buses each per night; an engine cleaner at six to seven engines per night**; a handyman; a gate office combining timekeeper and storekeeper | Two turns: day repair staff and night shed staff | MEASURED (roles) / DERIVED (counts, see below) |
| S8 | Commercial Motor, "Garages and Repairs to Steam Wagons" | 1920 | — | "there is not one garage mechanic in a thousand who knows the first thing about steamers"; recommends a separate shop for steam wagons and, for an agent, "at least one really good mechanic" visiting customers | — | Commentary only; no measurement, no grade |

### 3.2 Measured ratios

| Ratio | Value | Source | Grade |
|---|---:|---|---|
| Workshop hands per vehicle maintained (steam + petrol + electric, brewery fleet) | 12 workshop hands for 75 vehicles = **0.16 per vehicle** | S1 | DERIVED |
| Mechanics per steam wagon if the whole shop is charged to the 24 steamers | 6 mechanics / 24 steamers = **1 mechanic per 4 steamers**, plus 4 mates and 2 learners | S1 | DERIVED |
| Workshop posts per bus at a 1905 motor-bus garage | 19 workshop posts across two turns for 35 buses = **0.54 per bus** | `New/ai/staff-wages/building-staff.md`, Peckham 1905 — https://archive.commercialmotor.com/article/9th-november-1905/7/public-service-garages | CORPUS |
| Night body cleaners | **1 per 4 buses per night** | S7 | PUBLISHED RATE |
| Night engine cleaners | **1 per 6–7 engines per night** | S7 | PUBLISHED RATE |

### 3.3 What these anchors imply for `OldRoadDepotSteam`

`OldRoadDepotSteam` is 1,100 m² with **4 repair pits**, anchored on the Leigh Corporation 1930 repair
shop of 70 ft × 60 ft with 4 pits and 2 lubricating pits serving **29 vehicles**. Current declaration:
45 on duty, of which 30 are `staff[12]`.

| Basis | Workshop hands for ~29 vehicles | Plus steam-specific boiler trade | Workshop total | Plus foreman, clerk/storekeeper, night washers | Total |
|---|---:|---:|---:|---:|---:|
| Watney 1921 rate (0.16 per vehicle) | 5 | +2 to +4 boilermaker/boiler-washer | 7–9 | +1 foreman, +1 clerk, +3 night cleaners | **12–14** |
| Peckham 1905 rate (0.54 per vehicle) | 16 | +2 to +4 | 18–20 | +1 foreman, +1 clerk, +3 night cleaners | **23–25** |
| Current declaration | — | — | **30** | **15** | **45** |

Grade: DERIVED. The directly comparable measured figure is Peckham's 19 workshop posts for 35
buses; steam adds a boiler trade that a petrol bus garage did not have, but the two measured
operators (S1, S7) both ran leaner than the current declaration.

**Direction.** `OldRoadDepotSteam` at 30 workshop staff for four pits is **7.5 workshop staff per
pit**. The measured comparison is a rate per vehicle, not per pit, because **the number of pits at
Peckham is not recorded**: Peckham ran 19 workshop posts across two turns for 35 buses, which is
**0.54 per bus**, and the Watney shop ran 12 workshop hands for 75 vehicles, which is **0.16 per
vehicle**. On 29 vehicles those rates give 16 and 5 workshop hands respectively. The current 30 is
at or above the top of the plausible band and the 45 total is **1.8–3.5× the derived band**.

**The specific steam-wagon labour that does not exist at a motor-bus garage**, and which justifies a
floor above the petrol rate:

- Boiler washout and scaling: Birmingham washed out every boiler monthly on a Saturday morning; the
  LCC gave each wagon a "shed day" once a fortnight for washing out the boiler (S2, S3).
- Retubing and firebox renewal: a day to retube a Foden, 14 days for a firebox, 2–3 days for a tube
  plate, all done in-house by Scammell with boilermakers over a pit (S6); the Eastern Motor Wagon Co.
  retubed its own boilers (S5).
- Fire lighting and steam raising before the day turn: LCC's night men lit the fires; Birmingham's
  night staff got steam up for 7.30 a.m. (S2, S3).

---

## 4. Aircraft maintenance hangars: verification check

### 4.1 Measured evidence

| # | Facility | Year | Bays and aircraft | Headcount | Shift structure | Grade |
|---|---|---|---:|---|---|---|
| A1 | British Airways Maintenance Cardiff (BAMC) / British Airways Engineering Wales | 2025 gender pay gap report | 22,000 m² hangar; **three bays plus two "nose-in" positions**, i.e. **five aircraft at one time**; 15,000 m² of workshops, offices and stores; 35,000 m² apron | **453 employees** (company); 385 in 2022 | "24-7 operations" (Arup); day shift and night shift evidenced by the night shift arriving at 5 p.m. | MEASURED |
| A2 | As A1, hangar floor staff | 2024 company feature | as A1 | "the engineers, technicians and mechanics here in Cardiff — some **440** overall-clad experts" | Two turns | MEASURED |
| A3 | As A1, earlier | 2013 press | as A1 | "**more than 650 people**" | — | MEASURED |
| A4 | BOAC Boeing 747 hangar, Heathrow | 1971 (paper; hangar built 1966–70) | **one 747**; hangar 106,000 sq ft, ancillary accommodation 124,000 sq ft on four floors along three sides | "a large shift working **staff of about 900 men**" | **Shift working**; the paper speaks of "a large shift working staff" | MEASURED |
| A5 | BOAC maintenance base, Heathrow | 1950s | **four hangars, each 102 m × 43 m**, each designed to hold two of the largest aircraft in use in the 1950s; a separate 264 m engineering hall between the front and back pairs | No headcount on the page fetched | — | MEASURED (facility) / UNAVAILABLE (staff) |

### 4.2 Derived per-aircraft rates

| Rate | Arithmetic | Value | Grade |
|---|---|---:|---|
| BAMC on-duty headcount per shift | 453 employees ÷ 2 turns | ≈ **225 at the post per shift** | DERIVED |
| BAMC hangar-floor staff per shift | 440 ÷ 2 | ≈ **220 at the post per shift** | DERIVED |
| BAMC hangar-floor staff per aircraft, per shift | 220 ÷ 5 aircraft | ≈ **44 per aircraft per shift** | DERIVED |
| BOAC 747 hangar, per aircraft, per shift | 900 ÷ 1 aircraft | **900 per aircraft per shift** | DERIVED |

### 4.3 What these anchors imply for the two hangars

| Building | Bays | Measured anchor | Implied on-duty total | Current declared | Direction |
|---|---:|---|---:|---:|---|
| `AirHangarOld` (2,500 m², from 1909) | 2 piston-aircraft bays | No direct headcount for a 1930s–1950s two-aircraft hangar was found. BAMC per-aircraft rate (44 at the post per aircraft per shift) gives 88 for two bays. | **≈ 88, from a much later widebody facility** | 78 | roughly coherent with the BAMC per-aircraft rate; the comparison crosses 60 years and a piston/jet boundary |
| `AirHangarModern` (7,000 m², from 1949) | 3 jet bays | BAMC: 44 at the post per aircraft per shift, five aircraft → 220. Three bays at the same rate → 132. | **≈ 132** | 80 | understated ≈ 1.7× |

Grades: DERIVED. Both comparisons are qualified by **depth of check**. BAMC performs C checks (6–7
days) and D checks (up to 25 days, aircraft "virtually dismantled"), and the BOAC hangar was built
for the overhaul of a 747 on intercontinental routes. An in-game hangar that represents routine
maintenance between flights would carry fewer people per bay than either.

### 4.4 Two provenance problems found in the existing corpus

1. **The "5,000 workers in 1958" figure.** `New/ai/staff-wages/building-staff.md` states that a BOAC
   hangar at Heathrow "held two of the largest aircraft in use inside a base of over 5,000 workers in
   1958", citing https://www.nationaltransporttrust.org.uk/heritage-sites/heritage-detail/heathrow--maintenance-base .
   That page was fetched in full during this pass. **It does not contain the figure 5,000, does not
   mention 1958, and gives no headcount at all.** The page does confirm four hangars of 102 m × 43 m,
   each designed to hold two of the largest aircraft in use in the 1950s, and the 264 m engineering
   hall. The 5,000 figure needs a different citation or must be removed.

2. **The 1971 "900 men per shift" figure is sound.** The Institution of Civil Engineers discussion
   printed at
   https://www.emerald.com/jpric/article-pdf/49/4/487/2782658/iicep_1971_6195.pdf
   contains, at paragraph 124: "This hangar is a sophisticated industrial building comprising all
   these supporting requirements, in addition to satisfying the welfare of a large shift working
   staff of about 900 men". The scope is one 747 hangar with 106,000 sq ft of hangar floor and
   124,000 sq ft of ancillary accommodation, and the 900 is a **per-shift** figure for the hangar
   including its built-in workshops, stores and offices.

---

## 5. Consolidated implications

All rows are proposals for the owning session to verify; a subagent's figure is a proposal, not
evidence. Each implied band is the arithmetic of §1.4, §2.4, §3.3 and §4.3.

| Building | Current total | Current `staff[12]` | Implied on-duty band | Implied `staff[12]` | Direction | Confidence |
|---|---:|---:|---:|---:|---|---|
| `CoachStable` | 24 | 6 | 4–6 | 2–3 | reduce ≈ 4× | high (ratio is firm) |
| `OldTrainDepotHorse` | 24 | 6 | 4–6 | 2–3 | reduce ≈ 4× | high |
| `OldTrainDepotNarrowHorse` | 24 | 6 | 3–5 | 1–2 | reduce ≈ 5× | high |
| `OldTramDepotHorse` | 13 | 4 | 5–7 | 2–3 | reduce ≈ 2× | medium |
| `OldBoatyard` | 101 | 65 | 30–50 | 20–32 | reduce ≈ 2–3× | medium |
| `OldBoatyardSteam` | 158 | 110 | 90–130 | 65–90 | reduce ≈ 1.2–1.7× | medium |
| `ModernBoatyard` | 51 | 36 | 40–90 (no repair-only measurement) | 28–60 | leave; the direct facility match (Macduff, 180) is 3.5× higher | low |
| `OldRoadDepotSteam` | 45 | 30 | 12–25 | 7–20 | reduce ≈ 2–3× | medium |
| `AirHangarOld` | 78 | 58 | ≈ 88 (BAMC per-aircraft rate) | ≈ 50 | leave | low |
| `AirHangarModern` | 80 | 60 | ≈ 132 (BAMC per-aircraft rate) | ≈ 75 | raise ≈ 1.7× or leave with a recorded exception | low |

### 5.1 Grade splits implied by the evidence

The evidence fixes `staff[4]` and `staff[12]` far better than it fixes `staff[14]`, `staff[17]` and
`staff[18]`. The measured trade lists (B18, H9, H17, S1) show that a foreman is present in every
case, that a clerk or storekeeper is present in most, and that a separate manager appears only at a
site of system scale (the LNWR district horse superintendent, the LGOC head depot, the Watney motor
engineer, the BAMC director of maintenance). **Small depots in this pakset should generally carry
`staff[18]=0` and a working foreman in `staff[17]=1`**, which the existing values already do.

---

## 6. Searches that found nothing

Each line records a question that was searched and the reason no measurement was recorded.

1. **A departmental headcount for the Manchester Carriage & Tramways Company.** Four searches
   returned the fleet (515 trams, 5,244 horses, 19 depots), the depot capacities (Rusholme 85 trams
   and 720 horses; Hollinwood 28 cars and 267 stalls; Ashton 10 trams and 145 horses; Chorlton Road
   ~400 horses) and the valuation settlement of about £335,000, but no statement of how many
   stablemen, farriers, harness-makers or car-builders the company employed. The Gray (1977) history
   is cited by every secondary page but is not online.
2. **A departmental headcount for a large horse-tram operator's stable department** (Glasgow
   Tramway & Omnibus Co. 1894, Glasgow Corporation Tramways 1894, Edinburgh Street Tramways,
   Liverpool, London United Tramways). Glasgow's 3,000 horses and nine depots are documented; the
   stable staff are not.
3. **A railway cartage stable staff return with numbers.** The National Archives catalogue
   (RAIL 491/971–972 "St Pancras, carting, stable and market staff"; RAIL 410/1843 Goods Department
   salaried register; the LNWR Society staff guide at
   https://lnwrs.org.uk/wp-content/uploads/2023/08/Staff-History-Guide.pdf) confirms that the
   registers survive and lists the trades, but no page publishes a count against a horse population.
4. **A published headcount for a British steam-wagon garage or municipal steam-wagon depot.** Six
   Commercial Motor articles and two municipal descriptions were read. Three state the night staff
   exists (LCC 1907, Birmingham 1925, Watney 1921) and none gives a number except Watney, whose 16
   covers 75 mixed vehicles rather than a steam-only fleet.
5. **A trade-by-trade headcount at a canal or coastal wooden repair yard with a patent slip.** The
   census "employing N men" entries (Henzell, Schollick, Butson, Date) give totals and sometimes an
   apprentice count; none gives a caulker/shipwright/sawyer split except Aberdeen Footdee 1824
   (B7) and Peel 1864 (B8).
6. **A headcount for a repair-only modern British yard with four cradles.** Macduff's four-cradle
   slipway headcount (180) includes two fabrication halls building new vessels. No repair-only
   four-cradle yard publishes a headcount.
7. **Fraserburgh site headcount.** The facilities (six-berth ship lift to 900 t; 66 m dry dock) are
   published; the staff at that site are not.
8. **A headcount for a 1930s–1950s British piston-aircraft maintenance hangar** (Imperial Airways
   Croydon, BOAC Heathrow 1940s–50s, BEA Engineering Base Heathrow). The BOAC Heathrow hangar
   dimensions are published; the base headcount is not, and the "over 5,000 workers in 1958" figure
   in the corpus could not be located on the page cited for it.
9. **A second modern narrow-body MRO hangar headcount** (Luton Britannia, Monarch, Storm Aviation,
   Caerdav). BAMC is the only British hangar for which a current, primary-source headcount was
   found.
10. **Capital-proportional or per-pit staffing rates for steam-wagon garages in the Board of Trade
    or Ministry of Labour returns.** No such return was found online.

---

## 7. Sources read in full during this pass

| # | Title | Year | URL | Used for |
|---|---|---|---|---|
| 1 | John Garwood, *The Million-Peopled City*, ch. 4, "The London Omnibus Man" | 1853 | https://www.victorianlondon.org/publications4/peopled-04.htm | H1 |
| 2 | Edmund Yates, *The Business of Pleasure*, ch. 4, "Riding London: Of Omnibuses" | 1879 | https://victorianlondon.org/publications5/business-04.htm | H2–H5, H9, §1.3 |
| 3 | W. J. Gordon, *The Horse World of London*, ch. 3, "The Carrier's Horse" | 1893 | https://www.victorianlondon.org/publications6/horse-03.htm | H7 |
| 4 | W. J. Gordon, *The Horse World of London*, ch. 4, "The Post-Office Horse" | 1893 | https://www.victorianlondon.org/publications6/horse-04.htm | H6 |
| 5 | Medical Officer of Health for Fulham, annual report, p. 65 | 1891 | https://www.wellcomelibrary.org/moh/report/b19953616/70 | H8 |
| 6 | National Transport Trust, "Pickford's Stables: a remarkable but forgotten stables complex" | undated | https://www.nationaltransporttrust.org.uk/images/pdf_documents/A_remarkable_but_forgotten_stables_complex_30_Jan.pdf | H10 |
| 7 | Warwickshire Railways, "Curzon Street Goods Station" (LNWR), quoting Richard Foster | undated | https://www.warwickshirerailways.com/lms/lnwrcs2142.htm | H11 |
| 8 | Historic England, list entry 1258100, "Horse Hospital ... Camden Goods Depot" | undated | https://historicengland.org.uk/listing/the-list/list-entry/1258100 | H12 |
| 9 | Wikipedia, "Manchester Carriage and Tramways Company", citing Gray (1977) | 2026 revision | https://en.wikipedia.org/wiki/Manchester_Carriage_and_Tramways_Company | H13 |
| 10 | Rusholme & Victoria Park Archive, "A Tour of Wilmslow Road", quoting Gray (1977) | undated | https://rusholmearchive.org/a-tour-of-wilmslow-road | H14 |
| 11 | LTH Library, *Oldham Corporation Transport* (Colin Reeve), quoting the MC&TCo Hollinwood depot | 2012 | https://www.lthlibrary.org.uk/library/MDS/Oldham.pdf | H15 |
| 12 | British Trams Online, "Still Standing! Ashton-under-Lyne Horse Tram Depot" | 2020 | https://www.britishtramsonline.co.uk/news/?p=32092 | H16 |
| 13 | Architects of Greater Manchester, "Stabling etc Chorlton Road", quoting *Manchester City News* 20 Jan 1872 | 1872 | https://manchestervictorianarchitects.org.uk/buildings/stabling-etc-chorlton-road | H17 |
| 14 | R. W. Swift, "The Wearside Ship Building Businesses Associated with the Name Potts" | 2016 | https://www.searlecanada.org/sunderland/images17/PottsStudyBillSwiftOct172016.pdf | B1 |
| 15 | Barbara Hind, "Greenodd Industries", Enmoor Heritage Project | undated | https://www.enmoheritageproject.org.uk/images/research/greenodd/greenodd-industries.pdf | B2 |
| 16 | W. W. Johnston, "The Butsons of Polruan, Ship Builders from 1839 to 1875" | undated | https://www.wwjohnston.net/famhist/early-butson/bodinnick/Butson%20history%20in%20Polruan.pdf | B3, B4 |
| 17 | Kingsbridge Estuary U3A Local History Group, "William Date, Shipwrights Yard and the Fruit Schooners" | 2013 | https://docslib.org/doc/4540258/william-date-shipwrights-yard-and-the-fruit-schooners-kingsbridge-estuary-u3a-local-history-group-meeting-16th-october-2013 | B5, B6 |
| 18 | *A Shipbuilding History 1750–1932* (Alexander Stephen and Sons), ch. 1 | 1932 | https://www.gracesguide.co.uk/A_Shipbuilding_History._1750-1932_(Alexander_Stephen_and_Sons):_Chapter_1 | B7 |
| 19 | Ruth Serjeant, "The Graves Family of Peel", *Proc. IoM Natural History & Antiquarian Society* VI(4) | undated | https://www.isle-of-man.com/manxnotebook/iomnhas/v064p509.htm | B8 |
| 20 | Catriona Levy and Ardrossan Local History Workshop, *Ardrossan Shipyards: Struggle for Survival 1825–1983* | 1983 | https://www.gla.ac.uk/media/Media_414000_smxx.pdf | B9, B10, B18 |
| 21 | *Glasgow West Address* (1891), "E. Hanson & Co., Ship Repairers" | 1891 | http://glasgowwestaddress.co.uk/1891_Book/Hanson_E_&_Co.htm | B11 |
| 22 | Penarth Dock heritage site, quoting *Ports of the Bristol Channel* (1893), "W. D. Podesta" | 1893 | http://penarth-dock.org.uk/07_13_140.html | B12 |
| 23 | Colman O'Mahony, "Shipbuilding and repairing in nineteenth-century Cork", *JCHAS* 94 (1989) | 1989 | https://corkhist.ie/wp-content/uploads/jfiles/1989/b1989-007.pdf | B13–B17 |
| 24 | MKA Economics for Aberdeenshire Council, *Macduff Harbour Economic Development Plan*, Appendix 5 | 2024 | https://aberdeenshire.moderngov.co.uk/documents/s27299/Appendix%205%20Macduff%20Harbour%20Economic%20Development%20Plan%20Report.pdf | B19, B22 |
| 25 | Macduff Shipyards, "Facilities" | undated | https://www.macduffshipyards.co.uk/divisions/macduff-shipyards/facilities | B19–B22 |
| 26 | Macduff Shipyards, "Macduff Shipyards" division page | undated | https://www.macduffshipyards.co.uk/divisions/macduff-shipyards/ | B20 |
| 27 | *Press and Journal*, "New vessels steer Macduff Shipyards' profit on a strong course" | 2025 | https://www.pressandjournal.co.uk/fp/business/local/6880952/macduff-shipyards-financial-results-aberdeenshire/ | B20 |
| 28 | *Press and Journal*, "Work on five vessels boosts profits at Macduff Shipyards" | 2023 | https://www.pressandjournal.co.uk/fp/news/aberdeen-aberdeenshire/6272672/work-on-five-vessels-boosts-profits-at-macduff-shipyards/ | B20 |
| 29 | Moray Council, "Macduff Shipyards acquire disused Buckie Shipyard" | 2017 | https://newsroom.moray.gov.uk/news/macduff-shipyards-acquire-disused-buckie-shipyard-from-moray-council | B21 |
| 30 | Parkol Marine Engineering, "About Us" | undated | https://parkol.co.uk/about/ | B23 |
| 31 | Isles of Scilly Steamship Group, "Steamship Group to invest £200,000 in Penzance Dry Dock" | 2015 | https://islesofscillysteamshipgroup.co.uk/corporate/latest-news/steamship-group-to-invest-200000-in-penzance-dry-dock/ | B24 |
| 32 | *Business Cornwall*, "Penzance Dry Dock investment" | 2024 | https://businesscornwall.co.uk/news-by-location/penzance-business-news/2024/12/penzance-dry-dock-investment/ | B24 |
| 33 | Companies in the UK, "Penzance Dry Dock (2009) Limited" (2025 accounts) | 2025 | https://www.companiesintheuk.co.uk/ltd/penzance-dry-dock-(2009) | B24 |
| 34 | Ship2yard, "A&P Falmouth Ltd" | undated | https://www.ship2yard.com/yard.php?idy=8023 | B25 |
| 35 | The Accounts, "A&P Group Limited" (FY2025) | 2025 | https://theaccounts.uk/company/05832836/a-p-group-limited/ | B26 |
| 36 | *The Commercial Motor*, "Road Motor Beats Rail for Beer Transport" (Watney, Combe, Reid) | 15 Mar 1921 | https://archive.commercialmotor.com/article/15th-march-1921/15/road-motor-beats-ri-for-beer-transport | S1 |
| 37 | *The Commercial Motor*, "Steam Wagons in the Service of the L.C.C." | 12 Dec 1907 | https://archive.commercialmotor.com/article/12th-december-1907/2/steam-wagons-in-the-service-of-the-lcc | S2 |
| 38 | *The Commercial Motor*, "Birmingham's Municipal Enterprises" | 10 Feb 1925 | https://archive.commercialmotor.com/article/10th-february-1925/25/birminghams-municipal-enterprises | S3 |
| 39 | *The Commercial Motor*, "Alley and MacLellan Developments" (Sentinel depot) | 3 Oct 1912 | https://archive.commercialmotor.com/article/3rd-october-1912/6/alley-and-maclellan-developments | S4 |
| 40 | *The Commercial Motor*, "The Eastern Motor Wagon Co., Ltd." | 24 Oct 1912 | https://archive.commercialmotor.com/article/24th-october-1912/7/the-eastern-motor-wagon-co-ltd | S5 |
| 41 | *The Commercial Motor*, "Speedy Repair of Steam Wagon Boilers" (G. Scammell) | 28 Sep 1926 | https://archive.commercialmotor.com/article/28th-september-1926/60/speedy-repair-of-steam-wagon-boilers | S6 |
| 42 | *The Commercial Motor*, "Society of Road Traction Engineers: The Management, Organisation and Working Cost of a Public-service Garage" | 12 Dec 1907 | https://archive.commercialmotor.com/article/12th-december-1907/25/society-of-road-traction-engineers | S7 |
| 43 | *The Commercial Motor*, "Garages and Repairs to Steam Wagons" | 5 Oct 1920 | https://archive.commercialmotor.com/article/5th-october-1920/29/garages-and-repairs-to-steam-wagons | S8 |
| 44 | *The Commercial Motor*, "The Ideal Garage for the Steam Wagon" | 8 Sep 1925 | https://archive.commercialmotor.com/article/8th-september-1925/17/-the-ideal-garage-he-steam-wagon | §3 context |
| 45 | British Airways Maintenance Cardiff Ltd, Gender Pay Gap Report 2025 | 2026 | https://ba.scene7.com/is/content/ba/british-airways/en/documents/customer-facing-documents/legal/gender-and-ethnicity-pay-gap-reports/2025/british-airways-maintenance-cardiff-gender-pay-gap-report-2025-published-2026.pdf | A1 |
| 46 | British Airways Maintenance Cardiff, Gender Pay Gap Report 2023 (2022 data) | 2023 | https://www.britishairways.com/cms/global/pdfs/information/about-ba/British-Airways-Maintenance-Cardiff-Gender-Pay-Gap-Report-2023.pdf | A1 (385) |
| 47 | International Federation of Airworthiness, "BA – The Club – A day in the life of our line engineers" | 2024 | https://ifairworthy.com/ba-the-club-a-day-in-the-life-of-our-line-engineers/ | A1, A2 |
| 48 | Arup, "British Airways Engineering Wales" | undated | https://www.arup.com/en-us/projects/british-airways-engineering-wales/ | A1 (24-7, dimensions, bays) |
| 49 | *Wales Online*, "Chief flies in to mark BA milestone" | 2013 | https://www.walesonline.co.uk/business/business-news/chief-flies-mark-ba-milestone-2173125 | A3 |
| 50 | K. J. Joyner, Z. S. Makowski, R. G. Taylor, "Structural aspects of the Boeing 747 hangar for BOAC at Heathrow Airport", *Proc. ICE* 49(4) 1971, discussion | 1971 | https://www.emerald.com/jpric/article-pdf/49/4/487/2782658/iicep_1971_6195.pdf | A4, §4.4 |
| 51 | National Transport Trust, "Heathrow Maintenance Base" | undated | https://www.nationaltransporttrust.org.uk/heritage-sites/heritage-detail/heathrow--maintenance-base | A5, §4.4 |
| 52 | British Airways Engineering, capability brochure (BAMC three 777/747 bays plus two nose-in) | 2011 | https://www.britishairways.com/baemro/assets/download/BA_Engineering.pdf | A1 (bay count) |
| 53 | The National Archives, "Railway workers" research guide; LNWR Society, *Staff History Guide* | undated / 2023 | https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/railway-workers/ ; https://lnwrs.org.uk/wp-content/uploads/2023/08/Staff-History-Guide.pdf | §6.3 |
| 54 | TheGlasgowStory, "Tramways" and "Stables" | undated | https://www.theglasgowstory.com/story/?id=TGSDD10 ; https://www.theglasgowstory.com/image/?inum=TGSE00165 | §6.2 |

---

## 8. One source read but not usable

A Wellcome Collection Medical Officer of Health table
(https://www.wellcomelibrary.org/moh/service/tables/10199536000920053.txt) lists a borough cartage
department establishment: "14 Dustmen, with horses; 7 without horses; 24 Carmen, with horses; 2 Odd
Men; 1 Watchman; **2 Horsekeepers; 3 Wheelwrights; 1 Painter; 2 Farriers or Smiths**". That is a
clean measured trade split for a municipal cartage stable of about 24 horses and is consistent with
H8 (2 horsekeepers for 21–32 horses) and with the presence of an in-house farrier at a small stable.

It is **not** used as an anchor because the extracted table file does not identify the borough or the
year, and the parent report could not be identified from the table identifier alone. It is recorded
here so that a later pass can identify the report and promote the row.
