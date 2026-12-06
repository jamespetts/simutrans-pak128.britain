---
status: draft
verified: none
---
# Climate Change Levy and industrial electricity prices

**Covers**: the scope and rate of the Climate Change Levy (CCL) for electricity used in railway,
tramway and metro traction; the statutory exemptions and their history; and the DESNZ series for
the price of electricity bought by manufacturing industry, 1970 to 2026, in
[electricity-price-series.csv](electricity-price-series.csv).

Read this before writing a `fuel_duty[electric]` series, before treating a CCL-inclusive
electricity price as the cost to a railway, or before quoting the manufacturing electricity price
for any year. The decision it answers is in [consumption-recalibration](consumption-recalibration.md)
§5.3; the other fuels are in [oil-and-power](oil-and-power.md).

## 1. What the levy is, and which fuels it reaches

The CCL is imposed by section 30 of and Schedule 6 to the Finance Act 2000, and is charged on
"taxable supplies" of "taxable commodities" (Schedule 6 paragraphs 2 and 3).
`[LITERATURE:https://www.legislation.gov.uk/ukpga/2000/17/schedule/6]`

| Fuel | Within the levy? | Provision and reason |
|---|---|---|
| Electricity | Yes | Sch. 6 para. 3(1)(a) |
| Gas in a gaseous state supplied by a gas utility | Yes | Sch. 6 para. 3(1)(b) |
| Petroleum gas and other gaseous hydrocarbon in liquid state (LPG) | Yes | Sch. 6 para. 3(1)(c) |
| Coal and lignite | Yes | Sch. 6 para. 3(1)(d) |
| Coke and semi-coke of coal or lignite | Yes | Sch. 6 para. 3(1)(e) |
| Petroleum coke | Yes | Sch. 6 para. 3(1)(f) |
| Hydrocarbon oil within the Hydrocarbon Oil Duties Act 1979 | **No** | Sch. 6 para. 3(2)(a): it already bears hydrocarbon oil duty |
| Road fuel gas within the Hydrocarbon Oil Duties Act 1979 | **No** | Sch. 6 para. 3(2)(a), same reason |
| Waste within the Environmental Protection Act 1990 | **No** | Sch. 6 para. 3(2)(b) |

The exclusion of road fuels is a rule against charging two energy duties on one fuel, not a
judgement about carbon content. Railway diesel is hydrocarbon oil, outside the CCL, and bears
hydrocarbon oil duty at the rebated rate. Electricity has no other duty, so it is inside. Domestic
and non-business charity use are excluded (paragraphs 8 and 9). The levy is administered by HM
Revenue and Customs (HMRC), having passed from the Commissioners of Customs and Excise.

## 2. It is a rate per kilowatt-hour, not a percentage

Paragraph 42(1) sets a Table of specific amounts: electricity and gas per kilowatt hour, every
other commodity per kilogram. The levy on electricity is therefore an additive series in pence per
kilowatt hour, which can be added directly to a price series in the same unit. It is not a
percentage of the supply price.

The only percentage is the reduced rate for a participant in a climate change agreement (CCA):
paragraph 42(1)(ba) charges a reduced-rate supply of electricity at 8 per cent of the amount
otherwise payable, a 92 per cent discount, applied to the levy and not to the supply price. The
Table in the current text of paragraph 42(1) states £0.00827 per kilowatt hour, the rate for
supplies on or after 1 April 2027, substituted by section 100 of the Finance Act 2026; the rate in
force for 2026-27 is £0.00801.

## 3. Railway, tramway and metro traction

### 3.1 The exemption

Paragraph 12(1) exempts a supply of a taxable commodity if the commodity is to be burned, or in the
case of electricity consumed: (a) to propel a train; (b) to propel a non-railway vehicle carrying
passengers, meaning one designed or adapted to carry at least 12; (c) in a railway vehicle, or a
non-railway vehicle, while it is being used for, or for purposes connected with, transporting
passengers; (d) in a railway vehicle while it is being used for, or for purposes connected with,
transporting goods; or (e) in a ship on a voyage any part of which is beyond the seaward limit of
the territorial sea. `[LITERATURE:https://www.legislation.gov.uk/ukpga/2000/17/schedule/6/paragraph/12]`

"Railway vehicle" and "train" take the meaning in section 83 of the Railways Act 1993; a railway
vehicle "includes anything which, whether or not it is constructed or adapted to carry any person
or load, is constructed or adapted to run on flanged wheels over or along track". A tram is
therefore a railway vehicle, and a tramcar carrying passengers falls within paragraph 12(1)(c)
whether or not it is a "train".

Sub-paragraph (3) removes the exemption for passengers carried to, from or within a place of
entertainment, recreation or amusement, or a place of cultural, scientific, historical or similar
interest, where the person supplied (or a connected person) supplies the right of admission. HMRC
gives theme-park transport and "trams within museums" as examples outside the exemption.
`[LITERATURE:https://www.gov.uk/government/publications/excise-notice-ccl13-climate-change-levy-reliefs-and-special-treatments-for-taxable-commodities]`

### 3.2 The 2011 partial suspension, and what it does not reach

The Climate Change Levy (Suspension of Transport Exemption) Order 2011 (S.I. 2011/1025), made
31 March 2011 and in force 1 April 2011, provides that paragraph 12 does not apply to a supply made
on or after 1 April 2011 of a commodity to be burned or consumed to propel a train, or in a
railway vehicle, while the train or vehicle is used for (a) transporting goods by services operated
exclusively or primarily for that purpose, or (b) transporting passengers by open access services.
Article 4 defines an "open access service" as a railway service provided otherwise than under a
franchise agreement within section 23 of the Railways Act 1993 or any other public service contract
within Regulation (EC) No 1370/2007, and which is not a heritage railway service. The explanatory
note states the purpose: to suspend the exemption "for open access passenger rail services and
rail freight services". `[LITERATURE:https://www.legislation.gov.uk/uksi/2011/1025/made]`

The Order was made under the Budget resolution of 29 March 2011, whose effect was enacted by
section 79 of the Finance Act 2011; that section provides the power to suspend paragraph 12 by
order and also modified paragraph 42.
`[LITERATURE:https://www.legislation.gov.uk/ukpga/2011/11/section/79]`
The Order has not been amended: legislation.gov.uk holds it in its original format only.

The result is not "rail is liable from 2011":

| User of the electricity | 1 April 2001 to 31 March 2011 | 1 April 2011 to 2026 |
|---|---|---|
| Passenger service under a franchise agreement or other public service contract | Exempt | **Exempt** |
| Passenger service run by a public body outside such a contract | Exempt | Exempt on the intended reading; see §8 |
| Open access passenger service | Exempt | **Liable** |
| Rail freight service operated exclusively or primarily for goods | Exempt | **Liable** |
| Heritage railway service | Exempt | **Exempt** |
| Tramway, light rail and metro | Exempt | Exempt where run under a public service contract or as a public service; see §8 |
| Trolleybus and other non-rail vehicle carrying 12 or more passengers | Exempt | **Exempt** |
| Station, office, depot, workshop and signalling supply | Liable | **Liable** |

The exemption attaches to the **use** of the commodity, not to the identity of the user. HMRC
states that a third party receiving the supply may give the supplier certificate on behalf of the
consumer "because the legislation governing that exemption refers to the use of the taxable
commodity for a purpose rather than by a person", so a traction contract held by a network operator
and passed to train operators can be certified.
`[LITERATURE:https://www.gov.uk/government/publications/excise-notice-ccl13-climate-change-levy-reliefs-and-special-treatments-for-taxable-commodities]`

That the exemption is live in 2026 is confirmed by the answer of 16 July 2026 to written question
HL1756: "energy supplies used in certain forms of transport are exempt from the main rate of
Climate Change Levy ... This includes electricity used to electrify rail lines".
`[LITERATURE:https://questions-statements.parliament.uk/written-questions/detail/2026-07-07/HL1756]`

### 3.3 Traction supply distinguished from station and office supply

Paragraph 12 reaches consumption to propel a train and consumption in a vehicle carrying passengers
or goods. It does not reach station buildings, ticket offices, retail units and administrative
offices; depots, workshops and carriage-washing plants, except the part consumed in a vehicle; or
signalling, points heating and lineside telecoms, which are neither propulsion nor consumption in
a vehicle. Those are taxable supplies at the full rate, or the CCA reduced rate where the user holds
an agreement. `[UNVERIFIED]` HMRC publishes no ruling on signalling load; the conclusion follows
from the exhaustive list in paragraph 12(1).

This matters here because the Simutrans-Extended engine charges traction energy only, through
`fuel_per_km` and the `fuel[...]` price series. No engine field consumes a building electricity
price, so the liability on station and office supply has no place to be charged.

### 3.4 Coal for steam traction

Coal, coke and petroleum coke are taxable commodities (Sch. 6 para. 3(1)(d) to (f)), charged per
kilogram. Coal burned to propel a heritage steam train is nevertheless exempt under paragraph
12(1)(a), because a heritage railway service is expressly outside the definition of "open access
service" and so outside the 2011 suspension. Coal burned in a station boiler or workshop is liable.
The QEP coal series in [coal](coal.md) excludes the CCL, which matches the exempt heritage user but
understates an industrial coal user's cost after 1 April 2001.

## 4. Climate change agreements and the renewable-source exemption

A CCA is a voluntary agreement between an energy-intensive sector and the Environment Agency,
under which the sector accepts energy or emissions targets in return for a reduced rate of CCL.
The scheme covers eligible energy-intensive sectors: 53 industrial sectors across more than 9,000
sites in the 2013 to 2023 scheme. `[LITERATURE:https://www.gov.uk/guidance/climate-change-agreements]`
The reduced rate is 8 per cent of the main rate for electricity from 1 April 2020, 7 per cent from
1 April 2019, 10 per cent from 1 April 2013, 35 per cent from 1 April 2011 and 20 per cent from
1 April 2005, so the discount is 92 per cent at present.
`[LITERATURE:https://www.gov.uk/government/statistics/environmental-taxes-bulletin/environmental-taxes-bulletin-historical-rates]`
Railway, tramway and metro operation is not a CCA sector, so a train operator cannot obtain the
reduced rate for traction electricity. A steelworks or cement plant served by rail does pay a
different rate on its own electricity; that difference is not modelled, because the pakset (the
object set this repository compiles for Simutrans-Extended) prices the railway's traction and not
the customer's process electricity.

Paragraphs 19 and 20 exempted a supply of renewable-source electricity made under a contract
containing a renewable source declaration, subject to conditions in Part IV of the Climate Change
Levy (General) Regulations 2001. Section 49 of the Finance (No. 2) Act 2015 narrowed it, so that
from 18 November 2015 only electricity generated before 1 August 2015 could be renewable source
electricity; section 144 of the Finance Act 2016 closed it for electricity supplied on or after
1 April 2018. A purchaser of a green tariff therefore paid no CCL on the renewable portion between
2001 and 31 July 2015, and the exemption ran down to 31 March 2018. Neither relief applies to
traction electricity in 2026, and neither can be modelled, because no series states what share of
a railway's traction electricity was renewable-source while the exemption ran.

The Climate Change Levy (General) Regulations 2001 (S.I. 2001/838, as amended) deal with
accounting and returns (Part II), certificates for excluded, exempt and reduced-rate supplies
(Part III, regulations 34 to 45, with the certificate and payment method in Schedule 1),
renewable source electricity (Part IV), combined heat and power stations (Part IVA), and
self-supply and small-scale users (Part V). Regulations 44 and 45 concern facilities covered by a
climate change agreement. The Regulations create the certificate procedure by which an exempt user
claims relief; they do not create or extend the transport exemption, which is in the Act.
`[LITERATURE:https://www.legislation.gov.uk/uksi/2001/838/contents]`

## 5. Rate history, pence per kilowatt hour

The rate is set for supplies treated as taking place on or after 1 April. The p/kWh value is the
statutory £/kWh rate multiplied by 100.

| Operative date | p/kWh | Authority |
|---|---|---|
| 1 April 2001 | 0.430 | Finance Act 2000 Sch. 6 para. 42(1), as enacted |
| 1 April 2007 | 0.441 | Finance Act 2006 s. 171 |
| 1 April 2008 | 0.456 | Annual Finance Act |
| 1 April 2009 | 0.470 | Annual Finance Act; unchanged to 31 March 2011 |
| 1 April 2011 | 0.485 | Annual Finance Act |
| 1 April 2012 | 0.509 | Annual Finance Act |
| 1 April 2013 | 0.524 | Annual Finance Act |
| 1 April 2014 | 0.541 | Annual Finance Act |
| 1 April 2015 | 0.554 | Annual Finance Act |
| 1 April 2016 | 0.559 | Annual Finance Act |
| 1 April 2017 | 0.568 | Annual Finance Act |
| 1 April 2018 | 0.583 | Annual Finance Act |
| 1 April 2019 | 0.847 | Annual Finance Act |
| 1 April 2020 | 0.811 | Annual Finance Act |
| 1 April 2021 | 0.775 | Finance Act 2020 s. 93; unchanged to 31 March 2026 |
| 1 April 2026 | 0.801 | Finance Act 2025 s. 75 |
| 1 April 2027 | 0.827 | Finance Act 2026 s. 100 |
| 1 April 2028 | 0.827 | Finance Act 2026 s. 100 |

The statutory £/kWh figures to 1 April 2025 are those in HMRC's *Environmental Taxes Bulletin
historical rates*, Table 1, the authoritative consolidated record; the 2026 to 2028 rates are from
the HMRC rates page and the sections cited.
`[LITERATURE:https://www.gov.uk/government/statistics/environmental-taxes-bulletin/environmental-taxes-bulletin-historical-rates]`
`[LITERATURE:https://www.gov.uk/guidance/climate-change-levy-rates]` A Northern Ireland gas rate
changed on 1 November 2013; the electricity rate did not. The 2019 increase is the largest in the
levy's history, from 0.583 to 0.847 p/kWh, a rise of 45 per cent (**computed**: 0.847 ÷ 0.583 =
1.453).

## 6. The manufacturing-industry electricity price series

### 6.1 The table, the column and the basis

The series is the Department for Energy Security and Net Zero (DESNZ) *Quarterly Energy Prices*
(QEP) table 3.1.3, "Average prices of fuels purchased by the manufacturing industry excluding the
Climate Change Levy, in original units, annually, in Great Britain"; its electricity column is
headed "Electricity: Average (Pence per kWh)", column U of the published workbook, because
electricity's original unit is already the kilowatt hour. Table 3.1.4 carries the same series for
every fuel in pence per kilowatt hour from 1990; table 3.1.3 starts in 1993. Both are in one
workbook, `table_311_314.xlsx`.
`[LITERATURE:https://www.gov.uk/government/statistical-data-sets/prices-of-fuels-purchased-by-manufacturing-industry]`

The cover sheet states: "Data is presented excluding the Climate Change Levy (CCL) and in current
(cash) terms." Note 1 states: "Average prices paid (exclusive of VAT) by respondents to a
Department for Energy Security and Net Zero survey of some 600 manufacturing sites", and "the
average price for each size of consumer is obtained by dividing the total quantity of purchases,
for each fuel, into their total value". Both CCL and VAT are excluded, and the average is
quantity-weighted, not a mean of the four quarters. The population is manufacturing industry in
**Great Britain**, not the whole United Kingdom and not the whole of industry.

The CSV's `grade` column uses three values. `OFFICIAL` is a figure published on this
manufacturing-industry basis. `OFFICIAL-OTHER-BASIS` is a published official figure on a
different population or method, stated in the row. `DERIVED` is arithmetic on published figures,
with the arithmetic shown in this note.

### 6.2 The key years

| Year | Manufacturing electricity price, p/kWh, net of CCL and VAT |
|---|---|
| 1990 | 3.718 |
| 2000 | 3.469 |
| 2010 | 6.512 |
| 2020 | 9.485 |
| 2025 | 16.187 |
| 2026 | 17.397 (two quarters only, `DERIVED`) |

### 6.3 Before 1990

The purchase survey begins in 1990; the workbook states that table 3.1.4 is available back to 1990
and table 3.1.1, quarterly in original units, to 1989. No table of the Digest of UK Energy
Statistics (DUKES) giving the same manufacturing survey before 1990 was located. What DUKES
publishes is a different quantity: the supply industry's revenue divided by its unit sales to
**all** industrial consumers, not the price paid by a sample of manufacturing sites.

The CSV carries that series for 1970 to 1989, graded `OFFICIAL-OTHER-BASIS`, from two
parliamentary answers: 1970 to 1985 from HC Deb 3 June 1986 vol 98 cc463-4W, source stated as the
*Digest of United Kingdom Energy Statistics*
`[LITERATURE:https://api.parliament.uk/historic-hansard/written-answers/1986/jun/03/electricity-prices]`,
and 1986 to 1989 from HC Deb 4 November 1992 vol 213 cc308-9W, source stated as the International
Energy Agency (IEA) *Energy Prices and Taxes*, UK industrial price excluding VAT
`[LITERATURE:https://api.parliament.uk/historic-hansard/written-answers/1992/nov/04/electricity]`.
The IEA series reproduces the DUKES figures to two decimal places in the four overlapping years
(1982: 3.44 against 3.448; 1983: 3.46 against 3.465; 1984: 3.46 against 3.482; 1985: 3.58 against
3.589), so the two answers describe substantially the same series. The join to QEP at 1989/1990 is
smooth: 3.73 against 3.718, a fall of 0.3 per cent (**computed**: 3.718 ÷ 3.73 = 0.9968). The 1985
value is marked provisional in the 1986 answer.

The basis changes at 1990 in population (all industrial consumers, then manufacturing only), method
(supply-industry revenue per unit sold, then a purchase survey), weighting and geography. The 1970
to 1989 rows must not be averaged with the 1990 to 2026 rows without saying so.

### 6.4 2026

The 2026 row is the unweighted mean of the two published quarters of table 3.1.2, column
"Electricity: Average": Q1 is 17.434616 p/kWh and Q2 is 17.359779, so (17.434616 + 17.359779) ÷ 2
= 17.397198. It is graded `DERIVED`. The annual figure is quantity-weighted and will not equal the
mean: for 2025 the four quarters (18.431505, 16.690128, 16.420220, 16.943728) have a simple mean of
17.121395 against a published annual value of 16.186833, 5.5 per cent lower. Q2 2026 is provisional
in the September 2026 release.
`[LITERATURE:https://www.gov.uk/government/statistics/quarterly-energy-prices-september-2026]`

### 6.5 What the series does not measure

1. **A railway traction price.** No published British series of railway traction electricity prices
   was located. A railway buys at very high voltage and high load factor on a contract no table
   samples.
2. **A large-consumer price.** In 2025 the "Small" band paid 27.203 p/kWh, the average 16.187 and
   the "Large" band 14.978, so the average is 8.1 per cent above the large-consumer price
   (**computed**: 16.187 ÷ 14.978 = 1.081); in 1990 it was 14.3 per cent above (3.718 against
   3.253). A railway is a large consumer, so the average overstates what it would pay.
3. **A CCL-inclusive price.** For an exempt user the series is the correct gross price. For a
   liable user it understates the cost by the levy: 0.775 p/kWh in 2025, 4.8 per cent of the price
   (**computed**: 0.775 ÷ 16.187 = 0.0479).
4. **A real-terms series.** It is nominal. No deflation has been applied and none should be, when
   the value is used as a cash cost in the year it is charged.

## 7. Is a `fuel_duty[electric]` series needed?

**No.** For the users this pakset models the statutory position is exemption, so the correct duty
is the default of zero and no series should be written.

1. The pakset's electric users are passenger railway, tramway, metro, trolleybus and battery or
   fuel-cell charging. Passenger railway traction is exempt under paragraph 12(1)(a) and (c) where
   the service runs under a franchise agreement or other public service contract, which is the
   ordinary case; heritage services are expressly outside the 2011 suspension; tramway, light rail
   and trolleybus traction are exempt under paragraph 12(1)(c) and, for a trolleybus, 12(1)(b).
2. The engine's duty key carries an engine and a waytype, not a traffic type. `rail` carries both
   passenger and freight vehicles, so a non-zero `fuel_duty[electric,rail]` would charge the exempt
   passenger service in order to reach the liable freight service, and the error would fall on the
   larger user.
3. The liable uses are station, office, depot and signalling supply, which are not modelled: the
   engine charges traction energy through `fuel_per_km` only.
4. Because the traction user is exempt, a `fuel[electric]` series excluding the CCL is not an
   approximation for rail but the exact statutory basis. The choice in
   [consumption-recalibration](consumption-recalibration.md) §5.1 is therefore correct on this
   ground as well as on the bulk-purchase ground.

If the pakset later gives open access passenger or electric freight traction its own engine or
waytype key, the duty is the calendar-year rate, weighted three months at the old rate and nine at
the new because the rate changes on 1 April. The values below are `DERIVED` from §5 and are **not**
to be written unless that split exists:

| Year | p/kWh | Year | p/kWh |
|---|---|---|---|
| 2011 | 0.481 | 2019 | 0.781 |
| 2012 | 0.503 | 2020 | 0.820 |
| 2013 | 0.520 | 2021 | 0.784 |
| 2014 | 0.537 | 2022 | 0.775 |
| 2015 | 0.551 | 2023 | 0.775 |
| 2016 | 0.558 | 2024 | 0.775 |
| 2017 | 0.566 | 2025 | 0.775 |
| 2018 | 0.579 | 2026 | 0.795 |

Worked examples: 2011 = (3 × 0.470 + 9 × 0.485) ÷ 12 = 0.481; 2019 = (3 × 0.583 + 9 × 0.847) ÷ 12
= 0.781; 2026 = (3 × 0.775 + 9 × 0.801) ÷ 12 = 0.795.

## 8. Open questions

- **Does "open access service" catch a passenger railway outside a franchise or public service
  contract?** The definition in article 4 of S.I. 2011/1025 is residual: a service is an open access
  service if it is not provided under a franchise agreement or other public service contract and is
  not a heritage service. On the literal words, London Underground, a municipal tramway and any
  passenger service run directly by a public body would be within it and liable from 1 April 2011.
  That is unlikely to be intended and no HMRC statement applying it was found. The pakset assumes
  exemption for a public-service passenger railway; the point is recorded, not resolved.
- **Has HMRC's guidance been updated for the 2011 suspension?** Excise Notice CCL1/3, updated
  24 March 2026, describes the transport exemption in full and does not mention that it was
  suspended for rail freight and open access passenger services. The Order is the operative law;
  the guidance is incomplete. Check the Order, not the notice, for any freight case.
- **What does a railway actually pay for traction electricity?** No published British series was
  found. The manufacturing average, the large-consumer band and any contract price differ by an
  unknown amount that would move the electrification break-even.
- **Should the pakset use the large-consumer band rather than the average?** The average is
  8.1 per cent above the large band in 2025 and 14.3 per cent above it in 1990. The current choice
  is the average, for the reasons in [consumption-recalibration](consumption-recalibration.md)
  §5.1; this note records the size of the departure rather than reopening it.
