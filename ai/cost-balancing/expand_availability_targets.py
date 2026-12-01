"""Expand class-level availability target rows to every object in the class.

The area agents wrote one row per class (representative object + class_scope rule).
`dat_pass.py` writes one object per row, so the class row must be expanded first.

Usage:
    py -3 New/ai/cost-balancing/expand_availability_targets.py <class-targets.csv> <out.csv> [--approve TEXT]

The class-to-object map comes from the applied
`New/ai/cost-balancing/availability-differentiated-targets.csv` (starting_availability rows).
Availability fields are expanded; other fields are passed through unchanged.

Member-name matching uses lookarounds `(?<!\\w)...(?!\\w)`, not `\\b`. A `\\b` fails after a
name ending in `)` or `-`, silently dropping the object; the lookarounds are required.
"""
import argparse
import csv
import re
from collections import defaultdict

OLD = "New/ai/cost-balancing/availability-differentiated-targets.csv"
AVAIL = {"starting_availability", "minimum_availability",
         "availability_decay_start_km"}
FIELDS = [
    "dat_file", "base_name", "obj", "field", "value", "grade", "basis", "source",
    "conversion", "method", "confidence", "anchor", "anchor_years", "class",
    "class_scope", "class_share", "status", "approved_by", "approved_date",
    "comment", "value_low", "value_high",
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("targets")
    ap.add_argument("out")
    ap.add_argument("--approve", default="")
    ap.add_argument("--skip-zero-decay", action="store_true",
                    help="drop availability_decay_start_km=0 rows (no-op comments)")
    ap.add_argument("--no-name-filter", action="store_true",
                    help="do not narrow a class to the names quoted in class_scope")
    args = ap.parse_args()

    old = list(csv.DictReader(open(OLD, encoding="utf-8-sig")))
    by_class = defaultdict(set)
    current = {}
    for r in old:
        if r["field"] == "starting_availability":
            by_class[r["class"]].add((r["dat_file"], r["base_name"]))
            current[(r["dat_file"], r["base_name"])] = r["value"].strip()

    rows = list(csv.DictReader(open(args.targets, encoding="utf-8-sig")))
    out = []
    seen = set()
    for r in rows:
        if args.skip_zero_decay and r["field"] == "availability_decay_start_km" \
                and r["value"].strip() in ("0", "0.0"):
            continue
        if args.approve and not (r.get("approved_by") or "").strip():
            r["approved_by"] = args.approve
        if r["field"] not in AVAIL:
            out.append(r)
            continue
        members = sorted(by_class.get(r["class"], []))
        m = re.search(r"currently at (\d+)", r.get("class_scope", ""))
        if m:
            want = m.group(1)
            filtered = [x for x in members if current.get(x) == want]
            if filtered:
                members = filtered
        scope = r.get("class_scope", "")
        if not args.no_name_filter:
            # (?<!\w) ... (?!\w) rather than \b...\b: a name ending in ")" or "-"
            # (e.g. MercedesCitaroG(Front)) can never satisfy a trailing \b, which
            # silently dropped such members. Fixed 2026-12-01 by the road pass.
            named = [x for x in members
                     if re.search(r"(?<!\w)" + re.escape(x[1]) + r"(?!\w)", scope)]
            if named:
                members = named
        if not members:
            out.append(r)
            continue
        for dat_file, base_name in members:
            key = (dat_file, base_name, r["field"])
            if key in seen:
                continue
            seen.add(key)
            row = dict(r)
            row["dat_file"] = dat_file
            row["base_name"] = base_name
            out.append(row)

    with open(args.out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(out)
    print(f"{len(rows)} class rows -> {len(out)} object rows")


if __name__ == "__main__":
    main()
