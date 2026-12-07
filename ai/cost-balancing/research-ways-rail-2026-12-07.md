---
status: draft
verified: New ex-15 working tree, 2026-12-07
---
# Railway permanent-way capital and routine-maintenance costs: research report

**Date of research:** 2026-12-07.
**Prepared for:** the pak128.Britain-Ex ways (`Obj=way`, waytype `track` and `narrowgauge`) capital and
maintenance re-derivation.
**Status:** research only. No `.dat`, `.tab`, `config/` or `New/ai/` file was read for modification or
written by this session. Every figure below is a nominal figure in the money of the year stated, with
no deflation and no conversion to pakset units.

---

## 1. What this report does and does not do

It records measured and published figures for five questions about British railway permanent way, each
with its exact scope. Where a figure could not be verified from a page that was actually fetched and
read, the entry says `UNAVAILABLE` and section 9 lists what was searched.

Three cautions apply to every table.

1. **A figure is only usable if its scope matches the field it will be written into.** The scopes that
   differ most in this subject are: route-kilometre against track-kilometre; single track against
   double track; permanent way only against permanent way plus formation; routine maintenance only
   against maintenance plus renewals; and money of the year against money of another year. Each table
   therefore carries a scope column, and a figure whose scope the source does not state is marked
   "scope not stated".
2. **A ratio between two objects is not a measurement of either object.** Several sources below give
   only a ratio (slab track divided by ballasted track). A ratio is recorded as a ratio and is not
   converted into a price.
3. **Arithmetic performed by this session is labelled `COMPUTED`** and shows its operands, so that a
   later reader can check it.

## 2. Definitions

- **Route-kilometre** — one kilometre of the line, counted once however many tracks it carries.
- **Track-kilometre** — one kilometre of one track. A double-track route of one kilometre is two
  track-kilometres. The Office of Rail and Road (ORR) defines both terms in this way in its
  infrastructure statistics.
- **Track-mile** — the same unit in miles; one track-mile is 1.609 track-kilometres.
- **Plain line** — track without switches and crossings.
- **Switches and crossings (S&C)** — the point work that lets trains change track. Maintained and
  renewed separately from plain line in Network Rail's cost reporting.
- **Off-track** — the assets beside the running line that Network Rail's maintenance delivery units
  also maintain: lineside vegetation, boundaries, drainage. The ORR names these in its 2018
  benchmarking report.
- **Continuous welded rail (CWR)** — rail joined by welding into long lengths instead of by fishplated
  joints.
- **Jointed track** — rail in short lengths joined by fishplates and bolts.
- **Bullhead rail** — a rail section with a head and a foot of similar size, held in a cast-iron chair
  which is fastened to the sleeper. The British standard section from the 19th century until the
  1950s.
- **Flat-bottom rail** — a rail with a wide foot, fastened directly to the sleeper. British Railways
  adopted a 56 kg/m flat-bottom section (113A) as standard in the 1960s.
- **Composite renewal** — a track renewal in which rail, sleepers and ballast are all replaced. Network
  Rail's published "composite rate" is expenditure divided by composite metres delivered.
- **Equated track mile (ETM)** — Network Rail's maintenance normaliser: track length weighted for
  continuous-welded against jointed track, number of S&C, line speed and traffic tonnage.
- **Formation** — the earthwork and drainage platform on which the permanent way is laid. The
  permanent way is rails, sleepers, fastenings, chairs and ballast.

## 3. Question 1 — British Railways, CWR on concrete sleepers against jointed bullhead on timber, 1955–1995

### 3.1 Capital cost of laying or renewing a track-mile

| Figure (nominal, year of money) | Unit | Year of money | Scope as stated by the source | Verification |
|---|---|---|---|---|
| **£100,000 per mile** | per track mile | 1977 | The continuous-welded-rail renewal programme. Preceded by "we now have laid 8,000 miles… it is reckoned to do 520 miles per year". The source does not itemise rails, sleepers, ballast or formation. | HC Deb 27 May 1977, vol 932, cc1816–56, speech of Mr Spencer Le Marchant |
| **£100,000 per mile** | per track mile | 1978–80 | "continuously welded track, re-laid during the last two years at a cost of £100,000 per mile" — the Woodhead route | HC Deb 11 March 1980, vol 980, cc1297–308 |
| **≈£155,000 per mile** | per mile | 1995 | "traditional CWR" on lower-category lines, in a British Rail Research report on converting bolted track to CWR. The abstract does not state whether the figure is per track mile or per route mile, nor whether it includes the formation. | Cannon D. F. and Watson A. S., *Conversion of bolted track to CWR: quality requirements and the basis for a working guide*, RR-STR-95-031, British Rail Research, 1995, RSSB SPARK item pb015065 |
| **COMPUTED ≈£105,800 per mile** | per track mile | 1977 | £55m continuous-welded-rail expenditure in 1977 (current prices) divided by the 520 miles a year named in the 1977 debate. Uses two different sources; agreement with the £100,000/mile statement to within 6 per cent supports that statement's scope as the whole programme cost per track mile. | Expenditure: HC Deb 26 July 1984, vol 64, cc758–60W; mileage: HC Deb 27 May 1977 |

Annual continuous-welded-rail expenditure, current prices, from the Parliamentary answer of 26 July
1984 (vol 64, cc758–60W). This is the programme total, not a unit rate, and it includes whatever the
Board classified as continuous-welded-rail investment in each year.

| Year | £m current prices | Year | £m current prices |
|---|---:|---|---:|
| 1963 | 13 | 1974 | 42 |
| 1964 | 14 | 1975 | 50 |
| 1965 | 20 | 1976 | 47 |
| 1966 | 20 | 1977 | 55 |
| 1967 | 17 | 1978 | 70 |
| 1968 | 19 | 1979 | 69 |
| 1969 | 22 | 1980 | 82 |
| 1970 | 27 | 1981 | 89 |
| 1971 | 28 | 1982 | 77 |
| 1972 | 31 | 1983 | 105 |
| 1973 | 35 | | |

**The direct statement that CWR was cheaper than jointed renewal.** On 26 February 1980 the Minister of
Transport told the House: "renewal of the track by continuous welded rail, which has now become the
cheapest form of renewal in most circumstances, will no longer be classified as subject to the ceiling
set on the board's investment" (HC Deb 26 February 1980, vol 979, cc524–5W). This is the operator's and
the Department's own statement of the cost ordering in 1980: CWR renewal cost **less** than the
alternatives, not more.

**Jointed bullhead renewal cost in the same years: `UNAVAILABLE`.** No fetched source states the cost of
renewing a track-mile of jointed bullhead on timber sleepers in the 1955–1985 period. Section 9 lists
the searches.

### 3.2 Routine maintenance cost

No British source fetched states a £ per track-mile-year for CWR and for jointed bullhead **in the same
year**. What the sources do state are measured proportions of maintenance effort, which are usable as
proportions and not as rates.

| Finding | Figure | Year of money | Scope | Source |
|---|---|---|---|---|
| Flat-bottom rail against bullhead rail: saving in gang time and money | 15 per cent of gang time, "about £330 per annum on a length of 6 miles of running line, or **£55 per mile**" | 1951 | A six-man gang maintaining 3 miles of double track (6 miles of running line) plus a mile of sidings, 264 man-hours a week. Saving arises from removing coach screws, chair bolts and keys from plain line. | Institution of Civil Engineers, Railway Engineering Division, discussion on "Methods of effecting economy in tracks maintenance and renewal", 1951, contribution of Mr M. G. R. Smith, doi 10.1680/idivp.1951.12670 |
| Share of gang time spent on rail joints | 30 per cent assumed in the paper; a speaker put the measured figure "nearer 20 per cent" | 1951 | Same six-man gang and 264 man-hours a week | Same |
| Saving if plain-line joints were eliminated entirely | 39 man-hours a week on packing, plus 21 man-hours on fishplate turning, oiling and creep adjustment: 60 of 264 man-hours, about 23 per cent | 1951 | Same | Same |
| Share of rail failures occurring at rail ends | 56 per cent | 1950 data, reported 1951 | Western Region figures | Same |
| Effect of CWR on rail life | extension of rail life "by between 30 per cent and 40 per cent", plus "savings in the cost of track maintenance" | 1970 report on 1969 events | British Railways' own statement of the advantages; no money figures | Ministry of Transport, *Report on the derailments that occurred on continuous welded rail track at Lichfield, Somerton and Sandy … 1969*, Major C. F. Rose, 16 February 1970 |
| CWR mileage growth | 200 miles in 1959 to nearly 4,000 miles in 1968 | — | British Railways network | Same |
| Weld straightening: effect on CWR tamping | 9 per cent reduction in CWR maintenance tamping, "worth £1.47M/annum" | 1987 | Whole British Rail CWR network | Wiseman P. W., *A cost/benefit study of in-track weld straightening …*, TM-TM-031, British Rail Research, 1987, RSSB SPARK item pb005413 |

The 1987 figure shows the shape of CWR maintenance: it is dominated by tamping, not by joint work. The
1951 figures show the shape of jointed maintenance: joint work is 20–30 per cent of the gang's time.
Neither gives a rate per track-mile-year.

### 3.3 Whole-network maintenance per track-mile, for scale

| Figure | Unit | Year of money | Scope as stated | Source |
|---|---|---|---|---|
| **£13,700** (Scotland) and **£15,100** (England and Wales) | per single track mile | 1977 | "spending on infrastructure — track, signalling, and electric track equipment — per single track mile"; "excludes capital expenditure and spending not allocated to a single region" | HC Deb 20 June 1978, vol 952, cc151–2W |
| **COMPUTED £9,383** (England and Wales) | per track kilometre | 1977 | £15,100 ÷ 1.609 | Same |
| **£37,000** | per track km per year | 2011-12 to 2015-16, 2015-16 prices | "We calculated track maintenance expenditure to be £37,000 per year per km of track" — the whole maintenance budget divided by track length | ORR, *PR18 econometric top-down benchmarking of Network Rail*, July 2018, Appendix A paragraph 34 |
| **£31,000** | per track km per year | 2014-15 and 2015-16 | "an average MDU spent £31,000 to maintain 1 km of track. This measure should be considered carefully as the budget in question was **not spent on track only**" | Same, Appendix B paragraph 10 |
| **£49,000** | per track km per year | 2014-15 to 2023-24 average, 2023-24 prices | Average maintenance delivery unit expenditure per track-km; range £19,000 (Perth) to £113,000 (Euston) | ORR, *Cost benchmarking of Network Rail's maintenance and renewals expenditure: annual report 2023 to 2024*, paragraph 2.8 |
| **£50,300** | per equated track mile | 2006-07 | Total maintenance cost £1,146m ÷ 22,770 equated track miles; the normaliser weights track length for CWR against jointed, S&C count, line speed and tonnage | Network Rail, *Annual Return 2007*, Table 173 |

The 1977 and 2015-16 figures are **not** the same quantity and must not be divided one by the other
without saying so. The 1977 figure is revenue spending on track, signalling and electrification
equipment per single track mile. The ORR figures are maintenance only, all assets, divided by
track-kilometres. Presenting the ratio as a real-terms change requires a deflator, which this report
does not supply.

### 3.4 Cost against rail weight and speed standard

No fetched British source prices track classes separately by rail weight and line speed. The nearest
measured statements are:

| Statement | Figure | Year of money | Scope | Source |
|---|---|---|---|---|
| HS2 new-build permanent way, average rate | **£1,431 per route metre** single track; **£2,273** two track; **£3,686** four track | Q2 2011 | Base construction cost only: rail, sleepers, ballast, cess walkway, track drainage and high-security fencing. Excludes switches, earthworks, design, risk and optimism bias. | HS2 Ltd, *HS2 Cost and Risk Model Report*, March 2012, Appendix A |
| The same report's warning on rate uncertainty | The previous (Arup) permanent-way rate was **£860** per route metre; the current (Davis Langdon) rate is **£1,431**, "typically 66% higher", because "the Arup rates for ballast and sleepers were below current market rates" | Q2 2011 | Same | Same, paragraph 2.1.4 |
| Share of construction cost | permanent way "previously 5%" of construction cost | 2011 | Same | Same |
| Rail section change | British Rail adopted 56 kg/m (113A) as standard in the 1960s; Railtrack began using 60 kg/m in about 2000 | — | Great Britain | *Railway Gazette International*, 1 February 2000, "Steel sleepers invade concrete territory" |
| Network Rail composite plain-line renewal rate | **£248 per metre** (that is £248,000 per track km) | 2006-07 | "the average expenditure per composite metre of rail, sleeper and ballast delivered", and it "allow[s] for certain central overheads"; measured on the live operational railway | Network Rail, *Annual Return 2007*, Table 178 |
| ORR full and partial plain-line renewal unit costs | full plain-line renewal **£1.5m to £2.3m per km**; partial **£0.4m to £0.6m per km** | 2019-20 to 2024-25, prices of each year as reported | Full renewal replaces rail, sleepers and ballast; partial renewal replaces some components | ORR, *Benchmarking of Network Rail's maintenance and renewals expenditure, 2024 to 2025*, paragraph 3.7 |

`UNAVAILABLE`: a British source that prices a 98 lb/yd 120 km/h secondary line against a 110–113 lb/yd
160–200 km/h main line against a 60 kg/m 225 km/h line, with the same scope and year.

---

## 4. Question 2 — Slab track against ballasted track

No British measured cost comparison was found. The following are the fetched non-British measurements
and studies. All are ratios or per-kilometre figures for a double-track high-speed line unless stated.

### 4.1 Capital construction cost ratio, slab divided by ballasted

| Ratio | System and place | Year of money | Scope | Source |
|---|---|---|---|---|
| **1.3 to 1.5** | Summary of European and Japanese practice | 2001 report | Construction cost of slab track divided by ballasted track | Tayabji S. and Bilow D., *Concrete slab track: state of the practice*, Portland Cement Association / Federal Railroad Administration, 2001, railtec.illinois.edu copy |
| **1.27** | Rheda, HSL-South (Netherlands), Esveld life-cycle study | 1999 | Superstructure, **excluding the concrete slab** | Reported in the KTH thesis below |
| **1.9 earthworks, 1.5 tunnel, 3.8 viaduct** | Rheda 2000, Köln–Rhein/Main (Germany), Tifsa study | 1999 | Superstructure including concrete slab | Same |
| **2.02 to 2.11** | Madrid–Seville and Madrid–Barcelona trial sections, Rheda applied hypothetically | 1997–2000 | Superstructure including slab | Same |
| **1.44** | Züblin, Mannheim–Stuttgart (85 per cent tunnel) | 1997 | Superstructure | Same |
| **2.86** | Rheda, France | 1997 | Superstructure | Same |
| **1.5 (chosen), 2.37 (measured)** | Rheda 2000, Spain | 2013 study | Superstructure | Same |
| **1.3 (LVT, EDILON), 1.5 (Shinkansen, Rheda)** | Values adopted for a Spanish life-cycle model | 2015 | Construction cost | KTH (Royal Institute of Technology) dissertation, *LCC approach for high-speed ballastless tracks*, 2015 |
| **1.4, with literature up to 2.0; break-even at 1.5** | Swedish Transport Administration tunnel study | — | Track investment per km | Swedish Transport Administration / KTH, *LCC-analys för val av spårkonstruktion i tunnlar* |
| **€1.2m against €0.9m per km** | Shinkansen slab against ballasted, Italian project data | 2018 | Double track, 1 km, construction including rails, slabs/sleepers, fastenings, ballast, sub-ballast, embankment | Pratico F. G. and Giunta M., *LCC-based appraisal of ballasted and slab tracks*, Baltic Journal of Road and Bridge Engineering 13(4), 2018 |

### 4.2 Annual routine maintenance ratio, slab divided by ballasted

| Ratio | System and place | Year | Source |
|---|---|---|---|
| **0.18 to 0.33** | Shinkansen lines | to 2001 | Tayabji and Bilow 2001 |
| **0.20 to 0.33** | Shinkansen: Tohoku 0.33 (1994), Sanyo 0.20 (1994), Sanyo 0.25 (2001) | 1994–2001 | Reported in the KTH 2015 thesis |
| **0.20** | Rheda 2000, Mannheim–Stuttgart, 1989–1994 measurement | 1989–1994 | Same |
| **0.10 to 0.15** | Rheda 2000, Berlin–Hannover (proposed by Münchschwander) | 1998–1999 | Same |
| **0.46** | Madrid–Barcelona, assumed | 1999 | Same |
| **0.8** | LVT, from a Portland Cement Association life-cycle study | 2008 | Same |
| **0.777** | LVT against ballasted, Portland Cement Association life-cycle study | — | Same |
| **8 against 30** (thousand euro) | Annual maintenance per km, Shinkansen slab against ballasted, Italian data | 2018 | Pratico and Giunta 2018 |

### 4.3 British slab track

`UNAVAILABLE`. No fetched British source gives a measured cost per track-km for British Rail PACT slab
track, Channel Tunnel Sonneville LVT, or HS1/CTRL slab track, nor an annual routine maintenance rate for
any of them. Section 9 lists the searches.

Note on the use of a ratio: the sources show slab track capital between about 1.3 and about 2.0 times
ballasted, with the lower end in tunnels and the higher end on viaducts and in France, and routine
maintenance between about 0.2 and about 0.5 of ballasted. A single number for British conditions is not
established by any of them.

---

## 5. Question 3 — What Network Rail's maintenance and renewal figures contain

### 5.1 What the per-track-kilometre maintenance figures contain

Network Rail's Regulatory Financial Statements report maintenance in six regionally managed lines plus
centrally managed lines. The track line for Great Britain is:

| Year | Track maintenance £m | Total maintenance £m | Track share | Source |
|---|---:|---:|---:|---|
| 2023-24 (rebased to 2024-25 prices) | 873 | 2,262 | 38.6 per cent | Network Rail Infrastructure Limited, *Regulatory Financial Statements*, year ended 31 March 2025, Statement 3.2 |
| 2024-25 | 841 | 2,122 | 39.6 per cent | Same |
| 2025-26 | 1,006 | 2,584 | 38.9 per cent | Network Rail Infrastructure Limited, *Regulatory Financial Statements*, year ended 31 March 2026, Statement 3.2 |

The track line is not plain line alone. The ORR states that maintenance delivery units "inspect,
service and maintain track, **off track** (line side vegetation, boundaries, drainage), signalling,
electrical power and fixed plant assets" (ORR, *PR18 econometric top-down benchmarking of Network Rail*,
July 2018, Appendix B paragraph 4). Switches and crossings have no separate maintenance line in the
Regulatory Financial Statements; they sit inside Track. Network Rail's renewals reporting does separate
them: in 2024-25 track renewals comprised full plain line 28 per cent, partial plain line 28 per cent,
switches and crossings 30 per cent, and refurbishment and other 13 per cent (ORR 2024-25 benchmarking
report, paragraph 3.4).

The ORR also states explicitly that the per-track-kilometre figure is a whole-budget figure: "An
average MDU spent £31,000 to maintain 1 km of track. This measure should be considered carefully as the
budget in question was not spent on track only" (PR18 report, Appendix B paragraph 10). The same report
puts the whole-maintenance rate at £37,000 per track km per year (Appendix A paragraph 34).

Consequently:

- The applied pakset figure of **£21,400 per track-km-year at 2015-16 prices** is consistent with the
  **track asset line only**. Total maintenance in 2015-16 was £1,248m as stated in the ORR's PR18
  report, and track-km was 31,194 (ORR infrastructure statistics 2015-16), which is £40,000 per
  track-km; £21,400 is 53.5 per cent of that. (The ORR's annual efficiency and finance assessment gives
  £1,275m for the same year on a different price basis, which would make the share 52.4 per cent.)
  `COMPUTED`, and an inference, not a published apportionment. It is close to the track share of about
  39–40 per cent in the 2023-26 statements, but the 2015-16 apportionment is not published, so the
  correspondence is indicative only.
- That track asset line **includes switches and crossings and off-track (drainage, fencing, vegetation)**.
- The **pure plain-line routine maintenance rate per track-km-year is `UNAVAILABLE`**. Network Rail and
  the ORR publish the track total, the activity-level maintenance unit costs, and the split of
  maintenance between delivery units (59 per cent) and regional or central management (41 per cent,
  covering such work as structures examinations and major plant), but not a plain-line-only rate.

The activity-level maintenance unit costs that Network Rail did publish, for the nine activities whose
data it judged reasonably accurate, are the closest measured disaggregation available:

| Activity | Unit | Unit cost, £ | Year of money |
|---|---|---:|---|
| Rail changing | rail yards | 74 | 2006-07 |
| Re-sleepering | each sleeper | 143 | 2006-07 |
| S&C unit renewal | each half set | 9,877 | 2006-07 |
| Replacement of S&C bearer | each | 271 | 2006-07 |
| Visual inspection (patrolling) | track mile | 40 | 2006-07 |
| Manual correction of plain-line track geometry | track yard | 14 | 2006-07 |
| Point end routine maintenance | each point end | 156 | 2006-07 |
| Signals routine maintenance | each signal | 108 | 2006-07 |
| Track circuits routine maintenance | each track circuit | 125 | 2006-07 |

Source: Network Rail, *Annual Return 2007*, Table 174. Network Rail states that about 53 per cent of
maintenance cost was covered by these unit costs at that date, and that they were "not yet robust enough
for rigorous benchmarking". They are therefore activity rates, not a complete plain-line total.

### 5.2 New-build plain line on a prepared formation against renewal on a live railway

| Figure | Unit | Year of money | Scope | Source |
|---|---|---|---|---|
| **£1,431** | per route metre, single track | Q2 2011 | **Greenfield new build**: base construction cost of rail, sleepers, ballast, cess walkway, track drainage and high-security fencing, on a formation built under a separate earthworks line item. Excludes switches, design and risk. | HS2 Ltd, *HS2 Cost and Risk Model Report*, March 2012, Appendix A |
| **£2,273** two track, **£3,686** four track | per route metre | Q2 2011 | Same, per route metre of a two-track or four-track route | Same |
| **£248** | per track metre | 2006-07 | **Live operational railway**: composite plain-line renewal of rail, sleeper and ballast, including certain central overheads | Network Rail, *Annual Return 2007*, Table 178 |
| **£1.5m to £2.3m** | per track km | 2019-20 to 2024-25 | Full plain-line renewal on the operational network | ORR 2024-25 benchmarking report, paragraph 3.7 |
| **£0.4m to £0.6m** | per track km | 2019-20 to 2024-25 | Partial plain-line renewal | Same |
| **£470,000** (concrete sleepers) and **£275,000** (steel sleepers) | per track km | 1999–2000 | Complete track replacement; the £470,000 is the figure given by a Railtrack area civil engineer, the £275,000 the steel alternative; Corus separately claimed a ballast and handling saving of £37,000 per km | *Railway Gazette International*, 1 February 2000, "Steel sleepers invade concrete territory" |
| **£758,000** | per track km | 1999 | Settle–Carlisle blockade, November 1999: 24 km of track relayed, about 100,000 tonnes of ballast, drainage works, total £18.2m. `COMPUTED` £18.2m ÷ 24 km | Same |

The ordering is clear and is the opposite of the assumption that renewal is cheaper than new build:
**a full renewal on a live operational railway costs more per track-kilometre than a greenfield
new-build permanent way on a prepared formation**, because the renewal carries possession, access,
disposal and night-working costs that the greenfield contract does not. The 2006-07 composite rate
(£248 per track metre) is lower than the 2023-24 full-renewal rate (£1,500–2,300 per track metre) partly
because construction prices rose and partly because the later figure is a full renewal rather than a
composite average.

---

## 6. Question 4 — Pre-1830 ways

### 6.1 What was found

The only fetched source that gives a cost per mile for the pre-1830 period, split into a component list,
is Tredgold's 1825 treatise. It gives **estimates and averages, not as-built measurements**, and says so.

| Figure | Unit | Year of money | Scope | Source |
|---|---|---|---|---|
| **£5,000** | per mile | 1825 | "The average cost of a proper rail-road, with a double set of tracks, will not be less than £5,000 per mile, when all the expenses in our list are included, and the works are done in a good and substantial manner." Double track, all items including land, formation, bridges, permanent way, toll houses and inclined-plane engines. | Tredgold T., *A Practical Treatise on Rail-Roads and Carriages*, 1825, chapter VIII |
| **£4,000** | per mile | 1825 | "general average of a number of rail-roads, (some tram-rails, others edge-rails, some of cast iron, others of wrought iron,) containing upwards of 500 miles, is as nearly as possible £4,000 per mile, allowing them a double set of tracks", quoted by Tredgold from the *Quarterly Review*, No. 62, p. 363. The same writer extends the average to £5,000 a mile for the imperfections of the old roads. | Same |
| **£3,915** | per mile | 1825 | Mr Chapman's estimate for the Newcastle–Carlisle rail-road | Same |
| **£100** | per mile per year | 1825 | "The repairs, renewals, and other annual expenses … will not average less than 5 per cent on the cost of those articles, and that cost may be estimated … at £2,000 per mile. Hence the annual expense will be £100 per mile." An estimate of routine repair, not a measurement. | Same |
| **£10,000** per mile canal; **£1,500** per mile turnpike; **£100** per mile per year turnpike repairs | per mile | 1825 | Comparison figures given by Tredgold for the same trade | Same |

Tredgold's cost list separates the items, which is what a formation-against-permanent-way split needs.
Items 3, 4 and 5 are formation and drainage ("cutting, embanking, and levelling the ground for the
road"; "ditches, drains, culverts, fences, and gates"; "bridges, tunnels, and retaining walls"). Items 6
and 7 are the permanent way ("blocks for supporting the rails, broken stone for bedding the blocks …
including labour in fixing"; "rails, chairs, pins, and fixing, including pointers and turn-out rails").
**Tredgold gives no price against any individual item**, so a measured split of formation against
permanent way for 1825 is `UNAVAILABLE`.

Stockton and Darlington, from Whishaw 1842: authorised capital £150,000 in shares and £100,000 by loan;
main line and branches 38.129 miles; rails originally 28 lb/yd fish-bellied, later 35 lb, then 64 lb
single parallel in chairs on stone blocks, wooden cross sleepers and elm blocks. `COMPUTED`
£250,000 ÷ 38.129 miles = £6,557 per mile, but that capital includes locomotives, about 5,000 wagons,
depots and the coal drops, so it is not a permanent-way rate and is not used as one.

### 6.2 What could not be found

| Item sought | Status |
|---|---|
| Wooden waggonway cost per mile, 1700–1800 (Tyneside, Shropshire) | `UNAVAILABLE` |
| Cast-iron plateway cost per mile (Surrey Iron Railway 1803, Lake Lock, Peak Forest) | `UNAVAILABLE` |
| Cast-iron edge railway cost per mile (Jessop 1789 Loughborough–Nanpantan, Penrhyn, Middleton) | `UNAVAILABLE` |
| Formation and permanent way split for any pre-1830 way | `UNAVAILABLE` |
| Routine annual maintenance per mile for any pre-1830 way other than the Tredgold estimate | `UNAVAILABLE` |

The Surrey Iron Railway figure used in the existing pakset evidence (£8.6 per km-year, 1820s) was not
re-verified in this session.

---

## 7. Question 5 — Victorian and Edwardian permanent way, and narrow gauge

### 7.1 Installed cost of one mile of single way

| Figure | Unit | Year of money | Scope | Source |
|---|---|---|---|---|
| **£1,572 8s 5d** gross, **£714 8s 3d** credit for old material, **£858 0s 2d** net | per mile of single way | 1884 contract prices, published 1902 | Relaying the Midland Railway standard bullhead way: rail, chairs, sleepers, ballast, labour. Excludes formation. Quantities and prices are in a table that is an image in the source and could not be read; only the totals are verified. | *Encyclopaedia Britannica*, 10th edition (1902), "Railway", Part 27, Permanent Way, statement prepared by Alfred A. Langley, engineer of the Midland Railway |
| **£50,652** per mile, of which **£38,112** works and stations, **£6,276** land and compensation, **£1,681** carriages and wagons, **£1,305** engines and tenders | per mile | to 1838–1840 | London and Birmingham Railway, whole undertaking. The permanent way is inside "works and stations" and is not separated. | Whishaw F., *The Railways of Great Britain and Ireland practically described and illustrated*, 1842 |

### 7.2 Routine maintenance of the way, per mile per year, 1839–1840

Whishaw records the maintenance-of-way charge for several railways. These are the years 1839–1840 and
the money is of those years. Most are early in the life of the line, and several sources say so.

| Railway | Figure | Scope as stated | Note |
|---|---|---|---|
| Aylesbury Railway | **£50 per mile** | "the annual cost of keeping the way in order to be 50l. a mile"; twelve waymen at 13s a week | Horse-worked, single track |
| Paisley and Renfrew Railway | **£48 per mile** | maintenance of way £1,200 a year | Short line, early years |
| Leicester and Swannington Railway | **£130 14s per mile** | "The maintenance of way for the three years cost at the rate of 130l. 14s. per mile" | Three-year average |
| Dublin and Kingstown Railway | **about £185 per mile** | "cost of maintenance of way and works for one year, ending February 28th, 1839, was 1114l. 10s. 5d., or about 185l. per mile" | Includes works as well as way; number of tracks not stated in the passage read |
| Bolton and Preston Railway | **£214 per mile per annum** | "The maintenance of way is stated to have cost at the rate of 214l. per mile per annum, or 2140l. for the whole line" | Ten-mile line |

Source for all five: Whishaw 1842, the entry for each railway. The spread from £48 to £214 per mile-year
across lines of different traffic in the same two years is the measured range; it is not a class value.

### 7.3 Rail price per ton, and the cost-against-weight relation

| Figure | Unit | Year of money | Scope | Source |
|---|---|---|---|---|
| **£655 per tonne** for BS95R bullhead, 47 kg/m, and **£655 per tonne** for BS113A flat bottom, 56 kg/m | per tonne | 2011 | Supplied in standard 18.288 m lengths, "for jointed track" and "for welded track" at the same price | Davis Langdon, *Spon's Civil Engineering and Highway Works Price Book 2011*, Class S: Rail Track |
| **£62 each** prestressed concrete sleeper, BR type F27, 2525 × 264 × 204 mm | each | 2011 | Supplied | Same |
| **£26 each** timber sleeper, 2600 × 250 × 130 mm, French maritime pine | each | 2011 | Supplied | Same |
| Rails 82–86 lb/yd; chairs 31–55 lb each; 11 sleepers per 30 ft rail length (2 ft 9 in centres); sleepers 10 in × 5 in × 9 ft, creosoted with about 2.5 gallons each | — | 1898–1902 | British standard bullhead way | *Encyclopaedia Britannica*, 10th edition (1902), "Railway", Part 27 |

The 2011 price book prices both the 47 kg/m and the 56 kg/m rail at the same rate per tonne. Rail cost
per metre is therefore proportional to rail weight; the cost of the whole way per metre is not, because
sleepers, chairs or fastenings, and ballast are priced per piece or per volume and their number per
metre does not change with rail weight. This is the mechanism behind any linear cost-against-weight
relation, and it is a pricing structure, not a measurement of a particular line.

`UNAVAILABLE`: a verified per-ton series for wrought-iron rail 1830–1870 against Bessemer or Siemens
steel rail 1870–1914. No fetched source gave one. The 1902 encyclopaedia states only that wrought-iron
rails on early railways lasted about twenty-five years and later iron rails five to ten years, and that
a steel bullhead rail outlasts fifteen to eighteen iron rails (R. Price Williams), which is a life
statement, not a price.

### 7.4 Narrow gauge

`UNAVAILABLE` for every item: construction cost per mile, formation width, and routine maintenance per
mile-year, for the Festiniog, Welsh Highland (1922 contract), Lynton and Barnstaple, Isle of Man,
Southwold, Corris and Vale of Rheidol. No fetched source gave a verified figure.

The figure already in the pakset evidence — Welsh Highland 1922 contract at £409 in 1900 money per km at
40 lb/yd, against £1,101 for standard gauge at the same rail weight — was not re-verified in this
session and must not be treated as verified by this report.

---

## 8. What the evidence establishes about the two jumps under review

This section is analysis of the figures above, not a new measurement.

1. **The capital comparison mixes two different quantities.** The 1967 bullhead way value is an
   installed permanent-way price derived from an 1898 materials schedule plus an 1881–82 laying and
   ballast figure. The modern value is a **full renewal on a live operational railway in 2019–2025
   money**. Between them lie about 120 years of price change. The measured British figures that do
   exist for the intermediate period are £100,000 per track mile for CWR renewal in 1977 and about
   £155,000 per mile in 1995, which do not support a tenfold step between adjacent track classes in the
   same year.
2. **The operator stated the opposite ordering.** British Railways told Parliament in 1980 that CWR
   renewal "has now become the cheapest form of renewal in most circumstances" (HC Deb 26 February 1980,
   vol 979, cc524–5W). A capital value for CWR several times that of jointed bullhead is inconsistent
   with that statement unless the comparison is across eras rather than across track classes.
3. **The maintenance comparison is between a Victorian manual rate and a modern total.** The classic
   track maintenance value is a North Eastern Railway 1878 rate of £29–60 per km-year. The modern value
   is derived from a whole-maintenance or track-asset total divided by track-kilometres, which the ORR
   itself says "was not spent on track only", and which includes switches and crossings, off-track
   (drainage, fencing, vegetation) and the regional and central overheads. The measured British
   maintenance evidence for the mechanism of the difference is proportional, not absolute: joints were
   20–30 per cent of a maintenance gang's time in 1951, and flat-bottom rail removed 15 per cent of that
   time. That supports a saving of the order of a fifth to a third of routine maintenance from
   eliminating joints, not a factor of eight.
4. **The £1,431 per track metre figure is HS2's greenfield new-build rate, not an ORR renewal rate.**
   The HS2 Cost and Risk Model Report of March 2012 gives £1,431 per route metre for single-track
   permanent way at Q2 2011 prices, base cost, on a separately priced formation. The CP5 and CP6
   full-renewal rates cited in the current pakset target file (taken there from ORR/CEPA, table 4.3 of
   the 2018 CEPA report, and **not re-verified in this session**) are £1,451 and £1,411 per track metre.
   The two sets of figures are close in value and different in meaning: one is new build, the other is
   renewal on a live railway. The pakset target file attributes £1,431 per track metre to ORR/CEPA; that
   number is HS2's, and the ORR/CEPA numbers are £1,451 and £1,411. This is a source-attribution error in
   the target file, not a difference of measurement.

## 9. Register of figures sought but not verified

| Sought | Searched | Result |
|---|---|---|
| Cost per single-track mile of laying or renewing CWR against jointed bullhead on timber, 1955–1985, same year | Historic Hansard (written answers and debates 1947–1999) for cost per mile of relaying, track renewal, welded rail; Institution of Civil Engineers 1951 discussion; RSSB SPARK reports RR-STR-95-031, TM-TM-26/pb016962 and pb005593, TM-MF-168, TM-MF-209, TM-MF-216, TM-TM-031 | CWR £100,000/mile (1977, 1978–80) and £155,000/mile (1995) found; jointed bullhead per-mile figure not found. RSSB report bodies are not published; only abstracts are available. |
| Routine maintenance £ per track-mile-year for CWR and for jointed bullhead in the same year | Same | Proportional findings only (1951 gang-time percentages; 1987 tamping percentage). Absolute rates not found. |
| British slab track (PACT, Channel Tunnel LVT, HS1) capital and maintenance cost | Searches for slab track cost per km, PACT, Sonneville LVT, HS1 track cost | No British measured figure found. Non-British ratios recorded in section 4. |
| Plain-line-only routine maintenance £ per track-km-year | ORR cost benchmarking reports (2020, 2021, 2023, 2024), ORR PR18 econometric benchmarking 2018, Network Rail Regulatory Financial Statements 2022–2026, Network Rail Annual Returns 2006, 2007, 2012 | Not published. The track line includes S&C and off-track; only activity unit costs are disaggregated. |
| Pre-1830 waggonway, plateway and edge railway cost per mile | Nicholas Wood, *A Practical Treatise on Rail-Roads* (1825 and 1838 editions, full text read and searched); Tredgold 1825 full text; Whishaw 1842 full text | Only Tredgold's 1825 estimate and averages. No as-built figure for a named pre-1830 way. |
| Formation against permanent way split for an early way | Same | Tredgold gives the item list without prices; no split possible. |
| Rail price per ton, wrought iron 1830–1870 against steel 1870–1914 | Tredgold 1825; Wood 1838; 1902 encyclopaedia; Spon's 2011 | Only the 2011 price book (£655/tonne for both sections) and the 1884 Midland relaying total. No historical per-ton series verified. |
| British narrow gauge construction and maintenance per mile, and formation widths | Searches for Festiniog, Welsh Highland 1922, Lynton and Barnstaple, Isle of Man, Southwold, Corris, Vale of Rheidol costs | Nothing verified. |

## 10. Sources, with the pages actually read

1. HC Deb 27 May 1977, vol 932, cc1816–56.
   https://api.parliament.uk/historic-hansard/commons/1977/may/27/british-rail
2. HC Deb 20 June 1978, vol 952, cc151–2W.
   https://api.parliament.uk/historic-hansard/written-answers/1978/jun/20/railways-expenditure
3. HC Deb 26 February 1980, vol 979, cc524–5W.
   https://api.parliament.uk/historic-hansard/written-answers/1980/feb/26/british-railways-track
4. HC Deb 11 March 1980, vol 980, cc1297–308.
   https://api.parliament.uk/historic-hansard/commons/1980/mar/11/sheffield-manchester-woodhead-rail-link
5. HC Deb 26 July 1984, vol 64, cc758–60W.
   https://api.parliament.uk/historic-hansard/written-answers/1984/jul/26/british-rail
6. Institution of Civil Engineers, Railway Engineering Division, discussion on "Methods of effecting
   economy in tracks maintenance and renewal", 1951.
   https://doi.org/10.1680/idivp.1951.12670
7. Ministry of Transport, *Report on the derailments that occurred on continuous welded rail track at
   Lichfield, Somerton and Sandy … 1969*, Major C. F. Rose, 16 February 1970 (summary page).
   https://www.railwaysarchive.co.uk/docsummary.php?docID=1272
8. Cannon D. F. and Watson A. S., *Conversion of bolted track to CWR: quality requirements and the basis
   for a working guide*, RR-STR-95-031, British Rail Research, 1995 (abstract).
   https://www.rssb.co.uk/spark/sparkitem/pb015065
9. Round D. J., *A cost benefit analysis of CWR versus jointed track in low category lines*, TM-TM-26,
   British Rail Research, 1986 (abstract). https://www.rssb.co.uk/spark/sparkitem/pb016962 and
   https://www.rssb.co.uk/spark/sparkitem/pb005593
10. Wiseman P. W., *A cost/benefit study of in-track weld straightening …*, TM-TM-031, British Rail
    Research, 1987 (abstract). https://www.rssb.co.uk/spark/sparkitem/pb005413
11. HS2 Ltd, *HS2 Cost and Risk Model Report*, March 2012.
    https://assets.publishing.service.gov.uk/media/5a7490b040f0b61938c7e79a/hs2-cost-and-risk-model-report.pdf
12. Network Rail, *Annual Return 2007*, Tables 173, 174, 178.
    https://www.networkrail.co.uk/wp-content/uploads/2019/05/2007-annual-return.pdf
13. Network Rail Infrastructure Limited, *Regulatory Financial Statements*, year ended 31 March 2025,
    Statement 3.2. https://www.networkrail.co.uk/wp-content/uploads/2025/10/NRIL-Regulatory-Financial-Statements-2025.pdf
14. Network Rail Infrastructure Limited, *Regulatory Financial Statements*, year ended 31 March 2026,
    Statement 3.2. https://www.networkrail.co.uk/wp-content/uploads/2026/09/NRIL-Regulatory-Financial-Statements-2026.pdf
15. ORR, *PR18 econometric top-down benchmarking of Network Rail*, July 2018.
    https://www.orr.gov.uk/sites/default/files/om/pr18-econometric-top-down-benchmarking-of-network-rail.pdf
16. ORR, *Cost benchmarking of Network Rail's maintenance and renewals expenditure: annual report 2023
    to 2024*. https://www.orr.gov.uk/sites/default/files/2024-12/cost-benchmarking-of-network-rail-annual-report-2023-2024.pdf
17. ORR, *Benchmarking of Network Rail's maintenance and renewals expenditure, 2024 to 2025*.
    https://www.orr.gov.uk/benchmarking-network-rails-maintenance-and-renewals-expenditure-2024-2025/3-track-renewals
    and https://www.orr.gov.uk/media/28805/download
18. ORR, *Rail infrastructure, assets and environmental 2015-16 annual statistical release* (15,799
    route km; 31,194 track km). https://dataportal.orr.gov.uk/media/1116/rail-infrastructure-assets-environmental-2015-16.pdf
19. ORR, *Annual efficiency and finance assessment of Network Rail 2016-17* (total maintenance
    £1,275m in 2015-16). https://www.orr.gov.uk/sites/default/files/om/annual-efficiency-and-finance-assessment-2016-17.pdf
20. Davis Langdon, *Spon's Civil Engineering and Highway Works Price Book 2011*, Class S: Rail Track
    (abstract). https://www.taylorfrancis.com/chapters/mono/10.1201/9781482266733-42/class-rail-track-davis-langdon
21. *Railway Gazette International*, 1 February 2000, "Steel sleepers invade concrete territory".
    https://www.railwaygazette.com/news/2000/02/01/steel-sleepers-invade-concrete-territory/
22. *Encyclopaedia Britannica*, 10th edition (1902), "Railway", Part 27, Permanent Way.
    https://www.1902encyclopedia.com/R/RAI/railway-27.html
23. Tredgold T., *A Practical Treatise on Rail-Roads and Carriages*, 1825, chapter VIII (full text).
    https://archive.org/details/apracticaltreat02tredgoog
24. Whishaw F., *The Railways of Great Britain and Ireland practically described and illustrated*,
    1842 (full text). https://archive.org/details/railwaysgreatbr00whisgoog
25. Nicholas Wood, *A Practical Treatise on Rail-Roads*, 1825 and 1838 editions (full text read and
    searched; no construction cost per mile found).
    https://archive.org/details/apracticaltreat01woodgoog and
    https://archive.org/details/apracticaltreat00woodgoog
26. Tayabji S. and Bilow D., *Concrete slab track: state of the practice*, 2001.
    https://railtec.illinois.edu/wp/wp-content/uploads/Tayabji-and-Bilow-2001-Concrete-Slab-Track-State-of-the-Practice.pdf
27. Pratico F. G. and Giunta M., *LCC-based appraisal of ballasted and slab tracks: limits and
    potential*, Baltic Journal of Road and Bridge Engineering 13(4), 2018.
    https://bjrbe-journals.rtu.lv/bjrbe/article/download/bjrbe.2018-13.429/447/773
28. KTH, *LCC approach for high-speed ballastless tracks*, 2015.
    https://urn.kb.se/resolve?urn=urn:nbn:se:kth:diva-191159
29. Swedish Transport Administration / KTH, *LCC-analys för val av spårkonstruktion i tunnlar*.
    https://urn.kb.se/resolve?urn=urn:nbn:se:trafikverket:diva-5914

## 11. Theory-of-mind audit

The text was read as a reader who knows nothing of the session that produced it. Checked: every
specialised term used for a comparison (route-kilometre, track-kilometre, plain line, S&C, off-track,
CWR, bullhead, flat bottom, composite renewal, equated track mile, formation) is defined in section 2;
every figure carries its year of money and its scope; every ratio is labelled as a ratio; every
arithmetic result is labelled `COMPUTED` with its operands; every unverified item is marked `UNAVAILABLE`
and appears in the register in section 9; and section 8 is labelled as analysis rather than measurement.
One known limitation remains and is stated in the text: the 1884 Midland quantity and price table is an
image in the source, so only its total is verified.
