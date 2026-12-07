# -*- coding: utf-8 -*-
"""Audit the applied .dat capital and maintenance against measured-infrastructure.csv."""
import csv
import re
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]
CSVDATA = NEW / 'ai' / 'cost-balancing' / 'measured-infrastructure.csv'

SCALED = 2018.6167
UNSCALED = 252.3
SCALED_MAINT = 0.01188936
UNSCALED_MAINT = 0.00792622
# Roadsign capital is in whole Simucredits: the writer multiplies the `.dat` value by 100.
ROADSIGN_FACTOR = SCALED / 100.0


def sections(folder):
    out = {}
    for p in (NEW / folder).glob('*.dat'):
        text = p.read_text(encoding='utf-8-sig', errors='replace')
        for m in re.finditer(r'(?ims)^obj=.*?(?=^obj=|\Z)', text):
            sec = m.group(0)
            nm = re.search(r'(?im)^name=(.*)$', sec)
            co = re.search(r'(?im)^cost=(\d+)', sec)
            ma = re.search(r'(?im)^maintenance=(\d+)', sec)
            if nm:
                out[nm.group(1).strip()] = (
                    int(co.group(1)) if co else None,
                    int(ma.group(1)) if ma else None,
                    p.name,
                )
    return out


def main() -> int:
    rows = list(csv.DictReader(CSVDATA.open(encoding='utf-8-sig')))
    folders = ('ways', 'signalboxes', 'stations', 'depots', 'piers')
    index = {}
    for f in folders:
        index.update(sections(f))
    bad_cost = []
    bad_maint = []
    missing = []
    for r in rows:
        name = r['name']
        if name not in index:
            continue
        cost, maint, fn = index[name]
        # Capital is compared `.dat` to `.dat`: capital_dat is the target in the object's own
        # `.dat` unit and the pass writes it unchanged. Piers and ways have their own unit
        # handling; skip the capital check there.
        if r['capital_dat'] and cost is not None and r['obj_type'] in (
                'signal', 'signalbox', 'station', 'other', 'depot'):
            expected = float(r['capital_dat'])
            if expected and abs(cost - expected) / expected > 0.02:
                bad_cost.append((name, r['obj_type'], cost, expected, fn))
            # Independent unit check for roadsigns: the writer multiplies the `.dat` price by
            # 100, so the `.dat` value must be GBP 1900 x 20.186, not x 2,018.6. This catches
            # both a `.dat` and a CSV written with the scaled factor, which would agree with
            # each other. See roadsign-capital-unit-error-2026-12-06.md.
            gbp = float(r['capital_gbp']) if r['capital_gbp'] else 0.0
            roadsign = r['obj_type'] == 'signal' or (
                r['obj_type'] == 'other' and r['class_'] == 'roadsigns')
            if roadsign and gbp:
                roadsign_expected = gbp * ROADSIGN_FACTOR
                if abs(cost - roadsign_expected) / roadsign_expected > 0.02:
                    bad_cost.append((name, 'roadsign-unit', cost, roadsign_expected, fn))
        if r['maint_gbp_yr'] and maint is not None and r['obj_type'] in (
                'signal', 'signalbox', 'station', 'other', 'depot'):
            factor = SCALED_MAINT if r['obj_type'] != 'depot' else UNSCALED_MAINT * 12
            expected = float(r['maint_gbp_yr']) / factor
            if abs(maint - expected) > 2.0:
                bad_maint.append((name, r['obj_type'], maint, expected, fn))
    print('rows', len(rows), 'indexed', len(index))
    print('cost mismatches', len(bad_cost))
    for x in bad_cost[:30]:
        print('  ', x)
    print('maintenance mismatches', len(bad_maint))
    for x in bad_maint[:40]:
        print('  ', x)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
