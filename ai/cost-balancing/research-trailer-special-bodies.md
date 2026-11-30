---
status: draft
verified: New ex-15 @ e5f6a6f84 + trailer-floor pass (working tree), 2026-11-30
---
# Maintenance of special trailer bodies: refrigerated, tanker, car carrier and livestock

**Covers**: measured annual maintenance for the trailer body types the general-freight
trailer line does not cover, separating each body's statutory examination fees from the
upkeep of its plant; the test of whether flatbed/platform, curtain-sided and box/van bodies
need different lines; and the works refurbishment event for special bodies. It answers the
gap recorded in [research-trailer-wagon-body-maintenance](research-trailer-wagon-body-maintenance.md)
§2: the measured FTA trailer line is a curtain-sided semi-trailer figure and its stated scope
excludes the plant that defines a special body. Parent: [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md).
Binding rule: [evidence-standards](../evidence-standards.md). Claim tags: [claim-tags](../claim-tags.md).
Register for this pass: [research-trailer-special-bodies-rows](research-trailer-special-bodies-rows.csv).

## Field quantity definitions

Quoted from the field register in [evidence-standards](../evidence-standards.md), the canonical
definition:

| Field | Quantity as defined in the register |
|---|---|
| `fixed_cost` | "Monthly standing cost of the object itself." Raw cost per game month. |
| `runningcost` | "Per-kilometre cost of the object itself at the start of the overhaul cycle." Raw cost per km. |
| `cost` | "Purchase or construction price of the object itself, excluding crew, fuel and station staff." Raw cost. |
| `max_distance_between_overhauls` | "Distance between heavy works events, converted from the historical interval at the class duty." Game km. |
| `overhaul_month_tenths` | "Out-of-service time for one heavy works event." Tenths of a game month. |

`initial_overhaul_cost` and `max_overhaul_cost` are the money of one heavy works event at the
first event and at the top of the engine's sigmoid over `overhauls_before_max_cost` events
([maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md), "What the engine
charges").

Terms with a special meaning in this report:

- **Class**: "a group of like vehicles within a waytype and traction type that share the
  maintenance regime, duty, era and technology that determine the field quantity"
  ([evidence-standards](../evidence-standards.md), "What a class is").
- **Body type**: the body fitted to a trailer chassis. **General-freight bodies** are
  flatbed/platform, curtain-sided and box/van; **special bodies** are refrigerated/insulated,
  tanker, car carrier and livestock, each defined by plant or a regime the general-freight
  bodies do not carry.
- **Transport refrigeration unit (TRU)**: the diesel engine and compressor set mounted on a
  refrigerated trailer that cools the load space. It is a separate machine from the trailer.
- **ATP**: the ATP agreement, "a UN international agreement" of the 50 listed countries that
  sets the standards and certification for vehicles carrying perishable food, administered in
  the UK by the Driver and Vehicle Standards Agency (DVSA) (GOV.UK, source table); the initials
  are expanded in the trade press of 1982 as Agrément Transports Périssables (*Commercial
  Motor*, 4 Sep 1982, source table).
- **ADR**: the European Agreement concerning the International Carriage of Dangerous Goods by
  Road. **CDG** is the Carriage of Dangerous Goods and Use of Transportable Pressure Equipment
  Regulations 2009, the UK regulation implementing ADR and related agreements. **ADR Chapter
  6.8** is the ADR chapter that governs the testing and inspection of tanks.
- **PSSR**: the Pressure Systems Safety Regulations 2000. **Written scheme of examination
  (WSE)**: the document PSSR requires before a qualifying pressure system is used, which fixes
  what is examined and at what interval. The interval is set per scheme by a competent person;
  PSSR sets no default.
- **Safe Loading Pass scheme**: an industry scheme (for terminals handling flammable liquids)
  that requires tank vapour-tightness testing on a shorter cycle than CDG alone.
- **A (annual maintenance total)**: the measured per-vehicle-year maintenance figure of a class
  ([maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md), "Terms").
- **Refurbishment event**: the works event in which a trailer is stripped, repaired and refinished
  for further service, measured by [research-trailer-wagon-body-maintenance](research-trailer-wagon-body-maintenance.md)
  §4 at around one third of the new price at 10-12 years for general-freight trailers.

## Method and access failures

- **Exa web search was unavailable**: `websearch` returned HTTP 402 ("You have exceeded your
  credits limit") on 2026-11-30 at 18:34Z. The search surface used instead was the DuckDuckGo
  HTML endpoint (`https://html.duckduckgo.com/html/?q=...`) fetched with `webfetch`; PDFs and the
  fliphtml5 book were read through the `r.jina.ai` text proxy. Every figure below was read on a
  fetched page or is carried from the named knowledge-base row.
- **commercialmotor.com article pages return 403 / CAPTCHA and the archive search page is behind
  an AWS WAF JavaScript challenge** (2026-11-30). Archive article pages remain fetchable by exact
  URL, and DuckDuckGo `site:` queries were used to find them. The article "The time to cut
  refrigeration costs to a minimum, is here at the planning stage" (Commercial Motor, 16 June
  1984, p. 35) is listed in the archive but its extracted text on the page belongs to a different
  article (a parcels-carrier test), and the page images are not machine-readable: its cost content
  was **not** obtained. This is an access failure, recorded rather than worked around by guessing.
- **No UK price list exists on any of the searched surfaces** for TRU service contracts or road
  tanker tank inspections; the suppliers (Thermo King UK, Carrier Transicold UK, Marshall Fleet
  Solutions, BES Group/UKRTI, TankTec, Adler & Allan, WG Tanker) sell these services by quotation.
  Each such row in the register is `UNAVAILABLE` with the route that remains.
- **Nested subagents are refused** in this environment ("Subagent depth limit reached (1)", as
  recorded by [research-trailer-wagon-body-maintenance](research-trailer-wagon-body-maintenance.md)
  "Escalation record"). The brief for the `general` subagent is preserved in `## Escalation record`
  below; the parent session should launch it if these magnitudes are wanted before a costing pass.
- **Register**: `research-trailer-special-bodies-rows.csv` uses the 20-column schema of
  [wear-rows-availability](wear-rows-availability.csv), with the cost-rate quantity extensions
  already used by [research-rows-trailer-wagon-body-maintenance](research-rows-trailer-wagon-body-maintenance.csv)
  (`maintenance_cost_per_year`, `examination_fee`, `examination_interval_years`,
  `examination_interval_weeks`, `capital_cost`, `overhaul_share_of_capital`,
  `maintenance_scope_note`); each extension is noted in its row.

## Source table

"Carried" means the row was read and recorded by the named knowledge-base document; the
underlying claim tag is `[LITERATURE:<url>]`. All other rows were read first-hand on
2026-11-30.

| Year | Body / subject | Figure as stated | Includes / excludes | Denominator | Source | Claim tag / grade |
|---|---|---|---|---|---|---|
| 2013-2026 (page updated 29 Jan 2026) | refrigerated/insulated units, ATP regime | initial certificate 6 years; "retested every 3 years to keep it approved"; inspection GBP 90 ex-VAT a unit and certificate GBP 60 at Cambridge Refrigeration Technology (on-site: up to 3 units GBP 350; each extra GBP 80; weekend GBP 100; tester travel 50p/mile) | statutory examination and certification of the unit only; excludes all repair work; applies to listed perishable foods to or from the 50 ATP countries (domestic carriage has other rules) | per unit per test | DVSA, *Get a vehicle approved to transport perishable food in or out of the UK by road*, GOV.UK: https://www.gov.uk/guidance/atp-rules-on-carrying-perishable-foodstuffs-in-road-vehicles | `[LITERATURE:<url>]` MEASURED (fee), STATED (interval) |
| 2026 (read 2026-11-30) | tanker vehicle, ADR certification | "Initial inspection GBP 116; re-inspection within 14 days GBP 63; replacement certificate GBP 14" | "in addition to the standard annual test fee"; each trailer needs its own application and fee | per unit per test | DVSA, *Specialist tests for lorries: ADR test for carrying dangerous goods*, GOV.UK: https://www.gov.uk/specialist-tests-for-lorries/the-adr-test | `[LITERATURE:<url>]` MEASURED |
| 2010-2026 (page updated 18 Aug 2023) | tanker tanks, CDG/ADR frame | "tanks and pressure receptacles are tested, inspected and certified before they are first used and periodically thereafter"; only bodies appointed by the competent authority may do it | regime only; no prices (the published fees of the Vehicle Certification Agency (VCA) Dangerous Goods Office are appointment fees for inspection bodies: GBP 1,000 initial, GBP 600 a year) | per tank | VCA Dangerous Goods Office, *Tanks and Pressure Receptacles*: https://www.vehicle-certification-agency.gov.uk/dangerous-goods/tanks-pressure-receptacles/ | `[LITERATURE:<url>]` STATED |
| 2026 (page updated 9 Dec 2025) | pressure systems on tankers, PSSR | "Before using any qualifying pressure equipment ... a written scheme of examination (WSE) must be in place, and an examination undertaken"; the competent person sets and repeats examinations | examination regime only; hydraulic oils are out of scope | per system per examination | HSE, *Pressure Systems Safety Regulations 2000 (PSSR)*: https://www.hse.gov.uk/pressure-systems/pssr.htm | `[LITERATURE:<url>]` STATED |
| current (FAQ read 2026-11-30) | tanker tank inspections, ADR 6.8 | periodic inspection "every six years" (shell, service equipment, protective lining); intermediate "every three years" (leaks, cracks, shell, service equipment, vapour tightness); vapour tightness test every 3 years (CDG) and every 2 years (Safe Loading Pass); exceptional inspection after repairs or alterations; EN 12972:2018 | inspection regime only; prices quote-only | per tank per inspection | BES Group / UK Road Tanker Inspection Ltd, *Periodic, Intermediate & Vapour Tightness Testing*: https://besgroup.com/services/road-tanker-solutions/periodic-intermediate-vapour-tightness-testing/ (the FAQ's "UKAS Type C" means an inspection body accredited by the United Kingdom Accreditation Service in its inspection-body class) | `[LITERATURE:<url>]` STATED (vendor FAQ) |
| 2026 (read 2026-11-30) | tanker inspection prices | none published (also checked TankTec: https://tanktec.co.uk/tanktesting/) | — | — | as above | UNAVAILABLE |
| 2018 (costs as at 1 Oct 2016) | 6-axle articulated tipper semi-trailer, WSP estimate | "Maintenance Trailer 5,000" GBP/yr (10.00 p/mile at 50,000 miles/yr); trailer capital GBP 35,000 | WSP's own estimate columns; "Specific operating costs ... are not available from the FTA"; method not stated | per trailer-year | WSP for Transport for London, *Investigating the Construction Industry's Use of HGV Types*, Figure 7: https://clocs.org.uk/wp-content/uploads/2023/08/ICIU-HGVs-Final-Report.pdf | `[LITERATURE:<url>]` ESTIMATE |
| 2018 (as above) | moving-floor semi-trailer, WSP estimate | "Maintenance Trailer 6,000" GBP/yr (12.00 p/mile at 50,000 miles/yr); trailer capital GBP 70,000 | as above | per trailer-year | same, Figure 7 | ESTIMATE |
| 2016 | curtain-sided semi-trailer, FTA line (denominator for the body test) | "Maintenance trailer GBP 4,002 a year (5.72 p/mile)"; capital GBP 22,488 | tyres, depreciation, VED and insurance separate; no workscope stated | 70,000 miles a year | carried from [research-rows-trailer-wagon-body-maintenance](research-rows-trailer-wagon-body-maintenance.csv) (FTA *Managers' Guide* Oct 2016, reproduced in the WSP report above, Fig 7) | STATED |
| 1982 | refrigerated/insulated body repairs, Alcan Bonallack | modular section replacement "about three or four hours ... about half the time for a conventional aluminium-clad body"; 1.2 m spare section GBP 85; insulation repair needed to restore the vapour seal; a bodged patch risks "a costly repair and the loss of a vehicle for a couple of days" | repair scope and durations; no annual cost | per repair | *Commercial Motor*, 4 Sep 1982, p. 18: https://archive.commercialmotor.com/article/4th-september-1982/18/reefer-body-repairs-with-akan-bonahack | `[LITERATURE:<url>]` STATED |
| 2021 | refrigerated trailer service scope, Huntapac Produce | trailers supplied on contract hire through TIP Trailer Services "with Marshall Fleet Solutions handling the Advancer refrigeration system service and maintenance support during the trailer's working life"; trial running profile "1,500 hours per annum" per unit | scope statement: refrigeration service is contracted separately from the trailer; no prices | per unit-year duty | *Motor Transport*, 7 Jun 2021: https://motortransport.co.uk/huntapac-slashes-fuel-costs-with-new-gandampa-refrigerated-trailers/9223.article | `[LITERATURE:<url>]` STATED |
| 2024 (survey to 30 Sep 2023) | scope note, RHA Cost Tables | operational overheads carry "maintenance and cleaning of tanker/refrigerated/garage equipment", outside the trailer repairs-and-maintenance line | scope only | — | carried from [research-rows-trailer-wagon-body-maintenance](research-rows-trailer-wagon-body-maintenance.csv) (RHA *Cost Tables 2024*, p. 12) | STATED |
| 1959 | livestock bodies and regimes, Banbury Market hauliers | "an 18-ft aluminium body complete with ramp costs GBP 1,175, compared with GBP 640 for the wooden equivalent"; aluminium bodies give "an average increase of 25 per cent ... in tyre mileage" and save about 1 ton 10 cwt; body repairs "usually being carried out on the premises"; "thorough body washing at the main depot" with a high-pressure machine; Ministry inspectors examined one operator's 20 livestock vehicles "on a scheduled basis of three vehicles a week" | body capital, tyre effect and maintenance regime; no annual body cost separated | per body (capital); per fleet (regime) | *Commercial Motor*, 11 Sep 1959, pp. 70-73: https://archive.commercialmotor.com/article/11th-september-1959/70/banbury-hub-of-lon | `[LITERATURE:<url>]` STATED / MEASURED (prices as quoted) |

## Class tables

Confidence follows [evidence-standards](../evidence-standards.md): `high` for measured, `medium`
for derived, `low` for interpolated, `very low` for inherited or extrapolated.

### Refrigerated / insulated trailer bodies

| Component | Measured / stated value | Grade | Confidence | What would move it, and in which direction |
|---|---|---|---|---|
| ATP examination and certification | GBP 50 a unit a year ex-VAT, single-unit route: `(90 + 60) / 3 = 50`. `[DERIVED]` On-site route for 3 units: `(350 + 3 x 60) / 3 / 3 = GBP 58.89`. `[DERIVED]` Incl. VAT GBP 60-70 | DERIVED from MEASURED fees | medium | a second ATP station's price list; either way the amount is small |
| TRU engine and compressor upkeep | **UNAVAILABLE** (UK). US figures of USD 3,000-6,000 a year are analogues and are not applied | UNAVAILABLE | — | a Thermo King / Carrier / Marshall Fleet Solutions service-contract quotation; a temperature-controlled operator account. Direction: **up** |
| Refrigerated body repair event | panel/insulation replacement; modular section 3-4 hours, about half a conventional body (1982); spare section GBP 85 (1982) | STATED | low | a repair invoice. Direction: reefer body repair above dry-freight patching |
| Total class add-on above the general-freight line | **UNAVAILABLE** in total; the measured floor is the GBP 50-59 a year examination fee; the dominant term (TRU upkeep) is unmeasured | UNAVAILABLE | very low | as above. Direction: **up** |

### Tanker trailer bodies

| Component | Measured / stated value | Grade | Confidence | What would move it |
|---|---|---|---|---|
| ADR vehicle certification (trailer unit) | GBP 116 a unit a test (re-inspection within 14 days GBP 63); an artic pays twice (tractor and trailer) | MEASURED | high (fee) | the certificate validity period (not stated on the page) would fix the annual rate |
| Tank inspections, ADR Chapter 6.8 | periodic every 6 years; intermediate every 3 years; vapour tightness every 3 years (CDG) or 2 years (Safe Loading Pass); exceptional after repairs | STATED | medium | ADR Chapter 6.8 / DfT guidance DGO-20 would replace the vendor FAQ |
| PSSR written scheme examinations | interval set per scheme by the competent person; no default; hydraulic oils out of scope | STATED | high | the schemes themselves (operator documents) |
| Tank inspection prices; pump, barrel and valve upkeep | **UNAVAILABLE** (quote-only industry) | UNAVAILABLE | — | a UKAS Type C inspection-body quotation; a bulk-liquid operator account. Direction: **up** |

### Car carrier trailers

| Component | Measured / stated value | Grade | Confidence | What would move it |
|---|---|---|---|---|
| Hydraulic decks, winches, body upkeep | **UNAVAILABLE**; nothing measured found on any surface | UNAVAILABLE | — | *Automotive Logistics* / *Motor Transport* car-transport costings; a car-transport operator account. Direction: **up** (hydraulic deck systems) |

### Livestock trailers

| Component | Measured / stated value | Grade | Confidence | What would move it |
|---|---|---|---|---|
| Body upkeep (pens, partitions, washing, ventilation) | **UNAVAILABLE** as an annual figure. Regime measured qualitatively (1959): in-house body repairs; depot high-pressure washing; partitioned multi-deck bodies | UNAVAILABLE (cost), STATED (regime) | very low | a livestock haulier account separating body upkeep. Direction: up (cleaning) |
| Body capital (for scaling) | GBP 1,175 aluminium vs GBP 640 wooden, 18-ft body with ramp, 1959 | STATED (as quoted) | low | a bodybuilder price list |
| Examination regime | Ministry examination of one operator's fleet at 3 vehicles a week over 20 vehicles = every 6.7 weeks a vehicle `[DERIVED: 20 / 3 = 6.67]` | DERIVED from STATED | low | the operator's or Ministry's records; whether these were welfare or roadworthiness checks is not stated |

## Verdict

### 1. Question 1 (refrigerated): the examination fee is measured; the plant is not

The ATP examination costs GBP 50 a unit a year ex-VAT on the single-unit route and GBP 58.89
on the on-site route `[DERIVED]` and is a genuine measured add-on over and above the
general-freight trailer line. It is small. The TRU's engine-and-compressor upkeep — the term
expected to dominate — is `UNAVAILABLE` in the UK: no service-contract price is published, and
the trade evidence shows the cost is contracted separately from the trailer (Huntapac 2021) and
booked to overheads rather than the trailer maintenance line (RHA 2024). **Recommended add-on:
the measured floor is GBP 50-59 a unit a year (examinations); the total add-on is `UNAVAILABLE`
with direction up. Do not apply the 5%-of-capital generator rule** (it has no source, as
[research-pricing-report-48](research-pricing-report-48.md) §1.13 records).
Confidence: very low on the total; medium on the examination component.

### 2. Question 2 (tanker): the regime is now fully measured; only the vehicle-side fee has a price

The tanker body carries a layered statutory regime: ADR vehicle certification at GBP 116 a unit
a test (`MEASURED`), ADR Chapter 6.8 tank inspections at 3-year (intermediate) and 6-year
(periodic) intervals with a 3-year (CDG) or 2-year (Safe Loading Pass) vapour-tightness test
(`STATED`), exceptional inspections after repairs, and a PSSR written scheme of examination whose
interval is set per system (`STATED`; hydraulic oils out of scope, so the discharge hydraulics are
outside PSSR). **The examination prices beyond the DVSA fee are `UNAVAILABLE`** (inspection bodies
quote only), and pump, barrel and valve upkeep is unmeasured. Recommended add-on: `UNAVAILABLE`
as a total; direction up; the measured fee components should be included when a total is built.
Confidence: high on the regime, `UNAVAILABLE` on the money.

### 3. Question 3 (car carrier, livestock): still no measurement

No annual maintenance figure was found for either class on any searched surface. The livestock
class now has a measured regime (in-house repairs, depot washing, frequent Ministry examinations)
and body capital prices, which fixes the *shape* of the upkeep but not its level. Both classes
stay `UNAVAILABLE`, direction up. These remain the weakest classes in the area.

### 4. Question 4 (general-freight body test): no resolvable body effect; one line stands

No source measured maintenance separately for flatbed/platform, curtain-sided and box/van bodies.
The only quantified multi-body comparison found is the WSP estimates in that report's Figure 7
(source table): an articulated tipper trailer at 10.00 p/mile and a moving-floor trailer at 12.00 p/mile against
the FTA curtain-sided line at 5.72 p/mile — ratios of **1.75x** and **2.10x** `[DERIVED: 10.00 /
5.72; 12.00 / 5.72]`. Those are `ESTIMATE` figures whose method the report does not state, they
cover heavy tipping bodies rather than general-freight bodies, and the larger ratio equals the
**2.10x** source spread already measured on the curtain-sided class itself (`[DERIVED: 5.72 /
2.73]`), so it is not resolvable as a body effect. Per year the same estimates are only 1.25x and
1.50x the FTA line, and as a share of capital they are *below* it (14.3% and 8.6% against 17.8%),
which shows how strongly the answer depends on the denominator. **Verdict unchanged: one line for
flatbed/platform, curtain-sided and box/van bodies**, with the residual direction (flatbed below,
box/van between) unquantified and below the resolvable threshold.

### 5. Question 5 (works refurbishment): general-trailer evidence only

The measured event remains the general-trailer refurbishment at **0.33 of the new price at 10-12
years** (TIP 2025; Cooks 1988 `4,000 / 12,000 = 0.333`; carried in
[research-trailer-wagon-body-maintenance](research-trailer-wagon-body-maintenance.md) §4).
**No special-body refurbishment price exists in the evidence found.** Two structural reasons make
the general ratio a floor rather than a transferable value: a refrigerated body event adds
insulation, doors and possibly the TRU, and a tanker event that repairs or alters the tank
triggers a statutory exceptional inspection (BES/UKRTI). Recommended event: keep 0.33 at 10-12
years for general-freight bodies; special bodies `UNAVAILABLE` with direction at or above 0.33;
the Cooks 1988 heavy tier (0.83 of new) remains a replacement event. Confidence: low.

### 6. What would move each value, and in which direction

| Value | Evidence that would move it | Direction |
|---|---|---|
| Refrigerated add-on (examinations GBP 50-59/yr; total unknown) | Thermo King / Carrier / Marshall service-contract quotation; a temperature-controlled operator account | total up, magnitude unknown |
| Tanker add-on (regime measured; money partly unknown) | a UKAS Type C inspection-body quotation; a bulk-liquid operator account; the ADR certificate validity period | up |
| Car carrier and livestock totals | operator accounts; bodybuilder service schedules | up |
| General-freight body effect | a published table covering a second body type at the same duty | could close either way; currently below the 2.10x resolvable threshold |
| Special-body refurbishment share | a refurbishment invoice with itemised workscope | at or above 0.33 of capital |

## Application

The asset-family pass applies the general-freight line as a floor to each special-body trailer
family. For one trailer stem — the family name with its trailing body-number suffix removed, for
example `eagletrailer` for `eagletrailer-3`, as defined in
[asset-families](../vehicle-cost/asset-families.md) — the special body's annual maintenance figure
**A** is the higher of its existing figure and the general-freight line for the stem, and its
overhaul event is the higher of its existing event and the general sibling event, which is 0.33 of
the general sibling's capital at 11 years. The general-freight line is built from general-body rows
only, so a special-body row's generic 5-per-cent fallback does not set it. The pass writes every
member of each special family at the floor; a value above the floor is the legacy placeholder, not a
measured body cost.

The corrected files are `bus/scammell-crusader.dat`, `bus/lorry-trailers-early.dat`,
`bus/large-artics.dat`, `bus/lorry-trailers-5t.dat`, `bus/scammell-1955-artic.dat`,
`bus/standard-artics.dat`, `bus/scammell-mechanical-horse.dat` and `bus/eagle-trailers.dat`. The
Eagle stem's general line is the legacy 5-per-cent-of-capital allowance, and its eleven-year trigger
is set from its 10,000 km a year duty. The trailer-floor check in `validate_vehicle_families.py`
asserts the rule for every road trailer stem. The body-specific add-on remains `UNAVAILABLE` with
direction up: the ATP examination (GBP 50-59 a unit a year) and the ADR vehicle certification
(GBP 116 a unit a test) are measured components, while the refrigeration-unit upkeep, the tanker
inspection prices and plant, the hydraulic decks and the livestock pens have no measured annual
figure.

## Escalation record

The result is materially unsatisfactory for four of the seven special body types: the
refrigerated class's dominant cost term (TRU upkeep), the tanker inspection prices and plant
upkeep, and all of the car-carrier and livestock maintenance levels have no measurement. The
`general` subagent call is refused in this environment (nested subagent depth limit; the refusal
is recorded in [research-trailer-wagon-body-maintenance](research-trailer-wagon-body-maintenance.md)
"Escalation record", 2026-11-30) and is not retried. **Brief for the parent session to pass to
`general`**: using a non-Exa search surface (Exa returns HTTP 402), find (a) a UK price for a
transport-refrigeration-unit service contract or an operator's annual TRU maintenance spend
(routes: Thermo King UK, Carrier Transicold UK, Marshall Fleet Solutions quotations in trade
press; Cold Chain Federation *Cold Chain Report*; *Temperature Controlled Storage & Distribution*
magazine cost features); (b) a UK road-tanker inspection fee from a UKAS Type C body (BES/UKRTI,
TankTec, RTN, WG Tanker quotations published in trade press or case studies) and any operator
account of tanker body upkeep; (c) car-transporter maintenance costings (*Automotive Logistics*,
Motor Transport Top 100 fleet data, STVA UK / GEFCO UK / Autologic accounts at Companies House);
(d) livestock haulage operator accounts separating body upkeep; (e) any special-body
refurbishment invoice price. Record each source with title, reference, date and URL; a search
result is not evidence.

## Open questions

1. What does a transport refrigeration unit cost to maintain in the UK per year? (Route as in the
   escalation brief.) The 1,500-hours-a-year duty figure (Huntapac 2021) is available to convert a
   per-hour quote.
2. What do UKAS Type C inspection bodies charge for a periodic or intermediate tank inspection,
   and what is the ADR vehicle certificate's validity period (which turns the GBP 116 fee into an
   annual rate)?
3. What does the FTA trailer maintenance line contain? A member's copy of the 2016 or 2019
   Guide's introduction would settle whether refurbishment and body-specific plant sit inside it.
4. Car carrier: any measured hydraulic-deck maintenance figure.
5. Livestock: any measured body upkeep figure; and whether the 1959 Ministry examinations were
   welfare or roadworthiness checks.
6. Special-body refurbishment prices, to test the transfer of the 0.33 ratio.
7. The CM 1984 refrigeration-cost article (16 June 1984, p. 35) is unreadable in the digital
   archive; a read of the printed issue would close it.

## Target-row-style summary (for a later pass)

Schema: the target-row columns of [evidence-standards](../evidence-standards.md). These rows are
**proposed context**, not applied values; `UNAVAILABLE` rows are refused in a target file and are
carried in the register only.

| class | class_scope | field | value | grade | basis | conversion | method | confidence | anchor | anchor_years | comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| trailer-refrigerated | the refrigerated/insulated trailer rows | `fixed_cost` | + GBP 50-59 a unit a year ex-VAT on the general-freight line (examinations only) | DERIVED | ATP fees GBP 90 + GBP 60 per unit per test amortised over the 3-year retest cycle (DVSA) | fee / 3 years; money-year conversion to be applied in the pass | derived | medium | mid-life | regime in force 2013-2026 | measured floor only; the TRU upkeep term is UNAVAILABLE and direction up; do not use the 5%-of-capital rule |
| trailer-refrigerated | as above | `fixed_cost`, `runningcost` (TRU term) | UNAVAILABLE | UNAVAILABLE | no UK service-contract price; RHA books this plant to overheads; Huntapac shows it is contracted separately | — | — | — | — | — | direction up; route: service-contract quotations; CCF Cold Chain Report |
| trailer-tanker | the tanker trailer rows | `fixed_cost` | UNAVAILABLE in total; measured components: ADR vehicle certification GBP 116 a unit a test (each trailer separately), tank inspections at 3/6-year intervals (fee UNAVAILABLE), PSSR WSE examinations per scheme | MEASURED (fee) / UNAVAILABLE (total) | DVSA fee schedule; BES/UKRTI ADR 6.8 intervals; HSE PSSR | fee / certificate validity (once known) | derived | very low | mid-life | regime in force 2010-2026 | direction up; inspection-body quotations would close the money |
| trailer-car-carrier | the car-carrier rows | `fixed_cost`, `runningcost` | UNAVAILABLE | UNAVAILABLE | no measured figure in any searched surface | — | — | — | — | — | direction up (hydraulic decks, winches); route: operator accounts |
| trailer-livestock | the livestock rows | `fixed_cost`, `runningcost` | UNAVAILABLE | UNAVAILABLE | regime measured (in-house repairs, depot washing, examinations every ~6.7 weeks per vehicle) but no cost separated | — | — | — | — | — | direction up (cleaning); body capital anchors 1959: GBP 640-1,175 a body |
| trailer-general-freight (flatbed, curtain-sided, box/van) | the 65 trailer rows of the Road vehicles sheet | `fixed_cost`, `runningcost` | unchanged: one shared line | ESTIMATE | no measured body difference; WSP special-body estimates sit at 1.75-2.10x the curtainsider line per mile, at or below the 2.10x source spread, and below it as a share of capital | ratios as shown in the verdict | inherited | low | mid-life | 2016-2024 sources | one line stands; flatbed-below direction unquantified; the value is the line carried by research-trailer-wagon-body-maintenance.md, not a new measurement |
| trailer-special-bodies | the special-body trailer rows | `initial_overhaul_cost`, `max_overhaul_cost` | UNAVAILABLE; general-trailer anchor 0.33 of capital at 10-12 years is a floor, not a transfer | UNAVAILABLE | no special-body refurbishment price; reefer events add insulation/doors/TRU; tanker repairs trigger exceptional inspection | — | — | — | — | — | direction at or above 0.33; route: a refurbishment invoice |
