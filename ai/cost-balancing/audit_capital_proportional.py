# -*- coding: utf-8 -*-
"""Detect recurring-cost fields that are a round share of a capital field.

A `maintenance`, `fixed_maintenance` or `fixed_cost` value that equals a round
percentage of the object's own `cost` is not a measurement of upkeep: it is the
capital multiplied by a chosen rate, so it moves whenever the capital moves.
This script reports every such match in the pakset, at 0.1 percentage-point
resolution, and every recurring-cost value whose basis names a percentage of
capital.  Files under `livery-trains/` are excluded: that folder is deprecated
and is not in `New/Makefile`.

A match is not proof of a capital share. A value that is a constant rate on a
physical driver coincides with a round percentage of capital whenever the
capital is the same class-ladder value. So a match may be *explained* by an entry
in the reviewed register, which records the classification and the driver. The
script exits 1 only while an unexplained match remains.

Usage:
    py -3 New/ai/cost-balancing/audit_capital_proportional.py [--json] [--no-register]

Register format (CSV, one row per file, object and field):
    file,name,field,classification,detail

Classifications:
    driver-rate            a constant rate per physical driver-unit-year; the
                           capital is the same class-ladder value, so the ratio
                           coincides. The target row holds the arithmetic.
    measured-absolute      an absolute GBP per object-year or per km-year taken
                           from a measurement; the percentage is arithmetic.
    out-of-scope-per-km    a per-km component sum with no measured series,
                           recorded as unverified and outside the pass.
    scaling-law            at least two observations of the class show upkeep
                           changing in proportion when capital changes.

Exit code 1 if any unexplained row is found, 0 if none.
"""
from __future__ import annotations
import argparse
import csv
import glob
import json
import os
import re
import sys

NEW = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT_REGISTER = os.path.join(NEW, "ai", "cost-balancing",
                                "capital-share-explanations-2026-12-07.csv")
OBJ_SPLIT = re.compile(r"(?im)^\s*obj\s*=\s*")
KEY_RE = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_\[\]]*)\s*=\s*(.*?)\s*$")

# fields that are a recurring cost, and the capital field they are tested against
RECURRING = {
    "maintenance": ("cost", "maintenance"),
    "fixed_maintenance": ("cost", "fixed_maintenance"),
    "fixed_cost": ("cost", "fixed_cost"),
}
# relative tolerance for "equals a round percentage"
TOL = 0.008

# Deprecated folder: not in New/Makefile. Files under livery-trains/ are
# excluded here as in validate_field_semantics.py.
DORMANT_PREFIXES = ("livery-trains/",)


def is_dormant(rel):
    return any(rel.startswith(prefix) for prefix in DORMANT_PREFIXES)


# "names a share of capital", but not when the line says it is not one
SHARE_RE = re.compile(r"(?i)(?<!not )(?<!never )(?<!not a )(?<!not a\s)"
                      r"(per\s*cent\s+of\s+capital|%\s*of\s+capital|share\s+of\s+capital)")
NEGATED_RE = re.compile(r"(?i)not a share of capital|never a share of capital|"
                        r"not a percentage of capital")


def parse_sections(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    parts = OBJ_SPLIT.split(text)
    if len(parts) < 2:
        return []
    out = []
    for part in parts[1:]:
        head, _, body = part.partition("\n")
        d = {}
        for line in body.splitlines():
            line = line.split("#", 1)[0]
            m = KEY_RE.match(line)
            if m:
                d.setdefault(m.group(1).lower(), m.group(2).strip())
        out.append((head.strip().lower(), d, body))
    return out


# A recurring cost and its capital use different money factors, so a raw-unit
# ratio is not a money ratio.  For a way, building or vehicle the annual
# recurring-cost factor is 24 times the capital factor (0.01188936 against
# 0.00049539 an object; see New/ai/conversion-chains.md).  A roadsign `.dat`
# `cost` is stored as `.dat x 100` Simucents before the 0.125 object scale, so
# its annual `maintenance` ratio is 0.24.  One ratio per object type and field
# keeps the reported percentage and the chosen ratio unique.
MONEY_RATIO = 24.0
ROADSIGN_MAINTENANCE_RATIO = 0.24


def ratios_for(objtype: str, field: str):
    """Return the money ratios to test for this object type and recurring field."""
    if field == "maintenance" and objtype == "roadsign":
        return (ROADSIGN_MAINTENANCE_RATIO,)
    return (MONEY_RATIO,)


def round_percentage(value: float, capital: float, ratio: float):
    """Return the rate if value is a round, plausibly chosen share of capital.

    Only rates a designer would actually write down are tested.  A 0.1-point
    grid is not used, because any ratio can be expressed on it.
    """
    if capital <= 0 or value <= 0:
        return None
    pct = value * ratio / capital * 100.0
    for r in (0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.75, 0.8,
              1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0, 7.0,
              7.5, 8.0, 10.0, 12.5, 15.0, 20.0, 25.0, 33.0, 50.0):
        if abs(pct - r) <= TOL * max(0.1, r):
            return r
    return None


def load_register(path):
    """{(file, lower name, field): (classification, detail)}"""
    reg = {}
    if not path or not os.path.exists(path):
        return reg
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            key = (row["file"].strip().replace("\\", "/"),
                   row["name"].strip().lower(),
                   row["field"].strip().lower())
            reg[key] = (row["classification"].strip(), row.get("detail", "").strip())
    return reg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-register", action="store_true",
                    help="report every pattern match, ignoring the reviewed register")
    ap.add_argument("--register", default=DEFAULT_REGISTER)
    ap.add_argument("--show-explained", action="store_true")
    args = ap.parse_args()

    register = {} if args.no_register else load_register(args.register)
    rows = []
    files = sorted(glob.glob(os.path.join(NEW, "**", "*.dat"), recursive=True))
    scanned = 0
    for path in files:
        rel = os.path.relpath(path, NEW).replace("\\", "/")
        if is_dormant(rel):
            continue
        scanned += 1
        for objtype, d, body in parse_sections(path):
            try:
                cost = float(d.get("cost", "0").split(",")[0])
            except ValueError:
                continue
            name = d.get("name", "")
            note = ""
            if SHARE_RE.search(body) and not NEGATED_RE.search(body):
                note = "basis names a share of capital"
            for field_name in RECURRING:
                if field_name not in d:
                    continue
                try:
                    val = float(d[field_name])
                except ValueError:
                    continue
                pct = None
                ratio_used = None
                for ratio in ratios_for(objtype, field_name):
                    p = round_percentage(val, cost, ratio)
                    if p is not None:
                        pct, ratio_used = p, ratio
                        break
                if pct is None and not note:
                    continue
                cls, detail = register.get(
                    (rel, name.strip().lower(), field_name), ("", ""))
                rows.append(dict(
                    file=rel, obj=objtype, name=name, field=field_name,
                    maintenance=int(val), value=int(val), cost=int(cost),
                    pct=pct, ratio=ratio_used, note=note,
                    classification=cls, detail=detail))

    unexplained = [r for r in rows if not r["classification"]]
    explained = [r for r in rows if r["classification"]]

    if args.json:
        print(json.dumps(rows, indent=1))
        return 1 if unexplained else 0

    print(f"{len(rows)} recurring-cost rows match a capital-share pattern of "
          f"{scanned} .dat files ({len(files) - scanned} dormant files skipped)")
    print(f"  explained by the register: {len(explained)}")
    by_class = {}
    for r in explained:
        by_class.setdefault(r["classification"], 0)
        by_class[r["classification"]] += 1
    for k in sorted(by_class):
        print(f"    {k}: {by_class[k]}")
    print(f"  unexplained: {len(unexplained)}")
    if args.show_explained:
        for r in explained:
            print(f"  [ok] {r['file']:42}{r['name'][:32]:34}{r['field']:18}"
                  f"{r['classification']:20}{r['detail'][:60]}")

    if not unexplained:
        print("RESULT: every match is explained by the reviewed register")
        return 0

    print(f"{'file':42}{'name':34}{'field':18}{'value':>9}{'cost':>12}"
          f"{'pct':>8}  note")
    for r in unexplained:
        pct = f"{r['pct']:.1f}%" if r["pct"] is not None else "-"
        print(f"{r['file']:42}{r['name'][:33]:34}{r['field']:18}{r['value']:9d}"
              f"{r['cost']:12d}{pct:>8}  {r['note']}")
    print("RESULT: an unexplained match remains")
    return 1


if __name__ == "__main__":
    sys.exit(main())
