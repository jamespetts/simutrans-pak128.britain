# -*- coding: utf-8 -*-
# wb_fv_pass79.py - enter the infrastructure-gap audit values in the workbooks.
#
# Source: ai/temp/infra-gaps.csv, the read-only audit in ai/temp/infra-gaps.md.
# The pass writes the proposed cost, way_only_cost and maintenance values into the
# active suggested column of the capital or maintenance workbook, and records the
# audit flag in the row note. It is idempotent by value.
#
# Run: py -3 wb_fv_pass79.py [--write]. Dry run by default.
import csv
import os
import shutil
import sys

from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
NEW = os.path.dirname(os.path.dirname(HERE))
ROOT = os.path.dirname(NEW)
CAP = os.path.join(NEW, 'cost-balancing-capital.xlsx')
MAINT = os.path.join(NEW, 'cost-balancing-maintenance.xlsx')
CSV = os.path.join(ROOT, 'ai', 'temp', 'infra-gaps.csv')
WRITE = '--write' in sys.argv
FLAG = 'pass 79'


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


def append_note(ws, row, note_col, text):
    current = ws.cell(row, note_col).value or ''
    if text in str(current):
        return False
    ws.cell(row, note_col).value = (str(current) + ' | ' if current else '') + text
    return True


def main():
    rows = list(csv.DictReader(open(CSV, encoding='utf-8-sig', newline='')))
    cap = load_workbook(CAP)
    maint = load_workbook(MAINT)
    changed = 0
    for r in rows:
        sheet = r['sheet'].strip()
        name = r['base_name'].strip()
        field = r['field'].strip()
        value = num(r['proposed_value'])
        if value is None:
            continue
        flag = r['flag'].strip()
        if field in ('cost', 'way_only_cost'):
            if sheet not in cap.sheetnames:
                continue
            ws = cap[sheet]
            row = find_row(ws, name)
            if row is None:
                continue
            if field == 'cost':
                measured = num(ws.cell(row, 20).value)
                col = 20 if measured is not None else 27
                if name == 'CanalTub':
                    # A canal carries no separate renewal; keep the way-only value
                    # equal to the new cost.
                    if ws.cell(row, 28).value != value:
                        ws.cell(row, 28).value = value
                        changed += 1
            else:
                measured = num(ws.cell(row, 20).value)
                col = 21 if measured is not None else 28
            if ws.cell(row, col).value != value:
                ws.cell(row, col).value = value
                changed += 1
            if append_note(ws, row, 33, f'{FLAG}: {flag}'):
                changed += 1
        elif field == 'maintenance':
            if sheet not in maint.sheetnames:
                continue
            ws = maint[sheet]
            row = find_row(ws, name)
            if row is None:
                continue
            measured = num(ws.cell(row, 21).value)
            col = 21 if measured is not None else 34
            if ws.cell(row, col).value != value:
                ws.cell(row, col).value = value
                changed += 1
            if append_note(ws, row, 42, f'{FLAG}: {flag}'):
                changed += 1

    note = (
        'INFRASTRUCTURE GAPS (pass 79): BeamBridge, the named tunnels, the electrification gaps, '
        'the power signalbox and the 111 piers take the values in ai/temp/infra-gaps.csv. The pier '
        'maintenance is 0 (capital only). The Channel Tunnel is an upper-bound ESTIMATE; the '
        'severn-tunnel value is the stored synthesis value. The full method and flags are in '
        'ai/temp/infra-gaps.md.'
    )
    for wb in (cap, maint):
        ws = wb['README']
        found = False
        for r in range(1, ws.max_row + 1):
            if isinstance(ws.cell(r, 1).value, str) and ws.cell(r, 1).value.startswith('INFRASTRUCTURE GAPS (pass 79)'):
                found = True
                break
        if not found:
            for r in range(ws.max_row, 0, -1):
                if ws.cell(r, 1).value:
                    ws.cell(r + 2, 1).value = note
                    break
            changed += 1

    if WRITE and changed:
        backup = os.path.join(ROOT, 'ai', 'temp', 'pre-pass79')
        os.makedirs(backup, exist_ok=True)
        shutil.copy2(CAP, os.path.join(backup, os.path.basename(CAP)))
        shutil.copy2(MAINT, os.path.join(backup, os.path.basename(MAINT)))
        cap.save(CAP)
        maint.save(MAINT)
    print(f'infrastructure gaps: {changed} changes' + ('' if WRITE else ' (dry run)'))


if __name__ == '__main__':
    main()
