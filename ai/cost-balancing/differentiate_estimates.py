# -*- coding: utf-8 -*-
"""Differentiate the road, rail and water class estimates by power or weight.

A class estimate is a band value; applying the same number to every model in the band is a type
average. This script moves each ESTIMATE row within its band by the class's own power (road and
rail) or by its weight relative to the nominal displacement of its vessel type (water), and records
the factor in the basis. The grade stays ESTIMATE.
"""
from __future__ import annotations

import csv
import math
import re
import sys
from pathlib import Path

BASE = Path(r'C:\Users\James E. Petts\Documents\Development\Simutrans\PakBritain sources')
NEW = BASE / 'New'
sys.path.insert(0, str(NEW / 'ai' / 'cost-balancing'))
from dat_pass import DatFile  # noqa: E402

FILES = ['range-road-classes.csv', 'range-rail-diesel-classes.csv', 'range-water-classes.csv']

# Name -> (year, waytype, power kW, weight t).
meta = {}
for folder in ['bus', 'trains', 'narrowgauge', 'london-underground', 'trams', 'boats']:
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


def example_meta(row):
    for name in re.split(r'[;,]', row.get('example_objects', '')):
        name = name.strip()
        if name in meta:
            return meta[name]
    m = re.search(r'(\d{4})', row.get('era', ''))
    return ((int(m.group(1)) if m else 1900), '', 0.0, 0.0)


def start_year(row):
    m = re.search(r'(\d{4})', row.get('era', ''))
    return int(m.group(1)) if m else 1900


def road_anchor_power(row) -> float:
    year = start_year(row)
    text = (row.get('duty', '') + ' ' + row.get('class', '')).lower()
    if 'steam' in text or 'wagon' in text or 'traction' in text:
        return 80.0
    if 'van' in text:
        return 50.0
    if year < 1920:
        return 35.0
    if year <= 1939:
        return 55.0
    if year <= 1959:
        return 90.0
    if year <= 1979:
        return 130.0
    if year <= 1999:
        return 180.0
    return 220.0


def rail_anchor_power(row) -> float:
    text = (row.get('duty', '') + ' ' + row.get('class', '')).lower()
    try:
        cap = float(row['capacity_value'])
    except ValueError:
        cap = 0.0
    if 'narrow' in text:
        return 300.0
    if 'multiple unit' in text or 'railcar' in text or 'dmu' in text:
        if cap <= 900:
            return 500.0
        if cap <= 1400:
            return 800.0
        return 1500.0
    if cap <= 1400:
        return 400.0
    if cap <= 2300:
        return 750.0
    if cap <= 3400:
        return 1300.0
    return 2000.0


def water_nominal_weight(row) -> float:
    text = (row.get('class', '') + ' ' + row.get('duty', '')).lower()
    if 'narrowboat' in text:
        return 10.0
    if 'barge' in text:
        return 20.0
    if 'tug' in text or 'pusher' in text or 'towpath' in text:
        return 40.0
    if 'fishing' in text or 'seine' in text:
        return 40.0
    if 'fast' in text or 'hover' in text or 'catamaran' in text or 'hydro' in text:
        return 300.0
    if 'ferry' in text:
        return 500.0
    if 'liner' in text:
        return 10000.0
    if 'cargo' in text or 'collier' in text or 'tramp' in text or 'handysize' in text:
        return 1500.0
    if 'steamer' in text or 'paddle' in text or 'ship' in text:
        return 200.0
    return 100.0


def round_cap(value: float, unit: str) -> float:
    if unit == 'uk_gallons':
        return round(value, 1)
    if unit == 'tonnes_coal':
        return round(value, 2)
    return round(value, 0)


changed = 0
for filename in FILES:
    path = NEW / 'ai' / 'cost-balancing' / filename
    rows = list(csv.DictReader(path.open(encoding='utf-8-sig', newline='')))
    fields = list(rows[0].keys())
    for row in rows:
        if row.get('grade') != 'ESTIMATE' or not row.get('capacity_value'):
            continue
        try:
            cap = float(row['capacity_value'])
        except ValueError:
            continue
        _year, _wt, power, weight = example_meta(row)
        if filename.startswith('range-road'):
            if power <= 0:
                continue
            anchor = road_anchor_power(row)
            factor = max(0.80, min(1.25, math.sqrt(power / anchor)))
            note = (f'Within-band adjustment: class {power:.0f} kW vs band anchor {anchor:.0f} kW; '
                    f'factor sqrt({power:.0f}/{anchor:.0f}) = {factor:.2f}.')
        elif filename.startswith('range-rail'):
            if power <= 0:
                continue
            anchor = rail_anchor_power(row)
            factor = max(0.80, min(1.25, math.sqrt(power / anchor)))
            note = (f'Within-band adjustment: class {power:.0f} kW vs band anchor {anchor:.0f} kW; '
                    f'factor sqrt({power:.0f}/{anchor:.0f}) = {factor:.2f}.')
        else:
            if weight <= 0:
                continue
            anchor = water_nominal_weight(row)
            factor = max(0.60, min(1.50, (weight / anchor) ** 0.75))
            note = (f'Within-band adjustment: class weight {weight:g} t vs nominal {anchor:g} t; '
                    f'factor ({weight:g}/{anchor:g})^0.75 = {factor:.2f}.')
        new = round_cap(cap * factor, row['capacity_unit'])
        if new == cap:
            continue
        row['capacity_value'] = f'{new:g}'
        for key in ('capacity_low', 'capacity_high'):
            try:
                row[key] = f'{round_cap(float(row[key]) * factor, row["capacity_unit"]):g}'
            except (ValueError, KeyError):
                pass
        row['basis'] = (row.get('basis', '') + ' ' + note).strip()
        row['method'] = 'extrapolated'
        row['confidence'] = 'very low'
        row['notes'] = (row.get('notes', '') + ' Differentiated within the band by the class '
                        'power/weight; still an estimate.').strip()
        changed += 1
    with path.open('w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(filename, 'changed', changed)
print('total changed', changed)
