# -*- coding: utf-8 -*-
"""Audit the modelled tank against the capacity the range pass used.

The 2026-11-30 range pass set `range = usable_fuel_capacity / fuel_per_km`.
The engine now derives `tank_capacity = range x reference_fuel_per_km`, where the
reference fuel per km is the light reference condition (the vehicle's own
reference mass at its design speed), not the service rate the range was computed
with. This script joins the engine's fleet dump to the pre-recalibration
`fuel_per_km` in the HEAD tree and reports the ratio.

Land waytypes only: water and air keep the measured `fuel_per_km`, so their
reference rate is the rate the range was computed with.
"""
from __future__ import annotations

import csv
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]  # workspace root
HEAD = ROOT / 'ai/temp/head-dat'
FLEET = ROOT / 'ai/temp/gate4-raw/fleet-modes.csv'
OUT = ROOT / 'ai/temp/tank-audit.csv'
LAND = {1, 2, 6, 7, 8}
KEY = re.compile(r'^\s*([A-Za-z0-9_]+)\s*=\s*(.*?)\s*(?:#.*)?$')
SEP = re.compile(r'^\s*-{3,}\s*$')


def sections(path: Path):
    cur = None
    for line in path.read_text(encoding='utf-8', errors='surrogateescape').splitlines():
        if SEP.match(line):
            if cur:
                yield cur
            cur = None
            continue
        if re.match(r'^\s*obj\s*=', line, re.I):
            if cur:
                yield cur
            cur = {}
        if cur is not None:
            m = KEY.match(line)
            if m and m.group(1).lower() not in cur:
                cur[m.group(1).lower()] = m.group(2).strip()
    if cur:
        yield cur


def main() -> int:
    by_name = defaultdict(list)
    for path in HEAD.rglob('*.dat'):
        for sec in sections(path):
            name = sec.get('name', '').strip()
            if name:
                by_name[name].append((path.relative_to(HEAD).as_posix(), sec))

    fleet = list(csv.DictReader(FLEET.open(encoding='utf-8')))
    rows = []
    missing = Counter()
    for r in fleet:
        if int(r['waytype']) not in LAND:
            continue
        if int(r['range_km']) == 0:
            continue
        name = r['name']
        candidates = by_name.get(name)
        if not candidates:
            missing['no HEAD section'] += 1
            continue
        if len(candidates) > 1:
            missing['duplicate name'] += 1
        rel, sec = candidates[0]
        old = sec.get('fuel_per_km', '')
        if not old:
            missing['no old fuel_per_km'] += 1
            continue
        parts = [p.strip() for p in old.split(',')]
        mode = int(r['mode'])
        try:
            value = float(parts[mode] if len(parts) > 1 else parts[0])
        except (ValueError, IndexError):
            missing['unparsed old fuel_per_km'] += 1
            continue
        if value <= 0:
            missing['old fuel_per_km zero'] += 1
            continue
        capacity = float(r['range_km']) * value
        tank = float(r['tank_capacity'])
        ratio = tank / capacity if capacity else 0
        rows.append({
            'dat_file': rel,
            'name': name,
            'mode': mode,
            'engine': r['engine'],
            'waytype': r['waytype'],
            'range_km': r['range_km'],
            'old_fuel_per_km': value,
            'reference_fuel_per_km': r['reference_fuel_per_km'],
            'capacity_used_by_range_pass': round(capacity),
            'modelled_tank': round(tank),
            'ratio': round(ratio, 4),
            'tank_vs_capacity_pct': round((ratio - 1) * 100, 1),
        })

    ratios = [r['ratio'] for r in rows]
    print(f'land fuelled modes with a range: {len(rows)}')
    print(f'missing: {dict(missing)}')
    if ratios:
        print(f'ratio modelled tank / capacity used: min {min(ratios):.3f} '
              f'median {statistics.median(ratios):.3f} max {max(ratios):.3f}')
        bands = Counter()
        for r in rows:
            pct = r['tank_vs_capacity_pct']
            if abs(pct) <= 10:
                bands['within 10%'] += 1
            elif abs(pct) <= 25:
                bands['10-25% off'] += 1
            elif abs(pct) <= 100:
                bands['25-100% off'] += 1
            else:
                bands['more than 100% off'] += 1
        print(f'bands: {dict(bands)}')
        worst = sorted(rows, key=lambda r: r['ratio'])[:12]
        print('most understated tanks:')
        for r in worst:
            print(f"  {r['ratio']:6.3f}  {r['name']:<28} mode {r['mode']} "
                  f"range {r['range_km']:>6} km  ref {r['reference_fuel_per_km']:>6} "
                  f"old {r['old_fuel_per_km']:>6}  capacity {r['capacity_used_by_range_pass']:>10} "
                  f"tank {r['modelled_tank']:>10}  {r['dat_file']}")

    with OUT.open('w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f'wrote {OUT}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
