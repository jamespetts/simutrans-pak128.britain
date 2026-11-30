# -*- coding: utf-8 -*-
"""Build the `.dat` target CSV from the cost-balancing workbooks.

Reads the recalculated workbooks (LibreOffice output, cached formula values) and
writes one row per object and field. The pass script `dat_pass.py` applies the CSV.

The workbooks must be recalculated first:
    soffice --headless --convert-to xlsx --outdir ai/temp/lo-recalc New/cost-balancing-capital.xlsx
    soffice --headless --convert-to xlsx --outdir ai/temp/lo-recalc New/cost-balancing-maintenance.xlsx

Usage:
    py -3 New/ai/cost-balancing/build_dat_targets.py [--capital PATH] [--maintenance PATH] [--out PATH]
"""
from __future__ import annotations

import argparse
import csv
import math
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]

VEHICLE_SHEETS = [
    'Rail vehicles', 'Road vehicles', 'Tram vehicles', 'Water vehicles',
    'Air vehicles', 'Narrow gauge vehicles', 'Maglev vehicles',
]
WAY_SHEETS = [
    'Ways - rail', 'Ways - road', 'Ways - water', 'Ways - tram',
    'Ways - narrow gauge', 'Ways - air', 'Ways - maglev', 'Ways - power',
]
BUILDING_SHEETS = [
    'Bridges & viaducts', 'Tunnels', 'Way objects (electrification)', 'Signals',
    'Signalboxes', 'Roadsigns', 'Stations & bus stops', 'Piers & docks', 'Depots',
]
VALID_OBJ = {
    'vehicle', 'way', 'bridge', 'tunnel', 'way-object', 'roadsign',
    'building', 'pier', 'groundobj', 'crossing',
    'station', 'depot', 'stop',
}

# The workbook's Obj= column uses the sheet's type for stations, stops and depots;
# the .dat sections use Obj=building.
DAT_OBJ = {
    'station': 'building',
    'depot': 'building',
    'stop': 'building',
}

# 1-based column numbers from the workbook headers.
CAP_MEASURED, CAP_CLASS = 20, 27          # Suggested .dat total
WAY_MEASURED, WAY_CLASS = 21, 28          # Suggested .dat way only
MAINT_MEASURED_FIXED, MAINT_CLASS_FIXED = 21, 34
MAINT_MEASURED_KM, MAINT_CLASS_KM = 26, 35


def num(value):
    if value is None:
        return None
    if isinstance(value, (int, float)):
        if isinstance(value, float) and (math.isnan(value) or math.isinf(value)):
            return None
        return float(value)
    text = str(value).strip().replace(',', '')
    if not text:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def first_num(*values):
    for value in values:
        number = num(value)
        if number is not None:
            return number
    return None


# Rows whose measured per-km is a hire or contract rate rather than a maintenance
# rate. The workbook note disowns the figure; the vehicle is fixed-only.
FORCE_ZERO_RUNNINGCOST = {'MailCoach'}


def cell(row, col):
    return row[col - 1] if len(row) >= col else None


def add(rows, file, name, obj, field, value, sheet, source, status=''):
    obj_key = str(obj).strip().lower()
    rows.append({
        'dat_file': str(file).strip(),
        'base_name': str(name).strip(),
        'obj': DAT_OBJ.get(obj_key, str(obj).strip()),
        'field': field,
        'value': '' if value is None else str(value),
        'sheet': sheet,
        'source': source,
        'status': status,
    })


def read_sheet(wb, name):
    ws = wb[name]
    rows = list(ws.iter_rows(min_row=1, max_row=8, values_only=True))
    header_idx = None
    for i, r in enumerate(rows):
        if r and any(str(v).strip() == 'Name (English)' for v in r if v is not None):
            header_idx = i
            break
    if header_idx is None:
        return []
    data = list(ws.iter_rows(min_row=header_idx + 2, values_only=True))
    return [r for r in data if r and r[0] and str(r[0]).strip()]


def valid_row(r):
    """True for a real object row, not a legend or sheet note."""
    file, name, obj = cell(r, 3), cell(r, 2), cell(r, 4)
    if not file or not name or not obj:
        return False
    if str(obj).strip().lower() not in VALID_OBJ:
        return False
    if not str(file).strip().lower().endswith('.dat'):
        return False
    return True


def check_capital_targets(cap_wb):
    """The Overhauls sheet's capital base must be the capital the vehicle sheet selects.

    This is the invariant the 2026-11-30 water defect broke: the vehicle sheet was
    re-based to the per-gross-ton capital, but the Overhauls sheet kept the old
    per-payload capital. The overhaul event is a share of that base, so the two must
    be the same number.
    """
    overhaul = {}
    for r in read_sheet(cap_wb, 'Overhauls & upgrades'):
        name = cell(r, 2)
        if name:
            overhaul[str(name).strip()] = num(cell(r, 13))
    problems = []
    for sheet in VEHICLE_SHEETS:
        for r in read_sheet(cap_wb, sheet):
            if not valid_row(r):
                continue
            name = str(cell(r, 2)).strip()
            selected = first_num(cell(r, 18), cell(r, 25))
            target = overhaul.get(name)
            if selected is None or selected <= 0 or target is None:
                continue
            if abs(selected - target) > max(0.5, 0.005 * abs(selected)):
                problems.append((sheet, name, selected, target))
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--capital', type=Path, default=Path('ai/temp/lo-recalc/cost-balancing-capital.xlsx'))
    ap.add_argument('--maintenance', type=Path, default=Path('ai/temp/lo-recalc/cost-balancing-maintenance.xlsx'))
    ap.add_argument('--out', type=Path, default=Path('ai/temp/dat-targets.csv'))
    args = ap.parse_args()

    cap = openpyxl.load_workbook(args.capital, read_only=True, data_only=True)
    maint = openpyxl.load_workbook(args.maintenance, read_only=True, data_only=True)

    capital_problems = check_capital_targets(cap)
    if capital_problems:
        print('capital-base check failed: %d vehicle rows' % len(capital_problems))
        for sheet, name, selected, target in capital_problems[:40]:
            print('  %-18s %-42s selected=%-12.2f overhaul-base=%-12.2f'
                  % (sheet, name, selected, target))
        print('The Overhauls sheet base must equal the selected vehicle capital.')
        return 1

    targets = []
    stats = Counter()
    missing = []

    # Capital: vehicles, ways, buildings.
    for sheet in VEHICLE_SHEETS + WAY_SHEETS + BUILDING_SHEETS:
        for r in read_sheet(cap, sheet):
            if not valid_row(r):
                continue
            file, name, obj = cell(r, 3), cell(r, 2), cell(r, 4)
            value = first_num(cell(r, CAP_MEASURED), cell(r, CAP_CLASS))
            if value is None:
                stats['capital_blank'] += 1
                missing.append((sheet, name, 'cost'))
                continue
            add(targets, file, name, obj, 'cost', value, sheet, f'capital {CAP_MEASURED}/{CAP_CLASS}')
            stats['cost'] += 1
            if obj and str(obj).strip().lower() == 'way':
                wayonly = first_num(cell(r, WAY_MEASURED), cell(r, WAY_CLASS))
                if wayonly is None:
                    stats['wayonly_blank'] += 1
                    missing.append((sheet, name, 'way_only_cost'))
                else:
                    add(targets, file, name, obj, 'way_only_cost', wayonly, sheet, f'capital {WAY_MEASURED}/{WAY_CLASS}')
                    stats['way_only_cost'] += 1
            if obj and str(obj).strip().lower() == 'roadsign':
                # The workbook's way-only column is the signal upgrade cost.
                upgrade = first_num(cell(r, WAY_MEASURED), cell(r, WAY_CLASS))
                if upgrade is not None:
                    add(targets, file, name, obj, 'signal_upgrade_cost', upgrade, sheet, f'capital {WAY_MEASURED}/{WAY_CLASS}')
                    stats['signal_upgrade_cost'] += 1

    # Maintenance: vehicles get fixed_cost + runningcost; everything else maintenance.
    for sheet in VEHICLE_SHEETS + WAY_SHEETS + BUILDING_SHEETS:
        try:
            rows = read_sheet(maint, sheet)
        except KeyError:
            continue
        for r in rows:
            if not valid_row(r):
                continue
            file, name, obj = cell(r, 3), cell(r, 2), cell(r, 4)
            fixed = first_num(cell(r, MAINT_MEASURED_FIXED), cell(r, MAINT_CLASS_FIXED))
            per_km = first_num(cell(r, MAINT_MEASURED_KM), cell(r, MAINT_CLASS_KM))
            if str(name).strip() in FORCE_ZERO_RUNNINGCOST:
                per_km = 0.0
            if sheet in VEHICLE_SHEETS:
                if fixed is None and per_km is None:
                    stats['maint_blank'] += 1
                    missing.append((sheet, name, 'fixed/per-km'))
                    continue
                if fixed is not None:
                    add(targets, file, name, obj, 'fixed_cost', fixed, sheet, f'maintenance {MAINT_MEASURED_FIXED}/{MAINT_CLASS_FIXED}')
                    stats['fixed_cost'] += 1
                if per_km is not None:
                    add(targets, file, name, obj, 'runningcost', per_km, sheet, f'maintenance {MAINT_MEASURED_KM}/{MAINT_CLASS_KM}')
                    stats['runningcost'] += 1
                else:
                    # Fixed-only class: the workbook's fixed target is the whole cost.
                    add(targets, file, name, obj, 'runningcost', 0, sheet,
                        f'maintenance {MAINT_MEASURED_KM}/{MAINT_CLASS_KM}',
                        'fixed-only; implicit zero')
                    stats['runningcost_implicit_zero'] += 1
            else:
                if fixed is None:
                    stats['maint_blank'] += 1
                    missing.append((sheet, name, 'maintenance'))
                    continue
                add(targets, file, name, obj, 'maintenance', fixed, sheet, f'maintenance {MAINT_MEASURED_FIXED}/{MAINT_CLASS_FIXED}')
                stats['maintenance'] += 1

    # Overhauls & upgrades.
    for r in read_sheet(cap, 'Overhauls & upgrades'):
        if not valid_row(r):
            continue
        file, name, obj = cell(r, 3), cell(r, 2), cell(r, 4)
        fields = [
            ('initial_overhaul_cost', cell(r, 20)),
            ('max_overhaul_cost', cell(r, 21)),
            ('max_distance_between_overhauls', cell(r, 22)),
            ('upgrade_cost', cell(r, 23)),
            ('overhauls_before_max_cost', cell(r, 16)),
        ]
        for field, value in fields:
            number = num(value)
            if number is None:
                stats[f'{field}_blank'] += 1
                continue
            add(targets, file, name, obj, field, number, 'Overhauls & upgrades', field)
            stats[field] += 1
        downtime = num(cell(r, 18))
        if downtime is not None:
            add(targets, file, name, obj, 'overhaul_month_tenths', round(downtime * 10), 'Overhauls & upgrades', 'downtime months x 10')
            stats['overhaul_month_tenths'] += 1

    # Order the rows per object: cost, way_only/signal, fixed, running, overhaul fields.
    order = {
        'cost': 0, 'way_only_cost': 1, 'signal_upgrade_cost': 1, 'maintenance': 1,
        'fixed_cost': 2, 'runningcost': 3,
        'initial_overhaul_cost': 4, 'max_overhaul_cost': 5,
        'overhauls_before_max_cost': 6, 'max_distance_between_overhauls': 7,
        'overhaul_month_tenths': 8, 'upgrade_cost': 9,
    }
    targets.sort(key=lambda t: (t['dat_file'].lower(), t['base_name'].lower(), order.get(t['field'], 99)))

    # Deduplicate identical keys, keeping the last (maintenance/overhaul should be unique).
    seen = {}
    for t in targets:
        key = (t['dat_file'], t['base_name'], t['field'])
        if key in seen:
            stats['duplicate_target'] += 1
        seen[key] = t
    targets = list(seen.values())
    targets.sort(key=lambda t: (t['dat_file'].lower(), t['base_name'].lower(), order.get(t['field'], 99)))

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('w', encoding='utf-8', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=['dat_file', 'base_name', 'obj', 'field', 'value', 'sheet', 'source', 'status'])
        writer.writeheader()
        writer.writerows(targets)

    print(f'wrote {len(targets)} target rows to {args.out}')
    for key, count in sorted(stats.items()):
        print(f'  {key}: {count}')
    if missing:
        print(f'missing values: {len(missing)} (first 40)')
        for item in missing[:40]:
            print('  ', item)


if __name__ == '__main__':
    main()
