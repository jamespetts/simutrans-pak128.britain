---
status: draft
verified: New working tree, 2026-12-21 (diesel heating variant research; uncommitted)
---
# Research: heating-fit variants of modernisation-plan diesel locomotives

**Covers**: the British Rail modernisation-plan diesel locomotive classes in the pakset
that carried more than one train-heating fit over their lives, the subclass dates and
heat equipment, and the figures used for the heating variants applied on 2026-12-21.
Applied decisions and open questions are in
[coaching-constraint-and-heating-variants-2026-12-21](coaching-constraint-and-heating-variants-2026-12-21.md).
Terms: **ETH** and **ETS** mean electric train heating or electric train supply, coupling
category 15; **steam heat** is category 14; **no heat** means neither category. **Dual
heat** means a steam generator and an ETH supply. Sources were read on 2026-12-21; Wikipedia
pages are cited with the accessed old revision where recorded by the research subagent.

## Classes with multiple heat fits

| Class | Variants | Heat | Dates and conversion | Physical effect | Sources |
|---|---|---|---|---|---|
| Class 47 (Brush Type 4) | 47/0; 47/3; 47/4; 47/8 (extended range) | 47/0 steam; 47/3 none; 47/4 electric; 47/8 electric | 47/0 built 1962-65 (whole class 1962-68); 47/3 built 1964-65 without heating equipment; 47/4 first 20 built 1962-63 dual heat, D1960-D1961 1966/67 ETH, conversions from 47/0 1972-87; first 20 and conversions fitted for ETH (ETH index 66, Brush BL100-30 alternator); 47/8 programme from 1989, upgrade only. Weight 47/3 114 t (RailwayCentre; 112 tons Stratford), 47/4 range 118-125 t, 47/8 124 t; 47/8 long-range fuel tank 850 to 1,295 imp gal; range derived 2,019 km = 1,295/850 x 1,325 km. | [LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_47] [LITERATURE:https://web.archive.org/web/20130911101451/http://www.therailwaycentre.com/New%20Loco%20Tech%20Data/Class47.html] [LITERATURE:https://www.stratford47group.co.uk/html/Technical%20Specification.html] [LITERATURE:https://www.cavalexmodels.com/cavalex-class-47] |
| Class 31 (Brush Type 2) | 31/1 steam; 31/4 electric (31/0 pilot batch not added) | 31/1 steam (Spanner Mk I); 31/4 electric | 31/4 conversions from 31/1: 24 in 1971-75 (31401-31424), 44 in 1983-85 (31425-31468), two in 1987/88; ETH index 66, 320 kW Brush BL100-30 alternator; some early conversions retained the steam boiler then isolated/removed 1974-75. | Engine rating unchanged 1,470 hp / 1,097 kW; published ETH load 320 kW (alternator) or ~330 kW (index 66), Wikipedia says traction limited to about two thirds of non-ETH output with ETH supplied. Applied `power_output_ratio=70` derived as (1,097-320)/1,097 = 70.8%; the measured `power=1097` is retained. | [LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_31] [LITERATURE:https://www.accurascale.com/en-au/blogs/news/accurascale-2-brush-up-with-br-class-30-and-31-brush-2-in-00-4mm] [LITERATURE:https://railsofsheffield.com/blogs/news/accurascale-oo-gauge-class-31-diesel-locomotives] [LITERATURE:https://rcts.org.uk/features/diesel-dilemmas/steam-heat-generators/class-31/] [LITERATURE:https://web.archive.org/web/20120524222136/http://www.therailwaycentre.com/New%20Loco%20Tech%20Data/Class31.html] |
| Class 45 (Peak) | 45/0 steam; 45/1 electric | 45/0 steam; 45/1 electric | 45/0 built 1960-62; 45/1 conversion of 50 locos at Toton 1973-75 (45101-45150), ETH index 66, Brush BL100-30 Mk II alternator, boiler removed; no multiple working. | Traction ratings unchanged (2,500 bhp / 1,864 kW); weight 135 t for 45/1 versus 138 t/138.2 t (136 long tons) for 45/0; existing base weight 136 left unchanged; 45/1 uses 135 t. | [LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_45] [LITERATURE:https://web.archive.org/web/20120524093904/http://www.therailwaycentre.com/New%20Loco%20Tech%20Data/Class45.html] |
| Class 37 (English Electric Type 3) | 37/0 steam; 37/4 electric | 37/0 partial steam boilers; 37/4 electric | 37/0 built 1960-65, boilers fitted from new to D6700-D6938 and later some others, many built without; 37/4 conversion of 31 locos 1985-86 (37401-37431), ETH index 30, Brush BAH701 alternator; fuel capacity 890 to 1,690 imp gal. | Power 1,750 bhp / 1,304 kW unchanged; range derived 3,680 km = 1,690/890 x 1,938 km; published speed regeared to 80 mph with CP7 bogies and TE 57,440 lbf conflict with base 145 km/h and 247 kN, left as open conflict. | [LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_37] [LITERATURE:https://web.archive.org/web/20130926045130/http://www.therailwaycentre.com/New%20Loco%20Tech%20Data/Class37.html] [LITERATURE:https://rcts.org.uk/features/diesel-dilemmas/steam-heat-generators/class-37/] |
| Class 27 | 27/0 steam; 27/1; 27/2 electric | 27/0 steam; 27/2 electric (separate auxiliary engine and alternator) | 27/0 built 1961-62; 27/2 conversion 1973-76 with steam boiler replaced by a separate Deutz engine and alternator (120 kW per Wikipedia, 130 kW per RailwayCentre); 27/1 intermediate not modelled; traction power unchanged. | Power 932 kW/tractive effort unchanged; weight unchanged; range kept at 2,087 km because the published 970 imp gal fuel figure conflicts with the 685 imp gal pakset basis. | [LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_27] [LITERATURE:https://web.archive.org/web/20120524222111/http://www.therailwaycentre.com/New%20Loco%20Tech%20Data/Class27.html] |

## Classes checked and not given a heat variant

- Class 33: ETH from new (index 48), no steam boiler; 33/1 differs by push-pull equipment,
  not by heat type. [LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_33]
- Class 50: ETH from new (index 61) and dual brake; not a modernisation-plan class and one
  heat type only. Its current pakset row lacks `electric_supply`; recorded as an open
  correction in the applied record. [LITERATURE:https://en.wikipedia.org/wiki/British_Rail_Class_50]
- Classes 21, 24, 25, 26, 28, 29, 35, 40, 41, 42, 52 and 55: steam only or steam-boiler
  removals without an ETH subclass; no multiple heat-type variant. The RCTS steam-heat
  generator list and the research-auxiliaries round-2 family table cover the boiler fits.
  [LITERATURE:https://rcts.org.uk/features/diesel-dilemmas/steam-heat-generators/]
- Classes 15, 16, 17, 20 and 30: no train-heating equipment.

## Applied derived values

- Class 47/8 range 2,019 km: 1,295 / 850 x 1,325 = 2,018.7 km (Cavalex; existing base
  range comment states 1,325 km at 850 imp gal).
- Class 37/4 range 3,680 km: 1,690 / 890 x 1,938 = 3,680 km (Wikipedia/RailwayCentre fuel
  capacity; existing base range 1,938 km).
- Class 31/4 `power_output_ratio` 70: (1,097 - 320) / 1,097 = 70.8%, rounded to 70 per cent
  (Accurascale 320 kW alternator; Wikipedia two-thirds statement); published power 1,097 kW
  unchanged and the measured field is not overwritten.

## Open questions

- Exact starting months for the conversion programmes (January taken for 47/3 1964,
  47/4 1972, 47/8 1989, 31/4 1971, 45/1 1973, 37/4 1985 and 27/2 1974).
- Class 31 naming: the user direction calls the steam base 31/0; the historical 31/4
  conversions were from 31/1 and the pakset's existing object is `BR-Class31-1`. A separate
  31/0 pilot-batch object was not added.
- 47/4 dual heat and whether the first 20 new-build dual-heat locomotives and D1960-D1961
  need separate variants; 47/4 is modelled ETH-only from 1972.
- 47/3 to 47/4 upgrade link is a user-directed game-design exception; the published 47/4
  rebuilds were from 47/0, while 47/3 remained no-heat freight locomotives.
- Weight, speed, tractive-effort and fuel-capacity conflicts listed in the applied record;
  Class 47/4 weight in particular inherits the existing base value 127.0 t rather than a
  point inside the published 118-125 t range.
- Upgrade prices for the new variants and whether Class 50 should be corrected to provide
  ETS.
