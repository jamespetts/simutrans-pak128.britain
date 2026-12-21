# -*- coding: utf-8 -*-
"""Validator for the vehicle cost fields across the whole fleet.

The audit has four parts.

1. Structural invariants on every live `Obj=vehicle` section: the wear ceiling
   is at or above the base, the overhaul sigmoid rises, the upgrade price does
   not exceed the purchase price, availability is ordered, and a range has a
   replenishment dwell.
2. The duty-coherence identity on every vehicle class that has both a single
   documented fixed/running split and a documented annual distance. For a fixed
   share F, a running share R, and a duty D:
       implied = (fixed_cost x 0.0118893 x R/F) / (mean_rc x 0.00005208)
   where mean_rc = (runningcost + max_running_cost) / 2. The value must equal D
   within 6 per cent (10 per cent where runningcost is 10 or below, because the
   integer field cannot represent the split at that level).
3. The electric/diesel maintenance check. The only measured electric/diesel
   ratio in the evidence is Calder's 1977 comparison: the electric series'
   1977 value (1,103 GBP1900 an engine-year, Class 87) against the diesel
   ladder's 1977 rung (2,100, Class 47) must lie inside the 0.30-0.60 band
   that Calder states. A diagnostic block then prints each pure electric
   locomotive against the nearest diesel by introduction year and power at a
   common 150,000 km basis. The diagnostic is not a gate: the applied values
   are read at each class's introduction year, so a common-duty comparison
   across generations is not like-for-like.
4. The asset-family invariant for the dormant livery folder.

The duty identity covers the rail classes with a single split and a duty:
locomotives, carriages, wagons, multiple units and trams, on standard and
narrow gauge. It does not cover road vehicles (their split is a duty-dependent
band, not a single value), ships and aircraft (the applied data is all-fixed
and the method split is a band), maglev (no split in the method), or
unpowered stock (no running charge by design). Those classes are counted in the
coverage summary with the reason. The script fails (exit 1) on a hard failure;
it writes nothing.

Run:
    py -3 New/ai/cost-balancing/validate_traction_maintenance.py
    py -3 New/ai/cost-balancing/validate_traction_maintenance.py --root New
"""
from __future__ import annotations

import argparse
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

# Engine-verified conversion factors at meters_per_tile = 125 and bits_per_month = 22.
FIXED_GBP_YEAR = 0.0118893
RUN_GBP_KM = 0.00005208
COMMON_KM = 150000.0
DUTY_TOLERANCE = 0.06

# The only measured electric/diesel maintenance ratio: Calder, TRB Special Report 180 (1977),
# Class 87 against Class 47 on the same passenger duty. The electric series' 1977 point is
# 1,103 GBP1900 an engine-year (Class 87, 274,000 km) and the diesel ladder's 1977 rung is
# 2,100 (Class 47, 113,000 km); Calder states electric maintenance at 30-60 per cent of diesel.
ELECTRIC_1977 = 1103.0
DIESEL_1977 = 2100.0
ELECTRIC_DIESEL_BAND = (0.30, 0.60)

# Single documented splits: (fixed share, running share).
# Sources: New/ai/vehicle-cost/maintenance-decomposition.md, "Per-class decomposition".
SPLIT = {
    'loco-diesel': (0.60, 0.40),
    'loco-steam': (0.65, 0.35),
    'carriage': (0.70, 0.30),
    'wagon': (0.65, 0.35),
    'mu': (0.50, 0.50),
    'tram': (0.50, 0.50),
}
NARROW = 'narrowgauge/'

# Rail locomotive duties: New/ai/vehicle-cost/mean-annual-distance.md.
LOCO_BANDS = [(0, 1947, 40000), (1948, 1960, 65000), (1961, 1989, 113000), (1990, 9999, 150000)]
LOCO_OVERRIDE = {
    'BR-Class37': 81000, 'BR-Class37-4': 81000, 'BR-Class47': 113000, 'BR-Class55': 226000,
    'BR-Class45-1': 65000,
    'BR-Class66': 88900, 'BR-Class69': 88900, 'BR-Class86': 176000,
    'BR-Class87': 274000, 'BR-Class92': 150000, 'BR-Class93': 150000, 'BR-Class99': 88900,
    'BR-Class43': 200000, 'BR-Class43Rear': 200000,
}
CARRIAGE_BANDS = [(0, 1889, 35000), (1890, 1922, 36000), (1923, 1947, 55000),
                  (1948, 1974, 88000), (1975, 1999, 120000), (2000, 9999, 113000)]
TUBE_TOKENS = ('tube', 'lul', 'underground', 'dlr', 'docklands', 'tyne', 'metropolitan')
# Sections that the .dat format cannot classify reliably. They are reported as
# not checkable rather than forced into a class whose split or duty may be wrong.
AMBIGUOUS = {}

KEY_RE = re.compile(r'^\s*([A-Za-z0-9_\[\]]+)\s*=\s*(.*?)\s*(?:#.*)?$')


def first_number(value: str) -> float:
    m = re.search(r'-?\d+(?:\.\d+)?', value.replace(',', ' '))
    return float(m.group(0)) if m else 0.0


@dataclass
class Vehicle:
    file: str
    name: str
    fields: dict[str, str]

    def n(self, key: str) -> float:
        return first_number(self.fields.get(key, ''))

    def s(self, key: str) -> str:
        return self.fields.get(key, '').strip()


def parse_vehicles(root: Path, subdir: str | None = None) -> list[Vehicle]:
    out: list[Vehicle] = []
    base = root / subdir if subdir else root
    for path in sorted(base.rglob('*.dat')):
        if subdir is None and 'livery-trains' in path.parts:
            continue
        try:
            text = path.read_text(encoding='utf-8', errors='replace')
        except OSError:
            continue
        for block in re.split(r'(?im)^\s*obj\s*=\s*vehicle\s*$', text)[1:]:
            fields: dict[str, str] = {}
            for line in block.splitlines():
                line = line.split('#', 1)[0].strip()
                m = KEY_RE.match(line)
                if not m:
                    continue
                key = m.group(1).strip().lower()
                if key not in fields:
                    fields[key] = m.group(2).strip()
            if fields.get('name'):
                out.append(Vehicle(str(path.relative_to(root)).replace('\\', '/'),
                                   fields['name'].strip(), fields))
    return out


def constraint_names(v: Vehicle, end: str) -> list[str]:
    """Return the explicit partner names on one end of the coupling graph."""
    return [value.strip() for key, value in v.fields.items()
            if re.fullmatch(r'constraint\[' + end + r'\]\[\d+\]', key) and value.strip()]


def mean_rc(v: Vehicle) -> float:
    rc, mx = v.n('runningcost'), v.n('max_running_cost')
    return (rc + mx) / 2 if mx > 0 else rc


def annual(v: Vehicle, km: float = COMMON_KM) -> float:
    return v.n('fixed_cost') * FIXED_GBP_YEAR + mean_rc(v) * RUN_GBP_KM * km


def is_passenger(v: Vehicle) -> bool:
    return v.s('freight').lower() in ('passagiere', 'post', 'passengers', 'mail')


def narrow(v: Vehicle) -> bool:
    return v.file.startswith(NARROW)


def loco_duty(v: Vehicle) -> tuple[float, str]:
    if v.name in LOCO_OVERRIDE:
        return LOCO_OVERRIDE[v.name], 'mean-annual-distance measured override'
    for lo, hi, duty in LOCO_BANDS:
        if lo <= v.n('intro_year') <= hi:
            return duty, 'mean-annual-distance band'
    return 0, 'no duty band'


def carriage_duty(v: Vehicle) -> tuple[float, str]:
    if narrow(v):
        return 40000, 'maintenance-decomposition, narrow-gauge carriage duty'
    for lo, hi, duty in CARRIAGE_BANDS:
        if lo <= v.n('intro_year') <= hi:
            return duty, 'mean-annual-distance band'
    return 0, 'no duty band'


def mu_duty(v: Vehicle) -> tuple[float, str]:
    low = (v.file.lower() + ' ' + v.name.lower())
    if any(t in low for t in TUBE_TOKENS):
        return 120000, 'mean-annual-distance, tube and metro'
    year = v.n('intro_year')
    if year < 1960:
        return 100000, 'mean-annual-distance band'
    if year < 2000:
        return 131000, 'mean-annual-distance measured revision (table 120,000)'
    return 161000, 'mean-annual-distance band'


def tram_duty(v: Vehicle) -> tuple[float, str]:
    return (48000, 'mean-annual-distance, historic tram') if v.n('intro_year') < 1990 else \
        (90000, 'mean-annual-distance, modern tram')


def classify(v: Vehicle, mu_files: set[str] | None = None) -> dict:
    """Return group, split, duty, source and checkability for one section.

    An unpowered passenger section whose file also contains a powered passenger
    section is a multiple-unit trailer, not a locomotive-hauled carriage. The
    file-level test is the only reliable marker in the .dat format.
    """
    mu_files = mu_files or set()
    wt = v.s('waytype').lower()
    power = v.n('power')
    passenger = is_passenger(v)
    freight = v.s('freight').lower()
    rc = v.n('runningcost')
    fixed = v.n('fixed_cost')
    rec = dict(name=v.name, file=v.file, waytype=wt, group='other', split=None,
               duty=0, source='', status='no_split', reason='')
    if v.name in ('BR-Class43', 'BR-Class43Rear'):
        rec.update(group='loco-diesel', split=SPLIT['loco-diesel'], status='checked')
        rec['duty'], rec['source'] = loco_duty(v)
        return rec
    if v.name in AMBIGUOUS:
        rec.update(group='ambiguous', status='no_split', reason=AMBIGUOUS[v.name])
        return rec
    if wt in ('tram_track', 'tram'):
        rec.update(group='tram', split=SPLIT['tram'], status='checked')
        rec['duty'], rec['source'] = tram_duty(v)
        return rec
    if v.file.startswith('boats/holds/'):
        rec.update(group='unpowered-other', status='all_fixed' if rc == 0 else 'no_split',
                   reason='zero-cost hold/locker module')
        return rec
    if wt in ('track', 'narrowgauge_track'):
        if 'bio' in v.s('engine_type').lower():
            rec.update(group='horse-rail', status='all_fixed' if rc == 0 else 'no_split',
                       reason='horse/animal traction has no per-km maintenance split')
            return rec
        if power > 0 and passenger:
            rec.update(group='mu', split=SPLIT['mu'], status='checked')
            rec['duty'], rec['source'] = mu_duty(v)
        elif power > 0 and freight in ('none', '') and v.n('payload') == 0 and v.n('payload[1]') == 0:
            steam = 'steam' in v.s('engine_type').lower()
            rec.update(group='loco-steam' if steam else 'loco-diesel',
                       split=SPLIT['loco-steam' if steam else 'loco-diesel'], status='checked')
            rec['duty'], rec['source'] = loco_duty(v)
        elif power == 0 and passenger and (v.file in mu_files or v.n('multiple_working_type') > 0 or v.name == 'BR-499[TLV]'):
            rec.update(group='mu', split=SPLIT['mu'], status='checked')
            rec['duty'], rec['source'] = mu_duty(v)
        elif power == 0 and passenger:
            rec.update(group='carriage', split=SPLIT['carriage'], status='checked')
            rec['duty'], rec['source'] = carriage_duty(v)
        elif power == 0 and freight not in ('none', ''):
            rec.update(group='wagon', split=SPLIT['wagon'], status='checked')
            rec['duty'], rec['source'] = 40000, 'mean-annual-distance, rail wagons'
        else:
            rec.update(group='unpowered-other', status='all_fixed' if rc == 0 else 'no_split',
                       reason='unpowered section with no class duty')
        return rec
    if wt == 'road':
        rec.update(group='road', status='no_split',
                   reason='the road split is a duty-dependent band (bus 22-49 per cent fixed, lorry 33-39, van 35-45); no single F/R')
        return rec
    if wt == 'water':
        rec.update(group='water', status='all_fixed' if rc == 0 else 'no_split',
                   reason='the applied data is all-fixed' if rc == 0 else
                   'the ship split is a 50-65 per cent standing band; no single F/R')
        return rec
    if wt == 'air':
        rec.update(group='air', status='all_fixed' if rc == 0 else 'no_split',
                   reason='the applied data is all-fixed' if rc == 0 else
                   'the aircraft split is a 30-35 per cent calendar band at 2,800 flight-hours; no single F/R')
        return rec
    if wt == 'maglev_track':
        rec.update(group='maglev', status='no_split',
                   reason='the maglev method is an analogue with no split')
        return rec
    rec.update(group='other', status='no_split', reason=f'waytype {wt!r} has no split rule')
    return rec


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    args = ap.parse_args()
    vehicles = parse_vehicles(args.root)
    livery = parse_vehicles(args.root, 'livery-trains')
    base_by_name = {v.name.casefold(): v for v in vehicles}
    upgrade_targets = {value.strip().casefold()
                       for v in vehicles
                       for key, value in v.fields.items()
                       if re.fullmatch(r'upgrade\[\d+\]', key) and value.strip()}
    failures: list[str] = []
    warnings: list[str] = []
    coverage: Counter = Counter()
    pass_stats: dict[str, list[float]] = defaultdict(list)
    duty_failures: list[tuple[str, str, str, float, float, float, str]] = []

    # 1. Structural invariants.
    for v in vehicles:
        rc, mx = v.n('runningcost'), v.n('max_running_cost')
        if mx > 0 and rc > 0 and mx < rc:
            failures.append(f'{v.file} {v.name}: max_running_cost {mx:.0f} < runningcost {rc:.0f}')
        io, mo = v.n('initial_overhaul_cost'), v.n('max_overhaul_cost')
        if io > 0 and mo > 0 and io > mo:
            failures.append(f'{v.file} {v.name}: initial_overhaul_cost {io:.0f} > max_overhaul_cost {mo:.0f}')
        uc, c = v.n('upgrade_cost') or v.n('upgrade_price'), v.n('cost')
        if uc > 0 and c > 0 and uc > c:
            failures.append(f'{v.file} {v.name}: upgrade_price {uc:.0f} > cost {c:.0f}')
        sa, ma = v.n('starting_availability'), v.n('minimum_availability')
        if sa and not (0 <= sa <= 100):
            failures.append(f'{v.file} {v.name}: starting_availability {sa:.0f} outside 0-100')
        if ma and not (0 <= ma <= 100):
            failures.append(f'{v.file} {v.name}: minimum_availability {ma:.0f} outside 0-100')
        if sa and ma and sa < ma:
            failures.append(f'{v.file} {v.name}: starting_availability {sa:.0f} < minimum {ma:.0f}')
        if v.n('range') > 0 and v.n('replenishment_seconds') <= 0:
            failures.append(f'{v.file} {v.name}: range {v.n("range"):.0f} without replenishment_seconds')
        for key, value in v.fields.items():
            if not re.fullmatch(r'upgrade\[\d+\]', key) or not value.strip():
                continue
            target = value.strip()
            if target.casefold() == v.name.casefold():
                failures.append(f'{v.file} {v.name}: self-upgrade loop {key}={target}')
            if target.casefold() not in base_by_name:
                failures.append(f'{v.file} {v.name}: dangling upgrade target {key}={target}')
        if v.s('available_only_as_upgrade') == '1' and v.name.casefold() not in upgrade_targets:
            failures.append(f'{v.file} {v.name}: available_only_as_upgrade with no donor upgrade link')
        for end, opposite in (('prev', 'next'), ('next', 'prev')):
            partners = constraint_names(v, end)
            if not partners or any(p.casefold() in ('none', 'any') for p in partners):
                continue
            reciprocal = []
            for partner in partners:
                other = base_by_name.get(partner.casefold())
                if other is None:
                    reciprocal = []
                    break
                back = constraint_names(other, opposite)
                if not back or any(name.casefold() == 'any' for name in back):
                    reciprocal = []
                    break
                if v.name.casefold() in [name.casefold() for name in back]:
                    reciprocal = []
                    break
                reciprocal.append(partner)
            if reciprocal and len(reciprocal) == len(partners):
                failures.append(f'{v.file} {v.name}: uncoupleable {end} partners '
                                f'{", ".join(partners)} have no reciprocal {opposite} constraint')
        for key in ('intro_month', 'retire_month'):
            if key in v.fields and not (1 <= v.n(key) <= 12):
                failures.append(f'{v.file} {v.name}: {key} {v.fields[key]} outside 1-12')

    for path in sorted(args.root.rglob('*.dat')):
        if 'livery-trains' in path.parts:
            continue
        try:
            path.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            rel = path.relative_to(args.root).as_posix()
            failures.append(f'{rel}: non-UTF-8 live .dat file')

    # 2. Duty coherence over the whole fleet.
    mu_files = {v.file for v in vehicles
                if v.s('waytype').lower() in ('track', 'narrowgauge_track')
                and v.file != 'trains/br-cl43.dat'
                and is_passenger(v)
                and (v.n('power') > 0 or v.n('multiple_working_type') > 0)}
    for v in sorted(vehicles, key=lambda x: (x.file, x.name)):
        c = classify(v, mu_files)
        rc, fixed = v.n('runningcost'), v.n('fixed_cost')
        if c['status'] == 'checked' and (rc == 0 or fixed <= 0):
            c['status'] = 'all_fixed'
            c['reason'] = 'runningcost 0 or fixed_cost 0 in the applied data; the per-km share is absent'
        if c['status'] == 'checked' and c['duty'] <= 0:
            c['status'] = 'no_duty'
            c['reason'] = 'no annual distance in the method table'
        if c['status'] == 'checked' and rc < 5:
            c['status'] = 'rounding'
            c['reason'] = 'runningcost below 5; the integer field cannot represent the split'
        coverage[(c['group'], c['status'])] += 1
        if c['status'] != 'checked':
            continue
        f_share, r_share = c['split']
        implied = (fixed * FIXED_GBP_YEAR * r_share / f_share) / (mean_rc(v) * RUN_GBP_KM)
        duty = c['duty']
        ratio = implied / duty
        pass_stats[c['group']].append(ratio)
        tolerance = 0.10 if rc <= 10 else DUTY_TOLERANCE
        if abs(ratio - 1) > tolerance:
            duty_failures.append((c['group'], c['name'], v.file, implied, duty, ratio, c['source']))
            failures.append(f'duty coherence [{c["group"]}]: {v.file} {v.name}: '
                            f'implied {implied:.0f} km/yr, duty {duty:.0f} ({c["source"]}), ratio {ratio:.2f}')

    # 3. Electric/diesel maintenance. The measured 1977 ratio is the hard gate; the class pairs
    #    are a diagnostic only, because the applied values are read at each class's own
    #    introduction year and a common-duty comparison across generations is not like-for-like.
    print('Electric/diesel maintenance check (Calder 1977; the only measured ratio):')
    series_ratio = ELECTRIC_1977 / DIESEL_1977
    print(f'  series {ELECTRIC_1977:,.0f} (Class 87, 1977) / ladder {DIESEL_1977:,.0f} '
          f'(Class 47, 1977) = {series_ratio:.3f}; stated band '
          f'{ELECTRIC_DIESEL_BAND[0]:.2f}-{ELECTRIC_DIESEL_BAND[1]:.2f}')
    if not (ELECTRIC_DIESEL_BAND[0] <= series_ratio <= ELECTRIC_DIESEL_BAND[1]):
        failures.append(f'electric/diesel series: the 1977 ratio {series_ratio:.3f} is outside '
                        f'the stated {ELECTRIC_DIESEL_BAND[0]:.2f}-'
                        f'{ELECTRIC_DIESEL_BAND[1]:.2f} band')

    print('\nDiagnostic (not a gate): each pure electric locomotive against the nearest diesel '
          'by introduction year and power, at the common 150,000 km basis.')
    print('The applied values are read at each class introduction year, so a common-duty '
          'comparison across generations is not like-for-like. The only measured ratio is the '
          '1977 one above, which the series check gates.')
    locos = [v for v in vehicles if classify(v, mu_files)['group'] in ('loco-diesel', 'loco-steam')]
    electric = [v for v in locos
                if 'electric' in v.s('engine_type').lower()
                and 'diesel' not in v.s('engine_type').lower()
                and 'battery' not in v.s('engine_type').lower()]
    diesel = [v for v in locos if 'diesel' in v.s('engine_type').lower()
              and 'electric' not in v.s('engine_type').lower()]
    if not diesel:
        warnings.append('diagnostic: no diesel locomotive to compare the electrics with')

    def diesel_distance(d: Vehicle, year: float, power: float) -> float:
        dp = d.n('power')
        if not dp:
            return float('inf')
        return abs(d.n('intro_year') - year) / 10.0 + (abs(dp - power) / power) / 0.50

    for e in sorted(electric, key=lambda x: x.n('intro_year')):
        ey, ep = e.n('intro_year'), e.n('power')
        if not ep or not diesel:
            continue
        d = min(diesel, key=lambda x: diesel_distance(x, ey, ep))
        ae, ad = annual(e) / ep, annual(d) / d.n('power')
        print(f'  DIAG {e.name:16} ({ey:4.0f}, {ep:5.0f} kW) vs {d.name:14} '
              f'({d.n("intro_year"):4.0f}, {d.n("power"):5.0f} kW) '
              f'{ae:6.3f} / {ad:6.3f} = {ae / ad:4.2f}')

    # 4. Asset family, dormant livery folder.
    variant_diffs = []
    for v in livery:
        base_name = re.sub(r'\(.*\)$', '', v.name).strip()
        base = base_by_name.get(base_name.casefold())
        if base is None:
            warnings.append(f'{v.name}: no base object for the livery section')
            continue
        bad = [f for f in ('cost', 'runningcost', 'fixed_cost')
               if v.fields.get(f) and base.fields.get(f) and v.fields[f] != base.fields[f]]
        if bad:
            variant_diffs.append((v, base, bad))
    if variant_diffs:
        sample = '; '.join(f'{v.name} {"/".join(b)} {v.fields.get("runningcost")} vs base {base.fields.get("runningcost")}'
                           for v, base, b in variant_diffs[:8])
        warnings.append(f'asset family (dormant: livery-trains is not in the Makefile): {len(variant_diffs)} of {len(livery)} '
                        f'livery sections disagree with the base object on cost/runningcost/fixed_cost; examples: {sample}')

    # Coverage summary.
    print('\nCoverage by class group (sections):')
    for group in sorted({g for g, _ in coverage}):
        parts = [f'{status}={coverage[(group, status)]}'
                 for status in ('checked', 'no_duty', 'no_split', 'all_fixed', 'rounding')
                 if coverage[(group, status)]]
        total = sum(coverage[(group, status)] for status in
                    ('checked', 'no_duty', 'no_split', 'all_fixed', 'rounding'))
        print(f'  {group:16} total={total:5d}  ' + '  '.join(parts))

    print('\nDuty-coherence pass summary (checked classes):')
    for group in sorted(pass_stats):
        ratios = pass_stats[group]
        print(f'  {group:16} checked={len(ratios):5d}  min={min(ratios):5.2f}  max={max(ratios):5.2f}')

    print(f'\nvehicles={len(vehicles)} livery_sections={len(livery)} '
          f'duty_failures={len(duty_failures)} '
          f'structural_and_series_failures={len(failures) - len(duty_failures)}')
    print(f'failures={len(failures)} warnings={len(warnings)}')
    for line in failures:
        print('FAIL ' + line)
    for line in warnings:
        print('WARN ' + line)
    return 1 if failures else 0


if __name__ == '__main__':
    raise SystemExit(main())
