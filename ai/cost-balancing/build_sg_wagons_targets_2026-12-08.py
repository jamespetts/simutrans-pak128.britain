# -*- coding: utf-8 -*-
"""Generate the standard-gauge freight-wagon rebalance target CSV (2026-12-08).

Scope is strictly the ``Obj=vehicle`` sections in ``New/trains/wagon-*.dat`` and
``New/trains/brake-6w-15t.dat`` whose waytype is ``track``, whose power is zero and
whose freight is a freight code. The passenger wagon and the Post brake van in
those files are outside the freight scope and are not emitted. No ``.dat`` file is
written by this script; it writes one target row per object and field into
``sg-wagons-rebalance-targets-2026-12-08.csv``.

The generator is self-contained: it parses the source ``.dat`` sections itself and
does not import any other generator. The conversion constants are the engine
verified values at ``meters_per_tile=125`` and ``bits_per_month=22``.

Usage:
    py -3 New/ai/cost-balancing/build_sg_wagons_targets_2026-12-08.py
"""
from __future__ import annotations

import csv
import math
import re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
OUT = HERE / 'sg-wagons-rebalance-targets-2026-12-08.csv'

RAW_PER_GBP1900 = Decimal('2018.617')
FIXED_GBP_YR = 0.01188936
RUN_GBP_KM = 0.00005208
KM_FACTOR = 76.0917

# Era price of an ordinary open wagon, GBP1900 per tonne of true payload. The
# 1906 Shildon mineral wagon and the 1971 HAA are the measured anchors.
WAGON_RATE_PTS = [(1700, 7.07), (1915, 7.07), (1935, 8.20),
                  (1955, 11.50), (1970, 15.50), (2001, 13.00)]

# Gross annual maintenance of a 10-tonne reference wagon, GBP1900 a year
# (evidence_data.py, WAGON_MAINT_LADDER; research pricing report 43).
WAGON_MAINT_LADDER = [(1900, 4.2), (1950, 8.7), (1970, 14.3),
                      (1990, 24.8), (2020, 23.8)]

# Wagon overhaul decomposition, research pass 46 and evidence_data.py
# WAGON_OVERHAUL. The routine head is 0.80 A; the six-year event has mean 1.20 A.
ROUTINE_SHARE = 0.80
OVERHAUL_EVENT_SHARE = 0.20
OVERHAUL_YEARS = 6.0
FIRST_RATIO = 0.75
WAGON_DUTY_KM = 40000.0
OVERHAUL_INTERVAL_KM = 240000.0
OVERHAUL_MONTH_TENTHS = 2
OVERHAULS_BEFORE_MAX = 2

WAGON_SPLIT = (0.65, 0.35)

STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'
SHEET = 'sg-wagons-rebalance-2026-12-08'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

CONV_CAP = 'GBP1900 x 2018.617 = raw cost'
CONV_FIX = 'GBP1900 per vehicle-year / 0.01188936 = raw fixed_cost'
CONV_RUN = 'GBP1900 per vehicle-kilometre / 0.00005208 = raw runningcost'
CONV_OVH = 'GBP1900 x 2018.617 = raw overhaul cost field'
CONV_KM = 'km / 76.0917 = game overhaul-distance field'
CONV_DIR = 'direct raw engine field'

CAP_SOURCE = ('New/ai/cost-balancing/research-pricing-report-23.md; '
              'New/ai/cost-balancing/individual-price-rows.csv; '
              'user direction 2026-12-08')
MAINT_SOURCE = ('New/ai/cost-balancing/evidence_data.py (WAGON_MAINT_LADDER, '
                'WAGON_OVERHAUL); New/ai/cost-balancing/wear-rows-distance-trigger.csv; '
                'user direction 2026-12-08')

# Measured capital anchors, GBP1900. HAA: Hansard HC 5 Nov 1971, GBP 4,000 /
# vp[1971]=710. HTA: York Press 8 Dec 2000, GBP 60,000 / vp[2000]=6486.
MEASURED_CAPITAL = {
    'Bulk Hopper(HAA)': (563, '1971',
                         'Hansard HC 5 Nov 1971: GBP 4,000 / vehicle purchase 1971 = 710 '
                         '= 563 GBP1900; measured 32 t HAA mineral hopper'),
    'Bulk Hopper(HTA)': (925, '2000',
                         'York Press 8 Dec 2000, Thrall/EWS order: GBP 60,000 / vehicle '
                         'purchase 2000 = 6486 = 925 GBP1900; measured 75 t HTA bogie hopper'),
}

# The eight car transporters are priced on the declared car-carrying equivalent
# payload, not on their tare weight or their passenger-carriage sibling.
CAR_CAPITAL = {
    'Wagon2CarFlat': (80, '2 cars, 7 t tare, 6 t equivalent payload'),
    'Wagon3CarBogie': (220, '3 cars, 12 t tare, 15 t equivalent payload'),
}
for _part in ('Front', 'Middle1', 'Middle2', 'Rear'):
    CAR_CAPITAL['Cartic-4_Car_Transporter(%s)' % _part] = (
        450, 'one of four articulated double-deck units, GBP 1,800 a complete set')
for _part in ('Front', 'Rear'):
    CAR_CAPITAL['Autic-4_Car_Transporter(%s)' % _part] = (
        520, 'one of two double-deck units, GBP 1,040 a complete set')

# Goods brake vans are priced on a goods-wagon underframe plus a ballasted brake
# cabin, not on the passenger-carriage body. The figures below are the stated
# 2026-12-08 check values of base_rate(year) x max(weight, 6.0) x 1.45, with an
# 85 GBP1900 floor for the smallest 1841 van.
BRAKE_CAPITAL = {
    'brake-6t': 85,
    'brake-7-5t': 95,
    'BrakeD16': 115,
    'brake-6w-15t': 155,
    'BrakeD93': 205,
    'BrakeGWR': 218,
    'BrakeLMS': 226,
    'BrakeLNER': 226,
    'BrakeBR': 290,
}
BRAKE_FLOOR_GBP = 85

# Two tank wagons have user-stated 2026-12-08 prices that replace the formula
# result; the bogie economy scale alone does not reproduce their stated figures.
TANKER_OVERRIDE = {
    'Air Braked Tanker (TTA)': (530, '1964 34 t air-braked tanker; replaces the '
                                     '1,130 GBP1900 coaching-van price; formula with '
                                     'bogie economy scale gives about 595 GBP1900, '
                                     'the user-stated 530 GBP1900 is applied'),
    'Bogie Tanker(TEA)': (980, '1970 78 t bogie tank; formula with the 1.35 tanker '
                               'factor and bogie economy scale gives about 1,351 '
                               'GBP1900, the user-stated 980 GBP1900 is applied'),
}

OEL_TRUE_TONS = {
    'RCH-Tanker': 14.0,
    'Air Braked Tanker (TTA)': 32.0,
    'Bogie Tanker(TEA)': 75.0,
}
CAR_SIZE_T = {
    'Wagon2CarFlat': 6.0,
    'Wagon3CarBogie': 15.0,
}
CONTAINER_NAMES = {'CoolContainer', 'PieceContainer'}

KEY_RE = re.compile(r'^\s*([A-Za-z0-9_\[\]\-]+)\s*=\s*(.*?)\s*(?:#.*)?$')


def rnd(x) -> int:
    """Round half up to an integer, matching dat_pass.parse_number."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def raw_of_gbp(gbp1900) -> int:
    return rnd(Decimal(str(gbp1900)) * RAW_PER_GBP1900)


def number(d: dict, key: str, default=0.0) -> float:
    text = str(d.get(key, '') or '').replace(',', '')
    m = re.search(r'-?\d+(?:\.\d+)?', text)
    return float(m.group(0)) if m else float(default)


def interp_linear(points, x: float) -> float:
    """Linear interpolation of a capital ladder, clamped at both ends."""
    if x <= points[0][0]:
        return float(points[0][1])
    if x >= points[-1][0]:
        return float(points[-1][1])
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return float(points[-1][1])


def interp_log(points, x: float) -> float:
    """Log-linear interpolation of a maintenance ladder, clamped at both ends."""
    if x <= points[0][0]:
        return float(points[0][1])
    if x >= points[-1][0]:
        return float(points[-1][1])
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            t = (x - x0) / float(x1 - x0)
            return math.exp(math.log(y0) + (math.log(y1) - math.log(y0)) * t)
    return float(points[-1][1])


def parse_dat(path: Path) -> list[dict]:
    """Yield the field dictionaries of the Obj=vehicle sections in one .dat file."""
    cur: dict[str, str] = {}
    out: list[dict] = []
    for line in path.read_text(encoding='utf-8-sig', errors='replace').splitlines():
        line = line.split('#', 1)[0].strip()
        m = KEY_RE.match(line)
        if not m:
            continue
        key, value = m.group(1).lower(), m.group(2).strip()
        if key == 'obj' and cur.get('obj'):
            if cur['obj'].lower() == 'vehicle':
                out.append(cur)
            cur = {}
        cur[key] = value
    if cur.get('obj', '').lower() == 'vehicle':
        out.append(cur)
    return out


# --------------------------------------------------------------------------- load
paths = sorted(NEW.glob('trains/wagon-*.dat')) + [NEW / 'trains/brake-6w-15t.dat']
sections: list[dict] = []
for path in paths:
    for fields in parse_dat(path):
        freight = (fields.get('freight') or '').strip().lower()
        waytype = (fields.get('waytype') or '').strip().lower()
        power = number(fields, 'power')
        if waytype != 'track' or power != 0:
            continue
        if freight in ('', 'none', 'passagiere', 'post'):
            continue
        d = dict(fields)
        d['dat_file'] = path.relative_to(NEW).as_posix()
        d['year'] = int(number(d, 'intro_year', 1900))
        d['freight'] = freight
        sections.append(d)
if len(sections) != 64:
    raise SystemExit('expected 64 in-scope freight sections, found %d' % len(sections))

# --------------------------------------------------------------------------- model
def true_tons_of(d: dict) -> float:
    """True payload in tonnes, correcting non-tonne cargo counts."""
    freight, name, payload = d['freight'], d['name'], number(d, 'payload')
    if freight == 'autos':
        # Car transporters are priced on their declared car-carrying equivalent,
        # not on the literal count of cars in the freight key.
        return CAR_SIZE_T.get(name, 24.0)
    if freight in ('kohle', 'bretter'):
        return payload
    if freight == 'oel':
        if name not in OEL_TRUE_TONS:
            raise SystemExit('unregistered tank wagon: ' + name)
        return OEL_TRUE_TONS[name]
    if freight == 'bucher':
        return payload * 0.81
    if freight == 'meat':
        return payload * 0.41
    if freight == 'livestock':
        if payload <= 6:
            return max(2.0, payload * 0.70)
        return payload * 0.85
    raise SystemExit('unregistered freight code %s on %s' % (freight, name))


def capital_factor(d: dict, year: int) -> float:
    """Body construction factor for the capital formula."""
    freight, name = d['freight'], d['name']
    if name in CONTAINER_NAMES:
        return 1.20 if name == 'CoolContainer' else 1.05
    if freight in ('kohle', 'bretter'):
        return 1.00
    if freight in ('bucher', 'livestock'):
        return 1.18
    if freight == 'meat':
        return 1.28 if year < 1950 else 1.42
    if freight == 'oel':
        return 1.35
    raise SystemExit('no capital body factor for %s' % name)


def maint_factor(d: dict) -> float:
    """Physical body factor on continuous maintenance, never a share of capital."""
    freight, name, year = d['freight'], d['name'], d['year']
    if name in BRAKE_CAPITAL or name in CAR_CAPITAL:
        return 1.10 if name in BRAKE_CAPITAL else 1.20
    if freight in ('kohle', 'bretter'):
        return 1.00
    if freight in ('bucher', 'livestock'):
        return 1.10
    if freight == 'meat':
        return 1.00 if year < 1950 else 1.20
    if freight == 'oel':
        return 1.20
    raise SystemExit('no maintenance body factor for %s' % name)


def wear_multiple(d: dict) -> float:
    """Wagon wear multiple for the running-charge ramp."""
    if d['year'] < 1920:
        return 1.16
    if d['year'] <= 1964:
        return 1.13
    if d['freight'] == 'kohle':
        return 1.11
    return 1.09


def split_rc(target_rc: float, M: float) -> tuple[int, int]:
    """Integer running pair with the wear ramp M and a mean-preserving split."""
    if target_rc < 5.0:
        rc = max(0, rnd(target_rc))
        return rc, rc
    rc = rnd(target_rc * 2 / (1 + M))
    mx = rnd(target_rc * 2 * M / (1 + M))
    return rc, (mx if mx >= rc else rc)


def duty_implied(fixed: int, rc: int, mx: int) -> float:
    """Annual distance implied by the applied fixed/running split, in km."""
    mean_rc = (rc + mx) / 2.0 if mx > 0 else rc
    if mean_rc <= 0 or fixed <= 0:
        return 0.0
    return (fixed * FIXED_GBP_YR * (WAGON_SPLIT[1] / WAGON_SPLIT[0])) / (mean_rc * RUN_GBP_KM)


def choose_running(target_rc: float, M: float, fixed: int) -> tuple[int, int, str]:
    """Choose a coherent integer pair; record when integer rounding needs a bracket."""
    if target_rc < 0.5:
        return 0, 0, ''
    rc, mx = split_rc(target_rc, M)
    if rc < 5:
        return rc, mx, ''
    implied = duty_implied(fixed, rc, mx)
    if abs(implied / WAGON_DUTY_KM - 1.0) <= 0.05:
        return rc, mx, ''
    # The wear-ramped pair can miss the duty identity after integer rounding.
    # Search the adjacent integer pairs, keeping the mean as close to target_rc
    # as possible; every accepted pair still has max_running_cost >= runningcost.
    lo, hi = math.floor(target_rc), math.ceil(target_rc)
    candidates = [(lo, hi), (lo, lo), (hi, hi), (lo, hi + 1),
                  (max(1, lo - 1), hi), (hi, hi + 1)]
    best = None
    for r, m in candidates:
        r, m = max(1, r), max(r, m)
        imp = duty_implied(fixed, r, m)
        if abs(imp / WAGON_DUTY_KM - 1.0) <= 0.05:
            key = abs((r + m) / 2.0 - target_rc)
            if best is None or key < best[0]:
                best = (key, r, m)
    if best is None:
        raise SystemExit('no duty-coherent running pair for target %.4f' % target_rc)
    return best[1], best[2], 'bracketing pair used to keep the duty identity after integer rounding'


def capital_of(d: dict) -> tuple[int, str, str, str, str]:
    """Return (GBP1900, grade, method, confidence, basis)."""
    name, year = d['name'], d['year']
    if name in MEASURED_CAPITAL:
        gbp, years, basis = MEASURED_CAPITAL[name]
        return gbp, 'MEASURED', 'measured', 'high', basis + '; ' + years
    if name in CAR_CAPITAL:
        gbp, label = CAR_CAPITAL[name]
        basis = ('formula: car-transporter capital %d GBP1900 from the %s; '
                 'goods-vehicle underframe and double-deck carrier, not a passenger coach'
                 % (gbp, label))
        return gbp, 'ESTIMATE', 'derived', 'low', basis
    if name in BRAKE_CAPITAL:
        gbp = BRAKE_CAPITAL[name]
        weight = max(number(d, 'weight'), 6.0)
        basis = ('formula: goods-brake-van price base_rate(%d) x max(weight %.1f t, 6 t) '
                 'x 1.45 = stated check value %d GBP1900, floor %d GBP1900; removes the '
                 'passenger-carriage 0.50 routing' % (year, weight, gbp, BRAKE_FLOOR_GBP))
        return gbp, 'ESTIMATE', 'derived', 'low', basis
    if name in TANKER_OVERRIDE:
        gbp, basis = TANKER_OVERRIDE[name]
        return gbp, 'ESTIMATE', 'derived', 'low', 'formula and user-stated check: ' + basis
    rate = interp_linear(WAGON_RATE_PTS, year)
    tons = true_tons_of(d)
    factor = capital_factor(d, year)
    scale = (tons / 30.0) ** -0.15 if tons > 30.0 else 1.0
    gbp_float = rate * tons * factor * scale
    gbp = rnd(gbp_float)
    basis = ('formula: WAGON_RATE_PTS(%d) %.4f GBP1900/t x true payload %.2f t '
             'x body factor %.2f x bogie economy scale %.4f = %.3f, rounded to %d GBP1900'
             % (year, rate, tons, factor, scale, gbp_float, gbp))
    return gbp, 'ESTIMATE', 'derived', 'low', basis


rows: list[dict] = []
seen: set[tuple[str, str, str]] = set()
summary: list[dict] = []


def emit(d: dict, field: str, value, grade: str, method: str, confidence: str,
         basis: str, source: str, conversion: str, comment: str,
         anchor: str, anchor_years='', group='', klass='', scope=''):
    name = d['name']
    key = (d['dat_file'], name, field)
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    seen.add(key)
    rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle',
        'field': field, 'value': str(value), 'grade': grade, 'basis': basis,
        'source': source, 'conversion': conversion, 'method': method,
        'confidence': confidence, 'anchor': anchor, 'anchor_years': anchor_years,
        'comment': comment, 'class': klass or group, 'class_scope': scope,
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    })


for d in sections:
    name, year, freight = d['name'], d['year'], d['freight']
    if name in MEASURED_CAPITAL:
        group, klass, scope = ('anchor', 'measured capital anchor',
                               'HAA and HTA mineral hoppers with published new-build prices')
    elif name in CAR_CAPITAL:
        group, klass, scope = ('car-transporter', 'rail car transporter',
                               'eight car-transporter sections in New/trains/wagon-*.dat')
    elif name in BRAKE_CAPITAL:
        group, klass, scope = ('brake-van', 'freight brake van',
                               'nine goods brake vans in New/trains/wagon-*.dat and brake-6w-15t.dat')
    else:
        group, klass, scope = ('freight-wagon', 'standard-gauge freight wagon',
                               'goods wagons in New/trains/wagon-*.dat')

    tons = true_tons_of(d)
    if name in CAR_CAPITAL:
        size_t = CAR_SIZE_T.get(name, 24.0)
    elif name in BRAKE_CAPITAL:
        size_t = max(number(d, 'weight'), 6.0)
    else:
        size_t = tons

    base_gbp = interp_log(WAGON_MAINT_LADDER, year)
    mfactor = maint_factor(d)
    scale_m = (size_t / 10.0) ** 0.40
    A = base_gbp * scale_m * mfactor
    H = ROUTINE_SHARE * A
    target_rc = (WAGON_SPLIT[1] * H / WAGON_DUTY_KM) / RUN_GBP_KM
    M = wear_multiple(d)
    if target_rc < 0.5:
        fixed = rnd(H / FIXED_GBP_YR)
        rc, mx, note = 0, 0, 'all fixed: running charge below half a raw unit'
    else:
        fixed = rnd(WAGON_SPLIT[0] * H / FIXED_GBP_YR)
        rc, mx, note = choose_running(target_rc, M, fixed)
    implied = duty_implied(fixed, rc, mx)
    if rc >= 5 and abs(implied / WAGON_DUTY_KM - 1.0) > 0.05:
        raise SystemExit('duty coherence failed for %s: %.1f km' % (name, implied))

    event_mean = OVERHAUL_EVENT_SHARE * A * OVERHAUL_YEARS
    max_ov_gbp = event_mean / ((1.0 + FIRST_RATIO) / 2.0)
    init_ov_gbp = FIRST_RATIO * max_ov_gbp
    max_ov = raw_of_gbp(max_ov_gbp)
    init_ov = raw_of_gbp(init_ov_gbp)
    mdo = rnd(OVERHAUL_INTERVAL_KM / KM_FACTOR)

    cap_gbp, cap_grade, cap_method, cap_conf, cap_basis = capital_of(d)
    cap_raw = raw_of_gbp(cap_gbp)
    years = MEASURED_CAPITAL.get(name, ('', ''))[1]

    emit(d, 'cost', cap_raw, cap_grade, cap_method, cap_conf, cap_basis,
         CAP_SOURCE, CONV_CAP,
         '%d GBP1900 x 2018.617 = %d raw' % (cap_gbp, cap_raw),
         'new', years, group, klass, scope)

    maint_basis = (
        'formula: WAGON_MAINT_LADDER(%d) %.4f GBP1900/year for a 10-tonne wagon '
        'x (effective size %.2f t / 10)^0.40 x body factor %.2f = A %.4f; the '
        'physical driver is the wagon size and body, not a share of capital'
        % (year, base_gbp, size_t, mfactor, A))
    emit(d, 'fixed_cost', fixed, 'DERIVED', 'derived', 'medium', maint_basis,
         MAINT_SOURCE, CONV_FIX,
         'H = 0.80 x A = %.4f GBP1900/year; 0.65 x H / 0.01188936 = %d raw%s'
         % (H, fixed, '; ' + note if note else ''),
         'mid-life', group=group, klass=klass, scope=scope)

    run_basis = (
        'formula: running share 0.35 x H = %.4f GBP1900/year at the 40,000 km '
        'wagon duty, giving %.4f GBP1900/km; wear multiple %.2f on the '
        'runningcost / max_running_cost ramp'
        % (0.35 * H, target_rc * RUN_GBP_KM, M))
    run_comment = ('target %.4f raw, wear multiple %.2f, runningcost %d and '
                   'max_running_cost %d; implied duty %.0f km/yr%s'
                   % (target_rc, M, rc, mx, implied,
                      '; ' + note if note else ''))
    for field in ('runningcost', 'max_running_cost'):
        emit(d, field, rc if field == 'runningcost' else mx,
             'DERIVED', 'derived', 'medium', run_basis, MAINT_SOURCE, CONV_RUN,
             run_comment, 'mid-life', group=group, klass=klass, scope=scope)

    ovh_basis = (
        'formula: wagon overhaul provision 0.20 x A x 6 years = mean %.4f GBP1900 '
        'an event; with first_ratio 0.75 the mean is 0.875 x max, so max = %.4f '
        'and first = %.4f GBP1900'
        % (event_mean, max_ov_gbp, init_ov_gbp))
    emit(d, 'initial_overhaul_cost', init_ov, 'DERIVED', 'derived', 'medium',
         ovh_basis, MAINT_SOURCE, CONV_OVH,
         '0.75 x max %.4f GBP1900 x 2018.617 = %d raw' % (max_ov_gbp, init_ov),
         'mid-life', group=group, klass=klass, scope=scope)
    emit(d, 'max_overhaul_cost', max_ov, 'DERIVED', 'derived', 'medium',
         ovh_basis, MAINT_SOURCE, CONV_OVH,
         '1.20 x A / 0.875 = %.4f GBP1900 x 2018.617 = %d raw' % (max_ov_gbp, max_ov),
         'mid-life', group=group, klass=klass, scope=scope)

    for field, value, basis, conv in (
        ('overhauls_before_max_cost', OVERHAULS_BEFORE_MAX,
         'formula: the wagon overhaul ladder reaches the maximum-cost rung at the '
         'third event, so two events precede it', CONV_DIR),
        ('overhaul_month_tenths', OVERHAUL_MONTH_TENTHS,
         'formula: a wagon works visit is 0.2 months, stored as 2 tenths of a month',
         CONV_DIR),
        ('max_distance_between_overhauls', mdo,
         'formula: 240,000 km between six-year wagon overhauls / 76.0917 = %d game '
         'distance units' % mdo, CONV_KM),
    ):
        emit(d, field, value, 'DERIVED', 'derived', 'medium', basis,
             MAINT_SOURCE, conv,
             '%s = %d' % (field, value), 'mid-life',
             group=group, klass=klass, scope=scope)

    summary.append(dict(name=name, file=d['dat_file'], year=year, group=group,
                        freight=freight, tons=tons, size=size_t, cap=cap_gbp,
                        cap_raw=cap_raw, A=A, H=H, fixed=fixed, rc=rc, mx=mx,
                        implied=implied, init_ov=init_ov, max_ov=max_ov,
                        mdo=mdo))

# Keep every prose "equals N raw" token consistent with the emitted value.
RAW_TOKEN_RE = re.compile(r'equals [\d,]+ raw')
for row in rows:
    row['comment'] = RAW_TOKEN_RE.sub('equals %s raw' % row['value'], row['comment'])

with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    w.writerows(rows)

print('wrote %d rows to %s (%d sections)' % (len(rows), OUT.relative_to(NEW), len(summary)))
print()
print('%-38s %-30s %5s %-9s %7s %7s %8s %8s %7s %5s %5s %9s %7s %7s' % (
    'name', 'file', 'year', 'group', 'tons', 'size', 'cap GBP', 'cost raw',
    'fixed', 'rc', 'maxrc', 'implied km', 'init ov', 'max ov'))
print('-' * 160)
for s in summary:
    print('%-38s %-30s %5d %-9s %7.2f %7.2f %8d %8d %7d %5d %5d %9.0f %7d %7d' % (
        s['name'], s['file'].replace('trains/', ''), s['year'], s['group'],
        s['tons'], s['size'], s['cap'], s['cap_raw'], s['fixed'], s['rc'],
        s['mx'], s['implied'], s['init_ov'], s['max_ov']))
print('-' * 160)
print('sections=%d rows=%d; duty-coherence failures=%d' % (
    len(summary), len(rows),
    sum(1 for s in summary if s['rc'] >= 5
        and abs(s['implied'] / WAGON_DUTY_KM - 1.0) > 0.05)))
