# -*- coding: utf-8 -*-
"""Audit the range and replenishment coverage after the pass.

A fuelled vehicle is one with `fuel_per_km > 0` and engine type steam, diesel, petrol, turbine or
battery, plus a horse (bio, not human-powered). Every fuelled vehicle must carry `range > 0` and
`replenishment_seconds > 0` after the pass. Sail, electric, hydrogen and unpowered stock must not.

Usage:
    py -3 New/ai/cost-balancing/audit_range_coverage.py
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dat_pass import DatFile  # noqa: E402
FOLDERS = ['air', 'air/air192', 'air/air256', 'boats', 'boats/boats192', 'boats/boats224',
           'boats/holds', 'bus', 'london-underground', 'maglev', 'narrowgauge', 'trains', 'trams']
FUEL = {'steam', 'diesel', 'petrol', 'turbine', 'battery'}
HUMAN = re.compile(r'LivestockDrover|MailBike|post-boy|skiff-wherry', re.I)
# Owned by the concurrent bi-mode pass; excluded from the coverage audit until it finishes.
BIMODE_FILES = {'trains/br-800.dat', 'trains/br-801.dat', 'trains/br-cl73.dat',
                'trains/br-cl74.dat'}


def sections():
    for folder in FOLDERS:
        for path in sorted((NEW / folder).glob('*.dat')):
            rel = str(path.relative_to(NEW)).replace('\\', '/')
            dat = DatFile.read(path)
            for sec in dat.sections:
                if sec.obj.strip().lower() != 'vehicle':
                    continue
                fields = {}
                for line in sec.lines:
                    m = re.match(r'^\s*([A-Za-z0-9_\[\]]+)\s*=\s*(.*?)\s*(?:#.*)?$', line)
                    if m:
                        fields.setdefault(m.group(1).lower(), m.group(2).strip())
                if fields.get('name'):
                    yield rel, fields


def num(value):
    try:
        text = str(value or 0).strip()
        if ',' in text:
            text = text.split(',')[-1].strip()
        return float(text)
    except ValueError:
        return 0.0


def main() -> int:
    missing_range = []
    missing_dwell = []
    stray = []
    counts = Counter()
    bimode_skipped = 0
    for rel, f in sections():
        if rel in BIMODE_FILES:
            bimode_skipped += 1
            continue
        raw_et = f.get('engine_type', '').lower()
        ets = [e.strip() for e in raw_et.split(',') if e.strip()]
        et = next((e for e in ets if e in FUEL | {'bio'}), ets[0] if ets else '')
        fuel = num(f.get('fuel_per_km'))
        name = f['name']
        fuelled = (et in FUEL and fuel > 0) or (et == 'bio' and not HUMAN.search(name))
        if fuelled:
            counts['fuelled'] += 1
            if num(f.get('range')) <= 0:
                missing_range.append((rel, name, et, fuel))
            if num(f.get('replenishment_seconds')) <= 0:
                missing_dwell.append((rel, name, et, f.get('range', '')))
        else:
            counts['excluded'] += 1
            if et in ('sail', 'electric', 'hydrogene') and num(f.get('range')) > 0:
                stray.append((rel, name, et, f.get('range', '')))
    print(f'fuelled={counts["fuelled"]} excluded={counts["excluded"]} '
          f'bimode_skipped={bimode_skipped}')
    print(f'missing range={len(missing_range)} missing dwell={len(missing_dwell)} '
          f'excluded with range={len(stray)}')
    for label, rows in (('MISSING RANGE', missing_range), ('MISSING DWELL', missing_dwell),
                        ('EXCLUDED WITH RANGE', stray)):
        if rows:
            print(f'\n{label}:')
            for rel, name, et, value in rows:
                print(f'  {rel:50s} {name:42s} {et:10s} {value}')
    return 0 if not (missing_range or missing_dwell or stray) else 1


if __name__ == '__main__':
    raise SystemExit(main())
