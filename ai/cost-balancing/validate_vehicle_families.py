# -*- coding: utf-8 -*-
"""Fail when two objects of one physical asset disagree on their cost fields.

The asset unit is `vehicle-families.csv`. Every multi-member family whose members are
paid vehicles must carry the same `cost`, `fixed_cost`, `runningcost`, the overhaul
fields and the upgrade price. A difference means the cost model has estimated one
asset on two different bases, which is the defect the 2026-11-30 vehicle pass
corrects.

Run after every `.dat` pass:
    py -3 New/ai/cost-balancing/validate_vehicle_families.py
    py -3 New/ai/cost-balancing/validate_vehicle_families.py --csv ai/temp/variant-defects.csv
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import vehicle_families as vf

FIELDS = [
    'cost', 'fixed_cost', 'runningcost', 'initial_overhaul_cost', 'max_overhaul_cost',
    'upgrade_cost', 'max_distance_between_overhauls', 'overhauls_before_max_cost',
    'overhaul_month_tenths',
]


def field_value(d, field):
    text = (d.get(field, '') or '').strip()
    if text == '':
        return ''
    try:
        return int(float(text))
    except ValueError:
        return text


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root', type=Path, default=NEW)
    ap.add_argument('--registry', type=Path, default=vf.REGISTRY)
    ap.add_argument('--csv', type=Path, help='write one row per defect')
    ap.add_argument('--targets', type=Path,
                    help='apply this target CSV in memory before checking; nothing is written')
    args = ap.parse_args()

    registry = vf.read_registry(args.registry)
    by_name = {r['base_name']: r for r in registry}
    tree = {d['name']: d for d in vf.vehicles(args.root)}

    touched = set()
    if args.targets:
        # Simulate the pass: the target row is the value the `.dat` file would carry
        # after `dat_pass.py`. A target that leaves a family disagreement is refused
        # before anything is written. Only the families the target touches are checked;
        # the full-tree check without --targets remains the final guard.
        applied = 0
        with args.targets.open(encoding='utf-8-sig', newline='') as fh:
            for row in csv.DictReader(fh):
                name = (row.get('base_name') or '').strip()
                field = (row.get('field') or '').strip()
                value = (row.get('value') or '').strip()
                status = (row.get('status') or '').strip().lower()
                if not name or not field or value == '' or status in ('withdrawn', 'rejected'):
                    continue
                if name in tree:
                    tree[name][field] = value
                    applied += 1
                reg = by_name.get(name)
                if reg:
                    body = reg.get('body', '') if reg.get('waytype') == 'road' else ''
                    touched.add((reg['family'], body))
        print('targets applied in memory: %d; families touched: %d'
              % (applied, len(touched)))

    families = defaultdict(list)
    for r in registry:
        # A road trailer's body type is a different asset where the body carries its
        # own plant. Check equality within a body type, not across body types.
        body = r.get('body', '') if r.get('waytype') == 'road' else ''
        families[(r['family'], body)].append(r)

    defects = []
    checked = 0
    for (family, body), members in sorted(families.items()):
        if len(members) < 2:
            continue
        if all(m['kind'] in ('hold', 'zero') for m in members):
            continue
        label = family + ((' [' + body + ']') if body else '')
        if args.targets and (family, body) not in touched:
            continue
        names = [m['base_name'] for m in members if m['base_name'] in tree]
        if len(names) < 2:
            continue
        checked += 1
        for field in FIELDS:
            values = {field_value(tree[n], field) for n in names}
            if len(values) > 1:
                defects.append((label, field, names, values))

    print('families_checked=%d defects=%d' % (checked, len(defects)))
    for family, field, names, values in defects:
        print('  %-40s %-32s %s' % (family, field, sorted(values)))
        for n in names:
            print('      %-46s %s' % (n, field_value(tree[n], field)))

    if args.csv:
        with args.csv.open('w', encoding='utf-8', newline='') as fh:
            w = csv.writer(fh)
            w.writerow(['family', 'field', 'values', 'members'])
            for family, field, names, values in defects:
                w.writerow([family, field, '|'.join(map(str, sorted(values))), '|'.join(names)])
        print('defect table written to %s' % args.csv)
    return 1 if defects else 0


if __name__ == '__main__':
    raise SystemExit(main())
