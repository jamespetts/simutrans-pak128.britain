---
status: draft
verified: none
---
# Water maintenance composition: what a ship's annual repair account contained

**Covers**: measured and stated evidence on the composition of a ship's annual repair and
maintenance account — how much of it is running (routine) repairs, how much is surveys and
dry-docking, how much is renewals, and how much is major overhauls — for the six water classes of
the pakset; and what the pakset's 2-per-cent-of-capital annual maintenance rule therefore measures.
The question this report answers is whether that 2 per cent is an overhaul provision, a total
upkeep figure, or an overhaul plus an unmeasured routine element. Read with
[evidence-standards](../evidence-standards.md), [claim-tags](../claim-tags.md),
[source-composition](../vehicle-cost/source-composition.md),
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md),
[ship-maintenance](../vehicle-cost/ship-maintenance.md) and
[inland-boat-maintenance](../vehicle-cost/inland-boat-maintenance.md). This report is a research
record; it applies no value to any `.dat` file. The evidence register for this research is
[research-water-maintenance-composition-rows](research-water-maintenance-composition-rows.csv).

Compiled 2026-11-30. External search was unavailable for most of the session: the Exa web-search
backing returned HTTP 402 (credit limit) on every query, and several repositories rate-limited or
refused fetches. The access failures are listed in their own section. Every figure below was read
from a page fetched this session or is carried forward from a knowledge-base document that records
its own source; a figure carried forward names that document.

## Terms and field quantities

Definitions of the engine fields, quoted from the field register of
[evidence-standards](../evidence-standards.md) and from
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md):

- **`fixed_cost`** — "Monthly standing cost of the object itself. Raw cost per game month." For
  water vehicles the annual maintenance figure (called **A** in the decomposition documents) enters
  `fixed_cost` divided by twelve, minus the per-kilometre part where one is used. Motor ships carry
  a `runningcost` share; sailing craft and horses carry the whole figure in `fixed_cost`
  (standing rule 2 of [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md)).
- **`runningcost`** — "Per-kilometre cost of the object itself at the start of the overhaul cycle.
  Raw cost per km."
- **Overhaul fields** — `initial_overhaul_cost`, `max_overhaul_cost` and
  `overhauls_before_max_cost` price one heavy works event, charged when
  `km_since_last_overhaul` exceeds `max_distance_between_overhauls`; `overhaul_month_tenths` is
  the out-of-service time of that event. Water rows currently carry a five-year special-survey
  cycle at 2 to 5 per cent of capital ([maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md)
  "Overhaul values by class").
- **Combined Source Figure** (the envelope) — one published figure that covers several of those
  fields at once ([maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md) "Terms").
- **Continuous Head** (the head) — the part of the envelope left after the components charged
  through other fields are removed (same source).
- **Overhaul Provision** — the money per vessel-year set aside for the heavy works events, equal
  to the mean event cost divided by the interval in years (same source).
- **Routine Upkeep** — repairs, servicing, cleaning and inspection: the part the maintenance fields
  exist to carry ([source-composition](../vehicle-cost/source-composition.md) "Why the treatment is
  decided per source").
- **Renewals** — replacing the vehicle, charged in game through `cost` and `upgrade_price` (same
  source).
- **Refit**, in sailing-craft context — the periodic hull, rig and spar overhaul of a sailing
  vessel: re-caulking, re-masting, rigging and sail replacement, distinguished here from routine
  upkeep (blacking, paint, gear renewal between refits).
- **Special Survey** — the classification-society survey that renews the class certificate. The
  measured interval is four years from the Lloyd's rule books of 1872 to 2004 and five years from
  the July 2007 rules ([wear-ship-availability-research](wear-ship-availability-research.md) §4.1,
  read from the rule books).
- **Annual Overhaul and Refit** — the yearly month out of service that the 1913 liner estimate
  provides for; see source row S1 below.
- **1900 money** — the standard price year of this knowledge base; a figure "at 1900 money" is the
  nominal figure multiplied by the price index ratio to 1900.

Element vocabulary for a source figure, from [source-composition](../vehicle-cost/source-composition.md):
**CONTAINED** (the source's wording states the activity is inside the figure), **NOT CONTAINED**
(the source places it outside), **UNRECORDED** (no checked-out source states either way).

Classes, named as in [wear-ship-availability-research](wear-ship-availability-research.md) §3 and
grouped as the costing pass requires: **powered coastal** (`coastal-passenger-steamer`,
`coastal-cargo-steamer`, `tug`), **powered deep-sea** (`passenger-liner`, `deep-sea-cargo-steamer`,
`motor-cargo-ship`), **inland motor** (`narrowboat-steam`, `narrowboat-diesel`, `wide-barge-motor`,
`river-steamer`), **sailing inshore/coastal** (`wide-barge-sail`, `keel`, `wherry` and the skiff
wherries), **sailing deep-sea** (`sailing-vessel`: brig, schooner, clipper, windjammer,
East Indiaman, Blackwall frigate, dogger, fifie), **ferry/fast craft** (`diesel-ferry`,
`fast-craft`, `hovercraft`).

## The question restated

The pakset sets every water vehicle's annual maintenance A to 2 per cent of its capital
([cost-balancing-register](../cost-balancing-register.md), "Ships" row: "repair at 2 per cent of
capital"). The evidence behind that figure is Kirkaldy's 1913 estimate of an annual overhaul of
GBP 30,000 on a GBP 1,500,000 passenger liner. The knowledge-base documents disagree about what
the 2 per cent contains: [source-composition](../vehicle-cost/source-composition.md) records the
Kirkaldy line as overhaul alone and the water rule itself as unrecorded; the 1850 General Steam
Navigation Company repair bill is a repair bill of unstated composition; and the maintenance
workbook (`New/cost-balancing-maintenance.xlsx`, the workbook of
[source-composition](../vehicle-cost/source-composition.md)) deducts an overhaul provision from A,
leaving a continuous head. For sailing craft that deduction consumes A completely. This report
finds what the annual account contained, what sailing refits cost, and what the 2 per cent
measures.

Two shorthands used below: "report 15", "report 25", "report 40" and "report 56" mean
[research-pricing-report-15](research-pricing-report-15.md),
[research-pricing-report-25](research-pricing-report-25.md),
[research-pricing-report-40](research-pricing-report-40.md) and
[research-pricing-report-56](research-pricing-report-56.md); figure references of the form "F48"
are the numbered figure rows of [ship-maintenance](../vehicle-cost/ship-maintenance.md) and
[inland-boat-maintenance](../vehicle-cost/inland-boat-maintenance.md).

## Source table

One row per figure. "Figure as stated" preserves the source's own scope words.

| # | Year | Vessel / class | Figure as stated | Includes / excludes | Denominator | Source URL | Claim tag and grade |
|---|---|---|---|---|---|---|---|
| S1 | 1913 | 50,000-ton passenger liner, "costing £1,500,000 to build and equip" | "and annual overhaul … 30,000" (GBP). `[COMPUTED]` 30,000 / 1,500,000 = 2.00 per cent. The same estimate runs "a three weeks' itinerary for eleven months during the year, allowing one month for overhaul and refitting", then deducts "Allowing 5 per cent. on the capital invested £75,000 / and depreciation at 6 per cent. … 90,000 / and annual overhaul … 30,000 / £195,000" from a net earnings figure of "upwards of £250,000" | The annual overhaul-and-refit month only. NOT CONTAINED: running cost ("the cost of running" is a separate figure in the same estimate); depreciation (a separate 6 per cent line); the 5 per cent return on capital | Per vessel-year; denominator the stated build-and-equip cost | https://archive.org/details/britishshippingi0000kirk (Kirkaldy 1914, p. 211; full text read this session from the item's DjVu text) | `[LITERATURE:https://archive.org/details/britishshippingi0000kirk]` STATED (a *Times* article of June 1913, "apparently from inside knowledge", as quoted by Kirkaldy) |
| S2 | 1914 | Classed steamers | "There are three special surveys during the first twelve years of a ship's life, one every four years"; "All marine boilers, after being at work six years, must be surveyed at least once a year" | Survey regime; no money | Per ship-life | as S1, p. 239 | `[LITERATURE:https://archive.org/details/britishshippingi0000kirk]` STATED |
| S3 | 1850 | General Steam Navigation Company fleet, 44 vessels | "Repairs GBP 31,896". `[COMPUTED]` 31,896 / 44 = GBP 724.9 per vessel-year nominal; the GBP 788 in report 15 is the same figure in its 1900-money column (ratio 788 / 724.9 = 1.087) | Fleet repairs bill. Composition UNRECORDED: routine against dock work, surveys, renewals and overhauls are not separated in the recorded figure | Per vessel-year | Forrester 2006, carried forward from [research-pricing-report-15](research-pricing-report-15.md) §3.1; no URL and no full bibliographic reference are recorded there | `[LITERATURE: Forrester 2006 via research-pricing-report-15]` STATED (as recorded; the book itself was not read this session) |
| S4 | 1855 | GSN fleet | "Repairs GBP 57,771" = GBP 1,152 per vessel-year at 1900 money (report 15 column) | as S3 | Per vessel-year | as S3 | `[LITERATURE: Forrester 2006 via research-pricing-report-15]` STATED |
| S5 | 1860 | GSN fleet | "Repairs GBP 41,693" = GBP 938 per vessel-year at 1900 money (report 15 column) | as S3 | Per vessel-year | as S3 | `[LITERATURE: Forrester 2006 via research-pricing-report-15]` STATED |
| S6 | 1862 | Wooden or iron ship of 400-500 tons | "The actual cost per annum of sheathing a vessel of from 400 to 500 tons, may be set down … at not less than £120"; report 15 converts this to 0.25-0.31 GBP a gross ton at 1900 money | Metal sheathing and its renewal only: one routine component, not a whole upkeep figure | Per vessel-year | https://www.hslc.org.uk/wp-content/uploads/2017/08/14-6-Mercer.pdf (Mercer 1862, p. 86) | `[LITERATURE:https://www.hslc.org.uk/wp-content/uploads/2017/08/14-6-Mercer.pdf]` MEASURED (single component) |
| S7 | 1877 | Thames passenger steamer *Earl of Essex*, GBP 4,154 when new | Overhauled with new boilers and other repairs for GBP 1,100. `[COMPUTED]` 1,100 / 4,154 = 26.5 per cent of new | Heavy overhaul including boiler renewal | Per event; denominator new price | Peter Kay, LTSR vol 6 p. 486, carried forward from [research-pricing-report-40](research-pricing-report-40.md) §1.6 | `[LITERATURE: research-pricing-report-40 §1.6]` MEASURED (single event) |
| S8 | 1879 | Thames steamer *Sir Walter Raleigh* | Repairs GBP 2,840, described as "effectively an overhaul" | Major repair event; denominator unrecorded | Per event | as S7 | `[LITERATURE: research-pricing-report-40 §1.6]` STATED |
| S9 | 1924 | General cargo steamer, "after 20 years from construction" | Annual maintenance repairs "usually amount to 5% of the amount of original investment" | "maintenance repairs only, paid from a depreciation reserve; excludes depreciation itself, insurance and fuel". The author states "the actual figures are not sufficiently worked up at present to be offered here", so the 5 per cent is his working assumption | Per vessel-year; denominator original investment | Martin, "Economy of Ship Repairs", *Journal of the Society of Naval Architects of Japan* 35 (1924), p. 184, as recorded in [published-maintenance](../vehicle-cost/published-maintenance.md) §5. The J-STAGE URL recorded there returns HTTP 404 (see access failures) | `[LITERATURE:https://www.jstage.jst.go.jp/article/jjasnao1903/1924/35/1924_35_184/_pdf/-char/en]` STATED (surveyor's working figure, not a measured series) |
| S10 | 1924 | Ship under classification-society annual docking | "The annual docking for painting, etc., required by classification alone costs about $750.00" | Docking and painting required by class; excludes repairs found on survey | Per vessel-year | as S9 | `[LITERATURE:https://www.jstage.jst.go.jp/article/jjasnao1903/1924/35/1924_35_184/_pdf/-char/en]` STATED |
| S11 | c.1936-37 | First-class passenger ship | Composition of the maintenance account, in words: the hull "has to be completely painted at least three times a year"; "Periodically all the paint has to be taken off"; "Periodically, therefore, the ship has to be put into dry dock for cleaning. This is an expensive matter"; a British passenger ship "has to pass through her Board of Trade survey every year. This entails dry-docking … whatever is faulty is ruthlessly rejected and replaced before the ship is given her certificate"; "the special load-line survey once every four years … is carried out a little at a time every year"; machinery "constantly under survey … constant renewals demand skilled labour"; "Every time the engines are stopped for a few hours the opportunity is taken to … overhaul them as much as possible"; "According to shipyard labour law modernization counts as repair work". Money in the same article: dry dock rent "may amount to £150 or £200 a day"; funnel painting "may cost as much as £250 a year" | The clearest statement found of what an annual maintenance account contained: routine painting and machinery attention, periodic dry-docking for cleaning, survey-driven repairs and replacements, and modernisation booked as repair work | Per ship | "The Modern Ship's Maintenance", *Shipping Wonders of the World* (Amalgamated Press, c.1936-37), https://www.shippingwondersoftheworld.com/m/maintenance.html (read in full this session) | `[LITERATURE:https://www.shippingwondersoftheworld.com/m/maintenance.html]` STATED (trade part-work) |
| S12 | 1947 | Liberty ship, 7,176 gross tons | "Repairs and Maint. and Reserve 41,130" US dollars a year, built up as hull at $0.60 per unit + machinery at $2.70 per indicated horsepower + a machinery reserve at $1.50 per gross ton | Routine hull and machinery repairs and maintenance plus an explicit repair (machinery) reserve: the reserve is a provision, not necessarily spend | Per vessel-year | Long, *Tramp Shipping*, MIT B.S. thesis 1947, operating-cost schedules, http://hdl.handle.net/1721.1/107208 (item page read this session; the schedule text is carried forward from [published-maintenance](../vehicle-cost/published-maintenance.md) §5) | `[LITERATURE:http://hdl.handle.net/1721.1/107208]` STATED (thesis costing) |
| S13 | 1947 | C1-B cargo ship | "Repairs, Maintenance., Annual Overhaul, and Repair Reserve per Year … Total $44,000", itemised hull $23,080, machinery $10,800, machinery reserve $10,120. `[COMPUTED]` shares of the total: 52.5 / 24.5 / 23.0 per cent (23,080 / 44,000; 10,800 / 44,000; 10,120 / 44,000); the three line items sum to 44,000 | The head contains four named activities — routine hull work, routine machinery work, the annual overhaul, and a repair reserve (a renewals provision). The recorded schedule does not state which line item carries the annual overhaul | Per vessel-year | as S12 | `[LITERATURE:http://hdl.handle.net/1721.1/107208]` STATED (itemisation as recorded in [published-maintenance](../vehicle-cost/published-maintenance.md); the thesis PDF returned HTTP 429 on six attempts this session) |
| S14 | 2003 | Handysize bulker, 28,909 dwt sample, built 1985 | "Repairs & maintenance" US$77,155 a year; spares US$85,041; "Repairs & maintenance total" US$162,196; total operating costs US$1,198,647 excluding depreciation, fuel, port charges and cargo handling | R&M excludes spares, lubricants, stores, insurance, crew and management: each is a separate line in the same table | Per vessel-year | Moore Stephens OpCost 2004 database via Pocuca 2006, Table 4, https://traffic2.fpz.hr/index.php/PROMTT/article/download/2188/1066 (recorded in [ship-maintenance](../vehicle-cost/ship-maintenance.md) F1-F8) | `[LITERATURE:https://traffic2.fpz.hr/index.php/PROMTT/article/download/2188/1066]` MEASURED (survey database) |
| S15 | 1991-1998 | Tankers and bulk carriers, by size | Repairs and maintenance US$286-2,600 a day, 21-29 per cent of daily operating cost; the head "is composed of the running repairs and maintenance as well as of the docking repairs and maintenance" | States the composition of one head: routine plus docking repairs together | Per vessel-day | Drewry 1998b via World Maritime University dissertation, Table 10, https://commons.wmu.se/cgi/viewcontent.cgi?article=1386&context=all_dissertations (recorded in [ship-maintenance](../vehicle-cost/ship-maintenance.md) F14-F21, marked `[UNVERIFIED EXTRACTION]` there) | `[LITERATURE:https://commons.wmu.se/cgi/viewcontent.cgi?article=1386&context=all_dissertations]` STATED composition (extraction unverified) |
| S16 | 2016 | All types (costing method) | "take the total indicative cumulative cost of an intermediate survey and a dry docking and divide it by five to arrive at the annual cost" | The dry-docking and survey allowance is annualised as its own line and is separate from routine running repair ("excludes routine running repair") | Per year over a five-year cycle | Drewry, *Ship Operating Costs Annual Review and Forecast 2016-17*, Introduction, http://www.drewry.co.uk/AcuCustom/Sitename/DAM/006/Table%20of%20Contents%20Ship%20Operating%20Costs%202016-17.pdf (recorded in [ship-maintenance](../vehicle-cost/ship-maintenance.md) F26) | `[LITERATURE:http://www.drewry.co.uk/AcuCustom/Sitename/DAM/006/Table%20of%20Contents%20Ship%20Operating%20Costs%202016-17.pdf]` STATED method |
| S17 | c.1995-2020s | Double-hull tankers; Panamax newbuild | Minimum US$435,000 for drydock plus survey on an excellently maintained vessel, "typically several million dollars more" with steel renewal, against US$33.5-85m new: 0.5-1.3 per cent bare and about 3-9 per cent with repairs per five-year cycle; Hellenic Chamber of Shipping provision US$450,000 per scheduled repair period on a US$31m Panamax = 1.5 per cent excluding steel renewal | Survey and docking event cost; the "with repairs" range includes found steel work | Per event (five-year cycle); denominator new-build price | ICF Kaiser (1995) via US National Academies, *Double-Hull Tanker Legislation* App. J; Gratsos and Zachariadis (Hellenic Chamber of Shipping), both carried forward from [research-pricing-report-40](research-pricing-report-40.md) §1.5 | `[LITERATURE: research-pricing-report-40 §1.5]` MEASURED / STATED |
| S18 | 1898 | Norfolk wherry *Albion*, 22.78 gross register tons | Cost GBP 455 to build | New-build price; capital anchor for the wherry class (`[COMPUTED]` 455 / 22.78 = GBP 20.0 a gross ton) | Per vessel | https://en.wikipedia.org/wiki/Albion_(wherry), citing Martin Kirby, *Albion; the Story of the Norfolk Trading Wherry* (Norfolk Wherry Trust) | `[LITERATURE:https://en.wikipedia.org/wiki/Albion_(wherry)]` STATED (secondary) |
| S19 | 1906 | Thames sailing barge *Cambria*, 109 gross tons | GBP 1,895 to build (GBP 17.4 a gross ton) | New-build price; capital anchor for the Thames sailing barge class | Per vessel | carried forward from [research-pricing-report-25](research-pricing-report-25.md) and [research-pricing-report-56](research-pricing-report-56.md) | `[LITERATURE: research-pricing-report-25 and -56]` STATED |

### What the composition answers

Separated into the four heads the question names:

- **(a) Running (routine) repairs.** Present in every era. The modern survey separates them as
  their own line (S14: "Repairs & maintenance" against "spares"; S15 states the head contains
  "the running repairs and maintenance as well as … the docking repairs"; S16 keeps routine running
  repair outside the annualised docking allowance). The c.1936 description (S11) names the
  routine items: three hull paintings a year, periodic paint stripping, machinery attention at
  every stop, furniture repair. The Kirkaldy estimate (S1) charges running cost on the other side
  of its arithmetic from the annual overhaul, and the General Steam Navigation Company bills
  (S3-S5) are "repairs" bills whose composition is unrecorded. No source found states a money
  figure for routine repairs alone for any British vessel before 1947.
- **(b) Surveys and dry-docking.** Either a separate allowance (S16; S10: the class-required
  annual docking for painting "about $750.00"; S17 prices the survey-and-dock event) or inside the
  repairs head as an allowance (S15). The survey regime itself is measured: four-yearly special
  surveys from the Lloyd's rule books and from Kirkaldy (S2), five-yearly from 2007
  ([wear-ship-availability-research](wear-ship-availability-research.md) §4.1); the c.1936 account
  (S11) shows the annual Board of Trade survey with dry-docking and replacement of rejected items
  inside the year's upkeep, and the four-yearly load-line survey "carried out a little at a time
  every year".
- **(c) Renewals.** Where a reserve appears it is explicit and is a provision rather than spend:
  the "machinery reserve" of the 1947 costings (S12-S13). Martin's 5 per cent excludes
  depreciation "paid from a depreciation reserve" (S9), and the OpCost table excludes depreciation
  (S14). So the recorded ship figures exclude vehicle renewal by convention, except where a reserve
  line says otherwise.
- **(d) Major overhauls.** The 1913 liner provision (S1) is an annual event: one month in
  "overhaul and refitting", priced at 2.0 per cent of capital. The 1947 costing head names an
  "Annual Overhaul" line alongside routine repairs (S13). The c.1936 account (S11) notes that
  modernisation work was billed as repair work at shipyard repair rates, so a refit can sit inside
  a repairs figure. Single measured events exist for coastal steamers: S7 (26.5 per cent of new,
  with new boilers) and S8.

**The measured-series test.** The question asked for at least one measured series with annual
figures, vessel size or type, year, and capital or new-build price. No series meeting all four
criteria was found. The nearest are: the GSN fleet bills of 1850, 1855 and 1860 (S3-S5: annual,
fleet of 44 vessels, no capital denominator, composition unrecorded) and the Kirkaldy estimate
(S1: one year, vessel type and capital stated, composition stated as overhaul alone). The 1947
costings (S12-S13) itemise the composition for two named vessel types with annual figures, but the
construction cost of each vessel is not in the recorded schedules. The routes to a full series are
named in the open questions.

## Class table

"Measured annual upkeep" is money per vessel-year or a share of capital for routine work and its
envelope. "Measured overhaul/refit" is the event cost share and the interval, where measured.
"Implied routine head" is the annual upkeep less the annualised overhaul provision, which is the
continuous head the engine's `fixed_cost` must carry.

| Class | Members (share of the water waytype) | Measured annual upkeep | Measured overhaul / refit share and interval | Implied routine head | Confidence |
|---|---|---|---|---|---|
| Powered coastal | Coastal passenger steamers, coasters and puffers, tugs (9.3% + 4.2% + 2.3% = 15.8%) | GSN fleet repairs GBP 725 nominal (GBP 788 at 1900 money) a vessel-year in 1850, GBP 1,152 in 1855 and GBP 938 in 1860 (S3-S5): fleet averages of unrecorded composition for a mixed short-sea fleet | *Earl of Essex* overhaul with new boilers GBP 1,100 = 26.5 per cent of new (S7, 1877; the interval is unrecorded, and the event includes boiler renewal); Lloyd's four-year special survey (measured rule) | UNAVAILABLE. The GSN bills cannot be split between routine and overhaul | Low on the level; very low on any split |
| Powered deep-sea | Passenger liners, deep-sea cargo steamers, motor cargo ships (3.3% + 3.3% + 4.2% = 10.8%) | Overhaul-and-refit alone is 2.0 per cent of capital a year (S1, 1913, liner). Total repairs stated at 5 per cent of original investment a year (S9, 1924, general cargo steamer late in life, working assumption). Itemised annual account for the C1-B: hull 52.5% + machinery 24.5% + reserve 23.0% of US$44,000 (S13). Modern handysize: R&M US$77,155 + spares US$85,041 (S14) | Annual overhaul-and-refit month: 2.0 per cent of capital a year (S1, MEASURED content). Special survey: four years 1850-2004, five years from 2007 (rule books). Modern survey-and-dock with repairs: 3-9 per cent of new per five-year cycle = 0.6-1.8 per cent a year (S17) | At the 1900-1920 anchor: UNAVAILABLE (the anchor measures the overhaul alone). Derived band for 1920-1945: 3.0 per cent of capital a year (`[COMPUTED]` Martin 5 per cent less Kirkaldy 2 per cent) | Medium on what the 2 per cent contains; low on the routine head |
| Inland motor | Narrowboat steam and diesel, motor wide barges, river steamers (3.3% + 5.6% + 5.6% + 1.9% = 16.4%) | Modern pleasure narrowboat, 2020: GBP 600 "general maintenance" a year plus a GBP 250 blacking allowance (F48-F49); no historic figure for a working narrowboat or wide boat exists in the checked-out evidence ([inland-boat-maintenance](../vehicle-cost/inland-boat-maintenance.md) §4) | Modern: three-yearly docking with blacking and anodes GBP 700-4,000 (F50); Boat Safety Scheme examination GBP 150 every four years (F51). Historic interval UNAVAILABLE | The GBP 600 line is routine and the docking line is periodic, so the split exists in shape but not as shares of capital for working craft | Very low for the historic class (the measured figures are modern pleasure craft) |
| Sailing inshore/coastal | Thames sailing barges, Humber keels, Norfolk wherries, skiff wherries (2.3% + 2.8% + 6.0% + skiffs = 11.1% +) | None measured. Capital anchors exist: *Cambria* GBP 1,895 in 1906 (S19, GBP 17.4 a gross ton), *Albion* GBP 455 in 1898 (S18, GBP 20.0 a gross ton) | None measured. The workbook carries 5 per cent rising to 15 per cent of capital at five years (ESTIMATE, "Earl of Essex" as the analogue — a steam paddle vessel, not a barge); [wear-ship-availability-research](wear-ship-availability-research.md) §3 carries a two-year refit (ESTIMATE) | Under the current arithmetic the head is zero: mean refit (5 + 15) / 2 = 10 per cent of capital per event at five years = 2.0 per cent a year, which equals the whole A. That is an accounting artefact (see verdict), not evidence that barges had no routine upkeep | Very low: this is the weakest class. No measured refit cost or interval was found for any barge, keel or wherry |
| Sailing deep-sea | Brigs, schooners, clippers, windjammers, East Indiamen, Blackwall frigates, doggers, fifies (3.7%) | Sheathing GBP 120 a year on a 400-500-ton ship (S6, 1862) = 0.25-0.31 GBP a gross ton at 1900 money: one measured routine component. No total measured | None measured. Workbook: 3 per cent rising to 10 per cent of capital at five years (ESTIMATE). Named route: the barque account books at Royal Museums Greenwich, *ELEANOR DODSON* AMS/36 and *BURNS* MSS/77/063 | UNAVAILABLE. Martin's 5 per cent is a motor-ship figure and no source states that a hull, rig and spar refit is inside it ([source-composition](../vehicle-cost/source-composition.md), "Sailing refit provision" row) | Very low |
| Ferry/fast craft | Diesel ferries, fast craft, hovercraft (7.0% + 6.5% + 4.2% = 17.7%) | None found | Duration only: annual refit 21-28 days (ESTIMATE, [wear-ship-availability-research](wear-ship-availability-research.md) §5). Event cost share UNAVAILABLE | UNAVAILABLE | Very low; cost rows UNAVAILABLE |

## Verdict

**1. The 2 per cent is an overhaul provision.** The only anchor that measures a defined quantity is
Kirkaldy's liner estimate (S1). Read in its own schedule, the GBP 30,000 is the cost of the annual
"overhaul and refitting" month — one month out of service each year — deducted after the operating
result (the source's "cost of running" line) and beside the 6 per cent depreciation and the 5 per
cent return on capital. `[COMPUTED]` 30,000 / 1,500,000 = 2.00 per cent. The figure is therefore
an **overhaul-and-refit event provision measured as an annual rate**. It is not a total upkeep
figure, and it is not an overhaul plus a routine element: the routine element sits outside it in
the source's own arithmetic. The second level anchor, the GSN repair bills (S3-S5), is a repairs
account of unrecorded composition and cannot overturn that reading; report 15's band note, "1913
liner overhaul alone is 2.0 per cent; running repairs would add" ([research-pricing-report-15](research-pricing-report-15.md)
§3.2), already records the same interpretation. Grade for the reading: MEASURED from the source
passage. Grade for any routine level at the same anchor: UNAVAILABLE.

**2. Deducting an overhaul provision from A double-charges the overhaul.** A was set to 2 per cent
from a figure that measures the overhaul alone. If an overhaul provision is then subtracted from A
to leave a continuous head, the overhaul is charged once inside A and again through the overhaul
fields. The sailing rows show the artefact numerically. For sailing inshore and coastal craft the
workbook's refit runs 5 per cent rising to 15 per cent of capital at five years; the mean event is
(5 + 15) / 2 = 10 per cent of capital, so the provision is 10 / 5 = 2.0 per cent a year
(`[COMPUTED]`), which equals the whole A, and the head becomes zero. For sailing deep-sea craft
the refit runs 3 per cent rising to 10 per cent, mean 6.5 per cent per event, provision
6.5 / 5 = 1.3 per cent a year (`[COMPUTED]`), leaving a head of 0.7 per cent a year against an A
of 2 per cent. The zero head is an accounting result of charging the overhaul twice; it is not a
finding that sailing craft needed no routine upkeep.

**3. Recommended rates (proposals for the costing pass; nothing is applied here).**

| Class | Recommended A (annual upkeep, % of capital a year) | Recommended overhaul / refit | Grade and arithmetic |
|---|---|---|---|
| Powered deep-sea, 1900-1945 | **5.0** (band 2.0-5.0) | Event **10 per cent of capital at five years** (band 8-15): the five annual overhaul-and-refit months of the cycle plus the special survey, `[COMPUTED]` 5 × 2.0 per cent (S1). The interval is the measured special-survey cycle (four years before 2007, five after) | A is STATED (S9, Martin's repairs-only figure). The split is DERIVED: routine head 3.0 = 5.0 − 2.0 (`[COMPUTED]`), rung 3, low confidence — it combines a 1924 working assumption with a 1913 liner event. Alternative model: event 2-5 per cent at five years standing for the survey alone (current workbook), with A raised to 5.0 + 2.0 = 7.0 so the annual overhaul month sits in the head; not recommended, because a month of works time is event work |
| Powered coastal | **UNAVAILABLE** measured; the 2 per cent of the current rule stands only as the deep-sea anchor's overhaul provision carried across classes | *Earl of Essex* class event: 20-26 per cent of new at 15-20 years (S7: 26.5 per cent with new boilers; S8 corroborates the event shape). Classed cargo coasters: the four-year survey cycle as deep-sea | ESTIMATE, rung 5 where the paddle-steamer event is used for other coastal classes (an analogue needs recorded user direction). A measured coastal repair account would replace both |
| Inland motor | Absolute form preferred: **GBP 850 a year** for a 50-ft narrowboat at 2020 prices (F48-F49: GBP 600 general + GBP 250 blacking allowance), pleasure-craft caveat. Historic working craft: UNAVAILABLE | Three-yearly docking (F50) at the stated GBP 700-4,000; historic interval UNAVAILABLE | STATED (modern). The historic class keeps the 2-per-cent placeholder flagged ESTIMATE until the carrying-company ledgers are read |
| Sailing inshore/coastal | A must exceed the refit provision to carry any head: **A = 2.0 (refit provision) + routine**, routine UNAVAILABLE measured. A measured routine figure would come from barge owners' upkeep accounts (blacking, rigging, gear) | Keep 5 rising to 15 per cent of capital at five years as ESTIMATE, rung 5, or replace with a measured refit invoice | ESTIMATE. The current 2 per cent with the provision carved out of it is withdrawn as a double charge |
| Sailing deep-sea | Same structure: A = 1.3 (refit provision) + routine; the one measured routine component is sheathing at 0.25-0.31 GBP a gross ton a year (S6) on a 400-500-ton hull | Keep 3 rising to 10 per cent of capital at five years as ESTIMATE until the RMG barque accounts are read | ESTIMATE, rung 5 |
| Ferry/fast craft | UNAVAILABLE for money | Annual refit of 21-28 days (duration ESTIMATE); event cost share UNAVAILABLE | UNAVAILABLE |

**4. What would move each value, and in which direction.**

- **Powered deep-sea.** The P&O ships' cost and repair ledgers (Royal Museums Greenwich, P&O/5,
  1855-1859 and 1864-1941: per-voyage repair costs) or a Chamber of Shipping repair return would
  measure the routine head directly and would replace the 5-minus-2 derivation. If the routine
  head measures above 3 per cent of capital, A rises above 5; if below, A falls toward the 2 per
  cent floor. The MIT 1947 thesis PDF (http://hdl.handle.net/1721.1/107208) would show where the
  annual overhaul sits in its itemisation and give the construction cost of the C1-B and Liberty
  ships, turning S12-S13 into shares of capital.
- **Powered coastal.** A Clyde, Channel or Thames estuary operator's repair account would give the
  class A directly and would split the GSN-style bill. The *Earl of Essex* event share falls if a
  boiler-less overhaul price is found (the 26.5 per cent includes new boilers).
- **Inland motor.** The Grand Union Canal Carrying Company account books (Canal & River Trust
  BW58/3/1/7 and BW58/3/1/11) would replace the modern pleasure-craft figures with working-boat
  spend, almost certainly lowering the modern anchor in real terms and fixing the historic level.
- **Sailing inshore and deep-sea.** A measured refit invoice or account (RMG *ELEANOR DODSON*
  AMS/36, *BURNS* MSS/77/063; a barge yard's account; the Norfolk Wherry Trust records) fixes both
  the refit share and the interval, and hence the routine head by subtraction from a measured total.
  A larger refit share at a longer interval lowers the provision and raises the head; a shorter
  interval does the reverse.
- **Ferry and fast craft.** A ferry operator's refit cost (CalMac, Isle of Man Steam Packet) or a
  builder's refit price would create the first cost row for the class.

## Access failures this session (2026-11-30)

- **Exa web search: HTTP 402** ("credit limit") on every query. The normal discovery route was
  unavailable for the whole session; archive.org metadata search, HathiTrust search and direct
  fetches were used instead.
- **MIT DSpace thesis PDF: HTTP 429** on six attempts at
  https://dspace.mit.edu/bitstreams/fc771bf6-fc4e-40ed-924b-68815b7b750f/download (the item page
  http://hdl.handle.net/1721.1/107208 loads and names this bitstream "27758423-MIT.pdf").
- **Google Books API: HTTP 429** on four attempts (Forrester GSN search, barge repair-cost search).
- **J-STAGE Martin 1924 URL: HTTP 404.** The URL recorded in
  [published-maintenance](../vehicle-cost/published-maintenance.md) and
  [source-composition](../vehicle-cost/source-composition.md) is dead; the paper's current location
  is unknown.
- **archives.rmg.co.uk** (the Royal Museums Greenwich archive catalogue, for AMS/36 and MSS/77/063):
  transport error on two attempts. **norfolkwherrytrust.org.uk**: transport error.
  **gracesguide.co.uk**: transport error.
- **archive.org lending-item access**: the full-text search endpoint `ia-fts.archive.org` gave a
  transport error and `fulltext/inside.php` returned HTTP 403 for lending items; the barge books
  found (identifiers `downtopslstoryof0000benh` (Benham, *Down tops'l*, 1951),
  `spritsailbargeso0000unse` (March, *Spritsail barges of Thames and Medway*),
  `sailingbarges0000carr` (Carr, *Sailing barges*), `fairwindforlondo0000kemp` (Kemp, *A Fair Wind
  for London*), `sailingbarges0000haze`) can be borrowed but their text was not readable here.

## Open questions

1. Where do running repairs sit in the Kirkaldy estimate (S1): inside the "cost of running" line or
   inside the GBP 30,000? The passage places the overhaul separately and quotes the running cost as
   its own figure; the position of running repairs is unrecorded. The P&O ships' cost and repair
   ledgers (RMG P&O/5) would settle the composition of a liner's annual account year by year.
2. What does the GSN repairs bill (S3-S5) contain — routine work, dock bills, survey repairs,
   renewals? And what was the fleet's capital value, to express the bill as a share? Forrester 2006
   is cited in [research-pricing-report-15](research-pricing-report-15.md) without a full
   bibliographic reference; closing that citation is the first step.
3. In the 1947 MIT costing (S13), which line item carries the "Annual Overhaul" named in the head:
   the hull figure, the machinery figure, or the machinery reserve? And what were the C1-B and
   Liberty construction costs, to convert the schedules to shares of capital? The PDF route is in
   the access-failures list.
4. What did a Thames sailing barge, Humber keel or Norfolk wherry refit cost as a share of the
   vessel's price, and how often was it done? No measured figure exists in the checked-out
   evidence. The routes: the barge books listed in the access failures; a barge yard's account
   (Cook's Yard, Maldon, or a Thames yard); the Norfolk Wherry Trust's *Albion* records; the
   Society for Sailing Barge Research archive.
5. Does Martin's 5 per cent (S9) include the class-required annual docking (S10) and dry-dock
   rent? The paper's own scope words exclude depreciation, insurance and fuel but do not place the
   docking.
6. Ferry and fast-craft upkeep: no cost figure of any kind was found. A ferry operator's refit
   price or maintenance contract is the route.
7. The overhaul interval for the pakset's ship rows: the measured rule books and Kirkaldy (S2)
   give four years to 2004 and five years from 2007, while the workbook's ship overhaul row uses
   five years throughout. Which interval each era's rows carry should be settled at the pass.

## Target-row-style summary

For a later costing pass. `value` is expressed as a share of the row's own `cost` (capital) per
year or per event, or as an absolute sum where stated; `conversion` says how the research quantity
becomes the engine field. `anchor` is the life stage the figure represents
([evidence-standards](../evidence-standards.md) "Interpolation, extrapolation and inheritance").

| class | field | value | grade | basis | source | conversion | method | confidence | anchor | comment |
|---|---|---|---|---|---|---|---|---|---|---|
| powered deep-sea | `fixed_cost` | A = 5% of capital/yr; continuous head 3% | STATED (level), DERIVED (split) | Martin's repairs-only 5% of original investment a year, less the measured overhaul provision of 2% | Martin 1924 p. 184 (S9); Kirkaldy 1914 p. 211 (S1) | `fixed_cost` = (A − overhaul provision) ÷ 12 raw per game month, at the row's own capital | derived | low | mid-life (Martin states "after 20 years from construction"); the 2% element is a near-new liner | Rung 3. Combines a 1924 working assumption with a 1913 event; a P&O repair ledger replaces both |
| powered deep-sea | `max_distance_between_overhauls` | 5 yr (= 575,000 km at the 115,000 km/yr ship estimate); 4 yr before 2007 | STATED (rule) | Lloyd's special-survey interval; Kirkaldy "one every four years" | Lloyd's rule books via wear-ship-availability-research §4.1; S2 | interval years × mean annual distance | measured | high (rule), medium (km conversion) | not age-specific | The engine triggers on distance; the 115,000 km/yr duty is an ESTIMATE |
| powered deep-sea | `initial_overhaul_cost`, `max_overhaul_cost` | mean 10% of capital per event (band 8-15) | DERIVED | 5 × the measured annual overhaul-and-refit of 2% of capital: five annual refit months and the special survey in one five-year event | S1; S17 corroborates 3-9% with repairs per five-year cycle | event share × the row's `cost` | derived | low | fleet average (1913 estimate) | Alternative model: 2-5% at 5 yr (survey only) with A raised to 7%; the two models charge the same total |
| powered coastal | `fixed_cost` | UNAVAILABLE | UNAVAILABLE | GSN fleet bills are unsplit and have no capital denominator; no coastal operator's repair account was found | S3-S5 | — | — | — | — | Routes: Forrester 2006 composition; a Clyde/Channel operator's account |
| powered coastal | `initial_overhaul_cost`, `max_overhaul_cost` | 20-26% of new at 15-20 yr (single event) | ESTIMATE | *Earl of Essex* GBP 1,100 = 26.5% of GBP 4,154 new, with new boilers | S7; S8 corroborates | event share × `cost` | estimated | very low | end-of-life (the event included boiler renewal) | Rung 5 analogue for other coastal classes; applying it beyond the paddle-steamer class needs recorded user direction |
| inland motor | `fixed_cost` | GBP 850/yr at 2020 prices (GBP 600 general + GBP 250 blacking allowance); historic UNAVAILABLE | STATED (modern) | IWA and Canal Junction figures F48-F50, pleasure craft | [inland-boat-maintenance](../vehicle-cost/inland-boat-maintenance.md) | absolute annual ÷ 12 into `fixed_cost`, money-converted at the pass | stated | very low for working craft | modern | Class caveat: the measured figures are 2020 pleasure narrowboats |
| inland motor | overhaul event | GBP 700-4,000 per three-year docking (2020); historic UNAVAILABLE | STATED (modern) | F50 | same | event cost at the row's interval | stated | very low | modern | Historic interval UNAVAILABLE |
| sailing inshore/coastal | `fixed_cost` | routine head UNAVAILABLE; A must be 2% (refit provision) + routine | UNAVAILABLE | No measured routine upkeep for barges, keels or wherries; capital anchors S18-S19 | S18, S19 | — | — | — | — | The current "A = 2% with the refit provision carved out of it" leaves a zero head and is a double charge |
| sailing inshore/coastal | `initial_overhaul_cost`, `max_overhaul_cost` | 5% -> 15% of capital at 5 yr (mean provision 2%/yr) | ESTIMATE (rung 5) | Hull, rig and spar refit; "Earl of Essex" 26.5% at about 18 years as the only measured overhaul analogue | maintenance-decomposition overhaul table; S7 | event share × `cost` | estimated | very low | fleet average | A measured refit invoice replaces this row entirely |
| sailing deep-sea | `fixed_cost` | UNAVAILABLE; one measured routine component: sheathing 0.25-0.31 GBP/gt/yr (1862) | UNAVAILABLE (component MEASURED) | No measured total for any sailing class; Martin's 5% is a motor-ship figure and no source states a rig refit is inside it | S6; S9 | — | — | — | mid-life (component) | RMG *ELEANOR DODSON* AMS/36 and *BURNS* MSS/77/063 would replace the row |
| sailing deep-sea | `initial_overhaul_cost`, `max_overhaul_cost` | 3% -> 10% of capital at 5 yr (mean provision 1.3%/yr) | ESTIMATE (rung 5) | Classed sailing vessels surveyed like motor ships minus the machinery share | maintenance-decomposition overhaul table | event share × `cost` | estimated | very low | fleet average | As above |
| ferry/fast craft | `fixed_cost`, overhaul fields | UNAVAILABLE | UNAVAILABLE | No cost figure found for ferries, fast craft or hovercraft; only refit durations (21-28 days) are estimated | wear-ship-availability-research §5 | — | — | — | — | Routes: CalMac or Isle of Man Steam Packet refit costs; a builder's refit price |

## Register

The 20-column evidence register for this research is
[research-water-maintenance-composition-rows](research-water-maintenance-composition-rows.csv),
using the column schema of [wear-rows-availability](wear-rows-availability.csv). Its `quantity`
column names the maintenance-composition quantities defined in the Terms section
(`annual_upkeep_pct_capital`, `annual_upkeep_money_vessel_year`, `routine_head_pct_capital`,
`overhaul_event_pct_capital`, `overhaul_event_money`, `overhaul_interval_years`,
`composition_share_pct`, `newbuild_price_money_vessel`), which extend the wear-research quantity
list; its `unit` column adds `GBP`, `USD` and `text` for money and unpriced rows. Every other
column follows that schema unchanged.
