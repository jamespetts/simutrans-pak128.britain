# Range research: steam locomotives

**Sector:** the 208 fuelled standard- and narrow-gauge steam locomotives in
`ai/temp/range-inventory-steam.csv` — rows with a non-empty `fuel_per_km`. The 52 rows without a
`fuel_per_km` are 46 locomotive tenders and 6 unpowered articulated parts; they are excluded.
Research date 2026-11-30. **Status:** draft.

Companion file: [range-steam-classes.csv](range-steam-classes.csv). The row-level source, page and
arithmetic for every class are in that table; this report records the method and the source groups.

## 1. Field and formula

`range` is the coal range at full bunker:

```
range_km = coal_capacity_tonnes x 1,000,000 / fuel_per_km_g_per_km
```

The value is a **coal** range only. The pakset records no tender water capacity, so no water range
can be derived, and no service interval is used. The anchor is `new`: a full bunker in new
condition. A capacity does not change over the overhaul cycle.

## 2. Population and classes

The inventory has 260 rows. **208 carry a `fuel_per_km`** and are the target; the other 52 (46
tenders and 6 unpowered middle/rear articulated units) are not fuelled vehicles and receive no range
or dwell. The class table has **206 rows** for the 208 locomotives: several variants of one physical
type share one class (the LBSCR A1/A1X, the LMR Planet passenger and goods, the GWR 517 and 850
rebuilds, the Fairlie and Manning-Wardle superheated pairs). For a tender engine the capacity is the
coal in its standard tender; it is recorded on the locomotive's class row, never on the tender
object.

`matching_rule` uses only `file=`, `name=`, `name_regex=`, `file_regex=` and `intro_year`
comparisons. Every rule is a whole-string name or file match, so each inventory row matches exactly
one class.

## 3. Result

**70 classes are `STATED`** from a named class capacity; **136 are `ESTIMATE`**, each tied to the
nearest measured class by duty, tank type, era and power, scaled by the square root of the power
ratio and bounded by the measured band. All 206 rows carry a coal capacity in tonnes, so every
range is capacity / `fuel_per_km`. The applied ranges run from 39 km to 753 km, median 295 km.

## 4. The 70 sourced classes

- **G. F. Bird, *The Locomotives of the Great Northern Railway 1847-1910* (1910)** — the GNR
  Stirling 8 ft single, G1, G2, G3 and H2 classes. Long tons converted at 1.01605 t.
- **Locobase, *The World of Steam Locomotives*** — the GNR 1321, Klondyke, D1 and K1; GER Belpaire
  Claud; GWR Churchward Star and 9400; LNWR Precedent, 17-inch coal engine, Experiment, Jubilee,
  George V and Claughton; Midland 1327, 25, 2601, 2631, 1000, 483, 1357 and 2736; LBSCR B1
  Gladstone, B2, B4, Belgravia, G, H1 and H2; LSWR L12; LMS Fowler 3P; Metropolitan C; LMR Planet
  and Planet Goods; Jenny Lind. Short tons converted at 0.907185 t, checked against the Locobase
  metric column.
- **LNWR Society class pages** (Wayback Machine) — Bloomer, Small Bloomer, Cauliflower, A Class,
  G1 Super D and Coal Tank. Long tons.
- **Wikipedia infoboxes** (`fuelcap`) — GNR C1; LNWR 19-inch express goods; LBSCR A1, C, C1, C2,
  D1, E1, E3, E5, I3 and L; LSWR 700, K10, L11, M7, S11 and T9; Midland 115 Spinner; LT&SR 1
  Class; SR Bulleid Leader. Long tons unless the infobox states otherwise.
- **SteamIndex, Midland page quoting Radford (1971)** — Midland 1738 and 2781.
- **Sekon, *The Evolution of the Steam Locomotive* (1899)** — SDR Locomotion.

The weakest sourced rows are the Metropolitan C (a SER Q figure), the Midland 25 (a Locobase column
that conflates the 25 class and the Spinner) and the LBSCR Belgravia; each is marked in the table.
The 70 rows were read on 2026-11-30; where the figure came from a search-index document extraction
rather than a direct page render, the row says so and carries reduced confidence.

## 5. The 136 estimates

Each estimate is a coal capacity, not a range. The class is tied to the nearest measured class in
the same duty group and tank/tender type within 25 years, chosen by power. Its capacity is the
anchor's capacity scaled by the square root of the class's power ratio to the anchor, clamped to
0.70-1.40 and bounded by the measured band. The row names the anchor, both powers, the factor and
the band. This gives 102 distinct capacities across the 136 estimates rather than one band value.
Narrow-gauge classes use a separate 0.04 t/kW relation anchored on the measured Garratt (4.09 t at
198 kW) and the small quarry tanks (9-20 kW), so a 9 kW tank gets 0.40 t and a 113 kW Garratt-like
engine gets 4.00 t. The groups still estimated:

- **Metropolitan/London Underground (5):** A, B, Burnett tank, E and F. Route: Robins, *The
  Metropolitan Railway* diagrams.
- **Narrow gauge (13).** Route: Ffestiniog Railway Trust drawings; Hunslet works drawings
  (NRM/Statfold); Beyer Peacock records for the Tasmanian K class.
- **Early locomotives (23, introduced by 1850).** Route: Lowe, *Locomotives of the Liverpool and
  Manchester Railway*; NRM tender drawings. Ahrons states weights, not capacities.
- **GNR remainder (12).** Bird 1910 was mined exhaustively; the rest need the RCTS GNR volume.
- **LNWR remainder (25).** The LNWR Society pages record "Coal Capacity" as unknown for these;
  route: Baxter, *British Locomotive Catalogue* 2A/2B tender diagrams.
- **Midland remainder (16).** Route: Summerson, *Midland Railway Locomotives* vols 1-4.
- **LBSCR remainder (24).** Route: Brighton works drawings (Bluebell Railway archive); RCTS LBSCR.
- **GWR remainder (9).** Route: RCTS GWR tank-engine volume; `gwr.org.uk` bunker types.
- **LT&SR remainder (4).** Route: Essery, *The London, Tilbury and Southend Railway and its
  Locomotives* (2001).
- **Other (5):** GER Claud (Locobase units anomalous), LYR Class 25, HR Jones Goods and the two
  LNER steam railmotors.

The narrow-gauge estimates rest on one measured class (the Garratt) plus the qualitative power
relation, so the 13 narrow-gauge rows are the weakest group in the table; the row-level bounds are
in the class table.

## Theory-of-mind audit

Re-read as a reader who has not seen the session: the field, the formula, the exclusion of tenders
and unpowered parts, the class rule, the source groups and the route for every remaining estimate
are stated. The 70 sourced classes are distinguished from the 136 estimates, and the row-level
source and page are in the class table.
