---
status: draft
verified: none
---
# Piston and turboprop airliner maintenance as a share of capital

**Covers**: measured evidence for annual engineering/maintenance expenditure against the capital
or new-build price of British piston and turboprop airliners (1946-1960), the scope of the
maintenance figure, and the overhaul/heavy-check event interval and cost share. This report
answers the gap left open by
[research-aircraft-maintenance-rate](research-aircraft-maintenance-rate.md): the jet classes have
measured maintenance/capital rates (early jet 13-16% of new price) but the piston and turboprop
classes were `UNAVAILABLE`. Deliverable is evidence and a recommendation only: no `.dat`,
workbook or existing knowledge-base file is changed. Parent evidence:
[aircraft-maintenance](../vehicle-cost/aircraft-maintenance.md),
[source-composition](../vehicle-cost/source-composition.md);
schema: [wear-research-brief](wear-research-brief.md);
rules: [evidence-standards](../evidence-standards.md); grades: [claim-tags](../claim-tags.md).
Register: [research-piston-turboprop-maintenance-rows](research-piston-turboprop-maintenance-rows.csv).

## Terms

- **Capacity ton-mile (c.t.m.) / available ton mile (a.t.m.)**: one ton of payload capacity flown
  one mile. The denominator of the airline unit-cost figures below ("pence per c.t.m.", "cents per
  available ton mile"). It is a capacity measure, so a unit cost per c.t.m. is independent of load
  factor.
- **Engineering** (cost line): "All maintenance and overhaul costs, including engineering
  management, supervisory and direct labour staff costs: all aircraft spares and other stores
  consumed by the Engineering Department; all rents, rates, heating and lighting costs of
  engineering facilities; all engineering equipment depreciation and upkeep costs, all
  sub-contracting of engineering work to outside firms, and all other incidental engineering
  overhead costs, such as labour management, office, purchase and store-keeping staffs, telephones
  and cables, technical education, travelling and allowances, printing, stationery and office
  equipment costs" (Crabtree 1955, p. 64). This is the definition the BOAC "Engineering" and
  "Maintenance" lines answer to; it contains line maintenance, base maintenance (heavy checks),
  engine and component overhaul, spares consumed and engineering overheads, and excludes fuel,
  crew, insurance and aircraft depreciation.
- **Aircraft depreciation / obsolescence** (cost line): "All aircraft depreciation costs,
  including depreciation of aircraft spares" (Crabtree 1955, p. 64). British airline accounts of
  the 1950s call this line **obsolescence**; the Flight accounts reviews use both names for the
  aircraft-depreciation charge.
- **Maintenance / obsolescence ratio**: the annual maintenance line divided by the annual aircraft
  depreciation line of the same accounts and the same year. Load-independent (both are per c.t.m.).
- **Capital-recovery rate**: the annual depreciation charge divided by the original cost of the
  aircraft. The Air Corporations used **"seven years plus 25 per cent residual value"**
  (Select Committee 1959), i.e. `0.75 / 7 = 0.1071` of original cost per year. Converting a
  maintenance/depreciation ratio `R` to a share of capital gives `R x 0.1071`.
- **Share of capital**: annual maintenance money divided by the aircraft's capital. The denominator
  here is the **original cost** basis (the `C` of the depreciation formula), matching the pakset
  `cost` field ("Purchase or construction price of the object itself",
  [evidence-standards](../evidence-standards.md#field-register)).
- **Check I / Check IV**: the BEA airframe-check ladder. A **Check I** is "the first hangar check,
  at intervals not exceeding 135 flying hours" (Major 1956). A **Check IV** is the major check,
  "for which the aircraft goes into the specially designed dock" (Major 1956).
- **Dart overhaul life**: flying hours between overhauls of a Rolls-Royce Dart turboprop engine.
- **Anchor**: the life stage an observation represents, per
  [evidence-standards](../evidence-standards.md#interpolation-extrapolation-and-inheritance).

## Field quantities (quoted from [evidence-standards](../evidence-standards.md#field-register))

| Field | Registered quantity |
|---|---|
| `cost` | "Purchase or construction price of the object itself, excluding crew, fuel and station staff." |
| `fixed_cost` | "Monthly standing cost of the object itself." Raw cost per game month. |
| `runningcost` | "Per-kilometre cost of the object itself at the start of the overhaul cycle." Raw cost per km. |
| `max_distance_between_overhauls` | "Distance between heavy works events, converted from the historical interval at the class duty." Game km. |
| `overhaul_month_tenths` | "Out-of-service time for one heavy works event." Tenths of a game month. |

The rate researched here is the **share of capital**: `(12 x fixed_cost + runningcost x mean annual
km + annualised overhaul provision) / cost`, as in
[research-aircraft-maintenance-rate](research-aircraft-maintenance-rate.md).

## Source table

All external pages fetched and read 2026-11-30. Money as stated by the source; ratios computed
here are `DERIVED` with the arithmetic shown below. The Flight magazine pages were read from the
Internet Archive scans of the weekly *Flight* (the archive's `sim_flight-international` series,
which carries the title *Flight* for these years) through the archive's full-text search index;
where OCR damaged a numeral this is stated in the row.

| Year | Type / fleet | Annual maintenance | Capital / price | Ratio | Scope and inclusions | Source | Tag |
|---|---|---|---|---|---|---|---|
| 1955 | Definition paper ("representative airlines") | — | — | — | "Engineering" = all maintenance and overhaul incl. spares consumed and engineering overheads; "Aircraft Depreciation" = all aircraft depreciation incl. spares; fuel and crew are separate lines | Crabtree, "Reduction of Airline Costs", *The Aeronautical Journal* 59(540), Dec 1955, p. 64 | `[LITERATURE:https://archive.org/details/sim_aeronautical-journal_1955-12_59_540]` |
| 1955 | Same | Engineering and labour 5-10% of total costs (staff/labour = ~33⅓% of engineering costs, spares 40-50%); operating costs 54-69% of total costs; Fig. 1 ranges (OCR pairing uncertain): engineering up to 28%, aircraft depreciation 2-14% of total costs | — | conversion to capital UNAVAILABLE (no fleet named) | world sample of "a number of representative airlines", not a British class value | Crabtree 1955, pp. 64-65 | `[LITERATURE:https://archive.org/details/sim_aeronautical-journal_1955-12_59_540]` |
| 1956 | BEA fleet (Viscount 701/802, Elizabethan, Viking, DC-3) | maintenance 25-30% of **total direct operating cost** | not stated | conversion UNAVAILABLE at this row alone; converted below with the BEA depreciation line | "This applies fairly generally to all aircraft in B.E.A.'s fleet"; the author does not itemise the maintenance total or state whether engine overhaul reserves are inside | Major, "Some Maintenance Aspects of Viscount Operation", *The Aeronautical Journal* 60(549), Sept 1956, p. 605 | `[LITERATURE:https://archive.org/details/sim_aeronautical-journal_1956-09_60_549]` |
| FY1956-57 | **BEA fleet** (25 Viscount 701, 22 Viscount 802, 8 Viscount 806 by 1957-58; 13 Elizabethan; 44 DC-3; Viking, Heron, D.H.89) | **9.1 cents per available ton mile** | aircraft depreciation **4.3 c/a.t.m.** | **maintenance/depreciation = 2.116; share of original cost 22.7%/yr** at the Corporations' formula | "Maintenance" and "Aircraft depreciation" rows of a per-a.t.m. cost table compiled from the accounts (12 months to 31 March 1957); column sums verified (BEA total 45.4 = 11.5+9.1+4.3+10.1+2.3+4.4+3.7) | "OPERATING COST COMPARISONS (cents per available ton mile)", table in a Canadian report on competition in Canadian air transport, reproduced in *Flight*, 22 Aug 1958, scan p. 56 | `[LITERATURE:https://archive.org/details/sim_flight-international_1958-08-22_74_2587]` |
| FY1956-57 | **BOAC fleet** (Stratocruiser, Argonaut, DC-7B; Britannia 312 entering 1957) | **9.8d per c.t.m.** | obsolescence **2.7d per c.t.m.** | **maintenance/obsolescence = 3.63; share of original cost 38.9%/yr** | accounts analysis in pence per c.t.m.; "Maintenance" line includes "the cost of overhauling engines and components"; obsolescence includes spares depreciation and residual-value adjustments | "B.O.A.C. 1957-58" accounts review, *Flight*, 8 Aug 1958, scan p. 50 | `[LITERATURE:https://archive.org/details/sim_flight-international_1958-08-08_74_2585]` |
| FY1957-58 | BOAC fleet (as above, Britannia 312 in service) | **~10.7d per c.t.m.** (OCR-damaged "9.8 to = 7"; the text states maintenance **increased**; arithmetic run at 9.8-10.7) | obsolescence 2.8d per c.t.m. | 3.50-3.82; share of original cost **37.5-40.9%/yr** | as above; fleet insurance 0.3->0.5d on "a fleet valued between £40m and £50m"; unit cost 40d -> 39d per c.t.m. total | *Flight*, 8 Aug 1958, scan p. 50 | `[LITERATURE:https://archive.org/details/sim_flight-international_1958-08-08_74_2585]` |
| 1957-58 (as reported 1959) | BOAC | "B.O.A.C.'s aircraft maintenance costs were [in December 1957] nearly twice those of PanAm"; "more than twice as many staff per aircraft or per flying-hour" as the airlines compared; 3,000 excess workshop staff | — | benchmark only | an operator-efficiency statement, not a money pair; it bounds how far the BOAC observation sits above a well-run fleet | Select Committee on Nationalised Industries, *The Air Corporations* (HMSO 1959), reviewed in *Flight*, 14 Aug 1959, scan p. 26 | `[LITERATURE:https://archive.org/details/sim_flight-international_1959-08-14_76_2631]` |
| 1959 (statement of practice) | BEA and BOAC | — | depreciation formula **"seven years plus 25 per cent residual value"** for both Corporations; "the cost of new aircraft and spares is more than 80 per cent of the Corporations' capital investment" | capital-recovery rate 0.75/7 = 10.71%/yr | the conversion input for every ratio above | Select Committee 1959 via *Flight*, 14 Aug 1959, scan p. 26-27 | `[LITERATURE:https://archive.org/details/sim_flight-international_1959-08-14_76_2631]` |
| 1958 (statement of practice) | BEA / industry | — | "depreciation periods ... the seven years which is now general practice" | cross-checks the formula | BEA board's statement in the 1957-58 annual report | "B.E.A. 1957-1958", *Flight*, 29 Aug 1958, p. 399 | `[LITERATURE:https://www.ludovicomosca.com/wp-content/uploads/2017/10/BEA-1957-1958.pdf]` |
| 1957 | National Airlines (US; DC-6/DC-7 piston fleet) | maintenance 3.9 c/a.t.m. | aircraft depreciation 3.0 c/a.t.m. | ratio 1.30 (analogue; US depreciation practice unknown) | same table; 12 months to 30 June 1957 | *Flight*, 22 Aug 1958, scan p. 56 | `[LITERATURE:https://archive.org/details/sim_flight-international_1958-08-22_74_2587]` |
| 1957 | Capital Airlines (US; Viscount-dominant fleet) | maintenance 5.0 c/a.t.m. | aircraft depreciation 3.2 c/a.t.m. | ratio 1.56 (analogue) | same table; 12 months to 30 June 1957 | *Flight*, 22 Aug 1958, scan p. 56 | `[LITERATURE:https://archive.org/details/sim_flight-international_1958-08-22_74_2587]` |
| 1957 | Trans-Canada Air Lines (Constellation/Viscount fleet) | maintenance 10.5 c/a.t.m. | aircraft depreciation 2.5 c/a.t.m. | ratio 4.2 (analogue) | same table; year 1957 | *Flight*, 22 Aug 1958, scan p. 56 | `[LITERATURE:https://archive.org/details/sim_flight-international_1958-08-22_74_2587]` |
| 1955-56 | Capital Airlines Viscount fleet (3 -> 19 aircraft) | no maintenance figure | no price | none | "first statement of Viscount operating costs": break-even load factor (all costs) 56.8%; "the factor for costs directly related to the running of the aircraft was 25.5%"; utilisation 6.5 h/day (8.5 h/day achieved May 1956) | Vickers-Armstrongs advertisement quoting *Capitaliner* magazine, in *The Aeronautical Journal* 60(549), Sept 1956, scan p. 27 | `[LITERATURE:https://archive.org/details/sim_aeronautical-journal_1956-09_60_549]` |
| 1953-58 | Prices (context) | — | Viscount £250,000-300,000 (HL Deb 17 Feb 1953); Britannia 100 £768,000 agreed 1955 (Flight 18 Nov 1960); Comet I/II £500,000-750,000 (HL Deb 1953) | — | already recorded in `research-pricing-rows-24.csv`; no per-type maintenance figure pairs with any of them | [research-aircraft-maintenance-rate](research-aircraft-maintenance-rate.md) parent pricing rows | `[CODE New ex-15 working tree, 2026-11-30]` |

**Arithmetic.** BEA pair (same table, same units, so no exchange-rate question):
`9.1 / 4.3 = 2.116`; `2.116 x (0.75 / 7) = 2.116 x 0.10714 = 0.2267` = **22.7% of original cost
per year**. BOAC pair 1956-57: `9.8 / 2.7 = 3.63`; `3.63 x 0.10714 = 0.389` = **38.9%**.
1957-58: `9.8/2.8 = 3.50` to `10.7/2.8 = 3.82`; `x 0.10714` = **37.5-40.9%**.
Absolute cross-check on BOAC (not needed for the ratio, recorded for scale): capacity ton-miles
1957-58 about 320m (from the £53m operating-account total and the 39d per c.t.m. unit cost:
`53.2m x 240 / 39 = 327m`), so maintenance `10d x 327m / 240 = £13.6m` a year and implied fleet
cost `2.8d x 327m / 240 / 0.1071 = £35.6m`; `13.6 / 35.6 = 38%`, consistent with the ratio route.
Efficiency-corrected BOAC: "nearly twice those of PanAm" -> `38.9-40.9 / ~2` = **19-21%** at
PanAm-equivalent maintenance efficiency (`ESTIMATE`; the divisor is the report's word "nearly
twice", not a measured factor).

**Verification of the Flight 1958-08-22 table.** The OCR interleaves the table; the row-column
assignment was recovered by requiring each column to sum to its printed total: T.C.A. system
`8.7+10.5+2.5+7.0+2.4+5.5+1.3 = 37.9` (printed 37.9); National `8.1+3.9+3.0+4.2+1.5+3.7+0.8 =
25.2` (printed 25.2); B.E.A. `11.5+9.1+4.3+10.1+2.3+4.4+3.7 = 45.4` (printed 45.4). The
assignment is therefore `DERIVED` from a self-checking table, not a guess.

## Class table

The classes are those of
[research-aircraft-maintenance-rate](research-aircraft-maintenance-rate.md): piston airliner
(1930-58) and turboprop airliner (1950s-90s), each a group of like aircraft within the air
waytype. The measured pairs are **mixed-fleet**: no source read separates piston from turboprop
maintenance money. Both pairs are fleet averages over aircraft aged 0-12 years, weighted by
traffic: the BEA pair is Viscount-dominated (turboprop), the BOAC pair piston-heavy
(Stratocruiser, Argonaut, DC-7B) with new Britannia 312s.

| Class | Measured maintenance share of original cost | Overhaul/heavy-check interval and event share | Confidence |
|---|---|---|---|
| Piston airliner (1930-58) | **UNAVAILABLE as a class value** (no piston-only money pair). Fleet evidence: BOAC piston-heavy fleet **37.5-41%/yr** (upper bound: the operator's maintenance was "nearly twice" PanAm's and it employed 3,000 excess workshop staff); efficiency-corrected **19-21%/yr** (`ESTIMATE`); US piston analogue (National) ratio 1.30 -> 14%/yr at the British formula (analogue, not applied). Directional anchor: Major's 25-30% of direct operating cost for the BEA fleet | Check IV (major dock check) 1,500->1,700 FH (Elizabethan) / 400->1,200 FH (Viking); engine overhaul lives 750-1,600 h (KB). Event cost share: `UNAVAILABLE`; ceiling = whole head x interval-years | low (one operator-heavy pair, fleet-level, capital derived from the depreciation line) |
| Turboprop airliner (1950s-90s) | **UNAVAILABLE as a class value** (no turboprop-only pair). Fleet evidence: BEA fleet (Viscount-dominated) **22.7%/yr**; US Viscount-fleet analogue (Capital) ratio 1.56 -> 16.7%/yr at the British formula (analogue, not applied). Central band **20-25%/yr** for the Viscount-era class | Check IV 1,200->1,500 FH (ARB-approved 1955) -> 3,000 FH (V.701, 1957-58); Check I <=135 FH; Dart overhaul life 250 h (1950) -> 400 h (1953) -> 1,050 h (1954) -> 1,600 h (1958) -> 1,800 h approved (1958). Event cost share: `UNAVAILABLE` | low-medium (BEA pair is accounts-derived and self-checking; mixed piston members; capital derived from the depreciation line) |
| Split of piston from turboprop | `UNAVAILABLE`: every measured pair is a mixed fleet; Major states the 25-30% share "applies fairly generally to all aircraft in B.E.A.'s fleet" (Viscount, Elizabethan, Viking) | — | none (gap) |

## Verdict

**1. The rate.** Two independent British money pairs now exist, both converted with the same
stated input, the Corporations' depreciation formula "seven years plus 25 per cent residual value"
(Select Committee 1959; the BEA board's 1958 statement that "seven years" is "now general
practice" cross-checks it):

- **BEA FY1956-57** (Viscount-dominated fleet): maintenance/depreciation 2.116 -> **22.7% of
  original cost per year**.
- **BOAC FY1956-57-58** (piston-heavy fleet): maintenance/obsolescence 3.63-3.82 -> **37.5-40.9%
  per year**, but this observation embeds the operator inefficiency the Select Committee measured
  (maintenance "nearly twice" PanAm's; 3,000 excess workshop staff). Dividing by that stated
  factor gives **19-21%** for the same fleet at normal efficiency (`ESTIMATE`).

The two operators' fleet compositions differ (BEA short/medium-haul Viscounts and Elizabethans;
BOAC long-haul Stratocruisers, Argonauts, DC-7Bs and new Britannias) and the observations are not
a sample of one quantity, so they are reported as a range, not averaged. The defensible class
band for 1950s piston/turboprop airliners is **19-25% of original cost per year** at normal
operator efficiency, with a measured upper bound of **41%** for an inefficient long-haul piston
fleet. This is **above** the early-jet 13-16% pair measured for the VC10, which is the expected
direction (piston and early-turboprop engines on 750-1,800 h overhaul lives; four engines) and it
displaces the 20% universal rate for these classes only on rows whose `cost` carries the
historical original price, the same price basis as the derivation.

The scope is settled: per Crabtree's definitions the maintenance/Engineering line contains **all
maintenance and overhaul** including engine and component overhaul, spares consumed and
engineering overheads, and the BOAC review explicitly locates "the cost of overhauling engines and
components" inside it. Aircraft depreciation and insurance are outside. **The continuous head must
therefore be the measured total less any overhaul provision charged through the event fields**, or
the heavy works are charged twice
([source-composition](../vehicle-cost/source-composition.md) treatment ESTIMATED SPLIT). Because
the event cost share is `UNAVAILABLE` (below), the recommended treatment for these classes is to
charge the measured total through the head with the event cost at zero, or to keep the existing
2.5->5% event ladder and subtract its annualised provision (at 4.2m km and 2.5-5%, 1.4-2.9% a
year) from the head: head 19-24% with the ladder retained.

Sanity check on an absolute: a Viscount at the 1953 price midpoint £275,000 (HL Deb 17 Feb 1953)
and 22-25% a year is £61-69k a year, about £26-29 per flying hour at the measured BEA V.701
utilisation of 2,383 h; against the BOAC Standard VC10's measured £130 per flying hour in 1969/70
on a £2.95m airframe (a far larger aircraft, later money). The magnitudes are consistent.

**2. What the maintenance figure includes.** Airframe, engines, components, propellers, spares
consumed, engineering staff and overheads; heavy checks and engine overhauls inside; crew, fuel,
insurance and aircraft depreciation outside. This is stated for the BOAC accounts line by the
review text and for the class of line by Crabtree's definitions. The BEA table's "Maintenance" row
is not defined in the reprint; its column-consistent placement next to "Flying operations" and
"Aircraft depreciation" supports the same scope, but this is inference (`UNRECORDED` for the BEA
row specifically).

**3. The overhaul/heavy-check event.** Intervals are measured in flying hours (the BEA regime is
hours-triggered, not calendar: "done will be directly proportional to the hours flown", Major
1956):

- Airframe **Check IV** (major dock check): Viscount 1,200 -> 1,500 FH (ARB-approved 1955) ->
  3,000 FH for V.701 and 1,700 FH for Elizabethan by 1957-58; Viking 400 -> 1,200 FH. **Check I**
  (first hangar check) <=135 FH. Converted at Viscount block speed 430-490 km/h: Check IV
  **0.65-1.45m game km**, i.e. one third to one sixth of the jets' 4.2m km light-check distance.
- Engine overhauls: Dart 505/506 250 -> 400 -> 1,050 -> 1,600 -> 1,800 h (1950-58); Dart 510
  750 -> 1,250 h; Proteus 500 h at service entry -> 1,600 h by Aug 1958.
- **Event cost share of capital: `UNAVAILABLE`.** No money price for a Check IV, an engine
  overhaul or a propeller overhaul was found in any accessible source. The only bound is
  structural: the whole engineering head is 22-25% of capital a year, so a Check IV at 0.65-1.45
  years apart cannot exceed roughly 15-36% of capital even if it consumed the entire maintenance
  budget — a ceiling, not an estimate. Major 1956's Fig. 16 (direct labour man-hours per flying
  hour by aircraft system, last six months of 1954) and the paper's per-check man-hour figures
  would narrow it once the full text is read; the money route is a BEA/BOAC engineering ledger or
  a Rolls-Royce Dart overhaul price.
- Age effect (for the anchor): Major 1956 states that maintenance costs do **not** fall with
  familiarity as expected and that overhaul costs rise as aircraft age. The fleet-average anchor
  is therefore representative; a new-build share is at or slightly below it and the end-of-life
  share above.

**What would move each value, and in which direction.** (a) A per-type pair (one type's annual
maintenance against that type's new-build price) would replace the fleet-derived class values;
the piston value would move **up** if a long-haul type at a well-run operator measures above 25%,
**down** if the BOAC inefficiency correction is confirmed at factor 2 or more. (b) The full text of
Major 1956 and Crabtree 1955 (paywalled at Cambridge) would settle the BEA maintenance total's
composition and the Fig. 1/2 ranges. (c) The Select Committee's *Minutes of Evidence and
Appendices* (HMSO 1959) contain the Corporations' own cost tables and the MTCA comparison with
Swissair, S.A.S., K.L.M., Air France, PanAm, T.W.A. and Sabena (appendices A and B, pp. LX-LXII);
these would give a second operator per type and confirm the depreciation formula's application.
(d) A Check IV invoice or BEA man-hour rate table would give the event share; folding engines and
propellers into the event moves the event share **up** and the head **down** by the same
provision. (e) Any of the pairs restated to a same-year price basis would move the share **down**
for an ageing fleet on old prices (the BOAC capital is 1949-57 original cost against 1957-58
maintenance money) and **up** if new-build prices are used with new-build maintenance.

## Open questions

1. **Per-type pairs remain `UNAVAILABLE`.** The Viscount, Elizabethan, Argonaut, Britannia and
   Constellation prices are known (HL Deb 1953, Flight 1960 and the pricing rows) but no source
   read gives one type's annual maintenance in money. Routes: BEA/BOAC annual reports and accounts
   1946-58 (British Airways Heritage Collection); the Select Committee's *Minutes of Evidence*
   (HMSO 1959); Hall, *Aircraft Procurement in BOAC* (1974) for the piston era; US CAB Form 41
   Schedule P-6 per-type maintenance and depreciation for the Capital Airlines Viscount fleet.
2. **The piston/turboprop split.** Every measured pair is a mixed fleet and Major's 25-30% is
   stated to apply "fairly generally to all aircraft in B.E.A.'s fleet". Until a per-type pair
   exists, separate piston and turboprop rates are not evidence; the report's band covers both.
3. **The event cost share.** `UNAVAILABLE` in money. Routes: the full text of Major 1956 (the
   paper is a per-check man-hour study; Cambridge paywall, article purchase "temporarily
   unavailable"); BEA engineering cost records; Rolls-Royce Dart overhaul price lists; the
   unpublished rate of the 1949 BEA power-by-the-hour arrangement
   ([aircraft-maintenance](../vehicle-cost/aircraft-maintenance.md) §8).
4. **The BEA "Maintenance" row scope.** The Canadian reprint does not define it; the annual
   report's own accounts would. Same for "Aircraft depreciation" (spares in or out).
5. **The price basis.** As in the parent report: the shares apply to rows whose `cost` carries the
   historical original price. The BOAC capital is fleet original cost mixed across 1949-57 prices
   against 1957-58 maintenance money; a same-year pair would sit lower.

## Target-row summary for a later pass

| class | field | value | grade | basis | source | conversion | method | confidence | anchor | comment |
|---|---|---|---|---|---|---|---|---|---|---|
| Turboprop airliner (Viscount-era) | `fixed_cost`+`runningcost`+overhaul provision, as share of `cost` | 20-25% (point 22%) | DERIVED | BEA FY1956-57 maintenance 9.1 against depreciation 4.3 c/a.t.m.; formula 7 yr + 25% residual | Flight 22 Aug 1958 p.56; Select Committee 1959 | ratio x 0.75/7 | derived | low-medium | fleet-average, mid-life (fleet 0-12 yr) | applies where `cost` is historical original price; net the event provision out or set event cost 0 |
| Piston airliner | share of `cost` | 19-25% normal efficiency; 37.5-41% measured upper bound | DERIVED / ESTIMATE | BOAC FY1956-58 maintenance 9.8-10.7d vs obsolescence 2.7-2.8d per c.t.m.; ÷~2 per "nearly twice PanAm" | Flight 8 Aug 1958 p.50; Select Committee 1959 | ratio x 0.75/7; ÷ stated factor | derived; estimate for the correction | low | fleet-average, mid-to-late life | long-haul piston fleet; the upper bound embeds measured operator inefficiency |
| Piston + turboprop split | share of `cost` | UNAVAILABLE | UNAVAILABLE | all pairs mixed-fleet | — | — | — | none | — | record; do not split without a per-type pair |
| All propliner classes | `max_distance_between_overhauls` | 650,000-1,450,000 km (Check IV at 1,500-3,000 FH at 430-490 km/h) | STATED | BEA Check IV intervals (Major 1956; Flight 29 Aug 1958) | as above | FH x block speed | measured interval, derived km | medium | fleet-average | hours-triggered regime; `max_months_between_overhauls` only as a backstop |
| All propliner classes | event cost share of `cost` | UNAVAILABLE | UNAVAILABLE | no money event price found | — | — | — | none | — | ceiling 15-36% of capital per Check IV from the head; routes in Open questions 3 |
| All propliner classes | maintenance incl. overhaul scope | head includes engine and component overhaul | STATED | Crabtree 1955 definitions; BOAC review locates engine/component overhaul in the Maintenance line | as above | direct | measured | medium | — | double-count guard: subtract event provision from head |

## Register

[research-piston-turboprop-maintenance-rows](research-piston-turboprop-maintenance-rows.csv)
holds 50 rows on the 20-column schema of
[wear-rows-availability](wear-rows-availability.csv): by grade, 13 `MEASURED`, 20 `STATED`,
12 `DERIVED`, 2 `ESTIMATE` and 3 `UNAVAILABLE`. The `quantity` vocabulary is extended as in the
parent report (`maint_share_of_capital_pct` and related cost quantities; a later schema decision
should admit cost quantities formally).

## Access failures and routes

- Built-in `websearch` (Exa) returned HTTP 402 "credits limit" on 2026-11-30. Discovery ran on the
  DuckDuckGo HTML endpoint and direct fetches; PDFs were read through the r.jina.ai text reader.
- `archive.flightglobal.com` failed DNS resolution in this environment. Route: the Internet
  Archive scans of *Flight* (`sim_flight-international`), which were used instead and cover
  1946-2004 with a full-text search index.
- Cambridge Core full text of Major 1956 and Crabtree 1955 is paywalled (article purchase
  "temporarily unavailable"). Both papers were read through the Internet Archive scans of
  *The Aeronautical Journal* (`sim_aeronautical-journal_1956-09_60_549` and
  `sim_aeronautical-journal_1955-12_59_540`) via the archive's full-text search index, which
  returns the matching OCR passages per page; the whole-page text of the cost tables was
  reconstructed from multiple queries and, for the Flight 1958-08-22 table, verified by column
  sums.
- HathiTrust (`babel.hathitrust.org`) returned HTTP 403 (Cloudflare challenge) for full-text
  search; the Google Books API returned no hits for the Select Committee report or the
  Corporations' accounts. The Select Committee report (HMSO 1959, 20s.) and the BEA/BOAC annual
  reports were not found in open-access repositories. Routes: ProQuest UK Parliamentary Papers,
  the British Library, the British Airways Heritage Collection.
- `shell` is permission-denied in this session, so no files were downloaded; all extraction ran
  through `webfetch` and in-process HTTP.

## Sources

1. Crabtree, H. S., "Reduction of Airline Costs", *The Aeronautical Journal*, Vol. 59, Issue 540,
   December 1955, pp. 829-842 (cost-line definitions p. 64; Fig. 1 and cost shares pp. 64-65).
   https://doi.org/10.1017/S0368393100117389 (abstract); full text read at
   https://archive.org/details/sim_aeronautical-journal_1955-12_59_540 — read 2026-11-30.
2. Major, E. R., "Some Maintenance Aspects of Viscount Operation", *The Aeronautical Journal*,
   Vol. 60, No. 549, September 1956, pp. 605-617 (25-30% statement p. 605 extract; check ladder
   and man-hour figures pp. 617-625 scan pages 77-89).
   https://doi.org/10.1017/S0001924000126247 (abstract); full text read at
   https://archive.org/details/sim_aeronautical-journal_1956-09_60_549 — read 2026-11-30.
3. Corson, T. M., "The Propeller-Turbine in Airline Service", *The Aeronautical Journal*, Vol. 60,
   No. 549, September 1956, pp. 590-604 (Dart overhaul-life history, scan p. 77).
   https://archive.org/details/sim_aeronautical-journal_1956-09_60_549 — read 2026-11-30.
4. Vickers-Armstrongs (Aircraft) Ltd. advertisement quoting "Capitaliner" (Capital Airlines),
   *The Aeronautical Journal*, Vol. 60, No. 549, September 1956, scan p. 27.
   https://archive.org/details/sim_aeronautical-journal_1956-09_60_549 — read 2026-11-30.
5. "B.O.A.C. 1957-58" (accounts review), *Flight*, 8 August 1958, scan p. 50.
   https://archive.org/details/sim_flight-international_1958-08-08_74_2585 — read 2026-11-30.
6. "OPERATING COST COMPARISONS (cents per available ton mile)" (table in the review of a Canadian
   report on competition in Canadian air transport), *Flight*, 22 August 1958, scan p. 56.
   https://archive.org/details/sim_flight-international_1958-08-22_74_2587 — read 2026-11-30.
7. "B.E.A. 1957-1958" (accounts review), *Flight*, 29 August 1958, p. 399 (seven-year depreciation
   statement; fleet, utilisation and check intervals).
   https://www.ludovicomosca.com/wp-content/uploads/2017/10/BEA-1957-1958.pdf — read 2026-11-30.
8. "Civil Aviation ... B.O.A.C.'s 'Inadequate' Depreciation" (review of the Select Committee on
   Nationalised Industries, *The Air Corporations*, HMSO 1959, 20s.), *Flight*, 14 August 1959,
   scan pp. 26-28 (depreciation formula; PanAm maintenance comparison; aircraft >80% of capital).
   https://archive.org/details/sim_flight-international_1959-08-14_76_2631 — read 2026-11-30.
9. Dart 506/510 approved to 1,800 h, *Flight*, 22 August 1958, scan p. 16.
   https://archive.org/details/sim_flight-international_1958-08-22_74_2587 — read 2026-11-30.
10. Parent pricing rows for the Viscount, Britannia and Comet prices:
    [research-pricing-rows-24](research-pricing-rows-24.csv) `[CODE New ex-15 working tree,
    2026-11-30]`.

**Theory-of-mind audit.** Performed on this report and the register. It found and corrected: the
conversion `ratio x 0.75/7` was first written without defining the capital-recovery rate or naming
the depreciation formula it comes from; "maintenance" and "obsolescence" were used before their
cost-line scopes were quoted; the BOAC and BEA pairs were first described as "two samples" when
they are different fleets at different operators and must be reported as a range; and the Flight
table's row-column assignment was first asserted when it is a reconstruction that needs its
column-sum check shown. Every term is defined at first use, every ratio names its denominator, and
the OCR-damaged BOAC 1957-58 numeral is marked as such wherever it is used.
