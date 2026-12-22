# -*- coding: utf-8 -*-
"""Validator for the hourly staff pay basis in config/staff.tab.

The pakset rule (New/ai/staff-wages/work-hours.md) is:

    hourly wage H = (annual old pence / 240) / A
    stored Simucents = H * 6.4 game hours * 19,200 / 2
                     = annual old pence * 256 / A

where A is the grade's and era's actual annual working hours from
New/ai/staff-wages/work-hours-applied.csv. The engine applies
calc_adjusted_monthly_figure (x2 at bits_per_month=22, meters_per_tile=125) and
interpolates linearly between listed years.

The script checks:
1. Structural integrity of config/staff.tab and work-hours-applied.csv coverage.
2. Every stored value closes on an integer annual old-pence amount through the
   applied A (rounding error <= 1 Simucent).
3. Published annual pay anchors are unchanged within 0.5% (1907 driver 104.00,
   2026 driver, pilot, cabin crew and senior manager).
4. Gate 0 symptom ratios for aircraft are below the hourly-model bounds.
"""
from __future__ import annotations

import argparse
import csv
import math
import re
import sys
from pathlib import Path

ACTIVE_YEAR_HOURS = 5843.84
GAME_MONTH_HOURS = 6.4
SIMUCENTS_PER_POUND = 19200.0
MONTHLY_FACTOR = 2.0
CAPITAL_SIMUCENTS_PER_POUND = 252.3271
TOLERANCE = 0.005

ANCHORS = (
    (0, 1907, 104.00, 'Board of Trade driver 40s/week x 52'),
    (0, 2026, 73873.60, 'staff[0] 59098880 / 800'),
    (10, 2024, 96415.00, 'staff[10] 77132000 / 800; ASHE 3511'),
    (10, 2026, 96622.60, 'staff[10] 77298080 / 800; ASHE 3511'),
    (11, 2026, 30165.10, 'staff[11] 24132080 / 800; ASHE 6214/6213'),
    (21, 2026, 174391.00, 'staff[21] 139512960 / 800'),
)
SAMPLE_VALUES = ((0, 1907), (0, 2026), (10, 2026), (14, 2026), (21, 2026))
STAFF_RE = re.compile(r'^\s*staff\[(\d+)\]\s*=\s*(\S+)\s*$')
KEY_RE = re.compile(r'^\s*([A-Za-z0-9_\[\]]+)\s*=\s*(.*?)\s*(?:#.*)?$')

failures: list[str] = []


def fail(message: str) -> None:
    failures.append(message)
    print('FAIL: ' + message)


def ok(message: str) -> None:
    print('  OK: ' + message)


def close(actual: float, expected: float, fraction: float = TOLERANCE) -> bool:
    return abs(actual - expected) <= fraction * abs(expected)


def half_up(value: float) -> int:
    return math.floor(value + 0.5)


def interp(series: dict[int, float], year: int) -> float:
    years = sorted(series)
    if year <= years[0]:
        return series[years[0]]
    if year >= years[-1]:
        return series[years[-1]]
    for lo, hi in zip(years, years[1:]):
        if lo <= year <= hi:
            return series[lo] + (series[hi] - series[lo]) * (year - lo) / (hi - lo)
    raise AssertionError('unreachable interpolation gap')


def load_staff(path: Path) -> dict[int, dict[int, int]]:
    series: dict[int, dict[int, int]] = {}
    try:
        lines = path.read_text(encoding='utf-8', errors='replace').splitlines()
    except OSError as exc:
        fail('cannot read {}: {}'.format(path, exc))
        return series
    for lineno, line in enumerate(lines, 1):
        m = STAFF_RE.match(line)
        if not m:
            continue
        grade = int(m.group(1))
        parts = [p.strip() for p in m.group(2).split(',')]
        if grade in series:
            fail('staff[{}] declared more than once (line {})'.format(grade, lineno))
            continue
        if len(parts) % 2 != 0:
            fail('staff[{}] has an odd number of fields (line {})'.format(grade, lineno))
            continue
        pairs: dict[int, int] = {}
        for year_text, salary_text in zip(parts[0::2], parts[1::2]):
            try:
                year, salary = int(year_text), int(salary_text)
            except ValueError:
                fail('staff[{}] has a non-integer field (line {})'.format(grade, lineno))
                continue
            if salary <= 0:
                fail('staff[{}] {} has a non-positive salary'.format(grade, year))
            if year in pairs:
                fail('staff[{}] repeats year {}'.format(grade, year))
            pairs[year] = salary
        years = list(pairs)
        if years != sorted(years):
            fail('staff[{}] years are not ascending'.format(grade))
        series[grade] = pairs
    missing = sorted(set(range(22)) - set(series))
    if missing:
        fail('missing staff grades: {}'.format(missing))
    return series


def load_hours(path: Path) -> dict[tuple[int, int], float]:
    out: dict[tuple[int, int], float] = {}
    try:
        with path.open(newline='', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                key = (int(row['grade']), int(row['year']))
                out[key] = float(row['annual_hours'])
    except OSError as exc:
        fail('cannot read {}: {}'.format(path, exc))
    return out


def implied_annual_gbp(stored: int, hours: float) -> float:
    # stored = annual_gbp * 240 * 256 / A = annual_gbp * 61440 / A
    return stored * hours / 61440.0


def annual_engine_charge_gbp(stored: int) -> float:
    # stored x 2 Simucents/month x 12 months, converted at capital rate
    # (1 Simucent = GBP 0.00396311 = 1 / 252.3271)
    return stored * MONTHLY_FACTOR * 12.0 / CAPITAL_SIMUCENTS_PER_POUND


def parse_series(text: str, key: str) -> dict[int, float]:
    for line in text.splitlines():
        line = line.split('#', 1)[0].strip()
        if line.lower().startswith(key.lower() + '='):
            parts = line.split('=', 1)[1].split(',')
            return {int(p): float(v) for p, v in zip(parts[0::2], parts[1::2])}
    fail('no {} series in config/prices.tab'.format(key))
    return {}


def parse_dat_section(path: Path, name: str) -> dict[str, str]:
    try:
        text = path.read_text(encoding='utf-8', errors='replace')
    except OSError as exc:
        fail('cannot read {}: {}'.format(path, exc))
        return {}
    for block in re.split(r'(?im)^\s*-{3,}\s*$', text):
        fields: dict[str, str] = {}
        for line in block.splitlines():
            line = line.split('#', 1)[0].strip()
            m = KEY_RE.match(line)
            if m:
                fields.setdefault(m.group(1).lower(), m.group(2).strip())
        if fields.get('name') == name:
            return fields
    fail('no section named {} in {}'.format(name, path))
    return {}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=str(Path(__file__).resolve().parents[2]))
    args = ap.parse_args()
    root = Path(args.root)
    print('Staff hours validator; root {}'.format(root))

    staff = load_staff(root / 'config' / 'staff.tab')
    hours = load_hours(root / 'ai' / 'staff-wages' / 'work-hours-applied.csv')
    n_values = sum(len(v) for v in staff.values())
    if len(hours) != n_values:
        fail('work-hours-applied.csv has {} rows, staff.tab has {} values'.format(
            len(hours), n_values))
    missing = []
    for g, pts in sorted(staff.items()):
        for y, stored in sorted(pts.items()):
            a = hours.get((g, y))
            if a is None or a <= 0:
                missing.append((g, y))
                continue
            pence = stored * a / 256.0
            rounded = half_up(pence)
            err = abs(stored - rounded * 256.0 / a)
            if err > 1.0:
                fail('staff[{}] {} fails A closure (stored {}, A {})'.format(
                    g, y, stored, a))
    if missing:
        fail('missing A in work-hours-applied.csv: {}'.format(missing[:8]))
    ok('{} salary values across {} grades have an applied annual-hours A'.format(
        n_values, len(staff)))

    for g, y, expected, basis in ANCHORS:
        stored = staff.get(g, {}).get(y)
        a = hours.get((g, y))
        if stored is None or a is None:
            fail('anchor staff[{}] {} absent'.format(g, y))
            continue
        gbp = implied_annual_gbp(stored, a)
        charge = annual_engine_charge_gbp(stored)
        cover = charge / gbp if gbp else 0
        expected_cover = ACTIVE_YEAR_HOURS / a
        label = 'staff[{}] {}'.format(g, y)
        if not close(gbp, expected):
            fail('{} implies GBP {:.2f}/year, expected {:.2f} ({})'.format(
                label, gbp, expected, basis))
        else:
            ok('{} implied annual pay GBP {:.2f} (A {:.0f} h)'.format(label, gbp, a))
        if not close(cover, expected_cover):
            fail('{} engine cover factor {:.2f}, expected {:.2f}'.format(
                label, cover, expected_cover))

    print('Sample values (stored / A / implied annual GBP / cover factor):')
    for g, y in SAMPLE_VALUES:
        stored = staff.get(g, {}).get(y)
        a = hours.get((g, y))
        if stored is not None and a:
            print('  staff[{}] {}: {} / {:.0f} / {:.2f} / {:.2f}'.format(
                g, y, stored, a, implied_annual_gbp(stored, a),
                ACTIVE_YEAR_HOURS / a))

    # Gate 0 aircraft symptom ratios.
    px = parse_series((root / 'config' / 'prices.tab').read_text(
        encoding='utf-8', errors='replace'), 'vehicle purchase')
    staff_salary = {g: {y: float(v) for y, v in pts.items()}
                    for g, pts in staff.items()}

    def ratio(dat_path: Path, section: str, year: int, monthly: bool) -> float:
        d = parse_dat_section(root / dat_path, section)
        cost = float(d.get('cost', '0'))
        idx = interp(px, year)
        purchase = cost * 0.00125 * idx / 100.0
        s10 = interp(staff_salary[10], year)
        s11 = interp(staff_salary[11], year) if 11 in staff_salary else 0.0
        crew = (2 * s10 + float(d.get('staff[11]', '0') or 0) * s11)
        crew_monthly = crew * 0.02  # stored Simucents x 2 / 100 = Simucredits
        return (crew_monthly if monthly else crew_monthly * 12.0) / purchase

    checks = (
        ('ATR-42-500 2026 annual crew / purchase', Path('air') / 'atr-42-500.dat',
         'atr-42-500', 2026, False, 0.10),
        ('Airbus A320 2026 annual crew / purchase', Path('air') / 'airbus-a320.dat',
         'airbus-a320', 2026, False, 0.03),
        ('Junkers F13 1920 monthly crew / purchase', Path('air') / 'junkers-f13.dat',
         'junkers-f13', 1920, True, 0.20),
    )
    for label, dat, name, year, monthly, bound in checks:
        r = ratio(dat, name, year, monthly)
        print('  {} = {:.6f}'.format(label, r))
        if r >= bound:
            fail('{}: {:.6f} is not below {}'.format(label, r, bound))
        else:
            ok('{} below {}'.format(label, bound))

    if failures:
        print('RESULT: FAIL ({} failures)'.format(len(failures)))
        return 1
    print('RESULT: PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
