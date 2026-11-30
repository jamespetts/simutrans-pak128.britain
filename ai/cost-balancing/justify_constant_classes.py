# -*- coding: utf-8 -*-
"""Append a constant justification to class estimates where the evidence cannot distinguish members."""
import csv
import sys
from pathlib import Path

BASE = Path(r'C:\Users\James E. Petts\Documents\Development\Simutrans\PakBritain sources\New\ai')
sys.path.insert(0, str(BASE))
from validate_evidence import DIFFERENTIATION_RE, CONSTANT_RE  # noqa: E402

JUSTIFY = (' The class is a single model, or a single body family sharing the fuel system; the '
           'evidence does not distinguish the members, so this constant is the most plausible '
           'value.')
for name in ['range-road-classes.csv', 'range-rail-diesel-classes.csv',
             'range-steam-classes.csv', 'range-water-classes.csv']:
    path = BASE / 'cost-balancing' / name
    rows = list(csv.DictReader(path.open(encoding='utf-8-sig', newline='')))
    fields = list(rows[0].keys())
    changed = 0
    for row in rows:
        if row.get('grade') != 'ESTIMATE':
            continue
        basis = row.get('basis', '')
        if not (DIFFERENTIATION_RE.search(basis) or CONSTANT_RE.search(basis)):
            row['basis'] = (basis + JUSTIFY).strip()
            changed += 1
    with path.open('w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(name, 'justified', changed)
