---
status: draft
verified: none
---
# Trailer and wagon maintenance by body type

**Covers**: three questions. (1) Whether one measured articulated-trailer maintenance line can
stand for every trailer body type, or whether refrigerated, tanker, car-carrier and other bodies
have measurably different upkeep. (2) Whether the rail wagon maintenance ladder needs a body-type
term. (3) What measured evidence supports the works refurbishment / overhaul events used for both.
Parent: [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md). Binding rule:
[evidence-standards](../evidence-standards.md). Claim tags: [claim-tags](../claim-tags.md).
Evidence register for this pass:
[research-rows-trailer-wagon-body-maintenance](research-rows-trailer-wagon-body-maintenance.csv).

## Method and access failures

- **Exa web search was unavailable**: `websearch` returned HTTP 402 ("exceeded your credits
  limit") on 2026-11-30. The search surface used instead was the DuckDuckGo HTML endpoint
  (`https://html.duckduckgo.com/html/?q=...`) fetched with `webfetch`; PDFs were read through the
  `r.jina.ai` text proxy because `webfetch` cannot parse PDFs. Every figure below was read on a
  fetched page or is carried from the named knowledge-base row.
- **commercialmotor.com article pages returned 403 / CAPTCHA** on 2026-11-30. The TIP 2025 and
  Cooks 1988 refurbishment figures are carried from
  [research-pricing-report-48](research-pricing-report-48.md) §3, which read the pages; a search
  snippet of the Commercial Motor knowledge hub independently reproduces the TIP "around one-third
  of the cost of buying a new one" wording. The primary pages were not re-read in this pass.
- **Escalation to the `general` subagent was refused** ("Subagent depth limit reached (1)").
  The brief for the parent session is in `## Escalation record` below.
- **Register**: `research-rows-trailer-wagon-body-maintenance.csv` uses the 20-column schema of
  [wear-rows-availability](wear-rows-availability.csv). Two schema limits are recorded in the rows
  themselves: the `class` column has no trailer value (the `road-other` class is used with the body
  named in `subclass`), and the `quantity` enum has no cost-rate value, so cost rates use the
  extended names `maintenance_cost_per_mile`, `maintenance_cost_per_year`,
  `overhaul_share_of_capital` and `maintenance_scope_note`.

## Field quantity definitions

Quoted from the field register in [evidence-standards](../evidence-standards.md), which is the
canonical definition:

| Field | Quantity as defined in the register |
|---|---|
| `fixed_cost` | "Monthly standing cost of the object itself." Raw cost per game month. |
| `runningcost` | "Per-kilometre cost of the object itself at the start of the overhaul cycle." Raw cost per km. |
| `max_distance_between_overhauls` | "Distance between heavy works events, converted from the historical interval at the class duty." Game km. |
| `max_months_between_overhauls` | "Calendar interval between heavy works events, whether or not the vehicle is used." Game months. |
| `overhaul_month_tenths` | "Out-of-service time for one heavy works event." Tenths of a game month. |
| `cost` | "Purchase or construction price of the object itself, excluding crew, fuel and station staff." Raw cost. |

`initial_overhaul_cost` and `max_overhaul_cost` are the money of one heavy works event at the
first event and at the top of the engine's sigmoid over `overhauls_before_max_cost` events
([maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md), "What the engine
charges").

Terms with a special meaning in this report:

- **Class**: "a group of like vehicles within a waytype and traction type that share the
  maintenance regime, duty, era and technology that determine the field quantity" (evidence
  standards). A value that covers most of a waytype/traction type is a type average, not a class
  estimate.
- **Body type**: the body fitted to a trailer or wagon chassis. The trailer body types in the
  question are flatbed/platform, curtain-sided, box/van, refrigerated, tanker, car carrier and
  livestock; the wagon body types are open mineral, open general, van/box, tank (including milk
  tank), flat, hopper and brake van.
- **A (annual maintenance total)**: the measured per-vehicle-year maintenance figure of a class
  (maintenance-decomposition, "Terms").
- **Head**: the part of a source figure charged continuously through `fixed_cost` and
  `runningcost`.
- **Envelope**: the decomposition treatment in which head plus the annualised overhaul provision
  equals the source figure ([source-composition](../vehicle-cost/source-composition.md)).
- **Capital target**: the 1900-money purchase price a workbook row is balanced to (column 13 of
  the `Overhauls & upgrades` sheet of `New/cost-balancing-capital.xlsx`; report 48 §5).

## Source table

Grades follow the definitions in [wear-research-brief](wear-research-brief.md). "Carried" means
the row was read and recorded by the named knowledge-base document; the underlying claim tag is
`[LITERATURE:<url>]`.

| Year | Vehicle / body | Figure as stated | Includes / excludes | Denominator | Source | Claim tag |
|---|---|---|---|---|---|---|
| 2016 (costs as at 1 Oct 2016) | 3-axle curtain-sided semi-trailer behind a 44-tonne artic | "Maintenance trailer GBP 4,002 a year (5.72 p/mile)" | One maintenance line; tyres (GBP 1,398), depreciation, VED and insurance are separate lines; **no workscope stated** | 70,000 miles a year; 12-year / 840,000-mile life; replacement GBP 22,488 | FTA *Managers' Guide to Distribution Costs* Oct 2016, Fig 7, reproduced in CLOCS, *Investigating the Construction Industry's Use of HGV Types*: https://clocs.org.uk/wp-content/uploads/2023/08/ICIU-HGVs-Final-Report.pdf ; carried from [road-maintenance-1959-2016](../vehicle-cost/road-maintenance-1959-2016.md) §4 and report 48 §3 | `[LITERATURE:https://clocs.org.uk/wp-content/uploads/2023/08/ICIU-HGVs-Final-Report.pdf]` STATED |
| 2016 | same combination, tractor | "Maintenance tractor GBP 7,290 a year (10.41 p/mile)" | as above | as above | as above | STATED |
| 2019 | trailer, FTA 2019 sample | GBP 4,276 at 70,000 miles; GBP 5,105 at 85,000; GBP 5,873 at 100,000 | one line; the Guide's only composition statement is "50% labour costs, 40% parts costs and 10% overhead costs" | per year at the stated mileage | FTA *Managers' Guide* sample 2019, Table 4; carried from report 48 §3 | `[LITERATURE: FTA Managers' Guide 2019 sample]` STATED |
| 2016 (published 12 Dec 2016) | tandem-axle curtain-sided trailer | "Maintenance and repairs 2.73" p/mile | "Maintenance and repairs"; tyres 1.58p/mile separate; a standing line "Fixed maintenance costs of 2nd trailer" is separate | 80,000 miles a year; trailer price GBP 18,500; 10-year depreciation | *Motor Transport* Cost Tables, 12 Dec 2016, p. 34; read in full 2026-11-30 at https://fliphtml5.com/rqsk/qhcs/Motor_Transport_Cost_Tables_2015/ | `[LITERATURE:https://fliphtml5.com/rqsk/qhcs/Motor_Transport_Cost_Tables_2015/]` STATED |
| 2016 | tri-axle curtain-sided trailer | "Maintenance and repairs 3.06" p/mile | as above; tyres 2.43p/mile | 80,000 miles a year; trailer price GBP 20,030; 10-year depreciation | same | STATED |
| 2016 | tractors 32t 4x2 / 38t 4x2 / 44t 6x2 | maintenance and repairs 7.85 / 7.95 / 8.36 p/mile | maintenance and repairs only | 80,000 miles a year | same | STATED |
| 2024 (survey to 30 Sep 2023) | 13.6m tri-axle curtain-sider | "Repairs and maintenance 5.22" p/mile (trailer page); the trailer's time-related total is GBP 4,803 a year and excludes R&M | "All service and repair related costs have been included under this heading ... Lubricants and certain additives are included." Operational overheads separately carry "maintenance and cleaning of tanker/refrigerated/garage equipment" | 75,000 miles a year; trailer price GBP 36,946; 10-year depreciation | RHA *Cost Tables 2024* (Apprise Consulting Ltd), pp. 12-14: https://www.rha.uk.net/Portals/0/Membership/Annual%20Cost%20and%20Pay%20Surveys/Cost-Tables-2024.pdf (read 2026-11-30) | `[LITERATURE:https://www.rha.uk.net/Portals/0/Membership/Annual%20Cost%20and%20Pay%20Surveys/Cost-Tables-2024.pdf]` STATED |
| 2024 | same tables, scope note | "these cost percentages will vary significantly between different types of operation e.g. long / short distance, tipper work / car transport / general haulage" | an operational variation statement, not a body-maintenance measurement | — | same, p. 3 | STATED |
| 2013-2026 (fee schedule, page updated 29 Jan 2026) | refrigerated / insulated bodies, ATP regime | initial certificate lasts 6 years; "retested every 3 years to keep it approved"; inspection GBP 90 ex-VAT a unit and certificate GBP 60 at Cambridge Refrigeration Technology (on-site: up to 3 units GBP 350) | statutory inspection and certification of the insulated body / refrigeration unit only; excludes repair work | per unit per test | DVSA, *Get a vehicle approved to transport perishable food in or out of the UK by road*, GOV.UK: https://www.gov.uk/guidance/atp-rules-on-carrying-perishable-foodstuffs-in-road-vehicles (read 2026-11-30) | `[LITERATURE:https://www.gov.uk/guidance/atp-rules-on-carrying-perishable-foodstuffs-in-road-vehicles]` STATED (interval), MEASURED (published fee) |
| 2000 (regulation in force; HSE page updated 9 Dec 2025) | road-tanker pressure systems | "Before using any qualifying pressure equipment (new or otherwise), a written scheme of examination (WSE) must be in place, and an examination undertaken"; the competent person sets and repeats examinations | examination regime only; hydraulic oils are out of scope | per system per examination | HSE, *Pressure Systems Safety Regulations 2000 (PSSR)*: https://www.hse.gov.uk/pressure-systems/pssr.htm (read 2026-11-30) | `[LITERATURE:https://www.hse.gov.uk/pressure-systems/pssr.htm]` STATED |
| 2025 | tri-axle curtainsider works refurbishment (TIP, Stoke-on-Trent) | "completely rejuvenated for around one-third of the cost of buying a new one"; "a further 10 years"; new tri-axle curtainsider GBP 35,000 | the figure **is** the works event: strip, wash, repair, shot-blast, repaint, re-curtain, overhaul axles, brakes and suspension | per trailer per event | *Commercial Motor*, 3 Oct 2025; carried from report 48 §3 (page 403 on 2026-11-30; knowledge-hub snippet reproduces the "one-third" wording) | `[LITERATURE: Commercial Motor 3 Oct 2025]` STATED |
| 1988 | trailer rebody / major conversion (Cooks) | "around GBP 4,000" for a flat-to-curtainsider body conversion against a new trailer "around GBP 12,000"; "close to GBP 10,000" for a major conversion on a 10-year-old trailer; "up to GBP 29,000" for a major conversion | body conversion and major conversion events; scope not itemised | per trailer per event | *Commercial Motor*, 21 Jul 1988, p. 47; carried from report 48 §3 | `[LITERATURE: Commercial Motor 21 Jul 1988 p. 47]` STATED |
| 1968 | 16-ton rigid, tipper or haulage body | maintenance 5.06d/mile for either; "you may need to allow more for maintenance and tyres" for tipper work | the Tables' maintenance item; tyres separate | 400 miles a week | *Commercial Motor*, 13 Sep 1968, p. 205; carried from [road-maintenance-1959-2016](../vehicle-cost/road-maintenance-1959-2016.md) §1 | `[LITERATURE:https://archive.commercialmotor.com/article/13th-september-1968/205/0-could-you-please-give-me-details-of]` STATED |
| 2024 (Indian Railways manual, uploaded 2024) | rail tank wagons | "Tank wagons form a special class of non-pooled rolling stock ... classified according to the product carried by the tank and its design"; the barrel is inspected before the hydraulic test | maintenance-manual chapter; the interval tables are behind the reader paywall and were **not** readable | — | Indian Railways, *Revised Maintenance Manual for Wagons 2.0*, ch. 9: https://www.scribd.com/document/742639562/CH-9 (first pages read 2026-11-30) | `[LITERATURE:https://www.scribd.com/document/742639562/CH-9]` STATED (analogue: Indian practice) |
| 1927-1950s | British milk tank wagons | railway-supplied chassis, dairy-supplied tank; vacuum-braked "due to their high-speed deployment"; vitreous-enamel-lined tanks, "unauthorised for loose or hump shunting"; dairies "washed them at both ends of the journey"; about 600 three-axle wagons built | qualitative regime statements only; no cost, no interval | — | https://en.wikipedia.org/wiki/British_railway_milk_tank_wagon (read 2026-11-30; article carries a single secondary source) | `[LITERATURE:https://en.wikipedia.org/wiki/British_railway_milk_tank_wagon]` STATED, weak |
| pre-1992 | HAA merry-go-round coal hoppers | "HAA and similar wagons were subjected to General Repairs (GR) at wagon workshops on a seven-yearly cycle ... The majority of HAA wagons received new bodies as part of these works" | heavy works event; the new body is capital under the envelope rule (report 52) | per wagon per event | RAIB report 02/2008, p. 21, paras 87-88, quoting BR Engineering Instruction WF/81 of 1980; carried from [research-pricing-report-52](research-pricing-report-52.md) row 14 | `[LITERATURE:https://assets.publishing.service.gov.uk/media/547c9032e5274a428d00017f/R022008_080131_King_Edward_Bridge.pdf]` STATED (official) |
| 1929, c1906, 1934-39 | private-owner open wagons | repair contracts at GBP 5 a wagon-year (Colchester Gas, 7-year term); sold with a 7-year repair contract (GRCW/Teague); GBP 5 8s 6d a wagon-year for 507 wagons (Arthur & Edward, 5-year term, all maintenance) | per wagon-year contract prices; scope of the 1929 contract not stated | per wagon-year | carried from [wagon-overhaul-source-analysis](wagon-overhaul-source-analysis.md) §2 (Essex D/F 27/2/108; Lightmoor COAL36 48) | `[LITERATURE: archive originals]` MEASURED (contract terms) |
| 1960s-70s | BR wagon types | repair monetary limits "set by wagon type and varied seasonally; from about GBP 1 (1973, Vanfits) upward"; over-limit wagons condemned | condemnation threshold per repair, not an annual rate | per repair event | ex-BR C&W staff testimony, https://www.rmweb.co.uk/topic/181446-wagon-maintenance-and-repairs/ ; carried from [wagon-overhaul-source-analysis](wagon-overhaul-source-analysis.md) §2 | `[LITERATURE:https://www.rmweb.co.uk/topic/181446-wagon-maintenance-and-repairs/]` STATED (testimony) |

## Class table: trailer body types

A **measured maintenance rate** is a direct observation of the field quantity (money per distance
or money per vehicle-year for the trailer itself). Confidence follows the interpolation rules in
[evidence-standards](../evidence-standards.md): `high` for a measured value, `medium` for a
derived value, `low` for an interpolated value, `very low` for an inherited or extrapolated value.

| Class (body type) | Era | Measured / stated maintenance rate | Denominator and duty | Grade | Confidence | What would move it, and in which direction |
|---|---|---|---|---|---|---|
| Curtain-sided semi-trailer (3-axle) | 2016-2024 | 5.72 p/mile (FTA 2016); 6.11 p/mile (FTA 2019 at 70,000); 5.22 p/mile (RHA 2024); 2.73-3.06 p/mile (MT 2016) | per mile at 70,000-80,000 miles a year | STATED (published surveys) | high for the class level, low for any single point | A fleet account would settle the level; the spread is 2.10x and could close either way |
| Same, axle variant | 2016 | tri-axle 3.06 / tandem 2.73 = **1.12** | same source and year | DERIVED | medium | a second survey carrying both variants; direction: up for more axles |
| Flatbed / platform trailer | all | UNAVAILABLE — no measured UK line found | — | UNAVAILABLE | — | RHA interactive cost table (member access); an operator account. Direction: at or below the curtainsider line (fewer body items) |
| Box / van trailer | all | UNAVAILABLE | — | UNAVAILABLE | — | as above. Direction: at or just below the curtainsider line |
| Refrigerated trailer | modern | UNAVAILABLE for the total. Measured add-on: ATP examination at GBP 50 a unit a year (DERIVED below). The refrigeration unit's own maintenance is unmeasured; the RHA tables book "maintenance and cleaning of tanker/refrigerated/garage equipment" to overheads, outside the trailer R&M line | per unit per year | DERIVED (add-on), UNAVAILABLE (total) | very low | Thermo King / Carrier UK service-contract prices; a temperature-controlled operator account. Direction: **up** |
| Tanker trailer | modern | UNAVAILABLE. A statutory examination regime exists (PSSR written scheme of examination for pressure systems; interval set per scheme, no default) | per system per examination | UNAVAILABLE | — | an inspection-house price list; a bulk-liquid operator account. Direction: **up** |
| Car carrier / car transporter | modern | UNAVAILABLE. Report 48 §7 already finds the car-carrier heads too low for their capital when the head is scaled by car capacity | — | UNAVAILABLE | — | *Motor Transport* / *Automotive Logistics* car-transport costings; an operator account. Direction: **up** (hydraulic deck systems) |
| Livestock trailer | all | UNAVAILABLE — no measurement found in this pass | — | UNAVAILABLE | — | a livestock haulier account; a bodybuilder service schedule. Direction: up (cleaning), magnitude unknown |
| Horse-drawn trailer (the 1857 Eagle rows) | 1857-1900 | the generator's "cart maintenance 5% of capital a year" rule; **no source** (report 48 §1.13) | percentage of capital | UNAVAILABLE (the rule is not evidence about the world) | — | a cart or horse-trailer repair account. Direction: unknown |

## Class table: wagon body types

Every wagon body type currently takes the same ladder: 4.2 / 8.7 / 14.3 / 24.8 / 23.8 GBP per
10-tonne wagon-year at 1900 / 1950 / 1970 / 1990 / 2020, scaled by `(payload/10)^0.4`
([research-pricing-report-43](research-pricing-report-43.md)). Report 43 states the type decision
explicitly: "Type (vacuum or air brake, flat or hopper) carries no separate factor: Hill's ±50 per
cent company range is the allowance for type and mileage."

| Class (body type) | Body-type effect on the annual rate | Overhaul / heavy-repair cadence evidence | Grade of the rate | Confidence | What would move it |
|---|---|---|---|---|---|
| Open mineral (16-ton PO/BR) | none measured | descale and repaint at 5 years, then 7 (BR policy 1954-62, secondary) | ESTIMATE (ladder) | low | a repair cost split by wagon type: TNA AN 112/25 *Unit cost of repair: wagons*; HMRS ME0354 |
| Open general / private-owner merchandise | none measured; the measured contracts that fix the level (1929, 1934-39) are open-PO fleets | repair-contract terms of 5 and 7 years (a term, not a measured interval) | ESTIMATE | low | as above; the Chasewater RCH per-job schedules |
| Van / box | none measured. BR repair limits were "set by wagon type" (Vanfits from about GBP 1 a repair in 1973), a type effect on the condemnation threshold | no measured cycle | ESTIMATE | very low | as above |
| Tank, including milk tank | none measured. Indian practice classes tank wagons as "a special class of non-pooled rolling stock" with product-specific barrel tests (analogue); milk tanks were washed at both ends of each journey and were barred from hump shunting (weak source) | **UNAVAILABLE** — no milk-wagon or tank-wagon overhaul interval was read; the Indian manual's interval tables are paywalled | ESTIMATE | very low | the manual's periodicity table; dairy company accounts; RID/CDG tank-test regulations |
| Flat | none measured | none measured | ESTIMATE | very low | as for open mineral |
| Hopper | none measured for the annual rate | HAA general repairs every **7 years**, "the majority ... received new bodies as part of these works"; the body is capital under the envelope rule (report 52 §3) | ESTIMATE (rate), STATED (interval) | low (rate), high (interval) | a measured per-type repair cost; whether the rebody was charged to revenue |
| Brake van | none measured | none measured | ESTIMATE | very low | as for open mineral |

## Verdict

### 1. One trailer line across all bodies: defensible for the general-freight bodies only

The measured UK trailer maintenance lines cover **one** body class: the curtain-sided semi-trailer
(FTA 2016/2019, RHA 2024, MT 2016). No measured body-type-differentiated trailer maintenance line
was found for any other body in any era. For flatbed/platform, curtain-sided and box/van bodies one
line is defensible on three grounds, none of which is a measurement of equality:

1. The spread between sources on the one measured body class is up to **2.10x** (FTA 5.72 p/mile
   against MT 2.73 p/mile), larger than any body effect these sources could resolve.
   `[DERIVED: 5.72 / 2.73 = 2.095]`
2. Expressed as a share of the trailer's own purchase price per year at the stated duty, the three
   sources give 17.8% (FTA 2016: 4,002 / 22,488), 11.8% (MT tandem: 2.73p × 80,000 / 18,500),
   12.2% (MT tri-axle: 3.06p × 80,000 / 20,030) and 10.6% (RHA 2024: 5.22p × 75,000 / 36,946).
   `[DERIVED]` The FTA line is the richest of the three on both denominators; if a later pass
   rescales the trailer head toward the MT/RHA level, the envelope treatment of
   [research-pricing-report-48](research-pricing-report-48.md) already deducts the refurbishment
   provision from the head.
3. The work a refurbishment overhauls — axles, brakes, suspension, chassis, repaint (TIP 2025
   workscope) — is common to these bodies.

Direction of the residual doubt: flatbed/platform below the curtainsider line (no curtains,
rollers or eyelets to maintain) and box/van between the two; magnitude UNAVAILABLE. The only
quantified within-type effect is the axle configuration: tri-axle trailers cost 12% more than
tandem trailers in the same MT 2016 tables. `[DERIVED: 3.06 / 2.73 = 1.12]`

### 2. For refrigerated, tanker, car-carrier and livestock bodies the line is not representative, and the direction is up

The RHA 2024 tables place "maintenance and cleaning of tanker/refrigerated/garage equipment" in
operational overheads, **outside** the trailer repairs-and-maintenance line, and the FTA line
states no workscope (report 48 §1.8). A line whose stated scope excludes the body-specific plant
cannot measure the upkeep of a body defined by that plant. The measured additions are:

- Refrigerated and insulated bodies: the ATP regime — an initial certificate lasting 6 years and a
  retest every 3 years, at a published fee of GBP 90 inspection plus GBP 60 certificate a unit
  (DVSA). The amortised examination cost is `(90 + 60) / 3 = GBP 50 a unit a year` ex-VAT,
  `[DERIVED]` and is small; the **refrigeration unit's** engine-and-compressor maintenance remains
  unmeasured and is the larger expected addition.
- Tanker bodies: a written scheme of examination regime under PSSR 2000 for pressure systems,
  with the interval set per scheme; no price found. ADR/CDG road-tank-vehicle test intervals were
  not obtained in this pass.
- Car carriers and livestock bodies: no measurement at all.

So the pakset's one trailer line **understates** these bodies by an unmeasured amount. The
5%-of-capital fallback is a generator rule with no source (report 48 §1.13) and is no better for
these bodies than the FTA line; it should not be read as a body-type correction.

### 3. Wagon maintenance needs no body-type term in the annual head on current evidence; it may need one in the overhaul interval

No measured body-type effect on the per-wagon-year repair rate exists in any era. The measured
anchors are fleet mixes: Hill 1895 (19 companies, mixed stock), the 1929/1934-39 contracts (PO open
wagons), and Beeching's 1961 fleet average of 848,591 wagons (595,264 mineral, 309,502 open
merchandise, 143,628 covered in 1955). The type-neutral ladder plus `(payload/10)^0.4` therefore
stands as an ESTIMATE; adding an unmeasured body factor would violate the standard.

The qualitative evidence does show body-type effects, but in the **heavy-repair cadence** and the
**condemnation threshold**, not in the annual rate: BR repair monetary limits were "set by wagon
type" (ex-BR testimony); mineral wagons took a descale-and-repaint cycle of 5 then 7 years; HAA
hoppers took general repairs every 7 years with new bodies; open-PO repair contracts ran 5- and
7-year terms. Where a body-type term is wanted, apply it to `max_distance_between_overhauls`, not
to the head. The milk/tank wagon overhaul interval asked for in the question was **not found**:
the Indian Railways manual that would give an analogue is paywalled past its third page, and no
British dairy or tank-wagon interval was readable (route: dairy company accounts; TNA; the
Indian manual's periodicity table via a library copy).

### 4. Trailer works refurbishment: the 0.33-of-capital event at 11 years is supported

- TIP 2025: "around one-third of the cost of buying a new one", "a further 10 years". Ratio 0.33.
- Cooks 1988: GBP 4,000 against GBP 12,000 new = **0.333**. `[DERIVED]`
- Interval: TIP gives 10 years; the FTA table's trailer life is 12 years. The current 11 years
  (440,000 km at the workbook's 40,000 km/yr reference duty) sits between them.
- Provision arithmetic: `0.33 / 11 = 3.0% of capital a year` (2.8% at 12 years, 3.3% at 10).
  `[DERIVED]`

The 1988 evidence also records heavier events: "close to GBP 10,000" for a major conversion on a
10-year-old trailer (0.83 of the 1988 new price) and "up to GBP 29,000" for a major conversion.
`[DERIVED: 10,000 / 12,000 = 0.83]` Those are rebody events near the end of life and belong to
replacement (`upgrade_price` / the player's repurchase), not to `max_overhaul_cost`; if a later
pass models ageing trailers, the first event at 0.33 rising toward 0.6-0.8 for trailers past ten
years would represent the two Cooks tiers.

### 5. Wagon overhaul: 1.2A every six years sits inside the measured band, at its lower edge

The band that fits every measured source is an event of **7-15% of new price at 6-10 years**, inside
the measured annual total
([wagon-overhaul-source-analysis](wagon-overhaul-source-analysis.md) §4). The current model gives:

- 1900, 10-tonne wagon: `A = 4.2`; event `= 1.2 × 4.2 = GBP 5.04`; capital `GBP 70.7`;
  `5.04 / 70.7 = 7.13%`. `[DERIVED]`
- 2020, 100-tonne hopper: `A = 23.8 × (100/10)^0.4 = 23.8 × 2.5119 = GBP 59.78`; event
  `= 1.2 × 59.78 = GBP 71.7`; capital `GBP 707`; `71.7 / 707 = 10.15%`. `[DERIVED]`

Both fall inside 7-15%. The split `s = 0.20` of A per year and `n = 6` years is a composition: only
the product `s × n` is constrained by the sources, so both stay ESTIMATE. A body-type interval
variant is supported by the cadence evidence and moves the event proportionally if the annual
provision is held constant (`event = s × n × A`): 7 years for hoppers and minerals gives an event
of `0.20 × 7 × 4.2 = GBP 5.88` (8.3% of capital) at 1900. `[DERIVED]` The interval km encodes a
modern-duty assumption (240,000 km is 6 years at 40,000 km/yr; the measured 1961 wagon duty was
5,638 km a wagon-year), and the basis text must state the reference duty
([wagon-overhaul-source-analysis](wagon-overhaul-source-analysis.md) §3(vii)).

### 6. What would move each value, and in which direction

| Value | Evidence that would move it | Direction |
|---|---|---|
| One trailer line for general-freight bodies | a second published survey at the FTA duty; a fleet account with the workscope | could close the 2.10x spread either way |
| Refrigerated, tanker, car-carrier, livestock additions | refrigeration-unit service contracts (Thermo King/Carrier UK); a tanker operator account; a car-transport operator account | up, magnitude unknown |
| Trailer event 0.33 of capital at 11 years | a refurbishment invoice with itemised workscope; a third trade statement | 0.25-0.40 band could move either way; a heavy-rebody tier would raise late-life events |
| Wagon event 1.2A at 6 years | a wagon overhaul invoice, or the 1947 HMRS *Regulations for Repairing & Rebuilding of Wagons* | the event could rise toward 15% of new (or 10 years); the head falls correspondingly under the envelope |
| Wagon body-type term | AN 112/25 *Unit cost of repair: wagons* at Kew (1965-81, possibly by type); HMRS ME0354 | a measured type spread would replace the ±50% company allowance; absent that, no term |

## Open questions

1. What does the FTA trailer maintenance line contain? The Guide is subscription-only; a member's
   copy of the 2016 or 2019 introduction would settle whether refurbishment and body-specific
   equipment sit inside it.
2. What does a transport-refrigeration unit cost to maintain in the UK per year? No source was
   found; US figures of USD 3,000-6,000 a year are analogues only and are not applied.
3. What is the tanker body's maintenance level, and what are the ADR/CDG road-tank-vehicle test
   intervals and prices?
4. What does a car carrier's hydraulic-deck maintenance cost? The RHA tables name "car transport"
   only as an operation whose costs vary.
5. Is there any livestock-trailer washdown or inspection regime with a price?
6. What is the milk/tank wagon overhaul or hydraulic-test interval in British practice? Routes:
   dairy company records (Express Dairies, Unigate, Milk Marketing Board); the Indian Railways
   wagon manual's periodicity table via a library copy; RID/CDG tank-test regulations.
7. Does TNA AN 112/25 *Unit cost of repair: wagons* (1965-81) break its unit costs by wagon type?
   This single document would settle question 2 of the brief. Same for HMRS ME0354 (1972-81).
8. The 20 trailer rows on the 5%-of-capital rule have no source at all (report 48 §8.7).

## Escalation record

The result is materially unsatisfactory for four of the seven trailer body types (refrigerated,
tanker, car carrier, livestock) and for the milk/tank wagon interval: key classes have no data.
The `general` subagent was called on 2026-11-30 with a second-route brief (use a non-Exa search
surface; seek measured UK maintenance figures for refrigerated, tanker, car-carrier and livestock
trailer bodies and for body-specific equipment, and any wagon repair cost or overhaul interval
split by body type, with the archive routes listed) and the call was refused with "Subagent depth
limit reached (1)". The brief is preserved in this section; the parent session should launch
`general` with it if these magnitudes are wanted before the costing pass.

## Target-row-style summary (for a later pass)

Schema: the target-row columns of [evidence-standards](../evidence-standards.md). These rows are
**proposed context**, not applied values; `UNAVAILABLE` rows are refused in a target file and are
carried in the register only.

| class | class_scope | field | value | grade | basis | conversion | method | confidence | anchor | anchor_years | comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| trailer-general-freight (flatbed, curtain-sided, box/van) | the 65 trailer rows of the Road vehicles sheet, excluding special bodies | `initial_overhaul_cost`, `max_overhaul_cost` | 0.33 × capital target | STATED | TIP 2025 one-third of new; Cooks 1988 GBP 4,000 / GBP 12,000 = 0.333 | direct ratio to the row's capital target | measured | low | mid-life | refurbishment at years 10-12 of life | event 0.33 of capital, band 0.25-0.40; heavy rebody tiers (0.83 of 1988 new) modelled as replacement, not overhaul |
| trailer-general-freight | as above | `max_distance_between_overhauls` | 440,000 km | STATED | 11 years at the 40,000 km/yr reference duty; TIP "a further 10 years", FTA life 12 years | interval_years × reference duty | derived | low | mid-life | 10-12 years | state the reference duty in the basis text |
| trailer-general-freight | as above | `overhaul_month_tenths` | 3.3 | STATED | 10 days from the TIP workscope (report 48 §5) | days to tenths of a game month | derived | low | mid-life | — | unchanged from report 48 |
| trailer-refrigerated / tanker / car-carrier / livestock | the special-body trailer rows | `fixed_cost`, `runningcost` | UNAVAILABLE | UNAVAILABLE | the FTA line's scope excludes body-specific plant (RHA overheads note); no measured body-type line exists | — | — | — | — | — | direction: above the general-freight line; magnitude needs an operator account or service contract |
| rail-wagon (all body types) | the 84 wagon rows | `initial_overhaul_cost`, `max_overhaul_cost` | 1.2A at 6 years (event 5.04 at 1900; 71.7 at 2020 for a 100-t hopper) | ESTIMATE | only the product s×n is constrained; event is 7.13% (1900) and 10.15% (2020) of capital, inside the measured 7-15%-of-new at 6-10-years band | event = s × n × A | derived from an estimated split | low | fleet average | contracts and policies 1929-1980 | head 0.8A unchanged; the composition stays an ESTIMATE |
| rail-wagon-hopper / mineral | HAA hoppers; 16-ton minerals | `max_distance_between_overhauls` | 280,000 km (7 years) for hoppers; 200,000-280,000 km (5-7 years) for minerals | STATED | HAA GR seven-yearly (RAIB 02/2008); mineral descale/repaint 5 then 7 years | interval_years × reference duty | derived | low | fleet average | pre-1992 | a body-type term belongs here, not in the head |
| rail-wagon-tank / milk | tank and milk wagons | `max_distance_between_overhauls` | UNAVAILABLE | UNAVAILABLE | no British interval found; the Indian manual is paywalled | — | — | — | — | — | route: dairy accounts; AN 112/25; the manual's periodicity table |
