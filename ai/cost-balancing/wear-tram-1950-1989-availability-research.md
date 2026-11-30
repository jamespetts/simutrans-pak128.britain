---
status: draft
verified: New ex-15 working tree, 2026-11-30 (object names, `intro_year`, `retire_year` and
  applied availability read; no `.dat` value asserted); external sources read 2026-11-30
---
# Electric tram availability, 1950-1989: evidence report

**Covers:** this report and `wear-tram-1950-1989-availability-rows.csv`. It supplies the evidence
for `starting_availability` and `minimum_availability` on the class of electric trams in service in
1950-1989. The field quantities are defined in [evidence-standards](../evidence-standards.md) and
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls).

**Result.** No measured availability for the class was found. One single-date class count (Blackpool
Coronation, 1954) and several fleet counts (1953, 1954, 2007) are stated in the sources; none is a
time budget. The report recommends 91 per cent, band 88-94, ESTIMATE rung 5, from an interpolation
between the 1900-1950 electric class and the 1990-2026 modern class, cross-checked against a
component budget.

## Terms

- **Availability** is the percentage of active service time for which a tram is fit for revenue
  traffic: `100 x active service hours / (active service hours + downtime hours)`.
- **Active service time** is the time the tram is scheduled to be in revenue traffic. It excludes
  depot storage, layover, maintenance and overhaul. The engine consumes the field in
  `vehicle_t::get_maintenance_duration()`:
  `return ((sint64)active_service_time * (sint64)(100 - availability)) / 100ll;`
- **Downtime** is every period in which the tram cannot take revenue traffic: daily inspection,
  annual examination, works overhaul, unscheduled defects, and waiting for spares or a workshop
  place.
- **Calendar availability** is `(365 - whole days unavailable) / 365`. It uses the calendar as the
  denominator and counts layover and depot storage as available time.
- **Class** is a group of like vehicles within a waytype and traction type that share the
  maintenance regime, duty, era and technology.
- **Section** is one `name=` object in a `.dat` file; one file may hold several sections.
- **Electric power car** is a tram section with `engine_type=electric`. A **trailer** is a
  `tram_track` section with no `engine_type`.
- **Duty** is the annual distance and the mean end-to-end speed that together set the hours in
  traffic: `H = km / speed`.
- **Works overhaul** is the scheduled workshop visit at which the tram is stripped, its bogies and
  body are reconditioned, and it returns to service.
- **Repaint cycle** is the interval between full repaints. At Blackpool the Paint Shop worked to a
  four-year repaint life.
- **Rung** is the estimation-protocol level in
  [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md#estimation-protocol-used-when-no-measured-split-exists),
  from 1 (measured split) to 5 (analogical prior).
- **Grade** is the claim tag from [claim-tags](../claim-tags.md): `MEASURED`, `STATED`, `DERIVED`,
  `ESTIMATE` or `UNAVAILABLE`.
- **Engine** is the Simutrans-Extended program that loads the pakset and runs the game. **Pakset**
  is this data set, the `New/` directory, which the engine loads.

## The field and the two percentages

The engine measures availability against active service time, not the calendar. The two denominators
differ by the layover. A car laid up in winter for overhaul is unavailable in calendar terms but
outside the active service window, so the overhaul costs no active service time and the field value
is higher than the calendar value. A defect in August costs a full service day and lowers both. The
sources read do not give the season length for 1950-1989. In the 2000s the double-deck cars worked
about half the year (Palmer, p. 50), and a 1959 winter depot photograph shows the fleet laid up
(Palmer, p. 51). Much heavy work could therefore fall outside the service season; the sources do
not state that all of it did. Every value in this report is on the engine's basis and charges a
multi-day event at `days x H/365`, following the method in
[wear-rail-traction-availability-research](wear-rail-traction-availability-research.md).

## Class table

The pakset has 95 vehicle objects in `New/trams`: 89 `tram_track` sections, of which 76 are
electric power cars, 6 are steam trams, 7 are unpowered trailers, and 6 are horse-tram horses with
no `waytype`. [CODE New ex-15 working tree, 2026-11-30] The Blackpool class below is defined by
service in 1950-1989 and by the Blackpool works-overhaul regime, not by `intro_year`, because the
Balloon and Brush cars introduced in 1934 and 1937 carried most of the traffic in the 1950s and
1960s.

The Blackpool class duty and technology: 1930s to 1980s electro-mechanical cars on a seasonal seaside
stage service, about 40,900 km a car-year, with works overhauls and a four-year repaint cycle at
Rigby Road. The class is 7.9 per cent of the tram type, well below the half-of-type rejection line.

| Class | Era | Members (pakset object names) | n | Share | Value |
|---|---|---|---:|---:|---|
| Blackpool traditional electric fleet | 1950-1989 in service; pakset windows 1934-2015 | `Blackpool-Balloon`, `Blackpool-Brush`, `Blackpool-Coronation`, `Blackpool-ProgressTwin-Power`, `Blackpool-ProgressTwin-Trailer`, `Blackpool-Jubilee`, `Blackpool-Centenary` | 7 | 7.9% of 89 tram sections; 6 of the 76 electric power cars (7.9%) | 91 ESTIMATE |
| Glasgow Cunarder | 1948-1962 in service; pakset 1948-1954 | `glasgow-cunarder` | 1 | 1.1% | UNAVAILABLE |
| Sheffield Roberts | 1950-1960 in service; pakset 1950-1962 | `Sheffield-Roberts` | 1 | 1.1% | UNAVAILABLE |
| Blackpool Millennium (outside the era) | 1998-2005 | `blackpool-millenium` | 1 | 1.1% | 89 (modern class) |
| LCC E3 and HR2 tail-ends (outside the class) | 1930-1951 | `lcc-e3-class`, `lcc-hr2-class` | 2 | 2.2% | 95 (early electric class) |

Two scope notes. First, `blackpool-millenium` has `intro_year=1998` and `retire_year=2005`, so it is
a 1990-2026 object and belongs to the modern class. It is grouped with the Blackpool types because
four Balloon cars were rebuilt into Millennium cars between 1998 and 2004; this report records it
there for completeness without giving it the 1950-1989 value. Second, the existing row TR3 in
[wear-rail-traction-availability-rows.csv](wear-rail-traction-availability-rows.csv) defines the
class by `intro_year` 1950-1989, which selects five sections (`Blackpool-Centenary`,
`Blackpool-Coronation`, `Blackpool-Jubilee`, `Blackpool-ProgressTwin-Power`, `Sheffield-Roberts`).
That rule excludes `Blackpool-Balloon` and `Blackpool-Brush`, the two most numerous Blackpool types
in service in the era, and it also excludes `glasgow-cunarder` (`intro_year=1948`), which the TR3
description names. The class table above corrects the scope; the existing file is unchanged.

## Measured and stated observations

No source read gives a time budget, a cars-available return or an off-service days figure for any
1950-1989 electric tram class. The Ministry of Transport tramway return, which gives cars owned and
car-miles for the pre-1950 years, stops at 1949-50 ([negative-findings](negative-findings.md)). The
observations below are the counts that the sources state.

| Date | Observation | Figure | Grade | Source |
|---|---|---|---:|---|
| c. 1954-1957 | Post-war Blackpool fleet total: 116 streamliners (1930s cars), 8 Standard cars, 10 Pantograph cars, 25 Coronations | 159 cars | STATED | Palmer, p. 4 |
| 26 July 1953 | Trams in service in the afternoon | 112 cars | STATED | Palmer, p. 23 |
| 1 January 1954 | Trams in public service, by depot: 34 Rigby Road, 14 Marton, 14 Bispham | 62 cars | STATED | Palmer, p. 23 |
| 1954, after 15 July | Coronation cars off the road, quoted by the Works Superintendent | 14 of 25 | STATED | Palmer, p. 24 |
| Start of 1961 | Blackpool passenger fleet | 157 cars | STATED | Palmer, p. 48 |
| After March 1963 | Blackpool passenger fleet | 122 cars | STATED | Palmer, p. 48 |
| 2007 | Trams available for service, and stored for optional further use | 46 and 29 of 75 | STATED | Palmer, p. 4 |

The 1953 peak and the 1 January 1954 holiday count are a summer peak and a winter holiday
respectively. Neither is a random-date sample of the fleet. Against the eventual fleet of 159, the
112 cars in service on 26 July 1953 are 70.4 per cent; if the fleet on the day was 144-152 cars (an
assumption, the last Coronations not yet delivered), the share is 74-78 per cent. Either figure is a
lower bound on the serviceable share, because cars held spare are outside the count. The Coronation
count is a single class on one date in its first two years, when bearing and axle failures were
frequent (Palmer, p. 24). The 2007 count is a stock in the last years of the traditional fleet, when
many cars were already stored.

## Works practice at Rigby Road

The sources read give the shape of the maintenance regime, with the durations stated only
qualitatively.

- Body overhauls took "several weeks" in the Body Shop, depending on the work (Palmer, p. 54).
- The Paint Shop worked to a four-year repaint life; cars were varnished between repaints (Palmer,
  p. 55).
- Bogie overhauls ran on a separate cycle from body overhauls and repaints (Palmer, p. 50). A
  Coronation car was kept lifted in the 1960s to provide a float pair of Maley & Taunton bogies
  (Palmer, p. 54).
- Fitters inspected the tyres and brakes of the daily service cars each month (Palmer, p. 50).
- The works could not keep up in the 1970s. Brush car 629 was withdrawn in 1972 requiring an
  overhaul and scrapped in 1980 "due to Rigby Road workshops working throughout the 1970s on the
  one-man-operated (OMO) rebuild programme"; 638 was withdrawn in 1980 requiring an overhaul and
  scrapped in 1984 (Wikipedia, "Blackpool Heritage Trams", Brush section). Two Balloon cars, 714
  and 725, were "mothballed as they were in dire need of an overhaul" in the late 1970s (Wikipedia,
  "English Electric Balloon").
- The Centenary cars, built 1984-1988, received a mid-life overhaul between 1998 and 2006, 10 to 22
  years after build (Wikipedia, "Blackpool Heritage Trams", Centenary section).

## Duty

Blackpool tram mileage was 3.3 million car-miles in 1959 and 1.2 million in 1970
([research-pricing-report-49](research-pricing-report-49.md) section 4.3). The passenger fleet was
157 cars at the start of 1961 and 122 after March 1963. At 3.3 million car-miles over about 130
active cars, a car ran about 25,400 miles, or 40,900 km, in 1959. At a mean end-to-end speed of
19.3 km/h (12 mph), that is 2,120 active service hours. The report uses 2,100 hours and states the
range 1,730-2,120 hours, the low end being 3.3 million car-miles over 159 cars. The 12 mph speed is
an assumption: Blackpool's promenade track was reserved and faster than a city street tramway, and
the TR2 and TR3 rows use 14 km/h.

The existing TR3 class entry in
[wear-rail-traction-availability-research](wear-rail-traction-availability-research.md) assumes
48,000 km a year at 14 km/h, which is 3,429 active hours. That duty describes a city tramway, and
it overstates the Blackpool duty. A lower duty raises the cost of a given downtime in percentage
terms, which is why the component central case sits below the time interpolation.

## Component budget

Every component is an ESTIMATE or DERIVED; the table states the assumption and the source of its
shape.

| Component | Hours a year | Arithmetic | Grade | Basis |
|---|---:|---|---|---|
| Active service hours | 2,100 | 40,900 km / 19.3 km/h = 2,119, rounded to 2,100 | DERIVED | 1959 mileage and fleet, report 49; speed assumed |
| Annual examination | 6 | 1 day x 2,100/365 | ESTIMATE | London County Council (LCC) annual examination, [wear-report-road-tram](wear-report-road-tram.md) section 1 |
| Body overhaul and repaint | 40 | 4 weeks every 4 years = 7 days a year x 5.75 h | ESTIMATE | "several weeks", four-year repaint life, Palmer pp. 54-55 |
| Bogie overhaul | 27 | 2 weeks every 3 years = 4.7 days a year x 5.75 h | ESTIMATE | separate bogie cycle, Palmer p. 50 |
| Unscheduled repairs | 126 | 6% of 2,100 h | ESTIMATE | no source; 3-10% sensitivity |
| Waiting for spares or a place | 7 | 10% of examination and overhaul time | ESTIMATE | no source; same convention as the rail traction report |
| **Downtime** | **206** | 6 + 40 + 27 + 126 + 7 | | |
| **Availability** | **91.1%** | 100 x 2,100 / (2,100 + 206) | ESTIMATE | |

| Case | Downtime, h | Availability, % |
|---|---:|---:|
| Repairs 3% of active hours | 143 | 93.6 |
| Repairs 6% (central) | 206 | 91.1 |
| Repairs 10% | 290 | 87.9 |
| Repairs 6%, overhauls in the closed season | 132 | 94.1 |

The same budget implies 35.8 days off a year (206 / 5.75), so the calendar figure is
(365 - 35.8) / 365 = 90.2 per cent. The field value is 91.1 per cent; the 0.9-point gap is the part
of the downtime that the active-service denominator excludes.

The 6 per cent repair rate is the weakest input. It is the share of active service hours lost to
unscheduled defects, not the share of cars under repair at a date. The Coronation's 14 of 25 in
1954 is a class crisis and is not used as the rate; it is recorded because it shows how far a new
class could fall.

## The interpolation basis

The two adjacent class values are:

- **1900-1950 electric tram (TR2):** 95 per cent, band 93-97, DERIVED rung 3. Time budget: 48,000
  km a year at 14 km/h, annual Ministry of Transport examination, 13-day complete overhaul every
  two years, twelve repairs a year, waiting at 10 per cent. The 13-day overhaul and the two-year
  interval are measured at the London County Council's Charlton works.
- **1990-2026 modern light rail (TR4):** 89 per cent, band 86-91, ESTIMATE rung 4. Time budget:
  90,000 km a year at 30 km/h, 30-day inspection, mid-life refurbishment at 12 years, six repairs a
  year, waiting at 10 per cent. The 12-year refurbishment is the measured Manchester Metrolink
  event.

A time-linear interpolation between the class centres gives the point:

```
TR2 centre = (1885 + 1949) / 2 = 1917
TR4 centre = (1990 + 2026) / 2 = 2008
TR3 centre = (1950 + 1989) / 2 = 1970
value = 95 + (89 - 95) x (1970 - 1917) / (2008 - 1917)
      = 95 - 6 x 53 / 91
      = 91.5
```

The interpolation band is the two anchor points, 89-95. The outer bounds are the union of the
anchor bands, 86-97. The recommended point is 91: the component central case is 91.1, and the class
duty (about 40,900 km) is below both anchors, so a given downtime is a larger share of active
service time than in either anchor. That places the point just below the 91.5 interpolation. The
recommended band is 88-94: the 10 per cent and 3 per cent repair cases, which bracket the central
case.

This is an ESTIMATE at rung 5. Neither anchor is a measurement of this class, and the interpolation
assumes that the direction of change between 1917 and 2008 is monotonic. The class's equipment is
1930s to 1980s electro-mechanical, with none of TR4's condition monitoring, and its duty is below
TR2's; both point to the lower half of the 89-95 band.

## Why fleet figures are not availability

- **A spare ratio** is the number of vehicles held above the peak requirement divided by the fleet.
  It answers a fleet-sizing question at one design hour and records nothing about how long a spare
  is serviceable. The 2026-11-30 availability pass, recorded in
  [evidence-standards](../evidence-standards.md) and
  [dat-pass-2026-11-30](dat-pass-2026-11-30.md), used a bus spare ratio for trams; that value was
  not a measurement of this quantity.
- **Cars in service against cars owned** is a stock at a date. On 26 July 1953, 112 cars were in
  service against a fleet that eventually numbered 159. The source does not classify the cars that
  were not in service (47 against the eventual total of 159, fewer against the fleet on the day);
  they include cars held spare, cars stored and cars awaiting repair. The same applies to the 2007
  figure of 46 available and 29 stored.
- **A single-date count of cars off the road** measures one date. The Coronation's 14 of 25 in 1954
  gives 44 per cent available if all 14 were unfit; if any of the 14 were fit but idle, availability
  was higher, so 44 per cent is a lower bound. The count says nothing about the class over its
  22-year life. In steady state a random-date fraction off the road converts to
  `fraction x 365` off-days a car-year, but neither the 1953 peak nor the 1954 crisis is a random
  date.
- **A fleet total** (159, 157, 122) is a denominator, not a numerator. It counts the cars the
  undertaking held, and the sources do not say how many of them were fit on a given day.
- **A calendar percentage** uses 365 days as the denominator and counts winter lay-up as unavailable
  time. For a seasonal fleet it is lower than the engine's field value, because the field
  denominator excludes the winter lay-up. The gap is the layover.

## Recommended values

**Applied 2026-11-30.** The component budget includes a body overhaul and a bogie overhaul. The
`.dat` field excludes the works overhaul, so the applied value nets out the 40-hour body overhaul and
keeps the bogie overhaul and the examinations; the netted value is in
`wear-availability-targets.csv` and the record is
[dat-pass-2026-11-30](dat-pass-2026-11-30.md).

| Class | Era | Low | Point | High | Grade | Basis |
|---|---|---:|---:|---:|---|---|
| Blackpool traditional electric fleet | 1950-1989 | 88 | 91 | 94 | ESTIMATE, rung 5 | Interpolation 92; component central 91.1; repair sensitivity 87.9-93.6 |
| Glasgow Cunarder | 1948-1962 | - | UNAVAILABLE | - | UNAVAILABLE | No time budget or count |
| Sheffield Roberts | 1950-1960 | - | UNAVAILABLE | - | UNAVAILABLE | No time budget or count |
| Blackpool Millennium | 1998-2005 | 86 | 89 | 91 | ESTIMATE, rung 4 (TR4) | Modern light rail class (TR4); outside this era |

The 91 per cent applies to `Blackpool-Balloon`, `Blackpool-Brush`, `Blackpool-Coronation`,
`Blackpool-ProgressTwin-Power`, `Blackpool-ProgressTwin-Trailer`, `Blackpool-Jubilee` and
`Blackpool-Centenary`. `minimum_availability` takes the same value under the flat policy in
[wear-rows-availability.csv](wear-rows-availability.csv), because no measured
availability-by-distance curve exists.

The applied values in the tree are 100 for all 89 `tram_track` sections [CODE New ex-15 working
tree, 2026-11-30]. This report does not change them.

## What would move each row

- **Blackpool class:** a Blackpool Corporation Transport Committee return of cars available and cars
  in traffic by month, 1950-1989, or the Rigby Road works day-book giving the date each car entered
  and left the works. Either would replace the interpolation with a time budget.
- **Coronation:** the class repair record 1954-1975, or the Blackpool Corporation Transport
  Committee minutes for 1954-1955, giving cars off the road by cause and date.
- **1953 peak:** the Traffic Superintendent's daily car allocation sheets for July 1953, which would
  give the fleet on the day and the number serviceable but not required.
- **2007 stock count:** an operator's monthly availability return, which would replace the stock
  ratio with a time series.
- **Glasgow Cunarder:** Glasgow City Archives D-TR and D-TC, or Coplawhill works records.
- **Sheffield Roberts:** the National Tramway Museum catalogue's Sheffield "Summary of repairs done
  by day staff, 1957-1959", or Sheffield Transport annual reports 1944/45-1962/63.
- **Blackpool Millennium:** a modern operator's availability return; the class is outside this
  era.

## Access failures recorded for the next pass

- The built-in `websearch` returned HTTP 402, "You have exceeded your credits limit", on
  2026-11-30. No Exa search was available.
- The Google Books API returned HTTP 429 and the Open Library search-inside page returned a human
  verification challenge.
- The Internet Archive holds 409 issues of *Modern Tramway*, but the full text is lending-restricted:
  `_djvu.txt` returned HTTP 401 and the search-inside endpoint returned HTTP 403.
- Cloudflare blocked the Hull repository copy of the Buckley 1987 Sheffield thesis and the
  blackpool-trams.yolasite.com fleet pages. `tramwaymuseum.org.uk` did not resolve. `ekeving.se`
  returned HTTP 403. Mojeek returned HTTP 403.
- DuckDuckGo's HTML endpoint worked. One query found the Palmer book; a second query for a
  Blackpool availability figure returned no results. Negative result, not proof of absence.

## Open questions

1. **Does the engine's active service time follow the seasonal timetable?** If it does, Blackpool's
   winter overhauls cost no active service time and the class value sits at the top of the band
   (94). If the engine runs a flat year-round schedule, the winter works must be charged and the
   value sits at the bottom (88).
2. **Why does the pakset retire `Blackpool-Balloon` in 1957 and `Blackpool-Brush` in 1953?** The
   historical Balloon cars ran to 2011, and the Brush cars to the modernisation of 2011-2012. The
   in-game 1958-1979 class is the Progress Twin, not the historical Balloon fleet. The retirement
   dates are a separate scope question and are unchanged here.
3. **Does "off the road" in the 1954 quotation mean every unfit car, or only cars under repair?**
   This report reads it as every unfit car. If it means only cars under repair, the count is a
   lower bound on unavailability and the 44 per cent is an upper bound on availability.
4. **Should the LCC E3 and HR2 tail-ends be in the class?** They retire in 1951, share the London
   pre-1950 regime, and are excluded.

## Sources

- **[S1]** Palmer, Steve. *Blackpool's Trams Past & Present*. Venture Publications, 2007. Free MDS
  Book Sales edition, read at https://www.lthlibrary.org.uk/library/MDS/BlackpoolTrams.pdf.
  Pages 4, 23, 24, 48, 50, 51, 54 and 55.
- **[S2]** Wikipedia, "Blackpool Heritage Trams", sections "Brush Railcoach cars", "Coronation
  cars", "Progress Twin Set cars", "Jubilee cars" and "Centenary cars",
  https://en.wikipedia.org/wiki/Blackpool_Heritage_Trams, accessed 2026-11-30.
- **[S3]** Wikipedia, "English Electric Balloon",
  https://en.wikipedia.org/wiki/English_Electric_Balloon, accessed 2026-11-30.
- **[S4]** [research-pricing-report-49](research-pricing-report-49.md), section 4.3, the Blackpool
  tram mileage and fleet series.
- **[S5]** [wear-rail-traction-availability-rows.csv](wear-rail-traction-availability-rows.csv),
  rows TR2, TR3 and TR4.
- **[S6]** [wear-report-road-tram.md](wear-report-road-tram.md), section 1, the LCC Charlton
  examination and overhaul.
- **[S7]** [wear-rail-traction-availability-research.md](wear-rail-traction-availability-research.md),
  sections 2 and 4.4, the time-budget method and the tram component table.
- **[S8]** [negative-findings.md](negative-findings.md), "Tramcar maintenance, 1950-1990".

**Theory-of-mind audit.** Performed. It found three faults, corrected before writing: "the class"
was used before the class table defined it; the interpolation was stated without saying that both
anchors are estimates rather than measurements; and the 1953 and 1954 counts were described as
availability without saying that one is a demand peak and the other a single class on one date. The
audit also confirmed that every term with a special meaning is defined in the Terms section and
that every linked document exists.
