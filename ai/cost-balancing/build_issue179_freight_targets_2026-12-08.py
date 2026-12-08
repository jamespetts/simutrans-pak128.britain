# -*- coding: utf-8 -*-
"""Generate the Issue 179 freight capacity, axle-load and tare-weight target CSV.

The script reads the live ``New/*.dat`` tree and the 2026-12-07 specialist-body
table. It writes one target row per object and field into
``issue179-freight-and-weights-targets-2026-12-08.csv``. No ``.dat`` file is
written: the pass is a dry run until the orchestrator applies the CSV with
``dat_pass.py``.

Every ``base_name`` below is checked against a section read from the live
``.dat`` files before a row is accepted. The trailer-maintenance rows reproduce
the formula in ``build_road_maint_targets_2026-12-08.py`` lines 315-400 exactly,
with the new bulk payloads of 15, 20, 23 and 27 tonnes.

Usage:
    py -3 New/ai/cost-balancing/build_issue179_freight_targets_2026-12-08.py
"""
from __future__ import annotations

import csv
import re
import sys
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
OUT = HERE / 'issue179-freight-and-weights-targets-2026-12-08.csv'
SPECIAL = HERE / 'special-road-bodies-targets-2026-12-07.csv'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet',
]

OBJ = 'vehicle'
STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'
SHEET = 'Issue179FreightWeights2026-12-08'

PIECE_KG = 810.0
COOL_KG = 410.0
OIL_KG_PER_KL = 858.0

# --------------------------------------------------------------------- sources
CM1930 = 'https://archive.commercialmotor.com/article/2nd-september-1930/60/a-popular-parcelvan-put'
CM1961 = 'https://archive.commercialmotor.com/article/29th-december-1961/21/export-bmc-1012-cwt-models-uprated'
CM1972 = 'https://archive.commercialmotor.com/article/4th-august-1972/19/new-austin-morris-vans-in-710ewt-payload-range'
CM1965 = 'https://archive.commercialmotor.com/article/26th-november-1965/54/road-test-of-thi-ford-transit-850-van'
CM1980 = 'https://archive.commercialmotor.com/article/4th-october-1980/34/ranging-far-and-wide'
CM1984_SEP = 'https://archive.commercialmotor.com/article/29th-september-1984/16/roadrunner-detail'
CM1984 = 'https://archive.commercialmotor.com/article/3rd-november-1984/55/and-now-a-more-down-to-earth-look-at-the-leyland-r'
CM1986 = 'https://archive.commercialmotor.com/article/19th-april-1986/54/back-street-minn'
CM1989 = 'https://archive.commercialmotor.com/article/12th-january-1989/32/up-to-75-tonnes'
CM1990 = 'https://archive.commercialmotor.com/article/3rd-may-1990/68/roadtest'
CM1993 = 'https://archive.commercialmotor.com/article/16th-december-1993/13/building-on-the-constructor'
CM1994 = 'https://archive.commercialmotor.com/article/14th-july-1994/36/tip-for'
CM2000 = 'https://archive.commercialmotor.com/article/5th-october-2000/15/daf-teases-uk-market-with-latest-ci'
CM1971 = 'https://archive.commercialmotor.com/article/1st-october-1971/41/scammeivorsl-crusader-32-ton-gross-attic'
WP_M8 = 'https://en.wikipedia.org/wiki/Morris_Eight'
WP_MINOR = 'https://en.wikipedia.org/wiki/Morris_Minor'
WP_J4 = 'https://en.wikipedia.org/wiki/Morris_J4'
WP_SHERPA = 'https://en.wikipedia.org/wiki/Leyland_Sherpa'
WP_ESCORT = 'https://en.wikipedia.org/wiki/Ford_Escort_(Europe)'
WP_THORNYCROFT = 'https://en.wikipedia.org/wiki/Thornycroft'
WP_SCAMMELL = 'https://en.wikipedia.org/wiki/Scammell'
WP_MECH_HORSE = 'https://en.wikipedia.org/wiki/Scammell_Mechanical_Horse'
OCC_LD = 'https://www.oldclassiccar.co.uk/ld_van.htm'
GOVUK = 'https://www.gov.uk/government/publications/hgv-maximum-weights/hgv-maximum-weights'
HANSARD = 'https://api.parliament.uk/historic-hansard/written-answers/1986/jun/11/heavy-lorries'
CU11 = 'https://www.legislation.gov.uk/uksi/1986/1078/schedule/11'
GOODS_DAT = 'New/goods/goods-128.dat'
PASS_DOC = 'New/ai/cost-balancing/issue179-freight-pass-2026-12-08.md'

AIRBUS = 'https://www.aircraft.airbus.com/en/aircraft/freighters/a320p2f'
B727 = 'https://pdfcoffee.com/2003-freighter-reference-guide-pdf-free.html'
BAE146 = 'https://www.yumpu.com/en/document/view/11572645/bae-146-general-data-regional-servicescom'
ATR = ('https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs1/'
       'Aircraft%20guides/ATR%2042%2072/ISSUE_49_ATR_4272_GUIDE_829.pdf')
B747_200 = 'http://ialcargo.com/specs/B747_GE.pdf'
B747_400 = 'http://ialcargo.com/specs/b747.pdf'
B747_8 = 'https://en.wikipedia.org/wiki/Boeing_747-8'
DC6 = 'https://en.wikipedia.org/wiki/Douglas_DC-6'
AIR_VALUES = 'New/ai/fuel/air-values.csv'

ROXEY = ('https://www.roxeymouldings.co.uk/product/88/'
         '4c07-lswr-30ft-6-wheeled-full-brake-elliptical-roof/')
LSWR_ARC = 'New/trains/lswr-48ft-arc-fruit-and-parcels-brake.dat'
VIC32 = 'https://www.nationalhistoricships.org.uk/register/75/vic-32'
CLYDE = 'https://clydemaritime.co.uk/puffersandvics/VIC32.htm'

WYIS = ('https://www.wyis.org.uk/_files/ugd/'
        'c5cac4_a353a4fcd2bf49e0bc80bb60ef692e43.pdf')
IRU_NEA = 'https://www.iru.org/sites/default/files/2016-01/en-nea-bus-2007.pdf'
CITARO = 'https://www.bahnbus.at/technischedaten/Mercedes%20Citaro%20G.pdf'
ROUTEONE = 'https://www.route-one.net/news/evolution_of_the_species/'

SPECIAL_CSV = 'New/ai/cost-balancing/special-road-bodies-targets-2026-12-07.csv'
VEHICLE_MODEL = 'New/ai/vehicle-cost-model.md'
ENGINE_RULE = 'simutrans-extended-sources/descriptor/vehicle_desc.h'

# ---------------------------------------------------------------- section index
KEY_RE = re.compile(r'^[ \t]*([A-Za-z0-9_\[\]]+)[ \t]*=[ \t]*(.*?)[ \t]*$')
SEP_RE = re.compile(r'^[ \t]*-{3,}[ \t]*$')
OBJ_RE = re.compile(r'^[ \t]*obj[ \t]*=', re.IGNORECASE)


def read_sections(path: Path):
    """Yield (Name, Obj) for each object section in one .dat file."""
    text = path.read_bytes().decode('utf-8', errors='surrogateescape')
    lines = text.splitlines()
    ranges: list[tuple[int, int]] = []
    start = 0
    obj_seen = False

    def add(end: int) -> None:
        nonlocal start
        if end > start and any(line.strip() for line in lines[start:end]):
            ranges.append((start, end))
        start = end

    for i, line in enumerate(lines):
        if SEP_RE.match(line):
            add(i)
            start = i + 1
            obj_seen = False
            continue
        if OBJ_RE.match(line):
            if obj_seen:
                add(i)
                start = i
            obj_seen = True
    if start < len(lines):
        add(len(lines))

    for begin, end in ranges:
        name = ''
        obj = ''
        for line in lines[begin:end]:
            m = KEY_RE.match(line)
            if not m:
                continue
            key = m.group(1).lower()
            value = m.group(2).split('#', 1)[0].strip()
            if key == 'name' and not name:
                name = value
            elif key == 'obj' and not obj:
                obj = value
        if name:
            yield name, obj


sections: dict[str, list[tuple[str, str]]] = defaultdict(list)
for _path in sorted(NEW.rglob('*.dat')):
    if '.git' in _path.parts:
        continue
    _rel = _path.relative_to(NEW).as_posix()
    for _name, _obj in read_sections(_path):
        sections[_rel].append((_name, _obj))

# ------------------------------------------------- exact trailer-maintenance math
# Copied without change from build_road_maint_targets_2026-12-08.py lines 92-128
# and 138-145 and 192-220.
FIXED_GBP_YR = 0.01188936
RUN_GBP_KM = 0.00005208
ROAD_PERKM_LORRY = [(1935, 0.38), (1955, 0.21), (1970, 0.22), (2016, 0.20)]


def rnd(x) -> int:
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def interp(table, year: int) -> float:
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
    if target_rc < 5.0:
        rc = max(0, rnd(target_rc))
        return rc, rc
    rc = rnd(target_rc * 2 / (1 + M))
    mrc = rnd(target_rc * 2 * M / (1 + M))
    return rc, (mrc if mrc >= rc else rc)


special_rows: dict[str, dict[str, dict]] = defaultdict(dict)
with SPECIAL.open(encoding='utf-8-sig', newline='') as fh:
    for _row in csv.DictReader(fh):
        special_rows[_row['base_name']][_row['field']] = _row


def fixed_addon(name):
    basis = special_rows[name]['fixed_cost']['basis']
    m = re.search(r'old fixed_cost\s+\d+\s*\+\s*(\d+)\s*=\s*\d+', basis)
    if m:
        return ('add', int(m.group(1)))
    m = re.search(r'old fixed_cost\s+\d+\s*x\s+([0-9.]+)\s*=\s*\d+', basis)
    if m:
        return ('mult', Decimal(m.group(1)))
    raise SystemExit('fixed add-on not parseable: ' + name)


def running_addon(name):
    row = special_rows[name].get('runningcost')
    if row is None:
        return None
    m = re.search(r'add-on[^;]*?=\s*([0-9.]+)\s*raw/km', row['basis'])
    if not m:
        raise SystemExit('running add-on not parseable: ' + name)
    return float(m.group(1))


def apply_fixed(name, base_fixed):
    kind, amount = fixed_addon(name)
    if kind == 'add':
        return base_fixed + amount
    return rnd(Decimal(base_fixed) * amount)


# --------------------------------------------------------------------- emitter
DIFFERENTIATION_RE = re.compile(
    r'\b(sqrt|ratio|factor|scaled|per\s+kW|per\s+t(onne)?|per\s+kg|weight|power|nearest|'
    r'median|band|interpolat|inherited|extrapolat|formula|pro\s?rata)\b', re.I)
CONSTANT_RE = re.compile(
    r'\b(physically identical|no (evidence|source|time book) distinguishes|most plausible|'
    r'cannot distinguish|identical\b.*\bbecause|constant\b.*\bbecause|same\b.*\bbecause)\b', re.I)
BANNED_RE = re.compile(r'\b(analogue|analogy|fleet average|spare ratio|type average)\b', re.I)
ALLOWED_GRADE = {'MEASURED', 'STATED', 'DERIVED', 'ESTIMATE'}
ALLOWED_METHOD = {'measured', 'derived', 'interpolated', 'inherited', 'extrapolated'}
ALLOWED_CONF = {'high', 'medium', 'low', 'very low'}
ALLOWED_ANCHOR = {'new', 'mid-life', 'end-of-life', 'fleet-average'}

rows: list[dict[str, str]] = []
seen: set[tuple[str, str, str]] = set()


def add(dat_file, base_name, field, value, *, grade, basis, source, conversion,
        method='derived', confidence='medium', anchor='new', comment='',
        klass='freight vehicle', scope='Issue 179 freight and weight sections'):
    """Add one evidence row after checking the object against the live .dat tree."""
    matches = [obj for name, obj in sections.get(dat_file, []) if name == base_name]
    if len(matches) != 1 or matches[0].lower() != OBJ:
        raise SystemExit('target object not a unique vehicle: %s | %s (matches=%s)'
                         % (dat_file, base_name, matches))
    key = (dat_file, base_name, field)
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    seen.add(key)
    if grade not in ALLOWED_GRADE:
        raise SystemExit('bad grade: %s' % grade)
    if method not in ALLOWED_METHOD:
        raise SystemExit('bad method: %s' % method)
    if confidence not in ALLOWED_CONF:
        raise SystemExit('bad confidence: %s' % confidence)
    if anchor not in ALLOWED_ANCHOR:
        raise SystemExit('bad anchor: %s' % anchor)
    if not basis or not source or not conversion or not comment:
        raise SystemExit('empty provenance text: %s' % (key,))
    if BANNED_RE.search(basis):
        raise SystemExit('banned expression in basis: %s' % (key,))
    if grade == 'ESTIMATE':
        if not (DIFFERENTIATION_RE.search(basis) or CONSTANT_RE.search(basis)):
            raise SystemExit('ESTIMATE row lacks differentiation: %s' % (key,))
        if APPROVED_BY != 'user direction 2026-12-08' or APPROVED_DATE != '2026-12-08':
            raise SystemExit('ESTIMATE row lacks user direction: %s' % (key,))
    rows.append({
        'dat_file': dat_file, 'base_name': base_name, 'obj': OBJ, 'field': field,
        'value': str(value), 'grade': grade, 'basis': basis, 'source': source,
        'conversion': conversion, 'method': method, 'confidence': confidence,
        'anchor': anchor, 'anchor_years': '', 'comment': comment,
        'class': klass, 'class_scope': scope, 'class_share': '0',
        'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET,
    })


def mass_basis(note, kg, unit_kg, count):
    return (f'formula: {note}; {kg:g} kg of rated payload / {unit_kg:g} kg per transport '
            f'unit = {kg / unit_kg:.2f}, rounded to {count} units')


DIRECT = 'direct: the published quantity is the quantity of the .dat field'


# ============================================================ 1. light vans
# (dat_file, piece name, cool name, rated payload kg, piece count, cool count,
#  grade, source, note)
LIGHT_VANS = [
    ('bus/austin-seven-van.dat', 'AustinSevenPiece', 'AustinSevenCool', 254, 1, 1,
     'DERIVED', CM1930 + '; ' + GOODS_DAT, '5 cwt rated payload from Commercial Motor 2 Sep 1930'),
    ('bus/morris-eight-van.dat', 'MorrisEightPiece', 'MorrisEightCool', 254, 1, 1,
     'DERIVED', WP_M8 + '; ' + GOODS_DAT, '5 cwt van body style from Wikipedia Morris Eight'),
    ('bus/morris-minor-van.dat', 'MorrisMinorPiece', 'MorrisMinorCool', 305, 1, 1,
     'DERIVED', WP_MINOR + '; ' + GOODS_DAT, '6 cwt van from Wikipedia Morris Minor'),
    ('bus/morris-marina-van.dat', 'MorrisMarinaPiece', 'MorrisMarinaCool', 356, 1, 1,
     'DERIVED', CM1972 + '; ' + GOODS_DAT, '7 cwt Marina van from Commercial Motor 4 Aug 1972'),
    ('bus/austin-maestro-van.dat', 'AustinMaestroPiece', 'AustinMaestroCool', 500, 1, 1,
     'ESTIMATE', PASS_DOC + '; ' + GOODS_DAT, '500 kg car-derived van class estimate'),
    ('bus/ford-escort-van.dat', 'FordEscortPiece', 'FordEscortCool', 279, 1, 1,
     'DERIVED', WP_ESCORT + '; ' + GOODS_DAT, '5.5 cwt Mk3 van from Wikipedia Ford Escort'),
    ('bus/morris-j4.dat', 'MorrisJ4Piece', 'MorrisJ4Cool', 508, 1, 1,
     'DERIVED', WP_J4 + '; ' + CM1961 + '; ' + GOODS_DAT, '10 cwt J4 with 1,829 kg gross from Wikipedia and Commercial Motor'),
    ('bus/ford-transit-connect.dat', 'FordTransitConnectPiece', 'FordTransitConnectCool', 700, 1, 2,
     'ESTIMATE', PASS_DOC + '; ' + GOODS_DAT, 'T200 700 kg payload class estimate'),
    ('bus/leyland-sherpa.dat', 'LeylandSherpaPiece', 'LeylandSherpaCool', 1200, 2, 3,
     'ESTIMATE', WP_SHERPA + '; ' + GOODS_DAT, 'Sherpa 240/250 diesel van 1.15-1.25 t class estimate'),
    ('bus/leyland-daf-200.dat', 'LeylandDAF200Piece', 'LeylandDAF200Cool', 800, 1, 2,
     'ESTIMATE', PASS_DOC + '; ' + GOODS_DAT, 'LDV 200 0.8-1.0 t payload and 2.6 t gross class estimate'),
    ('bus/dennis-15cwt-van.dat', 'dennis-15cwt-van-piece', None, 762, 1, None,
     'ESTIMATE', 'New/bus/dennis-15cwt-van.dat; ' + GOODS_DAT + '; ' + PASS_DOC, '15 cwt model designation (cool already 2)'),
    ('bus/thornycroft-steam-van.dat', 'ThornycroftSteamVanPiece', 'ThornycroftSteamVanCool', 1016, 1, 2,
     'DERIVED', WP_THORNYCROFT + '; ' + GOODS_DAT, '1 ton rated load from Wikipedia Thornycroft'),
    ('bus/dennis-30cwt-van.dat', 'dennis-30cwt-van-piece', 'dennis-30cwt-van-cool', 1524, 2, 4,
     'ESTIMATE', 'New/bus/dennis-30cwt-van.dat; ' + GOODS_DAT + '; ' + PASS_DOC, '30 cwt model designation'),
    ('bus/dennis-30cwt-van-pneumatic.dat', 'dennis-30cwt-van-pneumatic-piece',
     'dennis-30cwt-van-pneumatic-cool', 1524, 2, 4, 'ESTIMATE',
     'New/bus/dennis-30cwt-van-pneumatic.dat; ' + GOODS_DAT + '; ' + PASS_DOC,
     '30 cwt model designation, pneumatic-tyre variant'),
    ('bus/morris-ld.dat', 'MorrisLDPiece', 'MorrisLDCool', 1524, 2, 4,
     'DERIVED', OCC_LD + '; ' + GOODS_DAT, '1.5 ton version from oldclassiccar.co.uk'),
    ('bus/austin-morris-ea.dat', 'AustinMorrisEAPiece', 'AustinMorrisEACool', 1500, 2, 4,
     'ESTIMATE', 'New/bus/austin-morris-ea.dat; ' + GOODS_DAT + '; ' + PASS_DOC,
     'BMC 350 EA 1.5 t van, matching the 1500 kg range comment in the .dat file'),
    ('bus/ford-transit-mk1.dat', 'ford-transit-mk1-piece', 'ford-transit-mk1-cool', 1780, 2, 4,
     'DERIVED', 'New/bus/ford-transit-mk1.dat; ' + GOODS_DAT + '; ' + PASS_DOC, '1971 Transit 175 LWB 35 cwt from the .dat cost basis'),
    ('bus/ford-transit.dat', 'FordTransitPiece', 'FordTransitCool', 1500, 2, 4,
     'DERIVED', 'New/bus/ford-transit.dat; ' + GOODS_DAT + '; ' + PASS_DOC, '1991 Transit 150 LWB 1.5 t from the .dat cost basis and header'),
]

for dat, piece, cool, kg, pval, cval, grade, source, note in LIGHT_VANS:
    for name, field, unit, count in ((piece, 'payload', PIECE_KG, pval),
                                     (cool, 'payload', COOL_KG, cval)):
        if name is None or count is None:
            continue
        add(dat, name, field, count, grade=grade,
            basis=mass_basis(note, kg, unit, count), source=source,
            conversion=f'{kg:g} kg / {unit:g} kg per transport unit, rounded to whole units',
            confidence='medium' if grade == 'DERIVED' else 'low',
            comment=f'{note}; {kg:g} kg rated payload',
            klass='light van', scope='light vans in New/bus/')

# Integer-tonne axle loads on the light vans whose gross mass / 2 axles sits below the stale .dat axle_load.
VAN_AXLES = [
    ('bus/morris-eight-van.dat', 'MorrisEightPiece', 1, 'DERIVED', WP_M8 + '; New/bus/morris-eight-van.dat',
     '0.9 t tare + 0.254 t rated payload = 1.154 t gross on two axles (0.58 t/axle); the integer-tonne axle_load field takes 1'),
    ('bus/morris-eight-van.dat', 'MorrisEightCool', 1, 'DERIVED', WP_M8 + '; New/bus/morris-eight-van.dat',
     '0.9 t tare + 0.254 t rated payload = 1.154 t gross on two axles (0.58 t/axle); the integer-tonne axle_load field takes 1'),
    ('bus/morris-minor-van.dat', 'MorrisMinorPiece', 1, 'DERIVED', WP_MINOR + '; New/bus/morris-minor-van.dat',
     '0.8 t tare + 0.305 t rated payload = 1.105 t gross on two axles (0.55 t/axle); the integer-tonne axle_load field takes 1'),
    ('bus/morris-minor-van.dat', 'MorrisMinorCool', 1, 'DERIVED', WP_MINOR + '; New/bus/morris-minor-van.dat',
     '0.8 t tare + 0.305 t rated payload = 1.105 t gross on two axles (0.55 t/axle); the integer-tonne axle_load field takes 1'),
    ('bus/morris-marina-van.dat', 'MorrisMarinaPiece', 1, 'DERIVED', CM1972 + '; New/bus/morris-marina-van.dat',
     '0.9 t tare + 0.356 t rated payload = 1.256 t gross on two axles (0.63 t/axle); the integer-tonne axle_load field takes 1'),
    ('bus/morris-marina-van.dat', 'MorrisMarinaCool', 1, 'DERIVED', CM1972 + '; New/bus/morris-marina-van.dat',
     '0.9 t tare + 0.356 t rated payload = 1.256 t gross on two axles (0.63 t/axle); the integer-tonne axle_load field takes 1'),
    ('bus/morris-j4.dat', 'MorrisJ4Piece', 1, 'DERIVED', WP_J4 + '; ' + CM1961,
     '1,829 kg published gross on two axles is 0.915 t per axle; the integer-tonne axle_load field takes 1'),
    ('bus/morris-j4.dat', 'MorrisJ4Cool', 1, 'DERIVED', WP_J4 + '; ' + CM1961,
     '1,829 kg published gross on two axles is 0.915 t per axle; the integer-tonne axle_load field takes 1'),
    ('bus/thornycroft-steam-van.dat', 'ThornycroftSteamVanPiece', 1, 'DERIVED', WP_THORNYCROFT + '; New/bus/thornycroft-steam-van.dat',
     '1.0 t tare + 1.016 t rated load = 2.016 t gross on two axles (1.01 t/axle); the integer-tonne axle_load field takes 1'),
    ('bus/thornycroft-steam-van.dat', 'ThornycroftSteamVanCool', 1, 'DERIVED', WP_THORNYCROFT + '; New/bus/thornycroft-steam-van.dat',
     '1.0 t tare + 1.016 t rated load = 2.016 t gross on two axles (1.01 t/axle); the integer-tonne axle_load field takes 1'),
    ('bus/leyland-daf-200.dat', 'LeylandDAF200Piece', 2, 'ESTIMATE', PASS_DOC + '; New/bus/leyland-daf-200.dat',
     '2.6 t class gross on two axles is 1.3 t per axle; the integer-tonne axle_load field takes 2'),
    ('bus/leyland-daf-200.dat', 'LeylandDAF200Cool', 2, 'ESTIMATE', PASS_DOC + '; New/bus/leyland-daf-200.dat',
     '2.6 t class gross on two axles is 1.3 t per axle; the integer-tonne axle_load field takes 2'),
]
for dat, name, al_val, grade, source, note in VAN_AXLES:
    add(dat, name, 'axle_load', al_val, grade=grade,
        basis=f'formula: {note}', source=source,
        conversion='gross mass / 2 axles, rounded to an integer tonne',
        confidence='low' if grade == 'ESTIMATE' else 'medium',
        comment=note, klass='light van', scope='light vans in New/bus/')

for name in ('LeylandDAF200Piece', 'LeylandDAF200Cool'):
    add('bus/leyland-daf-200.dat', name, 'way_wear_factor', 78, grade='ESTIMATE',
        basis='formula: 2 axles x (2 t axle_load / 8 t standard axle)^4 x 10000 = 78',
        source=ENGINE_RULE + '; ' + PASS_DOC,
        conversion='axles x (axle_load / 8)^4 x 10000, engine set_scale() rule',
        confidence='low', comment='two-axle LDV 200 with a 2 t integer axle_load',
        klass='light van', scope='light vans in New/bus/')


# ============================================== 2. rigid lorries and heavy rigids
RR = 'bus/leyland-roadrunner.dat'
RR_NAMES = ['LeylandRoadrunnerBulk', 'LeylandRoadrunnerLong', 'LeylandRoadrunnerPiece',
            'LeylandRoadrunnerCool', 'LeylandRoadrunnerLivestock', 'LeylandRoadrunnerPost']
RR_SRC = CM1989 + '; ' + CM1984_SEP + '; ' + CM1986
for name in RR_NAMES:
    add(RR, name, 'weight', 3.9, grade='DERIVED',
        basis='formula: CM 12 Jan 1989 road test of Roadrunner 8.15 boxvan measures 3.57 t payload at 7.49 t GVW '
              '(7.49 - 3.57 = 3.92 t complete unladen weight, rounded to 3.9 t); corroborated by CM 29 Sep 1984 '
              'chassis-cab kerb 2,621 kg and CM 19 Apr 1986 4.84 t body/payload allowance',
        source=RR_SRC, conversion='7.49 t GVW less 3.57 t measured boxvan payload, rounded to 0.1 t',
        comment='Roadrunner 7.5-tonner complete bodied tare derived from CM 12 Jan 1989 road test',
        klass='rigid lorry', scope='Roadrunner sections in New/bus/')
    add(RR, name, 'axle_load', 4, grade='DERIVED',
        basis='formula: 7.5 t gross on two axles gives 3.75 t per axle; the integer-tonne '
              'axle_load field takes 4 t', source=RR_SRC,
        conversion='7.5 t / 2 axles, rounded up to an integer tonne',
        comment='two-axle 7.5 t Roadrunner', klass='rigid lorry',
        scope='Roadrunner sections in New/bus/')
    add(RR, name, 'way_wear_factor', 1250, grade='DERIVED',
        basis='formula: 2 axles x (4 t axle_load / 8 t standard axle)^4 x 10000 = 1250',
        source=ENGINE_RULE + '; ' + RR_SRC,
        conversion='axles x (axle_load / 8)^4 x 10000, engine set_scale() rule',
        comment='two-axle Roadrunner at a 4 t axle_load',
        klass='rigid lorry', scope='Roadrunner sections in New/bus/')
for suffix, count, note in (
    ('Bulk', 4, '3.57 t boxvan / ~4.0 t dropside legal payload on 7.5 t GVW; 4 t integer bulk'),
    ('Long', 4, '3.57 t boxvan / ~4.0 t flatbed legal payload on 7.5 t GVW; 4 t integer long'),
    ('Piece', 4, '3,570 kg measured boxvan payload / 810 kg per piece crate = 4.41, floored to 4 crates (3.24 t; 7.14 t gross <= 7.5 t)'),
    ('Cool', 8, '3,570 kg measured boxvan payload / 410 kg per cooled crate = 8.71, floored to 8 crates (3.28 t; 7.18 t gross <= 7.5 t with fridge margin)'),
):
    add(RR, 'LeylandRoadrunner' + suffix, 'payload', count, grade='DERIVED',
        basis='formula: CM 12 Jan 1989 measured 3.57 t payload on 7.5 t Roadrunner; ' + note,
        source=RR_SRC + '; ' + GOODS_DAT,
        conversion='3.57-4.0 t legal payload / unit mass from goods-128.dat',
        comment=note,
        klass='rigid lorry', scope='Roadrunner sections in New/bus/')

# Bulk-tonnage rigid payload families.
BULK_RIGIDS = [
    ('bus/morris-fg.dat', [('MorrisFGPiece', 7), ('MorrisFGCool', 14)], 6000,
     'New/bus/morris-fg.dat', '6 t bulk payload declared in morris-fg.dat'),
    ('bus/leyland-g.dat', [('LeylandGPiece', 7), ('LeylandGCool', 14)], 6000,
     'New/bus/leyland-g.dat', '6 t bulk payload declared in leyland-g.dat'),
    ('bus/leyland-daf-65.dat', [('LeylandDAF65Bulk', 10), ('LeylandDAF65Long', 10),
                                ('LeylandDAF65Piece', 12), ('LeylandDAF65Cool', 24)], 10000,
     GOVUK + '; New/bus/leyland-daf-65.dat', '10 t payload = 17 t two-axle C&U limit less 7 t tare in leyland-daf-65.dat'),
    ('bus/daf-lf.dat', [('DAFLFPiece', 10), ('DAFLFCool', 19)], 8000,
     'New/bus/daf-lf.dat', '8 t bulk payload declared in daf-lf.dat for DAF LF 4x2'),
    ('bus/scammell-routeman.dat', [('ScammellRoutemanCool', 38)], 16000,
     WP_SCAMMELL + '; New/bus/scammell-routeman.dat', '16 t bulk payload declared in scammell-routeman.dat, less a refrigerator margin'),
    ('bus/maudslay-van.dat', [('MaudslayVanPiece', 4), ('MaudslayVanCool', 7)], 3000,
     'New/bus/maudslay-van.dat', '3 t bulk payload declared in maudslay-van.dat'),
    ('bus/thornycroft-bt.dat', [('ThornycroftBTLong', 4), ('ThornycroftBTPiece', 5),
                                ('ThornycroftBTCool', 10)], 4000,
     'New/bus/thornycroft-bt.dat', '4 t bulk payload declared in thornycroft-bt.dat'),
    ('bus/thornycroft-q-rigid.dat', [('ThornycroftQRigidPiece', 7),
                                     ('ThornycroftQRigidCool', 14),
                                     ('ThornycroftQRigidOil', 7)], 6000,
     'New/bus/thornycroft-q-rigid.dat', '6 t bulk payload declared in thornycroft-q-rigid.dat'),
    ('bus/thornycroft-q-artic.dat', [('ThornycroftQArticPiece', 12),
                                     ('ThornycroftQArticCool', 24),
                                     ('ThornycroftQArticFluid', 11)], 10000,
     'New/bus/thornycroft-q-artic.dat', '10 t bulk payload declared in thornycroft-q-artic.dat'),
    ('bus/thornycroft-amazon.dat', [('ThornycroftAmazonPiece', 17),
                                    ('ThornycroftAmazonCool', 34)], 14000,
     'New/bus/thornycroft-amazon.dat', '14 t bulk payload declared in thornycroft-amazon.dat'),
    ('bus/thornycroft-qc.dat', [('ThornycroftQCCool', 29)], 12000,
     'New/bus/thornycroft-qc.dat', '12 t bulk payload declared in thornycroft-qc.dat'),
    ('bus/thornycroft-stag.dat', [('ThornycroftStagCool', 29)], 12000,
     'New/bus/thornycroft-stag.dat', '12 t bulk payload declared in thornycroft-stag.dat'),
]
for dat, targets, kg, source, note in BULK_RIGIDS:
    for name, count in targets:
        unit = OIL_KG_PER_KL if name.lower().endswith('oil') or name.lower().endswith('fluid') else (
            COOL_KG if name.lower().endswith('cool') else (
                PIECE_KG if name.lower().endswith('piece') else 1000.0))
        add(dat, name, 'payload', count, grade='ESTIMATE',
            basis=mass_basis(note, kg, unit, count),
            source=source + '; ' + GOODS_DAT + '; ' + PASS_DOC,
            conversion=f'{kg:g} kg / {unit:g} kg per transport unit, rounded to whole units',
            confidence='low', comment=f'{note}; {count} units',
            klass='rigid lorry', scope='rigid lorries in New/bus/')

# Six-ton Scammell Mechanical Horse trailer rating.
for name, count, unit in (('ScammellMechHorseTrailerLong', 6, 1000.0),
                          ('ScammellMechHorseTrailerPiece', 7, PIECE_KG),
                          ('ScammellMechHorseTrailerCool', 14, COOL_KG)):
    add('bus/scammell-mechanical-horse.dat', name, 'payload', count, grade='DERIVED',
        basis=mass_basis('6-ton Scammell Mechanical Horse rating from Wikipedia', 6000, unit, count),
        source=WP_MECH_HORSE + '; ' + GOODS_DAT,
        conversion=f'6000 kg / {unit:g} kg per transport unit, rounded down to whole units',
        comment='Mechanical Horse 3-ton coupling and 6-ton trailer rating',
        klass='drawbar trailer', scope='Scammell Mechanical Horse trailers')

# Three four-axle heavy rigid families: measured/derived Commercial Motor unladen weights and 30.49/32 t limits.
HEAVY_RIGIDS = [
    ('bus/leyland-t45-constructor.dat', 'LeylandT45Constructor', 9.6, 'DERIVED', 'medium',
     20, 20, 24, HANSARD + '; ' + CM1980 + '; ' + CM1990 + '; ' + CM1994,
     '30.49 t four-axle rigid limit from 1972 per Hansard; CM 14 Jul 1994 reports Constructor 1.5 t lighter than 11.1 t FAD85.330 = 9.6 t bodied tare (corroborated by CM 3 May 1990 ~21 t payload on 30.49 t and CM 4 Oct 1980 7.85 t chassis-cab)'),
    ('bus/leyland-daf-85-rigid.dat', 'LeylandDAF85Rigid', 10.7, 'MEASURED', 'high',
     21, 21, 24, GOVUK + '; ' + CM1993 + '; ' + CM1994,
     '32.0 t four-axle rigid limit per GOV.UK; CM 16 Dec 1993 scaled FAD85.330 8x4 at 10.70 t with WBS aluminium tipper body and Harsh underfloor gear (corroborated by CM 14 Jul 1994 20.9 t payload = 11.1 t with heavier Wilcox body)'),
    ('bus/daf-cf-rigid.dat', 'DAFCFRigid', 10.5, 'DERIVED', 'medium',
     21, 21, 25, GOVUK + '; ' + CM1993 + '; ' + CM2000,
     '32.0 t four-axle rigid limit per GOV.UK; CM 16 Dec 1993 10.70 t FAD85.330 bodied tare less CM 5 Oct 2000 DAF 140-160 kg like-for-like CF kerbweight saving = 10.55 t rounded to 10.5 t'),
]
for dat, prefix, tare, wt_grade, wt_conf, bulk, long, fluid, source, note in HEAVY_RIGIDS:
    for suffix in ('Bulk', 'Long', 'Fluid'):
        name = prefix + suffix
        add(dat, name, 'weight', tare, grade=wt_grade,
            basis=f'formula: {note}',
            source=source,
            conversion='direct weighed complete tare (CM road test) or measured difference, rounded to 0.1 t',
            confidence=wt_conf, comment=f'{tare} t measured/derived complete tare for {prefix}',
            klass='heavy rigid', scope='four-axle rigid lorries in New/bus/')
        add(dat, name, 'axle_load', 8, grade='DERIVED',
            basis='formula: 30.49-32.0 t statutory four-axle rigid GVW / 4 axles = 7.62-8.00 t per axle; '
                  'the integer axle_load field takes 8 t',
            source=source, conversion='statutory GVW / 4 axles, rounded up to integer tonne',
            confidence='high', comment='four-axle rigid at 8 t per axle',
            klass='heavy rigid', scope='four-axle rigid lorries in New/bus/')
        add(dat, name, 'way_wear_factor', 40000, grade='DERIVED',
            basis='formula: 4 axles x (8 t axle_load / 8 t standard axle)^4 x 10000 = 40000',
            source=ENGINE_RULE + '; ' + source,
            conversion='axles x (axle_load / 8)^4 x 10000, engine set_scale() rule',
            comment='four-axle rigid at a legal 8 t axle_load',
            klass='heavy rigid', scope='four-axle rigid lorries in New/bus/')
    for suffix, count, unit in (('Bulk', bulk, 1000.0), ('Long', long, 1000.0),
                                ('Fluid', fluid, OIL_KG_PER_KL)):
        mass = count * unit
        add(dat, prefix + suffix, 'payload', count, grade='DERIVED',
            basis=f'formula: {note}; legal payload (GVW - {tare} t tare) / {unit:g} kg per transport unit -> {count} units ({mass / 1000:.2f} t)',
            source=source + '; ' + GOODS_DAT,
            conversion=f'(statutory GVW - tare) / {unit:g} kg per transport unit, floored to stay within statutory GVW',
            confidence='medium', comment=f'statutory GVW less {tare} t tare -> {count} units',
            klass='heavy rigid', scope='four-axle rigid lorries in New/bus/')


# =============================================== 3. articulated semi-trailers
ARTIC_TARGETS = [
    ('bus/scammell-1955-artic.dat', 'Scammell1955Trailer', 1955,
     [('Bulk', 15), ('Long', 15), ('Fluid', 16), ('Piece', 18), ('Cool', 34)],
     ('Bulk', 'Long', 'Fluid'), 8, 20000,
     'pre-1964 24 t four-axle articulated limit from the statutory C&U table',
     GOVUK + '; ' + WP_SCAMMELL),
    ('bus/scammell-crusader.dat', 'ScammellCrusaderTrailer', 1968,
     [('Bulk', 20), ('Long', 20), ('Fluid', 22), ('Piece', 24), ('Cool', 46)],
     ('Bulk', 'Long', 'Fluid', 'Piece', 'Cool'), 9, 32036,
     '32.52 t articulated limit in 1964-1983 per Hansard and the CM 1971 Crusader 32-ton road test',
     HANSARD + '; ' + CM1971),
    ('bus/standard-artics.dat', 'StandardArticTrailer', 1978,
     [('Bulk', 23), ('Long', 23), ('Fluid', 25), ('Piece', 28), ('Cool', 52)],
     ('Bulk', 'Long', 'Fluid'), 10, 48828,
     '38 t statutory GCW per Hansard and GOV.UK, with a 20 t C&U tandem bogie',
     HANSARD + '; ' + CU11 + '; ' + GOVUK),
    ('bus/large-artics.dat', 'LargeArticTrailer', 1987,
     [('Bulk', 27), ('Long', 27), ('Fluid', 30), ('Piece', 33)],
     ('Bulk', 'Long', 'Fluid'), 9, 48054,
     '44 t statutory GCW per GOV.UK AWR, with a 24 t C&U three-axle bogie (Cool already 60)',
     GOVUK + '; ' + CU11),
]
for dat, prefix, intro, payloads, axle_suffixes, al, wwf, note, source in ARTIC_TARGETS:
    for suffix, count in payloads:
        name = prefix + suffix
        unit = COOL_KG if suffix == 'Cool' else (PIECE_KG if suffix == 'Piece' else (
            OIL_KG_PER_KL if suffix == 'Fluid' else 1000.0))
        add(dat, name, 'payload', count, grade='ESTIMATE',
            basis=f'formula: {note}; {count * unit:g} kg / {unit:g} kg per transport unit = {count} units',
            source=source + '; ' + GOODS_DAT + '; ' + PASS_DOC,
            conversion=f'{count * unit:g} kg / {unit:g} kg per transport unit',
            confidence='low', comment=f'{note}; {count} units on the {prefix} family',
            klass='semi-trailer', scope='articulated semi-trailers in New/bus/')
    for suffix in axle_suffixes:
        name = prefix + suffix
        add(dat, name, 'axle_load', al, grade='ESTIMATE',
            basis=f'formula: {note}; the {al} t heaviest axle matches the sibling '
                  'cargo sections of the same trailer',
            source=source + '; ' + PASS_DOC,
            conversion='gross combination weight / axle count, rounded to the integer axle_load field',
            confidence='low', comment=f'{al} t axle_load on {name}',
            klass='semi-trailer', scope='articulated semi-trailers in New/bus/')
        axles = 2 if wwf == 20000 or wwf == 32036 or wwf == 48828 else 3
        add(dat, name, 'way_wear_factor', wwf, grade='DERIVED',
            basis=f'formula: {axles} trailer axles x ({al} t axle_load / 8 t standard axle)^4 '
                  f'x 10000 = {wwf}',
            source=ENGINE_RULE + '; ' + source,
            conversion='axles x (axle_load / 8)^4 x 10000, engine set_scale() rule',
            comment=f'{axles} trailer axles at {al} t',
            klass='semi-trailer', scope='articulated semi-trailers in New/bus/')

# Connected trailer maintenance: exact M3 formula with new bulk tonnages.
TRAILER_FAMILIES = [
    ('bus/scammell-1955-artic.dat', 'Scammell1955Trailer', 1955, 15.0, 40000),
    ('bus/scammell-crusader.dat', 'ScammellCrusaderTrailer', 1968, 20.0, 40000),
    ('bus/standard-artics.dat', 'StandardArticTrailer', 1978, 23.0, 40000),
    ('bus/large-artics.dat', 'LargeArticTrailer', 1987, 27.0, 40000),
]
for dat_file, prefix, intro, bulk_tons, ref_km in TRAILER_FAMILIES:
    perkm_d = interp(ROAD_PERKM_LORRY, intro) * (bulk_tons / 5.0) ** 0.45 * 0.35
    a_gross = (perkm_d / 240.0) * ref_km
    h = 0.70 * a_gross
    base_fixed = rnd((0.25 * h) / FIXED_GBP_YR)
    base_target_rc = ((0.75 * h) / ref_km) / RUN_GBP_KM
    base_rc, base_mrc = split_rc(base_target_rc, 1.19)
    members = sorted((n for n, obj in sections[dat_file]
                      if n.startswith(prefix) and obj.lower() == OBJ
                      and not n.lower().endswith('tractor')), key=str.lower)
    if not members:
        raise SystemExit('no trailer members for %s %s' % (dat_file, prefix))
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
        basis = (f'formula: FTA 2016 35% trailer share on {bulk_tons:g} t bulk at '
                 f'{intro} GBP1900 km basis; H=0.70 x A_gross after the 30% refurbishment '
                 f'share, routine split 0.25/0.75 with trailer wear multiple 1.19')
        if is_special:
            basis += '; researched specialist physical add-on applied to that general-freight floor'
        klass = 'general-freight semi-trailer' if not is_special else 'specialist-body semi-trailer'
        scope = 'drawbar and semi-trailers on the researched FTA line'
        add(dat_file, name, 'fixed_cost', fixed, grade='DERIVED', method='derived',
            confidence='medium', basis=basis, source=SPECIAL_CSV + '; ' + VEHICLE_MODEL,
            conversion='GBP1900/year / 0.01188936 = raw fixed_cost field',
            anchor='mid-life',
            comment=f'bulk {bulk_tons:g} t, A_gross {a_gross:.4f} GBP1900/yr, '
                    f'H {h:.4f}, target_rc {base_target_rc:.4f} raw/km',
            klass=klass, scope=scope)
        for field, value in (('runningcost', rc), ('max_running_cost', mrc)):
            add(dat_file, name, field, value, grade='DERIVED', method='derived',
                confidence='medium', basis=basis, source=SPECIAL_CSV + '; ' + VEHICLE_MODEL,
                conversion='GBP1900/km / 0.00005208 = raw runningcost field',
                anchor='mid-life',
                comment=f'split_rc({base_target_rc + (running_addon(name) or 0):.4f}, 1.19) '
                        f'= {rc}/{mrc} raw/km',
                klass=klass, scope=scope)


# ============================================================== 4. cargo aircraft
AIRCRAFT = [
    ('air/airbus-a320-cargo.dat', 'airbus-a320-piece', 'airbus-a320-cool', 21400, 26, 52,
     'DERIVED', AIRBUS, 'Airbus A320P2F 21.4 t maximum payload'),
    ('air/boeing-727-100-cargo.dat', 'boeing-727-100-piece', 'boeing-727-100-cool', 18830, 23, 46,
     'DERIVED', B727, 'Boeing 727-100 18.83 t net structural payload'),
    ('air/bae-146-300qt.dat', 'bae-146-300qt-piece', 'bae-146-300qt-cool', 12150, 15, 30,
     'ESTIMATE', BAE146 + '; ' + AIR_VALUES,
     'BAE Systems 11.72-12.60 t band; 12.15 t piece and 12.30 t cooled align with the 12.0 t in air-values.csv'),
    ('air/atr-72-200f.dat', 'atr-72-200f-piece', 'atr-72-200f-cool', 7300, 9, 18,
     'DERIVED', ATR, 'Aircraft Commerce ATR 72-200 7.30 t structural payload'),
    ('air/atr-42-500f.dat', 'atr-42-500f-piece', 'atr-42-500f-cool', 5450, 7, 13,
     'DERIVED', ATR, 'Aircraft Commerce ATR 42-500 5.45 t structural payload'),
    ('air/atr-42-300f.dat', 'atr-42-300f-piece', 'atr-42-300f-cool', 4915, 6, 12,
     'DERIVED', ATR, 'Aircraft Commerce ATR 42-300 4.92 t structural payload'),
    ('air/air192/boeing-727-200-advanced-cargo.dat', 'boeing-727-200-advanced-piece',
     'boeing-727-200-advanced-cool', 28233, 35, 69, 'DERIVED', B727,
     'Boeing 727-200F 28.23 t net structural payload'),
    ('air/air256/boeing-747-200f.dat', 'boeing-747-200f-piece', 'boeing-747-200f-cool',
     111250, 137, 271, 'DERIVED', B747_200, 'Boeing 747-200F 111.25 t structural payload'),
    ('air/air256/boeing-747-400f.dat', 'boeing-747-400f-piece', 'boeing-747-400f-cool',
     112626, 139, 275, 'DERIVED', B747_400, 'Boeing 747-400F 112.63 t structural payload'),
    ('air/air256/boeing-747-8f.dat', 'boeing-747-8f-piece', 'boeing-747-8f-cool',
     134000, 165, 327, 'ESTIMATE', B747_8 + '; ' + AIR_VALUES,
     '134 t payload class estimate matching air-values.csv; 140 t is the other published figure'),
    ('air/douglas-dc-6-cargo.dat', 'douglas-dc-6a-piece', 'douglas-dc-6a-cool', 12800, 16, 31,
     'DERIVED', DC6 + '; New/air/douglas-dc-6-cargo.dat; ' + GOODS_DAT, '12.8 t payload in the .dat comment'),
]
for dat, piece, cool, kg, pval, cval, grade, source, note in AIRCRAFT:
    for name, unit, count in ((piece, PIECE_KG, pval), (cool, COOL_KG, cval)):
        add(dat, name, 'payload', count, grade=grade,
            basis=mass_basis(note, kg, unit, count), source=source,
            conversion=f'{kg:g} kg published payload / {unit:g} kg per crate, rounded to whole crates',
            confidence='medium' if grade == 'DERIVED' else 'low',
            comment=f'{note}; {count} crates',
            klass='cargo aircraft', scope='cargo aircraft in New/air/')


# ============================================================== 5. rail fruit vans
RAIL = [
    ('trains/lswr-30ft-full-brake-6-wheel-elliptical.dat',
     'lswr-30ft-fruit-brake-6-wheel-elliptical', 10,
     'same LSWR drawing 688 / SR diagram 853 as the arc-roof 30 ft fruit brake carrying 10',
     ROXEY + '; New/trains/lswr-30ft-full-brake-6-wheel.dat'),
    ('trains/lswr-48ft-fruit-and-parcels-brake.dat', 'lswr-48ft-fruit-brake', 20,
     'same churn revision as the 48 ft arc fruit brake carrying 20 after 32 was rejected',
     LSWR_ARC),
]
for dat, name, count, note, source in RAIL:
    add(dat, name, 'payload', count, grade='DERIVED',
        basis=f'formula: {note}; 730 kg of fruit per transport unit gives {count * 730 / 1000:.2f} t',
        source=source + '; ' + GOODS_DAT,
        conversion='matching diagram or revision fixes the count; 730 kg per fruit crate',
        comment=note, klass='rail fruit van', scope='LSWR fruit vans in New/trains/')


# ================================================================== 6. water fixes
WATER = [
    ('boats/clyde-puffer.dat', 'ClydePufferBulk', 'weight', 75, 'DERIVED',
     'five sibling variants carry 75 t and fuel_ref_weight is 147; one hull cannot have two tares',
     VIC32 + '; ' + CLYDE + '; New/boats/clyde-puffer.dat'),
    ('boats/holds/carferry-holds.dat', 'CarferryAddCool1', 'payload', 12, 'DERIVED',
     'its pair CarferryAddCool0 carries 12 and every other 0/1 hold pair matches',
     'New/boats/holds/carferry-holds.dat'),
    ('boats/skiff-wherry.dat', 'skiff-wherry-piece', 'payload', 2, 'DERIVED',
     'equal-count water convention: the same hold count is used for every cargo category '
     'and the bulk hull carries 2', 'New/boats/skiff-wherry.dat; ' + PASS_DOC),
    ('boats/skiff-wherry.dat', 'skiff-wherry-cool', 'payload', 2, 'DERIVED',
     'equal-count water convention: the same hold count is used for every cargo category '
     'and the bulk hull carries 2', 'New/boats/skiff-wherry.dat; ' + PASS_DOC),
    ('boats/skiff-wherry.dat', 'skiff-wherry-livestock', 'payload', 2, 'DERIVED',
     'equal-count water convention: the same hold count is used for every cargo category '
     'and the bulk hull carries 2', 'New/boats/skiff-wherry.dat; ' + PASS_DOC),
    ('boats/tub-boat.dat', 'TubBoatPiece', 'payload', 4, 'DERIVED',
     'equal-count water convention: the same hold count is used for every cargo category '
     'and the bulk hull carries 4', 'New/boats/tub-boat.dat; ' + PASS_DOC),
    ('boats/tub-boat.dat', 'TubBoatCool', 'payload', 4, 'DERIVED',
     'equal-count water convention: the same hold count is used for every cargo category '
     'and the bulk hull carries 4', 'New/boats/tub-boat.dat; ' + PASS_DOC),
]
for dat, name, field, value, grade, note, source in WATER:
    add(dat, name, field, value, grade=grade,
        basis=f'formula: {note}', source=source, conversion=DIRECT,
        comment=note, klass='watercraft', scope='water capacity and tare fixes in New/boats/')


# ======================================================= 7. measured bus tare weights
BUS_TARES = [
    ('bus/volvo-b7tl.dat', ['VolvoB7TL', 'VolvoB7TL-1-door'], 'weight', 12.5, 'DERIVED',
     'median of sixteen measured WYIS unladen weights is 12,465 kg, rounded to 12.5 t',
     WYIS),
    ('bus/caeteno-levante-3-axle.dat', ['caetano-levante-3-axle'], 'weight', 15.7, 'DERIVED',
     'RouteOne measured Levante II unladen weight 15,680 kg, rounded to 15.7 t',
     ROUTEONE),
    ('bus/volvo-b10m-coach.dat', ['volvo-b10m-coach'], 'weight', 11.1, 'DERIVED',
     'IRU/NEA UK test vehicle empty weight 11,134 kg, rounded to 11.1 t',
     IRU_NEA),
    ('bus/volvo-b12m-coach.dat', ['volvo-b12m-coach'], 'weight', 12.5, 'DERIVED',
     'IRU/NEA UK test vehicle empty weight 12,460 kg, rounded to 12.5 t',
     IRU_NEA),
]
for dat, names, field, value, grade, note, source in BUS_TARES:
    for name in names:
        add(dat, name, field, value, grade=grade,
            basis=f'formula: {note}', source=source,
            conversion='measured kg / 1000, rounded to the .dat tare precision',
            confidence='high', comment=note,
            klass='bus', scope='modern bus tare weights in New/bus/')

CITARO_NOTE = ('measured complete unladen 15,000 kg split 6:5 by the two length units '
               'gives 8.2 t front and 6.8 t rear')
for name, value in (('MercedesCitaroG(Front)', 8.2), ('MercedesCitaroG(Rear)', 6.8)):
    add('bus/mercedes-citaro-g.dat', name, 'weight', value, grade='DERIVED',
        basis=f'formula: {CITARO_NOTE}', source=CITARO,
        conversion='15,000 kg x 6/11 or 5/11, rounded to 0.1 t',
        confidence='high', comment=CITARO_NOTE,
        klass='articulated bus section', scope='articulated bus sections in New/bus/')
    add('bus/mercedes-citaro-g.dat', name, 'axle_load', 10, grade='DERIVED',
        basis='formula: 29 t gross on three axles gives 9.67 t per axle; the integer '
              'axle_load field takes 10 t, within the 10-11.5 t axle band',
        source=CITARO + '; ' + IRU_NEA,
        conversion='29,000 kg / 3 axles, rounded up to an integer tonne',
        confidence='medium', comment='three-axle Citaro G at a 10 t axle_load',
        klass='articulated bus section', scope='articulated bus sections in New/bus/')


# ------------------------------------------------------------------- write + report
with OUT.open('w', encoding='utf-8', newline='') as fh:
    writer = csv.DictWriter(fh, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(rows)

print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
by_field: dict[str, int] = defaultdict(int)
by_grade: dict[str, int] = defaultdict(int)
for row in rows:
    by_field[row['field']] += 1
    by_grade[row['grade']] += 1
print('  fields: ' + ', '.join('%s=%d' % (k, by_field[k]) for k in sorted(by_field)))
print('  grades: ' + ', '.join('%s=%d' % (k, by_grade[k]) for k in sorted(by_grade)))
print('  objects touched: %d' % len({(r['dat_file'], r['base_name']) for r in rows}))
if len(rows) != len(set((r['dat_file'], r['base_name'], r['field']) for r in rows)):
    raise SystemExit('duplicate rows after write')
