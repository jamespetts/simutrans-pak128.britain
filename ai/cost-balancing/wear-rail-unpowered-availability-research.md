---
status: draft
verified: New ex-15 working tree, 2026-11-30 (applied `.dat` values checked against the working
  tree; external sources read this date)
---
# Unpowered rail stock availability: carriage and wagon class time budgets

**Covers:** `New/ai/cost-balancing/wear-rail-unpowered-availability-research.md` and
`New/ai/cost-balancing/wear-rail-unpowered-availability-rows.csv`. This report supplies the
evidence for `starting_availability` and `minimum_availability` on locomotive-hauled carriages,
parcel and mail vans, and goods wagons, which together are the unpowered revenue stock of the
`track` waytype. The field definition and the application gate are in
[evidence-standards](../evidence-standards.md); the engine fields are defined in
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls). Maintenance
intervals already recorded are in
[wear-report-rail-mu-carriages-wagons](wear-report-rail-mu-carriages-wagons.md),
[wear-report-routine-maintenance](wear-report-routine-maintenance.md) and
[wear-report-overhaul-duration](wear-report-overhaul-duration.md); carriage and wagon costs are in
[report 44](research-pricing-report-44.md) and [report 52](research-pricing-report-52.md).

## Terms

**Availability** is the share of a vehicle's active service time for which it is fit for revenue
traffic. It is the quantity `starting_availability` and `minimum_availability` hold.

**Active service time** is the time the vehicle is in a working convoy. In the engine it
accumulates in `convoi_t::sync_step` for every convoy state except `INITIAL`, `EDIT_SCHEDULE`,
`LAYOVER`, `MAINTENANCE` and `OVERHAUL`, so it includes running, station dwell and loading, and
excludes depot storage, layover, maintenance and overhaul.

**Downtime** is every period in which the vehicle cannot take revenue traffic: examinations,
overhauls, unscheduled repairs, and waiting for a spare part or a workshop place.

**Calendar availability** is the share of the 365 days of a year for which the vehicle is fit. It
uses the whole year as the denominator and therefore counts layover as available time.

**Layover** is time in the engine's `LAYOVER` state: a convoy standing at a stop because its
schedule or load prevents it from proceeding. A day of layover is a day on which the vehicle could
not have earned revenue, so it leaves both the numerator and the denominator of the field value.

**A service day** is one day on which the vehicle would otherwise have run. Downtime is charged in
service-day equivalents: one day off the road costs one service day, which is the convention
adopted in [wear-road-availability-research](wear-road-availability-research.md) and used here for
the same reason — charging elapsed hours against service hours double-counts the hours a day the
vehicle would not have worked.

**A class** is a group of like vehicles inside a waytype and traction type that share the
maintenance regime, duty, era and technology that determine the field quantity. **Class share** is
the percentage of the waytype/traction type's objects that the class contains; the class table in
§2 gives it for every class.

**A works ceiling** is 100 x (1 - works time / interval), the highest availability obtainable if
scheduled workshop time were the only cause of unavailability. A **fleet average** is a value for a
whole class or type over a whole period with no position inside the maintenance cycle. A **spare
ratio** is the number of vehicles held above the peak requirement divided by the fleet. A **rung**
is a level of the estimation protocol in
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md#estimation-protocol-used-when-no-measured-split-exists),
from 1 (measured for the class) to 5 (analogical prior). Grades follow
[claim-tags](../claim-tags.md).

## 1. The field and the two percentages

The field is consumed by `vehicle_t::get_maintenance_duration()` (engine working tree,
`vehicle/vehicle.cc`):

```
return ((sint64)active_service_time * (sint64)(100 - availability)) / 100ll;
```

The two percentages for one vehicle differ by layover:

```
field    = (worked_days - downtime_days) / worked_days
calendar = (365 - downtime_days) / 365
```

`worked_days` is 365 less the layover days. The conversion rules used throughout:

1. **Days off a year, stated directly:** field = (worked - D) / worked.
2. **Fraction of a fleet in downtime at a random date:** D = fraction x 365. This is exact in
   steady state: the share of a fleet in a state at a random instant equals the share of fleet-time
   spent in that state.
3. **Interval and duration of one event:** D = 365 / interval_days x duration_days.
4. **An event inside a service day:** D += (event_hours / hours_per_day) x worked_days.

The duty used for each class is stated in §5. For carriages the working assumption is 330 service
days of 12 hours; for wagons 365 service days of 10 hours, because a wagon in a working convoy
accumulates active service time every day it is not in a depot. The effect of the carriage layover
assumption is small: moving from 330 to 300 service days lowers a 24-day budget from 92.6 to
92.0 per cent.

## 2. Classes and their shares

The class rule is applied to the pakset objects. Every `.dat` block was parsed; blocks with
`power` above zero are powered and belong to the traction registers. The unpowered stock is 1,260
blocks: 941 passenger carriages (of which 229 are trailer cars inside multiple-unit files and
belong to `rail-mu`), 122 parcel and mail vans, 115 locomotive tenders (not revenue vehicles) and 82
goods wagons. **The carriage type is the 834 locomotive-hauled passenger and parcel blocks; the
wagon type is the 82 goods-wagon blocks.** `[CODE New ex-15 working tree, 2026-11-30]`

The carriage classes are era bands crossed with the duty split that the pakset itself encodes. The
era bands are 1830-1900, 1900-1922, 1923-1947, 1948-1975, 1976-1999 and 2000-2026. A
suburban class is a file or object named `sub`, a catering or sleeping class is a name containing
`sleep`, `dining`, `restaurant`, `buffet`, `kitchen`, `pullman`, `saloon` or `royal`, a parcel class
is `freight=Post`, and the remaining blocks are main-line. The grouping GWR class is separated
because its works duration is measured at Swindon alone.

| Class | Era | Duty and technology | Members (rule) | Count | Share | Value (%) |
|---|---|---|---|---:|---:|---|
| Victorian main-line | 1830-1900 | Non-corridor and early corridor, four- and six-wheel, gas or oil light | Carriage blocks, intro before 1900, not suburban or catering | 283 | 33.9% | UNAVAILABLE |
| Victorian suburban | 1830-1900 | Non-corridor, dense seating | As above, name or file contains `sub` | 24 | 2.9% | UNAVAILABLE |
| Victorian catering | 1830-1900 | Pullman and saloon | As above, catering name | 16 | 1.9% | UNAVAILABLE |
| Edwardian main-line | 1900-1922 | Corridor and clerestory, bogie | Carriage blocks, intro 1900-1922, main-line | 146 | 17.5% | UNAVAILABLE |
| Edwardian suburban | 1900-1922 | Non-corridor, dense seating | As above, `sub` | 13 | 1.6% | UNAVAILABLE |
| Edwardian catering | 1900-1922 | Dining, Pullman and saloon | As above, catering name | 21 | 2.5% | UNAVAILABLE |
| Grouping GWR main-line | 1923-1947 | Corridor and non-corridor, Swindon works | Grouping main-line blocks in `gwr-*` files | 27 | 3.2% | 94.5 |
| Grouping other main-line | 1923-1947 | Corridor, company works other than Swindon | Grouping main-line blocks not in `gwr-*` files | 84 | 10.1% | UNAVAILABLE |
| Grouping catering | 1923-1947 | Dining, kitchen and Pullman | Grouping catering names | 32 | 3.8% | UNAVAILABLE |
| Mk 1/2 main-line | 1948-1975 | Steel body, BR standard, 2-year coded repair | Carriage blocks, intro 1948-1975, main-line; BR Mk 1/2 plus late company stock | 35 | 4.2% | 92.6 |
| Mk 1/2 suburban | 1948-1975 | Steel body, high-density | As above, `sub` | 4 | 0.5% | 92.4 |
| Mk 1/2 catering | 1948-1975 | Restaurant, buffet and Pullman | As above, catering name | 14 | 1.7% | 91.3 |
| Mk 3/4 main-line | 1976-1999 | Steel body, 125 mph, air-conditioned | Carriage blocks, intro 1976-1999, main-line; Mk 3 and Mk 4 plus a late Mk 2 DBSO | 8 | 1.0% | 92.4 |
| Mk 3/4 catering | 1976-1999 | Buffet and Pullman | As above, catering name | 1 | 0.1% | UNAVAILABLE |
| Modern main-line | 2000-2026 | Aluminium or steel, 125-140 mph | Carriage blocks, intro 2000 or later | 4 | 0.5% | UNAVAILABLE |
| Parcel and mail vans | 1830-1900 | Passenger-rated non-passenger stock | `freight=Post`, intro before 1900 | 71 | 8.5% | UNAVAILABLE |
| Parcel and mail vans | 1900-1922 | As above | `freight=Post`, intro 1900-1922 | 25 | 3.0% | UNAVAILABLE |
| Parcel and mail vans | 1923-1947 | As above | `freight=Post`, intro 1923-1947 | 16 | 1.9% | UNAVAILABLE |
| Parcel and mail vans | 1948-1999 | As above, 100 mph stock | `freight=Post`, intro 1948-1999 | 10 | 1.2% | UNAVAILABLE |

The wagon classes are body and brake types:

| Class | Era | Duty and technology | Members (rule) | Count | Share | Value (%) |
|---|---|---|---|---:|---:|---|
| Wooden open | 1700-1920 | Wood body, 8-12 t, unfitted | `bulk-*` up to `rch-12t`, `long-10t`, `long-d1`, `long-early*`, `long-wooden-wheels`, `piece-d32`, `piece-early*`, `piece-wooden-wheels` | 18 | 22.0% | UNAVAILABLE |
| Steel open and mineral | 1920-1965 | Steel body, 16-20 t, unfitted or vacuum | `bulk-16t`, `long-20t`, `piece-16t`, `piece-bogie` | 4 | 4.9% | 93.3 |
| Steel open | 1965-2026 | Steel body, 30 t, air braked | `long-30t` | 1 | 1.2% | UNAVAILABLE |
| Hopper | 1965-2026 | Air-braked coal hopper, 32-75 t | `wagon-haa`, `wagon-hta` | 2 | 2.4% | UNAVAILABLE |
| Container and flat | 1965-2026 | Air-braked container flat | `wagon-piece-container`, `wagon-piece-zsx` | 2 | 2.4% | UNAVAILABLE |
| Car flat | 1910-2026 | Motor-car carrier, two- and four-car | `wagon-2-car-flat`, `wagon-3-car-bogie`, `wagon-autic`, `wagon-cartic` | 8 | 9.8% | UNAVAILABLE |
| Tank | 1909-2026 | RCH and air-braked tank | `wagon-tanker-rch`, `wagon-tta`, `wagon-tea` | 3 | 3.7% | UNAVAILABLE |
| Livestock | 1763-2026 | Cattle and general livestock | `wagon-livestock-*` | 7 | 8.5% | UNAVAILABLE |
| Insulated and meat | 1700-2026 | Ice, mechanical and container refrigeration | `wagon-cool-*` | 10 | 12.2% | UNAVAILABLE |
| Milk, fruit and fast goods van | 1859-1899 | Passenger-rated fast perishable van | Milk and fruit objects, `fast-freight` vans | 18 | 22.0% | UNAVAILABLE |
| Brake van | 1841-1984 | Guard's van, vacuum or air brake | `wagon-brake-*`, `brake-6w-15t` | 9 | 11.0% | UNAVAILABLE |

No class exceeds half of its type. Victorian main-line is above a quarter at 33.9 per cent; the
regime evidence for it is the company works throughput in §3, which covers every company's
carriage stock rather than one company's. That class spans four-wheel stock and the corridor and
bogie stock introduced from 1890, and the visit rate describes the four-wheel regime; the evidence
does not separate the two technologies.

## 3. What the record measures: carriages

### 3.1 Works visits a carriage-year

| Company and year | Throughput | Stock | Visits a carriage-year | Grade | Source |
|---|---|---:|---:|---|---|
| North Eastern Railway, 1891 | 8,700 vehicles "passed through the workshops for repairs" | 3,281 carriages | 2.65 | MEASURED | *Round the Works* (1893), pp. 102-103 |
| Midland Railway, 1910 | 140 carriages repaired weekly = 7,280 | 6,426 carriages | 1.13 | MEASURED | 1910 Iron and Steel Institute visit |
| Great Western Railway, 1935 | 5,000 repairs, 3,000 heavy | 8,948 coaching vehicles | 0.56 (0.34 heavy) | MEASURED | *Swindon Works in 1935* |
| British Railways, 1948-75 | 2-year coded repair + 10-year renovation | — | 0.50 | DERIVED | Hansard 11 March 1996; Code of Practice 1965 |

The earlier register row for the NER used a stock of 3,586, which is Hill's London and North
Western figure for the same year; the NER's own stock is 3,281 and the visit rate is 2.65, not
2.43. The Midland figure corrects the 1.8 in
[report 44](research-pricing-report-44.md) §3 row 9, which divided 7,280 by the 1892 stock of
4,024; the 1910 stock printed on the same page is 6,426. `[LITERATURE:https://www.gracesguide.co.uk/1910_Iron_and_Steel_Institute:_Visits_to_Works]`

### 3.2 Works duration

The Great Western's carriage repair shop held 250 coaches and the works repaired 5,000 a year, so
the average stay at capacity was 250 x 365 / 5,000 = **18.25 days**. The vehicle also passed
through the lifting, trimming and paint shops, so 18.25 days is a lower bound on the total works
stay. At 0.56 visits a carriage-year that is **10.2 days a year** of works downtime, a works
ceiling of 97.2 per cent. `[LITERATURE:https://www.gracesguide.co.uk/Swindon_Works_in_1935]`

British Railways' 1966 procedure gives the only measured coded-repair durations:

| Code | Derby | Eastleigh | Glasgow | Inverurie | Wolverton | York | Mean | Target |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 38 | 48 | 76 | 41 | 52 | 18 | 45.5 | 20 |
| C2 | 38 | — | 66 | 20 | 34 | 26 | 36.8 | 18 |
| C3 | 30 | 18 | 42 | 13 | 29 | 16 | 24.7 | 14 |
| C4 | 26 | 10 | 12 | 8 | 19 | 9 | 14.0 | 10 |

The table is "present average days on works" at six works; the target column is the productivity
target. A C1 is a lift with bogie, brake and underframe work, a full re-trim and a repaint; C4 is a
lift with running-gear work and light body repairs. The 1966 procedure lists C1 to C4 only; the
C5 and C6 grades (body work without lifting) do not appear in it, and no duration for either was
found. `[LITERATURE:https://www.railcar.co.uk/assets/documentation/workshops-overhaul-procedure.pdf]`

### 3.3 Intervals

The 1965 Code of Practice, printed with the 1966 procedure, sets the full renovation of a Class A
vehicle at **between the ninth and eleventh year**, a second at the nineteenth to twenty-first, and
"one tenth of the Class A stock each year". The 1996 ministerial answer gives the later practice:
"the full vehicle overhaul is mileage based, but occurs approximately every two years", with
examinations at one, three, six and twelve months. The two statements describe different events:
the decennial renovation is the C1, and the two-yearly overhaul is a C3 or C4. Per ten years that
is one C1 and four C3/C4 events, which at the measured means is 45.5 + 4 x 24.7 = **144.3 days a
ten-year cycle, 14.4 days a year**, or at the C4 mean 45.5 + 4 x 14.0 = 101.5 days, 10.2 a year.
`[LITERATURE:https://hansard.parliament.uk/Commons/1996-03-11/debates/3523c0ba-a67a-4c8e-bb28-bb2605561e75/Railways(RollingStockMaintenance)]`

For the Mk 3 fleet the measured events are an **annual workshop overhaul of 15 working days**, a C4
bogie overhaul at 600,000-750,000 miles (4.0-5.0 years at 240,000 km a year) and a heavy
body/structural event at 10-12 years ([report 44](research-pricing-report-44.md) §1.9). The annual
overhaul alone is 15 days a year; a 12-day C4 at 4.5 years adds 2.7 days a year.

The Code of Practice also sets a 15 per cent allowance on Class A stock and 10 per cent on Class B
for rostered strengthening. Those are fleet-sizing allowances, not repair or examination margins,
and are not used here.

### 3.4 Examinations

The ladder is measured but its durations are not. Coaching stock had a daily visual check, a
"more detailed safety examination ... every three to four days", and progressively larger
examinations at one, three, six and twelve months. On the London and North Western in 1888 the
daily examination and greasing was done at stations by about 100 examiners as the vehicles passed,
without removing them from the train, which supports charging the bottom rungs as in-service time
rather than depot time. `[LITERATURE:https://en.wikisource.org/wiki/The_Working_and_Management_of_an_English_Railway/Chapter_8]`

No source read gives the duration of the one-, three-, six- or twelve-month examination. The
budget below therefore charges **0 to 15 days a year**, with a point of 4 days: at half a day,
one day, one and a half days and two days for the four rungs the total is 15 days, and at a quarter
of those attendances it is 3.75. Each day moves the field value by about 0.3 points at 330 service
days.

## 4. What the record measures: wagons

### 4.1 Repairs a wagon-year

| Works and year | Throughput | Stock | Repairs a wagon-year | Grade | Source |
|---|---|---:|---:|---|---|
| North Eastern Railway, 1891 | 159,000 wagons "repaired" | 83,500 wagons | 1.90 | MEASURED | *Round the Works* (1893), p. 102 |
| Great Western Railway, 1935 | 8,000 repairs | 80,350 wagons | 0.10 | MEASURED (capacity) | *Swindon Works in 1935* |
| Great Western Railway, 1952 | 16,000 repairs | — | — | STATED (capacity) | 1952 IMechE visit |

The NER figure is printed as 159,000 and was read from the page image; the optical-character text
drops the leading digit and reads 750,000. The rate counts every repair, light and heavy, and
matches the 1.90 visits a wagon-year in
[wear-report-rail-mu-carriages-wagons](wear-report-rail-mu-carriages-wagons.md) §3.

### 4.2 Wagons under or awaiting repair, 1948-1955

*British Railways Facts and Figures* prints a six-year series against the fleet in the same table:

| End of year | Under or awaiting repair | Wagons in stock | Share | Days a wagon-year | Calendar availability |
|---|---:|---:|---:|---:|---:|
| 1948 | 115,237 | 1,179,404 | 9.77% | 35.7 | 90.2% |
| 1951 | 69,987 | 1,109,233 | 6.31% | 23.0 | 93.7% |
| 1952 | 79,353 | 1,120,118 | 7.08% | 25.9 | 92.9% |
| 1953 | 69,879 | 1,122,044 | 6.23% | 22.7 | 93.8% |
| 1954 | 73,669 | 1,124,710 | 6.55% | 23.9 | 93.5% |
| 1955 | 75,403 | 1,124,812 | 6.70% | 24.5 | 93.3% |

The stock column is "total merchandise and mineral vehicles including brake vans". The repair
column counts wagons in the repair shops and wagons standing awaiting a place, so it is a time
fraction rather than a stock of one cause: a wagon in either state could not take traffic. It is
the best evidence in the register for the field quantity, and it is a **fleet** figure, not a class
figure. `[LITERATURE:https://my1950s.com/wp-content/uploads/2022/02/BR-1956-OCR.pdf]`

The 1947 count is a single backlog date: 182,082 railway-owned and requisitioned wagons under and
awaiting repair on 22 November 1947, "about half" requiring major repairs. It is consistent with
the 1948 series entry and is not used separately.
`[LITERATURE:https://api.parliament.uk/historic-hansard/written-answers/1947/dec/15/wagon-repairs]`

### 4.3 Intervals

Before 1992 the HAA and similar hoppers had a **General Repair on a seven-yearly cycle**, at which
they were dismantled to components, repaired and reassembled, and most received new bodies. The
annual cyclic maintenance included the Vehicle Inspection and Brake Test. `[LITERATURE:
https://assets.publishing.service.gov.uk/media/547c9032e5274a428d00017f/R022008_080131_King_Edward_Bridge.pdf]`
The GWR capacity of 8,000 repairs on 80,350 wagons is a ten-year interval if every repair were a
works visit.

### 4.4 Duration

No source read gives the duration of a wagon General Repair, a wagon light repair or a Vehicle
Inspection and Brake Test. Report 52 records the same gap and the archive routes to it (HMRS
ME0354, ME0350, ME0349 and ME0463). The wagon class values below therefore rest on the 1948-55
repair-share series, which contains duration implicitly because it is a share of fleet-time.

## 5. Computed availability

`worked` is the service days in the year; D is the downtime in service-day equivalents; field =
(worked - D) / worked; calendar = (365 - D) / 365. Components are in days a year.

| Class | Era | Duty | Components (low / point / high) | D point | Field point | Calendar | Band |
|---|---|---|---|---|---:|---:|---:|---|
| Grouping GWR main-line | 1923-1947 | 330 d x 12 h; 55,000 km | works 10.2; exams 0/4/12; unscheduled 0/3/8; waiting 0/1/4 | 18.2 | 94.5 | 95.0 | 89.6-96.9 |
| Mk 1/2 main-line | 1948-1975 | 330 d x 12 h; 88,000 km | works 10.2/14.4/19.3; exams 0/4/15; unscheduled 0/4/10; waiting 0/2/5 | 24.4 | 92.6 | 93.3 | 85.1-96.9 |
| Mk 1/2 suburban | 1948-1975 | 320 d x 12 h; 88,000 km | as Mk 1/2 main-line | 24.4 | 92.4 | 93.3 | 84.6-96.8 |
| Mk 1/2 catering | 1948-1975 | 280 d x 12 h; 88,000 km | as Mk 1/2 main-line | 24.4 | 91.3 | 93.3 | 82.4-96.4 |
| Mk 3/4 main-line | 1976-1999 | 330 d x 12 h; 120,000 km | works 15/18/22; exams 0/3/8; unscheduled 0/3/8; waiting 0/1/4 | 25.0 | 92.4 | 93.2 | 87.3-95.5 |
| Steel open and mineral wagon | 1920-1965 | 365 d x 10 h; 40,000 km | under or awaiting repair 22.7/24.5/25.9 | 24.5 | 93.3 | 93.3 | 92.9-93.8 |

Worked example, Mk 1/2 main-line. Service days available 330 x 12 hours = 3,960 hours. Downtime
24.4 days, charged in service-day equivalents, is 24.4 x 12 = 292.8 service hours, so active
service is 3,960 - 292.8 = 3,667.2 hours and field = 3,667.2 / (3,667.2 + 292.8) = **92.6 per
cent**. Charging the same 24.4 days as elapsed hours gives 585.6 hours against the same active
service, 3,667.2 / (3,667.2 + 585.6) = 86.2 per cent; that reading is rejected for the reason
given in [wear-road-availability-research](wear-road-availability-research.md): a day off the road
removes one service day, not twenty-four service hours. Calendar = (365 - 24.4) / 365 = 93.3 per
cent.

The Mk 1/2 works component is the measured C1 and C3 means at the intervals in §3.3; the C4 mean
and the C2 mean give the low and high ends. The Mk 3 component is the measured 15-day annual
workshop overhaul plus a 12-day C4 at 4.5 years. The GWR component is the measured 18.25-day stay
at 0.56 visits a year. The wagon component is the measured 1951-55 repair share, converted at
365 days because a wagon in a working convoy accumulates active service time every day.

The measured works components are times on works, not total out-of-service times: a vehicle also
waits for a workshop place and for spares, and the GWR 18.25-day figure covers one shop rather than
the whole works. Each works component is therefore a floor, and each carriage point is optimistic
for that reason; the low end of each band is the case in which waiting and the other shops take as
much time again.

The examination, unscheduled-repair and waiting components are **assumptions**: the intervals are
measured, the durations are not. They are the largest single source of uncertainty in every
carriage row: dropping them all raises the Mk 1/2 row from 92.6 to 96.9, and taking the top of each
band lowers it to 85.1.

## 6. Why fleet figures are not availability

| Figure | What it measures | Why it is not the class value |
|---|---|---|
| LU C69/C77 spare ratio 12.3 per cent | Trains provided above the peak requirement; the source of the 88 that the multiple-unit register applied | A spare ratio at one design hour. It records no time off the road for any vehicle and cannot be converted without a fleet deployment model. |
| Code of Practice Class A/B allowances, 15 and 10 per cent | Vehicles rostered for strengthening at peaks | A fleet-sizing allowance, not a repair or exam margin. |
| LB&SCR 108 of 541 locomotives awaiting or under repair, 1908 | One company's locomotive stock at one date | A single-date count of one cause on the wrong traction type. |
| GWR carriage repair shop, 250 coaches and 5,000 repairs | Works standing capacity and throughput | A works ceiling of 97.2 per cent, not availability. |
| 1947, 182,082 wagons under or awaiting repair | A national backlog date | A single date in an abnormal year, and a fleet count. |
| 1951-55 repair share, 6.2-7.1 per cent | Share of the wagon fleet in repair or awaiting repair | A time fraction, and therefore the right quantity, but for the whole wagon type; used only for the class whose regime dominated the measured fleet (§7). |
| *Facts and Figures* "greatest possible proportion ... available for use" | A statement of intent | No number. |

The applied `.dat` value of 88 on all 941 carriage blocks, all 122 parcel blocks and all 82 wagon
blocks is the LU multiple-unit spare ratio carried across by analogy in
[dat-pass-2026-11-30](dat-pass-2026-11-30.md). It measures none of the quantities in the table
above.

## 7. Recommended values

**Applied 2026-11-30.** The points below include the works component. The `.dat` field excludes it,
because the engine charges it separately through `overhaul_month_tenths`, so the applied value nets
out the `works` component of the table in section 5; the netted value for each class is in
`wear-availability-targets.csv` and the record is
[dat-pass-2026-11-30](dat-pass-2026-11-30.md).

| Class | Era | Low | Point | High | Calendar point | Grade | Rung |
|---|---|---:|---:|---:|---:|---|---:|
| Grouping GWR main-line | 1923-1947 | 89.6 | **94.5** | 96.9 | 95.0 | ESTIMATE | 3 |
| Mk 1/2 main-line | 1948-1975 | 85.1 | **92.6** | 96.9 | 93.3 | ESTIMATE | 3 |
| Mk 1/2 suburban | 1948-1975 | 84.6 | **92.4** | 96.8 | 93.3 | ESTIMATE | 3 |
| Mk 1/2 catering | 1948-1975 | 82.4 | **91.3** | 96.4 | 93.3 | ESTIMATE | 3 |
| Mk 3/4 main-line | 1976-1999 | 87.3 | **92.4** | 95.5 | 93.2 | ESTIMATE | 3 |
| Steel open and mineral wagon | 1920-1965 | 92.9 | **93.3** | 93.8 | 93.3 | ESTIMATE | 3 |
| All other carriage classes | see §2 | — | **UNAVAILABLE** | — | — | UNAVAILABLE | — |
| All other wagon classes | see §2 | — | **UNAVAILABLE** | — | — | UNAVAILABLE | — |

The carriage points are ESTIMATE at rung 3: the works component is measured, the examination,
unscheduled-repair and waiting components are composed with a named assumption. The wagon point is
ESTIMATE at rung 3 for the opposite reason: the time fraction is measured, and the match between
the measured fleet and the class is an assumption.

The high value in each carriage row is the works-only ceiling, not an availability: it is the value
the field takes if examinations, unscheduled repairs and waiting take no time. The register notes
say so for each row.

Every carriage point is above the applied 88, by 3 to 7 points, and the wagon point is 5 points
above it. On this evidence the applied flat 88 understates the share of service time for which the
stock was fit, and therefore overstates the maintenance downtime the engine charges through
`vehicle_t::get_maintenance_duration()`. No source read measures the shape of the fall between
overhauls, so the flat policy (a `minimum_availability` equal to `starting_availability`) remains
the only shape the evidence supports; `availability_decay_start_km` stays uncalibrated.

## 8. What would move each row

- **Victorian and Edwardian carriages (all duties).** A works day-book or repair-shop standing
  count for one company would turn the measured 2.65 (NER) or 1.13 (Midland) visits a carriage-year
  into a works duration. At 2.65 visits, a 5-day average stay gives 13.3 days and 96.0 per cent; an
  18.25-day stay gives 48.3 days and 85.4 per cent.
- **Grouping GWR main-line.** The total standing population of the Swindon carriage works, rather
  than the 250-coach body shop alone, would raise the 18.25-day stay and lower the value.
- **Grouping other main-line and grouping catering.** A works standing count for Derby, Doncaster
  or Eastleigh would give the same measurement for those companies; none was found.
- **Mk 1/2 (all duties).** A BR examination schedule giving the hours allowed for the one-, three-,
  six- and twelve-month examinations would replace the largest assumption. A C5/C6 duration table
  would add the non-lifting events.
- **Mk 3/4.** A C4 duration for Mk 3 bogies, and the duration of the 10-12-year body event, would
  replace the 12-day and allowance figures.
- **Modern main-line.** The duration of the IET 950-day heavy overhaul and of the 10- and 50-day
  examinations. The 2018 *Modern Railways* article is paywalled.
- **Steel open and mineral wagon.** A repair count by wagon type, rather than the fleet total,
  would separate the class from the covered, insulated and brake-van minority in the measured
  fleet.
- **Every wagon class.** A wagon General Repair duration (HMRS ME0354 or a works order) would give
  each class a works budget from its own measured interval, which the 7-year HAA cycle and the
  annual VIBT already supply.

## 9. Access failures recorded for the next pass

- The built-in `websearch` returned HTTP 402, "You have exceeded your credits limit", on
  2026-11-30. No Exa search was available; every source was reached by direct fetch.
- PDF sources are readable only by local extraction. The 1966 procedure is a page-image scan, so
  the coded-repair table and the Code of Practice were read from rendered page images rather than
  from text.
- The 1893 text's optical-character version drops the leading digit of "159,000" and reads
  "750,000"; the page image was needed to settle the wagon repair total.
- HathiTrust search-only items return HTTP 403 on the full-text endpoint (recorded in
  [report 52](research-pricing-report-52.md); not re-tested this pass), which blocks the BRB
  annual reports for 1972-77.

## 10. Open questions

1. **Is the two-yearly BR overhaul a C3 or a C4?** The point uses the C3 mean (24.7 days) and the
   low uses C4 (14.0). The 1996 answer says "full vehicle overhaul", which suggests the heavier
   event; the 1966 chart's nominal sequence does not settle it.
2. **What did the GWR's 5,000 repairs include?** The text separates 3,000 heavy repairs, but not
   whether the 250-coach shop handled all 5,000 or only the body and paint work.
3. **Was the 1951-55 wagon count a return or an estimate?** The booklet prints a series without a
   definition of "under repair"; the 1947 answer separates "under and awaiting", which the series
   heading does not.
4. **Do carriage examinations take depot time at all?** If the one-, three-, six- and twelve-month
   rungs were done between turns, as the 1888 LNWR practice suggests, the examination component is
   near zero and the carriage values sit at the top of their bands.

## Sources

- Wilson Worsdell, "The North-Eastern Railway and its Engines", in *Round the Works of our Great
  Railways* (1893), pp. 102-103. https://archive.org/details/cu31924031260031 (page image read).
- *1910 Iron and Steel Institute: Visits to Works*, "Midland Railway Works at Derby".
  https://www.gracesguide.co.uk/1910_Iron_and_Steel_Institute:_Visits_to_Works
- Great Western Railway, *Swindon Works and its place in Great Western Railway History* (1935),
  "Interesting Statistics" and "Carriage and Wagon Department".
  https://www.gracesguide.co.uk/Swindon_Works_in_1935
- *1952 Institution of Mechanical Engineers: Visits to Works*, "British Railways, Western Region,
  Swindon". https://www.gracesguide.co.uk/1952_Institution_of_Mechanical_Engineers:_Visits_to_Works
- British Railways Board, *Workshops Overhaul Procedure — Carriages — Coded Repairs — Coaching
  Stock*, 14 June 1966, including Code of Practice M.C.65/80 of 1 December 1965, pp. 1-4 and
  Appendix A. https://www.railcar.co.uk/assets/documentation/workshops-overhaul-procedure.pdf
- Hansard, HC Deb 11 March 1996, vol. 273, *Railways (Rolling Stock Maintenance)*.
  https://hansard.parliament.uk/Commons/1996-03-11/debates/3523c0ba-a67a-4c8e-bb28-bb2605561e75/Railways(RollingStockMaintenance)
- British Transport Commission, *British Railways Facts and Figures* (1956), pp. 23-24.
  https://my1950s.com/wp-content/uploads/2022/02/BR-1956-OCR.pdf
- Hansard, HC Deb 15 December 1947, vol. 445 c288W, *Wagon Repairs*.
  https://api.parliament.uk/historic-hansard/written-answers/1947/dec/15/wagon-repairs
- Rail Accident Investigation Branch, *Report 02/2008, Derailment at King Edward Bridge,
  Newcastle, 13 January 2006*, p. 21, paras 87-91.
  https://assets.publishing.service.gov.uk/media/547c9032e5274a428d00017f/R022008_080131_King_Edward_Bridge.pdf
- George Findlay, *The Working and Management of an English Railway* (1889), ch. 8.
  https://en.wikisource.org/wiki/The_Working_and_Management_of_an_English_Railway/Chapter_8

**Theory-of-mind audit.** Performed on both files. It found and corrected six faults: "class
share", "works ceiling" and "class" were used before definition; the Mk 1/2 worked example labelled
the gross service hours as active hours and mis-stated the elapsed-hours alternative, which is 86.2
per cent rather than 93.1; the Victorian and Edwardian class boundary was first drawn at 1890 and
was moved to 1900 so that the class names match their stated dates; the class counts and shares were
recomputed after that move; the wagon class value did not state that the measured fleet includes
covered, insulated and brake-van stock; and the GWR works stay was not stated to cover one shop
rather than the whole works.

**Applied values.** All 941 carriage blocks, 122 parcel blocks and 82 wagon blocks carry
`starting_availability=88` and `minimum_availability=88` in the working tree, a flat policy from
[dat-pass-2026-11-30](dat-pass-2026-11-30.md). This report does not change them; it records the
evidence against which they should be reviewed.
