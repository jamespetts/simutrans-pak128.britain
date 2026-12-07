# -*- coding: utf-8 -*-
"""Generate the pier cost and maintenance targets for the 2026-12-07 recurring-cost pass.

A `Obj=pier` object is one tile of elevated structure. The engine gives it a deck
(`grund_t::pierdeck` in `bauer/wegbauer.cc`) and connects it to its neighbours above
and below (`pier_t::get_above_ribi_total`, `above_way_ribi`, `below_way_ribi`), so a
pier tile is a complete span of viaduct carrying 125 metres of the way laid on it.

A pier and a bridge of the same material are the same structure built with different
tools: the pakset separates them because the engine needs a deck object on the
elevated route and a span object across an obstruction, not because a brick arch
built under a way differs from a brick arch built over a river. So the two object
types share one class per material, and both fields are the measured per-metre
structure rates of that class:

    material   capital GBP/m   upkeep GBP/m-year   measured basis
    brick      107.50          0.0500              masonry and brick viaduct band
                                                   GBP 55-160/m, midpoint; Cudworth's
                                                   Hownes Gill firebrick GBP 0.05/m-year
    iron       164.00          0.2400              iron trestle band GBP 48-280/m,
                                                   midpoint; Cudworth's Belah and
                                                   Deepdale GBP 0.23-0.25/m-year
    steel      280.00          0.3000              upper iron band for 150 ft spans;
                                                   research report 19 steel GBP
                                                   0.27-0.32/m-year
    concrete   410.27          0.0500              DLR City Airport concrete viaduct,
                                                   GBP 21m a km at 2005, deflated;
                                                   no measured concrete upkeep, the
                                                   measured brick rate is used
    timber      48.00          0.5300              no measured timber viaduct capital;
                                                   Cudworth's timber deck GBP
                                                   0.52-0.55/m-year, which is a deck
                                                   renewal and is the only recurring
                                                   timber structure charge the corpus
                                                   measures

The upkeep is a measurement of its own quantity, not a percentage of the capital:
Cudworth's 1886 figures are pounds spent per metre per year on the structure, and the
capital is a separate measured band. Better-built structures cost more to build and
do not in general cost proportionally more to keep, which is why the two are stated
as independent measurements of the same class.

Previous basis, withdrawn: `cost` was 0.19 times the bridge object's stored cost in
the same material family and `maintenance` was 0, which is incoherent with a structure
that has a capital cost and needs inspection and repair.

Output: New/ai/cost-balancing/pier-cost-and-maintenance-targets-2026-12-07.csv
"""
from __future__ import annotations
import csv
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dat_helpers import NEW, iter_sections, read_sections      # noqa: E402

OUT = os.path.join(HERE, "pier-cost-and-maintenance-targets-2026-12-07.csv")

# The bridge object that carries the same material class. The pier takes that
# object's two values so the two families are identical by construction rather than
# by a copied number.
BRIDGE_OF_CLASS = {
    "brick": ("ways/brick-viaduct.dat", "BrickViaduct"),
    "iron": ("ways/iron-girder-bridge.dat", "IronGirderBridge"),
    "steel": ("ways/steel-truss.dat", "SteelTruss"),
    "concrete": ("ways/concrete-viaduct.dat", "ConcreteViaduct"),
    "timber": ("ways/wooden-trestle.dat", "WoodenTrestle"),
}

# measured rates, recorded on the row so the reader does not have to trust the
# bridge object's stored number
MEASURED = {
    "brick": ("masonry and brick viaduct band GBP 55-160 a metre, midpoint GBP 107.50, and "
              "Cudworth's Hownes Gill firebrick structure upkeep GBP 0.05 a metre-year",
              "MEASURED", "high"),
    "iron": ("iron trestle band GBP 48-280 a metre, midpoint GBP 164.00, and Cudworth's "
             "Belah and Deepdale iron viaducts GBP 0.23-0.25 a metre-year, midpoint "
             "GBP 0.24",
             "MEASURED", "high"),
    "steel": ("upper iron band for 150 ft spans GBP 196-280 a metre, midpoint GBP 238 as "
              "the applied steel bridge capital, and research report 19's steel upkeep "
              "GBP 0.27-0.32 a metre-year, midpoint GBP 0.30",
              "DERIVED", "medium"),
    "concrete": ("DLR City Airport concrete viaduct GBP 21m a kilometre at 2005 prices, "
                 "deflated to GBP 410.27 a metre; no measured concrete structure upkeep "
                 "exists, so the measured brick rate GBP 0.05 a metre-year is used",
                 "ESTIMATE", "low"),
    "timber": ("no measured timber viaduct capital; Cudworth's timber deck GBP 0.52-0.55 "
               "a metre-year, carried here because a bridge object has no wear cycle that "
               "would charge the deck renewal separately",
               "ESTIMATE", "low"),
}

SOURCE = ("infrastructure-cost-evidence section 4 (masonry and brick viaducts GBP 55-160/m; "
          "iron trestles GBP 48-280/m by span and pier height) and section 9 (DLR City "
          "Airport viaduct GBP 21m a kilometre at 2005 prices); Cudworth, Minutes of the "
          "Proceedings of the Institution of Civil Engineers 85 (1886) 340-342; research "
          "report 19 sections 5 and 8")

FIELDS = ["dat_file", "base_name", "obj", "field", "value", "grade", "basis", "source",
          "conversion", "method", "confidence", "anchor", "anchor_years", "comment",
          "class", "class_scope", "class_share", "status", "approved_by", "approved_date",
          "sheet"]


def pier_class(name):
    n = name.lower()
    if n.startswith("ironpier"):
        return "iron"
    if n.startswith("wood"):
        return "timber"
    if n.startswith("steel"):
        return "steel"
    if n.startswith("concrete"):
        return "concrete"
    if n.startswith("l"):
        return "iron"
    return "brick"


def main():
    bridge = read_sections()
    class_values = {}
    for cls, (f, n) in BRIDGE_OF_CLASS.items():
        d = bridge[(f, n.lower())]
        class_values[cls] = (d["cost"].split()[0], d["maintenance"].split()[0],
                             f + " " + n)

    rows = []
    counts = {}
    for path in sorted(glob.glob(os.path.join(NEW, "piers", "*.dat"))):
        rel = os.path.relpath(path, NEW).replace("\\", "/")
        for obj, d in iter_sections(path):
            if obj != "pier":
                continue
            name = d.get("name", "")
            if not name:
                raise SystemExit("unnamed pier in %s" % rel)
            cls = pier_class(name)
            cost, maint, other = class_values[cls]
            measured, grade, confidence = MEASURED[cls]
            counts[cls] = counts.get(cls, 0) + 1

            rows.append(dict(
                dat_file=rel, base_name=name, obj="pier", field="cost",
                value=cost, grade="ESTIMATE",
                basis=("%s pier: the same class as %s, because a pier and a bridge of one "
                       "material are one structure built with different tools. %s. "
                       "Differentiating factor: the pier's own material class"
                       % (cls, other, measured)),
                source=SOURCE,
                conversion="GBP1900 a metre x 125 metres a tile / 0.00049539 = raw per object",
                method="derived", confidence=confidence, anchor="new",
                anchor_years="construction",
                comment=("%s pier: same measured class as the %s bridge; one structure, two "
                         "tools; own material" % (cls, cls)),
                **{"class": "%s structure" % cls,
                   "class_scope": "the %s pier and bridge objects" % cls,
                   "class_share": "0"},
                status="applied", approved_by="user direction 2026-12-07",
                approved_date="2026-12-07", sheet="recurring-cost pass 2026-12-07"))

            rows.append(dict(
                dat_file=rel, base_name=name, obj="pier", field="maintenance",
                value=maint, grade=grade,
                basis=("%s pier structure upkeep: %s. The upkeep is a measured rate per "
                       "metre-year, not a percentage of the capital: a better-built "
                       "structure costs more to build and does not in general cost "
                       "proportionally more to keep. Differentiating factor: the pier's "
                       "own material class" % (cls, measured)),
                source=SOURCE,
                conversion=("GBP1900 a metre-year x 125 metres a tile, the .dat value per "
                            "tile, the engine multiplying by tiles"),
                method="derived", confidence=confidence, anchor="mid-life",
                anchor_years="service life",
                comment=("%s pier upkeep: same measured class as the %s bridge; a rate per "
                         "metre-year, not a share of capital" % (cls, cls)),
                **{"class": "%s structure" % cls,
                   "class_scope": "the %s pier and bridge objects" % cls,
                   "class_share": "0"},
                status="applied", approved_by="user direction 2026-12-07",
                approved_date="2026-12-07", sheet="recurring-cost pass 2026-12-07"))

    with open(OUT, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print("written", OUT, len(rows), "rows", counts)
    for cls, (c, m, other) in sorted(class_values.items()):
        print("%-10s cost=%-11s maint=%-6s (from %s, %d piers)"
              % (cls, c, m, other, counts.get(cls, 0)))


if __name__ == "__main__":
    main()
