# -*- coding: utf-8 -*-
"""Apply the literal transmission to every land traction mode.

The new multiplier for each mode is the literal transmission of its power basis:

- rail or wheel basis: 1.00 (the published figure is already at the rail or wheel);
- motor shaft: 0.95 (electric final drive);
- engine shaft: 0.85 diesel-electric, 0.82 diesel-hydraulic, 0.88 mechanical;
  road diesel or petrol: 0.88 (road gearbox);
- linear motor: 1.00.

Two classes keep a measured service calibration in `power_output_ratio`, because
the literal transmission makes a published acceleration benchmark too fast:

- road passenger diesel: 0.88 x 0.86 = 0.7568, from the 1969 Leyland Atlantean
  PDR2/1 road test (0-30 mph in 27.9 s at 15 t gross);
- trolleybus (road electric): 0.95 x 0.84 = 0.798, from the 1949 Sunbeam F4.SD
  road test (0-20 mph in 6.4 s at 10.25 t).

`fuel_per_kwh` is reconverted by new_factor / old_factor, so the charge per rail or
wheel kWh is preserved.

Run:
    py -3 New/ai/fuel/apply_literal_gear.py          # dry run, writes the CSV
Then validate the CSV, dry-run dat_pass, flip the status to applied and write.
"""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]  # New/
REGISTER = NEW / 'ai/physical-register.csv'
OUT = Path(__file__).resolve().parent / 'land-gear-literal-targets.csv'
SKIP_DIRS = {'livery-trains'}
KEY = re.compile(r'^[ \t]*([A-Za-z0-9_]+)[ \t]*=[ \t]*(.*?)[ \t]*$')
COMMENT_RE = re.compile(r'^[ \t]*([A-Za-z0-9_]+)[ \t]*=[ \t]*(.*?)[ \t]*#[ \t]*(.*)$')
SEP = re.compile(r'^[ \t]*-{3,}[ \t]*$')
CALIBRATIONS = {
    'road diesel passenger': (88, 74, '0.6512',
        'the 1969 Commercial Motor Road Test No. 10/69 Leyland Atlantean PDR2/1 at 15 t gross, 0-30 mph in 27.9 s; the built engine gives 26.807 s (0.961) at 0.6512'),
    'road electric': (95, 84, '0.798',
        'the 1949 Commercial Motor Road Test No. 370 Sunbeam F4.SD at 10.25 t, 0-20 mph in 6.4 s'),
}


def half_up(x: float) -> int:
    return int(x + 0.5) if x >= 0 else -int(-x + 0.5)


def split_comment(line: str):
    m = COMMENT_RE.match(line)
    if m:
        return m.group(1), m.group(2).strip(), m.group(3).strip()
    m = KEY.match(line)
    if m:
        return m.group(1), m.group(2).strip(), ''
    return '', '', ''


def sections(path: Path):
    cur, comments = {}, {}
    seen = False
    for line in path.read_text(encoding='utf-8', errors='surrogateescape').splitlines():
        if SEP.match(line):
            if cur:
                yield cur, comments
            cur, comments, seen = {}, {}, False
            continue
        key, value, comment = split_comment(line)
        if not key:
            continue
        if key.lower() == 'obj':
            if seen:
                if cur:
                    yield cur, comments
                cur, comments = {}, {}
            seen = True
        if key.lower() not in cur:
            cur[key.lower()] = value
            comments[key.lower()] = comment
    if cur:
        yield cur, comments


def mode_ints(value: str, modes: int):
    parts = [p.strip() for p in value.split(',')]
    out = []
    for p in parts:
        if p == '':
            out.append(0)
            continue
        try:
            out.append(int(round(float(p))))
        except ValueError:
            return None
    if len(out) == 1:
        return out * modes
    return out if len(out) == modes else None


def literal_for(basis: str, klass: str, comment: str, literal_text: str):
    b = (basis or '').strip().lower()
    k = (klass or '').strip().lower()
    if b in ('rail', 'wheel'):
        return 100, 100, 'at rail/wheel'
    if b == 'motor shaft':
        return 95, 100, 'electric final drive'
    if b == 'linear motor':
        return 100, 100, 'linear motor, no gear'
    if b == 'engine shaft':
        if k in ('road diesel', 'road petrol'):
            return 88, 100, 'road gearbox'
        text = (literal_text or '').strip()
        if ' or ' in text:
            low = comment.lower()
            n = low.find('-')
            token = low[n + 1:] if n >= 0 else ''
            if 'hydraulic' in token:
                return 82, 100, 'diesel-hydraulic'
            if 'mechanical' in token:
                return 88, 100, 'diesel-mechanical'
            return 85, 100, 'diesel-electric'
        m = re.match(r'(\d+)', text)
        if m:
            return int(m.group(1)), 100, text
    return None


def main() -> int:
    reg = {}
    with REGISTER.open(encoding='utf-8-sig', newline='') as fh:
        for row in csv.DictReader(fh):
            key = (row['dat_file'].strip(), row['base_name'].strip(),
                   row['engine_type'].strip().lower(), int(row['mode'] or 0))
            reg[key] = row

    rows = []
    skipped = Counter()
    summary = Counter()
    for path in sorted(NEW.rglob('*.dat')):
        rel = path.relative_to(NEW).as_posix()
        if rel.split('/')[0] in SKIP_DIRS:
            continue
        for sec, comments in sections(path):
            if sec.get('obj', '').lower() != 'vehicle':
                continue
            name = sec.get('name', '')
            engines = [e.strip().lower() for e in sec.get('engine_type', '').split(',') if e.strip()]
            modes = max(1, len(engines))
            gear = mode_ints(sec.get('gear', '') or '100', modes)
            por = mode_ints(sec.get('power_output_ratio', '') or '100', modes)
            fuel = mode_ints(sec.get('fuel_per_kwh', '') or '0', modes)
            if gear is None or por is None or fuel is None:
                skipped['unparsed'] += 1
                continue
            new_gear, new_por, new_fuel = list(gear), list(por), list(fuel)
            detail = []
            klass_name = ''
            changed = False
            freight = (sec.get('freight', '') or '').strip().lower()
            passenger = freight.startswith('passag')
            for m in range(modes):
                key = (rel, name, engines[m] if m < len(engines) else '', m)
                r = reg.get(key)
                if r is None:
                    skipped['no register row'] += 1
                    continue
                if r['status'].startswith('excluded'):
                    skipped['excluded'] += 1
                    continue
                lit = literal_for(r['power_basis'], r['class'], comments.get('fuel_per_kwh', ''),
                                  r.get('literal_transmission_pct', ''))
                if lit is None:
                    skipped['no literal basis'] += 1
                    continue
                g, p, why = lit
                k = (r['class'] or '').strip().lower()
                if k == 'road electric':
                    g, p, product, source = CALIBRATIONS['road electric']
                    why = f'trolleybus service calibration {product} from {source}'
                elif k == 'road diesel' and passenger:
                    g, p, product, source = CALIBRATIONS['road diesel passenger']
                    why = f'road passenger diesel calibration {product} from {source}'
                old_factor = gear[m] / 100.0 * por[m] / 100.0
                new_factor = g / 100.0 * p / 100.0
                if abs(old_factor - new_factor) < 1e-9:
                    skipped['already literal'] += 1
                    continue
                new_fuel[m] = half_up(fuel[m] * new_factor / old_factor) if fuel[m] else 0
                new_gear[m], new_por[m] = g, p
                changed = True
                klass_name = r['class']
                label = f'mode {m} ({engines[m]})' if modes > 1 else ''
                detail.append(f'{label} {old_factor:.4f} -> {new_factor:.4f} ({why})')
                summary[(r['class'], why)] += 1
            if not changed:
                continue
            old_comment = comments.get('fuel_per_kwh', '').strip()
            gear_comment = 'gear 2026-12-04: literal transmission per power basis; ' + '; '.join(
                d.strip() for d in detail)
            fuel_comment = (old_comment + '; fuel 2026-12-04: reconverted for the literal gear').lstrip('; ')
            base = {'dat_file': rel, 'base_name': name, 'grade': 'DERIVED',
                    'source': ('New/ai/physical-register.csv; New/ai/fuel/transmission-and-range-root-cause.md; '
                               'New/ai/fuel/land-transmission-audit.md; New/ai/verification-protocol.md section 3.1'),
                    'conversion': ('gear = literal transmission of the power basis; power_output_ratio = 100 '
                                   'or the measured service calibration; fuel_per_kwh = the measured rail or '
                                   'wheel value x gear/100 x power_output_ratio/100'),
                    'method': 'derived', 'confidence': 'high', 'anchor': 'new', 'anchor_years': '2026',
                    'class': klass_name, 'class_scope': klass_name, 'class_share': '',
                    'status': 'proposed', 'approved_by': ''}
            rows.append(dict(base, field='gear', value=', '.join(str(v) for v in new_gear),
                             basis=('The mode power multiplier is set to the literal transmission of its power '
                                    'basis: ' + '; '.join(d.strip() for d in detail) + '. The previous value was a '
                                    'type-wide service calibration applied through the field that the register '
                                    'defines as the transmission.'),
                             comment=gear_comment))
            rows.append(dict(base, field='power_output_ratio', value=', '.join(str(v) for v in new_por),
                             basis=('power_output_ratio is 100 for a mode whose gear is its full literal '
                                    'transmission. The road passenger diesel class and the trolleybus class keep a '
                                    'measured service calibration in this field because the literal transmission '
                                    'makes their published acceleration benchmark too fast.'),
                             comment='power_output_ratio 2026-12-04: 100, or the measured service calibration'))
            rows.append(dict(base, field='fuel_per_kwh', value=', '.join(str(v) for v in new_fuel),
                             basis=('The charge per rail or wheel kWh is preserved: the new value is the measured '
                                    'rail- or wheel-boundary specific consumption multiplied by the new '
                                    'gear/100 x power_output_ratio/100. The old value was divided by the old '
                                    'factor and multiplied by the new one, with half-up rounding.'),
                             comment=fuel_comment))

    print(f'objects: {len(rows)//3}  field rows: {len(rows)}')
    print('skipped:', dict(skipped))
    print('changes by class and basis:')
    for k, n in summary.most_common(30):
        print(f'  {n:5d}  {k}')

    fields = ['dat_file', 'base_name', 'field', 'value', 'grade', 'basis', 'source', 'conversion',
              'method', 'confidence', 'anchor', 'anchor_years', 'class', 'class_scope', 'class_share',
              'status', 'approved_by', 'comment']
    with OUT.open('w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction='ignore')
        w.writeheader()
        w.writerows(rows)
    print('wrote', OUT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
