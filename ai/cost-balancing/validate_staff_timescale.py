# -*- coding: utf-8 -*-
"""Validator for the staff wage timescale in config/staff.tab.

The staff.tab values are monthly Simucents per person. The engine charges the
salary per person per month, applies calc_adjusted_monthly_figure (x2 at
bits_per_month = 22 and meters_per_tile = 125), and interpolates linearly
between the listed years, clamping at both ends.

Two conversions are possible, and only the capital-rate conversion is correct:

  revenue conversion (the former, wrong basis):
      stored = annual old pence x 10/3           (1 old penny = 80 Simucents)
  capital conversion (the applied basis):
      stored = annual old pence x 0.043806785860375085
             = annual GBP x 10.5136286

The capital conversion makes the engine's annual charge in 1900 pounds equal
the nominal annual pay in pounds of the listed year:
      charge = stored x 2 (monthly factor) x 12 (months)
               / 100 (Simucents per Simucr) x 100 / 252.3271 (GBP1900 per Simucr)
             = stored x 24 / 252.3271

The script has three blocks.

1. Structural checks: all 22 grades present, even year/salary pair counts,
   strictly ascending years, positive integer salaries.
2. Scale checks: each stored value recovers an integer annual old-pence
   amount on the capital conversion; anchors at known years and the engine
   charge path agree with the published annual pay; orderings between grades
   are preserved.
3. Gate 0 regression: the ratio of annual crew pay to purchase price for the
   ATR-42-500 and Airbus A320 in 2026, and of monthly crew pay to purchase
   price for the Junkers F13 in 1920, must be below the stated bounds. These
   ratios are about 76.0917 times too high on the revenue conversion.

Anchors are derived from the annual-pence evidence recorded in config/staff.tab
itself: the pre-change value divided by 800 (annual GBP = annual old pence /
240, times 10/3) gives the annual pay in pounds. The 1907 driver figure of
GBP 104.00 is independently the Board of Trade 40s/week x 52.

Run:
    py -3 New/ai/cost-balancing/validate_staff_timescale.py
    py -3 New/ai/cost-balancing/validate_staff_timescale.py --root New
"""
from __future__ import annotations

import argparse
import math
import re
import sys
from pathlib import Path

# Conversions and engine charge path.
CAPITAL_PER_OLD_PENCE = 0.043806785860375085
OLD_PENCE_PER_GBP = 240.0
OLD_SCALE_FACTOR = 10.0 / 3.0
MONTHLY_FACTOR = 2.0
MONTHS_PER_YEAR = 12.0
SIMUCENTS_PER_SIMUCR = 100.0
SIMUCRS_TO_GBP1900 = 100.0 / 252.3271
TOLERANCE = 0.005

# Annual pay anchors in nominal GBP: (grade, year, GBP, basis).
ANCHORS = (
    (0, 1907, 104.00, 'Board of Trade driver 40s/week x 52; staff[0] 83200 / 800'),
    (0, 2026, 73873.60, 'staff[0] 59098880 / 800'),
    (10, 2024, 96415.00, 'staff[10] 77132000 / 800; ASHE 3511'),
    (10, 2026, 96622.60, 'staff[10] 77298080 / 800; ASHE 3511'),
    (11, 2026, 30165.10, 'staff[11] 24132080 / 800; ASHE 6214/6213'),
)

# Orderings that are documented in staff.tab and are independent of scale.
ORDERINGS = (
    (0, 1907, 1, 1907, 'driver above fireman'),
    (10, 2026, 11, 2026, 'pilot above cabin crew'),
    (21, 2026, 0, 2026, 'senior manager above driver'),
    (15, 2026, 13, 2026, 'senior signaller above junior signaller'),
    (12, 2026, 4, 2026, 'workshop staff above general labourer'),
)

SAMPLE_VALUES = ((0, 1907), (0, 2026), (10, 2026), (21, 2026))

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
    """Engine-style linear interpolation with clamping at both ends."""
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
    extra = sorted(set(series) - set(range(22)))
    if missing:
        fail('missing staff grades: {}'.format(missing))
    if extra:
        fail('unexpected staff grades: {}'.format(extra))
    return series


def implied_annual_gbp(stored: int) -> float:
    return stored / CAPITAL_PER_OLD_PENCE / OLD_PENCE_PER_GBP


def annual_charge_gbp1900(stored: int) -> float:
    return (stored * MONTHLY_FACTOR * MONTHS_PER_YEAR
            / SIMUCENTS_PER_SIMUCR * SIMUCRS_TO_GBP1900)


def check_scale(series: dict[int, dict[int, int]]) -> None:
    count = 0
    worst_rounding = 0.0
    out_of_band: list[str] = []
    for grade in sorted(series):
        for year, stored in sorted(series[grade].items()):
            count += 1
            pence = stored / CAPITAL_PER_OLD_PENCE
            gbp = implied_annual_gbp(stored)
            worst_rounding = max(worst_rounding,
                                 abs(stored - round(pence) * CAPITAL_PER_OLD_PENCE))
            if not 1.0 <= gbp <= 1_000_000.0:
                out_of_band.append('staff[{}] {} implies GBP {:.2f}'.format(grade, year, gbp))
    if out_of_band:
        fail('{} values imply an annual GBP outside 1 to 1,000,000; examples: {}'.format(
            len(out_of_band), '; '.join(out_of_band[:5])))
    ok('{} salary values across 22 grades checked'.format(count))
    ok('worst rounding closure to an integer annual old-pence amount: {:.4f} Simucents'
       .format(worst_rounding))
    if worst_rounding > 1.0:
        fail('a stored value does not close on an integer annual old-pence amount')

    for grade, year, expected, basis in ANCHORS:
        stored = series.get(grade, {}).get(year)
        if stored is None:
            fail('anchor staff[{}] {} is absent'.format(grade, year))
            continue
        gbp = implied_annual_gbp(stored)
        charge = annual_charge_gbp1900(stored)
        label = 'staff[{}] {}'.format(grade, year)
        if not close(gbp, expected):
            fail('{} implies GBP {:.2f} a year, expected GBP {:.2f} ({:.2f}%, {}); '
                 'values may be on the revenue conversion'.format(
                     label, gbp, expected, 100.0 * (gbp / expected - 1.0), basis))
        else:
            ok('{} implies GBP {:.2f} a year, anchor GBP {:.2f}'.format(label, gbp, expected))
        if not close(charge, expected):
            fail('{} charges GBP1900 {:.2f} a year, expected GBP1900 {:.2f} ({:.2f}%)'
                 .format(label, charge, expected, 100.0 * (charge / expected - 1.0)))
        else:
            ok('{} engine charge GBP1900 {:.2f}, anchor GBP1900 {:.2f}'
               .format(label, charge, expected))

    for hi_g, hi_y, lo_g, lo_y, label in ORDERINGS:
        hi = series.get(hi_g, {}).get(hi_y)
        lo = series.get(lo_g, {}).get(lo_y)
        if hi is None or lo is None:
            fail('ordering {}: a required point is absent'.format(label))
        elif hi <= lo:
            fail('ordering {}: staff[{}] {} = {} is not above staff[{}] {} = {}'
                 .format(label, hi_g, hi_y, hi, lo_g, lo_y, lo))
        else:
            ok('ordering {}: {} > {}'.format(label, hi, lo))

    print('Sample values (stored / implied annual GBP / engine charge GBP1900):')
    for grade, year in SAMPLE_VALUES:
        stored = series.get(grade, {}).get(year)
        if stored is not None:
            print('  staff[{}] {}: {} / {:.2f} / {:.2f}'.format(
                grade, year, stored, implied_annual_gbp(stored), annual_charge_gbp1900(stored)))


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


def check_regression(root: Path, series: dict[int, dict[int, int]]) -> None:
    prices = parse_series((root / 'config' / 'prices.tab').read_text(
        encoding='utf-8', errors='replace'), 'vehicle purchase')
    if not prices:
        return
    purchase_index_2026 = interp(prices, 2026)
    purchase_index_1920 = interp(prices, 1920)
    # The stored value is monthly Simucents per person; the engine doubles it
    # and divides by 100 to charge Simucredits.
    simucr_per_stored_cent = MONTHLY_FACTOR / SIMUCENTS_PER_SIMUCR

    cases = []
    atr = parse_dat_section(root / 'air' / 'atr-42-500.dat', 'atr-42-500')
    a320 = parse_dat_section(root / 'air' / 'airbus-a320.dat', 'airbus-a320')
    f13 = parse_dat_section(root / 'air' / 'junkers-f13.dat', 'junkers-f13')
    if atr and a320 and f13:
        cases = [
            ('ATR-42-500 2026 annual crew / purchase', 2026, atr, 0.05, True),
            ('Airbus A320 2026 annual crew / purchase', 2026, a320, 0.02, True),
            ('Junkers F13 1920 monthly crew / purchase', 1920, f13, 0.10, False),
        ]

    for label, year, dat, bound, annualise in cases:
        try:
            raw_cost = float(dat['cost'])
        except (KeyError, ValueError):
            fail('{}: no usable cost'.format(label))
            continue
        index = purchase_index_2026 if year == 2026 else purchase_index_1920
        purchase_simucr = raw_cost * 0.00125 * index / 100.0
        monthly_cents = 0.0
        for grade in (10, 11):
            wage_series = series.get(grade)
            if not wage_series:
                fail('{}: staff[{}] is missing'.format(label, grade))
                continue
            stored = interp({y: float(v) for y, v in wage_series.items()}, year)
            try:
                count = int(float(dat.get('staff[{}]'.format(grade), '0')))
            except ValueError:
                fail('{}: bad staff[{}] count'.format(label, grade))
                continue
            monthly_cents += stored * count
        monthly_simucr = monthly_cents * simucr_per_stored_cent
        crew_simucr = monthly_simucr * MONTHS_PER_YEAR if annualise else monthly_simucr
        ratio = crew_simucr / purchase_simucr
        print('  {} = {:.6f} (purchase {:.2f} Simucr, crew {:.2f} Simucr)'.format(
            label, ratio, purchase_simucr, crew_simucr))
        if ratio >= bound:
            fail('{}: {:.6f} is not below {:.2f}'.format(label, ratio, bound))
        else:
            ok('{} below {:.2f}'.format(label, bound))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    default_root = Path(__file__).resolve().parents[2]
    parser.add_argument('--root', type=Path, default=default_root,
                        help='pakset source root (default: {})'.format(default_root))
    args = parser.parse_args()
    root = args.root
    print('Staff timescale validator; root {}'.format(root))
    series = load_staff(root / 'config' / 'staff.tab')
    if len(series) != 22:
        fail('expected 22 staff grades, found {}'.format(len(series)))
    check_scale(series)
    check_regression(root, series)
    if failures:
        print('RESULT: FAIL ({} failures)'.format(len(failures)))
        return 1
    print('RESULT: PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
