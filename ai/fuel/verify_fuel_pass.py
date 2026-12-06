# -*- coding: utf-8 -*-
"""Verify the applied fuel recalibration against the pass gates.

Run:
    py -3 New/ai/fuel/verify_fuel_pass.py
Returns 0 when every mechanical gate passes.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]
KEY = re.compile(r'^\s*([A-Za-z0-9_]+)\s*=\s*(.*?)\s*(?:#.*)?$')
OBJ = re.compile(r'^\s*obj\s*=\s*(\w+)', re.I)
SEP = re.compile(r'^\s*-{3,}\s*$')

LAND = {'track', 'tram_track', 'narrowgauge_track', 'road', 'maglev_track'}
WATER_AIR = {'water', 'air'}
FAIL = []


def sections(path):
    cur, seen = None, False
    for line in path.read_text(encoding='utf-8', errors='surrogateescape').splitlines():
        m = OBJ.match(line)
        if SEP.match(line) or (m and seen):
            if cur is not None:
                yield cur
            cur, seen = None, False
            if SEP.match(line):
                continue
        if m and not seen:
            cur, seen = {}, True
        if cur is not None:
            km = KEY.match(line)
            if km and km.group(1).lower() not in cur:
                cur[km.group(1).lower()] = km.group(2).strip()
    if cur is not None:
        yield cur


def vals(text):
    return [p.strip() for p in (text or '').split(',') if p.strip()]


def num(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return 0.0


def main():
    counts = Counter()
    for path in sorted(NEW.rglob('*.dat')):
        if '\\ai\\' in str(path):
            continue
        rel = path.relative_to(NEW).as_posix()
        for sec in sections(path):
            if (sec.get('obj') or '').lower() != 'vehicle':
                continue
            wt = (sec.get('waytype') or '').lower()
            ets = vals(sec.get('engine_type', '').lower())
            powers = vals(sec.get('power'))
            fkwh = vals(sec.get('fuel_per_kwh'))
            fkm = vals(sec.get('fuel_per_km'))
            cal = vals(sec.get('calibration_speed'))
            cut = vals(sec.get('cut_off_speed'))
            if not ets:
                continue
            name = sec.get('name', '')
            for i, et in enumerate(ets):
                p = num(powers[i] if i < len(powers) else (powers[0] if powers else 0))
                k = num(fkwh[i] if i < len(fkwh) else (fkwh[0] if fkwh else 0))
                m = num(fkm[i] if i < len(fkm) else (fkm[0] if fkm else 0))
                if wt in LAND:
                    counts['land_modes'] += 1
                    if p > 0 and k <= 0 and et not in ('bio', 'sail', 'human'):
                        FAIL.append(f'{rel}: {name} mode {i} ({et}) is powered with no fuel_per_kwh')
                    if m != 0:
                        FAIL.append(f'{rel}: {name} mode {i} retains fuel_per_km={m:g}')
                    c = num(cal[i] if i < len(cal) else (cal[0] if cal else 0))
                    u = num(cut[i] if i < len(cut) else (cut[0] if cut else 0))
                    if c != 0 or u != 0:
                        FAIL.append(f'{rel}: {name} mode {i} retains calibration/cut-off')
                    if wt == 'maglev_track' and et != 'electric':
                        FAIL.append(f'{rel}: {name} maglev is {et}, not electric')
                    if et == 'hydrogene':
                        FAIL.append(f'{rel}: {name} still uses hydrogene')
                elif wt in WATER_AIR and et in ('steam', 'diesel', 'petrol', 'turbine',
                                                'battery'):
                    if p > 0:
                        counts['water_air_modes'] += 1
                        if k > 0:
                            FAIL.append(f'{rel}: {name} water/air mode {i} retains fuel_per_kwh={k:g}; the measured fuel_per_km is the one form')
                        if m <= 0:
                            FAIL.append(f'{rel}: {name} water/air mode {i} has no fuel_per_km')
                        if num(sec.get('fuel_ref_weight', 0)) <= 0:
                            FAIL.append(f'{rel}: {name} has no fuel_ref_weight')
    print(f'land modes={counts["land_modes"]} water/air fuelled modes={counts["water_air_modes"]}')
    print(f'failures={len(FAIL)}')
    for line in FAIL[:40]:
        print('  ' + line)
    return 0 if not FAIL else 1


if __name__ == '__main__':
    raise SystemExit(main())
