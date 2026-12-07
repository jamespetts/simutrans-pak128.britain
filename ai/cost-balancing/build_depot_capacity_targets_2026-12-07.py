# -*- coding: utf-8 -*-
"""Restore the depot maintenance-capacity values, derived from the vehicles each measured
depot was built to serve.

Status: **standing values, pending the simultaneous-work research.** A previous version
of this pass removed the key from 24 depots, leaving the engine default of 4 everywhere.
That broke a core mechanic and is withdrawn.

The field is the number of vehicles a depot may have holding an in-progress maintenance
job at once. The engine's job is not a bay visit: `simdepot.cc` sets the job duration to
the overhaul period or the whole accumulated routine downtime, whichever is longer
(`get_overhaul_duration` against `get_maintenance_duration`), so a place is occupied for
the vehicle's entire out-of-service period.

The value for each class is therefore the number of vehicles the class's measured depot
was built to serve, which is a physical fact about that building: Coventry 1954 for
thirty buses, Hyde Road 1915 for twenty cars, Monument Road 1955 for six roads, Barrow
Hill 1870 at twenty-four roads, a ten-horse stud, one patent slip, one hangar stand.

The steam class is eight by user direction 2026-12-07: a steam locomotive's maintenance
share of its cycle is about half, so a steam shed works through its fleet twice as fast
as a diesel shed of the same size.

What is still missing, and what the research must supply, is the number of vehicles each
depot could have **actively under repair at one time** — its repair roads, pits or bays —
and the fleet each depot served. Those are different quantities, and the engine models the
first only through this field. Do not change these values from a capital figure.

Output: New/ai/cost-balancing/depot-capacity-targets-2026-12-07.csv
"""
from __future__ import annotations
import csv
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dat_helpers import read_sections                       # noqa: E402

OUT = os.path.join(HERE, "depot-capacity-targets-2026-12-07.csv")

_spec = importlib.util.spec_from_file_location(
    "depot_targets", os.path.join(HERE, "build_depot_targets_2026-12-07.py"))
_depot = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_depot)
family = _depot.family

# class -> (value, grade, the measured depot and the fleet it was built to serve)
CLASSES = {
    "rail steam": (
        8, "ESTIMATE",
        "Barrow Hill 1870 was built with twenty-four roads; the class value is eight by user "
        "direction 2026-12-07 because a steam locomotive's maintenance share of its cycle is "
        "about half, so a steam shed works through its fleet twice as fast as a diesel shed of "
        "the same size. The twenty-four-road measured shed implies more than eight, and the "
        "difference is the standing gap"),
    "rail diesel": (
        6, "DERIVED",
        "Monument Road 1955 was built for six roads, GBP 18,800, so six vehicles can be out of "
        "service for maintenance at once"),
    "rail electric": (
        6, "ESTIMATE",
        "inherited from Monument Road 1955, six roads; no electric depot was measured"),
    "road": (
        30, "DERIVED",
        "Coventry 1954 was built for thirty buses, GBP 800 a bus, so thirty can be out of "
        "service at once"),
    "road steam": (
        8, "ESTIMATE",
        "inherited from the rail steam class at eight places; no steam wagon shed was measured"),
    "tram": (
        20, "DERIVED",
        "Hyde Road 1915 was built for twenty cars, GBP 512 a car, so twenty can be out of "
        "service at once"),
    "stable": (
        10, "ESTIMATE",
        "a ten-horse stud at GBP 200 a horse, 1889-95; the ten is the class size the capital "
        "uses, not a measured stud"),
    "slip": (
        1, "DERIVED",
        "a patent slip takes one vessel on its cradle at a time"),
    "hangar": (
        1, "DERIVED",
        "the hangar class is priced per stand and the object is one stand"),
}

FIELDS = ["dat_file", "base_name", "obj", "field", "value", "grade", "basis", "source",
          "conversion", "method", "confidence", "anchor", "anchor_years", "comment",
          "class", "class_scope", "class_share", "status", "approved_by", "approved_date",
          "sheet"]

SOURCE = ("the vehicles each measured depot was built to serve: research report 59 section "
          "4.1 and DEPOT_FAMILY in measured_infra.py (Barrow Hill 1870, 24 roads; Monument "
          "Road 1955, six roads; Coventry 1954, 30 buses; Hyde Road 1915, 20 cars; the "
          "1889-95 horse band; the patent slip 1832; the report 9 hangar ladder). Engine "
          "semantics: simdepot.cc start_depot_jobs, reproject_depot_jobs and the job-duration "
          "assignment at 1025-1044")

CONVERSION = ("the number of vehicles the measured class depot serves; the field is a count "
              "of vehicles, engine default 4")

GAP = ("Standing value. The engine holds a vehicle for its whole out-of-service period, so "
       "this is a count of vehicles out of service, not of repair bays. The number of repair "
       "roads, pits or bays per depot class, and the fleet each depot served, are still to be "
       "researched and will replace or refine this value")


def main():
    sections = read_sections()
    rows = []
    for dat_file, name, d in sorted((f, n, d) for (f, n), d in sections.items()
                                    if (d.get("type") or "").lower() == "depot"):
        fam = family(d)
        value, grade, basis = CLASSES[fam]
        rows.append(dict(
            dat_file=dat_file, base_name=name, obj="building",
            field="max_vehicles_under_maintenance", value=str(value), grade=grade,
            basis=("%s depot: %s. %s; differentiating factor: the depot's own class and the "
                   "fleet its measured depot served" % (fam, basis, GAP)),
            source=SOURCE, conversion=CONVERSION, method="derived",
            confidence={"DERIVED": "medium", "ESTIMATE": "low"}[grade],
            anchor="new", anchor_years="construction",
            comment=("max_vehicles_under_maintenance %d: %s depot, %s"
                     % (value, fam, basis.split(",")[0])),
            **{"class": "%s depot" % fam,
               "class_scope": "the measured %s depot class" % fam, "class_share": "0"},
            status="applied",
            approved_by="user direction 2026-12-07" if grade == "ESTIMATE" else "",
            approved_date="2026-12-07", sheet="depot maintenance capacity 2026-12-07"))

    with open(OUT, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print("written", OUT, len(rows), "rows")
    import collections
    c = collections.Counter((r["class"], r["value"], r["grade"]) for r in rows)
    for k, v in sorted(c.items()):
        print("  %-22s value=%-3s %-9s %d rows" % (k[0], k[1], k[2], v))


if __name__ == "__main__":
    main()
