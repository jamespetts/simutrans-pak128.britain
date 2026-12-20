---
status: draft
verified: New working tree, 2026-12-20 (coupling pass, coaching-stock reconciliation and conversion follow-up applied)
---
# Coupling categories

**Covers**: the sixteen coupling categories this pakset defines, the categories each vehicle
face provides and requires, which vehicles stand next to which as a result, the through-piped
and converted vehicles the categories made necessary, and the limits of what the categories
can express. Engine behaviour and the `.dat` keys are in
[engine mechanics and `.dat` parameters](engine-mechanics.md). The rule that places each
vehicle in a category is recorded row by row in
[vehicle-classification.csv](vehicle-classification.csv).

Terms used here are defined in [engine mechanics](engine-mechanics.md#terms): *coupling
face*, *meeting faces*, *provides*, *requires*, *requires any of*, *partner list* and
*engine-side neighbour*.

## The sixteen categories

A face that carries a category offers that equipment to the neighbouring face. The numbers
are pakset data; the English names are the `coupling_constraint_<n>_description` entries in
`New/text/en.tab`.

| No. | Key | Equipment a face offers | Objects whose front face carries it (of 2,487) |
|---:|---|---|---|
| 0 | `drawhook` | A drawhook with side buffers carrying a three-link, instanter or screw link | 1,662 |
| 1 | `knuckle` | A 10A-profile knuckle coupler: drophead buckeye, Alliance or Swinghead | 165 |
| 2 | `bsi` | BSI Compact centre-buffer coupler | 41 |
| 3 | `tightlock` | Tightlock coupler of the electric multiple-unit type | 21 |
| 4 | `dellner` | Dellner latch-type coupler | 49 |
| 5 | `scharfenberg` | Scharfenberg latch-type coupler | 10 |
| 6 | `tube_auto` | Automatic couplers of London Underground and the early electric railways: Ward, Wedgelock, Van Dorn, Cowhead, link and pin | 88 |
| 7 | `semi` | Semi-permanent coupler inside a fixed formation: bar couplers and Mk4 Tightlock at 997 mm | 373 |
| 8 | `off_gauge` | Narrow-gauge, tram and maglev couplers of every kind | 190 |
| 9 | `vacuum` | Automatic vacuum brake train pipe | 1,148 |
| 10 | `simple_vacuum` | Simple (non-automatic) vacuum brake train pipe of the Smith pattern | 48 |
| 11 | `air` | Automatic air brake train pipe (Westinghouse one-pipe and British Railways two-pipe) | 951 |
| 12 | `ep` | Electro-pneumatic brake control wires | 438 |
| 13 | `chain` | Clarke & Webb chain brake | 34 |
| 14 | `steam_heat` | Steam-heating pipe | 444 |
| 15 | `electric_supply` | Electric train supply for heating | 126 |

A vehicle with two couplers on one face (a District electric locomotive with a Ward coupler
and a screw coupler) provides both categories on that face. A vehicle with two brake systems
provides both.

## How a face is declared

Every rail vehicle declares both faces. The declaration depends on the vehicle's role, and
the brake requirement sits on the face that meets the *engine-side neighbour*.

| Role | Vehicles in this role | Provides on both faces | Requires on the engine-side face | Requires on the other face |
|---|---|---|---|---|
| Fitted | A vehicle whose continuous brake works the train: carriages, fitted wagons, multiple-unit trailers, driving vans | every brake system the vehicle carries, the auxiliaries it carries, and its coupler | its coupler; and its brake system, or any one of them when it carries two that work the brake | its coupler |
| Through-piped | A vehicle with the brake pipe and hoses at both ends and no continuous brake: the guard's hand brake on a brake van, a stabling hand brake on a wagon | the pipe of each system it carries, and its coupler | its coupler | its coupler |
| Unfitted | A vehicle with a hand brake and no brake pipe | its coupler | its coupler | its coupler |
| Powered | A locomotive, railcar, powered multiple-unit car, tram or maglev car | every brake system it can work, the auxiliaries it supplies, and its coupler | its coupler | its coupler |
| Tender | A tender | the systems its engine can work, and its coupler | its coupler | its coupler |

The `chain` category on a locomotive or tender records that the engine can work a
chain-braked train by the cord from the footplate; the chain itself runs along the carriages
and is wound by the guard from the brake coach.

The engine-side face is the front face (`constraint[prev]` side), unless the front face is
closed by `none`, in which case the rear face is the train side. A vehicle whose two faces
carry different couplers (a driving van, a driving trailer, a unit car with a cab) requires
its brake system on both faces.

A face that provides a knuckle *and* a drawhook (a drophead buckeye or a Swinghead) requires
*any of* `knuckle` or `drawhook`, because the head is dropped and the buffers drawn out to
couple to screw-fitted stock. A face that provides only a knuckle (an Alliance coupler, a
fixed 10A head) requires a knuckle.

A vehicle whose brake blocks are worked by either of two systems (a dual-fitted wagon)
requires any of those systems. An electro-pneumatic vehicle requires its air pipe and offers
its control wires. The wires are not required of the neighbour: a neighbour without them is
still braked by the automatic air brake, and the pakset's own partner lists couple
electro-pneumatic District stock to stock without them.

A face with a partner list is decided by that list. Unit formations, multiple-working lists
and tender pairings keep theirs; the categories on those faces show the equipment and are
offered to a neighbour without a list. The categories never refuse a pairing that a list
permits.

## Pairing

### Couplers

| | drawhook | drophead knuckle | fixed knuckle | BSI, Tightlock, Dellner, Scharfenberg, Underground, semi-permanent, off-gauge |
|---|---|---|---|---|
| **drawhook** | couples | couples with the head dropped | refused | refused |
| **drophead knuckle** | couples with the head dropped | couples | couples | refused |
| **fixed knuckle** | refused | couples | couples | refused |
| **BSI, Tightlock, Dellner, Scharfenberg, Underground, semi-permanent, off-gauge** | refused | refused | refused | couples with its own category only |

### Brakes

| Fitted vehicle's system | Neighbour on the engine side provides | Result |
|---|---|---|
| Automatic vacuum | automatic vacuum (from a locomotive, a fitted vehicle or a through-piped vehicle) | couples |
| Simple vacuum | simple vacuum | couples |
| Automatic air | automatic air | couples |
| Electro-pneumatic over air | automatic air and the control wires | couples |
| Chain | chain | couples |
| Two working systems | either system | couples |
| any | a through-piped vehicle of another system, an unfitted vehicle | refused |

An unfitted vehicle and a through-piped vehicle obtain no brake condition from their own
faces, so either may stand anywhere; the condition is the fitted vehicle's.

## What the rule produces in a train

The rule is the historical one, stated directionally: the fitted vehicles stand together
next to the engine, and the pipe ends at the last fitted or through-piped vehicle
([research-marshalling-and-guards](research-marshalling-and-guards.md)).

| Formation from the engine | Result |
|---|---|
| engine, fitted, fitted, through-piped, unfitted, brake van | accepted |
| engine, fitted, unfitted (the pipe ends at a fitted vehicle) | accepted |
| engine, through-piped, fitted | accepted |
| engine, unfitted, fitted | refused |
| engine, unfitted, through-piped, fitted | accepted by the pairing test, although the pipe is dead at the unfitted vehicle |
| engine without the system, fitted | refused |
| engine, fitted, fitted on another system | refused |
| engine, fitted turned round in the consist, unfitted | refused: the turned vehicle's engine-side face meets the unfitted vehicle |

## What the categories do not express

- **The check is between two adjacent faces.** The engine does not test a whole consist, so
  it cannot establish that the pipe runs from the engine to every fitted vehicle. A
  through-piped vehicle standing behind an unfitted vehicle still passes the pipe on to
  whatever follows it, and a fitted vehicle behind that pair is accepted although its brake
  would not work.
- **The engine-side face follows the vehicle's orientation.** A bidirectional vehicle turned
  round presents its other face to each neighbour. In a consist assembled from new vehicles
  with the engine at the head, the front face is the engine-side face. After a locomotive
  has run round its train, the vehicles keep the orientation they had, so the requirement is
  then tested against the neighbour on the tail side. The depot's automatic assembly tries
  the other orientation of a bidirectional vehicle when the current one fails.
- **One set of alternatives per face.** The engine holds one "any of" set per face, so a
  face that needs any of several couplers and any of several brakes cannot express both. No
  vehicle in the pakset needs both now; a dual-braked vehicle with a drophead knuckle
  coupler would.
- **Each category is coarser than the stock.** Three-link, instanter and screw-link
  vehicles share `drawhook`; Ward, Wedgelock and link-and-pin couplers share `tube_auto`;
  Dellner types 10 and 12 share `dellner`; every narrow-gauge, tram and maglev coupler shares
  `off_gauge`; unit interiors share `semi`. The partner lists that these merges leave
  unresolved are kept, so the category alone does not decide those faces.
- **Auxiliary categories carry no requirement.** A steam-heated or electrically supplied
  vehicle is not refused a neighbour that lacks the service; the research found no rule that
  prohibited the coupling, only marshalling practice and a cold vehicle. A vehicle with no
  auxiliary category is either unheated or not established; the category does not
  distinguish the two.
- **The brake categories are static.** A vehicle's systems are those it carried at any time
  in its life in the pakset's date range, unless the change is modelled by a converted
  vehicle.

## Vehicles the categories made necessary

Ninety-three converted vehicles and three through-piped vehicles were added on 2026-12-20.
Each is a copy of its base object with the same images, linked to its base by the `upgrade`
key where the conversion applies. The base object carries `upgrade[N]` naming the conversion
and `auto_upgrade_index=N` selecting that entry for the automatic overhaul upgrade.

A conversion of a class that was still in production on the conversion date represents the
later form as built as well as the conversion of existing stock. It has no
`available_only_as_upgrade=1` field, carries the base object's `retire_year` and
`retire_month`, and is purchasable new from its `intro_year` and `intro_month` to that retire
date. A conversion of stock already out of production, and every post-grouping dual-brake
conversion, carries `available_only_as_upgrade=1` and no retire date, so it is obtainable only
by upgrading the base object. Of the 93 conversions, 45 are purchasable new and 48 are
upgrade-only.

| New vehicle | Base | Change | Available from |
|---|---|---|---|
| `LNWR-6wheel-radial-*-vacuum` (7 objects) | London & North Western 6-wheel radial carriages, 1873 | Clarke & Webb chain brake becomes automatic vacuum | 1889-08 |
| `LNWR-8wheel-radial-*-vacuum` (8 objects) | London & North Western 8-wheel radial carriages, 1883 | simple vacuum becomes automatic vacuum | 1889-08 |
| `LNWR-6Wheel-*-vacuum` (6 objects) | London & North Western 6-wheel carriages, 1887 | simple vacuum becomes automatic vacuum | 1889-08 |
| `GNR-6Wheel-*-vacuum` (9 objects) | Great Northern 6-wheel carriages, 1876 and 1881 | simple vacuum becomes automatic vacuum | 1887-07 |
| Great Northern locomotive and tender conversions (4 objects) | `gnr-658-class`, `gnr-g1`, `gnr-h2-class` and `GNR-Stirling8Foot-Tender` | simple vacuum becomes automatic vacuum | 1887-07 |
| London & North Western locomotive and tender conversions (11 objects) | Chain-braked or simple-vacuum locomotives and tenders of the London & North Western | chain brake or simple vacuum becomes automatic vacuum | 1889-08 |
| Metropolitan locomotive and carriage conversions (7 objects) | `Metropolitan-C-Class`, `Metropolitan-Class-E` and the five `met-jubilee-*` carriages | simple vacuum becomes automatic vacuum | 1898-12 |
| Great Eastern dual-brake conversions (5 objects) | Air-braked Great Eastern locomotives and `GER-Claud-Hamilton-Tender` | Westinghouse air becomes Westinghouse air and automatic vacuum | 1928-01 |
| London, Brighton & South Coast dual-brake conversions (36 objects) | Air-braked LBSCR locomotives and their tenders, including `LBSCR-B4x` and `LBSCR-C2x` | Westinghouse air becomes Westinghouse air and automatic vacuum | 1929-11 |
| `BrakeGWR-piped` | `BrakeGWR` | the hand-brake van gains the through vacuum pipe | 1920-08, as the base |
| `BrakeLNER-piped` | `BrakeLNER` | the hand-brake van gains the through vacuum pipe | 1926-02, as the base |
| `BrakeBR-piped` | `BrakeBR` | the hand-brake van gains the through vacuum and air pipes | 1950-04, as the base |

The base objects of the sequential Great Northern, London & North Western and Metropolitan
rules declare the first continuous brake system in the company rule whose dates overlap the
object's dates. Where the later automatic-vacuum stage overlaps those dates, that stage
appears as a separate converted vehicle, so a base object declares one system at a time;
`air vacuum` is reserved for an object fitted with both systems. The Great Eastern and LBSCR
base objects remain air-braked, and their air-and-vacuum conversion is a separate object.

A through-piped brake van keeps the hand brake of its base. The guard works that brake on
the train, so the vehicle keeps the base object's `brake_force`, 7 kN on each of the three
base vans, and its guard declaration `staff[2]=1`.

The 45 purchasable-new conversions carry the base object's retire date: the 9 Great Northern
six-wheel carriages, the 6 London & North Western six-wheel carriages, the 8 London & North
Western eight-wheel radial carriages, the 4 Great Northern locomotive and tender conversions,
the 11 London & North Western locomotive and tender conversions, and the 7 Metropolitan
locomotive and carriage conversions. The 48 upgrade-only conversions are the 7 London & North
Western six-wheel radial carriages, whose class production ended in 1887-07 before the August
1889 conversion, and the 41 Great Eastern and LBSCR dual-brake conversions, which represent
the conversion of inherited stock after the grouping.

## Open questions

- Whether to add through-piped wagons (ordinary goods wagons with the pipe at both ends, no
  train brake and `brake_force` 0) as part of a wider variety of freight wagons. The pakset has
  no such vehicle in this release. `[USER-DIRECTION:2026-12-20]`

- Whether the pipe condition should become a whole-consist test in the engine, so that a
  fitted vehicle behind a broken pipe is refused.
- Whether the depot should offer a control that turns a single vehicle round, so that a
  player can place the engine-side face of a given vehicle towards the engine.
- Which partner lists remain only because a category is coarser than the stock, and which
  could be replaced by a finer category if the category count were raised above sixteen.
- Whether the London & North Western and Metropolitan sequential rules should model the
  intermediate simple-vacuum conversion for objects whose dates overlap that window; the
  1873 radial carriages convert from the chain brake directly to automatic vacuum, and
  objects whose dates end before the automatic-vacuum window (for example
  `Metropolitan-B-Class` and `LNWR-Precedent`) remain on their earlier system.
- Whether the engine should replace a locomotive's tender during an automatic overhaul
  upgrade. `vehicle_t::overhaul()` applies `auto_upgrade_index` to the vehicle descriptor
  alone, while `depot_t::upgrade_vehicle()` replaces the tender for a manual upgrade. The
  pakset marks both the locomotive and each tender with their own `upgrade` and
  `auto_upgrade_index` entries.
- Whether the Great Northern, London & North Western and Metropolitan simple-vacuum
  carriages should gain a brake-ended variety, so that a set of those carriages can end
  with a vehicle that may stand last.
- Whether the `pullman-open-platform-parlour-unfitted` object should exist: it has
  `brake_force=0` and no continuous brake, while the 1875 `Engineering` article states that
  the Midland double-bogie carriages were all fitted with the Westinghouse automatic air
  brake; see [research-brakes-coaching-stock](research-brakes-coaching-stock.md).
