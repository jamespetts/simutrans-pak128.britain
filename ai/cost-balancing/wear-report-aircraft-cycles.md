# Per-type aircraft maintenance limits

**Area:** the per-type C-check, D-check or equivalent heavy-check limit in flight hours (FH),
flight cycles (FC) and calendar time, and which limit binds first at a short, medium or long
sector. Evidence register: [wear-rows-aircraft-cycles.csv](wear-rows-aircraft-cycles.csv). This
report states what the sources say and changes no `.dat` value.

**Terms.** A **flight hour** is one hour in flight. A **flight cycle** is one flight, so cycles
equal takeoffs. A **C check** is a base check of systems and structures; a **D check** is the
deepest structural check, usually combined with the last C check of a cycle. A **heavy check** in
this report means whichever of C8 or D terminates the base-check cycle. A numbered check (C1, C4,
C8) is one base check in a cycle, the highest number being the heavy one. A **maintenance planning
document** (MPD) is the manufacturer's task list from which an operator builds its programme. An
**engine flight cycle** (EFC) is one engine flight, and **engine flight hours** (EFH) are hours run
by one engine. **Life-limited parts** (LLPs) are components with a mandatory cycle or hour life.

**Access.** `websearch` and the Exa API returned HTTP 402 (no credits) on the first attempt. The
Aircraft Commerce PDFs were located with DuckDuckGo's HTML endpoint, then downloaded directly and
read with PyMuPDF; page numbers are the printed page numbers. That endpoint stopped answering after
six queries, which is why the Embraer guides remain unread (section 6).

## 1. The families in the folder

`New/air/` holds 107 `.dat` files and 182 object names. The families are fewer than a general list
of British airline types would suggest: there is no A300, A310, A330, A340, A350, A380, 707, 747,
757, 767, 777 or 787, no VC10 and no Dash 8. The families present are the A318/A319/A320/A321; ATR
42 and 72; 737-100 to 737-900ER and MAX; 727-100; 247, 307 and 377; BAC One-Eleven; Trident; BAE 146
and ATP; Fokker F27 and F50; Embraer E-175, E-190 and ERJ-145; Douglas DC-2 to DC-7; Lockheed
Constellation, Starliner and L-188; Convair 880 and 990; Viscount, Vanguard, Viking and Britannia;
Comet 1 and Comet 4; Caravelle; Ambassador; and the light, regional and pre-1945 types.

## 2. The limits that were found

| Family | C check | Heavy check | Source |
|---|---|---|---|
| A320 family | 6,000 FH, 4,500 FC, 20 months; multiples to 48,000 FH, 18,000 FC, 80 months | C8/D at about 26,000 FH or nine years; 18,000 FC structural multiple; 144 months under Revision 28A | [LITERATURE:Aircraft Commerce Issue 44, pp.18-22] |
| ATR 42/72 | 1C 4,000 FH, 2C 8,000 FH, 4C 16,000 FH | C8 at about 34,700 FC, all groups due at 36,000 FC; zonal checks at 2, 4, 8 and 12 years | [LITERATURE:Aircraft Commerce Issue 49, pp.12-13] |
| 737-200 | 3,000 FH, cycle terminating at C7 | D check 20,000 FH, extended from 6,000 FH; supplemental structural inspection document (SSID) from 37,500 FC | [LITERATURE:Aircraft Commerce Issue 38, pp.11-13] |
| 737 Classic | 4,500 FH, 4,000 FC, 15 months (Air New Zealand Engineering Services); basic MPD 4,000 FH | C6/D at 85-90 months and 18,000-19,000 FH; MPD maximum 27,000 FH | [LITERATURE:Aircraft Commerce Issue 40, pp.14-15] |
| 737NG | 6,000 FH, 3,000 FC, 24 months (KLM 4,000 FC; Turkish 7,500 FH) | top structural group at 36,000 FC and 10 or 12 years | [LITERATURE:Aircraft Commerce Issue 70, pp.12-15] |
| Viscount 701 | check 4 at 3,000 FH | not stated | already in [wear-rows-ships-aircraft.csv](wear-rows-ships-aircraft.csv) |

The A320 heavy-check cycle limit is **18,000 FC**, the highest of the structural multiples 4,500,
9,000 and 18,000 FC. The existing 4,500 FC row is the C check itself.

The structural cycle limit converges at **36,000-37,500 FC** for the ATR (36,000), the 737NG
(36,000) and the 737-200 (37,500); the A320's 18,000 FC follows from its 4,500 FC structural
multiple.

## 3. Which limit binds first

Each type's hour limit and cycle limit meet at a particular number of FH per FC. On sectors that
give fewer FH per FC than that ratio, the cycle limit arrives first; on sectors that give more, the
hour limit arrives first.

| Family | Hour limit | Cycle limit | Tie ratio | Calendar limit |
|---|---|---|---|---|
| A320 | 6,000 FH | 4,500 FC | 1.33 FH/FC | 20 months |
| 737 Classic | 4,500 FH | 4,000 FC | 1.13 FH/FC | 15 months |
| 737NG | 6,000 FH | 3,000 FC | 2.00 FH/FC | 24 months |
| 737-200 | 20,000 FH | 37,500 FC (SSID) | 0.53 FH/FC | none stated |
| ATR 42/72 | 16,000 FH (C4) | 36,000 FC (C8) | 0.44 FH/FC | 12 years |

Against the brief's sectors:

- **Short sector, 500-1,000 km.** The A320 and 737 Classic are cycle-limited over most of this band:
  at 700-900 km a flight is about 1.0-1.3 FH, at or below the tie ratio. The 737NG is cycle-limited
  below about 1,400 km, so it is cycle-limited across the whole band. The ATR and 737-200 are
  hour-limited; their cycle thresholds are so high relative to their hour thresholds that only
  sectors under about 310-370 km would make cycles bind.
- **Medium sector, 1,500-3,000 km.** Every type is hour-limited. The A320 reaches 6,000 FH in 2.14
  years at 2,800 FH a year, against 2.43 years for 4,500 FC at 1,850 FC a year.
- **Long sector, 5,000 km and above.** Hour-limited for every type. The A320 family is not normally
  used at this range, but the arithmetic is the same.
- **Low utilisation.** The calendar limit binds when annual hours fall below the hour limit divided
  by the calendar interval in years: 3,600 FH a year for the A320 (6,000 FH over 20 months), 3,600
  FH for the 737 Classic (4,500 FH over 15 months), 3,000 FH for the 737NG (6,000 FH over 24
  months) and 1,333 FH for the ATR, below which the 12-year check arrives before the 16,000 FH C4
  check. Below those rates the aircraft is overhauled on the calendar with hours unused.

The 737 Classic is the clearest case: only about 3,000 FH of the 4,500 FH interval are used in the
15-month calendar period, so the calendar binds and the full cycle takes seven years rather than the
27,000 FH the MPD allows.

## 4. Engines

Engine shop visits are component events: the register records them with the component caveat in
`notes`, and they must not be used as the airframe overhaul:

- **PW120 series, ATR:** 4,500-5,500 EFH, equal to 7,500-8,000 EFC; the operator plans removal at
  8,100 EFC; five LLPs at 15,000 EFC and five at 30,000 EFC.
- **JT8D, 737-200:** 4,500-5,500 EFC, about 1.1 EFH per EFC; LLP replacement at 16,000-19,000 EFC.
- **CFM56-3, 737 Classic:** about 18,500 EFC at 2,000 EFC a year.
- **CFM56-5A, CFM56-7B and Dart:** already recorded; not repeated.

## 5. Rows added

43 rows: 19 `STATED`, 7 `DERIVED` and 17 `ESTIMATE` (the archetype estimates in section 8). By quantity: 26
`overhaul_interval_takeoffs`, 7 `overhaul_interval_years`, 5 `routine_interval_months` and 5
`event_sequence`. Three of the takeoff rows are engines.

## 6. What remains unavailable, and the route

Seventeen types have no published per-type interval and now carry an `ESTIMATE` in section 8: the Britannia,
Comet 4, One-Eleven, Trident, Vanguard, Ambassador, Caravelle, BAE 146 and ATP, Fokker F27 and F50,
the Embraer types, the Douglas piston family, the Lockheed piston family, the Boeing 247/307/377,
the Convair 880/990, the pre-1945 types and the light and regional types. For the British types the
route is an operator's engineering schedule in the BA/BEA archive, or the CAA BCAR/AD file; no
manufacturer maintenance planning document for these types is published online. For the Douglas and
Lockheed piston types the route is an operator's engineering schedule, or an AD giving a structural
cycle threshold.

The Embraer result is an access failure, not an absence of evidence: Aircraft Commerce Issues 64
(E-Jets) and 61 (ERJ-145) exist, and the guide index names them, but the PDF paths could not
be resolved after the search endpoint stopped answering. Two smaller gaps: no source gives the
A320's D-check FC threshold as a named limit (18,000 FC is the highest structural multiple, which
is the same event by another name), and the Comet 4 has no figure at all, so the Comet 1's
1,000-cycle pressurisation limit must not be transferred to it.

## 7. What this means for the engine fields

- **`max_takeoffs`.** The field can now carry a per-type cycle limit: A320 18,000; ATR 36,000;
  737NG 36,000; and, as a structural rather than a D-check limit, 737-200 37,500. The 737 Classic
  has no stated heavy-check FC limit, only the 4,000 FC C check.
- **`max_months_between_overhauls`.** The calendar limb is stated for four families: 20 months
  (A320 C), 15 months (737 Classic C), 24 months (737NG C), 144 months (A320 D and ATR zonal) and
  85-90 months (737 Classic D). These are game months only after the time model is applied.
- **`max_distance_between_overhauls`.** A flight-hour limit becomes a distance only by assuming a
  block speed. 6,000 FH at 700 km/h is 4.2m km, which is why the applied fleet-wide 4.2m km
  coincides with the A320 C check; a 1,700 FH piston check is 1.19m km at the same speed.
- **The two-event limit.** The engine has one overhaul event and cannot represent a C check
  followed by a D check. The register gives both; the `.dat` pass must choose one, and the C check
  is the better analogue.

## 8. Estimation system for the types without a measured cycle limit

The 17 types in section 6 now carry an `ESTIMATE` row. The system is the project's estimation
protocol applied to aircraft cycles:

1. **Classify by era and type.** A cycle limit is a structural property, so the archetype is the
   era and the structural family, not the operator or the route.
2. **Choose the nearest measured anchor.** Rung 2 where a contemporary type has a stated limit;
   rung 5 where only an earlier or dissimilar type exists.
3. **Apply the qualitative variances.** Pressurisation, structural design, era and duty. The
   direction is stated for each: earlier and lighter structures take a lower cycle limit; later
   damage-tolerant structures take a higher one; unpressurised and piston types are not
   cycle-limited in the same way.
4. **Record a range, a point and the rung.** A point without a range would overstate the
   precision.
5. **If the cycle limit is not the binding constraint, set `max_takeoffs = 0`.** The estimate is
   then "no cycle trigger"; the flight-hour and calendar fields carry the type.

### The archetype matrix

| Archetype | C-check FC | Structural FC | Anchor | Rung |
|---|---|---|---|---|
| First-generation jet, 1950s: Comet 4 | 2,000 (1,500-2,500) | 10,000 (8,000-12,000) | Comet 1 1,000 FC, strengthened airframe | 5 |
| Early jet, 1960s: One-Eleven, Trident, Caravelle, Convair 880/990 | 3,500 (3,000-4,000) | 25,000 (20,000-30,000) | 737-200 3,000 FH/37,500 FC SSID; 737 Classic 4,000 FC | 2 |
| Large turboprop, 1950s-60s: Britannia, Vanguard | 0 (FH-limited) | 25,000 (20,000-30,000) | ATR 42/72 36,000 FC structural, adjusted down | 2 |
| Regional jet/turboprop, 1980s-90s: BAE 146/ATP, Fokker F27/F50 | 3,500 (146 jet); 0 (ATP, F27/F50) | 36,000 | ATR 42/72 36,000 FC; 737 Classic 4,000 FC | 2 |
| Modern regional jet, 2000s: Embraer E-175/E-190/ERJ-145 | 3,500 (3,000-4,500) | 36,000 | 737NG 3,000 FC; A320 4,500 FC | 2 |
| Piston airliner, 1930s-50s: Ambassador, Douglas, Lockheed, Boeing 247/307/377 | 0 (FH-limited) | 0 (FH-limited) | 1957 BEA piston check, 1,700 FH | 5 |
| Pre-1945, unpressurised | 0 (FH-limited) | 0 (FH-limited) | No cycle anchor | 5 |
| Light and regional | 0 (FH-limited) | 0 (FH-limited) | No cycle anchor | 5 |

### The assignments and the direction

- **Comet 4: 2,000 FC.** The Comet 1's 1,000 is the measured first-generation limit; the Comet 4
  is a strengthened development, but not the same airframe. The estimate is an analogue, not a
  transfer. Direction: a later, strengthened Comet should have a higher cycle life; the size of the
  increase is uncertain.
- **One-Eleven, Trident, Caravelle, Convair 880/990: 3,500 FC.** These are 1960s jets; the
  737-200 (1968) and 737 Classic (1984) are the nearest measured types. The estimate is adjusted
  down 10-25 per cent from the 737 Classic for the earlier structure. Direction: a later, more
  damage-tolerant structure would move the estimate toward 4,000-4,500 FC.
- **Britannia, Vanguard: 25,000 FC structural.** The ATR's 36,000 FC is the modern turboprop
  anchor; the earlier large turboprops are adjusted down 20-30 per cent. Direction: a measured
  Britannia or Vanguard schedule would move it; the FH/calendar check likely binds first.
- **BAE 146: 3,500 FC; ATP, F27/F50: 0 or 36,000 FC structural.** The 146 is a jet and takes the
  737 Classic analogue; the turboprops have FH-based C checks, so the cycle limit is the
  structural 36,000 or no cycle trigger.
- **Embraer E-175/E-190/ERJ-145: 3,500 FC.** The 737NG (3,000 FC) and A320 (4,500 FC) bracket the
  estimate. Direction: a modern regional jet should sit inside that band; a measured Embraer MPD
  would settle it.
- **Ambassador, Douglas DC-2/3/4/6/7, Lockheed Constellation, Boeing 247/307/377: 0.** The 1957
  BEA piston check is 1,700 FH and no cycle limit; the piston types are flight-hour or calendar
  limited. Direction: an operator's piston-engine schedule or a CAA/FAA AD would give a structural
  cycle threshold if one exists.
- **Pre-1945 and light/regional: 0.** Unpressurised or light types; no cycle anchor; the
  flight-hour or calendar check binds.

The `max_takeoffs` proposals in `wear-proposals.csv` use the point values: 25,000 for the Britannia
and Vanguard; 2,000 for the Comet 4; 3,500 for the One-Eleven, Trident, Caravelle, Convair, BAE 146
and Embraer; 36,000 for the Fokker F27/F50; and 0 for the Ambassador, Douglas, Lockheed, Boeing
247/307/377, pre-1945 and light types. The 0 rows mean "no cycle trigger"; the flight-hour and
calendar fields carry those types.

## Sources

- Aircraft Commerce, "A320 family maintenance analysis & budget", Issue 44, Feb/Mar 2006.
  https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/A320%20FAMILY/ISSUE%2044-A320%20MTCE.pdf
- Aircraft Commerce, "ATR 42 & 72 maintenance analysis & budget", Issue 49, Dec 2006/Jan 2007.
  https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/ATR%2042%2072/ISSUE49_ATR42%2072GUIDE.pdf
- Aircraft Commerce, "737-200 maintenance analysis", Issue 38, Dec 2004/Jan 2005.
  https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/Aircraft%20guides/737-200/ISSUE%2038-7372%20GUIDE.pdf
- Aircraft Commerce, "737-300/-400/-500 maintenance analysis", Issue 40, Apr/May 2005.
  https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/737-300-400-500/ISSUE%2040-737C%20GUIDE.pdf
- Aircraft Commerce, "737NG maintenance analysis & budget", Issue 70, Jun/Jul 2010.
  https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/Aircraft%20guides/737NG-600-700-800-900/ISSUE70_737NG_GUIDE.pdf
