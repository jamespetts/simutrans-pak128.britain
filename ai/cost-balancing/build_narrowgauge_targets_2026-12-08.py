# -*- coding: utf-8 -*-
"""Generate the 2026-12-08 narrow-gauge rebalance target CSV.

Scope is every ``Obj=vehicle`` section in ``New/narrowgauge/*.dat`` except the
three horse sections (``engine_type=bio``) and the five zero-capital Garratt
middle/rear and tender sections. The remaining 65 sections are split into 14
steam locomotives, 3 diesel locomotives, 34 carriages and coaching vans
(including ``FR-Goods-Brake``) and 14 freight wagons. One target row is written
per object and cost field. No ``.dat`` file, shared CSV or document is written.

The capital figures are the 1900-GBP values specified for this pass. The
maintenance envelopes are taken from the visually verified 1932-33 Irish 3 ft
statutory Abstract B accounts reported in ``New/ai/cost-balancing/research-gaps-2026-12-08.md``
section 4: a central 105 GBP1900 a steam locomotive-year at 25 t, carriage and
wagon ladders, and measured new-build locomotive prices in section 4.3 and
``individual-price-rows.csv`` lines 120-133. Every envelope is decomposed into
the engine's continuous head (``fixed_cost`` and ``runningcost``) and its
overhaul events, with the running pair chosen to satisfy the duty-coherence
identity of ``validate_traction_maintenance.py``.

The generator is self-contained. It parses the source ``.dat`` sections itself
and reads the asset-family registry read-only. It imports
``validate_traction_maintenance.py`` solely to assert its duty identity in
memory against the values this script emits; it does not write anything through
that import. Conversion constants are the engine-verified values at
``meters_per_tile=125`` and ``bits_per_month=22``. Rounding is half up.

Usage:
    py -3 New/ai/cost-balancing/build_narrowgauge_targets_2026-12-08.py
"""
from __future__ import annotations

import csv
import importlib.util
import math
import re
import sys
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
OUT = HERE / 'narrowgauge-rebalance-targets-2026-12-08.csv'
REGISTRY = HERE / 'vehicle-families.csv'
VALIDATOR = HERE / 'validate_traction_maintenance.py'

RAW_PER_GBP1900 = Decimal('2018.617')
FIXED_GBP_YR = 0.01188936
RUN_GBP_KM = 0.00005208
KM_FACTOR = 76.0917
# The duty validator reads the seven-decimal form of the fixed-charge constant.
VALID_FIXED_GBP_YR = 0.0118893

STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'
SHEET = 'narrowgauge-rebalance-2026-12-08'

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

RESEARCH = 'New/ai/cost-balancing/research-gaps-2026-12-08.md'
PRICE_ROWS = 'New/ai/cost-balancing/individual-price-rows.csv'
CAP_SOURCE = (RESEARCH + ' section 4.3; ' + PRICE_ROWS +
              ' lines 120-133; user direction 2026-12-08')
STEAM_SOURCE = (RESEARCH + ' section 4.2 (1932-33 Irish 3 ft Abstract B, '
                'steam locomotives); user direction 2026-12-08')
DIESEL_SOURCE = (RESEARCH + ' section 4.2 (1932-33 Irish 3 ft Abstract B, '
                 'locomotives) and section 4.3 (diesel prices unavailable); '
                 'user direction 2026-12-08')
CARRIAGE_SOURCE = (RESEARCH + ' section 4.2 (1932-33 Irish 3 ft Abstract B, '
                   'carriages); user direction 2026-12-08')
WAGON_SOURCE = (RESEARCH + ' section 4.2 (1932-33 Irish 3 ft Abstract B, '
                'wagons); user direction 2026-12-08')

SCOPE = {
    'steam-loco': ('narrow-gauge steam locomotive',
                   '14 steam locomotives in New/narrowgauge/*.dat'),
    'diesel-loco': ('narrow-gauge diesel locomotive',
                    '3 diesel locomotives in New/narrowgauge/*.dat'),
    'carriage': ('narrow-gauge coaching stock',
                 '34 carriages and coaching vans in New/narrowgauge/*.dat'),
    'wagon': ('narrow-gauge freight wagon',
              '14 freight wagons in New/narrowgauge/*.dat'),
}

# Capital, GBP1900, specified for this pass.
LOCO_CAPITAL = {
    'George-England': 1060, 'hunslet-quarry': 520, 'Hunslet-Alice': 625,
    'Hunslet-large-quarry': 730, 'hunslet-port': 750, 'hunslet-lilla': 940,
    'SingleFairlie': 1332, 'SingleFairlie-superheated': 1488,
    'DoubleFairlie': 2071, 'DoubleFairlie-superheated': 2313,
    'manning-wardle-2-6-2t': 1250, 'manning-wardle-2-6-2t-superheated': 1396,
    'Garrett-K1-front': 3934, 'Garrett-NGG16-front': 6700,
    'Hibberd-Planet': 2178, 'Baguely-Drewery-0-6-0': 2916, 'Funkey-Deisel': 3994,
}

CARRIAGE_CAPITAL = {
    'quarrymens-carriage-open': 85, 'quarrymens-carriage-enclosed': 105,
    'quarrymens-carriage-glazed': 120,
    'FR-Small-Birmingham-unfitted': 140, 'FR-Small-Birmingham-fitted': 150,
    'FR-Small-Birmingham-second-unfitted': 140, 'FR-Small-Birmingham-second-fitted': 150,
    'FR-Small-Birmingham-first-unfitted': 140, 'FR-Small-Birmingham-first-fitted': 150,
    'FR-Ashbury-unfitted': 180, 'FR-Ashbury-fitted': 195,
    'FR-Ashbury-first-unfitted': 180, 'FR-Ashbury-first-fitted': 195,
    'fr-sentry-brake': 89, 'FR-Goods-Brake': 95,
    'FR-bogie-unfitted': 340, 'FR-bogie-fitted': 361,
    'FR-bogie-van-unfitted': 240, 'FR-bogie-van-fitted': 255,
    'WHR-open': 380, 'WHR-composite': 380, 'WHR-brake': 380, 'WHR-buffet': 437,
    'lbr-third': 430, 'lbr-composite': 430, 'lbr-brake': 430,
    'FR-hudson-toastrack': 260,
    'FR-Barn': 750, 'FR-Barn-Brake': 750, 'FR-Barn-Buffet': 863, 'FR-Barn-Mail': 563,
    'FR-Superbarn': 1017, 'FR-Superbarn-service-coach': 1017,
    'WHR-pullman': 1170,
}

WAGON_CAPITAL = {
    'wagon-ng-bulk': 18, 'wagon-ng-long': 18, 'wagon-ng-box': 21,
    'wagon-ng-food': 23, 'wagon-ng-tanker': 24,
    'wagon-ng-bulk-bogie': 48, 'wagon-ng-long-bogie': 48,
    'wagon-ng-van-bogie': 57, 'wagon-ng-van-bogie-food': 61,
    'wagon-ng-bulk-sar': 95, 'wagon-ng-long-sar': 95, 'wagon-ng-piece-sar': 112,
    'wagon-ng-food-sar': 133, 'wagon-ng-tanker-sar': 128,
}

# Diesel maintenance envelopes and the duty and wear multiple used to decompose
# each one. The new-build price of a 1954-85 2 ft diesel is UNAVAILABLE in the
# research report, so the capital above is a user-directed estimate.
DIESEL_A = {
    'Hibberd-Planet': (155.0, 65000.0, 1.22),
    'Funkey-Deisel': (235.0, 113000.0, 1.23),
    'Baguely-Drewery-0-6-0': (215.0, 113000.0, 1.23),
}

# 1932-33 Irish 3 ft Abstract B carriage ladder, GBP1900 per passenger
# carriage-year, log-linearly interpolated.
CARRIAGE_LADDER = [(1860, 8.0), (1900, 10.0), (1932, 11.5),
                   (1964, 38.0), (1997, 75.0)]

# 1932-33 Irish 3 ft Abstract B wagon ladder, GBP1900 per traffic wagon-year.
WAGON_LADDER = {1836: 1.6, 1924: 3.2, 1966: 6.5}

# Wagon body factor on the continuous envelope: open, covered, special body.
WAGON_OPEN = {
    'wagon-ng-bulk', 'wagon-ng-long', 'wagon-ng-bulk-bogie',
    'wagon-ng-long-bogie', 'wagon-ng-bulk-sar', 'wagon-ng-long-sar',
}
WAGON_COVERED = {'wagon-ng-box', 'wagon-ng-van-bogie', 'wagon-ng-piece-sar'}

STEAM_SPLIT = (0.65, 0.35)
DIESEL_SPLIT = (0.60, 0.40)
CARRIAGE_SPLIT = (0.70, 0.30)
WAGON_SPLIT = (0.65, 0.35)
RAIL_DUTY = 40000.0

# The wear multiple applied to the running-cost ramp, by asset and year. These
# are the class points in build_ramp_targets.class_multiple.
def carriage_wear(year: int) -> float:
    if year < 1900:
        return 1.19
    if year < 1923:
        return 1.16
    if year < 1948:
        return 1.09
    if year < 1975:
        return 1.05
    if year < 1990:
        return 1.09
    return 1.04


def wagon_wear(year: int, name: str) -> float:
    if year < 1920:
        return 1.16
    if year >= 1965 and any(t in name.lower() for t in ('bulk', 'coal', 'hop')):
        return 1.11
    return 1.13

KEY_RE = re.compile(r'^\s*([A-Za-z0-9_\[\]\-]+)\s*=\s*(.*?)\s*(?:#.*)?$')
BANNED_RE = re.compile(r'\b(analogue|analogy|fleet average|spare ratio|type average)\b', re.I)
DIFFERENTIATION_RE = re.compile(
    r'\b(formula|ratio|factor|scaled|per\s+kW|per\s+t(onne)?|per\s+kg|'
    r'weight|power|nearest|median|band|interpolat|inherited|extrapolat|pro\s?rata)\b', re.I)
FAMILY_FIELDS = [
    'cost', 'fixed_cost', 'runningcost', 'initial_overhaul_cost', 'max_overhaul_cost',
    'upgrade_cost', 'max_distance_between_overhauls', 'overhauls_before_max_cost',
    'overhaul_month_tenths',
]


def rnd(x) -> int:
    """Round half up to an integer, matching dat_pass.parse_number."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def raw_of_gbp(gbp1900) -> int:
    return rnd(Decimal(str(gbp1900)) * RAW_PER_GBP1900)


def number(d: dict, key: str, default=0.0) -> float:
    """First number in a .dat field; lists take the first item."""
    text = str(d.get(key, '') or '').replace(',', ' ')
    m = re.search(r'-?\d+(?:\.\d+)?', text)
    return float(m.group(0)) if m else float(default)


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


def duty_implied(fixed: int, rc: int, mx: int, split) -> float:
    """The vehicle's annual distance implied by its applied fixed/running split."""
    mean_rc = (rc + mx) / 2.0 if mx > 0 else rc
    if mean_rc <= 0 or fixed <= 0:
        return 0.0
    return (fixed * VALID_FIXED_GBP_YR * (split[1] / split[0])) / (mean_rc * RUN_GBP_KM)


def choose_running(target: float, wear: float, fixed: int, split, duty: float):
    """Return ``(runningcost, max_running_cost, note)`` for one envelope.

    Below half a raw unit the running charge cannot be represented, so all of
    the continuous head is placed in ``fixed_cost``. Below five raw units the
    integer field cannot resolve a wear ramp and the pair is flat. Otherwise the
    mean-preserving wear ramp is used, with an adjacent-pair search if integer
    rounding breaks the duty identity.
    """
    if target < 0.5:
        return 0, 0, 'all fixed: running charge below half a raw unit'
    tol = 0.09 if rnd(target) <= 10 else 0.05

    def coherent(rc, mx):
        return abs(duty_implied(fixed, rc, mx, split) / duty - 1.0) <= tol

    if target < 5.0:
        flat = max(1, rnd(target))
        return flat, flat, 'flat below five raw units'
    rc = max(1, rnd(target * 2.0 / (1.0 + wear)))
    mx = max(rc, rnd(target * 2.0 * wear / (1.0 + wear)))
    if coherent(rc, mx):
        return rc, mx, 'wear ramp M=%.2f' % wear
    lo, hi = max(1, math.floor(target)), max(1, math.ceil(target))
    candidates = [(lo, hi), (lo, lo), (hi, hi), (lo, hi + 1),
                  (max(1, lo - 1), hi), (hi, hi + 1)]
    best = None
    for r, m in candidates:
        r, m = max(1, r), max(r, m)
        if coherent(r, m):
            key = abs((r + m) / 2.0 - target)
            if best is None or key < best[0]:
                best = (key, r, m)
    if best is None:
        raise SystemExit('no duty-coherent running pair: target %.4f duty %.0f' % (target, duty))
    return best[1], best[2], 'bracketing pair keeps the duty identity after integer rounding'


def parse_dat(path: Path) -> list[dict]:
    """Yield the field dictionaries of the ``Obj=vehicle`` sections in one .dat file."""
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

sections: list[dict] = []
for path in sorted((NEW / 'narrowgauge').glob('*.dat')):
    for fields in parse_dat(path):
        d = dict(fields)
        d['dat_file'] = path.relative_to(NEW).as_posix()
        d['year'] = int(number(d, 'intro_year', 1900))
        sections.append(d)
if len(sections) != 73:
    raise SystemExit('expected 73 narrow-gauge vehicle sections, found %d' % len(sections))

horses = [d for d in sections if (d.get('engine_type') or '').lower() == 'bio']
zeros = [d for d in sections if number(d, 'cost') == 0]
paid = [d for d in sections if number(d, 'cost') > 0]
steam = [d for d in paid if (d.get('engine_type') or '').lower() == 'steam']
diesel = [d for d in paid if (d.get('engine_type') or '').lower() == 'diesel']
wagons = [d for d in sections if d['name'] in WAGON_CAPITAL]
carriages = [d for d in sections if d['name'] in CARRIAGE_CAPITAL]
if len(horses) != 3 or len(zeros) != 5 or len(steam) != 14 or len(diesel) != 3:
    raise SystemExit('scope counts: horses=%d zeros=%d steam=%d diesel=%d'
                     % (len(horses), len(zeros), len(steam), len(diesel)))
if len(wagons) != 14 or len(carriages) != 34:
    raise SystemExit('scope counts: wagons=%d carriages=%d' % (len(wagons), len(carriages)))
if len(horses) + len(zeros) + len(steam) + len(diesel) + len(wagons) + len(carriages) != 73:
    raise SystemExit('the six scope classes do not partition all 73 sections')
if {d['name'] for d in zeros} != {
        'George-England-tender', 'Garrett-K1-middle', 'Garrett-K1-rear',
        'Garrett-NGG16-middle', 'Garrett-NGG16-rear'}:
    raise SystemExit('unexpected zero-capital section set')
if 'FR-Goods-Brake' not in {d['name'] for d in carriages}:
    raise SystemExit('FR-Goods-Brake must be in the 34-section carriage scope')

# --------------------------------------------------------------------------- rows

rows: list[dict] = []
seen: set[tuple[str, str]] = set()
values: dict[str, dict[str, int]] = {}
detail: dict[str, dict] = {}


def put(d: dict, group: str, field: str, value, grade: str, method: str,
        confidence: str, basis: str, source: str, conversion: str, anchor: str,
        anchor_years, comment: str) -> None:
    name = d['name']
    key = (name, field)
    if key in seen:
        raise SystemExit('duplicate target row %s %s' % key)
    if not basis or not source or not conversion or not comment:
        raise SystemExit('empty provenance for %s %s' % key)
    if BANNED_RE.search(basis):
        raise SystemExit('banned phrase in basis for %s %s' % key)
    if grade == 'ESTIMATE':
        if not APPROVED_BY:
            raise SystemExit('ESTIMATE row has no approved_by: %s %s' % key)
        if not DIFFERENTIATION_RE.search(basis):
            raise SystemExit('ESTIMATE row has no differentiating formula: %s %s' % key)
    seen.add(key)
    rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle',
        'field': field, 'value': str(value), 'grade': grade, 'basis': basis,
        'source': source, 'conversion': conversion, 'method': method,
        'confidence': confidence, 'anchor': anchor,
        'anchor_years': str(anchor_years) if anchor_years else '',
        'comment': comment, 'class': SCOPE[group][0], 'class_scope': SCOPE[group][1],
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    })
    values.setdefault(name, {})[field] = int(value)


def emit_capital(d: dict, group: str, price: int, basis: str, source: str) -> None:
    raw = raw_of_gbp(price)
    put(d, group, 'cost', raw, 'ESTIMATE', 'derived', 'medium', basis, source,
        CONV_CAP, 'new', d['year'], '%d GBP1900 x 2018.617 = %d raw' % (price, raw))


def emit_head(d: dict, group: str, A: float, provision: float, split, duty: float,
              wear: float, basis: str, source: str, all_fixed: bool = False):
    """Emit fixed_cost, runningcost and max_running_cost for one envelope."""
    H = A * (1.0 - provision)
    fixed = rnd((H if all_fixed else split[0] * H) / FIXED_GBP_YR)
    target_rc = ((split[1] * H) / duty) / RUN_GBP_KM if not all_fixed else 0.0
    rc, mx, note = choose_running(target_rc, wear, fixed, split, duty)
    if all_fixed:
        note = 'all fixed: running charge below half a raw unit'
    put(d, group, 'fixed_cost', fixed, 'DERIVED', 'derived', 'medium', basis, source,
        CONV_FIX, 'mid-life', d['year'],
        'H = %.4f GBP1900/year; %s x H / 0.01188936 = %d raw' %
        (H, '1.00' if all_fixed else '%.2f' % split[0], fixed))
    for field, value, anchor in (('runningcost', rc, 'mid-life'),
                                 ('max_running_cost', mx, 'end-of-life')):
        put(d, group, field, value, 'DERIVED', 'derived', 'medium', basis, source,
            CONV_RUN, anchor, d['year'],
            'target %.4f raw; %s; %d raw' % (target_rc, note, value))
    return H, target_rc, rc, mx


def emit_overhauls(d: dict, group: str, init_gbp: float, max_gbp: float,
                   mdo: int, obm: int, omt: int, basis: str, source: str) -> None:
    init_ov, max_ov = raw_of_gbp(init_gbp), raw_of_gbp(max_gbp)
    put(d, group, 'initial_overhaul_cost', init_ov, 'DERIVED', 'derived', 'medium',
        basis, source, CONV_OVH, 'new', d['year'],
        '%.4f GBP1900 x 2018.617 = %d raw' % (init_gbp, init_ov))
    put(d, group, 'max_overhaul_cost', max_ov, 'DERIVED', 'derived', 'medium',
        basis, source, CONV_OVH, 'end-of-life', d['year'],
        '%.4f GBP1900 x 2018.617 = %d raw' % (max_gbp, max_ov))
    put(d, group, 'max_distance_between_overhauls', mdo, 'DERIVED', 'derived',
        'medium', basis, source, CONV_KM, 'mid-life', d['year'], '%d tiles' % mdo)
    put(d, group, 'overhauls_before_max_cost', obm, 'DERIVED', 'derived', 'medium',
        basis, source, CONV_DIR, 'mid-life', d['year'], '%d events' % obm)
    put(d, group, 'overhaul_month_tenths', omt, 'DERIVED', 'derived', 'medium',
        basis, source, CONV_DIR, 'mid-life', d['year'], '%d tenths of a month' % omt)


# --- steam locomotives -------------------------------------------------------

for d in sorted(steam, key=lambda x: x['name']):
    name, year, weight = d['name'], d['year'], number(d, 'weight')
    if weight <= 0:
        raise SystemExit('missing weight for %s' % name)
    price = LOCO_CAPITAL[name]
    emit_capital(d, 'steam-loco', price,
                 'formula: specified 1900-GBP capital %d GBP1900; the measured '
                 '3 ft locomotive prices in section 4.3 and individual-price-rows.csv '
                 'lines 120-133 anchor the class; raw = GBP1900 x 2018.617' % price,
                 CAP_SOURCE)
    era = 0.95 if year < 1900 else (1.00 if year <= 1920 else 1.05)
    A = 105.0 * (weight / 25.0) ** 0.40 * era
    H = 0.55 * A
    basis = (
        'formula: measured 1932-33 Irish 3 ft Abstract B central 105 GBP1900 '
        'per steam locomotive-year at 25 t x (%.2f t / 25)^0.40 x era factor '
        '%.2f = A %.4f GBP1900; renewals 0.10 and works-overhaul share 0.35 of '
        'A give H = 0.55 A = %.4f; 65/35 at 40,000 km per year with M=1.26'
        % (weight, era, A, H))
    fixed = rnd(0.65 * H / FIXED_GBP_YR)
    target_rc = ((0.35 * H) / RAIL_DUTY) / RUN_GBP_KM
    rc, mx, note = choose_running(target_rc, 1.26, fixed, STEAM_SPLIT, RAIL_DUTY)
    put(d, 'steam-loco', 'fixed_cost', fixed, 'DERIVED', 'derived', 'medium', basis,
        STEAM_SOURCE, CONV_FIX, 'mid-life', year,
        '0.65 x %.4f / 0.01188936 = %d raw' % (H, fixed))
    for field, value, anchor in (('runningcost', rc, 'mid-life'),
                                 ('max_running_cost', mx, 'end-of-life')):
        put(d, 'steam-loco', field, value, 'DERIVED', 'derived', 'medium', basis,
            STEAM_SOURCE, CONV_RUN, anchor, year,
            'target %.4f raw; %s; %d raw' % (target_rc, note, value))
    ov_years = 3.75
    mean_ov = 0.35 * A * ov_years
    max_gbp = mean_ov / 0.667
    init_gbp = max_gbp / 3.0
    mdo = 1971
    obm = int(number(d, 'overhauls_before_max_cost', 4))
    omt = int(number(d, 'overhaul_month_tenths', 10))
    ov_basis = (
        'formula: works-overhaul provision 0.35 x A %.4f x 3.75 years (1,971 '
        'tiles at 40,000 km/year) = %.4f GBP1900 mean event; the 1:3 steam '
        'sigmoid gives maximum %.4f and initial %.4f GBP1900'
        % (A, mean_ov, max_gbp, init_gbp))
    emit_overhauls(d, 'steam-loco', init_gbp, max_gbp, mdo, obm, omt, ov_basis, STEAM_SOURCE)
    detail[name] = dict(group='steam-loco', year=year, duty=RAIL_DUTY, price=price,
                        A=A, H=H, rc=rc, mx=mx, wear=1.26, split=STEAM_SPLIT,
                        init=init_gbp, maxov=max_gbp, mdo=mdo)


# --- diesel locomotives ------------------------------------------------------

for d in sorted(diesel, key=lambda x: x['name']):
    name, year = d['name'], d['year']
    price = LOCO_CAPITAL[name]
    A, duty, wear = DIESEL_A[name]
    emit_capital(d, 'diesel-loco', price,
                 'formula: user-directed 1900-GBP capital %d GBP1900; no new-build '
                 'price is published for a 1954-85 2 ft diesel in section 4.3; '
                 'raw = GBP1900 x 2018.617' % price, CAP_SOURCE)
    H = 0.61 * A
    basis = (
        'formula: measured 1932-33 Irish 3 ft Abstract B locomotive envelope '
        '%.1f GBP1900 per locomotive-year; 0.39 of A is the heavy-overhaul '
        'provision, so H = 0.61 A = %.4f; 60/40 at %.0f km per year with M=%.2f'
        % (A, H, duty, wear))
    fixed = rnd(0.60 * H / FIXED_GBP_YR)
    target_rc = ((0.40 * H) / duty) / RUN_GBP_KM
    rc, mx, note = choose_running(target_rc, wear, fixed, DIESEL_SPLIT, duty)
    put(d, 'diesel-loco', 'fixed_cost', fixed, 'DERIVED', 'derived', 'medium', basis,
        DIESEL_SOURCE, CONV_FIX, 'mid-life', year,
        '0.60 x %.4f / 0.01188936 = %d raw' % (H, fixed))
    for field, value, anchor in (('runningcost', rc, 'mid-life'),
                                 ('max_running_cost', mx, 'end-of-life')):
        put(d, 'diesel-loco', field, value, 'DERIVED', 'derived', 'medium', basis,
            DIESEL_SOURCE, CONV_RUN, anchor, year,
            'target %.4f raw; %s; %d raw' % (target_rc, note, value))
    # A flat heavy overhaul: the same charge at every event, not a sigmoid from
    # an initial value to a larger maximum.
    event_gbp = 0.39 * A * 7.0
    mdo = rnd(7.0 * duty / KM_FACTOR)
    obm = int(number(d, 'overhauls_before_max_cost', 0))
    omt = int(number(d, 'overhaul_month_tenths', 8))
    ov_basis = (
        'formula: flat seven-year heavy overhaul 0.39 x A %.1f x 7 = %.4f GBP1900 '
        'at every event (%.1f per cent of the %d GBP1900 capital); the charge does '
        'not grow with event number'
        % (A, event_gbp, 100.0 * event_gbp / price, price))
    emit_overhauls(d, 'diesel-loco', event_gbp, event_gbp, mdo, obm, omt,
                   ov_basis, DIESEL_SOURCE)
    detail[name] = dict(group='diesel-loco', year=year, duty=duty, price=price,
                        A=A, H=H, rc=rc, mx=mx, wear=wear, split=DIESEL_SPLIT,
                        init=event_gbp, maxov=event_gbp, mdo=mdo)


# --- carriages and coaching vans --------------------------------------------

def carriage_factor(d: dict) -> tuple[float, str]:
    name, low, freight = d['name'], d['name'].lower(), d['freight'].lower()
    if 'brake' in low or 'mail' in low or freight == 'post':
        return 0.70, 'mail/brake van x0.70'
    if any(t in low for t in ('bogie', 'barn', 'superbarn', 'lbr-', 'whr-', 'pullman')):
        return 1.00, 'bogie stock x1.00'
    return 0.75, 'four-wheel stock x0.75'


for d in sorted(carriages, key=lambda x: x['name']):
    name, year = d['name'], d['year']
    price = CARRIAGE_CAPITAL[name]
    goods_brake = name == 'FR-Goods-Brake'
    split = WAGON_SPLIT if goods_brake else CARRIAGE_SPLIT
    group = 'carriage'
    # FR-Goods-Brake stays in the 34-section carriage scope. Its freight key is
    # Bucher, so the validator classifies it as a wagon and its duty identity
    # uses the 65/35 wagon split; that is recorded separately below.
    emit_capital(d, group, price,
                 'formula: specified 1900-GBP capital %d GBP1900 from the measured '
                 '3 ft coaching-stock prices; raw = GBP1900 x 2018.617' % price,
                 CAP_SOURCE)
    factor, factor_label = carriage_factor(d)
    ladder = interp_log(CARRIAGE_LADDER, year)
    A = ladder * factor
    if year < 1923:
        ov_share, ov_years, mdo = 0.24, 5.0, 2628
    elif year <= 1969:
        ov_share, ov_years, mdo = 0.15, 3.0, 1577
    else:
        ov_share, ov_years, mdo = 0.10, 3.0, 1577
    wear = wagon_wear(year, name) if goods_brake else carriage_wear(year)
    H = A * (1.0 - ov_share)
    basis = (
        'formula: Irish 3 ft Abstract B carriage ladder(%d) %.4f GBP1900 per '
        'carriage-year x %s = A %.4f; %s of A is the overhaul provision, so '
        'H = %.4f; %.2f/%.2f at the 40,000 km narrow-gauge duty with M=%.2f'
        % (year, ladder, factor_label, A, ('%.2f' % ov_share), H,
           split[0], split[1], wear))
    fixed = rnd(split[0] * H / FIXED_GBP_YR)
    target_rc = ((split[1] * H) / RAIL_DUTY) / RUN_GBP_KM
    if target_rc < 0.5:
        fixed = rnd(H / FIXED_GBP_YR)
    rc, mx, note = choose_running(target_rc, wear, fixed, split, RAIL_DUTY)
    if target_rc < 0.5:
        note = 'all fixed: running charge below half a raw unit'
    put(d, group, 'fixed_cost', fixed, 'DERIVED', 'derived', 'medium', basis,
        CARRIAGE_SOURCE, CONV_FIX, 'mid-life', year,
        '%.2f x %.4f / 0.01188936 = %d raw' % (split[0], H, fixed))
    for field, value, anchor in (('runningcost', rc, 'mid-life'),
                                 ('max_running_cost', mx, 'end-of-life')):
        put(d, group, field, value, 'DERIVED', 'derived', 'medium', basis,
            CARRIAGE_SOURCE, CONV_RUN, anchor, year,
            'target %.4f raw; %s; %d raw' % (target_rc, note, value))
    ann_ov = ov_share * A
    max_gbp = 2.0 * ann_ov * ov_years / 1.70
    init_gbp = 0.70 * max_gbp
    ov_basis = (
        'formula: %.2f x A %.4f x %.1f years = %.4f GBP1900 mean event; with '
        'first cost 0.70 of maximum the sigmoid mean is 0.85 x maximum, so '
        'maximum = %.4f and initial = %.4f GBP1900 over %d tiles'
        % (ov_share, A, ov_years, ann_ov * ov_years, max_gbp, init_gbp, mdo))
    emit_overhauls(d, group, init_gbp, max_gbp, mdo, 3, 4, ov_basis, CARRIAGE_SOURCE)
    detail[name] = dict(group=group, year=year, duty=RAIL_DUTY, price=price,
                        A=A, H=H, rc=rc, mx=mx, wear=wear, split=split,
                        init=init_gbp, maxov=max_gbp, mdo=mdo, factor=factor,
                        validator_group='wagon' if goods_brake else 'carriage')


# --- freight wagons ----------------------------------------------------------

for d in sorted(wagons, key=lambda x: x['name']):
    name, year = d['name'], d['year']
    price = WAGON_CAPITAL[name]
    emit_capital(d, 'wagon', price,
                 'formula: specified 1900-GBP capital %d GBP1900 for the chassis '
                 'and body; the 1901 measured narrow-gauge slate wagon price in '
                 'individual-price-rows.csv line 120 anchors open stock; raw = '
                 'GBP1900 x 2018.617' % price, CAP_SOURCE)
    if year in WAGON_LADDER:
        ladder = WAGON_LADDER[year]
    else:
        raise SystemExit('no wagon ladder rung for %s (%d)' % (name, year))
    if name in WAGON_OPEN:
        factor, factor_label = 1.00, 'open body x1.00'
    elif name in WAGON_COVERED:
        factor, factor_label = 1.10, 'covered body x1.10'
    else:
        factor, factor_label = 1.20, 'special body x1.20'
    A = ladder * factor
    H = 0.80 * A
    wear = wagon_wear(year, name)
    basis = (
        'formula: Irish 3 ft Abstract B wagon ladder(%d) %.2f GBP1900 per '
        'traffic wagon-year x %s = A %.4f; the physical driver is the wagon '
        'chassis and body, not a share of capital; head = 0.80 A = %.4f; '
        '65/35 at 40,000 km per year with M=%.2f'
        % (year, ladder, factor_label, A, H, wear))
    fixed = rnd(0.65 * H / FIXED_GBP_YR)
    target_rc = ((0.35 * H) / RAIL_DUTY) / RUN_GBP_KM
    all_fixed = target_rc < 0.5
    if all_fixed:
        fixed = rnd(H / FIXED_GBP_YR)
    rc, mx, note = choose_running(target_rc, wear, fixed, WAGON_SPLIT, RAIL_DUTY)
    if all_fixed:
        note = 'all fixed: running charge below half a raw unit'
    put(d, 'wagon', 'fixed_cost', fixed, 'DERIVED', 'derived', 'medium', basis,
        WAGON_SOURCE, CONV_FIX, 'mid-life', year,
        '%.2f x %.4f / 0.01188936 = %d raw' % (0.65 if not all_fixed else 1.00, H, fixed))
    for field, value, anchor in (('runningcost', rc, 'mid-life'),
                                 ('max_running_cost', mx, 'end-of-life')):
        put(d, 'wagon', field, value, 'DERIVED', 'derived', 'medium', basis,
            WAGON_SOURCE, CONV_RUN, anchor, year,
            'target %.4f raw; %s; %d raw' % (target_rc, note, value))
    init_gbp, max_gbp = 0.90 * A, 1.20 * A
    ov_basis = (
        'formula: wagon works event at 0.90 x A = %.4f GBP1900 first and '
        '1.20 x A = %.4f GBP1900 maximum over six years (3,154 tiles at '
        '40,000 km/year), the measured 1932-33 Irish 3 ft Abstract B wagon event'
        % (init_gbp, max_gbp))
    emit_overhauls(d, 'wagon', init_gbp, max_gbp, 3154, 2, 2, ov_basis, WAGON_SOURCE)
    detail[name] = dict(group='wagon', year=year, duty=RAIL_DUTY, price=price,
                        A=A, H=H, rc=rc, mx=mx, wear=wear, split=WAGON_SPLIT,
                        init=init_gbp, maxov=max_gbp, mdo=3154, factor=factor)


# ------------------------------------------------------------------- assertions

# 1. Every emitted section is structurally ordered.
for name, vals in values.items():
    if vals['max_running_cost'] < vals['runningcost']:
        raise SystemExit('max_running_cost < runningcost on %s' % name)
    if vals['max_overhaul_cost'] < vals['initial_overhaul_cost']:
        raise SystemExit('max_overhaul_cost < initial_overhaul_cost on %s' % name)

# 2. The duty identity of validate_traction_maintenance.py, applied in memory to
#    every emitted section whose running charge is representable. Importing the
#    validator has no side effects: its main() is behind a __main__ guard.
spec = importlib.util.spec_from_file_location('ng_vtm', VALIDATOR)
vtm = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = vtm
spec.loader.exec_module(vtm)
vtm_vehicles = [vtm.Vehicle(d['dat_file'], d['name'], dict(d)) for d in sections]
mu_files = {v.file for v in vtm_vehicles
            if v.s('waytype').lower() in ('track', 'narrowgauge_track')
            and v.n('power') > 0 and vtm.is_passenger(v)}
if mu_files:
    raise SystemExit('unexpected powered passenger narrow-gauge section: %s' % sorted(mu_files))

duty_failures = []
duty_checked = 0
for name, det in sorted(detail.items()):
    rc, mx = values[name]['runningcost'], values[name]['max_running_cost']
    if rc < 5:
        continue
    d = next(x for x in sections if x['name'] == name)
    applied = dict(d)
    applied.update({f: str(v) for f, v in values[name].items()})
    v = vtm.Vehicle(d['dat_file'], name, applied)
    c = vtm.classify(v, mu_files)
    expected = det.get('validator_group', {
        'steam-loco': 'loco-steam', 'diesel-loco': 'loco-diesel',
        'carriage': 'carriage', 'wagon': 'wagon'}[det['group']])
    if c['group'] != expected:
        duty_failures.append((name, 'group %s != %s' % (c['group'], expected)))
        continue
    if abs(c['duty'] - det['duty']) > 0.5:
        duty_failures.append((name, 'duty %.0f != %.0f' % (c['duty'], det['duty'])))
        continue
    implied = (values[name]['fixed_cost'] * vtm.FIXED_GBP_YEAR *
               (c['split'][1] / c['split'][0])) / (vtm.mean_rc(v) * vtm.RUN_GBP_KM)
    ratio = implied / c['duty']
    tol = 0.09 if rc <= 10 else 0.05
    duty_checked += 1
    if abs(ratio - 1.0) > tol:
        duty_failures.append((name, 'implied %.0f duty %.0f ratio %.4f tol %.2f'
                              % (implied, c['duty'], ratio, tol)))
    det['implied'] = implied
    det['ratio'] = ratio
if duty_failures:
    for failure in duty_failures[:20]:
        print('DUTY FAILURE', failure)
    raise SystemExit('%d duty-coherence failures' % len(duty_failures))

# 3. Simulate validate_vehicle_families.py --targets in memory. The registry is
#    read only; no shared file is written.
with REGISTRY.open(encoding='utf-8-sig', newline='') as fh:
    registry = list(csv.DictReader(fh))
tree: dict[str, dict] = {}
for path in NEW.rglob('*.dat'):
    if '.git' in path.parts:
        continue
    for fields in parse_dat(path):
        if fields.get('name'):
            tree[fields['name']] = dict(fields)
for row in rows:
    if row['base_name'] in tree:
        tree[row['base_name']][row['field']] = row['value']


def field_value(d: dict, field: str):
    text = (d.get(field, '') or '').strip()
    if not text:
        return ''
    try:
        return int(float(text))
    except ValueError:
        return text


by_name = {r['base_name']: r for r in registry}
families = defaultdict(list)
for r in registry:
    body = r.get('body', '') if r.get('waytype') == 'road' else ''
    families[(r['family'], body)].append(r['base_name'])
touched = {(by_name[n]['family'],
            by_name[n].get('body', '') if by_name[n].get('waytype') == 'road' else '')
           for n in values if n in by_name}
family_defects = []
for key, names in sorted(families.items()):
    if key not in touched or len(names) < 2:
        continue
    if all(by_name[n]['kind'] in ('hold', 'zero') for n in names if n in by_name):
        continue
    for field in FAMILY_FIELDS:
        vals = {field_value(tree[n], field) for n in names if n in tree}
        if len(vals) > 1:
            family_defects.append((key, field, sorted(vals)))
if family_defects:
    for defect in family_defects:
        print('FAMILY DEFECT', defect)
    raise SystemExit('%d asset-family defects' % len(family_defects))

# --------------------------------------------------------------------------- write

with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    w.writerows(rows)

print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
print('sections=%d (steam=%d diesel=%d carriage=%d wagon=%d); '
      'untouched horses=%d zero-capital sections=%d'
      % (len(detail), len(steam), len(diesel),
         sum(1 for x in detail.values() if x['group'] == 'carriage'),
         sum(1 for x in detail.values() if x['group'] == 'wagon'),
         len(horses), len(zeros)))
print('duty identity checked=%d failures=0; family defects=0; structural failures=0'
      % duty_checked)
print()
header = ('%-32s %-12s %5s %7s %8s %8s %8s %9s %7s %5s %10s %7s %7s %5s'
          % ('name', 'group', 'year', 'cap GBP', 'cost raw', 'A GBP', 'H GBP',
             'fixed', 'rc', 'maxrc', 'implied km', 'init ov', 'max ov', 'mdo'))
print(header)
print('-' * len(header))
for name, det in sorted(detail.items()):
    v = values[name]
    print('%-32s %-12s %5d %7d %8d %8.3f %8.3f %9d %7d %5d %10s %7d %7d %5d'
          % (name, det['group'], det['year'], det['price'], v['cost'],
             det['A'], det['H'], v['fixed_cost'], v['runningcost'],
             v['max_running_cost'],
             ('%.0f' % det['implied']) if 'implied' in det else 'n/a (rc<5)',
             v['initial_overhaul_cost'], v['max_overhaul_cost'], det['mdo']))
print('-' * len(header))
print('groups: ' + ', '.join('%s=%d sections/%d rows' %
                            (g, sum(1 for x in detail.values() if x['group'] == g),
                             sum(1 for r in rows if r['group'] == g))
                            for g in ('steam-loco', 'diesel-loco', 'carriage', 'wagon')))
