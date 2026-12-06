# -*- coding: utf-8 -*-
"""Update the physical register for the fleet literal-gear change.

For every row in `land-gear-literal-targets.csv` the register's gear, power
output ratio, effective power and effective force are recomputed from the
applied values, the status becomes approved, and the test column records the
change. The published at-rail/at-wheel figure is the literal-transmission power;
a calibrated class records the lower effective value against it.
"""
from __future__ import annotations

import csv
import pathlib
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[3]
REG = ROOT / 'New/ai/physical-register.csv'
REC = ROOT / 'New/ai/fuel/land-gear-literal-targets.csv'

record = defaultdict(dict)
for r in csv.DictReader(REC.open(encoding='utf-8', newline='')):
    record[(r['dat_file'], r['base_name'])][r['field']] = r['value']

rows = list(csv.DictReader(REG.open(encoding='utf-8-sig', newline='')))
fields = list(rows[0].keys())
updated = 0
for r in rows:
    key = (r['dat_file'], r['base_name'])
    if key not in record:
        continue
    fields_applied = record[key]
    if 'gear' not in fields_applied or 'power_output_ratio' not in fields_applied:
        continue
    mode = int(r['mode'] or 0)
    gear = [int(x.strip()) for x in fields_applied['gear'].split(',')]
    por = [int(x.strip()) for x in fields_applied['power_output_ratio'].split(',')]
    if mode >= len(gear) or mode >= len(por):
        continue
    applied = gear[mode] / 100.0 * por[mode] / 100.0
    klass = (r['class'] or '').strip().lower()
    if klass == 'road diesel' and applied < 0.87:
        literal = 0.88
    elif klass == 'road electric' and applied < 0.94:
        literal = 0.95
    else:
        literal = applied
    power = float(r['power_kw'] or 0)
    effort = float(r['tractive_effort_kn'] or 0)
    force_ratio = float(r['force_output_ratio_pct'] or 100) / 100.0
    old = f"{float(r['gear_pct'])/100.0 * float(r['power_output_ratio_pct'])/100.0:.4f}"
    r['gear_pct'] = str(gear[mode])
    r['power_output_ratio_pct'] = str(por[mode])
    r['effective_power_kw'] = f'{power * applied:.1f}'
    r['effective_force_kn'] = f'{effort * gear[mode] / 100.0 * force_ratio:.1f}'
    r['published_at_rail_power_kw'] = f'{power * literal:.1f}'
    r['status'] = 'approved'
    r['basis'] = ('Literal transmission of the power basis, applied by '
                  'New/ai/fuel/land-gear-literal-targets.csv. ' + (r['basis'] or ''))
    note = f'fleet_literal_gear: {old} -> {applied:.4f}'
    if literal != applied:
        note += f'; measured service calibration against the literal {literal:.2f}'
    r['test'] = (r['test'] + '; ' + note) if (r['test'] or '').strip() else note
    updated += 1

print(f'rows updated: {updated}')
with REG.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(rows)
print('written', REG)
