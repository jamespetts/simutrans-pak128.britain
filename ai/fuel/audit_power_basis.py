# -*- coding: utf-8 -*-
"""Audit the physical register for gear values that contradict the power basis.

For each mode, the declared `power` is a published figure whose basis is one of:
rail, wheel, motor shaft, engine shaft, or a stand-in (bio/horse). The project
rule (New/ai/verification-protocol.md section 3.1) requires the effective power
at the rail or wheel to equal the published at-rail/at-wheel figure. So the
required power multiplier is 1.00 for a rail or wheel basis and the literal
transmission for a shaft basis. The register records the applied multiplier as
gear_pct x power_output_ratio_pct.
"""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]  # New/
REGISTER = NEW / 'ai/physical-register.csv'
NUM = re.compile(r'(\d+(?:\.\d+)?)')


def first_number(text: str):
    m = NUM.search(text or '')
    return float(m.group(1)) if m else None


def required_multiplier(basis: str, literal: str):
    b = (basis or '').strip().lower()
    if b in ('rail', 'wheel'):
        return 1.0
    if 'shaft' in b:
        lit = first_number(literal)
        if lit is None:
            return None
        return lit / 100.0 if lit > 1 else lit
    return None


def main() -> int:
    rows = list(csv.DictReader(REGISTER.open(encoding='utf-8-sig', newline='')))
    groups = Counter()
    flagged = []
    for r in rows:
        status = (r.get('status') or '').strip()
        basis = (r.get('power_basis') or '').strip()
        required = required_multiplier(basis, r.get('literal_transmission_pct', ''))
        if required is None:
            groups[(status, basis, 'no basis or stand-in')] += 1
            continue
        gear = float(r['gear_pct'] or 100)
        por = float(r['power_output_ratio_pct'] or 100)
        applied = gear / 100.0 * por / 100.0
        rel = applied / required if required else 0
        key = (status, basis)
        klass = (r.get('class') or '').strip().lower()
        calibrated = (status == 'approved' and (
            (klass == 'road diesel' and applied < 0.87) or
            (klass == 'road electric' and applied < 0.94)))
        if abs(rel - 1.0) <= 0.05:
            groups[key + ('consistent',)] += 1
        elif calibrated:
            groups[key + ('calibrated (measured test)',)] += 1
        else:
            groups[key + ('MISMATCH',)] += 1
            flagged.append((r, required, applied, rel))

    print(f'register rows: {len(rows)}')
    for key, n in sorted(groups.items(), key=lambda kv: -kv[1]):
        print(f'  {n:5d}  {key}')

    print()
    print(f'flagged modes: {len(flagged)}')
    cls = Counter()
    for r, required, applied, rel in flagged:
        cls[(r['class'], r['power_basis'], r['gear_pct'], r['power_output_ratio_pct'],
             f'{required:.2f}', f'{applied:.2f}')] += 1
    for key, n in cls.most_common(30):
        print(f'  {n:5d}  class={key[0]!r} basis={key[1]!r} gear={key[2]} por={key[3]} '
              f'required={key[4]} applied={key[5]}')

    out = NEW.parent / 'ai/temp/power-basis-audit.csv'
    with out.open('w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['dat_file', 'base_name', 'engine_type', 'mode', 'status', 'class',
                    'power_kw', 'power_basis', 'gear_pct', 'power_output_ratio_pct',
                    'applied_multiplier', 'required_multiplier', 'ratio', 'effective_power_kw'])
        for r, required, applied, rel in flagged:
            w.writerow([r['dat_file'], r['base_name'], r['engine_type'], r['mode'], r['status'],
                        r['class'], r['power_kw'], r['power_basis'], r['gear_pct'],
                        r['power_output_ratio_pct'], f'{applied:.4f}', f'{required:.4f}',
                        f'{rel:.4f}', r['effective_power_kw']])
    print(f'wrote {out}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
