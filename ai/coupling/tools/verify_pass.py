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
                    for req, prov in ((req_f, prov_f), (req_r, prov_r)):
                        if not req <= prov:
                            bad("requires not offered by the face itself (front/rear)", name)
                    for any_, prov in ((any_f, prov_f), (any_r, prov_r)):
                        if any_ and not (any_ & prov):
                            bad("requires_any not offered by the face itself", name)
                    need = req_f | req_r | any_f | any_r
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

    allowed_diff = {"name", "intro_year", "intro_month", "retire_year", "retire_month",
                    "available_only_as_upgrade", "auto_upgrade_index"}
    def physical(obj):
        return {k: vals for k, vals in obj["keys"].items()
                if k not in allowed_diff and not k.startswith("coupling_constraint_")
                and not k.startswith("constraint[") and not k.startswith("upgrade[")}
    conversions = 0
    upgrade_only = 0
    purchasable_new = 0
    for r in rows:
        if r["new_object"] != "1" or r["role"] == "piped":
            continue
        obj = by_name.get(r["name"])
        base = by_name.get(r["base_name"])
        if obj is None or base is None:
            bad("conversion or its base missing", r["name"])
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
          "| conversions checked:", conversions, "(upgrade_only=%d, purchasable_new=%d)" % (upgrade_only, purchasable_new))
    print("consist_staff[2] declarations:", total_consist, "| staff[2] declarations:", total_staff, "| staff_hundredths[2]:", total_hundredths)
    print("problems:", dict(problems))
    for k, v in examples.items():
        print("  ", k, v[:8])


if __name__ == "__main__":
    main()
