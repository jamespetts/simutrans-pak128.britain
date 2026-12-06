# -*- coding: utf-8 -*-
"""Evaluate the 18 gate-4 comparative checks from the current probe output.

Measurements: New/ai/fuel/gate4-comparative-checks.md section 2.5.
Target ratios: the 2026-12-04 pass record section 3.
A check passes when model/measurement is within plus or minus 10 per cent of the
target ratio. Check 15 is reported separately from the water-law CSV.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]  # workspace root
JOURNEYS = ROOT / 'ai/temp/gate4-raw/calibration-journeys.csv'

CHECKS = {
    '1': (4722.4, 1.01),
    '2': (25476.2, 0.88),
    '3': (9440.0, 1.07),
    '4': (9440.0, 0.92),
    '5': (16650.0, 1.03),
    '6': (16610.0, 1.13),
    '7': (1362.0, 1.06),
    '8': (12650.0, 0.91),
    '9': (10170.0, 1.01),
    '10': (16270.0, 0.90),
    '11': (1948.0, 0.99),
    '12': (496.0, 1.02),
    '13': (1150.0, 1.14),
    '14': (371.7, 0.96),
    '16': (60000.0, 1.00),
    '17': (3783.0, 1.00),
    '18': (13794.0, 0.99),
}
RECORD = {
    '1': 4818.9, '2': 22443.6, '3': 12232.0, '4': 9551.1, '5': 18841.3,
    '6': 22848.3, '7': 1496.2, '8': 10265.3, '9': 11851.3, '10': 15243.3,
    '11': 1692.4, '12': 364.6, '13': 1431.7, '14': 470.1, '16': 64045.0,
    '17': 3721.1, '18': 17155.4,
}


def main() -> int:
    rows = list(csv.DictReader(JOURNEYS.open(encoding='utf-8')))
    model = {r['check']: float(r['charged_per_km'])
             for r in rows if r['check'] in CHECKS and r['mode'] == '0'}
    passes = 0
    print(f'{"#":>3} {"model":>12} {"measure":>10} {"ratio":>7} {"target":>7} {"rel":>6} {"result":>7}')
    for c in sorted(CHECKS, key=lambda x: int(x)):
        measure, target = CHECKS[c]
        m = model[c]
        ratio = m / measure
        rel = ratio / target
        ok = 0.9 <= rel <= 1.1
        passes += ok
        print(f'{c:>3} {m:12.1f} {measure:10.1f} {ratio:7.3f} {target:7.2f} {rel:6.3f} '
              f'{"PASS" if ok else "FAIL":>7}')
    water = ROOT / 'ai/temp/gate4-raw/calibration-water-law.csv'
    if water.exists():
        wr = list(csv.DictReader(water.open(encoding='utf-8')))
        if wr:
            saving = [r for r in wr if 'saving' in (r.get('check', '').lower())]
            print(f'check 15 (water law): {saving[0] if saving else wr}')
    print(f'\nResult: {passes} of {len(CHECKS)} pass (check 15 separate).')
    return 0


if __name__ == '__main__':
    sys.exit(main())
