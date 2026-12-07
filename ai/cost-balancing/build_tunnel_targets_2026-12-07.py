# -*- coding: utf-8 -*-
"""Generate the tunnel maintenance targets for the 2026-12-07 recurring-cost pass.

Field quantity: a tunnel's `maintenance` is routine structure upkeep per
route-kilometre-year: lining inspection and repair, drainage, ventilation,
lighting and portal work. It excludes renewal (charged through the way's wear
cycle) and excludes the permanent way, which is a separate way object laid inside
the tunnel (`ways/tunnel-tracks.dat`).

The derivation is a multiple of the applied plain-line rate of the same waytype
for the same era band, from the measured relativity in
infrastructure-cost-evidence.md section 4 and research report 19 section 5. The
multiple is bounded 1.5-2.5 by the brief; the lining factor is a named
qualitative adjustment inside that band from research report 19 section 5.3
(1947 ICE "Tunnel Maintenance": brick spalls and is the most expensive lining to
repair; stone fails at the joints but its face survives; cast iron is
satisfactory for electrified lines; concrete has no British record).

Cross-check: Network Rail's 2023-24 tunnels line is GBP 22m over 327 km, i.e.
GBP 67.28 a metre-year, which at the 2023 infrastructure index of 8,670 is
GBP 776 a kilometre-year at 1900 prices, against the applied modern plain-line
rate of GBP 334. The aggregate is therefore 2.32 times plain line and *includes*
renewals, so a structure-only band of 1.5-2.5 times plain line is consistent
with the only measured tunnel figure.

Output: New/ai/cost-balancing/tunnel-maintenance-targets-2026-12-07.csv
"""
from __future__ import annotations
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tunnel-maintenance-targets-2026-12-07.csv")

# raw maintenance units per GBP1900 per kilometre-year (see conversion-chains.md)
RAW_PER_GBP_KM_YEAR = 1.0 / 0.09511464

# Applied plain-line rates (New/ways/*.dat after the 2026-12-07 way pass).
PLAIN = {
    "rail classic": 44.51,      # wrought_iron / wssr band, 42.2-48.0
    "rail modern": 334.04,      # cssr, 314-344
    "narrow gauge": 27.40,      # wssrN band, 25.4-29.4
    "canal": 33.86,             # canal, 1938 measured / 1900
    "macadam road": 9.99,       # macadam_road
    "urban road": 72.00,        # city_road
    "asphalt road": 68.96,      # hr-asphalt-road-heavy
    "maglev at grade": 192.04,  # Concrete_Maglev_Track
    "power line": 10.14,       # Powerline, from GBP 650 a km-year at 2015 prices, deflated
}

# Lining / condition factor inside the 1.5-2.5 band.
LINING = {
    "stone": 1.75,      # 1947 ICE: face survives; joints eaten out. Lower end.
    "brick": 2.25,      # spalling of the inner ring; "much the most expensive" repair.
    "concrete": 2.00,   # no British record; placed between stone and brick as an inference.
    "cast iron": 1.75,  # "satisfactory for electric lines"; bolts corrode only with steam.
    "wet brick": 2.50,  # Severn: Great Spring pumping; the top of the band, truncated here.
}

# name, dat file, waytype class, lining key, the era/role note
TUNNELS = [
    ("RailTunnelStone", "ways/tunnels.dat", "rail classic", "stone", 1829, 1916),
    ("RailTunnelBrick", "ways/tunnels.dat", "rail classic", "brick", 1848, 1959),
    ("severn-tunnel", "ways/tunnels.dat", "rail classic", "wet brick", 1873, 1954),
    ("RailTunnelConcrete", "ways/tunnels.dat", "rail classic", "concrete", 1954, 1997),
    ("LightRailTunnelConcrete", "ways/tunnels.dat", "rail modern", "concrete", 1980, None),
    ("SubSurfaceRailTunnelBrick", "ways/tunnels.dat", "rail classic", "brick", 1863, 1946),
    ("SubSurfaceRailTunnelConcrete", "ways/tunnels.dat", "rail classic", "concrete", 1946, None),
    ("Channel_Tunnel", "ways/tunnels.dat", "rail modern", "concrete", 1988, None),
    ("RailTunnelHighSpeed", "ways/tunnels.dat", "rail modern", "concrete", 2001, None),
    ("NarrowTunnelBrick", "ways/tunnels.dat", "narrow gauge", "brick", 1871, None),
    ("NarrowTunnelStone", "ways/tunnels.dat", "narrow gauge", "stone", 1832, 1871),
    ("CanalTunnel", "ways/tunnels.dat", "canal", "brick", 1770, None),
    ("CanalTunnelNarrow", "ways/tunnels.dat", "canal", "brick", 1773, None),
    ("RoadTunnelStone", "ways/tunnels.dat", "macadam road", "stone", 1750, 1940),
    ("RoadTunnelBrick", "ways/tunnels.dat", "urban road", "brick", 1900, None),
    ("RoadTunnelConcrete", "ways/tunnels.dat", "asphalt road", "concrete", 1960, None),
    ("MaglevTunnelConcrete", "ways/tunnels.dat", "maglev at grade", "concrete", 2004, None),
    ("MaglevTunnelEco", "ways/tunnels.dat", "maglev at grade", "concrete", 2004, None),
    ("LT_Tunnel", "ways/tube-tunnel.dat", "rail classic", "cast iron", 1890, None),
    ("LT_Tunnel_Fast", "ways/tube-tunnel.dat", "rail classic", "cast iron", 1965, None),
    ("PowerTunnel", "ways/Powerlines.dat", "power line", "concrete", 1950, None),
]

# RoadTunnelBrick carries the engine's only subsea section. The subsea part is the
# extra upkeep of a tunnel under water: continuous pumping and watertightness. It is
# expressed on the same driver as the difference between the wet-tunnel factor (2.5)
# and the dry brick factor (2.25), not as a share of `subsea_cost`.
SUBSEA = {"RoadTunnelBrick": (2.50 - 2.25, "urban road")}

SOURCE = ("Network Rail 2023-24 tunnels expenditure GBP 22m over 327 km (research "
          "report 19 section 5.1); Cudworth ICE 1886 viaduct relativities "
          "(infrastructure-cost-evidence section 4); 1947 ICE 'Tunnel Maintenance' "
          "lining behaviour (research report 19 section 5.3)")
CONVERSION = ("GBP1900 per route-km-year / 0.09511464 = raw per-tile maintenance; "
              "the .dat value is per tile and the engine multiplies by tiles")

rows = []
total_old = 0.0
total_new = 0.0
for name, dat_file, cls, lining, intro, retire in TUNNELS:
    plain = PLAIN[cls]
    factor = LINING[lining]
    gbp = plain * factor
    raw = round(gbp * RAW_PER_GBP_KM_YEAR)
    old_gbp = gbp
    basis = ("%s tunnel, %s, %g x the applied %s plain-line rate of GBP %.2f a km-year. "
             "The 1.5-2.5 band is the measured structure relativity; the %g factor is the "
             "lining adjustment inside it from the 1947 ICE record (%s)"
             % (lining, cls, factor, cls, plain, factor, lining))
    rows.append(dict(
        dat_file=dat_file, base_name=name, obj="tunnel", field="maintenance",
        value=str(raw), grade="DERIVED", basis=basis, source=SOURCE,
        conversion=CONVERSION, method="derived", confidence="medium",
        anchor="mid-life", anchor_years="service life",
        comment=("maintenance %.2f GBP/km-year = %g x plain line %.2f; lining %s; "
                 "structure only, the way inside is charged on ways/tunnel-tracks.dat"
                 % (gbp, factor, plain, lining)),
        **{"class": "%s tunnel upkeep" % cls,
           "class_scope": "%s tunnels lined in %s" % (cls, lining),
           "class_share": "0"},
        status="applied", approved_by="", approved_date="2026-12-07",
        sheet="recurring-cost pass 2026-12-07"))

# subsea rows
for name, (delta, cls) in SUBSEA.items():
    gbp = PLAIN[cls] * delta
    raw = round(gbp * RAW_PER_GBP_KM_YEAR)
    rows.append(dict(
        dat_file="ways/tunnels.dat", base_name=name, obj="tunnel",
        field="subsea_maintenance", value=str(raw), grade="DERIVED",
        basis=("subsea section extra: the difference between the wet-tunnel factor 2.5 and "
               "the dry brick factor 2.25, %g x the applied %s plain-line rate of GBP %.2f "
               "a km-year. The Severn Tunnel's Great Spring is the qualitative case: "
               "'many thousand pounds a year on pumping' (Grierson, ICE 1932), no published "
               "figure" % (delta, cls, PLAIN[cls])),
        source=("Severn Tunnel pumping, Grierson ICE 1932, quoted in research report 19 "
                "section 5.4; the wet-tunnel factor is the top of the measured band"),
        conversion=CONVERSION, method="derived", confidence="low",
        anchor="mid-life", anchor_years="service life",
        comment=("subsea extra %.2f GBP/km-year = 0.25 x plain line %.2f; pumping and "
                 "watertightness; structure only" % (gbp, PLAIN[cls])),
        **{"class": "subsea tunnel section", "class_scope": "the one subsea road tunnel",
           "class_share": "0"},
        status="applied", approved_by="", approved_date="2026-12-07",
        sheet="recurring-cost pass 2026-12-07"))

fields = ["dat_file", "base_name", "obj", "field", "value", "grade", "basis", "source",
          "conversion", "method", "confidence", "anchor", "anchor_years", "comment",
          "class", "class_scope", "class_share", "status", "approved_by", "approved_date",
          "sheet"]
with open(OUT, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    for r in rows:
        w.writerow(r)

print("written", OUT, len(rows), "rows")
print("%-30s%-14s%-11s%8s%8s%10s" % ("name", "class", "lining", "factor", "GBP/km-y", "raw"))
for (name, _, cls, lining, _, _), r in zip(TUNNELS, rows):
    print("%-30s%-14s%-11s%8.2f%8.2f%10s" %
          (name, cls, lining, LINING[lining], PLAIN[cls] * LINING[lining], r["value"]))
