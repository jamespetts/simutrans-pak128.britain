# -*- coding: utf-8 -*-
"""Refit `fuel_per_km` to the engine's charge law.

For a class with service consumption `M` per kilometre over a service with stop spacing
`d`, the engine's total charge is

    base x distance x (1 + calibration_speed x t_accel / (3600 x d))

so the value that reproduces `M` is

    base = M / (1 + calibration_speed x t_accel / (3600 x d))

`t_accel` is measured on the engine's own physics by the harness in rail_audit.py.
See New/ai/fuel/calibration-spec.md.

Where a class has a measured service anchor, M is that anchor divided by the number of
motor cars in the unit. Otherwise M is the class's current `fuel_per_km`, which is the
service average the derivation intended.

Rail mode:
    py -3 New/ai/fuel/refit.py rail

Writes:
    New/ai/fuel/rail-refit.csv          the class table
    New/ai/cost-balancing/rail-fuel-targets.csv   one row per object, target-row schema
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]  # New/
sys.path.insert(0, str(NEW / 'ai' / 'cost-balancing'))
sys.path.insert(0, str(NEW / 'ai' / 'fuel'))
from dat_pass import DatFile  # noqa: E402
from rail_audit import Duty, Vehicle, simulate  # noqa: E402

RAIL_WAYTYPES = {'track', 'tram_track', 'narrowgauge_track', 'maglev_track'}

# Measured service anchors, per unit, with the number of motor cars that carry the charge.
# Sources: New/ai/fuel/rail.md and rail-derivation.md section 1.7.
ANCHORS: dict[str, dict] = {
    'BR-170Front': {'m_unit': 1362, 'cars': 3, 'grade': 'MEASURED', 'confidence': 'medium',
                    'source': 'RSSB T618, 0.454 L a vehicle-km, x3 cars',
                    'years': '2007-2019'},
    'BR-Class43': {'m_unit': 4210, 'cars': 2, 'grade': 'MEASURED', 'confidence': 'medium',
                   'source': 'RSSB T618, 0.89 L/100 seat-km x 473 seats, 2+8 formation',
                   'years': '1976-2019'},
    'BR-Class66': {'m_unit': 4722, 'cars': 1, 'grade': 'MEASURED', 'confidence': 'medium',
                   'source': 'Rail Partners/Steer 2025, 7.6 L a mile intermodal',
                   'years': '1998-2026'},
    'BR-Class90': {'m_unit': 37115, 'cars': 1, 'grade': 'MEASURED', 'confidence': 'low',
                   'source': 'Network Rail CP6 modelled rate, 52.848 kWh/1000 gross tonne-miles '
                             'at 1,130 t',
                   'years': '2019-2024'},
    'BR-Class91': {'m_unit': 16610, 'cars': 1, 'grade': 'MEASURED', 'confidence': 'medium',
                   'source': 'RSSB T618, Class 91 + Mk4, 11 x 1.51 kWh a vehicle-km',
                   'years': '1988-2019'},
    'BR-Class92': {'m_unit': 28459, 'cars': 1, 'grade': 'MEASURED', 'confidence': 'low',
                   'source': 'Network Rail CP6 modelled rate, 40.523 kWh/1000 gross tonne-miles '
                             'at 1,130 t',
                   'years': '1993-2026'},
    'BR-222Front': {'m_unit': 4684, 'cars': 6, 'grade': 'MEASURED', 'confidence': 'medium',
                    'source': 'RSSB T618, 0.98 L/100 seat-km x 478 seats, 9-car',
                    'years': '2003-2026'},
    'BR-390FrontCab': {'m_unit': 16650, 'cars': 6, 'grade': 'MEASURED', 'confidence': 'medium',
                       'source': 'RSSB T618, 1.85 kWh a vehicle-km in service, 9-car',
                       'years': '2003-2026'},
    'BR-373FrontCab': {'m_unit': 41250, 'cars': 2, 'grade': 'MEASURED', 'confidence': 'low',
                       'source': 'RSSB T618, 0.055 kWh a seat-km x 750 seats, 20-car',
                       'years': '1994-2026'},
    'Blackpool-Centenary': {'m_unit': 1500, 'cars': 1, 'grade': 'MEASURED',
                            'confidence': 'medium',
                            'source': 'UMIST measurements reproduced by Lesley, 1.5 kWh a km',
                            'years': '1985-2011'},
}


def num(text) -> float | None:
    text = (text or '').strip()
    if not text:
        return None
    try:
        return float(text.replace(',', ''))
    except ValueError:
        return None


def fields(section) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in section.lines:
        line = line.split('#', 1)[0]
        if '=' not in line:
            continue
        key, value = line.split('=', 1)
        key = key.strip().lower()
        if key:
            out.setdefault(key, value.strip())
    return out


def load_groups() -> dict[tuple[str, float], list[dict]]:
    groups: dict[tuple[str, float], list[dict]] = defaultdict(list)
    for path in sorted(NEW.rglob('*.dat')):
        if 'ai' in path.parts:
            continue
        dat = DatFile.read(path)
        for section in dat.sections:
            if section.obj.strip().lower() != 'vehicle':
                continue
            f = fields(section)
            wt = f.get('waytype', '')
            speed = num(f.get('speed'))
            if wt not in RAIL_WAYTYPES or speed is None:
                continue
            payload = sum(num(v) or 0.0 for k, v in f.items()
                          if k == 'payload' or k.startswith('payload['))
            groups[(path.relative_to(NEW).as_posix(), speed)].append({
                'name': section.name, 'engine': f.get('engine_type', ''),
                'waytype': wt,
                'power': num(f.get('power')) or 0.0,
                'mass': num(f.get('weight')) or 0.0,
                'rolling': num(f.get('rolling_resistance')) or 13.0,
                'te': num(f.get('tractive_effort')) or 0.0,
                'payload': payload,
                'fuel': num(f.get('fuel_per_km')) or 0.0,
            })
    return groups


def service_profiles() -> dict[str, dict]:
    """Class -> profile from the rail service table if it exists."""
    path = NEW / 'ai' / 'temp' / 'refit' / 'rail-service.csv'
    out: dict[str, dict] = {}
    if not path.exists():
        return out
    with path.open(encoding='utf-8-sig', newline='') as fh:
        for row in csv.DictReader(fh):
            out[row['class']] = row
    return out


def fallback_spacing(speed: float, waytype: str, path: str) -> tuple[str, float, float]:
    if waytype == 'tram_track':
        return 'tram', 0.5, 0.0
    if 'london-underground' in path:
        return 'metro', 1.0, 0.0
    if speed <= 100:
        return 'suburban', 3.0, 0.0
    if speed <= 140:
        return 'regional', 10.0, 0.0
    if speed <= 180:
        return 'intercity', 40.0, 0.0
    return 'high speed', 80.0, 0.0


def main() -> int:
    sectors = sys.argv[1:] or ['rail']
    if 'rail' not in sectors:
        print('only rail mode is implemented so far')
        return 2
    profiles = service_profiles()
    groups = load_groups()
    rows = []
    targets = []
    for (path, speed), members in sorted(groups.items()):
        powered = [m for m in members if m['power'] > 0 and m['fuel'] > 0]
        if not powered or any(m['engine'] == 'steam' for m in powered):
            continue
        name = powered[0]['name']
        is_unit = any(m['payload'] > 0 for m in members)
        prof = profiles.get(name)
        if prof:
            profile = prof['profile']
            spacing = float(prof['spacing_km'])
            load = float(prof['load_t'])
        else:
            profile, spacing, load = fallback_spacing(speed, powered[0]['waytype'], path)
            load = 0.0 if is_unit else (1000.0 if speed <= 140 else 400.0)
        vehicles = [Vehicle(m['name'], m['power'], m['mass'], speed, rolling=m['rolling'],
                            air=160.0,
                            tractive_effort_kn=m['te'] or m['power'] / 10.0,
                            fuel_per_km=m['fuel'], calibration_speed=speed) for m in members]
        if load:
            vehicles.append(Vehicle('load', 0.0, load, speed, rolling=13.0, air=0.0))
        r = simulate(vehicles, Duty(speed, spacing), dt=0.5)
        share = speed * r.accel_s / 3600.0 / spacing
        anchor = ANCHORS.get(name)
        if anchor:
            m_object = anchor['m_unit'] / anchor['cars']
            grade = anchor['grade']
            confidence = anchor['confidence']
            source = anchor['source']
            years = anchor['years']
            m_basis = f"measured unit anchor {anchor['m_unit']:g} / {anchor['cars']} motor cars"
        else:
            m_object = powered[0]['fuel']
            grade = 'DERIVED'
            confidence = 'low'
            source = 'New/ai/fuel/rail-derivation.md, parameter chain and fleet factor'
            years = ''
            m_basis = 'current figure, taken as the intended service average'
        new = m_object / (1.0 + share)
        rows.append({
            'dat_file': path, 'class': name, 'profile': profile,
            'power_kw': f'{sum(v.power_kw for v in vehicles):.0f}',
            'mass_t': f'{sum(v.weight_t for v in vehicles):.0f}',
            'line_speed_kmh': f'{speed:.0f}', 'load_t': f'{load:.0f}',
            'spacing_km': f'{spacing:g}', 't_accel_s': f'{r.accel_s:.0f}',
            'share': f'{share:.3f}', 'anchor_m_object': f'{m_object:.0f}',
            'anchor_basis': m_basis, 'current': f'{powered[0]["fuel"]:.0f}',
            'new': f'{new:.0f}', 'ratio': f'{new / powered[0]["fuel"]:.2f}',
            'grade': grade, 'confidence': confidence, 'source': source, 'years': years,
            'objects': len(powered),
        })
        for m in powered:
            targets.append({
                'dat_file': path, 'base_name': m['name'], 'obj': 'vehicle',
                'field': 'fuel_per_km', 'value': f'{new:.0f}',
                'grade': grade, 'basis':
                    f"Engine total charge = base x distance x (1 + cal x t_accel / (3600 d)). "
                    f"Base = M / (1 + share) = {m_object:.0f} / (1 + {share:.3f}) = {new:.0f}. "
                    f"M = {m_basis}; spacing d = {spacing:g} km ({profile} profile); "
                    f"t_accel = {r.accel_s:.0f} s at {speed:.0f} km/h on the engine's physics.",
                'source': source, 'conversion': 'formula above; same unit as the field',
                'method': 'derived', 'confidence': confidence,
                'anchor': 'fleet-average' if years else 'new',
                'anchor_years': years, 'class': profile,
                'class_scope': f'{profile} service, {spacing:g} km stops',
                'class_share': '', 'status': 'proposed', 'value_low': '',
                'value_high': '',
                'comment': f'fuel refit 2026-12-03: {new:.0f} from {m["fuel"]:.0f} '
                           f'(share {share:.3f})',
            })

    out = NEW / 'ai' / 'fuel' / 'rail-refit.csv'
    with out.open('w', encoding='utf-8', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f'{len(rows)} class groups -> {out}')

    tgt = NEW / 'ai' / 'cost-balancing' / 'rail-fuel-targets.csv'
    with tgt.open('w', encoding='utf-8', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=list(targets[0]))
        writer.writeheader()
        writer.writerows(targets)
    print(f'{len(targets)} target rows -> {tgt}')

    ratios = sorted(float(r['ratio']) for r in rows)
    shares = sorted(float(r['share']) for r in rows)
    print(f'ratio  min {ratios[0]:.2f} median {ratios[len(ratios) // 2]:.2f} '
          f'max {ratios[-1]:.2f}')
    print(f'share  min {shares[0]:.2f} median {shares[len(shares) // 2]:.2f} '
          f'max {shares[-1]:.2f}')
    by_profile: dict[str, list[float]] = defaultdict(list)
    for r in rows:
        by_profile[r['profile']].append(float(r['ratio']))
    for p in sorted(by_profile):
        v = sorted(by_profile[p])
        print(f'  {p:12s} n={len(v):3d} median ratio {v[len(v) // 2]:.2f}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
