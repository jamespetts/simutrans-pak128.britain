"""Parse every water vehicle object in the pakset and write a CSV census.

Reads New/boats/**.dat (four folders), splits on the '---' record separator,
and extracts the fields the movement and fuel models read. Writes
boats-census.csv beside this script and prints summary counts.
"""
import csv
import glob
import os
import re

PAKSET = r"C:\Users\James E. Petts\Documents\Development\Simutrans\PakBritain sources\New"
FOLDERS = ["boats", r"boats\holds", r"boats\boats192", r"boats\boats224"]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "boats-census.csv")

INT_FIELDS = [
    "speed", "power", "weight", "length", "tractive_effort", "gear",
    "fuel_per_km", "fuel_ref_weight", "fuel_model", "intro_year",
    "retire_year", "calibration_speed", "cut_off_speed", "range",
]
STR_FIELDS = ["name", "engine_type", "waytype", "freight"]


def split_records(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        lines = fh.read().splitlines()
    rec = []
    for line in lines:
        s = line.strip()
        if re.match(r"^-{2,}", s):
            if rec:
                yield rec
            rec = []
        else:
            rec.append(s)
    if rec:
        yield rec


def parse_record(lines):
    d = {}
    payload = 0
    has_payload_key = False
    for line in lines:
        if not line or line.startswith("#"):
            continue
        line = line.split("#", 1)[0].strip()
        if "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip().lower()
        val = val.strip()
        m = re.match(r"^payload(?:\[(\d+)\])?$", key)
        if m:
            has_payload_key = True
            try:
                payload += int(val)
            except ValueError:
                pass
            continue
        base = re.sub(r"\[[^\]]*\]", "", key)
        if base in INT_FIELDS or base in STR_FIELDS:
            d[base] = val
    if has_payload_key:
        d["payload"] = payload
    else:
        d["payload"] = 0
    return d


rows = []
for folder in FOLDERS:
    pattern = os.path.join(PAKSET, folder, "*.dat")
    for path in sorted(glob.glob(pattern)):
        rel = os.path.relpath(path, PAKSET).replace("\\", "/")
        for rec in split_records(path):
            d = parse_record(rec)
            if not d.get("name"):
                continue
            row = {"file": rel}
            for f in STR_FIELDS:
                row[f] = d.get(f, "")
            for f in INT_FIELDS + ["payload"]:
                raw = d.get(f, "")
                try:
                    row[f] = float(raw)
                except (TypeError, ValueError):
                    row[f] = ""
            rows.append(row)

cols = ["file"] + STR_FIELDS + INT_FIELDS + ["payload"]
with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    for r in rows:
        w.writerow(r)

print("objects:", len(rows))
powered = [r for r in rows if isinstance(r["power"], int) and r["power"] > 0]
print("with power>0:", len(powered))
print("with engine_type water/air:", len([r for r in rows if r["waytype"] not in ("", "water")]))
print("water waytype:", len([r for r in rows if r["waytype"] == "water"]))
print("tractive_effort set:", len([r for r in rows if r["tractive_effort"] != "" and r["tractive_effort"] != 0]))
print("gear set:", len([r for r in rows if r["gear"] != "" and r["gear"] != 64]))
print("air_resistance key present: n/a (not parsed)")

by_engine = {}
for r in rows:
    by_engine[r["engine_type"]] = by_engine.get(r["engine_type"], 0) + 1
print("engine_type counts:", sorted(by_engine.items(), key=lambda kv: -kv[1]))

fuelled = [r for r in rows if r["fuel_per_km"] != "" and r["fuel_per_km"] > 0]
print("fuel_per_km>0:", len(fuelled))
print("fuel_ref_weight set:", len([r for r in rows if r["fuel_ref_weight"] not in ("", 0)]))
print("fuel_model set:", len([r for r in rows if r["fuel_model"] not in ("", 0)]))

# Design speeds below the 36 km/h constant-force threshold
low = [r for r in powered if r["speed"] != "" and r["speed"] < 36 and not r["tractive_effort"]]
print("powered, speed<36 km/h, no tractive_effort:", len(low))
hi = [r for r in powered if r["speed"] != "" and r["speed"] >= 36 and not r["tractive_effort"]]
print("powered, speed>=36 km/h, no tractive_effort:", len(hi))
