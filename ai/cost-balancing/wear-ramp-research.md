---
status: draft
verified: New ex-15 working tree (commit not recorded), 2026-11-30; engine source `simutrans-extended-sources` read 2026-11-30; external sources fetched 2026-11-30
---
# Wear ramp: the maintenance multiple at the end of an overhaul cycle

**Covers**: the evidence for the pakset value of `max_running_cost`, the end value of the engine's
wear ramp, for each vehicle class and subclass in
[wear-research-brief](wear-research-brief.md). The evidence register is
[wear-ramp-multiples.csv](wear-ramp-multiples.csv). The earlier wear pass is
[wear-report-wear](wear-report-wear.md); this report tests that pass's values rather than
repeating them.

**Status**: research record, 2026-11-30. The per-class and per-vehicle multiples below are applied
by [dat-pass-2026-11-30](dat-pass-2026-11-30.md). The report remains the evidence record for the
multiples and for the cycle arithmetic that produces them.

## Terms

- **Running cost**: the per-kilometre charge the engine applies to a vehicle. The base field is
  `runningcost`; the ramp's end value is `max_running_cost`.
- **Overhaul**: the engine event that resets `km_since_last_overhaul`, charges
  `initial_overhaul_cost` rising to `max_overhaul_cost`, and restores availability.
- **Overhaul cycle**: the distance from one overhaul to the next, set by
  `max_distance_between_overhauls`.
- **Wear ramp**: the increase in the charged running cost as distance accumulates from
  `availability_decay_start_km` to `max_distance_between_overhauls`.
- **End-of-cycle maintenance multiple (M)**: the per-kilometre maintenance charge at the end of
  the overhaul cycle divided by the charge at the start of the same cycle, when the vehicle is
  new or freshly overhauled. This report's M is per cycle, not per life.
- **Life-average multiple**: the mean of the ramp over the cycle. For the engine's symmetric
  smoothstep the mean is `(1 + M) / 2`.
- **Smoothstep**: the cubic interpolation `t²(3 − 2t)` returned by `sigmoid()` and used at
  `vehicle/vehicle.cc` line 4509.
- **Deterioration rate (r)**: the assumed proportional rise in per-kilometre maintenance cost
  per year of the cycle, used to derive M as `(1 + r)^T`.
- **Applied cycle (T)**: the cycle the checked-out `.dat` files currently set, expressed in
  years. The `.dat` distance is the historical distance divided by 76.0917, so the years are
  unchanged; see [wear-synthesis](wear-synthesis.md), "The distance scale is not the real-world
  scale".
- **Grade**: `MEASURED`, `STATED`, `DERIVED`, `ESTIMATE` or `UNAVAILABLE`, as defined in
  [claim-tags](../claim-tags.md) and [wear-research-brief](wear-research-brief.md). **Rung** is
  the 1-to-5 estimation rung in the same brief.

**Abbreviations used in the tables.** R&M is repairs and maintenance. OPEX is operating expense.
SMR is servicing, maintenance and repairs. PM is preventive maintenance. TNA is The National
Archives. NRM is the National Railway Museum. LCC is the London County Council. HAA is the
air-braked coal hopper. C4 and C6 are British Railways coded repair grades, C6 the fuller. A
"D event" is the heaviest diesel-locomotive works examination in the A-to-F ladder. HST is the
High Speed Train. EWS is English Welsh & Scottish Railway. CoMET and Nova are the two metro
benchmarking consortia whose operators supplied the cost data. MCX is the International Air
Transport Association's Maintenance Cost Data eXchange. AAR is the Association of American
Railroads. A shop visit is the removal of an aircraft engine for workshop overhaul.

## What the engine does

`vehicle_t::get_running_cost()` at `vehicle/vehicle.cc` line 4476 returns the base cost when the
vehicle has travelled no distance since the last overhaul or when
`max_distance_between_overhauls` is 0. It returns `max_running_cost` at and beyond the overhaul
distance, and otherwise interpolates with the smoothstep. `[CODE simutrans-extended ex-15,
vehicle/vehicle.cc:4476-4512]`

When `max_running_cost` is omitted the reader sets it to `running_cost * 3u`
(`descriptor/reader/vehicle_reader.cc:695-700`). `[CODE simutrans-extended ex-15]` The pakset
sets `availability_decay_start_km` to 0 on every vehicle, so the ramp covers the whole cycle and
the life-average charge is `(1 + M) / 2` times the base.

Three consequences govern the table below.

1. **The field is an absolute uint16, not a multiple.** The implementer must write
   `max_running_cost = round(M × runningcost)`. The rounding is coarse when `runningcost` is
   small: at `runningcost` 2 the two nearest settings are 2 (M = 1.00) and 3 (M = 1.50); at 4
   they are 4 (1.00) and 5 (1.25); at 10, a setting of 12 gives 1.20. A class value below about
   1.2 cannot be represented on a vehicle whose `runningcost` is below 5 without rebasing
   `runningcost`.
2. **The ramp resets at the overhaul, so the cycle length sets M.** A 3.5 per cent annual rise
   is 1.23 over six years and 1.51 over twelve. The same vehicle class therefore needs
   different field values when the pakset changes its overhaul interval.
3. **The ramp is not the overhaul cost.** The overhaul charges a discrete price; the ramp
   charges a per-kilometre premium. A multiple that includes the work the overhaul performs
   charges that work twice.

## Method and its limits

The Exa search service returned HTTP 402, "You have exceeded your credits limit", on 2026-11-30.
The DuckDuckGo HTML endpoint was used only to locate documents; every figure below was then read
in a fetched document, except the Ross (2022) abstract, which is flagged. This is an access
failure, not a finding that the sources do not exist. The same failure affected the research pass
recorded in [wear-synthesis](wear-synthesis.md).

The method is to read a measured annual age effect `r`, read the applied cycle `T`, and compute
`M = (1 + r)^T`. Where the source measures an end-of-life multiple rather than a rate, the report
says so and converts the multiple to a rate before applying the cycle. Where no source gives
either, the row is an `ESTIMATE` with a stated rung and a named route.

This method assumes that the overhaul restores the vehicle to its as-new maintenance condition.
The engine assumes exactly that. No source read tests the assumption for a railway vehicle; the
TfL evidence that heavy-maintenance intervals were extended from 762,000 km to 1.25-1.5 million
km on service experience suggests that the overhaul restores most, not all, of the condition.

## The measured evidence

A grade of `DERIVED` in these tables means a published regression or arithmetic on measured
accounts; `MEASURED` is reserved for a figure read directly from an account, return or record.

### Air

| Class / subclass | What was measured | Figure | Grade | Source |
|---|---|---|---|---|
| Commercial aircraft, 6-12 years old | Total maintenance cost per flight hour against fleet age, US Form 41 accounts | +3.5 per cent a year (standard error 0.8) | DERIVED | Dixon, RAND MG-486, 2006, ch. 4 `[LITERATURE:https://www.rand.org/pubs/monographs/MG486.html]` |
| Commercial aircraft, 0-6 years old | The same regression | +17.6 per cent a year (standard error 1.8) | DERIVED | Dixon, RAND MG-486 |
| Commercial aircraft, over 12 years | The same regression | +0.7 per cent a year, not significantly different from zero | DERIVED | Dixon, RAND MG-486 |
| Airframe against engine | Airframe maintenance is about one third of the total and grows more convexly; engine maintenance is flat after the first years | qualitative | STATED | Dixon, RAND MG-486, pp. 29-31 |
| Government aircraft fleet | Maintenance cost per flight hour against average fleet age | +8.0 per cent a year; +7.6 per cent for the older group | STATED, abstract only | Ross, "Maintenance Cost Growth in Aging Aircraft", *Defense Acquisition Research Journal* 101 (2022) `[LITERATURE:https://www.waru.edu/library/darj/arj-101/arj-101-ross]` |
| Turbofan engines between shop visits | Fuel burn over the removal interval | +3 to +6 per cent nominal, up to +12 per cent harsh | STATED, fuel only | *Aircraft Commerce* 79 (2011) `[LITERATURE:https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Flight%20Operations/2011/ISSUE%2079_FLTOPNS.pdf]` |

The 17.6 per cent figure for young aircraft is a warranty-accounting effect: costs borne by the
manufacturer leave the airline's accounts when the warranty ends. It is not a wear rate and is
not used. The 8.0 per cent government figure is more than twice the commercial rate; the full
article returned HTTP 403 and only the abstract and the journal listing were read, so it
corroborates a wide uncertainty range rather than setting the point.

### Road

| Class / subclass | What was measured | Figure | Grade | Source |
|---|---|---|---|---|
| 40-foot transit bus, 10- versus 12-year retirement | Annualised operating and maintenance cost | 25,000 against 27,000 dollars a vehicle-year | DERIVED | FTA, *Useful Life of Transit Buses and Vans*, Tables 7-7 and 7-8 `[LITERATURE:https://www.transitwiki.org/TransitWiki/images/6/64/Useful_Life_of_Buses.pdf]` |
| The same, 12- versus 14-year retirement | Annualised operating and maintenance cost | 27,000 against 29,200 dollars | DERIVED | FTA, Table 7-8 |
| US transit agencies extending life beyond 12 years | Reported effect on maintenance cost | +10 to +50 per cent | STATED | FTA, executive summary |
| King County buses, all ages | Maintenance cost per mile against age | about +1.5 per cent a year | STATED, secondary | Boudart and Figliozzi, *A Study of the Key Variables Affecting Bus Replacement Age Decisions and Total Costs*, 2012, §7 `[LITERATURE:https://web.cecs.pdx.edu/~maf/Journals/2012_A_Model_and_Study_of_the_Key_Variables_Affecting_Bus_Replacement_Age_and_Lifecycle_Costs.pdf]` |
| NYCT Orion VII diesel hybrid | Total maintenance cost per mile, bus age 2 to age 3 | 2.30 to 2.58 dollars, a ratio of 1.12 | MEASURED | CARB, *Appendix G*, Table 8, citing NREL 2008 `[LITERATURE:https://ww2.arb.ca.gov/sites/default/files/2020-06/Appendix%20G%20Literature%20Review%20on%20Transit%20Bus%20Maintenance%20Cost.pdf]` |
| Class 8 tractor, US for-hire fleets | Repair and maintenance cost per mile, 2024 to 2025 | 0.198 to 0.215 dollars, +8.6 per cent | STATED | ATRI, *Operational Costs of Trucking: 2026 Update*, Table 8 `[LITERATURE:https://truckingresearch.org/wp-content/uploads/2026/09/ATRI-Operational-Costs-of-Trucking-07-2026.pdf]` |
| Older goods vehicle, 1936 | The point at which repair cost per mile turns upward after a heavy overhaul | £253 for the overhaul, no ratio | MEASURED | *Commercial Motor*, 17 January 1936, p. 50, as recorded in [research-pricing-report-31](research-pricing-report-31.md) |

The FTA figures are the strongest bus evidence, but they are annualised life-cycle O&M at a
discount rate, not the cost of the last kilometres before an overhaul. Treating the difference
between the 10-year and 12-year columns as the marginal cost of years 11 and 12 gives 37,000
dollars a year, 1.48 times the ten-year average; that is a ratio to a mean, not to the first
year, and it includes fuel and discrete component work. It is not M. The 1.12 Orion step is one
year of a three-year-old bus and includes preventive-maintenance inspections; it is an early-life
step, not a rate.

### Water

| Class / subclass | What was measured | Figure | Grade | Source |
|---|---|---|---|---|
| Tankers, 20-year-old against new | Total daily operating cost, four-year averages 2018-2021 | 7,729 against 6,624 dollars a day; older is 1.167 times new | DERIVED | Belesis, Kampouris and Fousteris, *Corporate & Business Strategy Review* 5(2), 2024, Table 8 `[LITERATURE:https://doi.org/10.22495/cbsrv5i2art9]` |
| Bulk carriers, 20-year-old against new | The same | 5,905 against 5,282 dollars a day; older is 1.118 times new | DERIVED | Belesis et al., Table 8 |
| Repairs and maintenance share of operating cost | R&M plus spares as a share of total OPEX | about 15 per cent (457 + 663 of 7,308 dollars a day for a Handy tanker) | DERIVED | Moore Maritime Index 2026 brochure `[LITERATURE:https://www.moore-greece.gr/wp-content/uploads/sites/11/2026/10/MMI-Brochure-2026-Final.pdf]` |
| Vessel operating cost against age | OPEX rises with age with a decreasing slope; flat between 4 and 20 years; negative after 20 | qualitative | STATED, secondary | Koehn (2008), reported in Belesis et al., p. 105 |
| 400 vessels between drydockings | Fuel consumption at constant speed, month 18 after drydocking | +8.3 per cent | STATED, fuel only | Oceanix, *The Hidden Fuel Penalty of Hull Fouling* `[LITERATURE:https://website.oceanix.cloud/resource/hull-fouling-fuel-penalty]` |

The two OPEX rows are a measured end-of-life comparison at the total-cost level. Because R&M is
about 15 per cent of OPEX and crew, insurance and administration also differ with age, the
maintenance-only ratio is higher than 1.12-1.17 and cannot be read from this table. The fuel
figure bounds physical deterioration only; fuel is charged through `config/fuel.tab`, not through
`max_running_cost`.

### Rail

| Class / subclass | What was measured | Figure | Grade | Source |
|---|---|---|---|---|
| 24 metro operators (CoMET and Nova) | Econometric determinants of maintenance cost per car and per car-km | The effect of fleet age is negligible | STATED | Brage-Ardao, Graham and Anderson, *Proc. IMechE Part F* 230(6), 2016, abstract `[LITERATURE:https://doi.org/10.1177/0954409715614047]` |
| UK train operating companies | Rolling-stock maintenance cost against fleet age | Older vehicles "potentially" require higher maintenance; no coefficient | STATED | ORR and Steer Davies Gleave, *Understanding the Rolling Stock Costs of UK TOCs*, January 2015, §2 `[LITERATURE:https://www.orr.gov.uk/sites/default/files/om/understanding-the-rolling-stock-costs-of-uk-tocs.pdf]` |
| BREL repair unit costs, 1977-1981 | Real change in repair cost per repair | Coaches +15, locomotives +40, multiple units +35-40, HSTs +25 per cent; one fifth attributed to longer intervals | MEASURED | Serpell Report (1983), para 6.51, as recorded in [research-pricing-report-43](research-pricing-report-43.md) |
| London Underground 2009 and S stock | Heavy-maintenance interval against service experience | 762,000 km extended to 1.25-1.5 million km | STATED | Dobell, "TfL's work on rolling stock cost optimisation", *Rail Engineer*, 15 February 2024 `[LITERATURE:https://www.railengineer.co.uk/tfls-work-on-rolling-stock-cost-optimisation/]` |
| Steam locomotive boiler | Fuel penalty at scale thickness | 1.0 per cent at 1/64 inch, 3.9 per cent at 1/16 inch, 6.2 per cent at 1/16 inch high-iron | STATED, fuel only | US DOE, Steam Tip Sheet 7 `[LITERATURE:https://www.energy.gov/sites/prod/files/2014/05/f16/steam7_surfaces.pdf]` |
| London County Council tramcar | Complete overhaul interval and duration at Charlton | 2 years, 13 days | MEASURED | LCC works description, as recorded in [wear-report-road-tram](wear-report-road-tram.md) |
| Metrolink T68 | Mid-life refurbishment interval | 12 years, 1,609,344 km | MEASURED | Metrolink 2004 refurbishment, as recorded in [wear-report-road-tram](wear-report-road-tram.md) |

The metro result is the only measured rail cost-age relationship read, and it says the effect is
negligible. The Serpell figures are a four-year period cost increase, not an age effect, and they
include interval changes and efficiency losses; they set the high end of the rail range, not the
point. No source read measures a locomotive, carriage or wagon maintenance cost against distance
since overhaul. The steam boiler figure is fuel only and is removed at the washout, which is a
routine event, not the general overhaul.

## The arithmetic

For a deterioration rate `r` and an applied cycle `T`:

```
M = (1 + r)^T
```

Worked examples:

- Narrow-body jet: `1.035^6 = 1.23`.
- Modern bus at 220,000 km and 52,500 km a year: `1.04^4.2 = 1.18`.
- Class 47 at a seven-year overhaul: `1.02^7 = 1.15`.
- Mk 1 carriage at the applied two-year interval: `1.025^2 = 1.05`; at the ten-year renovation
  the same rate gives `1.28`.
- Steam locomotive at a three-year general overhaul: `1.08^3 = 1.26`.

The life-average charge is `(1 + M) / 2`. At the engine's 3.0 default it is 2.00 times the base;
at 1.23 it is 1.12; at 1.05 it is 1.03.

## What the evidence will not support

- **The 3.0 default.** No source read reports a tripling of maintenance cost within an overhaul
  cycle. The highest measured annual rate is the 8.0 per cent government-aircraft figure, which
  would need fourteen years to reach 3.0.
- **A uniform 1.2-1.5 across classes.** The measured rates span 0.7 to 8.0 per cent a year, and
  the applied cycles span 1 to 18 years. A single range cannot represent both.
- **The FTA 1.48 and 1.70 as M.** They are ratios of marginal-year cost to a ten-year mean, they
  include fuel and discrete component work, and they cover the last years of a twelve- or
  fourteen-year life rather than an overhaul cycle.
- **Fuel figures as maintenance multiples.** Boiler scale, hull fouling and engine deterioration
  measure fuel burn; fuel is charged through `config/fuel.tab` and `fuel_per_km`.
- **Subclass differentiation within rail from measurement.** No rail source read gives a
  per-subclass cost-age curve. The differences in the table below are engineering judgement
  applied to the class rate; they are not measured.
- **End-of-life multiples without cycle scaling.** A 1.5 end-of-life multiple over twelve years
  is 1.07 over four years at the same annual rate.

## Relation to the 2026-11-29 values

The earlier pass proposed one range per mode: rail 1.2-1.5, ships and road 1.3-1.5, aircraft
1.2-1.5, default 3.0. Tested against the evidence and the applied cycles, the rail range is above
the applied short cycles except for steam; the ship range is above the whole total-OPEX premium
of a 20-year-old vessel; the road range is an end-of-life figure, not a four-year cycle; the
aircraft range brackets the 1.12-1.36 points but puts its low end above the light and piston
types; and the 3.0 default has no support at all.

## Recommended values

The cycle column is the cycle in years used to compute M. It is the cycle the `.dat` files set,
except for ships built before 1976, where the measured four-year special-survey interval replaces
the applied five years; the CSV notes state the difference. The M columns are the recommended
`max_running_cost / runningcost` ratio at the end of that cycle. All rows assume
`availability_decay_start_km = 0`. The source for each point value is the matching row in the
measured-evidence tables above and the `source_title` column of the CSV; the "Move" column names
the source that would replace the estimate.

### Rail

| Subclass | Era | Cycle (yr) | M low | M point | M high | Grade | Move |
|---|---|---|---|---|---|---|---|
| Steam, express passenger | 1900-1968 | 3 | 1.19 | **1.26** | 1.37 | ESTIMATE, rung 4 | A running-shed repair cost book by mileage since general overhaul (TNA AN 88/108; NRM works job cards) |
| Steam, mixed traffic | 1900-1968 | 3 | 1.19 | **1.26** | 1.37 | ESTIMATE, rung 4 | The same |
| Steam, heavy freight | 1900-1968 | 2.5 | 1.18 | **1.24** | 1.30 | ESTIMATE, rung 4 | The same, for a freight class |
| Steam, shunting and industrial | 1900-1968 | 4 | 1.17 | **1.26** | 1.36 | ESTIMATE, rung 5 | A shunting-shed repair book |
| Narrow gauge, steam | 1900-1968 | 4 | 1.17 | **1.26** | 1.36 | ESTIMATE, rung 5 | A narrow-gauge works record |
| Diesel, pre-1960 | 1945-1960 | 5 | 1.10 | **1.22** | 1.34 | ESTIMATE, rung 4 | A class repair cost series for an early diesel (TNA COAL 101/164) |
| Diesel, 1960-1990 | 1960-1990 | 7 | 1.07 | **1.23** | 1.41 | ESTIMATE, rung 3 | The BR or AAR running-repair series by mileage since works overhaul |
| Diesel, modern | 1990-2026 | 7 | 1.07 | **1.15** | 1.32 | ESTIMATE, rung 3 | An operator's R&M cost per km by mileage since overhaul |
| Electric locomotive | all | 7 | 1.07 | **1.15** | 1.32 | ESTIMATE, rung 3 | A depot repair cost series for an electric class |
| Multiple unit, first generation | 1900-1960 | 8 | 1.13 | **1.22** | 1.37 | ESTIMATE, rung 4 | A first-generation unit repair book |
| Multiple unit, BR era | 1960-1999 | 8 | 1.08 | **1.17** | 1.32 | ESTIMATE, rung 3 | The BR multiple-unit C6 instruction cards (TNA AN 112/89) |
| Multiple unit, modern | 2000-2026 | 8 | 1.06 | **1.13** | 1.27 | ESTIMATE, rung 2 | A modern fleet's R&M per 1,000 km by months since C6 |
| Carriage, Victorian | 1830-1900 | 6 | 1.13 | **1.19** | 1.27 | ESTIMATE, rung 5 | A pre-1900 carriage repair account |
| Carriage, Edwardian | 1900-1922 | 5 | 1.10 | **1.16** | 1.22 | ESTIMATE, rung 5 | A pre-grouping carriage repair account |
| Carriage, grouping | 1923-1947 | 3 | 1.06 | **1.09** | 1.12 | ESTIMATE, rung 4 | A grouping company carriage repair account |
| Carriage, Mk 1 and Mk 2 | 1951-1975 | 2 | 1.03 | **1.05** | 1.08 | ESTIMATE, rung 3 | A BR works job cost with the intervening running repairs, the missing event prices named in [research-pricing-report-44](research-pricing-report-44.md) |
| Carriage, Mk 3 and later | 1975-1990 | 4.5 | 1.05 | **1.09** | 1.14 | ESTIMATE, rung 3 | The same, for a Mk 3 C4 cycle |
| Carriage, modern | 1990-2026 | 2.6 | 1.02 | **1.04** | 1.07 | ESTIMATE, rung 2 | A modern carriage R&M series |
| Wagon, wooden | 1830-1920 | 6 | 1.09 | **1.16** | 1.27 | ESTIMATE, rung 5 | A wagon repair account before 1920 |
| Wagon, steel | 1920-1965 | 6 | 1.06 | **1.13** | 1.19 | ESTIMATE, rung 4 | TNA AN 112/25, unit cost of repair: wagons, 1965-1981 |
| Wagon, container and flat | 1965-2026 | 6 | 1.04 | **1.09** | 1.16 | ESTIMATE, rung 4 | A container-flat repair series |
| Wagon, hopper | 1965-2026 | 7 | 1.05 | **1.11** | 1.19 | ESTIMATE, rung 3 | The HAA General Repair job cost |
| Tram, horse | 1860-1900 | 2 | 1.02 | **1.04** | 1.06 | ESTIMATE, rung 5 | A tramcar repair account; the horse is a separate bio row |
| Tram, early electric | 1900-1950 | 2 | 1.03 | **1.05** | 1.08 | ESTIMATE, rung 4 | A works order at Charlton, Coplawhill or Kirkstall |
| Tram, modern light rail | 1990-2026 | 12 | 1.09 | **1.20** | 1.43 | ESTIMATE, rung 3 | A light-rail R&M series by km since mid-life refurbishment |

### Road

| Subclass | Era | Cycle (yr) | M low | M point | M high | Grade | Move |
|---|---|---|---|---|---|---|---|
| Bus, early petrol | 1900-1945 | 1 | 1.02 | **1.04** | 1.06 | ESTIMATE, rung 4 | A pre-1945 bus company's maintenance cost by dock |
| Bus, diesel | 1945-1990 | 2.3 | 1.05 | **1.09** | 1.14 | ESTIMATE, rung 3 | A UK operator's maintenance cost per mile by odometer range |
| Bus, modern | 1990-2026 | 4.2 | 1.09 | **1.18** | 1.30 | ESTIMATE, rung 3 | A modern fleet's R&M per mile by vehicle age, not annualised |
| Coach | all | 4 | 1.06 | **1.13** | 1.22 | ESTIMATE, rung 4 | A coach operator's R&M series |
| Lorry, rigid | all | 4 | 1.08 | **1.15** | 1.22 | ESTIMATE, rung 4 | ATRI R&M per mile by tractor age range |
| Lorry, articulated | 1950-2026 | 4 | 1.08 | **1.17** | 1.26 | ESTIMATE, rung 4 | The same, for articulated units |
| Van | all | 4 | 1.06 | **1.13** | 1.22 | ESTIMATE, rung 4 | A leasing company's SMR cost by age |
| Horse-drawn trailer and cart | 1750-1930 | 6 | 1.13 | **1.19** | 1.27 | ESTIMATE, rung 5 | A coachbuilder's repair account |

### Water

| Subclass | Era | Cycle (yr) | M low | M point | M high | Grade | Move |
|---|---|---|---|---|---|---|---|
| Coastal steamer | 1850-1950 | 4 | 1.08 | **1.13** | 1.17 | ESTIMATE, rung 4 | A drydock-to-drydock R&M series for one hull |
| Deep-sea steamer | 1850-1960 | 4 | 1.06 | **1.10** | 1.15 | ESTIMATE, rung 3 | The same, for a deep-sea steamer |
| Motor ship | 1920-2026 | 4 | 1.04 | **1.08** | 1.13 | ESTIMATE, rung 3 | The same, for a motor vessel |
| Sailing vessel | 1750-1920 | 4 | 1.06 | **1.10** | 1.15 | ESTIMATE, rung 5 | A sailing-ship repair account |
| Diesel ferry | 1930-2026 | 5 | 1.05 | **1.10** | 1.16 | ESTIMATE, rung 3 | The same, for a short-sea ferry |
| Fast craft and hovercraft | 1965-2026 | 3 | 1.05 | **1.09** | 1.14 | ESTIMATE, rung 4 | A fast-craft operator's R&M series |

### Air

| Subclass | Era | Cycle (yr) | M low | M point | M high | Grade | Move |
|---|---|---|---|---|---|---|---|
| Piston airliner | 1935-1960 | 4 | 1.08 | **1.17** | 1.26 | ESTIMATE, rung 4 | An operator's maintenance reserve by engine and airframe check |
| Large piston | 1945-1960 | 4 | 1.08 | **1.17** | 1.26 | ESTIMATE, rung 4 | The same |
| Turboprop | 1955-2026 | 5 | 1.10 | **1.19** | 1.28 | DERIVED | An IATA MCX cost-per-flight-hour series by fleet age |
| Narrow-body jet | 1963-2026 | 6 | 1.13 | **1.23** | 1.34 | DERIVED | The same |
| Wide-body jet | 1970-2026 | 9 | 1.20 | **1.36** | 1.55 | DERIVED | The same |
| Pre-1945 and light | 1910-2026 | 3 | 1.06 | **1.12** | 1.19 | ESTIMATE, rung 4 | A pre-1945 operator's maintenance account |

### Bio

**Horse**, 1750-1930, 7-year replacement interval: M = **1.00** (low 1.00, high 1.00), STATED. The
overhaul cost stands in for a new animal, so a wear ramp would charge the replacement twice.

## Per-vehicle overrides

The applied cycle differs from the class norm on the objects below. Each override is `ESTIMATE`:
the cycle is measured, the deterioration rate is the class rate. No source read gives a measured
per-vehicle M.

| Pakset object | Class | Cycle (yr) | M low | M point | M high | Basis |
|---|---|---|---|---|---|---|
| `BR-Class47` | Diesel locomotive | 7 | 1.07 | **1.15** | 1.23 | EWS seven-year major works, *Railway Gazette International*, 1 April 1998 |
| `BR-Class55` | Diesel locomotive | 5 | 1.05 | **1.10** | 1.16 | English Electric five-year contract, 1,130,000 km at 226,000 km a year |
| `BR-Class66` | Diesel locomotive | 18 | 1.13 | **1.31** | 1.70 | Measured 1.6 million km rebuild at 88,900 km a year |
| `BR-Class43` | Diesel locomotive | 2 | 1.02 | **1.04** | 1.06 | 252,000-mile D event at about 200,000 km a year |
| `br-158-front` (and centre, rear) | Multiple unit | 8 | 1.06 | **1.13** | 1.27 | Northern Trains 2023 Class 158/9 C6 notice |
| `Metrolink-T68A(Front)` | Tram | 12 | 1.09 | **1.20** | 1.43 | Metrolink 2004 mid-life refurbishment |
| `aec-regent-rt-3` | Bus | 4 | 1.08 | **1.13** | 1.26 | London Transport Aldenham four-year complete overhaul, *Commercial Motor*, 22 January 1965 |

## The 4-wheel carriages and the GNR Stirling 8-foot

The eight sections in `New/trains/4wheel-1870s.dat` have `runningcost` of 1 or 2 and an applied
ceiling of 1, 2 or 0, so the pair is flat. `GNR-Stirling8Foot` in
`New/trains/gnr-stirling-8foot.dat` has a re-based base of 12 and a ceiling of 16. A ceiling of
110 on those sections would be a ratio of 110, 55 or 7.86 to the base, which is not a maintenance
multiple and would charge that value at the overhaul distance. The applied values are in
[dat-pass-2026-11-30](dat-pass-2026-11-30.md).

## How to apply the table

The applied pass uses the second route below: `runningcost` is divided by `(1 + M) / 2`, and
`max_running_cost` is set so that the mean of the two fields is the pre-pass per-kilometre charge.
The target values are in [dat-pass-2026-11-30](dat-pass-2026-11-30.md).

1. Decide whether `runningcost` is the as-new charge or the life-average charge. If it remains
   the measured life-average, set `max_running_cost = runningcost` (M = 1) or divide
   `runningcost` by `(1 + M) / 2`; otherwise the ramp overcharges by that factor.
2. Write `max_running_cost = round(M × runningcost)`. Where `runningcost` is below 5, either
   accept the nearest representable multiple or rebase `runningcost` and `fixed_cost` together.
3. Keep `availability_decay_start_km = 0` for the values in this table. A later start shortens
   the ramp and steepens its slope.
4. Recompute M when the overhaul interval changes: `M = (1 + r)^T` with the class rate in the
   CSV `basis` column.

## Open questions

- Does a heavy overhaul restore the per-kilometre maintenance cost to the as-new level? No source
  read measures the residual. The engine assumes full restoration.
- Is the 8.0 per cent government-aircraft rate a better fit for the piston and turboprop
  subclasses than the 3.5 per cent commercial rate? The full article is needed.
- Do UK bus and lorry operators hold maintenance cost per mile by odometer range? No such series
  was found; the FTA and ATRI data are US.

## Sources

1. Dixon, Matthew C., *The Maintenance Costs of Aging Aircraft: Insights from Commercial Aviation*, RAND Corporation, MG-486-AF, 2006. https://www.rand.org/pubs/monographs/MG486.html
2. Ross, Nicholas J., "Maintenance Cost Growth in Aging Aircraft: Analysis of a New DHS Dataset", *Defense Acquisition Research Journal* 101 (2022). https://www.waru.edu/library/darj/arj-101/arj-101-ross (HTTP 403; abstract read)
3. Federal Transit Administration, *Useful Life of Transit Buses and Vans*, Report FTA VA-26-7229-07.1, 2007. https://www.transitwiki.org/TransitWiki/images/6/64/Useful_Life_of_Buses.pdf
4. Boudart, Jesse, and Figliozzi, Miguel, "A Study of the Key Variables Affecting Bus Replacement Age Decisions and Total Costs", *Transportation Research Record* 2274 (2012). https://web.cecs.pdx.edu/~maf/Journals/2012_A_Model_and_Study_of_the_Key_Variables_Affecting_Bus_Replacement_Age_and_Lifecycle_Costs.pdf
5. California Air Resources Board, *Appendix G: Literature Review on Transit Bus Maintenance Cost*, 2020. https://ww2.arb.ca.gov/sites/default/files/2020-06/Appendix%20G%20Literature%20Review%20on%20Transit%20Bus%20Maintenance%20Cost.pdf
6. American Transportation Research Institute, *An Analysis of the Operational Costs of Trucking: 2026 Update*, 2026. https://truckingresearch.org/wp-content/uploads/2026/09/ATRI-Operational-Costs-of-Trucking-07-2026.pdf
7. Belesis, Nicholas D., Kampouris, Christos G., and Fousteris, Andreas E., "Vessels' operating expenses: A key variable on companies' strategic decisions", *Corporate & Business Strategy Review* 5(2), 2024, 102-117. https://doi.org/10.22495/cbsrv5i2art9
8. Moore Maritime Index, *MMI Brochure 2026*. https://www.moore-greece.gr/wp-content/uploads/sites/11/2026/10/MMI-Brochure-2026-Final.pdf
9. Brage-Ardao, Ruben, Graham, Daniel J., and Anderson, Richard J., "Determinants of rolling stock maintenance cost in metros", *Proceedings of the Institution of Mechanical Engineers, Part F* 230(6), 2016, 1487-1495. https://doi.org/10.1177/0954409715614047
10. Office of Rail and Road and Steer Davies Gleave, *Understanding the Rolling Stock Costs of UK TOCs*, January 2015. https://www.orr.gov.uk/sites/default/files/om/understanding-the-rolling-stock-costs-of-uk-tocs.pdf
11. Dobell, Malcolm, "TfL's work on rolling stock cost optimisation", *Rail Engineer*, 15 February 2024. https://www.railengineer.co.uk/tfls-work-on-rolling-stock-cost-optimisation/
12. Oceanix, *The Hidden Fuel Penalty of Hull Fouling: Data from 400 Vessels*, 2026. https://website.oceanix.cloud/resource/hull-fouling-fuel-penalty
13. US Department of Energy, *Energy Tips: STEAM*, Steam Tip Sheet 7, 2014. https://www.energy.gov/sites/prod/files/2014/05/f16/steam7_surfaces.pdf
14. Serpell Report, *Railway Finances*, 1983, para 6.51, as recorded in [research-pricing-report-43](research-pricing-report-43.md).
15. Bond, Paper 520, *Journal of the Institution of Locomotive Engineers* 43 (1953), Table IV, as recorded in [wear-report-rail-locomotives](wear-report-rail-locomotives.md).
16. *Commercial Motor*, 17 January 1936, p. 50, and 22 January 1965, p. 59, as recorded in [research-pricing-report-31](research-pricing-report-31.md).
