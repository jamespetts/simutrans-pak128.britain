---
status: draft
verified: New working tree, 2026-12-14 (hovercraft traction types; fuel_duty[turbine,water]);
  New master @ 2e423538d +
  uncommitted duty pass 2026-12-05 (gas-oil 1947-1968 and avgas
  1982-2012 corrections applied 2026-12-05)
---
# Hydrocarbon oil duty on road fuels, 1909-2026

**Covers**: the statutory excise duty on road petrol and road diesel (DERV) in the United Kingdom,
by calendar year, in nominal pence per litre; the rebated gas oil rate for railway and marine
diesel; the aviation gasoline rate and the aviation turbine fuel rebate; the VAT and purchase tax
treatment; and the reconciliation against DESNZ *Quarterly Energy Prices* (QEP) table 4.1.2 for
1990-2026. Data: [duty-series.csv](duty-series.csv) for the road series; the rebated gas-oil
and avgas series are tabulated in sections 6.1, 6.2 and 7 and applied in `New/config/prices.tab`. Parent:
[fuel-evidence](../fuel-evidence.md). Related: [oil-and-power](oil-and-power.md),
[road](road.md), [consumption-recalibration](consumption-recalibration.md).

## Terms

- **DERV**: diesel for road vehicles, charged at the full hydrocarbon oil duty.
- **Hydrocarbon oils**: the statutory class of oil products charged. **Light oil** is the fiscal
  class that includes petrol; **heavy oil** is the class that includes diesel.
- **Rebated gas oil** (red diesel): heavy oil for non-road use, charged at the duty less a statutory
  rebate. Railway and marine diesel are in this class.
- **ppl**: pence per litre, nominal. Nothing here is inflation-adjusted.
- **Old pence**: pre-decimal pence of 1/240 of a pound; 1 old penny = 0.4166667 decimal pence.
- **DESNZ**: the Department for Energy Security and Net Zero.
- **HMRC**: HM Revenue and Customs. **VAT**: value added tax. **IFS**: Institute for Fiscal Studies.
- **FA**: a Finance Act; **HC Deb**: a House of Commons debate recorded in Hansard.
- **QEP**: DESNZ *Quarterly Energy Prices*. Table 4.1.2 is the annual retail price table; the
  "4.1.2 (excl VAT)" sheet gives monthly prices excluding VAT and excluding VAT and duty.
- **TBRM**: HM Treasury, *Tax Benefit Reference Manual 2009-10*, table 4.11c, "Rates of specific
  duties on fuel".
- **HODA**: the Hydrocarbon Oil Duties Act 1979.
- **ULSP** and **ULSD**: ultra low sulphur petrol and ultra low sulphur diesel.
- **Dominant rate**: the rate in force for the most days of the calendar year. It is the CSV value.
  Mid-year changes are in the `note` column; the day-weighted average is used for the QEP check.

## 1. Result

The CSV has 118 rows, 1909-2026. Petrol duty exists in every year except 1921-1927. Road diesel is
recorded from 1928; before 8 August 1935 it was nil or 1d per gallon because heavy oil received the
full rebate and road use was not excluded from it. The 2025 rate is **52.95 ppl for petrol and
52.95 ppl for diesel**. The rate was 52.95 ppl from 23 March 2022 to 31 October 2026. The 2026 row
records 52.95 ppl for January-October; QEP shows 57.95 ppl in November 2026 (section 5.6).

Four structural findings:

1. From 1928 the duty was a general hydrocarbon oil duty, not a motoring duty. Light oil and heavy
   oil used as road fuel paid the same rate from 8 August 1935 to 1977.
2. At the conventional DERV rate, road diesel was cheaper than petrol only from 2 July 1981 to
   28 November 1994. They were equal from 8 August 1935 to 1977; diesel was **more** expensive from
   30 March 1977 to 25 March 1980; they were equal again from 29 November 1994. The ULSD rate
   introduced in 1997 was 1p below petrol in 1997-1998 and equal from 1999.
3. The 1981 diesel discount was 10p per gallon including VAT, or 1.91 ppl. The larger 1997-2008
   discounts were the ultra low sulphur diesel (ULSD) differential, not a general diesel discount.
4. QEP reconciles to the statute within 0.25 ppl in every year from 1990 to 2025 except the
   1990-1991 DERV series (section 5.4) and the 1997-1999 DERV grade switch (section 5.5).

## 2. Method

**Annual value.** The statute gives a rate and an effective date. Where a rate changed during a
year, the CSV records the rate in force for the most days, counting the change date once. For
example, the 2s 9d rate was in force for 315 days of 1964 and the 3s 3d rate for 51, so 1964 records
2s 9d. The day-weighted average used in section 5 is `sum(rate x days) / days in the year`.

**Conversion.** Before 1 January 1978 the statute states pence per imperial gallon:

    ppl = old pence per gallon x (0.4166667 / 4.54609) = old pence per gallon x 0.0916523

The gallon is 4.54609 litres; 0.4166667 converts old pence to decimal pence. Examples: 4d = 0.367
ppl; 30d (2s 6d) = 2.750; 54d (4s 6d) = 4.949; 72d (6s) = 6.599. The 1978 metric rates are the
gallon rates rounded to 0.1 ppl: 6.60 x 4.54609 = 30.004p and 7.70 x 4.54609 = 35.005p.

**Grades.** Petrol: unleaded carried a rebate below leaded from 17 March 1987. The CSV uses the
leaded rate to 1988 and the unleaded rate from 1989, because the leaded rate is the continuous full
light oil rate and the 1989 unleaded rate is the grade whose QEP series runs to 2026. The unleaded
rates for 1987-1988 are in section 3.3. Diesel: the CSV uses DERV to 1997 and ULSD from 15 August
1997 to 2008, when the grades were aligned; the conventional diesel rate was higher and is in
section 3.3.

**Claim grades.** STATED where the source states ppl (1978-2026). DERIVED where a gallon rate is
converted, or where the DERV rate follows from the rebate structure (1909-1977). MEASURED and
ESTIMATE are not used. The tags are defined in [claim-tags](../claim-tags.md).

## 3. The statutory series

### 3.1 Petrol and light oil, 1909-1977

Section 84 of the Finance (1909-10) Act 1910 imposed 3d per gallon: customs from 30 April 1909,
excise from 1 June 1909. Section 10 of the Finance (No. 2) Act 1915 added 3d from 22 September 1915,
making 6d; the addition was continued by annual Finance Acts. Section 12 of the Finance Act 1919
ended the excise duty on home-produced spirit on 1 May 1919; the customs duty continued and section
1 of the Finance Act 1920 extended it to 31 December 1920. No duty was charged 1921-1927. Section 2
of the Finance Act 1928 reimposed 4d per gallon from 25 April 1928, with a 4d rebate on goods other
than light oils.

| Effective date | Rate | ppl | Instrument | Note |
|---|---:|---:|---|---|
| 30 Apr 1909 (customs); 1 Jun 1909 (excise) | 3d/gal | 0.275 | FA (1909-10) 1910 s.84 | First motor spirit duty |
| 22 Sep 1915 | 6d/gal | 0.550 | FA (No. 2) 1915 s.10 | 3d addition, continued annually |
| 1 May 1919 | excise nil; customs 6d | 0.550 | FA 1919 s.12 | Home-produced spirit exempt |
| 31 Dec 1920 | nil | 0 | FA 1920 s.1 | Customs duty expired |
| 25 Apr 1928 | 4d/gal | 0.367 | FA 1928 s.2 | Duty reimposed |
| 28 Apr 1931 | 6d/gal | 0.550 | FA 1931 s.1 | |
| 10 Sep 1931 | 8d/gal | 0.733 | FA (No. 2) 1931 s.3 | Effective 6 p.m. |
| 26 Apr 1938 | 9d/gal | 0.825 | HC Deb 26 Apr 1938; FA 1938 | |
| 18 Apr 1950 | 1s 6d (18d)/gal | 1.650 | FA 1950 s.1 | |
| 10 Apr 1951 | 1s 10.5d (22.5d)/gal | 2.062 | FA 1951 s.1 | |
| 11 Mar 1952 | 2s 6d (30d)/gal | 2.750 | FA 1952 s.1 | |
| 4 Dec 1956 | 3s 6d (42d)/gal | 3.849 | Hydrocarbon Oil Duties (Temporary Increase) Act 1956 | Suez; temporary |
| 9 Apr 1957 | 2s 6d (30d)/gal | 2.750 | Treasury Order; HC Deb 9 Apr 1957 | Pre-Suez rate restored |
| 10 Apr 1962 | 2s 9d (33d)/gal | 3.025 | FA 1962 s.3 | |
| 11 Nov 1964 | 3s 3d (39d)/gal | 3.574 | FA (No. 2) 1964 s.2 | Effective 6 p.m. |
| 11 Apr 1967 | 3s 7d (43d)/gal | 3.941 | FA 1967 s.1(3) | Surcharge consolidated |
| 19 Mar 1968 | 3s 11d (47d)/gal | 4.308 | FA 1968 s.2 | Effective 6 p.m. |
| 15 Apr 1969 | 4s 6d (54d)/gal | 4.949 | FA 1969; HC Deb 15 Apr 1969 | 10% surcharge absorbed |
| 9 Apr 1976 | 6s (72d)/gal | 6.599 | FA 1976 s.9 | Effective 6 p.m. |
| 29 Mar 1977 | 7s (84d)/gal | 7.699 | Budget resolution | Petrol for one day |
| 30 Mar 1977 | 6s light; 7s heavy | 6.599 | FA 1977 s.4 | Deemed in force 30 March |

The Finance (No. 2) Act 1931 received Royal Assent after 10 September 1931 but its section 3 states
that the 8d rate applied from 6 p.m. on 10 September 1931. A contemporary trade article gives
5 October 1931; the statute is the authority and the article's date is not the effective date.

The annual values follow the dominant-rate rule, so several change years record the earlier rate:
1915 records 3d (264 days), 1931 records 6d (135 days), 1956 records 2s 6d (338 days), 1964 records
2s 9d (315 days), and 1977 records 6s (364 days).

The 10% regulator surcharges are excluded from the table and the CSV. They were imposed under
section 9 of the Finance Act 1961 by Surcharge on Revenue Duties Orders in July 1966 to April 1967
and 23 November 1968 to April 1969. The statutory rate is recorded; the duty actually charged in
those months is the rate multiplied by 1.10. The 1967 and 1969 Budgets consolidated the surcharges.

From 1950 to 1964 there were two rates for hydrocarbon oils. The customs duty on imported oil was the
rate in the table. The excise duty on oil produced in the United Kingdom was lower: 9d per gallon
less from 18 April 1950 (Finance Act 1950 s.2), and 1s 3d less from 14 October 1953 (Hydrocarbon Oils
(Excise Duty) Order 1953). Section 5 of the Finance Act 1964 set the excise rate equal to the customs
rate from 1 January 1965. The CSV records the customs/full rate, which is the rate in TBRM and in the
Budget statements. A reader who needs the duty on UK-refined petrol or DERV in 1950-1964 should
subtract the differential.

### 3.2 Road diesel (DERV), 1928-1977

Road diesel was not separately identified before 8 August 1935. The Finance Act 1928 section 2(3)
rebated 4d per gallon on all goods other than light oils, so heavy oil used as road fuel paid
nothing. The 1931 Acts raised the rebate in step with the duty, so heavy oil remained nil. Section 6
of the Finance Act 1933 cut the rebate from 8d to 7d from 6 p.m. on 25 April 1933, so heavy oil paid
1d. Section 2 of the Finance Act 1935 withdrew the rebate from heavy oil used as fuel in a
mechanically propelled road vehicle from 8 August 1935. From that date DERV paid the full light oil
rate. The 1936 oil duty return (HC Deb 11 May 1936) confirms it: road fuel oil paid 8d per gallon
and other heavy oils paid 1d.

| Period | Effective DERV rate | Basis |
|---|---:|---|
| 25 Apr 1928 - 24 Apr 1933 | nil | Full rebate on heavy oil |
| 25 Apr 1933 - 7 Aug 1935 | 1d/gal (0.092 ppl) | 7d rebate against an 8d duty |
| 8 Aug 1935 - 1976 | Light oil rate | Road-use rebate withdrawn |

### 3.3 Metric rates, 1978-2026

| Effective date | Petrol (ppl) | Diesel (ppl) | Instrument | Note |
|---|---:|---:|---|---|
| 1 Jan 1978 | 6.60 | 7.70 | FA 1977 s.7 order; HODA 1979 s.6(1) | Metrication; 30p/35p per gallon |
| 12 Jun 1979 | 8.10 | 9.20 | FA 1979 | Rates recited in FA 1980 s.3(1) |
| 26 Mar 1980 | 10.00 | 10.00 | FA 1980 s.3 | |
| 10 Mar 1981 | 13.82 | 13.82 | FA 1981 s.4 | |
| 2 Jul 1981 | 13.82 | 11.91 | FA 1981 s.4(3) | 10p/gal incl. VAT differential |
| 9 Mar 1982 | 15.54 | 13.25 | FA 1982 s.3 | |
| 15 Mar 1983 | 16.30 | 13.82 | FA 1983 s.3 | |
| 13 Mar 1984 | 17.16 | 14.48 | FA 1984 s.3 | |
| 19 Mar 1985 | 17.94 | 15.15 | FA 1985 s.3 | |
| 18 Mar 1986 | 19.38 | 16.39 | FA 1986 s.2 | |
| 17 Mar 1987 | 19.38 leaded; 18.42 unleaded | 16.39 | FA 1987 s.1 | Unleaded rebate 0.96 |
| 15 Mar 1988 | 20.44 leaded; 18.42 unleaded | 17.29 | FA 1988 s.3 | Unleaded rebate 2.02 |
| 14 Mar 1989 | 20.44 leaded; 17.72 unleaded | 17.29 | FA 1989 s.1 | CSV switches to unleaded |
| 20 Mar 1990 | 22.48 leaded; 19.49 unleaded | 19.02 | FA 1990 s.3 | |
| 19 Mar 1991 | 25.85 leaded; 22.41 unleaded | 21.87 | FA 1991 s.3 | |
| 10 Mar 1992 | 27.79 leaded; 23.42 unleaded | 22.85 | FA 1992 s.3 | |
| 16 Mar 1993 | 30.58 leaded; 25.76 unleaded | 25.14 | FA 1993 s.9 | |
| 30 Nov 1993 | 33.14 leaded; 28.32 unleaded | 27.70 | FA 1994 s.3 | Deemed in force 30 Nov 1993 |
| 29 Nov 1994 | 35.26 leaded; 30.44 unleaded | 30.44 | FA 1995 s.6 | Deemed in force 29 Nov 1994; differential abolished |
| 1 Jan 1995 | 36.14 | 31.32 | FA 1995 s.7 | Deemed in force 1 Jan 1995 |
| 28 Nov 1995 | 39.12 | 34.30 | FA 1996 s.4 | Deemed in force 28 Nov 1995 |
| 26 Nov 1996 | 41.68 | 36.86 | FA 1997 s.6 | Deemed in force 26 Nov 1996 |
| 2 Jul 1997 | 45.10 | 40.28 | FA (No. 2) 1997 s.11 | |
| 15 Aug 1997 | 45.10 | 39.28 ULSD; 40.28 conventional | FA 1997 s.7 | ULSD differential |
| 17 Mar 1998 | 49.26 | 42.99 ULSD; 44.99 conventional | FA 1998 s.7 | |
| 9 Mar 1999 | 52.88 | 47.21 ULSD; 50.21 conventional | FA 1999 s.2 | |
| 21 Mar 2000 | 54.68 leaded; 48.82 unleaded | 48.82 ULSD; 51.82 conventional | FA 2000 s.4 | ULSP 47.82 from 1 Oct 2000 |
| 7 Mar 2001 | 54.68 leaded; 46.82 unleaded; 45.82 ULSP | 45.82 ULSD; 51.82 conventional | FA 2001 s.1 | |
| 1 Oct 2003 | 56.20 leaded; 50.19 unleaded; 47.10 ULSP | 47.10 ULSD; 53.27 conventional | FA 2003 s.4 | |
| 7 Dec 2006 | 57.68 leaded; 51.52 unleaded; 48.35 ULSP | 48.35 ULSD; 54.68 conventional | FA 2006 s.7 | Act date 1 Sep 2006; HMRC records the change on 7 Dec 2006 |
| 1 Oct 2007 | 60.07 leaded; 53.65 unleaded; 50.35 ULSP | 50.35 ULSD; 56.94 conventional | FA 2007 s.10 | |
| 1 Apr 2008 | 50.35 unleaded/ULSP | 50.35 diesel/ULSD | FA 2008 s.13 | Grades aligned |
| 1 Dec 2008 | 52.35 | 52.35 | FA 2008 s.15 | Act date 1 Oct 2008; HMRC records the change on 1 Dec 2008 |
| 1 Apr 2009 | 54.19 | 54.19 | FA 2009 s.15 | |
| 1 Sep 2009 | 56.19 | 56.19 | FA 2009 s.16 | |
| 1 Apr 2010 | 57.19 | 57.19 | FA 2010 s.12 | |
| 1 Oct 2010 | 58.19 | 58.19 | FA 2010 s.13 | |
| 1 Jan 2011 | 58.95 | 58.95 | FA 2010 s.13 | |
| 23 Mar 2011 | 57.95 | 57.95 | FA 2011 s.20 | |
| 23 Mar 2022 | 52.95 | 52.95 | FA 2022 | 5p temporary cut |
| 1 Nov 2026 | 57.95 | 57.95 | QEP monthly series | See section 5.6 |

## 4. VAT and purchase tax

VAT is charged on the duty-inclusive price:

    gross pump price = (net product price + duty) x (1 + VAT rate)

The duty is therefore not multiplied by VAT in the series. Section 5 removes VAT from the QEP gross
price before subtracting the product price.

| Period | Standard rate | Higher rate on petrol |
|---|---:|---:|
| 1 Apr 1973 - 28 Jul 1974 | 10% | none |
| 29 Jul 1974 - Nov 1974 | 8% | none |
| Nov 1974 - 11 Apr 1976 | 8% | 25% |
| 12 Apr 1976 - 17 Jun 1979 | 8% | 12.5% |
| 18 Jun 1979 - 31 Mar 1991 | 15% | none |
| 1 Apr 1991 - 30 Nov 2008 | 17.5% | none |
| 1 Dec 2008 - 31 Dec 2009 | 15% | none |
| 1 Jan 2010 - 3 Jan 2011 | 17.5% | none |
| 4 Jan 2011 - present | 20% | none |

Petrol was on the higher rate from November 1974. TBRM table 4.10 lists petrol in the higher-rate
group from November 1974; table 4.9 gives 25% for 1975-76 and 12.5% from 12 April 1976. The higher
rate ended with the single 15% rate on 18 June 1979. DERV was on the standard rate throughout.

**Purchase tax** was charged on wholesale value from 1940 to 31 March 1973, and petrol was within its
scope. The rates changed frequently: 10%, 15% and 25% in September 1964; 13.75%, 22%, 36.67% and
55% in September 1969; 11.25%, 18%, 30% and 45% in July 1971; and 25% for the former 45% and 30%
rates from 22 March 1972. This note does not establish which band petrol occupied. No pre-1973 pump
price is decomposed: purchase tax was levied on wholesale value, so the wholesale and retail margins
would be needed, and the QEP gross series begins in 1977 in any case. The duty series is a specific
per-gallon charge and is independent of purchase tax.

## 5. Reconciliation against QEP table 4.1.2, 1990-2026

### 5.1 Arithmetic

For each month:

    implied duty = price excluding VAT - price excluding VAT and duty

The annual value is the mean of the twelve monthly values. For 2000-2025 this equals the published
annual average in columns 19-22 of the "4.1.2 (excl VAT)" sheet. For 1990-1999 and 2026 there is no
published annual average, so the monthly mean is used; 2026 has January-November only. The
comparison is the day-weighted statutory average, not the dominant rate. Residual = QEP minus
statute. A positive residual means QEP implies more duty.

Codes: **L** = QEP records the change one month late (up to about 0.2 ppl); **D** = 1990 DERV defect;
**G** = grade difference.

### 5.2 Year-by-year table

| Year | Petrol dom. | Petrol wtd | QEP ULSP | Resid. | Diesel dom. (QEP grade) | Diesel wtd (QEP grade) | QEP DERV | Resid. | Cause |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1990 | 19.49 | 19.11 | 19.05 | -0.06 | 19.02 | 18.65 | 20.72 | +2.07 | D |
| 1991 | 22.41 | 21.79 | 21.68 | -0.11 | 21.87 | 21.27 | 21.87 | +0.60 | D, L |
| 1992 | 23.42 | 23.23 | 23.25 | +0.02 | 22.85 | 22.67 | 22.69 | +0.02 | |
| 1993 | 25.76 | 25.51 | 25.39 | -0.12 | 25.14 | 24.90 | 24.78 | -0.12 | L |
| 1994 | 28.32 | 28.51 | 28.50 | -0.02 | 27.70 | 27.95 | 27.93 | -0.02 | |
| 1995 | 31.32 | 31.60 | 31.57 | -0.03 | 31.32 | 31.60 | 31.57 | -0.03 | |
| 1996 | 34.30 | 34.55 | 34.51 | -0.04 | 34.30 | 34.55 | 34.51 | -0.04 | |
| 1997 | 40.28 | 38.57 | 38.57 | -0.01 | 40.28 | 38.57 | 38.57 | 0.00 | G |
| 1998 | 43.99 | 43.23 | 43.06 | -0.17 | 44.99 | 44.02 | 43.81 | -0.21 | G, L |
| 1999 | 47.21 | 46.62 | 46.67 | +0.05 | 47.21 | 47.74 | 47.84 | +0.10 | G |
| 2000 | 48.82 | 48.22 | 48.42 | +0.20 | 48.82 | 48.47 | 48.42 | -0.05 | L |
| 2001 | 45.82 | 46.18 | 46.40 | +0.23 | 45.82 | 46.35 | 46.32 | -0.03 | L |
| 2002 | 45.82 | 45.82 | 45.82 | 0.00 | 45.82 | 45.82 | 45.82 | 0.00 | |
| 2003 | 45.82 | 46.14 | 46.14 | 0.00 | 45.82 | 46.14 | 46.14 | 0.00 | |
| 2004 | 47.10 | 47.10 | 47.10 | 0.00 | 47.10 | 47.10 | 47.10 | 0.00 | |
| 2005 | 47.10 | 47.10 | 47.10 | 0.00 | 47.10 | 47.10 | 47.10 | 0.00 | |
| 2006 | 47.10 | 47.19 | 47.20 | +0.02 | 47.10 | 47.19 | 47.20 | +0.02 | |
| 2007 | 48.35 | 48.85 | 48.85 | 0.00 | 48.35 | 48.85 | 48.85 | 0.00 | |
| 2008 | 50.35 | 50.52 | 50.52 | 0.00 | 50.35 | 50.52 | 50.52 | 0.00 | |
| 2009 | 54.19 | 54.40 | 54.40 | -0.01 | 54.19 | 54.40 | 54.40 | -0.01 | |
| 2010 | 57.19 | 57.20 | 57.19 | -0.01 | 57.19 | 57.20 | 57.19 | -0.01 | |
| 2011 | 57.95 | 58.17 | 58.20 | +0.03 | 57.95 | 58.17 | 58.20 | +0.03 | |
| 2012 | 57.95 | 57.95 | 57.95 | 0.00 | 57.95 | 57.95 | 57.95 | 0.00 | |
| 2013 | 57.95 | 57.95 | 57.95 | 0.00 | 57.95 | 57.95 | 57.95 | 0.00 | |
| 2014 | 57.95 | 57.95 | 57.95 | 0.00 | 57.95 | 57.95 | 57.95 | 0.00 | |
| 2015 | 57.95 | 57.95 | 57.95 | 0.00 | 57.95 | 57.95 | 57.95 | 0.00 | |
| 2016 | 57.95 | 57.95 | 57.95 | 0.00 | 57.95 | 57.95 | 57.95 | 0.00 | |
| 2017 | 57.95 | 57.95 | 57.95 | 0.00 | 57.95 | 57.95 | 57.95 | 0.00 | |
| 2018 | 57.95 | 57.95 | 57.95 | 0.00 | 57.95 | 57.95 | 57.95 | 0.00 | |
| 2019 | 57.95 | 57.95 | 57.95 | 0.00 | 57.95 | 57.95 | 57.95 | 0.00 | |
| 2020 | 57.95 | 57.95 | 57.95 | 0.00 | 57.95 | 57.95 | 57.95 | 0.00 | |
| 2021 | 57.95 | 57.95 | 57.95 | 0.00 | 57.95 | 57.95 | 57.95 | 0.00 | |
| 2022 | 52.95 | 54.06 | 54.20 | +0.14 | 52.95 | 54.06 | 54.20 | +0.14 | L |
| 2023 | 52.95 | 52.95 | 52.95 | 0.00 | 52.95 | 52.95 | 52.95 | 0.00 | |
| 2024 | 52.95 | 52.95 | 52.95 | 0.00 | 52.95 | 52.95 | 52.95 | 0.00 | |
| 2025 | 52.95 | 52.95 | 52.95 | 0.00 | 52.95 | 52.95 | 52.95 | 0.00 | |
| 2026 | 52.95 | 53.40 | 53.40 | 0.00 | 52.95 | 53.40 | 53.40 | 0.00 | Jan-Nov |

The 2026 row uses January-November only, the months for which QEP published data. The statutory
weighted value includes the 1 November rise to 57.95 ppl, which QEP records.

### 5.3 What the residuals show

For 1997 and 1998 the diesel columns use the conventional diesel rate, because that is the grade
QEP follows; the CSV records the lower ULSD rate.

The residuals are within 0.25 ppl from 1990 to 2025 except the D and G cases. The arithmetic is
exact where QEP records a change in the correct month: 2003, 2007, 2008, 2009 and 2010. The monthly
QEP values are period values recorded at the month end, not monthly averages, so a change on 21
March is recorded in April and a change on 1 April is recorded in April. That explains the L cases.

The 2000 and 2001 residuals have a second cause. QEP's "ULSP (Premium Unleaded)" series uses the
premium unleaded rate (48.82 ppl in 2000 and 46.82 in March 2001) before it moves to the ULSP rate
(47.82 from October 2000 and 45.82 from March 2001) in April 2001. The QEP label therefore covers
two grades in 2000-2001. The statutory ULSP series is the one in the CSV.

### 5.4 The 1990 DERV defect

QEP implies 17.29 ppl in January-March 1990 and **21.87 ppl** from
April to December. The statute from 20 March 1990 is **19.02 ppl**. The difference is 2.85 ppl, which
is exactly 15% of 19.02, the VAT rate in 1990. The tax-exclusive DERV price was calculated by
subtracting the duty and the VAT on the duty, so VAT on duty was removed from a price that already
excluded VAT. The petrol series does not have the defect: it implies 19.49 ppl, the statutory rate.
The defect carries into January-March 1991, where QEP still shows 21.87 instead of 19.02. The
statute is right; the CSV uses 19.02 for 1990 and 21.87 for 1991.

### 5.5 The 1999 DERV grade switch

QEP follows conventional diesel in 1997-1998: 36.86 then 40.28
in 1997, and 40.28 then 44.99 in 1998. In 1999 it shows 44.99 in January-February, 50.21 in
March-June and 47.21 from July. The 50.21 is the conventional rate from 9 March and 47.21 is the
ULSD rate. QEP switches grade on 1 July 1999, four months after the statutory ULSD rate. The 1999
comparison uses a hybrid statutory series with the same switch, which leaves +0.10 ppl. The CSV
records ULSD, the grade that became standard.

### 5.6 2026

The HMRC table, updated 31 July 2026, ends at the 23 March 2022 rate of 52.95 ppl. QEP
shows 52.95 in January-October 2026 and **57.95 in November 2026**, exactly 5.00 ppl higher. The
most likely explanation is that the temporary cut expired at the end of October 2026. The HMRC
table has not been updated for the change. The CSV records 52.95 because it was in force for 304
days; a reader who needs the end-2026 rate should use 57.95. See section 8.

## 6. Rebated gas oil for railway and marine diesel

Rebated gas oil is heavy oil on which duty has been paid at the rate after rebate. It is the fuel of
railway diesel traction and of marine diesel engines in United Kingdom waters. It is not the road
diesel rate and is not in the `diesel_ppl` column.

| Date | ppl | Date | ppl | Date | ppl |
|---|---:|---|---:|---|---:|
| 1969-28 Mar 1977 | 0.22 | 29 Mar 1977 | 0.55 | 1 Jan 1978 | 0.55 |
| 12 Jun 1979 | 0.66 | 26 Mar 1980 | 0.77 | 18 Mar 1986 | 1.10 |
| 20 Mar 1990 | 1.18 | 19 Mar 1991 | 1.29 | 10 Mar 1992 | 1.35 |
| 16 Mar 1993 | 1.49 | 30 Nov 1993 | 1.64 | 29 Nov 1994 | 2.14 |
| 28 Nov 1995 | 2.33 | 26 Nov 1996 | 2.50 | 2 Jul 1997 | 2.58 |
| 17 Mar 1998 | 2.82 | 9 Mar 1999 | 3.03 | 21 Mar 2000 | 3.13 |
| 9 Apr 2003 | 4.22 | 3 Dec 2004 | 5.22 | 6 Dec 2005 | 6.44 |
| 7 Dec 2006 | 7.69 | 1 Oct 2007 | 9.69 | 1 Dec 2008 | 10.07 |
| 1 Apr 2009 | 10.42 | 1 Sep 2009 | 10.80 | 1 Apr 2010 | 10.99 |
| 1 Oct 2010 | 11.18 | 1 Jan 2011 | 11.33 | 23 Mar 2011 | 11.14 |
| 23 Mar 2022 | 10.18 | | | | |

Source: TBRM 2009-10 table 4.11c to 1986; HMRC historical rates from 1990. The 1969-1976 rate was
0.22 ppl, equal to 2.4 old pence per gallon at 0.0916523 ppl per old penny per gallon; the
29 March 1977 rate was 0.55 ppl, equal to 6 old pence per gallon. The ppl column is the authority:
the same figures read as "1d" and "2.5d" are decimal pence per gallon, not the pre-decimal pence
the dates require.

The rate in 2025 is 10.18 ppl. A railway diesel vehicle therefore bears about 10.18 ppl, not 52.95
ppl. The Climate Change Levy is a separate charge on non-domestic energy and is not included; its
scope for rail traction is the separate question in
[consumption-recalibration](consumption-recalibration.md) section 12.2. The 1936 oil duty return
(HC Deb 11 May 1936) records 1d per gallon (0.092 ppl) on "other heavy oils", and section 3.2
records the same 1d rate from 25 April 1933.

### 6.1 The rate before 1969

Table 4.11c begins with the 1969-70 financial year, so it does not carry the earlier rates. They are
in the Budget statements and in the Finance Act that consolidated the 1966 surcharge:

| Period | Rate | d/gal | ppl | Stored | Source |
|---|---|---:|---:|---:|---|
| 25 Apr 1933 - 1946 | 1d | 1.0 | 0.092 | 18 | HC Deb 11 May 1936; HC Deb 16 May 1961 |
| 1947 - 16 Apr 1961 | nil | 0 | 0 | 0 | HC Deb 22 Apr 1947; HC Deb 17 Apr 1961 |
| 17 Apr 1961 - 1966 | 2d | 2.0 | 0.183 | 35 | HC Deb 17 Apr 1961 |
| 11 Apr 1967 - 1968 | 2.2d | 2.2 | 0.202 | 39 | Finance Act 1967 s.1(3)(b) |
| 15 Apr 1969 - 1976 | 2.4d | 2.4 | 0.220 | 42 | HC Deb 15 Apr 1969; TBRM 2009-10 table 4.11c |

The chain is:

- **1933-1946, 1d.** The 1961 Budget statement (HC Deb 17 April 1961) says that "from 1933 to 1947,
  14 years, all heavy hydrocarbon oils were liable to a customs duty of 1d. a gallon", and the 1936
  oil duty return records 1d on "other heavy oils".
- **1947-1960, nil.** The resolution debated on 22 April 1947 removed "the duty of 1d. a gallon from
  fuel, diesel and gas oils" (HC Deb 22 April 1947). The Financial Secretary stated that the tax on
  heavy fuel oils would "disappear", while road-vehicle fuel kept the light-oil rate under the
  Finance Act 1935. The 1961 Budget statement restates the position: "all other heavy oils have been
  free of duty since 1947".
- **1961-1966, 2d.** The 1961 Budget statement reinstated the duty "at the rate of 2d. a gallon, on
  heavy oils at present free of duty, that is fuel oil, gas oil and kerosene", with effect from
  six o'clock on 17 April 1961; lubricating oils went from 1d to 3d. The committee debate on
  15 June 1966 still records heavy oils "rebated all but 2d" before the July 1966 surcharge.
- **1967-1968, 2.2d.** Section 1(3)(b) of the Finance Act 1967 terminated the 10 per cent surcharge
  and, from six o'clock on 11 April 1967, set the heavy-oil rebate at "2.2 pence a gallon less than
  the rate at which the duty in question is for the time being chargeable". The duty on light oil was
  set at 3s 7d, so heavy oil paid 2.2d.
- **1969-1976, 2.4d.** The 1969 Budget statement (HC Deb 15 April 1969) records that "on heavy oils
  not used in road vehicles the present level of duty, including the surcharge, is 2.42d. a gallon"
  (2.2d times the 10 per cent November 1968 surcharge) and reduced it "marginally to 2.4d. a gallon"
  with a view to decimalisation. The first row of TBRM table 4.11c, 1969-70, is 0.010 £ per gallon,
  which is 1p, or 2.4 old pence, per gallon.

The conversion uses 0.0916523 ppl per old penny per gallon: 2d is 0.1833 ppl (35 stored units,
0.1823 ppl), 2.2d is 0.2016 ppl (39 units, 0.2031 ppl) and 2.4d is 0.2200 ppl (42 units,
0.2188 ppl). The 10 per cent regulator surcharges of 1961-62 and July 1966 to April 1967, and of
23 November 1968 to April 1969, are excluded, as they are from the light-oil series in section 3.1;
the statutory rate is recorded.

**Decision (2026-12-05).** The pakset applies this table to `fuel_duty[diesel,track]`,
`fuel_duty[diesel,narrowgauge_track]`, `fuel_duty[diesel,water]` and (from 2026-12-05)
`fuel_duty[diesel,air]`, which carry one identical series. The Climate Change Levy does not apply on
top: railway, tramway and metro traction is exempt
([ccl-and-electricity-research](ccl-and-electricity-research.md) section 7). The applied series is 0
before 25 April 1933, 18 units (0.092 ppl) in 1933-1946, nil in 1947-1960, 35 units (0.183 ppl) in
1961-1966, 39 units (0.202 ppl) in 1967-1968, 42 units (0.22 ppl) in 1969-1976 and the table's rates
from 1977. The pass record is
[duty-implementation-2026-12-05](duty-implementation-2026-12-05.md).

### 6.2 Kerosene for marine gas turbines, 1965-1984

Kerosene other than aviation turbine fuel is a heavy oil. Before the Hydrocarbon Oil Duties Act
1979 it paid the general heavy-oil duty: 2d a gallon (0.183 ppl) from 17 April 1961, 2.2d
(0.202 ppl) from 11 April 1967, 2.4d (0.22 ppl) from 15 April 1969 and 6d (0.55 ppl) from
29 March 1977, the same series as the rebated heavy oils in section 6. The 1961 Budget statement
names kerosene with fuel oil and gas oil (S26).

HODA 1979 s.11(1)(a) as enacted allowed a rebate on kerosene other than aviation turbine fuel
"of £0.0022 a litre less than the rate at which the duty is for the time being chargeable": the
duty retained was therefore £0.0022 a litre, 0.22 ppl, from 1979 regardless of the heavy-oil
rate. Section 11(1)(b) set the rebate on aviation turbine fuel and the other heavy oils £0.0066
a litre less than the rate, raised to £0.0077 by the Finance Act 1980 s.3(2); that is the 0.66
and 0.77 ppl gas-oil series in section 6. The Finance Act 1984 s.3(2) replaced "of £0.0022 a
litre less than" with "equal to" from 6 p.m. on 13 March 1984, making kerosene nil; the GOV.UK
historical table records kerosene as nil from 1984 (S1).

The pakset series `fuel_duty[turbine,water]` therefore stores:

| Period | Stored | ppl | Basis |
|---|---:|---:|---|
| 1965-1966 | 35 | 0.183 | 2d/gal |
| 1967-1968 | 39 | 0.202 | 2.2d/gal |
| 1969-1976 | 42 | 0.22 | 2.4d/gal |
| 1977-1978 | 106 | 0.55 | 6d/gal |
| 1979-1983 | 42 | 0.22 | HODA 1979 s.11(1)(a) as enacted |
| 1984 onwards | 0 | 0 | Finance Act 1984 s.3(2), from 13 March 1984 |

The 1984 annual value is 0: the 0.22 ppl rate held for 72 days and nil for 294. The stored values
are rounded 192 x ppl.

## 7. Aviation fuels

**Aviation gasoline (avgas)** is a light oil. It is not exempt. All avgas bears the same rate
whether it is used for commercial, business or private pleasure flying: HMRC *Excise Notice 554*,
section 18, states that "all avgas is subject to the same duty rate irrespective of its use,
commercial, business or private pleasure flying". Aviation gasoline has had three statutory
positions:

1. **Before 9 March 1982, the full light-oil rate.** The Hydrocarbon Oil Duties Act 1979 was a
   consolidation Act, and as enacted its section 6 charged one rate on light oil and one on heavy
   oil, with no aviation-gasoline exception. There was therefore no avgas relief on 1 January 1980,
   and the light-oil duty had contained no aviation exception before that date.
2. **9 March 1982 to 31 October 2008, one half of the light-oil rate.** Section 4(2)(b) of the
   Finance Act 1982 inserted section 6(3) into HODA 1979: "In the case of aviation gasoline, the
   duty of excise charged under subsection (1) above shall be at one half of the rate specified in
   that subsection in relation to light oil." Section 6(4) defined aviation gasoline as light oil
   "specially produced as fuel for aircraft", "not normally used in road vehicles" and "delivered
   for use solely as fuel for aircraft". Section 4(7) deemed subsections (1) and (2) in force at six
   o'clock in the evening of 9 March 1982. The half rate was expressed as a fraction of the
   light-oil rate, so it moved with every light-oil change; the HMRC historical table's "Aviation
   gasoline" column for 1989-2008 is exactly one half of its "Leaded petrol and other light oils"
   column (20.44 and 10.22 in 1989; 60.07 and 30.03 in 2008).
3. **From 1 November 2008, a free-standing amount.** Section 16(1)(a) of the Finance Act 2008
   inserted paragraph (aa) into section 6(1A) of HODA 1979, "£0.3103 a litre in the case of
   aviation gasoline"; section 16(1)(b) inserted the words "or aviation gasoline" into paragraph
   (b); and section 16(2) brought the amendments into force on 1 November 2008. Schedule 6
   paragraphs 4(3) and 21 omitted section 6(3) and (4) at the same time.

| Effective date | Rate (ppl) | Instrument | Note |
|---|---:|---|---|
| 9 Mar 1982 | half the light-oil rate: 7.77 at the 15.54 rate | FA 1982 s.4(2)(b), (7) | HODA 1979 s.6(3) |
| 1 Nov 2008 | 31.03 | FA 2008 s.16(1)(a) | New paragraph (aa); £0.3103 a litre |
| 1 May 2009 | 33.34 | HODA 1979 s.6(1A)(aa) as in force | £0.3334 a litre |
| 1 Sep 2009 | 34.57 | HODA 1979 s.6(1A)(aa) as in force | £0.3457 a litre |
| 1 Apr 2010 | 38.35 | HODA 1979 s.6(1A)(aa) as in force | £0.3835 a litre |
| 1 Jan 2011 | 38.35 | HODA 1979 s.6(1A)(aa) as in force | Unchanged |
| 23 Mar 2011 | 37.70 | FA 2011 s.20 | Fuel duty cut |
| 1 Jan 2021 | 38.20 | Taxation (Post-transition Period) Act 2020 s.6 | £0.3820 a litre |
| 23 Mar 2022 | 36.29 | HMRC, *Excise duty hydrocarbon oils rates*, updated 29 October 2026 | Temporary cut; 38.20 less 1.91 |
| 1 Nov 2026 | 38.20 | HODA 1979 s.6(1A)(aa) as in force | Temporary cut expired |

The 2008-2011 amounts are read from section 6(1A)(aa) at the point-in-time versions of 1 November
2008, 1 May 2009, 1 September 2009, 1 April 2010 and 1 January 2011; the HMRC table's "Aviation
gasoline" column agrees with every one of them. The 2013 Act did not change the rate: section
179(2)(b) of the Finance Act 2013 restated 37.70 ppl with effect from 1 April 2013, the rate already
in force since 23 March 2011.

The ratio method that the 2026-12-05 direction allowed as a fallback was not needed, because the
statute states the ratio: one half from 9 March 1982 to 31 October 2008, and one before 1982. The
HMRC table confirms it at the first published avgas year: 10.22 ppl against 20.44 ppl leaded in
1989 is exactly one half. `[USER-DIRECTION:2026-12-05]`

HMRC's "Goods liable to excise duty" table gives avgas a full rate of £0.3820 a litre, a temporary
cut rate of £0.3629, a nil rebate and tax code 511. The 2025 value is **36.29 ppl**. The full,
uncut rate is **38.20 ppl**.

**Aviation turbine fuel (avtur, jet kerosene)** is heavy oil. It is fully rebated to nil when used
as fuel for aircraft engines other than private pleasure flying: HODA 1979 s.11(1)(c) allows a
rebate equal to the duty on heavy oil that is neither fuel oil nor gas oil, and s.13AC restricts
the use of that rebated kerosene to private pleasure flying. HMRC *Excise Notice 179a* section 1.5
states that "avtur benefits from a full rebate of fuel duty", and *Excise Notice 554* section 12.2
states that avtur "is fully rebated to a nil rate of duty". The pakset therefore leaves
`fuel_duty[turbine,air]` absent. Private pleasure flying pays an amount equal to the rebate under
s.13AC(3)-(4); the pakset models commercial air transport, for which the nil is correct. Kerosene
burned in a marine gas turbine is charged under the kerosene series in section 6.2.

**Diesel air.** Diesel is heavy oil. It is neither avgas (light oil, spark ignition) nor avtur
(kerosene, turbine), so neither the avgas rate nor the avtur rebate applies. The single diesel air
vehicle is the LZ 129 airship, `New/air/air256/zeppelin-lz-129.dat`, introduced in March 1936 and
retired in May 1940. `fuel_duty[diesel,air]` is identical to `fuel_duty[diesel,water]` in every
year: the same rebated gas-oil series of section 6, with no separate aircraft-diesel category. Its
1936-1940 rate is 18 units (0.092 ppl), the 1d "other heavy oil" rate of the 1936 oil duty return.
The LZ 129 was a German civil airship and refuelled outside the United Kingdom; the pakset applies
the UK statutory series uniformly to every object, so the row is a modelling convention, not a claim
about German fuel tax. `[USER-DIRECTION:2026-12-05]`

**Pakset series.** `fuel_duty[petrol,air]` stores the annual dominant rate:

| Years | ppl | Basis |
|---|---:|---|
| 1909-1981 | light-oil rate | No aviation relief; the stored values are the light-oil series |
| 1982-1988 | 7.77, 8.15, 8.58, 8.97, 9.69, 9.69, 10.22 | One half of the light-oil rate |
| 1989-2007 | 10.22 to 28.84 | HMRC "Aviation gasoline" column; one half of the leaded rate |
| 2008 | 30.03 | Half of 60.07 for 305 days; 31.03 for the last 61 |
| 2009 | 33.34 | 31.03 to 30 April; 33.34 for 123 days; 34.57 for 122 days |
| 2010 | 38.35 | 34.57 to 31 March; 38.35 for 275 days |
| 2011-2020 | 37.70 | 38.35 to 22 March 2011; 37.70 from 23 March 2011 |
| 2021 | 38.20 | 1 January 2021 |
| 2022-2026 | 36.29 | Temporary cut from 23 March 2022 |

The 2027 point is held at 36.29; the 1 November 2026 return to 38.20 is open question 8.
`fuel_duty[petrol,track]` and `fuel_duty[petrol,water]` carry the full light-oil duty on petrol rail
and marine vehicles; `fuel_duty[diesel,track]`, `fuel_duty[diesel,narrowgauge_track]`,
`fuel_duty[diesel,water]` and `fuel_duty[diesel,air]` carry the rebated gas-oil series of section 6.

## 8. Sources and cross-checks

**Statute and Hansard.** The Finance Acts and Finance (No. 2) Acts in the tables, read on
legislation.gov.uk; for the heavy-oil steps, the Finance Act 1967 s.1 and the Finance Act 1982 s.4.
The Hansard statements: HC Deb 22 April 1947 (removal of the 1d heavy-oil duty); HC Deb 26 April
1938 (9d); 4 December 1956 (Suez +1s); 9 April 1957 (return to 2s 6d); 17 April 1961 (heavy-oil duty
reinstated at 2d); 15 April 1969 (4s 6d and the 2.4d heavy-oil rate); 6 April 1976 and 29 March 1977
(the 7.5p and 5p increases).
**Official compilations.** TBRM 2009-10 table 4.11c for 1969-1990 and the pre-1990 rebated rates; it
begins with the 1969-70 financial year, so the earlier heavy-oil rates are taken from the Budget
statements (section 6.1). HMRC, "Historical hydrocarbon oils duty rates", updated 31 July 2026, for
1989-2022; DESNZ, *Quarterly Energy Prices*, table 4.1.2 and the "4.1.2 (excl VAT)" sheet, 29 October
2026, for the QEP check. For 1990-2026 the HMRC table is the consolidated authority for the date and
the rate. The annual Finance Act is the imposing instrument, but some announced changes were deferred
or made by order, so the Act section is given only where it was read and verified.

**Secondary sources checked.** IFS, *The petrol tax debate* (BN8, July 2000), table 1: 48.82 ppl
unleaded and 48.82 ppl ULSD in March 2000, used for the 2000 cross-check. IFS, *Fuel taxation*
(BN55, 2005) and *A survey of the UK tax system* (2016), chapter 9: no nominal pre-1978 rate table.
House of Commons Library, *Road fuel prices and taxation* (RP00/69, 12 July 2000): 1990-2000 duty
dates. The *Annual Abstract of Statistics* volumes for 1903-1996 that were consulted have energy
chapters that give quantities, and the optical character recognition of the public finance rate
tables is fragmentary; no rate was taken from them. The *Monthly Digest of Statistics* was not
obtained in a usable form.

**Cross-checks.**

| Anchor | This series | Independent source | Result |
|---|---|---|---|
| 1928 | 0.37 ppl (4d) | FA 1928 s.2 | Exact |
| 1938 | 0.82 ppl (9d) | HC Deb 26 Apr 1938 | Exact |
| 1979 | 8.10 / 9.20 ppl | FA 1980 s.3(1) recites £0.0810 and £0.0920/litre | Exact |
| 2000 | 48.82 ppl unleaded | IFS BN8 table 1: 48.82 ppl, March 2000 | Exact |
| 2025 | 52.95 ppl | QEP table 4.1.2: 52.95 ppl | Exact |
| 1990 petrol | 19.11 ppl (day-weighted) | QEP: 19.05 ppl annual | 0.06 ppl, lag |

### 8.1 Source register

| Ref | Source | URL |
|---|---|---|
| S1 | HMRC, "Historical hydrocarbon oils duty rates", updated 31 July 2026 | https://www.gov.uk/government/statistics/hydrocarbon-oils-bulletin/historical-hydrocarbon-oils-duty-rates--2 |
| S2 | DESNZ, *Quarterly Energy Prices*, table 4.1.2 and "4.1.2 (excl VAT)", 29 October 2026 | https://assets.publishing.service.gov.uk/media/6ae0b9ad779378370fd80a24/table_411_413.xlsx |
| S3 | HM Treasury, *Tax Benefit Reference Manual 2009-10*, table 4.11c | https://data.parliament.uk/DepositedPapers/Files/DEP2009-1987/DEP2009-1987.pdf |
| S4 | Finance Act 1928, s.2 | https://www.legislation.gov.uk/ukpga/1928/17 |
| S5 | Finance Act 1950, s.1 and s.2 | https://www.legislation.gov.uk/ukpga/1950/15 |
| S6 | Finance Act 1976, s.9 | https://www.legislation.gov.uk/ukpga/1976/40 |
| S7 | Finance Act 1977, s.4 and s.7 | https://www.legislation.gov.uk/ukpga/1977/36 |
| S8 | Finance Act 1990, s.3 | https://www.legislation.gov.uk/ukpga/1990/29 |
| S9 | Finance Act 1999, s.2 | https://www.legislation.gov.uk/ukpga/1999/16 |
| S10 | Finance Act 2008, s.13 and s.15 | https://www.legislation.gov.uk/ukpga/2008/9 |
| S11 | HC Deb 26 April 1938, 9d rate | https://api.parliament.uk/historic-hansard/commons/1938/apr/26/increase-of-customs-duty-on-hydrocarbon |
| S12 | HC Deb 15 April 1969, 4s 6d rate | https://api.parliament.uk/historic-hansard/commons/1969/apr/15/vehicle-taxes |
| S13 | HC Deb 29 March 1977, 5p increase | https://api.parliament.uk/historic-hansard/commons/1977/mar/29/petrolderv-duty |
| S14 | IFS, *The petrol tax debate*, BN8, July 2000, table 1 | https://ifs.org.uk/sites/default/files/output_url_files/bn8.pdf |
| S15 | House of Commons Library, *Road fuel prices and taxation*, RP00/69, 12 July 2000 | https://researchbriefings.files.parliament.uk/documents/RP00-69/RP00-69.pdf |
| S16 | Finance Act 2008, s.16 (aviation gasoline rate inserted from 1 November 2008) | https://www.legislation.gov.uk/ukpga/2008/9/section/16 |
| S17 | Finance Act 2013, s.179(2)(b) (aviation gasoline rate from 1 April 2013) | https://www.legislation.gov.uk/ukpga/2013/29/section/179 |
| S18 | Taxation (Post-transition Period) Act 2020, s.6 (aviation gasoline rate from 1 January 2021) | https://www.legislation.gov.uk/ukpga/2020/26/section/6 |
| S19 | HMRC, *Excise Notice 554: fuel used in private pleasure craft and for private pleasure flying*, section 18 | https://www.gov.uk/guidance/fuel-used-in-private-pleasure-craft-and-for-private-pleasure-flying-excise-notice-554 |
| S20 | HMRC, "Excise duty hydrocarbon oils rates", updated 29 October 2026 | https://www.gov.uk/government/publications/rates-and-allowances-excise-duty-hydrocarbon-oils/excise-duty-hydrocarbon-oils-rates |
| S21 | HMRC, *Excise Notice 179a: aviation turbine fuel*, section 1.5 | https://www.gov.uk/guidance/aviation-turbine-fuel-excise-notice-179a |
| S22 | Hydrocarbon Oil Duties Act 1979, s.6(1A)(aa), s.11, s.12, s.13AC and Sch. 1A | https://www.legislation.gov.uk/ukpga/1979/5 |
| S23 | HC Deb 11 May 1936, oil duty return (road fuel oil 8d per gallon; other heavy oils 1d per gallon) | https://api.parliament.uk/historic-hansard/commons/1936/may/11 |
| S24 | Finance Act 1982, s.4 (aviation gasoline at one half of the light-oil rate from 6 p.m. on 9 March 1982) | https://www.legislation.gov.uk/ukpga/1982/39/section/4 |
| S25 | Finance Act 1967, s.1(3)(b) (heavy-oil rebate 2.2d a gallon from 6 p.m. on 11 April 1967) | https://www.legislation.gov.uk/ukpga/1967/54/section/1 |
| S26 | HC Deb 17 April 1961, Budget statement (heavy-oil duty reinstated at 2d a gallon from 6 p.m.) | https://api.parliament.uk/historic-hansard/commons/1961/apr/17/hydrocarbon-oils |
| S27 | HC Deb 22 April 1947, Hydrocarbon Oils (Customs) (removal of the 1d duty from fuel, diesel and gas oils) | https://api.parliament.uk/historic-hansard/commons/1947/apr/22/hydrocarbon-oils-customs-1 |
| S28 | HC Deb 16 May 1961, Clause 2 (Rebate on Heavy Oils) (1d on all heavy hydrocarbon oils 1933-1947) | https://api.parliament.uk/historic-hansard/commons/1961/may/16/clause-2-rebate-on-heavy-oils |
| S29 | HODA 1979 s.6 at the point-in-time versions of 1 April 2008, 1 November 2008, 1 May 2009, 1 September 2009, 1 April 2010 and 1 January 2011 (aviation gasoline amounts) | https://www.legislation.gov.uk/ukpga/1979/5/section/6 |
| S30 | Hydrocarbon Oil Duties Act 1979, s.11 as originally enacted (kerosene other than aviation turbine fuel: rebate of £0.0022 a litre less than the rate) | https://www.legislation.gov.uk/ukpga/1979/5/section/11/enacted |
| S31 | Finance Act 1984, s.3(2) (kerosene rebate made equal to the rate from 6 p.m. on 13 March 1984) | https://www.legislation.gov.uk/ukpga/1984/43/section/3 |
| S32 | Finance Act 1980, s.3 (heavy-oil rate 10.00 ppl; aviation and other heavy-oil rebate raised from £0.0066 to £0.0077 a litre from 6 p.m. on 26 March 1980) | https://www.legislation.gov.uk/ukpga/1980/48/section/3 |

Every Finance Act cited in the tables can be read at `https://www.legislation.gov.uk/ukpga/<year>/<chapter>`.
The Hansard URLs above are the ones quoted for the anchor rates; the other Budget statements are in the
same historic Hansard series.

## 9. Weakest evidence

| Years | Weakness | What would settle it |
|---|---|---|
| 1909-1920 | Customs/excise split; continuation of customs duty after 1919 | Customs and Excise annual reports; 1920-21 orders |
| 1931 | Three rates in one year; dominant rate is 6d but 8d at year end | Monthly clearances by rate |
| 1933-1935 | DERV rate derived from the heavy oil rebate, not stated separately | Customs and Excise returns by oil category |
| 1962-1966 rebated gas oil | No Act citation was read for the 2d rate; it rests on the 17 April 1961 statement and the 15 June 1966 committee statement that heavy oils were "rebated all but 2d" | Finance Act 1962 table; Customs and Excise annual reports |
| 1956-1957 | Suez increase and the Treasury Order that removed it; Order number not obtained | The Order; Customs and Excise records |
| 1966-1969 | 10% regulator surcharges excluded; effective rate is 10% higher in those months | Surcharge Orders; monthly clearance data |
| 1977 | FA 1977 s.4 deemed in force 30 March; TBRM records petrol pump change 8 August; 84d petrol lasted one day | Commencement order; pump price records |
| 1979 | FA 1979 section number not verified; enacted text not digitised | Enacted text of FA 1979 |
| 1987-2000 | Petrol grade switch in 1989; the other grade's rate is not in the CSV | Digest of UK Energy Statistics (DUKES) motor spirit sales by grade |
| 1990-1991 DERV | QEP defective by 2.85 ppl for April 1990 to March 1991 | Corrected DESNZ series |
| 1999 DERV | QEP switches conventional to ULSD on 1 July, not the statutory date | DESNZ methodology note |
| 2026 | HMRC table ends at 52.95; QEP shows 57.95 from November | Autumn 2026 Finance Act or Order |

## 10. Open questions

1. **Petrol grade, 1987-2000.** Should the pakset use leaded, unleaded, or a sales-weighted blend?
   The CSV uses leaded to 1988 and unleaded from 1989. A blend needs annual sales by grade.
2. **Regulator surcharges, 1966-1969.** Should the effective duty include the 10% surcharge? The CSV
   uses the statutory rate; the difference is at most 0.47 ppl and lasts less than a year.
3. **The 2026 November rise.** What instrument raised the rate to 57.95 ppl on 1 November 2026, and
   is it permanent? QEP is the only source found.
4. **The 1990 DERV defect.** Should it be reported to DESNZ, and should a corrected value replace
   19.02 if published? The statute is the present authority.
5. **Purchase tax band for petrol, 1940-1972.** Which rate applied? The general structure is known;
   the band is not.
6. **The 1977 date conflict.** Did petrol revert to 6s on 30 March, as FA 1977 says, or on 8 August,
   as TBRM says? The annual value is 6.60 either way; a monthly series would need the date.
7. **Diesel grade, 1997-2008.** Should the pakset use ULSD (the CSV choice) or conventional diesel?
   The difference is up to 6.59 ppl in 2007.
8. **The 1 November 2026 avgas rise.** HMRC's rates table of 29 October 2026 shows 36.29 ppl;
   HODA 1979 s.6(1A)(aa) as in force on 1 December 2026 shows 38.20 ppl. The pakset holds 36.29 in
   2027, the same treatment as the road duty series' 1 November 2026 rise. Should both series be
   restated at the 2027 statutory rate?

The former questions 8 (avgas before 1 November 2008), 9 (kerosene for marine gas turbines, now
section 6.2), 10 (the 1937-1968 rebated gas-oil rates) and 11 (diesel air after 1940) are closed.
HODA 1979 s.6(3), inserted by the Finance Act 1982, makes
the pre-2008 avgas position a statutory half rate rather than a missing series (section 7); the
Budget statements and the Finance Act 1967 give the pre-1969 gas-oil steps (section 6.1); and the
user directed on 2026-12-05 that diesel air carry the marine series with no separate category
(section 7). `[USER-DIRECTION:2026-12-05]`
