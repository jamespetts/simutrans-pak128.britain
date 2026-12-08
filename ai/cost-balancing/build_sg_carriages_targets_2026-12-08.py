# -*- coding: utf-8 -*-
"""Generate the 2026-12-08 standard-gauge carriage rebalance targets CSV.

The script reads the live ``New/trains/*.dat`` and ``New/london-underground/*.dat``
vehicle sections, the asset-family registry, the marque adjustment table, the
measured carriage capital and maintenance ladders and the A21 electric multiple-unit
traction factor. It writes one target row per object and field into
``sg-carriages-rebalance-targets-2026-12-08.csv``. No ``.dat`` file, shared CSV or
document is written.

Groups in the generated file:
  A  locomotive-hauled passenger carriages and TPO/NPCCS postal vans, including the
     112 zero-cost ``-rear`` brake carriages and the 38 hauled London Underground cars
  B  coaching-stock fruit, milk, fast-freight and meat vans in the nine coaching files
  C  the BR-491[TC] push-pull trailer cars and BR-499[TLV] postal van, which need the
     electric multiple-unit traction factor of A21 and a clean Mk2-body capital

Conversion constants are the engine-verified values at meters_per_tile=125 and
bits_per_month=22. Rounding is half up, matching ``dat_pass.parse_number``.

Usage:
    py -3 New/ai/cost-balancing/build_sg_carriages_targets_2026-12-08.py
"""
from __future__ import annotations

import csv
import math
import re
import sys
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
CB = HERE
if str(CB) not in sys.path:
    sys.path.insert(0, str(CB))
import vehicle_families as vf  # noqa: E402
import evidence_data as ed  # noqa: E402

OUT = CB / 'sg-carriages-rebalance-targets-2026-12-08.csv'
REGISTRY = CB / 'vehicle-families.csv'
ADJUST = CB / 'vehicle-adjustments.csv'
MU_PREMIUM = CB / 'mu-traction-premium-targets.csv'

RAW_PER_GBP1900 = Decimal('2018.617')
FIXED_GBP_YR = 0.01188936
RUN_GBP_KM = 0.00005208
KM_FACTOR = 76.0917

# Engine-verified split and duty for the two maintenance classes. A carriage has the
# 70/30 split of validate_traction_maintenance.SPLIT['carriage']; a coaching van is a
# wagon there and has the 65/35 split and the 40,000 km/yr wagon duty.
CARRIAGE_SPLIT = (0.70, 0.30)
WAGON_SPLIT = (0.65, 0.35)
WAGON_DUTY = 40000.0

# (first year, last year, annual km, overhaul interval years, provision of A, wear factor)
CARRIAGE_BANDS = (
    (0, 1889, 35000.0, 6.0, 0.28, 1.19),
    (1890, 1922, 36000.0, 5.0, 0.24, 1.16),
    (1923, 1947, 55000.0, 3.0, 0.19, 1.09),
    (1948, 1974, 88000.0, 2.0, 0.12, 1.05),
    (1975, 1999, 120000.0, 2.0, 0.10, 1.09),
    (2000, 9999, 113000.0, 2.6, 0.08, 1.04),
)
CARRIAGE_MAINT_LADDER = ((1900, 33.0), (1920, 39.0), (1950, 121.0),
                         (1970, 265.0), (1990, 460.0), (2020, 440.0))

# Linear 1900-GBP capital ladders. The post-1950 rungs already include bogies,
# all-steel bodies, electric lighting and, from 1973, air conditioning.
CARRIAGE_4W_PTS = [(1830, 230.0), (1850, 245.0), (1865, 325.0),
                   (1880, 395.0), (1900, 440.0)]
CARRIAGE_6W_PTS = [(1860, 500.0), (1880, 585.0), (1898, 710.0), (1910, 740.0)]
CARRIAGE_BOGIE_PTS = [(1860, 780.0), (1870, 890.0), (1895, 1120.0),
                      (1910, 1220.0), (1934, 1320.0), (1951, 2670.0),
                      (1964, 3150.0), (1973, 3450.0), (1976, 3500.0),
                      (1989, 3900.0)]
LADDERS = {'4w': CARRIAGE_4W_PTS, '6w': CARRIAGE_6W_PTS, 'bogie': CARRIAGE_BOGIE_PTS}

SIZE_MAINT = {'4w': 0.75, '6w': 0.88, 'bogie': 1.00, '12w': 1.12}

# The five capital marque/class adjustments used by this pass. They are read from
# vehicle-adjustments.csv so the file remains their authority; the other rows there
# describe either the same feature (Pullman) or a combination of the maker and fitted
# factors already applied below, and applying them twice would double count.
CAPITAL_KEYS = ('br-mk1', 'br-mk2', 'br-mk3', 'br-mk4', 'lbscr')
EXPECTED_CAPITAL = {'br-mk1': 0.95, 'br-mk2': 1.05, 'br-mk3': 1.05,
                    'br-mk4': 1.00, 'lbscr': 1.05}

COACHING_FILES = {
    'trains/4-wheel-1860s.dat',
    'trains/4wheel-1870s.dat',
    'trains/lbscr-6wheel-carriages.dat',
    'trains/lswr-30ft-full-brake-6-wheel-elliptical.dat',
    'trains/lswr-44ft-full-brake.dat',
    'trains/lswr-48ft-arc-fruit-and-parcels-brake.dat',
    'trains/lswr-48ft-fruit-and-parcels-brake.dat',
    'trains/lswr-6-wheel-30ft.dat',
    'trains/milk-van.dat',
}
GROUP_C_NAMES = {'BR-491[TC]Front', 'BR-491[TC]Brake', 'BR-491[TC]Middle',
                 'BR-491[TC]Buffet', 'BR-491[TC]Rear', 'BR-499[TLV]'}
MK2_BOGIE_CAPITAL = 3250.0
CAPITAL_499_GBP = 2113  # 0.65 x 3250 = 2112.5 GBP1900, rounded half up
DUTY_491_MDO = 13773   # 8 years x 131,000 km = 1,048,000 km / 76.0917

STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'
SHEET = 'sg-carriages-rebalance-2026-12-08'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]
FIELDS_TO_UNIFY = (
    'cost', 'fixed_cost', 'runningcost', 'max_running_cost',
    'initial_overhaul_cost', 'max_overhaul_cost', 'overhauls_before_max_cost',
    'max_distance_between_overhauls', 'overhaul_month_tenths',
)

CAP_SOURCE = ('New/ai/cost-balancing/research-pricing-report-23.md; '
              'New/ai/cost-balancing/vehicle-adjustments.csv; '
              'user direction 2026-12-08')
MAINT_SOURCE = ('New/ai/cost-balancing/research-pricing-report-43.md; '
                'New/ai/cost-balancing/evidence_data.py (CARRIAGE_MAINT_LADDER, '
                'CARRIAGE_OVERHAUL); user direction 2026-12-08')
MU_SOURCE = ('New/ai/cost-balancing/mu-traction-premium-targets.csv (A21, electric '
             'factor 0.850257); user direction 2026-12-08')
CONV_CAP = 'GBP1900 x 2018.617 = raw cost (GBP1900 / 0.00049539)'
CONV_FIX = 'GBP1900 per vehicle-year / 0.01188936 = raw fixed_cost'
CONV_RUN = 'GBP1900 per km / 0.00005208 = raw runningcost'
CONV_OVH = 'GBP1900 x 2018.617 = raw overhaul cost'
CONV_KM = 'km / 76.0917 = distance between overhauls in tiles'
CONV_DIR = 'direct raw engine field'


def rnd(x) -> int:
    """Round half up to an integer, matching dat_pass.parse_number."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def raw_of_gbp(gbp1900) -> int:
    return rnd(Decimal(str(gbp1900)) * RAW_PER_GBP1900)


def number(d: dict, key: str, default=0.0) -> float:
    text = str(d.get(key, '') or '').replace(',', ' ')
    m = re.search(r'-?\d+(?:\.\d+)?', text)
    return float(m.group(0)) if m else float(default)


def interp_linear(points, year: float) -> float:
    """Linear interpolation of a capital ladder, flat outside the end points."""
    if year <= points[0][0]:
        return points[0][1]
    if year >= points[-1][0]:
        return points[-1][1]
    for (y0, v0), (y1, v1) in zip(points, points[1:]):
        if y0 <= year <= y1:
            return v0 + (v1 - v0) * (year - y0) / (y1 - y0)
    return points[-1][1]


def band_for(year: int):
    for band in CARRIAGE_BANDS:
        if band[0] <= year <= band[1]:
            return band
    raise SystemExit('no carriage maintenance band for year %s' % year)


BOGIE_RE = re.compile(
    r'bogie|8-?wheel|8w\b|mk[1234]|pullman|dvt|dbso|clerestory|toplight|'
    r'elliptical|ironclad|maunsell|bulleid|stanier|gresley|thompson|'
    r'hawksworth|collett|bow-ended|dreadnought|corridor|1890tubestocktrailer|'
    r'491\[|499\[|push-pull|autocoach|autotrailer|coronation|suburban-bogie|'
    r'57ft|54ft|48ft|45ft|44ft|43ft|42ft|53ft|60ft', re.I)
RIGID_RE = re.compile(r'6-?wheel|6w\b|4-?wheel|4w\b', re.I)
SIX_RE = re.compile(r'6-?wheel|6w\b|30ft|31ft|32ft', re.I)
TWELVE_RE = re.compile(r'12-?wheel|12w\b|sleeping.*12', re.I)


def wheel_of(d: dict) -> str:
    """Classify a coach as 4w, 6w, bogie or 12w from axles, name, file, weight."""
    name = d.get('name', '')
    ctx = (name + ' ' + d.get('dat_file', '')).lower()
    axles = number(d, 'axles')
    weight = number(d, 'weight')
    if axles >= 6 or TWELVE_RE.search(ctx):
        return '12w'
    if RIGID_RE.search(ctx):
        return '6w' if SIX_RE.search(ctx) else '4w'
    if axles == 4 or BOGIE_RE.search(ctx):
        return 'bogie'
    if axles == 3 or SIX_RE.search(ctx):
        return '6w'
    if axles == 0 and weight >= 17.0:
        return 'bogie'
    if axles == 0 and weight >= 11.0:
        return '6w'
    return '4w'


TPO_RE = re.compile(r'tpo|pos\b', re.I)
DBSO_RE = re.compile(r'dbso|push-pull|autocoach|autotrailer', re.I)
DINING_RE = re.compile(r'dining|restaurant|kitchen|\brb\b|\btrb\b|\btrfb\b|\brsb\b|\bpfk\b', re.I)
BUFFET_RE = re.compile(r'buffet|\brmb\b|\brfb\b|\btsot\b', re.I)
SLEEP_RE = re.compile(r'sleep|bed-carriage', re.I)
PULLMAN_RE = re.compile(r'pullman|\bpfp\b|\bpsp\b|\bpfb\b', re.I)
CORRIDOR_RE = re.compile(r'corridor|\bcor\b', re.I)
NONCOR_RE = re.compile(r'non-cor|suburban|sub\b', re.I)
STEEL_RE = re.compile(r'steel|ironclad|all-steel', re.I)


def capital_gbp(d: dict, group: str, wheel: str, year: int, freight: str):
    """Return (GBP1900 price, ordered factor labels) for one object."""
    name = d.get('name', '')
    low = name.lower()
    ctx = (name + ' ' + d.get('dat_file', '')).lower()
    ladder = 'bogie' if wheel == '12w' else wheel
    ladder_year = 1976 if low == 'br-mk3-dvt' else year
    price = interp_linear(LADDERS[ladder], ladder_year)
    parts = ['%s ladder at %d: %.3f' % (ladder, ladder_year, price)]

    def apply(mult: float, label: str) -> None:
        nonlocal price
        price *= mult
        parts.append('%s x%.2f' % (label, mult))

    is_tpo = bool(TPO_RE.search(low)) and freight == 'post'
    is_npccs = group == 'B' or (freight == 'post' and not is_tpo and 'dvt' not in low)
    if wheel == '12w':
        apply(1.18, '12w six-wheel bogies')
    if 'dvt' in low:
        apply(1.00, 'DVT driving cab and TDM controls')
    elif DBSO_RE.search(low):
        apply(1.10, 'DBSO/push-pull driving controls')
    elif is_tpo:
        apply(0.85, 'TPO sorting apparatus')
    elif is_npccs:
        apply(0.65, 'NPCCS coaching van body')
    elif freight == 'passagiere':
        if DINING_RE.search(low):
            apply(1.45, 'dining/kitchen interior')
        elif BUFFET_RE.search(low):
            apply(1.15, 'buffet interior')
        elif SLEEP_RE.search(low):
            apply(1.55, 'sleeping berths')
        elif PULLMAN_RE.search(low):
            apply(1.15, 'Pullman parlour interior')
    if wheel in ('bogie', '12w') and year < 1948:
        if CORRIDOR_RE.search(ctx) and not NONCOR_RE.search(ctx):
            apply(1.08, 'pre-1948 corridor')
        elif NONCOR_RE.search(ctx):
            apply(0.92, 'pre-1948 non-corridor/suburban')
        if STEEL_RE.search(ctx):
            apply(1.12, 'pre-1948 steel body')
    if '-fitted' in low and year <= 1900:
        apply(1.05, 'fitted continuous brake')
    for key in CAPITAL_KEYS:
        if key in low:
            apply(CAPITAL[key], '%s marque/class' % key)
            break
    return price, parts


def maintenance_gbp(d: dict, wheel: str, year: int, freight: str, group: str):
    """Return (A, role label, adjustment label, adjustment factor)."""
    low = d.get('name', '').lower()
    is_tpo = bool(TPO_RE.search(low)) and freight == 'post'
    is_npccs = group == 'B' or (freight == 'post' and not is_tpo and 'dvt' not in low)
    if is_npccs:
        role, role_label = 0.75, 'NPCCS coaching van body x0.75'
    elif is_tpo:
        role, role_label = 0.85, 'TPO sorting apparatus x0.85'
    elif 'dvt' in low or DBSO_RE.search(low):
        role, role_label = 1.00, 'DVT/DBSO driving trailer x1.00'
    else:
        role, role_label = 1.00, 'passenger carriage x1.00'
    adj, adj_label = 1.00, 'no qualitative adjustment'
    for key in MAINT_KEYS:
        if key in low:
            adj = MAINTENANCE[key]
            adj_label = '%s qualitative adjustment x%.2f' % (key, adj)
            break
    base = ed.interp_log(CARRIAGE_MAINT_LADDER, year)
    return base * SIZE_MAINT[wheel] * role * adj, role_label, adj_label, base


def running_candidates(target: float, wear: float):
    """Integer (runningcost, max_running_cost) pairs preserving mean raw charge with wear ramp M."""
    ramped = (max(1, rnd(target * 2.0 / (1.0 + wear))),
              max(1, rnd(target * 2.0 * wear / (1.0 + wear))))
    flat = max(1, rnd(target))
    pairs = [ramped, (flat, flat)]
    lo, hi = math.floor(target), math.ceil(target)
    pairs.extend([(max(1, lo), hi), (max(1, lo), hi + 1),
                  (max(1, hi), hi), (max(1, flat - 1), flat)])
    out, seen_pairs = [], set()
    for rc, mx in pairs:
        rc = max(1, rc)
        mx = max(rc, mx)
        if (rc, mx) not in seen_pairs:
            seen_pairs.add((rc, mx))
            out.append((rc, mx))
    return out


def choose_running(target: float, wear: float, fixed: int, split, duty: float,
                   tol: float):
    """Pick the integer running pair that keeps the wear ramp M and the duty identity."""
    if target < 0.5:
        return 0, 0, ''
    f_share, r_share = split

    def coherent(rc, mx):
        mean_rc = (rc + mx) / 2.0 if mx > 0 else rc
        implied = (fixed * 0.0118893 * (r_share / f_share)) / (mean_rc * RUN_GBP_KM)
        return abs(implied / duty - 1.0) <= tol

    candidates = running_candidates(target, wear)
    if target < 5.0:
        flat = max(1, rnd(target))
        if flat < 5 or coherent(flat, flat):
            return flat, flat, ''
    # Prefer the ramped wear-multiple pair first when it passes duty coherence.
    ramped = candidates[0]
    if ramped[0] < 5 or coherent(*ramped):
        return ramped[0], ramped[1], ''
    for rc, mx in sorted(candidates[1:], key=lambda p: abs((p[0] + p[1]) / 2.0 - target)):
        if rc < 5 or coherent(rc, mx):
            return rc, mx, 'bracketing pair used to keep the duty identity after integer rounding'
    raise SystemExit('no duty-coherent running pair for target %.4f' % target)


# --------------------------------------------------------------------------- load
live = {d['name']: d for d in vf.vehicles(NEW)}
registry = vf.read_registry(REGISTRY)
reg_by_name = {r['base_name']: r for r in registry}

CAPITAL, MAINTENANCE = {}, {}
with ADJUST.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        key = (row.get('match') or '').strip().lower()
        if key in CAPITAL_KEYS:
            CAPITAL[key] = float(row['capital'])
        MAINTENANCE[key] = float(row['maintenance'])
for key, expected in EXPECTED_CAPITAL.items():
    if key not in CAPITAL or CAPITAL[key] != expected:
        raise SystemExit('capital adjustment %s missing or changed in vehicle-adjustments.csv' % key)
for key in ('br-mk1', 'br-mk2', 'br-mk3', 'br-mk4'):
    if key not in MAINTENANCE:
        raise SystemExit('maintenance adjustment %s missing in vehicle-adjustments.csv' % key)
MAINT_KEYS = sorted(MAINTENANCE, key=len, reverse=True)

ELECTRIC_FACTOR = None
with MU_PREMIUM.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        m = re.search(r'E = 1/[^)]*\) = ([0-9.]+)', row.get('conversion', '') or '')
        if m:
            ELECTRIC_FACTOR = float(m.group(1))
            break
if ELECTRIC_FACTOR != 0.850257:
    raise SystemExit('electric MU traction factor 0.850257 not found in A21 target CSV')

# Files with a powered passenger vehicle are multiple-unit files. Their unpowered
# passenger sections are multiple-unit trailers and are out of scope.
mu_files = {d['dat_file'] for d in live.values()
            if (d['dat_file'].startswith('trains/')
                or d['dat_file'].startswith('london-underground/'))
            and 'livery-trains' not in d['dat_file']
            and number(d, 'power') > 0
            and (d.get('freight') or '').lower() in ('passagiere', 'post')}

group_of = {}
members = {'A': [], 'B': [], 'C': []}
for name, d in live.items():
    f = d['dat_file']
    if not (f.startswith('trains/') or f.startswith('london-underground/')):
        continue
    if 'livery-trains' in f:
        continue
    low = name.lower()
    freight = (d.get('freight') or '').lower()
    power = number(d, 'power')
    if name in GROUP_C_NAMES:
        group = 'C'
    elif power > 0 or f in mu_files or ed.is_multiple_unit(name):
        continue
    elif freight in ('passagiere', 'post'):
        group = 'A'
    elif f in COACHING_FILES and freight in ('milk', 'fruit', 'bucher', 'meat'):
        group = 'B'
    else:
        continue
    group_of[name] = group
    members[group].append(d)

for g in 'ABC':
    members[g].sort(key=lambda d: (d['dat_file'], d['name']))
if len(members['C']) != 6:
    raise SystemExit('expected six group C objects, found %d' % len(members['C']))

# ------------------------------------------------------------------- compute rows
values: dict[str, dict[str, int]] = {}
detail: dict[str, dict] = {}
seen = set()


def put(name: str, field: str, value: int, *, grade: str, method: str,
        confidence: str, basis: str, source: str, conversion: str,
        anchor: str, anchor_years, comment: str, klass: str, scope: str,
        group: str) -> None:
    d = live[name]
    key = (d['dat_file'], name, field)
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    seen.add(key)
    if not basis or not source or not conversion:
        raise SystemExit('empty provenance for %s %s' % (name, field))
    banned = re.compile(r'\b(analogue|analogy|fleet average|spare ratio|type average)\b', re.I)
    if banned.search(basis):
        raise SystemExit('banned phrase in basis for %s %s' % (name, field))
    if grade == 'ESTIMATE' and not re.search(
            r'\b(formula|ratio|factor|scaled|weight|power|nearest|median|band|'
            r'interpolat|inherited|extrapolat|pro\s?rata)\b', basis, re.I):
        raise SystemExit('ESTIMATE row lacks a differentiating formula: %s %s' % (name, field))
    return rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle',
        'field': field, 'value': str(value), 'grade': grade, 'basis': basis,
        'source': source, 'conversion': conversion, 'method': method,
        'confidence': confidence, 'anchor': anchor,
        'anchor_years': str(anchor_years) if anchor_years else '',
        'comment': comment, 'class': klass, 'class_scope': scope,
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    })


rows: list[dict] = []

for group in 'AB':
    for target in members[group]:
        name = target['name']
        # Every -rear brake carriage takes the values of its -front sibling. The
        # two sections are one physical asset; the rear section carries no capital
        # in the live .dat and must not be priced on a different basis.
        source = target
        if name.lower().endswith('-rear'):
            front_name = name[:-5] + '-front'
            if group_of.get(front_name) == group:
                source = live[front_name]
        low = source.get('name', '').lower()
        dat_file = source['dat_file']
        year = int(number(source, 'intro_year'))
        if year <= 0:
            year = 1900
        freight = (source.get('freight') or '').lower()
        wheel = wheel_of(source)
        band = band_for(year)
        _, _, duty, ov_years, ov_share, wear = band
        split = WAGON_SPLIT if group == 'B' else CARRIAGE_SPLIT
        duty_used = WAGON_DUTY if group == 'B' else duty

        price, factor_parts = capital_gbp(source, group, wheel, year, freight)
        cost_raw = raw_of_gbp(price)
        A, role_label, adj_label, A_base = maintenance_gbp(source, wheel, year,
                                                            freight, group)
        H = A * (1.0 - ov_share)
        f_share, r_share = split
        fixed = rnd((f_share * H) / FIXED_GBP_YR)
        target_rc = ((r_share * H) / duty_used) / RUN_GBP_KM
        tol = 0.09 if rnd(target_rc) <= 10 else 0.05
        rc, mx, running_note = choose_running(target_rc, wear, fixed,
                                             split, duty_used, tol)
        ann_ov = ov_share * A
        max_ov_gbp = 2.0 * ann_ov * ov_years / 1.70
        init_ov_gbp = 0.70 * max_ov_gbp
        init_ov = raw_of_gbp(init_ov_gbp)
        max_ov = raw_of_gbp(max_ov_gbp)
        mdo = rnd((ov_years * duty_used) / KM_FACTOR)

        # The duty-coherence identity of validate_traction_maintenance.py, applied
        # to every emitted carriage whose running charge is representable.
        if rc >= 5:
            mean_rc = (rc + mx) / 2.0 if mx > 0 else rc
            implied = (fixed * 0.0118893 * (r_share / f_share)) / (mean_rc * RUN_GBP_KM)
            ratio = implied / duty_used
            tol = 0.09 if rc <= 10 else 0.05
            if abs(ratio - 1.0) > tol:
                raise SystemExit(
                    'duty coherence: %s [%s] rc=%d implied=%.0f duty=%.0f ratio=%.4f'
                    % (name, group, rc, implied, duty_used, ratio))

        values[name] = {
            'cost': cost_raw, 'fixed_cost': fixed, 'runningcost': rc,
            'max_running_cost': mx, 'initial_overhaul_cost': init_ov,
            'max_overhaul_cost': max_ov, 'overhauls_before_max_cost': 3,
            'max_distance_between_overhauls': mdo, 'overhaul_month_tenths': 5,
        }
        detail[name] = dict(wheel=wheel, year=year, price=price, A=A, band=band,
                            duty=duty_used, split=split, rc=rc, mx=mx, wear=wear)

        klass = ('coaching-stock fruit, milk and fast-freight van' if group == 'B'
                 else 'locomotive-hauled postal carriage' if freight == 'post'
                 else 'locomotive-hauled passenger carriage')
        scope = ('coaching-stock vans in the nine named carriage files'
                 if group == 'B' else
                 'locomotive-hauled passenger and postal stock in New/trains/ and '
                 'New/london-underground/')
        basis_cap = ('formula: ' + '; '.join(factor_parts) +
                     ' = %.3f GBP1900; raw = GBP1900 x 2018.617' % price)
        if source is not target:
            basis_cap += '; inherited from the %s front sibling' % source.get('name')
        put(name, 'cost', cost_raw, grade='ESTIMATE', method='interpolated',
            confidence='medium', basis=basis_cap, source=CAP_SOURCE,
            conversion=CONV_CAP, anchor='new', anchor_years=year,
            comment=('%s %d, %s ladder, %s: %.3f GBP1900 -> %d raw'
                     % (source.get('name'), year, wheel,
                        ' x '.join(p.split(' ')[-1] for p in factor_parts[1:]),
                        price, cost_raw)),
            klass=klass, scope=scope, group=group)

        basis_maint = (
            'formula: measured maintenance envelope %.3f GBP1900/veh-yr at %d '
            '(log interpolation); wheel size %.2f x %s x %s = A %.3f; provision '
            '%.2f of A gives H %.3f' %
            (A_base, year, SIZE_MAINT[wheel], role_label, adj_label, A, ov_share, H))
        if source is not target:
            basis_maint += '; inherited from the %s front sibling' % source.get('name')
        put(name, 'fixed_cost', fixed, grade='DERIVED', method='derived',
            confidence='medium', basis=basis_maint, source=MAINT_SOURCE,
            conversion=CONV_FIX, anchor='mid-life', anchor_years=year,
            comment=('fixed share %.2f x H %.3f / 0.01188936 = %d raw'
                     % (f_share, H, fixed)),
            klass=klass, scope=scope, group=group)
        run_basis = (
            'formula: running share %.2f x H %.3f / %.0f km per year / 0.00005208 = '
            '%.3f raw units per km; rebased with wear factor %.2f (flat below 5) '
            'to runningcost %d and max_running_cost %d; mean-preserving split%s' %
            (r_share, H, duty_used, target_rc, wear, rc, mx,
             ('; ' + running_note) if running_note else ''))
        put(name, 'runningcost', rc, grade='DERIVED', method='derived',
            confidence='medium', basis=run_basis, source=MAINT_SOURCE,
            conversion=CONV_RUN, anchor='mid-life', anchor_years=year,
            comment='target_rc %.3f; wear factor %.2f; rc %d%s'
                    % (target_rc, wear, rc,
                       ('; ' + running_note) if running_note else ''),
            klass=klass, scope=scope, group=group)
        put(name, 'max_running_cost', mx, grade='DERIVED', method='derived',
            confidence='medium', basis=run_basis, source=MAINT_SOURCE,
            conversion=CONV_RUN, anchor='end-of-life', anchor_years=year,
            comment='target_rc %.3f; wear factor %.2f; max rc %d' % (target_rc, wear, mx),
            klass=klass, scope=scope, group=group)
        ovh_basis = (
            'formula: annual provision %.2f x A %.3f = %.3f GBP1900/yr; maximum = '
            '2 x annual provision x %.1f years / 1.70 = %.3f GBP1900; first = '
            '0.70 x maximum = %.3f GBP1900' %
            (ov_share, A, ann_ov, ov_years, max_ov_gbp, init_ov_gbp))
        put(name, 'initial_overhaul_cost', init_ov, grade='DERIVED', method='derived',
            confidence='medium', basis=ovh_basis, source=MAINT_SOURCE,
            conversion=CONV_OVH, anchor='mid-life', anchor_years=year,
            comment='0.70 x %.3f GBP1900 -> %d raw' % (max_ov_gbp, init_ov),
            klass=klass, scope=scope, group=group)
        put(name, 'max_overhaul_cost', max_ov, grade='DERIVED', method='derived',
            confidence='medium', basis=ovh_basis, source=MAINT_SOURCE,
            conversion=CONV_OVH, anchor='end-of-life', anchor_years=year,
            comment='2 x %.3f x %.1f / 1.70 GBP1900 -> %d raw'
                    % (ann_ov, ov_years, max_ov),
            klass=klass, scope=scope, group=group)
        mdo_basis = ('formula: %.1f years between overhauls x %.0f km per year / '
                     '76.0917 km per tile = %d tiles'
                     % (ov_years, duty_used, mdo))
        put(name, 'overhauls_before_max_cost', 3, grade='DERIVED', method='derived',
            confidence='high', basis='formula: three overhauls reach the maximum '
            'overhaul cost, the carriage and coaching-van event ladder',
            source=MAINT_SOURCE, conversion=CONV_DIR, anchor='mid-life',
            anchor_years=year, comment='three overhauls before the maximum cost',
            klass=klass, scope=scope, group=group)
        put(name, 'max_distance_between_overhauls', mdo, grade='DERIVED',
            method='derived', confidence='medium', basis=mdo_basis,
            source=MAINT_SOURCE, conversion=CONV_KM, anchor='mid-life',
            anchor_years=year, comment='%d tiles' % mdo, klass=klass,
            scope=scope, group=group)
        put(name, 'overhaul_month_tenths', 5, grade='DERIVED', method='derived',
            confidence='high', basis='formula: half a month of works time for one '
            'carriage overhaul, five tenths of a month',
            source=MAINT_SOURCE, conversion=CONV_DIR, anchor='mid-life',
            anchor_years=year, comment='5 tenths of a month',
            klass=klass, scope=scope, group=group)

# ------------------------------------------------------------------- Group C
for d in members['C']:
    name = d['name']
    low = name.lower()
    year = int(number(d, 'intro_year'))
    if name == 'BR-499[TLV]':
        price = CAPITAL_499_GBP
        factor = ELECTRIC_FACTOR * 0.75
        cap_label = ('formula: Mk2 bogie body base 3250 GBP1900 x 0.65 = 2112.5, '
                     'rounded to 2113 GBP1900; luggage van body; raw = GBP1900 x 2018.617')
        maint_label = ('formula: electric traction factor 0.850257 from A21 x 0.75 '
                       'luggage-van body factor = %.6f applied to each existing '
                       'neutral MU maintenance field' % factor)
        klass, scope = ('EMU push-pull luggage and parcels trailer van',
                        'BR-499[TLV] postal trailer')
    else:
        price = MK2_BOGIE_CAPITAL
        if 'front' in low or 'rear' in low:
            mult, role = 1.10, 'driving trailer cab and TDM controls'
        elif 'buffet' in low:
            mult, role = 1.15, 'buffet interior'
        else:
            mult, role = 1.00, 'plain trailer body'
        price *= mult
        factor = ELECTRIC_FACTOR
        cap_label = ('formula: Mk2 bogie body base 3250 GBP1900 x %.2f %s = %.3f '
                     'GBP1900, replacing the missing axles=4 distortion; raw = '
                     'GBP1900 x 2018.617' % (mult, role, price))
        maint_label = ('formula: electric traction factor 0.850257 from A21 applied '
                       'to each existing neutral MU maintenance field, because this '
                       'file declares no engine_type or powered car')
        klass, scope = ('EMU push-pull trailer car', 'BR-491[TC] push-pull trailers')
    cost_raw = raw_of_gbp(price)
    values[name] = {'cost': cost_raw,
                    'max_distance_between_overhauls': DUTY_491_MDO}
    put(name, 'cost', cost_raw, grade='DERIVED', method='derived',
        confidence='medium', basis=cap_label, source=MU_SOURCE,
        conversion=CONV_CAP, anchor='new', anchor_years=year,
        comment='%.3f GBP1900 -> %d raw' % (price, cost_raw),
        klass=klass, scope=scope, group='C')
    for field in ('fixed_cost', 'runningcost', 'max_running_cost',
                  'initial_overhaul_cost', 'max_overhaul_cost'):
        old = number(d, field)
        new = rnd(Decimal(str(old)) * Decimal(str(factor)))
        values[name][field] = new
        conv = CONV_RUN if field in ('runningcost', 'max_running_cost') else (
            CONV_FIX if field == 'fixed_cost' else CONV_OVH)
        put(name, field, new, grade='DERIVED', method='derived',
            confidence='medium', basis=maint_label, source=MU_SOURCE,
            conversion=conv, anchor='mid-life', anchor_years=year,
            comment=('%s %d x %.6f = %.3f -> %d'
                     % (field, old, factor, old * factor, new)),
            klass=klass, scope=scope, group='C')
    mdo_basis = ('formula: 8 years between overhauls x 131,000 km per year = '
                 '1,048,000 km / 76.0917 km per tile = 13773 tiles, replacing the '
                 'stale 12616')
    put(name, 'max_distance_between_overhauls', DUTY_491_MDO, grade='DERIVED',
        method='derived', confidence='medium', basis=mdo_basis,
        source=MU_SOURCE, conversion=CONV_KM, anchor='mid-life', anchor_years=year,
        comment='13773 tiles (was 12616)', klass=klass, scope=scope, group='C')

# ------------------------------------------------------------- family unification
# No two emitted objects currently share a family in vehicle-families.csv, but the
# rear/front pairs and any future multi-member family must carry one set of values.
fam = defaultdict(list)
for r in registry:
    fam[r['family']].append(r['base_name'])
for family, names in fam.items():
    present = [nm for nm in names if nm in values]
    if len(present) < 2 or len({group_of.get(nm) for nm in present}) > 1:
        continue
    canonical = values[present[0]]
    for nm in present[1:]:
        if values[nm] != canonical:
            print('family %s unified on %s' % (family, present[0]))
            values[nm] = dict(canonical)

rear_pairs = 0
for nm, v in values.items():
    if not nm.lower().endswith('-rear'):
        continue
    stem = nm[:-5]
    sibling = stem + '-front' if (stem + '-front') in values else stem
    if sibling in values:
        rear_pairs += 1
        if any(v.get(f) != values[sibling].get(f) for f in FIELDS_TO_UNIFY):
            raise SystemExit('rear %s disagrees with %s' % (nm, sibling))

for row in rows:
    row['value'] = str(values[row['base_name']][row['field']])

# ------------------------------------------------------------------- write
with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    for row in rows:
        w.writerow(row)

by_group = Counter(r['group'] for r in rows)
by_field = Counter((r['group'], r['field']) for r in rows)
print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
for g in 'ABC':
    print('  group %s: %d rows, %d objects, fields: %s' % (
        g, by_group[g], len(members[g]),
        ', '.join('%s=%d' % (f, by_field[(g, f)]) for f in FIELDS_TO_UNIFY)))

print('\nKey carriage summary (GBP1900 capital, raw cost, fixed_cost, rc/max rc, wheel):')
WANTED = [
    ('4w early', lambda nm, d: nm == '4wheel-open-third'),
    ('4w fitted', lambda nm, d: nm.startswith('district-4-wheel') and '-fitted' in nm.lower()),
    ('6w', lambda nm, d: nm == '6wheel-stanhope'),
    ('6w LSWR 30ft', lambda nm, d: nm.lower().startswith('lswr-6-wheel-30ft')),
    ('8w/1863 rigid', lambda nm, d: nm.lower().startswith('met-ashbury-1863')),
    ('bogie clerestory', lambda nm, d: nm.lower().startswith('gnr-clerestory')),
    ('BR-Mk1', lambda nm, d: nm.lower().startswith('br-mk1')),
    ('BR-Mk2', lambda nm, d: nm.lower().startswith('br-mk2')),
    ('BR-Mk3', lambda nm, d: nm.lower().startswith('br-mk3') and 'a' not in nm.lower()[6:8]),
    ('BR-Mk3a', lambda nm, d: nm.lower().startswith('br-mk3a')),
    ('BR-Mk4', lambda nm, d: nm.lower().startswith('br-mk4')),
    ('DVT', lambda nm, d: 'dvt' in nm.lower()),
    ('-rear brake', lambda nm, d: nm.lower().endswith('-rear')),
    ('1890 tube trailer', lambda nm, d: nm == '1890TubeStockTrailer'),
    ('LU hauled', lambda nm, d: d['dat_file'].startswith('london-underground/')),
    ('BR-491[TC]', lambda nm, d: nm.lower().startswith('br-491[tc]')),
    ('BR-499[TLV]', lambda nm, d: nm == 'BR-499[TLV]'),
]
for label, pred in WANTED:
    picks = [(nm, d) for nm, d in sorted(live.items()) if nm in values and pred(nm, d)]
    if not picks:
        print('  %-18s none' % label)
        continue
    nm, d = picks[0]
    v = values[nm]
    det = detail.get(nm, {})
    capital = det.get('price', v['cost'] / float(RAW_PER_GBP1900))
    print('  %-18s %-42s cost=%9d (%.1f GBP) fixed=%7d rc=%3d/%3d wheel=%s count=%d'
          % (label, nm[:42], v['cost'], capital,
             v.get('fixed_cost', -1), v.get('runningcost', -1),
             v.get('max_running_cost', -1), det.get('wheel', 'C'), len(picks)))
print('  -rear fixed: %d of %d (all rear/front pairs equal)' % (
    rear_pairs, sum(1 for nm in values if nm.lower().endswith('-rear'))))
