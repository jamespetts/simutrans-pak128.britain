---
status: draft
verified: New ex-15 @ working tree, 2026-11-29
---
# Rail multiple units, carriages and wagons: overhaul intervals

**Covers**: the overhaul interval (the distance after the last overhaul at which a major works
event is due, the field `max_distance_between_overhauls`) and event sequence for `rail-mu`,
`rail-carriage` and `rail-wagon`; which works event the field should represent; the measured
intervals and the gaps. The evidence register is
[wear-rows-rail-mu-carriages-wagons.csv](wear-rows-rail-mu-carriages-wagons.csv). Field and event
definitions are in [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md).

**Terms.** C1-C6 are the British Railways coded repair grades: C1 is the fullest (lift, bogies,
brakes, body, retrim, repaint) and C6 is body repairs without lifting in the 1966 carriage code;
modern C6 scopes are wider. HAA is the air-braked merry-go-round coal hopper; DMU and EMU are
diesel and electric multiple unit; IET is Intercity Express Train; LU is London Underground.

Every figure was read from the page named; the documents are in the Sources. The Historical
Model Railway Society (HMRS) entries ME0194 and ME0125 are archive-only; the 2018 IET figure is
paywalled and taken from [report 44](research-pricing-report-44.md) §1.9.

## 1. Multiple units

**The only measured whole-unit C6 interval found is eight years, and it is modern.** Northern
Trains' December 2023 notice for ten Class 158/9 units says the C6 is "based on the time between
overhaul (8 years)"
`[LITERATURE:https://www.find-tender.service.gov.uk/Notice/036434-2023]`. The pre-1948 five-year and
1948-1999 six-year figures in [report 45](research-pricing-report-45.md) §5 remain ESTIMATE.

**The BR-era documents give the depot examination sequence and the engine overhaul, not the C6.** BR 12014 Issue 1
sets the Eastern Region DMU examinations from No. 1 (2-4 days) to No. 7 (144-320 days), with No. 3
and No. 8 "not applicable"
`[LITERATURE:https://www.railcar.co.uk/assets/maintenance/standard-examination-issue-1-br12014.pdf]`.
BR 87264/1 (1965) has five-yearly entries, but the visible ones are components such as fire
extinguishers; it states no five-year whole-unit top exam
`[LITERATURE:https://www.railcar.co.uk/assets/maintenance/1965-03.pdf]`.

The 1970 Workshop Overhaul Schedule says:
"The periodicity of classified repair is 180,000 miles for all but Western Region engines; for
these the periodicity is 220,000 miles"
`[LITERATURE:https://preserved.railcar.co.uk/documentation/wos/engines-200hp.pdf]`. That is 289,682
km and 354,056 km, or 2.4 and 3.0 years at 120,000 km a car-year. It is an engine exchange, not a
C6, but it shows the BR-era heavy cycle was of the order of two to three years, not five or six.
The 1983 Sprinter (Class 150/155/156/158 family) design duty of five years or 350,000 miles
conflicts with the measured eight-year C6 in service
([report 44](research-pricing-report-44.md) §3 row 24).

LU confirms levels 1-3 as routine and levels 5-7 as heavy overhaul but publishes no periodicity;
its only cycle reference is "a two year programme every nine years" (Transport for London 2011,
para 233).

**Applied check.** `br-158.dat` and `br-365.dat` carry 960,000 km (8 years at 120,000 km a year);
`br-800.dat` carries 1,288,000 km (8 years at 161,000 km). The 1,288,000 km figure is the 161,000
km conversion, not the 158/365 value. The field should be the C6; exams and engine exchange are
routine maintenance.

## 2. Carriages

**Victorian.** No pre-1923 source separates heavy from light visits. The North Eastern Railway
(NER) passed 8,700 carriages through repairs on a stock of 3,281 in 1892, 2.65 works visits a
carriage-year, light and heavy together `[LITERATURE:https://archive.org/details/cu31924031260031]`.
The nearest measured heavy interval is the Great Western Railway's (GWR) 1935 capacity: 5,000 coach
repairs a year, "3,000 being in the nature of heavy repairs", on 8,948 vehicles, or 3.0 years heavy
and 1.8 years any visit `[LITERATURE:https://www.gracesguide.co.uk/Swindon_Works_in_1935]`. The
applied six years (band 5-8) is an ESTIMATE constrained by those figures and the measured annual total
([report 44](research-pricing-report-44.md) §5). The £62 Midland overhaul (report 44 §5) gives the
event cost, not the interval.
**Edwardian.** No measured 1890-1922 split was found; the applied five years (band 4-6)
is an interpolation, with the GWR 3.0-year heavy as its lower bound.

**BR Mk 1/2** (British Railways Mark 1 and 2 carriage stock). The 1965 Code of Practice's top event
is the full renovation at 9-11 years, with a second at 19-21 years; the 1966 chart puts a C1 at
year 10. Clause 5 says each Class A vehicle "will be fully renovated ... between the ninth and
eleventh year of life"; clause 6 repeats it for the interior
`[LITERATURE:https://www.railcar.co.uk/assets/documentation/workshops-overhaul-procedure.pdf]`.
The June 1966 procedure's chart is a nominal year-by-year sequence with a C1 at year 10, but its
note leaves the periods to mileage; it is a planning sequence, not a measured two-year interval. The
measured works durations are C1 20 days, C2 18, C3 14, C4 10; present averages run 8-76 days.

The 1996 Hansard figure — "the full vehicle overhaul is mileage based, but occurs approximately
every two years", with exams at one, three, six and twelve months — is a later practice for 1990s
InterCity West Coast push-pull stock, not the 1965 renovation
`[LITERATURE:https://hansard.parliament.uk/Commons/1996-03-11/debates/3523c0ba-a67a-4c8e-bb28-bb2605561e75/Railways(RollingStockMaintenance)]`.
**This is the largest correction.** If the field is to represent the heavy event, the
1948-1975 rung should be the full renovation at about ten years, not two; the two-year coded visit
is not supported by the 1966 document.

**Mk 3 and modern.** British Railways Mark 3 (Mk 3) stock. The original High Speed Train (HST)
practice was an annual workshop overhaul, 15 working days. The C4 bogie overhaul came at
600,000-750,000 miles (965,606-1,207,008 km, 4.0-5.0 years at 240,000 km a year), and the heavy
body/structural event at 10-12 years ([report 40](research-pricing-report-40.md) §1.9). The applied
two-year Mk 3 interval is between the annual overhaul and the C4; it is not a measured Mk 3 heavy
event. The IET heavy event at about 950 days (2.60 years) is STATED and matches the applied
workbook value of 2.6 years / 294,000 km.

## 3. Wagons

**The documented BR heavy cycle is seven years, with an annual light visit.** The Rail Accident
Investigation Branch (RAIB) report 02/2008 records that, before 1992, HAA and similar wagons had
General Repairs (GR) at wagon workshops on a seven-yearly cycle, with a full strip and, for most, a
new body; the annual cyclic maintenance included the Vehicle Inspection and Brake Test, and after
1992 GRs were done only as required
`[LITERATURE:https://assets.publishing.service.gov.uk/media/547c9032e5274a428d00017f/R022008_080131_King_Edward_Bridge.pdf]`.

The GWR capacity figures bound the works-visit rate: 8,000 repairs a year on 80,350 wagons is
10.0 years in 1935, and the 1952 capacity of 16,000
([wagon overhaul source analysis](wagon-overhaul-source-analysis.md) §2) is 5.0 years. The NER's
1892 figures, read from the page image, are **159,000 wagons repaired on 83,500 wagons, 1.90 works
visits a wagon-year**. This corrects [report 44](research-pricing-report-44.md), which records
75,000 on 79,366 (0.95); the printed page reads 159,000 and the stock is 83,500.

The Railway Clearing House (RCH) 1916 regulations (HMRS ME0125) are archive-only. The earlier
three-year figure in [report 36](research-pricing-report-36.md) is unsourced; the documented cycles
are 5-7 years (contract terms and the HAA GR) and 5-10 years (GWR capacity). The applied six years
is an ESTIMATE but sits inside the documented band. The field should represent the General Repair;
annual VIBT is routine maintenance.

## 4. What the engine field should represent

| Class | Event | Measured anchor | Applied value | Status |
|---|---|---|---|---|
| Multiple units | Whole-unit C6 | 8 yr, Class 158/9 (2023) | 960,000 km (158/365); 1,288,000 km (br-800) | Measured for 2000+; pre-2000 5/6 yr ESTIMATE |
| Carriages 1948-1975 | full renovation | 9-11 yr (1965 code) | 176,000 km = 2 yr at 88,000 km/yr | 1990s 2-yr practice, not the renovation |
| Carriages 1975-2000 | C4 bogie / heavy body | 4-5 yr / 10-12 yr (Mk 3) | 240,000 km = 2 yr at 120,000 km/yr | between the two measured events |
| Carriages 2000+ | IET heavy overhaul | 950 days = 2.6 yr | 294,000 km | Stated, paywalled |
| Wagons | General Repair | 7 yr, HAA (pre-1992) | 240,000 km = 6 yr at 40,000 km/yr | Estimate inside the 5-7 yr band |

The evidence register holds 35 rows.

## 5. What remains unavailable

- **A measured BR-era whole-unit C6 interval.** Route: BR C1-C6 instruction cards for multiple-unit
  stock, or British Rail Engineering Limited (BREL) AN 112/89 charge schedules (The National
  Archives, TNA).
- **A pre-1923 carriage heavy-repair interval.** London and North Western Railway (LNWR) Wolverton
  WOLV 1/5 accounts (National Railway Museum, NRM) and the Midland Carriage and Wagon (C&W) returns
  are the routes.
- **A wagon heavy interval between 1916 and 1964.** RCH 1916 regulations (HMRS ME0125), Chasewater
  RCH 4778 per-job schedules and HMRS ME0354 (1972-81) are the routes.
- **The Mk 3 coded intervals.** HMRS ME0194, the 1993 draft specification, is archive-only.
- **The IET 950-day figure.** Modern Railways, 27 December 2018, is paywalled.
- **LU periodicity.** The 1934 *Overhaul of Underground Rolling Stock* is library-only (London
  Transport Museum, LTM 36370).

## 6. The three most important gaps

1. **The multiple-unit C1-C6 instruction cards** would replace the 5- and 6-year estimates with a
   measured BR-era C6 interval.
2. **A pre-1923 carriage heavy-repair record** (Wolverton or the Midland returns) would replace the
   Victorian six-year and Edwardian five-year estimates.
3. **The RCH 1916 wagon regulations** would replace the six-year wagon estimate with the documented
   heavy cycle and money limits.

## Sources

- Northern Trains Ltd, *British Rail Class 158/9 C6 Overhaul*, notice 2023/S 000-036434, 11 Dec
  2023. https://www.find-tender.service.gov.uk/Notice/036434-2023
- British Railways Board, *BR 12014 Issue 1, Standard Examination Schedules, Diesel Multiple Units
  with Mechanical Transmission (Blue Square, White Circle), Eastern Region*, October 1973.
  https://www.railcar.co.uk/assets/maintenance/standard-examination-issue-1-br12014.pdf
- British Railways Board, *BR 87264/1, Standard Examinations, Diesel Multiple Unit Trains with
  Mechanical Transmission*, revised March 1965.
  https://www.railcar.co.uk/assets/maintenance/1965-03.pdf
- British Railways Board, *Workshop Overhaul Schedule, Amendment No. 83, D.M.U. 200 H.P. Engines*,
  January 1970. https://preserved.railcar.co.uk/documentation/wos/engines-200hp.pdf
- British Railways Board, *Workshops Overhaul Procedure Carriages Coded Repairs - Coaching Stock*,
  June 1966, including Code of Practice M.C.65/80 of 1 December 1965.
  https://www.railcar.co.uk/assets/documentation/workshops-overhaul-procedure.pdf
- Hansard, HC Deb 11 March 1996, vol. 273, *Railways (Rolling Stock Maintenance)*.
  https://hansard.parliament.uk/Commons/1996-03-11/debates/3523c0ba-a67a-4c8e-bb28-bb2605561e75/Railways(RollingStockMaintenance)
- Rail Accident Investigation Branch, *Report 02/2008, Derailment at King Edward Bridge,
  Newcastle, 13 January 2006*, p. 21 paras 87-91.
  https://assets.publishing.service.gov.uk/media/547c9032e5274a428d00017f/R022008_080131_King_Edward_Bridge.pdf
- Great Western Railway, *Swindon Works and its place in Great Western Railway History* (1935),
  "Carriage and Wagon Department". https://www.gracesguide.co.uk/Swindon_Works_in_1935
- Wilson Worsdell, "The North-Eastern Railway and its Engines", in *Round the Works of our Great
  Railways* (1893), pp. 102-103. https://archive.org/details/cu31924031260031
- RAIL 741, "First refurbished Networker back in traffic with FCC", 5 February 2014.
  https://www.railmagazine.com/news/fleet/first-refurbished-networker-back-in-traffic-with-fcc
- Transport for London Board, 29 June 2011, Item 10, *Rail & Underground Asset Benchmarking Initial
  Report*. https://content.tfl.gov.uk/Item10-Board-29-June-2011-RUP-asset-benchmarking.pdf
- HMRS, *Mk III, HST & Mk IIF coaches, draft overhaul specification*, SKU ME0194, 1993.
  https://hmrs.org.uk/mk-iii--hst---mk-iif-coaches--draft-overhaul-specification.html
- HMRS, *RCH Wagon repair regulations*, SKU ME0125, December 1916.
  https://hmrs.org.uk/rch-wagon-repair-regulations.html
- Modern Railways, 27 December 2018, on the IET heavy overhaul (paywalled; via
  [report 44](research-pricing-report-44.md) §1.9).
- [Report 36](research-pricing-report-36.md); [report 40](research-pricing-report-40.md) §1.9;
  [report 44](research-pricing-report-44.md) §1.9 and §5;
  [report 45](research-pricing-report-45.md) §5;
  [report 52](research-pricing-report-52.md) §5;
  [wagon overhaul source analysis](wagon-overhaul-source-analysis.md) §2-§3.
