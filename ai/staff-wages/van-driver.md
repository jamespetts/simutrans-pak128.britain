---
status: draft
verified: New ex-15 working tree, 2026-12-22 (staff hourly basis)
---
# Van driver grade: light goods vehicles and small minibuses

**Covers**: the `staff[20]` grade in `New/config/staff.tab`, the vehicles assigned to it, the
measured evidence for the rate, the reconstruction of its series, and the gaps. Read with
[../staff-wages](../staff-wages.md) for the grade register and the conversion, [reconstruction](reconstruction.md)
for the other series, [post-1980](post-1980.md) for the New Earnings Survey and ASHE sources,
[crew-complements](crew-complements.md) for the vehicle declarations, and
[../evidence-standards](../evidence-standards.md) for the field-quantity and class rules.

## 1. The field quantity

The grade pays a driver of a **light goods vehicle** or a **small minibus**. Its field quantity is
the annual gross pay of one such driver, full-time equivalent, in the year stated, in nominal
pounds. Gross pay means earnings before tax and National Insurance, including overtime, shift pay
and bonuses, and excluding employer on-costs. It is the quantity that the New Earnings Survey
(NES) and the Annual Survey of Hours and Earnings (ASHE) publish, and the quantity that
`staff.tab` stores: the file holds a game-month charge in Simucents built from the hourly wage
multiplied by the 6.4 game hours of a month on the revenue timescale, as
[work-hours](work-hours.md) and [reconstruction](reconstruction.md) section 1 set out.

A **light goods vehicle** here is a motor goods vehicle whose own unladen weight does not exceed
3.0 tonnes. **Unladen weight** is the weight of the vehicle with fuel, tools and body but without
its load or passengers. That is the boundary the NES used in its transport tables: the category
above it is "Heavy goods drivers (over 3 tons unladen weight)", and the category below it is
"Other goods drivers". `[LITERATURE:New Earnings Survey 1975, occupational classification, p.
A59]` The boundary is a weight boundary, not a modern licence category.

A **basic wage rate** is the rate for ordinary time before overtime, shift pay and bonuses. A
**labour cost** is the employer's total cost of employing the driver, including employer
National Insurance, holiday and sick pay and the other conditions of employment. Gross pay, the
field quantity, sits between the two: it includes the overtime and bonuses that the basic rate
excludes, and excludes the employer on-costs and conditions that the labour cost includes.
The distinction matters in section 4.2.

The **New Earnings Survey (NES)** is the official British earnings survey that ran to 1996; the
**Annual Survey of Hours and Earnings (ASHE)** is its successor from 1997. The **Standard
Occupational Classification (SOC)** is the ONS classification that assigns each occupation a
four-digit code; the code changed at the 1990, 2002, 2012 and 2021 revisions, and the van driver
code changed at the 2021 revision. `staff[20]` is the twentieth index in `config/staff.tab`;
`driver[20]=1` is the vehicle declaration that charges one person of that grade.

A **small minibus** here is a passenger vehicle with 9 to 16 passenger seats. That is the legal
definition of a minibus in the period: the Transport Act 1980, section 33, defines a "small
passenger-carrying vehicle" as one adapted to carry more than eight but not more than sixteen
passengers, and distinguishes it from a "large passenger-carrying vehicle" of more than sixteen.
`[LITERATURE:Transport Act 1980, s. 33(7)(bb), https://www.legislation.gov.uk/ukpga/1980/34]`
The pakset applies the grade only to minibuses introduced from 1971, when the light-van-derived
minibus enters the fleet; earlier 16-seat omnibuses are full-size vehicles of their era and keep
grade 5. The reason is in section 3.

## 2. Why the grade exists

Before this grade, every road driver in the pakset was grade 5, the tram/bus driver, at the NES
"bus and coach drivers" rate. That included the drivers of vans, light lorries and minibuses. The
grade split them off at the rate the evidence supports for a light vehicle driver.

The minibus half of the grade comes from the Exeter conversion of 1984. Devon General replaced
conventional buses in Exeter with 22 Ford Transit 16-seat minibuses in February 1984; in November
1984 the scheme had 46 drivers, with plans to grow to 38 vehicles and another 14 drivers. By the
time of White's 1992 review, total ridership had risen from about 14,000 to about 40,000 journeys
a day. `[LITERATURE:P. R. White, "Three Years' Experience of Bus Service Deregulation in Britain"
(1992), https://hdl.handle.net/2123/12181]`
`[LITERATURE:"The minibus route to successful services", Commercial Motor, 3 November 1984,
https://archive.commercialmotor.com/article/3rd-november-1984/67/the-minibus-route-to-successful-services]`

The saving was a new occupational grade, not a statutory qualification exemption. A minibus used
to carry passengers for hire or reward remained a public service vehicle, and its driver needed a
public service vehicle driver's licence. The Minister of State for Transport told the Commons on
14 November 1985 that vehicles adapted to carry more than eight passengers were buses, that those
carrying up to sixteen were treated as minibuses, and that only 6 per cent of minibuses were
public service vehicles whose drivers held a public service vehicle licence; the rest were
non-commercial. `[LITERATURE:Hansard, HC Deb 14 November 1985, vol. 86, cc. 263-4W,
https://api.parliament.uk/historic-hansard/written-answers/1985/nov/14/buses-and-coaches-drivers]`
The Exeter minibuses were commercial stage carriages, so their drivers were in the 6 per cent.
The saving came from the new "minibus driver" grade, from high unemployment outside the
south-east, and from the simpler vehicle, which widened the recruitment pool and supported more
flexible scheduling. `[LITERATURE:Ian Savage, "Deregulation and Privatization of Britain's Local
Bus Industry", Journal of Regulatory Economics 5 (1993), pp. 143-158,
https://faculty.wcas.northwestern.edu/ipsavage/415.pdf]` The legal 16-seat line explains why the
vehicle was a minibus; it did not by itself lower the driver's licence.

The measured minibus differentials are consistent in direction and size:

- **15 to 25 per cent lower labour costs**, the range Banister and Mackett drew from the
  post-deregulation evidence. `[LITERATURE:D. Banister and R. Mackett, "The minibus: theory and
  experience, and their implications", Transport Reviews 10(3) (1990), pp. 189-212,
  https://doi.org/10.1080/01441649008716755]`
- **Typically 20 per cent below the full-sized bus driver's wage rate**, White's summary.
  `[LITERATURE:White (1992), above]`
- **32 per cent for mini and 28 per cent for midi bus drivers after twelve months' service** at
  one case-study firm. `[LITERATURE:Loughborough University thesis, "The impact of deregulation on
  the UK bus industry at the level of the firm" (1992), table 7-3,
  https://dspace.lboro.ac.uk/2134/7446]`

The differential was a feature of the period immediately after deregulation, not a permanent
property of small vehicles. White later recorded that "much lower rates were often negotiated for 'minibus' drivers
(locally defined)" in the immediate post-deregulation phase, but that "in the longer-term, a
market-based wage will tend to reflect the local labour market rather than vehicle size as such,
and in Britain this regional variation is now much more noticeable than the vehicle size
component". `[LITERATURE:P. White, "Bus economics", in The Routledge Handbook of Transport
Economics (2017), accepted manuscript,
https://westminsterresearch.westminster.ac.uk/download/5a06e25bea9b573a76e47b14a0fcd33fba6c07e74a5dc17b6d63bb306613443f/104061/Tpt%20Econ%20Handbook%20PW%20chap%20v4.pdf]`
The pakset therefore does not hold a fixed 20 per cent; it follows the measured light-vehicle
series, which contains the 1980s differential and its later compression.

## 3. Class scope and vehicle assignment

The grade applies to two classes.

**Light goods vehicles.** A motor goods vehicle that carries a freight class and whose unladen
weight is 3.0 tonnes or less. This is the NES "other goods drivers" population. It covers the
pakset's petrol and diesel vans and light lorries, including their post, cool, livestock, bulk and
piece bodies, because the body does not change the driver's job.

**Small minibuses.** A passenger vehicle with 9 to 16 seats introduced in 1971 or later. This
covers the Ford Transit Mk1 minibus (16 seats, 1971-1988) and the Optare Alero (16 seats, 2001
onward). The Transit enters when the grade is 23-25 per cent below the bus driver (1971) and
leaves when it is 10 per cent below (1988). The Alero enters in 2001, when the measured van/bus
ratio is near parity, so its driver costs about the same as a bus driver until the ratio widens
again after 2002. That is the measured pay path, not a statement that minibus driving had become
as skilled as bus driving.

The following stay on grade 5, and the reason is recorded so that a later pass does not
re-open them by accident:

| Vehicle or group | Reason |
|---|---|
| Steam vans (Thornycroft, 1896) | The driver was a steam engineer, not a petrol van driver; the 1907 carman anchor is a horse goods driver, and the motor van series begins with the 1904 petrol Dennis. |
| Horse carts, wagons, pack horses, the post boy and the mail bicycle | These are not motor goods vehicles. Their drivers are carters, drovers or riders, and the pakset has no separate carter grade. |
| Scammell mechanical horse and its variants | A tractor unit with no freight class of its own; it pulls a trailer and its driver is a lorry driver. |
| Early 16-seat omnibuses (Milnes-Daimler, 1902 and 1904) and the 10-seat Daimler wagonette (1901) | Full-size passenger vehicles of their era. The minibus as a light-van-derived vehicle and as a separate job grade dates from the 1970s. |
| Buses and coaches over 16 seats, and lorries over 3.0 tonnes unladen | Grade 5, the tram/bus driver. |

The assignment is `driver[20]=1` in place of `driver[5]=1` on 71 objects in 22 files: 69 light
goods objects in 20 files, and the two minibuses. `[CODE New ex-15 working tree, 2026-12-03]` The
count of `driver[5]` objects falls from 693 to 622; the 71 are the only objects that move.

The light goods files are `austin-maestro-van`, `austin-morris-ea`, `austin-seven-van`,
`dennis-15cwt-van`, `dennis-30cwt-van-pneumatic`, `dennis-30cwt-van`, `ford-escort-van`,
`ford-transit-connect`, `ford-transit-mk1`, `ford-transit`, `leyland-daf-200`, `leyland-sherpa`,
`maudslay-van`, `morris-eight-van`, `morris-fg`, `morris-j4`, `morris-ld`, `morris-marina-van`,
`morris-minor-van` and `thornycroft-bt`. The minibus files are `ford-transit-mk1-minibus` and
`optare-alero`. All are in `New/bus/`.

## 4. Evidence and reconstruction

All values below are annual old pence before conversion to stored Simucents, unless a pound figure is
given. "Measured" means a published wage figure for the occupation; "derived" means a measured
figure multiplied by a measured ratio; "interpolated" means a value placed between two measured
anchors; "projection" means the 2026 real value carried forward with the general index.

### 4.1 The 1907 carman anchor

The Board of Trade railway enquiry for the last pay-week of October 1907 gives "carman and
drayman (one horse)" a rate of 22s 10d a week and average actual earnings of 24s 9d.
`[LITERATURE:Board of Trade, Report of an Enquiry ... VII. Railway Service in 1907 (Cd. 6053), in
the Fifteenth Abstract of Labour Statistics (Cd. 6514, 1913), pp. 128-129; recorded in
[evidence-1700-1913](evidence-1700-1913.md) section 3]` The rate is 274 old pence a week, or
14,248 old pence a year at 52 weeks. The general labourer in 1907 was £71.99 a year, or 27s 8d a
week; the carman was therefore 0.825 of the labourer. `[LITERATURE:McMahon, The Railway Clerks'
Association 1919-1939 (Open University, 1993), as recorded in [staff-wages](../staff-wages.md)]`

This is the earliest measured rate for a light goods vehicle driver in the evidence. It is a
horse vehicle, not a motor van, and the grade's documented series is therefore a **derived
back-series**, not a measured one, before 1904.

### 4.2 The NES anchors, 1979-1988

The NES Table 86 rows are the mean gross weekly earnings of full-time men on adult rates,
excluding those whose pay was affected by absence. "Other goods drivers" is the light goods
category, below the "heavy goods drivers (over 3 tons)" row. `[LITERATURE:ONS, New Earnings
Survey, Table 86, pages D7 (1979), D8 (1980), D11 (1982), D10 (1985) and D 86.5 (1988), in ONS
adhoc 005457, https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/adhocs/005457newearningssurveynesgrossweeklyandgrosshourlymeanandweeklyhoursforgreatbritainbyoccupationfortheyears1970to1996]`

| Year | NES page | Other goods drivers, £/week | Annual old pence | Bus and coach drivers, £/week | Ratio to bus driver |
|---:|---|---:|---:|---:|---:|
| 1979 | D7 | 78.30 | 977,184 | 93.10 | 0.841 |
| 1980 | D8 | 94.10 | 1,174,368 | 117.40 | 0.802 |
| 1982 | D11 | 112.80 | 1,407,744 | 143.60 | 0.786 |
| 1985 | D10 | 144.60 | 1,804,608 | 171.70 | 0.842 |
| 1988 | D 86.5 | 172.90 | 2,157,792 | 191.40 | 0.903 |

The 1980 value is 19.8 per cent below the bus driver, which matches the "typically 20 per cent"
minibus differential exactly. The 1988 value is 9.7 per cent below, because bus drivers' gross
earnings fell relative to other manual grades after deregulation while light goods drivers' gross
earnings continued to rise. `[LITERATURE:White (1992), above; White, "Bus economics" (2017),
above]` The two measurements are of different populations: the NES row is a national gross
earnings average, while the minibus figure is a locally negotiated basic rate and labour-cost
differential. The grade follows the gross earnings series because that is the quantity
`staff.tab` stores.

### 4.3 The ASHE anchors, 2002-2026

ASHE publishes annual gross pay for the four-digit occupation "Van drivers" (SOC 2000 and SOC
2010 code 8212) from 2002 to 2020, and for "Delivery drivers and couriers" (SOC 2020 code 8214)
from 2021. The SOC 2020 change disaggregated the old 8212 into 8214 and 8219 "Road transport
drivers n.e.c." (not elsewhere classified); 8214 is the successor that names "van driver" among
its job titles, and 8219 is the residual class of other transport drivers. `[LITERATURE:ONS, SOC 2020 Volume 1, table 6,
https://www.ons.gov.uk/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020/soc2020volume1structureanddescriptionsofunitgroups]`
The values are medians for all employee jobs, United Kingdom, from ASHE Table 14.7a.
`[LITERATURE:ONS, ASHE Table 14.7a, annual pay - gross, 2026 provisional,
https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14]`
`[LITERATURE:ONS, ASHE 4-digit occupational timeseries, 1999-2018, ONS adhoc 006334,
https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/adhocs/006334annualsurveyofhoursandearningsashegrossweeklyandgrossannual4digitoccupationaltimeseries]`

| Year | Code | Median annual pay, £ | Ratio to bus driver |
|---:|---|---:|---:|
| 2002 | 8212 Van drivers | 15,083 | 1.019 |
| 2006 | 8212 Van drivers | 16,276 | 0.894 |
| 2010 | 8212 Van drivers | 17,418 | 0.822 |
| 2015 | 8212 Van drivers | 17,825 | 0.776 |
| 2019 | 8212 Van drivers | 20,471 | 0.812 |
| 2020 | 8212 Van drivers | 20,450 | 0.808 |
| 2021 | 8214 Delivery drivers and couriers | 18,823 | 0.792 |
| 2026 | 8214 Delivery drivers and couriers | 25,695.90 | 0.757 |

The 2020 to 2021 step is a classification break, not a pay cut: the old van driver code was
split and the new code includes couriers and other delivery drivers. The grade's 2021-2026
values are **chained** at the 2020 level: each 8214 value is multiplied by 20,450 / 18,823 =
1.0864, so that 2021 equals 2020 and the later years carry the measured 8214 growth. The
resulting 2026 value is £27,916.97, which is 17.7 per cent below the bus driver. That sits
between the two successor codes' raw 2026 values (£25,695.90 for 8214 and £28,982.30 for 8219)
and within 2 per cent of an independent estimate that holds the measured 2020 van/bus ratio
(0.808) to the 2026 bus driver (£27,411.60). The chain assumes that the classification change is
a constant proportional level shift; that assumption is an estimate, not a measurement.

### 4.4 The reconstructed path

The series is derived from the general labourer at the labourer's anchor years from 1710 to 1968:
the multiple rises linearly from 0.825 at 1907 (the measured carman/labourer ratio) to 0.989 at
1979 (the measured "other goods drivers"/general labourers ratio, 78.30 / 79.20), and is held at
0.825 before 1907. The 1907 point is the measured carman rate. The series is measured at 1979-1988
and 2002-2020, interpolated at 1989-2001 (no separate van row was published; the SOC 90 and
1999-2001 ASHE tables combine vans and heavy goods), chained at 2021-2026, and projected at
2030-2050 with the general index in `config/prices.tab` (16,281 in 2026; 27,224 in 2050).

The 1911-1914 step downwards is the labourer series' basis join between annual earnings and a
weekly rate, which the derived van series inherits; it is not a pay cut in the source evidence.
The labourer section of [reconstruction](reconstruction.md) records the same join.

The resulting anchors are:

| Year | Annual old pence | Annual pounds | Status | Basis |
|---:|---:|---:|---|---|
| 1710 | 3,804 | 15.85 | derived | labourer × 0.825 |
| 1805 | 7,297 | 30.41 | derived | labourer × 0.825 |
| 1851 | 8,872 | 36.97 | derived | labourer × 0.825 |
| 1901 | 13,636 | 56.82 | derived | labourer × 0.825 |
| 1907 | 14,248 | 59.37 | measured | carman and drayman, 22s 10d a week |
| 1914 | 14,031 | 58.46 | derived | labourer × 0.841 |
| 1920 | 39,801 | 165.84 | derived | labourer × 0.854 |
| 1930 | 28,686 | 119.52 | derived | labourer × 0.877 |
| 1940 | 33,782 | 140.76 | derived | labourer × 0.900 |
| 1950 | 61,407 | 255.86 | derived | labourer × 0.923 |
| 1961 | 112,647 | 469.36 | derived | labourer × 0.948 |
| 1968 | 177,278 | 738.66 | derived | labourer × 0.964 |
| 1979 | 977,184 | 4,071.60 | measured | NES other goods drivers, £78.30 a week |
| 1980 | 1,174,368 | 4,893.20 | measured | NES other goods drivers, £94.10 a week |
| 1982 | 1,407,744 | 5,865.60 | measured | NES other goods drivers, £112.80 a week |
| 1985 | 1,804,608 | 7,519.20 | measured | NES other goods drivers, £144.60 a week |
| 1988 | 2,157,792 | 8,990.80 | measured | NES other goods drivers, £172.90 a week |
| 2002 | 3,619,920 | 15,083.00 | measured | ASHE van drivers, median |
| 2010 | 4,180,320 | 17,418.00 | measured | ASHE van drivers, median |
| 2020 | 4,908,000 | 20,450.00 | measured | ASHE van drivers, median |
| 2021 | 4,908,000 | 20,450.00 | derived | 8214 × 1.0864 (chained) |
| 2026 | 6,700,073 | 27,916.97 | derived | 8214 × 1.0864 (chained) |
| 2050 | 11,203,415 | 46,680.89 | projection | 2026 real × general index |

The value stored in `staff.tab` is derived from the annual old pence by the operational hourly
conversion `annual old pence × 256/A` (see [work-hours](work-hours.md)) and rounded to the nearest
integer; the applied line is in [../staff-wages](../staff-wages.md) and in the file
itself. The full set of anchors, including every labourer anchor between 1710 and 1968 and every
ASHE year between 2002 and 2020, is in `config/staff.tab` on the `staff[20]` line.

## 5. Connected checks

The grade combines measured and derived values. The derived segments were checked against the
values that share their evidence or mechanic, per
[../consistency-equilibrium](../consistency-equilibrium.md).

- **General labourer (`staff[4]`).** The 1710-1968 segment is a multiple of the labourer, so it
  closes by construction at every labourer anchor. The measured ratios are 0.825 (1907), 0.989
  (1979), 1.001 (1980), 0.997 (1982), 1.079 (1985) and 1.040 (1988). The 1985-1988 values are
  above the labourer because light goods drivers' gross earnings rose faster than the labourer's
  in that period; they are measured, not derived.
- **Bus and coach driver (`staff[5]`).** The measured ratios are 0.841 (1979), 0.802 (1980),
  0.786 (1982), 0.842 (1985), 0.903 (1988), 1.019 (2002), 0.822 (2010), 0.808 (2020) and 0.823
  (2026). The 1980 value matches the minibus differential; the later path is the measured
  convergence and divergence. The pre-1979 ratios are not used as a check because the bus series
  and the van series have different hours bases before 1979; they are recorded in section 4.4
  only for orientation.
- **Minibus differential.** Section 2 records the 15-25 per cent range and the 20 per cent
  central figure. The grade's 1980 ratio is 0.802; the 1988 ratio is 0.903. The difference is
  the gross-earnings/basic-rate distinction explained in section 4.2, and it is an open question,
  not a closed reconciliation.
- **Asset families.** Every body in a light goods file moves together: the post, cool, livestock,
  bulk and piece variants of one chassis keep the same driver grade. The two minibus objects are
  single-body files. The `thornycroft-bt` car carrier and the `morris-fg` light lorry move with
  their siblings.
- **Conversion closure.** The stored hourly-derived game-month value recovers the annual pound
  figure through `A` and the 6.4-hour month; the engine charges stored × 2 Simucents a month
  because `calc_adjusted_monthly_figure` doubles the monthly figure and the stored value is half
  of it, as [work-hours](work-hours.md) and [reconstruction](reconstruction.md) section 1 set
  out.

## 6. Savegame and network effect

The engine stores the whole salary table in the savegame (`karte_t::staff_rdwr`, extended version
15 and above). A savegame written before this grade exists has an empty record for staff type 20;
`karte_t::get_staff_salary` returns 0 for an empty record, so a vehicle that declares
`driver[20]` in such a save pays no driver wage until the save is re-saved with the new pakset.
New games are correct from the start. The vehicle descriptor checksum does not include the driver
or staff maps, so the declaration does not create a network checksum mismatch.
`[CODE simutrans-extended ex-15: simworld.cc, descriptor/vehicle_desc.cc]`

## 7. Open questions

- **The 1989-2001 gap.** The combined "Drivers of road goods vehicles" class prevents a direct
  van measurement. A published van-driver series for 1989-2001, or a dual-coded NES/ASHE
  transition year, would replace the interpolation.
- **The 1988 gross/basic divergence.** The NES gross-earnings ratio (0.903) and the minibus
  basic-rate/labour-cost range (0.75-0.85) do not reconcile exactly. A measured 1988 minibus
  driver's gross weekly earnings would close the question.
- **The 2021 chain.** The constant 1.0864 chain factor assumes that the SOC 2020 split is a
  proportional level shift. A dual-coded 2021 table, or a van-specific ASHE series, would remove
  the assumption.
- **The static declaration on the Transit minibus.** A vehicle declares one crew for its whole
  life. The Ford Transit Mk1 minibus spans 1971-1988; the minibus grade is documented from 1984.
  The grade is applied for the whole life because the vehicle is a 16-seat minibus throughout.
  A date-varying crew declaration would need an engine field.
- **Vehicles outside the class.** If the pakset later wants a carter grade, the 1907 carman
  anchor is already in place. If the minibus class is later defined by seats alone rather than by
  the 1971 start, the Milnes-Daimler singles would move to this grade; the present evidence does
  not support a lower driver rate for a 1902 full-size omnibus.
