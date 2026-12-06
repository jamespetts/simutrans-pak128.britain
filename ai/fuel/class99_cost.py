# -*- coding: utf-8 -*-
"""Per-km fuel cost of the Class 99's two modes, with the traction/auxiliary split.

Uses the current probe rows (check 19 solo and 19g with 30 containers), the
stored specific consumption and transmission per mode, and the net fuel prices in
config/fuel.tab.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FUEL = ROOT / 'New/config/fuel.tab'
JOURNEYS = ROOT / 'ai/temp/gate4-raw/calibration-journeys.csv'


def series(name):
    text = FUEL.read_text(encoding='utf-8')
    m = re.search(r'^fuel\[' + re.escape(name) + r'\]=(.*)$', text, re.M)
    parts = [p.strip() for p in m.group(1).split(',')]
    return {int(parts[i]): float(parts[i + 1]) / 192.0 for i in range(0, len(parts) - 1, 2)}


def price(s, year):
    years = sorted(s)
    lo = max(y for y in years if y <= year)
    hi = min(y for y in years if y >= year)
    return s[lo] if lo == hi else s[lo] + (s[hi] - s[lo]) * (year - lo) / (hi - lo)


ELEC, DIESEL = series('electric'), series('diesel')
# Class 99 modes: electric sfc 1316 Wh/output kWh, factor 1.00;
# diesel sfc 240 mL/output kWh, factor 0.85; regen 35 per cent electric, 0 diesel.
MODE = {
    '0': dict(name='electric', sfc=1316.0, factor=1.00, regen=0.35, unit='Wh', price=ELEC, aux=52360.0),
    '1': dict(name='diesel', sfc=240.0, factor=0.85, regen=0.00, unit='mL', price=DIESEL, aux=17240.0),
}

rows = {(r['check'], r['mode']): r for r in csv.DictReader(JOURNEYS.open(encoding='utf-8'))
        if r['check'] in ('19', '19g')}
print(f'prices: 2025 electric {price(ELEC,2025):.2f} p/kWh, diesel {price(DIESEL,2025):.2f} p/L; '
      f'2026 electric {price(ELEC,2026):.2f}, diesel {price(DIESEL,2026):.2f}')
print()
for check, label in (('19', 'solo, 300 km at 80 km/h'), ('19g', '+30 containers (1,346 t)')):
    print(label)
    for mode in ('0', '1'):
        m = MODE[mode]
        r = rows[(check, mode)]
        mech = float(r['mech_kWh_per_km'])
        brake = float(r['brake_kWh_per_km'])
        charged = float(r['charged_per_km'])
        km = float(r['distance_km'])
        hours = float(r['minutes']) / 60.0
        aux_units = m['aux'] * hours / km
        traction_units = charged - aux_units
        def cost(units, year):
            return units / 1000.0 * price(m['price'], year)
        print(f"  {m['name']:<9} {charged:11.1f} {m['unit']}/km  "
              f"traction {traction_units:10.1f} + aux {aux_units:7.1f}")
        print(f"           2025: {cost(charged,2025):7.2f} p/km (traction {cost(traction_units,2025):7.2f} + "
              f"aux {cost(aux_units,2025):6.2f})")
        print(f"           2026: {cost(charged,2026):7.2f} p/km (traction {cost(traction_units,2026):7.2f} + "
              f"aux {cost(aux_units,2026):6.2f})")
    print()
