# -*- coding: utf-8 -*-
"""Remove the redundant `upgrade_cost` / `upgrade_price` lines from every vehicle.

Why. `descriptor/writer/vehicle_writer.cc` reads the field as
`sint64 upgrade_price = obj.get_int64_exact("upgrade_price", cost)` and then
overrides it with `upgrade_cost`, so the engine default is the vehicle's own
`cost`. Every engine path that charges it reads the field of the **target**
vehicle, not of the vehicle being converted:

  * `player/simplay.cc` fleet policy: `upgrade->get_upgrade_price()`, where
    `upgrade` is the first entry of the *current* vehicle's `upgrade[...]` list.
  * `gui/replace_frame.cc`: `veh->get_upgrades(c)->get_upgrade_price()`, and the
    old vehicle's `calc_sale_value()` is then credited separately.
  * `gui/components/gui_convoy_assembler.cc`: a vehicle with
    `available_only_as_upgrade` is bought at `get_upgrade_price()`.

So the field means "the price of obtaining this vehicle by conversion or purchase",
and that is its own `cost`. Writing half or 35 per cent of `cost` there, as the
pakset does on 3,522 rows, undercharges every conversion by that amount and gives
the field a second, unsupported meaning.

Deleting the line leaves the engine default in force, which is `cost`, so the
quantity has exactly one owner (hard rule 14) and a later correction to `cost`
cannot leave a stale price behind.

Dry run by default; `--write` applies.

Usage:
    py -3 New/ai/cost-balancing/remove_upgrade_cost_2026-12-07.py
    py -3 New/ai/cost-balancing/remove_upgrade_cost_2026-12-07.py --write
"""
from __future__ import annotations
import argparse
import glob
import os
import re
import sys

NEW = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OBJ_RE = re.compile(r"^\s*obj\s*=\s*(\S+)\s*$", re.I)
KEY_RE = re.compile(r"^\s*(upgrade_cost|upgrade_price)\s*=", re.I)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    files_changed = 0
    lines_removed = 0
    sections_touched = 0
    by_field = {"upgrade_cost": 0, "upgrade_price": 0}
    examples = []

    for path in sorted(glob.glob(os.path.join(NEW, "**", "*.dat"), recursive=True)):
        rel = os.path.relpath(path, NEW).replace("\\", "/")
        if rel.startswith("ai/") or rel.startswith("scenario/"):
            continue
        raw = open(path, "rb").read()
        text = raw.decode("utf-8", errors="surrogateescape")
        lines = text.splitlines(keepends=True)
        out = []
        in_vehicle = False
        changed = False
        for line in lines:
            m = OBJ_RE.match(line)
            if m:
                in_vehicle = m.group(1).strip().lower() == "vehicle"
            if in_vehicle and KEY_RE.match(line):
                key = KEY_RE.match(line).group(1).lower()
                by_field[key] += 1
                lines_removed += 1
                changed = True
                if len(examples) < 8:
                    examples.append("%-44s %s" % (rel, line.strip()))
                continue
            out.append(line)
        if changed:
            files_changed += 1
            sections_touched += 1
            if args.write:
                data = "".join(out).encode("utf-8", errors="surrogateescape")
                with open(path, "wb") as fh:
                    fh.write(data)

    print("upgrade_cost=%d upgrade_price=%d total=%d in %d files%s" %
          (by_field["upgrade_cost"], by_field["upgrade_price"], lines_removed,
           files_changed, "" if args.write else "  (dry run)"))
    for e in examples:
        print("  " + e)
    return 0


if __name__ == "__main__":
    sys.exit(main())
