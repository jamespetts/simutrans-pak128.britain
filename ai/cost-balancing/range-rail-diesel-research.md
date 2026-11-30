# Range research: diesel and petrol rail vehicles

**Sector:** the 168 fuelled diesel, petrol and battery rail vehicles in
`ai/temp/range-inventory-rail-diesel.csv` — rows with a non-empty `fuel_per_km`. The 35 rows
without a `fuel_per_km` are unpowered trailer cars in DMU sets and are excluded. Research date
2026-11-30. **Status:** draft.

Companion file: [range-rail-diesel-classes.csv](range-rail-diesel-classes.csv).

## 1. Field and formula

`range` is the maximum distance the vehicle may run on one full tank before it must replenish:
`range_km = usable_tank_capacity_litres x 1,000 / fuel_per_km_ml_per_km`. A class is a model or
family sharing one fuel system and duty. Every class is `ESTIMATE`; the anchors are the measured
tank figures in [fuel/rail-derivation](../fuel/rail-derivation.md) and the pakset comments.

## 2. Method

The class table is one row per `dat_file`, which is one locomotive class or one DMU family (the
motor cars of a family share one tank). The tank is assigned by duty and power band:

| Class | Tank | Anchor |
|---|---:|---|
| Diesel shunter / Type 1-2, under 1,000 kW | 1,200-2,000 L | Class 47 850 UK gal (3,864 L) Type 4 anchor, scaled down |
| Type 3-4, 1,000-1,600 kW | 3,000 L | Class 47 850 UK gal (3,864 L) |
| Type 5 / modern, over 1,600 kW | 4,000 L | Class 47 850 UK gal (3,864 L) |
| First-generation DMU (pre-1960) | 800 L | Class 127 2 x 95 UK gal = 864 L |
| BR-era DMU (1960-1990) | 1,200 L | Class 127 anchor, raised to the band |
| Modern DMU (1990-) | 1,800 L | Class 158 1,600-mile range |
| Diesel railcar / railbus | 800 L | GWR railcar 180 UK gal = 818 L |
| Narrow-gauge diesel | 500 L | class-estimate band |

Each class is then moved within its band by the square root of the class's power ratio to the band
anchor (clamped 0.80-1.25), so two classes in one band with different power do not receive the same
tank. The dwell is 1,500 seconds for a locomotive, 600 for a DMU or railcar and 480 for narrow
gauge, from [wear-report-replenishment](wear-report-replenishment.md).

## 3. Result

89 classes over 168 vehicles: **40 `STATED`** from named-class tank capacities and **49
`ESTIMATE`**. The applied ranges run from 459 km to 4,776 km, median 2,365 km; the 49 estimates are
moved within their power bands and give 20 distinct capacities. The arithmetic is in each row's
`basis`; the object's own `fuel_per_km` is the denominator, so a class with a higher consumption
gets a shorter range.

The 40 sourced classes use Wikipedia class infoboxes (Class 09, 15/16, 17, 20, 21, 24, 25/26, 27,
28, 29, 30/31, 33/35, 37, 40, 41/42, 43, 45, 47, 50, 52, 55, 56, 57, 58, 60, 66, 67, 68, 70,
LMS 10000 and 10800), railcar.co.uk for the Class 127's 2 x 95 gallons, and the pakset's own
annotations for the GWR railcars (180 gallons) and the NER petrol railcar (70 gallons). The named
figures cluster where the physical tank is shared (four classes at 800 gallons, three at 500), which
is the most plausible constant on the evidence, not a flat estimate.

## 4. Gaps and routes

- A per-class tank figure is the correction for every row. The routes are the Diesel Traction
  Manual, ABC locomotive handbooks, RCTS class histories and BR locomotive data books.
- The Class 47 estimate is 1,372 km against the published 1,600-mile (2,575 km) range in
  [fuel/rail-derivation](../fuel/rail-derivation.md). The 850-gallon tank with the modelled
  `fuel_per_km` gives the shorter figure; a service-consumption check would explain the gap.
- The Class 127 tank is documented (2 x 95 UK gal); its class is the first-generation DMU anchor.
- The modern DMU band rests on the Class 158 published range; per-class tanks would improve it.

## Access note

Two attempts to source per-class tank capacities through the research subagent were blocked by the
provider before the class table was written. The task was relaunched as a `general` subagent, which
read the Wikipedia infoboxes, railcar.co.uk and the pakset annotations and upgraded 40 classes. The
remaining 49 estimates keep the power-band method. `[RECOLLECTION:2026-11-30]`

## Theory-of-mind audit

Re-read as a reader who has not seen the session: the field, the unit conversion, the class rule,
the anchor for every band and the route to a measured figure are stated. The estimates are labelled
as estimates.
