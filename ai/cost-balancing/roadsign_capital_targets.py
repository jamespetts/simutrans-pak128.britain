# -*- coding: utf-8 -*-
"""Build the `.dat` target CSV for the roadsign capital unit correction.

Every `Obj=roadsign` object takes `cost` and `signal_upgrade_cost` from
`measured-infrastructure.csv` (`capital_dat`, which `measured_infra.py` now derives at
20.186 `.dat` units per real 1900 GBP). The evidence columns are the class metadata from
`recompute_signals.py` where the object is a classified lineside signal or sign, and the
roadsign rate basis from `measured_infra.roadsign_rate` otherwise.

The previous conversion used 2,018.6 `.dat` per GBP, one hundred times too large:
`roadsign_writer_t::write_obj` multiplies both price keys by 100 to store Simucents, so a
roadsign `.dat` price is in whole Simucredits. The defect and its correction are recorded
in roadsign-capital-unit-error-2026-12-06.md.

Usage:
    py -3 New/ai/cost-balancing/roadsign_capital_targets.py --summary
    py -3 New/ai/cost-balancing/roadsign_capital_targets.py --out ai/temp/roadsign-capital-targets.csv
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

from recompute_signals import CLASSES, classify, signals

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
CSVDATA = HERE / 'measured-infrastructure.csv'
OUT = HERE / 'roadsign-capital-targets-2026-12-07.csv'

# Real 1900 GBP -> `.dat` whole Simucredits for an `Obj=roadsign` capital value.
ROADSIGN_FACTOR = 2018.6 / 100.0

FIELDS = ['dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
          'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'class',
          'class_scope', 'class_share', 'status', 'approved_by', 'approved_date', 'comment',
          'value_low', 'value_high']

CONVERSION = ('GBP 1900 x %.3f = .dat cost, where 20.186 = 2018.6 / 100: '
              'roadsign_writer_t::write_obj multiplies `cost` and `signal_upgrade_cost` by 100 '
              'to store Simucents, so the `.dat` price is in whole Simucredits'
              % ROADSIGN_FACTOR)

# Objects priced by measured_infra.roadsign_rate rather than by the lineside class table.
# The basis in measured-infrastructure.csv is the measured evidence; these rows carry the
# same grade as that evidence.
RATE_SOURCE = ('New/ai/cost-balancing/research-pricing-report-10.md (roadsign prices); '
               'basis row in measured-infrastructure.csv')


def dat_int(text: str) -> int:
    return int(round(float(str(text).strip())))


def evidence(d: dict, row: dict) -> dict:
    """Evidence columns for one roadsign object."""
    name = d['name']
    cls = classify(d)
    if cls:
        rule = CLASSES[cls]
        meta = {
            'grade': rule['grade'],
            'basis': rule['basis'],
            'source': rule['source'],
            'method': rule['method'],
            'confidence': rule['confidence'],
            'anchor': 'new',
            'anchor_years': rule['years'],
            'class': 'rail-lineside-' + cls,
            'class_scope': rule['scope'],
            'class_share': '',
            'status': 'approved',
            'approved_by': 'user',
            'approved_date': '2026-12-06',
            'comment': ('lineside %s class value re-encoded in the roadsign credit unit; the '
                        'GBP target is unchanged' % cls),
            'value_low': dat_int(rule['low'] * ROADSIGN_FACTOR),
            'value_high': dat_int(rule['high'] * ROADSIGN_FACTOR),
        }
        if cls == 'small-sign' and 'electro-pneumatic' in name.lower():
            meta['class_scope'] = ('electro-pneumatic-tunnel-signal-choose, applied at the '
                                   'small-sign rate; its class is an open question')
            meta['comment'] = ('electro-pneumatic tunnel signal re-encoded at the applied '
                               'small-sign value; the class is an open question')
        return meta
    return {
        'grade': 'MEASURED',
        'basis': row['basis'],
        'source': RATE_SOURCE,
        'method': 'measured',
        'confidence': 'medium',
        'anchor': 'new',
        'anchor_years': str(d.get('intro_year') or ''),
        'class': '',
        'class_scope': '',
        'class_share': '',
        'status': 'approved',
        'approved_by': 'user',
        'approved_date': '2026-12-06',
        'comment': ('roadsign rate re-encoded in the roadsign credit unit; the GBP target is '
                    'unchanged'),
        'value_low': '',
        'value_high': '',
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, default=OUT)
    ap.add_argument('--summary', action='store_true')
    args = ap.parse_args()

    rows = {r['name']: r for r in csv.DictReader(CSVDATA.open(encoding='utf-8-sig'))}
    objects = signals(NEW)
    targets = []
    missing = []
    off_band = []
    seen = set()
    for d in objects:
        key = (d['dat_file'], d['name'])
        if key in seen:
            raise SystemExit('duplicate object: %s %s' % key)
        seen.add(key)
        row = rows.get(d['name'])
        if not row or not row['capital_dat'].strip():
            missing.append((d['dat_file'], d['name']))
            continue
        value = dat_int(row['capital_dat'])
        gbp = float(row['capital_gbp'])
        # capital_gbp is rounded to a whole pound in the CSV, so compare relatively.
        if abs(value - gbp * ROADSIGN_FACTOR) > 0.02 * value:
            off_band.append((d['name'], value, gbp * ROADSIGN_FACTOR))
        meta = evidence(d, row)
        for field in ('cost', 'signal_upgrade_cost'):
            targets.append(dict(dat_file=d['dat_file'], base_name=d['name'],
                                obj='roadsign', field=field, value=str(value),
                                conversion=CONVERSION, **meta))

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('w', encoding='utf-8', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(targets)
    print('roadsign objects=%d target rows=%d written to %s'
          % (len(objects), len(targets), args.out))
    print('objects with no measured value: %d' % len(missing))
    for x in missing:
        print('  ', x)
    print('rows outside the 20.186 factor: %d' % len(off_band))
    for x in off_band:
        print('  ', x)
    if args.summary:
        by_value = {}
        for t in targets[::2]:
            by_value.setdefault(t['value'], 0)
            by_value[t['value']] += 1
        for v, n in sorted(by_value.items(), key=lambda kv: int(kv[0])):
            print('  .dat %-8s %3d objects' % (v, n))
    return 0 if not missing else 1


if __name__ == '__main__':
    raise SystemExit(main())
