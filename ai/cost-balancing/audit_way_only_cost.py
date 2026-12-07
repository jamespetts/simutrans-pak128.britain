# -*- coding: utf-8 -*-
"""Audit every Obj=way section in New/ways for the way_only_cost field.

The field is defined in New/ai/objects/way.md.  It is the way-alone component
of an elevated way whose `cost` also carries the structure.  On a ground-level
way it must be absent, so the engine default makes it equal to `cost`.

The legacy elevated list is the set of Obj=way sections that carried
`way_only_cost` before commit e01f6b504 (2026-11-29).  That commit wrote the
field to 1,973 files, including every ground-level rail way, using a 51.76 per
cent "renewal share" from wb_fv_pass78.  The list below is the state at
07784f384, the last commit before the pass, and the values are the 2015/track
component values that the pass overwrote.

Run from the workspace root:
    py -3 New/ai/cost-balancing/audit_way_only_cost.py
"""
from __future__ import annotations

import csv
import os
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parent.parent
WAYS = NEW / "ways"
OUT_ALL = HERE / "way-only-cost-audit-2026-12-07.csv"
OUT_USERS = HERE / "way-only-cost-users-2026-12-07.csv"

# name -> the way_only_cost at 07784f384 (the last pre-pass tree).
LEGACY_ELEVATED = {
    "BrickViaductEarlyElevated": 40000,
    "BrickViaductElevatedNarrow": 12000,
    "BrickViaductElevated": 55000,
    "ConcreteViaductElevatedNarrow": 15500,
    "ConcreteViaductElevated175": 140000,
    "ConcreteViaductElevated200": 150000,
    "ConcreteViaductElevated225": 175000,
    "ConcreteViaductElevatedHS": 250000,
    "IronGirderElevatedNarrow": 9500,
    "IronGirderElevated": 46500,
    "IronGirderElevatedRoad": 40000,
    "Concrete_Maglev_Track_Elevated": 600000,
    "Economical_Concrete_Maglev_Track_Elevated": 400000,
    "WoodTrestleElevatedRoad": 2000,
    "WoodTrestleElevated": 30000,
    "WoodenTretleElevatedNarrow": 6000,
}

# Mothballed ways are ground-level ways with cost=0.  They keep only their
# alignment; the surface must be renewed at the active way cost before opening.
# way_only_cost is not a reopening-cost field, so these rows are not legitimate
# users.  The names are kept only to identify them in the report.
MOTH_BALLED_NAMES = {
    "rail-mothballed",
    "rail-narrow-mothballed",
    "TramTrack-mothballed",
    "mothballed_road",
}

# Elevated ways added after the 2015 list, which therefore have no 2015
# value.  They are still legitimate users of the field; the value below is the
# nearest same-family track component and is marked ESTIMATE until the
# elevated-way pass measures the structure/way split.
POST_2015_ELEVATED = {
    "MasonryViaductElevated": 55000,
    "MasonryViaductElevatedNarrow": 12000,
    "ConcreteViaductElevatedRoad": 40000,
}

FEATURES = HERE / "infrastructure-features.csv"


def elevated_names():
    """The `elevated=yes` names from the feature inventory."""
    if not FEATURES.exists():
        return set()
    with FEATURES.open(encoding="utf-8-sig", newline="") as fh:
        return {
            (row.get("name") or "").strip()
            for row in csv.DictReader(fh)
            if (row.get("elevated") or "").strip().lower() == "yes"
        }

FIELDS = (
    "name",
    "waytype",
    "intro_year",
    "intro_month",
    "retire_year",
    "cost",
    "way_only_cost",
    "maintenance",
    "upgrade_group",
    "wear_capacity",
    "topspeed",
    "max_weight",
)

_obj = re.compile(r"^Obj\s*=\s*(.*)$", re.I)
_field = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$")


def sections(path: Path):
    """Yield (obj, fields, start_line) for each Obj= section."""
    obj = None
    fields = {}
    start = 0
    with path.open("r", encoding="utf-8-sig", errors="replace") as fh:
        for lineno, raw in enumerate(fh, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            m = _obj.match(line)
            if m:
                if obj is not None:
                    yield obj, fields, start
                obj = m.group(1).strip()
                fields = {}
                start = lineno
                continue
            if obj is None:
                continue
            m = _field.match(line)
            if m:
                key, value = m.group(1).lower(), m.group(2).strip()
                if key in FIELDS and key not in fields:
                    fields[key] = value
    if obj is not None:
        yield obj, fields, start


def as_int(value):
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return None


def main():
    rows = []
    elevated = elevated_names()
    for path in sorted(WAYS.glob("*.dat")):
        rel = path.relative_to(NEW).as_posix()
        for obj, fields, start in sections(path):
            if obj.strip().lower() != "way":
                continue
            name = fields.get("name", "")
            way_only = as_int(fields.get("way_only_cost"))
            legacy = name in LEGACY_ELEVATED
            is_elevated = (
                name in elevated
                or name in LEGACY_ELEVATED
                or name in POST_2015_ELEVATED
            )
            mothballed = name in MOTH_BALLED_NAMES
            if is_elevated:
                legitimate = "elevated"
            else:
                legitimate = ""
            restore = LEGACY_ELEVATED.get(name, POST_2015_ELEVATED.get(name, ""))
            rows.append(
                {
                    "file": rel,
                    "section_line": start,
                    "name": name,
                    "waytype": fields.get("waytype", ""),
                    "intro_year": fields.get("intro_year", ""),
                    "retire_year": fields.get("retire_year", ""),
                    "cost": fields.get("cost", ""),
                    "way_only_cost": fields.get("way_only_cost", ""),
                    "maintenance": fields.get("maintenance", ""),
                    "upgrade_group": fields.get("upgrade_group", ""),
                    "wear_capacity": fields.get("wear_capacity", ""),
                    "topspeed": fields.get("topspeed", ""),
                    "max_weight": fields.get("max_weight", ""),
                    "legacy_elevated": "yes" if legacy else "no",
                    "post_2015_elevated": "yes" if (is_elevated and not legacy) else "no",
                    "legacy_2015_way_only_cost": LEGACY_ELEVATED.get(name, ""),
                    "elevated_restore_value": restore if is_elevated else "",
                    "mothballed": "yes" if mothballed else "no",
                    "legitimate_use": legitimate,
                    "delinquent": "yes" if (way_only is not None and not legitimate) else "no",
                }
            )

    columns = list(rows[0].keys()) if rows else []
    for out, data in (
        (OUT_ALL, rows),
        (OUT_USERS, [r for r in rows if r["way_only_cost"] != ""]),
    ):
        with out.open("w", encoding="utf-8-sig", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=columns)
            writer.writeheader()
            writer.writerows(data)

    users = [r for r in rows if r["way_only_cost"] != ""]
    delinquent = [r for r in users if r["delinquent"] == "yes"]
    missing_elevated = [
        r for r in rows
        if r["legitimate_use"] == "elevated" and r["way_only_cost"] == ""
        and str(r["elevated_restore_value"]) not in ("", "0", "None")
    ]
    missing_mothballed = []
    print(f"Obj=way sections: {len(rows)}")
    print(f"way_only_cost present: {len(users)}")
    print(f"  elevated: {sum(1 for r in users if r['legitimate_use'] == 'elevated')}"
          f" (legacy {sum(1 for r in users if r['legacy_elevated'] == 'yes')},"
          f" post-2015 {sum(1 for r in users if r['post_2015_elevated'] == 'yes')})")
    print(f"  mothballed (not legitimate): {sum(1 for r in users if r['mothballed'] == 'yes')}")
    print(f"  delinquent: {len(delinquent)}")
    if missing_elevated:
        print("elevated sections missing the field:")
        for r in missing_elevated:
            print(f"  {r['name']} ({r['file']}) -> {r['elevated_restore_value']}")
    print("\nDelinquent group by waytype:")
    counts = {}
    for r in delinquent:
        counts[r["waytype"]] = counts.get(r["waytype"], 0) + 1
    for waytype, count in sorted(counts.items()):
        print(f"  {waytype or '(blank)'}: {count}")
    print(f"\nWrote {OUT_ALL.relative_to(NEW)}")
    print(f"Wrote {OUT_USERS.relative_to(NEW)}")


if __name__ == "__main__":
    main()
