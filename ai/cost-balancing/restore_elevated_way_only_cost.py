# -*- coding: utf-8 -*-
"""Restore way_only_cost on the elevated ways.

The field is the way-alone track component of an elevated way whose cost
includes the structure.  The 2026-11-29 pass overwrote the 16 legacy values and
gave the three elevated ways added after 2015 a ground-level value.  This
script restores the 2015 values where they exist and the nearest same-family
track component for the post-2015 rows.

Dry run by default.  --write applies the edit and backs up each changed file
under ai/temp/pre-elevated-restore/.

Run from the workspace root:
    py -3 New/ai/cost-balancing/restore_elevated_way_only_cost.py
    py -3 New/ai/cost-balancing/restore_elevated_way_only_cost.py --write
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
BACKUP = ROOT / "ai" / "temp" / "pre-elevated-restore"


def is_obj(line: str) -> bool:
    return line.strip().lower().startswith("obj=")


def name_of(line: str):
    if line.strip().lower().startswith("name="):
        return line.split("=", 1)[1].strip()
    return None


def split_sections(lines):
    """Yield (obj, lines) where each chunk starts at Obj= and includes it."""
    chunk = []
    obj = None
    for line in lines:
        if is_obj(line):
            if chunk:
                yield obj, chunk
            chunk = [line]
            obj = line.strip().split("=", 1)[1].strip()
        else:
            chunk.append(line)
    if chunk:
        yield obj, chunk


def process_section(obj, chunk, target):
    if obj.lower() != "way":
        return chunk, False
    name = next((name_of(line) for line in chunk if name_of(line)), None)
    if name not in target:
        return chunk, False
    value = target[name]
    has_existing = any(
        line.strip().lower().startswith("way_only_cost=") for line in chunk
    )
    out = []
    placed = False
    changed = False
    for line in chunk:
        if line.strip().lower().startswith("way_only_cost="):
            if not placed:
                out.append(f"way_only_cost={value}")
                placed = True
                if line.strip() != f"way_only_cost={value}":
                    changed = True
            else:
                changed = True
            continue
        out.append(line)
        if (not has_existing and not placed
                and line.strip().lower().startswith("cost=")):
            out.append(f"way_only_cost={value}")
            placed = True
            changed = True
    if not placed:
        out.append(f"way_only_cost={value}")
        changed = True
    return out, changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    rows = [r for r in csv.DictReader(open(AUDIT, encoding="utf-8-sig", newline=""))
            if r["legitimate_use"] == "elevated"
            and str(r["elevated_restore_value"]) not in ("", "None")]
    targets = {}
    for r in rows:
        targets.setdefault(r["file"], {})[r["name"]] = int(r["elevated_restore_value"])

    changed = []
    for rel, values in sorted(targets.items()):
        path = NEW / rel
        raw = path.read_bytes()
        text = raw.decode("utf-8-sig")
        newline = "\r\n" if "\r\n" in text else "\n"
        lines = text.split(newline)
        out = []
        touched = 0
        for obj, chunk in split_sections(lines):
            new_chunk, changed_section = process_section(obj, chunk, values)
            out.extend(new_chunk)
            touched += 1 if changed_section else 0
        if touched:
            changed.append((rel, touched))
            if args.write:
                BACKUP.mkdir(parents=True, exist_ok=True)
                target = BACKUP / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(path, target)
                path.write_bytes(newline.join(out).encode("utf-8"))

    for rel, count in changed:
        print(f"{'restored' if args.write else 'would restore'} {count:2d}  {rel}")
    print(f"{'changed' if args.write else 'would change'} {len(changed)} files, "
          f"{sum(c for _, c in changed)} sections")
    if not args.write:
        print("dry run; pass --write to apply")


if __name__ == "__main__":
    main()
