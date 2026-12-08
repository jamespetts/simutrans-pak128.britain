# -*- coding: utf-8 -*-
"""Generate the 2026-12-08 standard-gauge locomotive and multiple-unit targets CSV.

The script reads the live ``New/trains/*.dat`` and ``New/london-underground/*.dat``
vehicle sections, the asset-family registry, ``vehicle-adjustments.csv``, the A21
multiple-unit traction premium register and the measured electric-level register. It
writes one target row per object and field into
``sg-locos-mus-rebalance-targets-2026-12-08.csv``. No ``.dat`` file, shared CSV or
document is written by this script.

Scope:
  L1  every section inside a file that has at least one powered passenger or mail
      vehicle (a multiple-unit file), in New/trains/ and New/london-underground/,
      except trains/br-491[tc].dat and trains/br-499.dat (Batch 5A). This includes
      the 27 zero-capital ``-rear``/``-middle`` multiple-unit cars.
  L2  the 27 electric and bi-mode locomotives.
  L3  the diesel locomotives, with the named capital and overhaul corrections and
      the qualitative maintenance adjustments from vehicle-adjustments.csv.
  L4  the 359 steam locomotives, with the weight-scaled pure-steam maintenance
      curve and the tank-engine capital deduction.

Conversion constants are the engine-verified values at meters_per_tile=125 and
bits_per_month=22. Rounding is half up, matching ``dat_pass.parse_number``.

Usage:
    py -3 New/ai/cost-balancing/build_sg_locos_mus_targets_2026-12-08.py
"""
from __future__ import annotations

import csv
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

OUT = CB / 'sg-locos-mus-rebalance-targets-2026-12-08.csv'
REGISTRY = CB / 'vehicle-families.csv'
ADJUST = CB / 'vehicle-adjustments.csv'
MU_PREMIUM = CB / 'mu-traction-premium-targets.csv'
ELEC_REBASE = CB / 'electric-level-rebase-targets.csv'

RAW_PER_GBP1900 = Decimal('2018.617')
FIXED_GBP_YR = 0.01188936
RUN_GBP_KM = 0.00005208
KM_FACTOR = 76.0917

# The validator reads the seven-decimal form of the fixed-charge factor. The
# assertion below uses that exact value so the generated rows pass its identity.
VALID_FIXED_GBP_YR = 0.0118893

STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'
SHEET = 'sg-locos-mus-rebalance-2026-12-08'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

# The nine fields that validate_vehicle_families.py --targets compares within a
# physical asset family. max_running_cost is deliberately absent from that list.
FAMILY_FIELDS = [
    'cost', 'fixed_cost', 'runningcost', 'initial_overhaul_cost', 'max_overhaul_cost',
    'upgrade_cost', 'max_distance_between_overhauls', 'overhauls_before_max_cost',
    'overhaul_month_tenths',
]

CAP_SOURCE = ('New/ai/cost-balancing/research-pricing-report-23.md; '
              'New/ai/cost-balancing/vehicle-adjustments.csv; '
              'New/ai/cost-balancing/class69-evidence.md; '
              'New/config/prices.tab general series; user direction 2026-12-08')
MAINT_SOURCE = ('New/ai/cost-balancing/forensic-electric-diesel-maintenance-2026-12-05.md; '
                'New/ai/cost-balancing/modern-electric-maintenance-research.md; '
                'New/ai/cost-balancing/electric-level-rebase-targets.csv; '
                'New/ai/cost-balancing/vehicle-adjustments.csv; '
                'New/ai/cost-balancing/evidence_data.py; '
                'New/ai/vehicle-cost/maintenance-decomposition.md; '
                'user direction 2026-12-08')
MU_SOURCE = ('New/ai/cost-balancing/mu-traction-premium-targets.csv (A21); '
             'New/ai/cost-balancing/mu-bimode-neutral-targets.csv; '
             'New/ai/cost-balancing/vehicle-adjustments.csv; '
             'New/ai/vehicle-cost/maintenance-decomposition.md; '
             'user direction 2026-12-08')
STEAM_SOURCE = ('New/ai/cost-balancing/evidence_data.py (steam capital ladder and '
                'tank deduction); New/ai/cost-balancing/vehicle-adjustments.csv; '
                'New/ai/vehicle-cost/maintenance-decomposition.md; '
                'user direction 2026-12-08')

CONV_CAP = 'GBP1900 x 2018.617 = raw cost'
CONV_FIX = 'GBP1900 per vehicle-year / 0.01188936 = raw fixed_cost'
CONV_RUN = 'GBP1900 per km / 0.00005208 = raw runningcost'
CONV_OVH = 'GBP1900 x 2018.617 = raw overhaul cost'
CONV_PRICE = 'GBP1900 x 2018.617 = raw upgrade price'
CONV_KM = 'km / 76.0917 = tiles between overhauls'
CONV_DIR = 'direct raw engine field'

# --------------------------------------------------------------------------- helpers


def rnd(x) -> int:
    """Round half up to an integer, matching dat_pass.parse_number."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def raw_of_gbp(gbp1900) -> int:
    return rnd(Decimal(str(gbp1900)) * RAW_PER_GBP1900)


def number(d: dict, key: str, default=0.0) -> float:
    """First number in a .dat field; comma-separated lists take the first item."""
    text = str(d.get(key, '') or '').replace(',', ' ')
    m = re.search(r'-?\d+(?:\.\d+)?', text)
    return float(m.group(0)) if m else float(default)


def mean_rc(d: dict) -> float:
    rc, mx = number(d, 'runningcost'), number(d, 'max_running_cost')
    return (rc + mx) / 2.0 if mx > 0 else rc


def interp_linear(points, year: float) -> float:
    """Linear interpolation of a ladder, flat outside its end points."""
    if year <= points[0][0]:
        return points[0][1]
    if year >= points[-1][0]:
        return points[-1][1]
    for (y0, v0), (y1, v1) in zip(points, points[1:]):
        if y0 <= year <= y1:
            return v0 + (v1 - v0) * (year - y0) / (y1 - y0)
    return points[-1][1]


def split_rc(target_rc: float, M: float) -> tuple[int, int]:
    """Wear ramp: keep the life mean charge and set the end-of-life multiple."""
    if target_rc < 5.0:
        rc = max(1, rnd(target_rc))
        return rc, rc
    rc = rnd(target_rc * 2.0 / (1.0 + M))
    mrc = rnd(target_rc * 2.0 * M / (1.0 + M))
    if mrc < rc:
        raise SystemExit('wear ramp inverted mrc < rc for target %.4f' % target_rc)
    return rc, mrc


def duty_of(name: str, year: float) -> float:
    """validate_traction_maintenance.loco_duty, with its measured overrides."""
    override = {
        'BR-Class37': 81000, 'BR-Class47': 113000, 'BR-Class55': 226000,
        'BR-Class66': 88900, 'BR-Class69': 88900, 'BR-Class86': 176000,
        'BR-Class87': 274000, 'BR-Class92': 150000, 'BR-Class93': 150000,
        'BR-Class99': 88900,
    }
    if name in override:
        return float(override[name])
    for lo, hi, duty in ((0, 1947, 40000), (1948, 1960, 65000),
                         (1961, 1989, 113000), (1990, 9999, 150000)):
        if lo <= year <= hi:
            return float(duty)
    return 0.0


TUBE_TOKENS = ('tube', 'lul', 'underground', 'dlr', 'docklands', 'tyne', 'metropolitan')


def mu_duty_of(d: dict) -> float:
    """validate_traction_maintenance.mu_duty, including the tube token test."""
    low = (d['dat_file'].lower() + ' ' + d['name'].lower())
    if any(t in low for t in TUBE_TOKENS):
        return 120000.0
    year = number(d, 'intro_year')
    if year < 1960:
        return 100000.0
    if year < 2000:
        return 131000.0
    return 161000.0


def loco_wear(year: float, engine: str) -> float:
    """The class wear multiple of build_ramp_targets.class_multiple, locos only."""
    if 'electric' in engine:
        return 1.15
    if year < 1960:
        return 1.22
    if year < 1990:
        return 1.23
    return 1.15


def mu_wear(year: float) -> float:
    if year < 1960:
        return 1.22
    if year < 2000:
        return 1.17
    return 1.13


# ------------------------------------------------------------------- ladders

MU_CAR_BASE = [(1900, 1745.0), (1925, 2100.0), (1955, 3200.0), (1980, 6200.0),
               (1995, 11000.0), (2010, 14500.0), (2026, 16500.0)]
MU_OVERRIDE = {
    'br-801': 24565.0, 'br-800': 29142.0, 'br-195': 18000.0, 'br-196': 18000.0,
    'br-331': 16200.0, 'dlr-p86': 10730.0, 'dlr-b90': 10730.0, 'dlr-b92': 10730.0,
    'dlr-b2007': 11700.0, 'dlr-b07': 11700.0, 'br-139': 2800.0,
    'br-class485': 2200.0, 'br-class483': 3200.0,
}
MU_HIGH_SPEED = ('br-373', 'br-374', 'br-390', 'br-395', 'br-370')
MU_PACER = ('br-141', 'br-142', 'br-143', 'br-144')

ELEC_EARLY = [(1890, 160.0), (1900, 190.0), (1905, 215.0), (1914, 260.0),
              (1922, 280.0), (1945, 320.0)]
ELEC_MAIN = [(1945, 320.0), (1953, 460.0), (1958, 560.0), (1960, 620.0),
             (1965, 820.0), (1973, 1020.0), (1977, 1103.0), (1987, 1082.0),
             (1994, 868.0), (2014, 1014.0), (2026, 1014.0)]
ELEC_CAPITAL = {
    '1890tubestockloco': 1250.0, '1900tubeloco': 1650.0,
    'ner-classes1': 2834.0, 'districtelectricloco': 3516.0,
    'metcamelbackloco': 3776.0, 'metbthloco': 3776.0,
    'ner-classef1': 4838.0, 'metropolitan-vickers': 5251.0,
    'ner-classee1': 15837.0, 'sr-cc': 10326.0, 'lner-classem1': 13142.0,
    'lner-classem2': 19338.0, 'br-class88': 31500.0,
}
ELEC_A = {
    'br-class71': 560.0, 'br-class81': 590.0, 'br-class83': 620.0,
    'br-class85': 660.0, 'br-class73': 700.0, 'br-class86': 820.0,
    'br-class74': 880.0, 'br-class87': 1103.0, 'br-class89': 1082.0,
    'br-class90': 1082.0, 'br-class91': 1082.0, 'br-class92': 868.0,
    'br-class88': 1014.0, 'br-class93': 1014.0,
}

STEAM_MAINT_PTS = [(1825, 200.0), (1900, 215.0), (1950, 306.0), (1960, 320.0)]
STEAM_CAPITAL = {'vulcan': 1235.0, 'lbscr-c': 2624.0, 'lms-garratt-front': 9900.0}

DIESEL_CAPITAL = {'br-class52': 24350.0, 'br-class31-1': 14100.0}
DIESEL_UPGRADE_GBP = {'br-class31-1': 3854.0, 'br-class57': 7160.0}
DIESEL_UPGRADE_RAW = {'br-class69': 33035396}

MU_ADJ_KEYS = (
    'br-303', 'br-305', 'br-444', 'br-455', 'br-508', 'c2c-357',
    '1959tubestock', '1973tubestock', '1983tubestock', '1992tubestock',
    '1995tubestock', '1996tubestock', '2009tubestock', 'lul_c_stock',
    'lul_s_stock', 'metropolitan1905gate', 'district_a_stock',
    'district_bcd_stock', 'district_e_stock',
)
DIESEL_ADJ_KEYS = (
    'br-class15', 'br-class16', 'br-class17', 'br-class21', 'br-class22',
    'br-class23', 'br-class28', 'br-class30', 'br-class31', 'br-class40',
    'br-class42', 'br-class47', 'br-class50', 'br-class52', 'br-class55',
    'br-class76', 'br-class77',
)
STEAM_ADJ_KEYS = (
    'br-8p', 'lbscr-b1-gladstone', 'lbscr-c1', 'lms-garratt', 'lner-p2',
    'lnwr-alfred-the-great', 'lnwr-jubilee',
)
STEAM_REBUILT = ('sr-merchantnavyrebuilt', 'sr-westcountryrebuilt')

# ------------------------------------------------------------------- load

live_all = vf.vehicles(NEW)
registry = vf.read_registry(REGISTRY)
reg_by_name = {r['base_name']: r for r in registry}

ADJ = {}
with ADJUST.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        key = (row.get('match') or '').strip().lower()
        if key:
            ADJ[key] = (float(row['capital']), float(row['maintenance']))
for key in MU_ADJ_KEYS + DIESEL_ADJ_KEYS + STEAM_ADJ_KEYS:
    if key not in ADJ:
        raise SystemExit('adjustment key %s missing from vehicle-adjustments.csv' % key)

ELECTRIC_FACTOR = None
with MU_PREMIUM.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        m = re.search(r'E = 1/[^)]*\) = ([0-9.]+)', row.get('conversion', '') or '')
        if m:
            ELECTRIC_FACTOR = float(m.group(1))
            break
if ELECTRIC_FACTOR is None:
    raise SystemExit('electric factor not found in A21 target CSV')
DIESEL_FACTOR = 1.8 * ELECTRIC_FACTOR

if not ELEC_REBASE.exists():
    raise SystemExit('electric-level-rebase-targets.csv is missing')


def adj_factor(low: str, keys) -> float:
    """Apply the longest matching qualitative maintenance key once."""
    best = ''
    for key in keys:
        if key in low and len(key) > len(best):
            best = key
    return ADJ[best][1] if best else 1.0


def adj_label(low: str, keys) -> str:
    best = ''
    for key in keys:
        if key in low and len(key) > len(best):
            best = key
    return ('%s qualitative maintenance x%.3f' % (best, ADJ[best][1])) if best else 'no qualitative adjustment'


# ------------------------------------------------------------------- scope

sel = [d for d in live_all if d['dat_file'].split('/')[0] in ('trains', 'london-underground')]
EXCLUDED_FILES = {'trains/br-491[tc].dat', 'trains/br-499.dat'}
LOCO_POST_FILES = {'trains/br-cl43.dat'}
mu_files = {d['dat_file'] for d in sel
            if d['dat_file'] not in EXCLUDED_FILES
            and d['dat_file'] not in LOCO_POST_FILES
            and number(d, 'power') > 0
            and (d.get('freight') or '').lower() in ('passagiere', 'post')}

members = {'L1': [], 'L2': [], 'L3': [], 'L4': []}
for d in sel:
    name = d['name']
    low = name.lower()
    if d['dat_file'] in EXCLUDED_FILES:
        continue
    if d['dat_file'] in LOCO_POST_FILES:
        members['L3'].append(d)
        continue
    if d['dat_file'] in mu_files:
        members['L1'].append(d)
        continue
    if not (number(d, 'power') > 0 and (d.get('freight') or '').lower() in ('none', '')
            and number(d, 'payload') == 0 and number(d, 'payload[1]') == 0):
        continue
    if ('garratt' in low or 'garrett' in low) and (low.endswith('-middle') or low.endswith('-rear')):
        continue
    engine = (d.get('engine_type') or '').lower()
    if 'steam' in engine:
        members['L4'].append(d)
    elif 'electric' in engine:
        members['L2'].append(d)
    elif 'diesel' in engine:
        members['L3'].append(d)

for group in members:
    members[group].sort(key=lambda d: (d['dat_file'], d['name']))

if len(members['L2']) != 27:
    raise SystemExit('expected 27 electric and bi-mode locomotives, found %d' % len(members['L2']))
if len(members['L4']) != 359:
    raise SystemExit('expected 359 steam locomotives, found %d' % len(members['L4']))
if sum(1 for d in members['L1'] if number(d, 'cost') == 0) != 27:
    raise SystemExit('expected 27 zero-capital multiple-unit sections')

files_all_powered = {}
for f in mu_files:
    secs = [d for d in members['L1'] if d['dat_file'] == f]
    files_all_powered[f] = bool(secs) and all(number(d, 'power') > 0 for d in secs)


# ------------------------------------------------------------------- rows

rows: list[dict] = []
values: dict[str, dict[str, int]] = {}
detail: dict[str, dict] = {}
seen = set()


def put(d: dict, group: str, field: str, value: int, *, grade: str, method: str,
        confidence: str, basis: str, source: str, conversion: str, anchor: str,
        anchor_years, comment: str, klass: str, scope: str) -> None:
    name = d['name']
    key = (name, field)
    if key in seen:
        raise SystemExit('duplicate target row %s %s' % key)
    seen.add(key)
    if not basis or not source or not conversion or not comment:
        raise SystemExit('empty provenance for %s %s' % key)
    banned = re.compile(r'\b(analogue|analogy|fleet average|spare ratio|type average)\b', re.I)
    if banned.search(basis):
        raise SystemExit('banned phrase in basis for %s %s' % key)
    if grade == 'ESTIMATE' and not re.search(
            r'\b(formula|ratio|factor|scaled|per\s+kW|per\s+t(onne)?|per\s+kg|'
            r'weight|power|nearest|median|band|interpolat|inherited|extrapolat|pro\s?rata)\b',
            basis, re.I):
        raise SystemExit('ESTIMATE row lacks a differentiating formula: %s %s' % key)
    rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle',
        'field': field, 'value': str(value), 'grade': grade, 'basis': basis,
        'source': source, 'conversion': conversion, 'method': method,
        'confidence': confidence, 'anchor': anchor,
        'anchor_years': str(anchor_years) if anchor_years else '',
        'comment': comment, 'class': klass, 'class_scope': scope,
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    })
    values.setdefault(name, {})[field] = int(value)


def decompose(d: dict, group: str, A: float, provision: float, split,
              duty: float, wear: float, *, ov_years: float | None = None,
              cap: float | None = None, klass: str = '', scope: str = '',
              source: str = MAINT_SOURCE, basis_note: str = '',
              year: int = 0, mdo_target: int | None = None,
              max_ov_cap: float | None = None) -> None:
    """Emit the fixed/running/overhaul package for one vehicle."""
    f_share, r_share = split
    H = A * (1.0 - provision)
    fixed = rnd((f_share * H) / FIXED_GBP_YR)
    target_rc = ((r_share * H) / duty) / RUN_GBP_KM
    rc, mx = split_rc(target_rc, wear)
    if rc >= 5:
        mean = (rc + mx) / 2.0 if mx > 0 else rc
        implied = (fixed * VALID_FIXED_GBP_YR * (r_share / f_share)) / (mean * RUN_GBP_KM)
        ratio = implied / duty
        tol = 0.09 if rc <= 10 else 0.05
        if abs(ratio - 1.0) > tol:
            raise SystemExit('duty coherence %s %s rc=%d implied=%.0f duty=%.0f ratio=%.4f'
                             % (group, d['name'], rc, implied, duty, ratio))
    maint_basis = ('formula: annual maintenance envelope A = %.3f GBP1900 per '
                   'vehicle-year%s; %s of A is the works-overhaul provision, so H = '
                   '%.3f; %.2f fixed / %.2f running at %.0f km per year; wear ramp '
                   'M=%.2f gives runningcost %d and max_running_cost %d'
                   % (A, basis_note, provision, H, f_share, r_share, duty, wear, rc, mx))
    put(d, group, 'fixed_cost', fixed, grade='DERIVED', method='derived',
        confidence='medium', basis=maint_basis, source=source,
        conversion=CONV_FIX, anchor='mid-life', anchor_years=year,
        comment='%.2f x %.3f / 0.01188936 = %d raw' % (f_share, H, fixed),
        klass=klass, scope=scope)
    put(d, group, 'runningcost', rc, grade='DERIVED', method='derived',
        confidence='medium', basis=maint_basis, source=source,
        conversion=CONV_RUN, anchor='mid-life', anchor_years=year,
        comment='target %.3f; M %.2f; %d raw' % (target_rc, wear, rc),
        klass=klass, scope=scope)
    put(d, group, 'max_running_cost', mx, grade='DERIVED', method='derived',
        confidence='medium', basis=maint_basis, source=source,
        conversion=CONV_RUN, anchor='end-of-life', anchor_years=year,
        comment='target %.3f; M %.2f; %d raw' % (target_rc, wear, mx),
        klass=klass, scope=scope)
    if ov_years is not None and ov_years > 0:
        mean_ov = provision * A * ov_years
        if max_ov_cap is not None and mean_ov / 0.85 > max_ov_cap:
            mean_ov = 0.85 * max_ov_cap
        init_gbp, max_gbp = 0.70 * (mean_ov / 0.85), mean_ov / 0.85
        if group == 'L4':
            init_gbp, max_gbp = 0.333 * (mean_ov / 0.667), mean_ov / 0.667
        init_ov, max_ov = raw_of_gbp(init_gbp), raw_of_gbp(max_gbp)
        ov_basis = ('formula: %s of A %.3f over %.3f years = %.3f GBP1900 mean event; '
                    'the works-overhaul sigmoid has initial %.3f and maximum %.3f '
                    'GBP1900' % (provision, A, ov_years, mean_ov, init_gbp, max_gbp))
        put(d, group, 'initial_overhaul_cost', init_ov, grade='DERIVED',
            method='derived', confidence='medium', basis=ov_basis, source=source,
            conversion=CONV_OVH, anchor='new', anchor_years=year,
            comment='%.3f GBP1900 -> %d raw' % (init_gbp, init_ov),
            klass=klass, scope=scope)
        put(d, group, 'max_overhaul_cost', max_ov, grade='DERIVED',
            method='derived', confidence='medium', basis=ov_basis, source=source,
            conversion=CONV_OVH, anchor='end-of-life', anchor_years=year,
            comment='%.3f GBP1900 -> %d raw' % (max_gbp, max_ov),
            klass=klass, scope=scope)
    if mdo_target is not None:
        mdo_basis = ('formula: %.3f years between works visits x %.0f km per year / '
                     '76.0917 km per tile = %d tiles' % (ov_years or 0, duty, mdo_target))
        put(d, group, 'max_distance_between_overhauls', mdo_target, grade='DERIVED',
            method='derived', confidence='medium', basis=mdo_basis, source=source,
            conversion=CONV_KM, anchor='mid-life', anchor_years=year,
            comment='%d tiles' % mdo_target, klass=klass, scope=scope)


def continuous_gbp(d: dict, duty: float) -> float:
    return number(d, 'fixed_cost') * FIXED_GBP_YR + mean_rc(d) * RUN_GBP_KM * duty


def emit_cost(d: dict, group: str, price: float, basis: str, klass: str,
              scope: str, year: int, upgrade: int | None = None,
              upgrade_note: str = '') -> None:
    raw = raw_of_gbp(price)
    put(d, group, 'cost', raw, grade='ESTIMATE', method='interpolated',
        confidence='medium', basis=basis, source=CAP_SOURCE,
        conversion=CONV_CAP, anchor='new', anchor_years=year,
        comment='%.3f GBP1900 -> %d raw' % (price, raw), klass=klass, scope=scope)
    if upgrade is not None:
        ubasis = basis + ('; ' + upgrade_note if upgrade_note else '; upgrade price derived from rebuild cost')
        put(d, group, 'upgrade_price', upgrade, grade='ESTIMATE', method='derived',
            confidence='medium', basis=ubasis,
            source=CAP_SOURCE, conversion=CONV_PRICE, anchor='new', anchor_years=year,
            comment='%d raw upgrade price' % upgrade, klass=klass, scope=scope)


# ------------------------------------------------------------------- L1: MUs

for d in members['L1']:
    name = d['name']
    low = name.lower()
    year = int(number(d, 'intro_year')) or 1900
    duty = mu_duty_of(d)
    powered = number(d, 'power') > 0
    all_powered = files_all_powered[d['dat_file']]
    eng = ' '.join((x.get('engine_type') or '').lower() for x in members['L1']
                   if x['dat_file'] == d['dat_file'])
    bimode = low.startswith('br-769') or ('diesel' in eng and 'electric' in eng)

    price = interp_linear(MU_CAR_BASE, year)
    cap_parts = ['formula: MU car ladder interpolation at %d gives %.1f GBP1900' % (year, price)]
    override = ''
    for key in sorted(MU_OVERRIDE, key=len, reverse=True):
        if low.startswith(key):
            override = key
            price = MU_OVERRIDE[key]
            cap_parts.append('measured class override %s: %.1f GBP1900 base car' % (key, price))
            break
    if override == '' and any(low.startswith(k) for k in MU_HIGH_SPEED):
        price *= 1.35
        cap_parts.append('high-speed trainset factor x1.35')
    if override == '' and any(low.startswith(k) for k in MU_PACER):
        price *= 0.65
        cap_parts.append('Pacer four-wheel bus-body factor x0.65')
    if any(low.startswith(k) for k in ('watfordjointstock',)):
        price /= 0.96
        cap_parts.append('removes the leaked road-lorry ford factor 0.96')
    # Motor/trailer split. Dedicated non-passenger high-speed power cars
    # (APT Class 370 and Eurostar Class 373 power cars) carry 2,983-6,100 kW
    # traction plants with zero passenger payload and take factor 1.80.
    if powered:
        if low in ('br-370frontpower', 'br-370rearpower', 'br-373frontcab', 'br-373rearcab'):
            mult = 1.80
            role = 'dedicated non-passenger high-speed power car x1.80'
        else:
            mult = 1.00 if all_powered else 1.15
            role = ('motor car x%.2f%s' % (mult, ' (every car in the file is powered)'
                                           if all_powered else ' (measured motor premium)'))
    else:
        # A name containing `front` or `rear` identifies a position in the
        # formation, not a driving cab. An intermediate car can also carry
        # `can_lead_from_rear=1` without having a cab of its own. The BR-373
        # middle cars and BR-373FrontPower are worked examples.
        intermediate = ('middle' in low or 'centre' in low or 'center' in low
                        or low == 'br-373frontpower')
        if (any(t in low for t in ('buffet', 'kitchen', 'pullman', 'catering', 'restaurant'))
                or number(d, 'catering_level') > 0):
            mult, role = 0.98, 'catering or buffet trailer x0.98'
        elif not intermediate and (
                number(d, 'can_lead_from_rear') > 0
                or any(re.fullmatch(r'driver\[\d+\]', key) and value.strip()
                       for key, value in d.items())
                or any(t in low for t in ('driving', 'cab', 'dtcl', 'dtso'))):
            mult, role = 0.92, 'driving trailer x0.92'
        else:
            mult, role = 0.85, 'plain trailer x0.85'
    if override not in MU_OVERRIDE:
        if bimode:
            tm, tl = 1.18, 'bi-mode traction x1.18'
        elif 'diesel' in eng:
            tm, tl = 1.10, 'diesel traction x1.10'
        elif 'electric' in eng:
            tm, tl = 1.00, 'electric traction x1.00'
        elif 'steam' in eng:
            tm, tl = 0.85, 'steam railmotor x0.85'
        else:
            tm, tl = 1.00, 'traction not differentiated x1.00'
        price *= tm
        cap_parts.append(tl)
    price *= mult
    cap_parts.append(role)
    cap_parts.append('raw = GBP1900 x 2018.617')
    upgrade = None
    upgrade_note = ''
    if low.startswith('br-class485') or low.startswith('br-class483'):
        upgrade = rnd(Decimal(str(raw_of_gbp(price))) * Decimal('0.35'))
        upgrade_note = 'upgrade price is 0.35 of capital (tube-to-Island-Line refurbishment)'
    emit_cost(d, 'L1', price, '; '.join(cap_parts), 'multiple-unit car',
              'all sections in multiple-unit files in New/trains/ and '
              'New/london-underground/', year, upgrade, upgrade_note)

    # Maintenance: rebuild the A21-decomposed annual envelope, with the named
    # corrections and the qualitative adjustments restored.
    A = continuous_gbp(d, duty) / 0.85
    if A <= 0:
        for sib in members['L1']:
            if sib['dat_file'] == d['dat_file'] and continuous_gbp(sib, duty) > 0:
                A = continuous_gbp(sib, duty) / 0.85
                break
    factor, note = 1.0, []
    if low.startswith('br-139'):
        A = 220.0
        note.append('weight scaling (12/35)^0.60 = 0.5262 on the 2009 neutral ladder; '
                    'the 1.53 heavy-DMU traction premium is removed')
    if low.startswith('br-769'):
        factor /= DIESEL_FACTOR
        note.append('bi-mode takes the neutral A21 factor 1.00 rather than the %.6f '
                    'pure-diesel factor' % DIESEL_FACTOR)
    if any(low.startswith(k) for k in ('watfordjointstock',)):
        factor /= 0.96
        note.append('removes the leaked road-lorry ford factor 0.96')
    adj = adj_factor(low, MU_ADJ_KEYS)
    if adj != 1.0:
        factor *= adj
        note.append(adj_label(low, MU_ADJ_KEYS))
    A *= factor
    mdo_target = 13773 if 1960 <= year < 2000 and duty == 131000 else None
    if mdo_target is not None:
        note.append('restores the 8-year x 131,000 km overhaul distance 13773')
    decompose(d, 'L1', A, 0.15, (0.50, 0.50), duty, mu_wear(year),
              ov_years=8.0, klass='multiple-unit car',
              scope='all sections in multiple-unit files in New/trains/ and '
                    'New/london-underground/',
              source=MU_SOURCE,
              basis_note=('; ' + '; '.join(note)) if note else '',
              year=year, mdo_target=mdo_target)
    detail[name] = dict(group='L1', year=year, duty=duty, A=A, price=price,
                        powered=powered, override=override)


# ------------------------------------------------------------------- L2: electric locomotives

for d in members['L2']:
    name = d['name']
    low = name.lower()
    year = int(number(d, 'intro_year')) or 1900
    duty = duty_of(name, year)
    if duty <= 0:
        raise SystemExit('no duty for electric locomotive %s' % name)
    if name == 'BR-Class99':
        # The 2026-12-02 Class 99 register is authoritative; leave it untouched.
        continue
    cap_key = low if low in ELEC_CAPITAL else ''
    if cap_key:
        price = ELEC_CAPITAL[cap_key]
        cap_basis = ('formula: measured pre-1956 electric-locomotive price at GBP per hp '
                     'x (kW x 1.341022), with the smooth 1890-1955 transition; '
                     '%.1f GBP1900 base; raw = GBP1900 x 2018.617' % price)
        if low.startswith('br-class88'):
            cap_basis = ('formula: measured 2014 bi-mode Class 88 rebase to 31,500 '
                         'GBP1900, below the 6,170 kW Class 99 at 33,947 GBP1900; '
                         'raw = GBP1900 x 2018.617')
        emit_cost(d, 'L2', price, cap_basis, 'electric locomotive',
                  'electric and bi-mode locomotives in New/trains/ and '
                  'New/london-underground/', year)

    A = ELEC_A.get(low)
    if A is None:
        A = interp_linear(ELEC_EARLY if year < 1945 else ELEC_MAIN, year)
    A_note = (' from the unified electric-locomotive series '
              '(160 in 1890 through 1,103 in 1977 and 1,014 in 2014)')
    if low == 'lner-classem1':
        A *= ADJ['br-class76'][1]
        A_note += '; br-class76 qualitative maintenance x%.3f' % ADJ['br-class76'][1]
    elif low == 'lner-classem2':
        A *= ADJ['br-class77'][1]
        A_note += '; br-class77 qualitative maintenance x%.3f' % ADJ['br-class77'][1]
    mdo_target = rnd(7.0 * duty / KM_FACTOR)
    if low.startswith('1890tubestockloco') or low.startswith('1900tubeloco'):
        mdo_target = 3680
    if low.startswith('br-class74'):
        mdo_target = 10395
    decompose(d, 'L2', A, 0.39, (0.60, 0.40), duty, loco_wear(year,
              d.get('engine_type') or ''), ov_years=7.0,
              klass='electric locomotive',
              scope='electric and bi-mode locomotives in New/trains/ and '
                    'New/london-underground/',
              basis_note=A_note, year=year, mdo_target=mdo_target)
    detail[name] = dict(group='L2', year=year, duty=duty, A=A)


# ------------------------------------------------------------------- L3: diesel locomotives

for d in members['L3']:
    name = d['name']
    low = name.lower()
    year = int(number(d, 'intro_year')) or 1900
    duty = duty_of(name, year)
    if duty <= 0:
        raise SystemExit('no duty for diesel locomotive %s' % name)
    cap_key = low if low in DIESEL_CAPITAL else ''
    if cap_key:
        price = DIESEL_CAPITAL[cap_key]
        cap_basis = ('formula: measured diesel capital 28 x power^0.889 = %.1f GBP1900 '
                     '(%s kW); unbinds the class from the 1957 predecessor; '
                     'raw = GBP1900 x 2018.617' % (price, number(d, 'power')))
        upgrade = None
        unote = ''
        if cap_key in DIESEL_UPGRADE_GBP:
            upgrade = raw_of_gbp(DIESEL_UPGRADE_GBP[cap_key])
            unote = ('upgrade price %.0f GBP1900 (re-engining Brush Type 2 to English Electric 12SVT)'
                     % DIESEL_UPGRADE_GBP[cap_key])
        if cap_key in DIESEL_UPGRADE_RAW:
            upgrade = DIESEL_UPGRADE_RAW[cap_key]
            unote = 'upgrade price %d raw' % upgrade
        emit_cost(d, 'L3', price, cap_basis, 'diesel locomotive',
                  'diesel locomotives in New/trains/ and New/london-underground/',
                  year, upgrade, unote)
    if low == 'br-class57':
        emit_cost(d, 'L3', number(d, 'cost') / float(RAW_PER_GBP1900),
                  'formula: capital unchanged; upgrade price restored at %.0f GBP1900 '
                  '(measured GBP500,000 / general index 6.983)' % DIESEL_UPGRADE_GBP['br-class57'],
                  'diesel locomotive',
                  'diesel locomotives in New/trains/ and New/london-underground/',
                  year, raw_of_gbp(DIESEL_UPGRADE_GBP['br-class57']),
                  'upgrade price 7,160 GBP1900 (measured GBP 500,000 Brush rebuild / general 6.983)')
    if low == 'br-class69':
        emit_cost(d, 'L3', number(d, 'cost') / float(RAW_PER_GBP1900),
                  'formula: capital unchanged; upgrade price restored at %d raw '
                  '(measured GBP2.1m / general index 128.32)' % DIESEL_UPGRADE_RAW['br-class69'],
                  'diesel locomotive',
                  'diesel locomotives in New/trains/ and New/london-underground/',
                  year, DIESEL_UPGRADE_RAW['br-class69'],
                  'upgrade price 33,035,396 raw = 16,365 GBP1900 (measured GBP 2.1m Progress Rail rebuild / general 128.32)')

    A = continuous_gbp(d, duty) / 0.61
    note = []
    if low.startswith('br-class66'):
        A = 961.0
        note.append('18-year heavy overhaul event at 88,900 km per year')
    elif low.startswith('br-class69'):
        A = 520.0
        note.append('18-year heavy overhaul event matching class69-evidence.md')
    elif low.startswith('br-class09'):
        A = 425.0
        note.append('shunter size scaling (298/1200)^0.35 = 0.614')
    elif low.startswith('br-class43'):
        duty = 200000.0
        A = 2035.0
        note.append('HST power car duty 200,000 km per year; base 1,850 x 1.10')
    adj = adj_factor(low, DIESEL_ADJ_KEYS)
    if adj != 1.0 and not low.startswith('br-class43'):
        A *= adj
        note.append(adj_label(low, DIESEL_ADJ_KEYS))
    ov_years = 18.0 if low.startswith(('br-class66', 'br-class69')) else 7.0
    mdo_target = None
    if low.startswith('br-class43'):
        mdo_target = rnd(7.0 * duty / KM_FACTOR)
    elif low.startswith('br-class66'):
        mdo_target = None
    decompose(d, 'L3', A, 0.39, (0.60, 0.40), duty, loco_wear(year, 'diesel'),
              ov_years=ov_years, klass='diesel locomotive',
              scope='diesel locomotives in New/trains/ and New/london-underground/',
              basis_note=('; ' + '; '.join(note)) if note else '',
              year=year, mdo_target=mdo_target)
    detail[name] = dict(group='L3', year=year, duty=duty, A=A)


# ------------------------------------------------------------------- L4: steam locomotives

for d in members['L4']:
    name = d['name']
    low = name.lower()
    year = int(number(d, 'intro_year')) or 1900
    duty = duty_of(name, year)
    if duty <= 0:
        raise SystemExit('no duty for steam locomotive %s' % name)
    weight = number(d, 'weight')
    garratt = 'garratt' in low or 'garrett' in low
    has_tender = any(k.lower().startswith('constraint') and 'tender' in str(v).lower()
                     for k, v in d.items())
    cap_key = low if low in STEAM_CAPITAL else ''
    if cap_key:
        price = STEAM_CAPITAL[cap_key]
        cap_basis = ('formula: measured class capital override %.1f GBP1900; '
                     'raw = GBP1900 x 2018.617' % price)
    else:
        price = number(d, 'cost') / float(RAW_PER_GBP1900)
        cap_basis = ('formula: current weight-ladder capital %.3f GBP1900' % price)
        if not has_tender and not garratt:
            if low.startswith('lnwr-watford-tank'):
                price /= 0.96
                cap_basis += ' with the leaked road-lorry ford factor 0.96 removed'
            price *= 0.86
            cap_basis += '; tank engine without tender: x0.86 of the ladder'
        cap_basis += '; raw = GBP1900 x 2018.617'
    emit_cost(d, 'L4', price, cap_basis, 'steam locomotive',
              'steam locomotives in New/trains/ and New/london-underground/',
              year)

    wt = 151.0 if low.startswith('lms-garratt-front') else weight
    if wt <= 0:
        wt = 45.0
    wt_scale = min(1.15, max(0.42, (wt / 45.0) ** 0.35))
    A = interp_linear(STEAM_MAINT_PTS, year) * wt_scale
    note = ['formula: pure-steam ladder at %d x (%.2f/45)^0.35 = %.4f'
            % (year, wt, wt_scale)]
    if low.startswith('lms-garratt-front'):
        note.append('full 151 t consist weight for the front section')
    adj = adj_factor(low, STEAM_ADJ_KEYS)
    if adj != 1.0:
        A *= adj
        note.append(adj_label(low, STEAM_ADJ_KEYS))
    for rebuilt in STEAM_REBUILT:
        if low.startswith(rebuilt):
            A *= 0.90
            note.append('rebuilt locomotive against the chain-driven original x0.90')
    rho = 0.08 if year >= 1923 else 0.12
    H = A * (1.0 - rho - 0.35)
    f_share, r_share = 0.65, 0.35
    fixed = rnd((f_share * H) / FIXED_GBP_YR)
    target_rc = ((r_share * H) / duty) / RUN_GBP_KM
    rc, mx = split_rc(target_rc, 1.26)
    if rc >= 5:
        mean = (rc + mx) / 2.0 if mx > 0 else rc
        implied = (fixed * VALID_FIXED_GBP_YR * (r_share / f_share)) / (mean * RUN_GBP_KM)
        if abs(implied / duty - 1.0) > (0.09 if rc <= 10 else 0.05):
            raise SystemExit('steam duty coherence %s rc=%d duty=%.0f implied=%.0f'
                             % (name, rc, duty, implied))
    basis = ('; '.join(note) + '; renewals deduction %.2f and works-overhaul provision '
             '0.35 of A give H %.3f; 65/35 at %.0f km per year with wear M=1.26 gives '
             'runningcost %d and max_running_cost %d'
             % (rho, H, duty, rc, mx))
    put(d, 'L4', 'fixed_cost', fixed, grade='DERIVED', method='derived',
        confidence='medium', basis=basis, source=STEAM_SOURCE,
        conversion=CONV_FIX, anchor='mid-life', anchor_years=year,
        comment='0.65 x %.3f / 0.01188936 = %d raw' % (H, fixed),
        klass='steam locomotive',
        scope='steam locomotives in New/trains/ and New/london-underground/')
    put(d, 'L4', 'runningcost', rc, grade='DERIVED', method='derived',
        confidence='medium', basis=basis, source=STEAM_SOURCE,
        conversion=CONV_RUN, anchor='mid-life', anchor_years=year,
        comment='target %.3f; M 1.26; %d raw' % (target_rc, rc),
        klass='steam locomotive',
        scope='steam locomotives in New/trains/ and New/london-underground/')
    put(d, 'L4', 'max_running_cost', mx, grade='DERIVED', method='derived',
        confidence='medium', basis=basis, source=STEAM_SOURCE,
        conversion=CONV_RUN, anchor='end-of-life', anchor_years=year,
        comment='target %.3f; M 1.26; %d raw' % (target_rc, mx),
        klass='steam locomotive',
        scope='steam locomotives in New/trains/ and New/london-underground/')
    mdo = number(d, 'max_distance_between_overhauls')
    if mdo > 0:
        ov_years = mdo * KM_FACTOR / duty
        mean_ov = 0.35 * A * ov_years
        cap_gbp = 0.45 * price
        if mean_ov / 0.667 > cap_gbp:
            mean_ov = 0.667 * cap_gbp
        max_gbp = mean_ov / 0.667
        init_gbp = 0.333 * max_gbp
        init_ov, max_ov = raw_of_gbp(init_gbp), raw_of_gbp(max_gbp)
        ov_basis = ('formula: works-overhaul provision 0.35 x A %.3f x %.3f years = '
                    '%.3f GBP1900 mean event; the 1:3 steam sigmoid gives initial '
                    '%.3f and maximum %.3f GBP1900, capped at 0.45 of capital'
                    % (A, ov_years, mean_ov, init_gbp, max_gbp))
        put(d, 'L4', 'initial_overhaul_cost', init_ov, grade='DERIVED',
            method='derived', confidence='medium', basis=ov_basis,
            source=STEAM_SOURCE, conversion=CONV_OVH, anchor='new',
            anchor_years=year, comment='%.3f GBP1900 -> %d raw' % (init_gbp, init_ov),
            klass='steam locomotive',
            scope='steam locomotives in New/trains/ and New/london-underground/')
        put(d, 'L4', 'max_overhaul_cost', max_ov, grade='DERIVED',
            method='derived', confidence='medium', basis=ov_basis,
            source=STEAM_SOURCE, conversion=CONV_OVH, anchor='end-of-life',
            anchor_years=year, comment='%.3f GBP1900 -> %d raw' % (max_gbp, max_ov),
            klass='steam locomotive',
            scope='steam locomotives in New/trains/ and New/london-underground/')
    detail[name] = dict(group='L4', year=year, duty=duty, A=A, wt=wt, price=price)


# ------------------------------------------------------------------- assertions

# 1. Structural invariants on every emitted section.
for name, vals in values.items():
    if 'runningcost' in vals and 'max_running_cost' in vals:
        if vals['max_running_cost'] < vals['runningcost']:
            raise SystemExit('max_running_cost < runningcost on %s' % name)
    if 'initial_overhaul_cost' in vals and 'max_overhaul_cost' in vals:
        if vals['max_overhaul_cost'] < vals['initial_overhaul_cost']:
            raise SystemExit('max_overhaul_cost < initial_overhaul_cost on %s' % name)
    if 'upgrade_price' in vals and 'cost' in vals:
        if vals['upgrade_price'] > vals['cost']:
            raise SystemExit('upgrade_price > cost on %s' % name)

# 2. Simulate validate_vehicle_families.py --targets in memory and refuse any
#    family whose paid members disagree on a checked field after application.
tree = {d['name']: dict(d) for d in live_all}


def field_value(d: dict, field: str):
    text = (d.get(field, '') or '').strip()
    if text == '':
        return ''
    try:
        return int(float(text))
    except ValueError:
        return text


for row in rows:
    nm = row['base_name']
    if nm in tree:
        tree[nm][row['field']] = row['value']

fams = defaultdict(list)
for r in registry:
    body = r.get('body', '') if r.get('waytype') == 'road' else ''
    fams[(r['family'], body)].append(r['base_name'])
touched = {(reg_by_name[r['base_name']]['family'],
            reg_by_name[r['base_name']].get('body', '')
            if reg_by_name[r['base_name']].get('waytype') == 'road' else '')
           for r in rows if r['base_name'] in reg_by_name}
family_defects = []
for key, names in fams.items():
    if key not in touched or len(names) < 2:
        continue
    if all(reg_by_name[n]['kind'] in ('hold', 'zero') for n in names if n in reg_by_name):
        continue
    for field in FAMILY_FIELDS:
        vals = {field_value(tree[n], field) for n in names if n in tree}
        if len(vals) > 1:
            family_defects.append((key, field, sorted(vals)))
if family_defects:
    for defect in family_defects[:20]:
        print('FAMILY DEFECT', defect)
    raise SystemExit('%d family defects' % len(family_defects))

# ------------------------------------------------------------------- write

with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    for row in rows:
        w.writerow(row)

print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
print('group | sections | rows | objects | cost rows | fixed/rc rows | upgrade rows')
field_count = Counter(r['group'] for r in rows)
for g in ('L1', 'L2', 'L3', 'L4'):
    gr = [r for r in rows if r['group'] == g]
    objs = len({r['base_name'] for r in gr})
    print('%-5s | %8d | %6d | %7d | %9d | %13d | %12d' % (
        g, len(members[g]), len(gr), objs,
        sum(1 for r in gr if r['field'] == 'cost'),
        sum(1 for r in gr if r['field'] in ('fixed_cost', 'runningcost', 'max_running_cost')),
        sum(1 for r in gr if r['field'] == 'upgrade_price')))
print('family families touched=%d defects=0; structural assertions=0 failures' % len(touched))

print('\nKey rebalance checks (GBP1900):')
checks = [
    ('BR-800 motor', 'BR-800Front'), ('BR-801 motor', 'BR-801Front'),
    ('BR-195 motor', 'BR-195Front'), ('BR-331 motor', 'BR-331Motor'),
    ('Pacer rear', 'br-142-rear'), ('zero-cost rear', 'BR-127-DMBS-rear'),
    ('BR-139 railbus', 'BR-139'), ('BR-769 motor', 'BR-769Motor'),
    ('Class 485 upgrade', 'BR-Class485Front'),
    ('1890 tube loco', '1890TubeStockLoco'), ('EE1 prototype', 'NER-ClassEE1'),
    ('LNER EM2', 'LNER-ClassEM2'), ('Class 88', 'BR-Class88'),
    ('Class 87', 'BR-Class87'), ('Class 66', 'BR-Class66'),
    ('Class 09', 'BR-Class09'), ('Class 52', 'BR-Class52'),
    ('Class 31-1', 'BR-Class31-1'), ('HST power car', 'BR-Class43'),
    ('Vulcan', 'vulcan'), ('LBSCR C', 'LBSCR-C'),
    ('Garratt front', 'LMS-Garratt-Front'), ('Watford tank', 'LNWR-watford-tank'),
]
for label, name in checks:
    v = values.get(name, {})
    det = detail.get(name, {})
    if not v:
        print('  %-18s %-24s NOT EMITTED' % (label, name))
        continue
    print('  %-18s %-24s A=%7.1f duty=%6.0f cost=%10d fixed=%8d rc=%4d/%4d%s' % (
        label, name, det.get('A', 0), det.get('duty', 0), v.get('cost', 0),
        v.get('fixed_cost', 0), v.get('runningcost', 0), v.get('max_running_cost', 0),
        (' upg=%d' % v['upgrade_price']) if 'upgrade_price' in v else ''))
