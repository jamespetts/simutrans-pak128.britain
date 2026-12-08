# -*- coding: utf-8 -*-
"""Generate the Batch 1A road-vehicle maintenance and overhaul target CSV.

The script reads the live ``New/bus/*.dat`` sections, the 2026-12-07 specialist-body
target table and the asset-family registry. It writes one target row per object and
field into ``road-maint-rebalance-targets-2026-12-08.csv``. No ``.dat`` file, shared
CSV or document is written.

The six groups in the generated file are:

  M2  articulated tractor units and their mail-fit siblings, recomputed from each
      tractor's true gross combination weight instead of its introduction year
  M3  all post-1895 motor trailers, with the general-freight routine line scaled by
      body mass and the specialist-body add-ons applied on top of that line
  M4  modern light vans on a 160,000 km cycle, pre-war vans on their true payload,
      and the Scammell Routeman on a smooth 1955 overhaul share
  M5  road-class routing for the Transit Mk1 minibus and the Austin Twelve taxis,
      length-equivalent seat counts for high-standee and articulated buses, and the
      Routemaster reliability adjustment
  M6  horse and horse-drawn vehicle capital and upkeep aligned to measured classes
  M1  specialist-body overhaul deduplication for every specialist section not already
      handled by M3 or M4; each takes the post-fix general-body overhaul of its stem

Conversion constants use ``meters_per_tile=125`` and ``bits_per_month=22``. A raw
value is half-up rounded (the rule used by ``dat_pass.parse_number``).

Usage:
    py -3 New/ai/cost-balancing/build_road_maint_targets_2026-12-08.py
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

OUT = CB / 'road-maint-rebalance-targets-2026-12-08.csv'
REGISTRY = CB / 'vehicle-families.csv'
SPECIAL = CB / 'special-road-bodies-targets-2026-12-07.csv'
ADJUST = CB / 'vehicle-adjustments.csv'

# Conversion constants. FIXED_GBP_YR converts GBP1900 per year to the raw fixed_cost
# field; RUN_GBP_KM converts GBP1900 per vehicle-kilometre to the raw runningcost
# fields; RAW_PER_GBP1900 converts a GBP1900 overhaul event to a raw cost field;
# KM_FACTOR converts historical kilometres to the game's overhaul distance field.
RAW_PER_GBP1900 = Decimal('2018.617')
FIXED_GBP_YR = 0.01188936
RUN_GBP_KM = 0.00005208
KM_FACTOR = 76.0917

# Researched pence-per-kilometre lorry and bus lines, in 1900 money. Each line is
# linearly interpolated between its observations and clamped at the two ends.
ROAD_PERKM_LORRY = [(1935, 0.38), (1955, 0.21), (1970, 0.22), (2016, 0.20)]
ROAD_PERKM_BUS = [(1925, 1.16), (1955, 0.37)]

STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'
SHEET = 'road-maint-rebalance-2026-12-08'

PRICE_REPORT = 'New/ai/cost-balancing/research-pricing-report-33.md'
BUS_REPORT = 'New/ai/cost-balancing/research-pricing-report-32.md'
HORSE_REPORT = 'New/ai/cost-balancing/research-pricing-report-28.md'
COACH_REPORT = 'New/ai/cost-balancing/research-pricing-report-42.md'
SPECIAL_CSV = 'New/ai/cost-balancing/special-road-bodies-targets-2026-12-07.csv'
VEHICLE_MODEL = 'New/ai/vehicle-cost-model.md'
EVIDENCE = 'New/ai/evidence-standards.md'
ADJUST_CSV = 'New/ai/cost-balancing/vehicle-adjustments.csv'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

CONV_FIXED = 'GBP1900/year / 0.01188936 = raw fixed_cost field'
CONV_RUN = 'GBP1900/km / 0.00005208 = raw runningcost field'
CONV_OVERHAUL = 'GBP1900 x 2018.617 = raw overhaul cost field'
CONV_KM = 'historical km / 76.0917 = game overhaul-distance field'


# --------------------------------------------------------------------------- helpers
def rnd(x) -> int:
    """Half-up round a number or Decimal to an integer."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def raw_of_gbp(gbp1900: float) -> int:
    """Convert a GBP1900 overhaul event to a half-up rounded raw cost field."""
    return rnd(Decimal(str(gbp1900)) * RAW_PER_GBP1900)


def interp(table, year: int) -> float:
    """Linearly interpolate the researched table at ``year``, clamped at its ends."""
    pts = sorted(table)
    if year <= pts[0][0]:
        return float(pts[0][1])
    if year >= pts[-1][0]:
        return float(pts[-1][1])
    for (y0, v0), (y1, v1) in zip(pts, pts[1:]):
        if y0 <= year <= y1:
            return v0 + (year - y0) * (v1 - v0) / (y1 - y0)
    return float(pts[-1][1])


def split_rc(target_rc: float, M: float) -> tuple[int, int]:
    """Split a mean raw running charge into the low-wear and high-wear raw fields.

    The wear multiple ``M`` is the ratio of the high-wear field to the low-wear
    field. Below five raw units the ramp is deliberately flat so that the two fields
    cannot invert through rounding.
    """
    if target_rc < 5.0:
        rc = max(0, rnd(target_rc))
        return rc, rc
    rc = rnd(target_rc * 2 / (1 + M))
    mrc = rnd(target_rc * 2 * M / (1 + M))
    return rc, (mrc if mrc >= rc else rc)


# --------------------------------------------------------------------------- load
live = {d['name']: d for d in vf.vehicles(NEW)
        if d.get('obj', '').lower() == 'vehicle' and d.get('name')
        and d['dat_file'].startswith('bus/')}
registry = vf.read_registry(REGISTRY)
by_name = {r['base_name']: r for r in registry}

# The specialist-body table is read only to recover the researched physical add-ons:
# the fixed-cost increment (or 1.08 standing multiplier) and the running-charge
# increment in raw units per kilometre. No capital value is copied from that table.
special_rows: dict[str, dict[str, dict]] = defaultdict(dict)
with SPECIAL.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        special_rows[row['base_name']][row['field']] = row

adjust_factor = None
with ADJUST.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        if row['match'] == 'aec-rmc':
            adjust_factor = Decimal(row['maintenance'])
if adjust_factor is None:
    raise SystemExit('aec-rmc maintenance adjustment missing from vehicle-adjustments.csv')

rows: list[dict] = []
seen: set[tuple[str, str, str]] = set()
changes: list[tuple[str, str, str, str, str]] = []


def emit(group, name, field, value, *, grade, method, confidence, basis, source,
         conversion, comment, anchor='mid-life', anchor_years='', klass='', scope=''):
    """Add one target row, refusing a duplicate (dat_file, base_name, field)."""
    if name not in live:
        raise SystemExit('%s: object not in live .dat tree: %s' % (group, name))
    d = live[name]
    key = (d['dat_file'], name, field)
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    seen.add(key)
    before = (d.get(field, '') or '').strip()
    if str(before) != str(value):
        changes.append((group, name, field, before or '0', str(value)))
    rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle', 'field': field,
        'value': str(value), 'grade': grade, 'basis': basis, 'source': source,
        'conversion': conversion, 'method': method, 'confidence': confidence,
        'anchor': anchor, 'anchor_years': anchor_years, 'comment': comment,
        'class': klass or group, 'class_scope': scope or ('road vehicle sections in New/bus/'),
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    })


def target_or_live(dat_file, name, field):
    """Return the post-fix value for a field, or the live value when untouched."""
    key = (dat_file, name, field)
    for row in rows:
        if (row['dat_file'], row['base_name'], row['field']) == key:
            return int(row['value'])
    return int(float(live[name].get(field) or 0))


def fixed_addon(name):
    """Return ('add', raw_increment) or ('mult', Decimal_multiplier)."""
    basis = special_rows[name]['fixed_cost']['basis']
    m = re.search(r'old fixed_cost\s+\d+\s*\+\s*(\d+)\s*=\s*\d+', basis)
    if m:
        return ('add', int(m.group(1)))
    m = re.search(r'old fixed_cost\s+\d+\s*x\s+([0-9.]+)\s*=\s*\d+', basis)
    if m:
        return ('mult', Decimal(m.group(1)))
    raise SystemExit('fixed add-on not parseable: ' + name)


def running_addon(name):
    """Return the researched raw-per-km running add-on, or None if there is none."""
    row = special_rows[name].get('runningcost')
    if row is None:
        return None
    m = re.search(r'add-on[^;]*?=\s*([0-9.]+)\s*raw/km', row['basis'])
    if not m:
        raise SystemExit('running add-on not parseable: ' + name)
    return float(m.group(1))


def apply_fixed(name, base_fixed):
    """Apply the researched fixed-cost add-on to a general-freight base."""
    kind, amount = fixed_addon(name)
    if kind == 'add':
        return base_fixed + amount
    return rnd(Decimal(base_fixed) * amount)


def asset_stem(name):
    """Asset stem used to pair a specialist body with its general-freight sibling."""
    n = vf.normalise_name(name)
    suffixes = list(vf.CARGO_SUFFIXES) + ['tanker', 'food', 'liquid', 'cab']
    changed = True
    while changed:
        changed = False
        for suffix in sorted(suffixes, key=len, reverse=True):
            for sep in ('-', ''):
                if n.endswith(sep + suffix):
                    n = n[:-(len(suffix) + len(sep))]
                    changed = True
                    break
            if changed:
                break
    return n


def general_members(dat_file, stem):
    """General-body sections in one file sharing an asset stem."""
    return sorted(n for n, d in live.items()
                  if d['dat_file'] == dat_file and asset_stem(n) == stem
                  and by_name.get(n, {}).get('body') == 'general')


def trailer_stem(name):
    """Stem used by the trailer floor check in validate_vehicle_families.py."""
    fam = by_name[name]['family']
    return re.sub(r'-\d+$', '', fam)


# ------------------------------------------------------------------- Group M2
# (names, introduction year, true GCW in tonnes, reference km, overhaul share,
#  overhaul interval km, marque/specification adjustment).
TRACTORS = [
    (['ThornycroftQArticTractor'], 1924, 15.0, 40000, 0.45, 80000, 1.00),
    (['ThornycroftAmazonTractor'], 1933, 20.0, 40000, 0.45, 80000, 1.00),
    (['ScammellMechanicalHorse'], 1934, 6.0, 25000, 0.45, 80000, 1.00),
    (['ScammellScarab'], 1948, 6.0, 25000, 0.45, 80000, 1.00),
    (['ScammellTownsman'], 1967, 6.0, 25000, 0.30, 160000, 1.00),
    (['ScammellHighwayman'], 1955, 24.0, 40000, 0.38, 160000, 1.00),
    (['ScammellHandyman'], 1955, 26.0, 40000, 0.38, 160000, 1.00),
    (['ScammellCrusader'], 1968, 32.0, 40000, 0.30, 160000, 0.95),
    (['LeylandT45Roadtrain', 'LeylandT45RoadtrainMail'], 1978, 32.5, 40000, 0.30, 160000, 1.00),
    (['LeylandDAF85Artic', 'LeylandDAF85ArticMail'], 1988, 38.0, 40000, 0.25, 400000, 1.00),
    (['LeylandDAF95Artic', 'LeylandDAF95ArticMail'], 1987, 40.0, 40000, 0.25, 400000, 1.00),
    (['DAFCFArtic', 'DAFCFArticMail'], 2000, 38.0, 40000, 0.25, 400000, 1.00),
    (['DAFXFArtic', 'DAFXFArticMail'], 2000, 44.0, 40000, 0.25, 400000, 1.00),
]
M2_FIELDS = ['fixed_cost', 'runningcost', 'max_running_cost',
             'initial_overhaul_cost', 'max_overhaul_cost',
             'max_distance_between_overhauls']

for names, intro, gcw, ref_km, s_ov, km_ov, adj in TRACTORS:
    cap_eq = gcw / 1.45
    perkm_d = interp(ROAD_PERKM_LORRY, intro) * (cap_eq / 5.0) ** 0.45 * 0.65 * adj
    a_gross = (perkm_d / 240.0) * ref_km
    h = a_gross * (1.0 - s_ov)
    fixed = rnd((0.25 * h) / FIXED_GBP_YR)
    target_rc = ((0.75 * h) / ref_km) / RUN_GBP_KM
    rc, mrc = split_rc(target_rc, 1.17)
    mean_ov = s_ov * a_gross * (km_ov / ref_km)
    ov1 = raw_of_gbp(0.50 * mean_ov)
    ov2 = raw_of_gbp(1.50 * mean_ov)
    mdo = rnd(km_ov / KM_FACTOR)
    values = {'fixed_cost': fixed, 'runningcost': rc, 'max_running_cost': mrc,
              'initial_overhaul_cost': ov1, 'max_overhaul_cost': ov2,
              'max_distance_between_overhauls': mdo}
    basis = (
        'formula: true GCW %g t, capacity-equivalent mass %g t (GCW/1.45), '
        'per-km %.5f pence from the researched lorry line at %d, '
        '0.65 tractor share%s; routine head H=%.4f GBP1900/year split 0.25/0.75 '
        'with wear multiple 1.17; smooth overhaul share %.2f over %d km'
        % (gcw, cap_eq, perkm_d, intro, ' x %.2f specification factor' % adj if adj != 1.0 else '',
           h, s_ov, km_ov))
    for name in names:
        for field in M2_FIELDS:
            emit('M2', name, field, values[field], grade='DERIVED', method='derived',
                 confidence='medium' if adj == 1.0 else 'low',
                 basis=basis, source=PRICE_REPORT + '; ' + VEHICLE_MODEL,
                 conversion={'fixed_cost': CONV_FIXED, 'runningcost': CONV_RUN,
                             'max_running_cost': CONV_RUN,
                             'initial_overhaul_cost': CONV_OVERHAUL,
                             'max_overhaul_cost': CONV_OVERHAUL,
                             'max_distance_between_overhauls': CONV_KM}[field],
                 comment='GCW %g t, cap_eq %g t, H %.4f GBP1900/yr, mean_rc %.4f raw/km, '
                         'mean overhaul %.4f GBP1900, mdo %d'
                         % (gcw, cap_eq, h, target_rc, mean_ov, mdo),
                 klass='articulated tractor unit',
                 scope='non-steam articulated tractors and their mail siblings in New/bus/')


# ------------------------------------------------------------------- Group M3
# (dat file, name prefix, introduction year, bulk payload in tonnes, reference km).
# The trailer wear multiple is 1.19 and the refurbishment share is 0.30, leaving a
# routine head H = 0.70 x A_gross; the 0.33 refurbishment overhaul already in the
# live general-freight section is retained unchanged.
TRAILER_FAMILIES = [
    ('bus/lorry-trailers-early.dat', 'lorry-trailer-early-', 1900, 3.0, 25000),
    ('bus/lorry-trailers-5t.dat', 'lorry-trailer-5t-', 1907, 5.0, 25000),
    ('bus/thornycroft-q-artic.dat', 'ThornycroftQArtic', 1924, 10.0, 40000),
    ('bus/thornycroft-amazon.dat', 'ThornycroftAmazon', 1933, 14.0, 40000),
    ('bus/scammell-mechanical-horse.dat', 'ScammellMechHorseTrailer', 1934, 6.0, 25000),
    ('bus/scammell-1955-artic.dat', 'Scammell1955Trailer', 1955, 15.0, 40000),
    ('bus/scammell-crusader.dat', 'ScammellCrusaderTrailer', 1968, 20.0, 40000),
    ('bus/standard-artics.dat', 'StandardArticTrailer', 1978, 23.0, 40000),
    ('bus/large-artics.dat', 'LargeArticTrailer', 1987, 27.0, 40000),
]
M3_DONE = set()

for dat_file, prefix, intro, bulk_tons, ref_km in TRAILER_FAMILIES:
    perkm_d = interp(ROAD_PERKM_LORRY, intro) * (bulk_tons / 5.0) ** 0.45 * 0.35
    a_gross = (perkm_d / 240.0) * ref_km
    h = 0.70 * a_gross
    base_fixed = rnd((0.25 * h) / FIXED_GBP_YR)
    base_target_rc = ((0.75 * h) / ref_km) / RUN_GBP_KM
    base_rc, base_mrc = split_rc(base_target_rc, 1.19)
    members = sorted((n for n, d in live.items()
                      if d['dat_file'] == dat_file and n.startswith(prefix)
                      and not n.lower().endswith('tractor')),
                     key=str.lower)
    if not members:
        raise SystemExit('no trailer members for %s %s' % (dat_file, prefix))
    general = [n for n in members if by_name.get(n, {}).get('body') == 'general']
    if not general:
        raise SystemExit('no general-freight sibling for %s %s' % (dat_file, prefix))
    # Every general member carries the same 0.33 x cost refurbishment event; take the
    # highest so the specialist floor is met even if a stem holds more than one body.
    general_init = max(target_or_live(dat_file, n, 'initial_overhaul_cost') for n in general)
    general_max = max(target_or_live(dat_file, n, 'max_overhaul_cost') for n in general)
    for name in members:
        is_special = name in special_rows
        if is_special:
            fixed = apply_fixed(name, base_fixed)
            d_add = running_addon(name)
            if d_add is None:
                rc, mrc = base_rc, base_mrc
            else:
                rc, mrc = split_rc(base_target_rc + d_add, 1.19)
        else:
            fixed, rc, mrc = base_fixed, base_rc, base_mrc
        basis = (
            'formula: FTA 2016 35%% trailer share on %g t bulk at %d GBP1900 km basis; '
            'H=0.70 x A_gross after the 30%% refurbishment share, routine split 0.25/0.75 '
            'with trailer wear multiple 1.19%s'
            % (bulk_tons, intro,
               '; researched specialist physical add-on applied to that general-freight floor'
               if is_special else ''))
        emit('M3', name, 'fixed_cost', fixed, grade='DERIVED', method='derived',
             confidence='medium', basis=basis,
             source=SPECIAL_CSV + '; ' + VEHICLE_MODEL, conversion=CONV_FIXED,
             comment='bulk %g t, A_gross %.4f GBP1900/yr, H %.4f, target_rc %.4f raw/km'
                     % (bulk_tons, a_gross, h, base_target_rc),
             klass='general-freight semi-trailer' if not is_special else 'specialist-body semi-trailer',
             scope='drawbar and semi-trailers on the researched FTA line')
        for field, value in (('runningcost', rc), ('max_running_cost', mrc)):
            emit('M3', name, field, value, grade='DERIVED', method='derived',
                 confidence='medium', basis=basis,
                 source=SPECIAL_CSV + '; ' + VEHICLE_MODEL, conversion=CONV_RUN,
                 comment='split_rc(%.4f, 1.19) = %d/%d raw/km' % (
                     base_target_rc + (running_addon(name) or 0), rc, mrc),
                 klass='general-freight semi-trailer' if not is_special else 'specialist-body semi-trailer',
                 scope='drawbar and semi-trailers on the researched FTA line')
        if is_special:
            for field, value in (('initial_overhaul_cost', general_init),
                                 ('max_overhaul_cost', general_max)):
                emit('M3', name, field, value, grade='DERIVED', method='derived',
                     confidence='medium',
                     basis='formula: specialist-body trailer refurbishment overhaul equals the '
                           'general-freight sibling event; zero double-count of the separate '
                           '0.33 x cost refurbishment provision',
                     source=SPECIAL_CSV + '; ' + VEHICLE_MODEL,
                     conversion=CONV_OVERHAUL,
                     comment='overhaul equal to the general sibling (%d/%d raw)' % (
                         general_init, general_max),
                     anchor='mid-life',
                     klass='specialist-body semi-trailer',
                     scope='specialist bodies on the nine post-1895 trailer families')
            M3_DONE.add(name)


# ------------------------------------------------------------------- Group M4.1
# Modern light vans keep their researched general-freight routine head and are
# rebased from the 400,000 km HGV overhaul cycle to a 160,000 km van cycle.
MODERN_VAN_FILES = ('bus/ford-escort-van.dat', 'bus/ford-transit.dat',
                    'bus/leyland-daf-200.dat', 'bus/ford-transit-connect.dat')
M4_DONE = set()

for dat_file in MODERN_VAN_FILES:
    members = sorted((n for n, d in live.items() if d['dat_file'] == dat_file), key=str.lower)
    piece = [n for n in members if n.lower().endswith('piece')]
    if len(piece) != 1:
        raise SystemExit('expected one Piece section in %s' % dat_file)
    d = live[piece[0]]
    h_gen = (int(d['fixed_cost']) * FIXED_GBP_YR
             + (int(d['runningcost']) + int(d['max_running_cost'])) / 2 * 25000 * RUN_GBP_KM)
    a_gross = h_gen / (1 - 0.25)
    mean_ov = 0.25 * a_gross * (160000 / 25000)
    ov1 = raw_of_gbp(0.50 * mean_ov)
    ov2 = raw_of_gbp(1.50 * mean_ov)
    mdo = 2103
    for name in members:
        for field, value, conv in (
                ('initial_overhaul_cost', ov1, CONV_OVERHAUL),
                ('max_overhaul_cost', ov2, CONV_OVERHAUL),
                ('max_distance_between_overhauls', mdo, CONV_KM)):
            emit('M4', name, field, value, grade='DERIVED', method='derived',
                 confidence='medium',
                 basis='formula: general-freight routine head %.4f GBP1900/year kept, '
                       'overhaul share 0.25 rebase from the 400,000 km HGV cycle to the '
                       '160,000 km van cycle at 25,000 km/year (mdo 2103, 6.4 years)'
                       % h_gen,
                 source=PRICE_REPORT + '; ' + VEHICLE_MODEL, conversion=conv,
                 comment='H_gen %.4f, A_gross %.4f, mean overhaul %.4f GBP1900'
                         % (h_gen, a_gross, mean_ov),
                 klass='modern light van',
                 scope='modern 1986+ light vans and all their body variants')
        M4_DONE.add(name)


# ------------------------------------------------------------------- Group M4.2
# Pre-war light vans use their true payload rather than the Bucher-coded payload.
# The Cool body carries the researched 1.08 standing multiplier on fixed cost and
# takes the general sibling's running charge and overhaul event.
PREWAR_VANS = [
    ('bus/austin-seven-van.dat', 0.25),
    ('bus/morris-eight-van.dat', 0.25),
    ('bus/dennis-15cwt-van.dat', 0.75),
    ('bus/dennis-30cwt-van.dat', 1.50),
    ('bus/dennis-30cwt-van-pneumatic.dat', 1.50),
]

for dat_file, true_tons in PREWAR_VANS:
    members = sorted((n for n, d in live.items() if d['dat_file'] == dat_file), key=str.lower)
    piece = [n for n in members if n.lower().endswith('piece')]
    if len(piece) != 1:
        raise SystemExit('expected one Piece section in %s' % dat_file)
    intro = int(float(live[piece[0]]['intro_year']))
    perkm_d = interp(ROAD_PERKM_LORRY, intro) * (true_tons / 5.0) ** 0.45
    a_gross = (perkm_d / 240.0) * 25000.0
    h = a_gross * (1 - 0.45)
    base_fixed = rnd((0.25 * h) / FIXED_GBP_YR)
    base_rc, base_mrc = split_rc(((0.75 * h) / 25000.0) / RUN_GBP_KM, 1.13)
    mean_ov = 0.45 * a_gross * (80000 / 25000)
    ov1 = raw_of_gbp(0.50 * mean_ov)
    ov2 = raw_of_gbp(1.50 * mean_ov)
    mdo = 1051
    for name in members:
        is_cool = 'cool' in name.lower()
        fixed = rnd(Decimal(base_fixed) * Decimal('1.08')) if is_cool else base_fixed
        basis = (
            'formula: true payload %g t at %d GBP1900 per km basis, per-km %.5f pence, '
            'overhaul share 0.45 over 80,000 km, routine split 0.25/0.75 with wear '
            'multiple 1.13%s'
            % (true_tons, intro, perkm_d,
               '; R1 insulated-body fixed-cost standing-add-on factor 1.08' if is_cool else ''))
        for field, value, conv in (
                ('fixed_cost', fixed, CONV_FIXED),
                ('runningcost', base_rc, CONV_RUN),
                ('max_running_cost', base_mrc, CONV_RUN),
                ('initial_overhaul_cost', ov1, CONV_OVERHAUL),
                ('max_overhaul_cost', ov2, CONV_OVERHAUL),
                ('max_distance_between_overhauls', mdo, CONV_KM)):
            emit('M4', name, field, value, grade='DERIVED', method='derived',
                 confidence='medium', basis=basis,
                 source=SPECIAL_CSV + '; ' + PRICE_REPORT, conversion=conv,
                 comment='true tons %.2f, intro %d, H %.4f GBP1900/yr, mdo %d'
                         % (true_tons, intro, h, mdo),
                 klass='pre-war light van',
                 scope='pre-war light vans with their true payload')
        M4_DONE.add(name)


# ------------------------------------------------------------------- Group M4.3
# Scammell Routeman: replace the 1955 56 per cent deduction cliff with a smooth
# 0.38 overhaul share and a 160,000 km (100,000 mile) major overhaul interval.
ROUTEMAN_FILE = 'bus/scammell-routeman.dat'
routeman = sorted((n for n, d in live.items() if d['dat_file'] == ROUTEMAN_FILE), key=str.lower)
intro, bulk_tons, ref_km, s_ov, km_ov = 1955, 16.0, 40000.0, 0.38, 160000.0
perkm_d = interp(ROAD_PERKM_LORRY, intro) * (bulk_tons / 5.0) ** 0.45
a_gross = (perkm_d / 240.0) * ref_km
h = a_gross * (1 - s_ov)
base_fixed = rnd((0.25 * h) / FIXED_GBP_YR)
base_target_rc = ((0.75 * h) / ref_km) / RUN_GBP_KM
base_rc, base_mrc = split_rc(base_target_rc, 1.15)
mean_ov = s_ov * a_gross * (km_ov / ref_km)
ov1 = raw_of_gbp(0.50 * mean_ov)
ov2 = raw_of_gbp(1.50 * mean_ov)
mdo = 2103
for name in routeman:
    is_special = name in special_rows
    fixed = apply_fixed(name, base_fixed) if is_special else base_fixed
    d_add = running_addon(name) if is_special else None
    if d_add is None:
        rc, mrc = base_rc, base_mrc
    else:
        rc, mrc = split_rc(base_target_rc + d_add, 1.15)
    basis = (
        'formula: 1955 lorry per-km %.5f pence at 16 t Bulk payload, overhaul share '
        '0.38 over 160,000 km (mdo 2103), routine split 0.25/0.75 with wear multiple '
        '1.15%s'
        % (perkm_d, '; researched specialist physical add-on applied to that floor'
           if is_special else ''))
    for field, value, conv in (
            ('fixed_cost', fixed, CONV_FIXED),
            ('runningcost', rc, CONV_RUN),
            ('max_running_cost', mrc, CONV_RUN),
            ('initial_overhaul_cost', ov1, CONV_OVERHAUL),
            ('max_overhaul_cost', ov2, CONV_OVERHAUL),
            ('max_distance_between_overhauls', mdo, CONV_KM)):
        emit('M4', name, field, value, grade='DERIVED', method='derived',
             confidence='medium' if not is_special else 'low',
             basis=basis, source=SPECIAL_CSV + '; ' + PRICE_REPORT, conversion=conv,
             comment='overhaul and mdo held equal to ScammellRoutemanBulk',
             klass='rigid lorry' if not is_special else 'specialist-bodied rigid lorry',
             scope='Scammell Routeman rigid lorries')
    M4_DONE.add(name)


# ------------------------------------------------------------------- Group M5.1
# The 1971 Transit Mk1 minibus carries the same chassis keep as the Mk1 van plus a
# 10 per cent passenger-interior upkeep allowance.
MINIBUS = 'ford-transit-mk1-minibus'
for field, value in (
        ('fixed_cost', 175), ('runningcost', 4), ('max_running_cost', 4),
        ('initial_overhaul_cost', 26242), ('max_overhaul_cost', 78726),
        ('max_distance_between_overhauls', 2103)):
    emit('M5', MINIBUS, field, value, grade='DERIVED', method='derived',
         confidence='medium',
         basis='formula: routemaster-free car/taxi-to-van routing; base fixed_cost 159 '
               'x 1.10 passenger-interior factor = 175, routine and overhaul events '
               'copied from ford-transit-mk1-piece (26242/78726, mdo 2103)',
         source=PRICE_REPORT + '; ' + VEHICLE_MODEL,
         conversion={'fixed_cost': CONV_FIXED, 'runningcost': CONV_RUN,
                     'max_running_cost': CONV_RUN,
                     'initial_overhaul_cost': CONV_OVERHAUL,
                     'max_overhaul_cost': CONV_OVERHAUL,
                     'max_distance_between_overhauls': CONV_KM}[field],
         comment='same chassis keep as ford-transit-mk1-piece plus 10% interior upkeep',
         klass='van-derived minibus',
         scope='1971 Ford Transit Mk1 16-seat diesel minibus')


# ------------------------------------------------------------------- Group M5.2
TAXIS = [
    ('AustinTwelve-Taxi-1921', 1921, 0.35, 80000, 1051),
    ('AustinTwelve-Taxi-1939', 1939, 0.30, 120000, 1577),
]
for name, intro, s_ov, km_ov, mdo in TAXIS:
    true_tons = 0.50
    ref_km = 25000.0
    perkm_d = interp(ROAD_PERKM_LORRY, intro) * (true_tons / 5.0) ** 0.45
    a_gross = (perkm_d / 240.0) * ref_km
    h = a_gross * (1 - s_ov)
    fixed = rnd((0.25 * h) / FIXED_GBP_YR)
    target_rc = ((0.75 * h) / ref_km) / RUN_GBP_KM
    rc, mrc = split_rc(target_rc, 1.04)
    mean_ov = s_ov * a_gross * (km_ov / ref_km)
    ov1 = raw_of_gbp(0.50 * mean_ov)
    ov2 = raw_of_gbp(1.50 * mean_ov)
    values = {'fixed_cost': fixed, 'runningcost': rc, 'max_running_cost': mrc,
              'initial_overhaul_cost': ov1, 'max_overhaul_cost': ov2,
              'max_distance_between_overhauls': mdo}
    basis = (
        'formula: car/taxi routing at %.2f t true payload on the lorry per-km line at '
        '%d, overhaul share %.2f over %d km, routine split 0.25/0.75 with wear '
        'multiple 1.04' % (true_tons, intro, s_ov, km_ov))
    for field, value in values.items():
        emit('M5', name, field, value, grade='DERIVED', method='derived',
             confidence='medium', basis=basis,
             source=PRICE_REPORT + '; ' + VEHICLE_MODEL,
             conversion={'fixed_cost': CONV_FIXED, 'runningcost': CONV_RUN,
                         'max_running_cost': CONV_RUN,
                         'initial_overhaul_cost': CONV_OVERHAUL,
                         'max_overhaul_cost': CONV_OVERHAUL,
                         'max_distance_between_overhauls': CONV_KM}[field],
             comment='H %.4f GBP1900/yr, target_rc %.4f raw/km, mean overhaul %.4f GBP1900'
                     % (h, target_rc, mean_ov),
             klass='car-derived taxi',
             scope='Austin Twelve 1921 and 1939 taxi variants')


# ------------------------------------------------------------------- Group M5.3
# High-standee and articulated buses use length-equivalent seat counts in place of
# their seated-only payload. The bus overhaul decomposition is taken from the live
# optare-excel-2 / VolvoB7TL sections: 0.375 coach/bus overhaul share, mean overhaul
# = 0.375 x A_gross x 4.4, max = mean / 0.8125, initial = 0.625 x max, mdo 2891.
BUS_EFF_SEATS = {
    'mercedes-citaro': 48,
    'MercedesCitaroK': 38,
    'MercedesCitaroG(Front)': 75,
    'WrightStreetcar(Front)': 68,
    'WrightElectrocity': 38,
    'dennis-enviro200-8.9m': 31,
    'dennis-enviro-200-10.2m': 38,
    'Envrio200-10.8m-1-door': 40,
    'Envrio200-10.8m-2-door': 40,
    'OptareSolo': 29,
    'optare-solo-sr': 29,
    'OptareTempoSR': 46,
}
BUS_REAR = {'MercedesCitaroG(Rear)', 'WrightStreetcar(Rear)'}
BUS_FIELDS = ['fixed_cost', 'runningcost', 'max_running_cost',
              'initial_overhaul_cost', 'max_overhaul_cost',
              'max_distance_between_overhauls']
_BUS_CACHE: dict[int, dict] = {}


def bus_values(eff_seats):
    """Bus maintenance values for a length-equivalent seat count."""
    if eff_seats in _BUS_CACHE:
        return _BUS_CACHE[eff_seats]
    perkm_d = 0.37 * (eff_seats / 50.0) ** 0.25
    a_gross = (perkm_d / 240.0) * 50000.0
    h = a_gross * (1 - 0.375)
    fixed = rnd((0.25 * h) / FIXED_GBP_YR)
    target_rc = ((0.75 * h) / 50000.0) / RUN_GBP_KM
    rc, mrc = split_rc(target_rc, 1.18)
    mean_ov = 0.375 * a_gross * (220000.0 / 50000.0)
    max_gbp = mean_ov / 0.8125
    ov2 = raw_of_gbp(max_gbp)
    ov1 = raw_of_gbp(0.625 * max_gbp)
    out = {'fixed_cost': fixed, 'runningcost': rc, 'max_running_cost': mrc,
           'initial_overhaul_cost': ov1, 'max_overhaul_cost': ov2,
           'max_distance_between_overhauls': 2891,
           'a_gross': a_gross, 'target_rc': target_rc, 'mean_ov': mean_ov}
    _BUS_CACHE[eff_seats] = out
    return out

for name, eff in sorted(BUS_EFF_SEATS.items()):
    v = bus_values(eff)
    basis = (
        'formula: length-equivalent %d seats on the 1955+ bus line of 0.37 pence/km '
        'at 50,000 km/year; 0.375 overhaul share (routine split 0.25/0.75, wear '
        'multiple 1.18), overhaul mean 0.375 x A_gross x 4.4, initial/max ratio 0.625, '
        '220,000 km major overhaul (mdo 2891)' % eff)
    for field in BUS_FIELDS:
        emit('M5', name, field, v[field], grade='DERIVED', method='derived',
             confidence='medium', basis=basis,
             source=COACH_REPORT + '; ' + BUS_REPORT,
             conversion={'fixed_cost': CONV_FIXED, 'runningcost': CONV_RUN,
                         'max_running_cost': CONV_RUN,
                         'initial_overhaul_cost': CONV_OVERHAUL,
                         'max_overhaul_cost': CONV_OVERHAUL,
                         'max_distance_between_overhauls': CONV_KM}[field],
             comment='eff_seats %d, A_gross %.4f GBP1900/yr, target_rc %.4f raw/km, '
                     'mean overhaul %.4f GBP1900' % (eff, v['a_gross'], v['target_rc'], v['mean_ov']),
             klass='high-standee or articulated bus',
             scope='high-standee and articulated buses with length-equivalent seats')

for name in sorted(BUS_REAR):
    emit('M5', name, 'max_distance_between_overhauls', 0, grade='DERIVED',
         method='derived', confidence='medium',
         basis='formula: the rear section of an articulated bus carries no independent '
               'overhaul cycle; the leading section holds the 220,000 km event',
         source=COACH_REPORT + '; ' + VEHICLE_MODEL, conversion=CONV_KM,
         comment='articulated rear section, mdo set to 0',
         klass='articulated bus rear section',
         scope='articulated bus rear sections')


# ------------------------------------------------------------------- Group M5.4
# aec-rmc shares the Routemaster light-alloy body and the 0.900 maintenance factor
# in vehicle-adjustments.csv. The running ramp is re-split at the 1.13 coach wear
# multiple so both ends move by the same factor without inverting.
AEC_RMC = 'aec-rmc'
d = live[AEC_RMC]
old_fixed = int(d['fixed_cost'])
old_rc, old_mrc = int(d['runningcost']), int(d['max_running_cost'])
old_ov1, old_ov2 = int(d['initial_overhaul_cost']), int(d['max_overhaul_cost'])
new_mean = float(adjust_factor) * (old_rc + old_mrc) / 2
new_rc, new_mrc = split_rc(new_mean, 1.13)
rmc_old = {
    'fixed_cost': old_fixed, 'runningcost': old_rc, 'max_running_cost': old_mrc,
    'initial_overhaul_cost': old_ov1, 'max_overhaul_cost': old_ov2,
}
rmc_values = {
    'fixed_cost': rnd(Decimal(old_fixed) * adjust_factor),
    'runningcost': new_rc,
    'max_running_cost': new_mrc,
    'initial_overhaul_cost': rnd(Decimal(old_ov1) * adjust_factor),
    'max_overhaul_cost': rnd(Decimal(old_ov2) * adjust_factor),
}
for field, value in rmc_values.items():
    emit('M5', AEC_RMC, field, value, grade='DERIVED', method='derived',
         confidence='medium',
         basis='formula: Routemaster reliability adjustment factor 0.900 from '
               'vehicle-adjustments.csv applied to maintenance fields; running ramp '
               're-split at coach wear multiple 1.13',
         source=ADJUST_CSV + '; ' + COACH_REPORT,
         conversion={'fixed_cost': CONV_FIXED, 'runningcost': CONV_RUN,
                     'max_running_cost': CONV_RUN,
                     'initial_overhaul_cost': CONV_OVERHAUL,
                     'max_overhaul_cost': CONV_OVERHAUL}[field],
         comment='old %s = %d, new %s = %d' % (field, rmc_old[field], field, value),
         klass='coach',
         scope='AEC Routemaster Coach reliability adjustment')


# ------------------------------------------------------------------- Group M6
PACK_HORSES = ['pack-horse-bulk', 'pack-horse-piece', 'pack-horse-food',
               'pack-horse-long', 'pack-horse-liquid']
for name in PACK_HORSES:
    for field in ('cost', 'initial_overhaul_cost', 'max_overhaul_cost'):
        emit('M6', name, field, 282606, grade='DERIVED', method='derived',
             confidence='medium',
             basis='formula: two-horse pair keep and replacement 2 x 70 = 140 GBP1900 '
                   'at the measured horse price; 140 x 2018.617 = 282606 raw, '
                   'matching the pack-horse pair power=2 fixed_cost 7570',
             source=HORSE_REPORT + '; ' + PRICE_REPORT,
             conversion='GBP1900 x 2018.617 = raw cost field',
             comment='pair capital and replacement overhaul aligned to the 2-horse pair',
             klass='pack horse pair',
             scope='pack-horse variants in bus/pack-horses.dat')

emit('M6', 'StageCoach', 'cost', 272513, grade='DERIVED', method='derived',
     confidence='medium',
     basis='formula: stagecoach class value 135 GBP1900 x 2018.617 = 272513 raw, '
           'matching the five other stage and mail coaches',
     source=HORSE_REPORT + '; ' + PRICE_REPORT,
     conversion='GBP1900 x 2018.617 = raw cost field',
     comment='stagecoach class capital',
     klass='stagecoach', scope='horse-drawn stagecoach class')

emit('M6', 'StageCoach', 'fixed_cost', 7570, grade='DERIVED', method='derived',
     confidence='medium',
     basis='formula: measured 90 GBP1900/year pair keep x 1 / 0.01188936 = 7570 raw, '
           'the same keep as the two-horse pair',
     source=HORSE_REPORT, conversion=CONV_FIXED,
     comment='annual keep aligned to the two-horse pair',
     klass='stagecoach', scope='horse-drawn stagecoach class')

emit('M6', 'hansom-cab', 'cost', 104968, grade='DERIVED', method='derived',
     confidence='medium',
     basis='formula: measured new cab price 52 GBP1900 (research pricing report 28 '
           'line 244, band 35-55 GBP1900) x 2018.617 = 104968 raw, matching HackneyCarriage',
     source=HORSE_REPORT + '; ' + PRICE_REPORT,
     conversion='GBP1900 x 2018.617 = raw cost field',
     comment='cab capital aligned to the measured new cab price',
     klass='horse-drawn cab', scope='hansom cab and Hackney carriage class')

OMNIBUSES = ['OmnibusSingle', 'omnibus-single-small', 'OmnibusDoubleKnifeboard',
             'omnibus-double-knifeboard-later', 'OmnibusDoubleGardenseat']
for name in OMNIBUSES:
    emit('M6', name, 'fixed_cost', 2944, grade='DERIVED', method='derived',
         confidence='low',
         basis='formula: 35 GBP1900/year omnibus upkeep from the LGOC 1879 coachbuilding '
               'wage line (250 GBP/week over 600 omnibuses = 21.7 GBP/omnibus-year wages '
               'plus timber, paint and wheels), consistent with a 12-year omnibus life; '
               '35 / 0.01188936 = 2944 raw',
         source=HORSE_REPORT + '; individual-price-rows.csv',
         conversion=CONV_FIXED,
         comment='annual omnibus keep 35 GBP1900/year',
         klass='horse omnibus', scope='five horse omnibus bodies')


# ------------------------------------------------------------------- Group M1
# A specialist body's purchase price, fixed cost and running charge keep the values
# researched in the 2026-12-07 table. Only the overhaul event is deduplicated: it is
# set to the post-fix general-freight event of the same asset stem, so the separate
# refurbishment provision is not counted twice.
M1_DONE = set()
for name in sorted(special_rows):
    if name in M3_DONE or name in M4_DONE:
        continue
    if name not in live:
        raise SystemExit('M1 specialist not in live tree: ' + name)
    dat_file = live[name]['dat_file']
    stem = asset_stem(name)
    general = general_members(dat_file, stem)
    if not general:
        raise SystemExit('M1 general sibling missing for %s (%s, %s)' % (name, dat_file, stem))
    gen_init = max(target_or_live(dat_file, n, 'initial_overhaul_cost') for n in general)
    gen_max = max(target_or_live(dat_file, n, 'max_overhaul_cost') for n in general)
    for field, value in (('initial_overhaul_cost', gen_init), ('max_overhaul_cost', gen_max)):
        emit('M1', name, field, value, grade='DERIVED', method='derived',
             confidence='medium',
             basis='formula: specialist-body refurbishment overhaul equals the '
                   'general-freight sibling event on the same asset stem; researched '
                   'fixed and running charges kept unchanged, zero double-count',
             source=SPECIAL_CSV + '; ' + VEHICLE_MODEL,
             conversion=CONV_OVERHAUL,
             comment='general sibling(s) %s: %d/%d raw' % (','.join(general), gen_init, gen_max),
             klass='specialist road body',
             scope='specialist sections not handled by M3 or M4')
    M1_DONE.add(name)


# ------------------------------------------------------------------- write
with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    w.writerows(rows)

print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
by_group = Counter(r['group'] for r in rows)
by_field = Counter((r['group'], r['field']) for r in rows)
for group in ('M1', 'M2', 'M3', 'M4', 'M5', 'M6'):
    print('  group %s: %d rows (fixed=%d running=%d mrc=%d ov1=%d ov2=%d mdo=%d cost=%d)'
          % (group, by_group[group], by_field[(group, 'fixed_cost')],
             by_field[(group, 'runningcost')], by_field[(group, 'max_running_cost')],
             by_field[(group, 'initial_overhaul_cost')],
             by_field[(group, 'max_overhaul_cost')],
             by_field[(group, 'max_distance_between_overhauls')],
             by_field[(group, 'cost')]))
print('objects touched: %d' % len({(r['dat_file'], r['base_name']) for r in rows}))

# A compact before/after verification table, one representative per group.
WATCH = [
    'DAFXFArtic', 'LargeArticTrailerBulk', 'LargeArticTrailerLivestock',
    'FordEscortPiece', 'AustinSevenPiece', 'ScammellRoutemanBulk',
    'ScammellRoutemanLivestock', 'ford-transit-mk1-minibus', 'AustinTwelve-Taxi-1921',
    'mercedes-citaro', 'aec-rmc', 'pack-horse-bulk', 'StageCoach', 'OmnibusSingle',
    'EagleTrailerCool',
]
print('\nkey before -> after values')
print('  %-34s %-30s %-12s %-12s' % ('object', 'field', 'before', 'after'))
for name in WATCH:
    for row in rows:
        if row['base_name'] == name and row['field'] in (
                'fixed_cost', 'runningcost', 'initial_overhaul_cost',
                'max_overhaul_cost', 'max_distance_between_overhauls', 'cost'):
            d_live = live[name]
            before = (d_live.get(row['field'], '') or '0').strip()
            print('  %-34s %-30s %-12s %-12s'
                  % (name, row['field'], before, row['value']))
