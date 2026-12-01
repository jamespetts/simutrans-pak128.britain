"""Audit flat availability across the pakset.

Reads every vehicle section in New/, joins it to the differentiated availability
target (which carries the class and the research provenance), and reports:

  flat-availability-sections.csv  one row per section with start == minimum
  flat-availability-classes.csv   one row per class with its flat/non-flat counts

Run from the workspace root:  py -3 ai/temp/audit_flat_availability.py
"""
import csv
import os
import re
from collections import defaultdict

ROOT = os.path.join("New")
TARGET = os.path.join(ROOT, "ai", "cost-balancing",
                      "availability-differentiated-targets.csv")
OUT_SECTIONS = os.path.join("ai", "temp", "flat-availability-sections.csv")
OUT_CLASSES = os.path.join("ai", "temp", "flat-availability-classes.csv")

VEHICLE_DIRS = [
    "air", "boats", "bus", "citycars", "goods", "london-underground",
    "maglev", "narrowgauge", "trains", "trams", "attractions",
]


def parse_sections(text):
    for block in re.split(r"(?m)^\s*--+\s*$", text):
        if re.search(r"(?m)^\s*obj\s*=\s*vehicle\s*$", block):
            yield block


def field(block, key):
    m = re.search(r"(?m)^\s*" + re.escape(key) + r"\s*=\s*(.*?)\s*$", block)
    if not m:
        return ""
    return m.group(1).split("#", 1)[0].strip()


def main():
    target = {}
    with open(TARGET, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            target[(row["dat_file"], row["base_name"], row["field"])] = row

    sections = []
    for d in VEHICLE_DIRS:
        base = os.path.join(ROOT, d)
        if not os.path.isdir(base):
            continue
        for dirpath, _dirnames, filenames in os.walk(base):
            for fn in filenames:
                if not fn.lower().endswith(".dat"):
                    continue
                path = os.path.join(dirpath, fn)
                rel = os.path.relpath(path, ROOT).replace("\\", "/")
                with open(path, encoding="utf-8-sig", errors="replace") as f:
                    text = f.read()
                for block in parse_sections(text):
                    start = field(block, "starting_availability")
                    minimum = field(block, "minimum_availability")
                    name = field(block, "name")
                    sections.append({
                        "dat_file": rel,
                        "base_name": name,
                        "engine_type": field(block, "engine_type"),
                        "waytype": field(block, "waytype"),
                        "intro_year": field(block, "intro_year"),
                        "start": start,
                        "minimum": minimum,
                        "decay_start": field(block, "availability_decay_start_km"),
                        "overhaul_km": field(block, "max_distance_between_overhauls"),
                    })

    flat = []
    classes = defaultdict(lambda: {
        "sections": 0, "flat": 0, "non_flat": 0,
        "values": defaultdict(int),
        "start_values": defaultdict(int),
        "min_values": defaultdict(int),
        "sources": set(), "methods": set(), "confidences": set(),
        "classes": set(), "folders": set(), "examples": [],
    })

    for s in sections:
        key_start = target.get((s["dat_file"], s["base_name"], "starting_availability"))
        key_min = target.get((s["dat_file"], s["base_name"], "minimum_availability"))
        row = key_start or key_min or {}
        cls = row.get("class", "") or "(no target row)"
        method = row.get("method", "")
        conf = row.get("confidence", "")
        source = row.get("source", "")
        is_flat = bool(s["start"]) and s["start"] == s["minimum"]
        c = classes[cls]
        c["sections"] += 1
        c["folders"].add(s["dat_file"].split("/")[0])
        c["classes"].add(cls)
        c["sources"].add(source)
        c["methods"].add(method)
        c["confidences"].add(conf)
        c["values"][s["start"] + "/" + s["minimum"]] += 1
        c["start_values"][s["start"]] += 1
        c["min_values"][s["minimum"]] += 1
        if len(c["examples"]) < 3:
            c["examples"].append(s["base_name"])
        if is_flat:
            c["flat"] += 1
            flat.append({
                "dat_file": s["dat_file"],
                "base_name": s["base_name"],
                "engine_type": s["engine_type"],
                "waytype": s["waytype"],
                "intro_year": s["intro_year"],
                "start": s["start"],
                "minimum": s["minimum"],
                "decay_start": s["decay_start"],
                "overhaul_km": s["overhaul_km"],
                "class": cls,
                "method": method,
                "confidence": conf,
                "source": source,
            })
        else:
            c["non_flat"] += 1

    with open(OUT_SECTIONS, "w", encoding="utf-8", newline="") as f:
        fieldnames = list(flat[0].keys()) if flat else [
            "dat_file", "base_name", "engine_type", "waytype", "intro_year",
            "start", "minimum", "decay_start", "overhaul_km", "class", "method",
            "confidence", "source"]
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(sorted(flat, key=lambda r: (r["class"], r["dat_file"], r["base_name"])))

    with open(OUT_CLASSES, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["class", "sections", "flat", "non_flat", "value_pairs",
                    "methods", "confidences", "source", "folders", "examples"])
        for cls in sorted(classes):
            c = classes[cls]
            w.writerow([
                cls, c["sections"], c["flat"], c["non_flat"],
                ";".join(f"{k} x{v}" for k, v in sorted(c["values"].items())),
                ";".join(sorted(m for m in c["methods"] if m)),
                ";".join(sorted(m for m in c["confidences"] if m)),
                ";".join(sorted(s for s in c["sources"] if s)),
                ";".join(sorted(c["folders"])),
                ";".join(c["examples"]),
            ])

    print(f"sections: {len(sections)}")
    print(f"flat sections: {len(flat)}")
    print(f"classes: {len(classes)}")
    print(f"classes with any non-flat member: "
          f"{sum(1 for c in classes.values() if c['non_flat'])}")
    print(f"classes entirely flat: "
          f"{sum(1 for c in classes.values() if c['flat'] and not c['non_flat'])}")
    print()
    by_folder = defaultdict(lambda: [0, 0])
    for s in sections:
        d = s["dat_file"].split("/")[0]
        by_folder[d][0] += 1
        if s["start"] and s["start"] == s["minimum"]:
            by_folder[d][1] += 1
    print("folder, sections, flat")
    for d, (n, fl) in sorted(by_folder.items(), key=lambda kv: -kv[1][0]):
        print(f"{d}, {n}, {fl}")


if __name__ == "__main__":
    main()
