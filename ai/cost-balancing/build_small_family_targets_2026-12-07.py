# -*- coding: utf-8 -*-
"""Generate targets for the three small recurring-cost families of the 2026-12-07 pass.

Maglev guideway (4 live rows). The field is routine upkeep of the concrete guideway
per track-km-year. The published figures are percentages of the guideway structure
(Transrapid planning figure 0.08, CIGGT Los Angeles-Las Vegas 0.12, Volpe 1992 model
0.215, Morgantown PRT measured 0.008-0.031), and the pakset's guideway is structure
only, so the per-km rate is the driver. The values are restated as constants per
track-km-year derived from the published band's midpoint on the *class* guideway
capital of GBP 128,000 at grade and GBP 158,000 elevated (research report 59
section 3.2). They do not move when a guideway capital value is corrected.

Rail gates (2 rows). The field is routine upkeep of one lineside gate per
object-year: inspection, oiling, hinge and locking adjustment. The measured
component is the 1884 lever and locking maintenance of GBP 1.30-1.50 a year; the
gate leaf's own painting and repair is not measured and is recorded as unavailable.

Tram permanent way (7 rows). The field is routine upkeep per track-km-year. The
measured band is GBP 10-64 (Bradford GBP 10-23, Huddersfield GBP 31, Glasgow GBP 64)
and the band's driver is service intensity. The pakset records neither traffic nor
service intensity, and the previous per-lb differentiation reproduces the capital
slope, so the seven rows take one class value at the urban midpoint and the loss of
differentiation is recorded.

Output: New/ai/cost-balancing/small-family-targets-2026-12-07.csv
"""
from __future__ import annotations
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dat_helpers import NEW, read_sections              # noqa: E402

OUT = os.path.join(HERE, "small-family-targets-2026-12-07.csv")

RAW_WAY = 1.0 / 0.09511464          # way maintenance: GBP1900 a km-year per raw unit
RAW_OBJECT = 1.0 / (0.00099078 * 12)  # scaled object maintenance: GBP1900 a year

FIELDS = ["dat_file", "base_name", "obj", "field", "value", "grade", "basis", "source",
          "conversion", "method", "confidence", "anchor", "anchor_years", "comment",
          "class", "class_scope", "class_share", "status", "approved_by", "approved_date",
          "sheet"]

rows = []


def add(dat_file, name, value, grade, basis, source, conversion, confidence, comment,
        klass, scope, method="derived", obj="way"):
    rows.append(dict(
        dat_file=dat_file, base_name=name, obj=obj, field="maintenance",
        value=str(value), grade=grade, basis=basis, source=source, conversion=conversion,
        method=method, confidence=confidence, anchor="mid-life", anchor_years="service life",
        comment=comment, **{"class": klass, "class_scope": scope, "class_share": "0"},
        status="applied", approved_by="user direction 2026-12-07",
        approved_date="2026-12-07", sheet="recurring-cost pass 2026-12-07"))


# ---------------------------------------------------------------- maglev guideway
MAGLEV_SOURCE = ("research report 59 section 3.3: Transrapid planning figure cited 1994 "                 "(0.08 per cent), CIGGT Los Angeles-Las Vegas cited 1994 (0.12), Volpe "
                 "1992 model (0.215), Morgantown PRT measured 1987-1992 (0.008-0.031); "
                 "guideway capital from research report 59 section 3.2")
for name, capital in (("Concrete_Maglev_Track", 128000.0),
                      ("Economical_Concrete_Maglev_Track", 128000.0),
                      ("Concrete_Maglev_Track_Elevated", 158000.0),
                      ("Economical_Concrete_Maglev_Track_Elevated", 158000.0)):
    rate = capital * 0.0015
    raw = round(rate * RAW_WAY)
    add("ways/maglev_tracks.dat", name, raw, "ESTIMATE",
        ("the published guideway-upkeep band is 0.08-0.25 per cent of the structure a "
         "year; the class guideway capital is GBP %.0f a track-km, so the band's midpoint "
         "is GBP %.2f a track-km-year. The guideway is a homogeneous structure class and "
         "the published rate is per kilometre of guideway, so the per-km figure is the "
         "driver and the value is a constant per track-km-year" % (capital, rate)),
        MAGLEV_SOURCE,
        "GBP1900 a track-km-year / 0.09511464 = raw per tile",
        "low",
        ("guideway upkeep %.2f GBP a track-km-year; published planning rate 0.15 per cent "
         "of the GBP %.0f structure; constant per km, not a share of capital"
         % (rate, capital)),
        "maglev guideway", "the four live maglev guideway rows")

# ---------------------------------------------------------------- power line
# The applied 70 raw is GBP 6.66 a km-year against the corpus evidence of GBP 650 a
# km-year at 2015 prices, GBP 10.14 at 1900 (infrastructure-cost-evidence section 9).
# The power line is the plain-line reference for the power tunnel, so the tunnel follows.
POWER_LINE = 650.0 * 100.0 / 6411.0          # GBP1900 a km-year
add("ways/Powerlines.dat", "Powerline", round(POWER_LINE * RAW_WAY), "DERIVED",
    ("the measured 1959 275 kV rate and the 2015 cross-check: GBP 650 a kilometre-year at "
     "2015 prices, deflated at the 2015 infrastructure index of 6,411 = GBP %.2f at 1900. "
     "The applied 70 raw (GBP 6.66) contradicted this evidence in the same pass document"
     % POWER_LINE),
    ("infrastructure-cost-evidence section 9; maintenance-not-a-share-of-capital (power "
     "lines about GBP 650 a kilometre-year at 2015 prices, about GBP 10.1 at 1900)"),
    "GBP1900 a track-km-year / 0.09511464 = raw per tile",
    "medium",
    ("power line %.2f GBP a km-year; measured 1959 and 2015 series; constant per km-year, "
     "not a share of capital" % POWER_LINE),
    "power line", "the one power line way")

# ---------------------------------------------------------------- rail gates
for name, dat in (("Railgate", "ways/signals.dat"),
                  ("Railgate_narrow", "ways/signals-narrow.dat")):
    rate = 1.40          # measured 1884 lever and locking maintenance, GBP a year
    raw = round(rate * RAW_OBJECT)
    add(dat, name, raw, "DERIVED",
        ("one lineside gate per object-year: the measured 1884 cost of maintaining a lever "
         "and its locking is GBP 1.30-1.50 a year, midpoint GBP 1.40. The gate leaf's own "
         "painting and repair is not measured in the corpus and is recorded as unavailable, "
         "so the applied figure is the measured mechanism component only"),
        ("infrastructure-cost-evidence section 7 (interlocking and block apparatus GBP 27 "
         "a lever in 1873 with maintenance at 10 per cent a year; a lever GBP 1.3-1.5 a "
         "year to maintain in 1884); research report 16 section 5"),
        "GBP1900 a year x 84.1087 = raw per object-month",
        "medium",
        ("gate upkeep %.2f GBP an object-year; measured 1884 lever and locking rate; "
         "constant, not a share of capital; gate leaf upkeep unavailable" % rate),
        "lineside gate", "the two railway gate objects", obj="roadsign")

# ---------------------------------------------------------------- tram permanent way
TRAM_RATE = 47.50        # midpoint of the measured urban band GBP 31-64
raw = round(TRAM_RATE * RAW_WAY)
TRAM_SOURCE = ("research report 59 section 2.2 and maintenance-not-a-share-of-capital: the "
               "Ministry of Transport 1930-31 return, permanent-way maintenance and "
               "renewals out of revenue at 1.024d a car-mile, and the measured traffic "
               "band Bradford GBP 10-23, Huddersfield GBP 31, Glasgow GBP 64 a "
               "track-km-year, renewals excluded")
for name in ("TramTrack", "TramTrack-55lb", "TramTrack-75lb", "TramTrack-85lb",
             "TramTrack-92lb", "TramTrack-98lb", "TramTrackHeavy"):
    add("ways/tram_track.dat", name, raw, "ESTIMATE",
        ("one class value for tram permanent way: the measured urban band is GBP 31-64 a "
         "track-km-year (Huddersfield GBP 31, Glasgow GBP 64), midpoint GBP 47.50. The "
         "band's driver is service intensity, which the pakset does not record; the "
         "previous per-lb-ladder values reproduced the capital slope, so the seven rows "
         "take the class midpoint and the loss of rail-weight differentiation is recorded"),
        TRAM_SOURCE,
        "GBP1900 a track-km-year / 0.09511464 = raw per tile",
        "low",
        ("tram permanent way %.2f GBP a track-km-year; measured urban band 31-64; one "
         "class value, differentiation by rail weight withdrawn" % TRAM_RATE),
        "tram permanent way", "the seven live tram permanent-way rows")

with open(OUT, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=FIELDS)
    w.writeheader()
    for r in rows:
        w.writerow(r)
print("written", OUT, len(rows), "rows")
for r in rows:
    print("%-46s %-34s %s" % (r["dat_file"], r["base_name"], r["value"]))
