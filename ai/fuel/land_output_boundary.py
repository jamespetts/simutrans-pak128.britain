# -*- coding: utf-8 -*-
"""Generate the land output-boundary fuel_per_kwh target file.

The engine charges a direct `fuel_per_kwh` per engine or motor output kWh and
divides the rail or wheel work by gear x power_output_ratio. A land value derived
at the rail or wheel boundary must be multiplied by that factor. The conversion
preserves the charge per rail or wheel kWh, and the reference fuel per km, so the
modelled tank is unchanged.

Objects whose fuel_per_kwh line carries the "output boundary" comment are skipped,
so the script is idempotent on a converted tree. It writes
`land-output-boundary-targets.csv`; when that file exists it writes
`land-output-boundary-targets.new.csv` instead, so the applied record is never
overwritten. Review the output before passing it to
`New/ai/cost-balancing/dat_pass.py --write`.

Run:
    py -3 New/ai/fuel/land_output_boundary.py
"""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]  # New/
OUT = Path(__file__).resolve().parent / 'land-output-boundary-targets.csv'
if OUT.exists():
    OUT = OUT.with_name('land-output-boundary-targets.new.csv')
SKIP_DIRS = {'livery-trains'}
MIGRATION_MARK = 'output boundary'
COMMENT_TAG = 'fuel 2026-12-04'

KEY_RE = re.compile(r'^[ \t]*([A-Za-z0-9_]+)[ \t]*=[ \t]*(.*?)[ \t]*$')
COMMENT_RE = re.compile(r'^[ \t]*([A-Za-z0-9_]+)[ \t]*=[ \t]*(.*?)[ \t]*#[ \t]*(.*)$')
SEP_RE = re.compile(r'^[ \t]*-{3,}[ \t]*$')


def split_comment(line: str) -> tuple[str, str, str]:
    """Return (key, value, comment)."""
    m = COMMENT_RE.match(line)
    if m:
        return m.group(1), m.group(2).strip(), m.group(3).strip()
    m = KEY_RE.match(line)
    if m:
        return m.group(1), m.group(2).strip(), ''
    return '', '', ''


def sections(path: Path):
    text = path.read_text(encoding='utf-8', errors='surrogateescape')
    lines = text.splitlines()
    current: dict[str, str] = {}
    comments: dict[str, str] = {}
    seen_obj = False
    for line in lines:
        if SEP_RE.match(line):
            if current:
                yield current, comments
            current, comments, seen_obj = {}, {}, False
            continue
        key, value, comment = split_comment(line)
        if not key:
            continue
        low = key.lower()
        if low == 'obj':
            if seen_obj:
                if current:
                    yield current, comments
                current, comments, seen_obj = {}, {}, False
            seen_obj = True
        if low not in current:
            current[low] = value
            comments[low] = comment
    if current:
        yield current, comments


def half_up(x: float) -> int:
    """Round half away from zero, as dat_pass.py does for integer fields."""
    return int(x + 0.5) if x >= 0 else -int(-x + 0.5)


def mode_unit(engine: str) -> str:
    """The fuel unit of a traction mode."""
    if engine in ('electric', 'battery', 'fuel_cell', 'hydrogen'):
        return 'Wh'
    if engine == 'steam':
        return 'g'
    return 'mL'


def as_ints(value: str, modes: int) -> list[int] | None:
    parts = [p.strip() for p in value.split(',')]
    out: list[int] = []
    for p in parts:
        if p == '':
            out.append(0)
            continue
        try:
            out.append(int(round(float(p))))
        except ValueError:
            return None
    if not out:
        return None
    if len(out) == 1:
        return out * modes
    if len(out) != modes:
        return None
    return out


def main() -> int:
    rows = []
    problems = []
    skipped = Counter()
    classes = Counter()

    for path in sorted(NEW.rglob('*.dat')):
        rel = path.relative_to(NEW)
        if rel.parts and rel.parts[0] in SKIP_DIRS:
            continue
        for sec, comments in sections(path):
            if sec.get('obj', '').strip().lower() != 'vehicle':
                continue
            fuel_text = sec.get('fuel_per_kwh', '')
            if not fuel_text:
                continue
            waytype = sec.get('waytype', '').lower()
            if waytype in ('water', 'air'):
                continue
            if MIGRATION_MARK in comments.get('fuel_per_kwh', ''):
                skipped['already migrated'] += 1
                continue
            name = sec.get('name', '')
            engines = [e.strip().lower() for e in sec.get('engine_type', '').split(',') if e.strip()]
            modes = max(1, len(engines))
            fuel = as_ints(fuel_text, modes)
            gear = as_ints(sec.get('gear', '') or '100', modes)
            por = as_ints(sec.get('power_output_ratio', '') or '100', modes)
            if fuel is None or gear is None or por is None:
                problems.append(f'{rel} {name}: unparsed fuel/gear/por')
                continue
            if len(fuel_text.split(',')) not in (1, modes):
                problems.append(f'{rel} {name}: fuel list length != mode count')
                continue
            factors = [(g / 100.0) * (p / 100.0) for g, p in zip(gear, por)]
            if all(abs(f - 1.0) < 1e-9 for f in factors):
                skipped['factor 1.00'] += 1
                continue
            if any(f == 0.0 for f, v in zip(factors, fuel) if v != 0):
                problems.append(f'{rel} {name}: a non-zero fuel value has a zero transmission factor')
                continue
            new = [half_up(v * f) for v, f in zip(fuel, factors)]
            if new == fuel:
                skipped['rounds to the same value'] += 1
                continue

            boundary = 'wheel' if waytype == 'road' else 'rail'
            units = [mode_unit(engines[i] if engines else '') for i in range(modes)]
            old_comment = comments.get('fuel_per_kwh', '')
            klass = old_comment.split(':')[-1].strip() if ':' in old_comment else old_comment.strip()
            klass = klass or 'unlabelled'

            def mode_phrase(i: int) -> str:
                label = f'{engines[i]} ' if engines and len(engines) > 1 else ''
                return f'{label}{fuel[i]} {units[i]}'

            def mode_arithmetic(i: int) -> str:
                label = f'{engines[i]} ' if engines and len(engines) > 1 else ''
                return (f'{label}{fuel[i]} x {factors[i]:.2f} = {fuel[i] * factors[i]:.6g} '
                        f'-> {new[i]} {units[i]}')

            if modes == 1:
                comment = (f'{old_comment}; {COMMENT_TAG}: output boundary x{factors[0]:.2f} '
                           f'({fuel[0]} -> {new[0]})').lstrip('; ')
                subject = f"The mode's specific consumption at the {boundary} boundary is {mode_phrase(0)}"
                verb = 'is'
            else:
                joined = ', '.join(mode_phrase(i) for i in range(modes - 1))
                subject = (f"The modes' specific consumptions at the {boundary} boundary are "
                           f"{joined} and {mode_phrase(modes - 1)}")
                verb = 'are'
                cparts = [f'{engines[i]} {fuel[i]} x {factors[i]:.2f} = {new[i]}' for i in range(modes)]
                comment = f'{old_comment}; {COMMENT_TAG}: output boundary; ' + '; '.join(cparts)
            arithmetic = '; '.join(mode_arithmetic(i) for i in range(modes))
            basis = (
                f"{subject} per {boundary} kWh. The engine charges per engine or motor output kWh "
                f"and divides the {boundary} work by gear x power_output_ratio, so the "
                f"output-boundary {'value is' if modes == 1 else 'values are'} {arithmetic} per output kWh. "
                f"The charge per {boundary} kWh is therefore unchanged. "
                f"The reference fuel per km and the modelled tank are unchanged."
            )
            rows.append({
                'dat_file': str(rel).replace('\\', '/'),
                'base_name': name,
                'field': 'fuel_per_kwh',
                'value': ','.join(str(v) for v in new) if len(fuel_text.split(',')) > 1 else str(new[0]),
                'grade': 'DERIVED',
                'basis': basis,
                'source': ('New/ai/fuel-consumption.md; New/ai/verification-protocol.md section 4.2; '
                           'New/ai/objects/transmission-losses-pakset.md; engine descriptor/vehicle_desc.cc '
                           'get_transmission_factor and vehicle/vehicle.cc calc_fuel_consumption'),
                'conversion': ('Wh or mL per engine or motor output kWh = the value per rail or wheel kWh '
                               'x gear/100 x power_output_ratio/100'),
                'method': 'derived',
                'confidence': 'high',
                'anchor': 'new',
                'anchor_years': '2026',
                'class': klass,
                'class_scope': f'every mode carrying the fuel class label {klass}',
                'class_share': '',
                'status': 'proposed',
                'approved_by': '',
                'comment': comment,
                'note': 'FLEET MIGRATION: rail/wheel boundary to engine or motor output boundary; charge-preserving',
            })
            classes[klass] += 1

    print(f'rows: {len(rows)}')
    for key, n in skipped.most_common():
        print(f'  skipped {key}: {n}')
    if problems:
        print(f'PROBLEMS: {len(problems)}')
        for p in problems[:40]:
            print('  ', p)
        return 1
    if not rows:
        print('no rows: every land mode is at the output boundary')
        return 0

    fields = ['dat_file', 'base_name', 'field', 'value', 'grade', 'basis', 'source', 'conversion',
              'method', 'confidence', 'anchor', 'anchor_years', 'class', 'class_scope', 'class_share',
              'status', 'approved_by', 'comment', 'note']
    with OUT.open('w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f'wrote {OUT} ({OUT.stat().st_size} bytes)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
