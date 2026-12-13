---
status: draft
verified: New ex-15 @ 230a19e76 plus working tree, 2026-12-13 (replenishment facilities and applied
  dwell values); the nine area reports and the evidence registers read 2026-11-29; the applied
  policy read 2026-11-30
---
# Maintenance and wear: research synthesis

**Covers**: the evidence on routine maintenance intervals, overhaul intervals, availability,
wear, overhaul duration and replenishment time for the pak128.Britain-Ex vehicle fleet, and the
mean annual distance that converts a year interval into the engine's kilometre trigger. The evidence registers are
`wear-rows-<area>.csv`; the area reports are `wear-report-<area>.md`; the consolidated workbook
is `New/cost-balancing-wear.xlsx`. The shared schema and rules are in
[wear-research-brief](wear-research-brief.md).

**Status**: research record, 2026-11-29. The `.dat` policy derived from it is recorded in
[dat-pass-2026-11-30](dat-pass-2026-11-30.md) and
[range-replenishment-pass-2026-11-30](range-replenishment-pass-2026-11-30.md). The proposed values
in this document and in the workbook's `Proposals` sheet remain the evidence record; where the
applied values differ, the pass documents state the difference.

## Terms

**Routine maintenance** is the ordinary depot work a vehicle needs between overhauls. The engine
sets it by `maintenance_interval_km`, or by the global `maintenance_interval_months` when that
field is zero. **Overhaul** is the less frequent major works event set by
`max_distance_between_overhauls`. **Availability** is the percentage of a fleet fit for traffic on
a typical day, not reliability per mile and not daily utilisation. **Wear** is the rise in the
charged running cost as distance accumulates between overhauls; its ceiling is `max_running_cost`.
**Works time** is time inside the workshop; **out-of-service time** also includes travel, queueing
and waiting for a spare. **Mean annual distance** is the distance one vehicle covers in a year,
used as `interval_km = interval_years × mean_annual_km`. **C1-C6** are the British Railways coded
repair grades, C1 the fullest. **HAA** is the air-braked coal hopper; **GR** is General Repair;
**VIBT** is Vehicle Inspection and Brake Test. **MU** is multiple unit; **DMU** and **EMU** are
diesel and electric multiple unit. **LCC** is the London County Council; **EWS** is English Welsh
& Scottish Railway.

## Method and its limit

Nine research agents worked in parallel, one per area: availability, wear, routine maintenance,
overhaul duration, rail locomotives, rail multiple units and carriages and wagons, road and tram,
ships and aircraft, and mean annual distance and the trigger. Each read the existing knowledge
base before searching, so that a closed question was not paid for twice, and each wrote an
evidence register in the shared CSV schema and a report. The registers hold 371 rows before
deduplication (369 in the consolidated register) and the workbook's `Coverage` sheet counts 256
distinct source title and reference pairs.

**The web search was unavailable for most of the pass.** The built-in search returned no results
and the Exa API reported no credits. The agents therefore used direct fetches, the Wikipedia and
Internet Archive APIs, and documents already cited in the knowledge base. This is an access
failure, not a finding that the sources do not exist. The figures read at source are marked
`MEASURED` or `STATED`; figures that rest on a secondary compilation say so. The `Gaps` sheet
records the routes to re-run when search credits return.

Every field that remains without a measurement is now an `ESTIMATE` with a range, a point, a rung
and a stated direction. The only two `UNAVAILABLE` rows are the collier and puffer bunker capacity
(a supporting capacity, not the `replenishment_seconds` field, which has a 900-second
recommendation) and the three-year wagon rule (a negative finding, not a field).

## The short and long timescales

The engine runs two timescales, and the research treats them separately.

**The short timescale is the game month and the operating account.** A game month passes in 6.4
real hours and represents a calendar month of the simulated world. Every monthly charge — vehicle
`fixed_cost`, staff wages, building and way maintenance — is the world's monthly figure, and at
the pakset's `bits_per_month = 22` and `meters_per_tile = 125` the engine doubles it through
`calc_adjusted_monthly_figure`. The 16-hour active day applies to labour only: a duty expressed
per day is per 16 hours, and a post staffed for the whole active day is 112 hours a week. It does
not apply to measured maintenance costs, which already include the wages of the people who did
the work. [time-model](../time-model.md) states both rules.

The research did not apply the 6.4-hour compression or the 16-hour day to any interval or
duration. A measured 45-day works visit is 1.5 game months; a 12-month examination is 12 game
months; a 2.75-year overhaul is 2.75 years at the class annual distance. The 6.4-hour figure
changes how long the player waits for a 1.5-month overhaul, not how long the vehicle is out of
service in the world. Treating the 6.4-hour month as the world's month would compress every
measured interval by about 76, which is the error the time model exists to prevent.

The wear ramp is a per-kilometre charge. It does not reach the monthly `fixed_cost`:
`vehicle_t::get_running_cost` applies the wear ramp to the running cost, while `get_fixed_cost`
applies only the separate obsolescence ramp. The statement in
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md) that the wear ramp
"reaches the monthly charge too" is a doc error and is listed under the corrections below.

**The long timescale is the overhaul cycle.** `max_distance_between_overhauls` is a distance; a
year interval becomes kilometres at the mean annual distance. The wear ramp and the availability
decay run from the last overhaul to the next and reset at the overhaul. The annual overhaul
provision is the event cost divided by the interval. For locomotives and wagons the workbook holds
the measured annual total and only the product of the provision and the interval is constrained,
so a change to the interval moves the event cost, not the annual total. For carriages and trams
the interval and the provision are separate band values, so a change moves both.

**The bridge is the mean annual distance.** It converts the long timescale in years into the
engine's distance trigger and sets the reference duty for the fixed/per-kilometre split. That is
why the annual distance is the most consequential evidence in the pass: an error there moves every
year-based interval and the split together.

**The two events must not double-count.** The routine-maintenance field is the short-timescale
event: the first depot-level examination, about a fortnight to a month for powered rail vehicles.
Its cost is inside the continuous monthly maintenance charge, not a separate payment. The
overhaul field is the long-timescale event: the heavy works visit, whose cost is a one-off charge.
The overhaul cost is tile-scaled like `cost` and indexed on the vehicle maintenance series; it is
not a monthly charge, so the monthly normalisation does not apply to it. The examination ladder's
intermediate rungs — the annual examination, the C4 bogie overhaul, the light works visit — are
folded into the continuous charge or into the overhaul, not charged a third time. The reports
state which rung maps to which field for each class.

**What this means for the proposals.** The routine-maintenance proposal changes the frequency of
depot visits and therefore the availability loss and the player's scheduling, not the annual
maintenance total. The overhaul-interval proposals change the timing and the event cost, not the
annual total for the classes whose annual total is the envelope. The wear and availability
proposals change the shape of the long-timescale cycle, not the short-timescale monthly charge.
None of the proposals applies the monthly normalisation to an interval or a per-kilometre charge;
that factor belongs to the monthly fields only.

## The distance scale is not the real-world scale

The mean annual distance is a real-world annual total. The engine's distance counter is a game
distance, and the game year is 76.8 real hours. At a realistic game speed and schedule a vehicle
covers a small fraction of its real annual distance in a game year — of the order of 1/76 at a
16-hour duty, and less at a part-time schedule. The exact figure depends on the speed, the route
and the player's schedule, but the order of magnitude is set by the time compression.

The conversion `interval_km = interval_years × real_annual_km` therefore produces a historical
distance, not a game-calendar interval. A Class 47 with a 791,000 km interval and a game annual
distance of a few thousand kilometres will not reach the overhaul before retirement. A bus with a
220,000 km interval and a 12-15-year life will not reach it either. Under the current applied
values the overhaul feature is effectively inert for most vehicles. This is a blocking issue, not
a minor distortion.

Two fixes were possible, and the second has since been implemented:

1. **Convert at the game reference annual distance.** Keep the historical interval in years, but
   set `interval_km = interval_years × game_reference_annual_km`, where the game reference is a
   measured or play-tested distance a vehicle of the class covers in a game year at a typical
   schedule. This preserves the calendar interval for a typical game duty; the distance is no
   longer the historical distance.
2. **Add a time-based overhaul field to the engine.** `max_months_between_overhauls` carries the
   historical interval directly and removes the distance conversion. The engine now implements the
   field, and the pakset applies it to horses and to the aircraft C-checks; see
   [dat-pass-2026-11-30](dat-pass-2026-11-30.md) and
   [engine-feature-gaps](../engine-feature-gaps.md#time-based-overhaul-interval).

The conversion implemented in the workbook is the first of these at the reference duty. It divides
every distance-based interval by the time-model factor:

```
game_interval_km = historical_interval_km / 76.0917
```

The factor is 5,843.84 / 76.8: the real active year divided by the game year. Because the
historical interval in years is unchanged, the event cost and the annual provision are unchanged;
only the distance trigger moves. The workbook's `Conversion` sheet gives the converted value for
each main distance row. Time-based intervals (`maintenance_interval_months`,
`overhaul_month_tenths`), percentages (`starting_availability`, `minimum_availability`) and
multipliers (`max_running_cost`) are unchanged. The fixed/per-kilometre split reference is a
separate question: converting it changes the per-kilometre rate, and this pass does not do that.

The rule in [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md) — use the
real-world class duty, not the in-game duty — is correct for deriving the historical distance
between overhauls, but it is incomplete: the historical distance must then be converted to the
game's distance scale. The rule should be amended to say so, and the conversion factor should be
recorded in [mean-annual-distance](../vehicle-cost/mean-annual-distance.md).

## Bio vehicles are not all horses

`engine_type = bio` covers 26 pakset files. Most are horses: the road horse breeds, pack
horses, boat horses, and the rail and tram horses. Four are human-powered: the man on a bicycle,
the post boy, the livestock drover and the skiff wherry. The two groups are not maintained the
same way.

- **Horses** carry `initial_overhaul_cost = max_overhaul_cost = cost`, `max_distance_between_overhauls
  = 70000`, `overhauls_before_max_cost = 1` and `overhaul_month_tenths = 1`. The full purchase
  price at 70,000 km is the replacement cost, and the 0.1-month duration is the replacement
  downtime. That matches the rule in
  [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md) rule 2.
- **Human-powered bio vehicles** carry partial overhaul costs: the man on a bicycle and the post
  boy 14,938 initial and 44,611 maximum on a 318,941 cost (4.7 and 14.0 per cent), the livestock
  drover 153,415 and 460,245 on 3,100,595 (4.9 and 14.8 per cent), the skiff wherry 10,901 and
  32,702 on 242,234 (4.5 and 13.5 per cent). Their intervals are 80,000 or 175,000 km and their
  durations 0.5 or 0.8 months, with the cost rising over two or three events. These are ordinary
  works or rebuild ladders, not replacements.

The research's horse rule therefore applies to the horses, not to every `bio` vehicle. The
workbook has a `horse` class but no `human-powered` class, so the four human-powered vehicles are
not covered by the maintenance and wear rows. They need their own class and their own evidence.

There is a second, more important issue. The engine's overhaul event **does not replace the
vehicle**. It charges `initial_overhaul_cost`, resets `km_since_last_overhaul`, increments the
overhaul count and returns availability. It does not reset `km_since_new` or the vehicle's age,
and it does not create a new object. A true replacement is the engine's upgrade path: an
`upgrade[...]` link and an `auto_upgrade_index`, which delete the old vehicle and create the
target type at the overhaul. **No bio file carries either field.** The `upgrade_cost` of 181,676
on a 363,351 horse (exactly 50 per cent) is therefore unused. The horse's overhaul is a cost
proxy for replacement, not a replacement in the game state.

The engine now has a time-based overhaul interval. `max_distance_between_overhauls` is
distance-only, `max_takeoffs` is aircraft-only, and `max_months_between_overhauls` is the calendar
trigger; `overhaul_time` is the clock and is reset by every overhaul. A horse replacement every
seven years is therefore expressed as `max_months_between_overhauls = 84` with the distance trigger
set to 0. The applied values are in [dat-pass-2026-11-30](dat-pass-2026-11-30.md).

The decision for the costing pass: either configure `upgrade[...]` and `auto_upgrade_index` for
the horses so the overhaul creates a new animal, or accept the same-object proxy and record it.
The human-powered bio vehicles should be researched as ordinary vehicles, not as animals.

## Headline findings

### 1. Every class ran an examination ladder; the engine has one routine event

No class had a single maintenance interval. Steam locomotives ran daily ashpit checks, weekly
boiler washes, monthly shed examinations and mileage examinations. Diesel locomotives ran the
A-F ladder, Class 47 at 55, 275, 825, 1,650, 4,950 and 9,900 TOPS hours. Electric locomotives ran
14, 42, 84 and 168-day examinations plus an annual. First-generation multiple units ran 14, 42
and 84-day examinations. Carriages ran 3-4 day, 1, 3, 6 and 12-month examinations. Buses and
lorries run a daily walkaround, a periodic safety inspection and an annual test. Ships run
annual, intermediate and special surveys. Aircraft run A, B, C and D checks.

The engine's single routine-maintenance field should represent the **first depot-level periodic
examination**, not the daily check (which involves no depot) and not the annual rung (which is
closer to the overhaul). That rung is about one month for steam locomotives and carriages, a
fortnight for diesel and electric locomotives and first-generation multiple units, six weeks to
three months for road vehicles, twelve months for ships and about three months for aircraft. The
global `maintenance_interval_months = 12` is the annual rung; for most classes it understates the
ordinary visit by a factor of four to twenty-six. The per-class expression is
`maintenance_interval_km = mean_annual_km × months ÷ 12`; a monthly examination is
`mean_annual_km / 12`, a fortnightly one is `mean_annual_km / 24`.

### 2. The three-times wear ceiling is not supported

The engine's `max_running_cost` default is three times the base running cost. The measured
end-of-life maintenance multiples are 1.1 to 1.7: bus total maintenance per mile rose 1.12 in one
year, the marginal cost of the last two years of a twelve-year bus life is 1.48 times the
first-ten-year average, and years thirteen and fourteen are 1.70 times. Physical deterioration is
smaller still: aircraft fuel burn rises 3-6 per cent over a shop-visit interval, ship fuel 8.3 per
cent at month eighteen, and boiler scale costs 1.0-6.2 per cent of fuel. Fuel is charged through
`config/fuel.tab`, so those figures bound the physical deterioration rather than set the
maintenance multiple.

The engine's ramp is a cubic smoothstep, not the linear 1-to-3 shape that
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md) describes. The curve is
symmetric, so a ceiling `M` gives a life-average charge of `(1 + M) / 2`; at the default 3 the
per-kilometre field is doubled over the cycle. The monthly `fixed_cost` is not ramped by wear: the
engine applies the wear ramp only in `vehicle_t::get_running_cost`, while `get_fixed_cost` applies
the separate obsolescence ramp. The evidence supports a per-class ceiling of about 1.2-1.8, or a
flat ceiling where the class has no measured intra-cycle deterioration. The existing divisor of
two in the decomposition stands for the per-kilometre part because the mean is the same under
either shape; applying it to the fixed part as well is a formula error, recorded below.

### 3. `availability_decay_start_km = 0` is not "no decay"

The existing [engine-feature-gaps](../engine-feature-gaps.md) description says that a decay start
of zero means no decay. The engine source does not: `vehicle_t::get_availability()` returns
`starting_availability` up to the decay start, returns `minimum_availability` at the overhaul
distance, and otherwise smoothsteps between them. With a non-zero overhaul interval and a decay
start of zero, the ramp covers the whole cycle. A flat measured average therefore requires
`minimum_availability = starting_availability`; a modelled decline requires a deliberate decay
start. The availability report was corrected on this point, and the doc correction is recorded
below.

### 4. The overhaul interval is class-specific, and the applied values often are not

- **Diesel and electric locomotives.** The `.dat` files carry a uniform seven years, which is the
  Class 47 EWS major-work cycle applied fleet-wide. The BR ladder is 2.75, 5.5 and 11 years, and
  the first works event is the right field value with `overhauls_before_max_cost = 4`. Class 55's
  measured English Electric contract was five years (1,130,000 km at 226,000 km a year), not the
  applied 1,582,000 km; Class 66's measured rebuild is 1,600,000 km, not the applied 1,050,000.
  Class 90 carries the Class 47 duty, not a Class 90 duty.
- **Multiple units.** The eight-year interval is measured only on the 2023 Class 158/9 fleet. The
  pre-1948 five-year and 1948-1999 six-year figures are estimates. The BR-era DMU engine general
  repair was 180,000 miles (289,682 km), or about 2.4 years at 120,000 km a year, which suggests
  the BR-era heavy cycle was two to three years rather than five or six.
- **Carriages.** The applied two-year Mk 1/2 interval is 1990s practice, not the 1965 heavy event.
  The 1965 Code of Practice's top event is the full renovation at 9-11 years, with a second at
  19-21; the 1966 chart puts a C1 at year 10. The two-year figure comes from the 1996 Hansard
  answer about 1990s InterCity West Coast stock. This is the largest correction in the rail area.
  The Mk 3 two-year interval sits between the annual works overhaul and the C4 bogie event at four
  to five years and the heavy body event at ten to twelve.
- **Wagons.** The documented BR cycle is a seven-year HAA General Repair with an annual VIBT. The
  applied six years sits inside the documented 5-7-year band and is a defensible estimate. The
  NER 1892 rate is 1.90 works visits a wagon-year, not the 0.95 recorded in report 44; the page
  image reads 159,000 repairs on 83,500 wagons.
- **Trams.** The LCC's two-year complete overhaul is confirmed first-hand: thirteen days at
  Charlton, with an annual examination and trolley-gear renewal. The 1950-1990 three-year interval
  remains unsourced. The modern Metrolink event is twelve years at 1,609,344 km, 33 per cent above
  the applied 1,080,000 km because the 90,000 km duty is Nottingham's forecast, not Metrolink's
  measured duty.
- **Ships.** The class cycle was four years from 1872 to at least 1976; five years arrives only
  with the 2007 Lloyd's Register rules. The applied five years for every era is 25 per cent too
  long for most of the pakset's period. The pre-1948 ladder also has a complete survey every
  twelfth year, which the single interval cannot represent.
- **Aircraft.** The intervals are dual- or triple-limited by flight hours, flight cycles and
  calendar time, not one 4.2 million km figure. The 1957-58 BEA ladder puts the piston major check
  at 1,700 hours and the turboprop at 3,000; the 2006 A320 C-check has 6,000 hours, 4,500 cycles
  and 20 months, achieved at about 4,200 hours, with the heavy check at 26,000 hours or nine
  years. The cycle limit binds on short-sector, high-cycle operations; the hour limit binds on
  long-sector operations. The six-check cycle matches the pre-Revision 28A A320 programme only.
  The Comet 1 is the measured airframe cycle limit at about 1,000 pressurisations; the A320
  4,500-cycle C-check is a second cycle-limited case. `max_takeoffs` is the right field for both,
  not only the Comet 1. The applied Comet 1 uses 1,790,000 km rather than `max_takeoffs`; the
  cycle field is more faithful because the limit is per pressurisation, not per kilometre. The
  CFM56 rows are engine shop-visit cycles, a component event, not the airframe overhaul. The
  per-type coverage now includes the A320 (4,500 FC C-check and 18,000 FC heavy structural
  multiple), the ATR 42/72 (36,000 FC), the 737-200 (37,500 FC SSID), the 737 Classic (4,000 FC
  C-check), the 737NG (3,000 FC base and 36,000 FC top structural group) and the Comet 1 (1,000
  FC). Seventeen types have no measured figure and now carry an `ESTIMATE` from the era/type
  archetype system: Comet 4 2,000 FC; One-Eleven, Trident, Caravelle, Convair 880/990, BAE 146 and
  Embraer 3,500; Britannia and Vanguard 25,000; Fokker 27/50 36,000; and 0, meaning no cycle
  trigger, for the piston, pre-1945 and light types. The estimates are rung 2 or 5, and the
  routes are an operator engineering schedule or a CAA/FAA AD.
- **Steam locomotives.** Bond Table IV is verified at source, and the applied Hall, Black Five and
  A4 values are Bond's miles converted exactly. The SR Schools at 69,851 miles (112,414 km) partly
  closes the express 4-4-0 gap. The Victorian 4-2-2 and 2-4-0, industrial and shunting, and narrow
  gauge remain estimates.

### 5. The year-to-kilometre conversion is the weak link

The engine triggers overhauls on distance only, so every year interval is multiplied by a mean
annual distance. Measured values change several table entries: vans measure 19,400 km a year
against the tabled 40,000; steam 1948-60 is about 48,600 km against 65,000; the Class 66 implies
88,900 km against the modern 150,000; the C4 coded repair implies 130,800-181,100 km against the
1960-1999 multiple-unit 120,000. The bus 52,500 km corroborates the tabled 55,000, but 55,000 is
220,000 / 4 and is therefore circular. The 1892 and 1961 carriage ranges are train-miles
multiplied by an assumed train length, not per-vehicle measurements. Wagons, ships, aircraft,
first-generation multiple units and carriages 1923-47 and 1975-99 remain estimates. The
conversion is historical, not a game-calendar calibration: the game annual distance is much
lower, so the resulting intervals are historical distances and need the game-scale conversion
described above before they can trigger in a normal game.

### 6. Duration is the least supported field

Steam's 1.5 months is supported: Landau's six classes give 31-53 days on works, mean 40.5, and
the L&YR 1920 returns give 38.3 days in the shop and 45.4 including finishing outside. Carriage
0.5 matches the C3/C4 event (15 days); a C1 would need about 45 days. Multiple-unit 0.4 matches a
C4 (12 days); a C6X plus C4 needs about 20. Tram 0.4 matches the LCC's thirteen days. Bus 0.5 is
about double the measured four to eight days, and ship 0.4 is below the modern 14-28-day drydock
and the measured 27.3 days off-hire. Wagon 0.2 and diesel/electric 0.8 have no direct evidence.

### 7. The historical trigger was rarely distance

Only the lorry used mileage in the sense the engine models. Steam was called in by condition with
mileage a factor; BR diesels were time-based; carriages used dated coded visits; multiple units
used time or mileage, whichever came first; ships used the calendar; aircraft used hours, calendar
or cycles. The distance field is a conversion of another quantity for almost every class, and its
accuracy depends entirely on the class duty. A vehicle run below its historical duty will
overhaul later in calendar time than history did, and one run above it earlier.

### 8. Replenishment time and facilities

The engine applies the longest `replenishment_seconds` among the vehicles in a convoy with
`range > 0`. The 2026-11-30 range pass writes the field on every fuelled vehicle; the coverage
audit reports 1,461 fuelled vehicles with 0 missing ranges and 0 missing dwells
[range-replenishment-pass-2026-11-30](range-replenishment-pass-2026-11-30.md). The applied values
are:

- **Aircraft:** the full turnaround, not refuelling only — piston airliner 2,400 s, large piston
  3,600, turboprop 1,800, narrow-body jet 2,100, pre-1945 and light 900. The wide-body 6,300 s is
  recorded as a generic band but there is no wide-body type in the fleet.
- **Steam locomotives:** full shed turn-round 5,400 s; the components are water column 180,
  mechanical coaling 300, manual coaling 2,400 and ashpit 1,500.
- **Diesel:** locomotive 1,500 s, multiple unit 600 s. Electric locomotives and trams are 0: no
  fuel, range 0, field not applicable.
- **Road:** bus 180 s, coach 240, lorry 300, van 90.
- **Narrow gauge:** steam 1,200 s, diesel 480.
- **Horses:** the full rest of the same horse, 5,400 s (90 minutes), not the 50-240 s change time.
  The canal boat horse takes the overnight 32,400 s.
- **Ships:** full-bunker endurance and the full-bunker dwell. Coal moved at 50-70 tonnes an hour by
  lighter at anchor, 120-150 tonnes an hour per electric grab and up to 1,500 tonnes an hour at
  Panama; oil at 130-150 tonnes an hour from a barge and 400-1,000 tonnes an hour at a shore
  terminal. Full bunkers are 11-38 hours for a tramp and 37-60 hours for a liner. The applied
  values include the Clyde puffer 3,333 km and 1,890 s, the Clyde cargo steamer 52,885 km and
  95,400 s, the Clan Line steamer 9,815 km and 27,960 s, and the Mersey ferry 4,656 km and
  2,700 s [range-replenishment-pass-2026-11-30](range-replenishment-pass-2026-11-30.md).

**The stage-coach horse is the sharpest case.** A Yorkshire coach double runs at 18 km/h with
`range=19`; 19 km take 63 minutes. With the 5,400-second full rest the cycle is 153 minutes, the
average is 7.4 km/h and the coach covers 119 km in a 16-hour day. A 60-second change time would give
284 km in the same day, so the full rest cuts output per vehicle-hour to 42 per cent and raises the
fixed cost per seat-km about 2.4 times, while the per-kilometre running cost is unchanged. That is
the economics of the full rest: the engine keeps the same horse in the convoy, so the coach cannot
change to a fresh team at the staging post. The 60-second change time would apply only if the engine
exchanged the tractive unit at a stop; it would average 17.7 km/h, close to the 16-19 km/h recorded
for the best roads.

The building flag `replenish_enable=1`, which makes a halt a replenishment facility when the
building's waytype matches the convoy, is set on the air aprons, the harbour buildings and the
`StagingInn` stop. Air terminal buildings, bus terminals, truck stops, loading bays and rail station
buildings carry 0 or omit the key. Aircraft replenish at the apron and ships at the berth; the
horse-era `StagingInn` is the road facility; motor road vehicles and trains replenish at depots. The
ship dwell is the full-bunker time from
[range-replenishment-pass-2026-11-30](range-replenishment-pass-2026-11-30.md).

## What the evidence would change

The workbook's `Proposals` sheet holds 121 rows. The most consequential are:

| Class | Field | Applied | Proposed | Confidence |
|---|---|---|---|---|
| Rail carriage, BR Mk 1/2 | `max_distance_between_overhauls` | 2 years / 176,000 km | About 10 years for the full renovation; the 2-year figure is 1990s practice | MEASURED event, ESTIMATE field |
| Diesel/electric locomotive | `max_distance_between_overhauls` | 7 years uniform | 2.75-year first works event at the class duty, with class overrides | STATED |
| BR Class 55 | `max_distance_between_overhauls` | 1,582,000 km | 1,130,000 km | STATED |
| BR Class 66 | `max_distance_between_overhauls` | 1,050,000 km | 1,600,000 km | STATED |
| Multiple unit, pre-2000 | `max_distance_between_overhauls` | 8 years | 5 years pre-1948, 6 years 1948-1999, both estimates | ESTIMATE |
| Ship | `max_distance_between_overhauls` | 5 years all eras | 4 years 1872-1976; 5 years from 2005 | MEASURED |
| Aircraft | `max_distance_between_overhauls` | 4,200,000 km all types | Type-specific hours or years | STATED |
| All vehicles | `max_running_cost` | 3 x running cost | 1.2-1.8 by class, or flat 1.0 | ESTIMATE |
| All vehicles | maintenance interval (global months / per-vehicle km) | 12 months global | First depot-level examination, about 0.33-12 months by class; the per-vehicle expression is `maintenance_interval_km` | STATED |
| Bus | `overhaul_month_tenths` | 0.5 | 0.2 | MEASURED |
| Ship | `overhaul_month_tenths` | 0.4 | 0.6 | MEASURED |
| Van | `mean_annual_km` | 40,000 | 19,400 | MEASURED |
| Steam, 1948-60 | `mean_annual_km` | 65,000 | 48,600 | DERIVED |
| Modern locomotive | `mean_annual_km` | 150,000 | 88,900 for the Class 66 freight fleet, separate express value | DERIVED |

## Conflicts with applied values

The workbook's `Conflicts` sheet records 36 applied-versus-research conflicts. The largest are the
distance-scale mismatch, the bio-vehicle replacement semantics, the missing time-based overhaul
trigger, the aircraft overhaul basis and cycle coverage, the replenishment default, the Mk 1
carriage interval, the uniform diesel/electric seven years, the Class 55 and Class 66 intervals,
the ship five-year cycle, the 3× wear ceiling, the wear-ramp formula, the decay-start semantics,
the van annual distance and the bus and van interval bands. The sheet names the source report and
the action for each.

## Corrections to existing knowledge-base documents

These are proposed corrections for review; no existing document was edited in this pass.

1. **[engine-feature-gaps](../engine-feature-gaps.md), "Routine maintenance and overhauls".**
   `availability_decay_start_km` is described as "0 means no decay". The code shows that zero
   starts the ramp at the overhaul when `max_distance_between_overhauls` is non-zero. A flat level
   requires `minimum_availability = starting_availability`. Proposed wording: "0 starts the decay
   at the last overhaul, so the ramp covers the whole cycle; set the minimum equal to the starting
   availability for a flat level."
2. **[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md), "Wear-ramp
   correction".** The text calls the ramp "linear 1-to-3". It is the cubic smoothstep
   `t²(3−2t)`. The mean multiplier is still `(1 + M) / 2`, so the divisor of two stands. Proposed
   wording: replace "linear" with "symmetric smoothstep", and keep the mean result.
3. **[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md), "Rail
   locomotives", and [vehicle-cost-evidence](../vehicle-cost-evidence.md), "Overhauls and
   upgrades".** The diesel/electric row says "7 years at the row's own duty" and elsewhere records
   the 2.75/5.5/11-year ladder. The seven years is the Class 47 EWS major work; the ladder is the
   BR class evidence. Proposed wording: state both and say which event the field carries.
4. **[research-pricing-report-44](research-pricing-report-44.md) and
   [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md), carriage era
   table.** The 1948-1975 two-year interval is the 1996 practice for 1990s stock, not the 1965
   heavy event. The 1965 Code of Practice puts the full renovation at 9-11 years and the 1966
   chart puts a C1 at year 10. Proposed wording: relabel the two-year rung as the coded visit and
   add the ten-year renovation as the heavy event.
5. **[mean-annual-distance](../vehicle-cost/mean-annual-distance.md), the table.** The van
   40,000 km, steam 1948-60 65,000 km, modern locomotive 150,000 km and multiple-unit 1960-1999
   120,000 km values are contradicted by the measured figures in
   [wear-report-distance-trigger](wear-report-distance-trigger.md). Proposed wording: replace or
   split the rows as the distance report states.
6. **[handoff](handoff.md), "Current treatments".** The bus row says "220,000 km" as if it were a
   single value; the compiled objects carry 35,000 km to 1929, 120,000 km 1930-1964 and 220,000 km
   from 1965. The van row says 60,000 / 80,000 / 160,000 km; the compiled objects carry 80,000 /
   160,000 / 400,000 and no 60,000. Proposed wording: correct both bands.
7. **[wagon-overhaul-source-analysis](wagon-overhaul-source-analysis.md) and
   [research-pricing-report-44](research-pricing-report-44.md), NER 1892 rate.** The page image
   reads 159,000 wagons repaired on 83,500, or 1.90 works visits a wagon-year, not 75,000 on
   79,366 (0.95). Proposed wording: correct the transcription and the derived rate.
8. **[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md), "Wear-ramp
   correction".** The text says the wear ramp "reaches the monthly charge too" and divides both
   the fixed part F and the per-kilometre part V by the mean multiplier. The code applies the
   wear ramp in `vehicle_t::get_running_cost` to the per-kilometre running cost only;
   `get_fixed_cost` applies `calc_running_cost`, the obsolescence ramp, not the wear ramp.
   Proposed wording: remove the claim that the wear ramp reaches the monthly charge; state that
   the monthly charge is affected by the obsolescence ramp only; and correct the life-average
   formula from `m x (12F + V x k)` to `12F + m x V x k`, so that the fixed part is not divided
   by the wear multiplier.

## What remains unavailable

| Topic | Route |
|---|---|
| BR-era multiple-unit C6 interval | BR C1-C6 instruction cards for multiple-unit stock; BREL AN 112/89 at The National Archives |
| Pre-1923 carriage heavy interval | LNWR Wolverton WOLV 1/5 accounts at the National Railway Museum; Midland Carriage & Wagon returns |
| Wagon heavy interval, 1916-1964 | RCH 1916 regulations (HMRS ME0125); Chasewater RCH 4778 |
| Mk 3 coded intervals | HMRS ME0194, the 1993 draft specification |
| Tram 1950-1990 works interval | Glasgow Coplawhill, Sheffield Queens Road "Summary of repairs done by day staff, 1957-1959", Blackpool |
| Per-class diesel works intervals and turnround | Kew COAL 101/164, AN 88/108, AN 112/89 |
| Wagon days on works | HMRS ME0354; TNA AN 112/25 |
| Ship annual distance and sea-days | IMO Fourth GHG Study 2020 activity annex; EMSA THETIS-MRV; Drewry |
| Aircraft annual utilisation | CAA fleet returns with block hours; lessor utilisation reports |
| Carriage and tram availability | A carriage availability return; a tramways manager's annual report stating cars in service against cars owned |
| Pre-1968 road maintenance schedules | A bus company's or municipal transport department's schedule |

## How to use the workbook

`New/cost-balancing-wear.xlsx` has a `Register` sheet with every evidence row, per-area sheets
(`Availability`, `Wear`, `Routine maintenance`, `Overhaul intervals`, `Overhaul duration`,
`Mean annual distance`, `Trigger`), a `Sources` sheet, a `Coverage` sheet, a `Gaps` sheet, a
`Conflicts` sheet, a `Proposals` sheet and an `Applied policy` sheet. The `Applied policy` sheet is
context only: it distinguishes the compiled `.dat` values from the workbook targets, because the
two differ in several places.

## Sources

The nine area reports are the record:

- [Availability](wear-report-availability.md)
- [Wear](wear-report-wear.md)
- [Routine maintenance](wear-report-routine-maintenance.md)
- [Overhaul duration](wear-report-overhaul-duration.md)
- [Rail locomotives](wear-report-rail-locomotives.md)
- [Rail multiple units, carriages and wagons](wear-report-rail-mu-carriages-wagons.md)
- [Road and tram](wear-report-road-tram.md)
- [Ships and aircraft](wear-report-ships-aircraft.md)
- [Mean annual distance and trigger](wear-report-distance-trigger.md)
- [Replenishment](wear-report-replenishment.md)
- [Marine bunkering](wear-report-bunkering.md)

The evidence registers are `wear-rows-availability.csv`, `wear-rows-wear.csv`,
`wear-rows-routine-maintenance.csv`, `wear-rows-overhaul-duration.csv`,
`wear-rows-rail-locomotives.csv`, `wear-rows-rail-mu-carriages-wagons.csv`,
`wear-rows-road-tram.csv`, `wear-rows-ships-aircraft.csv`,
`wear-rows-aircraft-cycles.csv`, `wear-rows-bunkering.csv`,
`wear-rows-distance-trigger.csv` and `wear-rows-replenishment.csv`. The consolidated register is
`wear-rows-all.csv`.

Key primary sources read at first hand in the reports include Hansard, HC Deb 11 March 1996
vol. 273; Bond, Paper 520, *Journal of the Institution of Locomotive Engineers* 43 (1953),
Table IV; Lloyd's Register rules, 1872-2007; the BR 1965 Code of Practice M.C.65/80 and the
June 1966 coded-repair procedure; RAIB report 02/2008; the LCC Charlton works description;
the TfL Aldenham research guide; Landau's boiler statistics; the L&YR 1920 repair-shop paper;
and the Northern Trains 2023 Class 158/9 C6 notice.
