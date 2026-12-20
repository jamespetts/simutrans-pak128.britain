"""Rewrite the coupling category keys and the guard key of every rail object from the classification.

The script is idempotent: it compares the keys in each `.dat` object with the row of
`New/ai/coupling/vehicle-classification.csv` and rewrites only the objects that differ. Use it
after the classification changes once the first pass has been applied, when a full
`apply_pass.py` run would add the new vehicles again.

Usage: py -3 tools/update_categories.py [--apply]
"""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply_pass as ap  # noqa: E402
import coupling_lib as cl  # noqa: E402

MASK_RE = re.compile(r"coupling_constraint_(provides|requires|requires_any)\[(front|rear)\]\[\d+\]$")


def file_masks(blines):
    out = {}
    for line in blines:
        m = MASK_RE.match(ap.key_of(line) or "")
        if m:
            out.setdefault((m.group(2), m.group(1)), set()).add(int(ap.value_of(line)))
    return out


def row_masks(row):
    out = {}
    for face in ("front", "rear"):
        for mask in ("provides", "requires", "requires_any"):
            out[(face, mask)] = {cl.KEY_TO_BIT[n] for n in row["%s_%s" % (face, mask)].split()}
    return out


def main():
    apply = "--apply" in sys.argv
    rows = list(csv.DictReader(open(ap.CLASS, encoding="utf-8")))
    want = {r["name"]: r for r in rows}
    changed = []
    for rel in sorted({r["file"] for r in rows}):
        path = os.path.join(ap.NEW, rel)
        with open(path, "rb") as fh:
            raw = fh.read()
        crlf = b"\r\n" in raw
        text = raw.decode("utf-8").replace("\r\n", "\n")
        items = ap.parse(text.split("\n"))
        for it in items:
            if not it.get("block") or it["name"] not in want:
                continue
            row = want[it["name"]]
            bl = it["lines"]
            masks_differ = file_masks(bl) != {k: v for k, v in row_masks(row).items() if v}
            has_consist = bool(ap.key_indices(bl, "consist_staff[2]"))
            has_staff = bool(ap.key_indices(bl, "staff[2]"))
            guard_differ = (row["guard"] == "consist" and not has_consist and has_staff) or (row["guard"] == "vehicle" and has_consist)
            if not masks_differ and not guard_differ:
                continue
            if masks_differ:
                ap.drop_lines(bl, ap.key_indices(bl, "coupling_constraint_"))
                ni = ap.key_indices(bl, "name")[0]
                bl[ni + 1:ni + 1] = ap.category_lines(row)
            if row["guard"] == "consist":
                for i in ap.key_indices(bl, "staff[2]"):
                    bl[i] = "consist_staff[2]=" + ap.value_of(bl[i])
            elif row["guard"] == "vehicle":
                for i in ap.key_indices(bl, "consist_staff[2]"):
                    bl[i] = "staff[2]=" + ap.value_of(bl[i])
            changed.append(it["name"])
        out = ap.render(items)
        if out != text and apply:
            with open(path, "wb") as fh:
                fh.write((out.replace("\n", "\r\n") if crlf else out).encode("utf-8"))
    print("objects rewritten:", len(changed))
    print(sorted(changed)[:40])
    if not apply:
        print("dry run: nothing written")


if __name__ == "__main__":
    main()
