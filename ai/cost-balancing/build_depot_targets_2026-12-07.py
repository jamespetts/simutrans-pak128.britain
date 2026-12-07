# -*- coding: utf-8 -*-
"""Generate the depot maintenance targets for the 2026-12-07 recurring-cost pass.

A depot is a `type=depot` building. The engine charges the building descriptor's
own `cost` when it carries one (`simtool.cc`, `get_depot_price`), and the pakset
gives every depot its measured class capital in that field. `level` is **not** a
size: the engine reads it only as the fallback price multiplier
(`cost_depot_<waytype> x level`), and the depot's real capacity field,
`max_vehicles_under_maintenance`, defaults to 4 and is set on one depot only
(`descriptor/building_desc.h`). The pakset therefore records no road count, bay
count or floor area for a depot, and no per-space rate can be derived without
inventing a size.

The field quantity is routine upkeep per depot-year: cleaning, repair, repainting,
drainage, and servicing of the fixed plant (turntables, inspection pits, cranes,
heating and washing plant). It excludes renewal and excludes the depot's staff
wages, which the engine charges separately through `staff[N]`.

The class is one measured depot of a stated typical size, chosen by waytype and
traction type (the maintenance regime), never by `level`. The rate is that class
capital multiplied by the class annual repair share from research report 16
section 3.5: 1.0-2.0 per cent a year, the lower half for a simple stabling shed
with no plant, the upper half for a running shed or bus garage with turntables,
pits, cranes, heating and washing plant. The result is a constant per depot-year
and does not move when a capital value is corrected.

Output: New/ai/cost-balancing/depot-maintenance-targets-2026-12-07.csv
"""
from __future__ import annotations
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dat_helpers import NEW, read_sections              # noqa: E402

OUT = os.path.join(HERE, "depot-maintenance-targets-2026-12-07.csv")

RAW_PER_GBP_MAINT = 1.0 / (0.00792622 * 12)      # unscaled building: 10.5136 raw a year
RAW_PER_GBP_COST = 1.0 / 0.00396311              # unscaled building capital: 252.327 raw

# annual repair share by subclass (report 16 section 3.5)
SHARE = {
    "rail steam": (0.0175, "running shed with turntables, pits and cranes: upper half"),
    "rail diesel": (0.0175, "running shed with pits and cranes: upper half"),
    "rail electric": (0.0175, "running shed with pits and cranes: upper half"),
    "road": (0.0175, "garage with pits, wash plant and repair shop: upper half"),
    "road steam": (0.0175, "wagon shed with pits: upper half"),
    "tram": (0.0175, "car shed with pits: upper half"),
    "stable": (0.0115, "simple stabling with no plant: lower half"),
    "slip": (0.0115, "open slipway with no plant: lower half"),
    "hangar": (0.015, "large-span shed with doors and heating: central"),
}

SOURCE = ("research report 59 section 4.1 (the measured depots and their typical sizes); "
          "research report 16 section 3.5 (the measured 1.0-2.0 per cent annual repair "
          "band, its lower and upper halves and the Midland Railway cross-check); "
          "descriptor/building_desc.h (max_vehicles_under_maintenance default 4) and "
          "simtool.cc get_depot_price (level is the fallback price multiplier)")


def index(year):
    for line in open(os.path.join(NEW, "config", "prices.tab"), encoding="utf-8"):
        if line.startswith("buildings="):
            nums = [int(x) for x in line.strip().split("=", 1)[1].split(",")]
            data = dict(zip(nums[0::2], nums[1::2]))
            break
    ys = sorted(data)
    if year <= ys[0]:
        return data[ys[0]]
    if year >= ys[-1]:
        return data[ys[-1]]
    lo = max(y for y in ys if y <= year)
    hi = min(y for y in ys if y >= year)
    if lo == hi:
        return data[lo]
    return data[lo] + (data[hi] - data[lo]) * (year - lo) / float(hi - lo)


# measured depot class total capital, GBP1900 for the whole typical depot
DEPOT_FAMILY = {
    "rail steam": (2740.87, 1870),      # Barrow Hill 1870, 24 roads, GBP 16,445 4s 9d
    "rail diesel": (18800.0, 1955),     # Monument Road 1955, GBP 18,800 for six roads
    "rail electric": (18800.0, 1955),   # no separate electric measurement
    "road": (24000.0, 1954),            # Coventry 1954, GBP 800 a bus for 30 buses
    "road steam": (2740.87, 1870),      # steam wagon shed; rail steam rate
    "tram": (10240.0, 1915),            # Hyde Road 1915, GBP 512 a car for 20 cars
    "stable": (2000.0, 1892),           # GBP 200 a horse, 1889-95
    "slip": (1304.0, 1832),             # patent slip 1832
}
HANGAR_PTS = [(1938, 13889.0), (1968, 82361.0)]   # GBP1900 a stand, report 9 ladder


def hangar_per_stand(year):
    (y0, v0), (y1, v1) = HANGAR_PTS
    if year <= y0:
        return v0
    if year >= y1:
        return v1
    t = (year - y0) / float(y1 - y0)
    return v0 * (v1 / v0) ** t


def class_capital(fam, year):
    """The measured class capital of the whole typical depot, GBP1900."""
    if fam == "hangar":
        return hangar_per_stand(year)
    nominal, syear = DEPOT_FAMILY[fam]
    return nominal * 100.0 / index(syear)


def family(section):
    wt = (section.get("waytype") or "").lower()
    tr = set()
    for k, v in section.items():
        if k.startswith("traction_type["):
            tr.add(v.strip().lower())
    if wt == "air":
        return "hangar"
    if wt == "water":
        return "slip"
    if wt == "maglev_track":
        return "rail diesel"
    if tr == {"bio"}:
        return "stable"
    if wt == "tram_track":
        return "tram"
    if wt == "road":
        return "road steam" if tr == {"steam"} else "road"
    if "steam" in tr and not (tr & {"diesel", "electric", "battery", "fuel_cell", "petrol"}):
        return "rail steam"
    if "electric" in tr and not (tr & {"diesel", "steam", "petrol"}):
        return "rail electric"
    return "rail diesel"


FIELDS = ["dat_file", "base_name", "obj", "field", "value", "grade", "basis", "source",
          "conversion", "method", "confidence", "anchor", "anchor_years", "comment",
          "class", "class_scope", "class_share", "status", "approved_by", "approved_date",
          "sheet"]


def main():
    sections = read_sections()
    depots = sorted((f, n, d) for (f, n), d in sections.items()
                    if (d.get("type") or "").lower() == "depot")
    rows = []
    for dat_file, name, d in depots:
        fam = family(d)
        share, regime = SHARE[fam]
        capital = class_capital(fam, int(float(d.get("intro_year") or 1900)))
        gbp = capital * share
        raw = round(gbp * RAW_PER_GBP_MAINT)
        rows.append(dict(
            dat_file=dat_file, base_name=name, obj="building", field="maintenance",
            value=str(raw), grade="ESTIMATE",
            basis=("measured %s depot class, capital GBP %.2f for the class's stated typical "
                   "size (%s) x the %s annual repair share %.2f per cent = GBP %.2f a "
                   "depot-year. Constant per depot-year; it does not move when the depot's "
                   "cost is corrected. The pakset records no depot size, so no per-space rate "
                   "is derivable and the class is one depot of the stated typical size; "
                   "constant because the pakset records no depot size, so every object of "
                   "the class is the same measured typical depot. WARNING, stated on every "
                   "row: this is a single measured depot's capital multiplied by a borrowed "
                   "building-repair benchmark. It is not a scaling law. There is one "
                   "observation for the class, not the two or more that the rule requires "
                   "before capital may be a driver, and the driver the evidence would need "
                   "(roads, bays or floor area) is not recorded in the pakset. The value is "
                   "kept rather than withdrawn because the alternative is the engine default "
                   "maintenance_building x level, which derives a recurring cost from a price "
                   "scalar and is worse; the family is recorded as the weakest in the pass"
                   % (fam, capital, TYPICAL[fam], regime, share * 100, gbp)),
            source=SOURCE,
            conversion=("GBP1900 a year x 10.5136 = raw per object-month; depots are unscaled, "
                        "so the monthly charge is doubled by calc_adjusted_monthly_figure"),
            method="derived", confidence="low", anchor="mid-life",
            anchor_years="service life",
            comment=("maintenance %.2f GBP a depot-year; one measured %s class capital x the "
                     "report 16 repair benchmark; single-point estimate, not a scaling law; "
                     "constant per depot-year" % (gbp, fam)),
            **{"class": "%s depot" % fam,
               "class_scope": "the measured %s depot class, typical size %s"
                              % (fam, TYPICAL[fam]),
               "class_share": "0"},
            status="applied", approved_by="user direction 2026-12-07",
            approved_date="2026-12-07", sheet="recurring-cost pass 2026-12-07"))

    with open(OUT, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print("written", OUT, len(rows), "rows")
    for r in rows:
        d = sections[(r["dat_file"], r["base_name"].lower())]
        print("%-28s %-14s lvl=%-3s old=%-7s new=%-6s %s" %
              (r["base_name"], r["class"].replace(" depot", ""), d.get("level", ""),
               d.get("maintenance", ""), r["value"], r["basis"].split(" = ")[-1].split(" a ")[0]))


TYPICAL = {
    "rail steam": "4 roads (Barrow Hill 1870, 24 roads, GBP 16,445)",
    "rail diesel": "6 roads (Monument Road 1955)",
    "rail electric": "6 roads (Monument Road 1955)",
    "road": "30 buses (Coventry 1954)",
    "road steam": "4 roads (steam wagon shed at the rail steam rate)",
    "tram": "20 cars (Hyde Road 1915)",
    "stable": "10 horses (GBP 200 a horse, 1889-95)",
    "slip": "1 slip (patent slip 1832)",
    "hangar": "1 stand (report 9 hangar ladder)",
}

if __name__ == "__main__":
    main()
