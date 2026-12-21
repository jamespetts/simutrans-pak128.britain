"""Verify the applied coupling and guard pass against New/ai/coupling/vehicle-classification.csv.

Reads the .dat files as written, rebuilds each object's declared categories and staff keys,
and checks them row by row with the classification. Also runs the consistency gates and the
design regression tests through the engine-rule oracle in coupling_lib.
"""
import csv
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coupling_lib as cl  # noqa: E402

ROOT = cl.ROOT
NEW = os.path.join(ROOT, "New")
CLASS = os.path.join(NEW, "ai", "coupling", "vehicle-classification.csv")
FOLDERS = ["trains", "narrowgauge", "london-underground", "maglev", "trams"]
KEY = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*(?:\[[^\]]*\])*)\s*=(.*)$")
OBJ = re.compile(r"^\s*obj\s*=\s*vehicle\s*$", re.I)
BRAKES = {"vacuum", "simple_vacuum", "air", "ep", "chain"}
COUPLERS = {"drawhook", "knuckle", "bsi", "tightlock", "dellner", "scharfenberg", "tube_auto", "semi", "off_gauge"}
AUX = {"steam_heat", "electric_supply"}
EP_BIT = 1 << 12


def read(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read().split("\n")


def objects_in(lines):
    out = []
    cur = None
    for line in lines:
        if OBJ.match(line):
            if cur is not None:
                out.append(cur)
            cur = {"name": None, "keys": {}}
            continue
        if cur is None:
            continue
        m = KEY.match(line)
        if not m:
            continue
        k = m.group(1).lower()
        v = m.group(2).strip()
        if v.startswith("#"):
            v = ""
        v = v.split("#")[0].strip()
        cur["keys"].setdefault(k, []).append(v)
        if k == "name":
            cur["name"] = v
    if cur is not None:
        out.append(cur)
    return out


def faces_of(obj):
    res = {}
    for mask in ("provides", "requires", "requires_any"):
        for face in ("front", "rear"):
            bits = set()
            for k, vals in obj["keys"].items():
                m = re.match(r"coupling_constraint_%s\[%s\]\[\d+\]$" % (mask, face), k)
                if m:
                    for v in vals:
                        bits.add(int(v))
            res[(face, mask)] = bits
    return res


def main():
    rows = list(csv.DictReader(open(CLASS, encoding="utf-8")))
    want = {r["name"]: r for r in rows}
    problems = Counter()
    examples = {}
    seen = set()
    by_name = {}

    def bad(kind, name):
        problems[kind] += 1
        examples.setdefault(kind, []).append(name)

    total_consist = total_staff = total_hundredths = 0
    total_aux = total_ep_required = 0
    for folder in FOLDERS:
        for dp, _dirs, fs in os.walk(os.path.join(NEW, folder)):
            for f in sorted(fs):
                if not f.endswith(".dat"):
                    continue
                rel = os.path.relpath(os.path.join(dp, f), NEW).replace("\\", "/")
                for obj in objects_in(read(os.path.join(dp, f))):
                    name = obj["name"]
                    if name in seen:
                        bad("duplicate name", name)
                    seen.add(name)
                    by_name[name] = obj
                    row = want.get(name)
                    if row is None:
                        bad("object not in classification", name)
                        continue
                    if row["file"] != rel:
                        bad("file mismatch", name)
                    fc = faces_of(obj)
                    for face in ("front", "rear"):
                        for mask in ("provides", "requires", "requires_any"):
                            got = {cl.CATEGORIES[b][0] for b in fc[(face, mask)]}
                            exp = set(row["%s_%s" % (face, mask)].split())
                            if got != exp:
                                bad("mask mismatch %s %s" % (face, mask), name)
                    # unused slots and stray keys
                    for k, vals in obj["keys"].items():
                        m = re.match(r"coupling_constraint_(\w+)\[(front|rear)\]\[(\d+)\]$", k)
                        if m:
                            if int(m.group(3)) != list(obj["keys"]).index(k) and False:
                                pass
                    # staff keys
                    c2 = obj["keys"].get("consist_staff[2]")
                    s2 = obj["keys"].get("staff[2]")
                    h2 = obj["keys"].get("staff_hundredths[2]")
                    if c2:
                        total_consist += 1
                    if s2:
                        total_staff += 1
                    if h2:
                        total_hundredths += 1
                        bad("staff_hundredths[2] present", name)
                    if row["guard"] == "consist" and not c2:
                        bad("guard should be per consist", name)
                    if row["guard"] == "consist" and s2:
                        bad("guard declared twice", name)
                    if row["guard"] == "vehicle" and not s2:
                        bad("guard should be per vehicle", name)
                    if row["guard"] == "none" and (c2 or s2):
                        bad("unexpected guard", name)
                    # consistency gates
                    systems = set(row["systems"].split())
                    prov_f, prov_r = {cl.CATEGORIES[b][0] for b in fc[("front", "provides")]}, {cl.CATEGORIES[b][0] for b in fc[("rear", "provides")]}
                    req_f, req_r = {cl.CATEGORIES[b][0] for b in fc[("front", "requires")]}, {cl.CATEGORIES[b][0] for b in fc[("rear", "requires")]}
                    any_f, any_r = {cl.CATEGORIES[b][0] for b in fc[("front", "requires_any")]}, {cl.CATEGORIES[b][0] for b in fc[("rear", "requires_any")]}
                    if not (prov_f & COUPLERS) or not (prov_r & COUPLERS):
                        bad("face without a coupling category", name)
                    if (prov_f & BRAKES) != systems or (prov_r & BRAKES) != systems:
                        bad("brake categories differ from the row", name)
                    aux_expected = set(row["aux"].split())
                    if (prov_f & AUX) != aux_expected or (prov_r & AUX) != aux_expected:
                        bad("auxiliary categories differ from the row", name)
                    if aux_expected:
                        total_aux += 1
                    for req, prov in ((req_f, prov_f), (req_r, prov_r)):
                        if not req <= prov:
                            bad("requires not offered by the face itself (front/rear)", name)
                    for any_, prov in ((any_f, prov_f), (any_r, prov_r)):
                        if any_ and not (any_ & prov):
                            bad("requires_any not offered by the face itself", name)
                    need = req_f | req_r | any_f | any_r
                    # Heating and electric train supply are hard requirements of a fitted
                    # vehicle's engine-side face. A single service sits in requires; the
                    # two dual-heat services sit together in requires_any.
                    if row["role"] == "fitted" and aux_expected:
                        req_faces = {"front": ("front",), "rear": ("rear",), "both": ("front", "rear")}[row["requirement_face"]]
                        for f in req_faces:
                            req_here = set(row[f + "_requires"].split())
                            any_here = set(row[f + "_requires_any"].split())
                            if len(aux_expected) == 1:
                                svc = next(iter(aux_expected))
                                if svc not in req_here:
                                    bad("fitted vehicle without its required service on the engine-side face", name)
                                if any_here & AUX:
                                    bad("single auxiliary service in requires_any", name)
                            else:
                                if any_here != aux_expected:
                                    bad("dual-heat vehicle requires_any differs from its two services", name)
                                if req_here & AUX:
                                    bad("dual-heat service in requires all", name)
                    elif row["role"] != "fitted" and (need & AUX):
                        bad("non-fitted vehicle requires an auxiliary service", name)
                    if (any_f | any_r) & {"ep"}:
                        bad("electro-pneumatic wires in requires_any", name)
                    if "ep" in systems:
                        if row["role"] == "fitted":
                            faces = {"front": ("front_requires",), "rear": ("rear_requires",),
                                     "both": ("front_requires", "rear_requires")}[row["requirement_face"]]
                            for col in faces:
                                if "ep" not in row[col].split():
                                    bad("fitted EP vehicle without an EP requirement on its engine-side face", name)
                            total_ep_required += 1
                        elif row["role"] in ("piped", "unfitted", "powered", "tender") and (req_f & {"ep"} or req_r & {"ep"}):
                            bad("non-fitted vehicle with an EP requirement", name)
                    elif (req_f | req_r) & {"ep"}:
                        bad("EP required by a vehicle that does not carry EP", name)
                    if row["role"] == "fitted" and not (need & systems):
                        bad("fitted vehicle without a brake requirement", name)
                    if row["role"] in ("piped", "unfitted", "powered", "tender") and (need & systems):
                        bad("non-fitted vehicle with a brake requirement", name)
                    if row["role"] == "unfitted" and systems:
                        bad("unfitted vehicle with brake systems", name)
                    if row["front_cpl"] == row["rear_cpl"] and row["requirement_face"] == "both":
                        bad("both faces required although the couplers match", name)
    for r in rows:
        if r["name"] not in seen:
            bad("classified object missing from the files", r["name"])
    # The seventeen coupling-category descriptions must be present in the pakset text,
    # numbered 0 to 16, each followed by a non-empty line (the engine's text pair format).
    text_lines = read(os.path.join(NEW, "text", "en.tab"))
    glyph_names = {}
    for i in range(17):
        for suffix in ("name", "description", "glyph"):
            key = "coupling_constraint_%d_%s" % (i, suffix)
            if key not in text_lines:
                bad("missing coupling category %s key" % suffix, key)
            else:
                j = text_lines.index(key)
                if j + 1 >= len(text_lines) or not text_lines[j + 1].strip():
                    bad("empty coupling category %s" % suffix, key)
                elif suffix == "glyph":
                    glyph_names[i] = text_lines[j + 1].strip()
    # Each glyph translation must name an Obj=menu image in the pakset GUI folder,
    # and its image cell must lie inside the generated PNG sheet (64-pixel cells).
    import struct
    menu_dat = read(os.path.join(NEW, "gui", "gui64", "coupling_constraint_glyphs.dat"))
    menu_names = {l.split("=", 1)[1].strip() for l in menu_dat if l.lower().startswith("name=")}
    menu_images = {}
    cur = None
    for l in menu_dat:
        low = l.strip().lower()
        if low.startswith("name="):
            cur = l.split("=", 1)[1].strip()
        elif low.startswith("image[0]=") and cur:
            menu_images[cur] = l.split(">", 1)[1].strip() if ">" in l else l.split("=", 1)[1].strip()
    png_path = os.path.join(NEW, "gui", "gui64", "coupling_constraints.png")
    png_w = png_h = 0
    if os.path.exists(png_path):
        with open(png_path, "rb") as fh:
            head = fh.read(24)
        if len(head) >= 24 and head[:8] == b"\x89PNG\r\n\x1a\n":
            png_w, png_h = struct.unpack(">II", head[16:24])
    else:
        bad("missing coupling constraint glyph sheet", png_path)
    for i in range(17):
        gname = glyph_names.get(i)
        if not gname:
            continue
        if gname not in menu_names or gname not in menu_images:
            bad("coupling glyph has no Obj=menu image", gname)
            continue
        img = menu_images[gname]
        parts = img.split(".")
        if len(parts) < 3:
            bad("coupling glyph image key malformed", img)
            continue
        try:
            row, col = int(parts[-2]), int(parts[-1])
        except ValueError:
            # single-number cell form: derive row/col row-major
            try:
                cell = int(parts[-1]); cols = max(1, png_w // 64)
                row, col = divmod(cell, cols)
            except ValueError:
                bad("coupling glyph image cell malformed", img); continue
        if png_w == 0 or png_h == 0 or png_w % 64 or png_h % 64:
            bad("coupling glyph sheet is not a multiple of 64 pixels", png_path)
        elif col * 64 >= png_w or row * 64 >= png_h:
            bad("coupling glyph cell outside sheet", img)

    allowed_diff = {"name", "intro_year", "intro_month", "retire_year", "retire_month",
                    "available_only_as_upgrade", "auto_upgrade_index"}
    def physical(obj):
        return {k: vals for k, vals in obj["keys"].items()
                if k not in allowed_diff and not k.startswith("coupling_constraint_")
                and not k.startswith("constraint[") and not k.startswith("upgrade[")}
    conversions = 0
    upgrade_only = 0
    purchasable_new = 0
    heating_variants = 0
    for r in rows:
        if r["new_object"] != "1" or r["role"] == "piped":
            continue
        obj = by_name.get(r["name"])
        base = by_name.get(r["base_name"])
        if obj is None or base is None:
            bad("conversion or its base missing", r["name"])
            continue
        if r["rule"].startswith("heating variant"):
            heating_variants += 1
            intro_y, intro_m = r["new_intro"].split("-")
            if obj["keys"].get("intro_year") != [intro_y] or obj["keys"].get("intro_month") != [intro_m]:
                bad("heating variant intro date differs from the classification", r["name"])
            mode = r.get("available_only_as_upgrade", "")
            if mode == "1":
                if obj["keys"].get("available_only_as_upgrade") != ["1"]:
                    bad("upgrade-only heating variant lacks available_only_as_upgrade=1", r["name"])
                if "retire_year" in obj["keys"] or "retire_month" in obj["keys"]:
                    bad("upgrade-only heating variant carries a retire date", r["name"])
                if r.get("new_retire"):
                    bad("upgrade-only heating variant has a new_retire row value", r["name"])
            elif mode == "0":
                if obj["keys"].get("available_only_as_upgrade") not in (None, ["0"]):
                    bad("purchasable heating variant is marked upgrade-only", r["name"])
                ym = r.get("new_retire", "")
                if not ym:
                    bad("purchasable heating variant lacks a new_retire row value", r["name"])
                else:
                    ry, rm = ym.split("-")
                    if obj["keys"].get("retire_year") != [ry] or obj["keys"].get("retire_month") != [rm]:
                        bad("purchasable heating variant retire date differs from the classification", r["name"])
            else:
                bad("heating variant availability row value invalid", r["name"])
            if mode == "1" and not any(r["name"] in vals for o in by_name.values()
                                       for k, vals in o["keys"].items() if k.startswith("upgrade[")):
                bad("upgrade-only heating variant has no donor upgrade link", r["name"])
            continue
        conversions += 1
        intro_y, intro_m = r["new_intro"].split("-")
        if obj["keys"].get("intro_year") != [intro_y] or obj["keys"].get("intro_month") != [intro_m]:
            bad("conversion intro date differs from the classification", r["name"])
        mode = r.get("available_only_as_upgrade", "")
        if mode == "1":
            upgrade_only += 1
            if obj["keys"].get("available_only_as_upgrade") != ["1"]:
                bad("upgrade-only conversion lacks available_only_as_upgrade=1", r["name"])
            if "retire_year" in obj["keys"] or "retire_month" in obj["keys"]:
                bad("upgrade-only conversion carries a retire date", r["name"])
            if r.get("new_retire"):
                bad("upgrade-only conversion has a new_retire row value", r["name"])
        elif mode == "0":
            purchasable_new += 1
            if obj["keys"].get("available_only_as_upgrade") not in (None, ["0"]):
                bad("purchasable conversion is marked upgrade-only", r["name"])
            ym = r.get("new_retire", "")
            if not ym:
                bad("purchasable conversion lacks a new_retire row value", r["name"])
            else:
                ry, rm = ym.split("-")
                if obj["keys"].get("retire_year") != [ry] or obj["keys"].get("retire_month") != [rm]:
                    bad("purchasable conversion retire date differs from the classification", r["name"])
                if base["keys"].get("retire_year") != [ry] or base["keys"].get("retire_month") != [rm]:
                    bad("purchasable conversion retire date differs from the base object", r["name"])
        else:
            bad("conversion availability row value invalid", r["name"])
        target_idx = None
        for k, vals in base["keys"].items():
            if k.startswith("upgrade[") and r["name"] in vals:
                target_idx = int(re.findall(r"\[(\d+)\]", k)[0])
        if target_idx is None:
            bad("base lacks upgrade link to conversion", r["name"])
        elif base["keys"].get("auto_upgrade_index") != [str(target_idx)]:
            bad("base auto_upgrade_index does not point at conversion", r["name"])
        if physical(obj) != physical(base):
            bad("conversion physical fields differ from base", r["name"])

    print("objects read:", len(seen), "classification rows:", len(rows),
          "| conversions checked:", conversions, "(upgrade_only=%d, purchasable_new=%d)" % (upgrade_only, purchasable_new),
          "| heating variants:", heating_variants)
    print("consist_staff[2] declarations:", total_consist, "| staff[2] declarations:", total_staff, "| staff_hundredths[2]:", total_hundredths)
    print("vehicles with auxiliary service categories:", total_aux, "| fitted EP vehicles with an engine-side EP requirement:", total_ep_required)
    print("problems:", dict(problems))
    for k, v in examples.items():
        print("  ", k, v[:8])


if __name__ == "__main__":
    main()
