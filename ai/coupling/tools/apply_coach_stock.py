"""Apply the coaching-stock constraint (category 16) to the Mark 1 and earlier coaching fleet.

The rule (user direction 2026-12-21):
* every passenger coaching vehicle (kind=coach, waytype=track) provides the
  `coaching_stock` category on both faces, including Mark 2 and later stock so
  that Mark 1 and earlier coaches can couple to it;
* every non-brake coaching vehicle up to and including Mark 1 stock whose two
  faces are decided by categories (no named partner list on either face)
  requires `coaching_stock` on both faces, and carries
  `Constraint[Prev][0]=any` and `Constraint[Next][0]=any` so it can stand at
  neither end of a consist.

The script updates New/ai/coupling/vehicle-classification.csv and the .dat files.
It is idempotent. Run with --apply to write; without it, it prints a summary only.
"""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply_pass as ap  # noqa: E402
import coupling_lib as cl  # noqa: E402

MASK_RE = re.compile(r"coupling_constraint_(provides|requires|requires_any)\[(front|rear)\]\[\d+\]$")
MK2 = re.compile(r"mk(?:2|3|4|5)|mark ?(?:2|3|4|5)", re.I)
COACH = "coaching_stock"


def file_masks(blines):
    out = {}
    for line in blines:
        m = MASK_RE.match(ap.key_of(line) or "")
        if m:
            out.setdefault((m.group(2), m.group(1)), set()).add(int(ap.value_of(line)))
    return out


def constraint_lists(blines):
    out = {"prev": [], "next": []}
    for line in blines:
        k = ap.key_of(line)
        if not k:
            continue
        m = re.match(r"constraint\[(prev|next)\]\[\d+\]$", k)
        if m:
            out[m.group(1)].append(ap.value_of(line))
    return out


def face_state(values):
    if not values:
        return "free"
    if len(values) == 1 and values[0].lower() == "any":
        return "any"
    return "list"


def add_names(field, names):
    cur = field.split()
    for n in names:
        if n not in cur:
            cur.append(n)
    return " ".join(cur)


def main():
    apply = "--apply" in sys.argv
    rows = list(csv.DictReader(open(ap.CLASS, encoding="utf-8")))
    fields = list(rows[0].keys())
    want = {r["name"]: r for r in rows}
    # First pass: read every file and locate target objects from their current partner lists.
    by_file = {}
    for r in rows:
        by_file.setdefault(r["file"], []).append(r["name"])
    targets = set()
    for rel, names in by_file.items():
        path = os.path.join(ap.NEW, rel)
        if not os.path.exists(path):
            continue
        raw = open(path, "rb").read()
        text = raw.decode("utf-8").replace("\r\n", "\n")
        items = ap.parse(text.split("\n"))
        for n in names:
            it = ap.find(items, n)
            if it is None:
                continue
            r = want[n]
            if r["kind"] != "coach" or r["waytype"] != "track":
                continue
            if r["guard"] in ("consist", "vehicle"):
                continue
            if r["role"] not in ("fitted", "unfitted"):
                continue
            if MK2.search(r["name"] + " " + r["file"]):
                continue
            clst = constraint_lists(it["lines"])
            if face_state(clst["prev"]) in ("any", "free") and face_state(clst["next"]) in ("any", "free"):
                targets.add(n)

    changed_rows = 0
    for r in rows:
        n = r["name"]
        row_changed = False
        if r["kind"] == "coach" and r["waytype"] == "track":
            for col in ("front_provides", "rear_provides"):
                new = add_names(r[col], [COACH])
                if new != r[col]:
                    r[col] = new
                    row_changed = True
        if n in targets:
            for col in ("front_requires", "rear_requires"):
                new = add_names(r[col], [COACH])
                if new != r[col]:
                    r[col] = new
                    row_changed = True
            if "coaching_stock" not in r["note"]:
                r["note"] = (r["note"] + " Coaching-stock constraint (category 16): both faces provide and require coaching_stock and are interior-only while this rule applies to Mark 1 and earlier coaching stock; [USER-DIRECTION:2026-12-21].").strip()
                row_changed = True
        if row_changed:
            changed_rows += 1

    # Write classification first.
    if apply and changed_rows:
        with open(ap.CLASS, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)

    # Rewrite .dat masks and add missing `any` placement on targets.
    changed_objs = 0
    for rel in sorted(by_file):
        path = os.path.join(ap.NEW, rel)
        if not os.path.exists(path):
            continue
        raw = open(path, "rb").read()
        crlf = b"\r\n" in raw
        text = raw.decode("utf-8").replace("\r\n", "\n")
        items = ap.parse(text.split("\n"))
        touched = False
        for it in items:
            if not it.get("block") or it["name"] not in want:
                continue
            r = want[it["name"]]
            bl = it["lines"]
            desired = {}
            for face in ("front", "rear"):
                for mask in ("provides", "requires", "requires_any"):
                    desired[(face, mask)] = {cl.KEY_TO_BIT[x] for x in r["%s_%s" % (face, mask)].split()}
            desired = {k: v for k, v in desired.items() if v}
            masks_differ = file_masks(bl) != desired
            constraints_differ = False
            if it["name"] in targets:
                clst = constraint_lists(bl)
                if face_state(clst["prev"]) == "free" or face_state(clst["next"]) == "free":
                    constraints_differ = True
            if not masks_differ and not constraints_differ:
                continue
            if masks_differ:
                ap.drop_lines(bl, ap.key_indices(bl, "coupling_constraint_"))
                ni = ap.key_indices(bl, "name")[0]
                bl[ni + 1:ni + 1] = ap.category_lines(r)
            if it["name"] in targets:
                clst = constraint_lists(bl)
                ni = ap.key_indices(bl, "name")[0]
                insert = []
                if face_state(clst["prev"]) == "free":
                    insert.append("Constraint[Prev][0]=any")
                if face_state(clst["next"]) == "free":
                    insert.append("Constraint[Next][0]=any")
                if insert:
                    bl[ni + 1:ni + 1] = insert
            touched = True
            changed_objs += 1
        out = ap.render(items)
        if touched and apply:
            with open(path, "wb") as fh:
                fh.write((out.replace("\n", "\r\n") if crlf else out).encode("utf-8"))

    print("classification rows changed:", changed_rows)
    print("objects rewritten:", changed_objs)
    print("targets (non-brake Mark 1 and earlier, category-decided faces):", len(targets))
    if not apply:
        print("dry run: nothing written")


if __name__ == "__main__":
    main()
