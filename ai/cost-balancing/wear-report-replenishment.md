# Replenishment time by vehicle class

**Area:** the dwell a vehicle needs at a replenishment stop, recorded as `replenishment_seconds`.
Evidence register: [wear-rows-replenishment.csv](wear-rows-replenishment.csv). No `.dat` changes.

**Terms.** A **range stop** is a halt at which a convoy replenishes because its remaining range
cannot reach a later facility. **Replenishment** is restoring the range: coal, water, fuel, or (for
a horse) rest and feed. A **replenishment facility** is a halt containing a building with
`replenish_enable=1` whose `waytype` matches the convoy's waytype. The **dwell** is the time the
convoy stands there; the engine takes the longest `replenishment_seconds` among vehicles with
`range > 0`. For a horse, the **change time** puts a fresh team into the coach and the **full rest**
is what the same horse needs before working again. For an aircraft, the **turnaround** runs from
brakes-on to doors closed. **Bunkering** is taking ship's fuel and **coaling** is loading locomotive
coal.

## 1. What the pakset holds

Every vehicle with a non-zero `range` carries the class `replenishment_seconds` from section 2
onward, and the airport aprons carry `replenish_enable=1`. The applied values
are in [range-replenishment-pass-2026-11-30](range-replenishment-pass-2026-11-30.md). A vehicle
without a range has no replenishment event, so the engine does not apply the field to it.

The eight carriage sections in `New/trains/4wheel-1870s.dat` carry `replenishment_seconds=0`; a
carriage is unpowered and has no `range`, so the field has no effect on it
`[CODE New/trains/4wheel-1870s.dat]`.

**The horse carries the field.** `road-horse-cleveland-bay-double` sets `range=24` and
`replenishment_seconds=5400`, the full rest of the same horse
`[CODE New/bus/horse-cleveland-bay.dat]`. The 50-240-second change time would apply only if the
engine exchanged the tractive unit at a stop; it keeps the same horse in the convoy.

`replenish_enable=1` appears on the air aprons in `New/stations/airport.dat`; the harbour buildings
in `New/stations/harbour.dat` (6); and the `StagingInn` stop in
`New/stations/staging-inn.dat` (1700-1844). The air terminal buildings in
`New/stations/1950s-terminal-building.dat`, `New/stations/deco-terminal.dat` and
`New/stations/modern-terminal-building.dat`, the bus terminals in `New/stations/bus-stops.dat`
(1920 and 1952), the truck stops in `New/stations/truck-stops.dat` (11, from 1750), the loading bays
in `New/stations/bus-stops.dat` and every rail station building carry 0 or omit the key, which
defaults to 0 `[CODE New/stations]`. `LargeInn` in `New/stations/staging-inn.dat` is an extension
without `waytype`, so its `replenish_enable=1` does not match a road convoy and has no effect
`[CODE New/stations/staging-inn.dat]`. Aircraft and ships replenish at the stand and berth; the
horse-era `StagingInn` is the road facility; motor road vehicles and trains replenish at depots.

## 2. Aircraft

AeroTime states that for smaller aircraft and short-haul work the turnaround "can be as short as 25
minutes and no longer than 40 minutes", and for long-haul airlines and larger aircraft "between
90-120 minutes"; it puts the cabin clean at eight minutes and a 30,000 litre uplift inside a
25-minute turn `[LITERATURE:https://www.aerotime.aero/articles/32767-how-it-works-the-aircraft-turnaround]`.

The field should carry the **full turnaround, not refuelling only**. The trigger is range, 1,700 to
14,320 km for an airliner here: the aircraft stops once, passengers aboard, and the whole turn
happens then. Refuelling alone is 7.9 minutes for a 30,000 litre uplift at 1,000 US gallons a
minute `[LITERATURE:https://en.wikipedia.org/wiki/Gasoline_pump#Design]`, less than the cabin clean.

Recommended: narrow-body 2,100 s; wide-body 6,300 s; turboprop 1,800 s; piston airliner 2,400 s;
large piston 3,600 s; pre-1945 and light 900 s. Piston and turboprop are era transfers from the
modern band, `ESTIMATE` rung 2; no period schedule was read.

## 3. Ships

The bunkering rates are in [wear-report-bunkering](wear-report-bunkering.md): coal at 50-70 tonnes
an hour by lighter at anchor, 120-150 tonnes an hour per electric grab and up to 1,500 tonnes an
hour at Panama; oil at 130-150 tonnes an hour from a barge and 400-1,000 tonnes an hour at a shore
terminal. The applied policy is full-bunker endurance and the full-bunker dwell; the applied values
are in [range-replenishment-pass-2026-11-30](range-replenishment-pass-2026-11-30.md). Full bunkers
are 11-38 hours for a tramp and 37-60 hours for a liner. `harbour.dat` carries
`replenish_enable=1`, so a ship replenishes at the berth.

## 4. Steam locomotives

The event has three parts in the order the BR handbook gives them: coal, water, then over the
ashpit `[LITERATURE:https://archive.org/details/handbook-for-railway-steam-locomotive-enginemen p.20]`.

Water is measured. Tratman records columns discharging about 1,200 US gallons a minute (Baltimore
and Ohio, 8-inch), 4,000 (Chicago and North Western, 12-inch) and 5,000 (Chicago and Alton,
12-inch) `[LITERATURE:https://archive.org/details/railwaytrackand02tratgoog pp.179-180]`. A 4,000
gallon tender fills in 3.3 minutes at the slowest of those rates.

Coal is fast only where mechanical. The Link-Belt plant handled 100 tons an hour, so an 8-10 ton
bunker takes 4.8-6.0 minutes. Manual coaling is unmeasured; the register's 20-60 minutes is the
mechanical rate divided by 5 to 15, the largest steam uncertainty.

Recommended: water column 180 s; mechanical coaling 300 s; manual coaling 2,400 s; ashpit 1,500 s;
full shed turn-round 5,400 s where the pakset wants the whole visit.

## 5. Diesel, electric and multiple units

UK pumps for large vehicles deliver up to 130 litres a minute and light-vehicle pumps 50 litres a
minute, under the Weights and Measures Act 1985 section 12 certificate
`[LITERATURE:https://en.wikipedia.org/wiki/Gasoline_pump#Design]`. A 3,000-4,500 litre locomotive
tank takes 23-35 minutes at a road pump and a depot point is faster, so the register takes 1,500 s
for a diesel locomotive and 600 s for a diesel multiple unit. Electric locomotives and trams carry
no fuel: `range` is 0, the field does not apply, and 0 is recorded so a later `.dat` pass does not
leave the default on them.

## 6. Road, narrow gauge and bio vehicles

At the same certificate rates: bus 180 s, coach 240 s, lorry 300 s, van 90 s, all fuel only. The
motor-road stops carry `replenish_enable=0`; the horse-era `StagingInn` is the only effective road
facility with 1. A bus or lorry therefore replenishes at a depot, where `depot_t::convoi_arrived()`
discards the load, so no passenger is aboard during fuelling. Narrow-gauge steam takes the manual
coaling case at a 1-3 ton bunker (1,200 s) and narrow-gauge diesel the 130 litre a minute rate
(480 s). The other human-powered bio vehicles have no fuel event; where they have a range, the horse
rest value applies.

## 7. Horses and stage coaches: the recommendation

**The stage.** Harper gives ordinary coach stages of "ten to fifteen miles or more" and early mail
stages of "six to eight miles"
`[LITERATURE:https://archive.org/details/stagecoachmailin01harp pp.160, 189]`; the Postal Heritage
account has fresh horses every 10 to 15 miles
`[LITERATURE:https://en.wikipedia.org/wiki/Mail_coach]`. The pakset's `range=24` km is the top of
that band.

**The change time.** Tristram has the allowance at Hounslow as one minute, "often done in fifty
seconds by those nimble-fingered horse-keepers"
`[LITERATURE:https://archive.org/details/coachingdaysand00thomgoog p.105]`. Harper deducts 15
minutes for changing over the 52-mile Cambridge run, three to four minutes a change. Range
50-240 s, point 60 s.

**The full rest.** No measured rest interval was found. A horse that has pulled a coach 16-24 km at
10-18 km/h must be unharnessed, watered, fed and cooled before another stage. The register records
3,600-7,200 s, point 5,400 s (90 minutes), `ESTIMATE` rung 5, and names the coaching inn's horse
book as the document that would replace it.

**Which the field should carry.** The engine keeps the same vehicles in the convoy: nothing
exchanges the tractive unit at a stop. The dwell must therefore be the full rest, **5,400 s**.
Recording 60 s would price a fresh team's work as if the same horse needed no recovery.

**Effect on speed and economics.** `road-horse-yorkshire-coach-double` runs at 18 km/h with
`range=19` `[CODE New/bus/horse-yorkshire-coach.dat]`; 19 km take 63 minutes.

| `replenishment_seconds` | Cycle | Average speed | Legs in a 16-hour day | km a day |
|---|---|---|---|---|
| 60 (default) | 64 min | 17.7 km/h | 14.9 | 284 |
| 600 (the brief's figure) | 73 min | 15.6 km/h | 13.1 | 249 |
| 5,400 (recommended) | 153 min | 7.4 km/h | 6.3 | 119 |

The rest cuts average speed by 58 per cent against the default. Output per vehicle-hour falls to 42
per cent, so the part of the cost fixed per vehicle-day rises about 2.4 times per seat-km while the
per-kilometre running cost is unchanged. A day's work falls from 284 km to 119 km, still above the
15-25 miles (24-40 km) of an ordinary coach horse but inside the range claimed for hard-worked mail
horses `[LITERATURE:https://archive.org/details/horsesstables00fitzuoft para. 134]`.

Set the same 5,400 s on every road horse with `range > 0` (Cleveland Bay 24 to Friesian 30 km). For
`BoatHorsesFly` (`range=24`, water waytype) the towpath leg is walked at 3-4 km/h, so 5,400 s is a
minimum.

**The alternative.** If a later engine allowed the tractive vehicle to be exchanged at a stop, 60 s
would become correct and the coach would average 17.7 km/h, close to the 16-19 km/h Harper records
for the best roads. One field cannot carry both.

## Rows added

33 rows: 8 aircraft, 6 ship, 5 rail-steam-loco, 4 rail-diesel/electric/multiple-unit/tram, 4 road,
4 horse, 2 narrow-gauge. 6 `STATED`, 10 `DERIVED`, 16 `ESTIMATE`, 1 `UNAVAILABLE`.

## Unavailable, and the route

- **A ship bunkering rate.** Read and found empty: the Bunkering and Coal trimmer articles and an
  Internet Archive title search. Route: a port bunkering procedure giving a maximum delivery rate,
  or a bunker receipt giving tonnes and pumping hours.
- **A period aircraft handling schedule.** Route: a BEA or BOAC handling instruction, or a 1940s
  airport planning manual giving stand occupancy by type.
- **A measured manual coaling, ashpit or turn-round time.** Route: a shed time book or a BR depot
  instruction giving minutes per engine.
- **A measured horse rest interval.** Route: a coaching inn's horse book, or a mail-coach contract
  fixing horses per mile.

## Access

`websearch` returned HTTP 402 (no credits) and DuckDuckGo's HTML endpoint returned a bot challenge,
so no search engine was usable. Evidence came from direct fetch of named URLs and the Internet
Archive metadata API, which needs no key. Page numbers are printed page numbers.

## Theory-of-mind audit

Re-read as a reader who has not seen this session: special terms are defined at first use, every
figure names its source, its arithmetic and its scope, and the one recommendation that changes
pakset behaviour states its arithmetic, its effect and its alternative.
