# -*- coding: utf-8 -*-
"""Remove duplicate way_only_cost lines inside one Obj=way section.

The elevated restore inserted a line after cost= without checking for an
existing way_only_cost later in the same section.  The duplicate has the same
value, but it is invalid and must be removed.  This script keeps the first
line and drops the rest.

Dry run by default.  --write applies the edit and backs up each changed file
under ai/temp/pre-wayonly-dedupe/.

Run from the workspace root:
    py -3 New/ai/cost-balancing/dedupe_way_only_cost.py
    py -3 New/ai/cost-balancing/dedupe_way_only_cost.py --write
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parent.parent
ROOT = NEW.parent
BACKUP = ROOT / "ai" / "temp" / "pre-wayonly-dedupe"


def is_obj(line: str) -> bool:
    return line.strip().lower().startswith("obj=")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    changed = []
    for path in sorted((NEW / "ways").glob("*.dat")):
        raw = path.read_bytes()
        text = raw.decode("utf-8-sig")
        newline = "\r\n" if "\r\n" in text else "\n"
        lines = text.split(newline)
        out = []
        seen = False
        removed = 0
        for line in lines:
            if is_obj(line):
                seen = False
                out.append(line)
                continue
            if line.strip().lower().startswith("way_only_cost="):
                if seen:
                    removed += 1
                    continue
                seen = True
            out.append(line)
        if removed:
            changed.append((path.relative_to(NEW).as_posix(), removed))
            if args.write:
                BACKUP.mkdir(parents=True, exist_ok=True)
                target = BACKUP / path.relative_to(NEW)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(path, target)
                path.write_bytes(newline.join(out).encode("utf-8"))

    for rel, count in changed:
        print(f"{'removed' if args.write else 'would remove'} {count:2d}  {rel}")
    print(f"{'changed' if args.write else 'would change'} {len(changed)} files, "
          f"{sum(c for _, c in changed)} duplicate lines")
    if not args.write:
        print("dry run; pass --write to apply")


if __name__ == "__main__":
    main()
