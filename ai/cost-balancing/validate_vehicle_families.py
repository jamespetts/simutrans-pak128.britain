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
import re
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
    'upgrade_price', 'max_distance_between_overhauls', 'overhauls_before_max_cost',
    'overhaul_month_tenths',
]

# The special trailer bodies carry plant the measured general-freight FTA line excludes.
# Their value is the general sibling's line used as a floor: the chassis upkeep and the
# chassis refurbishment cannot be cheaper than the general body's. Check the continuous
# fields and both ends of the overhaul event against the general sibling.
TRAILER_FLOOR_FIELDS = [
    'fixed_cost', 'runningcost', 'initial_overhaul_cost', 'max_overhaul_cost',
]


def trailer_stem(family: str) -> str:
    return re.sub(r'-\d+$', '', family)


def trailer_floor_defects(registry, tree):
    """Return (stems checked, defects) for the special-body trailer floor.

    A defect is a special-body member whose `fixed_cost`, `runningcost`,
    `initial_overhaul_cost` or `max_overhaul_cost` is below the highest general-body
    value for the same trailer stem. The highest general value is the floor because a
    stem can carry more than one general family (the Eagle has a bulk/long body and a
    longer piece body with a higher capital).
    """
    groups = defaultdict(list)
    for r in registry:
        if r['waytype'] != 'road' or 'trailer' not in r['base_name'].lower():
            continue
        groups[(trailer_stem(r['family']), r.get('body', ''))].append(r['base_name'])
    defects = []
    stems = 0
    for stem in sorted({s for s, _ in groups}):
        general = groups.get((stem, 'general'), [])
        specials = [(body, names) for (s, body), names in sorted(groups.items())
                    if s == stem and body != 'general']
        if not general or not specials:
            continue
        stems += 1
        floor = {}
        for field in TRAILER_FLOOR_FIELDS:
            values = [field_value(tree[n], field) for n in general if n in tree]
            numbers = [v for v in values if isinstance(v, int)]
            floor[field] = max(numbers) if numbers else None
        for body, names in specials:
            for field in TRAILER_FLOOR_FIELDS:
                if floor[field] is None:
                    continue
                for name in names:
                    if name not in tree:
                        continue
                    value = field_value(tree[name], field)
                    if not isinstance(value, int) or value < floor[field]:
                        defects.append((stem, body, field, name, value, floor[field]))
    return stems, defects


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

    # `upgrade_price` is charged only when an existing vehicle is converted into this
    # one. Only a vehicle named by a live `upgrade[i]` is a conversion target; a
    # donor, or a sibling variant that is never upgraded into, has no price to
    # compare. `vf.vehicles()` keeps every `upgrade[i]` key on the donor section.
    upgrade_targets = {value.strip().casefold()
                       for d in vf.vehicles(args.root)
                       for key, value in d.items()
                       if re.fullmatch(r'upgrade\[\d+\]', key) and value.strip()}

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
            checked_names = names
            if field == 'upgrade_price':
                checked_names = [n for n in names if n.casefold() in upgrade_targets]
                if len(checked_names) < 2:
                    continue
            values = {field_value(tree[n], field) for n in checked_names}
            if len(values) > 1:
                defects.append((label, field, checked_names, values))

    print('families_checked=%d defects=%d' % (checked, len(defects)))
    for family, field, names, values in defects:
        print('  %-40s %-32s %s' % (family, field, sorted(values, key=str)))
        for n in names:
            print('      %-46s %s' % (n, field_value(tree[n], field)))

    floor_stems, floor_defects = trailer_floor_defects(registry, tree)
    print('trailer_floor_stems=%d trailer_floor_defects=%d'
          % (floor_stems, len(floor_defects)))
    for stem, body, field, name, value, floor in floor_defects:
        print('  %-32s %-14s %-24s %s < %s (floor)'
              % (stem, body, field, value, floor))
        print('      %-46s %s' % (name, value))

    if args.csv:
        with args.csv.open('w', encoding='utf-8', newline='') as fh:
            w = csv.writer(fh)
            w.writerow(['family', 'field', 'values', 'members'])
            for family, field, names, values in defects:
                w.writerow([family, field, '|'.join(map(str, sorted(values, key=str))), '|'.join(names)])
            for stem, body, field, name, value, floor in floor_defects:
                w.writerow(['%s [%s] floor' % (stem, body), field,
                            '%s<floor %s' % (value, floor), name])
        print('defect table written to %s' % args.csv)
    return 1 if (defects or floor_defects) else 0


if __name__ == '__main__':
    raise SystemExit(main())
