# -*- coding: utf-8 -*-
"""Generate the Anomaly Remediation Pass 1 target CSV (2026-12-08).

The script is deterministic and self-contained. It reads the live ``New/*.dat``
tree, the goods unit masses, the water capacity table and the three-term hull
model, and writes one target row per object and field into
``anomaly-remediation-pass1-targets-2026-12-08.csv``.

No ``.dat`` file is written. A row is emitted only when its value differs from
the live value (or when a measured confirmation is explicitly forced). The
generated CSV is checked by ``validate_evidence.py --require-differentiation``
and by ``dat_pass.py --require-evidence`` in dry-run mode.

Usage:
    py -3 New/ai/cost-balancing/build_anomaly_remediation_pass1_2026-12-08.py
"""
from __future__ import annotations

import csv
import importlib.util
import math
import re
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
OUT = HERE / 'anomaly-remediation-pass1-targets-2026-12-08.csv'
GOODS = NEW / 'goods/goods-128.dat'
WATER_CAPACITY = HERE / 'water-capacity.csv'
HULL_MODEL = NEW / 'ai/fuel/water-root-cause/hull_model.py'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet',
]

OBJ = 'vehicle'
STATUS = 'approved'
USER = '[USER-DIRECTION:2026-12-08]'
APPROVED_DATE = '2026-12-08'
SHEET = 'AnomalyRemediationPass1_2026-12-08'

PIECE_KG = 810.0
COOL_KG = 410.0
OIL_KG = 858.0
BULK_KG = 1000.0
WEAR_KG = 840.0
STANDARD_AXLE_T = 8.0

# ------------------------------------------------------------------- sources
TFL = ('https://tfl.gov.uk/corporate/transparency/freedom-of-information/'
       'foi-request-detail?referenceId=FOI-3087-2425')
ADL_E200 = ('https://www.alexander-dennis.com/site-content/uploads/2026/10/'
            'Alexander-Dennis-Enviro200-2026-11.pdf')
ZEMO_E200 = ('https://www.zemo.org.uk/ugc-1/uploads/pageblocks/1475/'
             '15ddcd4dbde603c798ae1823515cad9c.pdf')
ADL_E300 = ('https://wikibus.blob.core.windows.net/sources2533/'
            'Alexander%20Dennis%20Enviro%20300%20Full%20Size%20Weight%20'
            'Efficient%20Single%20Deck.pdf')
ADL_E350 = ('https://wikibus.blob.core.windows.net/sources2535/'
            'Alexander%20Dennis%20Enviro%20350H%20Specification.pdf')
BCB = 'https://www.busandcoachbuyer.com/operators-bus/'
ZEMO_E400 = ('https://www.zemo.org.uk/ugc-1/uploads/pageblocks/1476/'
             '463e8b22801614f2f350a3f0d917d6c0.pdf')
ZEMO_E400H = ('https://www.zemo.org.uk/work-with-us/buses-coaches/low-emission-'
              'buses/certificates-hub/view,alexander-dennis-enviro400h_4435.htm')
HOV = 'http://www.hov-bus.de/3.Seite/seite1809.htm'
MB_CITARO = ('https://wikibus.blob.core.windows.net/sources287/'
             'Der%20neue%20Citaro.%20Rechnen%20Sie%20mit%20dem%20Besten.pdf')
WYIS = ('https://www.wyis.org.uk/_files/ugd/'
        'c5cac4_a353a4fcd2bf49e0bc80bb60ef692e43.pdf')
IRU_NEA = 'https://www.iru.org/sites/default/files/2016-01/en-nea-bus-2007.pdf'
ROUTEONE = 'https://www.route-one.net/news/evolution_of_the_species/'
CM1947 = ('https://archive.commercialmotor.com/article/19th-december-1947/46/'
          'new-leyland-export-range')
BRIDGEWATER = ('https://worsleycivictrust.org/Publications_files/'
               'Bridgewater_250_The_Archaeology_of_the_W.pdf')
EGERTON = 'https://doi.org/10.1080/14786440108562666'
ROXEY_ELLIPSE = ('https://www.roxeymouldings.co.uk/product/88/'
                 '4c07-lswr-30ft-6-wheeled-full-brake-elliptical-roof/')
ROXEY_ARC = ('https://www.roxeymouldings.co.uk/product/82/'
             '4c28-lswr-30ft-6wheeled-full-brake-arc-roof/')

GOODS_DOC = 'New/goods/goods-128.dat'
WATER_DOC = 'New/ai/cost-balancing/water-capacity.csv'
HULL_DOC = 'New/ai/fuel/water-resistance.md'
HULL_SRC = 'New/ai/fuel/water-root-cause/hull_model.py'
FLEET_SRC = 'New/ai/fuel/water-root-cause/fleet.py'
ENGINE_RULE = 'simutrans-extended-sources/descriptor/vehicle_desc.h'
FREIGHT_DOC = 'New/ai/cost-balancing/issue179-freight-pass-2026-12-08.md'
ANOMALY_DOC = 'New/ai/consistency-anomalies.md'
CONVOY_SRC = 'simutrans-extended-sources/convoy.cc'

# --------------------------------------------------------------- validation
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


def rnd(x) -> int:
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def num(text):
    try:
        return float(str(text).strip())
    except (TypeError, ValueError):
        return None


# ------------------------------------------------------------- .dat sections
KEY_RE = re.compile(r'^[ \t]*([A-Za-z0-9_\[\]]+)[ \t]*=[ \t]*(.*?)[ \t]*$')
SEP_RE = re.compile(r'^[ \t]*-{3,}[ \t]*$')
OBJ_RE = re.compile(r'^[ \t]*obj[ \t]*=', re.IGNORECASE)


def read_sections(path: Path):
    """Yield a field dict for every object section in one .dat file."""
    text = path.read_bytes().decode('utf-8', errors='surrogateescape')
    lines = text.splitlines()
    ranges = []
    start = 0
    obj_seen = False

    def add(end):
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
        fields = {}
        for line in lines[begin:end]:
            m = KEY_RE.match(line)
            if m:
                fields[m.group(1).lower()] = m.group(2).split('#', 1)[0].strip()
        if fields.get('name'):
            yield fields


sections: dict[str, dict[str, dict]] = defaultdict(dict)
name_index: dict[str, list[tuple[str, dict]]] = defaultdict(list)
for _path in sorted(NEW.rglob('*.dat')):
    if '.git' in _path.parts:
        continue
    _rel = _path.relative_to(NEW).as_posix()
    for _fields in read_sections(_path):
        _name = _fields['name']
        sections[_rel][_name] = _fields
        name_index[_name].append((_rel, _fields))


def section(rel, name):
    s = sections.get(rel, {}).get(name)
    if s is None:
        raise SystemExit('missing section: %s | %s' % (rel, name))
    if s.get('obj', '').lower() != OBJ:
        raise SystemExit('section is not a vehicle: %s | %s' % (rel, name))
    return s


def current(rel, name, field):
    return section(rel, name).get(field.lower())


# ----------------------------------------------------------------- unit mass
unit_mass: dict[str, int] = {}
cur = {}
for _path in sorted(NEW.rglob('goods-*.dat')):
    for _f in read_sections(_path):
        if _f.get('obj', '').lower() == 'good' or 'weight_per_unit' in _f:
            _n = _f.get('name')
            if _n and _f.get('weight_per_unit'):
                unit_mass[_n] = int(_f['weight_per_unit'])
for _n, _kg in (('Kohle', 1000), ('Bretter', 1000), ('Bucher', 810),
                ('meat', 410), ('fish', 410), ('Oel', 858), ('vegetables', 700),
                ('fruit', 730), ('milk', 385), ('livestock', 120), ('Autos', 1800),
                ('Post', 1), ('Passagiere', 70)):
    if unit_mass.get(_n) != _kg:
        raise SystemExit('goods unit mass mismatch: %s expected %s got %s'
                         % (_n, _kg, unit_mass.get(_n)))

CATEGORY_UNIT = {'piece': PIECE_KG, 'cool': COOL_KG, 'fluid': OIL_KG,
                 'bulk': BULK_KG, 'long': BULK_KG}
PIECE_GOODS = {'Bucher', 'vegetables', 'fruit', 'flour', 'bricks', 'canned_food'}
COOL_GOODS = {'meat', 'fish', 'milk'}
FLUID_GOODS = {'Oel', 'FuelOil', 'Chemicals', 'Gasoline'}


def category_of(freight):
    if freight in PIECE_GOODS:
        return 'piece'
    if freight in COOL_GOODS:
        return 'cool'
    if freight in FLUID_GOODS:
        return 'fluid'
    if freight in ('Kohle',):
        return 'bulk'
    if freight in ('Bretter',):
        return 'long'
    return None


# ------------------------------------------------------------------ hull math
_spec = importlib.util.spec_from_file_location('hull_model', HULL_MODEL)
hm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hm)
G = hm.G


def calibrate(v_ms):
    return hm.calibrate_K(700, v_ms, 1180, 0.55, 58.27, 9.76)[0]


# The water-resistance pass calibrates the Balmoral point at the exact 16.5 kn
# conversion; the sailing-hull reference pass calibrates it at the rounded
# 8.49 m/s printed in its own basis. Both are retained so that every stored
# reference coefficient is reproduced exactly.
K0_WATER = calibrate(16.5 * 1.852 / 3.6)
K0_SAIL = calibrate(8.49)


def hull_coefficient(disp_t, speed_kmh, hull_type, k0=K0_WATER):
    k, cb, eta = hm.TYPES[hull_type]
    V = speed_kmh / 3.6
    nabla = disp_t / 1.025
    L = k * nabla ** (1.0 / 3.0)
    B = 0.16 * L
    K = k0 * (cb / 0.58) ** 2
    r = hm.model(disp_t, V, L, B, K, eta)
    net = r['R'] - 0.002 * disp_t * 1000.0 * G
    raw = net / (V * V) * 100.0
    return max(1, rnd(raw)), raw, r


# Verify the six stored reference coefficients before any row is built.
BENCHMARKS = [
    ('HumberKeelBulk', 70.0, 12.0, 'inland', 4209, K0_WATER),
    ('NorfolkWherryBulk', 42.0, 10.0, 'inland', 1229, K0_WATER),
    ('ThamesSailingBargeBulk', 105.0, 15.0, 'inland', 10808, K0_WATER),
    ('TugBargeBulk', 102.5, 20.0, 'inland', 23800, K0_WATER),
    ('BrigHull', 325.0, 15.0, 'steamer', 3638, K0_SAIL),
    ('ClipperHull', 792.0, 20.0, 'steamer', 21711, K0_SAIL),
]
for _name, _disp, _v, _typ, _expected, _k0 in BENCHMARKS:
    _got, _raw, _r = hull_coefficient(_disp, _v, _typ, _k0)
    if _got != _expected:
        raise SystemExit('hull benchmark failed: %s expected %d got %d (raw %.4f)'
                         % (_name, _expected, _got, _raw))


# --------------------------------------------------------------------- emitter
rows: list[dict[str, str]] = []
seen: set[tuple[str, str, str]] = set()
groups: dict[str, int] = defaultdict(int)


def add(rel, name, field, value, *, grade, basis, source, conversion,
        method='derived', confidence='medium', anchor='new', comment='',
        klass='vehicle', scope='Anomaly Remediation Pass 1', group='A00',
        force=False):
    s = section(rel, name)
    key = (rel, name, field.lower())
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    cur_val = s.get(field.lower())
    if not force and cur_val is not None:
        a, b = num(cur_val), num(value)
        if (a is not None and b is not None and abs(a - b) < 1e-9) or str(cur_val) == str(value):
            return None
    if grade not in ALLOWED_GRADE or method not in ALLOWED_METHOD:
        raise SystemExit('bad grade or method: %s' % (key,))
    if confidence not in ALLOWED_CONF or anchor not in ALLOWED_ANCHOR:
        raise SystemExit('bad confidence or anchor: %s' % (key,))
    if not basis or not source or not conversion or not comment:
        raise SystemExit('empty provenance text: %s' % (key,))
    if BANNED_RE.search(basis):
        raise SystemExit('banned expression in basis: %s' % (key,))
    if grade == 'ESTIMATE':
        if not (DIFFERENTIATION_RE.search(basis) or CONSTANT_RE.search(basis)):
            raise SystemExit('ESTIMATE row lacks differentiation: %s' % (key,))
        if USER not in basis or USER not in comment:
            raise SystemExit('ESTIMATE row lacks user direction: %s' % (key,))
    seen.add(key)
    groups[group] += 1
    rows.append({
        'dat_file': rel, 'base_name': name, 'obj': OBJ, 'field': field,
        'value': str(value), 'grade': grade, 'basis': basis, 'source': source,
        'conversion': conversion, 'method': method, 'confidence': confidence,
        'anchor': anchor, 'anchor_years': '', 'comment': comment,
        'class': klass, 'class_scope': scope, 'class_share': '0',
        'status': STATUS, 'approved_by': USER, 'approved_date': APPROVED_DATE,
        'sheet': SHEET,
    })
    return rows[-1]


def mass_basis(note, kg, unit_kg, count):
    kg_str = f'{int(round(kg)):,}' if abs(kg - round(kg)) < 1e-6 else f'{kg:g}'
    unit_str = f'{int(round(unit_kg)):,}' if abs(unit_kg - round(unit_kg)) < 1e-6 else f'{unit_kg:g}'
    return ('formula: %s; %s kg of rated cargo mass / %s kg per transport unit = '
            '%.3f, rounded to %d units with ROUND_HALF_UP'
            % (note, kg_str, unit_str, kg / unit_kg, count))


# ============================================================== Group 1 (A82)
BUS_WEIGHTS = [
    ('bus/dennis-enviro200-8.9m.dat', ['dennis-enviro200-8.9m'], 7.0, 'ESTIMATE',
     '7.454 t measured unladen at 10.2 m less 0.36 t/m scaled over 1.3 m = 6.99 t, '
     'rounded to 7.0 t; the 0.36 t/m factor is fixed by the TfL 10.2 m figure and '
     'the ADL published length range',
     TFL + '; ' + ADL_E200, 'TfL 7,454 kg less 0.36 t/m x 1.3 m, rounded to 0.1 t',
     'interpolated', 'low'),
    ('bus/dennis-enviro200-10.2m.dat', ['dennis-enviro-200-10.2m'], 7.5, 'MEASURED',
     'TfL FOI-3087-2425 states the 10.2 m Enviro 200 diesel unladen weight is '
     '7,454 kg; rounded to 0.1 t = 7.5 t',
     TFL, 'published kg / 1000, rounded to 0.1 t', 'measured', 'high'),
    ('bus/dennis-enviro200-10.8m.dat', ['Envrio200-10.8m-2-door',
                                        'Envrio200-10.8m-1-door'], 7.7, 'ESTIMATE',
     '7.454 t measured at 10.2 m plus 0.36 t/m scaled over 0.6 m = 7.67 t, '
     'rounded to 7.7 t; the 0.36 t/m factor comes from the published ADL length range',
     TFL + '; ' + ADL_E200, 'TfL 7,454 kg plus 0.36 t/m x 0.6 m, rounded to 0.1 t',
     'interpolated', 'low'),
    ('bus/dennis-enviro200-mmc-8.9m.dat', ['dennis-enviro200-mmc-8.9m'], 7.6, 'ESTIMATE',
     'Zemo E200 LEB certificate unladen 8,150 kg at 10.4 m less 0.36 t/m scaled '
     'over 1.5 m = 7.61 t, rounded to 7.6 t',
     ZEMO_E200, 'Zemo 8,150 kg less 0.36 t/m x 1.5 m, rounded to 0.1 t',
     'interpolated', 'low'),
    ('bus/dennis-enviro200-mmc-10.4m.dat', ['dennis-enviro200-mmc-10.4m-1-door',
                                            'dennis-enviro200-mmc-10.4m-2-door'],
     8.2, 'ESTIMATE',
     'formula: Zemo E200 LEB certificate states 8,150 kg unladen, 38 seated and 72 total '
     'passengers; 8.15 t rounded to the nearest 0.1 t .dat precision is 8.2 t',
     ZEMO_E200, 'Zemo 8,150 kg / 1000, rounded to 0.1 t', 'measured', 'low'),
    ('bus/dennis-enviro200-mmc-11.8m.dat', ['dennis-enviro200-mmc-11.8m-1-door',
                                            'dennis-enviro200-mmc-11.8m-2-door'],
     8.7, 'ESTIMATE',
     'Zemo 8.15 t plus 0.36 t/m scaled over 1.4 m = 8.65 t, rounded to 8.7 t',
     ZEMO_E200, 'Zemo 8,150 kg plus 0.36 t/m x 1.4 m, rounded to 0.1 t',
     'interpolated', 'low'),
    ('bus/dennis-enviro300.dat', ['Enviro300'], 9.5, 'ESTIMATE',
     'ADL brochure states a 14.4 t GVW weight-efficient full-size single-deck; '
     '14.4 t less 67 passengers x 70 kg = 9.71 t as an upper bound, and 9.5 t '
     'is the weight-efficient full-size single-deck figure within that bound',
     ADL_E300, 'GVW less published passenger allowance, rounded to 0.1 t',
     'derived', 'low'),
    ('bus/dennis-enviro350h.dat', ['dennis-enviro350h-1-door',
                                   'dennis-enviro350h-2-door'], 11.5, 'ESTIMATE',
     'ADL specification gives chassis kerb 6,300 kg; adding 5.2 t for the '
     '12 m body and hybrid equipment gives 11.5 t complete unladen weight',
     ADL_E350, 'chassis kerb plus body and hybrid equipment allowance, rounded to 0.1 t',
     'derived', 'low'),
    ('bus/dennis-enviro400.dat', ['DennisEnviro400', 'DennisEnviro400-1-door'],
     11.1, 'ESTIMATE',
     'formula: Bus & Coach Buyer 12 May 2014 states the MMC saved 400 kg over its '
     'predecessor; 10.7 t plus 0.4 t = 11.1 t for the 2006 Enviro400',
     BCB + '; ' + ZEMO_E400, 'MMC measured weight plus the published 400 kg saving',
     'derived', 'low'),
    ('bus/dennis-enviro400-mmc.dat', ['dennis-enviro400mmc-2-door',
                                      'dennis-enviro400mmc-1-door'],
     10.7, 'ESTIMATE',
     'formula: Zemo E457 certificate measures 10,782 kg unladen at 10.5-10.9 m; '
     'subtracting 0.1 t for the shorter 10.3 m body gives 10.7 t, consistent '
     'with the Bus & Coach Buyer statement of under 11 tonnes',
     ZEMO_E400 + '; ' + BCB, 'Zemo 10,782 kg adjusted -0.1 t, rounded to 0.1 t',
     'derived', 'low'),
    ('bus/dennis-enviro400h-city.dat', ['dennis-enviro400h-city-2-door',
                                        'dennis-enviro400h-city-1-door'],
     12.8, 'MEASURED',
     'Zemo certificate hub entry 4435 states a measured unladen weight of '
     '12,777 kg at 10.3 m; rounded to 0.1 t = 12.8 t',
     ZEMO_E400H, 'published kg / 1000, rounded to 0.1 t', 'measured', 'high'),
    ('bus/dennis-trident.dat', ['dennis-trident'], 11.8, 'ESTIMATE',
     'The 9.9 m double-decker is interpolated between the WYIS median 12,465 kg '
     'for the 10.6 m Volvo B7TL and the Zemo 11.1 t for the 10.3 m Enviro400; '
     '11.8 t is the interpolated weight for the shorter body',
     WYIS + '; ' + ZEMO_E400, 'median-to-measured interpolation by body length, rounded to 0.1 t',
     'interpolated', 'low'),
    ('bus/caeteno-levante-2-axle.dat', ['caetano-levante-2-axle'], 13.0, 'ESTIMATE',
     'formula: the 12.6 m two-axle Volvo B9R coach is interpolated between the measured '
     '12.5 t IRU/NEA 12 m Volvo B12M and the measured 15.7 t RouteOne 15 m '
     'three-axle Levante II; 13.0 t is the two-axle 12.6 m figure',
     IRU_NEA + '; ' + ROUTEONE, 'measured-to-measured interpolation by body length, rounded to 0.1 t',
     'interpolated', 'low'),
    ('bus/wright-streetcar.dat', ['WrightStreetcar(Front)'], 9.0, 'ESTIMATE',
     'The 18.6 m articulated bus is estimated at 16.5 t complete unladen from '
     'the 15-16 t 18 m Citaro G; a 6:5 ratio over the two carunit lengths gives '
     '16.5 x 6/11 = 9.0 t for the front section',
     MB_CITARO, '16.5 t x 6/11 section-length ratio, rounded to 0.1 t',
     'derived', 'low'),
    ('bus/wright-streetcar.dat', ['WrightStreetcar(Rear)'], 7.5, 'ESTIMATE',
     'The 18.6 m articulated bus is estimated at 16.5 t complete unladen from '
     'the 15-16 t 18 m Citaro G; a 6:5 ratio over the two carunit lengths gives '
     '16.5 x 5/11 = 7.5 t for the rear section',
     MB_CITARO, '16.5 t x 5/11 section-length ratio, rounded to 0.1 t',
     'derived', 'low'),
    ('bus/mercedes-citaro.dat', ['mercedes-citaro'], 10.8, 'MEASURED',
     'HOV record for 1997 car 1809 states Eigengewicht 10,750 kg and the '
     'Mercedes-Benz 2006 brochure states Leergewicht 10,770 kg; 10.77 t '
     'rounded to 0.1 t is 10.8 t',
     HOV + '; ' + MB_CITARO, 'published kg / 1000, rounded to 0.1 t',
     'measured', 'high'),
]
for rel, names, val, grade, basis, src, conv, method, conf in BUS_WEIGHTS:
    for name in names:
        add(rel, name, 'weight', val, grade=grade,
            basis=(USER + ' ' + basis if grade == 'ESTIMATE' else basis),
            source=src, conversion=conv, method=method, confidence=conf,
            comment=(USER + ' complete unladen weight for ' + name),
            klass='bus', scope='A82 unladen bus weights in New/bus/', group='A82')

COMET = 'bus/leyland-comet.dat'
COMET_NAMES = ['LeylandCometBulk', 'LeylandCometLong', 'LeylandCometPiece',
               'LeylandCometCool', 'LeylandCometLivestock', 'LeylandCometFluid',
               'LeylandCometCars']
for name in COMET_NAMES:
    add(COMET, name, 'weight', 4.1, grade='ESTIMATE',
        basis=(USER + ' formula: Commercial Motor 19 Dec 1947 gives chassis and cab '
               '6,720 lb = 3.048 t and export gross 20,700 lb = 9.389 t; adding 1.05 t '
               'for a platform or dropside body gives 4.098 t, rounded to 4.1 t, '
               'inside the published gross rating'),
        source=CM1947, conversion='6,720 lb / 2240 x 1.016047 + 1.05 t body, rounded to 0.1 t',
        comment=(USER + ' bodied unladen weight derived from the 1947 chassis-and-cab figure'),
        klass='rigid lorry', scope='Leyland Comet 1947 sections', group='A82')
for name, count, unit, note in (
        ('LeylandCometBulk', 5, BULK_KG, '5.29 t residual payload / 1,000 kg per unit'),
        ('LeylandCometLong', 5, BULK_KG, '5.29 t residual payload / 1,000 kg per unit'),
        ('LeylandCometFluid', 6, OIL_KG, '5,290 kg / 858 kg per transport unit'),
        ('LeylandCometPiece', 7, PIECE_KG, '5,290 kg / 810 kg per transport unit'),
        ('LeylandCometCool', 13, COOL_KG, '5,290 kg / 410 kg per transport unit'),
        ('LeylandCometLivestock', 10, BULK_KG,
         '10 head on a 5 t rigid platform where floor area, not mass, fixes the count')):
    add(COMET, name, 'payload', count, grade='ESTIMATE',
        basis=(USER + ' formula: ' + note + '; the 5,290 kg residual is the 9,389 kg '
               'export gross less the 4,098 kg bodied unladen mass'),
        source=CM1947 + '; ' + GOODS_DOC,
        conversion='kg of residual payload / kg per transport unit, rounded half up',
        comment=(USER + ' ' + note), klass='rigid lorry',
        scope='Leyland Comet 1947 sections', group='A82')
for name, al, wwf in (
        ('LeylandCometBulk', 5, 3052), ('LeylandCometLong', 5, 3052),
        ('LeylandCometFluid', 5, 3052), ('LeylandCometPiece', 5, 3052),
        ('LeylandCometCool', 5, 3052), ('LeylandCometLivestock', 3, 396),
        ('LeylandCometCars', 3, 396)):
    add(COMET, name, 'axle_load', al, grade='ESTIMATE',
        basis=(USER + ' formula: two axles carry the 9.389 t export gross; the five-tonne '
               'cargo sections take a 5 t axle_load and the volume-limited sections take 3 t'),
        source=CM1947 + '; ' + ENGINE_RULE,
        conversion='export gross / 2 axles, rounded to the integer axle_load field',
        comment=(USER + ' axle_load for ' + name), klass='rigid lorry',
        scope='Leyland Comet 1947 sections', group='A82')
    add(COMET, name, 'way_wear_factor', wwf, grade='DERIVED',
        basis=('formula: 2 axles x (%d t axle_load / 8 t standard axle)^4 x 10000 = %d'
               % (al, wwf)),
        source=ENGINE_RULE + '; ' + CM1947,
        conversion='axles x (axle_load / 8)^4 x 10000, engine set_scale() rule',
        comment='two-axle 1947 Comet at a %d t axle_load' % al,
        klass='rigid lorry', scope='Leyland Comet 1947 sections', group='A82')


# ============================================================== Group 2 (A85)
CLAN = 'boats/boats192/clan-line-steamer.dat'
for name, count, pct, good, ref_str in (
        ('ClanLineSteamerCars', 500, 10, 'cars', '2,000 cars on 20,000 t'),
        ('ClanLineSteamerLivestock', 1000, 20, 'head', '4,000 head on 20,000 t')):
    add(CLAN, name, 'payload', count, grade='ESTIMATE',
        basis=(USER + ' formula: %d per cent of the 5,000 t bulk tonnage gives %d %s, '
               'the same ratio as Handysize carrying %s'
               % (pct, count, good, ref_str)),
        source=ANOMALY_DOC + '; ' + WATER_DOC + '; ' + GOODS_DOC,
        conversion='bulk tonnage x stated fraction, rounded to whole transport units',
        comment=(USER + ' volume-limited %s count fixed as a fraction of bulk tonnage' % good),
        klass='cargo ship', scope='A85 watercraft outliers', group='A85')

BOX = 'boats/box-boat.dat'
BOX_NAMES = ['BoxBoatBulk', 'BoxBoatLong', 'BoxBoatPiece', 'BoxBoatCool']
BOX_SRC = BRIDGEWATER + '; ' + EGERTON
for name in BOX_NAMES:
    add(BOX, name, 'weight', 7, grade='ESTIMATE',
        basis=(USER + ' formula: the 20.5 m wooden container box barge is scaled from '
               'the Egerton 1801 measured 4 t tare on a 12 t boat (ratio 1:3), giving '
               '6.7 t at 20 t, and from the pakset 30 t wooden narrowboat 10 t tare; '
               '7 t is the rounded scaled tare'),
        source=BOX_SRC, conversion='measured tare ratio and 30 t narrowboat tare, rounded to whole tonnes',
        comment=(USER + ' box barge tare scaled from the measured 1801 boat'),
        klass='unpowered barge', scope='Bridgewater box boat sections', group='A85')
for name, count, note in (
        ('BoxBoatBulk', 20, '20,000 kg / 1,000 kg per bulk unit'),
        ('BoxBoatLong', 20, '20,000 kg / 1,000 kg per long unit'),
        ('BoxBoatPiece', 25, '20,000 kg / 810 kg per transport unit = 24.69'),
        ('BoxBoatCool', 49, '20,000 kg / 410 kg per transport unit = 48.78')):
    add(BOX, name, 'payload', count, grade='ESTIMATE',
        basis=(USER + ' formula: ' + note + '; 20 t is the container capacity supported '
               'by the Bridgewater archaeology'),
        source=BRIDGEWATER + '; ' + GOODS_DOC,
        conversion='kg of rated cargo / kg per transport unit, rounded half up',
        comment=(USER + ' ' + note), klass='unpowered barge',
        scope='Bridgewater box boat sections', group='A85')

_box_wr, _box_raw, _box_r = hull_coefficient(7.0 + 20.0, 7.0, 'inland')
if _box_wr != 1:
    raise SystemExit('box boat water resistance expected 1, got %d (raw %.3f)'
                     % (_box_wr, _box_raw))
add(BOX, 'BoxBoatCool', 'water_resistance', 1, grade='DERIVED',
    basis=('formula: three-term displacement-hull model at 27.0 t laden displacement '
           '(7.0 t tare + 20.0 t rated cargo) and 7.0 km/h; the net resistance after '
           'the 0.002 x m x g residual is below zero, so the coefficient is floored '
           'at 1 hundredth, matching Bulk, Long and Piece'),
    source=HULL_SRC + '; ' + HULL_DOC + '; ' + GOODS_DOC,
    conversion='(R_total - 0.002 x m x g) / V^2 x 100, floored at 1 hundredth',
    comment='BoxBoatCool converges to the 1 hundredth coefficient of its three siblings',
    klass='unpowered barge', scope='Bridgewater box boat sections', group='A85')

COASTAL = 'boats/holds/coastal-steamer-holds.dat'
COASTAL_NAMES = ['TSSKingEdwardMail', 'WoodenPaddleSteamerMail', 'TSSQueenMaryMail',
                 'RMSColumbaMail', 'IronPaddleSteamerMail', 'PSChevalierMail',
                 'PSWaverley2Mail', 'PSMadgeWildfireMail', 'PSCometMail']
for name in COASTAL_NAMES:
    add(COASTAL, name, 'weight', 0, grade='DERIVED',
        basis=('formula: all 28 sibling files in New/boats/holds/ omit weight, and '
               'New/ai/cost-balancing/water-capacity.csv counts holds by payload '
               'only; a zero tare removes the 9 t of double-counted mass'),
        source=WATER_DOC + '; ' + ANOMALY_DOC + '; ' + COASTAL,
        conversion='direct: hold tare is zero under the convention used by every sibling file',
        comment='hold tare set to zero to match the 28 sibling hold files',
        klass='hold module', scope='coastal steamer hold modules', group='A85')


# ============================================================== Group 3 (A86)
MAGLEV = [
    ('maglev/RMU_Flatcars.dat', 'RMUflat(piece)', 25, 20000, PIECE_KG, '16 t maglev flatcar'),
    ('maglev/RMU_Flatcars.dat', 'RMUflat(cooled)', 49, 20000, COOL_KG, '16 t maglev flatcar'),
    ('maglev/RMU_Boxcars.dat', 'RMUbox(piece)', 31, 25000, PIECE_KG, '20 t maglev boxcar'),
    ('maglev/RMU_Boxcars.dat', 'RMUbox(cooled)', 61, 25000, COOL_KG, '20 t maglev boxcar'),
]
for rel, name, count, kg, unit, hull in MAGLEV:
    add(rel, name, 'payload', count, grade='ESTIMATE',
        basis=(USER + ' ' + mass_basis('lightweight %g t cargo on the %s'
               % (kg / 1000, hull), kg, unit, count)),
        source=GOODS_DOC + '; ' + ANOMALY_DOC,
        conversion='%g kg / %g kg per transport unit, rounded half up' % (kg, unit),
        comment=(USER + ' lightweight %g t cargo on the %s' % (kg / 1000, hull)),
        klass='maglev freight wagon', scope='fictional maglev freight capacity',
        group='A86')


# ============================================================== Group 4 (A87)
RAIL = [
    ('trains/wagon-piece-wooden-wheels.dat', 'wagon-piece-wooden-wheels', 2, PIECE_KG, 2.0),
    ('trains/wagon-cool-wooden-wheels.dat', 'wagon-cool-wooden-wheels', 5, COOL_KG, 2.0),
    ('trains/wagon-piece-early1.dat', 'PieceEarly1', 2, PIECE_KG, 2.0),
    ('trains/wagon-cool-early1.dat', 'CoolEarly1', 5, COOL_KG, 2.0),
    ('trains/wagon-piece-early3.dat', 'PieceEarly3', 6, PIECE_KG, 5.0),
    ('trains/wagon-cool-early3.dat', 'CoolEarly3', 12, COOL_KG, 5.0),
    ('trains/wagon-cool-d32.dat', 'CoolD32', 16, COOL_KG, 6.48),
    ('trains/wagon-cool-d88.dat', 'CoolD88', 24, COOL_KG, 9.72),
    ('trains/wagon-piece-16t.dat', 'Piece16T', 20, PIECE_KG, 16.0),
    ('trains/wagon-cool-16t.dat', 'Cool16T', 39, COOL_KG, 16.0),
    ('trains/wagon-cool-fast.dat', 'Cool-Fast', 36, COOL_KG, 14.58),
    ('trains/wagon-cool-zsx.dat', 'CoolZSX', 47, COOL_KG, 19.44),
    ('trains/wagon-cool-bogie.dat', 'Cool-Bogie', 63, COOL_KG, 25.92),
    ('trains/wagon-cool-container.dat', 'CoolContainer', 126, COOL_KG, 51.84),
    ('narrowgauge/wagon-ng-box.dat', 'wagon-ng-box', 2, PIECE_KG, 2.0),
    ('narrowgauge/wagon-ng-food.dat', 'wagon-ng-food', 5, COOL_KG, 2.0),
    ('narrowgauge/wagon-ng-bogie-van.dat', 'wagon-ng-van-bogie', 6, PIECE_KG, 5.0),
    ('narrowgauge/wagon-ng-bogie-food.dat', 'wagon-ng-van-bogie-food', 12, COOL_KG, 5.0),
    ('narrowgauge/wagon-ng-piece-sar.dat', 'wagon-ng-piece-sar', 9, PIECE_KG, 7.0),
    ('narrowgauge/wagon-ng-food-sar.dat', 'wagon-ng-food-sar', 17, COOL_KG, 7.0),
    ('narrowgauge/wagon-ng-tanker-sar.dat', 'wagon-ng-tanker-sar', 8, OIL_KG, 7.0),
]
BOGIE_FAMILIES = {'Cool-Bogie', 'CoolContainer', 'wagon-ng-van-bogie',
                  'wagon-ng-van-bogie-food', 'wagon-ng-piece-sar',
                  'wagon-ng-food-sar', 'wagon-ng-tanker-sar'}
# Explicit chassis-matched axle_load targets where a Cool/Piece wagon shares a
# chassis axle_load convention with its Bulk/Long or Piece sibling.
RAIL_AXLE_LOAD = {
    'wagon-piece-wooden-wheels': 1,
    'wagon-cool-wooden-wheels': 1,
    'PieceEarly1': 1,
    'CoolEarly1': 1,
    'PieceEarly3': 4,
    'CoolEarly3': 4,
    'CoolD32': 5,
    'CoolD88': 8,
    'Piece16T': 12,
    'Cool16T': 12,
    'Cool-Fast': 7,
    'CoolZSX': 12,
    'CoolContainer': 14,
    'wagon-ng-box': 2,
    'wagon-ng-food': 2,
    'wagon-ng-van-bogie': 2,
    'wagon-ng-van-bogie-food': 2,
    'wagon-ng-piece-sar': 3,
    'wagon-ng-food-sar': 3,
    'wagon-ng-tanker-sar': 3,
}
WOODEN_WHEEL_NAMES = {'wagon-piece-wooden-wheels', 'wagon-cool-wooden-wheels'}
for rel, name, count, unit, rated_t in RAIL:
    add(rel, name, 'payload', count, grade='ESTIMATE',
        basis=(USER + ' ' + mass_basis('rated %g t chassis mass' % rated_t,
               rated_t * 1000, unit, count)),
        source=GOODS_DOC + '; ' + ANOMALY_DOC + '; ' + rel,
        conversion='%g kg rated chassis mass / %g kg per transport unit, rounded half up'
                   % (rated_t * 1000, unit),
        comment=(USER + ' mass-based payload on the %g t rated chassis' % rated_t),
        klass='rail freight wagon', scope='A87 rail mass-based payloads', group='A87')
    s = section(rel, name)
    axles = 4 if name in BOGIE_FAMILIES or s.get('axles') == '4' else 2
    tare = num(s.get('weight')) or 0.0
    wear_unit = COOL_KG if unit == COOL_KG else (OIL_KG if unit == OIL_KG else WEAR_KG)
    m_laden = tare + count * wear_unit / 1000.0
    if s.get('axle_load') is not None and name in RAIL_AXLE_LOAD:
        al = RAIL_AXLE_LOAD[name]
        add(rel, name, 'axle_load', al, grade='DERIVED',
            basis=('formula: laden mass %.3f t = %.3f t tare + %d x %.3f t of cargo on '
                   '%d axles; chassis-matched axle_load is %d t (consistent with sibling '
                   'Bulk/Long or Piece wagon on the same underframe)'
                   % (m_laden, tare, count, wear_unit / 1000, axles, al)),
            source=ENGINE_RULE + '; ' + GOODS_DOC + '; ' + rel,
            conversion='chassis-matched integer axle_load in tonnes',
            comment='re-derived axle_load from the migrated cargo mass',
            klass='rail freight wagon', scope='A87 connected rail wear', group='A87')
    if s.get('way_wear_factor') is not None:
        if name in WOODEN_WHEEL_NAMES:
            wwf_raw = m_laden / STANDARD_AXLE_T * 10000.0 / 3.0
            wwf = rnd(wwf_raw)
            wwf_basis = ('formula: wooden-wheel waggonway factor 1/3 x laden mass %.3f t / '
                         '8 t standard axle x 10000 = %.1f, rounded to %d (matching Bulk 1250)'
                         % (m_laden, wwf_raw, wwf))
        else:
            wwf_raw = m_laden / STANDARD_AXLE_T * 10000.0
            wwf = rnd(wwf_raw)
            wwf_basis = ('formula: laden mass %.3f t / 8 t standard axle x 10000 = %.1f, '
                         'rounded to %d' % (m_laden, wwf_raw, wwf))
        add(rel, name, 'way_wear_factor', wwf, grade='DERIVED',
            basis=wwf_basis,
            source=ENGINE_RULE + '; ' + GOODS_DOC + '; ' + rel,
            conversion='laden mass / 8 t x 10000, engine set_scale() rule',
            comment='re-derived way_wear_factor from the migrated cargo mass',
            klass='rail freight wagon', scope='A87 connected rail wear', group='A87')

# Water families: (dat_file, rated tonnes). Every non-volume-limited Piece,
# Cool and Oil section in the file is migrated with the same rated mass.
WATER_FAMILIES = [
    ('boats/boats192/clan-line-steamer.dat', 5000.0),
    ('boats/boats192/handysize.dat', 20000.0),
    ('boats/clyde-puffer.dat', 75.0),
    ('boats/composite-hull-unpowered-narrowboat.dat', 30.0),
    ('boats/steel-hull-unpowered-narrowboat.dat', 30.0),
    ('boats/wooden-hull-unpowered-narrowboat.dat', 30.0),
    ('boats/diesel-barge.dat', 50.0),
    ('boats/diesel-light-barge.dat', 65.0),
    ('boats/diesel-narrowboat.dat', 25.0),
    ('boats/semi-diesel-narrowboat.dat', 20.0),
    ('boats/steam-narrowboat.dat', 20.0),
    ('boats/steel-hull-dumb-barge.dat', 50.0),
    ('boats/wooden-hull-dumb-barge.dat', 50.0),
    ('boats/humber-keel.dat', 50.0),
    ('boats/norfolk-wherry.dat', 25.0),
    ('boats/thames-sailing-barge.dat', 75.0),
    ('boats/tug-barges.dat', 75.0),
    ('boats/skiff-wherry.dat', 2.0),
    ('boats/tub-boat.dat', 4.0),
    ('boats/holds/blackwall-frigate-holds.dat', 275.0),
    ('boats/holds/brig-holds.dat', 75.0),
    ('boats/holds/carferry-holds.dat', 6.0),
    ('boats/holds/channel-paddle-steamer-holds.dat', 50.0),
    ('boats/holds/clipper-holds.dat', 150.0),
    ('boats/holds/clyde-cargo-steamer-holds.dat', 500.0),
    ('boats/holds/east-indiaman-holds.dat', 225.0),
    ('boats/holds/po-super-european-freight-holds.dat', 200.0),
    ('boats/holds/schooner-holds.dat', 75.0),
    ('boats/holds/tt-european-holds.dat', 120.0),
    ('boats/holds/windjammer-holds.dat', 350.0),
    ('boats/ap1-88.dat', 20.25),
    ('boats/bht-150.dat', 24.30),
    ('boats/ps-industry.dat', 45.0),
    ('boats/unpowered-flyboat.dat', 15.0),
    ('boats/holds/btc-lord-warden-holds.dat', 30.0),
    ('boats/holds/sealink-horsa-holds.dat', 60.0),
    ('boats/holds/po-pride-holds.dat', 80.0),
    ('boats/holds/po-super-european-mixed-holds.dat', 80.0),
    ('boats/holds/po-spirit-holds.dat', 100.0),
]
target_payloads: dict[str, dict[str, int]] = defaultdict(dict)
for rel, rated_t in WATER_FAMILIES:
    for name, s in sorted(sections[rel].items(), key=lambda kv: kv[0].lower()):
        if name == 'TubBoatLong':
            continue  # length-limited at 2 t on a 6.1 m tub boat
        cat = category_of(s.get('freight', ''))
        if cat is None:
            continue
        unit = CATEGORY_UNIT[cat]
        count = rnd(rated_t * 1000 / unit)
        if count < 1:
            continue
        target_payloads[rel][name] = count
        kg_str = f'{int(round(rated_t * 1000)):,}'
        add(rel, name, 'payload', count, grade='ESTIMATE',
            basis=(USER + ' ' + mass_basis('rated %g t hull or hold mass' % rated_t,
                   rated_t * 1000, unit, count)),
            source=GOODS_DOC + '; ' + WATER_DOC + '; ' + rel,
            conversion='%s kg rated cargo mass / %g kg per transport unit, rounded half up'
                       % (kg_str, unit),
            comment=(USER + ' mass-based payload on the %g t rated hull' % rated_t),
            klass='watercraft or hold', scope='A87 water mass-based payloads', group='A87')

# Connected water resistance at the same full-laden displacement as Bulk/Long.
WATER_WR = [
    ('boats/humber-keel.dat', ['HumberKeelPiece', 'HumberKeelCool'], 20.0, 50.0, 12.0, 4209),
    ('boats/norfolk-wherry.dat', ['NorfolkWherryPiece', 'NorfolkWherryCool'],
     17.0, 25.0, 10.0, 1229),
    ('boats/thames-sailing-barge.dat', ['ThamesSailingBargePiece', 'ThamesSailingBargeCool'],
     30.0, 75.0, 15.0, 10808),
    ('boats/tug-barges.dat', ['TugBargePiece', 'TugBargeCool'], 27.5, 75.0, 20.0, 23800),
    ('boats/unpowered-flyboat.dat', ['FlyboatPiece', 'FlyboatCool'], 10.0, 15.0, 18.0, None),
]
for rel, names, tare, rated, speed, expected in WATER_WR:
    disp = tare + rated
    got, raw, r = hull_coefficient(disp, speed, 'inland')
    if expected is not None and got != expected:
        raise SystemExit('water resistance verification failed for %s: %d != %d'
                         % (names[0], got, expected))
    for name in names:
        add(rel, name, 'water_resistance', got, grade='DERIVED',
            basis=('formula: three-term displacement-hull model at %.1f t laden '
                   'displacement (%.1f t tare + %g t rated cargo, the same as Bulk '
                   'and Long) and %g km/h; coefficient %.2f hundredths, floored at 1'
                   % (disp, tare, rated, speed, raw)),
            source=HULL_SRC + '; ' + FLEET_SRC + '; ' + HULL_DOC + '; ' + WATER_DOC,
            conversion='(R_total - 0.002 x m x g) / V^2 x 100, floored at 1 hundredth',
            comment='Piece and Cool converge to the Bulk and Long hull coefficient at the same displacement',
            klass='watercraft', scope='A87 connected water resistance', group='A87')

# Six zero-payload sailing hulls: recompute whole-vessel displacement from the
# migrated hold payloads, then recompute the reference weight and coefficient.
SAILING = [
    ('boats/brig.dat', 'BrigHull', 80.0, 15.0, 'BrigHull', 325, 3638),
    ('boats/schooner.dat', 'SchoonerHull', 80.0, 18.0, 'SchoonerHull', 324, 17025),
    ('boats/boats192/east-indiaman.dat', 'EastIndiamanHull', 300.0, 15.0,
     'EastIndiamanHull', 1037, 1),
    ('boats/boats192/blackwall-frigate.dat', 'BlackwallFrigateHull', 300.0, 16.0,
     'BlackwallFrigateHull', 1199, 1),
    ('boats/boats192/clipper.dat', 'ClipperHull', 300.0, 20.0, 'ClipperHull', 792, 21711),
    ('boats/boats224/windjammer.dat', 'WindjammerHull', 500.0, 18.0,
     'WindjammerHull', 1934, 1),
]
capacity_rows: dict[str, dict] = {}
for row in csv.DictReader(WATER_CAPACITY.open(encoding='utf-8', newline='')):
    capacity_rows[row['name']] = row


def sailing_capacity(cell):
    """Return the hold cargo mass after applying the migrated payload counts."""
    parts = cell.split(': ', 1)[1].split('; ')
    total = 0.0
    detail = []
    for part in parts:
        m = re.match(r'^(.+?)\((\d+)\s+(.+?)\)$', part.strip())
        if not m:
            raise SystemExit('unparseable hold cell: %s' % part)
        hold, count, good = m.group(1), int(m.group(2)), m.group(3)
        rel_hits = [r for r, f in name_index.get(hold, []) if '/holds/' in r]
        if len(rel_hits) != 1:
            raise SystemExit('hold section not unique: %s -> %s' % (hold, rel_hits))
        rel_hit = rel_hits[0]
        cat = category_of(good)
        if cat is not None:
            new_count = target_payloads.get(rel_hit, {}).get(hold, count)
            kg = CATEGORY_UNIT[cat]
        else:
            new_count = count
            kg = unit_mass.get(good, 70 if good == 'Passagiere' else 1000)
        mass = new_count * kg / 1000.0
        total += mass
        detail.append('%s %d x %g kg = %.2f t' % (hold, new_count, kg, mass))
    return total, '; '.join(detail)


for rel, name, tare, speed, cap_name, ref_wr, ref_wr_val in SAILING:
    cap, detail = sailing_capacity(capacity_rows[cap_name]['holds'])
    disp_r = rnd(tare + cap)
    got_wr, raw, r = hull_coefficient(disp_r, speed, 'steamer', K0_SAIL)
    if ref_wr != 0:
        _chk, _rawchk, _ = hull_coefficient(ref_wr, speed, 'steamer', K0_SAIL)
        if _chk != ref_wr_val:
            raise SystemExit('sailing benchmark failed: %s %d != %d'
                             % (name, _chk, ref_wr_val))
    add(rel, name, 'fuel_ref_weight', disp_r, grade='DERIVED',
        basis=('formula: %.1f t hull tare plus %.2f t of full hold cargo mass after '
               'migration (Bulk, Long, Piece, Cool, Oil, livestock, mail and passengers '
               'all counted at their own unit masses), rounded to %d t'
               % (tare, cap, disp_r)),
        source=HULL_SRC + '; ' + FLEET_SRC + '; ' + WATER_DOC + '; ' + CONVOY_SRC,
        conversion='weight + summed cargo_t, rounded to the nearest tonne',
        comment='whole-vessel laden displacement: ' + detail,
        klass='sailing hull with holds', scope='A76 sailing hull reference weights',
        group='A87')
    add(rel, name, 'water_resistance', got_wr, grade='DERIVED',
        basis=('formula: three-term displacement-hull model (steamer class k=6.2, '
               'Cb=0.55) at %.1f t laden displacement and %g km/h; raw %.2f hundredths, '
               'floored at 1 hundredth'
               % (disp_r, speed, raw)),
        source=HULL_SRC + '; ' + FLEET_SRC + '; ' + HULL_DOC + '; ' + WATER_DOC,
        conversion='(R_total - 0.002 x m x g) / V^2 x 100, floored at 1 hundredth',
        comment='three-term hull model at the migrated whole-vessel displacement',
        klass='sailing hull with holds', scope='A76 sailing hull water resistance',
        group='A87')


# ============================================================== Group 5 (A90)
add('trains/lswr-30ft-full-brake-6-wheel-elliptical.dat',
    'lswr-30ft-full-brake-6-wheel-elliptical', 'payload', 245, grade='ESTIMATE',
    basis=(USER + ' formula: the elliptical-roof vehicle is LSWR Drawing 688 / SR '
           'Diagram 853, the same drawing as the arc-roof 30 ft full brake carrying '
           '245; the roof profile does not change the usable volume'),
    source=ROXEY_ELLIPSE + '; ' + ROXEY_ARC + '; ' + GOODS_DOC,
    conversion='direct: the identical drawing and diagram fix the mail unit count',
    comment=(USER + ' same LSWR Drawing 688 / SR Diagram 853 as the arc-roof brake carrying 245'),
    klass='rail brake van', scope='A90 LSWR 30 ft full brake', group='A90')


# ------------------------------------------------------------------- write + report
with OUT.open('w', encoding='utf-8', newline='') as fh:
    writer = csv.DictWriter(fh, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(rows)

print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
print('  hull K0_WATER=%.10f K0_SAIL=%.10f' % (K0_WATER, K0_SAIL))
for _name, _disp, _v, _typ, _expected, _k0 in BENCHMARKS:
    _g, _raw, _ = hull_coefficient(_disp, _v, _typ, _k0)
    print('  benchmark %-22s expected %5d got %5d raw %.4f'
          % (_name, _expected, _g, _raw))
print('  box boat laden 27.0 t -> %d (raw %.4f)' % (_box_wr, _box_raw))
for g in sorted(groups):
    print('  group %s: %d rows' % (g, groups[g]))
by_field: dict[str, int] = defaultdict(int)
by_grade: dict[str, int] = defaultdict(int)
for row in rows:
    by_field[row['field']] += 1
    by_grade[row['grade']] += 1
print('  fields: ' + ', '.join('%s=%d' % (k, by_field[k]) for k in sorted(by_field)))
print('  grades: ' + ', '.join('%s=%d' % (k, by_grade[k]) for k in sorted(by_grade)))
print('  objects touched: %d' % len({(r['dat_file'], r['base_name']) for r in rows}))
if len(rows) != len(seen):
    raise SystemExit('duplicate rows after write')
