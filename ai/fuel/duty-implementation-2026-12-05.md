---
status: draft
verified: New working tree, 2026-12-14 (hovercraft traction types and fuel_duty[turbine,water]);
  working tree 2026-12-05
  (New master @ 2e423538d); gas-oil 1947-1968 and avgas 1982-2012
  corrections applied 2026-12-05
---
# Fuel duty implementation, 2026-12-05

**Covers**: the `fuel_duty[engine,waytype]` series in `New/config/prices.tab`; the duty matrix of
every fuelled vehicle combination in `New/`; the statutory basis for each row; the validator
`New/ai/fuel/validate_duty_series.py`; the regression, engine and documentation gates; and the open
questions. The research is [duty-series-research](duty-series-research.md); the product prices are
in `New/config/fuel.tab`.

## Terms

- **Fuel duty**: the United Kingdom excise duty on hydrocarbon oil under the Hydrocarbon Oil Duties
  Act 1979 (HODA 1979). It is a nominal cash amount per litre and is not inflated.
- **Stored unit**: 192 times the duty in decimal pence per litre. A duty of 52.95 ppl is stored as
  `10166`; a duty of 10.18 ppl is stored as `1955`. The unit is the same as the `fuel[...]` series
  in `New/config/fuel.tab`.
- **ppl**: pence per litre, nominal.
- **Engine type**: the `engine_type` of a vehicle: `steam`, `diesel`, `electric`, `bio`, `sail`,
  `fuel_cell`, `hydrogene`, `battery`, `petrol` or `turbine`. A multi-mode vehicle lists several,
  separated by commas.
- **Waytype**: the `waytype` of a vehicle. The duty reader accepts `road`, `track`, `water`,
  `tram_track`, `narrowgauge_track`, `monorail_track`, `maglev_track` and `air`; these are the
  identifiers in `simworld.cc` `fuel_duty_waytype_name()`.
- **Rebated gas oil**: heavy oil for non-road use, charged at the full heavy-oil rate less the
  statutory rebate. Railway and marine diesel burn it.
- **Avgas**: aviation gasoline, a light oil. It paid the full light-oil rate before 9 March 1982,
  one half of the light-oil rate from 9 March 1982 to 31 October 2008, and a free-standing rate
  from 1 November 2008.
- **Avtur**: aviation turbine fuel (jet kerosene), fully rebated for aircraft use other than private
  pleasure flying.
- **Dominant rate**: the rate in force for the most days of a calendar year. The series stores the
  dominant rate for each year. The engine interpolates linearly between adjacent year points.

## 1. Result

Seven series were added to `New/config/prices.tab`; the two road series were already present. The
2025 position is:

| Fuel and user | 2025 duty | Series |
|---|---:|---|
| Road petrol | 52.95 ppl | `fuel_duty[petrol,road]` |
| Road diesel | 52.95 ppl | `fuel_duty[diesel,road]` |
| Railway diesel (`track`) | 10.18 ppl | `fuel_duty[diesel,track]` |
| Narrow-gauge diesel | 10.18 ppl | `fuel_duty[diesel,narrowgauge_track]` |
| Marine diesel | 10.18 ppl | `fuel_duty[diesel,water]` |
| Diesel airship | 10.18 ppl | `fuel_duty[diesel,air]` |
| Petrol aircraft (avgas) | 36.29 ppl | `fuel_duty[petrol,air]` |
| Petrol railcar | 52.95 ppl | `fuel_duty[petrol,track]` |
| Petrol marine craft | 52.95 ppl | `fuel_duty[petrol,water]` |

No `.dat` value and no `fuel[...]` product series was changed. The only change to an existing duty
series is one leading anchor, `1908,0`, on `fuel_duty[petrol,road]`: without it the engine
interpolated the 1750 zero to the 1909 rate over 159 years and charged duty before it existed. This
is a proven error in the existing series and is fixed under the exception in the task.

Two corrections were applied on 2026-12-05 after the first application. The rebated gas-oil series
gained its 1947-1968 steps (nil in 1947-1960, 2d in 1961-1966, 2.2d in 1967-1968) in place of the
18-unit hold, and the avgas series gained the 1982-2008 statutory half rate and the 2009-2012
statutory amounts in place of the full light-oil rate and the held 31.03. Sections 3.1 and 3.3 give
the evidence; both were errors in the first application, not changes of statutory position.

## 2. Duty matrix

Counts are vehicle objects and fuelled objects found by the validator in `New/`, excluding
`New/pak128.Britain-Ex/`, `New/Release/`, `New/Debug/` and the stray `New/E./` directory. A
multi-mode object is counted in each of its engine modes; `fuelled` counts the object if any of
`fuel_per_kwh`, `fuel_per_km` or `aux_fuel_per_hour` is non-zero. `[CODE New master @ 2e423538d]`

| Engine | Waytype | Objects / fuelled | Statutory position | 2025 | Series | Status |
|---|---|---|---:|---:|---|---|
| steam | road, track, tram_track, narrowgauge_track, water | 600 / 548 | Coal is a solid, not hydrocarbon oil; no fuel duty | 0 | absent | nil by statute |
| diesel | road | 246 / 244 | Full heavy-oil duty (DERV) | 52.95 | `[diesel,road]` | existing |
| diesel | track | 225 / 190 | Rebated gas oil | 10.18 | `[diesel,track]` | applied |
| diesel | narrowgauge_track | 3 / 3 | Rebated gas oil | 10.18 | `[diesel,narrowgauge_track]` | applied |
| diesel | water | 68 / 68 | Rebated gas oil | 10.18 | `[diesel,water]` | applied |
| diesel | air | 1 / 1 | Rebated gas oil, the same series as marine; LZ 129 airship | 10.18 | `[diesel,air]` | applied 2026-12-05; identical to `[diesel,water]` |
| petrol | road | 172 / 172 | Full light-oil duty | 52.95 | `[petrol,road]` | existing |
| petrol | track | 1 / 1 | Full light-oil duty; NER petrol-electric railcar | 52.95 | `[petrol,track]` | applied |
| petrol | water | 0 / 0 | No petrol water vehicle | 52.95 | `[petrol,water]` | series retained |
| petrol | air | 71 / 71 | Aviation gasoline | 36.29 | `[petrol,air]` | applied |
| electric | road, track, tram_track, maglev_track | 736 / 480 | CCL exempt; duty nil | 0 | absent | nil by statute |
| battery | road, track | 2 / 2 | Falls back to the electric duty when no own series | 0 | absent | nil by statute |
| bio | road, track, tram_track, narrowgauge_track, water | 44 / 0 | No priced fuel; `fuel[bio]` is zero | 0 | absent | nil |
| sail | water | 90 / 0 | No fuel duty | 0 | absent | nil by statute |
| turbine | air | 158 / 158 | Avtur fully rebated for aircraft use | 0 | absent | nil by statute |
| turbine | water | 3 / 3 | Kerosene: heavy-oil rate to 1978, 0.22 ppl 1979-1983, nil from 13 March 1984 | 0 | `[turbine,water]` | applied 2026-12-14 |
| fuel_cell, hydrogene | any | 0 / 0 | No vehicle in the pakset; would fall back to electric | 0 | absent | not present |
| any | monorail_track | 0 / 0 | No vehicle in the pakset | 0 | absent | not present |

The brief's model counts (87 turbine, 48 petrol, 1 diesel air) are smaller than the object counts
above because the enumeration includes the `New/air/air192/` and `New/air/air256/` image-scale
folders and every variant object. The matrix conclusion does not depend on the count.

The single diesel air vehicle is `New/air/air256/zeppelin-lz-129.dat`, name `zeppelin-lz-129`
(LZ 129 Hindenburg), 2,940 kW, introduced March 1936 and retired May 1940.

## 3. Series applied

All lines are in `New/config/prices.tab` in the existing `year,value` format and the 192 x ppl
unit. The values below are the change points; the file repeats each value for every year so that
the engine interpolates only within a single year.

### 3.1 Rebated gas oil

`fuel_duty[diesel,track]`, `fuel_duty[diesel,narrowgauge_track]`,
`fuel_duty[diesel,water]` and `fuel_duty[diesel,air]` carry one identical line:

```
1750,0, 1932,0, 1933,18 ... 1946,18, 1947,0 ... 1960,0, 1961,35, 1962,35 ... 1966,35,
1967,39, 1968,39, 1969,42 ... 1976,42, 1977,106, 1978,106, 1979,127, 1980,148,
1986,211, 1990,227, 1991,248, 1992,259, 1993,286, 1994,315, 1995,411, 1996,447,
1997,495, 1998,541, 1999,582, 2000,601, 2003,810, 2005,1002, 2006,1236,
2007,1476, 2008,1860, 2009,2001, 2010,2110, 2011,2139, 2022,1955, 2027,1955
```

The line repeats each value for every year in its segment, so the engine interpolates only within a
single year. The stored annual points in ppl are 0.092 (1933-1946), nil (1947-1960), 0.183
(1961-1966), 0.202 (1967-1968), 0.22 (1969-1976), 0.55 (1977), 0.66 (1979), 0.77 (1980),
1.10 (1986), 1.18 (1990), 1.29 (1991), 1.35 (1992), 1.49 (1993), 1.64 (1994), 2.14 (1995),
2.33 (1996), 2.58 (1997), 2.82 (1998), 3.03 (1999), 3.13 (2000), 4.22 (2003), 5.22 (2005),
6.44 (2006), 7.69 (2007), 9.69 (2008), 10.42 (2009), 10.99 (2010), 11.14 (2011) and 10.18
(2022). The 2.50 ppl rate of January-July 1997, the 10.07 ppl rate from 1 December 2008, the
10.80 ppl rate from 1 September 2009, the 11.18 ppl rate from 1 October 2010 and the 11.33 ppl
rate from 1 January 2011 never dominate a calendar year; the series interpolates through them
between the adjacent annual points. The 3 December 2004 rate of 5.22 ppl first dominates in 2005.
The 2025 value is `1955` = 10.18 ppl.

**Source.** The 1969-1986 rates are TBRM 2009-10 table 4.11c; the 1990-2027 rates are HMRC's
historical rates. TBRM table 4.11c begins with 1969-70, so the pre-1969 steps come from the Budget
statements and the consolidating Act, all set out in
[duty-series-research](duty-series-research.md) section 6.1:

| Period | Rate | Stored | Source |
|---|---|---:|---|
| 1933-1946 | 1d/gal | 18 | HC Deb 11 May 1936 (oil duty return); HC Deb 16 May 1961 |
| 1947-1960 | nil | 0 | HC Deb 22 April 1947 (resolution removing the 1d duty from fuel, diesel and gas oils); HC Deb 17 April 1961 ("free of duty since 1947") |
| 1961-1966 | 2d/gal | 35 | HC Deb 17 April 1961 (reinstated at 2d from 6 p.m.); HC Deb 15 June 1966 ("rebated all but 2d") |
| 1967-1968 | 2.2d/gal | 39 | Finance Act 1967 s.1(3)(b), from 6 p.m. on 11 April 1967 |
| 1969-1976 | 2.4d/gal | 42 | HC Deb 15 April 1969; TBRM 2009-10 table 4.11c first row (0.010 £/gal) |

The earlier series held 18 units from 1933 through 1968 because the intermediate rates had not been
sourced. That hold was wrong: gas oil paid no duty at all in 1947-1960, and 2d or 2.2d rather than 1d
in 1961-1968. The correction was applied on 2026-12-05.

### 3.2 Diesel air

`fuel_duty[diesel,air]` is identical to `fuel_duty[diesel,water]` for every year: the rebated
gas-oil series of section 3.1, with no separate aircraft-diesel category. The LZ 129's service
years are 1936-1940 at 0.092 ppl (18 units); the later values exist so that a later diesel aircraft
would inherit the non-road heavy-oil series, not the road rate.

**Source**: the 1936 oil duty return (HC Deb 11 May 1936) records 1d per gallon on "other heavy
oils"; diesel is heavy oil and is neither avgas nor avtur, so neither aviation relief applies. The
LZ 129 was a German civil airship and refuelled outside the United Kingdom; the row applies the UK
statutory series uniformly, as a modelling convention, not as a claim about German fuel tax.
`[USER-DIRECTION:2026-12-05]` Make the diesel-air series identical to the marine series for every
year; "modern aircraft diesel" is not a category.

### 3.3 Aviation gasoline and petrol rail and marine

`fuel_duty[petrol,air]` carries the light-oil rate to 1981, one half of the light-oil rate from
9 March 1982 to 31 October 2008, and the free-standing avgas rate from 1 November 2008:

```
1750,0, 1908,0, 1909,52, ... 1981,2653, 1982,1492, 1983,1565, 1984,1647, 1985,1722,
1986,1860, 1987,1860, 1988,1962, 1989,1962, 1990,2158, 1991,2483, 1992,2669,
1993,2936, 1994,3181, 1995,3469, 1996,3756, 1997,4330, 1998,4729, 1999,5076,
2000,5249, 2001,5249, 2002,5249, 2003,5249, 2004,5395, 2005,5395, 2006,5395,
2007,5537, 2008,5766, 2009,6401, 2010,7363, 2011,7238, 2012,7238, 2013,7238,
2021,7334, 2022,6968, 2027,6968
```

The 1982 value is `1492` = 7.77 ppl, one half of the 15.54 ppl light-oil rate. The 1986-1987 value
is `1860` = 9.69 ppl; the 1989 value is `1962` = 10.22 ppl, which is the HMRC "Aviation gasoline"
column. The 2007 value is `5537` = 28.84 ppl. The 2008 value is `5766` = 30.03 ppl: one half of the
60.07 ppl light-oil rate, in force for 305 days, then the free-standing 31.03 ppl for the last 61
days. The 2009-2012 values are `6401` (33.34), `7363` (38.35), `7238` (37.70) and `7238`. The
2013-2020 value is `7238` (37.70). The 2021 value is `7334` (38.20). The 2022-2027 value is `6968`
(36.29). The 2025 value is 36.29 ppl.

**Correction (2026-12-05).** The values applied earlier on 2026-12-05 were the full leaded light-oil
rate for 1982-2007 (`3924` = 20.44 ppl in 1989, for example) and `9667` (50.35) in 2008 and `5958`
(31.03) in 2009-2012. They treated avgas as full light oil before 2008 and held one rate from 2008 to
2012. Both are superseded: the pre-2008 position is a statutory half rate, and the 2009-2012
statutory amounts are 33.34, 38.35, 37.70 and 37.70.

**Source**: [duty-series-research](duty-series-research.md) section 7. HODA 1979 s.6(3), inserted by
the Finance Act 1982 s.4(2)(b) and deemed in force at 6 p.m. on 9 March 1982 by s.4(7), charged
avgas at one half of the light-oil rate; the Hydrocarbon Oil Duties Act 1979 as enacted had no
aviation-gasoline exception, so the full light-oil rate applied before that date. The Finance Act
2008 s.16 inserted s.6(1A)(aa) at £0.3103 a litre from 1 November 2008; the point-in-time versions
of s.6 at 1 May 2009, 1 September 2009, 1 April 2010 and 1 January 2011 give £0.3334, £0.3457,
£0.3835 and £0.3835; the Finance Act 2011 set 37.70 from 23 March 2011; the Taxation (Post-transition
Period) Act 2020 s.6 set 38.20 from 1 January 2021; the temporary cut set 36.29 from 23 March 2022.
HMRC *Excise Notice 554* section 18 states that all avgas bears the same rate regardless of use.
`[LITERATURE:https://www.legislation.gov.uk/ukpga/1979/5/section/6]`
`[LITERATURE:https://www.legislation.gov.uk/ukpga/1982/39/section/4]`
`[LITERATURE:https://www.legislation.gov.uk/ukpga/2008/9/section/16]`
`[LITERATURE:https://www.gov.uk/guidance/fuel-used-in-private-pleasure-craft-and-for-private-pleasure-flying-excise-notice-554]`
`[LITERATURE:https://www.gov.uk/government/publications/rates-and-allowances-excise-duty-hydrocarbon-oils/excise-duty-hydrocarbon-oils-rates]`

`fuel_duty[petrol,track]` and `fuel_duty[petrol,water]` are copies of `fuel_duty[petrol,road]`,
the full light-oil series; their 2025 value is `10166` = 52.95 ppl.

### 3.4 Nil rows

`fuel_duty[turbine,air]` is absent because avtur is fully rebated to nil for aircraft use other
than private pleasure flying: HODA 1979 s.11(1)(c) and s.13AC; HMRC *Excise Notice 179a* section
1.5 and *Excise Notice 554* section 12.2.
`[LITERATURE:https://www.gov.uk/guidance/aviation-turbine-fuel-excise-notice-179a]`
`fuel_duty[turbine,water]` carries the kerosene duty for the three gas turbine hovercraft: the
heavy-oil rate to 1978, 0.22 ppl (42 units) in 1979-1983 under HODA 1979 s.11(1)(a) as enacted
(the rebate was the duty less £0.0022 a litre), and nil from 6 p.m. on 13 March 1984 under
Finance Act 1984 s.3(2). The derivation is in
[duty-series-research](duty-series-research.md) section 6.2.
`fuel_duty[electric,...]` is absent because railway, tramway and metro traction is exempt from
the Climate Change Levy ([ccl-and-electricity-research](ccl-and-electricity-research.md) section
7). Battery and fuel-cell modes fall back to the electric duty in
`vehicle_desc_t::get_fuel_duty_per_unit` when they have no series of their own.

## 4. Engine reading and charge calculation

The reader is `karte_t::fuel_duty_init()` in `simutrans-extended-sources/simworld.cc`. It builds
`fuel_duty[%s,%s]` from `vehicle_desc_t::get_engine_type_string()` and
`fuel_duty_waytype_name()`, reads the integer list, requires an even number of values, and stores a
`fuel_duty_series_t`. `karte_t::get_fuel_duty()` returns the last point after the series ends, the
first point before it begins, and a linear interpolation between adjacent points. An absent key
returns 0. `vehicle_desc_t::get_fuel_duty_per_unit()` returns the series for the mode's engine and
the vehicle's waytype, and falls back to `electric` for battery and fuel-cell modes without a
series. `vehicle_t::book_fuel_consumption()` computes
`fuel_duty = -(duty_per_unit * fuel_used_this_trip) / divider` and adds it to the fuel cost; the
divider defaults to 1000 (`settings.h`). The duty is booked to `book_fuel_duty` separately from
the fuel cost.

**Calculation, 2025.** The net product price is `fuel[diesel]` = 11,587 = 60.35 ppl and
`fuel[petrol]` = 11,738 = 61.14 ppl. For a rail diesel vehicle the duty is 1955 units = 10.18 ppl,
16.87 per cent of the net product cost; for a road diesel it is 10166 units = 52.95 ppl, 87.74 per
cent of the net product cost. The tax share of the pre-VAT price is 14.4 per cent for rail diesel
and 46.7 per cent for road diesel. For petrol rail and marine the duty is 52.95 ppl; for avgas it
is 36.29 ppl, 59.36 per cent of the petrol product price. The product price is a proxy for avgas
because no avgas price series was located ([oil-and-power](oil-and-power.md) section 7); the duty
is the statutory avgas rate.

No money-level in-game probe exists in the harness: `simutrans-extended-sources/physics_probe.cc`
checks power, force, design speed, range/tank, fuel/auxiliary and mass identities, not the cash
booking. The duty charge is therefore verified by the code reading above and the arithmetic, not by
an in-game money test. The engine smoke test proves that the series load; the validator proves the
values.

## 5. Tests and gates

| Gate | Result | Evidence |
|---|---|---|
| 0. Symptom regression | **PASS** | A copy of `prices.tab` with the seven new series removed fails `validate_duty_series.py` with "missing non-zero series" and 2025 `None` for every new key. The applied file passes. The rail diesel 2025 duty moves from 0 to 1955 (10.18 ppl); the diesel-air 2025 duty moves from 0 to 1955 (10.18 ppl). The 2026-12-05 corrections have their own test: a copy with the 18-unit gas-oil hold, the full-rate avgas values and one differing diesel-air year produces 11 failures, naming each year and value. |
| 1. Evidence | **PASS** | Every rate is stated in [duty-series-research](duty-series-research.md) sections 6, 6.1 and 7 or in the statute cited there. The new series use `round(ppl x 192)`; the existing road series keep their stored values. The pre-1969 gas-oil steps are fixed by the 1936 return, the 1947 and 1961 Budget statements and the Finance Act 1967 s.1(3)(b); the avgas half rate by HODA 1979 s.6(3) and the Finance Act 1982 s.4; the 2008-2011 avgas amounts by the point-in-time text of HODA 1979 s.6(1A)(aa). |
| 2. Field semantics | **PASS** | The key names, the eight accepted waytypes and the ten engine names were read from `simworld.cc` `fuel_duty_init()` / `fuel_duty_waytype_name()` and `vehicle_desc.h` `get_engine_type_string()`. The unit is 192 x ppl, the default is 0, and the key is per engine and waytype. `validate_field_semantics.py` covers `.dat` keys and has no `fuel_duty` rows; the parser and `validate_duty_series.py` are the authority for this config key. |
| 3. Whole-vehicle physical | **Not applicable** | No power, force, mass, speed or fuel-consumption value changed. The duty is a cost added after the fuel quantity is computed. |
| 4. Comparative and deployment | **Not applicable** | The duty changes cost, not physics. The deployment fuel-share table in [deployment-fuel-shares](deployment-fuel-shares.md) would move for road, rail and petrol air; it was not re-run in this pass, and section 4 of that document flags the table as superseded until it is. |
| 5. Documentation | **PASS** | `New/config/prices.tab` comment, [duty-series-research](duty-series-research.md), [consumption-recalibration](consumption-recalibration.md) sections 5.1, 5.3 and 12.1, and this record state one position. |
| 6. Completion | **PASS with open questions** | The implementation is applied and the validator passes. Open questions 1-3 remain; the record is `draft`. |

**Validator.** `py -3 New/ai/fuel/validate_duty_series.py` reports `RESULT: PASS (10 series, 21
fuelled pairs)`, with every 2025 value matching: road diesel 10166 (52.95 ppl), rail, narrow-gauge,
marine and diesel-air diesel 1955 (10.18 ppl), avgas 6968 (36.29 ppl), petrol road, rail and
marine 10166 (52.95 ppl), and turbine water 0 (nil from 13 March 1984). The validator also checks
that every `fuel_duty` key names a real engine
and waytype, that every non-zero statutory pair has a series, that every nil pair has none, that
each series is annual over its covered range, and that no series changes value across a gap of more
than one year. It applies the regression tests for the two 2026-12-05 corrections: the rebated
gas-oil rate at 1933, 1947, 1961, 1967 and 1969 against the statutory pence per gallon; the avgas
half rate at every year 1982-2007 and the free-standing amounts at 2008-2012; and an exact
year-by-year identity between `fuel_duty[diesel,air]` and `fuel_duty[diesel,water]`.

**2026-12-14 addition.** `fuel_duty[turbine,water]` applies the kerosene series to the three SR.N
hovercraft re-typed from diesel to turbine on 2026-12-14. The regression check holds the
1965-1966 35, 1967-1968 39, 1969-1976 42, 1977-1978 106, 1979-1983 42 and 1984 0 values against
HODA 1979 s.11(1)(a) as enacted and Finance Act 1984 s.3(2); the evidence is in
[duty-series-research](duty-series-research.md) section 6.2.

**Gap check.** The check fails when a series changes value across a gap of more than one year.
Run against a copy of the applied file with the `1908,0` and `1932,0` anchors removed, it reports
nine failures, including `fuel_duty[diesel,track] changes 0->18 over a 183-year gap (1750->1933)`
and `fuel_duty[petrol,air] changes 0->52 over a 159-year gap (1750->1909)`. The applied file has
the anchors and passes.

**Engine smoke test.** A temporary copy of
`simutrans-extended-sources/build/msys2-sdl3/Simutrans-Extended.exe` (built 2026-12-04 22:10) was
placed at `simutrans/Simutrans-Extended-smoke.exe` and run from the `simutrans` directory with
`-use_workdir -singleuser -objects pak128.Britain-Ex -generate_map -map_size 64,64`. It printed
`MAP-GEN: PASS size=64x64 seed=1 towns=0 (cities=0 factories=0)` and exited 0, after loading
`pak128.Britain-Ex/config/prices.tab` with the final keys. The temporary executable and the staged
font directory were removed after the run. `[EXECUTION-VERIFIED:2026-12-05]`

The installed `Simutrans-Extended-ex-15-sdl3.exe` and `Simutrans-Extended-debug-optimised.exe`
reject the current pak files with `FATAL ERROR: vehicle_reader_t::read_node() - Incompatible pak
file version for Simutrans-Ex, number 20`. The error names version 20; the checked-out reader
accepts up to 20, so the installed binaries predate the reader threshold raise. That is a
binary/pak version mismatch in the runtime environment, not an error in `prices.tab`; the newer
build loads the same pakset.

## 6. Files changed

| File | Change |
|---|---|
| `New/config/prices.tab` | Corrected the duty comment; added `fuel_duty[diesel,track]`, `[diesel,narrowgauge_track]`, `[diesel,water]`, `[diesel,air]`, `[petrol,air]`, `[petrol,track]` and `[petrol,water]`; added `1908,0` to `fuel_duty[petrol,road]`; on 2026-12-05 corrected the rebated gas-oil series to the 1947-1968 steps and the avgas series to the 1982-2008 half rate and the 2009-2012 amounts. |
| `New/ai/fuel/duty-series-research.md` | Added section 7 "Aviation fuels" and section 6.1 "The rate before 1969"; added sources S16-S29; renumbered sections; closed open questions 8, 10 and 11. |
| `New/ai/fuel/consumption-recalibration.md` | Sections 5.1 and 5.3 now state the non-zero duty keys and the nil rows. |
| `New/ai/fuel/validate_duty_series.py` | New validator for the matrix, key names, coverage, gaps, 2025 values, the gas-oil steps, the avgas half rate and the diesel-air identity. |
| `New/ai/fuel/duty-implementation-2026-12-05.md` | This record. |
| `New/config/prices.tab` (2026-12-14) | Added `fuel_duty[turbine,water]`: the kerosene series for the three gas turbine hovercraft. |
| `New/ai/fuel/validate_duty_series.py` (2026-12-14) | Added the turbine-water series to the matrix, the 2025 value and the kerosene regression check. |
| `simutrans-extended-sources/simutrans/pak128.Britain-Ex/config/prices.tab` | Copied build output (disposable), as required by the build rule. |

## 7. Open questions

1. **The 1 November 2026 rises.** HODA 1979 s.6(1A) as in force on 1 December 2026 shows 57.95 ppl
   for road fuels and 38.20 ppl for avgas, up from 52.95 and 36.29. The series hold the 2026
   dominant rate in 2027, the existing convention of the road series. Should both series be
   restated at the 2027 statutory rate?
2. **Annual-dominant convention.** Mid-year changes are stored at the year boundary; the engine
   interpolates within the year. The 23 March 2022 cut, for example, is stored as a step from the
   2021 to the 2022 annual value, not as a change on 23 March. This is a limitation of the
   existing `year,value` format and applies to every series, including the road series.
3. **Avgas product price.** The pakset charges avgas at the `fuel[petrol]` product series because
   no avgas price series was located ([oil-and-power](oil-and-power.md) section 7). The duty is
   the statutory avgas rate; only the product price is a proxy. This is a `fuel[...]` question,
   not a duty question.

The former questions 1 (the 1937-1968 gas-oil rates), 3 (avgas before 2008), 4 (diesel air after
1940) and the pre-1984 kerosene duty are closed by the sources in sections 3.1, 3.3 and 3.4 and by
`[USER-DIRECTION:2026-12-05]`.

## 8. Proposed index entry

Do not edit `New/ai/index.md` in this pass. Proposed entries for the fuel section:

```
- [fuel/duty-series-research](fuel/duty-series-research.md) - read before changing or quoting a fuel duty rate: the road, rebated gas oil and aviation rates, the statutes and the QEP reconciliation.
- [fuel/duty-implementation-2026-12-05](fuel/duty-implementation-2026-12-05.md) - read before changing a fuel_duty series or checking the duty a pakset vehicle bears: the duty matrix, the seven applied series, the statutory basis, the validator and the open questions.
```

## 9. Reproduction

```text
cd New
py -3 ai/fuel/validate_duty_series.py
```

To reproduce the regression, copy `config/prices.tab`, delete the seven `fuel_duty` lines named in
section 3, and run the validator with `--prices <copy>`; it must fail with the missing-series
errors. To reproduce the gap check, delete the `1908,0` and `1932,0` anchors from a copy and run
the validator with `--prices <copy>`; it must fail with the gap messages. To reproduce the
2026-12-05 corrections, restore any old value named in sections 3.1 and 3.3 (gas oil 1947-1960 = 18,
1961 = 18, 1968 = 18; avgas 1982 = 2984, 1989 = 3924, 2008 = 9667, 2009-2012 = 5958; any diesel-air
year different from diesel-water) and run the validator; it must fail with the specific year,
value and expectation.

Engine smoke test, from `simutrans-extended-sources/simutrans`:

```text
Simutrans-Extended.exe -use_workdir -singleuser -objects pak128.Britain-Ex \
  -generate_map -map_size 64,64
```

Expected: `MAP-GEN: PASS size=64x64 seed=1 towns=0 (cities=0 factories=0)` and exit 0. The
executable must be one whose pak reader accepts pak version 21; the `build/msys2-sdl3` build of
2026-12-04 22:10 does.
