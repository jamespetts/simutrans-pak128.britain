# -*- coding: utf-8 -*-
"""Rail fuel audit: fleet parameter check and journey harness.

Two jobs, both for the non-steam rail fleet.

1. Fleet check. For every fuelled rail object, compute the specific-energy ratio

       R = fuel_per_km * calibration_speed / (power * 1000)

   and solve it for the derivation parameter with the applied duty fixed:

       electric:  eta  = duty / R          (duty 0.60, trams 1.00)
       diesel:    BSFC = R * 835 / duty     (duty 0.85)

   A value outside the documented set ({0.76, 0.78, 0.80, 0.85, 0.88} for eta,
   {195, 200, 205, 210, 215, 228, 230, 235} g/kWh for BSFC) means that `power`
   and `fuel_per_km` were derived from different ratings. Writes
   rail-class-audit.csv beside this script.

2. Journey harness. Builds a consist and a service pattern, integrates the
   traction work F_rail * v over one station-to-station cycle, and compares it
   with what vehicle_t::calc_fuel_consumption charges on the same speed profile.

   Physics (the engine's own model, so the comparison isolates the fuel formula):
       F_traction = min(tractive_effort, P_rail / v)
       F_resist   = g * fr * m + cf * v^2
       fr = mean rolling_resistance / 10000, cf = leading air_resistance / 100

   Engine charge (simutrans-extended vehicle/vehicle.cc, calc_fuel_consumption):
       at full power (accelerating or at the physical limit): base * cal / v per km
       otherwise (cruise, braking):                 base * cal / vmax_phys per km

Run:
    py -3 New/ai/fuel/rail_audit.py
    py -3 New/ai/fuel/rail_audit.py --cases
"""
from __future__ import annotations

import csv
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]  # New/
sys.path.insert(0, str(NEW / 'ai' / 'cost-balancing'))
from dat_pass import DatFile, KEY_RE  # noqa: E402

G = 9.81
RAIL_WAYTYPES = {'track', 'tram_track', 'narrowgauge_track', 'maglev_track'}
ETA_SET = (0.76, 0.78, 0.80, 0.85, 0.88)
BSFC_SET = (195, 200, 205, 210, 215, 228, 230, 235)


# --------------------------------------------------------------------------
# Fleet extraction and parameter check
# --------------------------------------------------------------------------

def num(text: str) -> float | None:
    text = (text or '').strip()
    if not text:
        return None
    try:
        return float(text.replace(',', ''))
    except ValueError:
        return None


def section_fields(section) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in section.lines:
        m = KEY_RE.match(line)
        if m:
            out.setdefault(m.group('key').lower(), m.group('value').strip())
    return out


def fleet() -> list[dict]:
    rows = []
    for path in sorted(NEW.rglob('*.dat')):
        if 'ai' in path.parts:
            continue
        dat = DatFile.read(path)
        for section in dat.sections:
            if section.obj.strip().lower() != 'vehicle':
                continue
            f = section_fields(section)
            if f.get('waytype') not in RAIL_WAYTYPES:
                continue
            rows.append({
                'dat_file': path.relative_to(NEW).as_posix(),
                'name': section.name,
                'waytype': f.get('waytype', ''),
                'engine_type': f.get('engine_type', ''),
                'power': f.get('power', ''),
                'speed': f.get('speed', ''),
                'fuel_per_km': f.get('fuel_per_km', ''),
                'calibration_speed': f.get('calibration_speed', ''),
                'cut_off_speed': f.get('cut_off_speed', ''),
                'weight': f.get('weight', ''),
                'rolling_resistance': f.get('rolling_resistance', ''),
                'tractive_effort': f.get('tractive_effort', ''),
                'brake_force': f.get('brake_force', ''),
            })
    return rows


def audit(rows: list[dict]) -> list[dict]:
    out = []
    for r in rows:
        p, f = num(r['power']), num(r['fuel_per_km'])
        cal = num(r['calibration_speed']) or num(r['speed'])
        if not p or p <= 0 or not f or f <= 0 or not cal:
            continue
        R = f * cal / (p * 1000.0)
        eng = r['engine_type']
        if eng == 'electric':
            duty = 1.00 if r['waytype'] == 'tram_track' else 0.60
            param, kind = duty / R, 'eta'
            ok = any(abs(param - e) < 0.006 for e in ETA_SET)
        elif eng == 'diesel':
            duty = 0.85
            param, kind = R * 835.0 / duty, 'bsfc'
            ok = any(abs(param - b) < 1.5 for b in BSFC_SET)
        elif eng == 'hydrogene':
            duty = 0.60
            param, kind = duty / R, 'eta_x_fuel_cell'
            ok = True
        else:
            continue
        out.append({
            'dat_file': r['dat_file'],
            'name': r['name'],
            'waytype': r['waytype'],
            'engine': eng,
            'power_kw': r['power'],
            'speed_kmh': r['speed'],
            'mass_t': r['weight'],
            'fuel_per_km': r['fuel_per_km'],
            'calibration_speed': r['calibration_speed'],
            'specific_ratio_r': f'{R:.4f}',
            'applied_duty': duty,
            'implied_parameter': f'{param:.3f}',
            'parameter_kind': kind,
            'in_documented_set': 'yes' if ok else 'NO',
        })
    return out


# --------------------------------------------------------------------------
# Journey harness
# --------------------------------------------------------------------------

@dataclass
class Vehicle:
    name: str
    power_kw: float = 0.0
    weight_t: float = 0.0
    speed: float = 0.0
    rolling: float = 13.0
    air: float = 160.0
    tractive_effort_kn: float = 0.0
    fuel_per_km: float = 0.0
    calibration_speed: float = 0.0
    cut_off_speed: float = 0.0
    engine: str = 'electric'


@dataclass
class Duty:
    line_speed: float
    station_spacing_km: float


@dataclass
class Result:
    distance_km: float = 0.0
    time_s: float = 0.0
    accel_s: float = 0.0
    e_rail_kwh: float = 0.0
    engine_charge: float = 0.0
    vmax_phys: float = 0.0
    v_peak: float = 0.0


def vmax_physical(vehicles: list[Vehicle]) -> float:
    m = sum(v.weight_t for v in vehicles) * 1000.0
    fr = sum(v.rolling for v in vehicles) / len(vehicles) / 10000.0
    cf = vehicles[0].air / 100.0
    p = sum(v.power_kw for v in vehicles) * 1000.0
    fs = sum(v.tractive_effort_kn for v in vehicles) * 1000.0
    cap = min(v.speed for v in vehicles)
    if p <= 0 or cap <= 0:
        return 0.0
    frs = G * fr * m
    if frs > fs > 0:
        return 0.0
    lo, hi = 0.05, 250.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if cf * mid ** 3 + frs * mid - p > 0:
            hi = mid
        else:
            lo = mid
    return min(hi * 3.6, cap)


def simulate(vehicles: list[Vehicle], duty: Duty, dt: float = 0.25) -> Result:
    m = sum(v.weight_t for v in vehicles) * 1000.0
    fr = sum(v.rolling for v in vehicles) / len(vehicles) / 10000.0
    cf = vehicles[0].air / 100.0
    p_rail = sum(v.power_kw for v in vehicles) * 1000.0
    f_start = sum(v.tractive_effort_kn for v in vehicles) * 1000.0
    vmax = vmax_physical(vehicles)
    v_target = min(duty.line_speed, vmax) / 3.6
    L = duty.station_spacing_km * 1000.0
    decel = 0.55  # service braking rate, m/s2

    res = Result(vmax_phys=vmax)
    v, s, peak = 0.0, 0.0, 0.0
    while s < L - 1e-6:
        if v > 0 and s + v * v / (2 * decel) >= L - 1e-6:
            v_new = max(0.0, v - decel * dt)
            ds = (v + v_new) / 2 * dt
            s += min(ds, L - s)
            res.time_s += dt
            v = v_new
            continue
        f_r = G * fr * m + cf * v * v
        if v < v_target - 1e-6:
            f_t = min(f_start, p_rail / max(v, 0.5))
            a = (f_t - f_r) / m
            if a <= 1e-4:
                v = v_target
                continue
            v_new = min(v_target, v + a * dt)
            ds = (v + v_new) / 2 * dt
            f_mid = min(f_start, p_rail / max((v + v_new) / 2, 0.5))
            res.e_rail_kwh += f_mid * ds / 3.6e6
            res.accel_s += dt
            res.time_s += dt
            s += ds
            v = v_new
            peak = max(peak, v)
        else:
            ds = min(v * dt, L - s)
            res.e_rail_kwh += f_r * ds / 3.6e6
            res.time_s += ds / v
            s += ds
    res.distance_km = s / 1000.0
    res.v_peak = peak * 3.6

    charge = 0.0
    for veh in vehicles:
        if veh.fuel_per_km <= 0 or veh.power_kw <= 0:
            continue
        cal = veh.calibration_speed or veh.speed
        if vmax > 0:
            charge += veh.fuel_per_km * cal / vmax * res.distance_km
        charge += veh.fuel_per_km * cal * res.accel_s / 3600.0
    res.engine_charge = charge
    return res


def report(case: str, vehicles: list[Vehicle], duty: Duty, eta: float | None = None,
           bsfc: float | None = None, measured: float | None = None,
           measured_label: str = 'measured') -> None:
    r = simulate(vehicles, duty)
    mass = sum(v.weight_t for v in vehicles)
    p_kw = sum(v.power_kw for v in vehicles)
    print(f'\n=== {case}')
    print(f'  {len(vehicles)} vehicles, {mass:.0f} t, {p_kw:.0f} kW, vmax_phys '
          f'{r.vmax_phys:.0f} km/h, peak {r.v_peak:.0f} km/h, accel {r.accel_s:.0f} s, '
          f'{r.distance_km:.2f} km, {r.time_s / 60:.1f} min')
    if eta is not None:
        e_line = r.e_rail_kwh / eta
        phys = e_line * 1000 / r.distance_km
        eng = r.engine_charge / r.distance_km
        print(f'  physical line energy {phys:.0f} Wh/km')
        print(f'  engine charge      {eng:.0f} Wh/km; engine/physical {eng / phys:.2f}')
        if measured:
            print(f'  {measured_label} {measured:.0f} Wh/km: engine/{measured_label} '
                  f'{eng / measured:.2f}, physical/{measured_label} {phys / measured:.2f}')
    else:
        shaft = r.e_rail_kwh / 0.85
        litres = shaft * bsfc / 835.0
        phys = litres * 1000 / r.distance_km
        eng = r.engine_charge / r.distance_km
        print(f'  physical {phys:.0f} mL/km (shaft {shaft:.1f} kWh)')
        print(f'  engine charge {eng:.0f} mL/km; engine/physical {eng / phys:.2f}')
        if measured:
            print(f'  {measured_label} {measured:.0f} mL/km: engine/{measured_label} '
                  f'{eng / measured:.2f}, physical/{measured_label} {phys / measured:.2f}')


def wagon(mass_t: float, speed: float) -> Vehicle:
    return Vehicle(name='wagon', weight_t=mass_t, speed=speed, rolling=13, air=0)


def sweep(label: str, vehicles: list[Vehicle], measured: float, eta: float | None = None,
          bsfc: float | None = None, spacings=(0.4, 0.5, 1.0, 1.5, 3.0, 10.0, 20.0, 80.0)) -> None:
    """Charge against a measured anchor at several stop spacings."""
    unit = 'Wh/km' if eta is not None else 'mL/km'
    print(f'\n=== {label}: measured anchor {measured:.0f} {unit}')
    for spacing in spacings:
        r = simulate(vehicles, Duty(min(v.speed for v in vehicles), spacing))
        eng = r.engine_charge / r.distance_km
        print(f'  {spacing:6.1f} km  peak {r.v_peak:5.0f} km/h  accel {r.accel_s:4.0f} s  '
              f'engine {eng:7.0f} {unit}  engine/measured {eng / measured:5.2f}')


def cases() -> None:
    # Network Rail CP6 modelled rates: 52.848 kWh per 1,000 gross tonne-miles for a
    # Class 90/0, 40.523 for a Class 92/0. One kWh/1,000 gt-mile at 1,130 t is
    # 1.13 kWh/mile = 0.702 kWh/km.
    cp6_90 = 52.848 * 1.130 / 1.609 * 1000
    cp6_92 = 40.523 * 1.130 / 1.609 * 1000

    loco66 = Vehicle('BR-Class66', 2385, 126, 120, tractive_effort_kn=409,
                     fuel_per_km=4147, calibration_speed=120, cut_off_speed=64, engine='diesel')
    report('Class 66 + 1,000 t, 120 km/h, 80 km spacing', [loco66, wagon(1000, 120)],
           Duty(120, 80), bsfc=205, measured=4722, measured_label='measured (Rail Partners/Steer)')

    loco90 = Vehicle('BR-Class90', 3730, 85, 177, tractive_effort_kn=258,
                     fuel_per_km=16210, calibration_speed=177, cut_off_speed=94)
    report('Class 90 + 1,045 t (1,130 t gross), 120 km/h wagons, 80 km spacing',
           [loco90, wagon(1045, 120)], Duty(160, 80), eta=0.78, measured=cp6_90,
           measured_label='CP6 modelled')

    loco92 = Vehicle('BR-Class92', 5040, 126, 140, tractive_effort_kn=360,
                     fuel_per_km=28421, calibration_speed=140, cut_off_speed=74)
    report('Class 92 + 1,004 t (1,130 t gross), 120 km/h wagons, 80 km spacing',
           [loco92, wagon(1004, 120)], Duty(160, 80), eta=0.76, measured=cp6_92,
           measured_label='CP6 modelled')

    c170 = [Vehicle('BR-170Front', 315, 46, 160, fuel_per_km=401, calibration_speed=160,
                    cut_off_speed=85, tractive_effort_kn=55),
            Vehicle('BR-170Middle', 315, 42, 160, fuel_per_km=401, calibration_speed=160,
                    cut_off_speed=85, tractive_effort_kn=55),
            Vehicle('BR-170Rear', 315, 45, 160, fuel_per_km=401, calibration_speed=160,
                    cut_off_speed=85, tractive_effort_kn=55)]
    sweep('Class 170 3-car', c170, 1362, bsfc=200)

    tram = Vehicle('Blackpool-Centenary', 85, 17.5, 70, rolling=60, tractive_effort_kn=40,
                   fuel_per_km=1429, calibration_speed=70, cut_off_speed=37)
    sweep('Blackpool Centenary tram', [tram], 1500, eta=0.85,
          spacings=(0.4, 0.5, 1.0, 1.5, 3.0, 10.0, 20.0, 80.0))

    c390 = []
    for name, w, p in [('FrontCab', 54, 855), ('FrontCoach', 53, 855),
                       ('FrontPantograph', 51, 0), ('Coach', 43, 0),
                       ('PoweredCoach', 53, 855), ('PoweredCoachFirst', 53, 855),
                       ('RearPantograph', 43, 0), ('RearCoach', 53, 855), ('RearCab', 53, 855)]:
        c390.append(Vehicle(name, p, w, 225, fuel_per_km=3000 if p else 0,
                            calibration_speed=225 if p else 0,
                            cut_off_speed=119 if p else 0, tractive_effort_kn=34 if p else 0))
    sweep('Class 390 9-car', c390, 16650, eta=0.76)

    c350 = [Vehicle('BR-350-2(front)', 750, 45, 160, fuel_per_km=3701, calibration_speed=160,
                    cut_off_speed=85, tractive_effort_kn=100),
            Vehicle('centre1', 0, 40, 160),
            Vehicle('centre2', 0, 40, 160),
            Vehicle('BR-350-2(rear)', 750, 45, 160, fuel_per_km=3701, calibration_speed=160,
                    cut_off_speed=85, tractive_effort_kn=100)]
    report('Class 350/2 4-car, 160 km/h, 1.5 km stops', c350, Duty(160, 1.5), eta=0.76)
    report('Class 350/2 4-car, 160 km/h, 80 km spacing', c350, Duty(160, 80), eta=0.76)


def main() -> int:
    rows = audit(fleet())
    print(f'{len(rows)} fuelled non-steam rail objects')
    counts: dict[tuple, int] = {}
    for r in rows:
        key = (r['engine'], r['applied_duty'])
        counts[key] = counts.get(key, 0) + 1
    for key in sorted(counts, key=lambda k: (k[0], k[1])):
        print(f'  {key[0]:10s} duty {key[1]:.2f}: {counts[key]:4d}')
    bad = [r for r in rows if r['in_documented_set'] != 'yes']
    print(f'  outside the documented parameter set: {len(bad)}')
    for r in bad:
        print(f'    {r["name"]:34s} implied {r["parameter_kind"]} {r["implied_parameter"]} '
              f'power {r["power_kw"]} fuel {r["fuel_per_km"]} ({r["dat_file"]})')
    out = Path(__file__).with_name('rail-class-audit.csv')
    with out.open('w', encoding='utf-8', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f'wrote {out}')
    if '--cases' in sys.argv:
        cases()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
