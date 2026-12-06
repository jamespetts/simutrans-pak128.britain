# -*- coding: utf-8 -*-
"""Scope which rail classes the fuel calibration error actually affects.

The error is that the applied `fuel_per_km` was fitted to a measured service average,
while the engine charges it as a per-kilometre rate and adds its full-power branch
while the convoy accelerates. For a class whose service has stop spacing d, the
overcharge fraction is

    share = calibration_speed x t_accel / (3600 x d)

where `t_accel` is the time the class spends accelerating in one stop-start cycle at
that spacing. Write

    A = calibration_speed x t_accel / 3600        (km)

for the distance the class covers at line speed while it accelerates; then
`share = A / d` and the spacing at which the overcharge falls to 10 per cent is
`d10 = 10 x A`.

The harness computes `t_accel` for each class at each spacing, so the share is exact,
including the spacings where the class cannot reach its line speed.

Consist rule:
  - a group is the objects in one `.dat` file that share one `speed` value;
  - a group whose members carry payload is a multiple unit or railcar and is used as
    it stands;
  - a group with no payload is a locomotive or power car, so a trailing load is added.
    The reported case is 1,000 t, the freight duty the CP6 and Rail Partners evidence
    covers; a `share_400t` column gives the 400 t passenger case.

Run:
    py -3 New/ai/fuel/rail_scope.py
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
SPACINGS = (0.5, 1.0, 3.0, 10.0, 40.0, 80.0, 100.0)
TYPICAL_SPACING = {'tram': 0.5, 'underground': 1.0, 'electric multiple unit': 3.0,
                   'diesel multiple unit': 10.0, 'electric locomotive': 100.0,
                   'diesel locomotive': 100.0, 'maglev': 80.0}
LOAD_T = 1000.0
LOAD_LIGHT_T = 400.0


def num(text: str) -> float | None:
    text = (text or '').strip()
    if not text:
        return None
    try:
        return float(text.replace(',', ''))
    except ValueError:
        return None


def fields(section) -> dict[str, str]:
    """Parse `key=value` lines, including indexed keys such as `payload[3]`."""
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


def payload_total(f: dict[str, str]) -> float:
    total = 0.0
    for key, value in f.items():
        if key == 'payload' or key.startswith('payload['):
            total += num(value) or 0.0
    return total


def type_of(waytype: str, path: str, engine: str, is_unit: bool) -> str:
    if waytype == 'tram_track':
        return 'tram'
    if 'london-underground' in path:
        return 'underground'
    if engine == 'hydrogene':
        return 'maglev'
    if is_unit:
        return 'electric multiple unit' if engine == 'electric' else 'diesel multiple unit'
    return 'electric locomotive' if engine == 'electric' else 'diesel locomotive'


def share_at(vehicles: list[Vehicle], speed: float, spacing: float) -> tuple[float, float]:
    r = simulate(vehicles, Duty(speed, spacing), dt=0.5)
    return speed * r.accel_s / 3600.0 / spacing, r.accel_s


def main() -> int:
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
            groups[(path.relative_to(NEW).as_posix(), speed)].append({
                'name': section.name,
                'waytype': wt,
                'engine': f.get('engine_type', ''),
                'power': num(f.get('power')) or 0.0,
                'mass': num(f.get('weight')) or 0.0,
                'rolling': num(f.get('rolling_resistance')) or 13.0,
                'te': num(f.get('tractive_effort')) or 0.0,
                'payload': payload_total(f),
                'fuel': num(f.get('fuel_per_km')) or 0.0,
            })

    rows = []
    for (path, speed), members in sorted(groups.items()):
        powered = [m for m in members if m['power'] > 0 and m['fuel'] > 0]
        if not powered or any(m['engine'] == 'steam' for m in powered):
            continue
        is_unit = any(m['payload'] > 0 for m in members)
        load = 0.0 if is_unit else LOAD_T
        vehicles = [Vehicle(m['name'], m['power'], m['mass'], speed, rolling=m['rolling'],
                            air=160.0,
                            # the engine derives starting force from power/10 when
                            # `tractive_effort` is absent (get_power_force_ratio, track)
                            tractive_effort_kn=m['te'] or m['power'] / 10.0,
                            fuel_per_km=m['fuel'], calibration_speed=speed) for m in members]
        if load:
            vehicles.append(Vehicle('load', 0.0, load, speed, rolling=13.0, air=0.0))
        light = None
        if load:
            light_vehicles = [v for v in vehicles if v.name != 'load']
            light_vehicles.append(Vehicle('load', 0.0, LOAD_LIGHT_T, speed,
                                          rolling=13.0, air=0.0))
            light = light_vehicles

        a_km, _ = share_at(vehicles, speed, max(200.0, speed * 3))
        a_km *= max(200.0, speed * 3)   # share x spacing = A in km
        row = {
            'dat_file': path,
            'class': powered[0]['name'],
            'type': type_of(powered[0]['waytype'], path, powered[0]['engine'], is_unit),
            'engine': powered[0]['engine'],
            'power_kw': f'{sum(v.power_kw for v in vehicles):.0f}',
            'mass_t': f'{sum(v.weight_t for v in vehicles):.0f}',
            'line_speed_kmh': f'{speed:.0f}',
            'trailing_load_t': f'{load:.0f}',
            'd10_km': f'{10 * a_km:.1f}',
        }
        for d in SPACINGS:
            s, _ = share_at(vehicles, speed, d)
            row[f'share_{d:g}km'] = f'{s:.3f}'
        if light is not None:
            s, _ = share_at(light, speed, 100.0)
            row['share_400t_100km'] = f'{s:.3f}'
        else:
            row['share_400t_100km'] = ''
        rows.append(row)

    out = Path(__file__).with_name('rail-scope.csv')
    with out.open('w', encoding='utf-8', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f'{len(rows)} class groups -> {out}')

    by_type: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_type[r['type']].append(r)

    keys = [f'share_{d:g}km' for d in SPACINGS]
    print(f'\n{"type":26s} {"n":>3s} {"d10 med":>8s} ' + ' '.join(f'{d:>7g}' for d in SPACINGS))
    for t in ('tram', 'underground', 'electric multiple unit', 'diesel multiple unit',
              'electric locomotive', 'diesel locomotive', 'maglev'):
        items = by_type.get(t, [])
        if not items:
            continue
        def med(key):
            vals = sorted(float(i[key]) for i in items)
            return vals[len(vals) // 2]
        print(f'{t:26s} {len(items):3d} {med("d10_km"):8.1f} ' +
              ' '.join(f'{med(k):7.2f}' for k in keys))

    print('\nat the type\'s typical spacing:')
    for t, d in TYPICAL_SPACING.items():
        items = by_type.get(t, [])
        if not items:
            continue
        key = f'share_{d:g}km'
        vals = sorted(float(i[key]) for i in items)
        over25 = sum(1 for v in vals if v > 0.25)
        over50 = sum(1 for v in vals if v > 0.50)
        print(f'  {t:26s} {d:5g} km  median {vals[len(vals) // 2]:5.2f}  '
              f'>25%: {over25:2d}/{len(vals):2d}  >50%: {over50:2d}/{len(vals):2d}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
