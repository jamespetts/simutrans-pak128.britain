# -*- coding: utf-8 -*-
"""Recompute railway signal and lineside-sign prices at the lineside object scope.

The field is the `cost` of one `Obj=roadsign` object: the lineside signal, board,
beacon or gate itself, including its own installation labour, but excluding track
circuits, point machines, interlocking, control, power, civils, testing and project
management. Those belong to the signalbox and the way, not to the lineside object.

The class values are from research-signal-lineside-prices.md. The script writes a
target CSV with the full evidence schema and, optionally, the source GBP values into
the capital workbook so a later rebuild uses the corrected class prices.

Usage:
    py -3 New/ai/cost-balancing/recompute_signals.py --summary
    py -3 New/ai/cost-balancing/recompute_signals.py --targets ai/temp/signal-targets.csv
    py -3 New/ai/cost-balancing/recompute_signals.py --write-workbook
"""
from __future__ import annotations

import argparse
import csv
import re
from collections import Counter
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
CAP = NEW / 'cost-balancing-capital.xlsx'

# GBP 1900 per object -> .dat units. A roadsign `.dat` `cost` and `signal_upgrade_cost` are
# in whole Simucredits: `roadsign_writer_t::write_obj` multiplies both by 100 before the
# descriptor scale (`descriptor/writer/roadsign_writer.cc`). The factor is therefore
# 1 / (0.00125 x 0.396311 x 100) = 20.186, not the 2,018.6 of a scaled object whose writer
# stores the value unchanged. See roadsign-capital-unit-error-2026-12-06.md.
COST_FACTOR = 1.0 / (0.00125 * 0.396311 * 100)

CLASSES = {
    'simple-semaphore': dict(
        gbp=23, low=20, high=30, grade='MEASURED', method='measured',
        confidence='high', years='1909-1912',
        source=('1912 signal post complete GBP 16.65-33.35, deflated to 1900; '
                'research-signal-lineside-prices'),
        basis=('Simple semaphore post, arm, lamp and wire: GBP 16.65-33.35 in 1912 '
               '(GBP 15.42-30.88 in 1900); midpoint GBP 23. Lineside object only.'),
        scope='sp-semaphore-*, uq-semaphore-*, ib-semaphore-*, lq-semaphore-* (simple), '
              'vane-signal-*, vane-station-signal-*, flag-signal, underground-mechanical-*, '
              'electro-pneumatic-tunnel-signal-stop*, electro-pneumatic-tunnel-signal-distant',
    ),
    'automatic-semaphore': dict(
        gbp=95, low=85, high=110, grade='MEASURED', method='measured',
        confidence='high', years='1909',
        source=('1909 complete automatic signal GBP 97-100, deflated to 1900; '
                'research-signal-lineside-prices'),
        basis=('Complete automatic semaphore signal: GBP 97-100 in 1909 (GBP 94-97 in '
               '1900). The workbook previously gave this class the simple-post GBP 23.'),
        scope='automatic-semaphore-*',
    ),
    'early-colour-light': dict(
        gbp=120, low=95, high=150, grade='ESTIMATE', method='interpolated',
        confidence='very low', years='1920-1945',
        source=('Interpolated between the 1909 complete automatic signal and the '
                'conventional colour-light components; research-signal-lineside-prices'),
        basis=('Early colour-light signal, 1920-45: no direct British lineside price was '
               'found. Placed between the measured 1909 complete automatic signal '
               '(GBP 94-97) and the conventional colour-light class (GBP 95, band '
               '55-140); central GBP 120, band 95-150.'),
        scope='colour-light objects introduced before 1945',
    ),
    'colour-light': dict(
        gbp=95, low=55, high=140, grade='DERIVED', method='derived',
        confidence='medium', years='1959-2010',
        source=('Measured lineside components: 2010 head GBP 1,980; 1912 post '
                'GBP 16.65-33.35; cable and 1962 proving circuits; 1976 BR Research '
                'labour share; research-signal-lineside-prices'),
        basis=('Conventional colour-light signal: hardware and local circuits '
               'GBP 45.9-80.6 in 1900 money plus installation labour at 0.25-0.75 of '
               'hardware = GBP 57.4-141.3; central GBP 95, band 55-140. The whole-scheme '
               'Kent Coast GBP 12,000 per running signal is not the lineside object.'),
        scope='*-colour-light-* (non-LED), speed-signal-*, tvm-shunt-entry-marker*',
    ),
    'led-signal': dict(
        gbp=95, low=55, high=140, grade='DERIVED', method='derived',
        confidence='medium', years='2006-2010',
        source=('2010 LED signal head GBP 1,980 and the same post, cable and labour; '
                'research-signal-lineside-prices'),
        basis=('LED colour-light signal: the measured LED hardware is not shown to differ '
               'from the incandescent head in capital cost; the measured saving is in '
               'maintenance. Central GBP 95, band 55-140.'),
        scope='*-colour-light-led-*',
    ),
    'beacon': dict(
        gbp=20, low=5, high=50, grade='ESTIMATE', method='extrapolated',
        confidence='very low', years='2019',
        source=('Vendor powered-balise site USD 7,000-8,000 (2019), deflated to 1900; '
                'research-signal-lineside-prices'),
        basis=('ETCS/Seltrac beacon: the only located price is a US vendor powered-balise '
               'site at USD 7,000-8,000 (2019) = GBP 44-51 in 1900; passive Eurobalises '
               'fall below that. Central GBP 20, band 5-50.'),
        scope='etcs-beacon*, seltrac-beacon*',
    ),
    'marker-board': dict(
        gbp=2, low=1, high=5, grade='DERIVED', method='derived',
        confidence='medium', years='1935-2026',
        source=('1935 sign GBP 1 2s 6d-1 17s 6d; 2026 rail signs GBP 109-720; '
                'research-signal-lineside-prices'),
        basis=('Lineside marker board: a sign, not a signal. Measured small-sign prices '
               'are GBP 0.65-4.42 in 1900 money; central GBP 2, band 1-5.'),
        scope='etcs-stop-board*, tvm-stop-board*, retb-board, retb-ng-board, '
              'end-of-signalling*, modern-end-of-signalling*, one-train-staff*, '
              'etcs-shunt-entry-marker*',
    ),
    'small-sign': dict(
        gbp=2, low=1, high=5, grade='DERIVED', method='derived',
        confidence='medium', years='1935-2026',
        source=('1935 sign GBP 1 2s 6d-1 17s 6d; 2026 rail signs GBP 109-720; '
                'research-signal-lineside-prices'),
        basis=('Lineside sign or board, small: measured prices GBP 0.65-1.09 in 1935 and '
               'GBP 0.67-4.42 in 2026, deflated. Central GBP 2, band 1-5.'),
        scope='OneWay, NoEntry, PrivateRoad, RailOneWay, ChooseSign*, '
              'EndofChooseSignal*, one-way-sign*',
    ),
    'large-sign': dict(
        gbp=45, low=40, high=80, grade='STATED', method='measured',
        confidence='low', years='2017',
        source=('2017 advance direction sign GBP 5,000, deflated to 1900; '
                'research-signal-lineside-prices'),
        basis=('Large motorway-class sign: GBP 5,000 in 2017 = GBP 42.80 in 1900; central '
               'GBP 45, band 40-80.'),
        scope='MotorwaySign',
    ),
    'level-crossing-gate': dict(
        gbp=220, low=160, high=285, grade='DERIVED', method='derived',
        confidence='low', years='1965',
        source=('Jewell, IRSE Proceedings 1965, discussion p. 133: special equipment '
                'about 20 per cent of a GBP 5,000-6,000 crossing; '
                'research-signal-lineside-prices'),
        basis=('Level-crossing gate or barrier, apparatus only: 20 per cent of GBP '
               '5,000-6,000 in 1965 = GBP 1,000-1,200 = GBP 157-189 in 1900; central '
               'GBP 220, band 160-285. The road surface and crossing works belong to the '
               'way, not the roadsign object.'),
        scope='Railgate, Railgate_narrow',
    ),
}


def read_sections(path: Path):
    with path.open(encoding='utf-8-sig', errors='replace') as fh:
        lines = fh.readlines()
    cur, start = {}, 1
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if not s or s.startswith('#') or '=' not in s:
            continue
        key, value = s.split('=', 1)
        key = key.strip().lower()
        value = value.split('#', 1)[0].strip()
        if key == 'obj' and cur.get('obj'):
            yield start, cur
            cur = {}
            start = i
        cur[key] = value
    if cur:
        yield start, cur


def signals(root=NEW):
    out = []
    for path in sorted(root.rglob('*.dat')):
        if '.git' in path.parts:
            continue
        rel = path.relative_to(root).as_posix()
        for line, d in read_sections(path):
            if d.get('obj', '').lower() == 'roadsign':
                d = dict(d)
                d['dat_file'] = rel
                d['line'] = line
                out.append(d)
    return out


def classify(d):
    name = d.get('name', '')
    low = name.lower()
    try:
        intro = int(float(d.get('intro_year') or 0))
    except ValueError:
        intro = 0
    if 'railgate' in low:
        return 'level-crossing-gate'
    if 'beacon' in low:
        return 'beacon'
    if any(t in low for t in ('stop-board', 'end-of-signalling', 'one-train-staff')):
        return 'marker-board'
    if 'retb' in low and 'board' in low:
        return 'marker-board'
    if 'shunt-entry-marker' in low:
        # The research table places the TVM marker with the conventional signal class
        # and the ETCS marker with the marker boards. Follow it and record the choice.
        return 'marker-board' if low.startswith('etcs') else 'colour-light'
    if 'colour-light' in low:
        if 'led' in low:
            return 'led-signal'
        if intro and intro < 1945:
            return 'early-colour-light'
        return 'colour-light'
    if 'speed-signal' in low:
        return 'colour-light'
    if 'electro-pneumatic' in low and 'choose' not in low:
        # The class table's original scope placed the electro-pneumatic tunnel signal with
        # the automatic semaphore, but the 2026-12-06 pass applied the simple-post rate to
        # the stop and distant objects. That value is retained; the class question and the
        # `-choose` variant, which the class order prices as a small sign, are recorded as
        # open in roadsign-capital-unit-error-2026-12-06.md.
        return 'simple-semaphore'
    if 'semaphore' in low:
        return 'automatic-semaphore' if 'automatic' in low else 'simple-semaphore'
    if 'mechanical' in low or low.startswith('vane-'):
        # Underground mechanical and vane station signals: simple-post class.
        return 'simple-semaphore'
    if 'vane-signal' in low or 'flag-signal' in low:
        return 'simple-semaphore'
    if 'vane-signal' in low or 'flag-signal' in low:
        return 'simple-semaphore'
    if (low in ('oneway', 'noentry', 'privateroad', 'railoneway')
            or 'choose' in low or 'one-way-sign' in low):
        return 'small-sign'
    if 'motorwaysign' in low:
        return 'large-sign'
    return None


def dat_value(gbp):
    return str(int(gbp * COST_FACTOR + 0.5))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--summary', action='store_true')
    ap.add_argument('--targets', type=Path)
    ap.add_argument('--write-workbook', action='store_true')
    ap.add_argument('--root', type=Path, default=NEW)
    args = ap.parse_args()

    all_signals = signals(args.root)
    rows = []
    counts = Counter()
    for d in all_signals:
        cls = classify(d)
        if not cls:
            continue
        rule = CLASSES[cls]
        new = dat_value(rule['gbp'])
        current = (d.get('cost') or '').strip()
        if current == new:
            counts[cls + '-unchanged'] += 1
            continue
        counts[cls] += 1
        for field in ('cost', 'signal_upgrade_cost'):
            rows.append({
                'dat_file': d['dat_file'], 'base_name': d['name'], 'obj': 'roadsign',
                'field': field, 'value': new,
                'grade': rule['grade'], 'basis': rule['basis'], 'source': rule['source'],
                'conversion': ('GBP 1900 x %.3f = .dat cost, where the roadsign writer multiplies '
                               'the .dat value by 100 to store Simucents, so the .dat cost is in '
                               'whole Simucredits' % COST_FACTOR),
                'method': rule['method'], 'confidence': rule['confidence'],
                'anchor': 'fleet-average', 'anchor_years': rule['years'],
                'class': 'rail-lineside-' + cls, 'class_scope': rule['scope'],
                'class_share': '%.1f' % (100.0 * counts[cls] / max(1, len(all_signals))),
                'status': 'proposed', 'approved_by': 'user', 'approved_date': '2026-11-30',
                'comment': 'signal lineside scope: %s' % cls,
                'value_low': dat_value(rule['low']), 'value_high': dat_value(rule['high']),
            })

    print('roadsign objects=%d classified=%d target rows=%d' % (
        len(all_signals), sum(counts.values()), len(rows)))
    for cls, n in sorted(counts.items()):
        print('  %-28s %d' % (cls, n))

    if args.targets:
        fields = ['dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis',
                  'source', 'conversion', 'method', 'confidence', 'anchor',
                  'anchor_years', 'class', 'class_scope', 'class_share', 'status',
                  'approved_by', 'approved_date', 'comment', 'value_low', 'value_high']
        args.targets.parent.mkdir(parents=True, exist_ok=True)
        with args.targets.open('w', encoding='utf-8', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        print('target written: %s' % args.targets)

    if args.write_workbook:
        wb = openpyxl.load_workbook(CAP, data_only=False)
        updated = 0
        for sheet in ('Signals', 'Roadsigns'):
            ws = wb[sheet]
            for r in range(7, ws.max_row + 1):
                name = ws.cell(r, 2).value
                if not name:
                    continue
                d = next((x for x in all_signals if x['name'] == str(name).strip()), None)
                if not d:
                    continue
                cls = classify(d)
                if not cls:
                    continue
                rule = CLASSES[cls]
                ws.cell(r, 22, rule['gbp'])
                ws.cell(r, 24, 'signal lineside scope (%s): %s' % (cls, rule['basis']))
                updated += 1
        wb.save(CAP)
        print('workbook rows updated: %d' % updated)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
