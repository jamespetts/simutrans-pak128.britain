"""Audit the partner lists against the coupling categories.

Reports three figures for every rail vehicle face that names partners in a `Constraint` list:

* list entries the engine never honoured, before or after the pass (a one-sided list, or a
  placement flag that prevents the pairing);
* list entries that the engine honoured before the pass and refuses after it (a pairing that
  the categories contradict);
* faces whose named partners were replaced by the categories, and whether any of them
  belongs to a formation with a multiple-working type.

Usage: py -3 tools/audit_partner_lists.py
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coupling_lib as cl  # noqa: E402

ROOT = cl.ROOT
BEF = os.path.join(ROOT, "New", "ai", "coupling", "tools", "rail-inventory-2026-12-20.csv")
CUR = os.path.join(ROOT, "ai", "temp", "rail-inventory.csv")
CLS = os.path.join(ROOT, "New", "ai", "coupling", "vehicle-classification.csv")


def named(v, side):
    return [x for x in (v.prev_list if side == "prev" else v.next_list) if x and x.lower() not in ("none", "any")]


def main():
    before_rows = list(csv.DictReader(open(BEF, encoding="utf-8")))
    mw_files = {r["file"] for r in before_rows if r["multiple_working_type"].strip()}
    B = cl.load_inventory(BEF)
    A = cl.load_inventory(CUR, classification=CLS)
    never = lost = 0
    lost_pairs = []
    for n, v in A.items():
        if v.waytype != "track":
            continue
        for side in ("prev", "next"):
            for p in named(v, side):
                w = A.get(p)
                if w is None:
                    continue
                if any(cl.can_couple(v, w, ra, rb) for ra in (False, True) for rb in (False, True)):
                    continue
                b0, w0 = B.get(n), B.get(p)
                if b0 is not None and w0 is not None and any(cl.can_couple(b0, w0, ra, rb) for ra in (False, True) for rb in (False, True)):
                    lost += 1
                    lost_pairs.append((n, side, p))
                else:
                    never += 1
    replaced = []
    for n, b in B.items():
        c = A.get(n)
        if c is None:
            continue
        for side in ("prev", "next"):
            if named(b, side) and not named(c, side):
                replaced.append((n, side, b.file))
    in_units = [x for x in replaced if x[2] in mw_files]
    print("list entries the engine never honoured, before or after the pass:", never)
    print("entries honoured before and refused after the pass:", lost)
    for x in lost_pairs[:40]:
        print("   ", x)
    print("faces whose named partners were replaced by the categories:", len(replaced))
    print("of those, in files that declare a multiple-working type:", len(in_units))
    for x in in_units[:20]:
        print("   ", x)


if __name__ == "__main__":
    main()
