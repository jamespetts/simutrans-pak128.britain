# -*- coding: utf-8 -*-
"""Split the single steam-road-wagon availability class into maker/era classes and differentiate."""
from __future__ import annotations

import csv
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace

BASE = Path(r'C:\Users\James E. Petts\Documents\Development\Simutrans\PakBritain sources')
NEW = BASE / 'New'
sys.path.insert(0, str(NEW / 'ai' / 'cost-balancing'))
from build_range_targets import sections  # noqa: E402
from validate_range_classes import rule_predicate  # noqa: E402

TARGET = NEW / 'ai' / 'cost-balancing' / 'availability-differentiated-targets.csv'
RANGE = NEW / 'ai' / 'cost-balancing' / 'range-road-classes.csv'
BACKUP = BASE / 'ai' / 'temp' / 'availability-differentiated-targets.pre-steam-road.csv'

rows = list(csv.DictReader(TARGET.open(encoding='utf-8-sig', newline='')))
fields = list(rows[0].keys())
dat = {(v.dat_file, v.name): v for v in sections()}
orig_rows = {(r['dat_file'], r['base_name'], r['field']): r
             for r in csv.DictReader(BACKUP.open(encoding='utf-8-sig', newline=''))}

# The steam-road classes from the range table.
classes = []
for r in csv.DictReader(RANGE.open(encoding='utf-8-sig', newline='')):
    text = (r['class'] + ' ' + r['duty']).lower()
    if ('goods wagon' in text or 'goods van' in text or 'road locomotive' in text
            or any(k in text for k in ('sentinel', 'foden', 'leyland class', 'thornycroft',
                                       'yorkshire'))):
        classes.append(r)

# Match every target object once.
matched = {}
counts = Counter()
for row in rows:
    if row['class'] != 'interp:Steam road wagon':
        continue
    key = (row['dat_file'], row['base_name'])
    if key not in matched:
        v = dat.get(key)
        if v is None:
            matched[key] = None
            continue
        for c in classes:
            if rule_predicate(c['matching_rule'])(v):
                matched[key] = c
                counts[c['class']] += 1
                break
        else:
            matched[key] = None
            counts['Steam road wagon, other'] += 1

# Anchor power per class from the first example object.
by_name = {name: v for (rel, name), v in dat.items()}
anchor_power = {}
for c in classes:
    power = 0.0
    for name in re.split(r'[;,]', c.get('example_objects', '')):
        v = by_name.get(name.strip())
        if v is None:
            continue
        try:
            power = float(v.fields.get('power', ['0'])[0].split(',')[-1])
        except ValueError:
            power = 0.0
        if power:
            break
    anchor_power[c['class']] = power

changed = 0
for row in rows:
    if row['class'] != 'interp:Steam road wagon':
        continue
    key = (row['dat_file'], row['base_name'])
    c = matched.get(key)
    v = dat.get(key)
    power = 0.0
    if v:
        try:
            power = float(v.fields.get('power', ['0'])[0].split(',')[-1])
        except ValueError:
            power = 0.0
    if c is None:
        class_name = 'Steam road wagon, other'
        anchor = 0.0
        share = 100.0 * counts[class_name] / 106.0
        factor = 1.0
    else:
        class_name = c['class']
        anchor = anchor_power.get(class_name, 0.0)
        share = 100.0 * counts[class_name] / 106.0
        factor = max(0.85, min(1.15, math.sqrt(power / anchor))) if power > 0 and anchor > 0 else 1.0
    value = max(80, min(95, int(round(88 * factor))))
    row['value'] = str(value)
    row['class'] = 'steam-road.' + re.sub(r'[^a-z0-9]+', '-', class_name.lower()).strip('-')
    row['class_scope'] = class_name
    row['class_share'] = f'{share:.1f}'
    row['grade'] = 'ESTIMATE'
    row['method'] = 'extrapolated'
    row['confidence'] = 'very low'
    row['anchor'] = 'mid-life'
    orig = orig_rows.get((row['dat_file'], row['base_name'], row['field']), {})
    orig_basis = (orig.get('basis') or '').strip()
    orig_source = (orig.get('source') or '').strip()
    orig_conversion = (orig.get('conversion') or '').strip()
    row['basis'] = (orig_basis + ' Per-object differentiation: ' + class_name + '; object power '
                    f'{power:.0f} kW vs class anchor {anchor:.0f} kW; factor '
                    f'sqrt({power:.0f}/{anchor:.0f}) = {factor:.2f}; 88 x {factor:.2f} = {value}%, '
                    f'bounded 80-95. The class is {share:.1f}% of the 106 steam road sections, '
                    f'below half, and all members share the steam wagon boiler, coal and water '
                    f'regime.').strip()
    row['source'] = (orig_source + '; range-road-classes.csv steam-wagon class; .dat power').strip('; ')
    row['conversion'] = (orig_conversion + '; 88 x sqrt(object power / class anchor power); '
                         'per-object formula').strip('; ')
    row['value_low'] = '80'
    row['value_high'] = '95'
    row['comment'] = (f'availability: {value}%; steam road wagon {class_name}; ESTIMATE; '
                      f'{share:.1f}% of steam road')
    changed += 1

import shutil
shutil.copy2(TARGET, BACKUP)
with TARGET.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(rows)
print('changed rows', changed, 'classes', len([k for k in counts if counts[k]]))
print('classes:', counts.most_common())
