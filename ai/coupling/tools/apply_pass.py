"""Apply the 2026-12-20 coupling and guard pass to the pakset .dat files.

Reads New/ai/coupling/vehicle-classification.csv and, for every rail vehicle:
* inserts the coupling category keys for the front and rear faces;
* moves the guard of a continuously braked vehicle from staff[2] to consist_staff[2];
adds the new converted and through-piped vehicles, links the conversions with the engine's
upgrade key, lists the new names beside their base object wherever the base name is named
in a partner list, adds the display names to New/text/en.tab, and replaces the long
partner lists that the categories express (classify_list()).

In the file model a block is the object's lines from its obj= line to the terminator; a
terminator is a line of dashes or the next obj= line.

Usage: py -3 tools/apply_pass.py [--apply] [--no-cleanup]

The script writes into the pakset tree and adds the new vehicles, so it is run against a tree
in the state of the pakset before the pass (the classification was built from that state).
It is not idempotent for the new vehicles and the list removal.
"""
import csv
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coupling_lib as cl  # noqa: E402

ROOT = cl.ROOT
NEW = os.path.join(ROOT, "New")
CLASS = os.path.join(NEW, "ai", "coupling", "vehicle-classification.csv")
TEXT = os.path.join(NEW, "text", "en.tab")
KEY = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*(?:\[[^\]]*\])*)\s*=(.*)$")
OBJ = re.compile(r"^\s*obj\s*=\s*vehicle\s*$", re.I)
DASH = re.compile(r"^\s*-{2,}\s*$")
COMMENT = "# Coupling constraint categories (2026-12-20 pass): see New/ai/coupling/categories.md"


def key_of(line):
    m = KEY.match(line)
    return m.group(1).lower() if m else None


def value_of(line):
    m = KEY.match(line)
    if not m:
        return None
    v = m.group(2).strip()
    if v.startswith("#"):
        v = ""
    return v.split("#")[0].strip()


def parse(lines):
    """Return the file as a list of items: {"lines": [...]} for loose text, {"block": True, "lines": [...]} for an object."""
    items = []
    cur = None
    loose = []
    for line in lines:
        if OBJ.match(line):
            if cur is not None:
                items.append(cur)
            if loose:
                items.append({"lines": loose})
                loose = []
            cur = {"block": True, "lines": [line], "name": None}
            continue
        if cur is not None:
            if DASH.match(line):
                items.append(cur)
                cur = None
                loose = [line]
                continue
            cur["lines"].append(line)
            if (key_of(line) or "") == "name":
                cur["name"] = value_of(line)
        else:
            loose.append(line)
    if cur is not None:
        items.append(cur)
    if loose:
        items.append({"lines": loose})
    return items


def render(items):
    return "\n".join(l for it in items for l in it["lines"])


def find(items, name):
    for it in items:
        if it.get("block") and it["name"] == name:
            return it
    return None


def key_indices(blines, prefix):
    return [i for i, l in enumerate(blines) if (key_of(l) or "").startswith(prefix)]


def drop_lines(blines, indices):
    """Remove lines together with any comment block immediately above each."""
    kill = set()
    for i in indices:
        kill.add(i)
        j = i - 1
        while j >= 0 and blines[j].lstrip().startswith("#"):
            kill.add(j)
            j -= 1
    for i in sorted(kill, reverse=True):
        del blines[i]


def category_lines(row):
    out = [COMMENT]
    for mask in ("provides", "requires", "requires_any"):
        for face in ("front", "rear"):
            names = row["%s_%s" % (face, mask)].split()
            for slot, name in enumerate(names):
                out.append("coupling_constraint_%s[%s][%d]=%d" % (mask, face, slot, cl.KEY_TO_BIT[name]))
    return out


def set_categories(blines, row):
    drop_lines(blines, key_indices(blines, "coupling_constraint_") + key_indices(blines, "consist_staff["))
    name_idx = key_indices(blines, "name")
    assert name_idx, row["name"]
    ins = category_lines(row)
    blines[name_idx[0] + 1:name_idx[0] + 1] = ins
    if row["guard"] == "consist":
        for i in key_indices(blines, "staff[2]"):
            blines[i] = "consist_staff[2]=" + value_of(blines[i])
            return True
    return False


def clone_block(blines, changes):
    out = []
    for l in blines:
        k = key_of(l)
        if k in changes:
            if changes[k] is not None:
                out.append("%s=%s" % (k, changes[k]))
            continue
        out.append(l)
    return out


def classify_list(row, side, partners, vehicles, by_file, meta, mw):
    """True when the partner list of one face is replaced by the category rule.

    The list must be a long enumeration of era stock on an ordinary unpowered vehicle:
    at least sixteen named partners across at least three files, with at least one partner
    of the vehicle's own kind. Unit formations and multiple-working lists fail these tests
    because their partners are few or lie in one file, or because the file declares a
    multiple-working type.
    """
    if row["kind"] not in ("coach", "van", "wagon") or row["waytype"] != "track":
        return False
    if row["front_cpl"] not in ("draw", "drop") or row["rear_cpl"] not in ("draw", "drop"):
        return False
    if any(mw.get(n) for n in by_file.get(row["file"], [])):
        return False
    named = [p for p in partners if p.lower() != "none"]
    if len(named) < 16 or any(p not in vehicles for p in named):
        return False
    if len({vehicles[p].file for p in named}) < 3:
        return False
    return any(meta[p]["kind"] == row["kind"] for p in named)


def main():
    apply = "--apply" in sys.argv
    cleanup = "--no-cleanup" not in sys.argv
    rows = list(csv.DictReader(open(CLASS, encoding="utf-8")))
    meta = {r["name"]: r for r in rows}
    derived = defaultdict(list)
    for r in rows:
        if r["new_object"] == "1":
            derived[r["base_name"]].append(r)
    vehicles = cl.load_inventory(classification=CLASS)
    mw = {}
    by_file = defaultdict(list)
    with open(cl.INVENTORY, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            mw[r["name"]] = r["multiple_working_type"].strip()
            by_file[r["file"]].append(r["name"])
    report = Counter()
    report["guard_missing"] = []
    report["cleaned"] = []
    files = defaultdict(list)
    for r in rows:
        files[r["file"]].append(r)
    changed = []
    text_inserts = []
    for rel in sorted(files):
        path = os.path.join(NEW, rel)
        with open(path, "rb") as fh:
            raw = fh.read()
        crlf = b"\r\n" in raw
        original = raw.decode("utf-8", errors="replace").replace("\r\n", "\n")
        lines = original.split("\n")
        items = parse(lines)
        # 1. existing objects
        for r in files[rel]:
            if r["new_object"] == "1":
                continue
            b = find(items, r["name"])
            if b is None:
                report["missing_object"] += 1
                print("MISSING", rel, r["name"])
                continue
            if set_categories(b["lines"], r):
                report["guard_consist"] += 1
            report["objects"] += 1
        # 2. partner lists that the categories express
        if cleanup:
            for it in items:
                if not it.get("block") or it["name"] not in meta:
                    continue
                for side in ("prev", "next"):
                    idxs = key_indices(it["lines"], "constraint[%s][" % side)
                    if not idxs:
                        continue
                    partners = [value_of(it["lines"][i]) for i in idxs]
                    if not classify_list(meta[it["name"]], side, partners, vehicles, by_file, meta, mw):
                        continue
                    has_none = "none" in [p.lower() for p in partners]
                    drop_lines(it["lines"], idxs)
                    if not has_none:
                        name_idx = key_indices(it["lines"], "name")[0]
                        it["lines"][name_idx + 1:name_idx + 1] = ["Constraint[%s][0]=any" % side.capitalize()]
                    report["lists_removed"] += 1
                    report["list_lines_removed"] += len(idxs)
                    report["cleaned"].append("%s %s" % (it["name"], side))
        # 3. new objects
        for r in files[rel]:
            if r["new_object"] != "1":
                continue
            base = find(items, r["base_name"])
            if base is None:
                print("BASE MISSING", rel, r["base_name"])
                continue
            y, m = r["new_intro"].split("-")
            if r["role"] == "piped":
                changes = {"name": r["name"]}
                if r.get("new_brake_force"):
                    changes["brake_force"] = r["new_brake_force"]
            else:
                changes = {"name": r["name"], "intro_year": y, "intro_month": m, "retire_year": None, "retire_month": None,
                           "available_only_as_upgrade": "1"}
            blines = clone_block(base["lines"], changes)
            if r.get("new_brake_force") and not key_indices(blines, "brake_force"):
                name_idx = key_indices(blines, "name")[0]
                blines[name_idx + 1:name_idx + 1] = ["brake_force=" + r["new_brake_force"]]
            if set_categories(blines, r) is False and r["guard"] == "consist":
                name_idx = key_indices(blines, "name")[0]
                blines[name_idx + 1:name_idx + 1] = ["consist_staff[2]=1"]
            items.append({"lines": ["----", "# " + r["note"]]})
            items.append({"block": True, "name": r["name"], "lines": blines})
            if r["role"] != "piped":
                idxs = key_indices(base["lines"], "upgrade[")
                if idxs:
                    numbers = [int(re.findall(r"\[(\d+)\]", base["lines"][i])[-1]) for i in idxs]
                    last = max(idxs, key=lambda i: int(re.findall(r"\[(\d+)\]", base["lines"][i])[-1]))
                    base["lines"][last + 1:last + 1] = ["upgrade[%d]=%s" % (max(numbers) + 1, r["name"])]
                else:
                    name_idx = key_indices(base["lines"], "name")[0]
                    base["lines"][name_idx + 1:name_idx + 1] = ["upgrade[0]=%s" % r["name"]]
                report["new_conversions"] += 1
            else:
                report["new_piped"] += 1
            text_inserts.append((r["base_name"], r["name"], r["role"]))
        # 4. list the new names beside their base wherever the base is named
        if derived:
            for it in items:
                if not it.get("block"):
                    continue
                for side in ("prev", "next"):
                    idxs = key_indices(it["lines"], "constraint[%s][" % side)
                    if not idxs:
                        continue
                    numbers = [int(re.findall(r"\[(\d+)\]", it["lines"][i])[-1]) for i in idxs]
                    extra = []
                    for i in idxs:
                        for d in derived.get(value_of(it["lines"][i]), []):
                            extra.append("Constraint[%s][%d]=%s" % (side.capitalize(), max(numbers) + 1 + len(extra), d["name"]))
                    if extra:
                        last = max(idxs, key=lambda i: int(re.findall(r"\[(\d+)\]", it["lines"][i])[-1]))
                        it["lines"][last + 1:last + 1] = extra
                        report["list_expansions"] += len(extra)
        out = render(items)
        if out != original:
            changed.append(rel)
            if apply:
                data = out.replace("\n", "\r\n") if crlf else out
                with open(path, "wb") as fh:
                    fh.write(data.encode("utf-8"))
    # 5. display names
    if text_inserts:
        with open(TEXT, encoding="utf-8") as fh:
            tlines = fh.read().split("\n")
        for base, new, role in text_inserts:
            idx = next((i for i, l in enumerate(tlines) if l.strip() == base), None)
            if idx is None:
                print("TEXT MISSING", base)
                continue
            suffix = " (through-piped)" if role == "piped" else " (automatic vacuum brake)"
            text = tlines[idx + 1].strip() if idx + 1 < len(tlines) else new
            tlines[idx + 2:idx + 2] = [new, text + suffix]
            report["text_entries"] += 1
        if apply:
            with open(TEXT, "w", encoding="utf-8", newline="\n") as fh:
                fh.write("\n".join(tlines))
    print("files changed:", len(changed))
    for k, v in report.items():
        if isinstance(v, list):
            print(k, len(v), v[:12])
        else:
            print(k, v)
    if not apply:
        print("dry run: nothing written")


if __name__ == "__main__":
    main()
