# -*- coding: utf-8 -*-
"""Check the seeded overhaul residual of a major-overhaul target CSV.

A 2026-12-22 non-road target CSV multiplies a class interval by a residual
`1 + h x FNV-1a_u(seed string)`. This script checks the three ways that residual can be
wrong and, unless `--no-tree` is given, checks the targets against the live `.dat` tree.

- `group-residual`: with the sector's clear variant tokens
  (`overhaul_design_key.SECTOR_VARIANT_TOKENS`), two objects whose names differ only by
  those tokens are variants of one design and must carry the identical seed string and the
  identical factor in every interval row's `basis`. A row of a zero-cost section is not
  compared: it carries 0 by the zero-cost rule and no residual.
- `graded-residual`: a row whose `grade` is MEASURED, STATED or DERIVED must not carry a
  residual factor other than 1.0000.
- `hash-without-effect`: a `basis` that prints a hash or a draw must also show the factor
  it produced, and that factor must differ from 1. A basis that mentions a hash without
  printing its value (for example "no seeded draw") prints neither and is not flagged.
- `tree`: the live `.dat` value of `(base_name, field)` equals the target value.

The four generators write the residual into the interval basis in these forms:

| Sector    | Seed string and draw                            | Factor                                             |
|-----------|-------------------------------------------------|----------------------------------------------------|
| steam     | `1+0.08*FNV-1a(<seed>)=<factor>`                | the number after the seed string                    |
| traction  | `draw on '<seed>' = <draw>`                     | `1 + h x u = <factor>` or `h=<h> gives <factor>`   |
| carriage  | `1 + <h> x FNV-1a_u('<seed>') = <factor>`       | the number after the seed string                    |
| water     | `family hash FNV1a_u(<seed>)=<draw>`            | `family distance factor 1+0.06*hash = <factor>`     |
| air       | `family hash FNV1a_u(<seed>)=<draw>`            | `residual factor 1+0.05*hash = <factor>`            |

Usage:
    py -3 New/ai/cost-balancing/validate_overhaul_residuals.py <target.csv>
    py -3 New/ai/cost-balancing/validate_overhaul_residuals.py <target.csv> --no-tree
    py -3 New/ai/cost-balancing/validate_overhaul_residuals.py <target.csv> --sector waterair
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import vehicle_families as vf  # noqa: E402
from overhaul_design_key import name_variant_groups  # noqa: E402

INTERVAL_FIELDS = ('max_distance_between_overhauls', 'max_months_between_overhauls')
GRADED = ('MEASURED', 'STATED', 'DERIVED')
SECTOR_PARTS = {
    'steam': ('steam',),
    'traction': ('traction',),
    'carriage': ('carriage',),
    'waterair': ('water', 'air'),
}
SECTOR_HINTS = (
    ('water-air', 'waterair'), ('water_air', 'waterair'),
    ('steam', 'steam'), ('traction', 'traction'), ('carriage', 'carriage'),
)
# A factor that prints as 1.0000 or 1.00000 is 1 as printed.
SHOWS_ONE = 5e-5

# The seed string and the number printed with it: FNV-1a(seed)=factor in steam and
# carriage, FNV1a_u(seed)=draw in water and air, and the draw of the traction text.
SEED_RE = re.compile(
    r"(?:FNV-?1a(?:_u)?\((?P<seed>[^)]*)\)|draw on '(?P<quoted>[^']*)')"
    r"\s*=\s*(?P<number>[-+]?\d+(?:\.\d+)?)")
# The factor where it is printed separately from the draw.
FACTOR_RE = {
    'traction': re.compile(r"(?:1 \+ h x u = |h=\d+\.\d+ gives )(\d+\.\d+)"),
    'water': re.compile(r"family distance factor 1\+0\.06\*hash = (\d+\.\d+)"),
    'air': re.compile(r"residual factor 1\+0\.05\*hash = (\d+\.\d+)"),
}


def infer_sector(rows: list[dict], path: Path) -> str | None:
    """The sector from the CSV's name and its `sheet` column, or None when unsure."""
    found = set()
    for text in {path.name.lower()} | {(r.get('sheet') or '').lower() for r in rows}:
        for needle, sector in SECTOR_HINTS:
            if needle in text:
                found.add(sector)
    return found.pop() if len(found) == 1 else None


def part_of(row: dict, sector: str) -> str:
    """The token list that applies to a row: the two parts of waterair differ."""
    if sector != 'waterair':
        return sector
    dat = (row.get('dat_file') or '').lower()
    if dat.startswith('boats/'):
        return 'water'
    if dat.startswith('air/'):
        return 'air'
    raise SystemExit('cannot tell water from air for %s' % dat)


def parse_residual(basis: str, part: str) -> dict:
    """Return `{printed, seed, factor}` for one interval basis."""
    m = SEED_RE.search(basis)
    if not m:
        return {'printed': False, 'seed': None, 'factor': None}
    seed = m.group('seed') if m.group('seed') is not None else m.group('quoted')
    seed = seed.strip().strip("'\"")
    number = float(m.group('number'))
    if part in FACTOR_RE:
        f = FACTOR_RE[part].search(basis)
        factor = float(f.group(1)) if f else None
    else:
        factor = number
    return {'printed': True, 'seed': seed, 'factor': factor}


def shows_one(factor: float | None) -> bool:
    return factor is not None and abs(factor - 1.0) < SHOWS_ONE


def number_or_text(text: str):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def check_groups(rows: list[dict], sector: str, defects: list[str]) -> int:
    """Compare the seed string and factor inside every name-evident group."""
    names_by_part: dict[str, list[str]] = {}
    basis_by_name: dict[str, dict] = {}
    for row in rows:
        if row['field'] not in INTERVAL_FIELDS:
            continue
        part = part_of(row, sector)
        name = row['base_name']
        names_by_part.setdefault(part, [])
        if name not in names_by_part[part]:
            names_by_part[part].append(name)
        basis_by_name.setdefault(name, {})[row['field']] = row
    groups_checked = 0
    for part, names in sorted(names_by_part.items()):
        variant = name_variant_groups(names, part)
        for group in sorted({members for members in variant.values() if len(members) > 1},
                            key=lambda members: members[0].lower()):
            seen: list[tuple[str, str, object, object]] = []
            for name in group:
                for field in INTERVAL_FIELDS:
                    row = basis_by_name.get(name, {}).get(field)
                    if row is None:
                        continue
                    if (number_or_text(row['value']) or 0) == 0:
                        continue  # a zero-cost section carries no residual
                    r = parse_residual(row['basis'], part)
                    seen.append((name, field, r['seed'] if r['printed'] else None,
                                 r['factor'] if r['printed'] else None))
            if not seen:
                continue
            groups_checked += 1
            keys = {(seed, factor) for _n, _f, seed, factor in seen}
            if len(keys) > 1:
                detail = '; '.join(
                    '%s %s [%s, %s]' % (name, field,
                                        seed if seed is not None else 'no seed string',
                                        '%.5f' % factor if factor is not None
                                        else 'no factor' if seed is not None else 'none')
                    for name, field, seed, factor in seen)
                defects.append('group-residual: %s group {%s} carries %d different '
                               '(seed string, factor) values: %s'
                               % (part, ', '.join(group), len(keys), detail))
    return groups_checked


def check_rows(rows: list[dict], sector: str, defects: list[str]) -> int:
    """Check the row-level defects; return the number of rows that print a residual."""
    printed = 0
    for row in rows:
        part = part_of(row, sector)
        r = parse_residual(row['basis'], part)
        if not r['printed']:
            continue
        printed += 1
        where = '%s %s' % (row['base_name'], row['field'])
        if r['factor'] is None:
            defects.append('hash-without-effect: %s prints a draw on %r but no factor'
                           % (where, r['seed']))
            continue
        if shows_one(r['factor']):
            defects.append('hash-without-effect: %s prints a draw on %r whose factor is '
                           '%.5f' % (where, r['seed'], r['factor']))
        if row['grade'].strip().upper() in GRADED and not shows_one(r['factor']):
            defects.append('graded-residual: %s is graded %s and carries the residual '
                           'factor %.5f on %r'
                           % (where, row['grade'].strip().upper(), r['factor'], r['seed']))
    return printed


def check_tree(rows: list[dict], defects: list[str]) -> int:
    """Compare every target value with the live `.dat` value."""
    live = {d['name']: d for d in vf.vehicles(NEW)}
    checked = 0
    for row in rows:
        d = live.get(row['base_name'])
        if d is None:
            defects.append('tree: %s is not a live section' % row['base_name'])
            continue
        checked += 1
        live_value = (d.get(row['field']) or '').strip()
        target_value = row['value'].strip()
        same = False
        a, b = number_or_text(live_value), number_or_text(target_value)
        if a is not None and b is not None:
            same = a == b
        else:
            same = live_value == target_value
        if not same:
            defects.append('tree: %s %s is %r in the tree and %r in the target'
                           % (row['base_name'], row['field'], live_value, target_value))
    return checked


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('targets', type=Path)
    ap.add_argument('--sector', choices=sorted(SECTOR_PARTS),
                    help='the sector whose clear variant tokens apply '
                         '(inferred from the file name and sheet when omitted)')
    ap.add_argument('--no-tree', action='store_true',
                    help='skip the comparison with the live .dat tree')
    args = ap.parse_args()

    with args.targets.open(encoding='utf-8-sig', newline='') as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        print('%s: no rows' % args.targets)
        return 1
    missing = {'dat_file', 'base_name', 'field', 'value', 'grade', 'basis'} - set(rows[0])
    if missing:
        print('%s: missing columns %s' % (args.targets, sorted(missing)))
        return 1
    sector = args.sector or infer_sector(rows, args.targets)
    if sector is None:
        print('%s: cannot infer the sector; pass --sector' % args.targets)
        return 1

    defects: list[str] = []
    printed = check_rows(rows, sector, defects)
    groups = check_groups(rows, sector, defects)
    tree_rows = 0
    if not args.no_tree:
        tree_rows = check_tree(rows, defects)

    counts = {}
    for line in defects:
        kind = line.split(':', 1)[0]
        counts[kind] = counts.get(kind, 0) + 1
    for line in defects[:60]:
        print(line)
    if len(defects) > 60:
        print('... and %d more defects' % (len(defects) - 60))
    print('%s: sector=%s rows=%d objects=%d rows_with_a_residual=%d groups_checked=%d '
          'tree_rows_checked=%d defects=%d%s'
          % (args.targets.name, sector, len(rows), len({r['base_name'] for r in rows}),
             printed, groups, tree_rows, len(defects),
             '' if not counts else ' (' + ', '.join('%s=%d' % kv for kv in sorted(counts.items()))
             + ')'))
    return 1 if defects else 0


if __name__ == '__main__':
    raise SystemExit(main())
