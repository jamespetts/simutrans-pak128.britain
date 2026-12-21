"""Add heating-fit variants of modernisation-plan diesel locomotives.

Applies the variant definitions in heating_variants.py to the pakset .dat files,
the classification CSV and New/text/en.tab. Idempotent. Run with --apply to write.
"""
import csv
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply_pass as ap  # noqa: E402
import coupling_lib as cl  # noqa: E402
import heating_variants as hv  # noqa: E402

AUX = ("steam_heat", "electric_supply")


def remove_keys(blines, prefixes):
    return [l for l in blines if not any((ap.key_of(l) or "").startswith(p) for p in prefixes)]


def set_single(blines, key, value, insert_after="name"):
    idxs = ap.key_indices(blines, key + "=")
    if idxs:
        blines[idxs[0]] = "%s=%s" % (key, value)
    else:
        ni = ap.key_indices(blines, insert_after)[0]
        blines[ni + 1:ni + 1] = ["%s=%s" % (key, value)]


def add_or_replace_key(blines, key, value):
    idxs = [i for i, l in enumerate(blines) if (ap.key_of(l) or "") == key]
    if idxs:
        blines[idxs[0]] = "%s=%s" % (key, value)
    else:
        # Put it after the last upgrade line if there is one, otherwise after name.
        ups = [i for i, l in enumerate(blines) if (ap.key_of(l) or "").startswith("upgrade[")]
        if ups:
            blines[ups[-1] + 1:ups[-1] + 1] = ["%s=%s" % (key, value)]
        else:
            ni = ap.key_indices(blines, "name")[0]
            blines[ni + 1:ni + 1] = ["%s=%s" % (key, value)]


def replace_masks(bl, row):
    bl = [l for l in bl if not (ap.key_of(l) or "").startswith("coupling_constraint_")]
    bl = [l for l in bl if l.strip() != ap.COMMENT]
    ni = ap.key_indices(bl, "name")[0]
    bl[ni + 1:ni + 1] = ap.category_lines(row)
    return bl


def clone_variant(base_lines, spec, row):
    bl = []
    for line in base_lines:
        k = ap.key_of(line)
        if k in ("intro_year", "intro_month", "retire_year", "retire_month",
                 "available_only_as_upgrade", "weight", "range", "power_output_ratio",
                 "multiple_working_type"):
            continue
        if k and k.startswith("coupling_constraint_"):
            continue
        if k and k.startswith("upgrade["):
            continue
        if k and k.startswith("constraint[prev][") and spec.get("no_multiple_working"):
            continue
        bl.append(line)
    # Name and dates.
    ni = ap.key_indices(bl, "name")[0]
    bl[ni] = "name=" + spec["name"]
    ins = [
        "intro_year=%d" % spec["intro"][0],
        "intro_month=%d" % spec["intro"][1],
    ]
    if spec["retire"]:
        ins += ["retire_year=%d" % spec["retire"][0], "retire_month=%d" % spec["retire"][1]]
    # Position after name; category lines go right after name, then dates.
    bl[ni + 1:ni + 1] = ap.category_lines(row) + ins
    if spec.get("upgrade_only"):
        add_or_replace_key(bl, "available_only_as_upgrade", "1")
    if spec.get("weight") is not None:
        set_single(bl, "weight", spec["weight"])
    if spec.get("range") is not None:
        val = spec["range"]
        if val == 2019:
            comment = " # range: DERIVED 2026-12-21: long-range tank 1,295 imp gal / 850 imp gal x 1,325 km = 2,019 km (Cavalex; Wikipedia Class 47)"
        elif val == 3680:
            comment = " # range: DERIVED 2026-12-21: fuel 1,690 imp gal / 890 imp gal x 1,938 km = 3,680 km (RailwayCentre Class 37; Wikipedia Class 37)"
        else:
            comment = " # range: heating-variant pass 2026-12-21"
        idxs = [i for i, l in enumerate(bl) if (ap.key_of(l) or "") == "range"]
        if idxs:
            bl[idxs[0]] = "range=%s%s" % (val, comment)
        else:
            add_or_replace_key(bl, "range", val)
    if spec.get("power_output_ratio") is not None:
        val = spec["power_output_ratio"]
        idxs = [i for i, l in enumerate(bl) if (ap.key_of(l) or "") == "power_output_ratio"]
        line = ("power_output_ratio=%s # power_output_ratio DERIVED 2026-12-21: 70 = "
                "(1,097 - 320) / 1,097 = 70.8%% ETH alternator load; published power 1,097 kW retained; "
                "[USER-DIRECTION:2026-12-21]" % val)
        if idxs:
            bl[idxs[0]] = line
        else:
            add_or_replace_key(bl, "power_output_ratio", val)
    if spec.get("no_multiple_working"):
        ni = ap.key_indices(bl, "name")[0]
        bl[ni + 1:ni + 1] = ["Constraint[Prev][0]=none"]
    return bl


def split_aux_tokens(tokens):
    return [t for t in tokens if t not in AUX]


def main():
    apply = "--apply" in sys.argv
    rows = list(csv.DictReader(open(ap.CLASS, encoding="utf-8")))
    fields = list(rows[0].keys())
    byname = {r["name"]: r for r in rows}
    original_rows = {r["name"]: dict(r) for r in rows}

    # 1. Update base object classification rows.
    for base, ch in hv.BASE_CHANGES.items():
        r = byname[base]
        aux_new = ch.get("aux", r["aux"])
        r["aux"] = aux_new
        for col in ("front_provides", "rear_provides"):
            toks = split_aux_tokens(r[col].split())
            if aux_new:
                toks += aux_new.split()
            r[col] = " ".join(toks)
        if ch.get("note_suffix") and "Class 47/0" not in r["note"] and "base object is Class" not in r["note"]:
            r["note"] = (r["note"] + ch["note_suffix"]).strip()

    # 2. Build variant classification rows.
    new_rows = []
    for spec in hv.VARIANTS:
        if spec["name"] in byname:
            r = byname[spec["name"]]
        else:
            r = dict(byname[spec["base"]])
        base = byname[spec["base"]]
        r.update({
            "file": spec["file"], "name": spec["name"], "new_object": "1",
            "base_name": spec["base"], "waytype": base["waytype"], "kind": base["kind"],
            "front_cpl": base["front_cpl"], "rear_cpl": base["rear_cpl"], "role": "powered",
            "systems": base["systems"], "aux": spec["aux"], "requirement_face": "front",
            "guard": "none",
            "rule": "heating variant of %s [modernisation-plan diesel]" % spec["base"],
            "ev_cpl": base["ev_cpl"], "src_cpl": base["src_cpl"],
            "ev_brk": base["ev_brk"], "src_brk": base["src_brk"],
            "ev_aux": "STATED" if spec["aux"] else "UNAVAILABLE",
            "src_aux": hv.RESEARCH_DOC if spec["aux"] else "",
            "note": spec["note"] + " Source: " + spec["source"] + ". [USER-DIRECTION:2026-12-21]",
            "new_intro": "%d-%d" % spec["intro"],
            "new_retire": ("%d-%d" % spec["retire"]) if spec["retire"] else "",
            "available_only_as_upgrade": "1" if spec["upgrade_only"] else "0",
            "new_brake_force": "",
            "status": "applied", "approved_by": "user direction 2026-12-21",
            "approved_date": "2026-12-21",
        })
        toks = split_aux_tokens(base["front_provides"].split())
        if spec["aux"]:
            toks += spec["aux"].split()
        r["front_provides"] = " ".join(toks)
        r["rear_provides"] = " ".join(toks)
        r["front_requires"] = "drawhook"
        r["rear_requires"] = "drawhook"
        r["front_requires_any"] = ""
        r["rear_requires_any"] = ""
        byname[spec["name"]] = r
        new_rows.append(r)

    # Insert variant rows after their base rows in the output order.
    out_rows = []
    inserted = set()
    for r in rows:
        out_rows.append(r)
        if r["name"] in hv.PARTNER_ADDITIONS or r["name"] in {s["base"] for s in hv.VARIANTS}:
            if r["name"] not in inserted:
                for spec in hv.VARIANTS:
                    if spec["base"] == r["name"]:
                        out_rows.append(byname[spec["name"]])
                        inserted.add(spec["name"])
    for r in new_rows:
        if r["name"] not in inserted:
            out_rows.append(r)

    changed_rows = sum(1 for r in out_rows if original_rows.get(r["name"]) != r)
    if apply:
        with open(ap.CLASS, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
            w.writeheader()
            w.writerows(out_rows)

    # 3. Edit .dat files: add variants, rewrite upgrades, categories, partner lists.
    files = sorted({s["file"] for s in hv.VARIANTS})
    all_files = sorted({r["file"] for r in rows} | set(files))
    # First add missing variant blocks in their files.
    for rel in files:
        path = os.path.join(ap.NEW, rel)
        raw = open(path, "rb").read()
        crlf = b"\r\n" in raw
        text = raw.decode("utf-8", errors="replace").replace("\r\n", "\n")
        items = ap.parse(text.split("\n"))
        for spec in hv.VARIANTS:
            if spec["file"] != rel:
                continue
            if ap.find(items, spec["name"]) is None:
                base = ap.find(items, spec["base"])
                if base is None:
                    print("BASE MISSING", spec["base"], rel)
                    continue
                bl = clone_variant(base["lines"], spec, byname[spec["name"]])
                items.append({"lines": ["----", "# " + spec["note"]]})
                items.append({"block": True, "name": spec["name"], "lines": bl})
        out = ap.render(items)
        if apply and out != text:
            open(path, "wb").write((out.replace("\n", "\r\n") if crlf else out).encode("utf-8"))

    # Second pass over all files: categories for base changes and variants,
    # upgrade lists, partner-list expansion, no-multiple-working constraint.
    changed_objs = 0
    for rel in all_files:
        path = os.path.join(ap.NEW, rel)
        if not os.path.exists(path):
            continue
        raw = open(path, "rb").read()
        crlf = b"\r\n" in raw
        text = raw.decode("utf-8", errors="replace").replace("\r\n", "\n")
        items = ap.parse(text.split("\n"))
        touched = False
        for it in items:
            if not it.get("block"):
                continue
            name = it["name"]
            bl = it["lines"]
            before = list(bl)
            if name in hv.BASE_CHANGES or name in {s["name"] for s in hv.VARIANTS}:
                bl = replace_masks(bl, byname[name])
            if name in hv.UPGRADES:
                bl = remove_keys(bl, ["upgrade["])
                if hv.UPGRADES[name]:
                    ni = ap.key_indices(bl, "name")[0]
                    new = ["upgrade[%d]=%s" % (i, t) for i, t in enumerate(hv.UPGRADES[name])]
                    bl[ni + 1:ni + 1] = new
            if name in {s["name"] for s in hv.VARIANTS} and any(s["name"] == name and s.get("no_multiple_working") for s in hv.VARIANTS):
                bl = [l for l in bl if not ((ap.key_of(l) or "").startswith("constraint[prev][") or (ap.key_of(l) or "") == "multiple_working_type")]
                ni = ap.key_indices(bl, "name")[0]
                if not any((ap.key_of(l) or "").startswith("constraint[prev][") for l in bl):
                    bl[ni + 1:ni + 1] = ["Constraint[Prev][0]=none"]
            # Partner-list additions.
            prev_idxs = [i for i, l in enumerate(bl) if (ap.key_of(l) or "").startswith("constraint[prev][")]
            if prev_idxs:
                vals = [ap.value_of(bl[i]) for i in prev_idxs]
                new_vals = list(vals)
                for base_name, additions in hv.PARTNER_ADDITIONS.items():
                    if base_name in vals:
                        for add in additions:
                            if add not in new_vals:
                                if "none" in new_vals:
                                    pos = new_vals.index("none")
                                    new_vals.insert(pos, add)
                                else:
                                    new_vals.append(add)
                if new_vals != vals:
                    # rewrite indexed prev lines at the same positions
                    first = prev_idxs[0]
                    bl = [l for j, l in enumerate(bl) if j not in prev_idxs]
                    new_lines = ["Constraint[Prev][%d]=%s" % (i, v) for i, v in enumerate(new_vals)]
                    bl[first:first] = new_lines
            if bl != before:
                it["lines"] = bl
                touched = True
                changed_objs += 1
        out = ap.render(items)
        if touched and apply:
            open(path, "wb").write((out.replace("\n", "\r\n") if crlf else out).encode("utf-8"))

    # 4. Display names in New/text/en.tab.
    tpath = os.path.join(ap.NEW, "text", "en.tab")
    traw = open(tpath, "rb").read()
    tcrlf = b"\r\n" in traw
    ttext = traw.decode("utf-8", errors="replace").replace("\r\n", "\n")
    tlines = ttext.split("\n")
    text_changed = 0
    for name, display in hv.DISPLAY_NAMES.items():
        if name in tlines:
            i = tlines.index(name)
            if i + 1 < len(tlines) and tlines[i + 1] != display:
                tlines[i + 1] = display
                text_changed += 1
        else:
            base = next((s["base"] for s in hv.VARIANTS if s["name"] == name), name)
            if base in tlines:
                i = tlines.index(base)
                tlines[i + 2:i + 2] = [name, display]
            else:
                tlines.extend([name, display, ""])
            text_changed += 1
    if apply and text_changed:
        tout = "\n".join(tlines)
        open(tpath, "wb").write((tout.replace("\n", "\r\n") if tcrlf else tout).encode("utf-8"))

    print("classification rows changed:", changed_rows)
    print("objects changed:", changed_objs)
    print("display names changed:", text_changed)
    if not apply:
        print("dry run: nothing written")


if __name__ == "__main__":
    main()
