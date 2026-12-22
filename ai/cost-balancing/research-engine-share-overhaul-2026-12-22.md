---
status: draft
verified: none
---

# Engine share of major-overhaul cost and of major-overhaul time: road vehicles, 1920s to 1990s
**Covers**: this document and the evidence register [research-engine-share-overhaul-2026-12-22-rows.csv](research-engine-share-overhaul-2026-12-22-rows.csv): the
engine's proportion of the total cost and of the total time of a major overhaul, by vehicle class and era, for petrol-engined and diesel-engined buses, coaches,
lorries and vans, United Kingdom, 1920s to 1990s, with a range and a grade for each figure. The register holds one row per evidence row of the research pass of 2026-12-22
(rows R01 to R34), repeats the master table of that work column for column and adds an `ocr_or_not_reread_flag` column; its rows R28 to R34 are not in
date order. Sections name the rows they rest on and the source numbers of the list under **Sources**; each register row states its source with author, date, page and
URL. Read with [evidence-standards](../evidence-standards.md) and [claim-tags](../claim-tags.md). This is a research record; it writes no value to any pakset `.dat`
file.

## Terms
- **Major overhaul**: a scheduled heavy works event that strips, inspects or renews the vehicle's major assemblies (engine, gearbox, axles, chassis, body). Routine
  examinations, oil changes, decarbonising (a "top overhaul"), docking and repainting are not major overhauls. Where a source calls a lighter event an overhaul, the
  row says so.
- **Engine share of cost**: engine-attributable cost divided by the total cost of the same major-overhaul event, expressed as a percentage. Where the engine is not
  part of the event, the share is stated as "not part of the event" rather than as a number.
- **Engine share of time**: engine-attributable works or out-of-service time divided by the total works or out-of-service time of the same event.
- **Engine**: the power unit as exchanged or reconditioned (crankcase, block, pistons, bearings, crankshaft, valves and, where the price includes them, the
  accessories listed in the row). Injection equipment, turbocharger, water pump and compressor are named where a price includes them.
- **Chassis and body part**: gearbox, axles, steering, brakes, frame, cab, body, seats, paint and the labour attributable to those.
- **Grades**: `MEASURED` (a contemporary transaction, an operator's own record or an official report), `STATED` (a trade-press or historian figure that is not itself
  a transaction record), `COMPUTED` (arithmetic on stated figures, arithmetic shown), `ESTIMATE` (judgement), `UNAVAILABLE`. The grade vocabulary of
  [evidence-standards](../evidence-standards.md) is `MEASURED`, `STATED`, `DERIVED`, `ESTIMATE` and `UNAVAILABLE`; each row keeps the grade the register records.
- **Money**: nominal money of the year stated, in pounds sterling, in the unit printed; nothing is inflation-adjusted. The pound sign is written `GBP` in this
  document and in the register.
- **Field quantities**: `initial_overhaul_cost`, the overhaul price before the escalation in `overhauls_before_max_cost`, and `max_overhaul_cost`, the overhaul price
  at and after `overhauls_before_max_cost`, together the cost of one major overhaul ([engine-feature-gaps](../engine-feature-gaps.md) gives the value each takes when
  omitted); `overhaul_month_tenths`, the works time of one overhaul, "Out-of-service time for one heavy works event" in tenths of a game month; and
  `max_distance_between_overhauls`, the distance between major overhauls in game km, converted from the historical distance by dividing by `76.0917` (the last two in
  the field register of [evidence-standards](../evidence-standards.md)).

## Composition of the cost of a complete or major overhaul
Five sources give a component split of a complete overhaul cost: four are from the same author ("S.T.R.", the *Commercial Motor* costs editor) working on lorry and
van costing between 1948 and 1955, and the fifth is an independent coach operator's statement in 1947. No component split of a bus overhaul cost was found in any
era, and no component split of any diesel-engined vehicle's complete overhaul cost was found in any era. The five rows are R04, R05, R06, R09 and R12 of the register
(sources 7, 2, 1, 3 and 15); the splits, in the words of the sources, are:

| Row | Vehicle, year and event | Component split in the words of the source |
|---|---|---|
| R06 | 6-ton petrol lorry, 1949, 48,000 miles | "At 48,000 miles a thorough overhaul of chassis and bodywork, including fitting of a reconditioned engine, will be necessary. I take it that the cost of a new engine will be GBP 75, chassis parts GBP 40, materials for body repairs GBP 15, and labour charges, GBP 40, amounting in all to GBP 170" |
| R05 | 5-ton petrol 30 m.p.h. van, 1948, 48,000 miles | "The final operation at 48,000 miles is in effect a complete chassis and body overhaul. A reconditioned power unit with components is fitted, the chassis is thoroughly examined, all worn parts are replaced and finally, the body is repaired, to ensure a further 50,000 miles service, and the van is completely repainted." Materials: "an engine at, say, GBP 55 to GBP 60, new parts for chassis ... costing at least GBP 20 to GBP 25. Body costs could not fall below GBP 25 to GBP 30", giving "GBP 100 to GBP 115" for materials; labour "GBP 70 to GBP 80"; total "GBP 170 to GBP 195", with a mean figure of GBP 180 assumed |
| R12 | Petrol-engined 6-tonner, 1955 | "Probably GBP 60 will cover the cost of the engine overhaul or of a reconditioned unit and it will be necessary after 50,000 miles. So far as the major overhaul of chassis and bodywork is concerned, I propose to take it that it becomes necessary after 100,000 miles and will cost GBP 220 or so, including the fitting of a second reconditioned engine" |
| R04 | Twelve 32-seater coaches, 1947, petrol | Engines returned to the manufacturer for reconditioning at an average of GBP 120 an engine, needed in alternate years; coach body overhaul averaging GBP 200 a body, also in alternate years; chassis maintenance (labour GBP 800 a year for three men, materials, spares, renewals and chassis maintenance GBP 2,400 a year) costed as an annual running charge with "Engine overhauls ... extra" |
| R09 | 2-ton vehicle, 1950, work done out at 7s. an hour, fuel not stated | "I now allow for an engine overhaul every 36,000 miles. Nowadays, in the case of the popular types of chassis at least, an engine overhaul usually means fitting a re-conditioned engine and a fair price for that is GBP 60"; "Chassis overhaul, which comes next, probably costs about the same as the engine overhaul, including materials, that is GBP 60, but as it occurs only every 72,000 miles". Body repairs are priced separately at GBP 12 a year, so this row's "chassis overhaul" excludes the body |

**The engine event and the chassis-and-body event.** Two sources state that the engine is overhauled more often than the rest of the vehicle, and two large bus
undertakings ran the engine event and the chassis-and-body event on different triggers:

| Source | What it states |
|---|---|
| *Commercial Motor*, 28 January 1955, p. 50 (row R12, source 15) | "It is the experience of commercial-vehicle users in every class that engine overhaul is necessary at least twice as often as for the rest of the chassis." |
| *Commercial Motor*, 7 November 1947, p. 48 (row R27, source 4) | The 1947 costing explicitly separates the engine event from the chassis-and-body event: "the engine overhaul is assumed to take place every 25,000 miles and is charged for so that the cost is excluded from the price of the chassis and body overhaul" |
| *Commercial Motor*, 13 July 1956, p. 42 (row R14, source 32) | Liverpool Passenger Transport Department from 1956: "The chassis frame and body are overhauled on a time basis, and the engine, gearbox and other running units according to mileage" |
| *Commercial Motor*, 22 January 1965, p. 59 (row R17, source 12) and 2 November 1956, p. 56 (row R15, source 8) | London Transport from 1956 to 1965 did not overhaul engines in the works visit at all: engines and gearboxes were "exchanged for reconditioned units as and when necessary, this work being done at the local garage" (1965), and in 1956 "Normal replacement of these units is done by the garages to which the buses are attached" |

**Computed engine share of cost.** All arithmetic is shown; each figure is `COMPUTED` from the stated components.

| Row | Event | Components | Engine share |
|---|---|---|---|
| R06 (1949, 6-ton petrol lorry, 48,000 miles) | single combined event | engine GBP 75, chassis parts GBP 40, body materials GBP 15, labour GBP 40, total GBP 170 | 75 / 170 = **44.1 per cent** of the total; 75 / 130 = 57.7 per cent of materials |
| R05 (1948, 5-ton petrol van, 48,000 miles) | single combined event | low case: engine GBP 55 of GBP 170; high case: engine GBP 60 of GBP 195 | 55 / 170 = **32.4 per cent**; 60 / 195 = **30.8 per cent**; engine share of materials 55 / 100 = 55.0 per cent and 60 / 115 = 52.2 per cent |
| R12 (1955, 6-ton petrol lorry) | engine event at 50,000 miles and chassis-and-body event at 100,000 miles | engine GBP 60; chassis and body GBP 220 including a second engine at GBP 60 | engine inside the 100,000-mile event: 60 / 220 = **27.3 per cent**. Over the 100,000-mile cycle: engine 2 x GBP 60 = GBP 120 against chassis and body GBP 220 - GBP 60 = GBP 160, so 120 / 280 = **42.9 per cent** |
| R04 (1947, 32-seater petrol coach) | engine event and body event, both in alternate years | engine GBP 120, body GBP 200 | 120 / 320 = **37.5 per cent** of the two scheduled events |
| R09 (1950, 2-ton van) | engine event at 36,000 miles, chassis event at 72,000 miles | engine GBP 60, chassis GBP 60 | 60 / 120 = **50.0 per cent** per event; over 72,000 miles engine 2 x GBP 60 = GBP 120 against chassis GBP 60, so 120 / 180 = **66.7 per cent** |

Two qualifications on the 1948 and 1949 rows:

1. The GBP 75 (1949) and GBP 55 to GBP 60 (1948) are the price of a purchased reconditioned engine, so a large part of the engine's own labour is inside that price.
   The 1948 article says so: "on that reconditioned engine charged at GBP 55 to GBP 60, a large proportion of labour charge is included, so that if I take GBP 100 to
   GBP 115 for materials, I can assess labour as GBP 70 to GBP 80". The separately charged labour is therefore predominantly chassis and body work, and the engine
   share of the total is close to the 31 to 32 per cent computed above rather than to the 52 to 55 per cent materials share.
2. The 1948 row's labour was not costed from man-hours; the author derived it as a proportion of materials.

## Composition of the time off the road for a complete overhaul
**Whether the engine exchange or engine overhaul was inside the same works visit.** The answer differs by operator, and the difference is a design fact rather than a
measurement. The rows are R01, R03, R08, R15 and R17 (sources 31, 18, 27, 8 and 12).

| Operator and year | Engine inside the works visit? | Evidence |
|---|---|---|
| London General Omnibus Company, Chiswick, 1922 | Yes. The chassis is stripped on a moving platform through five sections: scuttle, footboards, tank housing, petrol tank, bonnet and radiator; then engine, exhaust pipes and silencer; then steering column, gear and brake controls and brake connections; then gearbox and propeller shaft; finally front and rear axles with springs. | R01 |
| Ribble Motor Services, Frenchwood, 1938 | Yes. "Complete vehicle overhauls are done, the unit-exchange principle is not used." The body is removed on the day the bus is brought in and the chassis stripped of its units. | R03 |
| Birkenhead Corporation, Laird Street, 1948 | Yes, but by unit replacement. "A full overhaul at 120,000 miles is worked on a unit-replacement system, the machine being completely stripped and reconditioned assemblies fitted; the whole job is finished within a fortnight." | R08 |
| London Transport Executive, Aldenham, 1956 | No. "The chassis frame, still containing the engine and gearbox, is then take off the line... Only in the event of a major repair to the frame being necessary is the engine or gearbox removed. Normal replacement of these units is done by the garages to which the buses are attached." | R15 |
| London Transport, Aldenham, 1965 | No. Engines and gearboxes are exchanged at the local garage; steering and axle units are removed at overhaul and replaced by reconditioned units from Chiswick. | R17 |

An OCR caution on the 1965 row: the archive text reads "Chassis and gearboxes are not overhauled at Aldenham, or indeed at the same time as a bus is overhauled." The
same paragraph names Chiswick as "also responsible for the overhaul of engines, gearboxes and electrical units", so the first word may be an OCR misreading of
"Engines". Either reading gives the same operational conclusion - the power unit and gearbox are not part of the Aldenham works visit - but the original printed page
was not inspected.

**Measured times**, in the words of the sources. The rows are R01 to R03, R07, R08, R11, R15, R18, R20 and R26 (sources 31, 17, 18, 9, 27, 19, 8, 29, 20 and 22).

| Row | Event | Time as stated |
|---|---|---|
| R01 (1922, Chiswick) | body painting, transfers, lining and varnishing | "quite practicable to get ... through in three days" |
| R02 (1926, Chiswick) | body overhaul; chassis overhaul, engine inside it; vehicle out of service | Body: about four working days: one hour in the stripping shed, eight hours on the repair line, two and a half days in the paint shop, three hours on the remounting and finishing line. Chassis: "two days". Out of service: two days, because the licence and identity move to a completed bus; no more than 1 per cent of the 4,000-bus fleet is ever out for complete overhaul |
| R03 (1938, Ribble) | docking at about 10,000 miles (a periodic inspection, not a major overhaul) | "two whole days for the larger vehicles" |
| R07 (1949, Birmingham) | engine overhaul; body rebuilding, including removal of panels and renewal of all pillars and bearers | "An engine overhaul normally takes about three weeks"; body rebuilding "may take from six to seven weeks" |
| R08 (1948, Birkenhead) | full overhaul at 120,000 miles, complete strip with reconditioned assemblies | "the whole job is finished within a fortnight" |
| R15 (1956, Aldenham) | complete bus overhaul | "each bus spends only 15 working days in the factory"; "During its stay of about 15 working days at Aldenham, it will have required four or five days in the body-repair and chassis-overhaul sections" |
| R11 (1953, Bedford tippers) | engine change after 60,000 miles; renewing a back axle or a gearbox | "about 6 1/2 hours"; "about 1 1/2 hours" |
| R26 (1939, Perkins P6 exchange) | engine replacement under the Perkins Perpetuity Plan | "There is no delay involved in engine overhaul, all that is necessary being the replacement of the unit, which can be done in a few hours" |
| R18 (1967, Class 3 lorry) | mechanical side of an overhaul, three men | "the mechanical side of the overhaul can be cleared up by three men in eight to 12 days"; cab, body and wings "would need reducing attention over several service periods" |
| R20 (1991, Scania 142) | fitting an exchange engine; in-frame overhaul in the operator's own workshop; engine sent to an independent reconditioner | "installation takes 15 hours"; "stripping and rebuilding the engine took 40 hours"; "seven days should be allowed for the job" |

| Case (row, source) | Engine share of time | Basis and condition |
|---|---|---|
| Birmingham 1949, diesel fleet (R07, source 9) | `COMPUTED` conditional range: 3 / 9 = 33.3 per cent to 3 / 10 = 30.0 per cent (midpoint 3 / 9.5 = 31.6 per cent) | Engine 3 weeks against body 6 to 7 weeks if the two run one after the other. The source does not say whether the body, which was "lifted and sent to the coachbuilders for complete rebuilding", ran concurrently with the engine work. If it did, the elapsed time is 6 to 7 weeks and the engine is not the binding constraint. The source does not resolve it, so the row is a conditional range, not a measurement. |
| Aldenham 1956 and 1965 (R15, R17; sources 8, 12) | Not a share: the engine is not in the works visit | The measured 15 working days are body and chassis days; the engine event is a separate garage exchange of hours. |
| Chiswick 1926 (R02, source 17) | `UNAVAILABLE` | The engine is inside the two-day chassis figure and the source does not split it, even though the body and chassis times are measured. |
| Birkenhead 1948 (R08, source 27) | `UNAVAILABLE` | A single 14-day figure for the whole vehicle, including unit replacement, with no split. |

## Engine exchange prices against body-and-chassis overhaul cost

| Row | Year | Measured figure: exchange engine or overhaul cost |
|---|---|---|
| R26 | 1939 | Perkins P6: engine first cost GBP 250 (or the difference between a petrol-engined chassis and a Perkins-equipped one); replacement at GBP 62 10s for the first and second time and GBP 72 10s on subsequent occasions; replacement advisable at about 80,000 miles |
| R16 | 1959 | AEC Southall: basic exchange charges "vary from GBP 205 to GBP 285 for current models", with new liners, pistons and rings, main and big-end bearings, reground crankshaft, replaced valve seats and new valves, a year's guarantee, a whole day on the dynamometer; throughput 30 to 35 engines a week, capacity 50, or 100 with a night shift |
| R17 | 1965 | London Transport Aldenham: "an average of GBP 2,000 per bus once every four years, excluding units overhauled at Chiswick" |
| R19 | 1972 | AEC 691 bus engine, repair after seizure with damaged liners and a cracked tappet housing: GBP 195 against GBP 295 for a new unit; bent rear-axle casing: GBP 50 repair against GBP 250 replacement |
| R21 | 1980 | Volvo: "exchange units cost approximately 50 per cent of the price of the equivalent new unit"; a new TD 701 engine (F86 version) GBP 7,112 against GBP 2,997 for a reconditioned unit |
| R20 | 1991 | Scania 142 V8 exchange engine GBP 12,611.54 including water pump, compressor, flywheel and housing, manifolds, turbocharger, oil cooler and all injection equipment; in-frame overhaul parts and oil GBP 3,210.88 |

The rows of the table are R16, R17, R19, R20, R21 and R26 (sources 13, 12, 14, 20, 30 and 22). The computed ratios are:

| Ratio | Rows and sources | Computation and condition |
|---|---|---|
| Exchange engine against the new engine's price | R26, R21, R19 (sources 22, 30, 14) | Perkins 62.5 / 250 = 25.0 per cent and 72.5 / 250 = 29.0 per cent (1939); Volvo 2,997 / 7,112 = 42.1 per cent (1980). The AEC 1972 repair at 195 / 295 = 66.1 per cent of new is a repair of a seized unit, not a scheduled exchange, and is not comparable with the other two. |
| Exchange engine against a body-and-chassis overhaul | R16, R17 (sources 13, 12) | AEC 1959 GBP 205 to GBP 285 against Aldenham 1965 GBP 2,000 gives 10.3 per cent to 14.3 per cent (`COMPUTED`). This ratio crosses six years and is not adjusted for price change; it is an order of magnitude, not a same-date measurement. No source prices an engine exchange and a body-and-chassis overhaul in the same year for the same vehicle. |
| Body-and-chassis overhaul against a new bus in the same year | R17, R28 (sources 12, 26) | GBP 2,000 (1965) against GBP 7,000 for a Leyland Atlantean in 1965 (forum-quoted from Deans, *Glasgow Trolleybuses*, p. 39) gives 28.6 per cent (`COMPUTED`). This is the overhaul's share of capital, not the engine's share of the overhaul. |
| A coach engine against a new coach | R04 (source 7) | GBP 120 (1947) against GBP 2,400 for a new 32-seater at 1947 prices is 5.0 per cent, and against the GBP 1,500 original purchase price is 8.0 per cent (`COMPUTED`). |

**Petrol against diesel.** No source gives an engine exchange price and a matched total overhaul cost for both a petrol-engined and a diesel-engined vehicle of the
same class and date. The exchange prices themselves cannot be compared across classes: a 6-ton petrol lorry's reconditioned engine was GBP 75 in 1949 and GBP 60 in
1955, a 3 to 5 ton lorry's GBP 120 to GBP 140 in 1950, a 2-ton van's GBP 60 in 1950, a coach's GBP 120 in 1947, and AEC bus oil engines GBP 205 to GBP 285 in 1959
(rows R06, R12, R10, R09, R04 and R16; sources 1, 15, 16, 3, 7 and 13).

## The engine's share of the new-vehicle price and the diesel premium
**Diesel premium over the petrol engine, as a manufacturer price.** The rows are R22 to R26 (sources 21, 24, 25, 23 and 22).

| Row | Year | Premium as stated | Chassis prices as stated | Premium as a share of the petrol chassis price (`COMPUTED`) |
|---|---|---|---|---|
| R22 | 1930 | AEC 95 b.h.p. heavy-oil engine (Acro licence) "at an extra cost of GBP 100" on each goods and passenger model except the Mercury and Monarch; the 110 b.h.p. engine "at an extra cost of GBP 25" on the first three passenger chassis | Regal 28-35-seater GBP 1,100; Ranger 26-29-seater GBP 1,125; Regent 50-52-seater GBP 1,200; Renown six-wheeled GBP 1,400; Majestic 6-tonner GBP 966 to GBP 1,060 | 100 / 1,100 = 9.1 per cent to 100 / 1,400 = 7.1 per cent |
| R23 | 1933 | "The extra GBP 150 for the compression-ignition-engined chassis" (a salesman's schedule for a 7-ton lorry, accepted by the author as reasonable) | not stated in the text read | UNAVAILABLE |
| R24 | 1935 | Leyland Cub: "Oil-engined goods chassis cost GBP 150 more, and similarly powered passenger chassis GBP 135 more" | goods KZ1 GBP 385, SKZ1 GBP 405, KZ4 GBP 395, KZ3 GBP 405, SKZ3 GBP 425; passenger KP2A GBP 415, SKP2A GBP 440, KP3A GBP 440, SKP3A GBP 455 | passenger 135 / 455 = 29.7 per cent to 135 / 415 = 32.5 per cent; goods 150 / 425 = 35.3 per cent to 150 / 385 = 39.0 per cent |
| R25 | 1938 | Perkins P6 fitted to a 5-ton lorry under 2 1/2 tons unladen "for something less than GBP 250 (that including provision for an allowance for the petrol engine taken out)" | petrol-engined vehicle net initial cost GBP 300; the same vehicle oil-engined GBP 550 | 250 / 300 = 83.3 per cent |
| R26 | 1939 | "the difference between the price of a petrol-engined chassis and one equipped with the Perkins P6 engine be GBP 250"; a GBP 200 difference in initial cost is used for a 5-tonner in the operating-cost comparison | 5-tonner, Tables of Operating Costs basis | 200 / (chassis price not stated) = UNAVAILABLE |

OCR caution on the 1930 row: the archive text prints the AEC figures as "an extra cost of MOO" and "at an extra cost of 225", which read as GBP 100 and GBP 25; the
original printed page was not inspected. The GBP 135 Leyland Cub premium also appears in Ron Phillips, *A History of the Leyland Bus* (Crowood, 2015), p. 34, dated
there to 1933, and p. 48 is cited for petrol-to-diesel conversions "at a cost of about GBP 450". Those figures were not read in the book; they are recorded from the
Simutrans forum thread quoted in [research-and-forum](../research-and-forum.md) (row R29, source 26). The forum post dates the GBP 450 Titan PD3 conversions "in the
1930s", which is inconsistent with the PD3's production period, so that post's model-and-date pairing should not be relied on without the book.

**The petrol engine's own share of the chassis price.** One source gives it indirectly. The 1938 Perkins article states that "the chassis, less engine, can be taken
as costing GBP 250 as against the GBP 300 of the original petrol-engined chassis", so the petrol engine is about GBP 50 of a GBP 300 petrol-engined 5-ton chassis, or
16.7 per cent (`COMPUTED`, one source, one vehicle class, 1938). The oil engine's premium of "something less than GBP 250" is therefore several times the value of
the petrol engine it replaces, and the oil-engined chassis at GBP 550 is roughly 1.8 times the petrol chassis (row R25, source 23). No manufacturer price list
itemising an engine separately from a chassis was found, and no statement of the form "the engine is X per cent of the cost of a commercial vehicle" was found in any
British trade source of the period.

## Engine share by era and class
Every cell states the share, its range, its grade and the rows it rests on. A cell is `UNAVAILABLE` where no source in the register supports it. The rows are R01 to
R09, R11, R12, R15 to R18, R20 and R26 (sources 31, 17, 18, 7, 2, 1, 9, 27, 3, 19, 15, 8, 13, 12, 29, 20 and 22).

| Era and class | Engine share of major-overhaul cost | Engine share of major-overhaul time | Rows |
|---|---|---|---|
| Bus, 1920s (London General Omnibus Company, Chiswick) | `UNAVAILABLE`. The only measured cost is painting and varnishing at GBP 14 a bus in 1926, which is the finishing stage only and not an overhaul cost. | `UNAVAILABLE`. The engine is inside the two-day chassis overhaul and the source does not split it; the body takes four working days and the bus is out of service two days. | R01, R02 |
| Bus, 1930s (Ribble Motor Services) | `UNAVAILABLE`. | `UNAVAILABLE`. The engine is inside the complete overhaul at Frenchwood, and the only measured time is a two-day docking at about 10,000 miles, which is not a major overhaul. | R03 |
| Bus, 1940s-1950s, municipal (Birmingham 1949, Birkenhead 1948) | `UNAVAILABLE`. | Conditional range 30 to 33 per cent if engine and body run sequentially (`COMPUTED` from Birmingham: engine about three weeks, body six to seven weeks). Birkenhead's whole 120,000-mile overhaul including unit replacement is finished within a fortnight with no split. | R07, R08 |
| Bus, 1956-1965 (London Transport, Aldenham and Chiswick) | Not part of the event, therefore no share. The measured GBP 2,000 a bus (1965) excludes the units overhauled at Chiswick. For scale, an AEC oil-engine exchange at GBP 205 to GBP 285 (1959) is 10.3 to 14.3 per cent of the GBP 2,000 (`COMPUTED`, six years apart, unadjusted). | Not part of the event. Body-and-chassis time is 15 working days in the factory, of which four or five days are in the body-repair and chassis-overhaul sections (1956); the engine exchange happens at the garage and takes hours. | R15, R16, R17 |
| Coach, 1940s (private operator, twelve 32-seater petrol coaches) | 37.5 per cent of the two scheduled events (`COMPUTED` from `MEASURED` components: engine GBP 120, body GBP 200, both in alternate years). Chassis repair is an annual running charge and is excluded. | `UNAVAILABLE`. | R04 |
| Lorry and van, 1948-1955, petrol, single combined event | 30.8 to 44.1 per cent (`COMPUTED` from `STATED` components: 1948 five-ton van 30.8 to 32.4 per cent; 1949 six-ton lorry 44.1 per cent). | `UNAVAILABLE`. The engine change is measured at 6 1/2 hours (1953), but no total works time for the same event was found. | R05, R06, R11 |
| Lorry and van, 1948-1955, petrol, full cycle with the engine done twice as often | 42.9 to 66.7 per cent of major-overhaul spend over a cycle (`COMPUTED`: 1955 six-tonner 42.9 per cent; 1950 two-tonner 66.7 per cent). These rest on two different interval ratios, so they are not a single class value. | `UNAVAILABLE`. | R09, R12 |
| Lorry, 1960s | `UNAVAILABLE`. | Not an engine-only split: the mechanical side (engine and transmission) takes three men eight to twelve days, and cab, body and wings are left to later service periods. | R18 |
| Diesel-engined vehicle, any era, any class | `UNAVAILABLE`. No source in the register gives a component split of a complete overhaul cost for a diesel-engined vehicle. | `UNAVAILABLE` for a share. The only engine-specific times are exchange times (a few hours, 1939; 6 1/2 hours, 1953; 15 hours, 1991). | R20, R26 |

## What remains unavailable, and the route
1. **A component split of a bus overhaul cost, any era.** No bus overhaul invoice or costing breakdown was found. Route: London Transport Museum and TfL Corporate Archives
   (the Aldenham and Chiswick works records; TfL Research Guide No 33, *Aldenham Bus Works*); municipal transport undertaking abstracts of accounts and transport committee
   minutes (Birmingham, Birkenhead, Liverpool, Glasgow, Manchester), where works accounts commonly carry separate engine, chassis and body heads; The National Archives `AN`
   series British Transport Commission and London Transport Executive files; operator annual reports of the company and municipal fleets. The 1947 coach row shows the kind of
   record that answers the question: an operator's own split of engine overhaul, body overhaul and chassis repair (row R04, source 7).
2. **A component split of a diesel-engined vehicle's complete overhaul cost, any era.** Route: the same archive route as item 1, restricted to diesel-engined fleets;
   manufacturer exchange-engine price lists (AEC, Leyland, Gardner, Perkins, Cummins) read against a same-year body-and-chassis overhaul figure from the same
   operator.
3. **A same-date pair of an engine exchange price and a body-and-chassis overhaul cost.** Route: a municipal or company works cost account for one year, or a
   trade-press article of the late 1950s or 1960s that lists both.
4. **The petrol engine's value as a share of a chassis price, for more than one vehicle and date.** Only the 1938 Perkins-derived figure (about GBP 50 of a GBP 300
   chassis) was found. Route: manufacturer price lists with an engine itemised, or a chassis maker's "chassis less engine" quotation, in the *Commercial Motor*
   archive's "Wheels of Industry" columns for the 1920s and 1930s.
5. **The engine's time inside a works visit that includes it (Chiswick 1922 to 1926, Ribble 1938, Birkenhead 1948).** Route: works progress records or a
   time-and-motion account of a chassis line; the 1922 article states only that engine overhaul time had been cut "to one-third of that previously occupied" with no
   absolute figure (rows R01, R02, R03 and R08; sources 31, 17, 18 and 27).
6. **The 1933 Leyland Cub GBP 135 and the GBP 450 conversion figures in Phillips, *A History of the Leyland Bus*, pp. 34 and 48.** The Internet Archive copy
   (`https://archive.org/details/historyofleyland0000phil`) is lending-restricted and was not read. Route: the printed book, or a library copy.
7. **Modern engine share of a new commercial vehicle's cost.** Non-British model-based cost-structure studies exist (for example the UC Davis Institute of
   Transportation Studies report at `https://itspubs.ucdavis.edu/download_pdf.php?id=2859` and the Ricardo/ICCT e-truck teardown at
   `https://theicct.org/wp-content/uploads/2022/01/Final-Report-eTruck-Virtual-Teardown-Public-Version.pdf`). Neither was read in full, so no figure from either is
   used here. They would give the engine's share of a new diesel tractor's cost, which is an upper bound on the engine's share of that vehicle's overhaul cost, but
   they are recent consultancy estimates and not British historical evidence.

## Is a petrol-versus-diesel difference in engine share supportable?
No, not from direct evidence. No source in the register gives a component split of a complete overhaul cost for a diesel-engined vehicle, so there is no diesel
engine share to compare with the 31 to 44 per cent petrol figures. Three indirect indications exist, and they point in different directions:

1. **The diesel engine cost much more to buy.** The premium was 7.1 to 9.1 per cent of a large AEC bus chassis in 1930 and 29.7 to 39.0 per cent of a light Leyland
   Cub chassis in 1935, and 83.3 per cent of a GBP 300 petrol five-ton chassis for a proprietary Perkins in 1938 (rows R22, R24 and R25; sources 21, 25 and 23). A
   higher first cost does not by itself make the engine a larger share of an overhaul, because an exchange engine cost 25 to 42 per cent of a new engine's price in
   the two cases where both are known.
2. **Diesel engines ran much longer between overhauls.** Birkenhead's diesel bus engines were not examined until about 300,000 miles when the department let them run on (row
   R13, source 33), Birmingham hoped for 150,000 miles between reconditioning overhauls against an average yearly bus mileage of 36,000 (row R07, source 9), and Birkenhead's
   full overhaul with unit replacement sat at 120,000 miles in 1948 (row R08, source 27). A longer engine interval against an unchanged chassis-and-body cost would make the
   engine a smaller share of lifetime major-overhaul spend for a diesel vehicle than for a petrol one. That is an inference from intervals, not a measurement of shares.
3. **Whole-vehicle maintenance was stated to be slightly higher for oil engines**: 1.55d. against 1.60d. per mile for a 7-ton lorry (1933), and +0.07 to +0.10d. per
   mile (1938 to 1939). 1933: "I should say that the total cost of maintenance of a 7-ton lorry would be 1.55d. per mile, in the case of a petrol-engined vehicle,
   and 1.60d per mile in the other" (row R23). 1938: an extra 0.10d. per mile for maintenance and 0.02d. per mile for lubricating oil on the oil engine (row R25).
   1939: "If an allowance of 0.07d. per mile be made on account of extra cost of maintenance" (row R26). These are whole-vehicle maintenance differentials per mile,
   not engine-overhaul shares, and the same author as the 1948 to 1955 lorry and van costings states the point is contested between large and small operators: large
   operators with organised maintenance "can effect maintenance of their oil-engined vehicles at an expense no more than, and sometimes less than, that which they
   find prevails in respect of petrol-engined vehicles" (rows R23, R25 and R26; sources 24, 23 and 22).

One diesel lorry figure exists without a component split: a 5-ton oil-engined lorry at about 20,000 miles needed "a thorough overhaul" costing about GBP 80 (row
R31). Its scope is not defined and its mileage is less than half the 48,000-mile petrol events in rows R05 and R06, so it cannot be compared with them. The evidence
is therefore sufficient to say that the engine event and the chassis-and-body event were often separate events on different triggers, and insufficient to say by how
much the engine's share of a diesel vehicle's overhaul differs from a petrol vehicle's.

## Sources
Every source below was fetched and read in full unless its register row says otherwise. Source 11 yielded no row, and the URL of row R30 was not fetched.

1. [LITERATURE:https://archive.commercialmotor.com/article/27th-may-1949/22/main-tena-ce] (row R06)
2. [LITERATURE:https://archive.commercialmotor.com/article/2nd-april-1948/45/rock--botton-osts-for-maintenance] (row R05)
3. [LITERATURE:https://archive.commercialmotor.com/article/16th-june-1950/51/estimating-maintenance-costs] (row R09)
4. [LITERATURE:https://archive.commercialmotor.com/article/7th-november-1947/51/make-an-estimate-of-your-costs-i-n-discussions-wit] (row R27)
5. [LITERATURE:https://archive.commercialmotor.com/article/17th-june-1949/23/fallacious-profits] (row R31)
6. [LITERATURE:https://archive.commercialmotor.com/article/25th-march-1949/25/a-fitting-case-for] (row R32)
7. [LITERATURE:https://archive.commercialmotor.com/article/2nd-may-1947/50/calculating-costs-for-workmens-services] (row R04)
8. [LITERATURE:https://archive.commercialmotor.com/article/2nd-november-1956/58/mass-prodl-bus-overha] (row R15)
9. [LITERATURE:https://archive.commercialmotor.com/article/10th-june-1949/21/mainta-the-bic-munin-bus] (row R07)
10. [LITERATURE:https://archive.commercialmotor.com/article/22nd-june-1951/54/estimated-costs-and] (row R33)
11. [LITERATURE:https://archive.commercialmotor.com/article/8th-april-1960/76/the-changing-face-of-maintenance] (no row)
12. [LITERATURE:https://archive.commercialmotor.com/article/22nd-january-1965/60/ating-the-routemaster] (row R17)
13. [LITERATURE:https://archive.commercialmotor.com/article/10th-april-1959/72/engine-rebuilding-to-plan] (row R16)
14. [LITERATURE:https://archive.commercialmotor.com/article/17th-november-1972/98/when-to-repair-rather-than-replace] (row R19)
15. [LITERATURE:https://archive.commercialmotor.com/article/28th-january-1955/53/maintenance-what-it-costs] (row R12)
16. [LITERATURE:https://archive.commercialmotor.com/article/11th-august-1950/49/what-an-engine-costs] (row R10)
17. [LITERATURE:https://archive.commercialmotor.com/article/29th-june-1926/11/two-days-for-a-bus-overhaul] (row R02)
18. [LITERATURE:https://archive.commercialmotor.com/article/11th-february-1938/96/how-precision-maintenance-keeps-1000-buses-on-the-] (row R03)
19. [LITERATURE:https://archive.commercialmotor.com/article/27th-february-1953/38/seeing-to-it-himself] (row R11)
20. [LITERATURE:https://archive.commercialmotor.com/article/7th-november-1991/104/engine-options] (row R20)
21. [LITERATURE:https://archive.commercialmotor.com/article/18th-november-1930/44/wheels-of-industry-the-wheels-of-wealth-will-be-st] (row R22)
22. [LITERATURE:https://archive.commercialmotor.com/article/28th-july-1939/33/does-the-oil-engine-sc-e-for-30-mph-vehicles] (row R26)
23. [LITERATURE:https://archive.commercialmotor.com/article/30th-september-1938/53/profit-from-the-light-type-oiler] (row R25)
24. [LITERATURE:https://archive.commercialmotor.com/article/3rd-march-1933/66/problems] (row R23)
25. [LITERATURE:https://archive.commercialmotor.com/article/2nd-august-1935/40/a-new-range] (row R24)
26. [FORUM:https://forum.simutrans.com/index.php?topic=6521.175] (rows R28 and R29)
27. [LITERATURE:https://archive.commercialmotor.com/article/23rd-april-1948/38/lbirkenh-d-deal] (row R08)
28. [LITERATURE:https://archive.commercialmotor.com/article/14th-april-1961/44/london-transport-overhaul-works-reorganized] (row R34)
29. [LITERATURE:https://archive.commercialmotor.com/article/16th-june-1967/54/know-how-29-preventive-maintenance-14bigger-jobs] (row R18)
30. [LITERATURE:https://archive.commercialmotor.com/article/9th-february-1980/25/a-fair-exchange] (row R21)
31. [LITERATURE:https://archive.commercialmotor.com/article/31st-january-1922/16/a-works-which-ovei] (row R01)
32. [LITERATURE:https://archive.commercialmotor.com/article/13th-july-1956/42/new-docking-system-saves-money] (row R14)
33. [LITERATURE:https://archive.commercialmotor.com/article/16th-may-1958/47/money-wasted-in-docking] (row R13)

Not fetched, so no figure from it is used: `https://archive.commercialmotor.com/article/8th-february-1935/130/a-new-leyland-cub-model` (row R30, listed because its
figure appeared in a search result and agrees with row R24); the two modern cost-structure studies named in item 7 of "What remains unavailable, and the route" were
not read in full either. Source 11 (*Commercial Motor*, "The Changing Face of Maintenance", 8 April 1960, p. 76) was read and yielded no row: it discusses how the
lengthening interval between major overhauls changes the split of maintenance cost per mile between servicing and repair, and gives one bus company's pre-war dock
grades (light 20,000 miles, medium 60,000 miles, heavy 80,000 to 90,000 miles), but it contains no component cost or time that bears on the engine's share.

## Method
- **Search tool.** Exa through the MCP server: `tools.exa.web_search_exa`, one search per turn, each with the objective text required by the project instructions.
  Seven searches were run: (1) the 1949 lorry overhaul composition; (2) bus overhaul cost composition; (3) oil-engine extra cost against chassis price lists; (4)
  1960s bus complete-overhaul cost; (5) Ron Phillips's Leyland Cub figure; (6) bus engine exchange cost against complete overhaul cost; (7) engine as a percentage of
  vehicle manufacturing cost.
- **Fetching.** Every page cited was retrieved with `tools.exa.web_fetch_exa` and read to the end; long articles were read in two or three offsets. Search-result
  highlights were not treated as evidence, and no figure here rests on a highlight alone.
- **Access.** `archive.commercialmotor.com` article pages are behind a JavaScript challenge for a plain fetch; every *Commercial Motor* article was retrieved through
  the Exa contents endpoint and came back as full article text. The archive's own search was not used, so coverage of the archive is not systematic.
- **Access failure.** The Internet Archive copy of Ron Phillips, *A History of the Leyland Bus*, is lending-restricted, so the GBP 135 (p. 34) and GBP 450 (p. 48)
  figures could not be verified at the source; they are recorded in row R29 as read from the Simutrans forum post that quotes the book.
- **OCR.** The archive's text is optical-character recognition and misreads some figures: "GBP 14" prints as "114" (1926), "GBP 100" as "MOO" and "GBP 25" as "225"
  (1930), "GBP 135" as "2135" (1935). Each such row says so. One sentence of the 1965 Aldenham article may be misread ("Chassis and gearboxes" where "Engines and
  gearboxes" would fit the following sentence); the original printed page was not inspected.
- **Scope limit.** No pakset `.dat` file, script or knowledge-base document was read for evidence, no pakset price enters any calculation, and no git command was
  run.

## Open questions
- Does the Birmingham body rebuilding of 1949 (row R07) run concurrently with the engine overhaul? The source does not say, so the 30 to 33 per cent is a conditional
  range.
- Is "Chassis and gearboxes" in the 1965 Aldenham article (row R17) a misreading of "Engines and gearboxes"? The printed page was not inspected.
- Do the printed pages confirm the readings the archive's optical-character recognition misprints in rows R02, R22 and R24?
- Does the forum post's pairing of the Titan PD3 with the "1930s" conversions (row R29) rest on the book?
- Should a row graded `COMPUTED` be recorded as `DERIVED`, the grade [evidence-standards](../evidence-standards.md) gives to arithmetic on measured components?
