---
status: draft
verified: New ex-15 working tree, 2026-12-22 (staff hourly basis; coupling pass applied 2026-12-20)
---
# Vehicle crew complements

**Covers**: the `driver[n]`, `staff[n]`, `staff_hundredths[n]` and `multiple_working_type`
declarations in the vehicle `.dat` files under `New/`, the rules used to assign them, and what
the engine does with them. Wages themselves are in [../staff-wages](../staff-wages.md); the
charging path is described in [../vehicle-cost-model](../vehicle-cost-model.md).

Read with [../vehicle-cost-model](../vehicle-cost-model.md) (how `fixed_cost` and `runningcost`
are charged), [../staff-wages](../staff-wages.md) (the rates),
[multiple-working](multiple-working.md) (coupling and consists), [bus-conductors](bus-conductors.md)
(the road conductor dates) and [driver-only-operation](driver-only-operation.md) (which multiple
units carry a guard).

## Role map

The staff types are defined by `config/staff.tab` and are read by the engine as indices 0-254.
Operational crew grades are charged as an hourly wage multiplied by the 6.4 game hours of a month
on the revenue timescale, so a declared crew post funds the shift cover for the active month; the
rule and arithmetic are in [work-hours](work-hours.md).

| Type | Grade in `staff.tab` | Declared as | Charged on |
|---:|---|---|---|
| 0 | Train/engine driver | `driver[0]=1` | locomotive, railcar, multiple-unit driving car, tram engine (not trams, see 5) |
| 1 | Fireman | `staff[1]=1` | steam locomotive only |
| 2 | Guard | `consist_staff[2]=1` on a continuously braked vehicle; `staff[2]=1` on a vehicle without a continuous brake | brake carriage, brake van, one car of a guarded multiple unit |
| 3 | Carriage attendant | `staff[3]=n` | dining, kitchen, buffet and Pullman vehicles |
| 4 | General labourer | not used | station and goods handling is a building cost |
| 5 | Tram/bus driver | `driver[5]=1` | bus, tram, trolleybus, heavy lorry, horse omnibus, towpath tractor |
| 6 | Tram/bus conductor | `staff[6]=1` | bus or tram before one-person operation; DLR train captain |
| 7 | Ship's officer | `staff[7]=n` | every manned boat, ship and hovercraft |
| 8 | Ship's rating | `staff[8]=n` | boats and ships with deck or engine ratings |
| 9 | Ship's catering | `staff[9]=n` | boats and ships with cooks or stewards |
| 10 | Aircraft flight deck | `staff[10]=n` | every aircraft |
| 11 | Cabin crew | `staff[11]=n` | passenger aircraft above the 19-seat threshold, with documented exceptions |
| 14 | Station and office staff | `staff[14]=3` | Travelling Post Office (TPO) sorting vehicles (Post Office sorters and sorting clerks) |
| 20 | Van driver | `driver[20]=1` | light goods vehicle of 3.0 t unladen or less; minibus of 9-16 seats from 1971 |

`[USER-DIRECTION:2026-11-23]` confirmed these placements: one driver and one fireman on each
steam locomotive except steam tram locomotives, which have no fireman; the guard travels in the
rear guard's carriage and not in the locomotive; on a multiple unit the guard is in the car whose
code contains "B" (for example DMBS) and, where no car is so marked, in the rear cab. Sea and air
complements are individual to each type, except that the standard inland craft use the group rules
in [ships](crew-complements/ships.md).

## Engine mechanics

Verified against the ex-15 engine source. `[CODE simutrans-extended ex-15]`

- `driver[n]` and `staff[n]` declare whole persons; `staff_hundredths[n]` declares hundredths of a
  person. `staff[n]` and `staff_hundredths[n]` write the same map, so declaring both for one index
  is a mistake. `consist_staff[n]` declares whole persons whom the consist needs once; it writes a
  separate map, so a vehicle that declares the same type in both maps is charged for both.
- `convoi_t::get_staff_count` (`simconvoi.cc`) runs per staff type and per convoy. It sums
  `staff_hundredths` over every vehicle and rounds that total up **once**; it counts `drivers` as
  one driver per distinct non-zero `multiple_working_type` among the vehicles that declare them, at
  the largest number a vehicle of that type declares, while a vehicle whose `multiple_working_type`
  is zero pays its own; it takes `consist_staff` as the largest number any one vehicle of the
  convoy declares.
- The salary is `staff.tab` rate for the game month × the count × the fraction of the month,
  passed through `calc_adjusted_monthly_figure`. No salary is charged while the convoy is laid
  over, in a depot, under maintenance or under overhaul.
- `multiple_working_type` is read by no other engine code: it does not affect coupling, physics or
  the save format. It is in the descriptor checksum; the staff maps are not.

## What is declared

`[CODE New ex-15 working tree, 2026-11-23]` Every powered rail, air and water vehicle carries a
crew declaration; unpowered tenders, wagons, mail coaches, trailers, holds and horses carry none.
Objects by role:

| Role | Objects | Where |
|---|---:|---|
| `driver[0]` | 840 | 381 steam locomotives, 77 diesel and electric locomotives, 382 multiple-unit driving cars and unpowered driving trailers |
| `staff[1]` | 381 | steam locomotives |
| `consist_staff[2]` | 428 | continuously braked brake carriages, brake vans, multiple-unit guard cars and driving vans |
| `staff[2]` | 68 | vehicles without a continuous brake: hand-brake carriages and brake vans of the horse and hand-brake era, narrow-gauge hand-brake vans, the Tyne and Wear Metro rear car and the three through-piped brake vans |
| `staff[3]` | 84 | catering, dining, kitchen, buffet and Pullman cars (live folders) |
| `staff[14]` | 27 | Travelling Post Office (TPO) sorting vehicles (`New/trains/`, `staff[14]=3`) |
| `driver[5]` | 622 | buses, trams, heavy lorries, horse omnibuses and the towpath tractor; 71 road vehicles moved to `driver[20]` on 2026-12-03 |
| `driver[20]` | 71 | 69 light goods vehicles of 3.0 t unladen or less in 20 files, and the 2 minibuses (Ford Transit Mk1 minibus, Optare Alero) |
| `staff[6]` | 281 | 238 bus conductors, 34 tram conductors, 6 pre-1900 tramcars, 3 DLR train captains |
| `staff[7]` | 204 | sea-crewed boats, ships and hovercraft |
| `staff[8]` | 148 | vessels with deck or engine ratings |
| `staff[9]` | 80 | vessels with cooks or stewards |
| `staff[10]` | 230 | every aircraft object, including high-density, mail and freight variants |
| `staff[11]` | 139 | passenger aircraft above the 19-seat threshold and the three documented exceptions |

The sea totals are 653 officers, 1,618 ratings and 728 catering staff if every object is bought
once. The air totals are 596 flight-deck persons and 449 cabin crew. `[CODE New ex-15 working tree,
2026-11-23; arithmetic]`

## Rules applied

### Rail locomotives

- Steam: `driver[0]=1` and `staff[1]=1` on every steam locomotive and steam tram locomotive; the
  steam tram locomotive omits the fireman. `[USER-DIRECTION:2026-11-23]` The game has no fatigue
  model, so two-man firing is not modelled and no class gets a second fireman.
- Diesel and electric: `driver[0]=1`.
- Tenders carry nothing. The driver is charged once because the leading vehicle is the locomotive.

### Rail multiple units

- `driver[0]=1` on each driving car (a car with a closed end, that is a cab). Not on intermediate
  motor cars, which have no controls, and not on ordinary trailers; an unpowered driving trailer
  has a cab and therefore carries a driver.
- `multiple_working_type` on each driving car carries the unit's real coupling code; the code table
  and the class lists are in [multiple-working-codes](multiple-working-codes.md). A two-unit
  formation of units that share a code pays one driver. Trailer cars declare neither a driver nor a
  type: they contribute no drivers, and a type would be meaningless on a vehicle that does not work
  in multiple.
- The guard is declared `consist_staff[2]=1` on one car per unit, every multiple unit being
  continuously braked: the B-coded car where the class has one, otherwise a rear driving car.
- No guard on classes introduced for driver-only operation. The rule and its class lists are in
  [driver-only-operation](driver-only-operation.md).

### Passenger coaches, brake vehicles and vans

- A vehicle with guard accommodation and a continuous brake declares `consist_staff[2]=1`, one
  whole person for the train. A vehicle with guard accommodation and no continuous brake declares
  `staff[2]=1`, one whole person for that vehicle. `[USER-DIRECTION:2026-12-20]` A train pays the
  largest number any one of its continuously braked guard vehicles declares, so a train with two
  brake carriages pays one guard and a train with two hand-brake vans pays two.
- The rule follows the working of the trains: a fully fitted train needs one guard, and a partly
  fitted or unfitted train needs a guard in every brake van the working provides
  ([coupling/research-marshalling-and-guards](../coupling/research-marshalling-and-guards.md)).
- No guard is declared with `staff_hundredths`; the pakset has no such declaration.
- The converted and through-piped vehicles of the 2026-12-20 pass carry the guard declaration of
  their base object as a `consist_staff[2]` or `staff[2]` key according to their own brake system.
  Which vehicle carries a continuous brake is in [coupling/vehicle-classification](../coupling/vehicle-classification.csv).
- Ordinary coaches, mail coaches and wagons: nothing.
- Articulated sets: only the body with the brake compartment carries the guard. The middle and
  trailing bodies of the LNER Coronation brake-third twins and triples carry none, even though the
  set as a whole is a brake third. A unit formed with an alternative plain rear car carries the
  guard on its designated guard car instead.

### Catering and mail

- Dining, restaurant and kitchen cars: `staff[3]=3`. The anchor is the measured 1896 LNWR 56 ft
  dining car, staffed by one cook, one attendant and one page for £195 a year, £65 each
  ([../staff-wages/evidence-1914-1946](../staff-wages/evidence-1914-1946.md) section 6).
- Buffet and miniature buffet cars: `staff[3]=1`; a restaurant buffet with a kitchen: 2.
- Pullman parlour cars: `staff[3]=1` each.
- TPO: `staff[14]=3`, matching Post Office sorting clerks and sorters ([admin-and-air-evidence](admin-and-air-evidence.md) section 5).

### Buses

`driver[5]=1` on every bus. The conductor rule is in [bus-conductors](bus-conductors.md): no
conductor on vehicles of 12 seats or fewer; a conductor before 1931 above that; from the 1931
regulations a conductor above 26 seats until 1968; none from 1968; the Routemaster family keeps its
conductor for its whole life.

### Lorries, vans and carts

`driver[5]=1` on every powered goods vehicle over 3.0 t unladen, and on every non-trailer drawn
vehicle. `driver[20]=1` on every motor goods vehicle of 3.0 t unladen or less and on the two small
minibuses; the current 69 light goods objects are petrol or diesel. The rule, the 71 objects and
the exclusions are in [van-driver](van-driver.md) section 3. Trailers, semi-trailers and dollies
carry nothing, so a lorry and trailer pays one driver.

The 3.0 t line is the NES boundary between "heavy goods drivers (over 3 tons)" and "other goods
drivers", not a modern licence category. Steam vans, horse carts, the Scammell mechanical horse
and the pre-1971 16-seat omnibuses stay on grade 5.

### Trams

`driver[5]=1` on each powered tram car, with `multiple_working_type=16` on those cars that can
couple to another powered car, so that a multi-car tram pays one driver. One conductor,
`staff[6]=1`, on sets built before one-person working. Modern trams are driver only; Sheffield
Supertram keeps a conductor; the Blackpool Centenary and Millennium cars are driver only from 1984.
Trams are handled apart from rail because their driver is grade 5 and their conductor grade 6.

Every electric tramcar before 1992 is closed at both ends in its own constraints and therefore ran
singly: 34 of the 60 electric tram cars in `New/trams/`, covering the London County Council,
Glasgow, Sheffield, Leeds and Blackpool fleets up to the 1984 Centenary cars. Each carries
`Constraint[Prev][0]=none` and `Constraint[Next][0]=none` as single entries, which makeobj turns
into `unconnectable`, so they take no multiple-working type. The one pre-1992 exception is the
Blackpool Progress Twin power car of 1958, which couples to its own trailer; it is the only
powered car in its set, so it takes no type either. The articulated light-rail cars from 1992
onward — Metrolink T86, Sheffield Supertram, Midland Metro T69, then Croydon, Edinburgh, NET,
Blackpool's Flexity and the Vossloh tram-train — are the only cars that carry
`multiple_working_type=16`. `[USER-DIRECTION:2026-11-23]`
`[CODE New ex-15 working tree, 2026-11-23]`

The pre-1900 tramcars are the one case where a vehicle that does not work in multiple carries a
driver. A tramcar of that generation is drawn either by horses or by a steam tram engine, and
neither the horse nor the engine declares a crew, so the driver and the conductor are both
declared on the car: `driver[5]=1` and `staff[6]=1`, and no multiple-working type, because a
tramcar never works in multiple. That is also why the type is not needed there: in Britain a steam
tram locomotive was permitted to draw only one trailer, so a set is one engine and one car and
there is never a second driver to suppress. `[USER-DIRECTION:2026-11-23]`

### DLR

`staff[6]=1` on one car per unit and no driver: the train captain is the only crew member and is
priced at the conductor rate. `[USER-DIRECTION:2026-11-23]`

### Ships, boats and hovercraft

Staff are declared per vessel in three grades: officer (`staff[7]`), rating (`staff[8]`) and
catering (`staff[9]`). Every manned vessel has at least one officer, because the master or skipper
is an officer. Holds, horses and other unpowered attachments carry nothing; the towpath tractor
carries `driver[5]=1`.

Cargo variants of one hull repeat the same crew: the player buys one complete vessel in the chosen
fit, so a variant without the declaration would be crewless. The 43 objects in `boats/boats192`
and `boats/boats224` are additional vessels, not duplicates.

Dumb barges carry one bargee each. A tug with six barges therefore pays six bargees, although the
tow was worked by one man on the lead barge. This is the largest approximation in the water fleet.
The complements, the group rules and the discharge of the officer, rating and catering split are in
[ships](crew-complements/ships.md) and its register.

### Aircraft

Flight deck is `staff[10]`; cabin crew is `staff[11]`. Cabin crew are calculated per object from
that object's own seat total: one per 50 seats or fraction, none at 19 seats or fewer, and the
three documented exceptions (Concorde 6, Boeing 307 2, Boeing 247 1). High-density variants
therefore often carry more cabin crew than the base airframe. Mail and freight variants carry the
flight deck and no cabin crew. The rules, the object table and the sources are in
[aircraft](crew-complements/aircraft.md).

## Multiple working

Two units couple when each cab end lists the other in its `Constraint` list. Most of the pakset
already does this. Twenty units had both ends closed with a single `Constraint[...][0]=none`, which
the engine reads as "unconnectable"; those ends now name the unit's own opposite cab and keep
`none` as the second entry, so two units of the class can couple and the end still terminates a
train. `multiple_working_type` holds the real coupling code, one integer per control system; the
code table and the class lists are in
[multiple-working-codes](multiple-working-codes.md). The mechanism, the engine defects and the
remaining gaps are in [multiple-working](multiple-working.md).

## Not yet declared

- **Buildings cannot declare staff at all.** `staff.tab` is charged only through
  `convoi_t::get_salaries`, so station, depot, signalbox and goods staff cannot be charged. This is
  an open question, not a defect to fix in the pakset. `[CODE simutrans-extended ex-15]`
- **Declarations are static for the life of a vehicle.** A bus built in 1955 and withdrawn in 1975
  declares one complement for both ends of that life, because `.dat` crew cannot vary with the game
  date. This is the largest approximation in the scheme. The Ford Transit Mk1 minibus is a second
  case: it is a 16-seat minibus throughout its 1971-1988 life, but the minibus driver grade is
  documented only from 1984, so the grade is applied to the whole life as the better
  approximation. [van-driver](van-driver.md) section 7 records the gap.

## Open questions

- Should the guard be charged on the locomotive as well, so that every train pays a guard whether
  or not it has a brake vehicle?
- Are there classes documented as two-man fired that should get `staff[1]=2`?
- Should the maglev cars carry a crew? They are declared driverless on the assumption that the
  pakset's maglevs are automated.
- **Barge convoys.** A tug with six dumb barges pays six bargees because the engine charges each
  vehicle. The tow was worked by one man on the lead barge. Should the barges carry 0 and the tug
  the whole complement, or is the per-barge charge the better approximation across all uses?
- **Sea officer ratio.** No measured officer rate exists before 1937; the series uses 1.90 times the
  rating. The McConville 1947-1980 tables would replace the assumption if they can be read.
- **Sea catering ratio.** One measured shipboard rate (1928) supports the 0.92 differential; the
  fall to 0.60 by 1999 is an assumption bounded by shore-catering proxies.
- **Pursers.** They are counted as catering, not officers, so that the officer grade means deck and
  engineer certificates. Should they be officers?
- **Cabin-crew ratio.** The 0.27 ratio is the median measured cabin/pilot ratio, but the ASHE
  air-travel-assistant code includes ground staff and is unstable in 2024-2025.
- **A separate master rate.** The single officer grade averages a master and a junior mate, a 2:1
  range in every period examined. Should there be a master grade above the officer grade?
- **Guard open cases from the 2026-11-23 audit.** The MR miniature restaurant "brake" body; the
  1890 tube stock, which has no brake vehicle at all; the guard placement in the London
  Underground UNDM cars; `BR-139` (a 2009 railcar); `br-370`, which has two brake cars in one unit;
  and five alternative or standalone cars left unguarded (`LNER-1937-Tyneside-EMU-rear-composite`,
  `NER-Tyneside-unit(driving trailer)`, `NER-Tyneside-mpv`, `LNER-1937-Tyneside-EMU-MPV`,
  `LOR-EMU(front)`). The 22 Class 43 power cars also keep a guard at both ends, because British
  Rail classified the production power car as a Driving Motor Brake; a later-formation refinement
  would remove one guard per train.
