# Ship and aircraft overhaul intervals

**Area:** the interval between major surveys or checks, and the sequence of maintenance events, for
ships and aircraft. Evidence register: [wear-rows-ships-aircraft.csv](wear-rows-ships-aircraft.csv).
This report states what the sources say and changes no `.dat` value.

**Terms.** A **special survey** is the classification society's periodic complete examination of
hull and machinery, which renews a ship's class. An **annual survey** keeps the class in force
between special surveys. An **intermediate survey** replaces the second or third annual survey. A
**docking survey** examines the underwater hull in dry dock, on a slipway or in water. The aircraft
**A check**, **C check** and **D check** are lettered checks of increasing depth. An **engine flight
cycle** (EFC) is one engine flight, effectively one takeoff.

## 1. The ship cycle was four years, not five, for most of the pakset's period

Lloyd's Register's rule editions are digitised as a continuous run from 1850 to 1976.

| Edition | Period | Cycle stated | Reference |
|---|---|---|---|
| 1871-72 | 1872-1891 | Special survey every 4 years; after the first three (4, 8, 12 years) the full survey recurs every 8 | [LITERATURE:https://archive.org/details/HECRAR1872] p.82 |
| 1891-92 | 1892-1909 | Special surveys at 4, 8 and 12 years, then 4-yearly from the complete survey; 85A and under every 3 years | [LITERATURE:https://archive.org/details/HECRAR1892] pp.20-21 |
| 1909-10 | 1910-1929 | 4 years for 100A and 90A; 3 years for special-trade vessels | [LITERATURE:https://archive.org/details/HECRAR1910] pp.10-11 |
| 1929-30 | 1930-1947 | 4 years | [LITERATURE:https://archive.org/details/HECRAR1930] p.10 |
| 1948-49 | 1948-1975 | 4 years | [LITERATURE:https://archive.org/details/HECRAR1949] p.11 |
| 1976 | 1976-2004 | 4 years; 5 years only for ship-borne barges | [LITERATURE:https://archive.org/details/HECRAR1976] B805 |
| July 2007 | 2005-2026 | 5 years; 5 for inland craft from 2008 | [LITERATURE:https://archive.org/details/lloyds-register-rules-and-regulations-for-the-classification-of-ships-july-2007] 3.5.9 |

The four-year cycle holds for a century, 1872 to 1976. The five-year cycle is a late change falling
between the 1976 and 2005 editions; none was read. The pakset's five years for every era (the value
in its `.dat` files) is correct only for the modern period and is 25 per cent too long for 1872-1976.

Docking tightened in step. In 1948-49 every ship was examined in dry dock "at intervals of
approximately one year" [LITERATURE:https://archive.org/details/HECRAR1949 Section 1]. By 1969
docking was "desirable ... at intervals of about 12 months", maximum two years
[LITERATURE:https://archive.org/details/HECRAR1969 B802]. From 2007 there are two docking surveys
in each five-year period, no more than three years apart
[LITERATURE:https://archive.org/details/lloyds-register-rules-and-regulations-for-the-classification-of-ships-july-2007
3.5.3].

## 2. The event sequence, and the heavy event

From 1872 to 1947 there were three distinct special surveys. No. 1 and No. 2 were dockings with
increasing areas of ceiling (inner hull planking) opened; No. 3 was the complete survey and fell
every twelfth year (every eighth under the 1872 rule). Boilers had a separate annual survey;
machinery was examined at every special survey.

The 1948 edition dropped the numbered sequence: each special survey became a complete survey of
hull and machinery, graded by ship age and by whether it was the first or a later one. Two
subsidiary events appear: a "modified survey" of oil-engine machinery two years after the last
machinery special survey, and continuous survey of oil engines at a quarter of the requirements a
year.

## 3. Sailing ships

Classed wooden ships followed a different rule, because a wooden hull was classed for a term of years
rather than indefinitely. The 1872 rule requires an intermediate ("half-time") survey within four
years for ships classed for eight years or less, and within half the assigned term for longer
classes, so up to seven years for a fourteen-year class; the survey includes docking and a bottom
examination [LITERATURE:https://archive.org/details/HECRAR1872 Section 34]. The 1892 edition repeats
it for ships classed six to eight years [LITERATURE:https://archive.org/details/HECRAR1892 pp.16-17].
Classed iron and steel sailing ships were on the steamers' four-year cycle: the 1892 rules state
that steam ships are subject to the same periodical surveys as sailing vessels.

## 4. Aircraft: the check ladder by era

The 1957-58 BEA review gives the earliest measured ladder. "Check 4", the major check, was extended
to 1,700 hours on the piston Elizabethan and 3,000 hours on the turboprop Viscount 701; Dart engine
overhaul lives were raised to 1,250-1,600 hours
[LITERATURE:https://www.ludovicomosca.com/wp-content/uploads/2017/10/BEA-1957-1958.pdf p.399]. At
the Elizabethan's 1,696 hours a year the piston interval is about one year; at the Viscount's 2,383
hours the turboprop interval is 1.26 years; the Dart is 0.52-0.67 years.

The 2006 A320 guide gives the modern ladder: C-check tasks carry limits of 6,000 flight hours, 4,500
flight cycles or 20 months, but the check is achieved at about 4,200 hours (1.5 years) because
airlines can use only about eighteen of the twenty months; the heavy C8 or D check falls at 26,000
hours and about nine years, extended to 34,000 hours and twelve years under Revision 28A
[LITERATURE:https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/A320%20FAMILY/ISSUE%2044-A320%20MTCE.pdf
pp.21-22]. Qantas gives the C check at 18-24 months and the D check at six years, with engines
removed and landing gear overhauled; the 787 needs a D check every twelve years
[LITERATURE:https://news.qantas.com/roo-tales/2016/the-a-c-and-d-of-aircraft-maintenance].

Engine shop visits are measured in engine flight cycles: 8,000 for the CFM56-5A, 7,000-11,000 for
the -5B, and 11,000-20,000 for the -7B at 1,600-1,800 cycles a year
[LITERATURE:https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/General%20Articles/2021/134_MTCE_A.pdf
pp.23-26].

The applied six-check cycle matches the pre-Revision 28A A320 programme, in which six C checks
(C1-C6) ended with the heavy C6. Revision 28A, current from about 2005, has eight checks: six light
and two heavy (C4 and C8). The six-check cycle is therefore correct for one programme, not all.

## 5. The Comet 1 and `max_takeoffs`

The Comet 1 is the only measured case here of an airframe limit expressed in cycles. G-ALYP
failed on its 1,286th pressurised flight and G-ALYY on its 903rd; the FAA summary puts the limit at
approximately 1,000 flight cycles, and one pressurisation occurs per flight, so cycles equal takeoffs
(C.A.P. 127, as recorded in [research-pricing-report-40](research-pricing-report-40.md) §1.10). At
the measured BOAC mean sector of 1,790 km that is 1,790,000 km, the value applied to `dh-comet-1.dat`.

For every other aircraft the sources express intervals in flight hours or calendar months, and the
flight-cycle element is confined to structural tasks (4,500 cycles on the A320) and engine
life-limited parts. No source states an airframe overhaul in takeoffs, so the evidence supports
leaving `max_takeoffs` at 0 for all aircraft except the Comet 1.

## 6. Mean annual distance for ships

No measured annual distance or sea-days figure was found. The rules give intervals only; the Fourth
IMO GHG Study 2020 reports activity by ship type in figures rather than extractable text; Drewry's
*Ship Operating Costs* is paywalled. The applied 115,000 km a year remains an assumption, so 575,000
km carries two uncertainties: annual distance and cycle length.

## Rows added

30 rows: 17 ship and 13 aircraft.

| Quantity | Rows |
|---|---|
| `overhaul_interval_years` | 16 |
| `event_sequence` | 4 |
| `overhaul_interval_takeoffs` | 3 |
| `routine_interval_months` | 3 |
| `overhaul_interval_km` | 1 |
| `works_days` | 1 |
| `trigger_basis` | 1 |
| `mean_annual_km` | 1 (`UNAVAILABLE`) |

## Unavailable, and the route that remains

- **The year the ship cycle changed from four to five years.** Read Lloyd's Register editions between
  1977 and 2004, which are not in the archive.org run.
- **A measured ship annual distance.** Drewry OpCost days off-hire, a company report stating miles
  steamed, or EU MRV per-ship distance and hours at sea.
- **Piston-engine overhaul life before 1957, and any aircraft ladder before 1950.** The route is an
  airline engineering schedule in the BA archive or a CAA BCAR D-series file.
- **A special-trade or ferry survey record.** The 1910 three-year special-trade ladder is the nearest
  rule for coastal and ferry work, but no operator's record was read.

## What this means for the engine fields

- **`max_distance_between_overhauls`, ships.** 575,000 km is five years at 115,000 km a year. The
  evidence for 1872-1976 is four years, or 460,000 km at the same annual distance. If one value must
  serve every era, four years is the modal historical cycle.
- **`overhauls_before_max_cost`, ships.** For 1892-1947 the ladder is special surveys at 4, 8 and 12
  years, with the heavy complete survey at the twelfth: an interval of four years and the maximum at
  the third overhaul. From 1948 the special surveys are uniform and the heavy event disappears.
- **Aircraft.** The measured intervals are 1,700-6,000 flight hours and 2-12 years, not one 4.2m km
  figure for every type from 1919. A 1950s piston airliner's major check at 1,700 hours is under a
  third of a 6,000-hour C check. The kilometre value also depends on the assumed cruise speed:
  4,200,000 km equals 4,200 flight hours only at 1,000 km/h.
- **`max_takeoffs`.** The per-type cycle limits are in
  [wear-report-aircraft-cycles](wear-report-aircraft-cycles.md): A320 4,500 (C check) and 18,000
  (heavy structural), ATR 36,000, 737-200 37,500, 737 Classic 4,000, 737NG 3,000 (C check) and
  36,000 (top structural), Comet 1 1,000. The engine has one overhaul event, so the `.dat` pass
  must choose the C check or the heavy event for each type.
- **`overhaul_month_tenths`.** Real durations are recorded (routine docking 12 days, special survey
  with steel renewal 47 days, C check about 21 days, D check 21-42 days); converting them to game
  months needs the time model.
