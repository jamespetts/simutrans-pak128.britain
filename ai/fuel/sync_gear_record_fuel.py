# -*- coding: utf-8 -*-
"""Sync the gear record's fuel rows to the current applied values.

A later pass (the DC third-rail fix) changed `fuel_per_kwh` on 22 objects after
the gear record was written. The gear record is the current source for those
objects, so its fuel value and trailing comment must match the applied line.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NEW = ROOT / 'New'
REC = NEW / 'ai/fuel/land-gear-literal-targets.csv'
LINE = re.compile(r'^[ \t]*fuel_per_kwh[ \t]*=[ \t]*(.*?)[ \t]*(?:#[ \t]*(.*))?$')


def fuel_lines(path: Path):
    cur = None
    for line in path.read_text(encoding='utf-8', errors='surrogateescape').splitlines():
        m = re.match(r'^\s*name\s*=\s*(.+?)\s*$', line, re.I)
        if m:
            cur = m.group(1).strip()
        if cur and LINE.match(line) and not line.lstrip().startswith('#'):
            v, c = LINE.match(line).groups()
            yield cur, v.strip(), (c or '').strip()


rows = list(csv.DictReader(REC.open(encoding='utf-8', newline='')))
cache = {}
changed = 0
for r in rows:
    if r['field'] != 'fuel_per_kwh':
        continue
    key = (r['dat_file'], r['base_name'])
    if key not in cache:
        cache[key] = {}
        for name, value, comment in fuel_lines(NEW / r['dat_file']):
            cache[key][name] = (value, comment)
    got = cache[key].get(r['base_name'])
    if got is None:
        continue
    value, comment = got
    if r['value'] != value or r['comment'] != comment:
        r['value'] = value
        r['comment'] = comment
        changed += 1

print(f'fuel rows synced: {changed}')
with REC.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print('written', REC)
