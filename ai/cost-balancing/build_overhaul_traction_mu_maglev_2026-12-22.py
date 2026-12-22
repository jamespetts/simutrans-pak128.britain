# -*- coding: utf-8 -*-
"""Generate the 2026-12-22 major-overhaul targets for traction, multiple units and maglev.

This script is ``build_overhaul_traction_mu_maglev_2026-12-14.py`` with a new output name
and date keys, a scope read from the committed 2026-12-14 target set, an anchor on that
same file and one model change. It writes
``overhaul-traction-mu-maglev-targets-2026-12-22.csv`` and changes no ``.dat`` file, shared
CSV or document. Every class base, band, half-width, duty, rung, duration and stated plan
of the 2026-12-14 generator is unchanged.

Scope: the 801 objects of ``overhaul-traction-mu-maglev-targets-2026-12-14.csv``, each in
exactly one of four groups:

* L1 - 68 standard-gauge diesel, electric and bi-mode locomotives, being the
  powered non-steam, non-bio locomotives of waytype ``track`` with ``freight``
  in ``('', 'None')`` and ``payload == 0``, plus the two HST power cars in
  ``trains/br-cl43.dat``;
* L2 - the three narrow-gauge industrial diesels named in the master
  specification, in ``New/narrowgauge/``;
* L3 - 708 sections of the 181 multiple-unit files in ``New/trains/`` and
  ``New/london-underground/``. A multiple-unit file is a file with at least one
  powered passenger or mail section, plus ``trains/br-491[tc].dat`` and
  ``trains/br-499.dat``. Every section of one file receives the same overhaul
  interval, calendar interval, ramp count and duration;
* L4 - the 22 sections in the eight files of ``New/maglev/``. Every
  section of one maglev file receives the same four trigger values.

The live tree holds more sections than the 2026-12-14 pass covered, so the scope is the
committed target set and every object of that set must still be live.

The six fields written for every section are
``max_distance_between_overhauls``, ``max_months_between_overhauls``,
``overhauls_before_max_cost``, ``overhaul_month_tenths``,
``initial_overhaul_cost`` and ``max_overhaul_cost``. Capital cost, fixed cost
and running cost are not touched by this script.

A game kilometre represents 76.0917 historical kilometres. Distance targets
are ``round_half_up(historical distance / 76.0917)``. Calendar targets are
``round_half_up(12 x interval years)``. Estimated intervals use the 32-bit
FNV-1a uniform draw defined in ``New/ai/cost-balancing/overhaul-redesign-pass-2026-12-14.md``.
A stated plan returns before any draw.

Name-evident variants share one residual. Two objects whose names differ only by a clear
variant token of this sector (``overhaul_design_key.SECTOR_VARIANT_TOKENS['traction']``)
are variants of one design: the lower-cased object name for a locomotive and the
lower-cased ``.dat`` file stem for a multiple-unit or maglev section. Every member of such
a group is seeded with the seed string the 2026-12-14 generator already uses for the
group's alphabetically first member; every other object keeps the seed it had.

Applied state. The applied initial and maximum overhaul costs are read from the committed
2026-12-14 target CSV and not from the live tree, so a second run made after the targets
are applied reproduces the first run exactly. The old interval in years that the cost
rescale uses is the interval that anchored state holds: the unchanged model evaluated on
each object's own 2026-12-14 seed string, which must reproduce the anchored distance and
months. The annual provision the rescale conserves is therefore the provision the
2026-12-14 pass left, and an object whose interval does not change keeps its cost.

Usage:
    py -3 New/ai/cost-balancing/build_overhaul_traction_mu_maglev_2026-12-22.py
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

OUT = CB / 'overhaul-traction-mu-maglev-targets-2026-12-22.csv'
ANCHOR_CSV = CB / 'overhaul-traction-mu-maglev-targets-2026-12-14.csv'
ADJUST = CB / 'vehicle-adjustments.csv'
REGISTRY = CB / 'vehicle-families.csv'

KM_FACTOR = 76.0917
MONTHS_PER_YEAR = 12

STATUS = 'approved'
APPROVED_BY = '[USER-DIRECTION:2026-12-22] road overhaul fuel-class and calendar pass'
APPROVED_DATE = '2026-12-22'
SHEET = 'overhaul-traction-mu-maglev-2026-12-22'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

CONV_KM = 'historical km / 76.0917 = whole game km (round half up)'
CONV_MONTHS = '12 x interval years = whole game months (round half up)'
CONV_COUNT = 'direct count of major overhauls before the maximum event cost'
CONV_TENTHS = 'direct number of tenths of a game month of out-of-service time'
CONV_COST = 'annualised overhaul provision conserved, then GBP1900 x 2018.617 = raw cost'

LOCO_SCOPE = ('powered non-steam standard-gauge locomotives in New/trains/ '
              'and New/london-underground/')
NG_SCOPE = ('narrow-gauge industrial diesel locomotives in New/narrowgauge/')
MU_SCOPE = ('all sections in powered passenger or mail multiple-unit files in '
            'New/trains/ and New/london-underground/')
MAGLEV_SCOPE = 'maglev vehicles in New/maglev/'

LOCO_SOURCE = (
    'New/ai/cost-balancing/overhaul-redesign-pass-2026-12-14.md sections 5.1 and 6.1; '
    'Hansard HC Deb 11 March 1996 vol 273, Railways (Rolling Stock Maintenance); '
    'Railway Gazette International 1 April 1998; RAIL 27 July 2011; '
    'RAIL 4 September 2013; New/ai/cost-balancing/vehicle-adjustments.csv'
)
MU_SOURCE = (
    'New/ai/cost-balancing/overhaul-redesign-pass-2026-12-14.md sections 5.2 and 6.2; '
    'Northern Trains notice 2023/S 000-036434 (Class 158/9 C6); '
    'TfL FOI-2025-2223; TfL Finance and Policy Committee 11 March 2015; '
    'Rail Engineer 15 February 2024; Nexus 22 June 2010; '
    'New/ai/cost-balancing/vehicle-adjustments.csv'
)
MAGLEV_SOURCE = (
    'New/ai/cost-balancing/overhaul-redesign-pass-2026-12-14.md sections 5.3 and 6.3; '
    'Chinanews 29 March 2022 (Changsha frame overhaul); '
    'New/ai/vehicle-cost/maglev-costs.md'
)


# ---------------------------------------------------------------------- helpers

def rnd(x) -> int:
    """Round half up to an integer, matching dat_pass.parse_number."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def round05(x: float) -> float:
    """Round to the nearest twentieth of a year."""
    return rnd(x * 20) / 20.0


def number(d: dict, key: str, default=0.0) -> float:
    """First number in a .dat field; list-valued fields take the first item."""
    text = str(d.get(key, '') or '').replace(',', ' ')
    m = re.search(r'-?\d+(?:\.\d+)?', text)
    return float(m.group(0)) if m else float(default)


def fnv1a_u(key: str) -> float:
    """Deterministic uniform draw in [-1, +1] from lowercase 32-bit FNV-1a."""
    h = 2166136261
    for b in key.lower().encode('ascii', 'replace'):
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return ((h % 2001) - 1000) / 1000.0


ADJ: dict[str, float] = {}
with ADJUST.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        key = (row.get('match') or '').strip().lower()
        if key:
            ADJ[key] = float(row['maintenance'])


def maintenance_of(name: str) -> tuple[float, str]:
    """Return the qualitative maintenance multiplier and the matching row's key.

    The longest key in ``vehicle-adjustments.csv`` contained in the lowercase
    object name wins. An object with no matching row has multiplier 1.0.
    """
    low = name.lower()
    best = ''
    for key in ADJ:
        if key in low and len(key) > len(best):
            best = key
    return (ADJ[best], best) if best else (1.0, '')


def reliability_factor(name: str) -> tuple[float, float, str]:
    m, key = maintenance_of(name)
    return 1.0 / math.sqrt(m), m, key


def interval_from_base(base: float, band: tuple[float, float], h: float, seed: str,
                       name_for_m: str, extra: float = 1.0) -> tuple[float, str]:
    """Estimate an interval in years from a class base and a seeded draw.

    ``extra`` is a deterministic multiplier for a named reliability difference
    that is not recorded in ``vehicle-adjustments.csv``, such as the wooden
    underframe of the District A, BCD and E stocks.
    """
    u = fnv1a_u(seed)
    inv_m, m, key = reliability_factor(name_for_m)
    raw = base * extra * inv_m * (1.0 + h * u)
    years = round05(min(band[1], max(band[0], raw)))
    parts = [
        'formula: class base %.2f years' % base,
        'deterministic 32-bit FNV-1a draw on %r = %+.3f' % (seed, u),
        'half-width h=%.2f so 1 + h x u = %.4f' % (h, 1.0 + h * u),
    ]
    if extra != 1.0:
        parts.append('named reliability multiplier %.4f' % extra)
    parts.append('qualitative maintenance multiplier 1/sqrt(%.3f) = %.4f%s'
                 % (m, inv_m, (' from %s' % key) if key else ' (no adjustment row)'))
    parts.append('clamped to evidence band %.2f to %.2f years' % band)
    parts.append('rounded to the nearest 0.05 year = %.2f years' % years)
    return years, '; '.join(parts)


# ------------------------------------------------------------------- load scope

live_all = vf.vehicles(NEW)
live_by_name = {d['name']: d for d in live_all}

# The scope is the object set of the committed 2026-12-14 pass, and the applied state this
# generator reads comes from that same file rather than from the live tree. Reading the tree
# would make the generator depend on its own output: once the targets are applied, the
# annual provision the cost rescale conserves would already be this pass's own result.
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
if len(anchor_names) != 801:
    raise SystemExit('expected 801 objects in the 2026-12-14 target set, found %d'
                     % len(anchor_names))
live = [d for d in live_all
        if not d['dat_file'].startswith('livery-trains/') and d['name'] in anchor_names]

# L1: standard-gauge locomotives. Bio rail horses are excluded: they belong to
# the road-bio generator. The HST power cars carry a mail payload, so the
# generic locomotive test does not select them and they are added explicitly.
loco = [
    d for d in live
    if (d.get('waytype', '') or '').lower() == 'track'
    and number(d, 'power') > 0
    and 'steam' not in (d.get('engine_type', '') or '').lower()
    and 'bio' not in (d.get('engine_type', '') or '').lower()
    and (d.get('freight', '') or '').lower() in ('', 'none')
    and number(d, 'payload') == 0
]
loco += [d for d in live if d['dat_file'] == 'trains/br-cl43.dat'
         and d['name'] in ('BR-Class43', 'BR-Class43Rear')]

# L2: narrow-gauge industrial diesels.
NG_NAMES = ('Hibberd-Planet', 'Funkey-Deisel', 'Baguely-Drewery-0-6-0')
ng = [d for d in live if d['name'] in NG_NAMES]

# L3: multiple-unit files.
mu_folders = ('trains', 'london-underground')
sel_mu_folder = [d for d in live if d['dat_file'].split('/')[0] in mu_folders]
mu_files = {
    d['dat_file'] for d in sel_mu_folder
    if d['dat_file'] != 'trains/br-cl43.dat'
    and number(d, 'power') > 0
    and (d.get('freight', '') or '').lower() in ('passagiere', 'post')
}
mu_files |= {'trains/br-491[tc].dat', 'trains/br-499.dat'}
mu = [d for d in sel_mu_folder if d['dat_file'] in mu_files]

# L4: maglev.
maglev = [d for d in live if d['dat_file'].startswith('maglev/')]

if (len(loco), len(ng), len(mu), len(maglev)) != (68, 3, 708, 22):
    raise SystemExit('scope counts wrong: locomotives=%d narrow gauge=%d '
                     'multiple units=%d maglev=%d' %
                     (len(loco), len(ng), len(mu), len(maglev)))
if len(mu_files) != 181:
    raise SystemExit('expected 181 multiple-unit files, found %d' % len(mu_files))
scope_names = [d['name'] for d in loco + ng + mu + maglev]
if len(set(scope_names)) != 801:
    raise SystemExit('scope contains duplicate object names')

# Group every multiple-unit and maglev file so that all its sections can share
# one interval, calendar interval, ramp count and duration.
mu_by_file: dict[str, list[dict]] = defaultdict(list)
for d in mu:
    mu_by_file[d['dat_file']].append(d)
maglev_by_file: dict[str, list[dict]] = defaultdict(list)
for d in maglev:
    maglev_by_file[d['dat_file']].append(d)


# Name-evident variants of one design share one residual. `variant[name]` is the whole
# group, alphabetically ordered; a multi-member group is seeded with the seed string the
# 2026-12-14 generator already uses for its first member, and every other object keeps the
# seed string it had. Every section of one multiple-unit or maglev file must therefore
# resolve to one seed string.
loco_names = {d['name'] for d in loco + ng}


def own_seed(d: dict) -> str:
    """The seed string the 2026-12-14 generator keys the residual on for this section."""
    if d['name'] in loco_names:
        return d['name'].lower()
    return Path(d['dat_file']).stem.lower()


variant = name_variant_groups([d['name'] for d in loco + ng + mu + maglev], 'traction')
resid_seed_of = {name: own_seed(live_by_name[variant[name][0]])
                 if len(variant[name]) > 1 else own_seed(live_by_name[name])
                 for name in variant}
variant_groups = sorted({variant[name] for name in variant if len(variant[name]) > 1},
                        key=lambda group: group[0].lower())
file_seed_of: dict[str, str] = {}
for _file, _secs in list(mu_by_file.items()) + list(maglev_by_file.items()):
    _seeds = {resid_seed_of[s['name']] for s in _secs}
    if len(_seeds) != 1:
        raise SystemExit('file %s holds sections of more than one design: %s'
                         % (_file, sorted(_seeds)))
    file_seed_of[_file] = _seeds.pop()


# --------------------------------------------------------------- loco plans

def stated(years: float, km: int, months: int, obm: int, omt: int,
           duty: int, basis: str) -> dict:
    return dict(years=years, km=km, months=months, obm=obm, omt=omt, duty=duty,
                grade='STATED', basis=basis, time_based=True)



MEASURED_LOCOS = {
    'BR-Class47': stated(
        7.0, 10395, 84, 3, 15, 113000,
        'STATED: EWS described a seven-year equivalent major works event for the '
        'Class 47 in Railway Gazette International, 1 April 1998; the measured '
        '113,000 km a year duty is from Calder TRB Supplementary Report 180 (1977).'),
    'BR-Class52': stated(
        4.5, 6683, 54, 3, 15, 113000,
        'STATED: the Western Locomotive Association records a complete overhaul '
        'every 4 to 5 years; 4.5 years is the midpoint. Duty from the measured '
        '1961 to 1989 rung.'),
    'BR-Class55': stated(
        5.0, 14851, 60, 3, 15, 226000,
        'STATED: the English Electric service contract of 1961 to 1966 exchanged '
        'engines at five-year intervals; the 226,000 km a year duty is measured.'),
    'BR-Class60': stated(
        9.0, 10515, 108, 2, 15, 88900,
        'STATED: RAIL, 4 September 2013, gives 20,000 hours as the cut-off for a '
        'Class 60 overhaul; at the Class 66 freight duty that is 9.0 years and '
        '800,100 km, band 7 to 11 years.'),
    'BR-Class66': stated(
        18.0, 21027, 216, 1, 10, 88900,
        'STATED: Railway Gazette International, 1 April 1998, gives a 1,600,000 km '
        'major rebuild and an 18-year life at 88,900 km a year.'),
    'BR-Class69': stated(
        18.0, 21027, 216, 1, 10, 88900,
        'STATED: the Class 69 inherits the measured 1,600,000 km and 18-year '
        'rebuild cycle of the Class 66 family.'),
    'BR-Class99': stated(
        18.0, 21027, 216, 1, 10, 88900,
        'STATED: the Class 99 inherits the measured 1,600,000 km and 18-year '
        'rebuild cycle of the Class 66 family.'),
}
for _name in ('BR-Class43', 'BR-Class43Rear'):
    MEASURED_LOCOS[_name] = stated(
        2.5, 6571, 30, 4, 10, 200000,
        'STATED: RAIL, 27 July 2011, gives a Level 5 heavy maintenance event at '
        '2.5 years and up to one month for a Class 43 power car. The two power '
        'cars of one HST take the same value.')

# Estimated locomotive classes: name groups, class base, band, half-width,
# duty, ramp count, duration tenths and an optional source note.
EARLY_ELECTRIC = (
    '1890TubeStockLoco', '1900TubeLoco', 'DistrictElectricLoco', 'NER-ClassES1',
    'MetCamelbackLoco', 'MetBTHLoco', 'NER-ClassEF1', 'Metropolitan-Vickers',
    'NER-ClassEE1', 'LNER-ClassEM1', 'LNER-ClassEM2', 'SR-CC',
)
EXPERIMENTAL_DIESEL = ('LMS-10000', 'BR-Class10800', 'SR-1-Co-Co-1')
PILOT_DIESEL = ('BR-Class15', 'BR-Class16', 'BR-Class17', 'BR-Class21', 'BR-Class30')
TYPE_123_DIESEL = (
    'BR-Class20', 'BR-Class24', 'BR-Class25', 'BR-Class26', 'BR-Class27',
    'BR-Class28', 'BR-Class29', 'BR-Class31-1', 'BR-Class33', 'BR-Class35',
)
TYPE_4_DIESEL = (
    'BR-Class40', 'BR-Class41', 'BR-Class42', 'BR-Class45', 'BR-Class50',
    'BR-Class62', 'BR-Class28-2',
)
AC_ELECTRIC = (
    'BR-Class81', 'BR-Class83', 'BR-Class85', 'BR-Class86', 'BR-Class87',
    'BR-Class89', 'BR-Class90', 'BR-Class91', 'BR-Class92',
)
FREIGHT_DIESEL = ('BR-Class56', 'BR-Class57', 'BR-Class58')
MODERN_DIESEL = ('BR-Class67', 'BR-Class68', 'BR-Class88', 'BR-Class93')


def loco_plan(name: str, year: int, seed: str) -> dict:
    """Return the interval plan of one locomotive object keyed on the seed string `seed`."""
    if name in MEASURED_LOCOS:
        return MEASURED_LOCOS[name]

    grade = 'ESTIMATE'
    if name in EARLY_ELECTRIC:
        years, formula = interval_from_base(
            8.0, (6.0, 10.0), 0.10, seed, name)
        duty = 65000 if name == 'LNER-ClassEM2' else 40000
        return dict(years=years, duty=duty, obm=3, omt=12, grade=grade,
                    basis='ESTIMATE: early direct-current traction with commutator '
                    'motors; no per-class works interval was found; ' + formula,
                    time_based=True)
    if name in EXPERIMENTAL_DIESEL:
        years, formula = interval_from_base(
            7.0, (5.0, 8.5), 0.10, seed, name)
        duty = 40000 if year <= 1947 else 65000
        return dict(years=years, duty=duty, obm=2, omt=15, grade=grade,
                    basis='ESTIMATE: one-off experimental transmission with a short '
                    'life; no per-class works interval was found; ' + formula,
                    time_based=True)
    if name == 'BR-Class71':
        years, formula = interval_from_base(
            8.5, (7.0, 10.0), 0.08, seed, name)
        return dict(years=years, duty=65000, obm=3, omt=12, grade=grade,
                    basis='ESTIMATE: Southern 750 V DC booster electric; ' + formula,
                    time_based=True)
    if name in ('BR-Class73', 'BR-Class74'):
        years, formula = interval_from_base(
            9.0, (7.5, 10.5), 0.08, seed, name)
        return dict(years=years, duty=113000, obm=2, omt=12, grade=grade,
                    basis='ESTIMATE: electro-diesel, heavy works event below the '
                    '11-year alternating-current ladder rung; ' + formula,
                    time_based=True)
    if name in AC_ELECTRIC:
        years, formula = interval_from_base(
            11.0, (9.0, 13.0), 0.08, seed, name)
        duty = {
            'BR-Class81': 95000, 'BR-Class83': 95000, 'BR-Class85': 135000,
            'BR-Class86': 176000, 'BR-Class87': 274000, 'BR-Class89': 180000,
            'BR-Class90': 190000, 'BR-Class91': 250000, 'BR-Class92': 113000,
        }[name]
        return dict(years=years, duty=duty, obm=2, omt=12, grade=grade,
                    basis='ESTIMATE: the 11-year heaviest rung of the Hansard '
                    'West Coast ladder is a fleet regime, not a per-class '
                    'measurement, so a seeded factor separates the classes; '
                    + formula,
                    time_based=True)
    if name in PILOT_DIESEL:
        years, formula = interval_from_base(
            7.0, (5.5, 8.5), 0.08, seed, name)
        duty = 79000 if name == 'BR-Class17' else 46000
        return dict(years=years, duty=duty, obm=3, omt=15, grade=grade,
                    basis='ESTIMATE: unreliable Pilot Scheme diesel with a '
                    'shortened heavy-works cycle; ' + formula, time_based=True)
    if name == 'BR-Class37':
        years, formula = interval_from_base(
            11.0, (9.0, 13.0), 0.06, seed, name)
        return dict(years=years, duty=81000, obm=2, omt=15, grade=grade,
                    basis='ESTIMATE: heavy general overhaul at Crewe is recorded '
                    'but its interval is not published, so the 11-year ladder '
                    'rung is used; ' + formula, time_based=True)
    if name in TYPE_123_DIESEL:
        base = 8.0 if name == 'BR-Class28' else 9.0
        years, formula = interval_from_base(
            base, (7.5, 11.0), 0.08, seed, name)
        duty = 79000 if name in ('BR-Class25', 'BR-Class27', 'BR-Class29',
                                 'BR-Class31-1', 'BR-Class35') else 46000
        return dict(years=years, duty=duty, obm=2, omt=12, grade=grade,
                    basis='ESTIMATE: lower-power mixed-traffic Type 1 to 3 diesel; '
                    'the 8-year base for Class 28 records its engine matter; '
                    + formula, time_based=True)
    if name in TYPE_4_DIESEL:
        base = 10.0 if name in ('BR-Class40', 'BR-Class50') else (
            8.0 if name == 'BR-Class42' else 9.5)
        years, formula = interval_from_base(
            base, (7.5, 11.5), 0.08, seed, name)
        duty = 113000 if name in ('BR-Class50', 'BR-Class62',
                                  'BR-Class28-2') else 65000
        omt = 15 if name in ('BR-Class42', 'BR-Class50') else 12
        return dict(years=years, duty=duty, obm=2, omt=omt, grade=grade,
                    basis='ESTIMATE: Type 4 heavy general overhaul; 10 years for '
                    'the solid Class 40 and Class 50, 8 for the hydraulic '
                    'Class 42, 9.5 otherwise; ' + formula, time_based=True)
    if name in FREIGHT_DIESEL:
        base, band = {
            'BR-Class56': (7.0, (6.0, 8.5)),
            'BR-Class57': (7.0, (6.0, 8.0)),
            'BR-Class58': (9.0, (7.5, 10.5)),
        }[name]
        years, formula = interval_from_base(base, band, 0.07, seed, name)
        duty = 130000 if name == 'BR-Class57' else 113000
        obm, omt = (3, 15) if name == 'BR-Class56' else (
            (3, 12) if name == 'BR-Class57' else (2, 12))
        return dict(years=years, duty=duty, obm=obm, omt=omt, grade=grade,
                    basis='ESTIMATE: heavy freight or rebuilt Class 47 regime; '
                    + formula, time_based=True)
    if name in MODERN_DIESEL or name == 'BR-Class70':
        band_km = ((1400000.0, 1800000.0) if name == 'BR-Class70'
                   else (1350000.0, 1850000.0))
        h = 0.06 if name == 'BR-Class70' else 0.08
        u = fnv1a_u(seed)
        inv_m, m, key = reliability_factor(name)
        raw = 1600000.0 * inv_m * (1.0 + h * u)
        km = float(rnd(min(band_km[1], max(band_km[0], raw)) / 1000.0) * 1000)
        duty = 88900 if name == 'BR-Class70' else 150000
        years = km / duty
        basis = (
            'ESTIMATE: modern condition-based component-exchange regime; '
            'formula: base 1,600,000 km, deterministic 32-bit FNV-1a draw on %r '
            '= %+.3f, h=%.2f gives %.4f, maintenance multiplier 1/sqrt(%.3f) = '
            '%.4f%s, clamped to band %.0f to %.0f km and rounded to 1,000 km = '
            '%.0f km, at %.0f km a year = %.2f years'
            % (seed, u, h, 1.0 + h * u, m, inv_m,
               (' from %s' % key) if key else ' (no adjustment row)',
               band_km[0], band_km[1], km, duty, years)
        )
        return dict(years=years, duty=duty,
                    obm=(1 if name == 'BR-Class70' else 2), omt=10, grade=grade,
                    basis=basis, time_based=False)
    if name == 'BR-Class09':
        years, formula = interval_from_base(
            10.0, (7.0, 12.0), 0.08, seed, name)
        return dict(years=years, duty=15000, obm=3, omt=8, grade=grade,
                    basis='ESTIMATE: shunter with a 15,000 km a year duty; '
                    + formula, time_based=True)
    if name in NG_NAMES:
        years, formula = interval_from_base(
            7.0, (5.0, 9.0), 0.10, seed, name)
        return dict(years=years, duty=15000, obm=3, omt=8, grade=grade,
                    basis='ESTIMATE: narrow-gauge industrial diesel with a '
                    '15,000 km a year duty; ' + formula, time_based=True)
    raise SystemExit('unclassified locomotive ' + name)


# ------------------------------------------------------------- multiple units

STEAM_RAILMOTORS = {
    'gwr-railmotor': 5.0,
    'lner-steam-railmotor-1924': 4.0,
    'lner-steam-railmotor-1928': 4.0,
}
EARLY_RAILCARS = {
    'gwr-pr-railcar', 'gwr-gloucester-parcel-railcar', 'gwr-gloucester-railcar',
    'gwr-railcar-parcels', 'gwr-swindon-railcar', 'gwr-swindon-twinset',
    'leyland-railbus', 'ac-railbus', 'ner-tyne-petrol-electric-railcar',
}
PRE48_EMU = {
    'lor-emu', 'mersey-emu', 'mersey-emu-1923', 'lswr-emu', 'lyr-emu',
    'lms-emu', 'lms-502', 'msja-emu', 'ner-tyneside-emu', 'lner-tyneside-emu',
    'sr-2-nol', 'sr-2hal', 'sr-3sub', 'sr-4-lav', 'sr-401[bil]', 'sr-404[cor]',
    'sr-5-bel', 'sr-6-pan', 'sr-bullied-4-sub',
}
FIRST_DMU = {
    'br-derby-lightweight', 'br-101', 'br-104', 'br-110', 'br-114', 'br-117',
    'br-120', 'br-121', 'br-123', 'br-127', 'br-128', 'br-202', 'br-205', 'br-251',
}
FIRST_EMU = {
    'sr-bullied-4dd', 'br-302', 'br-303', 'br-304', 'br-307', 'br-309',
    'br-310', 'br-410[cep]', 'br-414[hap]', 'br-415[epb]', 'br-419',
    'br-421[cig]', 'br-423', 'br-430[rep]', 'br-501', 'br-506',
}
PACERS = {'br-141', 'br-142', 'br-144'}
SECOND_DMU = {
    'br-150', 'br-153', 'br-156', 'br-158', 'br-159', 'br-165', 'br-166',
    'br-170', 'br-210',
}
SECOND_EMU = {
    'br-312', 'br-313', 'br-314', 'br-315', 'br-317', 'br-318', 'br-319',
    'br-320', 'br-321', 'br-323', 'br-325', 'br-332', 'br-333', 'br-357',
    'br-365', 'br-442', 'br-455', 'br-456', 'br-465', 'br-489-glv-ic', 'br-507',
    'br-491[tc]', 'br-499',
}
THIRD_DMU = {
    'br-172-0', 'br-172-2', 'br-175', 'br-180', 'br-185', 'br-195', 'br-196',
    'br-220', 'br-221', 'br-222',
}
THIRD_EMU = {
    'br-331', 'br-334', 'br-345', 'br-350-1', 'br-350-2', 'br-360',
    'br-375-dual-voltage', 'br-375', 'br-376', 'br-378', 'br-379', 'br-380',
    'br-385', 'br-387', 'br-397', 'br-444', 'br-450', 'br-458', 'br-460',
    'br-700', 'br-701', 'br-707', 'br-710', 'br-717', 'br-720', 'br-730', 'br-769',
}
HIGH_SPEED = {
    'br-370': dict(years=3.5, km=12879, months=42, obm=4, omt=6, duty=280000,
                   basis='STATED: the Advanced Passenger Train power car takes '
                   'the measured 3.5-year heavy event at 280,000 km a year.'),
    'br-373': dict(years=3.0, km=15770, months=36, obm=5, omt=5, duty=400000,
                   basis='STATED: Eurostar GVG heavy maintenance every 36 months '
                   'at a 400,000 km a year duty.'),
    'br-374': dict(years=3.0, km=16953, months=36, obm=5, omt=5, duty=430000,
                   basis='STATED: the Class 374 e320 takes the same 36-month GVG '
                   'heavy cycle at its 430,000 km a year duty.'),
    'br-390': dict(years=3.0, km=17978, months=36, obm=5, omt=5, duty=455981,
                   basis='STATED: the Pendolino H cycle is about three years; '
                   '1,367,942 km is the measured 850,000-mile H interval.'),
    'br-395': dict(years=4.0, km=13668, months=48, obm=4, omt=6, duty=260000,
                   basis='STATED: the Class 395 Javelin heavy event at four years '
                   'and 260,000 km a year.'),
    'br-800': dict(years=2.6, km=12301, months=31, obm=5, omt=6, duty=360000,
                   basis='STATED: the Intercity Express Train heavy overhaul at '
                   'about 950 days, rounded to 31 months; 360,000 km a year.'),
    'br-801': dict(years=2.6, km=12301, months=31, obm=5, omt=6, duty=360000,
                   basis='STATED: the Intercity Express Train heavy overhaul at '
                   'about 950 days, rounded to 31 months; 360,000 km a year.'),
}
HIGH_SPEED_158 = 'br-158'

LU_MEASURED = {
    '1992-tube-stock-LU': dict(years=12.0, km=18925, months=144, obm=2, omt=8,
                               duty=120000,
                               basis='STATED: TfL records a 12-year heavy overhaul '
                               'plus programme lift for the 1992 Tube Stock.'),
    '1995-tube-stock': dict(years=9.0, km=14193, months=108, obm=3, omt=8,
                            duty=120000,
                            basis='STATED: TfL FOI-2025-2223 gives a nominal '
                            'nine-year heavy overhaul for the 1995 Tube Stock.'),
    '2009-tube-stock': dict(years=7.0, km=11039, months=84, obm=4, omt=8,
                            duty=120000,
                            basis='STATED: Rail Engineer, 15 February 2024, gives '
                            'three heavy interventions for the 2009 Stock at '
                            'about 1.5 million km; seven years at the Underground '
                            'duty.'),
    'lul-s-stock': dict(years=7.0, km=11039, months=84, obm=4, omt=8,
                        duty=120000,
                        basis='STATED: the S Stock has the same seven-year heavy '
                        'cycle as the 2009 Stock at the Underground duty.'),
}
DLR = {'dlr-p86', 'dlr-b92', 'dlr-b07'}
ISLAND_LINE = {'br-cl483', 'br-cl485'}
CYNE_AND_WEAR = 'tyne-wear-cl994'
LU_MID_STOCK = {
    'lul-r-stock', '1959-tube-stock', 'lul-a-stock', '1967-tube-stock',
    'lul-c-stock', '1973-tube-stock', 'lul-d-stock', '1983-tube-stock',
}


def mu_plan(dat_file: str, secs: list[dict], seed: str) -> dict:
    """Return one interval plan for every section of one multiple-unit file, keyed on `seed`."""
    stem = Path(dat_file).stem
    year = min(int(number(d, 'intro_year')) for d in secs if number(d, 'intro_year') > 0)
    name_for_m = secs[0]['name']  # the maintenance multiplier key is the section name

    if stem in LU_MEASURED:
        p = dict(LU_MEASURED[stem])
        p.update(grade='STATED', time_based=True)
        return p
    if stem == CYNE_AND_WEAR:
        return dict(years=6.0, km=5259, months=72, obm=4, omt=6, duty=66700,
                    grade='STATED', time_based=True,
                    basis='STATED: the measured 2,000,000 km in 30 years gives a '
                    '66,700 km a year duty; the Tyne and Wear heavy lifting shop '
                    'performs the major overhaul at six years.')
    if stem in HIGH_SPEED:
        p = dict(HIGH_SPEED[stem])
        p.update(grade='STATED', time_based=True)
        return p
    if stem == 'br-139':
        years, formula = interval_from_base(
            6.0, (4.5, 7.5), 0.08, seed, name_for_m)
        return dict(years=years, duty=60000, obm=2, omt=5, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: Parry People Mover on the Stourbridge '
                    'branch at 60,000 km a year; ' + formula)
    if stem in STEAM_RAILMOTORS:
        years, formula = interval_from_base(
            STEAM_RAILMOTORS[stem], (3.5, 6.0), 0.08, seed, name_for_m)
        return dict(years=years, duty=60000, obm=3, omt=12, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: steam railmotor boiler and engine heavy '
                    'overhaul; ' + formula)
    if stem in EARLY_RAILCARS or stem.startswith('gwr-'):
        extra = 0.90 if stem in ('ac-railbus', 'leyland-railbus') else 1.0
        years, formula = interval_from_base(
            5.0, (4.0, 6.5), 0.08, seed, name_for_m, extra=extra)
        note = ('; the 0.90 multiplier records the noted unreliability of the '
                'Leyland railbus and AC railcar relative to the other early '
                'railcars' if extra != 1.0 else '')
        return dict(years=years, duty=60000, obm=3, omt=8, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: early petrol or diesel railcar' + note + '; '
                    + formula)
    if stem in PRE48_EMU:
        years, formula = interval_from_base(
            5.0, (4.0, 6.0), 0.09, seed, name_for_m)
        return dict(years=years, duty=95000, obm=4, omt=8, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: pre-1948 mainline electric multiple unit on '
                    'the monotonic C6 and heavy-works ladder; ' + formula)
    if stem in PACERS:
        years, formula = interval_from_base(
            6.5, (5.5, 7.5), 0.08, seed, name_for_m)
        return dict(years=years, duty=110000, obm=3, omt=6, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: Pacer branch multiple unit on the '
                    'C6 heavy-works ladder; ' + formula)
    if stem in FIRST_DMU:
        extra = 1.05 if stem == 'br-120' else 1.0
        years, formula = interval_from_base(
            5.5, (4.5, 6.5), 0.09, seed, name_for_m, extra=extra)
        note = ('; the 1.05 multiplier records the recorded reliability of '
                'Class 120' if extra != 1.0 else '')
        return dict(years=years, duty=100000, obm=3, omt=7, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: first-generation BR diesel multiple unit '
                    'on the C6 heavy-works ladder' + note + '; ' + formula)
    if stem in FIRST_EMU:
        years, formula = interval_from_base(
            6.5, (5.5, 7.5), 0.09, seed, name_for_m)
        return dict(years=years, duty=110000, obm=3, omt=7, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: first-generation BR electric multiple unit '
                    'on the C6 heavy-works ladder; ' + formula)
    if stem == HIGH_SPEED_158:
        return dict(years=8.0, km=13773, months=96, obm=3, omt=7, duty=131000,
                    grade='STATED', time_based=True,
                    basis='STATED: Northern Trains notice 2023/S 000-036434 '
                    'states an eight-year C6 overhaul for Class 158/9 units at '
                    '131,000 km a year; no seeded draw is applied.')
    if stem in SECOND_DMU:
        years, formula = interval_from_base(
            7.6, (6.5, 8.5), 0.08, seed, name_for_m)
        return dict(years=years, duty=131000, obm=3, omt=7, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: second-generation diesel multiple unit on '
                    'the measured C6 ladder; ' + formula)
    if stem in SECOND_EMU:
        years, formula = interval_from_base(
            8.2, (7.0, 9.2), 0.08, seed, name_for_m)
        return dict(years=years, duty=131000, obm=3, omt=7, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: second-generation electric multiple unit '
                    'or unpowered car of a fixed set on the measured C6 ladder; '
                    + formula)
    if stem in THIRD_DMU:
        intercity = stem in ('br-185', 'br-220', 'br-221', 'br-222')
        years, formula = interval_from_base(
            5.75 if intercity else 8.0,
            (5.5, 6.0) if intercity else (7.0, 9.0), 0.08, seed, name_for_m)
        return dict(years=years, duty=(220000 if intercity else 161000),
                    obm=3, omt=7, grade='ESTIMATE', time_based=True,
                    basis='ESTIMATE: third-generation diesel multiple unit on '
                    'the C6 ladder' + (
                        '; intercity express duty 220,000 km a year with a '
                        '5.5 to 6.0 year band' if intercity else
                        '; regional duty 161,000 km a year') + '; ' + formula)
    if stem in THIRD_EMU:
        years, formula = interval_from_base(
            8.5, (7.5, 9.5), 0.08, seed, name_for_m)
        return dict(years=years, duty=161000, obm=3, omt=7, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: third-generation electric or bi-mode '
                    'multiple unit on the C6 ladder; ' + formula)
    if stem in DLR:
        years, formula = interval_from_base(
            6.5, (5.5, 8.0), 0.08, seed, name_for_m)
        return dict(years=years, duty=110000, obm=3, omt=6, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: Docklands Light Railway light metro heavy '
                    'overhaul; ' + formula)
    if stem in ISLAND_LINE:
        years, formula = interval_from_base(
            6.5, (5.5, 7.5), 0.08, seed, name_for_m)
        return dict(years=years, duty=75000, obm=3, omt=7, grade='ESTIMATE',
                    time_based=True,
                    basis='ESTIMATE: ex-Underground stock on the Island Line '
                    'branch duty; ' + formula)
    if dat_file.startswith('london-underground/'):
        if year <= 1940:
            extra = 0.80 if stem in ('district-a-stock', 'district-bcd-stock',
                                      'district-e-stock') else 1.0
            years, formula = interval_from_base(
                4.5, (3.5, 5.5), 0.09, seed, name_for_m, extra=extra)
            note = ('; the 0.80 multiplier records the wooden underframe of the '
                    'District A, BCD and E stocks' if extra != 1.0 else '')
            return dict(years=years, duty=(110000 if year <= 1920 else 120000),
                        obm=4, omt=8, grade='ESTIMATE', time_based=True,
                        basis='ESTIMATE: pre-1948 Underground tube or sub-surface '
                        'stock on the heavy-overhaul ladder' + note + '; '
                        + formula)
        if stem in LU_MID_STOCK:
            years, formula = interval_from_base(
                6.5, (5.5, 7.5), 0.08, seed, name_for_m)
            return dict(years=years, duty=120000, obm=4, omt=8, grade='ESTIMATE',
                        time_based=True,
                        basis='ESTIMATE: 1948 to 1989 Underground stock on the '
                        'heavy-overhaul ladder; ' + formula)
    raise SystemExit('unclassified multiple-unit file ' + dat_file)


# Check that the explicit multiple-unit classification is exhaustive.
classed_files = set()
for _f, _secs in mu_by_file.items():
    _stem = Path(_f).stem
    _known = (_stem in LU_MEASURED or _stem in HIGH_SPEED or _stem in DLR
              or _stem in ISLAND_LINE or _stem == CYNE_AND_WEAR
              or _stem == 'br-139' or _stem in STEAM_RAILMOTORS
              or _stem.startswith('gwr-') or _stem in EARLY_RAILCARS
              or _stem in PRE48_EMU or _stem in PACERS or _stem in FIRST_DMU
              or _stem in FIRST_EMU or _stem == HIGH_SPEED_158
              or _stem in SECOND_DMU or _stem in SECOND_EMU
              or _stem in THIRD_DMU or _stem in THIRD_EMU
              or (_f.startswith('london-underground/')
                  and (_stem in LU_MID_STOCK or
                       int(number(_secs[0], 'intro_year')) <= 1940)))
    if not _known:
        raise SystemExit('multiple-unit file not classified: ' + _f)
    classed_files.add(_f)
if classed_files != set(mu_files):
    raise SystemExit('multiple-unit classification set mismatch')


# ------------------------------------------------------------------- maglev

MAGLEV_PLANS = {
    'RMU9000': dict(years=7.0, km=18399, months=84, obm=3, omt=8, duty=200000,
                    grade='ESTIMATE',
                    basis='ESTIMATE: formula: the Changsha measured frame '
                    'overhaul anchors 1,400,000 km at seven years; the band '
                    '1.2M to 1.6M km and a seeded draw across the four '
                    'medium-low-speed designs are applied below.'),
    'RMU_Aerocab': dict(years=7.0, km=18399, months=84, obm=3, omt=8, duty=200000,
                        grade='ESTIMATE',
                        basis='ESTIMATE: formula: inherits the measured 7-year '
                        '1,400,000 km Changsha frame-overhaul band of 1.2M to '
                        '1.6M km; a seeded draw across the four medium-low-speed '
                        'designs is applied below.'),
    'RMU_Boxcars': dict(years=7.0, km=18399, months=84, obm=3, omt=8, duty=200000,
                        grade='ESTIMATE',
                        basis='ESTIMATE: formula: inherits the measured 7-year '
                        '1,400,000 km Changsha frame-overhaul band of 1.2M to '
                        '1.6M km; a seeded draw across the four medium-low-speed '
                        'designs is applied below.'),
    'RMU_Flatcars': dict(years=7.0, km=18399, months=84, obm=3, omt=8, duty=200000,
                         grade='ESTIMATE',
                         basis='ESTIMATE: formula: inherits the measured 7-year '
                         '1,400,000 km Changsha frame-overhaul band of 1.2M to '
                         '1.6M km; a seeded draw across the four medium-low-speed '
                         'designs is applied below.'),
    'Ultra450': dict(years=7.5, km=29570, months=90, obm=3, omt=8, duty=300000,
                     grade='ESTIMATE',
                     basis='ESTIMATE: formula: high-speed Transrapid heavy event '
                     'at 2,250,000 km and 300,000 km a year; no published frame '
                     'overhaul exists for the high-speed system, so the value '
                     'sits inside the 1.4M to 5.0M km residual band.'),
    'Ultra520': dict(years=8.0, km=34169, months=96, obm=3, omt=8, duty=325000,
                     grade='ESTIMATE',
                     basis='ESTIMATE: formula: high-speed Transrapid heavy event '
                     'at 2,600,000 km and 325,000 km a year, inside the 1.4M to '
                     '5.0M km residual band.'),
    'Ultra520DD': dict(years=8.0, km=32855, months=96, obm=3, omt=8, duty=312500,
                       grade='ESTIMATE',
                       basis='ESTIMATE: formula: high-speed Transrapid '
                       'double-deck heavy event at 2,500,000 km and 312,500 km a '
                       'year, inside the 1.4M to 5.0M km residual band.'),
    'UltraMail': dict(years=7.5, km=27598, months=90, obm=3, omt=8, duty=280000,
                      grade='ESTIMATE',
                      basis='ESTIMATE: formula: high-speed Transrapid mail heavy '
                      'event at 2,100,000 km and 280,000 km a year, inside the '
                      '1.4M to 5.0M km residual band.'),
}
if set(MAGLEV_PLANS) != {Path(f).stem for f in maglev_by_file}:
    raise SystemExit('maglev plan set mismatch')


def maglev_plans(seeds: dict[str, str]) -> dict[str, dict]:
    """Return the maglev plans with the medium-low-speed distances drawn on `seeds`.

    A seeded distance variation of the four medium-low-speed maglev designs is
    applied to the 1,400,000 km Changsha anchor, clamped to 1.2M to 1.6M km. This
    is done once per file so that all sections in a file share the same value.
    `seeds` maps the `.dat` file to the seed string of that file's design.
    """
    plans = {stem: dict(p) for stem, p in MAGLEV_PLANS.items()}
    for _f, _secs in maglev_by_file.items():
        _stem = Path(_f).stem
        if _stem not in ('RMU9000', 'RMU_Aerocab', 'RMU_Boxcars', 'RMU_Flatcars'):
            continue
        _seed = seeds[_f]
        _u = fnv1a_u(_seed)
        _km = rnd(min(1600000, max(1200000, 1400000.0 * (1.0 + 0.08 * _u))))
        _p = dict(plans[_stem])
        _p['km'] = rnd(_km / KM_FACTOR)
        _p['years'] = _km / _p['duty']
        _p['months'] = rnd(12.0 * _p['years'])
        _p['basis'] = (
            'ESTIMATE: formula: measured Changsha 1,400,000 km frame-overhaul anchor '
            'with deterministic 32-bit FNV-1a draw on %r = %+.3f, h=0.08 gives '
            '%.4f, clamped to band 1,200,000 to 1,600,000 km = %d km at %.0f km a '
            'year = %.2f years' % (_seed, _u, 1.0 + 0.08 * _u, _km,
                                   _p['duty'], _p['years'])
        )
        plans[_stem] = _p
    return plans


# The anchored plans keep each file's own 2026-12-14 seed string; the written plans use the
# seed string of the file's design, which differs only where a name-evident group spans
# more than one file.
anchored_maglev = maglev_plans({f: Path(f).stem.lower() for f in maglev_by_file})
written_maglev = maglev_plans(file_seed_of)


# ------------------------------------------------------------------- emit rows

rows: list[dict] = []
seen: set[tuple[str, str]] = set()
banned_re = re.compile(r'\b(analogue|analogy|fleet average|spare ratio|type average)\b', re.I)


def put(d: dict, group: str, field: str, value: int, grade: str, basis: str,
        source: str, conversion: str, anchor: str, comment: str, klass: str,
        scope: str, method: str = 'derived', confidence: str = 'medium') -> None:
    key = (d['name'], field)
    if key in seen:
        raise SystemExit('duplicate target row %s %s' % key)
    seen.add(key)
    if not basis or not source or not conversion or not comment:
        raise SystemExit('empty provenance for %s %s' % key)
    if banned_re.search(basis):
        raise SystemExit('banned phrase in basis for %s %s' % key)
    if grade == 'ESTIMATE' and not re.search(
            r'\b(formula|factor|band|ratio|scaled|sqrt|seeded|draw|clamped|rounded)\b',
            basis, re.I):
        raise SystemExit('ESTIMATE row lacks differentiation: %s %s' % key)
    if 'tiles' in comment.lower():
        raise SystemExit('comment says tiles for %s %s' % key)
    year = int(number(d, 'intro_year')) or 1900
    rows.append({
        'dat_file': d['dat_file'], 'base_name': d['name'], 'obj': 'vehicle',
        'field': field, 'value': str(value), 'grade': grade, 'basis': basis,
        'source': source, 'conversion': conversion, 'method': method,
        'confidence': confidence, 'anchor': anchor, 'anchor_years': str(year),
        'comment': comment, 'class': klass, 'class_scope': scope,
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    })


def emit_plan(d: dict, group: str, plan: dict, klass: str, scope: str,
              source: str, capital_scale: float | None = None,
              flat_costs: bool = False, cost_note: str = '') -> dict:
    """Write the six overhaul rows for one section and return the target map."""
    years = plan['years']
    duty = plan['duty']
    km = plan['km'] if plan.get('km') is not None else rnd(years * duty / KM_FACTOR)
    months = plan['months'] if plan.get('months') is not None else rnd(MONTHS_PER_YEAR * years)
    obm, omt = plan['obm'], plan['omt']
    grade = plan['grade']
    interval_basis = plan['basis']

    put(d, group, 'max_distance_between_overhauls', km, grade, interval_basis,
        source, CONV_KM, 'mid-life',
        '%.2f years x %.0f historical km a year = %.0f historical km; %d game km'
        % (years, duty, years * duty, km), klass, scope)
    put(d, group, 'max_months_between_overhauls', months, grade, interval_basis,
        source, CONV_MONTHS, 'mid-life',
        '%.2f years x 12 = %d game months' % (years, months), klass, scope)
    put(d, group, 'overhauls_before_max_cost', obm, grade, interval_basis,
        source, CONV_COUNT, 'end-of-life',
        '%d major overhauls before the maximum event cost' % obm, klass, scope)
    put(d, group, 'overhaul_month_tenths', omt, grade, interval_basis,
        source, CONV_TENTHS, 'mid-life',
        '%d tenths of a game month out of service' % omt, klass, scope)

    old_ic, old_mc = number(d, 'initial_overhaul_cost'), number(d, 'max_overhaul_cost')
    cost_raw = number(d, 'cost')
    if flat_costs:
        ic, mc = int(old_ic), int(old_mc)
        cost_basis = (
            'DERIVED: formula: initial and maximum overhaul cost are equal at '
            '%d raw, so the escalation sigmoid has no cost effect; both values '
            'are unchanged from the existing .dat section; %s'
            % (mc, cost_note)
        )
    else:
        old_mean = (old_ic + old_mc) / 2.0
        old_years = plan['old_years']
        factor = capital_scale if capital_scale is not None else years / old_years
        new_mean = old_mean * factor
        cap = rnd(0.40 * cost_raw)
        mc = min(rnd(new_mean / 0.85), cap)
        ic = rnd(0.70 * mc)
        if mc < 1 or ic < 1 or ic > mc:
            raise SystemExit('bad overhaul envelope on %s: ic=%d mc=%d' %
                             (d['name'], ic, mc))
        cost_basis = (
            'DERIVED: formula: annualised overhaul provision conserved; old mean '
            'event raw (initial + max) / 2 = %.1f; old interval %.2f years and '
            'new interval %.2f years give factor %.6f; new mean %.1f raw; mean '
            '= 0.85 x max so max = %.1f raw, capped at 0.40 x cost = %d raw, '
            'giving max %d raw and initial = 0.70 x max = %d raw; %s'
            % (old_mean, old_years, years, factor, new_mean,
               new_mean / 0.85, cap, mc, ic, cost_note)
        )
    put(d, group, 'initial_overhaul_cost', ic, 'DERIVED', cost_basis, source,
        CONV_COST, 'new', 'initial overhaul cost %d raw' % ic, klass, scope)
    put(d, group, 'max_overhaul_cost', mc, 'DERIVED', cost_basis, source,
        CONV_COST, 'end-of-life', 'maximum overhaul cost %d raw' % mc, klass, scope)
    return dict(md=km, mm=months, obm=obm, omt=omt, ic=ic, mc=mc, years=years,
                duty=duty, old_mean=(old_ic + old_mc) / 2.0)


results: dict[str, dict] = {}


def anchored_plan_matches(d: dict, plan: dict) -> bool:
    """True when `plan` reproduces the distance and months the anchor CSV holds for `d`."""
    years, duty = plan['years'], plan['duty']
    km = plan['km'] if plan.get('km') is not None else rnd(years * duty / KM_FACTOR)
    months = plan['months'] if plan.get('months') is not None else rnd(MONTHS_PER_YEAR * years)
    return (km, months) == (int(number(d, 'max_distance_between_overhauls')),
                            int(number(d, 'max_months_between_overhauls')))


# The old interval in years of the cost rescale is the interval of the anchored state: the
# unchanged model evaluated on each object's own 2026-12-14 seed string. This run refuses
# to continue when that does not reproduce the anchored distance and months, so the annual
# provision the rescale conserves is the one the pass of 2026-12-14 left.
for d in loco:
    name = d['name']
    year = int(number(d, 'intro_year')) or 1900
    plan = loco_plan(name, year, resid_seed_of[name])
    anchored = loco_plan(name, year, name.lower())
    if not anchored_plan_matches(d, anchored):
        raise SystemExit('the 2026-12-14 model does not reproduce the anchored interval of '
                         + name)
    plan['old_years'] = anchored['years']
    klass = ('narrow-gauge industrial diesel' if name in NG_NAMES else
             'diesel or electric locomotive')
    results[name] = emit_plan(
        d, 'L1', plan, klass, NG_SCOPE if name in NG_NAMES else LOCO_SCOPE,
        LOCO_SOURCE, flat_costs=(name == 'BR-Class99'),
        cost_note=('the flat Class 99 event is preserved exactly'
                   if name == 'BR-Class99' else ''))

for d in ng:
    plan = loco_plan(d['name'], int(number(d, 'intro_year')) or 1900,
                     resid_seed_of[d['name']])
    anchored = loco_plan(d['name'], int(number(d, 'intro_year')) or 1900, d['name'].lower())
    if not anchored_plan_matches(d, anchored):
        raise SystemExit('the 2026-12-14 model does not reproduce the anchored interval of '
                         + d['name'])
    plan['old_years'] = anchored['years']
    results[d['name']] = emit_plan(
        d, 'L2', plan, 'narrow-gauge industrial diesel', NG_SCOPE, LOCO_SOURCE)

# The buffet car of trains/sr-6-pan.dat is the costing reference for the
# unpowered pullman-kitchen-composite car in the same fixed trainset. Its
# fixed_cost and runningcost are left untouched, as is required for the
# continuous traction-maintenance checks.
BUFFET_NAME = 'SR-6PAN(buffet)'
PULLMAN_NAME = 'pullman-kitchen-composite'
for f, secs in mu_by_file.items():
    plan = mu_plan(f, secs, file_seed_of[f])
    anchored = mu_plan(f, secs, Path(f).stem.lower())
    plan['old_years'] = anchored['years']
    for d in sorted(secs, key=lambda x: x['name']):
        if not anchored_plan_matches(d, anchored):
            raise SystemExit('the 2026-12-14 model does not reproduce the anchored '
                             'interval of ' + d['name'])
        if d['name'] == PULLMAN_NAME:
            buffet = next((x for x in secs if x['name'] == BUFFET_NAME), None)
            if buffet is None:
                raise SystemExit('no buffet car in trains/sr-6-pan.dat')
            b_old = (number(buffet, 'initial_overhaul_cost') +
                     number(buffet, 'max_overhaul_cost')) / 2.0
            b_res = results.get(BUFFET_NAME)
            if b_res is None:
                raise SystemExit('buffet car not costed before pullman car')
            scale = (b_res['ic'] + b_res['mc']) / 2.0 / b_old
            note = ('formula: scaled by the same event-cost factor %.6f as %s '
                    'in the same file; fixed_cost and runningcost are unchanged'
                    % (scale, BUFFET_NAME))
            results[d['name']] = emit_plan(
                d, 'L3', plan, 'multiple-unit car', MU_SCOPE, MU_SOURCE,
                capital_scale=scale, cost_note=note)
        else:
            results[d['name']] = emit_plan(
                d, 'L3', plan, 'multiple-unit car', MU_SCOPE, MU_SOURCE)

for f, secs in maglev_by_file.items():
    plan = dict(written_maglev[Path(f).stem])
    anchored = anchored_maglev[Path(f).stem]
    plan['old_years'] = anchored['years']
    for d in sorted(secs, key=lambda x: x['name']):
        if not anchored_plan_matches(d, anchored):
            raise SystemExit('the 2026-12-14 model does not reproduce the anchored '
                             'interval of ' + d['name'])
        results[d['name']] = emit_plan(
            d, 'L4', plan, 'maglev vehicle', MAGLEV_SCOPE, MAGLEV_SOURCE)

if len(results) != 801 or len(rows) != 801 * 6:
    raise SystemExit('expected 801 sections and 4,806 rows, got %d and %d' %
                     (len(results), len(rows)))
if set(results) != set(scope_names):
    raise SystemExit('scope and emitted object sets differ')

# Every paid locomotive must have a live escalation ramp.
if any(results[d['name']]['obm'] < 1 for d in loco + ng):
    raise SystemExit('a locomotive has overhauls_before_max_cost below 1')

# All cars of one multiple-unit file and all sections of one maglev file must
# agree on the four overhaul triggers.
for group, by_file in (('L3', mu_by_file), ('L4', maglev_by_file)):
    for f, secs in by_file.items():
        keys = {(results[s['name']]['md'], results[s['name']]['mm'],
                 results[s['name']]['obm'], results[s['name']]['omt'])
                for s in secs}
        if len(keys) != 1:
            raise SystemExit('%s file %s has inconsistent overhaul triggers' %
                             (group, f))

# Simulate validate_vehicle_families.py --targets in memory.
tree = {d['name']: dict(d) for d in live_all}
for row in rows:
    tree[row['base_name']][row['field']] = row['value']
registry = vf.read_registry(REGISTRY)
by_name = {r['base_name']: r for r in registry}
fams: dict[tuple, list[str]] = defaultdict(list)
for r in registry:
    body = r.get('body', '') if r.get('waytype') == 'road' else ''
    fams[(r['family'], body)].append(r['base_name'])
touched = {(by_name[n]['family'],
            by_name[n].get('body', '') if by_name[n].get('waytype') == 'road' else '')
           for n in results if n in by_name}
for key, names in fams.items():
    if key not in touched or len(names) < 2:
        continue
    for field in ('cost', 'fixed_cost', 'runningcost', 'initial_overhaul_cost',
                  'max_overhaul_cost', 'upgrade_price',
                  'max_distance_between_overhauls', 'overhauls_before_max_cost',
                  'overhaul_month_tenths'):
        vals = {tree[n].get(field, '') for n in names if n in tree}
        if len(vals) > 1:
            raise SystemExit('family defect %s %s %s' % (key, field, sorted(vals)))

with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    w.writerows(rows)

# ------------------------------------------------------------------- reporting

print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
print('anchored %d applied values from %s' % (anchor_rows, ANCHOR_CSV.name))
print('sections by group:',
      dict(Counter(r['group'] for r in {x['base_name']: x for x in rows}.values())))
reseeded = [group for group in variant_groups
            if any(own_seed(live_by_name[n]) != resid_seed_of[n] for n in group)]
print('name-evident variant groups: %d (%d objects); %d groups whose members take the '
      "first member's seed string"
      % (len(variant_groups), sum(len(g) for g in variant_groups), len(reseeded)))
for group in reseeded:
    moved = [n for n in group if own_seed(live_by_name[n]) != resid_seed_of[n]]
    print('  %s -> seed %s (own seed replaced: %s)' % (', '.join(group),
                                                      resid_seed_of[group[0]],
                                                      ', '.join(moved)))
moved_interval = sorted(
    n for n in results
    if results[n]['md'] != int(number(live_by_name[n], 'max_distance_between_overhauls'))
    or results[n]['mm'] != int(number(live_by_name[n], 'max_months_between_overhauls')))
print('objects whose distance or months change from the anchored 2026-12-14 value: %d %s'
      % (len(moved_interval), ', '.join(moved_interval)))

before = Counter(int(number(d, 'max_distance_between_overhauls'))
                 for d in live if d['name'] in results)
after = Counter(r['md'] for r in results.values())
print('distinct max_distance_between_overhauls: before=%d after=%d'
      % (len(before), len(after)))
print('before values (game km):', sorted(before))
print('after values (game km):', sorted(after))
print('locomotives with obm=0 before: %d, after: %d'
      % (sum(1 for d in loco + ng
             if number(d, 'overhauls_before_max_cost') == 0),
         sum(1 for d in loco + ng if results[d['name']]['obm'] == 0)))

checks = ['BR-Class47', 'BR-Class52', 'BR-Class55', 'BR-Class60', 'BR-Class66',
          'BR-Class43', 'BR-Class09', 'BR-Class87', 'BR-Class57', 'BR-Class70',
          'Hibberd-Planet', 'Funkey-Deisel', 'Baguely-Drewery-0-6-0',
          'br-158-front', 'BR-370FrontCab', 'BR-373FrontCab', 'BR-390FrontCab',
          'BR-800Front', 'BR-139', '1992TubeStockFront',
          'TyneWearMetroClass994Front', 'pullman-kitchen-composite',
          'BR-Ultra-450(Open)', 'BR-M-Class9000']
print('\nobject                         years    duty  old mean  md     mm  obm omt       ic         mc')
for name in checks:
    if name not in results:
        print('%-29s NOT EMITTED' % name)
        continue
    r = results[name]
    print('%-29s %6.2f %7.0f %9.0f %6d %4d %3d %3d %10d %10d'
          % (name, r['years'], r['duty'], r['old_mean'], r['md'], r['mm'],
             r['obm'], r['omt'], r['ic'], r['mc']))
print('\nfamily simulation: touched=%d defects=0; scope assertions passed' % len(touched))
