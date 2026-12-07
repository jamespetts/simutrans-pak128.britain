---
status: draft
verified: New working tree, 2026-12-07
---
# Research report: lineside signal, beacon, sign and crossing-gate prices, separated from the signalling system

**Covers**: the capital price of a single lineside item — a signal, a track beacon, a lineside
sign or a level-crossing gate or barrier — for the `cost`, `maintenance` and `signal_upgrade_cost`
fields of `Obj=roadsign` objects in Pak128.Britain-Ex, in the classes: semaphore, early
colour-light signal (1920-45), conventional colour-light signal (1945-90), LED/modern signal,
ETCS/Seltrac beacon, lineside sign or board, and level-crossing gate or barrier. The four
questions this report answers are: (1) whether a British price exists for a complete lineside
colour-light signal, separated from the signalling system, in 1920-1980; (2) whether a price
exists for one ETCS balise or equivalent track transponder; (3) what a lineside sign or board
costs, including post and installation; (4) what scope the existing workbook figure of
GBP 5,000-6,000 for the first British automatic half-barrier covers.

The evidence rule, the class definition and the claim tags are in
[../evidence-standards.md](../evidence-standards.md) and [../claim-tags.md](../claim-tags.md).
This report is evidence only; it does not change any `.dat` file or workbook.

## Terms and field quantities

- **Lineside object**: the single apparatus a `Obj=roadsign` signal object represents under the
  object-scope decision of 2026-11-24, recorded in
  [../infrastructure-cost-evidence.md](../infrastructure-cost-evidence.md) section 10: one signal
  post with its arms or lamps, mechanism and its share of the wires. One signal object is one
  signal in reality.
- **All-in rate per signal position**: a whole-scheme signalling cost divided by the number of
  running signals, which therefore also carries track circuits, point machines, interlocking,
  control, power, civils, testing and project management. The British measured all-in rate is
  the Kent Coast Phase I figure of GBP 12,000 per running signal at 1959 prices (Tyler 1962,
  Appendix E), which deflates to GBP 2,273 in 1900 money at the conversion below.
- **Field quantity `cost`** for a `roadsign` object: the purchase and construction price of the
  one lineside apparatus the object represents — post, head or arm, lamp, mechanism, its share
  of the wires or cable, its base and its installation labour — expressed in real 1900 GBP per
  object. It excludes the general signalling infrastructure that the signalbox object carries
  (track circuits, point machines, interlocking, block, control, power supply), and excludes the
  way or road surface, which the way object carries.
- **Field quantity `maintenance`**: annual upkeep of that one apparatus only (lamps, cleaning,
  oiling, painting, minor renewals), real 1900 GBP per object-year. Not measured in this pass. The
  2026-12-06 building-class pass sets a passive balise to the LED signal rate as an upper bound and
  an unpowered board or sign to 1.5 per cent of its own capital
  ([building-class-pass-2026-12-06](building-class-pass-2026-12-06.md)).
- **Field quantity `signal_upgrade_cost`**: the cost of converting one installed signal position
  to the destination technology (for example semaphore to colour light), including demolition of
  the superseded apparatus and the lineside works, net of any reusable post or base, and
  excluding interlocking and signalbox works. Not measured in this pass. The lineside pass sets
  the field equal to `cost` for every signal it writes, a convention with no observation; a
  measured conversion bill is the replacing evidence.
- **The Workbook**: the cost-balancing workbook script `New/ai/cost-balancing/measured_infra.py`
  and the row file it writes, `New/ai/cost-balancing/measured-infrastructure.csv`, which hold the
  current per-object values for the `cost`, `maintenance` and `signal_upgrade_cost` fields of the
  infrastructure objects. Where this report says "the workbook" it means those two files.
- **Deflation**: every figure below is converted to 1900 money with the `infrastructure` price
  index in `New/config/prices.tab` (1900 = 100), the same series and function
  (`to1900(gbp, year)` in `New/ai/cost-balancing/measured_infra.py`) that the existing workbook
  uses. Index values used: 1909 = 103, 1912 = 108, 1935 = 173, 1959 = 528, 1960 = 534,
  1961 = 552, 1962 = 576, 1965 = 635, 2010 = 9,586, 2017 = 11,684, 2019 = 12,299,
  2025 = 15,807, 2026 = 16,281. The workbook's existing value of GBP 2,247 for the Kent Coast
  all-in rate corresponds to the 1960 index (12,000 x 100 / 534); at the 1959 index it is
  GBP 2,273.
- **Estimation rung**: the confidence ladder from
  [wear-research-brief](wear-research-brief.md), where rung 1 is a measured split and rung 5 an
  analogical prior.

## Access failures during this pass

The Exa search API returned HTTP 402 (credit limit) on 2026-11-30, so discovery used the
DuckDuckGo HTML endpoint and direct fetches of known archives; every figure below was read from
the fetched page or fetched PDF. Two document routes failed and are recorded rather than
inferred from: the Bound 1932 IRSE paper PDF has no extractable text layer (scanned images), and
the PWI Journal paper "Knottingley level crossing renewals" (2020) is behind a bot check
(HTTP 401). The European Commission study "ERTMS trackside deployment: analysis of cost drivers"
(August 2026) could be read only in its summary slide form; the full PDF download route from the
Publications Office failed with HTTP 404.

## Source table

| Year | Item | Figure as stated | Unit | Includes / excludes | Source | Tag |
|---|---|---|---|---|---|---|
| 1909 | Complete automatic signal, one arm | GBP 97-100 | per signal | Post, arm, lamp, mechanism, wire share to 50 yd; excludes box, interlocking | Price list as recorded in [../infrastructure-cost-evidence.md](../infrastructure-cost-evidence.md) section 7 | [LITERATURE:https://forum.simutrans.com/index.php?topic=6521.0] |
| 1912 | Signal post complete, 15 ft / 50 ft | GBP 16 13s / GBP 33 7s | per post | Arm, lamp, wire share to 50 yd; excludes box and interlocking | same | [LITERATURE:https://forum.simutrans.com/index.php?topic=6521.0] |
| 1912 | Extra arm / disc | GBP 8 / GBP 11 | each | Arm or disc only | same | [LITERATURE:https://forum.simutrans.com/index.php?topic=6521.0] |
| 1959 | Kent Coast Phase I, all-in per running signal | GBP 12,000 | per running signal | Everything: signals, track circuits (930), point machines (275), boxes, cable, power, civils, testing | Tyler, "Signalling Developments on the Southern Region", IRSE Proceedings 1962, Appendix E, https://www.jonroma.net/media/signaling/articles/irse/Signalling%20Developments%20on%20the%20Southern%20Region.%20Tyler%2C%20J.%20F.%20H.%20IRSE%20Proceedings.%201962.pdf | [LITERATURE:https://www.jonroma.net/media/signaling/articles/irse/] |
| 1962 | Proving circuits for double-filament lamp | GBP 50-70 extra | per signal | Marginal circuit cost of lamp proving; excludes head and post | Tyler 1962, Appendix E (same PDF) | [LITERATURE:https://www.jonroma.net/media/signaling/articles/irse/] |
| 1965 | British Railways automatic half-barrier crossing | GBP 5,000-6,000 | per crossing | Whole crossing: special equipment about 20 per cent; road alterations, white lines and verges about 25 per cent; remainder labour, controlling track circuits, cable, power, testing | D. S. Jewell, "Modern Level Crossing Protection", IRSE Proceedings 1965, discussion reply, p. 133, https://www.jonroma.net/media/signaling/articles/irse/Modern%20Level%20Crossing%20Protection.%20Jewell%2C%20D.%20S.%20IRSE%20Proceedings.%201965.pdf | [LITERATURE:https://www.jonroma.net/media/signaling/articles/irse/] |
| 1965 | Railway signals added at a crossing | "another GBP 2,000" | per provision | Marginal cost of providing railway signals at an automatic half-barrier crossing; scope (per signal or per installation) not stated | Jewell 1965 discussion, p. 131 (same PDF) | [LITERATURE:https://www.jonroma.net/media/signaling/articles/irse/] |
| 1965 | Queensland flashing lights / half-boom | A GBP 1,800 / about A GBP 7,000 | per crossing | Flashing lights on single line; half-boom installation usually on 2-4 tracks, so more track circuits; Australian, an analogue | Mr Adamson in Jewell 1965 discussion, p. 127 (same PDF) | [LITERATURE:https://www.jonroma.net/media/signaling/articles/irse/] |
| 1976 | Labour, overheads and profit share of signalling and cable contracts | 43 per cent | share of contract value | Signalling and cable contracts totalling GBP 7.75m; full breakdown is login-gated | British Rail Research IM-SIG-014, RSSB SPARK pb018930 (abstract only) | [LITERATURE:https://www.spark-ria.com/] |
| 2010 | Signal head, Network Rail weighted average | GBP 1,980 | per head | Hardware only, ex works, 1,025 heads of 33 variants; excludes post, case, cable, installation, testing | Arup for ORR, "Network Rail Materials Costs Benchmarking Study", August 2011, section 3.7, https://www.orr.gov.uk/sites/default/files/om/benchmarking_2011_arup_report.pdf | [LITERATURE:https://www.orr.gov.uk/sites/default/files/om/benchmarking_2011_arup_report.pdf] |
| 2010 | Signal cable | GBP 1.14-8.10 | per metre | Supply only, five variants | same study, section 3.8 | [LITERATURE:https://www.orr.gov.uk/sites/default/files/om/benchmarking_2011_arup_report.pdf] |
| 2019 | Wired and powered balise system, installed | USD 7,000-8,000 | per balise site | Balise, mounting, power and communications wiring, installation; excludes the on-board reader and its installation; vendor statement of "average industry costs" | Avante International Technology, "Wireless / Passive IP-Balise", https://www.avantetech.com/wireless-passive-ip-balise | [LITERATURE:https://www.avantetech.com/wireless-passive-ip-balise] |
| 2025 | Signalling Equivalent Unit (SEU) renewal rates in Network Rail's CP7 delivery plan | GBP 420,000 conventional; GBP 315,000 ETCS installation | per Signalling Equivalent Unit | All-in scheme rates; the Signalling Equivalent Unit is one signal post or one point end, defined in [research-pricing-report-12](research-pricing-report-12.md) section 1 | Rail Engineer, "Is ETCS affordable?", 19 June 2025, https://www.railengineer.co.uk/is-etcs-affordable/ | [LITERATURE:https://www.railengineer.co.uk/is-etcs-affordable/] |
| 2026 | Network Rail-approved rail signs, retail | GBP 109.20 "NOT TO BE MOVED" sign; GBP 327.60 LED possession limit board; GBP 720 LED marker board | per board | Board and its fittings only; excludes post and installation | The Railway Shop, "Electronic Track Signs", https://therailwayshop.co.uk/collections/electronic-signage | [LITERATURE:https://therailwayshop.co.uk/collections/electronic-signage] |
| 1935 | Complete road sign | GBP 1 2s 6d to GBP 1 17s 6d | per sign | Sign complete; source as recorded in the workbook `New/ai/cost-balancing/measured_infra.py` line 608 | workbook basis string | [CODE New ex-15 working tree] |
| 2017 | Advance direction sign | GBP 5,000 | per sign | Large highway sign; workbook basis string, `measured_infra.py` line 604 | workbook basis string | [CODE New ex-15 working tree] |
| 2025 | Standard sign, highway commuted sum | GBP 157.71 | per sign | Replacement provision including post and installation; workbook basis string, `measured_infra.py` line 609 | workbook basis string | [CODE New ex-15 working tree] |

## Scope table

Columns (a) to (i) are the scope components named in the brief: (a) lineside hardware,
(b) lineside installation labour, (c) cable, (d) track circuits, (e) point machines,
(f) interlocking and control, (g) power, (h) civils, (i) testing and project management.
Y = included, N = excluded, ? = not stated.

| Figure | (a) | (b) | (c) | (d) | (e) | (f) | (g) | (h) | (i) |
|---|---|---|---|---|---|---|---|---|---|
| 1909 complete automatic signal, GBP 97-100 | Y | ? | Y (wire share) | N | N | N | N | ? (base) | N |
| 1912 signal post complete, GBP 16 13s-33 7s | Y | ? | Y (wire share) | N | N | N | N | ? (base) | N |
| 1962 proving circuits, GBP 50-70 | N | N | Y (local circuit) | N | N | ? (proving circuit reaches the box) | N | N | N |
| 2010 signal head, GBP 1,980 | Y (ex works) | N | N | N | N | N | N | N | N |
| 2010 cable, GBP 1.14-8.10/m | N | N | Y (supply) | N | N | N | N | N | N |
| 1959 Kent Coast all-in, GBP 12,000 | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 1976 labour share, 43 per cent | N | Y | Y (cable labour) | N | N | ? | N | N | ? |
| 1965 AHB crossing, GBP 5,000-6,000 | Y (about 20%) | Y | Y | Y (controlling tracks) | N | Y (crossing control) | Y (batteries) | Y (about 25% road works) | Y |
| 1965 "another GBP 2,000" for railway signals | ? | ? | ? | N | N | ? | N | N | ? |
| 1965 Queensland A GBP 1,800 / A GBP 7,000 | Y | Y | Y | Y | N | Y | N | N | ? |
| 2019 balise system, USD 7,000-8,000 | Y | Y | Y (power and comms) | N | N | N | Y | N | N |
| 2026 rail sign retail prices | Y (board) | N | N | N | N | N | N | N | N |
| 2025 commuted sign, GBP 157.71 | Y | Y | N | N | N | N | N | N | N |

## Class table

All recommended values are real 1900 GBP per object, the field quantity `cost` defined above.
"Measured lineside price" is what the sources observe for the lineside apparatus alone;
"all-in rate" is the whole-scheme rate where one exists.

| Class | Era | Measured lineside price | All-in rate | Recommended value (1900 GBP) | Band | Grade and confidence |
|---|---|---|---|---|---|---|
| Semaphore, simple post | 1840s-1950s | 1912 posts GBP 16.65-33.35 (GBP 15.42-30.88 in 1900 money) | none | 23 (unchanged) | 20-30 | MEASURED components; high |
| Semaphore, complete automatic | 1890s-1950s | 1909 complete automatic signal GBP 97-100 (GBP 94-97 in 1900 money) | none | 95 | 85-110 | MEASURED; high; the workbook currently gives this class GBP 23, the simple-post value |
| Early colour-light signal | 1920-45 | none found | none | 120 | 95-150 | ESTIMATE, rung 4; very low; placed between the 1909 complete automatic signal and the conventional colour-light class |
| Conventional colour-light signal | 1945-90 | components only (see arithmetic below) | GBP 12,000 at 1959 = GBP 2,273 (1900) | 95 | 55-140 | DERIVED, rung 2; medium |
| LED / modern signal | 1990- | 2010 head GBP 1,980 = GBP 20.65 (1900); same post, cable and labour | GBP 232,000-533,000 per SEU | 95 | 55-140 | DERIVED, rung 2; medium (LED hardware is not measured to differ from incandescent; the measured LED saving is in maintenance) |
| ETCS / Seltrac beacon | 1990- | no British price; vendor figure USD 7,000-8,000 (2019) for a powered balise site = GBP 44-51 (1900) | Cambrian trackside GBP 404,000 per route km | 20 | 5-50 | ESTIMATE, rung 4; very low |
| Lineside sign or board, small | all | 1935 sign GBP 1 2s 6d-1 17s 6d = GBP 0.65-1.09 (1900); 2026 rail signs GBP 109-720 = GBP 0.67-4.42 (1900) | none | 2 | 1-5 | DERIVED from measured and stated prices; medium |
| Lineside sign or board, large (motorway-class) | modern | 2017 advance direction sign GBP 5,000 = GBP 42.80 (1900) at the current index | none | 45 | 40-80 | STATED; low (see the deflator note in Open questions) |
| Level-crossing gate or barrier, apparatus only | 1960s- | 1965 special equipment about 20 per cent of GBP 5,000-6,000 = GBP 1,000-1,200 (GBP 157-189 in 1900 money) | whole crossing GBP 5,000-6,000 at 1965 = GBP 787-945 (1900) | 220 | 160-285 | DERIVED from the stated split; medium-low |
| Level crossing, whole protection minus road surface | 1960s- | 75 per cent of GBP 5,000-6,000 = GBP 3,750-4,500 (GBP 591-709 in 1900 money) | as above | 650 | 590-710 | DERIVED; medium-low; which of these two rows applies depends on the object scope, an open question below |

## Verdict

**The recommended colour-light class value is GBP 95 in 1900 money, band GBP 55-140** (real
1900 GBP per signal object). The 20-40 per cent apportionment of the all-in rate recommended in
[research-pricing-report-12](research-pricing-report-12.md) section 9.2 is **not defensible**
against the measured lineside components and should not be used. The arithmetic:

1. Hardware and local circuits, measured components in 1900 money: signal head GBP 20.65
   (GBP 1,980 at 2010, index 9,586), post GBP 15.42-30.88 (GBP 16.65-33.35 at 1912, index 108),
   cable share of 100-200 m GBP 1.19-16.88 (GBP 114-1,620 at 2010), lamp proving circuits
   GBP 8.68-12.15 (GBP 50-70 at 1962, index 576). Sum: **GBP 45.9-80.6**.
2. Installation labour: the only labour measure is the 43 per cent labour, overheads and profit
   share of signalling and cable contract value (British Rail Research, 1976). If that share held
   for the lineside portion, labour equals 43/57 = 0.754 of hardware, or GBP 34.6-60.7. The
   share is measured for whole contracts, not for one signal, so the band is widened to
   0.25-0.75 of hardware: **GBP 11.5-60.7**.
3. Total: **GBP 57.4-141.3**, rounded to GBP 55-140, central value **GBP 95**.

The central value has a measured cross-check: a complete automatic semaphore signal in 1909 cost
GBP 97-100, which deflates to GBP 94-97 — a complete self-contained lineside signal of the
previous technology at the same real price. The measured price ladder of a single lineside signal
in 1900 construction money is therefore about GBP 23 for a simple semaphore post, GBP 95 for a
complete automatic semaphore, and GBP 55-140 for a colour-light signal: a ratio of about four,
not 97. The 97-fold gap in the workbook arises because the colour-light value carries the whole
scheme cost (track circuits, point machines, interlocking, control, power, civils, testing and
project management) while the semaphore value carries only the post. Under the object-scope
decision of 2026-11-24 those components belong to the signalbox object. On these measured
components a lineside signal object is 2.4-6.2 per cent of the Kent Coast all-in rate
(55/2,273 to 140/2,273); the modern measured signal head alone is about 0.5 per cent of a modern
all-in rate (GBP 1,980 against GBP 400,000 per Signalling Equivalent Unit). An apportionment of
20-40 per cent is consistent with the measured components only if the signal object also carries
interlocking, control and power, which contradicts the object-scope decision.

**Beacon (ETCS / Seltrac)**: recommend **GBP 20, band GBP 5-50** (1900 GBP). The only located
price is the vendor figure of USD 7,000-8,000 at 2019 for a powered, wired balise site installed,
GBP 44-51 in 1900 money at the 2019 index; standard Eurobalises are passive, carry no cable or
power, and the same vendor prices a passive tag at 10-20 per cent of a powered system, which is
GBP 4-10 in 1900 money. A ground-mounted passive beacon is a smaller thing than a signal post, so
the band sits below the semaphore value at its midpoint. The Cambrian ETCS outturn cannot be
apportioned per balise (346 balises in 215 route km), and no Network Rail balise unit rate was
found.

**Marker boards (ETCS stop board, TVM stop board, RETB board, end-of-signalling)**: these are
signs, not signals. Recommend the small-sign value **GBP 2, band GBP 1-5**; the workbook
currently gives them the semaphore value of GBP 23.

**Lineside sign or board**: the existing GBP 1-5 band (1900 GBP) is confirmed for ordinary
boards. A larger board on a post is materially more expensive: the 2017 advance direction sign of
GBP 5,000 deflates to GBP 42.80 at the current index, roughly 20-40 times a small sign, so the
motorway-sign class should keep a separate value near GBP 45. Retail prices of Network
Rail-approved rail signs (GBP 109-720 in 2026) confirm that an ordinary modern lineside board,
illuminated or not, sits inside the GBP 1-5 band in 1900 money.

**Level-crossing gate or barrier**: the workbook figure of GBP 996 (1900) comes from Jewell's
1965 statement that "the cost of these crossings was between GBP 5,000 and GBP 6,000", which is
the cost of a **complete automatic half-barrier crossing**, not of the gate or barrier apparatus:
Jewell states the special equipment (barrier machinery, lights, controls) was "only about 20 per
cent" of that sum and "something like 25 per cent" was spent on alterations to the road, white
lines and verges. If the road surface is the way object and the crossing's detection and control
are signalbox scope, the gate or barrier object should take the apparatus and its installation:
about 20-30 per cent of GBP 5,000-6,000 at 1965 prices, **GBP 220 in 1900 money, band
GBP 160-285**. If the object is defined to carry the crossing's own control and detection as
well, the defensible value is 75 per cent of the crossing cost, **GBP 650, band GBP 590-709**.
The present GBP 996 charges the road alterations to the object as well. Two corroborations:
Colonel McMullen stated in the same discussion that the installation cost of an automatic
half-barrier at a typical three-shift crossing with modest road works "could be recovered in two
to three years", and the only other per-crossing prices located are Australian analogues
(A GBP 1,800 for flashing lights on a single line; about A GBP 7,000 for a half-boom
installation on multi-track, Mr Adamson, same discussion).

**What would move each value, and in which direction.**

- Colour-light class: a British lineside price for 1920-80 (the full IM-SIG-014 breakdown, a
  manufacturer price list, or a scheme account separating apparatus from system) would replace
  the derived band and could move it up or down within about GBP 45-160. A measured modern
  signal-post or location-case price would move the band up, because the 1912 post prices are the
  only post measurement and modern posts carry more cable terminations.
- Early colour-light class: any 1930s or 1940s per-signal price moves the value directly; a
  first-generation searchlight unit being dearer than a 1950s multi-unit head would move it up.
- Beacon class: a Network Rail or supplier unit rate for one Eurobalise group with its mounting
  and programming would replace the vendor analogue. The European Commission trackside cost
  study's data annexes are the most likely location and would move the value down if passive
  balise groups turn out to cost only a few hundred pounds.
- Sign classes: a railway-specific board-and-post installed price would replace the road-sign
  anchors; it would move the small-sign value up slightly if railway posts cost more than highway
  posts.
- Gate or barrier class: a decision on the object's scope (apparatus only, or apparatus plus its
  crossing control) moves the value between GBP 220 and GBP 650. A measured wooden-gate price for
  the pre-1960 era would split the class by era.

## Open questions

1. **Object scope of the level-crossing gate object.** The choice between GBP 220 and GBP 650
   (1900 GBP) depends on whether the `Railgate` object carries only the gates or barriers with
   their mechanism and warning equipment, or the crossing's own detection and control as well.
   The object-scope decision of 2026-11-24 settles the meaning of a signal object but not of a
   crossing object.
2. **Deflator inconsistency in the existing workbook.** `measured-infrastructure.csv` values for
   modern-year sources do not reproduce from `to1900(gbp, year)` and the current
   `New/config/prices.tab`: GBP 5,000 at 2017 deflates to GBP 42.80 at the current index
   (2017 = 11,684) but the file records GBP 76, which implies an index near 6,579. The Kent
   Coast value of GBP 2,247 uses the 1960 index although the scheme is 1959 (GBP 2,273 at
   1959 = 528), and the half-barrier value of GBP 996 uses the 1961 index although the source
   statement is from 1965 (GBP 787-945 at 1965 = 635). The deflator vintage used for the existing
   rows should be settled before any value is applied.
3. **The 1976 labour share** (43 per cent of signalling and cable contract value) is read from an
   abstract; the full report is login-gated at RSSB SPARK (pb018930). A per-signal installation
   labour figure from that report would replace the widened 0.25-0.75 proxy and tighten the
   colour-light band.
4. **Maintenance and `signal_upgrade_cost`** were not researched in this pass. The maintenance
   values (GBP 5 for semaphore, GBP 15 incandescent colour light, GBP 1.10 LED, in 1900 money a
   signal-year) and the convention that sets `signal_upgrade_cost` equal to `cost` carry no
   observation of the field quantities defined above.
5. **Scope of the "another GBP 2,000" statement** (Jewell 1965) is ambiguous between one signal
   and a signal provision; it is recorded but not used in any recommended value.

## Target-row summary for a later pass

Values are real 1900 GBP per object, the `cost` field quantity. The conversion to `.dat` units for
a roadsign is GBP x 20.186: `roadsign_writer_t::write_obj` stores `cost x 100` Simucents, so the
`.dat` price is in whole Simucredits. The conversion code is `PER_OBJECT_ROADSIGN` in
`New/ai/cost-balancing/measured_infra.py`. The in-game figure is a further conversion; the worked
example is in "Reading an applied price in game" below.

| Class | Matching objects (from `New/ai/cost-balancing/measured-infrastructure.csv`) | Field | Value | Band | Grade | Method | Confidence |
|---|---|---|---|---|---|---|---|
| Semaphore, simple post | `sp-semaphore-*`, `uq-semaphore-*`, `ib-semaphore-*`, `lq-semaphore-*` (simple), `vane-signal-*`, `vane-station-signal-*`, `flag-signal`, `underground-mechanical-*`, `electro-pneumatic-tunnel-signal-stop*`, `electro-pneumatic-tunnel-signal-distant` | cost | 23 | 20-30 | MEASURED | measured | high |
| Semaphore, complete automatic | `automatic-semaphore-*` | cost | 95 | 85-110 | MEASURED | measured | high |
| Early colour-light signal | colour-light objects with introduction before 1945 | cost | 120 | 95-150 | ESTIMATE | interpolated | very low |
| Conventional colour-light signal | `*-colour-light-*` (non-LED), `speed-signal-*`, `tvm-shunt-entry-marker*` | cost | 95 | 55-140 | DERIVED | derived | medium |
| LED / modern signal | `*-colour-light-led-*` | cost | 95 | 55-140 | DERIVED | derived | medium |
| ETCS / Seltrac beacon | `etcs-beacon*`, `seltrac-beacon*` | cost | 20 | 5-50 | ESTIMATE | extrapolated | very low |
| Marker board | `etcs-stop-board*`, `tvm-stop-board*`, `retb-board`, `retb-ng-board`, `end-of-signalling*`, `modern-end-of-signalling*`, `one-train-staff*` | cost | 2 | 1-5 | DERIVED | derived | medium |
| Lineside sign, small | `OneWay`, `NoEntry`, `PrivateRoad`, `RailOneWay`, `ChooseSign*`, `EndofChooseSignal*`, `one-way-sign*` | cost | 2 | 1-5 | DERIVED | derived | medium |
| Lineside sign, large | `MotorwaySign` | cost | 45 | 40-80 | STATED | measured | low |
| Level-crossing gate or barrier | `Railgate`, `Railgate_narrow` | cost | 220 (apparatus only) or 650 (with crossing control) | 160-285 / 590-710 | DERIVED | derived | medium-low |

## Reading an applied price in game

The class values in this report are real 1900 GBP. Four conversions sit between the class value
and the in-game price:

1. `roadsign_writer_t::write_obj` stores `cost x 100` in Simucents, so the `.dat` `cost` is in
   whole Simucredits and the stored base price is `.dat x 100` Simucents.
2. `roadsign_desc_t` is a scaled descriptor: `roadsign_t::set_scale` calls
   `obj_desc_transport_related_t::set_scale`, which sets
   `price = base_cost x meters_per_tile / 1000`, rounded half up. At `meters_per_tile = 125`,
   the engine price is `.dat x 12.5` Simucents.
3. The display divides Simucents by 100 to show Simucredits, so the displayed price is
   `.dat x 0.125` Simucredits at the 1900 index of 100.
4. One Simucredit at 1900 is GBP 0.396311 for capital values; the engine applies the
   `infrastructure` price index on top at the current game year.

The worked example for a conventional colour-light signal, `cost=1918`:

| Quantity | Value |
|---|---|
| `.dat` `cost` | 1,918 |
| stored base price | 191,800 Simucents per object |
| engine `price` at 1900 | 23,975 Simucents |
| displayed at 1900 | 239.75 Simucredits |
| real 1900 | GBP 95.02 |
| displayed at 2026, `infrastructure` index 9,255 | 22,188.86 Simucredits |
| real 2026 | GBP 8,793.69 |

`.dat / 100 = 19.18` is the whole-credit `.dat` value at the 1900 index of 100, before the
descriptor scale. The engine display is 12.5 times that value, and each Simucredit is 2.5233
times a 1900 pound, so the `.dat / 100` reading is 4.9539 times too small as a pound figure.

The same arithmetic applies to `Obj=building` objects with `type=signalbox`: those writers store
`cost` in Simucents without the x 100, so `signalboxes/signalling-centre.dat` carries
`cost=91104209`, which is 113,880.26 Simucredits at 1900, GBP 45,132 real 1900, and 8,153,827
Simucredits at the 1989 `buildings` index.

Use the workbook's `In-game SC @1900` column (columns L and M of the type sheets) or the table in
[conversion-chains](../conversion-chains.md); `.dat / 100` is not a check on any price. The
applied values and the correction are in
[roadsign-capital-unit-error-2026-12-06](roadsign-capital-unit-error-2026-12-06.md).

## Sources

- J. F. H. Tyler, "Signalling Developments on the Southern Region", IRSE Proceedings 1962,
  Appendix E. https://www.jonroma.net/media/signaling/articles/irse/Signalling%20Developments%20on%20the%20Southern%20Region.%20Tyler%2C%20J.%20F.%20H.%20IRSE%20Proceedings.%201962.pdf
  (read 2026-11-30; the figures used here were also extracted in
  [research-pricing-report-12](research-pricing-report-12.md) and
  [research-pricing-rows-12.csv](research-pricing-rows-12.csv)).
- D. S. Jewell, "Modern Level Crossing Protection", IRSE Proceedings 1965 (read 7 December 1965),
  paper and discussion. https://www.jonroma.net/media/signaling/articles/irse/Modern%20Level%20Crossing%20Protection.%20Jewell%2C%20D.%20S.%20IRSE%20Proceedings.%201965.pdf
  (read 2026-11-30 via a text-extraction reader; the quotations are from pp. 121-133).
- J. P. Loosemore, "Level Crossing Protection", IRSE Proceedings 1954 (read 12 January 1954).
  https://www.jonroma.net/media/signaling/articles/irse/Level%20Crossing%20Protection.%20Loosemore%2C%20Jack.%20IRSE%20Proceedings.%201954.pdf
  (read 2026-11-30; contains no British prices; used for the Warthill barrier description and
  the payback statements in the discussion).
- Arup for ORR, "Network Rail Materials Costs Benchmarking Study", August 2011, sections 3.7-3.8.
  https://www.orr.gov.uk/sites/default/files/om/benchmarking_2011_arup_report.pdf (as extracted
  in [research-pricing-rows-12.csv](research-pricing-rows-12.csv) rows 13-14).
- Avante International Technology, "Wireless / Passive IP-Balise", undated page, figures stated
  as 2019. https://www.avantetech.com/wireless-passive-ip-balise (read 2026-11-30).
- Rail Engineer, "Is ETCS affordable?", David Shirres, 19 June 2025.
  https://www.railengineer.co.uk/is-etcs-affordable/ (read 2026-11-30).
- The Railway Shop, "Electronic Track Signs" retail catalogue, prices read 2026-11-30.
  https://therailwayshop.co.uk/collections/electronic-signage
- Rail Engineer, "A new approach for level crossings", Paul Darlington, 13 February 2025.
  https://www.railengineer.co.uk/a-new-approach-for-level-crossings/ (read 2026-11-30; no
  prices; confirms the population of automatic half-barrier and gated crossings and the
  components of a modern crossing).
- European Commission, Directorate-General for Mobility and Transport, "ERTMS trackside
  deployment: analysis of cost drivers", 24 August 2026, DOI 10.2832/6844399.
  https://op.europa.eu/publication-detail/-/publication/a478c829-a02c-11f1-b25c-01aa75ed71a1
  (summary slides read 2026-11-30; the full PDF route failed).
- PA Consulting for Trafikverket, "Cost analysis and strategic actions for ERTMS implementation",
  2026. https://assets.paconsulting.com/assets/uploads/Cost-Analysis-ERTMS-Report-2026.pdf (read
  2026-11-30; on-board fitment costs only, no trackside unit prices).
- British Rail Research, "Conventional signalling cost breakdown (IM-SIG-014)", 1976, RSSB SPARK
  pb018930 (abstract only; the full report is login-gated).
- Price lists of 1909 and 1912 as recorded in
  [../infrastructure-cost-evidence.md](../infrastructure-cost-evidence.md) section 7 and
  [../prices-forum-fragments.md](../prices-forum-fragments.md), thread
  https://forum.simutrans.com/index.php?topic=6521.0 .
