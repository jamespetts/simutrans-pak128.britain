# -*- coding: utf-8 -*-
# wb_fv_pass80.py - fill the blank Object key cells from the independent .dat map.
#
# Twenty-six depots and twenty-one station buildings have a blank Object key cell but
# a unique .dat section. The independent map ai/temp/dat-pass-targets-long.csv resolves
# each one by name; this pass writes the resolved path into column C of both workbooks
# so a rebuild of the target list includes them.
#
# Run: py -3 wb_fv_pass80.py [--write]. Dry run by default.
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
MAP = os.path.join(ROOT, 'ai', 'temp', 'dat-pass-targets-long.csv')
WRITE = '--write' in sys.argv


def main():
    rows = list(csv.DictReader(open(MAP, encoding='utf-8-sig', newline='')))
    resolved = {}
    for r in rows:
        sheet = r['sheet'].split('/', 1)[-1]
        name = r['base_name'].strip().casefold()
        file = r['dat_file'].strip()
        if sheet and name and file:
            resolved.setdefault((sheet, name), file)

    changed = 0
    for path in (CAP, MAINT):
        wb = load_workbook(path)
        for sheet in wb.sheetnames:
            if sheet in ('README', 'Index', 'Params', 'Engine settings'):
                continue
            ws = wb[sheet]
            for r in range(7, ws.max_row + 1):
                name = ws.cell(r, 2).value
                file = ws.cell(r, 3).value
                if not name or file:
                    continue
                key = (sheet, str(name).strip().casefold())
                if key in resolved:
                    ws.cell(r, 3).value = resolved[key]
                    changed += 1
        if WRITE and changed:
            backup = os.path.join(ROOT, 'ai', 'temp', 'pre-pass80')
            os.makedirs(backup, exist_ok=True)
            shutil.copy2(path, os.path.join(backup, os.path.basename(path)))
            wb.save(path)
    print(f'blank Object keys filled: {changed}' + ('' if WRITE else ' (dry run)'))


if __name__ == '__main__':
    main()
