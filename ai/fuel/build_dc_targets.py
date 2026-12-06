# -*- coding: utf-8 -*-
"""FCorrection: the six DC third-rail EMU classes carry the AC 1,316 Wh/kWh value.

The DC measured value is 1,136 Wh per rail kWh; the dual-voltage Class 375 file already
carries it. The engine charges per motor output kWh, so the stored value is
1,136 x 0.95 = 1,079.2, rounded 1,079. Every powered mode in the six plain-DC files
takes 1,079; unpowered modes keep 0.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]  # New/
OUT = Path(__file__).resolve().parent / 'dc-third-rail-targets.csv'
FILES = ['trains/br-375.dat', 'trains/br-376.dat', 'trains/br-378.dat',
         'trains/br-379.dat', 'trains/br-387.dat', 'trains/br-465.dat']
KEY = re.compile(r'^[ \t]*([A-Za-z0-9_]+)[ \t]*=[ \t]*(.*?)[ \t]*$')
SEP = re.compile(r'^[ \t]*-{3,}[ \t]*$')


def sections(path: Path):
    cur = {}
    seen = False
    for line in path.read_text(encoding='utf-8', errors='surrogateescape').splitlines():
        if SEP.match(line):
            if cur:
                yield cur
            cur, seen = {}, False
            continue
        m = KEY.match(line)
        if not m:
            continue
        key, value = m.group(1).lower(), m.group(2).strip()
        if key == 'obj':
            if seen:
                if cur:
                    yield cur
                cur = {}
            seen = True
        cur.setdefault(key, value)
    if cur:
        yield cur


rows = []
for rel in FILES:
    for sec in sections(NEW / rel):
        if sec.get('obj', '').lower() != 'vehicle':
            continue
        name = sec.get('name', '')
        engines = [e.strip().lower() for e in sec.get('engine_type', '').split(',') if e.strip()]
        modes = max(1, len(engines))
        fuel = [p.split('#')[0].strip() for p in sec.get('fuel_per_kwh', '').split(',')]
        values = []
        for m in range(modes):
            v = fuel[m] if len(fuel) > 1 else (fuel[0] if fuel else '0')
            try:
                fv = int(float(v))
            except ValueError:
                fv = 0
            values.append(1079 if fv > 0 else 0)
        if not any(v > 0 for v in values):
            continue
        rows.append({'dat_file': rel, 'base_name': name,
                     'field': 'fuel_per_kwh',
                     'value': ', '.join(str(v) for v in values)})

print(f'objects: {len(rows)}')
for r in rows:
    print(f"  {r['dat_file']:<28} {r['base_name']:<24} {r['value']}")
if '--write' in sys.argv:
    fields = ['dat_file', 'base_name', 'field', 'value', 'grade', 'basis', 'source', 'conversion',
              'method', 'confidence', 'anchor', 'anchor_years', 'class', 'class_scope', 'class_share',
              'status', 'approved_by', 'comment']
    basis = ('The six plain third-rail DC EMU classes carry the AC overhead value 1,316 Wh per rail '
             'kWh. The measured DC specific consumption is 1,136 Wh per rail kWh, as the '
             'dual-voltage Class 375 file already carries (1,136 x 0.95 = 1,079 Wh per motor-output '
             'kWh). The engine charges per motor output kWh and divides by gear x power_output_ratio '
             '= 0.95, so the stored value is 1,136 x 0.95 = 1,079.2, rounded 1,079. The charge per '
             'rail kWh becomes 1,079 / 0.95 = 1,135.8.')
    with OUT.open('w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({
                'dat_file': r['dat_file'], 'base_name': r['base_name'], 'field': 'fuel_per_kwh',
                'value': r['value'], 'grade': 'DERIVED', 'basis': basis,
                'source': ('New/ai/fuel/forensic-audit-2026-12-04.md section 6 (finding D); '
                           'New/ai/fuel/rail-derivation.md; the dual-voltage Class 375 file; '
                           'New/ai/verification-protocol.md section 4.2'),
                'conversion': 'Wh per motor-output kWh = Wh per rail kWh x gear/100 x power_output_ratio/100',
                'method': 'derived', 'confidence': 'high', 'anchor': 'new', 'anchor_years': '2026',
                'class': 'DC third-rail EMU', 'class_scope': 'six plain-DC classes', 'class_share': '',
                'status': 'applied', 'approved_by': '[USER-DIRECTION:2026-12-05] close the DC finding',
                'comment': 'fuel 2026-12-05: DC third-rail 1,136 per rail kWh; x 0.95 = 1,079.2 -> 1,079',
            })
    print('wrote', OUT)
