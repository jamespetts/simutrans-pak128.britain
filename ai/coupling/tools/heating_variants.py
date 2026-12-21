"""Heating-fit variants of British Rail modernisation-plan diesel locomotives.

Shared definitions used by apply_heating_variants.py and build_classification.py.
Sources: New/ai/coupling/research-heating-variants-2026-12-21.md and
New/ai/coupling/research-auxiliaries-round-2.md.
"""

RESEARCH_DOC = "New/ai/coupling/research-heating-variants-2026-12-21.md"

# name -> base object name, file, heat categories, dates and fields.
VARIANTS = [
    dict(
        name="BR-Class47-3", base="BR-Class47", file="trains/br-cl47.dat",
        aux="", intro=(1964, 1), retire=(2000, 5), upgrade_only=False,
        weight=114,
        note=("Class 47/3: no train-heating equipment, built without a steam boiler or ETH "
              "alternator (RailwayCentre Class 47 table; Stratford 47 Group). Built 1964-1965; "
              "January 1964 taken as the start month because the month is not established. "
              "Upgradeable to 47/4 by user direction 2026-12-21. Weight 114 t (RailwayCentre; "
              "Stratford 47 Group gives 112 tons, left as an open conflict)."),
        source="New/ai/coupling/research-heating-variants-2026-12-21.md (RailwayCentre Class 47; Stratford 47 Group)",
    ),
    dict(
        name="BR-Class47-4", base="BR-Class47", file="trains/br-cl47.dat",
        aux="electric_supply", intro=(1972, 1), retire=(2000, 5), upgrade_only=False,
        weight=None,
        note=("Class 47/4: electric train heating (ETH index 66, Brush BL100-30 alternator), "
              "converted from 47/0 from 1972 and the first 20 built new with dual heat in "
              "1962-63; the single electric-heat object is dated from the 1972 conversion "
              "programme (month not established; January 1972). Purchasable new and upgradeable "
              "from 47/0 and 47/3 by user direction 2026-12-21. Weight inherits the existing "
              "base value 127.0 t; published 47/4 range 118-125 t is an open conflict."),
        source="New/ai/coupling/research-heating-variants-2026-12-21.md (RailwayCentre Class 47; Wikipedia Class 47; Accurascale/Rails Class 31 alternator)",
    ),
    dict(
        name="BR-Class47-8", base="BR-Class47", file="trains/br-cl47.dat",
        aux="electric_supply", intro=(1989, 1), retire=None, upgrade_only=True,
        weight=124, range=2019,
        note=("Class 47/8: extended-range ETH-fitted 47/4 conversion from 1989, upgrade only. "
              "Weight 124 t (RailwayCentre). Range 2019 km is DERIVED from the published long-range "
              "fuel capacity 1,295 imp gal against the base 850 imp gal and 1,325 km: "
              "1,295 / 850 x 1,325 = 2,018.7 km, rounded to 2,019 km (Cavalex; Wikipedia Class 47)."),
        source="New/ai/coupling/research-heating-variants-2026-12-21.md (Cavalex Class 47; RailwayCentre Class 47; Wikipedia Class 47)",
    ),
    dict(
        name="BR-Class31-4", base="BR-Class31-1", file="trains/br-cl31.dat",
        aux="electric_supply", intro=(1971, 1), retire=None, upgrade_only=True,
        weight=None, power_output_ratio=70,
        note=("Class 31/4: ETH conversion of the steam-heat Class 31/1 (31401-31424 in 1971-75, "
              "then 31425-31468 in 1983-85; first conversion 1971, January taken). Provides ETS "
              "only (15). Engine rating power=1097 kW remains the published 1,470 hp figure; the "
              "published 320 kW ETH alternator load is reflected in power_output_ratio=70, "
              "DERIVED as (1,097 - 320) / 1,097 = 70.8 per cent (Wikipedia Class 31; Accurascale "
              "states the 320 kW BL100-30 alternator and the trial two-thirds traction limit; "
              "[USER-DIRECTION:2026-12-21] that the haulage loss be reflected)."),
        source="New/ai/coupling/research-heating-variants-2026-12-21.md (Wikipedia Class 31; Accurascale; Rails of Sheffield; RCTS Class 31 SHG removals)",
    ),
    dict(
        name="BR-Class45-1", base="BR-Class45", file="trains/br-cl45.dat",
        aux="electric_supply", intro=(1973, 1), retire=None, upgrade_only=True,
        weight=135, no_multiple_working=True,
        note=("Class 45/1: ETH conversion of 50 Class 45/0 locomotives at Toton 1973-75 "
              "(45101-45150); steam boiler removed, ETH index 66, Brush BL100-30 Mk II "
              "alternator, no multiple working. Weight 135 t (RailwayCentre; RailPerf gives "
              "135.1 t against 138.2 t for 45/0; the existing base weight 136 is left unchanged)."),
        source="New/ai/coupling/research-heating-variants-2026-12-21.md (Wikipedia Class 45; RailwayCentre Class 45; RCTS)",
    ),
    dict(
        name="BR-Class37-4", base="BR-Class37", file="trains/br-cl37.dat",
        aux="electric_supply", intro=(1985, 1), retire=None, upgrade_only=True,
        weight=None, range=3680,
        note=("Class 37/4: ETH conversion of 31 Class 37/0 locomotives at Crewe 1985-86 "
              "(37401-37431), ETH index 30 with Brush BAH701 alternator. Range 3680 km is "
              "DERIVED from the published fuel-capacity increase 890 to 1,690 imp gal against "
              "the base 1,938 km: 1,690 / 890 x 1,938 = 3,680 km (RailwayCentre Class 37; "
              "Wikipedia Class 37). Speed and tractive effort retain the base values; the "
              "published CP7 regearing to 80 mph and 57,440 lbf are open conflicts."),
        source="New/ai/coupling/research-heating-variants-2026-12-21.md (Wikipedia Class 37; RailwayCentre Class 37; RCTS Class 37)",
    ),
    dict(
        name="BR-Class27-2", base="BR-Class27", file="trains/br-cl27.dat",
        aux="electric_supply", intro=(1974, 1), retire=None, upgrade_only=True,
        weight=None,
        note=("Class 27/2: ETH conversion of Class 27 with the steam boiler replaced by a "
              "separate Deutz auxiliary engine and alternator (120 kW per Wikipedia, 130 kW "
              "per RailwayCentre), 1973-76; traction power and weight unchanged. Provides ETS "
              "only (15). The 27/1 intermediate is not modelled; range keeps the existing "
              "2,087 km because the published 970 imp gal alternative conflicts with the "
              "pakset's 685 imp gal basis."),
        source="New/ai/coupling/research-heating-variants-2026-12-21.md (Wikipedia Class 27; RailwayCentre Class 27)",
    ),
]

# Exact upgrade lists for the base objects and variants. Any other upgrade[N] lines
# on these objects are removed and replaced with this ordered list.
UPGRADES = {
    "BR-Class47": ["BR-Class57", "BR-Class47-4"],
    "BR-Class47-3": ["BR-Class57", "BR-Class47-4"],
    "BR-Class47-4": ["BR-Class47-8"],
    "BR-Class47-8": [],
    "BR-Class31-1": ["BR-Class31-4"],
    "BR-Class31-4": [],
    "BR-Class45": ["BR-Class45-1"],
    "BR-Class45-1": [],
    "BR-Class37": ["BR-Class37-4"],
    "BR-Class37-4": [],
    "BR-Class27": ["BR-Class27-2"],
    "BR-Class27-2": [],
}

# Base objects whose heat declaration changes and whose names identify subclasses.
BASE_CHANGES = {
    "BR-Class47": dict(aux="steam_heat", note_suffix=" The base object is Class 47/0 (steam heat only); 47/3, 47/4 and 47/8 are separate objects [USER-DIRECTION:2026-12-21]."),
    "BR-Class45": dict(aux="steam_heat", note_suffix=" The base object is Class 45/0 (steam heat only); the ETH Class 45/1 is a separate upgrade-only object [USER-DIRECTION:2026-12-21]."),
    "BR-Class31-1": dict(aux="steam_heat", note_suffix=" The base object is Class 31/1 (steam heat); the ETH Class 31/4 is a separate upgrade-only object [USER-DIRECTION:2026-12-21]."),
    "BR-Class37": dict(aux="steam_heat", note_suffix=" The base object is Class 37/0 (steam heat); the ETH Class 37/4 is a separate upgrade-only object [USER-DIRECTION:2026-12-21]."),
    "BR-Class27": dict(aux="steam_heat", note_suffix=" The base object is Class 27/0 (steam heat); the ETH Class 27/2 is a separate upgrade-only object [USER-DIRECTION:2026-12-21]."),
}

# Partner-list expansion: every Constraint[Prev] list naming the base also names
# the variant (multiple-working classes). Class 45/1 is deliberately excluded
# because it was not fitted for multiple working.
PARTNER_ADDITIONS = {
    "BR-Class47": ["BR-Class47-3", "BR-Class47-4", "BR-Class47-8"],
    "BR-Class31-1": ["BR-Class31-4"],
    "BR-Class37": ["BR-Class37-4"],
    "BR-Class27": ["BR-Class27-2"],
}

DISPLAY_NAMES = {
    "BR-Class47": "BR Class 47/0",
    "BR-Class47-3": "BR Class 47/3",
    "BR-Class47-4": "BR Class 47/4",
    "BR-Class47-8": "BR Class 47/8",
    "BR-Class31-1": "BR Class 31/1",
    "BR-Class31-4": "BR Class 31/4",
    "BR-Class45": "BR Class 45/0",
    "BR-Class45-1": "BR Class 45/1",
    "BR-Class37": "BR Class 37/0",
    "BR-Class37-4": "BR Class 37/4",
    "BR-Class27": "BR Class 27/0",
    "BR-Class27-2": "BR Class 27/2",
}
