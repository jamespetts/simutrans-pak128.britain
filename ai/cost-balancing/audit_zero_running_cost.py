"""Report every vehicle section whose running cost is zero.

`max_running_cost` defaults to 0xFFFF (`descriptor/vehicle_desc.h`), and
`vehicle_t::get_running_cost()` ramps from `runningcost` to that cap between
`availability_decay_start_km` and whichever overhaul trigger the section carries.
A section whose `runningcost` is 0 therefore reaches 65,535 raw a kilometre at
the end of its cycle. The user direction of 2026-12-01 is that every such section
must carry `max_running_cost` 0.

This writes `ai/temp/running-cost-zero-sections.csv` with every section whose
`runningcost` is 0 or absent, plus its current `max_running_cost`.
"""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.join("New", "ai", "cost-balancing"))
from dat_pass import DatFile  # noqa: E402
from pathlib import Path  # noqa: E402

ROOT = "New"
DIRS = ["air", "boats", "bus", "citycars", "goods", "london-underground",
        "maglev", "narrowgauge", "trains", "trams", "attractions"]
OUT = os.path.join("ai", "temp", "running-cost-zero-sections.csv")


def value(section, key):
    for line in section.lines:
        m = re.match(r"^[ \t]*" + key + r"[ \t]*=[ \t]*(.*?)[ \t]*(?:#[^\r\n]*)?$",
                     line.rstrip("\r\n"))
        if m:
            return m.group(1).strip()
    return ""


def main():
    rows = []
    total = 0
    for d in DIRS:
        for dirpath, _dirs, files in os.walk(os.path.join(ROOT, d)):
            for fn in files:
                if not fn.lower().endswith(".dat"):
                    continue
                path = os.path.join(dirpath, fn)
                rel = os.path.relpath(path, ROOT).replace("\\", "/")
                dat = DatFile.read(Path(path))
                for s in dat.sections:
                    if s.obj.lower() != "vehicle":
                        continue
                    total += 1
                    rc = value(s, "runningcost")
                    if rc not in ("", "0"):
                        continue
                    rows.append({
                        "dat_file": rel,
                        "base_name": s.name,
                        "runningcost": rc,
                        "max_running_cost": value(s, "max_running_cost"),
                        "max_distance_between_overhauls": value(s, "max_distance_between_overhauls"),
                        "max_months_between_overhauls": value(s, "max_months_between_overhauls"),
                        "max_takeoffs": value(s, "max_takeoffs"),
                    })
    rows.sort(key=lambda r: (r["dat_file"], r["base_name"]))
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["dat_file"])
        w.writeheader()
        w.writerows(rows)
    wrong = [r for r in rows if r["max_running_cost"] not in ("0",)]
    print(f"vehicle sections: {total}")
    print(f"with runningcost 0 or absent: {len(rows)}")
    print(f"of those, with no cap or a non-zero cap: {len(wrong)}")
    trig = [r for r in rows if any(r[k] not in ("", "0") for k in
                                  ("max_distance_between_overhauls",
                                   "max_months_between_overhauls", "max_takeoffs"))]
    print(f"of those, with an overhaul trigger (today's exposure): {len(trig)}")
    print(f"list -> {OUT}")


if __name__ == "__main__":
    main()
