# -*- coding: utf-8 -*-
# wb_fv_pass81.py - mothballed-way maintenance and the combined electrification rows.
#
# User directions, 2026-11-29:
#   * a mothballed way takes no, or very minimal, maintenance;
#   * a combined electrification type costs the sum of the two decomposed types in both
#     capital and maintenance, because two incompatible systems in one place save nothing.
#
# The pass reads the component rows' current class values rather than hard-coding them:
#   DCThirdRailDCCCatenary = DCThirdRail + DCRailCatenary
#   DCThirdRailACCCatenary = DCThirdRail + ACHighSpeedCatenary
#
# Run: py -3 wb_fv_pass81.py [--write]. Dry run by default. Idempotent by value.
import os
import shutil
import sys

from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
NEW = os.path.dirname(os.path.dirname(HERE))
ROOT = os.path.dirname(NEW)
CAP = os.path.join(NEW, 'cost-balancing-capital.xlsx')
MAINT = os.path.join(NEW, 'cost-balancing-maintenance.xlsx')
RECALC_CAP = os.path.join(ROOT, 'ai', 'temp', 'lo-recalc', 'cost-balancing-capital.xlsx')
RECALC_MAINT = os.path.join(ROOT, 'ai', 'temp', 'lo-recalc', 'cost-balancing-maintenance.xlsx')
WRITE = '--write' in sys.argv
FLAG = 'pass 81'


def num(value):
    if isinstance(value, (int, float)):
        return float(value)
    try:
        return float(str(value).strip().replace(',', ''))
    except (TypeError, ValueError):
        return None


def find_row(ws, base_name):
    wanted = str(base_name).strip().casefold()
    for r in range(7, ws.max_row + 1):
        value = ws.cell(r, 2).value
        if value and str(value).strip().casefold() == wanted:
            return r
    return None


def append_note(ws, row, col, text):
    current = ws.cell(row, col).value or ''
    if text in str(current):
        return False
    ws.cell(row, col).value = (str(current) + ' | ' if current else '') + text
    return True


def set_cell(ws, row, col, value):
    if ws.cell(row, col).value == value:
        return False
    ws.cell(row, col).value = value
    return True


def main():
    cap = load_workbook(CAP)
    maint = load_workbook(MAINT)
    changed = 0

    # Mothballed ways: zero maintenance.
    for sheet, name in (
        ('Ways - road', 'mothballed_road'),
        ('Ways - rail', 'rail-mothballed'),
        ('Ways - narrow gauge', 'rail-narrow-mothballed'),
        ('Ways - tram', 'TramTrack-mothballed'),
    ):
        ws = maint[sheet]
        row = find_row(ws, name)
        if row is None:
            continue
        if set_cell(ws, row, 27, 0):
            changed += 1
        if set_cell(ws, row, 34, 0):
            changed += 1
        if append_note(ws, row, 42, f'{FLAG}: mothballed way, maintenance 0'):
            changed += 1

    # Combined electrification: sum of the two decomposed types.
    cap_ws = cap['Way objects (electrification)']
    maint_ws = maint['Way objects (electrification)']
    cap_vals = load_workbook(RECALC_CAP, data_only=True)
    maint_vals = load_workbook(RECALC_MAINT, data_only=True)
    cap_vs = cap_vals['Way objects (electrification)']
    maint_vs = maint_vals['Way objects (electrification)']
    pairs = (
        ('DCThirdRailDCCCatenary', 'DCThirdRail', 'DCRailCatenary', 'DC third rail + DC catenary'),
        ('DCThirdRailACCCatenary', 'DCThirdRail', 'ACHighSpeedCatenary', 'DC third rail + AC catenary'),
    )
    for combined, first, second, label in pairs:
        row = find_row(cap_ws, combined)
        row_a = find_row(cap_vs, first)
        row_b = find_row(cap_vs, second)
        if None in (row, row_a, row_b):
            continue
        price_a, price_b = num(cap_vs.cell(row_a, 22).value), num(cap_vs.cell(row_b, 22).value)
        total_a, total_b = num(cap_vs.cell(row_a, 27).value), num(cap_vs.cell(row_b, 27).value)
        if None not in (price_a, price_b, total_a, total_b):
            price = round(price_a + price_b, 2)
            total = round(total_a + total_b, 2)
            if set_cell(cap_ws, row, 22, price):
                changed += 1
            if set_cell(cap_ws, row, 27, total):
                changed += 1
            if append_note(cap_ws, row, 24, f'{FLAG}: {label}, capital = {first} + {second}'):
                changed += 1

        mrow = find_row(maint_ws, combined)
        mrow_a = find_row(maint_vs, first)
        mrow_b = find_row(maint_vs, second)
        if None in (mrow, mrow_a, mrow_b):
            continue
        fixed_a, fixed_b = num(maint_vs.cell(mrow_a, 34).value), num(maint_vs.cell(mrow_b, 34).value)
        annual_a, annual_b = num(maint_vs.cell(mrow_a, 27).value), num(maint_vs.cell(mrow_b, 27).value)
        if None not in (fixed_a, fixed_b, annual_a, annual_b):
            fixed = round(fixed_a + fixed_b, 2)
            annual = round(annual_a + annual_b, 2)
            if set_cell(maint_ws, mrow, 34, fixed):
                changed += 1
            if set_cell(maint_ws, mrow, 27, annual):
                changed += 1
            if append_note(maint_ws, mrow, 42, f'{FLAG}: {label}, maintenance = {first} + {second}'):
                changed += 1

    note = (
        'PASS 81: mothballed ways carry 0 maintenance. The combined electrification types are the '
        'sum of the two decomposed types in capital and maintenance (DCThirdRailDCCCatenary = '
        'DCThirdRail + DCRailCatenary; DCThirdRailACCCatenary = DCThirdRail + ACHighSpeedCatenary); '
        'two incompatible systems in one location save nothing.'
    )
    for wb in (cap, maint):
        ws = wb['README']
        found = False
        for r in range(1, ws.max_row + 1):
            if isinstance(ws.cell(r, 1).value, str) and ws.cell(r, 1).value.startswith('PASS 81:'):
                found = True
                break
        if not found:
            for r in range(ws.max_row, 0, -1):
                if ws.cell(r, 1).value:
                    ws.cell(r + 2, 1).value = note
                    break
            changed += 1

    if WRITE and changed:
        backup = os.path.join(ROOT, 'ai', 'temp', 'pre-pass81')
        os.makedirs(backup, exist_ok=True)
        shutil.copy2(CAP, os.path.join(backup, os.path.basename(CAP)))
        shutil.copy2(MAINT, os.path.join(backup, os.path.basename(MAINT)))
        cap.save(CAP)
        maint.save(MAINT)
    print(f'mothballed and combined electrification: {changed} changes' + ('' if WRITE else ' (dry run)'))


if __name__ == '__main__':
    main()
