# -*- coding: utf-8 -*-
"""Bi-mode fuel cost comparison from the current probe run.

Reads the fuel price series from `New/config/fuel.tab` and the cross-mode probe
rows from `ai/temp/gate4-raw/calibration-journeys.csv`, and prints for each
multi-mode object and mode: the charge per km, the charge per rail kWh, and the
cost per km at the 2025 and 2026 net prices.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FUEL = ROOT / 'New/config/fuel.tab'
JOURNEYS = ROOT / 'ai/temp/gate4-raw/calibration-journeys.csv'


def series(name: str) -> dict[int, float]:
    text = FUEL.read_text(encoding='utf-8')
    m = re.search(r'^fuel\[' + re.escape(name) + r'\]=(.*)$', text, re.M)
    if not m:
        raise SystemExit(f'no fuel[{name}]')
    parts = [p.strip() for p in m.group(1).split(',')]
    out = {}
    for i in range(0, len(parts) - 1, 2):
        out[int(parts[i])] = float(parts[i + 1]) / 192.0  # pence per unit
    return out


def price(s: dict[int, float], year: int) -> float:
    years = sorted(s)
    if year in s:
        return s[year]
    # linear interpolation between the bounding years
    lo = max(y for y in years if y <= year)
    hi = min(y for y in years if y >= year)
    if lo == hi:
        return s[lo]
    return s[lo] + (s[hi] - s[lo]) * (year - lo) / (hi - lo)


ELEC = series('electric')
DIESEL = series('diesel')

rows = list(csv.DictReader(JOURNEYS.open(encoding='utf-8')))
groups = {}
for r in rows:
    if not r['check'].startswith('19'):
        continue
    groups.setdefault(r['check'], []).append(r)

print(f'prices: 2025 electric {price(ELEC,2025):.2f} p/kWh, diesel {price(DIESEL,2025):.2f} p/L; '
      f'2026 electric {price(ELEC,2026):.2f} p/kWh, diesel {price(DIESEL,2026):.2f} p/L')
print()
print(f'{"check":<5} {"mode":<4} {"charge/km":>12} {"unit":<5} {"per rail kWh":>13} '
      f'{"2025 p/km":>9} {"2026 p/km":>9}')
for check in sorted(groups, key=lambda c: (len(c), c)):
    for r in groups[check]:
        mode = int(r['mode'])
        per_km = float(r['charged_per_km'])
        mech = float(r['mech_kWh_per_km'])
        unit = r['unit']
        if unit == 'mixed':
            unit = 'Wh/km' if mode == 0 or (check == '19c' and mode == 1) else 'mL/km'
        per_kwh = per_km / mech if mech else 0
        if 'Wh' in unit:
            p25 = per_km / 1000.0 * price(ELEC, 2025)
            p26 = per_km / 1000.0 * price(ELEC, 2026)
        else:
            p25 = per_km / 1000.0 * price(DIESEL, 2025)
            p26 = per_km / 1000.0 * price(DIESEL, 2026)
        print(f'{check:<5} {mode:<4} {per_km:12.1f} {unit:<5} {per_kwh:13.1f} {p25:9.2f} {p26:9.2f}')
    # ratio
    modes = groups[check]
    if len(modes) >= 2:
        def cost(r, year):
            per_km = float(r['charged_per_km'])
            unit = r['unit']
            if unit == 'mixed':
                unit = 'Wh/km' if int(r['mode']) == 0 or (check == '19c' and int(r['mode']) == 1) else 'mL/km'
            p = price(ELEC, year) if 'Wh' in unit else price(DIESEL, year)
            return per_km / 1000.0 * p
        print(f'      ratio electric/diesel (or first/second): '
              f'2025 {cost(modes[0],2025)/cost(modes[-1],2025):.2f}, '
              f'2026 {cost(modes[0],2026)/cost(modes[-1],2026):.2f}')
    print()
