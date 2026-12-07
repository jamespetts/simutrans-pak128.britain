# -*- coding: utf-8 -*-
"""Remove the invalid way_only_cost key from ground-level Obj=way sections.

Reads the audit CSV produced by audit_way_only_cost.py.  A row with
delinquent=yes is a ground-level section that must not carry way_only_cost;
the engine default then makes the key equal to `cost`.

Dry run by default.  --write applies the edit and backs up each changed file
under ai/temp/pre-way-only-cost-removal/.

Run from the workspace root:
    py -3 New/ai/cost-balancing/remove_way_only_cost.py
    py -3 New/ai/cost-balancing/remove_way_only_cost.py --write
"""
from __future__ import annotations

import argparse
import csv
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parent.parent
ROOT = NEW.parent
AUDIT = HERE / "way-only-cost-audit-2026-12-07.csv"
BACKUP = ROOT / "ai" / "temp" / "pre-way-only-cost-removal"


def is_obj(line: str) -> bool:
    return line.strip().lower().startswith("obj=")


def name_of(line: str):
    if line.strip().lower().startswith("name="):
        return line.split("=", 1)[1].strip()
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    rows = [r for r in csv.DictReader(open(AUDIT, encoding="utf-8-sig", newline=""))
            if r["delinquent"] == "yes"]
    by_file = {}
    for r in rows:
        by_file.setdefault(r["file"], set()).add(r["name"])

    changed = []
    for rel, names in sorted(by_file.items()):
        path = NEW / rel
        raw = path.read_bytes()
        text = raw.decode("utf-8-sig")
        newline = "\r\n" if "\r\n" in text else "\n"
        lines = text.split(newline)
        out = []
        in_obj = False
        obj_is_way = False
        current_name = None
        removed = 0
        for line in lines:
            if is_obj(line):
                in_obj = True
                obj_is_way = line.strip().lower() == "obj=way"
                current_name = None
                out.append(line)
                continue
            if in_obj:
                n = name_of(line)
                if n is not None:
                    current_name = n
                if (obj_is_way and current_name in names
                        and line.strip().lower().startswith("way_only_cost=")):
                    removed += 1
                    continue
            out.append(line)
        if removed:
            changed.append((rel, removed))
            if args.write:
                BACKUP.mkdir(parents=True, exist_ok=True)
                target = BACKUP / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(path, target)
                path.write_bytes(newline.join(out).encode("utf-8"))

    for rel, count in changed:
        print(f"{'removed' if args.write else 'would remove'} {count:2d}  {rel}")
    print(f"{'changed' if args.write else 'would change'} {len(changed)} files, "
          f"{sum(c for _, c in changed)} sections")
    if not args.write:
        print("dry run; pass --write to apply")


if __name__ == "__main__":
    main()
