"""Inventory of every rail (track, narrow gauge, maglev, tram) Obj=vehicle in New/.

Writes rail-inventory.csv, brake-comments.txt and a summary to the directory given as the
first argument (ai/temp by default). The file is the input of the other tools.
"""
import csv
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = r"C:\Users\James E. Petts\Documents\Development\Simutrans\PakBritain sources"
NEW = os.path.join(ROOT, "New")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "ai", "temp")
FOLDERS = ["trains", "narrowgauge", "london-underground", "maglev", "trams"]

KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*(?:\[[^\]]*\])*)\s*=\s*(.*)$")
BRAKE_WORDS = re.compile(
    r"brake|vacuum|westinghouse|air[- ]brak|fitted|unfitted|coupl|buckeye|screw|instanter|"
    r"three[- ]link|chain|steam[- ]heat|steam heating|ETS|ETH|electric (?:train )?(?:supply|heating)|"
    r"guard|clarke|smith|electro[- ]pneumatic|\bEP\b",
    re.I,
)


def read_text(path):
    with open(path, "rb") as fh:
        raw = fh.read()
    for enc in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("latin-1", "replace")


def parse_objects(text):
    """Yield (file_header_comments, object_header_comments, [(key, value, inline_comment)])."""
    lines = text.split("\n")
    file_header = []
    pending = []
    objs = []
    cur = None
    for raw in lines:
        line = raw.rstrip("\r")
        stripped = line.strip()
        if stripped.startswith("#"):
            if cur is None:
                pending.append(stripped)
            else:
                cur["comments"].append(stripped)
            continue
        if not stripped:
            continue
        m = KEY.match(stripped)
        if not m:
            continue
        key, value = m.group(1), m.group(2)
        if key.lower() == "obj":
            cur = {"comments": [], "fields": [("obj", value.strip(), "")]}
            objs.append((pending, cur))
            pending = []
            continue
        if cur is None:
            pending.append(stripped)
            continue
        inline = ""
        if "#" in value:
            idx = value.index("#")
            inline = value[idx + 1 :].strip()
            value = value[:idx]
        cur["fields"].append((key, value.strip(), inline))
    return objs, file_header, pending


def idx_key(key):
    return [int(x) for x in re.findall(r"\[(\d+)\]", key)]


def main():
    rows = []
    brake_lines = []
    face_counts = Counter()
    list_lengths = Counter()
    per_folder = Counter()
    for folder in FOLDERS:
        base = os.path.join(NEW, folder)
        for dirpath, _dirs, files in os.walk(base):
            for fn in sorted(files):
                if not fn.lower().endswith(".dat"):
                    continue
                path = os.path.join(dirpath, fn)
                rel = os.path.relpath(path, NEW).replace("\\", "/")
                text = read_text(path)
                objs, _fh, _tail = parse_objects(text)
                for header, obj in objs:
                    if not any(k.lower() == "obj" for k, _v, _c in obj["fields"]):
                        pass
                    f = {}
                    lists = defaultdict(dict)
                    inlines = defaultdict(list)
                    for key, value, inline in obj["fields"]:
                        lk = key.lower()
                        if "[" in lk and idx_key(lk):
                            head = lk[: lk.rindex("[")]
                            i = idx_key(lk)[-1]
                            lists[head][i] = value
                        else:
                            if lk in f and isinstance(f[lk], list):
                                f[lk].append(value)
                            elif lk in f:
                                f[lk] = [f[lk], value]
                            else:
                                f[lk] = value
                        if inline:
                            inlines[lk].append(inline)
                    if (f.get("obj") or "").lower() != "vehicle":
                        continue
                    name = f.get("name", "")
                    wt = f.get("waytype", "")

                    def face(prefix):
                        d = lists.get(prefix, {})
                        vals = [d[i] for i in sorted(d)]
                        if not vals:
                            kind = "empty"
                        elif len(vals) == 1 and vals[0].lower() == "any":
                            kind = "any"
                        elif len(vals) == 1 and vals[0].lower() == "none":
                            kind = "none"
                        elif any(v.lower() == "none" for v in vals):
                            kind = "named+none"
                        else:
                            kind = "named"
                        return kind, vals

                    pk, pv = face("constraint[prev]")
                    nk, nv = face("constraint[next]")
                    face_counts[("prev", pk)] += 1
                    face_counts[("next", nk)] += 1
                    list_lengths[len(pv)] += 1
                    list_lengths[len(nv)] += 1
                    upgrades = [lists["upgrade"][i] for i in sorted(lists.get("upgrade", {}))]
                    staff = {}
                    for head in ("staff", "staff_hundredths", "driver", "consist_staff"):
                        for i, v in sorted(lists.get(head, {}).items()):
                            staff[f"{head}[{i}]"] = v
                    comments = header + obj["comments"]
                    rel_comments = [c for c in comments if BRAKE_WORDS.search(c)]
                    for c in rel_comments:
                        brake_lines.append(f"{rel}\t{name or '(file header)'}\t{c}")
                    for key in ("brake_force",):
                        for c in inlines.get(key, []):
                            if BRAKE_WORDS.search(c):
                                brake_lines.append(f"{rel}\t{name}\t{key}= {c}")
                    rows.append(
                        {
                            "file": rel,
                            "name": name,
                            "waytype": wt,
                            "engine_type": f.get("engine_type", ""),
                            "freight": f.get("freight", ""),
                            "intro": f"{f.get('intro_year','')}-{f.get('intro_month','')}",
                            "retire": f"{f.get('retire_year','')}-{f.get('retire_month','')}",
                            "brake_force": f.get("brake_force", ""),
                            "brake_force_comment": " | ".join(inlines.get("brake_force", [])),
                            "weight": f.get("weight", ""),
                            "speed": f.get("speed", ""),
                            "power": f.get("power", ""),
                            "bidirectional": f.get("bidirectional", ""),
                            "can_lead_from_rear": f.get("can_lead_from_rear", ""),
                            "has_front_cab": f.get("has_front_cab", ""),
                            "has_rear_cab": f.get("has_rear_cab", ""),
                            "multiple_working_type": f.get("multiple_working_type", ""),
                            "staff": "; ".join(f"{k}={v}" for k, v in staff.items()),
                            "prev_kind": pk,
                            "prev_n": len(pv),
                            "prev_list": " ; ".join(pv),
                            "next_kind": nk,
                            "next_n": len(nv),
                            "next_list": " ; ".join(nv),
                            "upgrades": " ; ".join(upgrades),
                            "header_comments": " || ".join(comments),
                            "brake_comments": " || ".join(rel_comments),
                        }
                    )
                    per_folder[folder] += 1

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "rail-inventory.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(OUT, "brake-comments.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(brake_lines))

    print("objects per folder:", dict(per_folder), "total", len(rows))
    print("faces:", dict(sorted(face_counts.items())))
    print("list lengths (prev/next combined):", dict(sorted(list_lengths.items())))
    print("objects with brake_force:", sum(1 for r in rows if r["brake_force"] != ""))
    print("brake_force values:", Counter(r["brake_force"] for r in rows).most_common(15))
    print("staff[2]=1:", sum(1 for r in rows if "staff[2]=1" in r["staff"]))
    print("any hundredths:", sum(1 for r in rows if "staff_hundredths" in r["staff"]))
    print("brake comment lines:", len(brake_lines))


if __name__ == "__main__":
    main()
