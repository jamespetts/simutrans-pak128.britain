---
status: draft
verified: New ex-15 @ e01f6b504 (cost-pass-2026-11-29), 2026-11-29
---
# Cost data coverage

**Covers**: the quality of the historical cost data available for each class of in-game object with
a cost of any kind, what each class's data can and cannot support, and the main gaps. Status flags
(balanced / class data / item data / extrapolate) are in
[cost-balancing-register](cost-balancing-register.md); the figures themselves are in the evidence
docs named below and in the working spreadsheets `New/cost-balancing-capital.xlsx` and
`New/cost-balancing-maintenance.xlsx`.

> **Re-derived and applied 2026-12-07.** The way and forge values and the
> maintenance values in this document are superseded by the applied pass; the
> measured evidence it records stands. The forge is measured from a component
> account that separates the formation from the way, not from a
> renewal-versus-creation residual. Model, applied values and residuals:
> [cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md](cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md).
> Routine maintenance is a rate on its own driver, never a share of capital:
> [maintenance-not-a-share-of-capital.md](maintenance-not-a-share-of-capital.md).


## Rating scale

- **Good** — measured figures spanning the era or a usable specification-normalised ladder; enough
  to set levels and interpolate individual items.
- **Fair** — measured figures but thin: one era, one region, or a ladder that covers only part of
  the item range.
- **Poor** — a few isolated points, proxies only, or evidence recorded as unusable for calibration.
- **None** — no measured historical cost data exists in the knowledge base.

## Vehicles

**Rail locomotives — Good (capital), Fair (maintenance).** Thirteen dated purchase prices 1831-1960
covering pre-grouping steam, Grouping steam, early diesels and one industrial engine; two
specification-normalised ladders (price per ton of engine weight, £32-78 steam era; £ per 1,000
draw-bar hp, 1951 Hansard). The diesel-to-steam price ratio (2.5x at equivalent power, 1955
modernisation report) brackets the traction transition. Maintenance: 1892 repair per train-mile for
six companies, Hill's £253 per engine-year (about 12% of purchase price a year), renewals 3.6% a
year; modern rebuild costs. Gaps: no per-overhaul money for a BR diesel or electric locomotive
(the money is in TNA COAL 101/164, AN 88/108 and the BREL AN 112 standard-charge schedules,
Kew-only); no price surface can be fitted (only eight classes matched to a pakset weight). The
pre-1890 repair gap is closed — Price Williams (ICE 1870, 12 companies) and McDonnell (ICE 1877)
give £195-357 per engine-year / 2.68-4.39d per train-mile for 1858-76, so the 1892 extrapolation
is roughly right per engine-year but understates per train-mile — and the per-hour British
diesel/electric operating figure is a chain (Beeching 1961 per train-mile by traffic;
TRB 1975 per locomotive-hour; Serpell per passenger-mile; ORR from 2000-01 per vehicle-km and per
train-hour).
Calibration use: interpolate steam-era locomotives by weight; do not extrapolate diesels from steam
or vice versa.

**Rail carriages — Good.** Nine dated build prices 1846-1980s plus type-band ladders (pre-grouping
bogie third £1,200-1,500; corridor composite or dining £1,600-2,000; twelve-wheel diner £2,500-3,000;
1920s corridor third £2,300-2,500). The NER build records (1905-34, consecutive years, stated
diagrams and prices) are the strongest block in the vehicle evidence and the natural basis for a
carriage price surface. Maintenance: the measured era ladder 33 / 39 / 121 / 265 / 460 / 440 GBP
a vehicle-year at 1900 / 1920 / 1950 / 1970 / 1990 / 2020, anchored on Hill 1892, the 1912
company mean and the 1913-21 rolling-stock change, the Beeching 1961 split, the 1984 HST rate, the
RDG 2013 rate and the ORR 2024-25 medians
([research-pricing-report-43](cost-balancing/research-pricing-report-43.md);
[research-pricing-report-51](cost-balancing/research-pricing-report-51.md), applied by pass 62); the
older Hill
figure was £18-45 a vehicle-year in 1892 (repairs and renewals combined). No fixed/per-km split is
settled — see
[vehicle-cost/maintenance-decomposition](vehicle-cost/maintenance-decomposition.md). Gap: nothing between 1934 and the early 1980s — a priority gap, not
interpolation, because wartime and utility construction, nationalisation and the Mark 1/2/3
generations fall across the 1945-51 and 1970s inflation surges `[USER-DIRECTION:2026-11-24]`. Two
anchors stand inside it: the 1955 Modernisation Plan's programme average of about £7,400 a
passenger vehicle (£230m for about 31,000 vehicles) and Hansard's 1971 inter-city coach at
£26,667 (£16m for 600). The 1935-48 block (Big Four and wartime utility stock) is still empty;
routes: Hansard, TNA AN 97/124 and RAIL works cost records, NRM accounts (expenditure on
additional rolling stock ÷ stock additions), Grace's Guide contract notices.

**Rail wagons — Good (capital), Good (maintenance, 1961).** Eleven Shildon 1906 builds priced by
capacity, a clean £6.37-8.40 per ton of capacity ladder (mean £7.2) with a modest fixed element and
a speculation point at 23 tons. Maintenance is measured across the era: Hill 1895 Appendix II
Table III gives £4 4s. per wagon-year (19 companies, 1887-92, repairs + renewals; range £2 4s.-£6
10s.), a 1929 private-owner repair contract gives £5, and the Beeching 1961 functional split gives
£54.3 a wagon-year (848,591 wagons; £9.84 in 1900 money at the 1961 general index of 552). The wagon ladder is 4.2 / 8.7 / 14.3 /
24.8 / 23.8 GBP per 10-tonne wagon-year at 1900 / 1950 / 1970 / 1990 / 2020
([research-pricing-report-43](cost-balancing/research-pricing-report-43.md)). Gaps: no measured
per-wagon figure after 1961; no wagon overhaul price in any era (archival repair invoices only),
which is why the overhaul share is under source review in
[wagon-overhaul-source-analysis](cost-balancing/wagon-overhaul-source-analysis.md).

**Multiple units — Poor.** Modern per-vehicle-mile maintenance only (diesel £0.80, electric £0.44 at
2013 prices; Underground, Civity, ScotRail comparators). No purchase price ladder at all.

**Road vehicles (buses, coaches, lorries) - Good.** The table has 284 measured rows:
the Commercial Motor "Municipal Purchases and Proposals" series for buses (72 prices, 1909-55,
including a four-maker chassis tender at Salford in 1928 and a ten-bidder trolleybus tender at
Manchester in 1937), the ten-make 1960 lorry price list with a further 129 lorry and van prices
1919-61, and a measured repair series from operator accounts (Edinburgh 1925, Glasgow 1931-34)
with the purchase price in the same accounts. Maintenance is charged from the measured
per-kilometre total, split 75 per cent distance-driven to 25 per cent standing; the split is an
estimate and is recorded as one. Gaps: no 1939-54 bus price ladder worth the name; Tilling-Stevens has
no price in any year. The Commercial Motor page-image tables are transcribed from the scans: the
complete 1932, 1935 and 1937 chassis-price ladders and the 1933-34 operating-cost tables
([cost-balancing/research-pricing-report-39](cost-balancing/research-pricing-report-39.md) §6).
The 1939-54 bus ladder and the road-test price panels remain open. Modern prices (1980-2026) are
measured from 59 tender awards and price lists, which show a 40 per cent real rise after 1990 and
a battery-electric bus premium of about twice the diesel price.
[vehicle-cost-evidence](vehicle-cost-evidence.md) "Buses, coaches and lorries";
[cost-balancing/research-pricing-report-29](cost-balancing/research-pricing-report-29.md),
[-30](cost-balancing/research-pricing-report-30.md),
[-31](cost-balancing/research-pricing-report-31.md),
[-32](cost-balancing/research-pricing-report-32.md).

**Trams and light rail - Good (modern capital), Fair (historic maintenance).** The evidence has
28 rows. Modern vehicle prices are solid: every UK order 2007-19 that prices
vehicles alone falls between £1.80m and £2.72m a tram (Metrolink's seven orders, Croydon,
DLR, West Midlands, Edinburgh's £2.396m settled final account, Blackpool's £2.0625m), against
£575-590 for a municipal car in 1901-04 and £1,750-2,688 for Blackpool's 1926-34 cars. Modern
rolling-stock maintenance is anchored on Nottingham 2011: £101m over 23 years for 37 trams,
£118,657 a tram-year. Historic maintenance remains the Ministry of Transport returns 1913-30
on a **combined** head that includes permanent way and line electrical equipment, so it is an
upper bound on car cost. The car-only figure is measured: from 1919-20 the MoT tramway returns
carry a separate "Cars and other Rolling Stock" head (1923-33: 1.98d to 1.52d per car-mile for
local authorities, **50-55% of the combined head**), with named municipal rows — see
[tram-maintenance](vehicle-cost/tram-maintenance.md) and
[cost-balancing/research-pricing-report-39](cost-balancing/research-pricing-report-39.md) §7. The 1950-94 vehicle gap is accepted as immaterial: almost no
British trams were built between the 1950s closures and Manchester Metrolink's 1992 opening
(Blackpool and a few prototypes), so no pakset vehicle's price turns on it.
`[USER-DIRECTION:2026-11-24]`
[vehicle-cost/tram-maintenance](vehicle-cost/tram-maintenance.md);
[cost-balancing/research-pricing-report-35](cost-balancing/research-pricing-report-35.md).

**Ships — Fair.** 76 research rows, 1845-1987, including ten 1927-38 ferries of 38-2,910
GT at £70-80/GT and 14 British passenger vessels 1924-38 fitted at £149.7 × GT^0.90 (R² 0.992).
Cargo ships are flat at £149-173/GT (1950-53) and the Fairplay tramp at £6.3-8.1 per deadweight
ton (1898-1930). Repair evidence remains Martin's 5%-of-capital rule and dry-docking figures, not
per-voyage costs. Gross tonnage is not recorded for most pakset water objects, so research pass
56 identified 39 real vessels behind 57 of the 216 rows, and research pass 57 extends that
coverage; the three per-gross-ton rates are the measured **capital** prices (84.1 × GT^0.90 is
the fit above deflated to 1900 money; £17/GT is *Cambria*'s 1906 price; £35/GT is the BR 1950-53
cargo price). The workbook now prices by gross ton (the 2026-11-25 decision), with repair at 2
per cent of capital.
`[LITERATURE: research pass 25; research pass 56; research pass 57; Moses 2010, Table 2.7;
Wallasey fleet list]`

**Inland boats — Fair.** Motor narrowboats £700-900 (1928-37), a butty £390, a steam narrowboat
£600 (1909), a horse boat £190 (1912) and a sailing barge £1,895 (1906), giving £7-32 per ton of
capacity by engine type. No annual repair figure for a carrying boat.
`[LITERATURE: research pass 25; canal company records]`

**Aircraft — Fair (purchase), Poor (maintenance).** The workbook fits a hedonic purchase surface
on 116 measured aircraft, 1936-2015: seats^0.867 × engines^0.768 × engine type × wide-body ×
1.0111^(year-1959), R² 0.948. Pressurisation and swept wing are not identifiable in that sample and
are not applied. Maintenance evidence is engineering cost per flying hour (1969/70, 1972/73),
IATA benchmarks and check intervals; it does not support a maintenance ladder. The aircraft
calibration uses the hedonic sample; the three-point forum set is not used. `[LITERATURE: research
pass 18; aircraft price survey 1959]`

**Horses and horse vehicles — Good (keep), Poor (purchase).** Itemised London keep accounts 1876-97:
about £45 a year, range £28-60, excluding the horsekeeper's wages; the shape of the cost (low
`cost`, high `fixed_cost`) is well evidenced. Purchase prices exist only in `Horses cost table.ods`;
nothing before 1830 outside one coach account.

**Narrow-gauge and monorail vehicles — None.** No measured British vehicle costs; the narrow
gauge forge basis is terrain, not gauge.

**Maglev vehicles — Fair, from overseas systems only.** There is no mainline maglev in Britain,
so no British evidence can exist. The acquisition price uses the 2003 Shanghai imported-car
transaction (1,088 GBP a seat in 1900 money; the Almujibah and Preston EUR 49,233 a seat estimate
remains the serial-production floor). Maintenance uses the overseas rate EUR 0.011 a seat-km
(0.00010257 GBP), because no operator account separates rolling-stock maintenance. The rate passes
a capital-share check: every maglev row's annual figure is 2.8 per cent of its own class capital,
inside the aircraft, ship and carriage bands. The rate is still applied to payload tonnes on the
box and flat cars, which is conceptually wrong even though the annual figure passes that test.
Rule, conversion and open questions:
[vehicle-cost/maglev-costs](vehicle-cost/maglev-costs.md); [research-pricing-report-55](cost-balancing/research-pricing-report-55.md);
[research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §3.

**Vehicle overhauls and upgrades — Fair (rail), Poor (everything else).** All 3,539 vehicles
carry a maintenance figure and an overhaul target; 403 carry an `upgrade_price`, most of them the
token 5000. The intervals and cost shares are measured or estimated by class. Rail: steam general
repairs at 104,000-196,000 miles, a GWR 28xx heavy general of £450-700
against a £4,992 build, BR's 2.75/5.5/11-year diesel overhauls, and for carriages two measured
event prices — Lacy & Dow's £62 in the 1860s and the 1982 York Works Mk 1 overhaul at "more than
£2,000" — which set the works-overhaul share of the annual total at 28 / 24 / 19 / 12 / 10 / 8 per
cent by era ([research-pricing-report-44](cost-balancing/research-pricing-report-44.md)).
Road: a four-year bus overhaul of about 220,000 km at £2,000 a bus in 1965 (25-33% of a new
double-decker), lorry engine cycles at 50,000-100,000 miles, and a 1955 lorry overhaul of £280 at
100,000 miles. Multiple units: a 15 per cent provision of the measured annual ladder, event 1.2A
every eight years (research pass 45/53). Trams: a pre-1950 gross car-only ladder of 84-89 GBP a
car-year, a 1950-90 repairs-only rung of 150 (band 130-210) and 1,177 from 1990; the works-overhaul
provision is 28 per cent at two years pre-1950, 28 per cent at three years for 1950-90 and 6 per
cent at twelve years modern, with renewals 35 per cent pre-1950 and zero after; the 1934 LCC E/1
rebuild and the 2026 Supertram life extension are upgrades at
22-50 per cent of the new price, and Metrolink's 12-year mid-life at £80,000 is the modern works
overhaul (research pass 47). Ships and aircraft: five-year surveys and C/D checks at 2-5% of new
value. Upgrades: measured rebuilds at 20-50% of a new vehicle (Class 47-to-57, Class 321 Renatus,
Mk3 sliding-door conversion, steam reboilering, the Leyland National Greenway). Gaps: no measured
wagon overhaul price in any era (the HMRS 1972-81 data are archive-only, SKU ME0354); for
carriages no measured heavy-repair price for 1935, the BR coded visits or the modern period — only
the two endpoints; the 1920 and 1950 carriage levels are closed by pass 62 on report 51 (39 and
121); no per-overhaul money for a BR diesel or electric locomotive, although the 1914-48 annual
total is measured and pass 63 applies the 2018 Class 92 class override of 868 (mixed traffic on the Caledonian Sleeper; report 50;
the 1995 rung remains derived); no measured municipal tramcar repairs figure after 1950
(the 150 GBP rung is an estimate); and no pre-2009 ship or pre-2000 aircraft cost series.

**`.dat` comments — Fair, as a supplementary channel.** The pakset authors wrote historical
notes into the `.dat` files: 25,113 comment lines across 2,664 files. Of 1,022 vehicle comments
with a qualitative judgement, 80 made a comparative claim worth an adjustment, and 26 rows were
accepted into `vehicle-adjustments.csv` at the 5-15 per cent band. The channel ranks below
literature — 20 claims cite a source, 60 are the authors' own assertions — and it must be read
with two rules: a fuel-economy claim belongs to `fuel_per_km`, not to the cost fields, and a
comment that states a price is an individual price rather than an adjustment. The comments also
hold 76 price statements, which are being parsed into the register separately.
[vehicle-cost-method](vehicle-cost-method.md) "Comment-derived adjustments".
[vehicle-cost-model](vehicle-cost-model.md) "Overhauls and upgrades".

## Ways and structures

**Rail ways — Good.** Permanent way installed £1,300-1,900/km roughly flat 1830-1900 (L&M 1830,
Leicester 1877, Leeds 1881, Dewsbury 1881-82, Mills c.1898); a rail-weight materials ladder; whole
line capital strikingly flat at £20,300-22,400/km 1858-1902 (the single most useful anchor), with the
1858 component split (6% parliamentary, 18% land, 66% works, 10% rolling stock); maintenance and
renewal separately documented (relaying 50-60% of new). Gaps: permanent way 1900-1930 — worth
researching, but interpolation on general inflation is acceptable if nothing is found; permanent
way after 1945 — a priority gap, and the series must track inflation and the technology change
(concrete sleepers, welded rail, changed rail sections) realistically rather than being indexed
forward from the 1830-1900 flat band. `[USER-DIRECTION:2026-11-24]` The capital-to-maintenance
target ratio for a bare way is not established (Acworth's 72.7 years is a whole railway).

**Road ways — Good.** Turnpike construction and upkeep 1819-23, Telford/McAdam new roads, 1880
upkeep, tarmac and tarred slag rates 1906-11, modern asphalt £/m2, motorway 2005 and 2011 (the 2011
yard rate is the decisive check: the pakset motorway is 2.5 times too cheap). Urban-vs-rural factors
documented. Gap: no road construction cost from before 1950 from a historical source.

**Canal ways — Good.** Construction per km by canal class (£1,850-5,560 narrow and barge; £14,750-
33,000 ship; £272,000 large ship); seven named canals 1724-1905; the itemised Leeds & Liverpool 1776
estimate; lock prices by class and per foot of fall; routine maintenance £62/km/year. Canals are
deliberately zero-forge and unrenewed: for a canal the forging is the building and it differs by
canal class, so the formation is folded into the per-class way cost, `forge_cost_water` goes to 0
at the costing pass, and canal maintenance is upkeep only (decision 2026-11-24; conflict 7
resolved).

**Tram ways — Fair.** Track laid £600/mile 1911 (excluding electrification); line equipment
maintenance and renewal £58/km/year 1930-31; a defensible street-reservation forge basis. The
rail-vs-tram forge differential in the present data is wrong (conflict 4). The maintenance side is
now measured: the Ministry of Transport 1930-31 return puts permanent-way maintenance and renewals
at £1,635,654 against permanent-way capital of £35,807,350, which is 4.568 per cent a year and
1.024d a car-mile; the routine component after deducting a 30-year renewal is £42-50 a km-year,
raw 446-526 ([research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §2).

**Narrow-gauge, monorail, maglev ways — Poor/None.** Forge derivations only (£250-620/km narrow,
terrain-dominated; monorail and maglev explicitly without British historical basis). Maglev
capital is a labour-adjusted overseas guideway estimate: GBP128,000 a track-km at grade and
GBP158,000 elevated (bands GBP105,000-160,000 and GBP130,000-195,000), structure only. The 1993
Hamburg-Berlin and 2007 Munich estimates agree within 4-7 per cent once deflated to 1900 and
adjusted for labour at L = 0.25, R = 1.09; the Shanghai residual and the Changsha unit rate
bracket them at R = 6.5. Maintenance is 0.15 per cent of capital a year (band 0.08-0.25), raw 2,019
and 2,492, from Transrapid 0.08, CIGGT 0.12, Volpe 0.215 and Morgantown 0.008-0.031. The linear
motor (GBP16,047 a track-km) and line-side power and control (GBP64,495) are charged nowhere
because no maglev way object exists
([research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §3).

**Bridges and viaducts — Good (ladder), Fair (parameters).** Per-metre ladders by construction
(masonry and brick £55-160/m; iron trestles £48-280/m by span and pier height; tubular and major
river £337-1,321/m; major crossings about 10x an ordinary underbridge, confirmed independently
1832); 25 named viaducts 1828-1978 normalised to 1900; Cudworth's eighteen-year NER maintenance
accounts giving maintenance relative to plain line (brick 0.25-0.5x plain line, iron 1.2-1.5x
plain line, timber 7-8x the brick rate).
Gaps: cost by height cannot be separated; the present data treats all brick viaducts alike and
reverses masonry against history; the 2022 note conflicts with present data by two orders of
magnitude (conflict 1).

**Tunnels — Good.** Ordinary double-track bored £45-145/m; 1830s named tunnels £22-113/m; hard ground
2-3x; cut-and-cover £120-170/m; deep tube per bore £25-61/m; 21 named tunnels 1779-1962 in the forum
table. Two table artefacts recorded (Primrose Hill length; Islington canal tunnel conflict).

**Piers, docks, quays — Fair.** Per-metre ladder by construction (timber wharf £18/m to Admiralty
breakwater £1,061/m); Margate-type landing stage 1853; the Tilbury works itemisations. No wharf cost
per unit of berth; no measured dock/pier maintenance account (heuristic 0.8-4% a year). The 111
pier objects are support structures on which normal ways are built, not elevated ways (an elevated
way is a whole structure, retained in the pakset for compatibility as the old solution). Research
pass 13 measures a bridge's substructure share as a proxy at 13-25 per cent for a low bridge (Tower
Bridge 15.8, the Humber 60 ft example 25) and 50-82 per cent for a tall viaduct. Pass 68 charges the
low-bridge midpoint of 19 per cent against the bridge family's measured rate, with the band stated
on every row.

**Signals and signalboxes — Fair.** 1912 post prices by height complete with arm, lamp and wire;
1909 automatic signal £97-100 an arm; interlocking and lever costs 1873-84; Spetisbury 1901 and
other named boxes; the 15-20 fold real increase from mechanical to colour light ("the most important
fact in this domain"); per-route-km signalling £315 mechanical to £5,200 Kent Coast. Settled
2026-11-24: one signal object is one signal in reality (post with its arms or lamps), and the
general signalling infrastructure is represented by the signalbox cost. The 168 signal objects
still differ 178x within one era and method and are to be calibrated to the per-post ladder at
the costing pass.

**Roadsigns — None.**

**Way objects (electrification) — Good.** Southern third rail 1925 £3,825/track-km; the clean 1955
BR pair at about £100,000-102,000 a route mile for overhead AC and third-rail DC; modern overhead
£6,100-8,100/track-km simple rising to £20,300 on troubled schemes; renewal intervals and
percentages by component; tramway line equipment £58/km/year. Weaknesses: no track count for the
1955 schemes; the pakset's era order is reversed.

**Crossings (level) — None.**

## Buildings and stations

**Stations, platforms, shelters, bus stops — Good.** Platform per metre of face by construction
(timber £2-4, brick £4-8, concrete £5-10 at 1900 prices) with maintenance as a share of capital
measured (timber 4-8%, brick 0.8-1.5%); canopies and roofs per square; shelters 1902-61; bus stop
pole and flag £300-500 to modern shelter £7,000-12,000; 25 named station projects 1851-1984.
Conflicts: station maintenance at 15-30% of capital a month against a defensible 10% a year
(conflict 2); which Tilbury 1906 items are station cost unresolved; no goods shed priced apart.
The eight goods and mail extension buildings are now priced as buildings, not as passenger
concourses: floor area times a measured £/m² ladder, GBP225-1,800 each, with maintenance at 1.5-5
per cent a year ([research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §5).

**Depots — Fair.** Eight named sheds 1851-1969 (each a different building, no series); measured
per-unit rates of £750 a rail road, £187 a bus, £478 a tram car, £208 a horse, £1,304 a slip and
£13,812-25,440 a hangar stand. Depot maintenance is measured at 1.5% of capital a year (band
1.0-2.0%, report 16). The gap is the engine's price mechanism, not the data: the game charges
`cost_depot_* × level` and ignores the building cost, so each object's measured target can only be
reached by setting `level` to its size. The proposed settings and the required level per object are
in [research-pricing-report-59](cost-balancing/research-pricing-report-59.md) §4 and §9, and the
engine limitation in [engine-feature-gaps](engine-feature-gaps.md#per-object-depot-price).

**Headquarters — Fair (standing charge), Poor (building).** The administrative overhead is well
bracketed (3.3-5.8% of receipts across six undertakings 1838-1958, about £175 per route km a year).
The building cost itself could not be established from any free source; near anchors only (Derby
offices and works 1839, training college 1937, US office block 1882).

**Airports — Good (modern), Poor (historic).** Runways by pavement strength (£69-189/m2), terminals
and hangars per m2, control towers £2.3m-£50m, the wartime airfield programme, maintenance 1.6-2.4%
of capital a year and overlay cycles; formation £6,000-9,000/km as the air forge basis. No measured
pre-1950 figure; the pre-1950 method is to deflate modern £/m2 on the `buildings` index.

**Industry buildings — None.** **City buildings — None** (the forum holds no pre-1845 building prices
at all). **Trees — None. Ground objects, fences — None.**

**Power lines and grid substations — Fair.** Line rates at 132 kV and 275 kV (1959), 400 kV (1965
and 2012), and grid totals for 1933 and the 1953 supergrid that give an inferred cost per
transforming station; modern 400/132 kV substation costs. Maintenance about £650/km/year. No
pre-1927 figure and no account split between lines and stations, so the per-station figures are
inferences.

## Land and engine-charged actions

**Land purchase — Fair (index series, no per-item data).** Country land from the Savills farmland
series; city land from a house-price proxy and ONS land values; the 1900 anchors provisional against
the `meters_per_tile` scaling (open).

**Land alteration (raise/lower land, cuttings, embankments) — Fair.** Formation £110-400/km;
earthwork rates 9d-1s 3d a cubic yard by lead distance and depth (Grand Junction contracts, Tring);
the L&M 1830 component account; a derived continuous-cutting table by depth and track count.
"Earthworks per km for a stated cross-section" is not established: the table rests on assumed slopes.

**Tree removal — None. Building and field removal — None.** Engine key coverage exists
([prices-infrastructure](prices-infrastructure.md) "Maintenance and landscaping") but no measured
figure for any removal operation.

**Forge costs — re-derived and applied 2026-12-07.** The forge is measured from a
component account that separates the formation from the way, the land and the structures:
the Liverpool & Manchester 1830 account for track, Telford 1825 for road, Gatwick 1960 for
air and the Munich 2007 earthworks line for maglev. The renewal-versus-creation residual is
not the forge, and the London, Tilbury and Southend Railway's £22,524 is a capitalised
fragment of a relay charged mainly to revenue. The applied settings and the derivation are
in
[cost-balancing/way-cost-and-maintenance-pass-2026-12-07](cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md).

**Engine finance settings (`cost_depot_*`, `cst_*`) — Poor.** Derivable from the per-action structure
ladders (building removal, found city/industry) but no measured figure is recorded per
action; unscaled by length and adjusted only by inflation. The transformer is the exception: its
132 kV grid supply point is derived above.

## Config-driven costs (for completeness)

**Fuel — Good (series), Fair (basis).** Long coal series from the 1750s; oil, electricity and jet
1900-2026. Open: the `fuel[steam]` unit question (M3); no delivered-to-depot coal price.
**Crew wages — Good (1907, 1956-62, modern), Poor (before 1901, 1908-55).** Gaps recorded in
[staff-wages](staff-wages.md). **Revenue rates — Good** (statutory schedules and charged-rate series;
see [goods-rate-evidence](goods-rate-evidence.md)).

## Cross-cutting weaknesses

1. The conversion chain is settled, including the maintenance display confirmation (M1) and the
   rate for a per-month charge (M2) ([balance-synthesis](balance-synthesis.md)).
2. Two-thirds of the whole-line capital comparison is composition the rural test line does not carry
   (urban land, tunnels, viaducts, terminals, multiple track).
3. Classes rated None account for a large share of the object count (signals aside): roadsigns,
   crossings, trees, ground objects, industry and city buildings, removal actions.
   For these the workbooks can record only in-game costs and derivations from neighbouring classes,
   clearly labelled as such.

## Open questions

- For the None-rated classes, is derivation from neighbouring-class ladders (for example city
  buildings from the station-building ladder) acceptable for balancing, or must they wait for
  measured sources?
- Should rating thresholds be numeric (years covered, number of points) rather than judgement?
