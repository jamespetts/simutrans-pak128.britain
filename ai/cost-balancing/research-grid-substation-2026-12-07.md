---
status: draft
verified: New ex-15 working tree, 2026-12-07; simutrans-extended ex-15 working tree, 2026-12-07; all external sources fetched 2026-12-07
---
# Grid substation: capital and routine maintenance (Item 1)

**Covers**: the two fields that price the engine's substation object — `cost_transformer` and
`cost_maintain_transformer` in `New/config/simuconf.tab` — for a British 132 kV grid supply point.
It researches the capital anchor, measures the annual routine maintenance per substation-year, and
converts both to `GBP1900` and to the integers the engine reads. **No pakset file has been edited.**

## Terms used in this report

- **pakset** — the data set of vehicles, ways, stations and other objects that the
  Simutrans-Extended program loads; here pak128.Britain-Ex.
- **substation object** — the engine's *transformer* object. The pakset does not define it as a
  `.dat` object: the power-line build tool creates it, priced by two global settings,
  `cost_transformer` (one-off purchase) and `cost_maintain_transformer` (monthly upkeep), both in
  `New/config/simuconf.tab`. One object is one site.
- **grid supply point (GSP)** — the substation at which a transmission network connects to a
  distribution network, transforming 132 kV to 33 kV or lower. In England and Wales the 132 kV
  network belongs to the distribution network operator; in Scotland 132 kV is a transmission
  voltage. A **bulk supply point** is the same function under another name. A **supergrid node** is
  a 275 kV or 400 kV substation, which the pakset does not model.
- **GBP1900** — pounds sterling at 1900 prices. Every `.dat` money field is stored in this money and
  the engine indexes it forward with a series in `New/config/prices.tab`.
- **Simucredit** — the engine's display unit of money; one Simucredit is 100 Simucents. For an
  integer field such as `cost_transformer`, one stored unit is one Simucredit, worth £0.396311 at
  1900 prices ([conversion-chains](../conversion-chains.md)).
- **routine maintenance** — the field quantity of `maintenance`, `fixed_cost` and
  `cost_maintain_transformer`: time-based upkeep that keeps an existing asset serviceable without
  replacing it; it excludes renewal, replacement, refurbishment and overhaul
  ([evidence-standards](../evidence-standards.md) field register;
  [maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md)).
- **MEAV** — modern equivalent asset value: the cost of replacing an asset with a modern equivalent.
- **RIIO-ED1** — the Office of Gas and Electricity Markets (Ofgem) price control for the electricity
  distribution network operators from 1 April 2015 to 31 March 2023; the operators' 2014 asset
  reports state their RIIO-ED1 plans.
- **CV13** — the cost-and-volume reporting table in the RIIO-ED1 regulatory instructions and
  guidance that the operators cite for inspection-and-maintenance expenditure. Its numbering changed
  between guidance versions; the row numbers below are quoted as printed in the operator documents
  and are not mapped here to asset classes.

## 1. Result

| Field | Current value in `simuconf.tab` | Current meaning in `GBP1900` | Recommended | Recommended meaning in `GBP1900` |
|---|---:|---:|---:|---:|
| `cost_transformer` | 6,308,177 | 2,500,000 | **63,082** | **25,000** |
| `cost_maintain_transformer` | 2,628 | 24,996 per year | **17** | **161.7 per year** |

The capital value is **100 times** the researched anchor: 6,308,177 stored Simucredits is £2,500,000
at 1900 prices, where the anchor is £25,000. The maintenance value is £24,996 a year — **1.00 per
cent of that inflated capital**, the forbidden capital-share form — and 154 times the measured rate.
The applied capital comes from [infrastructure-cost-synthesis](../infrastructure-cost-synthesis.md)
§3.7; the maintenance value is exactly one per cent of it. Neither measures its field's quantity.

The capital anchor is **supported within a band of about 1.5 either side**: the 1933 Board total is
consistent with £25,000 a station at the line rate the project's research documents assume, and an
independent modern build-up of a 132 kV GSP's plant gives £21,100-£34,900 at 1900 prices.

## 2. The field quantities

`cost_transformer` is the one-off purchase price of one substation object, in whole Simucredits. It
is not a rate and has no denominator. The engine indexes it by the `buildings` series
(`settings_t::get_cost_transformer()`, `dataobj/settings.cc`).

`cost_maintain_transformer` is the routine monthly upkeep of one substation object, in whole
Simucredits per base month. The finance code applies `calc_adjusted_monthly_figure` to the
accumulated buildings maintenance (`player/finance.cc`), so the stored value is charged 24 times a
year: one stored unit is £9.511464 a year at 1900 prices (24 × £0.396311). It measures inspection,
oil testing, switchgear servicing, protection testing, battery and auxiliary upkeep and site
upkeep — not replacement, not faults and not refurbishment.

If either key is absent from `simuconf.tab`, the compiled-in default applies (`dataobj/settings.cc`):
2,500 Simucredits, £990.78 at 1900 prices, for the capital, and 20 Simucredits a base month, £190.23
a year, for the maintenance. The researched maintenance value is close to that compiled-in default;
the applied capital value is 2,523 times it.

## 3. Part A — capital

### 3.1 The 1933 anchor and its arithmetic

The Grid built under the Electricity (Supply) Act 1926 was complete in 1934: 4,000 route miles of
transmission line and 273 transforming and switching stations ("grid points"), for approximately
£27,000,000, excluding interest during construction
`[LITERATURE:https://www.gracesguide.co.uk/Central_Electricity_Board]`
`[LITERATURE:https://api.parliament.uk/historic-hansard/commons/1933/mar/08/electricity-supplies]`.

Splitting that total:

| Step | Value | Working |
|---|---:|---|
| Grid capital, 1933 money | £27,000,000 | Hansard, HC Deb 8 March 1933 vol 275 cc1161-2 |
| Deflated to 1900 (index 1933 = 158) | £17,088,608 | 27,000,000 ÷ 1.58 |
| 4,000 route miles at £4,000 a mile, 1933 | £16,000,000 | the rate used in [infrastructure-cost-evidence](../infrastructure-cost-evidence.md) §9, which the project's research documents do not source separately |
| The same, at 1900 prices | £10,126,582 | 16,000,000 ÷ 1.58 |
| Residual for 273 stations | £6,962,025 | 17,088,608 − 10,126,582 |
| **Per station** | **£25,502** | 6,962,025 ÷ 273 |

The anchor is therefore **£25,000 a station at 1900 prices**, rounded down from £25,502. The split
is an inference, not a measurement: it assumes every pound not spent on line was spent on a station
and that the line rate is uniform. That line rate is not separately sourced in the project's
research documents, so the anchor moves with it:

| Line rate assumed, 1933 | Lines | Residual for 273 stations | Per station, 1900 |
|---:|---:|---:|---:|
| £3,000 a mile | £12,000,000 | £15,000,000 | £34,775 |
| £4,000 a mile | £16,000,000 | £11,000,000 | £25,502 |
| £5,000 a mile | £20,000,000 | £7,000,000 | £16,229 |

The residual is positive across that range and the station share of the total (25 to 56 per cent) is
plausible; the range £16,229-£34,775 at 1900 prices is the honest uncertainty of the 1933 evidence.
The anchor cannot be tested against a station-by-station account, because no CEB station account has
been found in a readable source. The Central Electricity Board annual reports for 1931-1939 are
catalogued at HathiTrust as search-only, and the 1927-1930 volumes, which are full-view, predate the
stations' completion `[LITERATURE:https://catalog.hathitrust.org/Record/102222157]`.

### 3.2 Independent modern build-up of one 132 kV GSP

UK Power Networks' 2014 asset-stewardship reports give the measured component costs of a 132 kV GSP
in its London (LPN) and South Eastern (SPN) licence areas:

| Component | Measured value | Source |
|---|---:|---|
| New 132 kV transformer, purchase cost | £450,000 (2014) | LPN Transformers, Appendix 4 |
| 132 kV transformers per site | 2.68 | 171 on 61 sites (LPN), 164 on 64 sites (SPN) |
| 132 kV circuit breaker, MEAV | £468,599 | £97m ÷ 207 items (LPN) |
| 132 kV circuit breakers per site with 132 kV switchgear | 8.28 | 207 on 25 sites (LPN) |

| Build-up | 2014 money | GBP1900 (÷145.73) |
|---|---:|---:|
| 2.68 transformers at £450,000 | £1,206,000 | £8,276 |
| 8.28 circuit breakers at £468,599 | £3,880,000 | £26,625 |
| **Plant total, 8.28 circuit breakers a site** | **£5,086,000** | **£34,900** |
| Plant total, 4 circuit breakers a site | £3,080,000 | £21,100 |

The band is wide because the circuit-breaker count per site is uncertain: the London document counts
207 breakers at 25 sites but 171 132 kV transformers at 61 sites, so many transformer sites have no
132 kV breaker of their own.

### 3.3 What the current value means

6,308,177 stored Simucredits × £0.396311 = **£2,500,000 at 1900 prices**, which is 100 times the
anchor. At the 2014 index that is £364,325,000 — above the £67,600,000-£158,450,000 range that
[infrastructure-cost-evidence](../infrastructure-cost-evidence.md) §9 records for a 400/132 kV
supergrid node. The value is therefore indefensible even under the 400 kV model that the 2026-11-24
modelling choice rejected.

The source of the error is visible in
[infrastructure-cost-synthesis](../infrastructure-cost-synthesis.md) §3.7, which records the
recommendation as "2,500 → 6,308,177". 6,308,177 is the correct stored value for £2,500,000 at 1900
prices, so the conversion step is sound and the anchor fed into it was 100 times too large. The
exact step at which £25,000 became £2,500,000 is not recorded.

### 3.4 Recommended capital

**`cost_transformer` = 63,082**, from £25,000 × 2.523271. Applying the exact residual £25,502 would
give 64,348, which is within 2 per cent; the anchor is kept at the round £25,000 recorded in
[cost-balancing-register](../cost-balancing-register.md). Grade **DERIVED** (arithmetic on a
measured total at a published rate), confidence **medium**.

The combined evidence band is **£16,200-£34,900 at 1900 prices**: the 1933 residual ranges from
£16,229 to £34,775 with the line rate, and the independent modern build-up of a 132 kV GSP's plant
gives £21,100-£34,900. The anchor of £25,000 lies inside both ranges, so it is verified to within
about a factor of 1.5 and the applied value of £2,500,000 is excluded by both.

## 4. Part B — annual routine maintenance

### 4.1 Scope

The field quantity is the whole-site routine upkeep of one 132 kV GSP per year. The build-up below
covers 132 kV transformers, 132 kV switchgear and substation civil works. It **excludes**:

- capital replacement and refurbishment (the "proposed investment" figures in the same documents are
  non-load-related capital expenditure — spending that replaces or refurbishes existing assets rather
  than accommodating new demand — not maintenance);
- fault repair and severe weather, which the operators report as separate cost categories;
- protection and control, batteries, low-voltage alternating-current systems and auxiliary
  transformers, for which no per-site rate was found;
- substation electricity, business rates, depreciation, network control and security.

The value is therefore a **lower bound** on the whole-site quantity. The direction of the residual
error is upward.

### 4.2 Transformers

The London transformers report gives a whole-life case study for a 40-year-old 132 kV transformer:
main-tank and selector dissolved-gas analysis annually, diverter maintenance every four years,
selector maintenance every 16 years, and inspection every six months. The cost table charges
£1,000 a year for inspection and maintenance, with £4,000 in every fourth year
`[LITERATURE:https://library.ukpowernetworks.co.uk/Library/GetPdf?pdfUrl=Asset_Management_Documents%2FVolume_Justification%2FLPN%2FUKPN_LPN_Asset_Plan_Grid_%26_Primary_Transformers.pdf]`.

| Item | Value |
|---|---:|
| Four-year cycle | (3 × £1,000 + £4,000) ÷ 4 = £1,750 a transformer-year |
| Ten-year table total | £16,000 ÷ 10 = £1,600 a transformer-year |
| Rate used (midpoint) | £1,675 a transformer-year |
| Transformers per site | 2.68 |
| **Component** | **£4,489 a site-year** |

### 4.3 132 kV switchgear

Both switchgear reports plot whole-life maintenance per circuit breaker over the 52-year average
asset life. The bars were read from the vector drawing of each chart and scaled against the printed
axis (0-160 £k in the London report, 0-140 £k in the South Eastern report). Two statements in the
text check the reading: the London report says an air-blast breaker costs five times a gas-insulated
(GIS) or sulphur-hexafluoride (SF6) outdoor breaker, and the reading gives 5.2; the South Eastern
report says a bulk-oil breaker costs almost £20,000 more than an SF6 outdoor breaker over life, and
the reading gives £18,200.

| Breaker type | London whole-life | London per breaker-year | South Eastern whole-life | South Eastern per breaker-year |
|---|---:|---:|---:|---:|
| Air blast | £145,600 | £2,800 | £132,700 | £2,552 |
| Bulk oil | £36,500 | £702 | £23,600 | £454 |
| SF6 outdoor | £27,900 | £537 | £5,400 | £104 |
| GIS | £27,900 | £537 | £29,500 | £567 |

The London population is 29 air-blast, 33 bulk-oil, 25 SF6 outdoor and 120 GIS breakers (207 in
total). Weighting by that population gives £45,800 a breaker over 52 years, or **£880 a
breaker-year**. At 8.28 breakers a site the component is **£7,286 a site-year**.

### 4.4 Civil works

The London civil report records 223 operational grid and primary sites, of which 63 are grid
substation buildings, and gives five inspection-and-maintenance lines for RIIO-ED1 (eight years):
£7.91m, £5.04m and £5.74m for repair and maintenance of civil works, and £1.62m and £1.66m for
inspections
`[LITERATURE:https://library.ukpowernetworks.co.uk/Library/GetPdf?pdfUrl=Asset_Management_Documents%2FVolume_Justification%2FLPN%2FUKPN_LPN_Asset_Plan_Civils.pdf]`.

| Item | Value |
|---|---:|
| Five lines over eight years | £21,970,000 |
| Per year | £2,746,250 |
| Per grid or primary site (223 sites) | **£12,315 a site-year** |

The programme covers grid, primary and secondary sites, so attributing the whole sum to the 223
grid and primary sites is an assumption and probably overstates the grid-site share. Attributing it
to the 63 grid buildings instead would give £43,591 a site-year, which is implausible because the
same programme demonstrably covers the 152 primary and the 19,062 distribution sites. The 223-site
allocation is used.

### 4.5 Build-up and conversion

| Component | £ a site-year, 2014 | Grade |
|---|---:|---|
| Transformers | 4,489 | DERIVED (measured rate × measured count) |
| 132 kV switchgear | 7,286 | DERIVED (chart-read rate × measured count) |
| Plant subtotal | **11,775** | DERIVED |
| Civil works and inspections | 12,315 | DERIVED (measured total ÷ assumed population) |
| **Total** | **24,090** | ESTIMATE |

Deflation and conversion, using the `buildings` series in `New/config/prices.tab`
(2014 = 14,573, so the divisor is 145.73):

```
24,090 ÷ 145.73            = £165.31 at 1900 prices
165.31 ÷ 9.511464          = 17.38 stored units
round                      = 17
```

**`cost_maintain_transformer` = 17**, which is £161.70 a substation-year at 1900 prices. The engine
then charges £23,564 in 2014 (against the measured £24,090, 2.2 per cent low), £255 in 1933 and
£35,637 in 2026.

Band: the measured plant-only subtotal is £11,775, which converts to 8.49 and rounds to **8**; the
civil-inclusive total is **17**. The whole-site quantity is at least 17, because protection and
control, batteries and auxiliary systems are additional. Recommended point **17**, band **8-17**,
grade **ESTIMATE**, confidence **medium**. The weak link is the civil allocation, not the plant
rates.

### 4.6 Cross-checks

- The recommended value is 0.65 per cent of the capital a year. The pakset's own power-line
  maintenance, £10.1 a kilometre-year against a line capital of £2,942 a kilometre at 1900 prices,
  is 0.34 per cent ([maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md)).
  A substation, which has more components per unit of capital, sitting between 0.34 and 1.5 per cent
  is consistent.
- The value is not a round share of capital, so it will not trip
  [audit_capital_proportional.py](audit_capital_proportional.py).

## 5. Arithmetic summary

| Field | Measured | Year | Deflator | GBP1900 | × or ÷ | Stored |
|---|---:|---|---:|---:|---|---:|
| `cost_transformer` | £27,000,000 total, 273 stations | 1933 | 1.58 | 25,000 | ÷ 0.396311 | 63,082 |
| `cost_maintain_transformer` | £24,090 a site-year | 2014 | 145.73 | 161.70 | ÷ 9.511464 | 17 |

## 6. Sources

| Source | Date | What it states | Scope | Grade | URL |
|---|---|---|---|---|---|
| Grace's Guide, *Central Electricity Board*, abridged from *British Commerce and Industry* 1934 | 1934 | 4,000 route miles, 273 transforming and switching stations, 11,000,000 hp, £27,000,000 | Whole Grid, all voltages | MEASURED (contemporary account) | https://www.gracesguide.co.uk/Central_Electricity_Board |
| Hansard, HC Deb 8 March 1933 vol 275 cc1161-2 | 1933 | Total capital expenditure on the Grid approximately £27,000,000, excluding interest during construction | Whole Grid | MEASURED (ministerial statement) | https://api.parliament.uk/historic-hansard/commons/1933/mar/08/electricity-supplies |
| UK Power Networks, *Asset Stewardship Report 2014, LPN Grid & Primary Transformers*, v2.0 | 2014 | 171 132 kV transformers on 61 sites; £450,000 new purchase; £1,000 a year plus £4,000 every fourth year | 132 kV transformers, London | MEASURED (company asset data) | https://library.ukpowernetworks.co.uk/Library/GetPdf?pdfUrl=Asset_Management_Documents%2FVolume_Justification%2FLPN%2FUKPN_LPN_Asset_Plan_Grid_%26_Primary_Transformers.pdf |
| UK Power Networks, *Asset Stewardship Report 2014, SPN Grid & Primary Transformers*, v2.0 | 2014 | 164 132 kV transformers on 64 sites | 132 kV transformers, South East | MEASURED | https://library.ukpowernetworks.co.uk/Library/GetPdf?pdfUrl=Asset_Management_Documents%2FVolume_Justification%2FSPN%2FUKPN_SPN_Asset_Plan_Grid_%26_Primary_Transformers.pdf |
| UK Power Networks, *Asset Stewardship Report 2014, LPN 132 kV Switchgear*, v2.0 | 2014 | 207 breakers at 25 sites, MEAV £97m; whole-life maintenance 52 years; air blast five times GIS/SF6 | 132 kV switchgear, London | ESTIMATE (bar heights read from a published chart) | https://library.ukpowernetworks.co.uk/Library/GetPdf?pdfUrl=Asset_Management_Documents%2FVolume_Justification%2FLPN%2FUKPN_LPN_Asset_Plan_132kV_Switchgear.pdf |
| UK Power Networks, *Asset Stewardship Report 2014, SPN 132 kV Switchgear*, v2.0 | 2014 | 201 breakers, MEAV £161m; bulk oil almost £20,000 more than SF6 outdoor over life | 132 kV switchgear, South East | ESTIMATE (bar heights read from a published chart) | https://library.ukpowernetworks.co.uk/Library/GetPdf?pdfUrl=Asset_Management_Documents%2FVolume_Justification%2FSPN%2FUKPN_SPN_Asset_Plan_132kV_Switchgear.pdf |
| UK Power Networks, *Asset Stewardship Report 2014, LPN Civils*, v2.0 | 2014 | 223 grid and primary sites, 63 grid buildings; five inspection-and-maintenance lines totalling £21.97m over eight years | Substation civil works, London | MEASURED | https://library.ukpowernetworks.co.uk/Library/GetPdf?pdfUrl=Asset_Management_Documents%2FVolume_Justification%2FLPN%2FUKPN_LPN_Asset_Plan_Civils.pdf |

## 7. Sources checked and not used

- **IET and Parsons Brinckerhoff, *Electricity Transmission Costing Study* (2012)** states its
  technology scope as 400 kV alternating-current overhead line, cable and gas-insulated line and
  320/400 kV direct-current cable; it contains no 132 kV substation figure.
- **Ofgem RIIO-ED1 regulatory instructions and guidance (2015)** define the reporting tables but
  publish no filled cost or volume data; the operators' filled packs were not obtained.
- **SP Energy Networks RIIO-T2 and RIIO-T3 cost documents** were searched for a per-site 132 kV
  rate; the RIIO-T3 cost-assessment file returned HTTP 403 and no figure from them is used.
- **National Grid Strategic Options Technical Appendix** (a 400 kV cost book) was blocked by the
  site's bot protection; no figure from it is used.

## 8. What would change these values

- **Capital.** A CEB station account, or a 1930s contract price for one named 132 kV grid point,
  would replace the residual inference. A count of circuit breakers per GSP would narrow the modern
  band.
- **Maintenance.** A per-site routine-maintenance figure from a distribution network operator's
  regulatory reporting pack — cost and volume in the same table — would replace the civil
  allocation and the chart read. The plant rates themselves are measured.

## 9. Open questions

1. Does any CEB or Electricity Commission account break the £27m into lines, stations and land?
   The 1931-1939 annual reports are search-only at HathiTrust and were not read.
2. Why does the London switchgear report count 207 breakers at 25 sites while counting 171 132 kV
   transformers at 61 sites? The answer decides whether 8.28 or about 4 breakers is the right
   per-GSP count, and therefore whether the capital cross-check centres on £35,000 or £21,000.
3. Are protection and control, batteries and low-voltage auxiliary systems a material part of a
   132 kV GSP's routine upkeep in the operators' accounts? If so, the recommended maintenance value
   is a floor and should rise.
4. Should the pakset carry the 1933 anchor indexed forward, or should the substation object be split
   by era (a 1930s outdoor station and a modern gas-insulated station), as the power line is split
   between 132 kV and 400 kV?
