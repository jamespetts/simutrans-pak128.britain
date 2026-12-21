"""Add converted and grouping-dual vehicle objects from vehicle-classification.csv.

Idempotent: adds new_object rows that are absent from the .dat files, sets each conversion's
new-build or upgrade-only availability from the classification (`new_retire` and
`available_only_as_upgrade`), adds the upgrade link from the base object and sets the base
object's auto_upgrade_index to that upgrade entry. Also inserts display names in
New/text/en.tab for new objects.

Usage: py -3 New/ai/coupling/tools/apply_conversions.py [--apply]
"""
import csv
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import apply_pass as ap  # noqa: E402
import coupling_lib as cl  # noqa: E402

CLASS = cl.CLASSIFICATION
NEW = cl.NEW
TEXT = os.path.join(NEW, "text", "en.tab")
KEY_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*(?:\[[^\]]*\])*)\s*=\s*(.*)$")


def get_value(blines, key_prefix):
    for line in blines:
        if (ap.key_of(line) or "").startswith(key_prefix):
            return ap.value_of(line)
    return None


def remove_keys(blines, prefixes):
    drop = set()
    for i, line in enumerate(blines):
        k = ap.key_of(line) or ""
        if any(k.startswith(p) for p in prefixes):
            drop.add(i)
    return [l for i, l in enumerate(blines) if i not in drop]


def insert_after_key(blines, key_prefix, new_line):
    idxs = ap.key_indices(blines, key_prefix)
    if idxs:
        blines[idxs[-1] + 1:idxs[-1] + 1] = [new_line]
    else:
        ni = ap.key_indices(blines, "name")[0]
        blines[ni + 1:ni + 1] = [new_line]


def set_key(blines, key, value):
    idxs = ap.key_indices(blines, key)
    if idxs:
        for i in idxs:
            blines[i] = "%s=%s" % (key, value)
    else:
        # Put it after the last upgrade line if there is one, otherwise after name.
        ups = [i for i, l in enumerate(blines) if (ap.key_of(l) or "").startswith("upgrade[")]
        if ups:
            blines[ups[-1] + 1:ups[-1] + 1] = ["%s=%s" % (key, value)]
        else:
            ni = ap.key_indices(blines, "name")[0]
            blines[ni + 1:ni + 1] = ["%s=%s" % (key, value)]


def clone_for_conversion(base_lines, row, base_to_new):
    bl = []
    changes = {
        "name": row["name"],
        "intro_year": row["new_intro"].split("-")[0],
        "intro_month": row["new_intro"].split("-")[1],
        "retire_year": None,
        "retire_month": None,
    }
    for line in base_lines:
        k = ap.key_of(line)
        if k in changes:
            if changes[k] is not None:
                bl.append("%s=%s" % (k, changes[k]))
            continue
        # Replace partner-list names with their converted counterpart when one exists.
        if k and (k.startswith("constraint[prev][") or k.startswith("constraint[next][")):
            v = ap.value_of(line)
            if v in base_to_new:
                bl.append("%s=%s" % (k, base_to_new[v]))
                continue
        bl.append(line)
    # Replace the coupling category block with the converted row's declaration.
    bl = remove_keys(bl, ["coupling_constraint_"])
    bl = [l for l in bl if l.strip() != ap.COMMENT]
    bl = dedupe_constraints(bl)
    ni = ap.key_indices(bl, "name")[0]
    bl[ni + 1:ni + 1] = ap.category_lines(row)
    return bl


def set_retire(blines, ym):
    """Set or remove the retire date of a conversion from a 'year-month' string."""
    out = remove_keys(blines, ["retire_year", "retire_month"])
    if not ym:
        return out
    year, month = ym.split("-")
    idxs = ap.key_indices(out, "intro_month") or ap.key_indices(out, "intro_year") or ap.key_indices(out, "name")
    pos = idxs[0] + 1
    out[pos:pos] = ["retire_year=%s" % year, "retire_month=%s" % month]
    return out


def enforce_availability(blines, row):
    """Apply the classification's upgrade-only or new-build availability to a conversion."""
    only = row.get("available_only_as_upgrade", "1") == "1"
    if only:
        out = remove_keys(blines, ["retire_year", "retire_month"])
        idxs = ap.key_indices(out, "available_only_as_upgrade")
        if idxs:
            for i in idxs:
                out[i] = "available_only_as_upgrade=1"
        else:
            ni = ap.key_indices(out, "name")[0]
            out[ni + 1:ni + 1] = ["available_only_as_upgrade=1"]
        return out
    out = remove_keys(blines, ["available_only_as_upgrade"])
    return set_retire(out, row.get("new_retire", ""))


def dedupe_constraints(blines):
    """Keep the first entry of each partner value on each side and renumber the indices."""
    out = list(blines)
    for side in ("prev", "next"):
        idxs = [i for i, l in enumerate(out) if (ap.key_of(l) or "").startswith("constraint[%s][" % side)]
        seen = set()
        kept = []
        for i in idxs:
            v = ap.value_of(out[i])
            if v not in seen:
                seen.add(v)
                kept.append((i, out[i]))
        drop = {i for i in idxs} - {i for i, _ in kept}
        out = [l for j, l in enumerate(out) if j not in drop]
        # Renumber the surviving entries in their original order.
        positions = [j for j, l in enumerate(out) if (ap.key_of(l) or "").startswith("constraint[%s][" % side)]
        for n, j in enumerate(positions):
            line = out[j]
            m = re.match(r"^([^=]+)\s*=", line)
            key = m.group(1) if m else "Constraint[%s][%d]" % (side.capitalize(), n)
            key = re.sub(r"\[\d+\]$", "[%d]" % n, key)
            out[j] = "%s=%s" % (key, ap.value_of(line))
    return out


def ensure_upgrade_link(base_lines, new_name):
    ups = ap.key_indices(base_lines, "upgrade[")
    for i in ups:
        if ap.value_of(base_lines[i]) == new_name:
            return int(re.findall(r"\[(\d+)\]", base_lines[i])[-1])
    numbers = [int(re.findall(r"\[(\d+)\]", base_lines[i])[-1]) for i in ups]
    n = max(numbers) + 1 if numbers else 0
    if ups:
        base_lines[ups[-1] + 1:ups[-1] + 1] = ["upgrade[%d]=%s" % (n, new_name)]
    else:
        ni = ap.key_indices(base_lines, "name")[0]
        base_lines[ni + 1:ni + 1] = ["upgrade[%d]=%s" % (n, new_name)]
    return n


def main():
    apply = "--apply" in sys.argv
    rows = list(csv.DictReader(open(CLASS, encoding="utf-8")))
    meta = {r["name"]: r for r in rows}
    new_rows = [r for r in rows if r["new_object"] == "1" and not r["rule"].startswith("heating variant")]
    # A new conversion row exists for each base name; map base names to converted names.
    base_to_new = {}
    for r in new_rows:
        if r["role"] != "piped":
            base_to_new.setdefault(r["base_name"], r["name"])

    files = defaultdict(list)
    for r in new_rows:
        files[r["file"]].append(r)

    changed_files = set()
    added = []
    fixed = []
    links = []
    for rel, nrows in sorted(files.items()):
        path = os.path.join(NEW, rel)
        raw = open(path, "rb").read()
        crlf = b"\r\n" in raw
        text = raw.decode("utf-8", errors="replace").replace("\r\n", "\n")
        original = text
        items = ap.parse(text.split("\n"))
        for r in nrows:
            if r["role"] == "piped":
                continue  # piped vans are independent variants, not upgrade conversions
            existing = ap.find(items, r["name"])
            if existing is None:
                base = ap.find(items, r["base_name"])
                if base is None:
                    print("BASE MISSING: %s for %s (%s)" % (r["base_name"], r["name"], rel))
                    continue
                bl = clone_for_conversion(base["lines"], r, base_to_new)
                bl = enforce_availability(bl, r)
                items.append({"lines": ["----", "# " + r["note"]]})
                items.append({"block": True, "name": r["name"], "lines": bl})
                added.append(r["name"])
            else:
                before = list(existing["lines"])
                existing["lines"] = enforce_availability(existing["lines"], r)
                if existing["lines"] != before:
                    fixed.append(r["name"])
            base = ap.find(items, r["base_name"])
            if base is None:
                print("BASE MISSING (link): %s for %s (%s)" % (r["base_name"], r["name"], rel))
                continue
            idx = ensure_upgrade_link(base["lines"], r["name"])
            set_key(base["lines"], "auto_upgrade_index", str(idx))
            if (r["base_name"], r["name"], idx) not in links:
                links.append((r["base_name"], r["name"], idx))
        out = ap.render(items)
        if out != original:
            changed_files.add(rel)
            if apply:
                data = out.replace("\n", "\r\n") if crlf else out
                open(path, "wb").write(data.encode("utf-8"))

    # Display names: insert beside the base object's entry, in the same form as apply_pass.
    traw = open(TEXT, "rb").read()
    tcrlf = b"\r\n" in traw
    ttext = traw.decode("utf-8", errors="replace").replace("\r\n", "\n")
    tlines = ttext.split("\n")
    text_added = []
    for r in new_rows:
        if r["name"] in tlines:
            continue
        base = r["base_name"]
        try:
            idx = tlines.index(base)
        except ValueError:
            text = base.replace("-", " ")
            tlines.extend([base, text, ""])
            idx = len(tlines) - 3
        text = tlines[idx + 1].strip() if idx + 1 < len(tlines) else r["name"]
        suffix = " (dual brake)" if "dual" in r["name"].split("-")[-1] else " (automatic vacuum brake)"
        tlines[idx + 2:idx + 2] = [r["name"], text + suffix]
        text_added.append(r["name"])
    tout = "\n".join(tlines)
    if text_added and apply:
        open(TEXT, "wb").write((tout.replace("\n", "\r\n") if tcrlf else tout).encode("utf-8"))

    print("new objects added:", len(added))
    print("conversion availability updated:", len(fixed))
    print("upgrade links/auto_upgrade_index:", len(links))
    print("display names added:", len(text_added))
    print("files changed:", len(changed_files), sorted(changed_files)[:10])
    if not apply:
        print("dry run: nothing written")


if __name__ == "__main__":
    main()
