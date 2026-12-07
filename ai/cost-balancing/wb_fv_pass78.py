# -*- coding: utf-8 -*-
# JUNK (2026-12-07): this pass repurposed way_only_cost as a renewal share on ground-level
# ways and overwrote the elevated values. Do not use or re-run it. The way-only cost is
# `cost`; way_only_cost is elevated-only. The forge is measured by the renewal-versus-
# creation comparison on a low-earthwork line. See way-and-forge-cost-status.md.
# wb_fv_pass78.py - rebase the way sheets from the way-renewal audit.
#
# Source: ai/temp/way-rebase.csv, produced by the read-only audit in
# ai/temp/way-rebase.md. One row per way object. The CSV carries the scope class,
# the proposed new-way cost and the proposed renewal cost.
#
# The workbook's old "way only" was "total - forge". This pass writes:
#   cost          = the new way cost. For a scope that includes the formation in its
#                   measured total (whole road construction, unsurfaced road, tram
#                   street track incl. bed, rigid air pavement, grass strip) the
#                   engine's forge is deducted once; for a scope that is the way
#                   alone (rail permanent way, flexible pavement, canal channel,
#                   guideway) it is not.
#   way_only_cost = the renewal cost from the audit (the cost of the renewal event:
#                   relaying, resurfacing, overlay, re-stoning, re-seeding, or the
#                   whole surface where the class has no separate renewal).
#
# The forge stays in column 11 as the engine's separate formation charge.
#
# Two audit corrections are applied here:
#   * the four canal rows whose rejected measured binds were never cleared have
#     columns 20-21 cleared, so the `.dat` pass reads the class group;
#   * the `motorway` row is 10x lower than its `motorway-sma` twin; it takes the
#     twin's proposed values (the audit flags UNIT-UNRESOLVED).
#
# Run: py -3 wb_fv_pass78.py [--write]. Dry run by default. Idempotent by header.
import csv
import os
import shutil
import sys

from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
NEW = os.path.dirname(os.path.dirname(HERE))
ROOT = os.path.dirname(NEW)
CAP = os.path.join(NEW, 'cost-balancing-capital.xlsx')
CSV = os.path.join(ROOT, 'ai', 'temp', 'way-rebase.csv')
WRITE = '--write' in sys.argv

HEAD_COST_M = 'Suggested .dat cost\n(new way, measured)'
HEAD_WAY_M = 'Suggested .dat way_only_cost\n(renewal, measured)'
HEAD_COST_C = 'Suggested .dat cost\n(new way, class)'
HEAD_WAY_C = 'Suggested .dat way_only_cost\n(renewal, class)'

# Scopes whose measured/class total includes the formation. The engine's forge
# charges that formation; deduct it once from the way cost.
FORMATION_IN_TOTAL = (
    'incl. earthworks',
    'formation and grading',
    'sett carriageway',
    'concrete, rigid',
    'waterbound macadam',
    'incl. bed',
    'incl. sub-base',
    'graded and seeded',
)

# Rows whose measured pair is in force. The audit's section 2.1 names these two.
MEASURED_IN_FORCE = {'motorway', 'Powerline'}

# Rows with a rejected measured bind still in the sheet.
STALE_MEASURED = {'Canal', 'CanalNarrow', 'CanalShip', 'CanalLargeShip'}


def num(value):
    if isinstance(value, (int, float)):
        return float(value)
    try:
        return float(str(value).strip().replace(',', ''))
    except (TypeError, ValueError):
        return None


def main():
    rows = list(csv.DictReader(open(CSV, encoding='utf-8-sig', newline='')))
    by_sheet = {}
    for row in rows:
        by_sheet.setdefault(row['sheet'], {})[row['base_name']] = row

    wb = load_workbook(CAP)
    changed = 0
    for sheet, sheet_rows in by_sheet.items():
        ws = wb[sheet]
        if ws.cell(6, 20).value == HEAD_COST_M and ws.cell(6, 21).value == HEAD_WAY_M:
            continue
        # The motorway unit correction: take the motorway-sma row's values.
        motorway_sma = sheet_rows.get('motorway-sma') if sheet == 'Ways - road' else None
        for name, audit in sheet_rows.items():
            row = None
            for r in range(7, ws.max_row + 1):
                if ws.cell(r, 2).value == name:
                    row = r
                    break
            if row is None:
                continue
            obj = ws.cell(row, 4).value
            if not obj or str(obj).strip().lower() != 'way':
                continue
            forge = num(ws.cell(row, 11).value) or 0.0
            cost = num(audit['proposed_cost'])
            wayonly = num(audit['proposed_way_only_cost'])
            if cost is None or wayonly is None:
                continue
            basis = str(audit['basis_class'])
            if any(phrase in basis for phrase in FORMATION_IN_TOTAL):
                cost -= forge
            if name == 'motorway' and motorway_sma:
                cost = num(motorway_sma['proposed_cost'])
                wayonly = num(motorway_sma['proposed_way_only_cost'])
            cost = round(cost, 2)
            wayonly = round(wayonly, 2)

            if name in STALE_MEASURED:
                # Clear the rejected measured pair; write the class pair.
                ws.cell(row, 20).value = None
                ws.cell(row, 21).value = None
                ws.cell(row, 27).value = cost
                ws.cell(row, 28).value = wayonly
            elif name in MEASURED_IN_FORCE:
                ws.cell(row, 20).value = cost
                ws.cell(row, 21).value = wayonly
                # Keep the class group consistent with the corrected value.
                ws.cell(row, 27).value = cost
                ws.cell(row, 28).value = wayonly
            else:
                ws.cell(row, 27).value = cost
                ws.cell(row, 28).value = wayonly
            changed += 1
        ws.cell(6, 20).value = HEAD_COST_M
        ws.cell(6, 21).value = HEAD_WAY_M
        ws.cell(6, 27).value = HEAD_COST_C
        ws.cell(6, 28).value = HEAD_WAY_C

    # README note.
    ws = wb['README']
    note = (
        'WAY COSTS (pass 78): "Suggested .dat cost" is the new way cost and "Suggested .dat '
        'way_only_cost" is the renewal cost. The renewal shares are in ai/temp/way-rebase.md: '
        'rail and narrow gauge 51.76 per cent of the new permanent way (NER 1878); road 14.9 '
        'per cent (flexible), 20 per cent (concrete), 6.37 per cent (macadam), 50 per cent '
        '(setts) and 30 per cent (tarmac); air 18 per cent (asphalt), 20 per cent (concrete) '
        'and 25 per cent (grass); tram 85.8-88.6 per cent; water, maglev and power 100 per '
        'cent. The forge column is the engine\'s separate formation charge; it is deducted '
        'once from the cost where the measured total includes the formation. The engine '
        'charges way_only_cost when a way is renewed or replaced on an existing formation.'
    )
    found = False
    for r in range(1, ws.max_row + 1):
        if isinstance(ws.cell(r, 1).value, str) and ws.cell(r, 1).value.startswith('WAY COSTS (pass 78)'):
            found = True
            break
    if not found:
        for r in range(ws.max_row, 0, -1):
            if ws.cell(r, 1).value:
                ws.cell(r + 2, 1).value = note
                break
        changed += 1

    if WRITE and changed:
        backup = os.path.join(ROOT, 'ai', 'temp', 'pre-pass78')
        os.makedirs(backup, exist_ok=True)
        shutil.copy2(CAP, os.path.join(backup, os.path.basename(CAP)))
        wb.save(CAP)
    print(f'way sheets: {changed} changes' + ('' if WRITE else ' (dry run)'))


if __name__ == '__main__':
    main()
