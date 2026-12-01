"""Audit the running-cost ramp: sections that reach the default 65,535 cap.

`max_running_cost` defaults to 0xFFFF when a vehicle `.dat` omits it
(`descriptor/vehicle_desc.h`), and `vehicle_t::get_running_cost()` ramps from
`runningcost` to that cap between `availability_decay_start_km` and whichever
overhaul trigger the section carries. A section that omits the field therefore
reaches 65,535 raw a kilometre at the end of its cycle, whatever its own rate.

This lists every section with an overhaul trigger (`max_distance_between_overhauls`,
`max_months_between_overhauls` or `max_takeoffs` above 0) and no
`max_running_cost`, and counts them by folder.

Run from the workspace root:  py -3 New/ai/cost-balancing/audit_running_cost_cap.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.join("New", "ai", "cost-balancing"))
from dat_pass import DatFile  # noqa: E402
from pathlib import Path  # noqa: E402

ROOT = "New"
DIRS = ["air", "boats", "bus", "citycars", "goods", "london-underground",
        "maglev", "narrowgauge", "trains", "trams", "attractions"]
OUT = os.path.join("ai", "temp", "running-cost-cap-sections.csv")


def value(section, key):
    for line in section.lines:
        m = re.match(r"^[ \t]*" + key + r"[ \t]*=[ \t]*(.*?)[ \t]*(?:#[^\r\n]*)?$",
                     line.rstrip("\r\n"))
        if m:
            return m.group(1).strip()
    return ""


def main():
    hits = []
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
                    triggers = [value(s, "max_distance_between_overhauls"),
                                value(s, "max_months_between_overhauls"),
                                value(s, "max_takeoffs")]
                    if not any(t and t != "0" for t in triggers):
                        continue
                    if value(s, "max_running_cost"):
                        continue
                    hits.append({
                        "dat_file": rel,
                        "base_name": s.name,
                        "max_distance_between_overhauls": triggers[0],
                        "max_months_between_overhauls": triggers[1],
                        "max_takeoffs": triggers[2],
                        "runningcost": value(s, "runningcost"),
                        "starting_availability": value(s, "starting_availability"),
                        "minimum_availability": value(s, "minimum_availability"),
                    })
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        import csv
        w = csv.DictWriter(f, fieldnames=list(hits[0].keys()) if hits else ["dat_file"])
        w.writeheader()
        w.writerows(hits)
    by_dir = {}
    for h in hits:
        key = h["dat_file"].split("/")[0]
        by_dir[key] = by_dir.get(key, 0) + 1
    print(f"sections: {total}; with an overhaul trigger and no max_running_cost: {len(hits)}")
    for k in sorted(by_dir):
        print(f"  {k}: {by_dir[k]}")
    print(f"list -> {OUT}")


if __name__ == "__main__":
    main()
