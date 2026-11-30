# -*- coding: utf-8 -*-
"""Rebase the aircraft overhaul fields onto the heavy check.

The availability pass established that the overhaul event is the heavy check, not the routine C
check. The overhaul interval fields still fire on the C-check limbs, so this pass moves the three
interval limbs and keeps the out-of-service duration inside the heavy-check range.

The recommendation and its sources are in `wear-aircraft-availability-research.md` section 10.5.
Only the families with a stated heavy limb are changed; the rest keep the C-check limbs and are
recorded as a gap.

Distance conversion: the pakset already encodes 6,000 flight hours as 4,200,000 historical km, a
700 km/h block speed, and divides by the time-model factor 76.0917 to reach game km. The same
conversion is applied to the heavy-check flight hours of each family.

Usage:
    py -3 New/ai/cost-balancing/build_aircraft_overhaul_targets.py
"""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

from build_wear_targets import Veh, first, sections

BLOCK_KMH = 700.0        # the block speed the existing A320 interval encodes: 4.2m km / 6,000 FH
KM_FACTOR = 76.0917      # real active year / game year, the time-model factor
NEW = Path(__file__).resolve().parents[2]

COLUMNS = ['dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
           'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'class', 'class_scope',
           'class_share', 'status', 'approved_by', 'approved_date', 'comment', 'value_low',
           'value_high']

# family, file regex, heavy-check flight hours (0 = no hour limb), takeoffs, months, class key
FAMILIES = [
    ('A320 family', r'airbus-a3(18|19|20|21)|airbus-a320-cargo', 26000, 18000, 144,
     'Airbus A320 family'),
    ('737NG and 737 MAX', r'boeing-737-(700|800|900|max)', 0, 36000, 144, 'Boeing 737NG and 737 MAX'),
    ('737 Classic', r'boeing-737-(300|400)', 18500, 0, 87, 'Boeing 737 Classic'),
    ('737-100 and 737-200', r'boeing-737-(100|200)', 20000, 0, 0,
     'Boeing 737-100 and 737-200'),
    ('ATR 42 and ATR 72', r'atr-(42|72)-', 0, 36000, 144, 'ATR 42 and ATR 72'),
]

SOURCE = ('Aircraft Commerce Issue 44 (A320), Issue 70 (737NG), Issue 49 (ATR), Issue 38 '
          '(737-200) and Issue 40 (737 Classic), as recorded in wear-report-aircraft-cycles '
          'section 2 and wear-aircraft-availability-research section 10.5')


def family_of(dat_file: str) -> tuple | None:
    for row in FAMILIES:
        if re.search(row[1], dat_file, re.I):
            return row
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, default=Path(__file__).resolve().parent /
                    'wear-aircraft-overhaul-targets.csv')
    ap.add_argument('--approved-by', default='')
    ap.add_argument('--approved-date', default='')
    args = ap.parse_args()

    vehs = [v for v in sections() if v.dat_file.startswith('air/')]
    counts: dict[str, int] = {}
    for v in vehs:
        fam = family_of(v.dat_file)
        if fam:
            counts[fam[0]] = counts.get(fam[0], 0) + 1
    air_total = len(vehs)

    rows: list[dict[str, str]] = []
    for v in vehs:
        fam = family_of(v.dat_file)
        if fam is None:
            continue
        name, _rx, hours, takeoffs, months, klass = fam
        share = 100.0 * counts[name] / air_total
        scope = f'{name}: every air object in the family, {counts[name]} of {air_total} aircraft objects'
        for field, value, grade, method, conf, basis, conversion, comment in [
            ('max_distance_between_overhauls',
             str(int(round(hours * BLOCK_KMH / KM_FACTOR))) if hours else '0',
             'DERIVED', 'derived', 'low',
             (f'Heavy-check hour limb {hours:,} FH x {BLOCK_KMH:.0f} km/h block speed = '
              f'{hours * BLOCK_KMH:,.0f} historical km, divided by the time-model factor '
              f'{KM_FACTOR} = {hours * BLOCK_KMH / KM_FACTOR:,.0f} game km. '
              f'Class {counts[name]} of {air_total} aircraft objects ({share:.1f} per cent).')
             if hours else
             ('No heavy-check hour limb is stated for the family, so the distance trigger is '
              f'removed. Class {counts[name]} of {air_total} aircraft objects ({share:.1f} per cent).'),
             'historical km = flight hours x block speed; game km = historical km / 76.0917',
             (f'aircraft overhaul: heavy check {hours:,} FH' if hours
              else 'aircraft overhaul: no hour limb; cycles and months trigger') ),
            ('max_takeoffs', str(takeoffs), 'STATED', 'measured', 'medium',
             (f'Heavy structural cycle limit {takeoffs:,} flight cycles. '
              f'Class {counts[name]} of {air_total} aircraft objects ({share:.1f} per cent).')
             if takeoffs else
             ('No heavy-check cycle limit is stated for the family; the 37,500-cycle figure is a '
              'supplemental structural inspection trigger, not a heavy-check trigger, so the cycle '
              f'trigger is removed. Class {counts[name]} of {air_total} aircraft objects '
              f'({share:.1f} per cent).'),
             'direct', 'aircraft overhaul: heavy check cycle limit'),
            ('max_months_between_overhauls', str(months), 'STATED', 'measured', 'medium',
             (f'Heavy-check calendar limb {months} months. '
              f'Class {counts[name]} of {air_total} aircraft objects ({share:.1f} per cent).')
             if months else
             ('No heavy-check calendar limb is stated for the family, so the time trigger is '
              f'removed. Class {counts[name]} of {air_total} aircraft objects ({share:.1f} per cent).'),
             'direct', 'aircraft overhaul: heavy check calendar limb'),
        ]:
            rows.append({
                'dat_file': v.dat_file, 'base_name': v.name, 'obj': 'vehicle', 'field': field,
                'value': value, 'grade': grade, 'basis': basis, 'source': SOURCE,
                'conversion': conversion, 'method': method, 'confidence': conf,
                'anchor': 'new', 'anchor_years': '', 'class': name, 'class_scope': scope,
                'class_share': f'{share:.1f}', 'status': 'proposed', 'approved_by': '',
                'approved_date': '', 'comment': comment, 'value_low': '', 'value_high': '',
            })

    if args.approved_by:
        for row in rows:
            row['approved_by'] = args.approved_by
            row['approved_date'] = args.approved_date
            row['status'] = 'approved'

    with args.out.open('w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)

    print(f'aircraft objects={air_total} rows={len(rows)}')
    for name, n in sorted(counts.items()):
        print(f'  {name:28s} {n:3d} objects ({100.0 * n / air_total:.1f}%)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
