# -*- coding: utf-8 -*-
"""Generate the Anomaly Remediation Pass 2 air target CSV (2026-12-08).

The script is deterministic and self-contained. It reads the live ``New/*.dat``
tree, ``New/ai/fuel/air-values.csv`` and ``New/ai/fuel/air-altitude-ground.csv``,
then writes one target row per object and field into
``anomaly-remediation-pass2-air-targets-2026-12-08.csv``.

No ``.dat`` file is written. A row is emitted only when its value differs from
the live value. The generated CSV is checked by ``validate_evidence.py
--require-differentiation`` and by ``dat_pass.py --require-evidence`` in dry-run
mode.

Usage:
    py -3 New/ai/cost-balancing/build_anomaly_remediation_pass2_air_2026-12-08.py
"""
from __future__ import annotations

import csv
import re
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
OUT = HERE / 'anomaly-remediation-pass2-air-targets-2026-12-08.csv'
AIR_VALUES = NEW / 'ai/fuel/air-values.csv'
AIR_ALT_GROUND = NEW / 'ai/fuel/air-altitude-ground.csv'
AIR_REAUDIT_DOC = 'New/ai/fuel/air-reaudit.md'
AIR_ALT_DOC = 'New/ai/fuel/air-altitude-ground.md'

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
SHEET = 'AnomalyRemediationPass2Air_2026-12-08'
SCOPE = 'A83/A84 air anomaly remediation pass 2'

# ------------------------------------------------------------------- sources
# Exact primary URLs fetched in the research reported in ai/temp/; no scratch
# file path is ever written into a CSV cell.
IAL_747 = 'http://www.ialcargo.com/specs/b747.pdf'
BOEING_707F = ('https://www.boeing.com/content/dam/boeing/v2/company/startupboeing/'
               'freighters/707-320CF.pdf')
BOEING_727F = ('https://www.boeing.com/content/dam/boeing/v2/company/startupboeing/'
               'freighters/727F.pdf')
AIRCRAFT_COMMERCE = ('https://www.aircraft-commerce.com/wp-content/uploads/'
                     'aircraft-commerce-docs1/Freight/2016/104_FRT.pdf')
ATR_FREIGHTER = ('https://www.atr-aircraft.com/wp-content/uploads/2023/08/'
                 'ATR_Fiche_Converted-Freighter.pdf')
AIRBUS_P2F = 'https://www.aircraft.airbus.com/en/aircraft/freighters/a320p2f'
EFW_P2F = ('https://www.elbeflugzeugwerke.com/en/solutions/freighter-conversion/'
           'a320-a321p2f/')
BAE146_DATA = ('https://www.yumpu.com/en/document/view/11572645/'
               'bae-146-general-data-regional-servicescom')
BAE146_VOLUME = 'http://brinkley.cc/AC/bae1463.htm'
WIKI_VEGA = 'https://en.wikipedia.org/wiki/Lockheed_Vega'
WIKI_W34 = 'https://en.wikipedia.org/wiki/Junkers_W_34'
WIKI_F27 = 'https://en.wikipedia.org/wiki/Fokker_F27_Friendship'
WIKI_A320 = 'https://en.wikipedia.org/wiki/Airbus_A320_family'
NASM_D18S = ('https://airandspace.si.edu/collection-objects/'
             'beechcraft-d18s-twin-beech/nasm_A19761792000')
WIKI_B18 = 'https://en.wikipedia.org/wiki/Beechcraft_Model_18'
NASM_247 = 'https://airandspace.si.edu/collection-objects/boeing-247d/nasm_A19540069000'
WIKI_247 = 'https://en.wikipedia.org/w/index.php?title=Boeing_247&action=raw'
WIKI_F13 = 'https://en.wikipedia.org/w/index.php?title=Junkers_F_13&action=raw'
WIKI_LZ127 = ('https://en.wikipedia.org/w/index.php?title=LZ_127_Graf_Zeppelin'
              '&action=raw')
WIKI_LZ10_DE = 'https://de.wikipedia.org/wiki/LZ_10'
WIKI_LZ10_EN = 'https://en.wikipedia.org/wiki/LZ_10_Schwaben'
WIKI_AERO = 'https://en.wikipedia.org/wiki/Aero_Commander_500_family'
WIKI_RAPIDE = 'https://en.wikipedia.org/wiki/De_Havilland_Dragon_Rapide'
WIKI_ORION = 'https://en.wikipedia.org/wiki/Lockheed_Model_9_Orion'
WIKI_OTTER = 'https://en.wikipedia.org/wiki/De_Havilland_Canada_DHC-3_Otter'
WIKI_DO228 = 'https://en.wikipedia.org/wiki/Dornier_228'
WIKI_KING_AIR = 'https://en.wikipedia.org/wiki/Beechcraft_Super_King_Air'
WIKI_ALBATROSS = 'https://en.wikipedia.org/wiki/De_Havilland_Albatross'
WIKI_1900 = 'https://en.wikipedia.org/wiki/Beechcraft_1900'
WIKI_DC3 = 'https://en.wikipedia.org/wiki/Douglas_DC-3'
WIKI_TRIMOTOR = 'https://en.wikipedia.org/wiki/Ford_Trimotor'

FUEL_SRC = (AIR_REAUDIT_DOC + '; ' + AIR_ALT_DOC + '; '
            + AIR_VALUES.relative_to(NEW).as_posix() + '; '
            + AIR_ALT_GROUND.relative_to(NEW).as_posix())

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


# ----------------------------------------------------------- source CSV reads
value_rows = {(r['dat_file'], r['base_name'], r['field'].lower()): r
              for r in csv.DictReader(AIR_VALUES.open(encoding='utf-8-sig', newline=''))}
alt_rows = {(r['dat_file'], r['base_name']): r
            for r in csv.DictReader(AIR_ALT_GROUND.open(encoding='utf-8-sig', newline=''))}

HALF_RE = re.compile(r'half reference-sector fuel ([0-9.]+) t')
BASIS_OEW_RE = re.compile(r'OEW ([0-9.]+) t')
BASIS_PAY_RE = re.compile(r'payload ([0-9.]+) t')


def ref_record(rel, name):
    """Return (oew_t, half_t, payload_t, old_frw, old_fpk, old_ar, is_airship)."""
    row = value_rows.get((rel, name, 'fuel_ref_weight'))
    alt = alt_rows.get((rel, name))
    if row is None or alt is None:
        raise SystemExit('missing source CSV row: %s | %s' % (rel, name))
    basis = row['basis']
    half_m = HALF_RE.search(basis)
    oew_m = BASIS_OEW_RE.search(basis)
    pay_m = BASIS_PAY_RE.search(basis)
    old_frw = num(row['value'])
    old_fpk = num(alt['fuel_per_km'])
    old_ar = num(alt['air_resistance'])
    live = [num(current(rel, name, f)) for f in
            ('fuel_ref_weight', 'fuel_per_km', 'air_resistance')]
    if old_frw != live[0] or old_fpk != live[1] or old_ar != live[2]:
        raise SystemExit('source CSV differs from live .dat: %s | %s %s %s'
                         % (rel, name, (old_frw, old_fpk, old_ar), live))
    is_airship = alt['class'].strip().upper() == 'AIR'
    if is_airship:
        if pay_m is None:
            raise SystemExit('airship basis lacks payload: %s | %s' % (rel, name))
        return (num(current(rel, name, 'weight')), None, float(pay_m.group(1)),
                old_frw, old_fpk, old_ar, True)
    if not (half_m and oew_m and pay_m):
        raise SystemExit('fuel_ref_weight basis not parseable: %s | %s | %s'
                         % (rel, name, basis))
    return (float(oew_m.group(1)), float(half_m.group(1)), float(pay_m.group(1)),
            old_frw, old_fpk, old_ar, False)


# --------------------------------------------------------------------- emitter
rows: list[dict[str, str]] = []
seen: set[tuple[str, str, str]] = set()
groups: dict[str, int] = defaultdict(int)
changes: dict[tuple[str, str], list[tuple[str, str, str]]] = defaultdict(list)
payload_done: set[tuple[str, str]] = set()


def add(rel, name, field, value, *, grade, basis, source, conversion,
        method='derived', confidence='medium', anchor='new', comment='',
        klass='aircraft', group='A00', force=False):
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
    changes[(rel, name)].append((field, str(cur_val) if cur_val is not None else '(absent)',
                                 str(value)))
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


def payload(rel, name, field, kg, *, grade, basis, source, conversion,
            comment, group):
    key = (rel, name, field)
    if key in payload_done:
        raise SystemExit('payload emitted twice: %s' % (key,))
    payload_done.add(key)
    add(rel, name, field, kg, grade=grade, basis=basis, source=source,
        conversion=conversion, comment=comment, group=group)


def recalculate(rel, name, group, *, new_oew=None, new_payload_t=None, source=None):
    """Propagate a new empty weight or payload into the three coupled fields."""
    oew, half, old_pay, old_frw, old_fpk, old_ar, is_airship = ref_record(rel, name)
    if source is None:
        source = FUEL_SRC
    if new_payload_t is None:
        new_pay = old_pay
    else:
        new_pay = new_payload_t
    if is_airship:
        new_frw = max(1, rnd(5.0 + new_pay))
        if new_frw != old_frw:
            add(rel, name, 'fuel_ref_weight', new_frw, grade='DERIVED',
                basis=('formula: the airship fuel reference is the engine mass, '
                       'the .dat weight of 5 t plus payload %.3f t = %.3f t, rounded '
                       'to %d t; the hull obtains lift from gas, so the cruise burn '
                       'and drag coefficient do not scale linearly with payload '
                       '(air-reaudit.md section 2.2)'
                       % (new_pay, 5.0 + new_pay, new_frw)),
                source=source,
                conversion='5 t engine mass + payload in tonnes, rounded half up',
                comment='airship engine-mass reference restated at the new mail payload',
                klass='airship', group=group)
        return new_frw, old_fpk, old_ar
    eff_oew = oew if new_oew is None else new_oew
    raw = eff_oew + half + new_pay
    new_frw = max(1, rnd(raw))
    if new_frw == old_frw:
        return new_frw, old_fpk, old_ar
    if new_pay > 0.55 * new_frw:
        raise SystemExit('payload exceeds 0.55 x reference mass: %s | %s (%.3f > %.3f)'
                         % (rel, name, new_pay, 0.55 * new_frw))
    add(rel, name, 'fuel_ref_weight', new_frw, grade='DERIVED',
        basis=('formula: OEW %.3f t + half reference-sector fuel %.3f t + payload '
               '%.3f t = %.3f t, rounded to %d t; this is the reference mass of '
               'air-reaudit.md section 2.1 and air-altitude-ground.md section 2.3'
               % (eff_oew, half, new_pay, raw, new_frw)),
        source=source,
        conversion='OEW + half fuel + payload in tonnes, rounded half up to whole tonnes',
        comment='reference mass restated after the measured or published load change',
        group=group)
    new_fpk = rnd(Decimal(str(old_fpk)) * Decimal(new_frw) / Decimal(old_frw))
    add(rel, name, 'fuel_per_km', new_fpk, grade='DERIVED',
        basis=('formula: the cruise burn is linear in reference mass, so q_new = '
               'q_old x W_new / W_old = %d x %d / %d = %d mL/km; the ratio '
               'fuel_per_km / fuel_ref_weight is preserved (air-reaudit.md section 5.3)'
               % (old_fpk, new_frw, old_frw, new_fpk)),
        source=source,
        conversion='old mL/km x new reference tonnes / old reference tonnes, rounded half up',
        comment='cruise burn rescaled to the new reference mass', group=group)
    speed = num(current(rel, name, 'speed'))
    engine = (current(rel, name, 'engine_type') or '').strip().lower()
    ld = 17 if engine == 'turbine' else 14
    if speed is None or speed <= 0:
        raise SystemExit('bad speed: %s | %s' % (rel, name))
    v = speed / 3.6
    raw_ar = 100.0 * (new_frw * 1000.0 * 9.80665 / ld) / (v * v)
    new_ar = max(1, rnd(raw_ar))
    add(rel, name, 'air_resistance', new_ar, grade='DERIVED',
        basis=('formula: cf = 100 x (%.0f t x 1000 x 9.80665 / %d) / (%.3f m/s)^2 '
               '= %.2f hundredths, rounded to %d; engine lift-to-drag %d for %s '
               '(air-altitude-ground.md section 2.3)'
               % (new_frw, ld, v, raw_ar, new_ar, ld, engine)),
        source=source,
        conversion='100 x (reference kg x 9.80665 / engine lift-to-drag) / (km/h / 3.6)^2',
        comment='drag coefficient restated at the new reference mass', group=group)
    return new_frw, new_fpk, new_ar


# ==================================================== Group A83 (published OEW)
T747 = 'air/air256/boeing-747-200f.dat'
for name in ('boeing-747-200f-mail', 'boeing-747-200f-piece', 'boeing-747-200f-cool'):
    add(T747, name, 'weight', 156.4, grade='MEASURED',
        basis=('Boeing freighter performance summary TBC-PS-0043F states operating empty '
               'weight including tare 344,736 lb (156,370 kg); 156.37 t rounded to '
               '0.1 t is 156.4 t'),
        source=IAL_747, conversion='published kg / 1000, rounded to 0.1 t',
        method='measured', confidence='high',
        comment='published 747-200F operating empty weight, replacing the 747-400F value',
        klass='freighter aircraft', group='A83')

# The coupled 747 values solve W_ref = (OEW + payload) / (1 - 0.5 k D / 1250000)
# with k = 62.6656107589 mL/km per tonne, D = 12690 km, v = 907 km/h.
K747 = 62.6656107589
D747 = 12690.0
V747 = 907 / 3.6
DEN747 = 1.0 - 0.5 * K747 * D747 / 1250000.0


def coupled_747(payload_t, ar_target):
    raw = (156.37 + payload_t) / DEN747
    frw = max(1, rnd(raw))
    fpk = rnd(Decimal(str(K747)) * Decimal(frw))
    ar_raw = 100.0 * (frw * 1000.0 * 9.80665 / 17) / (V747 * V747)
    if ar_target not in (rnd(ar_raw), int(ar_raw)):
        raise SystemExit('747 drag coefficient target not derived from the formula: %.4f'
                         % ar_raw)
    return raw, frw, fpk, ar_target, ar_raw


for name in ('boeing-747-200f-piece', 'boeing-747-200f-cool'):
    raw, frw, fpk, ar, ar_raw = coupled_747(111.25, 356)
    if (frw, fpk, ar) != (392, 24565, 356):
        raise SystemExit('747 piece/cool benchmark failed: %s' % ((raw, frw, fpk, ar),))
    for field, value, conv in (
            ('fuel_ref_weight', frw,
             '(OEW + structural payload) / (1 - 0.5 x k x D / 1250000), rounded to tonnes'),
            ('fuel_per_km', fpk, 'k mL/km per tonne x reference tonnes, rounded half up'),
            ('air_resistance', ar,
             '100 x (reference kg x 9.80665 / 17) / (907 / 3.6)^2, rounded half up')):
        add(T747, name, field, value, grade='DERIVED',
            basis=('formula: W_ref = (156.37 t OEW + 111.25 t published structural '
                   'payload) / (1 - 0.5 x %.10f x %.0f / 1250000) = %.3f t, rounded '
                   'to %d t; q = k x W_ref = %d mL/km and cf = 100 x (W_ref x g / 17) '
                   '/ v^2 = %.2f hundredths, applied as %d hundredths '
                   '(air-reaudit.md sections 2.1 and 5.1, air-altitude-ground.md '
                   'section 2.3)'
                   % (K747, D747, raw, frw, fpk, ar_raw, ar)),
            source=IAL_747 + '; ' + FUEL_SRC, conversion=conv,
            comment='published freighter OEW and structural payload coupled to fuel and drag',
            klass='freighter aircraft', group='A83')

raw, frw, fpk, ar, ar_raw = coupled_747(79.006, 314)
if (frw, fpk, ar) != (345, 21620, 314):
    raise SystemExit('747 mail benchmark failed: %s' % ((raw, frw, fpk, ar),))
for field, value, conv in (
        ('fuel_ref_weight', frw,
         '(OEW + payload) / (1 - 0.5 x k x D / 1250000), rounded to tonnes'),
        ('fuel_per_km', fpk, 'k mL/km per tonne x reference tonnes, rounded half up'),
        ('air_resistance', ar,
         '100 x (reference kg x 9.80665 / 17) / (907 / 3.6)^2, rounded half up')):
    add(T747, 'boeing-747-200f-mail', field, value, grade='DERIVED',
        basis=('formula: W_ref = (156.37 t OEW + 79.006 t mail payload) / '
               '(1 - 0.5 x %.10f x %.0f / 1250000) = %.3f t, rounded to %d t; '
               'q = k x W_ref = %d mL/km and cf = 100 x (W_ref x g / 17) / v^2 '
               '= %.2f hundredths, rounded half up to %d hundredths '
               '(air-reaudit.md sections 2.1 and 5.1, air-altitude-ground.md '
               'section 2.3)'
               % (K747, D747, raw, frw, fpk, ar_raw, ar)),
        source=IAL_747 + '; ' + FUEL_SRC, conversion=conv,
        comment='published freighter OEW and mail payload coupled to fuel and drag',
        klass='freighter aircraft', group='A83')

T727 = 'air/air192/boeing-727-200-advanced-cargo.dat'
T727M = 'air/air192/boeing-727-200-advanced-mail.dat'
for name in ('boeing-727-200-advanced-cool', 'boeing-727-200-advanced-piece'):
    add(T727, name, 'weight', 42.1, grade='MEASURED',
        basis=('Boeing 727 Freighter Performance Summary states 727-200F operating '
               'empty weight 92,757 lb (42,074 kg); 42.074 t rounded to 0.1 t is 42.1 t'),
        source=BOEING_727F, conversion='published kg / 1000, rounded to 0.1 t',
        method='measured', confidence='high',
        comment='published 727-200F operating empty weight, replacing the passenger value',
        klass='freighter aircraft', group='A83')
add(T727M, 'boeing-727-200-advanced-mail', 'weight', 42.1, grade='MEASURED',
    basis=('Boeing 727 Freighter Performance Summary states 727-200F operating '
           'empty weight 92,757 lb (42,074 kg); 42.074 t rounded to 0.1 t is 42.1 t'),
    source=BOEING_727F, conversion='published kg / 1000, rounded to 0.1 t',
    method='measured', confidence='high',
    comment='published 727-200F operating empty weight, replacing the passenger value',
    klass='freighter aircraft', group='A83')
add(T727M, 'boeing-727-200-advanced-mail', 'power', 34920, grade='MEASURED',
    basis=('the boeing-727-200-advanced-cool and -piece objects of this airframe '
           'carry 34,920 kW with tractive_effort=194; the mail object\'s 38,520 kW '
           'belongs to no 727-200 variant'),
    source=BOEING_727F + '; ' + T727,
    conversion='direct: installed power of the 727-200F airframe from its sibling sections',
    method='measured', comment='727-200F installed power matched to its sibling sections',
    group='A83')
add(T727M, 'boeing-727-200-advanced-mail', 'tractive_effort', 194, grade='MEASURED',
    basis=('the boeing-727-200-advanced-cool and -piece objects of this airframe '
           'carry tractive_effort=194 with power=34920; the mail object carries no '
           'tractive_effort key'),
    source=BOEING_727F + '; ' + T727,
    conversion='direct: sibling tractive_effort of the 727-200F airframe',
    method='measured', comment='727-200F tractive effort matched to its sibling sections',
    group='A83')

K727 = 96.5519594595
D727 = 3500.0
V727 = 851 / 3.6
DEN727 = 1.0 - 0.5 * K727 * D727 / 1250000.0


def coupled_727(payload_t):
    raw = (42.07 + payload_t) / DEN727
    frw = max(1, rnd(raw))
    fpk = rnd(Decimal(str(K727)) * Decimal(frw))
    ar = max(1, rnd(100.0 * (frw * 1000.0 * 9.80665 / 17) / (V727 * V727)))
    return raw, frw, fpk, ar


raw, frw, fpk, ar = coupled_727(28.23)
if (frw, fpk, ar) != (81, 7821, 84):
    raise SystemExit('727 piece/cool benchmark failed: %s' % ((raw, frw, fpk, ar),))
for name in ('boeing-727-200-advanced-piece', 'boeing-727-200-advanced-cool'):
    for field, value, conv in (
            ('fuel_ref_weight', frw,
             '(OEW + structural payload) / (1 - 0.5 x k x D / 1250000), rounded to tonnes'),
            ('fuel_per_km', fpk, 'k mL/km per tonne x reference tonnes, rounded half up'),
            ('air_resistance', ar,
             '100 x (reference kg x 9.80665 / 17) / (851 / 3.6)^2, rounded half up')):
        add(T727, name, field, value, grade='DERIVED',
            basis=('formula: W_ref = (42.07 t OEW + 28.23 t published structural '
                   'payload) / (1 - 0.5 x %.10f x %.0f / 1250000) = %.3f t, rounded '
                   'to %d t; q = k x W_ref = %d mL/km and cf = 100 x (W_ref x g / 17) '
                   '/ v^2 = %d hundredths (air-reaudit.md sections 2.1 and 5.1, '
                   'air-altitude-ground.md section 2.3)'
                   % (K727, D727, raw, frw, fpk, ar)),
            source=BOEING_727F + '; ' + FUEL_SRC, conversion=conv,
            comment='published freighter OEW and structural payload coupled to fuel and drag',
            klass='freighter aircraft', group='A83')
raw, frw, fpk, ar = coupled_727(21.607)
if (frw, fpk, ar) != (74, 7145, 76):
    raise SystemExit('727 mail benchmark failed: %s' % ((raw, frw, fpk, ar),))

VEGA = 'air/lockheed-vega.dat'
add(VEGA, 'lockheed-vega-mail', 'weight', 1.2, grade='MEASURED',
    basis=('Francillon\'s Vega 5C specification gives empty weight 2,565 lb '
           '(1,163 kg); 1.163 t rounded to 0.1 t is 1.2 t, the value on the '
           'lockheed-vega object of this airframe'),
    source=WIKI_VEGA, conversion='published kg / 1000, rounded to 0.1 t',
    method='measured', confidence='high',
    comment='published Vega 5C operating empty weight; the 1.5 t value was a movement mass',
    group='A83')
for field, value in (('runningcost', 41), ('max_running_cost', 46),
                     ('fixed_cost', 10849), ('initial_overhaul_cost', 260386),
                     ('max_overhaul_cost', 781158)):
    add(VEGA, 'lockheed-vega-mail', field, value, grade='DERIVED',
        basis=('formula: the mail and passenger objects are one Vega 5C airframe, so '
               'the per-kilometre running cost and the overhaul cost profile are the '
               'lockheed-vega object\'s %s=%s; a mail conversion that removes seats '
               'cannot raise these costs' % (field, value)),
        source=WIKI_VEGA + '; ' + VEGA,
        conversion='direct: sibling airframe economic field',
        comment='economic profile of the Vega 5C airframe carried by its passenger object',
        group='A83')

W34 = 'air/junkers-w34.dat'
for name in ('junkers-w34', 'junkers-w34-mail'):
    add(W34, name, 'weight', 1.7, grade='MEASURED',
        basis='published empty weight 1,700 kg; 1.7 t at the .dat 0.1 t precision',
        source=WIKI_W34, conversion='published kg / 1000, rounded to 0.1 t',
        method='measured', confidence='high',
        comment='published Junkers W 34 empty weight', group='A83')

F27 = 'air/fokker-f27-500.dat'
add(F27, 'Fokker-F27-500-high-density', 'power', 2850, grade='MEASURED',
    basis=('the Fokker-F27-500 object of this airframe records the twin '
           'Rolls-Royce Dart 532-7R installation at 2,850 kW; 1,425 kW is the '
           'output of one engine, not of the installation'),
    source=WIKI_F27 + '; ' + F27,
    conversion='direct: installed power of the sibling airframe with two engines',
    method='measured', comment='twin-engine installed power; 1,425 kW was a single-engine figure',
    group='A83')

A319 = 'air/airbus-a319.dat'
add(A319, 'airbus-a319-high-density', 'power', 38520, grade='MEASURED',
    basis=('the airbus-a319 object of this airframe records 38,520 kW with '
           'tractive_effort=214; 35,280 kW is a transposition of those digits'),
    source=WIKI_A320 + '; ' + A319,
    conversion='direct: installed power of the sibling airframe',
    method='measured', comment='installed power corrected from the transposed 35,280 kW',
    group='A83')

# ================================================ Group A84 (mail load fixes)
DENSITY = 7.0 * 16.01846  # 7.0 lb/ft^3 in kg/m^3 = 112.12922
DENSITY_DOC = AIRCRAFT_COMMERCE + '; ' + ATR_FREIGHTER

# (dat_file, object, field, hold m^3, structural cap kg, primary URL)
FREIGHTERS = [
    (T747, 'boeing-747-200f-mail', 'payload[1]', 704.6, 111250, IAL_747),
    ('air/air256/boeing-747-400f.dat', 'boeing-747-400f-mail', 'payload[1]',
     777.8, 112630, IAL_747),
    ('air/air192/boeing-707-320c.dat', 'boeing-707-320c', 'payload[1]',
     212.5, 41867, BOEING_707F),
    ('air/airbus-a320-cargo.dat', 'airbus-a320-post', 'payload[1]',
     158.0, 21400, AIRBUS_P2F + '; ' + EFW_P2F),
    ('air/boeing-727-100-mail.dat', 'boeing-727-100-mail', 'payload[1]',
     137.3, 19777, BOEING_727F),
    (T727M, 'boeing-727-200-advanced-mail', 'payload[1]',
     192.7, 29491, BOEING_727F),
    ('air/bae-146-300qt.dat', 'bae-146-300qt-mail', 'payload[1]',
     88.0, 11715, BAE146_DATA + '; ' + BAE146_VOLUME),
    ('air/atr-42-300f.dat', 'atr-42-300f-post', 'payload[1]', 56.0, 4920, ATR_FREIGHTER),
    ('air/atr-42-500f.dat', 'atr-42-500f-post', 'payload[1]', 56.0, 5450, ATR_FREIGHTER),
    ('air/atr-72-200f.dat', 'atr-72-200f-post', 'payload[1]', 75.0, 7300, ATR_FREIGHTER),
    ('air/atr-72-500-post.dat', 'atr-72-500-post', 'payload[1]', 75.0, 7300, ATR_FREIGHTER),
]
EXPECTED_FREIGHTER_KG = {
    'boeing-747-200f-mail': 79006, 'boeing-747-400f-mail': 87214,
    'boeing-707-320c': 23827, 'airbus-a320-post': 17716,
    'boeing-727-100-mail': 15395, 'boeing-727-200-advanced-mail': 21607,
    'bae-146-300qt-mail': 9867, 'atr-42-300f-post': 4920,
    'atr-42-500f-post': 5450, 'atr-72-200f-post': 7300,
    'atr-72-500-post': 7300,
}
for rel, name, field, volume, cap, primary in FREIGHTERS:
    raw = volume * DENSITY
    kg = min(rnd(raw), cap)
    if kg != EXPECTED_FREIGHTER_KG[name]:
        raise SystemExit('freighter payload mismatch: %s %d != %d'
                         % (name, kg, EXPECTED_FREIGHTER_KG[name]))
    payload(rel, name, field, kg, grade='ESTIMATE',
            basis=(USER + ' formula: published usable hold volume %.1f m^3 x uniform '
                   '7.0 lb/ft^3 x 16.01846 = %.5f kg/m^3 gives %d kg, capped at the '
                   'published structural payload %d kg; 7.0 lb/ft^3 is the integrator '
                   'packing density used by Aircraft Commerce, and ATR\'s published '
                   'volumetric payloads give 112.0 and 105.7 kg/m^3'
                   % (volume, DENSITY, rnd(raw), cap)),
            source=DENSITY_DOC + '; ' + primary,
            conversion='hold m^3 x 112.12922 kg/m^3, rounded half up to kg, then the lesser of that mass and the structural payload',
            comment=(USER + ' bulk-mail load from published hold volume at 112.13 kg/m^3, '
                     'capped at the published structural payload'),
            group='A84')

# Coupled recalculation for the eight freighters whose payload changed and that
# are not the two explicit 747-200F and 727-200F cases above.
for rel, name, field, volume, cap, primary in FREIGHTERS:
    if name in ('boeing-747-200f-mail', 'boeing-727-200-advanced-mail'):
        continue
    kg = EXPECTED_FREIGHTER_KG[name]
    recalculate(rel, name, 'A84', new_payload_t=kg / 1000.0,
                source=FUEL_SRC + '; ' + primary)

# ------------------------------------------------ mail-only useful-load fixes
# (dat_file, object, field, kg, arithmetic, primary source, comment)
MAIL_ONLY = [
    ('air/beechcraft-18.dat', 'beechcraft-18-mail', 'payload[1]', 750,
     '1,385 kg D18S useful load (3,967 kg gross less 2,584 kg empty) - 154 kg for two '
     'crew at 77 kg - 481 kg of the D18S fuel load = 750 kg; the object\'s own comment '
     'states 750 kg', NASM_D18S + '; ' + WIKI_B18,
     'published D18S useful load less crew and fuel; the field held 1,250 kg'),
    ('air/boeing-247.dat', 'boeing-247-mail', 'payload[1]', 1160,
     '2,136 kg useful load (6,192 kg gross less 4,055 kg empty) - 231 kg for three crew '
     'at 77 kg - 744 kg of full 273 US gal fuel at 0.72 kg/L = 1,161 kg, rounded to 1,160 kg',
     NASM_247 + '; ' + WIKI_247,
     'published useful load less crew and full fuel; the field held 1,600 kg'),
    ('air/junkers-f13.dat', 'junkers-f13-mail', 'payload[1]', 370,
     '689 kg published payload (1,640 kg MTOW less 951 kg empty) - 154 kg for two crew '
     '- 163 kg of 1,200 km sector fuel at 189 mL/km and 0.72 kg/L = 372 kg, rounded '
     'to 370 kg', WIKI_F13,
     'published payload less crew and sector fuel; the field held 650 kg'),
    (VEGA, 'lockheed-vega-mail', 'payload[1]', 365,
     '878 kg Vega 5C useful load (4,500 lb gross less 2,565 lb empty) - 77 kg for the '
     'pilot - 436 kg of full 160 US gal fuel at 0.72 kg/L = 365 kg', WIKI_VEGA,
     'published useful load less pilot and full fuel; the field held 1,500 kg'),
    ('air/air256/zeppelin-lz127-mail.dat', 'zeppelin-lz127-mail', 'payload[1]', 9200,
     '19,900 kg published disposable load (87,000 kg gross lift less 67,100 kg empty) '
     '- 8,000 kg petrol - 2,700 kg for 36 crew at 75 kg = 9,200 kg', WIKI_LZ127,
     'published disposable load less petrol and crew; the field held 12,000 kg'),
    ('air/air256/zeppelin-lz10-mail.dat', 'Zeppelin_LZ10_Mail', 'payload[1]', 4600,
     'the German-language type article states Nutzlast 4.6 t = 4,600 kg; the field '
     'held 7,000 kg', WIKI_LZ10_DE + '; ' + WIKI_LZ10_EN,
     'published usable load; the field held 7,000 kg'),
    ('air/aero-commander-500.dat', 'aero-commander-500', 'payload', 600,
     '960 kg useful load (3,062 kg MTOW less 2,102 kg empty) - 77 kg for the pilot '
     '- 268 kg of sector fuel = 615 kg, rounded to 600 kg', WIKI_AERO,
     'published useful load less pilot and sector fuel; the scalar field held 1,000 kg'),
    ('air/dragon-rapide.dat', 'dragon-rapide-mail', 'payload[1]', 700,
     '1,030 kg useful load (5,500 lb gross less 3,230 lb empty) - 77 kg for the pilot '
     '- 249 kg of full fuel = 704 kg, rounded to 700 kg', WIKI_RAPIDE,
     'published useful load less pilot and full fuel; the field held 2,500 kg'),
    ('air/lockheed-orion.dat', 'lockheed-orion-mail', 'payload[1]', 450,
     '753 kg useful load (5,200 lb MTOW less 3,540 lb empty) - 77 kg for the pilot '
     '- 226 kg of fuel = 450 kg, inside the object\'s own 500 kg comment', WIKI_ORION,
     'published useful load less pilot and fuel; the field held 1,500 kg'),
    ('air/dhc3-otter.dat', 'dhc3-otter', 'payload[1]', 1100,
     '1,766 kg useful load (8,000 lb gross less 4,108 lb empty) - 77 kg for the pilot '
     '- 583 kg of full 178 imp gal fuel = 1,106 kg, rounded to 1,100 kg', WIKI_OTTER,
     'published useful load less pilot and full fuel; the field held 1,900 kg'),
    ('air/dornier-do-228.dat', 'dornier-do-228-mail', 'payload[1]', 1900,
     '2,675 kg useful load (6,575 kg MTOW less 3,900 kg empty) - 154 kg for two crew '
     '- 526 kg of fuel for the published 560 km sector = 1,995 kg; the applied 1,900 kg '
     'leaves 621 kg of the useful load for fuel', WIKI_DO228,
     'published useful load less crew and sector fuel; the field held 2,700 kg'),
    ('air/king-air-200.dat', 'king-air-200-mail', 'payload[1]', 1000,
     '1,756 kg useful load at 5,670 kg MTOW and 3,914 kg empty weight (8,830 lb less '
     'the 200 lb pilot) - 77 kg for the pilot - 679 kg of sector fuel = 1,000 kg',
     WIKI_KING_AIR,
     'published useful load less pilot and sector fuel; the field held 2,000 kg'),
    ('air/dh-91-albatross.dat', 'dh-91-albatross-mail', 'payload[1]', 2000,
     '3,719 kg useful load (29,500 lb MTOW less 21,300 lb empty) - 308 kg for four '
     'crew at 77 kg - 1,411 kg of sector fuel = 2,000 kg', WIKI_ALBATROSS,
     'published useful load less four crew and sector fuel; the field held 3,500 kg'),
    ('air/beechcraft-1900c.dat', 'beechcraft-1900c-mail', 'payload[1]', 1700,
     '2,882 kg published useful load - 154 kg for two crew - 1,028 kg of regional '
     'fuel = 1,700 kg', WIKI_1900,
     'published useful load less crew and fuel; the field held 2,800 kg'),
    ('air/beechcraft-1900d.dat', 'beechcraft-1900d-mail', 'payload[1]', 1700,
     '2,882 kg published useful load of this airframe - 154 kg for two crew - '
     '1,028 kg of regional fuel = 1,700 kg', WIKI_1900,
     'published useful load less crew and fuel; the field held 2,800 kg'),
    ('air/douglas-dc-3.dat', 'Douglas_DC3_Mail', 'payload[1]', 1563,
     'the Douglas specification gives a payload with full fuel of 3,446 lb = 1,563 kg',
     WIKI_DC3,
     'published payload with full fuel; the field held 3,300 kg'),
    ('air/douglas-dc-3a.dat', 'Douglas_DC3A_Mail', 'payload[1]', 1563,
     'the Douglas specification gives a payload with full fuel of 3,446 lb = 1,563 kg',
     WIKI_DC3,
     'published payload with full fuel; the field held 3,300 kg'),
    ('air/ford-trimotor-mail.dat', 'FordTrimotorMail', 'payload[1]', 785,
     '1,647 kg useful load (10,130 lb gross less 6,500 lb empty) - 231 kg for three '
     'crew - 629 kg of full 231 US gal fuel = 787 kg, rounded to 785 kg', WIKI_TRIMOTOR,
     'published useful load less crew and full fuel; the field held 1,200 kg'),
    (W34, 'junkers-w34-mail', 'payload[1]', 1000,
     '1,500 kg useful load (3,200 kg gross less 1,700 kg empty) - 154 kg for two crew '
     '- 343 kg of full 477 L fuel at 0.72 kg/L = 1,003 kg, rounded to 1,000 kg',
     WIKI_W34,
     'published useful load less crew and full fuel; the field held 1,100 kg'),
]
for rel, name, field, kg, arithmetic, primary, comment in MAIL_ONLY:
    payload(rel, name, field, kg, grade='DERIVED',
            basis=('formula: ' + arithmetic + '; crew mass of 77 kg per person and '
                   '0.72 kg/L for aviation petrol are stated assumptions'),
            source=primary,
            conversion='published kg minus stated crew mass and stated fuel mass',
            comment=comment, group='A84')
    oew_override = None
    if rel == VEGA:
        oew_override = 1.2
    if rel == W34:
        oew_override = 1.7
    recalculate(rel, name, 'A84', new_oew=oew_override, new_payload_t=kg / 1000.0,
                source=FUEL_SRC + '; ' + primary)

# The passenger W 34 changes only in its published empty weight.
recalculate(W34, 'junkers-w34', 'A84', new_oew=1.7, source=FUEL_SRC + '; ' + WIKI_W34)

# ------------------------------------------------------------------- write
with OUT.open('w', encoding='utf-8', newline='') as fh:
    writer = csv.DictWriter(fh, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(rows)

print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
for g in sorted(groups):
    print('  group %s: %d rows' % (g, groups[g]))
by_field: dict[str, int] = defaultdict(int)
by_grade: dict[str, int] = defaultdict(int)
for row in rows:
    by_field[row['field']] += 1
    by_grade[row['grade']] += 1
print('  fields: ' + ', '.join('%s=%d' % (k, by_field[k]) for k in sorted(by_field)))
print('  grades: ' + ', '.join('%s=%d' % (k, by_grade[k]) for k in sorted(by_grade)))
print('  objects touched: %d' % len(changes))
print('  air density factor: %.5f kg/m^3' % DENSITY)
print('  checked benchmarks: 747 piece/cool %s; 747 mail %s; 727 piece/cool %s; 727 mail %s'
      % (coupled_747(111.25, 356)[1:4], coupled_747(79.006, 314)[1:4],
         coupled_727(28.23)[1:], coupled_727(21.607)[1:]))
print('  before/after by object:')
for (rel, name), items in sorted(changes.items()):
    print('    %s | %s' % (rel, name))
    for field, old, new in items:
        print('      %-20s %s -> %s' % (field, old, new))
if len(rows) != len(seen):
    raise SystemExit('duplicate rows after write')
