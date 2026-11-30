# -*- coding: utf-8 -*-
"""Overlay a correction target onto the full applied target, keeping the full record."""
import csv
import sys
from pathlib import Path

base_path = Path(sys.argv[1])
correction_path = Path(sys.argv[2])
out_path = Path(sys.argv[3])

base = list(csv.DictReader(base_path.open(encoding='utf-8-sig', newline='')))
fields = list(base[0].keys())
correction = list(csv.DictReader(correction_path.open(encoding='utf-8-sig', newline='')))
by_key = {(r['dat_file'], r['base_name'], r['field']): r for r in base}
for r in correction:
    by_key[(r['dat_file'], r['base_name'], r['field'])] = r
with out_path.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(by_key.values())
print(f'base={len(base)} correction={len(correction)} merged={len(by_key)} -> {out_path}')
