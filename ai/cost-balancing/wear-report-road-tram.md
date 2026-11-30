# Road and tram overhaul intervals: evidence report

**Area:** road and tram overhaul intervals and event sequences, pak128.Britain-Ex for
Simutrans-Extended 15.x. **Date:** 2026-11-29. **Output:** this report and
`wear-rows-road-tram.csv` (34 evidence rows). No `.dat` file, workbook, existing knowledge-base
document or other file was changed, and no git command was run.

**Terms.** A **works overhaul** is a scheduled workshop visit at which the vehicle is stripped, its
major units are exchanged or reconditioned, and it returns to service with its wear reset; the
engine charges it through `initial_overhaul_cost`, `max_overhaul_cost` and
`max_distance_between_overhauls`. An **engine major overhaul** is the same event confined to the
engine. A **D dock** is the Midland Red name for its heaviest mileage-based inspection. The **Wasp
programme** is London Regional Transport's 1980s reduced body-off overhaul. **Applied values** are
those the compiled objects carry; they were read from the `.dat` files for context only, never used
as evidence.

## Method, and a search failure worth recording

`websearch` returned no results for any of five queries, and DuckDuckGo's HTML endpoint served one
page and then a bot challenge. The pass therefore fetched known URLs directly. Commercial Motor
article pages render in full to a plain fetch, so that archive is usable — a route the earlier passes
recorded as closed.

## 1. Trams

**1900-1939 is confirmed first-hand.** At the London County Council's Charlton works every car was
examined annually and certified to the Ministry of Transport before relicensing, and "generally a car
is given a complete overhaul, occupying about thirteen days, every second year"; trolley bases, booms
and heads were renewed annually with overhauled units
[LITERATURE:https://greenwichindustrialhistory.blogspot.com/2014/04/charlton-tram-depot.html]. The
thirteen days support the applied `overhaul_month_tenths` of 0.4, and 2 years x 48,000 km gives the
applied 96,000 km.

**1950-1990 remains unmeasured.** Three new attempts failed. The Buckley 1987 Sheffield thesis was
read in full text (517 pages): its text layer contains one occurrence of "overhaul" and no
works-overhaul interval. The Glasgow Life archivist note calls Coplawhill a depot where cars were
"housed, cleaned and inspected" and gives no cycle. The Ochojna 1974 Edinburgh thesis is an
image-only PDF, so it could not be searched. The Ministry tramway return stops at 1949-50. **The
applied three years is unsourced**, and 144,000 km is arithmetic on it. Nothing contradicts it;
nothing supports it.

**The modern event is measured, the modern distance is not consistent with it.** Metrolink's 26 T68
cars, built for the 1992 opening, each had a £80,000 mid-life refurbishment in 2004 at 12 years,
having each run about one million miles (1,609,344 km)
[LITERATURE:https://www.manchestereveningnews.co.uk/news/greater-manchester-news/metrolink-fleets-million-mile-service-1148795].
The applied 1,080,000 km is 33 per cent below that event distance, because the 90,000 km reference
duty is Nottingham's forecast mileage, not Metrolink's measured ~134,000 km a car-year. Supertram's
fleet (1992-94) was refurbished from 2006 to early 2009, a second mid-life event at 12-15 years, from
an encyclopaedic source only. **No measured recurring heavy-exam interval exists.**

**Event mapping.** The field should carry the complete works overhaul; the annual examination and
annual trolley-gear renewal are the routine event.

## 2. Buses and coaches

**London.** The twelve-month police licence set the 1920s cycle: the fleet went through Chiswick
annually, 15 buses a day over 245 working days. Aldenham lengthened it to 3.5 years at the 1956
opening, four years by January 1965 on a strict time basis regardless of mileage at £2,000 a bus, six
years by the 1970s (catalogue description, not re-read this pass), and four to five years in the 1984
Wasp programme, before London Buses
discontinued complete overhauls in October 1985 and closed Aldenham in November 1986
[LITERATURE:https://content.tfl.gov.uk/research-guide-33-aldenham-bus-works.pdf]. The sequence is
**not monotonic**: six years was cut to four to five before abandonment.

The Aldenham event was **body and chassis only**: engines and gearboxes were exchanged at the garage,
not overhauled with the bus. The engine ladder is a second, mileage-based event, measured in 1952 at
Midland Red 147,000 miles (236,574 km), Coventry 125,000 miles (201,168 km, raised from 100,000),
Wolverhampton 120,000 miles (193,121 km), Walsall 150,000 miles (241,402 km) and Burton-on-Trent a
unit change at 200,000 miles (321,869 km). Liverpool ran a five-year complete overhaul for
Certificates of Fitness at Edge Lane, changing engines only as needed, with some Leylands past
400,000 miles.

**Applied-value check.** The compiled bus objects carry **35,000 km (to 1929), 120,000 km (1930-1964)
and 220,000 km (1965 on)**, not a single 220,000 km figure. The 220,000 km rung is doubly supported:
four years at the 55,000 km class duty, and inside the measured 193,000-241,000 km engine band. The
120,000 km rung is 74,565 miles, 50-62 per cent of that band; whether it was meant as 120,000 miles is a
costing-pass question.

## 3. Lorries

The ladder is measured and mileage-based throughout. A 1938 4-5 ton rigid was "thoroughly
overhauled and brought into the equivalent of new condition" every 45,000 miles (72,420 km), with
repaint at the same point. In 1950 a 3-5 ton lorry took a top overhaul at 30,000 miles, a reconditioned engine at 90,000 miles (144,841 km) and an engine-plus-chassis job
at 48,000 miles. In 1955 a petrol 6-tonner took an engine overhaul at 50,000 miles (80,467 km, £60)
and a chassis and body overhaul including a second engine at 100,000 miles (160,934 km, £220). A 1973
whole-life study assumed a 200,000-mile life while operators sought 500,000. In 2023 an operator
changed clutch and turbocharger at 500,000 km, and the article states modern engines and gearboxes
last at least five years or 750,000 km.

**Band by band.** The 80,000 km rungs are measured. The 160,000 km rung is a **1955** figure
(100,000 miles) displaced to 1960-1984 without a 1960-1984 measurement. The 400,000 km rung is an
estimate: 53 per cent of the 2023 design life and below the measured 500,000 km component interval,
so it overstates the overhaul frequency if the field carries the engine event.

## 4. Vans

The measured events are engine replacements: a Reliant 5-cwt at 15,000 miles (24,140 km), a Commer
8-cwt at 40,000 miles (64,374 km), and a 1959 10-cwt petrol van at two engines per 100,000 miles, one
per 50,000 miles (80,467 km). The 1956 fleet also gave economic
lives to disposal: 75,000 miles for the Reliant vans, 150,000 for a group including the Bedford vans,
and 250,000 for the E.R.F. lorries and Rolls-Royce cars.

**Two corrections.** Report 48's "Bedford 150,000-mile life" is a class life: it applies to a group
of vehicles. And the brief's 60,000 km rung appears in **no compiled van object**; the `.dat` files carry 80,000 km to 1959, 160,000 km for 1960-1984 and 400,000 km from
1985. The 80,000 km rung is supported (the 1959 arithmetic gives 80,467 km); the 160,000 km rung has
no van measurement.

## 5. What the single field should represent

| Class | Event the field should carry | Evidence |
|---|---|---|
| Tram | Complete works overhaul (modern: mid-life refurbishment) | 2 years, 13 days, LCC; 12 years, Metrolink |
| Bus, coach | Engine major overhaul | 120,000-150,000 miles, five municipal fleets, 1952 |
| Lorry | Complete vehicle overhaul to 1960; engine exchange after | 45,000-50,000 miles; 90,000 miles; 500,000 km |
| Van | Engine replacement | 15,000-50,000 miles |

## 6. Years and kilometres

| Class and era | Years evidenced | Km evidenced | Applied |
|---|---|---|---|
| Tram, 1900-1939 | 2 (LCC) | 96,000 | 96,000 |
| Tram, 1950-1990 | none | 144,000 (arithmetic) | 144,000 |
| Tram, 1990-2026 | 12 (Metrolink) | 1,609,344 (measured) | 1,080,000 |
| Bus, to 1929 | 1 (licence) | ~35,000 at one year's duty | 35,000 |
| Bus, 1930-1964 | body 2-3 (1947), 5 (Liverpool) | engine 193,121-241,402 | 120,000 |
| Bus, 1965-1985 | 4 (1965), 6 (1970s), 4-5 (1984) | 220,000 at 4 x 55,000 | 220,000 |
| Lorry, to 1959 | — | 72,420-160,934 | 80,000 / 80,000 |
| Lorry, 1960-1984 | — | 160,934 (1955) | 160,000 |
| Lorry, 1985-2004 | — | 500,000-750,000 | 400,000 |
| Van, to 1959 | — | 24,140-80,467 | 80,000 |
| Van, 1960-1984 | — | none | 160,000 |
| Van, 1985-2004 | — | none | 400,000 |

## 7. What remains unavailable, and the route

- **Tram 1950-1990 interval.** Route: the National Tramway Museum catalogue's Sheffield "Summary of
  repairs done by day staff, 1957-1959"; Glasgow City Archives D-TR and D-TC; Blackpool transport
  accounts; the Ministry returns after 1949-50.
- **A modern recurring heavy-exam interval.** Route: an operator maintenance plan or contract
  workscope, or the light-rail safety body's maintenance guidance.
- **The 1970s six-year London cycle.** The London Transport Museum record returned HTTP 403; the TfL
  archives (LT001890/077, vehicle overhaul programmes 1930-1975) hold the programme.
- **Post-1985 complete-overhaul practice.** A municipal fleet's post-1985 maintenance schedule would
  close it.
- **Van body and chassis overhaul.** No price and no interval; a light-van fleet account would close
  it.

## Sources read this pass

1. Wonders of World Engineering, part 32, "London's trams", mid-1930s, transcribed at
   https://greenwichindustrialhistory.blogspot.com/2014/04/charlton-tram-depot.html
2. Manchester Evening News, "Metrolink fleet's million-mile service", 10 August 2004,
   https://www.manchestereveningnews.co.uk/news/greater-manchester-news/metrolink-fleets-million-mile-service-1148795
3. TfL Corporate Archives, Research Guide No 33: Aldenham Bus Works (2024),
   https://content.tfl.gov.uk/research-guide-33-aldenham-bus-works.pdf
4. Commercial Motor, 31 January 1922, p.16; 29 June 1926, p.11; 11 February 1938, p.96; 16 September
   1938, p.34; 19 December 1947, p.43; 11 August 1950, p.46; 21 March 1952, p.42; 11 April 1952,
   p.45; 28 January 1955, p.50; 17 August 1956, p.50; 22 January 1965, p.59; 20 April 1973, p.31;
   7 April 1984, p.22; 30 November 1985, p.22; 15 December 2011, p.38.
   https://archive.commercialmotor.com
5. Transport Engineer, "Life extension", May 2023,
   https://te.mydigitalpublication.co.uk/articles/life-extension
6. Buckley R.J., Sheffield tramways thesis, 1987,
   https://hull-repository.worktribe.com/output/4212086
7. Ochojna A., Edinburgh thesis, 1974, https://era.ed.ac.uk/handle/1842/6826 (image-only PDF)
8. Glasgow Life, "Ask the Archivist: Glasgow trams",
   https://www.glasgowlife.org.uk/libraries/family-history/stories-and-blogs-from-the-mitchell/ask-the-archivist/ask-the-archivist-glasgow-trams
9. Wikipedia, "Sheffield Supertram", accessed 2026-11-29 (refurbishment 2006-2009)
10. Research passes 37, 42, 47, 48 and 49 for the figures not re-read this pass: the 1959 van
    composition, the 1970s six-year London cycle and the 2026 Supertram life extension.
