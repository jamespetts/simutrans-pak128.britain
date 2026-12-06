# -*- coding: utf-8 -*-
"""Rebuild the single applied record for the fleet literal-gear change.

Reads the pre-change gear and power_output_ratio from the physical register and
the applied values from the current `.dat` files, so the record states every
change from the original factor to the applied one. Normalises the trailing
comments and writes `land-gear-literal-targets.csv` with the full evidence
schema.

Run:
    py -3 New/ai/fuel/record_literal_gear.py
Then apply with dat_pass --write; a dry run afterwards reports unchanged.
"""
from __future__ import annotations

import csv
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from apply_literal_gear import (  # noqa: E402
    NEW, REGISTER, OUT, SKIP_DIRS, CALIBRATIONS, literal_for, mode_ints, sections,
)

MARK = 'fuel 2026-12-04: reconverted for the literal gear'


def main() -> int:
    reg = {}
    with REGISTER.open(encoding='utf-8-sig', newline='') as fh:
        for row in csv.DictReader(fh):
            key = (row['dat_file'].strip(), row['base_name'].strip(),
                   row['engine_type'].strip().lower(), int(row['mode'] or 0))
            reg[key] = row

    rows = []
    summary = Counter()
    for path in sorted(NEW.rglob('*.dat')):
        rel = path.relative_to(NEW).as_posix()
        if rel.split('/')[0] in SKIP_DIRS:
            continue
        for sec, comments in sections(path):
            if sec.get('obj', '').lower() != 'vehicle':
                continue
            name = sec.get('name', '')
            engines = [e.strip().lower() for e in sec.get('engine_type', '').split(',') if e.strip()]
            modes = max(1, len(engines))
            gear = mode_ints(sec.get('gear', '') or '100', modes)
            por = mode_ints(sec.get('power_output_ratio', '') or '100', modes)
            if gear is None or por is None:
                continue
            detail = []
            changed = False
            klass_name = ''
            for m in range(modes):
                key = (rel, name, engines[m] if m < len(engines) else '', m)
                r = reg.get(key)
                if r is None or r['status'].startswith('excluded'):
                    continue
                try:
                    old_g = int(r['gear_pct'])
                    old_p = int(r['power_output_ratio_pct'])
                except ValueError:
                    continue
                old_factor = old_g / 100.0 * old_p / 100.0
                new_factor = gear[m] / 100.0 * por[m] / 100.0
                if abs(old_factor - new_factor) < 1e-9:
                    continue
                lit = literal_for(r['power_basis'], r['class'], comments.get('fuel_per_kwh', ''),
                                  r.get('literal_transmission_pct', ''))
                why = lit[2] if lit else ''
                k = (r['class'] or '').strip().lower()
                freight = (sec.get('freight', '') or '').strip().lower()
                if k == 'road electric':
                    why = (f'trolleybus service calibration {CALIBRATIONS["road electric"][2]} from '
                           f'{CALIBRATIONS["road electric"][3]}')
                elif k == 'road diesel' and freight.startswith('passag'):
                    why = (f'road passenger diesel calibration {CALIBRATIONS["road diesel passenger"][2]} from '
                           f'{CALIBRATIONS["road diesel passenger"][3]}')
                label = f'mode {m} ({engines[m]}) ' if modes > 1 else ''
                detail.append(f'{label}{old_factor:.4f} -> {new_factor:.4f} ({why})')
                changed = True
                klass_name = r['class']
                summary[why] += 1
            if not changed:
                continue
            old_fuel_comment = comments.get('fuel_per_kwh', '').strip()
            parts = [p.strip() for p in old_fuel_comment.split(';') if p.strip() and MARK not in p]
            fuel_comment = '; '.join(parts + [MARK])
            base = {'dat_file': rel, 'base_name': name, 'grade': 'DERIVED',
                    'source': ('New/ai/physical-register.csv; New/ai/fuel/transmission-and-range-root-cause.md; '
                               'New/ai/fuel/land-transmission-audit.md; New/ai/verification-protocol.md section 3.1'),
                    'conversion': ('gear = literal transmission of the power basis; power_output_ratio = 100 '
                                   'or the measured service calibration; fuel_per_kwh = the measured rail or '
                                   'wheel value x gear/100 x power_output_ratio/100'),
                    'method': 'derived', 'confidence': 'high', 'anchor': 'new', 'anchor_years': '2026',
                    'class': klass_name, 'class_scope': klass_name, 'class_share': '',
                    'status': 'applied', 'approved_by': '[USER-DIRECTION:2026-12-04] fleet gear fix'}
            rows.append(dict(base, field='gear', value=', '.join(str(v) for v in gear),
                             basis=('The mode power multiplier is set to the literal transmission of its power '
                                    'basis: ' + '; '.join(d.strip() for d in detail) + '.'),
                             comment='gear 2026-12-04: ' + '; '.join(d.strip() for d in detail)))
            rows.append(dict(base, field='power_output_ratio', value=', '.join(str(v) for v in por),
                             basis=('power_output_ratio is 100 for a mode whose gear is its full literal '
                                    'transmission. The road passenger diesel class and the trolleybus class keep a '
                                    'measured service calibration in this field because the literal transmission '
                                    'makes their published acceleration benchmark too fast.'),
                             comment='power_output_ratio 2026-12-04: 100, or the measured service calibration'))
            rows.append(dict(base, field='fuel_per_kwh', value=', '.join(
                str(v) for v in mode_ints(sec.get('fuel_per_kwh', '') or '0', modes)),
                             basis=('The charge per rail or wheel kWh is preserved: the value is the measured '
                                    'rail- or wheel-boundary specific consumption multiplied by the applied '
                                    'gear/100 x power_output_ratio/100.'),
                             comment=fuel_comment))

    print(f'objects: {len(rows)//3}  field rows: {len(rows)}')
    for k, n in summary.most_common(20):
        print(f'  {n:5d}  {k}')
    fields = ['dat_file', 'base_name', 'field', 'value', 'grade', 'basis', 'source', 'conversion',
              'method', 'confidence', 'anchor', 'anchor_years', 'class', 'class_scope', 'class_share',
              'status', 'approved_by', 'comment']
    with OUT.open('w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction='ignore')
        w.writeheader()
        w.writerows(rows)
    print('wrote', OUT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
