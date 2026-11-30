---
status: draft
verified: external sources read 2026-11-30; engine field definition read at the
  simutrans-extended ex-15 working tree, 2026-11-30; pakset object counts read at the New
  ex-15 working tree, 2026-11-30
---
# Steam locomotive availability: a component time budget by class

**Covers**: the share of active service time for which a British steam locomotive was fit for
revenue traffic, computed as a component time budget for 21 named classes in three eras. It
supplies the rows in [wear-steam-availability-rows.csv](wear-steam-availability-rows.csv). The
field definition is in [evidence-standards](../evidence-standards.md) and
[engine-feature-gaps](../engine-feature-gaps.md). The report it replaces,
[wear-report-availability](wear-report-availability.md), used single-date fleet counts and a
mean of two companies that do not measure this quantity.

**Terms.** *Availability* is the share of **active service time** for which a locomotive is fit
for revenue traffic. *Active service time* is the time the locomotive is rostered and working
revenue trains; the engine excludes depot storage, layover, maintenance and overhaul from it.
*Downtime* is every period in which the locomotive cannot take revenue traffic: boiler washouts,
daily preparation and disposal, scheduled shed examinations, general overhauls, unscheduled
repairs and waiting for a works place or spares. *Calendar availability* is a second, separate
figure, `(8760 - downtime hours) / 8760`, which counts layover and depot storage as available;
it is context only and is never written to the field. A *washout* is the scheduled cooling,
draining, washing, refilling and steam-raising of the boiler. *Preparation* is lighting up,
raising steam, oiling and examining the locomotive before a turn; *disposal* is dropping the
fire, clearing the ashpan and smokebox, coaling, watering, filling the boiler and examining the
locomotive after a turn. A *shed examination* is a scheduled inspection at the running shed below
works level. A *general overhaul* is a works visit at which the boiler is lifted or exchanged and
the motion is restored. A *class* is a group of like locomotives that share the maintenance
regime, duty, era and technology which determine availability; it is a minority of the steam
locomotive type, never the whole type. *Class share* is the number of steam locomotive objects
in the class divided by all 364 steam locomotive objects in the pakset. A *rung* is the
estimation-protocol level from 1 (measured) to 5 (analogical prior) defined in
[wear-research-brief](wear-research-brief.md). Claim tags are defined in
[claim-tags](../claim-tags.md).

## 0. Access failure, recorded so the next pass does not repeat it

The built-in `websearch` returned HTTP 402, `You have exceeded your credits limit`, on
2026-11-30. Every source below was therefore reached by direct fetch of a named document, the
Internet Archive, Wikipedia, or the Simutrans forum. Exa is not a usable route in this
environment.

## 1. The field quantity and the two denominators

The engine computes downtime from availability in `vehicle_t::get_maintenance_duration()`
(`simutrans-extended/vehicle/vehicle.cc`):

```
return ((sint64)active_service_time * (sint64)(100 - availability)) / 100ll;
```

`active_service_time` excludes depot storage, layover, maintenance and overhaul. The field
therefore measures

```
availability = active service hours / (active service hours + downtime hours)
```

and not a share of the 8,760-hour year. The difference between the two bases is layover and
depot storage, which are large for a steam locomotive: a main-line engine rostered 300 days at
9 hours has 2,700 active hours, so 6,060 hours of the year are outside the field's denominator
and are neither available nor unavailable in its terms.

The calendar figure is still worth computing because it is the quantity a shed return or a
stock count can be compared with:

```
calendar availability = (8760 - downtime hours) / 8760
```

The `.dat` field takes the active-service figure. The calendar figure is context. Confusing the
two is the error that produced the 86 per cent value: an 80 per cent stock count and a 92.8 per
cent stock count are counts of locomotives, not measurements of time, and neither is the
field's quantity.

## 2. What the forum snippet thread contains, and what it does not

The thread is "A snippet of relative pricing information", topic 6521, at
https://forum.simutrans.com/index.php/topic,6521.0.html. Its print view
(`https://forum.simutrans.com/index.php?action=printpage;topic=6521.0`) was read in full on
2026-11-30: 2,031 lines, 288 posts, 29 December 2010 to 2 February 2023. All nine pages were
covered by that print view.

The thread contains no boiler-washout interval, no washout duration, no preparation time, no
disposal time and no shed-examination duration. A search of the full text for `washout`,
`wash out`, `washing out`, `boiler wash`, `disposal`, `lighting up`, `preparation` and `shed`
returns only pricing, tram, ship and infrastructure material. The user's recollection is that
maintenance data are in this thread; for the washout and preparation components that is not
the case, and this report does not claim the thread supports any value it does not contain.

It does contain three steam figures, each recorded with its post:

| Figure | Post | Date | Use here |
|---|---|---|---|
| LMS 5XP ran 130,000 miles (208,000 km) between general overhauls, which took 12 days | jamespetts, quoting a video | 18 October 2015, 22:45 | Corroborates a long general-repair mileage and a short works time; the source is a video and is graded STATED, rung 4 |
| Atkins, *Steam World* 1999 (143) 54-7: the A1 class's 202 miles per day claim is nearer 184.9; Duchess class 184.7; Class 91 electric 740 | jamespetts, quoting Atkins | 4 February 2012, 14:18 | Sets the 1948-68 express duty at about 185 miles per calendar day, which is 67,500 miles a year |
| Britannia 70036 ran 104,549 miles in 1953; 70039 and 70040 about 102,700 | jamespetts, quoting Atkins | 4 February 2012, 14:18 | Corroborates the annual mileage band for a mixed-traffic Pacific |

The 5XP "12 days" figure is not used as a component. The measured works times in §3.4 are
longer and come from a primary record.

## 3. Component evidence

### 3.1 Boiler washouts

| Quantity | Value | Grade | Source and reference |
|---|---|---|---|
| Period a British locomotive was kept in steam before a washout | about 8 to 10 days, then cooled for a hot-water washout; express engines were scheduled by mileage | STATED | *Fire-tube boiler*, Wikipedia, section "Washout", read 2026-11-30 |
| Washout interval, continental practice | every 10 to 14 days, or 2,000 km for express and 1,500 km for goods locomotives | STATED (analogue) | *Bahnbetriebswerk (steam locomotives)*, Wikipedia, section "Boiler washout points", read 2026-11-30 |
| Cold-water washout duration | up to 14 hours | STATED (analogue) | same article, same section |
| GWR hot-water washout duration | "from three to five hours must be allotted for this purpose, according to the class of engine dealt with" | MEASURED (primary) | W. H. Pearce, *Locomotive Boiler Washing*, Swindon Engineering Society Transactions 1927-28, no. 160, the washing-time passage; read at http://www.kesr-mic.org.uk/resources/Locomotive+Boiler+Washing.pdf |
| Washing was scheduled to a fixed day per boiler; the shed washed about 20 boilers a week; engines were dealt with only if they would be in shed over eight hours | a fixed washing day per boiler; about 20 boilers a week; an eight-hour shed threshold | STATED | same paper, washing-time and shed-practice passages |
| Washout every seven days at Radyr when the River Taff was low | stated | STATED | same paper, water-quality passage |

The paper also records the pre-1906 cold-water method: the boiler was filled slowly with cold
water until the water leaving the blow-off cock was cold, then emptied. That is a cooling
process of hours, and the paper says it took "too much time ... which should have been available
for any immediate repairs".

Values used, by regime:

| Regime | Interval | Duration | Classes |
|---|---:|---:|---|
| Cold wash, main line, pre-1923 | 8 days | 14 hours | Saint, 4300, 28xx |
| Cold wash, shunting, pre-1923 | 10 days | 14 hours | 850 |
| Hot wash, main line, 1923-48 | 10 days | 8 hours | Castle, Princess Royal, Hall, Black Five, 8F |
| Hot wash, tank and industrial, pre-1923 or 1923-48 | 14 days | 10 or 8 hours | Hunslet, Double Fairlie, Manning Wardle, Jinty, Pannier |
| Hot wash, main line, 1948-68 | 14 days | 6 hours | A4, Merchant Navy, BR 8P, BR 5MT, WD, 9F |
| Hot wash, narrow gauge, 1948-68 | 14 days | 6 hours | NGG16 |

The 8-day and 10-day main-line intervals follow the British 8-10-day in-steam period and the
continental 10-14-day interval. The 14-day interval for tank, industrial and narrow-gauge work
is an ESTIMATE at rung 3: those engines evaporate less water a day, so the same scale burden
accumulates more slowly. The 14-hour duration is the continental cold-wash figure. The 8-hour
and 6-hour durations combine the GWR 3-5-hour wash with blowdown, refill and steam raising.
Grades: STATED for the main-line intervals, MEASURED for the GWR duration, DERIVED for the
combination, ESTIMATE for the tank and narrow-gauge interval.

### 3.2 Preparation and disposal

No British source read gives a preparation or disposal time in minutes. The 1957 BR handbook
sets the sequence but not the duration. On disposal the fireman takes coal and water and places
the engine over the ashpit; empties the smokebox; withdraws or cleans the fire; clears the
ashpan; cleans and returns the tools; fills the boiler to three-quarters of the gauge glass;
and the driver examines the locomotive and writes a repair card. Preparation is the same
examination in reverse, plus lighting up and oiling. `[LITERATURE: Handbook for Railway Steam
Locomotive Enginemen, BR 1957, p. 20, https://archive.org/details/handbook-for-railway-steam-locomotive-enginemen]`

Two constraints bound the total. Pearce says the shed minimises off-duty time "to the amount
required for requisite examinations before the next booked turn", and that engines are dealt
with for washing only if they will be in shed over eight hours. A preparation-and-disposal
total of 2.5 to 3.5 hours therefore has to fit inside a shed period of about eight hours
alongside coaling, watering and turning.

Values used: 3.5 hours a working day before 1923, 3.0 hours for 1923-48 and 2.5 hours for
1948-68. These are ESTIMATEs at rung 4. They are the largest single uncertain component and
the first thing a shed time book would replace.

### 3.3 Scheduled shed examinations

| Rung | Interval | Duration used | Grade | Source |
|---|---|---|---|---|
| Daily ashpit inspection | daily | included in disposal | STATED | [research-pricing-report-40](research-pricing-report-40.md) §1.8 |
| Boiler washing and stay examination | weekly | included in the washout | STATED | [research-pricing-report-40](research-pricing-report-40.md) section 1.8 |
| Firebox examination; LNER monthly shed examination | monthly | part of the 40-60 hours a year | STATED | same source |
| Tyre and axle examination | about 4,500 miles | part of the same total | STATED | same source |
| Bogie, spring and slide-valve examination | about 20,000 miles | part of the same total | STATED | same source |
| GWR divisional routine examinations | four-monthly and eight-monthly | part of the same total | STATED | same source |

The examination hours used are 60 a year before 1923, 50 for 1923-48 and 40 for 1948-68, net of
the examinations that coincide with a washout. The gross figures are about 128, 100 and 76
hours; the deduction is for coincidence, because Pearce records fitters doing routine
examinations while the shed hands washed out the boiler. Grade ESTIMATE, rung 4. The duration
of each examination is not measured in any source read.

### 3.4 General overhaul and works time

| Quantity | Value | Grade | Source |
|---|---|---|---|
| Mileage between periodical repairs, 28 BR classes | 50,361 to 104,304 miles; median about 78,000 | MEASURED | R. C. Bond, Paper 520, *J. Instn Loco. Engrs* 43 (1953), Table IV, via https://www.steamindex.com/jile/jile43.htm |
| Months between shop repairs, BR Standard classes | Class 7 15, Class 6 18, Class 5 24, Class 4 4-6-0 28, Class 4 2-6-0 30, Class 2 2-6-0 36, Class 4 2-6-4T 28, Class 3 2-6-2T 33, Class 2 2-6-2T 36 | STATED | Bond, Paper 520, same table and discussion |
| General repair against intermediate repair | general-to-general 101,000 miles; general-to-intermediate 64,000 miles; the intermediate sits at about the halfway mark | STATED | same, discussion (Hart-Davies, p. 240) |
| LMS practice | intermediate repair at 60,000-70,000 miles; general repair at 110,000-130,000 miles | STATED | Sir William Stanier in the same discussion, p. 218 |
| Days on works per general repair, BR Pacifics 1951-60 | A4 35, King 40, A1 31, Princess Royal 45, Duchess 39, Merchant Navy 53; months per general repair 19.6, 24.6, 20.9, 32.0, 32.7 and 40.9 | MEASURED (transcribed) | H. Landau, *Some Locomotive Boiler Statistics*, SLS Journal 2004, Table 1, https://www.advanced-steam.org/wp-content/uploads/2018/04/Boiler-Statistics.pdf, transcribed in [research-pricing-report-36](research-pricing-report-36.md) §3.1 |
| A4 general overhaul | about 2 years from new; 44-55 days in works | STATED | SNG Trust record cards, recorded in [research-pricing-report-40](research-pricing-report-40.md) §1.8 |

The Landau figures are **boiler** days. At a general repair the boiler is lifted and exchanged,
so the locomotive can leave the works with a different boiler while its own remains there. The
locomotive's downtime is therefore shorter than the boiler's works time. The budget applies a
conversion of 0.6: locomotive days = 0.6 x boiler days. That is a proxy with a stated
assumption, not a measurement, and it is the second largest uncertainty after preparation and
disposal. Grade DERIVED.

Class intervals are the measured general-repair mileage divided by the duty mileage, or Bond's
months where no mileage is available. A4 107,257 miles at 67,500 a year is 1.59 years; Castle
uses the King's 104,261 at 55,500, 1.88 years; Princess Royal 169,808 at 55,500, 3.06 years;
Merchant Navy 195,934 at 58,500, 3.35 years; Hall 87,942 at 31,500, 2.79 years; Black Five
56,969 at 31,500, 1.81 years; 8F 50,361 at 22,500, 2.24 years; 28xx 86,981 at 19,500, 4.46
years; WD 62,624 at 25,200, 2.48 years. Classes with no measured interval use an ESTIMATE at
rung 3 or 4 and are marked in the CSV.

### 3.5 Unscheduled repairs, failures and waiting

| Quantity | Value | Grade | Source |
|---|---|---|---|
| Locomotives under or awaiting repair, Crewe, 1953 | 5 per cent of the fleet; 4 per cent considered desirable; 3.5 per cent achieved on one railway before the war | STATED | R. A. Riddles in the discussion of Bond, Paper 520, pp. 217-18 |
| Time per works repair at Crewe | 24 days on average, of which 8 days in the repair belt, so about 16 days awaiting | STATED | same, p. 218 |
| Third cause of unavailability | engines waiting for material, which Riddles called more important than either works repair or waiting for works | STATED | Bond, Paper 520, discussion p. 218 |
| LB&SCR locomotives awaiting or under repair, 1908 | 108 of 541, 20.0 per cent | MEASURED (stock count) | Aves, *Locomotives Illustrated* 159 (2005), pp. 5-6, read via https://en.wikipedia.org/wiki/Brighton_railway_works |
| SECR locomotives under repair, 1908 | 7.2 per cent | MEASURED (stock count) | Aves, Locomotives Illustrated 159 (2005), pp. 5-6 |
| Brighton general overhaul duration | 43 days; Ashford 21 days | MEASURED | Aves, Locomotives Illustrated 159 (2005), pp. 5-6 |

The 24-day Crewe figure decomposes a works visit into one third repair and two thirds waiting.
The budget uses a waiting multiplier on the overhaul: 2.5 before 1923 (the backlog level implied
by the LB&SCR count), 1.2 for 1923-48 and 0.5 for 1948-68 (the Crewe ratio, reduced because a
normal year is better than a 1953 works position). Shunting uses 2.0 and 1.2; industrial and
narrow-gauge classes use 1.0, then 0.8 and 0.6. These are ESTIMATEs at rung 3, anchored on the
measured Crewe split.

Unscheduled light repairs and failures are a separate component: 6 per cent of the year before
1923, 4 per cent for 1923-48 and 3 per cent for 1948-68, lower for shunting and narrow gauge.
The pre-1923 figure is derived from the 1908 counts: the Brighton works ceiling at a two-year
interval is 43/730 = 5.9 per cent and the Ashford ceiling 21/730 = 2.9 per cent, so the measured
20.0 and 7.2 per cent under-repair counts leave 14.1 and 4.3 points to light repairs, failures
and waiting. Grade DERIVED, rung 3.

### 3.6 Duty: days worked, hours in traffic and miles

| Duty | Days a year | Hours in traffic a day | Miles a rostered day | Miles a year | Basis |
|---|---:|---:|---:|---:|---|
| Express, pre-1923 | 300 | 9 | 120 | 36,000 | Ahrons' 1-2 years between works at about 30,000 miles a year [research-pricing-report-40](research-pricing-report-40.md) §1.8 |
| Express, 1923-48 | 300 | 9 | 185 | 55,500 | Stanier's 110,000-130,000 miles per general repair at about two years |
| Express, 1948-68 | 300 | 9 | 225 | 67,500 | Atkins' 184.9 miles per calendar day for the A1, which is 67,500 miles a year, spread over 300 rostered days |
| Mixed, pre-1923 | 300 | 8 | 85 | 25,500 | ESTIMATE; the pre-1923 goods and branch mileage is not measured |
| Mixed, 1923-48 | 300 | 8 | 105 | 31,500 | ESTIMATE from the same band |
| Mixed, 1948-68 | 300 | 8 | 95 | 28,500 | Bond Table IV: Class 5 56,969 miles between periodical repairs at 24 months |
| Heavy freight, pre-1923 | 300 | 10 | 65 | 19,500 | ESTIMATE; slow goods turns of 10 hours |
| Heavy freight, 1923-48 | 300 | 10 | 75 | 22,500 | Bond Table IV: 8F 50,361 miles at 24 months |
| Heavy freight, 1948-68 | 300 | 10 | 84 | 25,200 | Bond Table IV: 8F 50,361 miles at 24 months |
| Shunting | 300 | 10 | 30-35 | 9,000-10,500 | ESTIMATE; shunting engines work long turns at low mileage |
| Industrial and narrow gauge | 250 | 8 | 40-65 | 10,000-16,250 | ESTIMATE; fewer working days, short runs |

The 300-day year is a judgement: a locomotive is rostered on about six days in seven, and the
remaining 65 days are the layover and depot storage that the field's denominator excludes. Hours
in traffic are the time actually on revenue trains, not the 16-hour pakset active day. The
Atkins figure is the only measured mileage anchor and it is a calendar-day average; converting
it to a rostered-day figure is the conversion that sets the express 1948-68 row.

## 4. The class table

The population is every `.dat` object in `New/` with `engine_type = steam`, excluding ships,
trams and road vehicles, excluding tender objects (`power` 0 or a name containing `Tender`), and
counting livery duplicates as separate objects because they are separate pakset objects. The
count is **364**: 286 introduced before 1923, 66 in 1923-48 and 12 in 1948-68. The pakset is
dominated by early classes, so every class below is far below the quarter-share review
threshold and the half-share gate in [evidence-standards](../evidence-standards.md).

| Class | Era | Duty and technology | Member objects or matching rule | Count | Share of 364 | Field point |
|---|---|---|---:|---:|---:|
| LNER A4 | 1948-68 | Express 4-6-2, Gresley conjugated valve gear, 160 km/h | `lner-a4.dat` and the livery duplicate | 2 | 0.55% | 61.6 |
| GWR Castle | 1923-48 | Express 4-6-0, four-cylinder, 155 km/h | `gwr-castle.dat` | 1 | 0.27% | 57.5 |
| LMS Princess Royal | 1923-48 | Express 4-6-2, three-cylinder, 155 km/h | `lms-princess-royal.dat` | 1 | 0.27% | 58.6 |
| GWR Saint | 1902-23 | Express 4-6-0, two-cylinder, 150 km/h | `gwr-saint.dat` and the superheated variant | 2 | 0.55% | 44.6 |
| SR Merchant Navy | 1948-68 | Express 4-6-2, three-cylinder, 160 km/h | `sr-mn-4-6-2.dat` and the rebuilt variant | 2 | 0.55% | 63.5 |
| BR Standard 8P | 1948-68 | Express 4-6-2, Caprotti valve gear, 160 km/h | `br-8p.dat` | 1 | 0.27% | 64.1 |
| GWR Hall | 1923-48 | Mixed 4-6-0, two-cylinder, 137 km/h | `gwr-hall.dat` and the Modified Hall | 2 | 0.55% | 54.7 |
| LMS Black Five | 1923-48 | Mixed 4-6-0, two-cylinder, 135 km/h | `lms-stanier-5mt.dat` | 1 | 0.27% | 52.1 |
| GWR 4300 | 1911-23 | Mixed 2-6-0, two-cylinder, 97 km/h | `gwr-4300.dat` | 1 | 0.27% | 45.6 |
| BR Standard 5MT | 1948-68 | Mixed 4-6-0, two-cylinder, 135 km/h | `br-5mt.dat` | 1 | 0.27% | 60.9 |
| GWR 28xx | 1903-23 | Heavy freight 2-8-0, two-cylinder, 90 km/h | `gwr-2800.dat` and the superheated variant | 2 | 0.55% | 52.6 |
| LMS 8F | 1923-48 | Heavy freight 2-8-0, two-cylinder, 90 km/h | `lms-stanier-8f.dat` | 1 | 0.27% | 58.2 |
| WD Austerity 2-8-0 | 1948-68 | Heavy freight 2-8-0, two-cylinder, 90 km/h, wartime standard | `wd-austerity-2-8-0.dat` | 1 | 0.27% | 66.5 |
| BR Standard 9F | 1948-68 | Heavy freight 2-10-0, two-cylinder, 110 km/h | `br-9f.dat` | 1 | 0.27% | 63.1 |
| GWR 850 | 1874-1923 | Shunting 0-6-0ST, saddle tank | `gwr-850.dat` and the rebuilt variant | 2 | 0.55% | 55.5 |
| LMS Jinty 3F | 1923-48 | Shunting 0-6-0T, three-cylinder | `lms-jinty.dat` | 1 | 0.27% | 62.9 |
| GWR Pannier Tank | 1923-48 | Shunting 0-6-0PT, pannier tank | `gwr-panniertank.dat` | 1 | 0.27% | 62.9 |
| Hunslet quarry tank | 1870-1923 | Industrial narrow gauge 0-4-0ST | `hunslet-quarry.dat`, `hunslet-port.dat`, `hunslet-alice.dat`, `hunslet-lilla.dat`, `hunslet-large-quarry.dat` | 5 | 1.37% | 53.1 |
| Ffestiniog Double Fairlie | 1872-1923 | Narrow gauge 0-4-4-0T, double Fairlie | `double-fairlie.dat` and the superheated variant | 2 | 0.55% | 52.8 |
| Manning Wardle 2-6-2T | 1923-48 | Narrow gauge 2-6-2T | `manning-wardle-2-6-2t.dat` and the superheated variant | 2 | 0.55% | 57.2 |
| Garrett NGG16 | 1948-68 | Narrow gauge 2-6-2+2-6-2 Garratt | `garrett-ngg16.dat` | 1 | 0.27% | 62.2 |

The 21 classes cover 28 objects, 7.7 per cent of the 364. The remaining 336 objects are not
assigned a value by this report; they need their own class rows before any value is applied to
them. No value here covers more than 1.4 per cent of the type.

## 5. Computed time budgets

Formula for every row:

```
field    = 100 x A / (A + W + P + E + O + Q + U)
calendar = 100 x (8760 - (W + P + E + O + Q + U)) / 8760
```

where `A` is active service hours, `W` washout hours, `P` preparation and disposal hours, `E`
shed examinations, `O` overhaul, `Q` waiting and `U` unscheduled repairs. The duty for each row
is the one in §3.6 for its family and era: days worked a year, hours in traffic a day, and miles
a year. Each component carries the grade given in §3: washout STATED for the interval and
MEASURED for the GWR duration; preparation and disposal ESTIMATE; examinations ESTIMATE;
overhaul MEASURED (transcribed) with a DERIVED conversion from boiler days to locomotive days;
waiting ESTIMATE from the measured Crewe split; unscheduled repairs DERIVED from the 1908
counts. The class share in each CSV row is the count of member objects divided by 364.

**Worked example, LNER A4, 1948-68.** 300 rostered days at 9 hours give A = 2,700 hours.
Washout: 365/14 = 26.1 washouts at 6 hours = 156 hours. Preparation and disposal: 300 days at
2.5 hours = 750 hours. Examinations: 40 hours. Overhaul: 35 boiler days x 0.6 = 21 locomotive
days, x 24 / 1.59 years = 317 hours. Waiting: 0.5 x 317 = 158 hours. Unscheduled repairs: 3 per
cent of 8,760 = 263 hours. Downtime = 1,685 hours. Field = 2,700 / 4,385 = **61.6 per cent**.
Calendar = (8,760 - 1,685) / 8,760 = **80.8 per cent**.

**Worked example, GWR Saint, 1902-23.** A = 300 x 9 = 2,700. Washout: 365/8 = 45.6 at 14 hours
= 639. Preparation and disposal: 300 x 3.5 = 1,050. Examinations 60. Overhaul: 43 x 0.6 = 25.8
locomotive days x 24 / 2.00 = 310. Waiting: 2.5 x 310 = 774. Unscheduled: 6 per cent = 526.
Downtime = 3,358. Field = 2,700 / 6,058 = **44.6 per cent**. Calendar = (8,760 - 3,358) / 8,760
= **61.7 per cent**.

| Class | Era | W | P | E | O | Q | U | Downtime | A | Field | Calendar |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LNER A4 | 1948-68 | 156 | 750 | 40 | 317 | 158 | 263 | 1,685 | 2,700 | 61.6 | 80.8 |
| GWR Castle | 1923-48 | 292 | 900 | 50 | 268 | 134 | 350 | 1,995 | 2,700 | 57.5 | 77.2 |
| LMS Princess Royal | 1923-48 | 292 | 900 | 50 | 212 | 106 | 350 | 1,910 | 2,700 | 58.6 | 78.2 |
| GWR Saint | 1902-23 | 639 | 1,050 | 60 | 310 | 774 | 526 | 3,358 | 2,700 | 44.6 | 61.7 |
| SR Merchant Navy | 1948-68 | 156 | 750 | 40 | 228 | 114 | 263 | 1,551 | 2,700 | 63.5 | 82.3 |
| BR Standard 8P | 1948-68 | 156 | 750 | 40 | 202 | 101 | 263 | 1,512 | 2,700 | 64.1 | 82.7 |
| GWR Hall | 1923-48 | 292 | 900 | 50 | 181 | 217 | 350 | 1,990 | 2,400 | 54.7 | 77.3 |
| LMS Black Five | 1923-48 | 292 | 900 | 50 | 278 | 334 | 350 | 2,205 | 2,400 | 52.1 | 74.8 |
| GWR 4300 | 1911-23 | 639 | 1,050 | 60 | 168 | 420 | 526 | 2,862 | 2,400 | 45.6 | 67.3 |
| BR Standard 5MT | 1948-68 | 156 | 750 | 40 | 223 | 112 | 263 | 1,544 | 2,400 | 60.9 | 82.4 |
| GWR 28xx | 1903-23 | 639 | 1,050 | 60 | 123 | 307 | 526 | 2,704 | 3,000 | 52.6 | 69.1 |
| LMS 8F | 1923-48 | 292 | 900 | 50 | 257 | 309 | 350 | 2,158 | 3,000 | 58.2 | 75.4 |
| WD Austerity | 1948-68 | 156 | 750 | 40 | 203 | 102 | 263 | 1,514 | 3,000 | 66.5 | 82.7 |
| BR Standard 9F | 1948-68 | 156 | 750 | 40 | 362 | 181 | 263 | 1,753 | 3,000 | 63.1 | 80.0 |
| GWR 850 | 1874-1923 | 511 | 1,050 | 40 | 123 | 247 | 438 | 2,409 | 3,000 | 55.5 | 72.5 |
| LMS Jinty | 1923-48 | 209 | 900 | 35 | 144 | 173 | 307 | 1,767 | 3,000 | 62.9 | 79.8 |
| GWR Pannier | 1923-48 | 209 | 900 | 35 | 144 | 173 | 307 | 1,767 | 3,000 | 62.9 | 79.8 |
| Hunslet quarry | 1870-1923 | 261 | 875 | 40 | 76 | 76 | 438 | 1,765 | 2,000 | 53.1 | 79.9 |
| Double Fairlie | 1872-1923 | 261 | 875 | 40 | 86 | 86 | 438 | 1,787 | 2,000 | 52.8 | 79.6 |
| Manning Wardle | 1923-48 | 209 | 750 | 35 | 86 | 69 | 350 | 1,499 | 2,000 | 57.2 | 82.9 |
| Garrett NGG16 | 1948-68 | 156 | 625 | 35 | 86 | 52 | 263 | 1,217 | 2,000 | 62.2 | 86.1 |

Hours are per year. The CSV carries the full arithmetic string for every row.

## 6. Why 86 per cent is not this quantity

The applied value is the mean of two 1908 company counts: SECR 92.8 per cent and LB&SCR 80.0 per
cent. Neither measures the field.

1. **A stock count is not a time budget.** Both figures count locomotives awaiting or under
   repair on one date. A locomotive standing in steam at the shed, being lit up, washed out or
   examined, counts as available. The stock count therefore omits washouts, preparation,
   disposal and shed examinations entirely. For the GWR 28xx, those three components alone are
   639 + 1,050 + 60 = 1,749 hours, 20.0 per cent of the year.
2. **One date is not a year.** A works position in 1908 says nothing about the other 364 days,
   and the count is a fleet stock, not a per-locomotive history.
3. **The LB&SCR figure is a works backlog.** 108 of 541 locomotives awaiting or under repair is
   a queue outside a works that took 43 days for a general overhaul. It measures the queue, not
   the normal operating year.
4. **Averaging the two companies is forbidden by the evidence standard.** [Evidence
   standards](../evidence-standards.md) rule 5 refuses a mean of incomparable observations: two
   companies, one a backlog, are not a sample of one quantity. 86 is not a central estimate; it
   is the midpoint of two different measurements.
5. **It is a fleet average, not a class value.** It covers all locomotives of two companies and
   is applied to express, freight, shunting and narrow-gauge classes alike.

The two counts remain useful as a bound on the works component. The Brighton works ceiling at
a two-year interval is 43/730 = 5.9 per cent; Ashford is 21/730 = 2.9 per cent. The measured
20.0 and 7.2 per cent therefore leave 14.1 and 4.3 points for waiting, light repairs and
failures. This report's pre-1923 works, waiting and unscheduled components are 18.4 per cent for
the Saint, 10.9 per cent for the 28xx and 12.7 per cent for the 4300, which sit inside that
bracket. That is the consistency check the 86 per cent figure never had.

## 7. Recommended values

**Applied 2026-11-30.** The points below include the scheduled general overhaul. The `.dat` field
excludes it, because the engine charges it separately through `overhaul_month_tenths`, so the
applied value nets out the overhaul column `O` of the table above; the netted value for each class
is in `wear-availability-targets.csv` and the record is
[dat-pass-2026-11-30](dat-pass-2026-11-30.md).

The field value is the point. Low and high are the range produced by the component ranges in
§8. No value is applied by this report; these are proposals for the target pass.

| Class | Era | Low | Point | High | Grade | Basis |
|---|---|---:|---:|---:|---|---|
| LNER A4 | 1948-68 | 52.6 | 61.6 | 70.9 | ESTIMATE rung 3 | Time budget; washout and overhaul measured, preparation and disposal estimated |
| GWR Castle | 1923-48 | 48.1 | 57.5 | 67.8 | ESTIMATE rung 3 | Time budget; washout and overhaul measured, preparation and disposal estimated |
| LMS Princess Royal | 1923-48 | 49.1 | 58.6 | 68.8 | ESTIMATE rung 3 | Time budget; washout and overhaul measured, preparation and disposal estimated |
| GWR Saint | 1902-23 | 33.8 | 44.6 | 58.3 | ESTIMATE rung 3 | Cold-wash regime; the widest range in the table |
| SR Merchant Navy | 1948-68 | 54.7 | 63.5 | 72.6 | ESTIMATE rung 3 | Time budget; washout and overhaul measured, preparation and disposal estimated |
| BR Standard 8P | 1948-68 | 55.4 | 64.1 | 73.1 | ESTIMATE rung 3 | Time budget; washout and overhaul measured, preparation and disposal estimated |
| GWR Hall | 1923-48 | 44.7 | 54.7 | 65.8 | ESTIMATE rung 3 | Time budget; washout and overhaul measured, preparation and disposal estimated |
| LMS Black Five | 1923-48 | 42.1 | 52.1 | 63.6 | ESTIMATE rung 3 | Time budget; washout and overhaul measured, preparation and disposal estimated |
| GWR 4300 | 1911-23 | 35.0 | 45.6 | 58.9 | ESTIMATE rung 4 | No measured overhaul interval; pre-1923 washout |
| BR Standard 5MT | 1948-68 | 51.9 | 60.9 | 70.3 | ESTIMATE rung 3 | Time budget; washout and overhaul measured, preparation and disposal estimated |
| GWR 28xx | 1903-23 | 41.8 | 52.6 | 65.3 | ESTIMATE rung 3 | Long measured overhaul interval |
| LMS 8F | 1923-48 | 48.1 | 58.2 | 69.1 | ESTIMATE rung 3 | Time budget; washout and overhaul measured, preparation and disposal estimated |
| WD Austerity | 1948-68 | 57.9 | 66.5 | 75.1 | ESTIMATE rung 3 | Time budget; washout and overhaul measured, preparation and disposal estimated |
| BR Standard 9F | 1948-68 | 54.3 | 63.1 | 72.2 | ESTIMATE rung 4 | No measured 9F interval; estimate |
| GWR 850 | 1874-1923 | 44.9 | 55.5 | 67.3 | ESTIMATE rung 4 | No measured interval; pre-1923 washout |
| LMS Jinty | 1923-48 | 53.6 | 62.9 | 72.7 | ESTIMATE rung 4 | No measured overhaul interval; every component estimated |
| GWR Pannier | 1923-48 | 53.6 | 62.9 | 72.7 | ESTIMATE rung 4 | No measured overhaul interval; every component estimated |
| Hunslet quarry | 1870-1923 | 43.5 | 53.1 | 64.3 | ESTIMATE rung 4 | Industrial narrow gauge; no measured interval |
| Double Fairlie | 1872-1923 | 43.2 | 52.8 | 64.1 | ESTIMATE rung 4 | No measured overhaul interval; every component estimated |
| Manning Wardle | 1923-48 | 47.7 | 57.2 | 67.8 | ESTIMATE rung 4 | No measured overhaul interval; every component estimated |
| Garrett NGG16 | 1948-68 | 53.1 | 62.2 | 71.8 | ESTIMATE rung 4 | No measured overhaul interval; every component estimated |

The mean of the 21 points is 57.6 per cent on the field basis; the pre-1923 mean is 50.7, the
1923-48 mean 58.0 and the 1948-68 mean 63.1. The era order is the one the component evidence
predicts: longer washouts, longer preparation and more waiting before 1923.

## 8. What would move each row most

The arithmetic is sensitive to four things, in this order:

1. **Preparation and disposal.** Removing the 2.5 hours a day from the A4 raises the field from
   61.6 to 74.3 per cent (+12.7 points); doubling it to 5 hours lowers it to 52.6 (-9.0). The
   same term moves every row by 8-13 points. A shed time book is the single most valuable
   document for this field.
2. **Hours in traffic a day.** At 9 hours the A4 is 61.6 per cent; at 12 hours it is 68.1
   (+6.5); at 6 hours it is 51.6 (-10.0). The 16-hour pakset active day is not the locomotive's
   duty, so this must be stated explicitly in any target row.
3. **Washout duration and interval.** The A4 at a 10-day interval and 8-hour washout falls to
   59.7 (-1.9); at 8 days and 14 hours it falls to 55.5 (-6.1). The pre-1923 rows move more
   because the cold-wash duration is 14 hours.
4. **The boiler-day conversion.** At 0.6 the A4 overhaul is 317 hours; at 1.0 it is 528, which
   lowers the field to 57.4 (-4.2). The conversion is the least well evidenced assumption in
   the overhaul component.

The waiting multiplier moves the row by 1-3 points; the unscheduled share by 1-3; the
examination total by under 1 point.

## 9. Open questions

- What was the actual preparation and disposal time at a British shed? A shed time book, a
  depot diagram with allowed minutes, or a footplate account giving lighting-up time would
  settle it. This is the largest gap.
- Did British companies wash out on a fixed day or on mileage? Pearce says a fixed day was
  allotted to each boiler at Swindon, and the *Fire-tube boiler* article says express engines
  were scheduled by mileage. Both may be true at different sheds.
- How long did a British cold-water washout take end to end before 1923? The 14-hour figure is
  German; Pearce describes the British method but gives no total.
- Was the locomotive out of service for the whole of the boiler's works time, or was a spare
  boiler fitted? The 0.6 conversion assumes the latter for part of the time. A works day-book
  that records locomotive and boiler separately would settle it.
- What was the failure rate per 1,000 miles, and how long did a hot axle box or a boiler defect
  keep an engine out? No source read gives either.
- Are the 300-day year and the 8-10 hour turn right for each duty? The Atkins mileage is the
  only measured anchor, and it is a calendar-day average.

## Sources

- R. C. Bond, "Organisation and control of locomotive repairs on British Railways", Paper 520,
  *Journal of the Institution of Locomotive Engineers* 43 (1953), pp. 175-216, discussion
  217-65. Read via https://www.steamindex.com/jile/jile43.htm on 2026-11-30. Table IV, the
  months between shop repairs, and the discussion by Riddles and Stanier are quoted above.
- W. H. Pearce, "Locomotive Boiler Washing", Swindon Engineering Society Transactions 1927-28,
  no. 160. Read at http://www.kesr-mic.org.uk/resources/Locomotive+Boiler+Washing.pdf on
  2026-11-30. The 3-5 hour wash, the fixed washing day, the 170-engine shed and the Radyr
  seven-day wash are in the washing-time, shed-practice and water-quality passages.
- *Handbook for Railway Steam Locomotive Enginemen*, British Railways, 1957, p. 20 (engine
  disposal). Read at
  https://archive.org/details/handbook-for-railway-steam-locomotive-enginemen on 2026-11-30.
- H. Landau, "Some Locomotive Boiler Statistics", *SLS Journal*, September/October 2004,
  Table 1. https://www.advanced-steam.org/wp-content/uploads/2018/04/Boiler-Statistics.pdf,
  transcribed in [research-pricing-report-36](research-pricing-report-36.md) §3.1.
- W. A. T. Aves, "The Locomotives built at the Southern Railway Works, 2 - Brighton, Part 1
  1871-1906", *Locomotives Illustrated* 159 (2005), pp. 5-6, read via
  https://en.wikipedia.org/wiki/Brighton_railway_works.
- *Fire-tube boiler*, Wikipedia, section "Washout", read 2026-11-30.
- *Bahnbetriebswerk (steam locomotives)*, Wikipedia, sections "Washing out" and "Boiler washout
  points", read 2026-11-30.
- Simutrans forum, "A snippet of relative pricing information", topic 6521, print view read in
  full on 2026-11-30. The 5XP post is 18 October 2015, 22:45; the Atkins posts are 4 February
  2012, 14:18.
- [Research pricing report 40](research-pricing-report-40.md) §1.8 for the shed examination
  ladder and the overhaul intervals.
- [Research pricing report 36](research-pricing-report-36.md) §3.1 for the Landau table.
- [Evidence standards](../evidence-standards.md) for the field definition, the class rule and
  the application gate.

## Theory-of-mind audit

Performed on this report and the CSV. It checked that every term with a special meaning
(availability, active service time, downtime, calendar availability, washout, preparation,
disposal, shed examination, general overhaul, class, class share, rung) is defined before first
use; that every class names its member objects and its share; that every evidence number is followed
by its source and grade and every computed row is reproducible from the table; and that the two worked examples can be reproduced from the table. It
found three faults, corrected before writing: the first draft used "availability" for both the
field and the calendar figure without distinguishing them; the class table originally gave only
a matching rule without object names; and the section on the 1908 counts originally described
86 as an average without saying that averaging the two companies is forbidden. The report does
not claim the forum thread contains washout or preparation data, because it does not.
