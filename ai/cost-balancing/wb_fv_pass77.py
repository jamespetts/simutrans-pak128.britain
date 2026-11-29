# -*- coding: utf-8 -*-
# wb_fv_pass77.py - correct the M2 wording and the one measured per-km exception.
#
# 1. The maintenance workbook README, Params C5 and the C2 note on every sheet state
#    the settled conversion: a per-month charge takes the capital rate and the engine's
#    monthly factor; a per-km charge takes the revenue rate. M2 is not an open question.
# 2. The Road vehicles "MailCoach" row carries a measured per-km of 0.7767 GBP/km, which
#    is a hire charge, not a maintenance rate; the row's own note disowns it. The
#    suggested .dat per-km is set to 0 and the note records the reason. The coach is
#    fixed-only.
# 3. The README's "nothing here is applied" statement is replaced by the pass record.
#
# Run: py -3 wb_fv_pass77.py [--write]. Dry run by default. Idempotent by its text.
import os
import shutil
import sys

from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
NEW = os.path.dirname(os.path.dirname(HERE))
WRITE = '--write' in sys.argv

MAINT = os.path.join(NEW, 'cost-balancing-maintenance.xlsx')
CAP = os.path.join(NEW, 'cost-balancing-capital.xlsx')

M2_README = (
    'CONVERSION QUESTIONS: M1 (maintenance display confirmation) is settled by the in-game '
    'reading in New/ai/balance-conversion-check.md: way maintenance reads exactly .dat x 0.02. '
    'M2 has no subject: a per-month charge is booked through finance_t::get_maintenance_with_bits, '
    'which applies calc_adjusted_monthly_figure and the capital rate, and a per-km charge is booked '
    'through the odometer at the revenue rate. No distance enters either conversion. What a distance '
    'does enter is the reference annual distance at which an annual total is split between fixed and '
    'per-km (New/ai/vehicle-cost/mean-annual-distance.md); that distance is stated on every row that '
    'uses it. Vehicle .dat values ARE engine-scaled (karte_t::set_scale); the legacy x8 factor of '
    'Vehicle cost table.ods is that engine scale.'
)
M2_PARAMS = (
    'Game months per source year: the calendar step from an annual figure to a monthly one. '
    'A division by the length of the year, not a fixed/per-km split; no distance enters it '
    '(New/ai/time-model.md, New/ai/conversion-chains.md).'
)
M2_C2 = (
    'Capital timescale for fixed and annual figures. A monthly charge is converted at this rate '
    'and doubled by calc_adjusted_monthly_figure (New/ai/conversion-chains.md).'
)
PASS_NOTE = (
    'THE COSTING PASS: the .dat pass reads this workbook and writes the suggested values with '
    'New/ai/cost-balancing/dat_pass.py; the pass record is '
    'New/ai/cost-balancing/dat-pass-2026-11-29.md. The engine settings on the Engine settings '
    'sheet are applied in config/simuconf.tab, not in a .dat file.'
)
MAILCOACH_NOTE = (
    'pass 77: the measured per-km 0.7767 GBP/km is a coaching hire charge, not a maintenance rate '
    '(the row note cites 1.5d a mile, which is 0.00388 GBP/km). The coach is fixed-only, so the '
    'suggested .dat per-km is 0.'
)


def set_text(ws, cell, text, marker):
    if ws[cell].value == text:
        return False
    if marker and isinstance(ws[cell].value, str) and marker in ws[cell].value:
        return False
    ws[cell] = text
    return True


def main():
    changed = 0
    wb = load_workbook(MAINT)
    ws = wb['README']
    if set_text(ws, 'A83', M2_README, 'CONVERSION QUESTIONS'):
        # Clear the two continuation cells.
        ws['A84'] = None
        ws['A85'] = None
        changed += 1
    if set_text(ws, 'A93', PASS_NOTE, 'THE COSTING PASS'):
        ws['A94'] = None
        changed += 1
    params = wb['Params']
    if set_text(params, 'C5', M2_PARAMS, 'Game months per source year: the calendar step'):
        changed += 1
    for name in wb.sheetnames:
        if name in ('README', 'Index', 'Params'):
            continue
        ws2 = wb[name]
        if set_text(ws2, 'C2', M2_C2, 'Capital timescale for fixed and annual figures'):
            changed += 1
    # MailCoach per-km.
    ws3 = wb['Road vehicles']
    for row in range(7, ws3.max_row + 1):
        if ws3.cell(row, 2).value == 'MailCoach':
            if ws3.cell(row, 26).value not in (0, None):
                ws3.cell(row, 26).value = 0
                changed += 1
            note = ws3.cell(row, 42).value or ''
            if 'pass 77' not in str(note):
                ws3.cell(row, 42).value = (str(note) + ' | ' if note else '') + MAILCOACH_NOTE
                changed += 1
            break
    if WRITE and changed:
        backup = os.path.join(NEW, 'ai', 'temp', 'pre-pass77')
        os.makedirs(backup, exist_ok=True)
        shutil.copy2(MAINT, os.path.join(backup, os.path.basename(MAINT)))
        wb.save(MAINT)
    print(f'maintenance workbook: {changed} changes' + ('' if WRITE else ' (dry run)'))

    # Capital workbook README: the pass record.
    changed_cap = 0
    wb2 = load_workbook(CAP)
    ws4 = wb2['README']
    for row in range(1, ws4.max_row + 1):
        value = ws4.cell(row, 1).value
        if value == PASS_NOTE:
            break
        if isinstance(value, str) and value.startswith('THE COSTING PASS'):
            ws4.cell(row, 1).value = PASS_NOTE
            changed_cap += 1
            # Clear the continuation line if the old text ran to the next row.
            nxt = ws4.cell(row + 1, 1).value
            if isinstance(nxt, str) and nxt.startswith('operation, run only when'):
                ws4.cell(row + 1, 1).value = None
            break
    if WRITE and changed_cap:
        backup = os.path.join(NEW, 'ai', 'temp', 'pre-pass77')
        os.makedirs(backup, exist_ok=True)
        shutil.copy2(CAP, os.path.join(backup, os.path.basename(CAP)))
        wb2.save(CAP)
    print(f'capital workbook: {changed_cap} changes' + ('' if WRITE else ' (dry run)'))


if __name__ == '__main__':
    main()
