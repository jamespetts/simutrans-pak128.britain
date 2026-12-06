# -*- coding: utf-8 -*-
"""Audit range and replenishment coverage after the fuel recalibration.

A fuelled mode is one whose fuel is bought by the unit: steam, diesel, petrol, turbine or
battery, with a non-zero fuel_per_kwh (or, for a vehicle still on the legacy charge, a
non-zero fuel_per_km). Every such mode must carry range > 0 and the vehicle must carry
replenishment_seconds > 0. Sail, electric, hydrogen and human-powered modes must carry
neither. Bio (horses) carry a range as the stage between rests.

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
EXCLUDED = {'sail', 'electric', 'hydrogene', 'fuel_cell'}
HUMAN = re.compile(r'LivestockDrover|MailBike|post-boy|skiff-wherry', re.I)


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


def values(text):
    if not text:
        return []
    return [part.strip() for part in str(text).split(',')]


def num(value):
    try:
        return float(str(value or 0).strip())
    except ValueError:
        return 0.0


def main() -> int:
    missing_range = []
    missing_dwell = []
    stray = []
    counts = Counter()
    for rel, f in sections():
        ets = values(f.get('engine_type', '').lower())
        fkwh = values(f.get('fuel_per_kwh'))
        fkm = values(f.get('fuel_per_km'))
        rng = values(f.get('range'))
        dwell = num(f.get('replenishment_seconds'))
        name = f['name']

        def at(seq, i):
            return seq[i] if i < len(seq) else (seq[0] if seq else '')

        needs = False
        for i, et in enumerate(ets):
            if et in FUEL:
                fuelled = num(at(fkwh, i)) > 0 or num(at(fkm, i)) > 0
                if fuelled:
                    needs = True
                    if num(at(rng, i)) <= 0:
                        missing_range.append((rel, name, et, at(fkwh, i), at(fkm, i)))
            elif et == 'bio' and not HUMAN.search(name):
                needs = True
                if num(at(rng, 0)) <= 0:
                    missing_range.append((rel, name, et, at(fkwh, i), at(fkm, i)))
            elif et in EXCLUDED:
                if num(at(rng, i)) > 0:
                    stray.append((rel, name, et, at(rng, i)))
        if needs:
            counts['fuelled'] += 1
            if dwell <= 0:
                missing_dwell.append((rel, name, ','.join(ets), f.get('range', '')))
        else:
            counts['excluded'] += 1
    print(f'fuelled={counts["fuelled"]} excluded={counts["excluded"]}')
    print(f'missing range={len(missing_range)} missing dwell={len(missing_dwell)} '
          f'excluded with range={len(stray)}')
    for label, rows in (('MISSING RANGE', missing_range), ('MISSING DWELL', missing_dwell),
                        ('EXCLUDED WITH RANGE', stray)):
        if rows:
            print(f'\n{label}:')
            for row in rows:
                print('  ' + '  '.join(str(x) for x in row))
    return 0 if not (missing_range or missing_dwell or stray) else 1


if __name__ == '__main__':
    raise SystemExit(main())
