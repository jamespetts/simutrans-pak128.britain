# Overhaul duration — evidence report

**Area:** `overhaul-duration`. **Register:** 30 rows in
[wear-rows-overhaul-duration.csv](wear-rows-overhaul-duration.csv). **Date:** 2026-11-29.

## 1. The field and the applied values

`overhaul_month_tenths` sets the length of a major works visit. The engine divides it by ten and
applies the result as a **wait lock**: the vehicle cannot re-enter service until the period
expires [CODE New ex-15, `vehicle_t::get_maintenance_duration`]. The field therefore measures
**total out-of-service time**.

Three terms are used. **Works time** is time inside the workshop, from stripping to
release. **Out-of-service time** is time from leaving service to returning, including travel,
queueing for a workshop place and waiting for a spare. An **exchange unit** is a reconditioned
component, or a complete vehicle, that takes over the duty while the original is repaired.

Flat defaults are steam 1.5 months (45.6 days), diesel and electric locomotive
0.8 (24.3), carriage 0.5 (15.2), wagon 0.2 (6.1), multiple unit 0.4 (12.2), bus 0.5 (15.2),
lorry 0.3 (9.1), van 0.1 (3.0), tram 0.4/0.5/0.8 (12.2/15.2/24.3), ship 0.4 (12.2) and
aircraft 0.8 (24.3). The `.dat` files contain the values 0, 1, 2, 4, 5, 7, 8, 10
and 15, with 15 on 471 objects and 5 on 2,189 [CODE New ex-15 working tree, 2026-11-29]. No file
carries 3, so a lorry value of 0.3 is nowhere applied.

## 2. Works time by class and era

| Class | Event | Evidence | Days |
|---|---|---|---|
| Steam, 1920 | Heavy repair, Classes A and B | L&YR works instruction | 18-21 |
| Steam, 1920 | Heavy repair, all classes, outturn | L&YR shop summary, April-May | 38.3 in shop; 45.4 with finishing outside |
| Steam, 1951-60 | General repair (boiler lifted) | Landau, six classes | 31-53, mean 40.5 |
| Diesel/electric locomotive | Routine heavy overhaul | None found | — |
| Diesel locomotive | One-off HST re-power with bogie overhaul | Brush, 2005-11 | 84 |
| Multiple unit | Mid-life refresh to C6X plus C4 | Class 185, 2017-18 | 9-14 |
| Multiple unit | C6X plus C4 heavy overhaul | Class 365, 2014 | 20 |
| Carriage, 1966 | C1 / C2 / C3 / C4 | BR works averages, six works | 18-76 / 20-66 / 13-42 / 8-26 |
| Tram, 1930s | Complete overhaul every two years | LCC Charlton | 13 |
| Bus, 1926 | Annual complete overhaul | LGOC Chiswick | 4 works; 2 fleet loss |
| Bus, 1938 | 10,000-mile docking | Ribble | 2 |
| Bus, 1965-70 | Complete body overhaul | Aldenham | 7-8 |
| Lorry, 1991 | In-frame engine overhaul | Scania 113 | 5 |
| Lorry, 1991 | Engine sent to a reconditioner | Independent | 7 |
| Van, 1956 | Engine exchange | Reliant 5-cwt | 1 |
| Ship, 2000-26 | Routine class drydock | Commercial yard guide | 14-28 |
| Ship, 2025 | Five-year special survey, per-vessel off-hire | Three capesize bulkers | 27.3 |
| Aircraft, 2016 | D check | Qantas | 21-42 |

Steam is the best-evidenced class. Landau's six classes give 31-53 measured days on works per
general repair, mean 40.5 [LITERATURE:https://www.advanced-steam.org/wp-content/uploads/2018/04/Boiler-Statistics.pdf].
The L&YR paper gives 18-21 day internal targets and an achieved 38.3 days in the shop, or 45.4
days with work finished outside
[LITERATURE:http://www.lyrs.org.uk/images/uploads/Paper_-_OBrien_1920_-_I.Loco.E_-_The_Management_of_a_Locomotive_Repair_Shop.pdf].
The outturn is twice the target; a target is not an outturn.

The carriage evidence is one 1966 table of present averages at six British Railways works, with
productivity targets of 20, 18, 14 and 10 days for C1 to C4
[LITERATURE:https://www.railcar.co.uk/assets/documentation/workshops-overhaul-procedure.pdf].
C1 to C6 are British Railways' coded carriage repairs: C1 is a lift with bogie, brake and
underframe reconditioning, a full re-trim and a repaint; C4 is a lift with running-gear work and
light body repairs; C6 is body work without lifting. The spread between works (C1: 18 days at
York, 76 at Glasgow) matches the spread between grades: local practice dominated the time.
A C6X is an enhanced C6.

## 3. Works time and out-of-service time

The gap runs in both directions.

- **Out of service longer.** The HST annual overhaul was to take 15 working days in the shops
  within 21 days out of service
  [LITERATURE:https://steane.com/images/documents/IMechE/High%20Speed%20Train%20-%20Fleet%20Operation.pdf].
  The L&YR total in shop excludes 7.3 and 7.0 days "finished off outside" and any wait for a
  stripping pit. Three bulk carriers averaged 27.3 days off-hire each, which the company
  attributes to yard congestion and long positioning voyages, against a commercial yard guide's
  14-28 days for a routine class drydock survey
  [LITERATURE:https://storage.mfn.se/1625deaa-7aff-4987-899a-1398322dacc5/2020-bulkers-board-of-directors-report-q1-2025.pdf].
- **Out of service shorter.** The London General Omnibus Company's four-day body overhaul cost
  the fleet two days, because the licence moved to a completed vehicle
  [LITERATURE:https://archive.commercialmotor.com/article/29th-june-1926/11/two-days-for-a-bus-overhaul].
  At Aldenham the body took 7-8 days and the chassis 6-7, but identity swapping meant almost no
  fleet loss [LITERATURE:http://www.red-rf.com/lt_operations_-_general/overhauls.aspx].

The engine locks one physical vehicle and has no exchange-unit field. The applicable
figure is that vehicle's absence — works time plus queueing and travel — not the fleet loss an
operator achieved by swapping identities. The works times in the register are therefore lower
bounds.

## 4. Scaling with the grade of event

The ladder is real, and in the carriage case the spread between works matches the spread between
grades.

- BR carriage targets fall 20, 18, 14, 10 days from C1 to C4; measured medians fall 44.5, 34,
  23.5, 11.
- The L&YR instruction sets 18 days with the boiler in frames and 21 with it lifted; the heavy
  structural class had no total target.
- A bus docking is 2 days (a periodic inspection and light repair), an annual complete overhaul
  4, a full body overhaul 7-8.
- An aircraft C check is about 21 days every 18 months to two years; a D check (the heaviest
  check, with the landing gear removed) is 21-42
  [LITERATURE:https://news.qantas.com/roo-tales/2016/the-a-c-and-d-of-aircraft-maintenance].

The duration must match the event the interval refers to. The Mark 1 carriage interval is
176,000 km (120,000 on some variants), the two-year coded visit, a C3 or C4, so 15.2 days is the
right order; a decennial C1 would need about 45. The steam interval is the general repair, so 45.6 is
right. The multiple-unit interval is the C4, so 12.2 is plausible; a C6X plus C4 needs about 20.

## 5. What remains unavailable

- **Wagons.** No days-on-works figure in any era; the 1966 booklet covers coaching stock only.
  The applied 0.2 is unsupported. Route: HMRS ME0354, TNA AN 112/25, or a wagon works output
  record.
- **Diesel and electric locomotives.** No direct works time for a routine heavy overhaul; the
  nearest figures are multiple units (20 days) and the HST re-power (84). Route: BREL or
  works-order records for a Class 47, 50 or 56 heavy general.
- **Coaches.** No coach-specific figure; the bus rows suggest 0.5 is long.
- **Post-1950 trams.** Only the 1930s LCC overhaul. The municipal tramway accounts route in
  [research-pricing-report-49.md](research-pricing-report-49.md) remains.
- **Historical ships.** The Baltic Exchange brochure, cited in the existing workbook for a
  12-day standard docking, could not be read (HTTP 403). Route: a readable copy or a
  classification-society survey record.
- **Aircraft by type.** The D-check range is generic.

`websearch` returned no results for every query on 2026-11-29, including control queries.
Evidence came from direct fetches and three DuckDuckGo HTML discovery queries. This is an access
failure, not a finding that the sources do not exist.

## 6. Implication for the engine field

| Class | Applied | Days | Verdict |
|---|---|---|---|
| Steam locomotive | 1.5 | 45.6 | Supported: inside 31-53, 13 per cent above the mean, within 1 per cent of the L&YR total |
| Diesel/electric locomotive | 0.8 | 24.3 | No direct evidence; consistent with a multiple-unit heavy overhaul, far below the HST re-power |
| Carriage | 0.5 | 15.2 | Right for the C3/C4 event the interval represents; short for a C1 (44.5) |
| Wagon | 0.2 | 6.1 | Unsupported |
| Multiple unit | 0.4 | 12.2 | Right for a C4 or refresh (9-14); short for C6X plus C4 (20) |
| Bus | 0.5 | 15.2 | Too long: 4 days (1926), 7-8 (1965) |
| Coach | 0.5 | 15.2 | No evidence; the bus analogue is shorter |
| Lorry | 0.3 | 9.1 | Only an engine event (5-7 days); no whole-vehicle evidence |
| Van | 0.1 | 3.0 | Upper bound; the measured exchange is 1 day |
| Tram | 0.4 / 0.5 / 0.8 | 12.2 / 15.2 / 24.3 | 0.4 matches the 13-day overhaul; 0.5 and 0.8 unsupported |
| Ship | 0.4 | 12.2 | Below the modern 14-28 day drydock; the historical docking was not read |
| Aircraft | 0.8 | 24.3 | Light end of the 21-42 day D check; long for a C check |

The evidence justifies a shorter bus and a longer ship duration. Wagon and
diesel-locomotive values need evidence; tram values need splitting by event.

## 7. Sources

1. H. Landau, "Some Locomotive Boiler Statistics", *SLS Journal*, 2004, Table 4.
2. W. O'Brien, "The Management of a Locomotive Repair Shop", *J. Instn Loco. Engrs*, Paper 86,
   1920, pp. 388-393.
3. British Railways Board, *Workshops Overhaul Procedure — Carriages — Coded Repairs — Coaching
   Stock*, 14 June 1966, p. 4.
4. S. R. D. Power, "High Speed Train — Fleet Operation", *Proc. Instn Mech. Engrs* 192, 1978,
   p. 4.
5. *RAIL* 741, 5 February 2014, Class 365 refurbishment.
6. *Rail Engineer*, 4 April 2018, Class 185 mid-life refresh.
7. *Rail UK*, 13 April 2011, HST re-engine completion.
8. *Wonders of World Engineering*, part 32, "The Overhaul of Tramcars", quoted by Greenwich
   Industrial History.
9. *Commercial Motor*, 29 June 1926, p. 9; 11 February 1938, p. 96; 17 August 1956, p. 50;
   7 November 1991, p. 104.
10. Red-RF, "Bus overhauls", detail attributed to Brian Watkinson.
11. PortServiceFinder, "Singapore Drydock and Ship Repair Complete Guide 2026".
12. 2020 Bulkers Ltd, Board of Directors' Report Q1 2025.
13. Qantas Newsroom, "The A, C and D of aircraft maintenance", 2016.
