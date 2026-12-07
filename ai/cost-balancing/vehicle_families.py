# -*- coding: utf-8 -*-
"""Define the physical-asset families used by the vehicle cost model.

A **vehicle asset** is the physical hull, airframe, body or locomotive that incurs
capital and maintenance cost. A **variant** is one `Obj=vehicle` section that sells
that asset in one configuration: a cargo fit, a mail fit, a passenger fit or a livery.
The cost model must select capital, annual maintenance and the overhaul profile once
per asset and assign them to every variant. This module is the single definition of
that asset unit.

The key is (normalised name stem, physical specification, purchase cost). Two objects
join the same family only when they share all of those. A variant that changes the
physical asset - a different engine, a different body, a different hull - therefore
becomes a different family automatically.

Role words (dining, observation, brake, TPO, restaurant) and multi-part words (front,
rear, middle, centre, tender, panto, bogie) deliberately break a family: those objects
are different vehicles or different sections of a consist, not cargo fits of one
asset.

The registry is `vehicle-families.csv`, one row per vehicle object. It is generated
by this module and reviewed; the validator refuses an object that is not registered.

Usage:
    py -3 New/ai/cost-balancing/vehicle_families.py --write
    py -3 New/ai/cost-balancing/vehicle_families.py --check
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]
REGISTRY = Path(__file__).resolve().parent / 'vehicle-families.csv'

# A cargo or fit suffix is removed from the name to obtain the asset stem. The list is
# deliberately finite: an unknown suffix leaves the object in its own family, which is
# the safe result. Add a suffix only when a real cargo/fit variant needs it.
CARGO_SUFFIXES = [
    'high-density', 'fast-freight', 'passenger', 'livestock', 'container', 'parcel',
    'bulk', 'cool', 'long', 'piece', 'cars', 'mail', 'post', 'oil', 'fluid', 'goods',
    'milk', 'fish', 'meat', 'grain', 'coal', 'iron', 'steel', 'timber', 'wood',
    'pax', 'mixed', 'freight', 'cargo', 'empty',
]

# Role words describe a different vehicle body or a different section of a consist.
# They break the family before the cargo suffix is removed.
ROLE_WORDS = [
    'dining', 'observation', 'brake', 'tpo', 'restaurant', 'kitchen', 'buffet',
    'sleeping', 'composite', 'saloon', 'parlour', 'inspection', 'royal',
    'front', 'rear', 'middle', 'centre', 'center', 'tender', 'bogie', 'panto',
    'motor', 'driving', 'driving-motor', 'dmbs', 'dtcl', 'dms',
]

# A body word names a physically different body on the same chassis. The milk tank
# is the one case in the current tree: its body needs a longer works visit than the
# open fast-freight wagon, so it is a different asset for the overhaul duration.
# Add a word only when the body difference is real; a cargo name alone is not one.
BODY_WORDS = ['milk']

# A road body type is a real asset difference where the body carries its own plant:
# refrigeration, pumping, hydraulic decks or livestock pens. The measured general-freight
# line covers the flatbed, dropside and box bodies only; the plant-bearing bodies are a
# separate family even when two bodies share the same purchase price. The body is read
# from the name or the `freight` key, so a rigid lorry and a trailer with the same
# specialist body are separated in the same way.
ROAD_BODY = (
    ('cool', 'refrigerated'),
    ('meat', 'refrigerated'),
    ('fish', 'refrigerated'),
    ('fluid', 'tanker'),
    ('oil', 'tanker'),
    ('tanker', 'tanker'),
    ('livestock', 'livestock'),
    ('cars', 'carrier'),
    ('autos', 'carrier'),
    ('milk', 'tank'),
)


def body_type(d: dict) -> str:
    if (d.get('waytype', '') or '').lower() != 'road':
        return ''
    text = ((d.get('name', '') or '') + ' ' + (d.get('freight', '') or '')).lower()
    for token, body in ROAD_BODY:
        if token in text:
            return body
    return 'general'

LIVERY = re.compile(
    r'\((?:cc|maroon|silver|m|br|bw|lner|lms|gwr|sr|ner|ger|gnr|lbscr|secr|lswr|'
    r'cr|fr|hr|lyr|mr|nsr|rhdr|wcp|ncb|nce|brs|lte|lt|met|district|lul|tyne|glasgow|'
    r'edinburgh|manchester|sheffield|blackpool|liverpool|leeds|birmingham|cardiff|'
    r'swansea|hull|newcastle|sunderland|bristol|plymouth|southampton|dover|folkestone|'
    r'harwich|hook|ostend|calais|boulogne|dieppe|rotterdam|antwerp|hamburg|bremerhaven|'
    r'leith|aberdeen|dundee|inverness|oban|mallaig|kyle|stornoway|lerwick|kirkwall|'
    r'stromness|belfast|dublin|cork|rosslare|fishguard|hollyhead|heysham|barrow|'
    r'workington|whitehaven|silloth|carlisle|middlesbrough|tees|hartlepool|blyth|tyne|'
    r'wear|humber|grimsby|immingham|goole|scunthorpe|doncaster|york|wakefield|barnsley|'
    r'chesterfield|nottingham|derby|leicester|peterborough|norwich|ipswich|colchester|'
    r'chelmsford|southend|tilbury|london|kent|sussex|surrey|hampshire|dorset|devon|'
    r'cornwall|somerset|wilts|berks|bucks|oxon|glos|hereford|worcester|warwick|staffs|'
    r'derbys|notts|lincs|norfolk|suffolk|essex|herts|beds|cambs|hunts|northants|rutland|'
    r'leics|salop|cheshire|lancs|yorks|durham|northumberland|cumberland|westmorland|'
    r'anglesey|caernarfon|merioneth|cardigan|pembroke|carmarthen|glamorgan|monmouth|'
    r'brecon|radnor|montgomery|flint|denbigh)\)'
)

# The date of introduction and retirement is a scheduling and fit detail, not a
# physical difference between two configurations of one asset. A mail or cargo fit
# introduced years after the passenger version is still the same airframe or hull.
# The purchase cost and the physical specification carry the asset identity.
SPEC_KEYS = [
    'waytype', 'engine_type', 'speed', 'power', 'weight', 'length', 'cost',
]


def read_sections(path: Path):
    """Yield (line_number, dict) for each `Obj=vehicle` section in a `.dat` file."""
    with path.open(encoding='utf-8-sig', errors='replace') as fh:
        lines = fh.readlines()
    cur: dict[str, str] = {}
    start = 1
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if not s or s.startswith('#') or '=' not in s:
            continue
        key, value = s.split('=', 1)
        key = key.strip().lower()
        value = value.split('#', 1)[0].strip()
        if key == 'obj' and cur.get('obj'):
            yield start, cur
            cur = {}
            start = i
        cur[key] = value
    if cur:
        yield start, cur


def vehicles(root: Path = NEW):
    """Every vehicle section in the tree, with its file and line."""
    out = []
    for path in sorted(root.rglob('*.dat')):
        if '.git' in path.parts:
            continue
        rel = path.relative_to(root).as_posix()
        for line, d in read_sections(path):
            if d.get('obj', '').lower() == 'vehicle':
                d = dict(d)
                d['dat_file'] = rel
                d['line'] = line
                out.append(d)
    return out


def normalise_name(name: str) -> str:
    """Lower-case, remove a livery suffix, and collapse separators."""
    n = name.strip().lower()
    n = LIVERY.sub('', n)
    n = re.sub(r'[()]', ' ', n)
    n = re.sub(r'[\s_\-]+', '-', n).strip('-')
    return n


def has_role(name: str) -> bool:
    low = name.lower()
    return any(w in low for w in ROLE_WORDS + BODY_WORDS)


def strip_cargo(name: str) -> str:
    """Remove a trailing cargo/fit suffix, with or without a separator."""
    n = normalise_name(name)
    changed = True
    while changed:
        changed = False
        for suffix in CARGO_SUFFIXES:
            for sep in ('-', ''):
                if n.endswith(sep + suffix):
                    n = n[:-(len(suffix) + len(sep))]
                    changed = True
                    break
            if changed:
                break
    return n


def spec(d: dict) -> tuple:
    return tuple((d.get(k, '') or '').strip().lower() for k in SPEC_KEYS)


def kind(d: dict) -> str:
    """A human label for the object's place in its family."""
    name = d.get('name', '')
    low = name.lower()
    freight = (d.get('freight', '') or '').lower()
    try:
        cost = float(d.get('cost', '') or 0)
    except ValueError:
        cost = 0.0
    if cost <= 0:
        # A hold is an attachment inside a paid hull; a rear/centre section is part of
        # a consist whose leading unit carries the capital. Neither is an asset.
        return 'hold' if 'hold' in (d.get('dat_file', '') or '') else 'zero'
    if has_role(name):
        return 'role'
    if 'high-density' in low:
        return 'high-density'
    if 'mail' in low or 'post' in low or 'tpo' in low:
        return 'mail'
    if 'passagier' in freight or 'passenger' in freight:
        return 'passenger'
    if freight and freight not in ('none', 'passagiere', 'post'):
        return 'cargo'
    return 'base'


def family_rows(all_vehicles) -> list[dict]:
    """Assign a family id to every vehicle and return registry rows.

    A role or multi-part object is always its own family. Every other object is grouped
    by (asset stem, physical specification). The specification includes the purchase
    cost, so an object the pakset prices differently is a different asset.
    """
    groups: dict[tuple, list] = defaultdict(list)
    for d in all_vehicles:
        name = d.get('name', '')
        if not name:
            continue
        body = body_type(d)
        if has_role(name):
            # A role section is not a cargo fit. Give it a unique family key.
            key = ('role', normalise_name(name), spec(d), body)
        else:
            stem = strip_cargo(name) or normalise_name(name)
            key = ('asset', stem, spec(d), body)
        groups[key].append(d)

    rows = []
    used = set()
    for key, members in groups.items():
        base = key[1]
        family = base
        n = 2
        while family in used:
            family = '%s-%d' % (base, n)
            n += 1
        used.add(family)
        for d in members:
            rows.append({
                'family': family,
                'body': body_type(d),
                'kind': kind(d),
                'base_name': d.get('name', ''),
                'engine_type': d.get('engine_type', ''),
                'dat_file': d.get('dat_file', ''),
                'line': d.get('line', ''),
                'waytype': d.get('waytype', ''),
                'freight': d.get('freight', ''),
                'cost': d.get('cost', ''),
                'payload': d.get('payload', ''),
                'capacity': d.get('capacity', ''),
                'weight': d.get('weight', ''),
                'length': d.get('length', ''),
                'speed': d.get('speed', ''),
                'power': d.get('power', ''),
                'intro_year': d.get('intro_year', ''),
                'retire_year': d.get('retire_year', ''),
                'note': '',
            })
    rows.sort(key=lambda r: (r['family'].lower(), r['base_name'].lower()))
    return rows


def write_registry(rows: list[dict], path: Path = REGISTRY) -> None:
    fields = ['family', 'body', 'kind', 'base_name', 'engine_type', 'dat_file', 'line',
              'waytype', 'freight', 'cost', 'payload', 'capacity', 'weight', 'length',
              'speed', 'power', 'intro_year', 'retire_year', 'note']
    with path.open('w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def read_registry(path: Path = REGISTRY) -> list[dict]:
    with path.open(encoding='utf-8-sig', newline='') as fh:
        return list(csv.DictReader(fh))


def check(all_vehicles, path: Path = REGISTRY) -> int:
    """Compare the tree with the registry. Returns the number of defects."""
    if not path.exists():
        print('registry missing: %s' % path)
        return 1
    reg = read_registry(path)
    by_name = {r['base_name']: r for r in reg}
    defects = 0
    for d in all_vehicles:
        name = d.get('name', '')
        if name not in by_name:
            print('unregistered vehicle: %s (%s:%s)' % (name, d.get('dat_file'), d.get('line')))
            defects += 1
    tree_names = {d.get('name', '') for d in all_vehicles}
    for r in reg:
        if r['base_name'] not in tree_names:
            print('registry row has no vehicle: %s' % r['base_name'])
            defects += 1
    fam = defaultdict(list)
    for r in reg:
        fam[r['family']].append(r)
    for f, members in fam.items():
        if len(members) > 1:
            specs = {(m['cost'], m['weight'], m['length'], m['speed'], m['power']) for m in members}
            if len(specs) > 1:
                print('family %s has inconsistent physical specifications: %s' % (f, sorted(specs)))
                defects += 1
    print('vehicles=%d registry_rows=%d families=%d multi_member=%d defects=%d' % (
        len(all_vehicles), len(reg), len(fam), sum(1 for v in fam.values() if len(v) > 1), defects))
    return defects


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write', action='store_true', help='regenerate vehicle-families.csv')
    ap.add_argument('--check', action='store_true', help='compare the tree with the registry')
    ap.add_argument('--root', type=Path, default=NEW)
    args = ap.parse_args()
    all_vehicles = vehicles(args.root)
    if args.write:
        rows = family_rows(all_vehicles)
        write_registry(rows)
        print('wrote %d rows to %s' % (len(rows), REGISTRY))
        counts = Counter(r['family'] for r in rows)
        print('families: %d; multi-member: %d; largest: %s' % (
            len(counts), sum(1 for c in counts.values() if c > 1),
            ', '.join('%s=%d' % (f, c) for f, c in counts.most_common(8))))
    if args.check:
        return check(all_vehicles)
    if not (args.write or args.check):
        ap.print_help()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
