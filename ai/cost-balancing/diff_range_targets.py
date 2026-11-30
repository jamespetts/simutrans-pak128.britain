# -*- coding: utf-8 -*-
"""Compare two range target CSVs by object and field."""
import csv
import sys
from pathlib import Path


def load(path: Path):
    out = {}
    for row in csv.DictReader(path.open(encoding='utf-8-sig', newline='')):
        key = (row['dat_file'], row['base_name'], row['field'])
        out[key] = row
    return out


old = load(Path(sys.argv[1]))
new = load(Path(sys.argv[2]))
changed = []
for key, row in new.items():
    prev = old.get(key)
    if prev is None:
        changed.append((key, '(new)', row['value'], row['grade']))
    elif prev['value'] != row['value'] or prev['grade'] != row['grade']:
        changed.append((key, prev['value'], row['value'], f"{prev['grade']}->{row['grade']}"))
print(f'old={len(old)} new={len(new)} changed={len(changed)}')
for (path, name, field), before, after, grade in changed[:80]:
    print(f'  {path:50s} {name:42s} {field:24s} {before:>8s} -> {after:>8s}  {grade}')
if len(changed) > 80:
    print(f'  ... {len(changed) - 80} more')
