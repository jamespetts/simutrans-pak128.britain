---
status: draft
verified: New ex-15 working tree, 2026-11-30 (uncommitted); simutrans-extended ex-15 working tree
  2026-11-30; external sources read 2026-11-30
---
# Powered rail traction availability: a time budget by class

**Covers**: the share of active service time for which a diesel locomotive, electric locomotive,
multiple unit or tram is fit for revenue traffic, computed as a time budget by class, and the rows
in [wear-rail-traction-availability-rows.csv](wear-rail-traction-availability-rows.csv). The field
definition is in [evidence-standards](../evidence-standards.md) and
[engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls); the schedules
are in [routine maintenance](wear-report-routine-maintenance.md),
[overhaul duration](wear-report-overhaul-duration.md),
[rail locomotives](wear-report-rail-locomotives.md) and
[rail multiple units, carriages and wagons](wear-report-rail-mu-carriages-wagons.md). Steam
locomotives are outside this file.

**Terms.** *Availability* is active service hours divided by active service hours plus downtime
hours, expressed as a percentage. *Active service hours* are the hours a vehicle would spend in
revenue traffic if it were always fit; the engine's `active_service_time` excludes depot storage,
layover, maintenance and overhaul (`vehicle_t::get_maintenance_duration`). *Downtime* is every hour
in that service window the vehicle cannot take traffic: preparation, examinations, overhauls,
unscheduled repair, and waiting for spares or a workshop place. *Calendar availability* is
(365 − whole days unavailable) ÷ 365, reported separately because it is a different denominator.
A *class* is a group of like vehicles inside a waytype and traction type that share the maintenance
regime, duty, era and technology; a *type* is the whole traction group (for example every diesel
locomotive). *Duty* is the annual distance and the mean end-to-end speed that together set the hours
in traffic. *Hours in traffic* are annual kilometres divided by mean end-to-end speed; they are the
real-world counterpart of the engine's active service time. An *examination ladder* is the ordered
set of inspections from the first depot-level examination to the works overhaul. An *exclusive
count* is the number of times one rung of a ladder is held in a year after deducting the occasions
on which a longer rung is held instead. A *works overhaul* is the heavy event that strips the
vehicle. A *rung* is the estimation-protocol level from 1 (measured) to 5 (analogical prior) in
[wear-research-brief](wear-research-brief.md). Grades follow [claim-tags](../claim-tags.md).

## 1. What the applied values are, and why they are not this quantity

Every powered rail vehicle in the tree carries `starting_availability` = `minimum_availability` =
100, the engine default (read from `New/trains`, `New/trams` and `New/london-underground` on
2026-11-30). The 2026-11-30 pass had applied one number per traction type — 85 for every diesel and
electric locomotive, 88 for every multiple unit, 90 for every tram — as recorded in
[dat-pass-2026-11-30](dat-pass-2026-11-30.md). Those numbers are not in the tree on 2026-11-30.
[evidence-standards](../evidence-standards.md) records that pass as the worked failure of the
standard and requires a value that does not measure the field quantity to be withdrawn, so the
tree now carries the default until a class value exists.

The type values came from fleet counts and guarantees, not from a time budget:

- the Class 22 figure of "over 85%", a mature-life fleet statement;
- the Class 17 whole-life figure of 60%, a defective class;
- the Class 47 single-date count of 25% out of traffic in October 1965;
- the Class 66 contractual guarantee of 95%;
- the London Underground C69/C77 spare ratio of 12.3%, which is the peak-fleet margin;
- a bus spare ratio, for trams.

None measures the share of active service time lost to maintenance, and §6 below sets out the
arithmetic of the difference. A default of 100 is also not this quantity: it says that no
maintenance is ever charged against service time, which no operator achieved.

## 2. Method

**Duty.** Each class has a duty: annual kilometres `K`, mean end-to-end speed `v`, and therefore
hours in traffic `H = K ÷ v`. `H` is the active service hours a year. The average service per
calendar day is `h_s = H ÷ 365`.

**Ladder counting.** Rungs are counted inside one works cycle, because the works overhaul resets
the ladder. For a cycle of `Y` days and a rung at interval `t`, the rung is held `Y ÷ t` times, of
which the occasions on which the next longer rung is held are deducted. A rung longer than the
cycle does not occur. The count is then divided by `Y ÷ 365` to give events a year.

**Duration to lost service hours.** An event shorter than a day costs its own length in service
hours, because it occupies part of a working day. An event of a day or more costs
`days × h_s`, because the vehicle would have worked only `h_s` hours on each of those days.
Multiplying a multi-day overhaul by 24 would overstate the loss whenever `h_s` is below 24.

**Waiting.** Waiting for spares or a workshop place is charged at 10 per cent of examination and
overhaul time, and not on preparation or a daily check. Ten per cent is an ESTIMATE: no source read
gives a waiting percentage for a British depot.

**Formula.** `availability = 100 × H ÷ (H + L)`, where `L` is the sum of examination, overhaul,
preparation, repair and waiting hours. The four component tables in §4 give every input, its
source and its grade; §5 gives the arithmetic.

**What the method does not assume.** It does not assume that an idle vehicle is available, that a
spare is fit, or that a guarantee is an outturn. It does assume that the examination durations and
failure rates in §4 are representative; those are the two weakest inputs, and §8 gives the effect
of changing them.

## 3. Class table

The share is of the waytype and traction type named in the header. Member counts are `.dat`
sections in `New/trains`, `New/trams` and `New/london-underground` on 2026-11-30. A class over a
quarter of its type carries the regime evidence stated beneath the table; none exceeds a half.

| Code | Class | Era | Duty and technology | Members or matching rule | n | Share | Value |
|---|---|---|---|---|---:|---:|---:|
| **Diesel locomotive** (40 sections) | | | | | | | |
| D1 | Type 1 diesel, shunting and light mixed | 1949-1990 | 10,000 km/yr, 8 km/h; 298-746 kW; diesel-electric | power ≤ 746 kW: 09, 15, 16, 17, 20, 10800 | 6 | 15.0% | 82 |
| D2 | Type 2 diesel, light main-line | 1957-1975 | 60,000 km/yr, 55 km/h; 820-1,097 kW | power 747-1,118 kW: 21, 24, 25, 26, 27, 28, 29, 30, 31 | 9 | 22.5% | UNAVAILABLE |
| D3 | Type 3 diesel, main-line mixed | 1958-1990 | 81,000 km/yr, 70 km/h; 1,156-1,490 kW | power 1,119-1,491 kW: 10000, SR CC, 33, 35, 37, 40, 28-2 | 7 | 17.5% | 81 |
| D4a | Type 4 diesel, pilot-scheme express | 1958-1962 | 90,000 km/yr, 70 km/h; 1,492-1,692 kW | power 1,492-2,237 kW built before 1960: 41, 42 | 2 | 5.0% | UNAVAILABLE |
| D4b | Type 4 diesel, main-line express and mixed | 1960-1990 | 113,000 km/yr, 80 km/h; 1,678-2,025 kW | 43, 43Rear, 45, 47, 50, 52 | 6 | 15.0% | 84 |
| D5 | Type 5 diesel, heavy main-line | 1961-1990 | 150,000 km/yr, 70 km/h; 2,300-3,000 kW | 55, 56, 58, 60, 62 | 5 | 12.5% | 87 |
| D6 | Type 4 diesel, modern | 1997-2026 | 120,000 km/yr, 70 km/h; 2,050-2,200 kW | 57, 67 | 2 | 5.0% | UNAVAILABLE |
| D7 | Type 5 diesel, modern heavy freight | 1998-2026 | 88,900 km/yr, 60 km/h; 2,385-2,800 kW | 66, 68, 70 | 3 | 7.5% | UNAVAILABLE |
| **Electric locomotive** (24 sections) | | | | | | | |
| EL1 | DC electric locomotive, heavy rail | 1905-1996 | 60,000 km/yr, 50 km/h; 480-2,060 kW; third rail and 1,500 V DC overhead | ES1, EF1, EE1, EM1, EM2, SR CC, 71, 73 | 8 | 33.3% | UNAVAILABLE |
| EL2 | DC electric locomotive, London Underground | 1890-1938 | 60,000 km/yr, 40 km/h; 85-890 kW | the six electric locomotives in `New/london-underground`: 1890TubeStockLoco, 1900TubeLoco, DistrictElectricLoco, MetBTHLoco, MetCamelbackLoco, Metropolitan-Vickers | 6 | 25.0% | UNAVAILABLE |
| EL3 | AC electric locomotive, tap-changer and mercury-arc | 1959-1988 | 176,000 km/yr, 90 km/h; 2,240-3,010 kW | 81, 83, 85, 86 | 4 | 16.7% | 87 |
| EL4 | AC electric locomotive, thyristor, express | 1973-2026 | 274,000 km/yr, 100 km/h; 3,730-5,040 kW | 87, 89, 90, 91, 92, 88 | 6 | 25.0% | 90 |
| **Diesel multiple unit** (156 sections, powered and trailer) | | | | | | | |
| MU1 | First-generation DMU | 1933-1959 | 100,000 km/yr, 45 km/h; mechanical transmission, underfloor engine | every diesel MU file with `intro_year` before 1960 | 41 | 26.3% | 87 |
| MU2 | BR-era DMU | 1960-1999 | 131,000 km/yr, 55 km/h; mechanical transmission, C4 cycle | every diesel MU file with `intro_year` 1960-1999 | 58 | 37.2% | 90 |
| MU3 | Modern DMU and bi-mode | 2000-2026 | 161,000 km/yr, 80 km/h; hydraulic/mechanical, C4/C6 and 950-day heavy | every diesel MU file with `intro_year` 2000 or later | 57 | 36.5% | 87 |
| **Electric multiple unit** (528 sections, powered and trailer) | | | | | | | |
| MU4 | First-generation EMU | 1893-1959 | 100,000 km/yr, 45 km/h; DC resistance control | every electric MU file with `intro_year` before 1960 outside `New/london-underground` | 98 | 18.6% | 89 |
| MU5 | BR-era EMU | 1960-1999 | 131,000 km/yr, 55 km/h; AC and DC, C4 cycle | every electric MU file 1960-1999 outside `New/london-underground` | 124 | 23.5% | 92 |
| MU6 | Modern EMU | 2000-2026 | 161,000 km/yr, 100 km/h; IGBT, 10-day and 50-day exams | every electric MU file 2000 or later outside `New/london-underground` | 164 | 31.1% | 86 |
| MU7 | Tube and metro stock | 1898-2026 | 120,000 km/yr, 35 km/h; LU, DLR and Tyne & Wear | every file in `New/london-underground` with passenger stock, plus `tyne-wear-cl994.dat` | 142 | 26.9% | UNAVAILABLE |
| **Tram** (89 sections; horse trams excluded) | | | | | | | |
| TR1 | Steam tram | 1875-1890 | 30,000 km/yr, 12 km/h; vertical boiler, single engine | `engine_type=steam` on `tram_track`: kitson-standard-1/2/3, merryweather-standard-1/2, wilkinson-engine | 6 | 6.7% | 65 |
| TR2 | Early electric tram, works-overhaul regime | 1885-1949 | 48,000 km/yr, 14 km/h; DC resistance control, 500-600 V | electric trams with `intro_year` before 1950 | 29 | 32.6% | 95 |
| TR3 | Electric tram, 1950-1989 | 1950-1989 | 48,000 km/yr, 14 km/h; DC resistance control and cam control | electric trams introduced 1950-1989: Blackpool Centenary, Coronation, Jubilee and Progress Twin, Sheffield-Roberts | 5 | 5.6% | UNAVAILABLE |
| TR4 | Modern light rail | 1990-2026 | 90,000 km/yr, 30 km/h; chopper/IGBT, condition monitoring, 12-year refurbishment | every electric tram or LRV introduced 1990 or later: Metrolink, Supertram, Croydon, Edinburgh, NET, Blackpool Millennium | 42 | 47.2% | 89 |

**Era and duty mapping.** The diesel classes divide on the power band first, because the power
band fixes the maintenance regime: a Type 1 shunter runs a four-weekly time ladder while a Type 4
main-line locomotive runs an hours ladder to a seven-year works overhaul. The era then divides only
where the regime changed inside one band: Type 4 splits at 1960 (pilot-scheme diesel-hydraulics
against the 1960s diesel-electrics) and again at 1990 (Classes 57 and 67, no published regime), and
Type 5 splits at 1990 (the 1960s heavy main-line classes against the Class 66 generation). Types 1
to 3 have no post-1990 member in the pakset, so their era is the design era. The electric classes
divide on current system and control technology, which is also the express/freight and duty split:
EL1 and EL2 are DC machines on low duties, EL3 is the early AC mixed-traffic fleet, and EL4 is the
high-duty AC express fleet, which includes the Class 92 freight and mixed-traffic locomotive. No
class is a single-duty freight fleet, so an express/freight split inside EL4 would leave a class of
one object.

**Regime evidence for classes over a quarter.** D2 shares the Type 2 power band and the 1955-62
pilot-scheme designs, but no ladder or works interval was found for any member, so the class has no
value. EL1 shares DC traction, resistance control and a pre-1960 works regime, but no examination
ladder was found. EL2 shares LU practice, which publishes no periodicity. MU1, MU2 and MU3 divide
at the 1960 and 2000 regime changes: 14/42/84-day examinations with a two-year works visit before
1960; the C4 coded repair from 1960; the 10-day and 50-day examinations with a 950-day heavy from
2000. MU6 shares the modern EMU regime; its 31.1 per cent share is the largest EMU class because
the pakset models many modern EMU families with six to eleven car sections each. MU7 shares LU
practice. TR2 shares the annual Ministry examination and the two-yearly complete overhaul
documented at LCC Charlton; TR4 shares condition monitoring and a 12-year mid-life refurbishment.

## 4. Component evidence

### 4.1 Diesel locomotives

| Class | Ladder (interval, duration) | Works overhaul | Repairs | Duty |
|---|---|---|---|---|
| D1 | A 28 d / 8 h; B 121.7 d / 16 h; C 365 d / 24 h; D 730 d / 48 h, from the Class 08/09 time ladder (Canton 1991) | 4 yr, 24.3 d (the E rung) | 10 a year, 12 h each | 10,000 km, 8 km/h |
| D3 | A 55 h / 4 h; B 275 h / 8 h; C 825 h / 16 h; D 1,650 h / 48 h, from the Class 37 TOPS ladder (Canton 1991) | 2.75 yr, 24.3 d (Hansard 1996) | 10 a year, 12 h | 81,000 km, 70 km/h (TRB SR180) |
| D4b | A 55 h / 4 h; B 275 h / 8 h; C 825 h / 16 h; D 1,650 h / 48 h; E 4,950 h / 120 h; F 9,900 h / 24.3 d, from the Class 47 TOPS ladder | F is the works event at 7 yr (EWS 1998), 24.3 d | 10 a year, 12 h | 113,000 km, 80 km/h (TRB SR180) |
| D5 | A 60 h / 4 h; B 300 h / 8 h; C 1,200 h / 16 h; D 3,600 h / 48 h; E 7,200 h / 168 h, from the Class 56 TOPS ladder | 5 yr, 24.3 d (Class 55 English Electric contract) | 8 a year, 12 h | 150,000 km, 70 km/h |

Sources: the Cardiff Canton depot paper of 5 February 1991, the 1977 Transport Research Board report
SR180 and the 1996 Hansard answer, all transcribed in
[report 40](research-pricing-report-40.md) §1.7; the Class 47 seven-year overhaul in *Railway
Gazette International*, 1 April 1998, in [rail locomotives](wear-report-rail-locomotives.md) §1.
Examination durations are ESTIMATEs at rung 3: no source read gives the time allowed for a British
locomotive A-F examination. The 24.3-day works duration is the applied `overhaul_month_tenths` 0.8
and has no direct evidence ([overhaul duration](wear-report-overhaul-duration.md) §5).

Cross-check, D4b. SR180 gives Class 47 maintenance labour at 1,240 hours a locomotive-year, of
which 300 is cleaning. The technical labour, 940 hours, divided by the 278 elapsed hours this
budget charges implies 3.4 fitters working concurrently, which is a plausible depot gang. If only
two fitters worked, elapsed downtime would be 470 hours and availability 75 per cent; if four,
235 hours and 86 per cent. The component budget therefore sits inside the range the measured
labour figure allows.

### 4.2 Electric locomotives

| Class | Ladder | Works overhaul | Repairs | Duty |
|---|---|---|---|---|
| EL3 | 14 d / 4 h; 42 d / 8 h; 84 d / 16 h; 168 d / 40 h; 365 d / 80 h (TRB SR180) | 2.75 yr, 24.3 d (Hansard 1996) | 6 a year, 10 h | 176,000 km, 90 km/h (Class 86, SR180) |
| EL4 | the same five rungs | 2.75 yr, 24.3 d | 6 a year, 10 h | 274,000 km, 100 km/h (Class 87, SR180) |

The ladder is stated at source: "electric exams 14/42/84/168 days + annual", from SR180 via
[report 40](research-pricing-report-40.md) §1.7. Cross-check, EL4: SR180 gives Class 87
maintenance labour at 500 hours a locomotive-year, 150 of them cleaning. The 350 technical hours
divided by the 320 hours this budget charges is 1.1 fitters, lower than a diesel gang and consistent
with the lighter work on an electric locomotive.

### 4.3 Multiple units

| Class | Ladder | Heavy event | Repairs | Duty |
|---|---|---|---|---|
| MU1 | 14 d / 3 h; 42 d / 8 h; 84 d / 16 h (Hornsey, late 1970s) | 2 yr, 12 d (first-generation works visit) | 12 a year, 10 h | 100,000 km, 45 km/h |
| MU2 | 14 d / 3 h; 42 d / 8 h (Hornsey 2011 gives 4,200 miles) | C4, 4 yr, 15 d (Class 150 325,000 miles) | 10 a year, 10 h | 131,000 km, 55 km/h |
| MU3 | 10 d / 4 h; 50 d / 24 h (IET) | 950 d, 20 d (C6X plus C4) | 8 a year, 10 h | 161,000 km, 80 km/h |
| MU4 | as MU1 | 2 yr, 12 d | 6 a year, 10 h | 100,000 km, 45 km/h |
| MU5 | as MU2 | C4, 4 yr, 15 d | 5 a year, 10 h | 131,000 km, 55 km/h |
| MU6 | as MU3 | 950 d, 20 d | 6 a year, 10 h | 161,000 km, 100 km/h |

Sources: the Hornsey first-generation regime and the IET 10-day and 50-day examinations with the
950-day heavy in [report 40](research-pricing-report-40.md) §1.7; the C4 mileages (Class 150
325,000, Class 153/156 350,000) in the same section; the C4 and C6X durations in
[overhaul duration](wear-report-overhaul-duration.md) §2. The annual distances are the measured
revisions in [mean-annual-distance](../vehicle-cost/mean-annual-distance.md): 131,000 km for
1960-1999 and 161,000 km for 2000 onwards.

### 4.4 Trams

| Class | Scheduled work | Preparation and disposal | Heavy event | Repairs | Duty |
|---|---|---|---|---|---|
| TR1 | weekly boiler washout, 6 h, 52 a year | 2.5 h a day on 312 days | 2 yr, 13 d | 24 a year, 8 h | 30,000 km, 12 km/h |
| TR2 | annual Ministry examination, 8 h | none separately; cars cleaned in the depot outside service (assumed) | 2 yr, 13 d | 12 a year, 8 h | 48,000 km, 14 km/h |
| TR4 | 30-day inspection, 8 h; pre-service check 0.5 h on 360 days | included in the pre-service check | 12 yr, 30 d | 6 a year, 12 h | 90,000 km, 30 km/h |

Sources: LCC Charlton, "every car has to be examined annually and certified to the Ministry of
Transport ... a complete overhaul, occupying about thirteen days, every second year"
`[LITERATURE:https://greenwichindustrialhistory.blogspot.com/2014/04/charlton-tram-depot.html]`;
the Metrolink 12-year mid-life refurbishment and the 1930-31 municipal duty of 46,200 km in
[report 47](research-pricing-report-47.md); the modern 90,000 km duty in
[mean-annual-distance](../vehicle-cost/mean-annual-distance.md). The steam tram has no measured
regime: the weekly washout is the locomotive figure from
[routine maintenance](wear-report-routine-maintenance.md) §1 applied to a tram engine, and the
2.5-hour preparation and disposal is an ESTIMATE. TR1 is therefore rung 4.

## 5. Computed availability

### 5.1 Worked example, D4b (Type 4 diesel, Class 47 ladder)

`K` 113,000 km, `v` 80 km/h, so `H` = 1,412 hours and `h_s` = 3.87 hours a day.

| Rung | Interval | Held a cycle | Deduct longer | Held a year | Duration | Service hours |
|---|---:|---:|---:|---:|---:|---:|
| A | 14.2 d | 179.8 | 36.0 | 20.55 | 4 h | 82.2 |
| B | 71.1 d | 36.0 | 12.0 | 3.42 | 8 h | 27.4 |
| C | 213.2 d | 12.0 | 6.0 | 0.86 | 16 h | 13.7 |
| D | 426.4 d | 6.0 | 2.0 | 0.57 | 48 h | 4.4 |
| E | 1,279.1 d | 2.0 | 1.0 | 0.14 | 120 h | 2.8 |
| F (works) | 2,558.2 d | 1.0 | 1.0 | 0.14 | 24.3 d | 13.4 |

Examinations 130.4 h; repairs 10 × 12 = 120.0 h; waiting 0.10 × (130.4 + 13.4) = 14.4 h.
`L` = 278.3 h. `availability = 100 × 1,412 ÷ (1,412 + 278.3) = 83.5 per cent`. Calendar: 11.0
whole days unavailable — the multi-day examinations and the works visit, the repair days and the
waiting days — so (365 − 11.0) ÷ 365 = 97.0 per cent of the calendar. The sub-day examinations
shorten working days without removing them, which is why the active-service figure is the lower of
the two. The difference is the point: the engine charges downtime against service time, not
against the calendar.

### 5.2 Results

`H`, `h_s` and the five components are hours a year; `A` is the active-service figure and `cal` the
calendar figure. The range is the corner test in §8.

| Code | Class | H | h_s | Exam | Works | Prep | Repair | Wait | L | A | cal | Range |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| D1 | Type 1 diesel | 1,250 | 3.42 | 115.7 | 20.8 | 0 | 120.0 | 13.7 | 270.2 | **82.2** | 96.5 | 75-89 |
| D3 | Type 3 diesel | 1,157 | 3.17 | 103.1 | 28.0 | 0 | 120.0 | 13.1 | 264.3 | **81.4** | 95.9 | 73-89 |
| D4b | Type 4 diesel | 1,412 | 3.87 | 130.4 | 13.4 | 0 | 120.0 | 14.4 | 278.3 | **83.5** | 97.0 | 76-91 |
| D5 | Type 5 diesel | 2,143 | 5.87 | 183.7 | 28.5 | 0 | 96.0 | 21.2 | 329.5 | **86.7** | 97.0 | 81-92 |
| EL3 | AC electric, tap-changer | 1,956 | 5.36 | 160.9 | 47.3 | 0 | 60.0 | 20.8 | 289.0 | **87.1** | 95.5 | 83-91 |
| EL4 | AC electric, thyristor | 2,740 | 7.51 | 169.6 | 66.3 | 0 | 60.0 | 23.6 | 319.6 | **89.6** | 95.5 | 86-93 |
| MU1 | First-generation DMU | 2,222 | 6.09 | 148.4 | 36.5 | 0 | 120.0 | 18.5 | 323.5 | **87.3** | 96.8 | 83-92 |
| MU2 | BR-era DMU | 2,382 | 6.53 | 119.7 | 24.5 | 0 | 100.0 | 14.4 | 258.6 | **90.2** | 97.7 | 85-94 |
| MU3 | Modern DMU | 2,012 | 5.51 | 154.9 | 42.4 | 0 | 80.0 | 19.7 | 297.1 | **87.1** | 94.9 | 81-89 |
| MU4 | First-generation EMU | 2,222 | 6.09 | 148.4 | 36.5 | 0 | 60.0 | 18.5 | 263.5 | **89.4** | 97.5 | 87-94 |
| MU5 | BR-era EMU | 2,382 | 6.53 | 119.7 | 24.5 | 0 | 50.0 | 14.4 | 208.6 | **91.9** | 98.2 | 88-95 |
| MU6 | Modern EMU | 1,610 | 4.41 | 147.3 | 33.9 | 0 | 60.0 | 18.1 | 259.4 | **86.1** | 95.1 | 80-88 |
| TR1 | Steam tram | 2,500 | 6.85 | 0 | 44.5 | 1,092.0 | 192.0 | 35.7 | 1,364.2 | **64.7** | 95.6 | 60-70 |
| TR2 | Early electric tram | 3,429 | 9.39 | 4.0 | 61.1 | 0 | 96.0 | 6.5 | 167.6 | **95.3** | 97.0 | 93-97 |
| TR4 | Modern light rail | 3,000 | 8.22 | 96.7 | 20.5 | 180.0 | 72.0 | 11.7 | 380.9 | **88.7** | 98.4 | 86-91 |

The eight classes without a value are D2, D4a, D6, D7, EL1, EL2, MU7 and TR3; §9 gives the route
for each.

The calendar figures subtract whole days unavailable, not every downtime hour, because a four-hour
examination shortens a working day without removing it. Subtracting every downtime hour from 8,760
instead gives 96.8 per cent for D4b against the 97.0 per cent reported, and the two conventions
differ by under a point for every class except TR1. For TR1 the preparation is spread across 312
working days, so the literal subtraction gives (8,760 − 1,364) ÷ 8,760 = 84.4 per cent while the
car is available for part of every one of those days: 95.6 per cent. The `.dat` field takes the
active-service figure in every case, never the calendar figure.

## 6. Why fleet figures are not availability

Four arithmetic differences separate a fleet count from this quantity.

1. **Denominator.** A fleet count divides by fleet size; availability divides by service hours.
   The Class 47 October 1965 figure of 25 per cent out of traffic is 100 out of 402 locomotives,
   including locomotives stored, awaiting works and under light repair. It says nothing about how
   long each was out.
2. **Idle vehicles.** A fleet count treats an idle locomotive as available. A locomotive working
   1,412 hours a year is idle 84 per cent of the calendar, and a fleet standing in a siding for
   lack of traffic counts as fully available.
3. **Spares.** A spare ratio is the margin above peak requirement. The C69/C77 figure of 12.3 per
   cent means 35 trains were provided for 31 required; it does not mean 87.7 per cent of service
   hours were fit.
4. **Guarantees.** The Class 66 95 per cent is a specification the manufacturer contracted to, and
   the Class 60 requirement records that 95 per cent was "far higher than any locomotive to have
   been operated by British Rail at that time". A guarantee is a floor written before service.

The measured fleet figures remain useful as a bracket. D4b at 83.5 lies inside the 75-85 band the
Class 47 and Class 22 statements supply; D3 at 81.4 lies inside the same band; D1 at 82.2 is above
the Class 17 whole-life figure of 60, which is a defective class. None of those statements was used
as an input.

## 7. Recommended values

**Applied 2026-11-30.** The points below include the works visit. The `.dat` field excludes it,
because the engine charges it separately through `overhaul_month_tenths`, so the applied value nets
out the `Works` column of the table in section 5.2; the netted value for each class is in
`wear-availability-targets.csv` and the record is
[dat-pass-2026-11-30](dat-pass-2026-11-30.md).

The proposed `starting_availability` and `minimum_availability` for each valued class, with the
class scope and share:

| Code | Class | Value | Grade | Rung | Tree now, and the withdrawn type value |
|---|---|---:|---|---:|---|
| D1 | Type 1 diesel, shunting, 6/40 (15.0%) | 82 | DERIVED | 3 | 100; withdrawn type value 85 on 6 objects |
| D3 | Type 3 diesel, 7/40 (17.5%) | 81 | DERIVED | 3 | 100; withdrawn type value 85 on 7 objects |
| D4b | Type 4 diesel, 1960-90, 6/40 (15.0%) | 84 | DERIVED | 3 | 100; withdrawn type value 85 on 6 objects |
| D5 | Type 5 diesel, 1961-90, 5/40 (12.5%) | 87 | DERIVED | 3 | 100; withdrawn type value 85 on 5 objects |
| EL3 | AC electric, tap-changer, 4/24 (16.7%) | 87 | DERIVED | 3 | 100; withdrawn type value 85 on 4 objects |
| EL4 | AC electric, thyristor, 6/24 (25.0%) | 90 | DERIVED | 3 | 100; withdrawn type value 85 on 6 objects |
| MU1 | First-generation DMU, 41/156 (26.3%) | 87 | DERIVED | 3 | 100; withdrawn type value 88 on 41 objects |
| MU2 | BR-era DMU, 58/156 (37.2%) | 90 | DERIVED | 3 | 100; withdrawn type value 88 on 58 objects |
| MU3 | Modern DMU, 57/156 (36.5%) | 87 | DERIVED | 3 | 100; withdrawn type value 88 on 57 objects |
| MU4 | First-generation EMU, 98/528 (18.6%) | 89 | DERIVED | 3 | 100; withdrawn type value 88 on 98 objects |
| MU5 | BR-era EMU, 124/528 (23.5%) | 92 | DERIVED | 3 | 100; withdrawn type value 88 on 124 objects |
| MU6 | Modern EMU, 164/528 (31.1%) | 86 | DERIVED | 3 | 100; withdrawn type value 88 on 164 objects |
| TR1 | Steam tram, 6/89 (6.7%) | 65 | ESTIMATE | 4 | 100; withdrawn type value 90 on 6 objects |
| TR2 | Early electric tram, 29/89 (32.6%) | 95 | DERIVED | 3 | 100; withdrawn type value 90 on 29 objects |
| TR4 | Modern light rail, 42/89 (47.2%) | 89 | DERIVED | 3 | 100; withdrawn type value 90 on 42 objects |

The eight unvalued classes keep the engine default of 100 until a value exists; a class with
no time budget must not inherit another class's number. The classes now covering more than a
quarter of their type carry their regime evidence in §3; TR4 at 47.2 per cent is the largest and
is defended by a single post-1990 regime.

The register's columns predate the target schema in [evidence-standards](../evidence-standards.md).
It therefore carries the class name in `subclass`, the scope and share at the start of `basis`, and
the share again in `notes`. A target file derived from it must add `class_scope`, `class_share`,
`conversion` and `status` as separate columns before `validate_evidence.py` and
`dat_pass.py --require-evidence` are run.

## 8. What would move each row

The range column in §5.2 is the corner test: examination durations at half and at one and a half
times, and the repair rate at half and at twice the point. Both are ESTIMATEs. The rows move as
follows.

| Code | Most sensitive to | Effect |
|---|---|---|
| D1, D3, D4b | repair rate | Halving or doubling the 10 repairs a year moves D4b from 86.6 to 78.0, D3 from 85.0 to 75.1 and D1 from 85.6 to 76.2; the examination durations move each by about 2 |
| D5 | repair rate | 8 repairs a year; doubling them moves the value from 86.7 down to 83.4 |
| EL3, EL4 | overhaul duration and repair rate | the 24.3-day works has no direct evidence; a 12-day works adds about 1 point to each |
| MU1-MU6 | examination duration | the 14-day and 10-day rungs dominate; halving their duration adds 2 to 4 points |
| TR1 | preparation and disposal | 1.5 h a day gives 70.4 per cent and 3.5 h gives 59.9 per cent, so the 2.5-hour assumption is worth 10 points |
| TR2 | repair rate | the annual examination and the 13-day overhaul are small terms; doubling repairs costs 2.5 points |
| TR4 | examination duration and the pre-service check | the 30-day inspection is an ESTIMATE; removing the 0.5-hour daily check adds 5 points |

A measured British locomotive examination time-card, a depot delay return, or a failure rate per
1,000 km would replace the two weakest inputs. The routes are in §9.

## 9. Access limit and what remains unavailable

**Access.** The built-in `websearch` returned HTTP 402 (no credits) on every query, as recorded in
[wear-report-bunkering](wear-report-bunkering.md) §Access. Evidence came from documents already
cited in the knowledge base, re-read at source where reachable, and from direct fetches of the
Hansard page and the Charlton tram-depot page. No general search was available, so a negative
result here is an access result, not a finding that the source does not exist.

| Class | Sought | Route |
|---|---|---|
| D2 Type 2 diesel | A-F ladder and works interval for Classes 21-31 | Kew COAL 101/164 (NCB 1957) and AN 112/89 (BREL 1966 charge schedules) |
| D4a Type 4 pre-1960 | Works interval for Classes 41 and 42 | The same two files; class records at the National Railway Museum |
| D6 Type 4 modern | Examination and rebuild regime for Classes 57 and 67 | The class maintenance schedules held by the operators; no published figure |
| D7 Type 5 modern | First depot-level examination interval for Classes 66, 68, 70 | An operator's maintenance schedule; the 1.6 million km rebuild is known, the exam rung is not |
| EL1 DC electric | Examination ladder for DC locomotives | A Southern Region or LNER electric-locomotive maintenance instruction |
| EL2 LU electric locomotive | Examination ladder | London Transport Museum, the 1934 *Overhaul of Underground Rolling Stock* (LTM 36370) |
| MU7 Tube and metro | Examination ladder and heavy interval | Transport for London 2011 gives "a two year programme every nine years" and no periodicity; LTM 36370 is the route |
| TR3 Electric tram 1950-89 | Post-1950 works time and examination interval | Municipal tramways committee minutes and depot records (Glasgow, Sheffield, Blackpool, Leeds); do not re-search the web sources in [negative-findings](negative-findings.md) |

## 10. Open questions

- Should the engine carry a separate examination-duration field, so that the routine-maintenance
  interval and its time cost can both be set? The availability figure currently absorbs the
  examination duration, which the engine charges again through its own depot visit.
- Is the engine's `active_service_time` accumulated while a convoy waits at an intermediate stop?
  If it is, the hours-in-traffic denominator should include station dwell, and every value here
  would rise by 2-4 points.
- Should the works duration for diesel and electric locomotives be split from the single 24.3-day
  default? No direct evidence exists, and it is the largest single term for EL3 and EL4.

## Sources

- Hansard, HC Deb 11 March 1996 vol. 273, *Railways (Rolling Stock Maintenance)*, read at
  https://hansard.parliament.uk/Commons/1996-03-11/debates/3523c0ba-a67a-4c8e-bb28-bb2605561e75/Railways(RollingStockMaintenance).
- Cardiff Canton depot paper, 5 February 1991, L&CI archive, Appendix 2, transcribed in
  [report 40](research-pricing-report-40.md) §1.7.
- Transport Research Board, report SR180 (Calder, Brush), 1976-77, transcribed in
  [report 40](research-pricing-report-40.md) §1.7.
- *Railway Gazette International*, "EWS workhorses will deliver savings", 1 April 1998, in
  [rail locomotives](wear-report-rail-locomotives.md).
- *Modern Railways*, 27 December 2018, "Maintaining the bi-modes", on the IET 10-day, 50-day and
  950-day events, via [report 40](research-pricing-report-40.md) §1.7.
- *Wonders of World Engineering*, part 32, "The Overhaul of Tramcars", quoted at
  https://greenwichindustrialhistory.blogspot.com/2014/04/charlton-tram-depot.html.
- [report 47](research-pricing-report-47.md) on the Metrolink refurbishment and the 1930-31
  municipal duty.
- [routine maintenance](wear-report-routine-maintenance.md),
  [overhaul duration](wear-report-overhaul-duration.md),
  [rail locomotives](wear-report-rail-locomotives.md),
  [rail multiple units, carriages and wagons](wear-report-rail-mu-carriages-wagons.md),
  [mean-annual-distance](../vehicle-cost/mean-annual-distance.md).
- Applied `.dat` values: `New/trains`, `New/trams`, `New/london-underground`, working tree,
  2026-11-30.

**Theory-of-mind audit.** Performed. It checked that every term with a special meaning is defined
before first use ("class", "type", "duty", "hours in traffic", "exclusive count", "calendar
availability"), that every definite reference has an antecedent in the text, that the class shares
name their denominator, and that no statement depends on having watched this session. It found
three faults, all corrected before writing: "the ladder" was used before the term was defined, the
D4b cross-check named a fitter count without saying what it divided, and the calendar figure was
described as a subtraction of service hours from 8,760, which mixes units.
