# -*- coding: utf-8 -*-
"""Validate road and bio overhaul rows against the fuel-class, design-key and calendar rules.

Four defects motivated this validator.

1. The 2026-12-14 road overhaul targets multiply the class interval by a pseudo-random
   factor computed from an FNV-1a hash of the object or family name. Two objects that are
   the same design apart from the engine fuel therefore received different intervals with
   no evidence, and the diesel variant could be given a shorter interval than the petrol
   one. The redesigned generator keys the residual on a **design key**: two objects share
   a key only where their names differ by nothing but an explicit variant token, and the
   key is the design key that `overhaul_design_key.design_keys()` returns for the object.
   A residual keyed on anything else is a defect.
2. Petrol and diesel road vehicles may not share an overhaul class. The difference between
   them must be a researched class point, not a residual inside one class, and two members
   of one name-evident variant group whose `engine_type` differs must be in different
   classes.
3. A road or bio object may carry a positive `max_months_between_overhauls` only where a
   register row states a specific source that this type of vehicle needs a true overhaul
   after a stated elapsed time. A regime that assumes the vehicle is in service does not
   qualify.
4. An object with no trigger at all - distance 0 and months 0 - may not carry an overhaul
   cost, because a paid works event can never be priced on it.

The validator reads a target CSV (the same schema `dat_pass.py` writes) and, unless
`--no-tree` is given, cross-checks the targets against the live `New/` tree so that the
check also runs on the applied values. Nothing is written apart from the optional `--csv`
defect table.

Usage:
    py -3 New/ai/cost-balancing/validate_road_overhaul.py
    py -3 New/ai/cost-balancing/validate_road_overhaul.py New/ai/cost-balancing/overhaul-road-bio-targets-2026-12-22.csv
    py -3 New/ai/cost-balancing/validate_road_overhaul.py <targets.csv> --csv ai/temp/road-overhaul-defects.csv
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
import vehicle_families as vf  # noqa: E402
import overhaul_design_key as odk  # noqa: E402

DEFAULT_TARGETS = sorted(HERE.glob('overhaul-road-bio-targets-*.csv'))[-1] \
    if sorted(HERE.glob('overhaul-road-bio-targets-*.csv')) else None
CALENDAR_REGISTER = HERE / 'road-overhaul-calendar-register.csv'

INTERVAL_FIELDS = ('max_distance_between_overhauls', 'max_months_between_overhauls')
OVERHAUL_FIELDS = INTERVAL_FIELDS + (
    'initial_overhaul_cost', 'max_overhaul_cost', 'overhauls_before_max_cost',
    'overhaul_month_tenths',
)

# The clause the redesigned generator writes into the basis of an interval row.
RESIDUAL_RE = re.compile(r'residual on design key (?P<key>\S+) factor (?P<factor>[0-9.]+)')
FUEL_FIELDS = ('petrol', 'diesel')
# The base classes that never join a design group.
UNGROUPED_CLASSES = ('R33', 'R34')
CHECKS = ('residual-key', 'fuel-variant-class', 'class-mixes-fuels', 'calendar-evidence',
          'zero-without-trigger', 'registered', 'tree')


def number(text):
    try:
        return float(str(text).strip())
    except (TypeError, ValueError):
        return None


def load_rows(path: Path):
    with path.open(encoding='utf-8-sig', newline='') as fh:
        return list(csv.DictReader(fh))


def class_of(fields: dict) -> str:
    """The class the target file gives the object, taken from any of its rows."""
    for row in fields.values():
        klass = (row.get('class') or '').strip()
        if klass:
            return klass
    return ''


def value_of(fields: dict, field: str):
    row = fields.get(field)
    return number(row.get('value')) if row is not None else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('targets', nargs='?', type=Path, default=DEFAULT_TARGETS)
    ap.add_argument('--calendar-register', type=Path, default=CALENDAR_REGISTER)
    ap.add_argument('--no-tree', action='store_true',
                    help='check the target rows only; do not cross-check the live .dat tree')
    ap.add_argument('--csv', type=Path, help='write one row per defect')
    args = ap.parse_args()

    if args.targets is None or not args.targets.exists():
        print('no road/bio target CSV found: %s' % args.targets)
        return 1

    rows = load_rows(args.targets)
    by_name = defaultdict(dict)
    for row in rows:
        name = (row.get('base_name') or '').strip()
        field = (row.get('field') or '').strip()
        if name and field in OVERHAUL_FIELDS and (row.get('value') or '').strip() != '':
            by_name[name][field] = row

    registry = vf.read_registry(vf.REGISTRY)
    reg = {r['base_name']: r for r in registry}
    tree = {d['name']: d for d in vf.vehicles(NEW)}

    defects = []          # (check, objects, detail)

    # ---- 0. every object is registered ---------------------------------------------
    for name in sorted(by_name):
        if name not in reg:
            defects.append(('registered', name, 'object is not in vehicle-families.csv'))

    # The design key is defined over the paid road objects that are neither horses nor
    # human-powered sections; horses and human-powered sections never join a group.
    group_names = sorted(
        name for name in by_name
        if name in reg and (reg[name].get('waytype') or '').lower() == 'road'
        and class_of(by_name[name]).split('-')[0] not in UNGROUPED_CLASSES)
    design = odk.design_keys(group_names, reg)

    # ---- 1. residual keys ----------------------------------------------------------
    observed: dict[str, tuple[str, str]] = {}
    measured_rows: set[str] = set()
    MEASURED_MARKER = 'measured class point: no in-class sub-duty, reliability or residual factor'
    for name in group_names:
        expected_key, members = design[name]
        found = []
        for field in INTERVAL_FIELDS:
            row = by_name[name].get(field)
            if row is None:
                continue
            basis = row.get('basis') or ''
            if MEASURED_MARKER in basis:
                if (row.get('grade') or '').strip().upper() != 'MEASURED':
                    defects.append((
                        'residual-key', name,
                        'object %s carries the measured class point marker but is graded %r'
                        % (name, row.get('grade'))))
                measured_rows.add(name)
                continue
            match = RESIDUAL_RE.search(basis)
            if match:
                found.append((field, match.group('key'), match.group('factor')))
        if name in measured_rows:
            continue
        if not found:
            if len(members) > 1:
                defects.append((
                    'residual-key', name,
                    'object %s (name-evident group: %s) carries no residual clause; every '
                    'member of the group must carry design key %s'
                    % (name, ', '.join(members), expected_key)))
            continue
        if len({k for _f, k, _v in found}) > 1 or len({v for _f, _k, v in found}) > 1:
            defects.append((
                'residual-key', name,
                'object %s (name-evident group: %s) carries more than one design key or '
                'factor across its interval rows: %s'
                % (name, ', '.join(members),
                   ', '.join('%s: %s/%s' % item for item in found))))
            continue
        key, factor = found[0][1], found[0][2]
        observed[name] = (key, factor)
        if key != expected_key:
            defects.append((
                'residual-key', name,
                'object %s (name-evident group: %s) is keyed on %r, but design_keys() '
                'gives %r' % (name, ', '.join(members), key, expected_key)))
    for members in sorted({design[n][1] for n in observed if len(design[n][1]) > 1},
                          key=lambda group: group[0].lower()):
        values = [(n, observed[n]) for n in members if n in observed]
        if len({pair for _n, pair in values}) > 1:
            named = ', '.join('%s=%s/%s' % (n, pair[0], pair[1]) for n, pair in values)
            defects.append((
                'residual-key', members[0],
                'the members of the name-evident group (%s) do not carry an identical '
                'design key and factor: %s' % (', '.join(members), named)))

    # ---- 2. a fuel variant may not share a class with its sibling ------------------
    for members in sorted({design[n][1] for n in group_names if len(design[n][1]) > 1},
                          key=lambda group: group[0].lower()):
        fuels = {n: (reg[n].get('engine_type') or '').strip().lower() for n in members}
        classes = {n: class_of(by_name[n]) for n in members}
        offending = [(a, b) for a in members for b in members
                     if a < b and fuels[a] != fuels[b]
                     and classes[a] and classes[a] == classes[b]]
        if offending:
            a, b = offending[0]
            defects.append((
                'fuel-variant-class', a,
                '%s (engine_type=%s) and %s (engine_type=%s) are members of the '
                'name-evident group (%s) and both carry class %s; a fuel variant must be '
                'its own class' % (a, fuels[a], b, fuels[b], ', '.join(members),
                                   classes[a])))

    # ---- 3. a class may not mix petrol and diesel --------------------------------
    class_fuels = defaultdict(dict)
    for name, fields in sorted(by_name.items()):
        r = reg.get(name)
        if r is None or r.get('waytype') != 'road':
            continue
        et = (r.get('engine_type') or '').lower()
        if et not in FUEL_FIELDS:
            continue
        row = fields.get('max_distance_between_overhauls')
        if row is None:
            continue
        class_fuels[(row.get('class') or '').strip()][name] = et
    for klass, members in sorted(class_fuels.items()):
        fuels = sorted(set(members.values()))
        if len(fuels) > 1:
            examples = ', '.join('%s=%s' % (n, members[n]) for n in sorted(members)[:6])
            defects.append(('class-mixes-fuels', klass,
                            'class holds %d petrol and diesel objects together (%d objects; %s): '
                            'the engine difference must be a researched class point'
                            % (len(members), len(members), examples)))

    # ---- 4. calendar trigger needs a specific elapsed-time source ----------------
    register = {}
    if args.calendar_register.exists():
        for row in load_rows(args.calendar_register):
            klass = (row.get('class') or '').strip()
            if klass:
                register.setdefault(klass, []).append(row)
    for name, fields in sorted(by_name.items()):
        row = fields.get('max_months_between_overhauls')
        if row is None:
            continue
        months = number(row.get('value'))
        if months is None or months <= 0:
            continue
        r = reg.get(name)
        d = tree.get(name) or {}
        engine_type = (r.get('engine_type') if r else '') or d.get('engine_type') or ''
        klass = (row.get('class') or '').strip()
        entries = register.get(klass, [])
        if not args.calendar_register.exists():
            defects.append(('calendar-evidence', name,
                            'max_months_between_overhauls=%g on class %r but no calendar '
                            'register exists at %s' % (months, klass, args.calendar_register)))
            continue
        acceptable = [e for e in entries
                      if (e.get('elapsed_time_specific') or '').strip().lower() == 'yes'
                      and (e.get('source') or '').strip()
                      and ((e.get('url') or '').strip()
                           or (engine_type.strip().lower() == 'bio'
                               and (e.get('grade') or '').strip().upper() == 'ESTIMATE'))
                      and (e.get('grade') or '').strip().upper() in ('MEASURED', 'STATED', 'DERIVED', 'ESTIMATE')]
        if not acceptable:
            defects.append(('calendar-evidence', name,
                            'max_months_between_overhauls=%g (engine_type=%s, class %r) has no '
                            'register row stating a specific elapsed-time source'
                            % (months, engine_type, klass)))

    # ---- 5. no trigger, no overhaul cost ------------------------------------------
    for name, fields in sorted(by_name.items()):
        distance = value_of(fields, 'max_distance_between_overhauls')
        months = value_of(fields, 'max_months_between_overhauls')
        if distance is None or months is None or distance != 0 or months != 0:
            continue
        for field in ('initial_overhaul_cost', 'max_overhaul_cost'):
            cost = value_of(fields, field)
            if cost is None:
                defects.append(('zero-without-trigger', name,
                                'distance 0 and months 0 but %s is not written'
                                % field))
            elif cost != 0:
                defects.append(('zero-without-trigger', name,
                                'distance 0 and months 0 but %s=%g'
                                % (field, cost)))

    # ---- 6. targets against the live tree -----------------------------------------
    if not args.no_tree:
        for name, fields in sorted(by_name.items()):
            d = tree.get(name)
            if d is None:
                defects.append(('tree', name, 'object is not in the live .dat tree'))
                continue
            for field, row in fields.items():
                live = (d.get(field) or '').strip()
                want = (row.get('value') or '').strip()
                if live == '' or number(live) != number(want):
                    defects.append(('tree', name,
                                    '%s: .dat carries %r, target row carries %r'
                                    % (field, live, want)))

    by_check = defaultdict(int)
    for check, _obj, _detail in defects:
        by_check[check] += 1

    print('targets=%s rows=%d objects=%d' % (args.targets.name, len(rows), len(by_name)))
    for check in CHECKS:
        print('%-22s %d' % (check, by_check[check]))
    print('defects=%d' % len(defects))
    for check, obj, detail in defects[:80]:
        print('  [%s] %-52s %s' % (check, obj, detail))
    if len(defects) > 80:
        print('  ... %d more' % (len(defects) - 80))

    if args.csv:
        args.csv.parent.mkdir(parents=True, exist_ok=True)
        with args.csv.open('w', encoding='utf-8', newline='') as fh:
            w = csv.writer(fh)
            w.writerow(['check', 'objects', 'detail'])
            for check, obj, detail in defects:
                w.writerow([check, obj, detail])
        print('defect table written to %s' % args.csv)

    return 1 if defects else 0


if __name__ == '__main__':
    raise SystemExit(main())
