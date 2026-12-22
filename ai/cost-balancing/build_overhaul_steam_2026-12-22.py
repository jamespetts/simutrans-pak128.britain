# -*- coding: utf-8 -*-
"""Generate the Track I1 steam major-overhaul target CSV (2026-12-22).

This script is ``build_overhaul_steam_2026-12-14.py`` with a new output name and date
keys, a scope read from the committed 2026-12-14 target set, an anchor on that same file
and one model change. It writes ``overhaul-steam-targets-2026-12-22.csv`` and changes no
``.dat`` file, no shared CSV and no document. Every class point, band, override, amplitude,
clamp and zero-cost rule of the 2026-12-14 generator is unchanged.

Scope: the 493 objects of ``overhaul-steam-targets-2026-12-14.csv``, being

  * 359 standard-gauge steam locomotives (waytype track, steam engine, power > 0,
    excluding the three steam railmotors that belong to the multiple-unit script);
  * 14 narrow-gauge steam locomotives (waytype narrowgauge_track, steam, power > 0);
  * 114 zero-cost tenders (waytype track or narrowgauge_track, 'tender' in name,
    power == 0, cost == 0);
  * 6 zero-cost Garratt middle/rear unpowered sections.

The live tree holds more sections than the 2026-12-14 pass covered, so the scope is the
committed target set and every object of that set must still be live.

The event being modelled is the general repair with boiler lift (the major
overhaul), not Bond Table IV's periodical repair. Measured, stated and
Bond-derived per-class miles are taken exactly from the research report and get
no seeded draw. Unmeasured classes use the orchestrator-corrected era x duty x
company model with a deterministic FNV-1a residual factor and the qualitative
reliability multipliers in vehicle-adjustments.csv.

Name-evident variants share one residual. Two objects whose names differ only by a clear
variant token of this sector (``overhaul_design_key.SECTOR_VARIANT_TOKENS['steam']``)
are variants of one design. Every member of such a group is seeded with the seed string
the 2026-12-14 generator already uses for the group's alphabetically first member; every
other object keeps the seed it had. A zero-cost tender or Garratt section carries no
residual whatever its seed.

Applied state. The applied distance, months, rung, tenths and both overhaul costs are read
from the committed 2026-12-14 target CSV and not from the live tree, so a second run made
after the targets are applied reproduces the first run exactly. The cost rescale uses no
old interval: the annual works-overhaul provision is recovered from the live
``fixed_cost`` and multiplied by the interval this run writes.

Overhaul costs are recovered from the live ``fixed_cost`` of each locomotive so
that the annual works-overhaul provision is conserved without compounding any
old capital-cap distortion. No .dat file is written by this script.

Usage:
    py -3 New/ai/cost-balancing/build_overhaul_steam_2026-12-22.py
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
from overhaul_design_key import name_variant_groups  # noqa: E402

BASE = NEW.parent
OUT = CB / 'overhaul-steam-targets-2026-12-22.csv'
ANCHOR_CSV = CB / 'overhaul-steam-targets-2026-12-14.csv'
RECOMMEND = CB / 'steam-overhaul-recommendations-2026-12-14.csv'
ADJUST = CB / 'vehicle-adjustments.csv'
REGISTRY = CB / 'vehicle-families.csv'

RAW_PER_GBP1900 = Decimal('2018.617')
FIXED_GBP_YR = 0.01188936
KM_FACTOR = 76.0917

STATUS = 'approved'
APPROVED_BY = '[USER-DIRECTION:2026-12-22] road overhaul fuel-class and calendar pass'
APPROVED_DATE = '2026-12-22'
SHEET = 'overhaul-steam-2026-12-22'
CLASS = 'steam locomotive'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

FAMILY_FIELDS = [
    'cost', 'fixed_cost', 'runningcost', 'initial_overhaul_cost', 'max_overhaul_cost',
    'upgrade_price', 'max_distance_between_overhauls', 'overhauls_before_max_cost',
    'overhaul_month_tenths',
]

RESEARCH_SOURCE = (
    'New/ai/cost-balancing/research-steam-tenders-overhauls.md sections 5-11; '
    'New/ai/cost-balancing/steam-overhaul-recommendations-2026-12-14.csv; '
    'New/ai/cost-balancing/vehicle-adjustments.csv; '
    'New/ai/time-model.md; user direction 2026-12-13'
)
COST_SOURCE = (
    'New/ai/cost-balancing/build_sg_locos_mus_targets_2026-12-08.py lines 798-857; '
    'New/ai/cost-balancing/build_narrowgauge_targets_2026-12-08.py lines 425-460; '
    'New/ai/vehicle-cost/maintenance-decomposition.md; user direction 2026-12-13'
)
AUX_SOURCE = (
    'New/ai/cost-balancing/research-steam-tenders-overhauls.md section 9; '
    'simdepot.cc; New/ai/cost-balancing/overhaul-redesign-pass-2026-12-14.md; '
    'user direction 2026-12-13'
)

CONV_KM = 'historical miles x 1.609344 = km; km / 76.0917 = game km'
CONV_MONTHS = 'direct raw engine field (game months)'
CONV_LADDER = 'direct raw engine field (escalation rungs)'
CONV_TENTHS = 'direct raw engine field (tenths of a month)'
CONV_OVH = 'GBP1900 x 2018.617 = raw overhaul cost'

SCOPE_STEAM = ('steam locomotives in New/trains/, New/london-underground/ and '
               'New/narrowgauge/ (Track I1)')
SCOPE_AUX = ('zero-cost steam tenders and Garratt middle/rear sections in '
             'New/trains/ and New/narrowgauge/ (Track I1)')

# The three steam railmotors carry freight=Passagiere and are Track I2 multiple units.
MU_NAMES = {'gwr-railmotor', 'lner-steam-railmotor-1924', 'lner-steam-railmotor-1928'}
GARRATT_NAMES = {
    'LMS-Garratt-Middle', 'LMS-Garratt-Rear',
    'Garrett-K1-middle', 'Garrett-K1-rear',
    'Garrett-NGG16-middle', 'Garrett-NGG16-rear',
}

# The nine regex-misclassified classes must go through the proper model. LNER-J94
# is the WD 0-6-0ST shunting tank, not the WD 2-8-0 freight engine, so its
# Bond-derived 80,200 miles must not be applied.
MISCLASSIFIED = {
    'LBSCR-A1', 'LBSCR-A1X', 'LBSCR-B1-Gladstone',
    'LNER-B17', 'LNER-B17-5', 'LNER-J94',
    'LSWR-K10', 'LSWR-L11', 'sdr-mineral-engine',
}

# Explicit ESTIMATE class-mile values from research section 5 (and the parent's
# corrected list). Each is a class value, not a duty average; the seeded residual
# stays inside the stated class band. Push-pull twins take their base class value.
SPECIAL_ESTIMATE_BASE = {
    'LNER-B17': 'LNER-B17', 'LNER-B17-5': 'LNER-B17-5', 'LNER-D49': 'LNER-D49',
    'LNER-P2': 'LNER-P2',
    'LMS-Stanier-Mogul': 'LMS-Stanier-Mogul', 'LMS-4F': 'LMS-4F', 'LMS-7F': 'LMS-7F',
    'LMS-Ivatt-4F': 'LMS-Ivatt-4F', 'LMS-Hughes-Crab': 'LMS-Hughes-Crab',
    'LMS-Ivatt-2P-Tank': 'LMS-Ivatt-2P-Tank',
    'LMS-Ivatt-2P-Tank-Push-Pull': 'LMS-Ivatt-2P-Tank',
    'LMS-0-4-4T': 'LMS-0-4-4T',
    'LMS-3F-Jinty': 'LMS-3F-Jinty', 'LMS-3F-Jinty-Push-Pull': 'LMS-3F-Jinty',
    'LMS-Garratt-Front': 'LMS-Garratt-Front',
    'SR-Q1': 'SR-Q1', 'sr-w-class': 'sr-w-class',
    'BR-7MT': 'BR-7MT', 'BR-8P': 'BR-8P', 'BR-9F': 'BR-9F',
    'BR-4MT-4-6-0': 'BR-4MT-4-6-0', 'BR-4MT-Tank': 'BR-4MT-Tank',
    'BR-2MT-Tank': 'BR-2MT-Tank', 'BR-2MT-Tank-Push-Pull': 'BR-2MT-Tank',
    'gwr-1600': 'gwr-1600', 'gwr-9400': 'gwr-9400',
    'GWR-PannierTank': 'GWR-PannierTank',
}

STEAM_ADJ_KEYS = (
    'br-8p', 'lbscr-b1-gladstone', 'lbscr-c1', 'lms-garratt', 'lner-p2',
    'lnwr-alfred-the-great', 'lnwr-jubilee',
)

# Explicit section-5 shunting classes whose 120-month cap and 12-tenth works
# visit are stated in the research table rather than derived from the intro year.
SHUNTING_SPECIAL = {
    'gwr-1600', 'gwr-9400', 'GWR-PannierTank',
    'LMS-3F-Jinty', 'LMS-3F-Jinty-Push-Pull',
}

# Physical twins: a push-pull variant shares the base class's works interval,
# calendar cap, duration and overhaul-cost envelope.
TWIN_TO_BASE = {
    'BR-2MT-Tank-Push-Pull': 'BR-2MT-Tank',
    'LMS-Fowler-3P-Tank-Push-Pull': 'LMS-Fowler-3P-Tank',
    'LMS-Ivatt-2P-Tank-Push-Pull': 'LMS-Ivatt-2P-Tank',
    'LMS-3F-Jinty-Push-Pull': 'LMS-3F-Jinty',
    'LMS-Stanier-3P-Tank-Push-Pull': 'LMS-Stanier-3P-Tank',
}

ERA_POINTS = [
    (1813, 0.20), (1850, 0.20), (1860, 0.22), (1875, 0.48), (1890, 0.52),
    (1900, 0.58), (1913, 0.68), (1930, 0.85), (1940, 1.00), (1955, 1.05),
]

BANNED = re.compile(r'\b(analogue|analogy|fleet average|spare ratio|type average)\b', re.I)
DIFFERENTIATION = re.compile(
    r'\b(sqrt|ratio|factor|scaled|per\s+kW|weight|power|nearest|median|band|'
    r'interpolat|inherited|extrapolat|formula|pro\s?rata)\b', re.I)


# ------------------------------------------------------------------- helpers

def rnd(x) -> int:
    """Round half up, matching dat_pass.parse_number."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def raw_of_gbp(gbp1900) -> int:
    return rnd(Decimal(str(gbp1900)) * RAW_PER_GBP1900)


def number(d: dict, key: str, default=0.0) -> float:
    text = str(d.get(key, '') or '').replace(',', ' ')
    m = re.search(r'-?\d+(?:\.\d+)?', text)
    return float(m.group(0)) if m else float(default)


def fnv1a_u(key: str) -> float:
    h = 2166136261
    for b in key.lower().encode('ascii', 'replace'):
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return ((h % 2001) - 1000) / 1000.0


def interp(points, year: float) -> float:
    if year <= points[0][0]:
        return points[0][1]
    if year >= points[-1][0]:
        return points[-1][1]
    for (y0, v0), (y1, v1) in zip(points, points[1:]):
        if y0 <= year <= y1:
            return v0 + (v1 - v0) * (year - y0) / (y1 - y0)
    return points[-1][1]


def comma(x) -> str:
    if isinstance(x, str):
        x = float(x.replace(',', ''))
    return '{:,}'.format(int(round(x)))


def has_tender(d: dict) -> bool:
    return any(k.lower().startswith('constraint') and 'tender' in str(v).lower()
               for k, v in d.items())


def duty_of(year: float, waytype: str) -> float:
    if waytype == 'narrowgauge_track':
        return 25000.0
    for lo, hi, duty in ((0, 1947, 40000), (1948, 1960, 65000),
                         (1961, 1989, 113000), (1990, 9999, 150000)):
        if lo <= year <= hi:
            return float(duty)
    return 40000.0


def duty_base(name: str, d: dict) -> tuple[str, float]:
    """Corrected era x duty x company duty base, using live engine descriptors."""
    year, power, speed = number(d, 'intro_year'), number(d, 'power'), number(d, 'speed')
    tender = has_tender(d)
    if year < 1855 or (power < 120 and year < 1860):
        return 'pioneer', 60000.0 + 200.0 * min(power, 120.0)
    if tender:
        if speed >= 140:
            return 'express tender', 110000.0
        if speed >= 120:
            return 'mixed/express tender', 100000.0
        if speed >= 100:
            return 'mixed/freight tender', 90000.0
        return 'heavy freight tender', 85000.0
    if speed >= 100:
        return 'suburban tank', 80000.0
    if power >= 250:
        return 'branch tank', 70000.0
    return 'shunting tank', 50000.0


def company_factor(company: str, year: float) -> tuple[float, str]:
    if company == 'LNER':
        return 1.00, 'LNER 1.00'
    if company == 'GWR':
        f = 1.16 if year >= 1900 else 1.05
        return f, 'GWR %.2f (%s)' % (f, 'from 1900' if year >= 1900 else 'pre-1900')
    if company in ('LMS', 'LNWR', 'MR'):
        if company == 'LMS' and year >= 1923:
            return 1.20, 'LMS 1.20 (from 1923)'
        return 1.05, '%s 1.05 (pre-1923)' % company
    if company == 'SR':
        f = 1.15 if year >= 1923 else 1.00
        return f, 'SR %.2f (%s)' % (f, 'from 1923' if year >= 1923 else 'pre-1923')
    if company == 'BR':
        return 1.05, 'BR 1.05'
    return 1.00, '%s 1.00' % (company or 'other')


def reliability(name: str, d: dict) -> tuple[float, str]:
    """1/sqrt(m) for the qualitative maintenance multiplier, clamped to [0.90, 1.10]."""
    low = (name + ' ' + d['dat_file']).lower()
    best = ''
    for key in STEAM_ADJ_KEYS:
        if key in low and len(key) > len(best):
            best = key
    if best:
        f = min(1.10, max(0.90, 1.0 / math.sqrt(ADJ[best][1])))
        return f, '%s qualitative maintenance m=%.3f x1/sqrt(m)=%.4f' % (best, ADJ[best][1], f)
    if 'compound' in low:
        return 0.92, 'compound expansion x0.92 (no maintenance multiplier on this class)'
    return 1.00, 'no qualitative maintenance multiplier'


def months_cap(year: float, role: str, waytype: str, shunter: bool,
               explicit: int | None = None) -> tuple[int, str]:
    if explicit is not None:
        return explicit, 'section-5 class value: %d months' % explicit
    if waytype == 'narrowgauge_track':
        return 120, 'narrow-gauge statutory ten-year boiler ticket'
    if year <= 1839:
        return 60, 'pioneer (intro <= 1839): 60 months, constant rebuilding'
    if shunter or role in ('shunting tank', 'pioneer'):
        return 120, 'shunting/industrial boiler examination cycle: 120 months'
    if year <= 1874:
        return 84, 'early/mid Victorian (1840-1874): 84 months'
    if year <= 1899:
        return 96, 'late Victorian (1875-1899): 96 months'
    if year <= 1919:
        return 120, 'Edwardian (1900-1919): 120 months'
    if year <= 1947:
        return 144, 'Grouping (1920-1947): 144 months'
    return 168, 'BR (1948 onward): 168 months'


def month_tenths(name: str, year: float, role: str, waytype: str, shunter: bool) -> tuple[int, str]:
    if waytype == 'narrowgauge_track':
        return 10, 'narrow-gauge steam works visit: 10 tenths of a month'
    if shunter or year <= 1859 or role in ('pioneer', 'shunting tank') or name in SHUNTING_SPECIAL:
        return 12, 'pioneer, shunting or small pre-1860 steam: 12 tenths of a month'
    return 15, 'standard-gauge main-line/mixed/freight steam: 15 tenths of a month'


# ------------------------------------------------------------------- load

live_all = [d for d in vf.vehicles(NEW) if not d['dat_file'].startswith('livery-trains/')]
live_by_name = {d['name']: d for d in live_all}

# The scope is the object set of the committed 2026-12-14 pass, and the applied state this
# generator reads comes from that same file rather than from the live tree. Reading the tree
# would make the generator depend on its own output: once the targets are applied, the
# comment that reports the previous distance and the in-memory family check would see this
# pass's own values.
ANCHOR_FIELDS = ('max_distance_between_overhauls', 'max_months_between_overhauls',
                 'overhauls_before_max_cost', 'overhaul_month_tenths',
                 'initial_overhaul_cost', 'max_overhaul_cost')
anchor_names: set[str] = set()
anchor_rows = 0
with ANCHOR_CSV.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        name = (row.get('base_name') or '').strip()
        field = (row.get('field') or '').strip()
        value = (row.get('value') or '').strip()
        if not name:
            continue
        anchor_names.add(name)
        if field not in ANCHOR_FIELDS or value == '':
            continue
        d = live_by_name.get(name)
        if d is None:
            continue
        d[field] = value
        anchor_rows += 1
gone = sorted(anchor_names - set(live_by_name))
if gone:
    raise SystemExit('objects of the 2026-12-14 target set are no longer live: %s'
                     % ', '.join(gone))
if len(anchor_names) != 493:
    raise SystemExit('expected 493 objects in the 2026-12-14 target set, found %d'
                     % len(anchor_names))

sg = [d for d in live_all
      if d['name'] in anchor_names
      and d['waytype'].lower() == 'track'
      and 'steam' in (d.get('engine_type') or '').lower()
      and number(d, 'power') > 0
      and d['name'].lower() not in MU_NAMES]
ng = [d for d in live_all
      if d['name'] in anchor_names
      and d['waytype'].lower() == 'narrowgauge_track'
      and 'steam' in (d.get('engine_type') or '').lower()
      and number(d, 'power') > 0]
tenders = [d for d in live_all
           if d['name'] in anchor_names
           and d['waytype'].lower() in ('track', 'narrowgauge_track')
           and 'tender' in d['name'].lower()
           and number(d, 'power') == 0 and number(d, 'cost') == 0]
garratts = [d for d in live_all
            if d['name'] in anchor_names and d['name'] in GARRATT_NAMES
            and number(d, 'cost') == 0]

if len(sg) != 359:
    raise SystemExit('expected 359 standard-gauge steam locomotives, found %d' % len(sg))
if len(ng) != 14:
    raise SystemExit('expected 14 narrow-gauge steam locomotives, found %d' % len(ng))
if len(tenders) != 114:
    raise SystemExit('expected 114 zero-cost tenders, found %d' % len(tenders))
if len(garratts) != 6:
    raise SystemExit('expected 6 zero-cost Garratt sections, found %d' % len(garratts))
if {d['name'] for d in garratts} != GARRATT_NAMES:
    raise SystemExit('Garratt section name mismatch')

scope = sg + ng + tenders + garratts
if len({d['name'] for d in scope}) != 493:
    raise SystemExit('scope names are not unique')

recs: dict[str, dict] = {}
with RECOMMEND.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        recs[row['name']] = row
for d in sg + ng:
    if d['name'] not in recs:
        raise SystemExit('no recommendation row for %s' % d['name'])

ADJ: dict[str, tuple[float, float]] = {}
with ADJUST.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        key = (row.get('match') or '').strip().lower()
        if key:
            ADJ[key] = (float(row['capital']), float(row['maintenance']))
for key in STEAM_ADJ_KEYS:
    if key not in ADJ:
        raise SystemExit('adjustment key %s missing' % key)

reg = vf.read_registry(REGISTRY)
reg_by_name = {r['base_name']: r for r in reg}
for d in scope:
    if d['name'] not in reg_by_name:
        raise SystemExit('unregistered scope vehicle %s' % d['name'])

old_md = {d['name']: number(d, 'max_distance_between_overhauls') for d in scope}


def own_seed(name: str) -> str:
    """The seed string the 2026-12-14 generator keys the residual on for `name`."""
    twin_base = TWIN_TO_BASE.get(name, SPECIAL_ESTIMATE_BASE.get(name, name))
    return reg_by_name[twin_base]['family']


# Name-evident variants of one design share one residual. `variant[name]` is the whole
# group, alphabetically ordered; a multi-member group is seeded with the seed string the
# 2026-12-14 generator already uses for its first member, and every other object keeps the
# seed string it had.
variant = name_variant_groups([d['name'] for d in scope], 'steam')
resid_seed = {name: own_seed(variant[name][0]) if len(variant[name]) > 1 else own_seed(name)
              for name in variant}
variant_groups = sorted({variant[name] for name in variant if len(variant[name]) > 1},
                        key=lambda group: group[0].lower())


# ------------------------------------------------------------------- rows

rows: list[dict] = []
values: dict[str, dict[str, int]] = {}
detail: dict[str, dict] = {}
seen: set[tuple[str, str]] = set()


def put(d: dict, group: str, field: str, value: int, *, grade: str, method: str,
        confidence: str, basis: str, source: str, conversion: str, anchor: str,
        anchor_years, comment: str, klass: str = CLASS, scope_text: str = SCOPE_STEAM) -> None:
    key = (d['name'], field)
    if key in seen:
        raise SystemExit('duplicate row %s %s' % key)
    seen.add(key)
    if not basis or not source or not conversion or not comment:
        raise SystemExit('empty provenance for %s %s' % key)
    if BANNED.search(basis):
        raise SystemExit('banned wording in basis for %s %s' % key)
    if field == 'max_distance_between_overhauls' and 'tiles' in comment.lower():
        raise SystemExit('comment says tiles for %s' % d['name'])
    if field == 'max_distance_between_overhauls' and 'game km' not in comment.lower():
        raise SystemExit('comment lacks game km for %s' % d['name'])
    if grade == 'ESTIMATE' and not DIFFERENTIATION.search(basis):
        raise SystemExit('ESTIMATE row lacks differentiating formula: %s %s' % key)
    rows.append({
        'dat_file': d['dat_file'], 'base_name': d['name'], 'obj': 'vehicle',
        'field': field, 'value': str(value), 'grade': grade, 'basis': basis,
        'source': source, 'conversion': conversion, 'method': method,
        'confidence': confidence, 'anchor': anchor,
        'anchor_years': str(anchor_years) if anchor_years else '2026-12-22',
        'comment': comment, 'class': klass, 'class_scope': scope_text,
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    })
    values.setdefault(d['name'], {})[field] = int(value)


# --- zero-cost tenders and Garratt middle/rear sections ---------------------

for d in tenders + garratts:
    group = 'I1-tender' if d in tenders else 'I1-garratt'
    year = int(number(d, 'intro_year')) or 1900
    basis = (
        'derived: zero-cost auxiliary section coupled to a paid locomotive; the live '
        'section carries cost=0, fixed_cost=0, runningcost=0, initial_overhaul_cost=0 '
        'and max_overhaul_cost=0, so it cannot generate a separate paid overhaul event '
        'or occupy a second depot slot in simdepot.cc; a £0.00 stop would pull the '
        'coupled paid locomotive off the line prematurely'
    )
    for field, conversion, anchor, comment in (
            ('max_distance_between_overhauls', CONV_KM, 'mid-life',
             '0 game km; zero-cost coupled section, no separate distance trigger'),
            ('max_months_between_overhauls', CONV_MONTHS, 'mid-life',
             '0 game months; zero-cost coupled section, no separate calendar trigger'),
            ('overhauls_before_max_cost', CONV_LADDER, 'mid-life',
             '0 escalation rungs; no paid overhaul on this section'),
            ('overhaul_month_tenths', CONV_TENTHS, 'mid-life',
             '0 tenths of a month; no separate works visit on this section')):
        put(d, group, field, 0, grade='DERIVED', method='derived', confidence='high',
            basis=basis, source=AUX_SOURCE, conversion=conversion, anchor=anchor,
            anchor_years=year, comment=comment,
            klass='steam tender' if group == 'I1-tender' else 'Garratt unpowered section',
            scope_text=SCOPE_AUX)


# --- steam locomotives ------------------------------------------------------

for d in sorted(sg + ng, key=lambda x: (x['dat_file'], x['name'])):
    name = d['name']
    low = name.lower()
    twin_base = TWIN_TO_BASE.get(name, SPECIAL_ESTIMATE_BASE.get(name, name))
    # A push-pull twin is the same physical asset as its base class: use the
    # base object's descriptors for every derived value, and keep d only for
    # writing the target row to this section.
    model_d = live_by_name[twin_base]
    rec = recs[twin_base]
    year = int(number(model_d, 'intro_year')) or 1900
    waytype = model_d['waytype'].lower()
    is_ng = waytype == 'narrowgauge_track'
    power = number(model_d, 'power')
    duty = duty_of(year, waytype)
    role, base = duty_base(twin_base, model_d)
    shunter = (not has_tender(model_d) and power < 250)
    rel_factor, rel_note = reliability(twin_base, model_d)
    family = reg_by_name[name]['family']
    seed_family = resid_seed[name]
    h = fnv1a_u(seed_family)
    seed = 1.0 + 0.08 * h
    company = rec['company']
    explicit_mm: int | None = None

    grade = rec['basis']
    if grade not in ('MEASURED', 'STATED', 'DERIVED', 'ESTIMATE'):
        raise SystemExit('unknown grade %s for %s' % (grade, name))

    grade_note = ''
    if name in MISCLASSIFIED:
        if grade in ('MEASURED', 'STATED', 'DERIVED'):
            grade_note = (' (recommendation grade %s and %s miles are not used: the class '
                          'was regex-misclassified and is re-derived from the corrected '
                          'model)' % (grade, comma(rec['miles'])))
        grade = 'ESTIMATE'

    if grade == 'ESTIMATE':
        if is_ng:
            base = 100000.0 if power >= 30 else 55000.0
            role = 'narrow gauge mainline' if power >= 30 else 'narrow gauge quarry'
            base_note = ('narrow-gauge %s duty base %s miles; the 120-month boiler '
                         'ticket governs the calendar' % (role, comma(base)))
            company_note = 'no company factor (narrow gauge)'
            era_note = 'no era factor (narrow gauge: mileage is a backstop)'
            source_base = base * rel_factor
            band_lo, band_hi = 0.85 * source_base, 1.15 * source_base
            miles = min(band_hi, max(band_lo, source_base * seed))
            method = 'interpolated'
            grade_note += ('; narrow gauge class band %s-%s miles, seeded factor '
                           '1+0.08*FNV-1a(%s)=%.4f' % (comma(band_lo), comma(band_hi), seed_family, seed))
        elif name in SPECIAL_ESTIMATE_BASE:
            key = SPECIAL_ESTIMATE_BASE[name]
            base = float(recs[key]['miles'])
            explicit_mm = int(recs[key]['months'])
            role = 'explicit section-5 class value'
            base_note = ('explicit section-5 class base %s miles from %s'
                         % (comma(base), key))
            company_note = 'company already inside the stated class value'
            era_note = 'era already inside the stated class value'
            source_base = base * rel_factor
            band_lo, band_hi = 0.90 * source_base, 1.10 * source_base
            miles = min(band_hi, max(band_lo, source_base * seed))
            method = 'interpolated'
            grade_note += ('; class band %s-%s miles, seeded factor '
                           '1+0.08*FNV-1a(%s)=%.4f' % (comma(band_lo), comma(band_hi), seed_family, seed))
        else:
            cf, company_note = company_factor(company, year)
            ef = interp(ERA_POINTS, year)
            if role == 'pioneer':
                base_note = ('pioneer base 60,000 + 200 x min(power,120) = %s miles '
                             'at %s kW' % (comma(base), int(power)))
            else:
                base_note = '%s duty base %s miles' % (role, comma(base))
            era_note = 'era factor %.4f at %d' % (ef, year)
            company_note = 'company factor %s' % company_note
            source_base = base * ef * cf * rel_factor
            band_lo, band_hi = 0.85 * source_base, 1.15 * source_base
            miles = min(band_hi, max(band_lo, source_base * seed))
            method = 'interpolated'
            grade_note += ('; era x duty x company band %s-%s miles, seeded factor '
                           '1+0.08*FNV-1a(%s)=%.4f' % (comma(band_lo), comma(band_hi), seed_family, seed))
        basis = ('formula: %s x %s x %s x %s; %s; ESTIMATE class band %s-%s miles; '
                 'general repair with boiler lift%s'
                 % (base_note, era_note, company_note, rel_note,
                    'seed 1+0.08*FNV-1a(%s)=%.4f' % (seed_family, seed),
                    comma(band_lo), comma(band_hi), grade_note))
        confidence = 'low'
    else:
        miles = float(rec['miles'])
        explicit_mm = int(rec['months'])
        method = 'measured' if grade in ('MEASURED', 'STATED') else 'derived'
        confidence = 'high' if grade == 'MEASURED' else 'medium'
        basis = ('%s per-class general-repair-with-boiler-lift value %s miles from '
                 'research section 5 (%s); exact value, no seeded draw%s'
                 % (grade, comma(miles), rec['note'], grade_note))

    hist_km = rnd(miles * 1.609344)
    game_km = rnd(hist_km / KM_FACTOR)
    if game_km < 200:
        raise SystemExit('game km %d < 200 for %s' % (game_km, name))

    mm, mm_note = months_cap(year, role, waytype, shunter, explicit_mm)
    omt, omt_note = month_tenths(name, year, role, waytype, shunter)
    obm = 2

    # Recover A from the live fixed_cost: fixed = 0.65 H / 0.01188936, and
    # H = A(1 - rho - 0.35) for standard gauge or H = 0.55 A for narrow gauge.
    # A push-pull twin takes the base class's live descriptors so that the pair
    # receives exactly the same overhaul cost envelope.
    cost_source_d = model_d
    fixed_raw = number(cost_source_d, 'fixed_cost')
    if fixed_raw <= 0:
        raise SystemExit('fixed_cost missing for %s' % name)
    if is_ng:
        h_denom = 0.55
        h_note = 'H = 0.55 A (narrow gauge)'
    else:
        rho = 0.08 if year >= 1923 else 0.12
        h_denom = 1.0 - rho - 0.35
        h_note = 'H = A(1 - %.2f - 0.35) = %.2f A' % (rho, h_denom)
    A = (fixed_raw * FIXED_GBP_YR / 0.65) / h_denom
    cost_raw = number(cost_source_d, 'cost')
    if cost_raw <= 0:
        raise SystemExit('cost missing for %s' % name)
    cost_gbp = cost_raw / float(RAW_PER_GBP1900)

    ov_years = min(hist_km / duty, mm / 12.0)
    mean_ov = 0.35 * A * ov_years
    max_gbp = min(mean_ov / 0.6665, 0.45 * cost_gbp)
    init_gbp = 0.333 * max_gbp
    init_raw, max_raw = raw_of_gbp(init_gbp), raw_of_gbp(max_gbp)
    if not (1 <= init_raw <= max_raw <= rnd(0.45 * cost_raw)):
        raise SystemExit('overhaul envelope failed for %s: %d %d %d'
                         % (name, init_raw, max_raw, rnd(0.45 * cost_raw)))

    for field, value, conversion, anchor, comment in (
            ('max_distance_between_overhauls', game_km, CONV_KM, 'mid-life',
             '%s historical miles = %s km = %s game km (was %s game km)'
             % (comma(miles), comma(hist_km), comma(game_km), comma(old_md[name]))),
            ('max_months_between_overhauls', mm, CONV_MONTHS, 'mid-life',
             '%d game months; %s' % (mm, mm_note)),
            ('overhauls_before_max_cost', obm, CONV_LADDER, 'mid-life',
             '%d escalation rungs; second and later overhauls cost the maximum' % obm),
            ('overhaul_month_tenths', omt, CONV_TENTHS, 'mid-life',
             '%d tenths of a month; %s' % (omt, omt_note))):
        put(d, 'I1-NG-steam' if is_ng else 'I1-SG-steam', field, value,
            grade=grade, method=method, confidence=confidence, basis=basis,
            source=RESEARCH_SOURCE, conversion=conversion, anchor=anchor,
            anchor_years=year, comment=comment)

    ov_basis = (
        'formula: annual works-overhaul provision 0.35 x A %.4f GBP1900 (recovered from '
        'live fixed_cost %s raw by %s) x %.4f years (the %s historical km at %s km per '
        'year, capped by the %d-month boiler ticket) = %.4f GBP1900 mean event; the '
        'steam sigmoid has initial 0.333 x maximum and mean 0.6665 x maximum, with '
        'maximum capped at 0.45 of the %s GBP1900 capital'
        % (A, comma(fixed_raw), h_note, ov_years, comma(hist_km), comma(duty), mm,
           mean_ov, '%.2f' % cost_gbp)
    )
    put(d, 'I1-NG-steam' if is_ng else 'I1-SG-steam', 'initial_overhaul_cost',
        init_raw, grade='DERIVED', method='derived', confidence='medium',
        basis=ov_basis, source=COST_SOURCE, conversion=CONV_OVH, anchor='new',
        anchor_years=year, comment='%.4f GBP1900 -> %s raw' % (init_gbp, comma(init_raw)))
    put(d, 'I1-NG-steam' if is_ng else 'I1-SG-steam', 'max_overhaul_cost',
        max_raw, grade='DERIVED', method='derived', confidence='medium',
        basis=ov_basis, source=COST_SOURCE, conversion=CONV_OVH,
        anchor='end-of-life', anchor_years=year,
        comment='%.4f GBP1900 -> %s raw' % (max_gbp, comma(max_raw)))

    detail[name] = dict(year=year, duty=duty, role=role, grade=grade, miles=miles,
                        hist_km=hist_km, mm=mm, omt=omt, A=A, ov_years=ov_years,
                        init=init_gbp, maxov=max_gbp, cost_gbp=cost_gbp,
                        seed=seed, rel=rel_factor)


# ------------------------------------------------------------------- checks

# Simulate validate_vehicle_families.py --targets in memory.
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
    tree[row['base_name']][row['field']] = row['value']

fams = defaultdict(list)
for r in reg:
    body = r.get('body', '') if r.get('waytype') == 'road' else ''
    fams[(r['family'], body)].append(r['base_name'])
touched = {(reg_by_name[r['base_name']]['family'],
            reg_by_name[r['base_name']].get('body', '')
            if reg_by_name[r['base_name']].get('waytype') == 'road' else '')
           for r in rows}
defects = []
for key, names in fams.items():
    if key not in touched or len(names) < 2:
        continue
    if all(reg_by_name[n]['kind'] in ('hold', 'zero') for n in names if n in reg_by_name):
        continue
    for field in FAMILY_FIELDS:
        vals = {field_value(tree[n], field) for n in names if n in tree}
        if len(vals) > 1:
            defects.append((key, field, sorted(vals)))
if defects:
    for defect in defects[:20]:
        print('FAMILY DEFECT', defect)
    raise SystemExit('%d family defects' % len(defects))

# Push-pull twins and their base class must agree exactly on every target field.
twin_map = dict(SPECIAL_ESTIMATE_BASE)
twin_map.update(TWIN_TO_BASE)
for twin, base_name in twin_map.items():
    if twin == base_name or twin not in values or base_name not in values:
        continue
    for field in FAMILY_FIELDS:
        if field in values[twin] and field in values[base_name] and \
                values[twin][field] != values[base_name][field]:
            raise SystemExit('push-pull twin %s differs from %s on %s'
                             % (twin, base_name, field))

# ------------------------------------------------------------------- write

with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    for row in rows:
        w.writerow(row)

print('wrote %d rows to %s' % (len(rows), OUT.relative_to(BASE)))
print('anchored %d applied values from %s' % (anchor_rows, ANCHOR_CSV.name))
field_count = Counter(r['group'] for r in rows)
for g in ('I1-SG-steam', 'I1-NG-steam', 'I1-tender', 'I1-garratt'):
    gr = [r for r in rows if r['group'] == g]
    print('%-14s sections=%4d rows=%5d objects=%4d' % (
        g, len({r['base_name'] for r in gr}), len(gr), len({r['base_name'] for r in gr})))
print('family families touched=%d defects=0; structural assertions=0 failures' % len(touched))

new_md = {r['base_name']: int(r['value']) for r in rows
          if r['field'] == 'max_distance_between_overhauls'}
reseeded = [group for group in variant_groups
            if any(own_seed(n) != resid_seed[n] for n in group)]
print('name-evident variant groups: %d (%d objects); %d groups whose locomotive members '
      "take the first member's seed string (a zero-cost member carries no residual)"
      % (len(variant_groups), sum(len(g) for g in variant_groups), len(reseeded)))
for group in variant_groups:
    moved = [n for n in group if own_seed(n) != resid_seed[n]]
    print('  %s -> seed %s%s' % (', '.join(group), resid_seed[group[0]],
                                 '' if not moved else ' (own seed replaced: %s)'
                                 % ', '.join(moved)))
moved_md = sorted(n for n in new_md if new_md[n] != old_md[n])
print('objects whose distance changes from the anchored 2026-12-14 value: %d %s'
      % (len(moved_md), ', '.join(moved_md)))
before = sorted({old_md[n] for n in new_md})
after = sorted({new_md[n] for n in new_md})
print('max_distance_between_overhauls distinct: before=%d (min %d, max %d) '
      'after=%d (min %d, max %d)' % (
          len(before), before[0], before[-1], len(after), after[0], after[-1]))
print('before values:', ', '.join(str(v) for v in before))
print('after values:', ', '.join(str(v) for v in after))
print('before most common:', Counter(old_md[n] for n in new_md).most_common(12))
print('after most common:', Counter(new_md.values()).most_common(12))

print('\nRepresentative worked checks:')
CHECKS = [
    'LMR-Rocket', 'PuffingBilly', 'GNR-Stirling8Foot', 'LBSCR-A1',
    'LBSCR-B1-Gladstone', 'LSWR-K10', 'GWR-Hall', 'LNER-A4',
    'LMS-Stanier-5MT', 'LMS-Stanier-7P', 'SR-MerchantNavy_4-6-2',
    'SR-Bulleid-Leader', 'BR-5MT', 'BR-7MT', 'BR-9F', 'DoubleFairlie',
    'LNER-J94', 'BR-8P', 'LMS-Garratt-Front', 'sdr-mineral-engine',
]
for name in CHECKS:
    v = values.get(name, {})
    det = detail.get(name, {})
    if not v:
        print('  %-26s NOT EMITTED' % name)
        continue
    print('  %-26s %7s old=%5d new=%5d km %6s mi %-7s mm=%3d omt=%2d '
          'A=%6.1f duty=%5.0f years=%.2f init=%8s max=%9s' % (
              name, det.get('grade'), old_md[name],
              v.get('max_distance_between_overhauls', 0),
              comma(det.get('miles', 0)), det.get('role', ''),
              v.get('max_months_between_overhauls', 0),
              v.get('overhaul_month_tenths', 0), det.get('A', 0),
              det.get('duty', 0), det.get('ov_years', 0),
              comma(v.get('initial_overhaul_cost', 0)),
              comma(v.get('max_overhaul_cost', 0))))
