---
status: draft
verified: New ex-15 working tree, 2026-12-22 (staff hourly pay basis)
---
# Building staff

**Covers**: the `staff[N]` lines on the buildings in `New/` that a player owns, the headcount
each building carries, and the measured evidence behind it. The wage series those heads are
charged at is `config/staff.tab`, documented in [staff-wages](../staff-wages.md); this document
covers only how many people each building employs and in which grade.

## The time base

A head is one **post**, not one employee: the declared figure is the number of people at work at
the post at any one moment. The engine's monthly charge for every grade is an hourly wage
multiplied by the 6.4 game hours of a month on the revenue timescale, which pays for the several
employees needed to cover that post under the grade's working-hour pattern; headquarters grades
14, 17, 18 and 21 use business-hours-only patterns.
`employment_capacity` means the same thing. The rule and arithmetic are in
[work-hours](work-hours.md); the time base is in [time-model](../time-model.md). Figures taken
from real staff returns are establishments and must be divided by their shift factor before they
are declared.

## The field

A building declares its staff with `staff[N]=<whole people>` or
`staff_hundredths[N]=<hundredths of a person>`, where `N` is a staff type from
`config/staff.tab`. The count is for the **whole building, not per tile**. If the key is
absent the building has an empty staff map, books nothing and charges nothing; there is no
error and no default. If both keys are present for one type, `staff_hundredths[N]` wins. The
engine books the count once when the building is created and moves it on demolition and on a
change of owner. `[CODE simutrans-extended ex-15 plus working tree, 2026-11-29]`

The wage is charged monthly at the type's `staff.tab` rate. A building's staff is **not**
part of the maintenance array and must never be added to a `maintenance` field.
`[CODE simutrans-extended ex-15 plus working tree, 2026-11-29]`

## The grades used

| Type | Grade | What it covers in a building |
|---:|---|---|
| 4 | General labourer | cleaners, porters, shed labourers, stablemen, dockers, baggage handlers |
| 12 | Workshop and maintenance staff | fitters, turners, boilermakers, electricians, aircraft engineers, farriers, harness-makers |
| 13 | Junior signaller | the working signaller at a small mechanical box or a one-man cabin |
| 14 | Station and office staff | booking and goods clerks, ticket collectors, checkers, office clerks (also Travelling Post Office sorting staff on TPO vehicles) |
| 15 | Senior signaller | the signaller at a large mechanical box, power box or signalling centre |
| 16 | Signalling supervisor | shift supervisors, relief and leading signalmen, control-room staff |
| 17 | Foreman and supervisor | depot chargehands and running foremen, station inspectors, office section heads, dock foremen |
| 18 | Operational manager | shedmasters, depot managers, stationmasters of large stations, harbour masters, small-company managers (`HQ1-1840`, `HQ1-1920`, `HQ1-1955`) |
| 19 | Signaller | the signaller at a medium mechanical box |
| 21 | Senior manager and company officer | heads of department, general managers, company secretaries, chief accountants, executive directors (`HQ2`, `HQ3`, `HQ4`) |

The wage series, measured anchors and sources for these grades are in `New/config/staff.tab` and
[admin-and-air-evidence](admin-and-air-evidence.md). Type 4 is the general labourer grade.
`[CODE New ex-15 working tree, 2026-12-07]`

## Scope

Only buildings a player can own or build carry staff: `type=depot`, `stop`, `extension`,
`signalbox`, `hq` and `habour`. Town-owned buildings (`res`, `com`, `ind`, `cur`, `mon`, `tow`)
do **not**: the engine charges staff to the building's owner, and a town building is owned by
the public player, so a value there would charge the public player for every town on the map.
Their workforce is already modelled by `employment_capacity`. `[CODE New ex-15 working tree, 2026-11-29]`

One hundred and six buildings carry staff. The forty-four buildings left without it are
structures with no resident workforce: every platform section, bus stop, loading bay, lorry
park, timing point and airport apron. `[CODE New ex-15 working tree, 2026-11-29]`

Each building's total is the recorded `employment_capacity` except where a measurement
contradicts it; eighteen totals now differ from it, and each change is noted below. The total is divided
between grades on the measured grade tables for the family; where a family has no measured
grade table the split is a judgement and is said so.

## Depots

### Railway depots

The unit is **shed staff per allocated locomotive**: everyone at the depot except the footplate
grades, who are charged on the vehicles. The measured returns give a tight band:

| Year | Depot | Shed staff | Locomotives allocated | Staff per locomotive |
|---:|---|---:|---:|---:|
| 1945 | Inverness, LMS | 107 (53 artisan, 54 shed) | 78 | 1.37 |
| 1945 | Perth, LMS | 162 (82 artisan, 80 shed) | 109 | 1.49 |
| 1945 | Motherwell, LMS | 170 (74 artisan, 96 shed) | 115 | 1.48 |
| 1945 | Polmadie, LMS | 303 (144 artisan, 159 shed) | 180 at the main depot | 1.68 |
| 1952 | Rowsley, BR London Midland | 83 (45 shed, 26 workshop, 9 salaried, 3 canteen) | 60 | 1.38 |
| 1955 | Rowsley, BR London Midland | 76 (41 shed, 25 workshop, 9 salaried, 1 canteen) | 60 | 1.27 |
| 1960 | Carnforth, BR London Midland | 97 (347 total less 250 drivers and firemen) | 46 | 2.11 |

Sources: the LMS depot returns at https://www.lmssociety.org.uk/directorsVisit1945/Inverness.php
(and `/Perth.php`, `/Motherwell.php`, `/Polmadie.php`); Rowsley at
http://disused-stations.org.uk/r/rowsley/index150.shtml ; Carnforth at
https://historicengland.org.uk/listing/the-list/list-entry/1342134 .
`[LITERATURE]`

The Rowsley 1955 return is the anchor for `OldTrainDepot`: 76 men for 60 locomotives. That 76 is
an **establishment** - the number employed over the week - and the game declares the number at
work at one moment, so the shift-worked shed grades are divided by their three turns: 35 general
labourers become 12; the 31 workshop staff on day work, the 5 clerks and 1 shedmaster stay
whole; and the three running foremen, of whom one is on duty at a time, divide by their turns to
1. The declared total is 50: 12 general, 31 workshop, 5 clerks, 1 running foreman and 1
shedmaster. Its 1.27 is the bottom of the range; Carnforth's 2.11 is the top, and Carnforth was
a modernised main-line depot.

Diesel and electric depots serve the same locomotives with none of the boiler, ash, coaling,
watering and turntable work. The measured comparison is Cardiff Canton, rebuilt as a diesel
maintenance depot in 1964: 508 staff (40 managerial and supervisory, 31 clerical, 382
maintenance, 55 unskilled) for 619 locomotives, of which 360 were on major maintenance and 197
on normal maintenance, on 30 acres; by 1991 the same depot held 208 staff for 142 locomotives.
That is 0.82 and 1.46 per locomotive, against the steam band of 1.27-2.11.
https://www.lococarriage.org.uk/canton.html `[LITERATURE]`

The pakset's older traction variants therefore sit below the steam shed and the modern variants
below them:

| Building | Total | 4 | 12 | 14 | Basis |
|---|---:|---:|---:|---:|---|
| `OldTrainDepot` (steam, 1813-1968) | 52 | 12 | 31 | 9 | Rowsley 1955, shed grades divided by their turns |
| `OldTrainDepotDiesel` (1903-1958) | 48 | 9 | 30 | 9 | steam total less the boiler, ash and coaling grades |
| `OldTrainDepotElectric` (1890-1958) | 44 | 9 | 27 | 8 | as diesel, less the fuel grades |
| `ModernTrainDepot` (1958-) | 34 | 4 | 23 | 7 | see below |
| `ModernTrainDepotElectric` (1958-) | 26 | 3 | 18 | 5 | electric, no fuel plant |

The modern figures replace recorded values of 33 and 25, which the `.dat` itself described as
guesses. Modern depots remain staff-heavy: Hornsey held 237 staff for 188 carriages, Doncaster
250 for 84 trains, Three Bridges about 150, and Eastfield 120 in 1992. They also service far
more vehicles per site than a steam shed. The 42 and 32 are judgements inside that range, not
measurements, and are the weakest numbers in this document.
https://news.siemens.co.uk/news/modernised-depot-to-transform-great-northern-rail-services
https://www.mynewsdesk.com/uk/hitachi-rail-global/pressreleases/hitachi-on-track-to-recruit-for-250-jobs-at-newly-built-doncaster-rail-depot-1929114
https://api.parliament.uk/historic-hansard/commons/1992/feb/07/eastfield-railway-maintenance-depot
`[LITERATURE]`

`OldTrainDepotNarrow` was reduced from 75 to 60: the same establishment on smaller, simpler
locomotives with less boiler work. `ModernTrainDepotNarrow` was reduced from 33 to 28 on the
same reasoning as the standard-gauge modern depot. `[UNVERIFIED]`

### Horse depots and stables

Measured nineteenth-century British stable ratios stay constant across four decades: one
horsekeeper per 10–12 horses (Garwood 1853 London City Mission; Yates 1879 London General Omnibus
Company; Gordon 1893 McNamara mail contractor), with one in-house farrier on small self-shoeing
stables (Fulham Vestry 1891: 2 horsekeepers, 2 stablemen and 1 farrier for 21–32 horses) and
contract shoeing on large fleets (LGOC 1879: 25 contract farriers and 8 vets across 6,000 horses;
Highbury depot of 600 horses carried ~60 horsekeepers, one in-house farrier, one vet, a yard
foreman and a separate 190-man coach-building shop, while the 26 men cited in Yates worked at the
separate Iron-gate Wharf provender depot). Horse tramways held 8.5–14.5 horses per car
(Manchester Carriage & Tramways: Rusholme 720/85, Hollinwood 267/28, Ashton 145/10). Stable staff
worked one continuous turn per day, so on-duty headcount equals establishment with no shift
divisor. `[LITERATURE:cost-balancing/research-depot-staff-2026-12-07.md]`

Applied simultaneous on-duty totals matching each depot's physical size in
[depot-maintenance-capacity-2026-12-07](../cost-balancing/depot-maintenance-capacity-2026-12-07.md):
`CoachStable` (400 m2, 15–20 horses) and `OldTrainDepotHorse` (400 m2) carry **5** (`4:2, 12:2,
17:1`); `OldTrainDepotNarrowHorse` (320 m2, 12–16 horses) carries **4** (`4:2, 12:1, 17:1`);
`OldTramDepotHorse` (450 m2, 20–30 horses plus horse-car shed) carries **6** (`4:3, 12:2, 17:1`).

### Road depots and tram depots

The 1905 trade press describes individual garages post by post. Thomas Tilling's Peckham garage,
with fifteen omnibuses in stock and a shed for thirty-five, worked a day and a night shift of
yard foreman, four fitters, four fitters' mates, three turners, two machine hands, two
labourers, two clerks, a storekeeper and a draughtsman by day, and a foreman, three fitters,
three fitters' mates, three greasers and cleaners and three washers by night: thirty-three
posts, of which nineteen are workshop (0.54 workshop posts per bus). For steam road wagons,
Watney, Combe, Reid & Co. at Mortlake (1921) maintained 70 petrol and steam vehicles (24 steam)
with 12 workshop hands (6 mechanics, 4 mates, 2 learners), one foreman and one works clerk
(0.17 workshop hands per vehicle), while LCC Camberwell (1907) and Birmingham Public Works (1925)
document fortnightly/monthly boiler washouts and night fire-lighting. `OldRoadDepotSteam`
(1,100 m2, 4 repair pits, ~29 vehicles) carries **23** on duty (`4:4, 12:16, 14:2, 17:1`),
adding boiler-trade labour above motor-bus garages.
https://archive.commercialmotor.com/article/9th-november-1905/7/public-service-garages
https://archive.commercialmotor.com/article/15th-march-1921/15/road-motor-beats-ri-for-beer-transport
`[LITERATURE:cost-balancing/research-depot-staff-2026-12-07.md]`

`ModernRoadDepot`, `ModernRoadDepotElectric` and `ModernRoadDepotMixed` carry 18, 13 and 20
on duty, anchored on Department for Transport local bus maintenance and administration ratios
(0.39 and 0.34 per bus in 2019). `ModernTramDepot` carries 15 on duty.
https://assets.publishing.service.gov.uk/media/6b0057695c66964971d168f4/bus07.ods `[LITERATURE]`

### Water and air depots

British ship-repair yards worked single-turn day shifts with overtime, so on-duty headcount
equals establishment. Measured 1–2 slip nineteenth-century wooden boatyards employed 12–40 hands
(Seaham 12, Greenodd 11, Polruan 12–20, Dodbrooke 20–40, Aberdeen Footdee 30); Victorian
steam-era repair-only firms employed 70–100 hands (E. Hanson Glasgow 1891 ~100, W. D. Podesta
Cardiff 1893 70–80, Robinson Cork ~100 repair shipwrights). Modern four-cradle yard Macduff
Shipyards employs 180 including two new-build fabrication halls, while single-dock Penzance Dry
Dock employs 18; no repair-only four-cradle headcount is published. Applied on-duty totals:
`OldBoatyard` (1,200 m2, 2 wooden slips) **36** (`4:8, 12:24, 14:2, 17:2`); `OldBoatyardSteam`
(2,000 m2, 3 steam berths) **100** (`4:18, 12:72, 14:6, 17:3, 18:1`); `ModernBoatyard` (2,200 m2,
4 cradles) **51** (`4:8, 12:36, 14:5, 17:1, 18:1`).
`[LITERATURE:cost-balancing/research-depot-staff-2026-12-07.md]`

For aircraft hangars, British Airways Maintenance Cardiff (BAMC, 2024–25) employs 453 staff (~440
hangar-floor staff) across two shifts for five heavy-check aircraft positions (~44 on duty per
aircraft bay per shift), and the BOAC 1971 Heathrow Boeing 747 hangar accommodated about 900 men
per shift across 106,000 sq ft of hangar floor and 124,000 sq ft of workshops (ICE 1971).
`AirHangarOld` (2 bays) carries **78** on duty and `AirHangarModern` (3 bays) carries **80**.
`[LITERATURE:cost-balancing/research-depot-staff-2026-12-07.md]`

## Signal boxes and signalling centres

A box had to be manned for as long as it was open, so its establishment is set by shift cover,
not by the number of levers alone. The rate also attached to the location, so each box carries
a mix of signalman (13), senior signaller (15) and signalling supervisor (16) rather than one
flat grade. Read [signalling staff](signalling-staff.md) when setting or checking a signal
box's headcount or grade mix: the shift-cover evidence, the three grades and the per-building
table are there.

## Stations, stops and station buildings

The measured establishments, by size:

| Year | Station | Staff | Source |
|---:|---|---:|---|
| 1839 | Coventry, London & Birmingham | 19 (1 superintendent, 2 clerks, 2 ticket collectors, 1 inspector, 1 policeman, 10 porters, 2 switchmen, 2 enginemen) | https://warwickshirerailways.com/lms/coventry.htm |
| 1848 | Greenloaning, Scottish Central | 5, rising to 23 in shifts | https://portal.historicenvironment.scot/apex/f?p=1505:300:::::VIEWTYPE,VIEWREF:designation,CLB52577 |
| c.1870s | Norton-in-Hales, North Staffordshire | 4 | https://www.nortoninhales.org/single-post/2017/06/01/the-railway-station |
| c.1920 | Bricket Wood, LNWR | 5 | https://bricketwoodstationtrust.org.uk/history/ |
| early 1950s | Kibworth, LMS/Midland | 6 | https://kipdf.com/kibworth-station-aspects-of-the-midland-line-railway-by-john-lovell-contents_5b0041258ead0e45228b4585.html |
| 1938 | Ellesmere / Newtown / Welshpool / Machynlleth, GWR | 22 / 28 / 40 / 36 | GWR "Traffic Dealt with at Stations", quoted at https://www.rmweb.co.uk/topic/119371-how-many-staff-would-a-typical-country-station-have/ |
| 1939 | Chester | 172 | https://api.parliament.uk/historic-hansard/written-answers/1944/jul/13/crewe-and-chester-stations-staffs |
| 1939 | Crewe | 263 | as above |
| 1935 | Liverpool Street, LNER | 395 | https://en.wikipedia.org/wiki/Liverpool_Street_station, citing Calver, *Ipswich Transport Society Journal* 183 |
| 1905 | Basingstoke, LSWR | 130 | https://turniprailswaitingroom.blogspot.com/search/label/Staffing%20issues |

The pakset's station buildings stand inside that range and were left at their recorded totals:
7 for the smallest, 16 for the country station, 36-55 for the medium buildings and 64 for the
largest, which includes the goods and parcels staff a terminus carried. A country station
building of 16 is above the measured village stations of 4-6 but below the measured small-town
stations of 22-40, which is where the pakset's building sits between the two. The split gives
the clerks and ticket staff type 14, the stationmaster and inspectors 17 (18 at a large
terminus) and the porters type 4. On the measured returns porters outnumber clerks at small
stations and clerks catch up at large ones, so the split moves from about 60:40 porters at the
smallest to 50:50 at the largest. `[UNVERIFIED]`

The two Underground station buildings were cut from 50 to 22 on 2026-11-29. In 1928 the
Underground group employed about 4,700 staff, of whom 804 were motormen, 1,107 guards, 563
gatemen and 259 liftmen; what remains after train crew and engineering gives a station
establishment of roughly 18-25. The recorded 50 was a guess. Lift crew are excluded
deliberately: a lift needs a man on every shift and an escalator does not, so a headcount that
includes them cannot serve both the lift-era Yerkes station and the escalator-era art deco
station, and the building must carry the same figure for its whole life. The split also
changed: a tube station had few clerks and many barrier staff, so the 22 divide as 15 general,
5 clerical, 1 foreman and 1 manager rather than the 50:50 used for main-line stations.
https://uk.railway.narkive.com/zsbvnlBu/london-underground-in-1928, quoting J.P. Thomas,
*Handling London's Underground Traffic* (London Underground Railways, 1928) `[LITERATURE]`

Platform sections carry no staff, including the six variants with a shelter building or an
overall roof: they are track-side structures, and the people who work a station are charged on
its station building. A halt built only from platforms is therefore unstaffed, as a small halt
was. Goods sheds, bulk loading points, cranes, quays, bus terminals and the two inns have no
recorded jobs; their staff are set from the duty the building performs, on the same
porter-and-checker pattern, and are the least evidenced values in this family. `[UNVERIFIED]`

## Headquarters

`New/hq/CompanyHeadquarters.dat` declares simultaneous on-duty headcounts sized to the depot-tier
linkage (`depots_allowed_with_hq_level = 1, 4, 10, 25, unlimited`): `HQ1-1750` carries 6 heads
(1 general labourer, 4 clerks, 1 working chief clerk on type 17); `HQ1-1840` and `HQ1-1920` carry
12 (1 support, 9 clerks, 1 section head, 1 operational manager on type 18); `HQ1-1955` carries 10
(1 support, 7 clerks, 1 section head, 1 operational manager on type 18); `HQ2` carries 36 (4
support, 26 clerks, 5 section heads, 1 senior company officer on type 21); `HQ3` carries 90 (9
support, 66 clerks, 13 section heads, 2 senior company officers on type 21); and `HQ4` carries 200
(20 support, 148 clerks, 28 section heads, 4 department chief officers on type 21). Full target
rows: [hq-depot-linkage-targets-2026-12-07](../cost-balancing/hq-depot-linkage-targets-2026-12-07.csv).
The measured national-company comparators (Midland Railway Derby 2,000+ clerks in 1879; LNWR 6,770
salaried staff of 55,217 in 1889; British Railways 75,594 administrative, technical and clerical
staff of 573,499 in 1957; BR Board headquarters 617 in 1992 and 512 in 1994) establish the
clerical-to-workforce share of 12-13 per cent.
https://www.victorianvoices.net/ARTICLES/CFM/CFM1879/CFM1879-RailwayClerks.pdf
https://en.wikisource.org/wiki/The_Working_and_Management_of_an_English_Railway/Chapter_3
https://my1950s.com/wp-content/uploads/2022/04/br-1958.pdf
https://api.parliament.uk/historic-hansard/written-answers/2003/apr/01/br-headquarters-staff `[LITERATURE]`

## Harbours

`OldGoodsHarbour` 35, `ModernGoodsHarbour` 30 and the four passenger harbours 25, 23, 22 and 18
keep their recorded totals. Dock labour was casual and far larger than one berth: London had
31,971 registered dock workers in December 1939 and Liverpool 17,330, and the Mersey Docks and
Harbour Board itself employed only "about 700 at the most" dock labourers across six enclosed
docks but a considerable staff of engineers, gatemen, maintenance men and warehousemen.
https://api.parliament.uk/historic-hansard/written-answers/1947/jun/12/registered-dock-workers
https://www.hslc.org.uk/wp-content/uploads/2017/11/127-8-Taplin.pdf `[LITERATURE]`
A one-berth harbour building of 18-35 is therefore an operating staff, not a dock labour force:
general labourers, a small workshop for crane and pump maintenance, checkers and clerks on 14,
foremen on 17 and a harbour master on 18.
`[UNVERIFIED]`

## Known problems

1. **Possible double counting with vehicle maintenance.** The measured per-vehicle maintenance
   figures that set `runningcost` and `fixed_cost` are whole-cost figures and include workshop
   labour. A depot's staff is charged again on the building. At 1900 a 75-man steam shed costs
   about GBP 6,300 a year in wages, which is of the same order as the whole maintenance bill of
   the 60-locomotive fleet it serves. The two charges therefore overlap; see
   [vehicle-cost-model](../vehicle-cost-model.md) for what the vehicle fields are held to cover.
2. **Depot capital is measured but not applied.** The calibration is done: the measured rates
   are 750 a road for a rail running shed, 187 a bus, 478 a tram car, 208 a horse, 1,304 a slip
   and 13,812-25,440 a stand for a hangar, and the Depots sheet of the cost-balancing workbook
   carries every object's measured target, its required `level`, and the charge the game makes
   today. What has not happened is the decision on how to apply it, because the engine prices a
   depot as `cost_depot_<waytype> x level` and cannot distinguish traction within a waytype.
   Either the engine gains a per-object depot price, or `level` is set to the quotient that
   reproduces each target. The four settings in `config/simuconf.tab` still hold their inherited
   values - 2,000 rail, 1,000 road, 4,000 water, 7,500 air - so the current charge is 27 to 200
   times below the measured target. Method and figures:
   [research-pricing-report-59](../cost-balancing/research-pricing-report-59.md) section 4.

3. **`employment_capacity` now equals the staff total on every player building.** The two fields
   answer different questions - jobs offered to the town, and staff paid by the owner - but on a
   player building they count the same people, so they are set equal and the building shows one
   headcount. Town-grown buildings keep their own `employment_capacity` and carry no staff. A
   depot, halt, station building, signal box or harbour is not added to a town's building list,
   so its jobs figure is only displayed; a headquarters is added, so its jobs figure also feeds
   the town's commuting market, consistently with the staff it pays.
4. **Vehicle crew are charged on a different basis.** A building's staff is its establishment -
   posts plus relief - and is charged for the whole month. A vehicle declares the crew on board,
   and `convoi_t::book_salaries` charges that crew only for the fraction of the month the convoy
   is in service, skipping layover, maintenance and overhaul
   (`simconvoi.cc`, the `last_salary_point_ticks += delta_t` case). The two agree only for a
   vehicle worked by a single crew continuously. A twelve-hour daily duty needs about 2.1
   full-time men but is charged 0.5 crew-months; a round-the-clock duty needs 4.2 but is charged
   1. The pakset cannot close the gap without declaring several crews on one vehicle, which would
   misreport who is aboard, so the difference is recorded here rather than hidden.

## Open questions

- Are the modern depot totals right? The measured modern depots are three to six times larger
  than the pakset's, and only a judgement separates a "pakset-sized" depot from a real one.
- Should horse-drawn vehicles declare a driver? They declare none, so no driver is charged for
  any horse vehicle, and the horse depots carry only stable and workshop staff.
