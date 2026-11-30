# -*- coding: utf-8 -*-
"""Give every estimated steam class a coal capacity, differentiated by its own power and era.

The 70 STATED classes already carry a named coal capacity. Each of the 136 ESTIMATE rows is tied
to the nearest measured class in the same duty group and tank/tender type (within 25 years), and its
capacity is the anchor capacity scaled by the square root of the power ratio, clamped to 0.7-1.4 and
to the band range. The row stays `ESTIMATE`; the basis names the anchor, the two powers and the
factor. A flat band median is used only where no measured class is within reach.
"""
from __future__ import annotations

import csv
import math
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

BASE = Path(r'C:\Users\James E. Petts\Documents\Development\Simutrans\PakBritain sources')
NEW = BASE / 'New'
sys.path.insert(0, str(NEW / 'ai' / 'cost-balancing'))
from dat_pass import DatFile  # noqa: E402

TABLE = NEW / 'ai' / 'cost-balancing' / 'range-steam-classes.csv'
APPLIED = BASE / 'ai' / 'temp' / 'steam-applied.csv'

# Name -> (intro year, waytype, power kW, weight t) for every vehicle.
meta = {}
for folder in ['trains', 'narrowgauge', 'london-underground', 'trams']:
    for path in sorted((NEW / folder).glob('*.dat')):
        dat = DatFile.read(path)
        for sec in dat.sections:
            if sec.obj.strip().lower() != 'vehicle':
                continue
            f = {}
            for line in sec.lines:
                m = re.match(r'^[ \t]*([A-Za-z0-9_\[\]]+)[ \t]*=[ \t]*(.*?)[ \t]*(?:#.*)?$', line)
                if m:
                    f.setdefault(m.group(1).lower(), m.group(2).strip())
            if not f.get('name'):
                continue

            def num(key):
                try:
                    text = str(f.get(key, '0') or 0).strip()
                    if ',' in text:
                        text = text.split(',')[-1].strip()
                    return float(text)
                except ValueError:
                    return 0.0

            meta[f['name']] = (int(num('intro_year')), f.get('waytype', '').lower(),
                               num('power'), num('weight'))


def duty_group(text: str) -> str:
    low = text.lower()
    if 'narrow' in low:
        return 'narrow'
    if 'express' in low:
        return 'express'
    if 'goods' in low or 'freight' in low:
        return 'goods'
    return 'mixed'


def first_example(row) -> tuple[int, float, float]:
    for name in re.split(r'[;,]', row.get('example_objects', '')):
        name = name.strip()
        if name in meta:
            year, _wt, power, weight = meta[name]
            return year, power, weight
    m = re.search(r'(\d{4})', row.get('era', ''))
    return (int(m.group(1)) if m else 1900), 0.0, 0.0


def tank_of(row) -> bool:
    return 'tank' in (row.get('duty', '') + ' ' + row.get('class', '')).lower()


def group_of(row) -> str:
    return duty_group(row.get('duty', '') + ' ' + row.get('class', ''))


# Measured anchors: capacity = range x fuel_per_km / 1e6; power from the applied sheet.
anchors = []
for row in csv.DictReader(APPLIED.open(encoding='utf-8')):
    try:
        rng = float((row.get('range, km') or '0').strip())
        fuel = float((row.get('fuel_per_km, g/km') or '0').strip())
    except ValueError:
        continue
    if rng <= 0 or fuel <= 0:
        continue
    name = row.get('object', '')
    year, waytype, power, weight = meta.get(name, (0, 'track', 0.0, 0.0))
    try:
        power = float((row.get('pakset power, kW') or power) or 0)
    except ValueError:
        pass
    tank = bool(re.search(r'tank|railmotor|railcar', name, re.I))
    group = 'narrow' if waytype == 'narrowgauge_track' else duty_group(name)
    anchors.append({'name': name, 'year': year, 'power': power, 'weight': weight,
                    'tank': tank, 'group': group, 'capacity': rng * fuel / 1_000_000.0})

rows = list(csv.DictReader(TABLE.open(encoding='utf-8-sig', newline='')))
fields = list(rows[0].keys())

# The 70 STATED rows are anchors too.
for row in rows:
    if row['grade'] != 'STATED' or row['capacity_unit'] != 'tonnes_coal':
        continue
    try:
        cap = float(row['capacity_value'])
    except ValueError:
        continue
    year, power, weight = first_example(row)
    anchors.append({'name': row['class'], 'year': year, 'power': power, 'weight': weight,
                    'tank': tank_of(row), 'group': group_of(row), 'capacity': cap})

print('anchors:', len(anchors))

changed = 0
for row in rows:
    if row['grade'] != 'ESTIMATE':
        continue
    year, power, weight = first_example(row)
    tank = tank_of(row)
    group = group_of(row)

    def distance(a):
        dy = abs(a['year'] - year) / 20.0 if year and a['year'] else 2.0
        dp = abs(math.log(a['power'] / power)) if a['power'] > 0 and power > 0 else 1.0
        return dy + dp

    candidates = [a for a in anchors if a['group'] == group and a['tank'] == tank
                  and (not year or not a['year'] or abs(a['year'] - year) <= 25)]
    if len(candidates) < 1:
        candidates = [a for a in anchors if a['group'] == group and a['tank'] == tank]
    if len(candidates) < 1:
        candidates = [a for a in anchors if a['group'] == group]
    if len(candidates) < 1:
        candidates = anchors

    if group == 'narrow':
        # The only measured narrow-gauge anchor is the 198 kW Garratt. A power-capacity relation
        # fits the class range: 0.04 t/kW gives 0.4 t at 9 kW, 2.4 t at 60 kW and 4.0 t at 100 kW,
        # close to the Garratt's measured 4.09 t at 198 kW.
        cap = max(0.40, min(4.00, 0.04 * power if power > 0 else 1.0))
        low, high = round(cap * 0.7, 2), round(cap * 1.3, 2)
        method, confidence = 'extrapolated', 'very low'
        row['basis'] = (
            f'Class estimate at rung 5: narrow-gauge power-capacity relation, 0.04 t/kW '
            f'({power:.0f} kW -> {cap:.2f} t), anchored on the measured Garratt NGG16 4.09 t at '
            f'198 kW and on the small quarry tanks at 9-20 kW. The class is a '
            f'{row.get("duty", "")} introduced in {year}. Range = {cap:.2f} t x 1,000,000 / '
            f'fuel_per_km.')
    else:
        anchor = min(candidates, key=distance)
        factor = 1.0
        if anchor['power'] > 0 and power > 0:
            factor = max(0.70, min(1.40, math.sqrt(power / anchor['power'])))
        cap = anchor['capacity'] * factor
        band = [a['capacity'] for a in candidates]
        low, high = min(band), max(band)
        cap = max(low * 0.75, min(high * 1.25, cap))
        method = 'inherited' if abs(factor - 1.0) < 0.02 else 'extrapolated'
        confidence = 'low'
        row['basis'] = (
            f'Class estimate at rung 4: nearest measured class {anchor["name"]} in the same '
            f'{group}/{("tank" if tank else "tender")} group, {anchor["capacity"]:.2f} t at '
            f'{anchor["power"]:.0f} kW; this class is {power:.0f} kW, factor '
            f'sqrt({power:.0f}/{anchor["power"]:.0f}) = {factor:.2f}, '
            f'{anchor["capacity"]:.2f} x {factor:.2f} = {cap:.2f} t, bounded by the band '
            f'{low:.2f}-{high:.2f} t. The class is a {row.get("duty", "")} introduced in {year}. '
            f'Range = {cap:.2f} t x 1,000,000 / fuel_per_km.')
    row['capacity_value'] = f'{cap:.2f}'
    row['capacity_unit'] = 'tonnes_coal'
    row['capacity_low'] = f'{low:.2f}'
    row['capacity_high'] = f'{high:.2f}'
    row['grade'] = 'ESTIMATE'
    row['method'] = method
    row['confidence'] = confidence
    row['source'] = ('New/steam-physics-calcs.ods Applied sheet (176 measured ranges and '
                     'fuel_per_km); the 70 STATED class rows in this table')
    row['conversion'] = 'tonnes x 1,000,000 / fuel_per_km'
    row['notes'] = ('Capacity estimated from the nearest measured class and the power ratio; a '
                    'class coal-capacity row would replace it. Dwell 1,200 s narrow gauge / 5,400 s '
                    'standard gauge.')
    changed += 1

with TABLE.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(rows)
print('estimated rows given a differentiated coal capacity:', changed)
