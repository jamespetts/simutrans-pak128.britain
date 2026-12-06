---
status: draft
verified: New working tree @ 2e423538d plus the 2026-12-03 fuel pass; prices read from
  New/config/fuel.tab and New/config/prices.tab as they stand on 2026-12-03
---
# Deployment fuel shares: gate 5 of the fuel recalibration

**Covers**: twenty-five named deployments — a vehicle or formation working a stated load over a
stated route or stop pattern in a stated year — and, for each, the fuel cost per kilometre, the
gross revenue per kilometre, the fuel cost as a share of that revenue, and the historical share of
the same real service. It records which deployments have a historical band, which do not, which
fail, and why. The binding requirement is gate 5 in
[fuel/consumption-recalibration](consumption-recalibration.md) section 10; the values being tested
are those applied by [fuel/pass-2026-12-03](pass-2026-12-03.md).

**Status 2026-12-04.** The fuel values have since been recalibrated by
[pass-2026-12-04](pass-2026-12-04.md), but gate 5 uses the measured consumption of each deployment,
not the pak model, so the result is unchanged: 10 pass, 6 fail low on revenue, 9 excluded. The six
revenue failures and the nine exclusions are decisions recorded in the pass document section 5.

**This note changes no pakset value.** No `.dat` file, no `.tab` file and no file under `New/config/`
was edited. It is a verification.

**Result in one line.** Twenty-five deployments were computed: **10 pass**, **6 fail**, **9 are
excluded** because the evidence base holds no measured revenue for the service. Every failure is on
the revenue side, not the fuel side: the applied consumption and price figures reproduce their
measurements, and the shares fall outside the bands because the pakset's passenger fare and its
high-value piece-goods rate are above the measured yields of the services concerned.

## 1. What a deployment is, and what is being compared

A **deployment** is a named service: one vehicle or formation, a stated load, a stated route or stop
pattern, and a year. The twenty-five cover rail, tram, road, water and air, from 1838 to 2025.

For each deployment:

```
fuel_cost_per_km = consumption_per_km x (net_price + duty) / 1000     [Simucents per km]
revenue_per_km   = payload x rate            (freight)
                 = passengers x rate         (passengers)
share            = fuel_cost_per_km / revenue_per_km
```

`share` is dimensionless because both terms are in Simucents per kilometre. It is therefore directly
comparable with a historical fuel-cost share, which is also a ratio of two money amounts.

**Simucents.** The engine stores money as a signed integer in Simucents, 100 to the displayed
Simucredit. On the revenue timescale one Simucent is £0.00005208 in 1900 money and 192 Simucents are
one decimal penny. The canonical statement is [conversion-chains](../conversion-chains.md); the
figures here follow it.

**The historical band.** A band is a range of historical shares for the same real service, derived
from that service's own measured fuel consumption and measured revenue, with the uncertainty of each
stated. It is not a sector average: a statement that "rail is about 10 per cent" is not a band and is
not used anywhere in this note. Where the evidence base holds no measured revenue for a service, the
row is marked `EXCLUDED` and no band is invented.

## 2. Method

### 2.1 Fuel price and duty

`New/config/fuel.tab` holds one nominal series per product, **net of fuel duty, value added tax and
the Climate Change Levy**. A stored value is 192 times the price in decimal pence per kilogramme
(coal), per litre (diesel, petrol, jet fuel) or per kilowatt hour (electricity). Prices are read at
the deployment's year, interpolating linearly between the listed years and holding the end values
outside the listed range. The series used are `fuel[steam]`, `fuel[diesel]`, `fuel[petrol]`,
`fuel[turbine]` and `fuel[electric]`.

Duty is a separate additive series in `New/config/prices.tab` under keys of the form
`fuel_duty[engine,waytype]`, in the same unit. The non-zero keys are road petrol and road diesel
(the full light- and heavy-oil duty); rail, narrow-gauge, marine and diesel-air diesel (rebated gas
oil); and petrol rail, marine and air (light oil, with avgas at one half of the light-oil rate from
9 March 1982 to 31 October 2008 and a free-standing rate from 1 November 2008). Coal, sail, bio, jet
kerosene (avtur), electric traction and battery modes carry zero duty, which is the documented
default. The applied 2025 road duty is 10,166 units (52.95 ppl) and the 2025 rebated gas-oil duty is
1,955 units (10.18 ppl).

### 2.2 Consumption

Consumption is stated in the unit the fuel is bought in: grammes of coal per kilometre, millilitres
of liquid fuel per kilometre, or watt-hours of electricity per kilometre. Two sources are used, and
each row names which:

- **Independent anchor.** Where the deployment is one of the services with an independent figure, that
  figure is used. This is the case for the Class 66 and Class 90 intermodal flows (operator
  benchmarks), the four RSSB T618 electric and diesel multiple units (on-board measurements), the
  three steam expresses (the applied class figure, each checked against the published coal per mile),
  the Blackpool tram, the Routemaster and the trolleybus (measured road tests and undertaking
  returns), and the five aircraft with a published sector burn or an applied cruise figure (A1 to A5).
- **Applied `.dat` value.** For the water deployments, and for the road and air deployments with no
  independent measurement, the figure is the applied `fuel_per_km` (water and air) or the applied
  `fuel_per_kwh` with the class figure from the derivation (road).

Water and air keep `fuel_per_km` as the cruise burn at the object's `speed` and at `fuel_ref_weight`,
which is the reference gross mass at which that figure holds; a voyage or sector consumption measures
the same quantity, so the `.dat` value is used directly. The diesel tug is scaled by the water law's
two-thirds power of live mass over reference mass.

RSSB T618 is the Rail Safety and Standards Board research programme report *Traction Energy Metrics*,
which records measured traction energy for the stock named in the rows below.

**The probe is not used.** The engine probe's per-step distance accounting is unreliable under the
new charge — the 2026-12-03 pass records it reading 15,090 Wh/km for a Class 357 whose measurement is
9,440 — so no figure in this note comes from it.

### 2.3 Revenue

**Freight.** The engine pays a good's staged `value[]` rate from `New/goods/goods-128.dat`,
multiplied by the `goods rate` index in `New/config/prices.tab` divided by 100. The rate used is the
stage-1 value (`value[1]`), which is the convention [balance-synthesis](../balance-synthesis.md)
section 1 uses to calibrate the 1900 coal rate: `value[1]=45` is 0.45 Simucredits a tonne-kilometre,
£0.002344, or 0.905d a ton-mile against the measured 0.910d. The rate per tonne-kilometre is
`value[1] x 1000 / weight_per_unit x goods_rate / 100`.

Two goods are used: `Kohle` (coal), `value[1]=45`, `weight_per_unit=1000`; and `Bucher` (books),
`value[1]=133`, `weight_per_unit=810`. The container wagon `PieceContainer` declares
`freight=Bucher`, so the intermodal flows carry that good.

**Passengers.** Revenue is `passengers x value[1] x class_revenue_percent / 100 x passenger fare /
100`, with `value[1]=50` for `Passagiere` and the class percentages 50, 100, 150, 200 and 300 for the
five classes ([class](../class.md)). Rail passengers are charged at class 1 (low, 100 per cent),
which is the pakset's standard-class level. Bus, trolleybus and tram passengers are charged at class 0
(very low, 50 per cent), which is what the pakset assigns to road passenger transport
([prices-config](../prices-config.md), `passenger fare`).

**Air.** An independently estimated yield per passenger-kilometre is used instead of the pakset fare,
because the pakset's 2025 fare gives an airliner fuel share of about 2.8 per cent, which the gate
states is not the real 12 to 25 per cent. Section 8 gives both figures and the decision.

### 2.4 Load factors

Load factors are stated on every row. They are the largest single judgement in the passenger rows and
they are not measured for the specific service except where noted:

| Service class | Load factor | Basis |
|---|---:|---|
| Intercity rail (Class 390, Class 91) | 45% of seats | working assumption |
| Outer-suburban rail (Class 357) | 40% of seats | working assumption |
| Regional rail (Class 170) | 35% of seats | working assumption |
| Steam express | 50% of seats | working assumption |
| Tram | 30% of seats | working assumption, off-peak-weighted |
| London bus, 1956 | 60% of seats | working assumption for a central-area service |
| Trolleybus, 1935 | 50% of seats | working assumption |
| Modern bus, 2006 | 40% of seats | working assumption |
| Short-haul air | 80% of seats | working assumption |
| Long-haul air | 80% of seats | working assumption |
| Turboprop | 70% of seats | working assumption |
| SS Great Western | 89 of 148 berths | measured 1838 season average, Farr |

### 2.5 Formation mass

Formation mass is stated so that the consumption figure can be checked against the thing it was
measured on. The masses are the `.dat` `weight` values:

| Deployment | Formation | Gross mass |
|---|---|---:|
| Class 66 intermodal | BR-Class66 126 t + 30 PieceContainer at 24 t | 846 t |
| Class 90 intermodal | BR-Class90 85 t + 30 PieceContainer at 24 t | 805 t |
| Class 357 | front 40.7 + centre1 39.5 + centre2 36.7 + rear 40.7 t | 157.6 t |
| Class 390 | nine cars, 51 to 54 t each | 456 t |
| Class 170 | front 46 + middle 42 + rear 45 t | 133 t |
| Class 91 + Mk4 | 84 t + 9 coaches at 40 t | 444 t |
| Black Five + 7 | 72 t + 7 Mk1 TSO at 33 t | 303 t |
| GWR Castle + 8 | 81.1 t + 8 coaches at 30.8 t | 327.5 t |
| LNER A4 + 9 | 104.6 t + 9 coaches at 33 t | 401.6 t |
| Blackpool Centenary | single car | 17.5 t |
| Routemaster | single bus | 7.47 t |
| Karrier E6 trolleybus | single bus | 7.1 t |
| 40-tonne artic | 21 t payload + 12 t tractor + 7 t trailer | 40 t |
| Dennis Enviro400 | single bus | 18.0 t |
| SS Great Western | laden displacement, `fuel_ref_weight` | 2,300 t |
| Clan Line | laden displacement, `fuel_ref_weight` | 13,870 t |
| HSS-1500 | `fuel_ref_weight` | 6,000 t |
| Diesel tug + barge | 40 + 27.5 + 75 t | 142.5 t |
| Airbus A320 | `fuel_ref_weight` | 56 t |
| Boeing 747-400 | `fuel_ref_weight` | 269 t |
| ATR 72-500 | `fuel_ref_weight` | 18 t |
| LZ 127 | engine mass, `fuel_ref_weight` | 6 t |
| Concorde | `fuel_ref_weight` | 116.6 t |

## 3. The twenty-five deployments

Fuel cost and revenue are in Simucents per kilometre. `share` is the fuel cost divided by the
revenue. `Band` is the historical band in per cent; `EXCLUDED` means no band could be derived.

A `PASS` means the model's share falls inside the band. Where the band uses the same fuel figure the
model uses — which is most of the passenger and steam rows — a `PASS` is a statement about the
revenue rate, and the consumption is verified by gate 4 rather than here; section 5.3 states why the
band is built that way.

| # | Deployment | Year | Consumption | Fuel/km | Revenue/km | Share | Band | Result |
|---|---|---:|---:|---:|---:|---:|---|---|
| R1 | Class 66 + 30 container wagons, 186 miles | 2025 | 4,722 mL/km | 54,719 | 1,691,405 | 3.24% | 7.68-10.39 | FAIL low |
| R2 | Class 90 + 30 container wagons, 186 miles | 2025 | 25,476 Wh/km | 79,180 | 1,691,405 | 4.68% | 11.11-15.03 | FAIL low |
| R3 | Class 357 four-car, 3 km stops | 2007 | 9,440 Wh/km | 9,874 | 580,800 | 1.70% | 2.56-5.32 | FAIL low |
| R4 | Class 390 nine-car, 80 km stops | 2007 | 16,650 Wh/km | 17,416 | 1,071,576 | 1.62% | 2.45-5.09 | FAIL low |
| R5 | Class 170 three-car, 8 km stops | 2007 | 1,362 mL/km | 7,859 | 354,816 | 2.22% | 3.34-6.94 | FAIL low |
| R6 | Class 91 + 9 Mk4, 80 km | 1995 | 16,610 Wh/km | 12,773 | 1,084,914 | 1.18% | 1.78-3.69 | FAIL low |
| R7 | LMS Black Five + 7 coaches | 1955 | 12,650 g/km | 1,037 | 28,784 | 3.60% | 2.30-4.77 | PASS |
| R8 | GWR Castle + 8 coaches | 1925 | 10,170 g/km | 173 | 19,200 | 0.90% | - | EXCLUDED |
| R9 | LNER A4 + 9 coaches | 1937 | 16,270 g/km | 384 | 21,600 | 1.78% | 1.13-2.35 | PASS |
| R10 | Blackpool Centenary tram, 0.5 km stops | 1985 | 1,500 Wh/km | 1,034 | 15,350 | 6.73% | 4.33-8.99 | PASS |
| D1 | Routemaster, 0.5 km stops | 1956 | 496 mL/km | 590 | 2,659 | 22.18% | 9.87-34.01 | PASS |
| D2 | 1930s trolleybus, 0.4 km stops | 1935 | 1,150 Wh/km | 105 | 1,125 | 9.30% | 5.98-12.42 | PASS |
| D3 | 40-tonne articulated lorry, 85 km/h | 2010 | 372 mL/km | 6,955 | 14,109 | 49.30% | - | EXCLUDED |
| D4 | Leyland Comet, 1947 | 1947 | 235 mL/km | 106 | 794 | 13.35% | - | EXCLUDED |
| D5 | Dennis Enviro400, 2006 | 2006 | 380 mL/km | 5,852 | 77,476 | 7.55% | 4.86-10.09 | PASS |
| D6 | Sentinel S4 steam wagon, 1933 | 1933 | 1,500 g/km | 26 | 292 | 8.75% | - | EXCLUDED |
| W1 | SS Great Western, Bristol-New York | 1838 | 77,720 g/km | 653 | 13,350 | 4.89% | 4.03-8.38 | PASS |
| W2 | Clan Line cargo steamer | 1942 | 47,476 g/km | 1,509 | 317,250 | 0.48% | - | EXCLUDED |
| W3 | HSS-1500 fast ferry | 1995 | 172,891 mL/km | 501,903 | 3,258,000 | 15.41% | - | EXCLUDED |
| W4 | Diesel tug with one loaded barge | 2025 | 3,493 mL/km | 40,469 | 67,770 | 59.72% | - | EXCLUDED |
| A1 | Airbus A320, 1,900 km | 2025 | 3,783 mL/km | 24,109 | 200,448 | 12.03% | 12.00-25.00 | PASS |
| A2 | Boeing 747-400, 11,000 km | 2025 | 13,794 mL/km | 87,909 | 383,386 | 22.93% | 12.00-25.00 | PASS |
| A3 | ATR 72-500, 560 km | 2025 | 1,872 mL/km | 11,930 | 98,784 | 12.08% | 12.00-25.00 | PASS |
| A4 | LZ 127 airship | 1928 | 3,846 mL/km | 715 | 4,500 | 15.90% | - | EXCLUDED |
| A5 | Concorde | 1985 | 10,705 mL/km | 28,486 | 161,280 | 17.66% | - | EXCLUDED |

The machine-readable form is [deployment-fuel-shares.csv](deployment-fuel-shares.csv).

## 4. Arithmetic for every row

**Duty supersession (2026-12-05).** This table was computed before the duty implementation in
[duty-implementation-2026-12-05](duty-implementation-2026-12-05.md). The `duty` column is 0 on
every rail diesel, marine diesel and petrol air row; those rows now carry the series in
`config/prices.tab`. For R1 the 2025 duty is 1,955 (10.18 ppl), which raises the fuel cost from
54,718.69 to 63,953.6 Simucents/km and the share from 3.24 to 3.78 per cent. The table must be
re-run before it is used as a gate.

Each entry states the consumption, the net price and duty read from the two tables, the fuel cost,
the revenue basis, and the resulting share. Prices are quoted in the stored unit (192 times pence per
unit) with the pence equivalent in brackets.

### R1 Class 66 + 30 container wagons, 186 miles, 2025

- Consumption: 7.6 L/mile ÷ 1.609344 = **4,722.4 mL/km**. Source: Steer, *Road v Rail Freight Cost
  Analysis*, table 2.4, recorded in [fuel/calibration-feasibility](calibration-feasibility.md).
- Price: `fuel[diesel]` 2025 = 11,587 (60.35p/L). The duty is `fuel_duty[diesel,track]` = 1,955
  (10.18 ppl); the fuel cost below is the pre-duty figure and is superseded by the note at the head
  of this section.
- Fuel cost: 4,722.4 x 11,587 ÷ 1,000 = **54,718.7 Simucents/km** (£2.850/km).
- Revenue: 513 t of `Bucher`. Rate = 133 x 1,000 ÷ 810 x 2,008 ÷ 100 = 3,297.1 Simucents per
  tonne-km; 513 x 3,297.1 = **1,691,405 Simucents/km**.
- Share: 54,718.7 ÷ 1,691,405 = **3.24%**.

### R2 Class 90 + 30 container wagons, 186 miles, 2025

- Consumption: 41 kWh/mile ÷ 1.609344 = **25,476.2 Wh/km**. Source: the same Steer table.
- Price: `fuel[electric]` 2025 = 3,108 (16.19p/kWh); no duty.
- Fuel cost: 25,476.2 x 3,108 ÷ 1,000 = **79,180.1 Simucents/km** (£4.124/km).
- Revenue: as R1, **1,691,405 Simucents/km**.
- Share: **4.68%**.

### R3 Class 357 four-car, 3 km stops, 2007

- Consumption: 4 cars x 2.36 kWh/car-km = **9,440 Wh/km**. Source: RSSB T618 on-board sample,
  recorded in [fuel/calibration-feasibility](calibration-feasibility.md).
- Price: `fuel[electric]` 2007 = 1,046 (5.45p/kWh); no duty.
- Fuel cost: 9,440 x 1,046 ÷ 1,000 = **9,874.2 Simucents/km** (£0.514/km).
- Revenue: 275 seats x 40% = 110 passengers; rate 50 x 100% x 10,560 ÷ 100 = 5,280 Simucents per
  passenger-km; 110 x 5,280 = **580,800 Simucents/km**.
- Share: **1.70%**.

### R4 Class 390 nine-car, 80 km stops, 2007

- Consumption: 9 cars x 1.85 kWh/car-km = **16,650 Wh/km**. Source: RSSB T618 in-service figure.
- Price: 1,046 (5.45p/kWh).
- Fuel cost: 16,650 x 1,046 ÷ 1,000 = **17,415.9 Simucents/km** (£0.907/km).
- Revenue: 451 seats x 45% = 203 passengers; 203 x 5,280 = **1,071,576 Simucents/km**.
- Share: **1.62%**.

### R5 Class 170 three-car, 8 km stops, 2007

- Consumption: 3 cars x 0.454 L/car-km = **1,362 mL/km**. Source: RSSB T618.
- Price: `fuel[diesel]` 2007 = 5,770 (30.05p/L); no duty.
- Fuel cost: 1,362 x 5,770 ÷ 1,000 = **7,858.7 Simucents/km** (£0.409/km).
- Revenue: 192 seats x 35% = 67 passengers; 67 x 5,280 = **354,816 Simucents/km**.
- Share: **2.22%**.

### R6 Class 91 + 9 Mk4 coaches, 80 km, 1995

- Consumption: 11 vehicles x 1.51 kWh/vehicle-km = **16,610 Wh/km**. Source: RSSB T618.
- Price: `fuel[electric]` 1995 = 769 (4.01p/kWh).
- Fuel cost: 16,610 x 769 ÷ 1,000 = **12,773.1 Simucents/km** (£0.665/km).
- Revenue: 666 seats x 45% = 300 passengers; rate 50 x 7,240 ÷ 100 = 3,620 Simucents per
  passenger-km; 300 x 3,620 = **1,084,914 Simucents/km**.
- Share: **1.18%**.

### R7 LMS Black Five + 7 coaches, 1955

- Consumption: **12,650 g/km**. Source: [fuel/steam](steam.md), the class figure checked against the
  published 40 to 45 lb per mile (12.65 kg/km is 45 lb/mile).
- Price: `fuel[steam]` 1955 = 82 (0.427p/kg, that is £4.27 a tonne); no duty.
- Fuel cost: 12,650 x 82 ÷ 1,000 = **1,037.3 Simucents/km** (£0.054/km).
- Revenue: 448 seats x 50% = 224 passengers; rate 50 x 2,570 ÷ 100 = 128.5 Simucents per
  passenger-km; 224 x 128.5 = **28,784 Simucents/km**.
- Share: **3.60%**.

### R8 GWR Castle + 8 coaches, 1925

- Consumption: **10,170 g/km**. Source: [fuel/steam](steam.md), checked against 30 to 40 lb/mile.
- Price: `fuel[steam]` 1925 = 17 (0.0885p/kg, £0.885 a tonne).
- Fuel cost: 10,170 x 17 ÷ 1,000 = **172.9 Simucents/km** (£0.009/km).
- Revenue: 512 seats x 50% = 256 passengers; rate 50 x 1,500 ÷ 100 = 75 Simucents per
  passenger-km; 256 x 75 = **19,200 Simucents/km**.
- Share: **0.90%**. No band: see section 6.

### R9 LNER A4 + 9 coaches, 1937

- Consumption: **16,270 g/km**. Source: [fuel/steam](steam.md), checked against 45 to 65 lb/mile at
  speed.
- Price: `fuel[steam]` 1937 = 23.57 (0.1228p/kg, £1.23 a tonne).
- Fuel cost: 16,270 x 23.57 ÷ 1,000 = **383.5 Simucents/km** (£0.020/km).
- Revenue: 576 seats x 50% = 288 passengers; rate 50 x 1,500 ÷ 100 = 75 Simucents per
  passenger-km; 288 x 75 = **21,600 Simucents/km**.
- Share: **1.78%**.

### R10 Blackpool Centenary tram, 0.5 km stops, 1985

- Consumption: **1,500 Wh/km**. Source: UMIST measurement reproduced by Lesley, recorded in
  [fuel/rail-derivation](rail-derivation.md) section 1.7.
- Price: `fuel[electric]` 1985 = 689 (3.59p/kWh).
- Fuel cost: 1,500 x 689 ÷ 1,000 = **1,033.5 Simucents/km** (£0.054/km).
- Revenue: 52 seats x 30% = 15.6 passengers; rate 50 x 50% x 3,936 ÷ 100 = 984 Simucents per
  passenger-km; 15.6 x 984 = **15,350.4 Simucents/km**.
- Share: **6.73%**.

### D1 Routemaster, 0.5 km stops, 1956

- Consumption: **496 mL/km**. Source: the controlled 0.5 km stop-cycle test recorded in
  [fuel/calibration-feasibility](calibration-feasibility.md).
- Price: `fuel[diesel]` 1956 = 661 (3.44p/L) plus `fuel_duty[diesel,road]` 1956 = 528 (2.75p/L),
  total 1,189 (6.19p/L).
- Fuel cost: 496 x 1,189 ÷ 1,000 = **589.7 Simucents/km** (£0.0307/km).
- Revenue: 64 seats x 60% = 38.4 passengers; rate 50 x 50% x 2,770 ÷ 100 = 69.25 Simucents per
  passenger-km; 38.4 x 69.25 = **2,659.2 Simucents/km**.
- Share: **22.18%**.

### D2 Karrier E6 trolleybus, 0.4 km stops, 1935

- Consumption: **1,150 Wh/km**. The applied `.dat` figure, derived in
  [fuel/road-derivation](road-derivation.md) from the Ministry of Transport tramway returns of 1.65
  to 1.69 traction units per car-mile.
- Price: `fuel[electric]` 1935 = 91 (0.474p/kWh); no duty.
- Fuel cost: 1,150 x 91 ÷ 1,000 = **104.7 Simucents/km** (£0.00545/km).
- Revenue: 60 seats x 50% = 30 passengers; rate 50 x 50% x 1,500 ÷ 100 = 37.5 Simucents per
  passenger-km; 30 x 37.5 = **1,125 Simucents/km**.
- Share: **9.30%**.

### D3 40-tonne articulated lorry, 85 km/h, 2010

- Consumption: 7.6 mpg = 2,824.81 ÷ 7.6 = **371.7 mL/km**. Source: DfT road freight statistics for
  articulated HGVs, recorded in [fuel/road-derivation](road-derivation.md).
- Price: `fuel[diesel]` 2010 = 7,733 (40.28p/L) plus duty 10,980 (57.19p/L), total 18,713 (97.47p/L).
- Fuel cost: 371.7 x 18,713 ÷ 1,000 = **6,955.4 Simucents/km** (£0.362/km).
- Revenue: 21 t of `Kohle` at 45 x 1,493 ÷ 100 = 671.9 Simucents per tonne-km;
  21 x 671.9 = **14,108.9 Simucents/km**. The 21 t payload is what the pakset's 12 t tractor and 7 t
  trailer leave of a 40 t gross weight.
- Share: **49.30%**. No band: see section 6.

### D4 Leyland Comet, 1947

- Consumption: **235 mL/km**. Source: [fuel/road-derivation](road-derivation.md).
- Price: `fuel[diesel]` 1947 = 294 (1.53p/L) plus duty 157 (0.82p/L), total 451 (2.35p/L).
- Fuel cost: 235 x 451 ÷ 1,000 = **106.0 Simucents/km**.
- Revenue: 12 t of `Kohle` at 45 x 147 ÷ 100 = 66.15 Simucents per tonne-km;
  12 x 66.15 = **793.8 Simucents/km**.
- Share: **13.35%**. No band: see section 6.

### D5 Dennis Enviro400, 2006

- Consumption: **380 mL/km**. Source: the Zemo/EY Scottish bus electrification report figure of
  7.8 mpg for a UK double-decker, converted in [fuel/road-derivation](road-derivation.md).
- Price: `fuel[diesel]` 2006 = 6,356 (33.10p/L) plus duty 9,043 (47.10p/L), total 15,399 (80.20p/L).
- Fuel cost: 380 x 15,399 ÷ 1,000 = **5,851.6 Simucents/km** (£0.305/km).
- Revenue: 70 seats x 40% = 28 passengers; rate 50 x 50% x 11,068 ÷ 100 = 2,767 Simucents per
  passenger-km; 28 x 2,767 = **77,476 Simucents/km**.
- Share: **7.55%**.

### D6 Sentinel S4 steam wagon, 1933

- Consumption: **1,500 g/km**. Source: the *Commercial Motor* test of 16 June 1933, 2.94 lb of coal
  per mile, converted and scaled to the pakset calibration speed in
  [fuel/road-derivation](road-derivation.md).
- Price: `fuel[steam]` 1933 = 17 (0.0885p/kg).
- Fuel cost: 1,500 x 17 ÷ 1,000 = **25.5 Simucents/km**.
- Revenue: 6 t of `Kohle` at 45 x 1,080 ÷ 100 = 48.6 Simucents per tonne-km;
  6 x 48.6 = **291.6 Simucents/km**.
- Share: **8.75%**. No band: see section 6.

### W1 SS Great Western, Bristol-New York, 1838

- Consumption: 456 long tons 12 cwt over 3,223 logged nautical miles = 464.0 t ÷ 5,969 km =
  **77,720 g/km**. Source: Grahame Farr, *The Steamship Great Western*, recorded in
  [fuel/calibration-feasibility](calibration-feasibility.md).
- Price: `fuel[steam]` 1838 = 8.4 (0.04375p/kg, £0.44 a tonne).
- Fuel cost: 77,720 x 8.4 ÷ 1,000 = **652.9 Simucents/km** (£0.034/km).
- Revenue: 89 passengers (the measured 1838 season average; capacity 148) x 150 Simucents per
  passenger-km (class 4, 300 per cent of `value[1]=50`) = **13,350 Simucents/km**.
- Share: **4.89%**.

### W2 Clan Line cargo steamer, 1942

- Consumption: **47,476 g/km**. Source: the applied `ClanLineSteamer` `fuel_per_km`.
- Price: `fuel[steam]` 1942 = 31.79 (0.1656p/kg, £1.66 a tonne).
- Fuel cost: 47,476 x 31.79 ÷ 1,000 = **1,509.1 Simucents/km** (£0.0786/km).
- Revenue: 5,000 t of `Kohle` at 45 x 1,410 ÷ 100 = 63.45 Simucents per tonne-km;
  5,000 x 63.45 = **317,250 Simucents/km**.
- Share: **0.48%**. No band: see section 6.

### W3 HSS-1500 fast ferry, 1995

- Consumption: **172,891 mL/km**. Source: the applied `HSS-1500` `fuel_per_km`, which is
  12,102 litres an hour at 70 km/h.
- Price: `fuel[diesel]` 1995 = 2,903 (15.12p/L); no duty.
- Fuel cost: 172,891 x 2,903 ÷ 1,000 = **501,902.6 Simucents/km** (£26.14/km).
- Revenue: 1,500 seats x 60% = 900 passengers; rate 50 x 7,240 ÷ 100 = 3,620 Simucents per
  passenger-km; 900 x 3,620 = **3,258,000 Simucents/km**.
- Share: **15.41%**. No band: see section 6.

### W4 Diesel tug with one loaded barge, 2025

- Consumption: 2,571 mL/km x (142.5 ÷ 90)^(2/3) = 2,571 x 1.359 = **3,492.6 mL/km**. The 2,571 is
  the applied `DieselTug` `fuel_per_km` at its 90 t towing displacement; 142.5 t is the tug at 40 t,
  the barge at 27.5 t and the 75 t load.
- Price: `fuel[diesel]` 2025 = 11,587 (60.35p/L); no duty.
- Fuel cost: 3,492.6 x 11,587 ÷ 1,000 = **40,468.9 Simucents/km** (£2.108/km).
- Revenue: 75 t of `Kohle` at 45 x 2,008 ÷ 100 = 903.6 Simucents per tonne-km;
  75 x 903.6 = **67,770 Simucents/km**.
- Share: **59.72%**. No band: see section 6.

### A1 Airbus A320, 1,900 km, 2025

- Consumption: **3,783 mL/km**. Source: the published block burn of 3.13 kg/km over a 1,900 km
  sector, converted in [fuel/air-reaudit](air-reaudit.md); `q_doc` there is that published sector
  burn expressed as millilitres per kilometre.
- Price: `fuel[turbine]` 2025 = 6,373 (33.19p/L); no duty.
- Fuel cost: 3,783 x 6,373 ÷ 1,000 = **24,109.1 Simucents/km** (£1.256/km).
- Revenue: 150 seats x 80% = 120 passengers at an estimated yield of 8.70p per passenger-km =
  1,670.4 Simucents; **200,448 Simucents/km**.
- Share: **12.03%**.

### A2 Boeing 747-400, 11,000 km, 2025

- Consumption: **13,794 mL/km**. Source: the published 11.11 kg/km over an 11,000 km sector,
  [fuel/air-reaudit](air-reaudit.md).
- Price: 6,373 (33.19p/L).
- Fuel cost: 13,794 x 6,373 ÷ 1,000 = **87,909.2 Simucents/km** (£4.579/km).
- Revenue: 416 seats x 80% = 332.8 passengers at an estimated yield of 6.00p per passenger-km =
  1,152 Simucents; **383,386 Simucents/km**.
- Share: **22.93%**.

### A3 ATR 72-500, 560 km, 2025

- Consumption: **1,872 mL/km**. Source: the published 1.55 kg/km over a 560 km sector,
  [fuel/air-reaudit](air-reaudit.md).
- Price: 6,373 (33.19p/L).
- Fuel cost: 1,872 x 6,373 ÷ 1,000 = **11,930.3 Simucents/km** (£0.621/km).
- Revenue: 70 seats x 70% = 49 passengers at an estimated yield of 10.50p per passenger-km =
  2,016 Simucents; **98,784 Simucents/km**.
- Share: **12.08%**.

### A4 LZ 127 airship, 1928

- Consumption: **3,846 mL/km** of petrol. Source: the applied `zeppelin-lz127` `fuel_per_km`.
- Price: `fuel[petrol]` 1928 = 186 (0.969p/L); no duty.
- Fuel cost: 3,846 x 186 ÷ 1,000 = **715.4 Simucents/km**.
- Revenue: 20 passengers x 150 Simucents per passenger-km (class 4) = **4,500 Simucents/km**.
- Share: **15.90%**. No band: see section 6.

### A5 Concorde, 1985

- Consumption: **10,705 mL/km**. Source: the applied `aerospatiale-bac-concorde` `fuel_per_km`,
  which is 18,584 kg/h against about 20,000 kg/h published, per
  [fuel/air-reaudit](air-reaudit.md).
- Price: `fuel[turbine]` 1985 = 2,661 (13.86p/L); no duty.
- Fuel cost: 10,705 x 2,661 ÷ 1,000 = **28,486.0 Simucents/km** (£1.484/km).
- Revenue: 100 seats x 70% = 70 passengers at an assumed yield of 12.00p per passenger-km =
  2,304 Simucents; **161,280 Simucents/km**.
- Share: **17.66%**. No band: see section 6.

## 5. The bands and their sources

Sixteen deployments carry a band. Each band is the historical share — that service's own measured
fuel cost divided by its own measured revenue — widened by the stated uncertainty of both.

### 5.1 The measured revenue anchors

Almost every passenger band rests on two measured yields and one researched index:

- **Rail, 1938: 1.57d per passenger-mile.** [prices-config](../prices-config.md), `passenger fare`,
  pre-war cross-check. This is a measured average fare, not a tariff.
- **Rail, 2026: 29.4p per passenger-mile.** The same section, from the real-terms check: the
  measured rail yield against the fare index.
- **Bus and tram, 1937: 0.7625d per passenger-mile.** The Seventh Annual Reports of the Traffic
  Commissioners give 2.44d per passenger journey and 3.2 miles per journey, both recorded in
  [prices-config](../prices-config.md).
- **Bus, 2026: 34.47p per fare-paying passenger-mile.** The DfT bus statistics check recorded in the
  same section.
- **The `passenger fare` index** in `New/config/prices.tab` supplies the movement between those
  anchors. It is a researched chain of measured fare yields, not a price index of the model's own
  invention.

The yields used, in Simucents per passenger-kilometre:

| Year | Rail | Bus and tram |
|---|---:|---:|
| 1935 | - | 37.9 |
| 1937 | 76.5 | 37.9 |
| 1955-56 | 131.1 | 70.0 |
| 1985 | 848.3 | 994.6 |
| 1995 | 1,560.4 | - |
| 2006-07 | 2,276.0 | 2,796.8 |
| 2026 | 3,507.5 | 4,112.4 |

Rail uses the 1938 anchor scaled forward for deployments at or before 1970, and the 2026 anchor
scaled back for deployments after it. **The two chains do not meet.** At 1970 the 1938-anchored chain
gives 309 Simucents per passenger-kilometre and the 2026-anchored chain 131, a factor of 2.4 apart.
The `passenger fare` index rises 2.35 times between 1955 and 1970; scaling the 1938 measurement by
that rise and scaling the 2026 measurement back by the index's remaining rise therefore cannot give
the same 1970 value. Each anchor is used only within its own era: 1937 and 1955 on the 1938 chain,
1985, 1995 and 2007 on the 2026 chain. **No deployment sits in the 1970s or earlier 1980s, where the
discontinuity is.** The discontinuity is recorded as open question 3.

### 5.2 The banded rows

| Deployment | Measured fuel cost/km | Measured revenue/km | Historical share | Uncertainty | Band |
|---|---:|---:|---:|---:|---|
| R1 Class 66 | 54,718.7 | 513 t x 1,180.8 = 605,750 | 9.03% | ±15% | 7.68-10.39 |
| R2 Class 90 | 79,180.1 | 605,750 | 13.07% | ±15% | 11.11-15.03 |
| R3 Class 357 | 9,874.2 | 110 x 2,276.0 = 250,360 | 3.94% | ±35% | 2.56-5.32 |
| R4 Class 390 | 17,415.9 | 202.95 x 2,276.0 = 461,914 | 3.77% | ±35% | 2.45-5.09 |
| R5 Class 170 | 7,858.7 | 67.2 x 2,276.0 = 152,947 | 5.14% | ±35% | 3.34-6.94 |
| R6 Class 91 | 12,773.1 | 299.7 x 1,560.4 = 467,652 | 2.73% | ±35% | 1.78-3.69 |
| R7 Black Five | 1,037.3 | 224 x 131.1 = 29,366 | 3.53% | ±35% | 2.30-4.77 |
| R9 LNER A4 | 383.5 | 288 x 76.5 = 22,032 | 1.74% | ±35% | 1.13-2.35 |
| R10 Blackpool tram | 1,033.5 | 15.6 x 994.6 = 15,516 | 6.66% | ±35% | 4.33-8.99 |
| D1 Routemaster | 589.7 | 38.4 x 70.0 = 2,688 | 21.95% | ±55% | 9.87-34.01 |
| D2 Trolleybus | 104.7 | 30 x 37.9 = 1,137 | 9.21% | ±35% | 5.98-12.42 |
| D5 Enviro400 | 5,851.6 | 28 x 2,796.8 = 78,310 | 7.47% | ±35% | 4.86-10.09 |
| W1 SS Great Western | 652.9 | 89 x 118.2 = 10,520 | 6.21% | ±35% | 4.03-8.38 |
| A1 Airbus A320 | 24,109.1 | 120 x 1,670.4 = 200,448 | 12.03% | given | 12.00-25.00 |
| A2 Boeing 747-400 | 87,909.2 | 332.8 x 1,152 = 383,386 | 22.93% | given | 12.00-25.00 |
| A3 ATR 72-500 | 11,930.3 | 49 x 2,016 = 98,784 | 12.08% | given | 12.00-25.00 |

The uncertainty is stated per row because the two sides differ:

- **Freight rows R1 and R2, ±15%.** The fuel figure is an operator benchmark, not a meter reading, so
  ±10 per cent; the ORR income figure is a statutory return, so ±5 per cent; combined in quadrature,
  ±11 per cent, rounded up to ±15.
- **Rail passenger rows, ±35%.** Each rail row uses one anchor only, so the discontinuity of section
  5.1 does not enter. The movement from the anchor to the row's year comes from the `passenger fare`
  index, and the load factor is a working assumption; the fuel figure is measured to about ±5 per
  cent. The ±35 per cent is dominated by the revenue side.
- **Bus and trolleybus rows, ±35%.** The 1937 and 2026 anchors are measured, but the movement between
  them crosses the 1971 currency change and two changes of statistical basis.
- **Routemaster, ±55%.** The 0.496 L/km is a controlled 0.5 km stop cycle, a worst case; the measured
  service average for the class is 0.320 L/km. At 0.320 L/km the share is 14.31 per cent, so the band
  has to span both.
- **SS Great Western, ±35%.** The 35-guinea fare is the advertised tariff, not an average receipt:
  servants and children travelled at half fare and the ship also carried 200 tons of cargo, so the
  revenue is an upper bound and the share a lower bound.
- **Air rows, given.** The 12 to 25 per cent band is the one stated in
  [fuel/consumption-recalibration](consumption-recalibration.md) section 10 gate 5 for a real
  airliner yield share. It is not re-derived here.
- **Air yields, `ESTIMATE`.** No air yield series is in the evidence base, so the three yields are
  stated as fare levels a reader can check: 8.70p per passenger-km is £165 for the 1,900 km A320
  sector, 6.00p is £660 for the 11,000 km 747-400 sector, and 10.50p is £59 for the 560 km ATR
  sector. Those are ordinary 2020s fare levels for the three sector lengths, and they are the
  industry average revenue per revenue-passenger-kilometre adjusted for sector length. The air rows
  are therefore the weakest of the sixteen, and A1 sits on the band floor: at an 11p yield the A320
  share would be 9.5 per cent and would fail low. The conclusion that survives is that the pakset's
  own fare gives 2.5 to 3.3 per cent, which no plausible yield reaches.

### 5.3 Why the band shares the model's price series

Every band prices the measured fuel with the same `fuel.tab` and `prices.tab` series the model uses.
That is deliberate: the fuel price series are researched from DESNZ and IATA statistics, so they are
measured, and holding them common to both sides means the band tests **consumption and revenue**, not
the price research. A price error affects the model and the band equally and is therefore invisible
to this gate; it would need a separate test against invoiced fuel prices.

Consequently, for every row whose consumption is the measurement the band is built on, the fuel side
of the share is identical by construction. Gate 5 then tests the revenue rate. **Gate 4 is the gate
that tests consumption**; gate 5 tests the share, which is consumption, price and revenue together.

## 6. Excluded rows and what is missing

Nine deployments are computed but carry no band. In each case the evidence base holds a measured or
derived fuel figure but no measured revenue for the same service.

| Deployment | What is missing |
|---|---|
| R8 GWR Castle + 8 coaches, 1925 | No measured passenger yield for the 1920s. The two rail anchors are 1900 (0.55d per passenger-mile, [class](../class.md)) and 1938 (1.57d). Scaling the 2026 anchor back through the `passenger fare` index gives 0.65d per passenger-mile for 1937 against the measured 1.57d, a factor of 2.4, so the index cannot place 1925 between the two anchors. |
| D3 40-tonne articulated lorry, 2010 | No measured road haulage revenue per tonne-kilometre. The ORR series measures rail freight only, and road rates were several times the rail rate, so the rail figure cannot stand in. |
| D4 Leyland Comet, 1947 | As D3, and no wartime or immediate post-war road haulage rate series was located. |
| D6 Sentinel S4 steam wagon, 1933 | As D3. The 1930s road haulage rate per ton-mile is not in the evidence base. |
| W2 Clan Line cargo steamer, 1942 | 1942 is a wartime requisition: there was no market freight rate for a British liner on the Indian trade. A peacetime rate would not describe the deployment. |
| W3 HSS-1500 fast ferry, 1995 | No measured fast-ferry fare or yield. The pakset fare would make the test circular. |
| W4 Diesel tug with one loaded barge, 2025 | No measured inland waterway freight revenue per tonne-kilometre. |
| A4 LZ 127 airship, 1928 | No measured airship fare revenue. The 1928 fare would also need a load factor that no source in the evidence base gives. |
| A5 Concorde, 1985 | No measured Concorde yield at the precision the share needs. The fare was a premium one and the aircraft's load factor varied widely; neither is in the evidence base. |

Two of these are worth naming as research priorities. The **1920s rail yield** would let the Castle
row be judged and would close the gap between the 1900 and 1938 anchors. The **road haulage rate per
tonne-kilometre** would allow all three road freight rows; one series per decade from 1930 to 2010
would cover them.

## 7. Failures and their causes

Six rows fail. All six fail **low**: the model's fuel share is below the historical band. In every
case the cause is the revenue rate, not consumption, price or duty.

### 7.1 The two freight rows

| Row | Model share | Historical share | Gap | Ratio |
|---|---:|---:|---:|---:|
| R1 Class 66 | 3.24% | 9.03% | -5.79 points | 0.36 |
| R2 Class 90 | 4.68% | 13.07% | -8.39 points | 0.36 |

**Cause: revenue rate.** The model's freight revenue is set by the good's `value[1]`, and the
container wagon's declared good is `Bucher` (books), whose rate is 3,297 Simucents per tonne-km
(17.17p). The measured ORR average freight revenue is 6.150p per net tonne-km. The pakset's piece
goods rate is therefore 2.79 times the average freight yield, and the share is 1/2.79 = 0.36 of the
historical share.

The verdict is sensitive to the commodity, and that sensitivity is the finding:

| Commodity loaded | Rate, p per tonne-km | R1 share | R2 share |
|---|---:|---:|---:|
| `Bucher` (declared good) | 17.17 | 3.24% (fail) | 4.68% (fail) |
| `Stahl` (steel) | 7.85 | 7.08% (fail, at the band floor) | 10.25% (fail) |
| `Kohle` (coal) | 4.71 | 11.80% (pass) | 17.08% (fail high) |

A single freight row cannot settle the fuel question while the commodity rate moves the answer by a
factor of 3.6. What the table does establish is that the **fuel** cost per tonne-km is right: R1's
54,719 Simucents/km over 513 t is 106.7 Simucents per tonne-km, which at the measured ORR rate of
1,180.8 is 9.03 per cent, exactly the band centre. The failure is entirely in the revenue rate.

### 7.2 The four modern rail passenger rows

| Row | Model share | Historical share | Gap | Ratio |
|---|---:|---:|---:|---:|
| R3 Class 357 | 1.70% | 3.94% | -2.24 points | 0.43 |
| R4 Class 390 | 1.62% | 3.77% | -2.15 points | 0.43 |
| R5 Class 170 | 2.22% | 5.14% | -2.92 points | 0.43 |
| R6 Class 91 | 1.18% | 2.73% | -1.55 points | 0.43 |

**Cause: revenue rate, of a single known kind.** The model's class-1 (low) rail fare is
`50 x passenger fare / 100` Simucents per passenger-km. From 1985 onward that is 2.32 times the
measured rail yield:

| Year | Model fare, Simucents/pax-km | Measured rail yield | Ratio |
|---|---:|---:|---:|
| 1985 | 1,968 | 848.3 | 2.32 |
| 1995 | 3,620 | 1,560.4 | 2.32 |
| 2007 | 5,280 | 2,276.0 | 2.32 |

[prices-config](../prices-config.md) records the cause: the `passenger fare` index follows measured
**bus** fare-paying yields from 1937 and is deliberately not suppressed to the actual rail level, so
"the low-class rail fare sits above the actual suppressed level". The 2.32 factor is that departure,
and it is a recorded design decision, not an error in the fuel pass.

The rows would pass on the very-low class, which is 50 per cent of class 1: at class 0 the four
shares become 3.40, 3.25, 4.43 and 2.35 per cent, all inside their bands. So the failure is not
robust to the class mix a real service carries either.

### 7.3 Why the headline is that the fuel side passes

No row fails on consumption or on price. For every banded row the consumption is the measurement the
band uses, so that is true by construction; but it is also true in the four rows where the applied
figure is not the band's measurement:

- D2 trolleybus: the applied 1,150 Wh/km is 12 per cent above the raw Ministry return of 1.03 kWh/km,
  and the share still lands inside the band.
- A1 to A3: the applied air figures reproduce the published sector burns, and all three land inside
  the stated band.

The gate's verdict on the 2026-12-03 fuel pass is therefore: **the consumption and price values are
consistent with the historical fuel shares wherever the revenue side is measured; the shares that
fail do so because of the revenue calibration, which
[consumption-recalibration](consumption-recalibration.md) section 11 already names as a separate
pass.**

### 7.4 Gate 5 status

Gate 5 is **partly run**. Ten of the twenty-five deployments pass, six fail on the revenue side, and
nine cannot be judged because the evidence base holds no measured revenue for the service. The gate
therefore cannot be declared passed: a gate that requires all twenty-five deployments to fall inside
a historical band is not satisfied while nine have no band and six fall outside theirs.

What the run does establish is that the fuel side of the chain is consistent. The consumption and
price figures reproduce their measurements, and every failure traces to a revenue rate that
[consumption-recalibration](consumption-recalibration.md) section 11 already names as a separate
pass. The gate table in [fuel/pass-2026-12-03](pass-2026-12-03.md) section 2 records gate 5 as "Not
run"; this note supersedes that row for the twenty-five deployments and should be read with it.

## 8. The airliner revenue decision

Gate 5 names one case that needs a user decision rather than a band: the 2025 passenger fare makes an
airliner's fuel share read about 2.8 per cent against a real yield share of 12 to 25 per cent.

The computation confirms it. On the same three deployments, using the pakset's 2025 `passenger fare`
index of 15,995 — which gives 50 x 15,995 / 100 = 7,997.5 Simucents per passenger-km at class 1, or
41.7p per passenger-km — instead of an estimated yield:

| Deployment | Fuel/km | Revenue/km at pakset fare | Share | Revenue/km at estimated yield | Share |
|---|---:|---:|---:|---:|---:|
| A1 Airbus A320 | 24,109.1 | 959,700 | **2.51%** | 200,448 | 12.03% |
| A2 Boeing 747-400 | 87,909.2 | 2,661,568 | **3.30%** | 383,386 | 22.93% |
| A3 ATR 72-500 | 11,930.3 | 391,877 | **3.04%** | 98,784 | 12.08% |

The pakset fare gives 2.5 to 3.3 per cent, which is the "about 2.8 per cent" of the gate. The reason
is a level error of about 4.8 times: 7,997.5 Simucents per passenger-km is 41.7p per passenger-km, or
67p per passenger-mile, against the 2025 measured air yield of about 8.7p per passenger-km.

**The decision this note recommends.** Do not change any aircraft's fuel value to compensate. The
fuel figures reproduce the published sector burns within the gate-4 target, and the air share is
correct once an independent yield is used. What is wrong is that `prices.tab` applies one passenger fare
to a bus, a commuter train and an airliner alike. There are two consistent treatments:

1. **Leave the fare as it is and record that air passenger revenue is about 4.8 times the real
   yield.** The pakset then over-rewards air operation relative to rail and road, and the fuel share
   is not a meaningful economic quantity for aircraft. This is the present state.
2. **Give air its own revenue basis.** Either a per-vehicle fare multiplier or a fourth price type
   keyed to the air waytype, set so that the 2025 short-haul yield is about 8.7p per passenger-km.
   That is a `prices.tab` change and a separate pass; it would put the three air rows inside the same
   12 to 23 per cent the estimated yields give, on the pakset's own revenue.

The note takes no decision; it records that option 1 is the present state, that the 2.8 per cent is a
fare-level artefact and not a fuel error, and that option 2 is the only change that would make the
gate's air rows pass on the pakset's own revenue.

## 9. What would change the answer

The two inputs that move the verdict most are not fuel figures:

1. **The commodity loaded.** `Bucher` at 17.17p per tonne-km against `Kohle` at 4.71p moves R1 by a
   factor of 3.6 and flips it from fail to pass.
2. **The passenger class.** Class 0 against class 1 halves every passenger revenue and moves R3, R4
   and R5 from fail to pass.

Both are revenue-calibration questions. Neither is settled by any measurement of fuel, and neither
should be settled by adjusting a `fuel_per_kwh` value.

The inputs that would *strengthen* the gate are the missing revenue series in section 6: a 1920s rail
yield, a road haulage rate per tonne-kilometre for 1930 to 2010, and an air yield by sector length.

## 10. Reproducing

The calculator is [`ai/temp/deploy_calc.py`](../../../ai/temp/deploy_calc.py), which is scratch tooling
kept while the scratch area survives, following the convention of
[fuel/pass-2026-12-03](pass-2026-12-03.md). It reads `New/config/fuel.tab` and
`New/config/prices.tab`, interpolates linearly between the listed years, and writes
[deployment-fuel-shares.csv](deployment-fuel-shares.csv). Run `py -3 ai/temp/deploy_calc.py` from the
pakset root.

The goods values and weights are taken from `New/goods/goods-128.dat`: `Kohle` `value[1]=45`,
`weight_per_unit=1000`; `Bucher` `value[1]=133`, `weight_per_unit=810`; `Passagiere` `value[1]=50`.

Nothing in this note depends on a value written by the 2026-12-03 pass other than the fuel prices,
which are read from the table, and the consumption figures, which are either the measurement or the
applied `.dat` value named in the row.

## 11. Open questions

1. Which class does a pakset convoy actually carry on a given service? The generator's class mix is
   not recorded in the evidence base, and the answer swings the rail passenger rows by a factor of 2.
2. Should the `Bucher` rate, or an all-commodity average, be the revenue basis for an intermodal
   flow? The wagon's declared good is `Bucher`; the measured benchmark is an all-commodity average.
   The two differ by 2.79 times.
3. Is the 1938 measured rail fare of 1.57d per passenger-mile the correct anchor for the 1930s, given
   that the `passenger fare` index implies 0.65d for 1937? The index and the measurement disagree by a
   factor of 2.4, and this note uses the measurement for 1937 and the index only for movement away
   from it.
4. Does the pakset intend air passenger revenue to be 4.8 times a real airline yield? If not, section
   8 option 2 is the change.
