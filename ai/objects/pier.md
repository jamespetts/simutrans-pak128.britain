---
status: draft
verified: New ex-15 working tree, 2026-12-07; simutrans-extended ex-15 working tree, 2026-12-07
---
# Piers

**Covers**: `Obj=pier` objects in `New/piers/`: their engine role, fields, distinction between
deck-carrying piers and pure vertical support pillars, and their `cost` and `maintenance` rates.
Read before changing a pier value or adding a pier object.

## What a pier is

A pier is one tile of elevated structure placed beneath a normal way (`grund_t::pierdeck` in
`bauer/wegbauer.cc`). Connection masks (`above_way_ribi`, `below_way_ribi`, `low_waydeck`)
distinguish two structural roles across the 111 piers in `New/piers/`:

- **Deck-carrying piers (78 objects, `above_way_ribi != 0` or `low_waydeck = 1`):** carry a
  125 m viaduct span and deck (including the three heavy steel through-trusses with
  `low_waydeck=1`). The way laid on top carries the permanent way and charges its own
  `maintenance`; the pier carries the structure and deck.
- **Pure vertical support pillars (33 objects, `above_way_ribi = 0` and `low_waydeck = 0`):**
  stack underneath a deck-carrying pier to add vertical elevation. They carry zero deck area.

An elevated way (`New/ways/*-elevated.dat` and `New/ways/maglev_tracks.dat` `system_type=1`) is
a separate object type that bundles structure and way into one `Obj=way` descriptor using
`way_only_cost`. `[CODE simutrans-extended ex-15 working tree, 2026-12-07]`

## Unified structure classes with live bridges

A deck-carrying pier and a live bridge of the same material and load class represent the same
structure built with different tools and carry identical structure `cost` and `maintenance` per
metre. Pure vertical support pillars carry **25% of deck-pier capital** (Humber 1860s 25%
substructure share; Vieregg 1993 20.8% elevated pier share) and **20% of deck-pier upkeep**
(Cudworth 1886 showed height changes viaduct upkeep marginally: Belah 195 ft at GBP 0.25/m-yr
against Deepdale 158 ft at GBP 0.23/m-yr). Deckless timber columns (`woodpiles*`, `woodtrestle*`
with `above_way_ribi=0`) carry preservative and bracing upkeep only (GBP 0.060/m-yr) and exclude
timber-deck renewal.

Rates in GBP1900 per metre of structure (capital) and per metre-year (upkeep):

| Class | Role | Objects | Capital (GBP1900/m) | Upkeep (GBP1900/m-yr) | Measured basis |
|---|---|---:|---:|---:|---|
| Brick | Deck pier | 16 | 107.50 | 0.050 | Masonry/brick viaduct band midpoint; Cudworth Hownes Gill firebrick |
| Brick | Pure pillar | 10 | 27.00 | 0.010 | 25% capital / 20% upkeep of brick deck pier |
| Stone | Deck pier | 14 | 105.00 | 0.045 | Dressed masonry viaduct; Thorpe 1906 below brick |
| Stone | Aqueduct deck | 2 | 80.00 | 0.035 | Chirk 1801 (GBP 59/m) to Pontcysyllte 1805 (GBP 107/m) |
| Stone | Pure pillar | 9 | 26.00 | 0.009 | 25% capital / 20% upkeep of stone deck pier |
| Concrete | Deck pier | 21 | 145.00 | 0.110 | HS2 Thame Valley 2021–22 (GBP 23.8/m2 x 6 m); UK DTp BA 28/92 (GBP 0.0187/m2-yr x 6 m) |
| Concrete | Aqueduct deck | 3 | 100.00 | 0.075 | Narrow/barge concrete trough scaled by width ratio |
| Concrete | Pure pillar | 5 | 36.00 | 0.022 | 25% capital / 20% upkeep of concrete deck pier |
| Light iron (`L*`) | Deck pier (`max_weight=15`) | 8 | 115.00 | 0.200 | Light iron span aligned to `BeamBridge` (Maynard 1868) |
| Light iron (`L*`) | Pure pillar | 3 | 29.00 | 0.040 | 25% capital / 20% upkeep of light iron deck pier |
| Standard iron | Deck pier (`ironPier`, `irondiag1/2`) | 3 | 164.00 | 0.240 | Humber 1860s iron viaduct; Cudworth Belah/Deepdale |
| Standard iron | Pure pillar (`iron-postPier`) | 1 | 41.00 | 0.048 | 25% capital / 20% upkeep of standard iron deck pier |
| Heavy steel | Deck pier (`steel*heavy`, `low_waydeck=1`) | 3 | 280.00 | 0.300 | Upper 150 ft span band; steel maintenance band GBP 0.27–0.32/m-yr |
| Timber | Deck pier | 10 | 48.00 | 0.530 | Timber trestle capital; Cudworth deck renewal (`[USER-DIRECTION:2026-12-07]`) |
| Timber | Pure pillar | 5 | 12.00 | 0.060 | 25% capital; column bracing upkeep excluding deck renewal |

Target CSV and research archive:
[cost-balancing/piers-targets-2026-12-07.csv](../cost-balancing/piers-targets-2026-12-07.csv) and
[cost-balancing/research-bridges-piers-2026-12-07](../cost-balancing/research-bridges-piers-2026-12-07.md).

Every upkeep value is an independent rate per metre-year rather than a share of capital
([maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md)).

## Fields

| Field | Meaning |
|---|---|
| `cost` | Construction price of one pier tile (125 m of structure). Raw = GBP1900/m x 252,327.1 |
| `maintenance` | Structure upkeep per metre-year (timber deck piers include annualised periodic timber-deck renewal because `pier_writer.cc` writes no `wear_capacity`, `[USER-DIRECTION:2026-12-07]`). Raw = GBP1900/m-yr x 10,513.63 |
| `max_altitude` | Maximum height at which the pier may be built |
| `above_way_ribi`, `below_way_ribi`, `low_waydeck` | Connection masks that define deck-carrying piers and vertical stacking |
| `intro_year`, `retire_year` | Availability dates |

`level` is absent from `pier_writer.cc` and carries no meaning.
