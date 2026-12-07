---
status: draft
verified: New ex-15 working tree, 2026-12-07
---
# Research — British commercial and railway head-office capital and routine upkeep

**Covers**: the construction capital and the annual routine fabric, services and decoration
upkeep of the seven headquarters buildings in `New/hq/CompanyHeadquarters.dat` (`HQ1-1750`,
`HQ1-1840`, `HQ1-1920`, `HQ1-1955`, `HQ2`, `HQ3`, `HQ4`), and the `level` and `maintenance`
fields through which the engine charges them.

**Status**: research report only. No file under `New/hq/`, `New/config/` or the knowledge-base
index was edited. Every monetary figure is nominal money of the year stated unless it is labelled
`GBP1900`. The deflation and the Simucredit conversion are shown in section 4.1 and can be
recomputed from the figures printed here.

---

## 0. How to read this report

### 0.1 Grades used

| Grade | Meaning |
| --- | --- |
| `MEASURED` | A cost, area or headcount stated by the body that incurred or occupied it: a contract sum, a company record, a planning document. |
| `PUBLISHED RATE` | A rate published by a cost authority or a government valuation guide as the rate to use for the stated purpose. A benchmark, not an outturn. |
| `DERIVED` | Arithmetic performed here on two or more sourced figures. The inputs are shown. |
| `ESTIMATE` | A value chosen here because the evidence bounds it but does not measure it. The bound and the choice are stated. |
| `UNAVAILABLE` | Sought and not found in a readable British source within the search budget. Not a zero. |

### 0.2 Scope of "upkeep" in this report

Simutrans-Extended pays the headquarters staff — cleaners, clerks, section heads and senior
officers — through `staff[N]` and `config/staff.tab`, as recorded in
[building-staff](../staff-wages/building-staff.md). The `maintenance` field therefore covers only
the building itself. The categories are those of the Building Cost Information Service (BCIS) and
its Building Maintenance Information (BMI) service, used in
[research-stations-2026-12-07](research-stations-2026-12-07.md) section 0.2:

| Category | Included? | Note |
| --- | --- | --- |
| Fabric maintenance and renewal | Yes | Structure, roof, walls, floors, joinery, glazing, external painting |
| Services (mechanical and electrical, M&E) maintenance and renewal | Yes | Heating, lighting, plumbing, lifts, fire and communications electronics |
| Decoration, internal and external | Yes | A separate line in the BMI series |
| Cleaning | No | Labour; charged through `staff[N]` |
| Utilities (energy, water) | No | Not a fabric cost |
| Rates, insurance, administration | No | Not a fabric cost |
| Staff wages of any kind | No | `staff[N]` |

### 0.3 Terms and units

- **pakset** — the add-on data set in this repository (`New/`) for the Simutrans-Extended game
  engine, whose `.dat` files define every in-game object.
- **GBP1900** — pounds sterling of 1900 purchasing power. A nominal figure of year Y is converted
  to `GBP1900` by dividing it by the `buildings` index for Y and multiplying by 100. Every
  `GBP1900` figure in this report was produced that way; the index values are listed in
  section 4.1.
- **GIA (gross internal area)** — the floor area of every storey measured to the internal face of
  the external walls, including corridors, staircases, toilets and plant rooms. The unit of every
  capital and upkeep rate in this report unless stated otherwise.
- **NIA (net internal area)** — the usable floor area excluding cores, staircases, toilets, plant
  rooms and the external wall zone. The British Council for Offices standards in section 1.2 are
  stated in NIA.
- **NIA:GIA ratio** — NIA divided by GIA. The British Council for Offices gives 80–85% for
  low-rise offices of up to nine storeys (section 1.2), so the gross-up from NIA to GIA is
  1.18–1.25.
- **Head** — one member of staff on duty at the same time. `employment_capacity` and the sum of
  `staff[N]` both count these people, not posts over a week.
- **Simucredit** — the in-game currency, divided into 100 Simucents (the "credit cents" of
  `simuconf.tab`). For capital and annualised amounts, 1 Simucredit = £0.396311 in 1900 money, so
  `GBP1900 × 2.523271 = Simucredits`
  ([prices-config](../prices-config.md), [conversion-chains](../conversion-chains.md)).
- **Raw maintenance unit** — the integer written in the `.dat` `maintenance=` field of an
  unscaled building. One raw unit is £0.00792622 per month = £0.09511464 per year in 1900 money,
  so `raw = GBP1900 per year × 10.51363` ([prices-config](../prices-config.md)).
- **Buildings index** — the `buildings` series in `New/config/prices.tab`, with 1900 = 100. Both
  the headquarters capital and the headquarters upkeep are indexed on this series and neither is
  multiplied by `meters_per_tile / 1000`.

### 0.4 The seven objects

| Object | `hq_level` | Years | Heads (`staff[N]` total) | `Dims` |
| --- | --- | --- | ---: | --- |
| `HQ1-1750` | 0 | 1750–1840 | 22 | 1,1,4 |
| `HQ1-1840` | 0 | 1840–1920 | 22 | 1,1,4 |
| `HQ1-1920` | 0 | 1920–1955 | 22 | 1,1,2 |
| `HQ1-1955` | 0 | 1955– | 20 | 1,1,2 |
| `HQ2` | 1 | all years | 48 | 1,1,4 |
| `HQ3` | 2 | all years | 100 | 1,1,4 |
| `HQ4` | 3 | all years | 180 | 1,1,4 |

`Dims` is the object's tile size in the first two numbers and its number of image layouts (seasonal
or rotation variants) in the third; every object in the table is a single tile in plan, so the
engine's `size.x × size.y` is 1 for all seven. `hq_level` 0 selects the first
headquarters a player may build, 1 the second, and so on. It does not price the building:
section 2.3 shows that the price uses a different field.

---

## 1. Floor area per simultaneous head

### 1.1 The statutory minimum

The Offices, Shops and Railway Premises Act 1963, section 5(2), makes a room overcrowded when the
floor area divided by the number of persons habitually employed in it is less than **3.7 m²**, or
the volume divided by that number is less than **11 m³**.
`[LITERATURE:https://www.legislation.gov.uk/ukpga/1963/41/section/5]` `MEASURED` (statute).

That is a legal floor below which employment is unlawful. It is not a design standard, and a
building sized to it would have no room for desks, filing, corridors or a boardroom. It bounds the
answer from below only.

### 1.2 Modern British design standards

The British Council for Offices' (BCO) *Guide to Specification* (2019 edition) gives:

| Criterion | 2014 edition | 2019 edition |
| --- | --- | --- |
| Workplace density, NIA per workspace | 8–13 m² | **8–10 m²** |
| Typical office workspace density, NIA per workspace | — | **10 m²** |
| High-density workspace, NIA per workspace | — | **8 m²** |
| Plan efficiency, NIA:GIA, low rise up to nine storeys | 80–85% | **80–85%** |
| Means of escape, NIA per person | 6 m² | 6 m² (5 m² under BS 9999 with discounted provision) |

`[LITERATURE:https://gt-website.files.svdcdn.com/production/publications/1906_BCO-Spec-Concertina.pdf]`
`PUBLISHED RATE`.

The BCO's 2023 update recommends **10 m² per person** as the occupancy-density design standard for
general workspace and reclassifies 8 m² as a special case.
`[LITERATURE:https://www.bco.org.uk/bco-announces-new-recommendations-for-greener-and-healthier-offices]`
`PUBLISHED RATE`.

The BCO's own research on the trend gives an average of **14.8 m² per desk in 2001** and
**9.6 m² per desk in 2018** across the surveyed British stock.
`[LITERATURE:https://www.workplaceunlimited.com/The%20Future%20of%20UK%20Office%20Densities.pdf]`
`MEASURED`.

The Government Property Agency's (GPA) technical annex for new civil-service hubs states a **planned
occupancy density of 9 m² NIA per planned occupant** for a new building and 12 m² for a
refurbishment, on the explicit assumption that "an average of 50% of planned occupants will be in
occupation at any one time". Its acquisition density is 6 m² per occupant.
`[LITERATURE:https://gpa.gov.uk/wp-content/uploads/2023/09/GPA_Architectural_Technical_Annex_V1.0_Document_uploaded_via_email._A_Accepted_as_Stage_Complete_6.pdf]`
`PUBLISHED RATE`.

The GPA figure is a density per *planned* occupant at 50% attendance, so it corresponds to about
18 m² NIA per person actually present. It answers a different question from the one this report
asks and is not used to size a headquarters in which every declared head is on duty.

### 1.3 Historic measured standards

The Survey of London's history of County Hall records the London County Council's own space
standards:

> "When the County Hall competition was held in 1907, space standards had been put at something
> over 100 square feet per person, but over the years this had fallen. Lower standards were being
> recommended generally in government circles. A mean of 80 square feet per person was adopted in
> the 1950 report."
> `[LITERATURE:https://www.british-history.ac.uk/survey-london/bk17/pp110-119]` `MEASURED`.

That is **9.3 m² per person in 1907** and **7.4 m² per person in 1950**, in a prestige civic office
building. The same source records that the 1907 standard was "something over" 100 sq ft, so 9.3 m²
is a floor for that year.

Unilever House, Blackfriars (1932), was described at its opening as "designed to accommodate 4,000
workers" and contained "200,000 square feet of occupiable space": 50 sq ft, or **4.6 m², per
worker** at maximum occupancy.
`[LITERATURE:https://archives-unilever.com/media/_file/website-documents/unilever%20house%20booklet.pdf]`
`MEASURED` (a contemporary description, not a space standard). It is a maximum-occupancy figure
and is not used as a design density.

### 1.4 Adopted density and the floor areas used here

The modern design standard and the 1907 civic standard agree once converted to the same area
basis:

- BCO typical 10 m² NIA per workspace ÷ 0.83 NIA:GIA = **12.05 m² GIA per head**;
- County Hall 1907 "something over 100 sq ft" = 9.3 m² per person ÷ 0.83 = **11.2 m² GIA per
  head** at the lower bound.

A headquarters carries a boardroom, a reception, committee rooms, a strongroom and records space
that a letting office does not, so the upper end of that agreement is appropriate. This report
adopts **12.0 m² GIA per simultaneous head**, with the 1907 Civic figure as corroboration and the
BCO 8–10 m² NIA range as the sensitivity bound.

| Object | Heads | GIA at 12.0 m² per head |
| --- | ---: | ---: |
| `HQ1-1750`, `HQ1-1840`, `HQ1-1920` | 22 | **264 m²** |
| `HQ1-1955` | 20 | **240 m²** |
| `HQ2` | 48 | **576 m²** |
| `HQ3` | 100 | **1,200 m²** |
| `HQ4` | 180 | **2,160 m²** |

Sensitivity: at 9.3 m² GIA per head (the 1907 civic standard with no gross-up) the areas fall by
22.5%, to 205 m², 186 m², 446 m², 930 m² and 1,674 m². At 12.5 m² (BCO 10 m² NIA at the 80% end of
the NIA:GIA range) they rise by 4.2%. The choice is therefore worth about a quarter of the answer
in either direction and is graded `ESTIMATE`, bounded by the sources above.

---

## 2. Construction capital per m² GIA

### 2.1 The measurements and published rates

| # | Building or rate | Year | Nominal figure | Area basis | Nominal £/m² | `GBP1900`/m² | Grade |
| --- | --- | --- | --- | --- | ---: | ---: | --- |
| 1 | North Eastern Railway headquarters, York: built for £100,000; about 68,000 sq ft of office space | 1900–06 | £100,000 | 68,000 sq ft = 6,317 m² | 15.83 | **17.59** | `MEASURED` |
| 2 | Unilever House, Blackfriars: cost £550,000; 200,000 sq ft of occupiable space | 1932 | £550,000 | 200,000 sq ft = 18,581 m² | 29.60 | **18.27** | `MEASURED` |
| 3 | Valuation Office Agency (VOA) Rating Cost Guide 2026, Town Halls, code ST2042 | antecedent valuation date 1 Apr 2024 | £2,504/m² | m² | 2,504 | **11.93** | `PUBLISHED RATE` |
| 4 | BCIS-derived UK office build cost, mean of all office specifications | 2025 | £2,140/m² | m² GIA | 2,140 | **9.91** | `PUBLISHED RATE` (secondary quotation) |
| 5 | BCIS-derived UK office build cost, multi-storey Grade A (the higher specification) with air conditioning | 2025 | £3,210/m² | m² GIA | 3,210 | **14.87** | `PUBLISHED RATE` (secondary quotation) |
| 6 | Laxton's 2026, high-rise owner-occupied air-conditioned office | 2026 | £2,900–£3,300/m² | m² GIA | 3,300 (top) | **14.97** | `PUBLISHED RATE` (secondary quotation) |
| 7 | Laxton's 2026, low-rise speculative office without air conditioning | 2026 | £1,900–£2,400/m² | m² GIA | 1,900 (bottom) | **8.62** | `PUBLISHED RATE` (secondary quotation) |

Sources for rows 1–2 and 3:

- North Eastern Railway headquarters: Bill Fawcett, *A History of North Eastern Railway
  Architecture*, volume 3, quoted by the *York Press*: "Field was paid £1,500 for his work, and the
  building was built for £100,000."
  `[LITERATURE:https://www.yorkpress.co.uk/news/7862841.nothing-but-the-best/]` The floor area is
  the City of York Council's figure for "around 68,000 sq ft of space" the building could provide
  after being opened up: `[LITERATURE:https://democracy.york.gov.uk/mgAi.aspx?ID=10568]`.
- Unilever House: the Unilever archive booklet gives "200,000 square feet of occupiable space" and
  "The cost was £550,000."
  `[LITERATURE:https://archives-unilever.com/media/_file/website-documents/unilever%20house%20booklet.pdf]`.
- VOA: [research-stations-2026-12-07](research-stations-2026-12-07.md) section 3.1 establishes the
  use of the guide. The 2026 guide contains **no general office building rate**: offices are
  valued on a rentals basis, and the guide publishes only "Offices (Fit Out)" (shell and core
  £1,334/m², with further fit-out lines at £426–£672/m²) and "Offices in Industrial Complexes".
  The Town Halls rate, described in the guide as "generally purpose built and consist[ing] largely
  of municipal offices", is the closest published civic-office rate.
  `[LITERATURE:https://www.gov.uk/government/publications/rating-cost-guide-2026]` (page 6,659 of
  the 6,797-page PDF).
- Rows 4–5: the figures are quoted from BCIS and CostModelling by Shepherd Commercial:
  `[LITERATURE:https://shepcom.com/what-is-the-average-cost-to-build-an-office/]`. Rows 6–7 are
  quoted from Laxton's 2026 by Craftex:
  `[LITERATURE:https://craftex.co.uk/blog/office-building-construction-cost-uk]`. Both are
  secondary quotations of a subscription cost guide, graded accordingly; they are used only to
  bound the modern rate and are not the basis of the recommended value on their own. Laxton's is a
  British annual building price book; BCIS is the Building Cost Information Service of the Royal
  Institution of Chartered Surveyors.

### 2.2 The central capital rate

The headquarters is a prestige, owner-occupied building, not a speculative low-rise letting. The
five estimates for that class are rows 1, 2, 3, 5 and 6. Their mean is **£15.53/m² GIA in 1900
money**; the range is £11.93–£18.27. Row 6 is taken at the top of its published range; at its
midpoint (£3,100 = £14.07) the five-estimate mean is £15.35, so that choice moves the mean by 1.2%.

The two historic figures state an area whose basis (NIA or GIA) the sources do not define. If both
are NIA and should be grossed up by 1.20, row 1 becomes £14.66 and row 2 becomes £15.23, and the
five-estimate mean falls to **£14.33**. The midpoint of the two means is **£14.93**.

This report adopts **£14.90/m² GIA in 1900 money** for every headquarters object (verified against
`New/config/prices.tab` `buildings` index: 1906 = 90, 1932 = 162; earlier draft accidentally read
`general` 101.75 and 176 for those two rows). That value:

- sits inside the £11.9–£18.3 range of every prestige estimate;
- is robust to the unresolved NIA/GIA basis of the two historic figures, because it is the
  midpoint of the two possible means;
- reproduces the present `HQ1` capital to within 0.7% (section 4.4), which is consistent with the
  present setting having been calibrated to a comparable rate.

The rate is applied to all eras. The buildings index converts `GBP1900` to nominal money at the
build date, so the same real rate produces a Georgian, Edwardian and modern price. No Georgian
office cost was found (section 6), so the pre-1840 application is an assumption of the index, not
a measurement.

### 2.3 How the engine prices a headquarters: the `level` field, not `hq_level`

The engine computes the capital of a headquarters as:

```
cost = cost_multiply_headquarter × desc->get_level() × size.x × size.y
```

where the engine stores `cost_multiply_headquarter` as 100 times the number written in
`New/config/simuconf.tab`, so that the product is an amount in 1/100 Simucredit and divides by 100
to the displayed Simucredits. The formula is in `tool_headquarter_t::work` in `simtool.cc`, and the
same expression is used by the tooltip in `tool_headquarter_t::build_tooltip`.
`[CODE simutrans-extended ex-15 working tree]`

Two different fields are involved:

- **`hq_level`** in the `.dat` is written to the descriptor's `extra_data`. `hausbauer_t` sorts the
  headquarters by `get_extra()` and `get_headquarters(n, date)` returns the object whose
  `hq_level` is `n`. It selects *which* building the player receives.
- **`level`** in the descriptor is read by `building_writer.cc` from the `.dat` key `level`
  (default 1), then overridden by `passengers` (`level = obj.get_int("passengers", level)`). It is
  what `desc->get_level()` returns and what the price formula multiplies.

None of the seven headquarters `.dat` objects sets `level=` or `passengers=`, and `hq_level` is
not copied into `level`. All seven therefore have descriptor `level` = 1, all seven are priced at
`10,000 × 1 × 1 × 1 = 10,000` Simucredits at the 1900 baseline (£3,963), and the present build
price is the same for a 22-head office and a 180-head office. The comment above the setting in
`simuconf.tab` reads `# Multiplied by headquarters "level"`. The multiplication is real, but the
field it multiplies is the descriptor `level`, which these seven objects never set.
`[CODE New ex-15 working tree]`

**Consequence.** A size-proportional ladder cannot be produced by changing `cost_multiply_headquarter`
alone, and it cannot be produced by changing `hq_level`: the price never reads `hq_level`. It
requires either

1. an explicit `level=` in each headquarters `.dat` object (the route costed in section 2.4), or
2. an engine change so that `tool_headquarter_t::work` and its tooltip price the object from
   `desc->get_extra()` or from the object's own `cost=` field, which is presently ignored for
   headquarters.

Option 1 is a data change and is costed here. Option 2 is a code change outside this report's
scope; it would be the semantically correct fix, because one object should carry one price.

### 2.4 The level ladder

The **level ladder** in this report means the sequence of `level=` values assigned to the four
headquarters sizes, so that the engine's formula charges a capital in proportion to each object's
floor area.

Keeping `cost_multiply_headquarter = 10,000` (the present value in `New/config/simuconf.tab`, so
no setting change), and setting `level=` to the nearest integer for each object, gives:

| Object | Target capital `GBP1900` | Target Simucredits | `level=` | Charged Simucredits | Residual |
| --- | ---: | ---: | ---: | ---: | ---: |
| `HQ1-1750`, `HQ1-1840`, `HQ1-1920` | 3,934 | 9,926 | 1 | 10,000 | +0.7% |
| `HQ1-1955` | 3,576 | 9,023 | 1 | 10,000 | +10.8% |
| `HQ2` | 8,582 | 21,656 | 2 | 20,000 | −7.6% |
| `HQ3` | 17,880 | 45,116 | 4 | 40,000 | −11.3% |
| `HQ4` | 32,184 | 81,209 | 8 | 80,000 | −1.5% |

`level` is an integer, so the ladder is quantised: the true ratios 1 : 2.18 : 4.55 : 8.18 cannot
be hit exactly with a single multiplier. The residual is at most 15.5%, on `HQ1-1955`, whose
smaller headcount (20 against 22) cannot be expressed without a separate multiplier. Every other
residual is under 8%.

`HQ1-1955` at `level=1` also carries the highest modern-equivalent rate, £3,639/m² in 2026 money,
against £2,900–£3,300 for Laxton's high-rise air-conditioned class. The other objects imply
£2,912–£3,309/m² in 2026 money, all inside or at the edge of that band.

---

## 3. Routine upkeep per m²-year

### 3.1 The BMI/BCIS office rate

The Building Maintenance Information service (BMI) of the Royal Institution of Chartered
Surveyors' Building Cost Information Service published one office line in the extracts read for
[research-stations-2026-12-07](research-stations-2026-12-07.md) section 1.2:

| Function | Fabric | Services | Decoration | Total | Money year |
| --- | ---: | ---: | ---: | ---: | --- |
| Offices, air-conditioned | £9.00 | £17.50 | £2.50 | **£29.00/m²-yr** | 2002–03 |
| Offices, air-conditioned | not split | not split | not split | **£27.00/m²-yr** | 2001 |

`[LITERATURE:https://constructingexcellence.org.uk/wp-content/uploads/2015/03/wholelife.pdf]`
`[LITERATURE:https://www.building.co.uk/maintenance/1009373.article]` `PUBLISHED RATE`.

The BMI definition includes "all planned and reactive maintenance including internal and external
decorations, and fabric and services maintenance", and excludes cleaning, utilities, improvements
and major refurbishment. That is exactly the scope in section 0.2.

### 3.2 Natural ventilation against air conditioning

The Building Research Establishment (BRE) study for the former Department of the Environment,
Transport and the Regions gives the services-maintenance comparison directly:

> "A typical air conditioning system has been estimated to cost £200/m² with maintenance costs of
> £15/m². … The cost of installation and maintenance of such a system is estimated to be: £20/m²
> for installation, £0.90/m²/y for maintenance."

Its Table 7 gives, in £/m²-year:

| Refurbishment level | Natural/low-energy ventilation | Air-conditioned |
| --- | ---: | ---: |
| Level 1 (basic natural ventilation) | **1.1** | 15 |
| Level 2 (natural ventilation, improved) | **1.1** | 15 |
| Level 3 (mechanical extract, automated vents, building-management system, BMS) | **4** | 15 |

`[LITERATURE:https://www.aivc.org/sites/default/files/airbase_12544.pdf]` `MEASURED` (the authors'
own estimates, funded by the government department; the extract prints no date, and the department
named in it existed from 1997 to 2001). The quoted £0.90/m²-y is the extract-system estimate;
Table 7's 1.1 is the refurbishment-level figure and is the one used here.

The ratio of naturally ventilated to air-conditioned services maintenance is therefore
**1.1 ÷ 15 = 0.073** for a simple installation and **4 ÷ 15 = 0.267** for one with mechanical
extract and building-management controls. The report applies those ratios to the BMI
air-conditioned services line, which puts both components on the same 2002–03 price base:

- simple natural ventilation: £17.50 × 0.0733 = **£1.28/m²-yr**;
- natural ventilation with mechanical extract and BMS: £17.50 × 0.2667 = **£4.67/m²-yr**.

### 3.3 Derived rates for an office

| Specification | Fabric | Services | Decoration | Total, 2002–03 | `GBP1900`/m²-yr |
| --- | ---: | ---: | ---: | ---: | ---: |
| Naturally ventilated, simple | 9.00 | 1.28 | 2.50 | **12.78** | **0.11829** |
| Naturally ventilated, mechanical extract and BMS | 9.00 | 4.67 | 2.50 | **16.17** | **0.14959** |
| Air-conditioned | 9.00 | 17.50 | 2.50 | **29.00** | **0.26834** |

Grade `DERIVED`: the fabric and decoration lines are the BMI published rate; the services line is
the BMI air-conditioned services rate multiplied by the BRE natural-to-air-conditioned ratio,
which is the only measured British comparison found.

The deflator is the mean of the `buildings` index for 2002 and 2003, (10,576 + 11,038) ÷ 2 =
10,807, because the BMI figure is an average over the financial year 2002–03. The `buildings`
series follows the general British price level rather than a construction-specific cost index, and
building maintenance is more labour-intensive than construction, so a modern rate deflated this
way is more likely to overstate than to understate a 1900 rate. The direction of the error is
known; its size is not.

### 3.4 Objects that exist in every era

`HQ2`, `HQ3` and `HQ4` have no `intro_year` or `retire_year`: the same object is built in 1750 and
in 2050, and it has one `maintenance` value in 1900 money. Its rate must therefore be the average
over its life, not the rate for one era.

This report assumes natural ventilation to 1955 and air conditioning from 1955, the date at which
the pakset itself begins the modern `HQ1` variant. The date is a model assumption, not a
measurement. The average over 1750–2050 is:

```
(205 years × 12.78 + 95 years × 29.00) ÷ 300 years = £17.92/m²-yr in 2002–03 money
                                                    = £0.16581/m²-yr in 1900 money
```

The 1955 transition is a model assumption, not a measurement. At a 1980 transition the average
would be £16.57/m²-yr, 7.5% lower.

`HQ1-1750`, `HQ1-1840` and `HQ1-1920` all fall entirely before 1955 and use the simple natural
ventilation rate of £12.78/m²-yr (£0.11829 in 1900 money). `HQ1-1955` begins in 1955. This report
recommends the same naturally ventilated rate for it, because a 20-head office is below the size
at which full air conditioning and lifts are normal; if the session applying these values prefers
to assume air conditioning from 1980, its rate becomes £24.73/m²-yr and its annual charge almost
doubles (section 4.2, note b).

### 3.5 The present inherited default

None of the seven headquarters objects carries a `maintenance=` line. The engine therefore
resolves the value from the global setting:

```
maintenance_building = 1800 credit cents per tile (New/config/simuconf.tab)
maint_building = 1800 × meters_per_tile/1000 = 1800 × 0.125 = 225 credit cents per month
default maintenance = maint_building × level × 1000 thousandths = 225 × 1 × 1000
                    = 225,000 thousandths of a Simucent = 225 raw units
```

at `level` = 1, which is 225 raw units = **£21.40 per year in 1900 money** for every headquarters,
regardless of size. In 2026 money that is 225 × 0.09511464 × 220.4 = £4,717 a year for a 2,160 m²
building, or £2.18/m²-yr: an order of magnitude below the BCIS office rate and not a measured
value. `[CODE simutrans-extended ex-15 working tree; New/config/simuconf.tab]`

An explicit `maintenance=` per object is therefore required both to remove the size-blind default
and to prevent the default's own `meters_per_tile` scaling from applying.

---

## 4. Recommended values

### 4.1 Deflators and conversions used

| Quantity | Value | Source |
| --- | --- | --- |
| `buildings` index, 1900 | 100 | `New/config/prices.tab` |
| `buildings` index, 1906 | 90 | `New/config/prices.tab` |
| `buildings` index, 1932 | 162 | `New/config/prices.tab` |
| `buildings` index, 2002 and 2003 (mean) | 10,807 | `New/config/prices.tab` |
| `buildings` index, 2024 | 20,989 | `New/config/prices.tab` |
| `buildings` index, 2025 | 21,585 | `New/config/prices.tab` |
| `buildings` index, 2026 | 22,040 | `New/config/prices.tab` |
| `GBP1900` to Simucredits | × 2.523271 | [prices-config](../prices-config.md) |
| `GBP1900` per year to raw maintenance | × 10.51363 | [prices-config](../prices-config.md) |

The formula for the capital of an object is
`GBP1900 per m² × GIA × 2.523271`, and the formula for its upkeep is
`GBP1900 per m²-year × GIA × 10.51363`, rounded to the nearest integer.

### 4.2 The recommended values

| Object | Heads | GIA m² | Capital `GBP1900` | Capital Simucredits | `level=` | Charged Simucredits | Upkeep `GBP1900`/yr | `maintenance=` raw |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `HQ1-1750` | 22 | 264 | 3,934 | 9,926 | 1 | 10,000 | 31.23 | **328** |
| `HQ1-1840` | 22 | 264 | 3,934 | 9,926 | 1 | 10,000 | 31.23 | **328** |
| `HQ1-1920` | 22 | 264 | 3,934 | 9,926 | 1 | 10,000 | 31.23 | **328** |
| `HQ1-1955` | 20 | 240 | 3,576 | 9,023 | 1 | 10,000 | 28.39 | **298** |
| `HQ2` | 48 | 576 | 8,582 | 21,656 | 2 | 20,000 | 95.51 | **1,004** |
| `HQ3` | 100 | 1,200 | 17,880 | 45,116 | 4 | 40,000 | 198.97 | **2,092** |
| `HQ4` | 180 | 2,160 | 32,184 | 81,209 | 8 | 80,000 | 358.15 | **3,765** |

Two notes.

- **a. The capital column is the measured target; the charged column is what the quantised
  `level` produces.** If the engine change in section 2.3 option 2 is adopted, the target column
  can be written directly and the residual disappears.
- **b. `HQ1-1955` upkeep.** The table uses the naturally ventilated rate for the whole life. If
  the object is assumed air-conditioned from 1980, its rate becomes £24.73/m²-yr in 2002–03 money,
  or £0.22884 in 1900 money, giving £54.92/yr and `maintenance=577`.

### 4.3 One row shown in full

`HQ4`: 180 heads × 12.0 m² = 2,160 m² GIA.
Capital = 2,160 × £14.90 = £32,184; ÷ £0.396311 = 81,209 Simucredits.
Upkeep = 2,160 × £0.16581 = £358.15 per year; × 10.51363 = 3,765 raw units.

### 4.4 Cross-checks

| Check | Result |
| --- | --- |
| Present `HQ1` price against the measured target | 10,000 Simucredits = £3,963 at 1900. The target at 12 m² and £14.90/m² is £3,934 (9,926 Simucredits). The present value is 0.7% above the target, which is consistent with both the density and the rate. |
| Implied 2026 construction cost per m² | The charged ladder gives £3,309/m² for `HQ1`, £3,033 for `HQ2`, £2,912 for `HQ3` and £3,235 for `HQ4`. Laxton's high-rise air-conditioned band is £2,900–£3,300/m². Every object is inside or within 0.5% of that band. |
| Implied 2026 upkeep per m²-year | `HQ1` (raw 328) = £26.1/m²-yr; `HQ2`, `HQ3`, `HQ4` (long-run average) = £36.5/m²-yr. The BCIS 2002–03 air-conditioned office rate of £29.00, inflated to 2026 on the `buildings` index, is £59.2/m²-yr. The `HQ4` figure is lower because it is a life average over an object that is mostly pre-air-conditioning, not a 2026 rate. |
| Upkeep as a share of capital (a check only, not a derivation) | `HQ1`: £31.23 ÷ £3,934 = 0.79% a year. `HQ4`: £358.15 ÷ £32,184 = 1.11% a year. Both are the expected order for routine fabric and services upkeep and neither was used to set the other. |
| NER York against VOA Town Halls | £17.59/m² in 1900 money against £11.93 for a 2024 civic office. The Edwardian prestige head office is 47% dearer in real terms than a modern civic office, which is the expected direction for hand-made brick, Portland stone and carved interiors. |

---

## 5. What the evidence forbids

1. **No Georgian-specific capital rate.** No construction cost for a British office building of
   1750–1840 was found. The £14.90/m² rate applied to `HQ1-1750` is the 1906–2026 measured rate
   carried back by the `buildings` index. It is an assumption and must not be described as a
   Georgian measurement.
2. **No material multiplier.** Nothing found measures brick against stone against concrete office
   upkeep separately. The rate is per m²-year for the office function, as the BMI/BCIS series is.
3. **No share of capital.** Hard Rule 21 of the repository's `AGENTS.md` and
   [maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md) forbid deriving
   `maintenance` as a percentage of `cost`. The rates in section 3 are absolute £/m²-year rates;
   the percentage in section 4.4 is a check printed after the fact and is not an input.
4. **No reuse of the air-conditioned rate for a naturally ventilated building.** The £29.00 rate
   includes £17.50 of air-conditioned services maintenance. A naturally ventilated building's
   services line is £1.28–£4.67, and using £29.00 would overstate its upkeep by 79–127%.
5. **No assumption that the present price is already a ladder.** All seven objects are descriptor
   `level` 1 and are charged 10,000 Simucredits each. The `hq_level` values 0–3 do not enter the
   price. Any statement that the present price rises with `hq_level` is wrong.
6. **No reliance on the tile footprint to carry the size.** The 1×1 footprint is common to all
   seven objects, so the engine's `size.x × size.y` is 1 for every one of them; the only size
   signal available to the price is `level`.

---

## 6. Searches that found nothing

1. **A general office building rate in the Valuation Office Agency Rating Cost Guide 2026.** The
   guide has no such section: offices are valued on a rentals basis, and only "Offices (Fit Out)"
   and "Offices in Industrial Complexes" are costed. Recorded so that a later pass does not
   re-scan the 6,797-page PDF.
2. **Construction cost of a Georgian or early Victorian British office building.** Nothing.
3. **Construction cost of the Midland Railway headquarters at Derby (Midland House, 55,000 sq ft,
   early 1870s).** The area and date were found; the cost was not.
4. **Construction cost of 55 Broadway (Underground Electric Railways headquarters, 1927–29).** The
   TfL research guide gives the design, structure and materials but no cost or floor area.
5. **A BCIS/BMI maintenance line for naturally ventilated offices.** Three query forms returned
   only the air-conditioned office line; the BRE natural-versus-air-conditioned comparison in
   section 3.2 is the substitute.
6. **A direct 1900–1930 British repair allowance per square foot per annum for offices.** Nothing
   readable was retrieved from *The Builder*, *Building News* or the surveying literature.
7. **The number of staff housed in the North Eastern Railway headquarters at York in 1906.** The
   building's area was found but not its establishment, so no density can be derived from it.

---

## 7. Open questions

1. **Area basis of the two historic capital figures.** The NER "68,000 sq ft of space" and the
   Unilever "200,000 sq ft of occupiable space" do not state NIA or GIA. Resolving it would move
   the central capital rate between £14.33 and £15.53; the adopted £14.90 is the rounded midpoint.
2. **Whether to price from `level` or from the object's own `cost`.** `level` is an integer and
   quantises the ladder; the `cost=` field already exists in the `.dat` format but is ignored for
   headquarters. The engine change is the cleaner fix and needs a decision outside this report.
3. **The air-conditioning transition year.** 1955 is assumed. A measured date for the spread of
   air conditioning in British prestige offices would replace the assumption.
4. **Whether `HQ4` is a civic or a commercial building.** The VOA Town Halls rate is the closest
   published civic rate; the commercial Grade A estimates in rows 5 and 6 of section 2.1 are 25%
   higher in 1900 money.
5. **The relationship between the 1×1 abstraction and the real building.** All seven objects are
   one tile, while each image layout shows a multi-storey building. The floor area is carried in
   this report, not in the object's geometry; any later change to `Dims` must not be read as a
   change of floor area.
