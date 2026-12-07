# -*- coding: utf-8 -*-
"""Remove `max_vehicles_under_maintenance` from every depot that is not a steam depot.

The field has no measured value in this pakset. A previous version of the pass set nine
per-class values from the class sizes in `DEPOT_FAMILY`; that was withdrawn because the
third field of `DEPOT_FAMILY` is the divisor used to normalise one measured whole-depot
price, not a capacity measurement.

Removing the key leaves the engine default of 4 in force
(`descriptor/building_desc.h`), which is the treatment the evidence standard prescribes
for a field with no measurement: the engine default applies and the gap is recorded. The
three steam depots keep an explicit value set by user direction.

Dry run by default; `--write` applies.

Usage:
    py -3 New/ai/cost-balancing/prune_depot_capacity_2026-12-07.py
    py -3 New/ai/cost-balancing/prune_depot_capacity_2026-12-07.py --write
"""
from __future__ import annotations
import argparse
import glob
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NEW = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from dat_helpers import iter_sections                      # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "depot_targets", os.path.join(HERE, "build_depot_targets_2026-12-07.py"))
_depot = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_depot)

STEAM_CLASSES = {"rail steam", "road steam"}
OBJ_RE = re.compile(r"^\s*obj\s*=\s*(\S+)\s*$", re.I)
NAME_RE = re.compile(r"^\s*name\s*=\s*(\S+)\s*$", re.I)
KEY_RE = re.compile(r"^\s*max_vehicles_under_maintenance\s*=", re.I)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    # which depots keep the key
    keep = set()
    for path in sorted(glob.glob(os.path.join(NEW, "depots", "*.dat"))):
        for obj, d in iter_sections(path):
            if (d.get("type") or "").strip().lower() == "depot" and \
                    _depot.family(d) in STEAM_CLASSES:
                keep.add((d.get("name") or "").strip().lower())

    removed = 0
    files = 0
    kept = 0
    for path in sorted(glob.glob(os.path.join(NEW, "depots", "*.dat"))):
        text = open(path, "rb").read().decode("utf-8", errors="surrogateescape")
        lines = text.splitlines(keepends=True)

        # Split into sections so that a depot is identified by its `type=depot`, which
        # follows `Obj=building` in these files.
        bounds = []
        start = 0
        obj_seen = False
        for i, line in enumerate(lines):
            if re.match(r"^\s*-{3,}\s*$", line):
                bounds.append((start, i))
                start = i + 1
                obj_seen = False
                continue
            if OBJ_RE.match(line):
                if obj_seen:
                    bounds.append((start, i))
                    start = i
                obj_seen = True
        bounds.append((start, len(lines)))

        drop = set()
        for a, b in bounds:
            sect = {}
            for line in lines[a:b]:
                clean = line.split("#", 1)[0]
                m = re.match(r"^\s*([A-Za-z_][A-Za-z0-9_\[\]]*)\s*=\s*(.*?)\s*$", clean)
                if m:
                    sect.setdefault(m.group(1).lower(), m.group(2).strip())
            if (sect.get("type") or "").lower() != "depot":
                continue
            name = (sect.get("name") or "").strip().lower()
            if name in keep:
                continue
            for i in range(a, b):
                if KEY_RE.match(lines[i]):
                    drop.add(i)

        if not drop:
            continue
        kept += sum(1 for i, l in enumerate(lines) if KEY_RE.match(l)) - len(drop)
        removed += len(drop)
        files += 1
        out = [l for i, l in enumerate(lines) if i not in drop]
        if args.write:
            with open(path, "wb") as fh:
                fh.write("".join(out).encode("utf-8", errors="surrogateescape"))

    print("removed=%d kept=%d files=%d%s" % (removed, kept, files,
                                             "" if args.write else "  (dry run)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
