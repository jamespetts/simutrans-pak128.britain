# Marine bunkering: rates, capacities and the range-stop dwell

**Area:** the dwell a ship needs at a range stop, recorded as `replenishment_seconds`.
Evidence register: [wear-rows-bunkering.csv](wear-rows-bunkering.csv). No `.dat` changes.

**Terms.** A **range stop** is a halt at which a convoy replenishes because its remaining range
cannot reach a later facility. **Bunkering** is taking ship's fuel: coal into bunkers, or oil and
diesel into tanks. A **full bunker** fills the bunkers from empty; a **top-up** replaces the fuel
burned since the last stop. The engine replenishes every vehicle with `range > 0` at a range stop
and takes the longest `replenishment_seconds` among them; cargo and passenger loading is modelled
separately `[CODE New/ai/engine-feature-gaps.md, section Range stops and replenishment]`.

## 1. What the pakset holds

Eighty-one ship sections set `range > 0`: 29 steam, 28 diesel, 6 petrol, 11 sail and 7 bio, with
ranges 6-400 km, most 50-250 km. No ship sets
`replenishment_seconds`, so every ship takes the 60-second default, and all six harbour buildings
carry `replenish_enable=1` `[CODE New/boats, New/boats/boats192, New/boats/boats224,
New/stations/harbour.dat]`.

The tugs, diesel barges and diesel narrowboats set no `range`, so the field never applies to them.
The tug and inland-narrowboat rows in
[wear-report-replenishment](wear-report-replenishment.md) are unreachable in play and are not
repeated.

## 2. Coal, 1850-1945

Manual work scales with the gang. A coal-heaver with a basket moved 1 ton an hour from a barge
into bunkers, and 2 tons an hour with a steam winch; twelve men handled 240 tons in ten hours, 24
tons an hour `[LITERATURE:https://archive.org/details/mechanicalhandl01zimmgoog p.4]`. At
Salonika coal came from lighters in bags at 10-15 tons an hour, and at Piraeus lighters at anchor
delivered 50-70 tons an hour `[LITERATURE:https://archive.org/details/in.ernet.dli.2015.223591
pp.233, 245]`.

Mechanical plant is an order of magnitude faster: two electric grabs at the Piraeus coal quay,
each 120-150 tons an hour `[LITERATURE:https://archive.org/details/in.ernet.dli.2015.223591 p.233]`.
American coal wharves in 1919 ran at 30-80 tons an hour — Galveston's grab 50, its belt conveyor
30-60, its bunkering plant 80, two floating barges 190 between them
`[LITERATURE:https://archive.org/details/portandharborfa00statgoog p.26]`. Panama delivered
up to 1,500 tons an hour, "regulated by the amount of necessary trimming"
`[LITERATURE:https://archive.org/details/panamacanalr25193132isth, September 1931]`.

The largest measured manual case is USS *Leviathan*, 1919: the crew stowed 2,050 tons in 22
coaling hours (93.18 t/h), the stevedores 2,400 tons in 32 hours (75.0 t/h)
`[LITERATURE:https://archive.org/details/the-transport-ace-1919-uss-leviathan]`.

Capacities: a US Shipping Board tramp of 6,599-11,440 gross tons carried 1,138-1,787 tons of coal,
with daily consumptions of 46-79 tons in the same table; an ex-German liner carried 5,625 tons,
labelled "Fuel Coal"
`[LITERATURE:https://archive.org/details/annualreportuni01boargoog pp.240-245]`. A 1930 ferry or
river towboat carried 28-150 tons `[LITERATURE:https://archive.org/details/marine-review_1930-04]`.
A full bunker was therefore 11-38 hours for a tramp by the documented methods, and 37-60 hours
for a liner. The collier's own bunkers were not found (see Unavailable).

## 3. Oil, 1920-2000

Rates divide by delivery method. A single-pump installation delivered 1,000 barrels an hour at
Port Esquivel in 1955, about 150 tons at 0.15 tons a barrel
`[LITERATURE:https://archive.org/details/sim_dock-and-harbour-authority_1955-08_36_418 p.107]`.
Panama delivered up to 5,500 barrels an hour, about 825 tons, depending on the oil's gravity and
the ship's facilities
`[LITERATURE:https://archive.org/details/panamacanalr25193132isth, September 1931]`.

By 1971 Lloyd's *Guide to Port Entry* gives a full ladder
`[LITERATURE:https://archive.org/details/guide-to-port-entry-1971-72]`: a small Indian port 40-80
tons an hour; Naples 400; Tenerife 500-600; Tarakan 500; Halifax 850 for bunker fuel, 533 for
marine gas oil and 100 for marine diesel; Kharg Island 1,000. Barges are slower: at Halifax a
1,000-ton barge delivered bunker fuel at 150 tons an hour and distillates at 130.

Capacities: a 1921 motor ship carried 185 tons of fuel oil, while the steamship it was compared
with carried 605 tons of coal and burned 22 tons a day
`[LITERATURE:https://archive.org/details/motorship_1921-03]`; motor liners of 1927-30 carried
643-5,430 tons `[LITERATURE:https://archive.org/details/marine-review_1927-04]`
`[LITERATURE:https://archive.org/details/marine-review_1930-04]`. A 1,000-ton bunker took 1-2.5
hours at a shore terminal, 6.7-7.7 hours from a barge, and 12.5-25 hours at a 40-80 ton an hour
port.

## 4. Diesel and small craft

The diesel ferries and fast craft carry `range`, but their tanks are small. The Mersey ferry burns
7,202 mL/km, so a 60 km leg takes 432 litres, 0.36 tons; a 250 km fast-craft leg at 10,626 mL/km
takes 2.66 m³, 2.2 tons `[CODE New/boats/mersey-ferry.dat, New/boats/hsc-our-lady.dat]`. At the
slowest documented oil rate, 40 tons an hour, those are 32 seconds and 3.4 minutes. Pumping is not
the constraint.

## 5. What the field should carry

The engine restores range, so the fuel taken at a range stop is the fuel burned on the leg. Over
pakset ranges of 50-400 km at 15-40 km/h a leg burns roughly 0.3-50 tons; at the documented rates
that is seconds to about 20 minutes of pumping. The dwell should be a **top-up plus a connection
allowance**, not the full-bunker time.

| Class | Pakset examples and range | Full bunker | Recommended seconds | Scope |
|---|---|---|---|---|
| Coal coaster and puffer | Clyde puffer 180 km | 4-10 h | 900 | top-up |
| Coal cargo steamer | Clyde cargo steamer 150 km | 11-38 h | 1,800 | top-up |
| Coal passenger steamer and liner | Clyde steamer 150; SECR Queen 260; channel 250-275 | 37-60 h | 2,700 | top-up |
| Oil-fired steamer | BTC Lord Warden 400 km | 6.7-7.7 h from a barge | 1,800 | top-up |
| Diesel ferry and loch steamer | Mersey ferry 60; Loch 80; Lochfyne 135 | 0.7-3.8 h at 40 t/h | 900 | minimum turn |
| Diesel and petrol fast craft | HSC 85-250; Incat 250-350; AP1-88 100 | not read | 600 | minimum turn |
| Sail and rowed craft | Humber keel 50; Thames barge 50; skiff 6 | none | 0 | no fuel |

The connection allowance is the part no source states: ten to forty minutes for mooring, opening
the bunker hatch or coupling the hose, trimming, ullaging and paperwork. It is an `ESTIMATE` at
rung 4; a port bunkering procedure with a timed sequence would replace it.

The pakset's fuel model gives large liners very low consumption, so the liner value is
deliberately generous against the modelled 2-15 ton top-up.

## 6. Era

Coal rates rise from 10-15 tons an hour by bag and 24 tons an hour by a winch gang to 120-150 tons
an hour at the Piraeus grabs in 1944, and to 1,500 tons an hour at Panama in 1931. Oil starts at
about 150 tons an hour at a single-pump installation in 1955 and reaches 400-1,000 tons an hour at
large terminals by 1971, with 130-150 tons an hour from a barge. The pakset's ships span both
bands, so both are needed.

## 7. Port turnaround versus bunkering

Every figure here is fuel only. The *Mechanical Handling* account of the *Samoa* — 1,750 tons of
bunkers and 7,484 tons of cargo in 28 hours — shows the two running together at a coal berth, but
the source gives no separate bunker time
`[LITERATURE:https://archive.org/details/mechanicalhandl01zimmgoog p.625]`. The engine charges
cargo and passenger loading separately, so `replenishment_seconds` must not carry the cargo turn.

## Rows added

25 rows: 11 coal, 6 oil, 1 `UNAVAILABLE`, 6 recommended values and 1 no-fuel row. By grade:
2 `MEASURED`, 1 `STATED`, 15 `DERIVED`, 6 `ESTIMATE`, 1 `UNAVAILABLE`. The six recommended
values are all `ESTIMATE` at rung 4 or 5; the rates and capacities behind them are measured or
stated.

## Unavailable, and the route

- **A collier's or puffer's own bunker capacity.** Sources checked: the US Shipping Board ship
  tables (tramps and liners only), the 1927 and 1930 *Marine Review* tables (ferries, cargo ships,
  liners), the *Mechanical Handling* treatise (rates, not bunkers), and the Internet Archive
  full-text index. Route: a collier's builder's specification, or a puffer's coal account; *The
  Light in the Glens* (1996) quotes a puffer bunker of about 12.6 tons and is the identified book,
  but it is lending-restricted.
- **The connection and paperwork time at a bunker berth.** No port procedure with a timed sequence
  was read. Route: a port bunkering procedure, or a deck log with "commenced" and "finished"
  bunkering times.
- **A measured top-up time for any ship.** Every source gives a rate, a capacity or a full-bunker
  time; none records a ship arriving part-full and topping up. Route: a ship's bunker receipt,
  which states tonnes and pumping hours.

## Access

`websearch` returned HTTP 402 (no credits). The Google Books API returned HTTP 429 with a zero
daily quota. Evidence came from the Internet Archive full-text search endpoint and direct download
of item text, plus item metadata. *The Light in the Glens* is lending-restricted; its search-inside
snippet was not treated as evidence.

## Theory-of-mind audit

Re-read as a reader who has not seen this session: every special term is defined at first use, each
figure names its source, its arithmetic and its scope, and each recommendation states whether it is
a full bunker, a top-up or a minimum turn. The one conflict between the pakset's fuel model and
the sources, the low consumption of large liners, is stated rather than smoothed over.
