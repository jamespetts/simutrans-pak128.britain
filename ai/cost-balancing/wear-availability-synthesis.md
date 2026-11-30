---
status: draft
verified: New ex-15 working tree, 2026-11-30; the ten area reports read 2026-11-30
---
# Availability synthesis

**Covers**: the class values from the ten availability area reports, the interpolated values for
classes with no measurement, the age-curve method, the engine mapping and the remaining gaps. The
area reports hold the evidence, the component budgets and the class tables; this document is the
single class-by-class view for review. The values were applied to the `.dat` files on 2026-11-30;
the record of the pass, including the works-overhaul netting that moves every budget-sourced value,
is [dat-pass-2026-11-30](dat-pass-2026-11-30.md).

**Terms.** **Availability** is the share of active service time for which a vehicle is fit for
revenue traffic; the engine's definition is in
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls). A **class** is a
group of like vehicles within a waytype and traction type, as defined in
[evidence-standards](../evidence-standards.md#what-a-class-is). **Measured**, **derived**,
**interpolated**, **inherited** and **extrapolated** are the method hierarchy in the same document.
The **anchor** is the life stage a value represents. **Confidence** is high for measured, medium for
derived, low for interpolated and very low for inherited or extrapolated.

## The applied values, and the works-overhaul netting

**The applied values are now per object.** The class points in this document are the anchors. On
2026-11-30 the class values were rebuilt as a per-object target: each object's value is the class
budget scaled by its own annual distance, duty and era, with the formula in the row's basis. The
pass, its formulas and the 435 filled sections are in
[availability-differentiated-pass-2026-11-30](availability-differentiated-pass-2026-11-30.md) and
[availability-differentiation-research](availability-differentiation-research.md). The class points
below remain the research record; they are not the applied `.dat` values.

The values in this document are the reports' class points, which include the scheduled works
overhaul in the downtime. The `.dat` field must exclude it, because the engine charges that overhaul
separately through `overhaul_month_tenths`; the convention is settled in
[evidence-standards](../evidence-standards.md) under "Overhaul double counting". The class value is
therefore

```
applied = 100 × A / (A + D − W)
```

where `W` is the works component that each report states separately: the overhaul column `O` for
steam, `Works` for rail traction, `works` for carriages, the four-yearly special survey for ships,
the heavy overhaul for London Underground and the body overhaul for the Blackpool trams. Aircraft are
applied whole, because the user directed on 2026-11-30 that a C check is routine work and the
overhaul is a major check.

Netting raises every budget-sourced value: steam by 0.9 to 4.9 points, rail traction by 0.3 to 2.4,
carriages by 2.5 to 5.6, ships by −0.5 to +2.4, London Underground by 0 to 1, and the Blackpool
trams by 2. The interpolated rows move with their anchors by the mean anchor movement. The applied
value for every class, with its grade, method, confidence, scope and share, is in
`wear-availability-targets.csv`; the class points in this document remain the research record.

## The reports

| Area | Report | Classes | Valued | `UNAVAILABLE` |
|---|---|---|---:|---:|
| Steam locomotive | [wear-steam-availability-research](wear-steam-availability-research.md) | 21 | 21 | 0 |
| Road | [wear-road-availability-research](wear-road-availability-research.md) | 19 | 3 | 16 |
| Rail traction | [wear-rail-traction-availability-research](wear-rail-traction-availability-research.md) | 23 | 15 | 8 |
| Rail carriages and wagons | [wear-rail-unpowered-availability-research](wear-rail-unpowered-availability-research.md) | 29 | 6 | 23 |
| Ships and canal craft | [wear-ship-availability-research](wear-ship-availability-research.md) | 26 | 24 | 2 |
| Aircraft and airships | [wear-aircraft-availability-research](wear-aircraft-availability-research.md) | 9 | 6 | 3 |
| Horse and human-powered | [wear-bio-availability-research](wear-bio-availability-research.md) | 12 | 4 | 8 |
| Modern diesel | [wear-modern-diesel-availability-research](wear-modern-diesel-availability-research.md) | 13 | 3 | 10 |
| 1950-1989 trams | [wear-tram-1950-1989-availability-research](wear-tram-1950-1989-availability-research.md) | 3 | 2 | 1 |
| Underground stock | [wear-underground-availability-research](wear-underground-availability-research.md) | 20 | 8 | 12 |

## The values that carry evidence

These are the class values the reports support from measured, stated or derived evidence. They are
reproduced here for review; the report holds the arithmetic.

### Steam locomotive

All 21 classes are ESTIMATE rung 3-4, anchored mid-life, from time budgets. The points: LNER A4 61.6,
GWR Castle 57.5, LMS Princess Royal 58.6, GWR Saint 44.6, SR Merchant Navy 63.5, BR Standard 8P
64.1, GWR Hall 54.7, LMS Black Five 52.1, GWR 4300 45.6, BR Standard 5MT 60.9, GWR 28xx 52.6, LMS 8F
58.2, WD Austerity 2-8-0 66.5, BR Standard 9F 63.1, GWR 850 55.5, LMS Jinty 3F 62.9, GWR Pannier
62.9, Hunslet quarry tank 53.1, Ffestiniog Double Fairlie 52.8, Manning Wardle 2-6-2T 57.2, Garrett
NGG16 62.2.

### Road

| Class | Share | Value | Grade | Anchor |
|---|---:|---:|---|---|
| London-type diesel bus, 1947-1986 | 8.2% | 89 | ESTIMATE | new to mid-life |
| BRS-type rigid lorry, 1945-1960 | 5.9% | 87 | ESTIMATE | new to mid-life |
| Rigid lorry, pre-1945 | 8.6% | 94 | ESTIMATE rung 5 | new to mid-life |

A US age pair exists for transit buses: AC Transit, age 1 at 88 per cent and age 4 at 82 per cent,
same fleet and period. The direct curve is `A(age) = 90 − 2.0 × age`, or `89 − 1.7 × age` on the
service-day basis. It is a low-confidence analogue for the UK classes and is not applied; the file is
[wear-road-bio-curves-research](wear-road-bio-curves-research.md).

### Rail traction

| Class | Value | Grade | Anchor |
|---|---:|---|---|
| D1 Type 1 diesel | 82 | DERIVED | mid-life |
| D3 Type 3 diesel | 81 | DERIVED | mid-life |
| D4b Type 4 diesel | 84 | DERIVED | mid-life |
| D5 Type 5 diesel | 87 | DERIVED | mid-life |
| EL3 AC electric | 87 | DERIVED | mid-life |
| EL4 AC electric thyristor | 90 | DERIVED | mid-life |
| MU1 first-generation DMU | 87 | DERIVED | mid-life |
| MU2 BR-era DMU | 90 | DERIVED | mid-life |
| MU3 modern DMU | 87 | DERIVED | mid-life |
| MU4 first-generation EMU | 89 | DERIVED | mid-life |
| MU5 BR-era EMU | 92 | DERIVED | mid-life |
| MU6 modern EMU | 86 | DERIVED | mid-life |
| TR1 steam tram | 65 | ESTIMATE | mid-life |
| TR2 early electric tram | 95 | DERIVED | mid-life |
| TR4 modern light rail | 89 | ESTIMATE | mid-life |

The electric-specific pass found one measured tram return: the Metrolink M5000 at 88.5 per cent
fleet-share availability over the two 12-month periods to February and May 2021, both pandemic years
on a fleet aged 0-13, against a 90 per cent contract target; the 2026 figure is "over 90 per cent"
peak availability. It is a fleet-share measure, not a time budget, and gives a flat pair rather than
a slope. The BR-era electric locomotive and EMU classes remain `UNAVAILABLE`; the general escalation
on BRB annual reports and the motive-power surveys is running. The file is
[wear-electric-availability-research](wear-electric-availability-research.md).

The escalation completed: BR stock-and-under-repair returns give electric locomotive availability at
nine dates from 1956 to March 1961, with a pre-AC mean of **EL1 90.7 per cent**, and EMU availability
at five dates from 1959 to March 1961, with a mean of **MU4 92.5 per cent**. The returns do not split
DC from AC or build, so EL2-EL4, MU5 and MU6 remain `UNAVAILABLE`; the 1961 points are AC
commissioning flux. The returns include works overhauls, so the values are not applied until the
overhaul double-count convention in [evidence-standards](../evidence-standards.md) is settled. The
file is [wear-electric-era-escalation](wear-electric-era-escalation.md).

### Rail carriages and wagons

| Class | Value | Grade | Anchor |
|---|---:|---|---|
| Grouping GWR main-line carriage | 94.5 | ESTIMATE | mid-life |
| Mk 1/2 main-line carriage | 92.6 | ESTIMATE | mid-life |
| Mk 1/2 suburban carriage | 92.4 | ESTIMATE | mid-life |
| Mk 1/2 catering and sleeping | 91.3 | ESTIMATE | mid-life |
| Mk 3/4 main-line carriage | 92.4 | ESTIMATE | mid-life |
| Steel open and mineral wagon | 93.3 | ESTIMATE | mid-life |

The BR 1966 coded-repair schedule gives three carriage age bands: 92.0 at ages 1-14, 94.3 at 15-24
and 95.0 at 25-30, ESTIMATE rung 3. The planned works fall with age, but the unscheduled-repair slope
is unmeasured, so the sign of the curve is not determined; the flat class values remain the cycle
averages. Steam has no availability age curve; the wagon seven-year General Repair has no duration.
The file is [wear-steam-unpowered-curves-research](wear-steam-unpowered-curves-research.md).

### Ships and canal craft

The 24 valued classes run from the passenger liner at 87 to the motor cargo ship 1976-2026 at 97.
The other points: deep-sea cargo steamer 94, coastal passenger steamer 92, coastal cargo steamer
92-93, sailing vessel 92, diesel ferry 89-92, river steamer 92, narrowboat 92-94, wide barge 93, keel
93, wherry 93, dumb barge 93-94, tug 93.

The 2020 Bulkers Newcastlemax series gives a within-cycle pair of 99.7/98.1 (average 98.9) and a
lifetime donor slope of -0.10 points a year, cross-class and very low confidence. The observed
downtime is a step at the five-year special survey, not a ramp, so the split is an ESTIMATE rung 5.
The file is [wear-ship-aircraft-curves-research](wear-ship-aircraft-curves-research.md).

### Aircraft and airships

| Class | Value | Grade | Anchor |
|---|---:|---|---|
| Piston airliner | 90.8 | ESTIMATE | mid-life |
| Large piston | 87.6 | ESTIMATE | mid-life |
| Turboprop | 94.6 | ESTIMATE | mid-life |
| Narrow-body jet, first generation | 93.8 | ESTIMATE | mid-life |
| Narrow-body jet, modern | 98.1 | DERIVED | mid-life |
| Wide-body jet | 94.6 | ESTIMATE | mid-life |

The budgets keep the base (C or A) check in the field and net only the heavy check, the D or
structural visit, because the user directed on 2026-11-30 that the overhaul is a major works event
and a C check is routine. The revision, its arithmetic and the IATA corroboration of the modern
value are in [wear-aircraft-availability-research](wear-aircraft-availability-research.md) section
10. The piston classes net nothing, because no source read gives a multi-year airframe visit for a
1930s to 1950s piston airliner.

No fitable aircraft curve exists: the three A380 points are dispatch reliability at age 0-1, fleet
availability at age about 8 and operational reliability as a career average over ages 0-14, which are
different measures; the RAND cost bands are a separate measure with no conversion to downtime. The
general escalation found dispatch reliability flat at 99.4-99.6 for Avianca from ages 5.3 to 7.3 and
rising from 96.3 to 99.4 for the 787 from type age 0.2 to 6.3, which is type maturity; DTIC
ADA275701 has no availability measure. The aircraft class values remain time budgets at an unstated
age, with no minimum below the starting value. The files are
[wear-ship-aircraft-curves-research](wear-ship-aircraft-curves-research.md) and
[wear-aircraft-age-escalation](wear-aircraft-age-escalation.md).

### Horse and human-powered

| Class | Value | Grade | Anchor |
|---|---:|---|---|
| Heavy draught horse | 96.4 | ESTIMATE rung 5 | mid-life |
| Stage-coach horse | 95.7 | ESTIMATE rung 5 | mid-life |
| Tram horse | 95.1 | ESTIMATE rung 5 | mid-life |
| Canal boat horse | 96.5 | ESTIMATE rung 5 | mid-life |

### Modern diesel and the curve

Class 59/0 99.8 MEASURED, 1986-1996; Class 66 92 STATED, 1998-2014/2023; Class 47 EWS 65 STATED,
1996-2007; Class 50 84 STATED guarantee. The age curves are in
[wear-diesel-availability-curves](wear-diesel-availability-curves.md) and the general method in
[wear-availability-curves](wear-availability-curves.md). The Class 66 overhaul interval was corrected
to 21,027 game km (1.6 million historical km, 18 years) on 2026-11-30; the within-cycle pair is
95/93, not the 95/94 that the pre-correction 11.8-year interval gave.

### Underground

U6 1959/62 stock 88, U7 1967 stock 89, U8 1973 stock 90, U10 1992 stock 90, U11 1995/96 stock 91,
U12 2009 stock 91, S4 A/C/D stock 89, S5 S stock 90; all ESTIMATE rung 3-4, mid-life. London
Underground's own published "availability" measure is **Lost Customer Hours**, the passenger time
lost to disruptions over two minutes; it is not the share of service time a train is fit, so it was
not used as the field value. The ARUC Schedules 9-11 for the 1995/96 stock contain no availability
target; the U11 time budget stands, with the contract route closed as a documented negative. The
electric report is [wear-electric-availability-research](wear-electric-availability-research.md).

### 1950-1989 trams

Blackpool traditional electric fleet 91, band 88-94, ESTIMATE rung 5. No measured figure; the value
is interpolated between the 1900-1950 electric class at 95 and the 1990-2026 class at 89, with a
component cross-check at 91.1.

The class is defined by service in the era and the **Rigby Road regime** — the overhaul and
examination practice of the Blackpool works and depot at Rigby Road — not by `intro_year` 1950-1989.
The intro-year rule excludes `Blackpool-Balloon` and `Blackpool-Brush`, the two most numerous
Blackpool types in service in the era, and the Glasgow Cunarder. The class table covers 7 of 89 tram
sections (7.9 per cent); the Glasgow Cunarder and Sheffield Roberts remain `UNAVAILABLE`.

## Interpolated values

The user has directed interpolation for classes with no measurement (2026-11-30). Every value in
this section is `ESTIMATE` rung 5, method `interpolated` or `extrapolated`, confidence low or very
low, and within the known range of its type or subtype unless the row states otherwise. The basis
names the classes and the age anchor.

### Road (range 87-94)

| Class | Value | Between | Anchor |
|---|---:|---|---|
| Provincial diesel double-deck bus | 88 | London diesel bus 89 and BRS lorry 87, at the 1945-1986 era | new to mid-life |
| Provincial diesel single-deck bus | 89 | London diesel bus 89 and the 1945-1986 era | new to mid-life |
| Early petrol double-deck bus | 87 | BRS lorry 87 and the early petrol era | new to mid-life |
| Early petrol single-deck bus | 88 | the same | new to mid-life |
| Modern double-deck bus | 92 | London diesel 89 and the modern curve | new to mid-life |
| Modern single-deck bus | 93 | the same | new to mid-life |
| Coach | 90 | bus and lorry range | new to mid-life |
| Trolleybus | 90 | bus and electric range | new to mid-life |
| Horse-drawn passenger | 90 | road range | mid-life |
| Rigid lorry 1961-2026 | 91 | BRS lorry 87 and pre-1945 lorry 94 | new to mid-life |
| Articulated lorry | 90 | rigid lorry range | new to mid-life |
| Van | 92 | rigid lorry range and the modern curve | new to mid-life |
| Motor trailer | 94 | upper road range; no engine | mid-life |
| Horse-drawn cart | 90 | road range | mid-life |
| Steam road wagon | 88 | lower road range | mid-life |

### Rail traction

| Class | Value | Between | Anchor |
|---|---:|---|---|
| D2 Type 2 diesel | 81 | D1 82 and D3 81, at the lower bound because the Type 2 is older and less reliable | new to mid-life |
| D4a pilot-scheme Type 4 | 81 | D3 81 and D4b 84, at the lower bound for the unreliable pilot diesels | new |
| D6 Class 57 | 82 | the rebuilt Class 47 at mid-life: D4b 84 less the rebuild penalty | mid-life |
| D6 Class 67 | 90 | the Class 66 92 less 2 for the 2023 interface fault | new to mid-life |
| D7 Class 66 | 92 | measured/stated | new to mid-life |
| D7 Class 68 | 93 | Class 66 92 and Class 59 99.8 | new |
| D7 Class 70 | 92 | Class 66 92, at the lower bound for the early cooling problems | new |
| EL1 DC electric locomotive | 87 | EL3 87 and EL4 90 | mid-life |
| EL2 Underground electric locomotive | 88 | Underground U6-U12 range 88-91, at the lower bound | mid-life |
| MU7 tube and metro stock | 89 | Underground U6-U12 88-91, central value | mid-life |
| TR3 1950-1989 electric tram | 91 | Blackpool traditional fleet 91, band 88-94 | mid-life |

### Rail carriages and wagons (range 91.3-94.5)

| Class | Value | Between | Anchor |
|---|---:|---|---|
| Victorian main-line carriage | 92 | the Victorian works stay range and the Mk 1/2 92.6 | mid-life |
| Victorian suburban | 92.5 | the same | mid-life |
| Victorian catering and sleeping | 92 | the same | mid-life |
| Edwardian main-line | 93 | the Victorian 92 and grouping 94.5 | mid-life |
| Edwardian suburban | 93.2 | the same | mid-life |
| Edwardian catering and sleeping | 92.5 | the same | mid-life |
| Grouping suburban | 94 | Grouping GWR 94.5 | mid-life |
| Grouping catering and sleeping | 93.5 | Grouping GWR 94.5 | mid-life |
| Mk 1/2 parcels | 92 | Mk 1/2 main-line 92.6 | mid-life |
| Mk 3/4 suburban | 92.4 | Mk 3/4 main-line 92.4 | mid-life |
| Mk 3/4 catering and sleeping | 91.5 | Mk 1/2 catering 91.3 and Mk 3/4 92.4 | mid-life |
| Modern main-line carriage | 93 | Mk 3/4 92.4 and the modern Intercity Express Programme (IET) overhaul | mid-life |
| Modern suburban | 93.5 | the same | mid-life |
| Wooden wagon | 92 | steel wagon 93.3, less the wooden body penalty | mid-life |
| Container and flat wagon | 94 | steel wagon 93.3, plus the container body advantage | mid-life |
| Hopper wagon | 93.5 | steel wagon 93.3 and the HAA cycle | mid-life |
| Tank wagon | 93 | steel wagon 93.3 | mid-life |
| Livestock wagon | 93 | steel wagon 93.3 | mid-life |
| Brake van | 94 | steel wagon 93.3 and the simpler body | mid-life |
| Parcel and milk wagon | 93 | steel wagon 93.3 | mid-life |

### Ships (range 87-97)

| Class | Value | Between | Anchor |
|---|---:|---|---|
| Fast craft | 92 | diesel ferry 89-92 and motor cargo 97 | mid-life |
| Hovercraft | 90 | diesel ferry 89-92, at the lower bound for the skirt and water-jet burden | mid-life |

### Aircraft (range 87.6-98.1)

| Class | Value | Between | Anchor |
|---|---:|---|---|
| Pre-1945 aircraft | 88 | piston airliner 90.8 and the lower piston band | mid-life |
| Light aircraft | 92 | piston 90.8 and turboprop 93.5 | mid-life |
| Airship | 58 | the component budget 45-71; a derived component estimate, not an aircraft interpolation | mid-life |

### Horse and human-powered (range 95.1-96.5)

| Class | Value | Between | Anchor |
|---|---:|---|---|
| Rail shunting horse | 96 | heavy draught 96.4 and tram horse 95.1 | mid-life |
| Narrow-gauge line horse | 96 | the same | mid-life |
| Pack horse | 95.5 | tram horse 95.1 and stage-coach 95.7 | mid-life |
| Pony | 95.2 | tram horse 95.1 | mid-life |
| Post boy | 95 | horse range lower bound; human analogue | mid-life |
| Livestock drover | 95 | the same | mid-life |
| Skiff wherry | 95 | the same | mid-life |
| Bicycle | 95 | the same | mid-life |
| Horse-drawn vehicles (stage coach, hackney cab, cart, wagon, narrowboat) | 90 | road range; the vehicle, not the horse | mid-life |

### Underground (range 88-91)

| Class | Value | Between | Anchor |
|---|---:|---|---|
| U1-U5 pre-1959 tube stock | 88 | U6 88 at the lower bound | mid-life |
| U9 1983 stock | 90 | U8 90 and U10 90 | mid-life |
| S1-S3 pre-1960 sub-surface stock | 88-89 | S4 89 | mid-life |
| M1, M2 Metropolitan/District stock | 88 | U6 88 and S4 89 | mid-life |
| L1 locomotives | 88 | the Underground range lower bound | mid-life |

## The engine mapping

Where a class has a fitted age curve, the engine takes the within-cycle pair:

| Field | Value |
|---|---|
| `starting_availability` | The curve at the cycle start, new or freshly overhauled |
| `minimum_availability` | The curve at the overhaul interval |
| `availability_decay_start_km` | 0, unless a flat period is measured |

Where no curve exists, the class value is used as the flat pair. The lifetime decline across
overhauls is not representable by the static descriptor; it is recorded as an engine gap in
[wear-availability-curves](wear-availability-curves.md).

For the diesel locomotive classes, the donor-slope within-cycle pairs are in
[wear-rail-urban-curves-research](wear-rail-urban-curves-research.md). No class in those groups has
two same-measure age points, so the pairs use the Class 47 slope for pre-1990 and the Class 66 slope
for post-1990; they are same-traction analogues, low or very low confidence, and the class value
remains the cycle average.

The diesel donor is **withdrawn** for electric locomotives, electric multiple units, Underground stock
and trams: a diesel regime has an engine, fuel system and exhaust, and the electric classes run a
different examination ladder. Their electric-specific flat values remain the class values. MU2 (DMU)
is a weak diesel-multiple-unit analogue and is not applied without a user direction.

## The gaps

- The road report records a convention question: service-day equivalents against the engine's
  elapsed-hour active service. The convention is settled: the field uses **service-day equivalents**,
  because a day off the road removes one service day, not twenty-four hours of service. The London
  bus 89 is therefore the applied value; the elapsed-hour variant, 87.0, is recorded in the road
  report as a rejected reading.
- Steam, road, multiple unit, carriage, wagon, ship, aircraft and bio have no age series; their
  values are time-budget averages at an unstated age.
- The availability time budgets and the BR stock-and-under-repair returns include the scheduled
  overhaul. The convention in [evidence-standards](../evidence-standards.md) excludes it from the
  availability field: the budget-sourced values are netted by the component each report states, and
  the three fleet measures that cannot be split (Class 47, Class 66, and the BR returns behind EL1
  and MU4) keep the measure with a double count below one point. The applied values are in
  [dat-pass-2026-11-30](dat-pass-2026-11-30.md).
- The only road age pair is the US AC Transit bus fleet (age 1 88 per cent, age 4 82 per cent); its
  curve is a low-confidence analogue, not a UK measurement. No horse or human availability age
  points exist; the sources give working-life anchors only.
- The airship has no aircraft analogue; its 58 is a component estimate at very low confidence.
- Fast craft and hovercraft have no measured downtime figure.
- The pre-1960 Underground stock, the 1983 stock, the DLR and Tyne & Wear have no time budget.
- The Class 59 and 69 are not modelled in the pakset; the 99.8 is an anchor, not an applied value.
- The Class 66 overhaul interval was corrected to 21,027 game km (1.6 million historical km,
  18 years) on 2026-11-30; the within-cycle pair is 95/93.

## Confidence

| Group | Confidence | Why |
|---|---|---|
| Steam, rail traction, rail unpowered, aircraft, Underground | low to medium | Component time budgets with assumed exam and works durations |
| Road (3 valued classes) | low | Fleet counts and one guarantee; the rest interpolated |
| Ships | low to medium | Survey intervals measured, durations assumed |
| Bio | very low | Sick days assumed; no stud return |
| Interpolated rows | low to very low | Between classes, at an anchor, not measured |
| Airship | very low | Component budget only |

## Sources

The ten area reports above, the evidence registers beside them, and
[wear-availability-curves](wear-availability-curves.md),
[wear-diesel-availability-curves](wear-diesel-availability-curves.md) and
[evidence-standards](../evidence-standards.md).
