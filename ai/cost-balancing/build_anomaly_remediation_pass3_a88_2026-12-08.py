# -*- coding: utf-8 -*-
"""Generate the Anomaly Remediation Pass 3 target CSV (2026-12-08).

The script is deterministic and self-contained. It reads the live ``New/*.dat``
tree and the goods unit masses, checks the road-wear identity used by
Simutrans-Extended, and writes one target row per object and field into
``anomaly-remediation-pass3-a88-targets-2026-12-08.csv``.

A row is emitted only when its value differs from the live value. No ``.dat``
file is written. The generated CSV is checked by ``validate_evidence.py
--require-differentiation`` and by ``dat_pass.py --require-evidence`` in dry-run
mode.

Usage:
    py -3 New/ai/cost-balancing/build_anomaly_remediation_pass3_a88_2026-12-08.py
"""
from __future__ import annotations

import csv
import re
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
OUT = HERE / 'anomaly-remediation-pass3-a88-targets-2026-12-08.csv'
GOODS = NEW / 'goods/goods-128.dat'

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
SHEET = 'AnomalyRemediationPass3_2026-12-08'
SCOPE = 'Anomaly Remediation Pass 3, lorry and steam-wagon anomalies A88'

STANDARD_AXLE_T = 8.0
BULK_KG = 1000.0
OIL_KG = 858.0
PIECE_KG = 810.0
COOL_KG = 410.0
LIVESTOCK_KG = 120.0
CARS_KG = 1800.0
POST_KG = 1.0
LONG_TON_KG = 1016.047

# ------------------------------------------------------------------- sources
CM_BT_1919 = ('https://archive.commercialmotor.com/article/13th-march-1919/10/'
              'creating-a-district-service-depot')
HMVF_BT = 'https://hmvf.co.uk/topic/38412-another-thornycroft/page/2/'
CM_BT_1919_NOV = ('https://archive.commercialmotor.com/article/28th-october-1919/16/'
                  'the-30-hp-two-ton-thornycroft')
CM_BT_1921 = ('https://archive.commercialmotor.com/article/27th-september-1921/18/'
              'thornycroft-models-for-many-purposes')
CM_BT_1925 = 'https://archive.commercialmotor.com/article/3rd-november-1925/35/thornycroft'
CM_FG_1959 = ('https://archive.commercialmotor.com/article/20th-november-1959/58/'
              'easy-to-drin-aind-to-load-sys-anthony-ellis-t-hree')
CM_QC_1931 = ('https://archive.commercialmotor.com/article/13th-january-1931/55/'
              'thornycrofts-late-it-rigid-six-wheeler-s-hortly-be')
CM_STEAM_1914 = ('https://archive.commercialmotor.com/article/january-1914/6/'
                 'representative-makes-of-steamers')
CM_YORKSHIRE_1931 = 'https://archive.commercialmotor.com/article/10th-november-1931/38/yorkshire-30'
GRACES_SENTINEL = 'https://www.gracesguide.co.uk/Sentinel'

GOODS_DOC = 'New/goods/goods-128.dat'
ENGINE_RULE = 'simutrans-extended-sources/descriptor/vehicle_desc.h'
SIMUCONF = 'New/config/simuconf.tab'
WEAR_SRC = ENGINE_RULE + '; ' + SIMUCONF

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
for _path in sorted(NEW.rglob('*.dat')):
    if '.git' in _path.parts:
        continue
    _rel = _path.relative_to(NEW).as_posix()
    for _fields in read_sections(_path):
        sections[_rel][_fields['name']] = _fields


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
for _path in sorted(NEW.rglob('goods-*.dat')):
    for _f in read_sections(_path):
        _n = _f.get('name')
        if _n and _f.get('weight_per_unit'):
            unit_mass[_n] = int(_f['weight_per_unit'])
for _n, _kg in (('Kohle', 1000), ('Bretter', 1000), ('Bucher', 810),
                ('meat', 410), ('Oel', 858), ('livestock', 120), ('Autos', 1800),
                ('Post', 1)):
    if unit_mass.get(_n) != _kg:
        raise SystemExit('goods unit mass mismatch: %s expected %s got %s'
                         % (_n, _kg, unit_mass.get(_n)))


# ------------------------------------------------------------------ road wear
def wear(axles: int, axle_load: int) -> tuple[int, float]:
    """Return the engine's way_wear_factor and the unrounded arithmetic value."""
    raw = axles * (axle_load / STANDARD_AXLE_T) ** 4 * 10000.0
    return rnd(raw), raw


WEAR_CHECKS = [
    (2, 1, 5), (2, 2, 78), (2, 3, 396), (2, 4, 1250), (2, 5, 3052),
    (2, 6, 6328), (2, 7, 11724), (3, 3, 593), (3, 5, 4578), (3, 6, 9492),
]
for _axles, _al, _want in WEAR_CHECKS:
    _got, _raw = wear(_axles, _al)
    if _got != _want:
        raise SystemExit('road-wear identity check failed: %d axles at %d t -> %d, expected %d (raw %.4f)'
                         % (_axles, _al, _got, _want, _raw))


def wear_basis(axles: int, al: int, note: str = '') -> str:
    got, raw = wear(axles, al)
    text = ('formula: %d axles x (%d t axle_load / 8 t standard axle)^4 x 10000 = %.3f, '
            'rounded half up to %d' % (axles, al, raw, got))
    return text + ('; ' + note if note else '')


# --------------------------------------------------------------------- emitter
rows: list[dict[str, str]] = []
seen: set[tuple[str, str, str]] = set()
groups: dict[str, int] = defaultdict(int)


def add(rel, name, field, value, *, grade, basis, source, conversion,
        method='derived', confidence='medium', anchor='new', comment='',
        klass='lorry', group='A88', force=False):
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
    if BANNED_RE.search(basis) or BANNED_RE.search(comment):
        raise SystemExit('banned expression: %s' % (key,))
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
        'class': klass, 'class_scope': SCOPE, 'class_share': '0',
        'status': STATUS, 'approved_by': USER, 'approved_date': APPROVED_DATE,
        'sheet': SHEET,
    })
    return rows[-1]


def mass_basis(note, kg, unit, count):
    kg_str = f'{int(round(kg)):,}' if abs(kg - round(kg)) < 1e-6 else f'{kg:g}'
    unit_str = f'{int(round(unit)):,}' if abs(unit - round(unit)) < 1e-6 else f'{unit:g}'
    return ('formula: %s; %s kg / %s kg per transport unit = %.3f, '
            'rounded to %d units with ROUND_HALF_UP'
            % (note, kg_str, unit_str, kg / unit, count))


def axle_basis(tare_t, cargo_kg, axles, al, note):
    gross = tare_t + cargo_kg / 1000.0
    return ('formula: laden gross %.2f t = %g t tare + %s kg of cargo on %d axles; '
            '%s; integer axle_load is %d t'
            % (gross, tare_t, f'{int(round(cargo_kg)):,}', axles, note, al))


def emit_pair(rel, name, al, axles, *, grade, basis, source, comment,
              klass='lorry', group='A88', method='derived', confidence='medium'):
    """Emit the axle_load and way_wear_factor rows for one section."""
    add(rel, name, 'axle_load', al, grade=grade, basis=basis, source=source,
        conversion='integer tonnes per axle used by the road-wear identity',
        method=method, confidence=confidence, comment=comment,
        klass=klass, group=group)
    add(rel, name, 'way_wear_factor', wear(axles, al)[0], grade='DERIVED',
        basis=wear_basis(axles, al), source=WEAR_SRC + '; ' + source,
        conversion='axles x (axle_load / 8)^4 x 10000, engine set_scale() rule',
        comment='road-wear factor re-derived at %d t on %d axles' % (al, axles),
        klass=klass, group=group)


# ============================================================== Thornycroft B.T.
BT = 'bus/thornycroft-bt.dat'
BT_ALL = ['ThornycroftBTBulk', 'ThornycroftBTLong', 'ThornycroftBTPiece',
          'ThornycroftBTCool', 'ThornycroftBTLivestock', 'ThornycroftBTPost',
          'ThornycroftBTCars']
BT_SRC = CM_BT_1919 + '; ' + HMVF_BT
BT_WEIGHT_BASIS = (
    USER + ' formula: the July 1916 Thornycroft catalogue quoted at '
    'https://hmvf.co.uk/topic/38412-another-thornycroft/page/2/ gives 37 cwt in running '
    'order with fuel and water; 37 x 50.8023 kg = 1,880 kg and 1.880 t rounded to 0.1 t '
    'is 1.9 t; the 24 hp pre-1919 B.T. lorry has two axles')
for _name in BT_ALL:
    add(BT, _name, 'weight', 1.9, grade='ESTIMATE', basis=BT_WEIGHT_BASIS,
        source=BT_SRC, conversion='37 cwt x 50.8023 kg / 1000, rounded to 0.1 t',
        method='derived', confidence='low',
        comment=(USER + ' running-order tare of the two-axle 24 hp B.T. for ' + _name),
        group='A88-BT')

BT_PAYLOAD = [
    ('ThornycroftBTBulk', 2, 2000, BULK_KG,
     'the 2-ton lorry rating of 2,032 kg published in The Commercial Motor on 28 October 1919 and 27 September 1921'),
    ('ThornycroftBTLong', 2, 2000, BULK_KG,
     'the 2-ton lorry rating of 2,032 kg published in The Commercial Motor on 28 October 1919 and 27 September 1921'),
    ('ThornycroftBTPiece', 2, 1778, PIECE_KG,
     'the 35-cwt van rating of 1,778 kg quoted from the July 1916 catalogue at https://hmvf.co.uk/topic/38412-another-thornycroft/page/2/'),
    ('ThornycroftBTCool', 5, 2032, COOL_KG,
     'the 2-ton lorry rating of 2,032 kg published in The Commercial Motor on 28 October 1919 and 27 September 1921'),
    ('ThornycroftBTLivestock', 4, 480, LIVESTOCK_KG,
     'four head on the volume-limited body of a 2-ton lorry'),
]
for _name, _count, _kg, _unit, _note in BT_PAYLOAD:
    add(BT, _name, 'payload', _count, grade='ESTIMATE',
        basis=(USER + ' ' + mass_basis(_note, _kg, _unit, _count)),
        source=(CM_BT_1919 + '; ' + CM_BT_1919_NOV + '; ' + CM_BT_1921 + '; '
                + HMVF_BT + '; ' + GOODS_DOC),
        conversion='published rated cargo mass / kg per transport unit, rounded half up',
        comment=(USER + ' ' + _note), group='A88-BT')

BT_CARGO = ['ThornycroftBTBulk', 'ThornycroftBTLong', 'ThornycroftBTPiece',
            'ThornycroftBTCool', 'ThornycroftBTLivestock', 'ThornycroftBTCars']
for _name in BT_CARGO:
    emit_pair(BT, _name, 2, 2, grade='ESTIMATE',
              basis=(USER + ' formula: the 1.9 t tare plus the rated cargo is carried on the '
                     'two axles of the B.T.; the integer axle_load is 2 t on the cargo sections'),
              source=BT_SRC, comment=(USER + ' two-axle axle_load for ' + _name),
              group='A88-BT', method='derived', confidence='low')
emit_pair(BT, 'ThornycroftBTPost', 1, 2, grade='ESTIMATE',
          basis=(USER + ' formula: the 1.9 t tare plus 120 kg of mail is 2.02 t on two axles, '
                 'so the integer axle_load is 1 t'),
          source=BT_SRC, comment=(USER + ' two-axle axle_load for the mail section'),
          group='A88-BT', method='derived', confidence='low')


# ============================================================== Morris FG
FG = 'bus/morris-fg.dat'
FG_ALL = ['MorrisFGBulk', 'MorrisFGLong', 'MorrisFGPiece', 'MorrisFGCool',
          'MorrisFGLivestock', 'MorrisFGPost']
FG_WEIGHT_BASIS = (
    'Commercial Motor 20 November 1959 p.58 road test states that the complete 3-ton FG '
    'with the 3.4-litre diesel and a 12 ft 4 in drop-side body weighed 2 tons 9 cwt unladen; '
    '2 tons 9 cwt = 2 x 1,016.047 kg + 9 x 50.8023 kg = 2,489 kg, rounded to 0.1 t = 2.5 t')
for _name in FG_ALL:
    add(FG, _name, 'weight', 2.5, grade='MEASURED', basis=FG_WEIGHT_BASIS,
        source=CM_FG_1959, conversion='published long tons and hundredweights x kg, rounded to 0.1 t',
        method='measured', confidence='high',
        comment='road-test unladen weight of the 3-ton FG K60 for ' + _name, group='A88-FG')

FG_PAYLOAD = [
    ('MorrisFGBulk', 3, 2921, BULK_KG),
    ('MorrisFGLong', 3, 2921, BULK_KG),
    ('MorrisFGPiece', 4, 3048, PIECE_KG),
    ('MorrisFGCool', 7, 3048, COOL_KG),
]
for _name, _count, _kg, _unit in FG_PAYLOAD:
    add(FG, _name, 'payload', _count, grade='ESTIMATE',
        basis=(USER + ' ' + mass_basis('The Commercial Motor road test of 20 November 1959 p.58 '
               'carried 2 tons 17.5 cwt = 2,921 kg; the 3-ton nominal rating is 3,048 kg',
               _kg, _unit, _count)),
        source=CM_FG_1959 + '; ' + GOODS_DOC,
        conversion='rated cargo mass / kg per transport unit, rounded half up',
        comment=(USER + ' mass-based payload for the 3-ton FG K60 ' + _name), group='A88-FG')
add(FG, 'MorrisFGLivestock', 'payload', 5, grade='ESTIMATE',
    basis=(USER + ' formula: five head at 120 kg per head = 600 kg on the volume-limited body '
           'of a 3-ton rigid; floor area, not the 3,048 kg rating, fixes the count'),
    source=CM_FG_1959 + '; ' + GOODS_DOC,
    conversion='five transport units of livestock at 120 kg each',
    comment=(USER + ' volume-limited livestock count for the 3-ton rigid'), group='A88-FG')

for _name in FG_ALL[:4]:
    emit_pair(FG, _name, 3, 2, grade='ESTIMATE',
              basis=(USER + ' formula: The Commercial Motor road test of 20 November 1959 p.58 '
                     'measured 3 tons 5 cwt = 3.30 t on the rear axle and 2 tons 5.5 cwt = 2.31 t '
                     'on the front axle; the integer axle_load for the fully laden cargo sections is 3 t'),
              source=CM_FG_1959,
              comment=(USER + ' measured-axle-derived axle_load for ' + _name),
              group='A88-FG', method='derived', confidence='medium')
for _name in ('MorrisFGLivestock', 'MorrisFGPost'):
    emit_pair(FG, _name, 2, 2, grade='ESTIMATE',
              basis=(USER + ' formula: the 2.5 t tare plus the light livestock or mail load is '
                     'carried on two axles, so the integer axle_load is 2 t'),
              source=CM_FG_1959,
              comment=(USER + ' two-axle axle_load for ' + _name),
              group='A88-FG', method='derived', confidence='low')


# ============================================================== Thornycroft Q rigid
QR = 'bus/thornycroft-q-rigid.dat'
Q_SRC = CM_BT_1919_NOV + '; ' + CM_BT_1921 + '; ' + CM_BT_1925
Q_PAYLOAD = [
    ('ThornycroftQRigidBulk', 5, 5080, BULK_KG),
    ('ThornycroftQRigidLong', 5, 5080, BULK_KG),
    ('ThornycroftQRigidOil', 6, 5080, OIL_KG),
    ('ThornycroftQRigidPiece', 6, 5080, PIECE_KG),
    ('ThornycroftQRigidCool', 12, 5080, COOL_KG),
]
for _name, _count, _kg, _unit in Q_PAYLOAD:
    add(QR, _name, 'payload', _count, grade='ESTIMATE',
        basis=(USER + ' ' + mass_basis('the Q type is rated at 5 tons = 5,080 kg',
               _kg, _unit, _count)),
        source=Q_SRC + '; ' + GOODS_DOC,
        conversion='published rated cargo mass / kg per transport unit, rounded half up',
        comment=(USER + ' mass-based payload for the 5-ton Q rigid ' + _name), group='A88-QR')
add(QR, 'ThornycroftQRigidLivestock', 'payload', 8, grade='ESTIMATE',
    basis=(USER + ' formula: eight head at 120 kg per head = 960 kg on the volume-limited body '
           'of a 5-ton rigid; floor area, not the 5,080 kg rating, fixes the count'),
    source=Q_SRC + '; ' + GOODS_DOC,
    conversion='eight transport units of livestock at 120 kg each',
    comment=(USER + ' volume-limited livestock count for the 5-ton Q rigid'), group='A88-QR')
for _name, _gross in (('ThornycroftQRigidLivestock', 4.96),
                      ('ThornycroftQRigidCars', 5.80)):
    emit_pair(QR, _name, 3, 2, grade='DERIVED',
              basis=axle_basis(4.0, 960 if 'Livestock' in _name else 1800, 2, 3,
                               'the integer axle_load is 3 t on the volume-limited body'),
              source=WEAR_SRC + '; ' + Q_SRC,
              comment='two-axle axle_load at %.2f t gross' % _gross,
              group='A88-QR')


# ============================================================== Thornycroft QC
QC = 'bus/thornycroft-qc.dat'
for _name in ('ThornycroftQCBulk', 'ThornycroftQCLong', 'ThornycroftQCPiece',
              'ThornycroftQCCool', 'ThornycroftQCFluid'):
    emit_pair(QC, _name, 6, 3, grade='DERIVED',
              basis=axle_basis(6.0, 12000, 3, 6,
                               'the Thornycroft QC rigid six-wheeler has three axles and a 12-ton pay-load'),
              source=WEAR_SRC + '; ' + CM_QC_1931,
              comment='three-axle axle_load on the rigid six-wheeled QC',
              group='A88-QC')
for _name in ('ThornycroftQCLivestock', 'ThornycroftQCCars'):
    emit_pair(QC, _name, 3, 3, grade='DERIVED',
              basis=axle_basis(6.0, 1680 if 'Livestock' in _name else 1800, 3, 3,
                               '%s is a light volume-limited body on three axles' % _name),
              source=WEAR_SRC + '; ' + CM_QC_1931,
              comment='three-axle axle_load on the light QC body', group='A88-QC')


# ============================================================== Foden compound
FODEN = 'bus/foden-compound.dat'
FODEN_ALL = ['FodenCompoundBulk', 'FodenCompoundLong', 'FodenCompoundPiece',
             'FodenCompoundCool', 'FodenCompoundLivestock', 'FodenCompoundTanker']
FODEN_WEIGHT_BASIS = (
    'Commercial Motor January 1914 p.6 maker survey states 4 tons 18 cwt 2 qrs as the tare of '
    'the five-ton Foden and adds that the tare weight is of the complete wagon in this instance; '
    '4 x 1,016.047 kg + 18 x 50.8023 kg + 2 x 12.7006 kg = 5,004 kg, rounded to 0.1 t = 5.0 t')
for _name in FODEN_ALL:
    add(FODEN, _name, 'weight', 5.0, grade='MEASURED', basis=FODEN_WEIGHT_BASIS,
        source=CM_STEAM_1914,
        conversion='published long tons, hundredweights and quarters x kg, rounded to 0.1 t',
        method='measured', confidence='high',
        comment='published complete-wagon tare of the five-ton Foden for ' + _name,
        group='A88-FODEN')
for _name in FODEN_ALL[:4] + ['FodenCompoundTanker']:
    add(FODEN, _name, 'way_wear_factor', 3052, grade='DERIVED',
        basis=wear_basis(2, 5), source=WEAR_SRC + '; ' + CM_STEAM_1914,
        conversion='axles x (axle_load / 8)^4 x 10000, engine set_scale() rule',
        comment='two-axle road wear at the declared 5 t axle_load', group='A88-FODEN')
emit_pair(FODEN, 'FodenCompoundLivestock', 3, 2, grade='DERIVED',
          basis=axle_basis(5.0, 1080, 2, 3,
                           'the livestock body is volume-limited at 6.08 t gross'),
          source=WEAR_SRC + '; ' + CM_STEAM_1914,
          comment='two-axle axle_load at the volume-limited gross', group='A88-FODEN')


# ============================================================== Leyland class F
LF = 'bus/leyland-class-f.dat'
LF_ALL = ['leyland-class-f-bulk', 'leyland-class-f-long', 'leyland-class-f-piece',
          'leyland-class-f-cool', 'leyland-class-f-livestock', 'leyland-class-f-tanker']
LF_WEIGHT_BASIS = (
    'Commercial Motor January 1914 p.6 maker survey states 4 tons 12 cwt as the tare of the '
    'standard 6-ton Leyland steam wagon; 4 x 1,016.047 kg + 12 x 50.8023 kg = 4,674 kg, '
    'rounded to 0.1 t = 4.7 t')
for _name in LF_ALL:
    add(LF, _name, 'weight', 4.7, grade='MEASURED', basis=LF_WEIGHT_BASIS,
        source=CM_STEAM_1914,
        conversion='published long tons and hundredweights x kg, rounded to 0.1 t',
        method='measured', confidence='high',
        comment='published tare of the standard 6-ton Leyland steam wagon for ' + _name,
        group='A88-LF')
for _name in LF_ALL[:4] + ['leyland-class-f-tanker']:
    add(LF, _name, 'way_wear_factor', 3052, grade='DERIVED',
        basis=wear_basis(2, 5), source=WEAR_SRC + '; ' + CM_STEAM_1914,
        conversion='axles x (axle_load / 8)^4 x 10000, engine set_scale() rule',
        comment='two-axle road wear at the declared 5 t axle_load', group='A88-LF')
emit_pair(LF, 'leyland-class-f-livestock', 3, 2, grade='DERIVED',
          basis=axle_basis(4.7, 1440, 2, 3,
                           'the livestock body is volume-limited at 6.14 t gross'),
          source=WEAR_SRC + '; ' + CM_STEAM_1914,
          comment='two-axle axle_load at the volume-limited gross', group='A88-LF')


# =================================================== remaining pre-war files
# Thornycroft steam van: the mail section declares axles=2 with no axle_load,
# which the writer resolves to (1000/2)/1000 = 0 tonnes under integer division.
SV = 'bus/thornycroft-steam-van.dat'
emit_pair(SV, 'ThornycroftSteamVanMail', 1, 2, grade='DERIVED',
          basis=('formula: with axles=2 and a 1.0 t tare, '
                 'simutrans-extended-sources/descriptor/writer/vehicle_writer.cc computes '
                 '(1,000 kg / 2) / 1,000 = 0 t in integer division; declaring axle_load=1 '
                 'prevents a zero axle load from passing every route weight check'),
          source=(WEAR_SRC + '; ' + GOODS_DOC + '; '
                  'simutrans-extended-sources/descriptor/writer/vehicle_writer.cc'),
          comment='mail section axle_load must not resolve to zero', group='A88-WEAR')
for _name in ('ThornycroftSteamVanPiece', 'ThornycroftSteamVanCool'):
    add(SV, _name, 'way_wear_factor', 5, grade='DERIVED',
        basis=wear_basis(2, 1, 'the stored 4 is the floor of 4.88, not the rounded value'),
        source=WEAR_SRC,
        conversion='axles x (axle_load / 8)^4 x 10000, engine set_scale() rule',
        comment='two-axle road wear at 1 t axle_load, rounded half up', group='A88-WEAR')

# Families with a common cargo axle_load and one volume-limited section.
# Each entry: (rel, cargo names, cargo axle_load, cargo way_wear_factor, axles,
#              [(limited name, tare, cargo kg, limited axle_load, gross note)], group).
FAMILIES = [
    ('bus/maudslay-van.dat',
     ['MaudslayVanBulk', 'MaudslayVanLong', 'MaudslayVanPiece', 'MaudslayVanCool'],
     3, 396, 2,
     [('MaudslayVanPost', 3.0, 210, 2, 'the mail section is 3.21 t gross on two axles')],
     'A88-WEAR'),
    ('bus/thornycroft-wagon.dat',
     ['ThornycroftWagonBulk', 'ThornycroftWagonLong', 'ThornycroftWagonPiece',
      'ThornycroftWagonCool'],
     3, 396, 2,
     [('ThornycroftWagonLivestock', 3.3, 600, 2, 'the livestock section is 3.9 t gross on two axles')],
     'A88-WEAR'),
    ('bus/sentinel-standard.dat',
     ['SentinelStandardBulk', 'SentinelStandardLong', 'SentinelStandardPiece',
      'SentinelStandardCool', 'SentinelStandardTanker'],
     4, 1250, 2,
     [('SentinelStandardLivestock', 5.0, 720, 3, 'the livestock section is 5.72 t gross on two axles')],
     'A88-WEAR'),
    ('bus/sentinel-standard-6t.dat',
     ['sentinel-standard-6t-bulk', 'sentinel-standard-6t-long',
      'sentinel-standard-6t-piece', 'sentinel-standard-6t-cool',
      'sentinel-standard-6t-tanker'],
     6, 6328, 2,
     [('sentinel-standard-6t-livestock', 5.6, 1440, 4,
       'the livestock section is 7.04 t gross on two axles')],
     'A88-WEAR'),
    ('bus/super-sentinel.dat',
     ['super-sentinel-bulk', 'super-sentinel-long', 'super-sentinel-piece',
      'super-sentinel-cool', 'super-sentinel-tanker'],
     6, 6328, 2,
     [('super-sentinel-livestock', 6.8, 1440, 4, 'the livestock section is 8.24 t gross on two axles')],
     'A88-WEAR'),
    ('bus/super-sentinel-pneumatic.dat',
     ['super-sentinel-pneumatic-bulk', 'super-sentinel-pneumatic-long',
      'super-sentinel-pneumatic-piece', 'super-sentinel-pneumatic-cool',
      'super-sentinel-pneumatic-tanker'],
     6, 6328, 2,
     [('super-sentinel-pneumatic-livestock', 6.8, 1440, 4,
       'the livestock section is 8.24 t gross on two axles')],
     'A88-WEAR'),
    ('bus/sentinel-s4.dat',
     ['SentinelSBulk', 'SentinelSLong', 'SentinelSPiece', 'SentinelSCool',
      'SentinelSTanker'],
     6, 6328, 2,
     [('SentinelSLivestock', 6.4, 1440, 4, 'the livestock section is 7.84 t gross on two axles')],
     'A88-WEAR'),
    ('bus/sentinel-s6.dat',
     ['sentinel-s6-bulk', 'sentinel-s6-long', 'sentinel-s6-piece',
      'sentinel-s6-cool', 'sentinel-s6-tanker'],
     5, 4578, 3,
     [('sentinel-s6-livestock', 6.8, 1920, 3, 'the livestock section is 8.72 t gross on three axles')],
     'A88-WEAR'),
    ('bus/yorkshire-steam-wagon-wh.dat',
     ['yorkshire-steam-wagon-wh-bulk', 'yorkshire-steam-wagon-wh-long',
      'yorkshire-steam-wagon-wh-piece', 'yorkshire-steam-wagon-wh-cool',
      'yorkshire-steam-wagon-wh-tanker'],
     7, 11724, 2,
     [('yorkshire-steam-wagon-wh-livestock', 7.1, 1440, 4,
       'the livestock section is 8.54 t gross on two axles')],
     'A88-WEAR'),
    ('bus/leyland-class-b.dat',
     ['leyland-class-b-bulk', 'leyland-class-b-long', 'leyland-class-b-piece',
      'leyland-class-b-cool', 'leyland-class-b-tanker'],
     4, 1250, 2,
     [('leyland-class-b-livestock', 4.2, 840, 3, 'the livestock section is 5.04 t gross on two axles')],
     'A88-WEAR'),
    ('bus/leyland-class-f2.dat',
     ['leyland-class-f2-bulk', 'leyland-class-f2-long', 'leyland-class-f2-piece',
      'leyland-class-f2-cool', 'leyland-class-f2-tanker'],
     5, 3052, 2,
     [('leyland-class-f2-livestock', 5.1, 1440, 3, 'the livestock section is 6.54 t gross on two axles')],
     'A88-WEAR'),
    ('bus/leyland-class-h.dat',
     ['leyland-class-h-bulk', 'leyland-class-h-long', 'leyland-class-h-piece',
      'leyland-class-h-cool', 'leyland-class-h-tanker'],
     5, 3052, 2,
     [('leyland-class-h-livestock', 4.9, 1080, 3, 'the livestock section is 5.98 t gross on two axles')],
     'A88-WEAR'),
    ('bus/thornycroft-q-artic.dat',
     ['ThornycroftQArticBulk', 'ThornycroftQArticLong', 'ThornycroftQArticPiece',
      'ThornycroftQArticCool', 'ThornycroftQArticFluid'],
     7, 11724, 2,
     [('ThornycroftQArticLivestock', 4.0, 1800, 3, 'the livestock body is 5.8 t gross on two trailer axles'),
      ('ThornycroftQArticCars', 4.0, 3600, 4, 'the cars body is 7.6 t gross on two trailer axles')],
     'A88-WEAR'),
    ('bus/thornycroft-amazon.dat',
     ['ThornycroftAmazonBulk', 'ThornycroftAmazonLong', 'ThornycroftAmazonPiece',
      'ThornycroftAmazonCool', 'ThornycroftAmazonFluid'],
     6, 9492, 3,
     [('ThornycroftAmazonLivestock', 4.0, 2400, 3, 'the livestock body is 6.4 t gross on three trailer axles'),
      ('ThornycroftAmazonCars', 4.0, 3600, 3, 'the cars body is 7.6 t gross on three trailer axles')],
     'A88-WEAR'),
]
for _rel, _cargo, _al, _wwf, _axles, _limited, _group in FAMILIES:
    for _name in _cargo:
        if wear(_axles, _al)[0] != _wwf:
            raise SystemExit('family wear mismatch: %s %d axles at %d t' % (_rel, _axles, _al))
        add(_rel, _name, 'axle_load', _al, grade='DERIVED',
            basis=('formula: the %d t integer axle_load is carried by each of the %d axles '
                   'of the chassis in %s and enters the road-wear identity'
                   % (_al, _axles, _rel)),
            source=WEAR_SRC + '; ' + _rel,
            conversion='integer tonnes per axle used by the road-wear identity',
            comment='chassis-matched axle_load on %d axles' % _axles,
            group=_group)
        add(_rel, _name, 'way_wear_factor', _wwf, grade='DERIVED',
            basis=wear_basis(_axles, _al),
            source=WEAR_SRC + '; ' + _rel,
            conversion='axles x (axle_load / 8)^4 x 10000, engine set_scale() rule',
            comment='road-wear factor re-derived on %d axles at %d t' % (_axles, _al),
            group=_group)
    for _name, _tare, _kg, _lal, _note in _limited:
        emit_pair(_rel, _name, _lal, _axles, grade='DERIVED',
                  basis=axle_basis(_tare, _kg, _axles, _lal, _note),
                  source=WEAR_SRC + '; ' + _rel,
                  comment='integer axle_load for the volume-limited body: ' + _note,
                  group=_group)

# Sentinel DG4 and DG6: the tare of a vehicle does not depend on the freight
# class of its body, so the split tares are unified on the same model.
DG = [
    ('bus/sentinel-dg4.dat', 6.6, 6, 6328, 2, 4, 1250,
     ['SentinelDGPiece', 'SentinelDGCool', 'SentinelDGLivestock', 'SentinelDGTanker'],
     ['SentinelDGBulk', 'SentinelDGLong', 'SentinelDGPiece', 'SentinelDGCool', 'SentinelDGTanker'],
     'SentinelDGLivestock', 8.04),
    ('bus/sentinel-dg4-pneumatic.dat', 6.6, 6, 6328, 2, 4, 1250,
     ['sentinel-dg4-pneumatic-piece', 'sentinel-dg4-pneumatic-cool',
      'sentinel-dg4-pneumatic-livestock', 'sentinel-dg4-pneumatic-tanker'],
     ['sentinel-dg4-pneumatic-bulk', 'sentinel-dg4-pneumatic-long',
      'sentinel-dg4-pneumatic-piece', 'sentinel-dg4-pneumatic-cool',
      'sentinel-dg4-pneumatic-tanker'],
     'sentinel-dg4-pneumatic-livestock', 8.04),
    ('bus/sentinel-dg6.dat', 7.4, 5, 4578, 3, 3, 593,
     ['sentinel-dg6-piece', 'sentinel-dg6-cool', 'sentinel-dg6-livestock', 'sentinel-dg6-tanker'],
     ['sentinel-dg6-bulk', 'sentinel-dg6-long', 'sentinel-dg6-piece', 'sentinel-dg6-cool',
      'sentinel-dg6-tanker'],
     'sentinel-dg6-livestock', 9.32),
    ('bus/sentinel-dg6-pneumatic.dat', 7.4, 5, 4578, 3, 3, 593,
     ['sentinel-dg6-pneumatic-piece', 'sentinel-dg6-pneumatic-cool',
      'sentinel-dg6-pneumatic-livestock', 'sentinel-dg6-pneumatic-tanker'],
     ['sentinel-dg6-pneumatic-bulk', 'sentinel-dg6-pneumatic-long',
      'sentinel-dg6-pneumatic-piece', 'sentinel-dg6-pneumatic-cool',
      'sentinel-dg6-pneumatic-tanker'],
     'sentinel-dg6-pneumatic-livestock', 9.32),
]
for (_rel, _tare, _al, _wwf, _axles, _lal, _lwwf, _split, _cargo, _liv, _gross) in DG:
    for _name in _split:
        add(_rel, _name, 'weight', _tare, grade='DERIVED',
            basis=('formula: the bulk and long sections of %s already declare a %g t tare; '
                   'the tare of a vehicle does not depend on the freight class of its body, '
                   'so the split %s t tare is unified at %g t'
                   % (_rel, _tare, current(_rel, _name, 'weight'), _tare)),
            source=_rel + '; ' + GRACES_SENTINEL,
            conversion='direct: the published chassis convention is one tare per model',
            comment='unified tare for the same chassis across freight classes', group='A88-WEAR')
    for _name in _cargo:
        add(_rel, _name, 'axle_load', _al, grade='DERIVED',
            basis=axle_basis(_tare, 8000, _axles, _al,
                             'the cargo sections of %s carry the rated load' % _rel),
            source=WEAR_SRC + '; ' + _rel,
            conversion='integer tonnes per axle used by the road-wear identity',
            comment='chassis-matched axle_load on %d axles' % _axles, group='A88-WEAR')
        add(_rel, _name, 'way_wear_factor', _wwf, grade='DERIVED',
            basis=wear_basis(_axles, _al),
            source=WEAR_SRC + '; ' + _rel,
            conversion='axles x (axle_load / 8)^4 x 10000, engine set_scale() rule',
            comment='road-wear factor re-derived on %d axles at %d t' % (_axles, _al),
            group='A88-WEAR')
    emit_pair(_rel, _liv, _lal, _axles, grade='DERIVED',
              basis=axle_basis(_tare, 1920 if _axles == 3 else 1440, _axles, _lal,
                               'the livestock section is %.2f t gross' % _gross),
              source=WEAR_SRC + '; ' + _rel,
              comment='integer axle_load for the volume-limited body at %.2f t gross' % _gross,
              group='A88-WEAR')


# ------------------------------------------------------------------- write + report
with OUT.open('w', encoding='utf-8', newline='') as fh:
    writer = csv.DictWriter(fh, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(rows)

print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
by_file: dict[str, int] = defaultdict(int)
for _row in rows:
    by_file[_row['dat_file']] += 1
for _rel in sorted(by_file):
    print('  %-42s %3d rows' % (_rel, by_file[_rel]))
for _g in sorted(groups):
    print('  group %-10s %3d rows' % (_g, groups[_g]))
by_field: dict[str, int] = defaultdict(int)
by_grade: dict[str, int] = defaultdict(int)
for _row in rows:
    by_field[_row['field']] += 1
    by_grade[_row['grade']] += 1
print('  fields: ' + ', '.join('%s=%d' % (k, by_field[k]) for k in sorted(by_field)))
print('  grades: ' + ', '.join('%s=%d' % (k, by_grade[k]) for k in sorted(by_grade)))
print('  objects touched: %d' % len({(_r['dat_file'], _r['base_name']) for _r in rows}))
if len(rows) != len(seen):
    raise SystemExit('duplicate rows after write')
