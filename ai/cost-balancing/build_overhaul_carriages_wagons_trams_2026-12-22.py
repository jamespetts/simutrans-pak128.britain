# -*- coding: utf-8 -*-
"""Generate the 2026-12-22 major-overhaul targets for carriages, wagons and trams.

This script is ``build_overhaul_carriages_wagons_trams_2026-12-14.py`` with a new output
name and date keys, a scope read from the committed 2026-12-14 target set, an anchor on
that same file and two model changes. It writes
``overhaul-carriages-wagons-trams-targets-2026-12-22.csv`` and changes no ``.dat`` file, no
shared CSV and no document. Every band, duty, role/company modifier, clamp, ratio and
zero-cost rule of the 2026-12-14 generator is unchanged.

Scope: the 1,084 objects of ``overhaul-carriages-wagons-trams-targets-2026-12-14.csv``:

* 865 standard-gauge locomotive-hauled carriages and mail vans (863 paid plus the
  two zero-cost ``railway-mail-locker`` sections, which keep every overhaul field
  at zero);
* 33 narrow-gauge carriages and mail vans;
* 82 standard-gauge freight wagons and coaching freight vans;
* 15 narrow-gauge freight wagons, including ``FR-Goods-Brake``;
* 89 non-horse tram sections (59 paid plus 30 zero-cost articulated sections that
  keep every overhaul field at zero).

The live tree holds more sections than the 2026-12-14 pass covered, so the scope is the
committed target set and every object of that set must still be live.

The band, duty and role/company modifier for each physical asset family comes from
``New/ai/cost-balancing/carriage-wagon-tram-overhaul-bands-2026-12-14.csv``
(R4, 2026-12-13). That table is
the authority for the central interval, the permitted band, and the overhaul
duration/count parameters.

Name-evident variants share one residual. Two objects whose names differ only by a clear
variant token of this sector (``overhaul_design_key.SECTOR_VARIANT_TOKENS['carriage']``)
are variants of one design. Every member of such a group is seeded with the seed string
the 2026-12-14 generator already uses for the group's alphabetically first member; every
other object keeps the seed it had.

A measured band point carries no residual. The 2026-12-14 generator describes band ``C5``
as the measured 9-11 year Mk 1/2 renovation and band ``W6`` as the measured seven-year HAA
General Repair, and then drew a residual on them. A row of those two bands takes the band
point exactly, its factor is 1.00000, and its basis prints no seed string and no draw.

Applied state. The applied distance, months and both overhaul costs are read from the
committed 2026-12-14 target CSV and not from the live tree, so a second run made after the
targets are applied reproduces the first run exactly. The old interval in years of the cost
rescale is the interval that anchored state holds: the unchanged model evaluated on each
object's own 2026-12-14 seed string, which must reproduce the anchored distance and months.
The annual provision the rescale conserves is therefore the provision the 2026-12-14 pass
left, and an object whose interval does not change keeps its anchored event cost exactly.

`max_distance_between_overhauls` is a distance in **game km**, obtained by dividing
the historical kilometres by ``KM_FACTOR = 76.0917``. No comment, basis or
conversion string in this file uses the word for the engine tile unit.

This script writes only
``overhaul-carriages-wagons-trams-targets-2026-12-22.csv``. It never edits a
``.dat`` file, a shared CSV or a document.

Usage:
    py -3 New/ai/cost-balancing/build_overhaul_carriages_wagons_trams_2026-12-22.py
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
import evidence_data as ed  # noqa: E402
from overhaul_design_key import name_variant_groups  # noqa: E402

OUT = CB / 'overhaul-carriages-wagons-trams-targets-2026-12-22.csv'
ANCHOR_CSV = CB / 'overhaul-carriages-wagons-trams-targets-2026-12-14.csv'
BANDS_CSV = HERE / 'carriage-wagon-tram-overhaul-bands-2026-12-14.csv'
REGISTRY = CB / 'vehicle-families.csv'
ADJUST = CB / 'vehicle-adjustments.csv'

KM_FACTOR = 76.0917
STATUS = 'approved'
APPROVED_BY = '[USER-DIRECTION:2026-12-22] road overhaul fuel-class and calendar pass'
APPROVED_DATE = '2026-12-22'
SHEET = 'overhaul-carriages-wagons-trams-2026-12-22'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

FIELDS_OF_PAID = (
    'max_distance_between_overhauls', 'max_months_between_overhauls',
    'initial_overhaul_cost', 'max_overhaul_cost',
    'overhauls_before_max_cost', 'overhaul_month_tenths',
)
FIELDS_OF_ZERO = ('max_distance_between_overhauls', 'max_months_between_overhauls')

BAND_SOURCE = (
    'New/ai/cost-balancing/carriage-wagon-tram-overhaul-bands-2026-12-14.csv '
    '(R4, 2026-12-13, sections 3-5); '
    'New/ai/cost-balancing/vehicle-adjustments.csv; user direction 2026-12-13'
)
COST_SOURCE = (
    'New/ai/cost-balancing/vehicle-adjustments.csv; the live .dat overhaul endpoints; '
    'user direction 2026-12-13'
)
ZERO_SOURCE = (
    'New/trams/*.dat and boats/holds/railway-mail-locker.dat live sections '
    '(cost 0, no overhaul charge); user direction 2026-12-13'
)

CONV_KM = 'historical km / 76.0917 = max_distance_between_overhauls in game km'
CONV_MONTHS = 'interval in years x 12 = max_months_between_overhauls in game months'
CONV_COST = 'raw engine money field; annualised overhaul provision held constant'
CONV_DIR = 'direct raw engine integer field'

# The section words that break one physical vehicle into several .dat sections.
# The stem derived by removing them is the seed of the residual variation, so the
# front and rear sections of one brake carriage, and every section of one modern
# articulated light rail vehicle, receive the same multiplier.
SECTION_WORDS = ('front', 'rear', 'middle', 'centre', 'center', 'motor', 'panto', 'bogie')

# The six expected groups. Counts are asserted below so that an unclassified or
# double-classified live section fails the generator instead of silently vanishing.
EXPECTED = {
    'sgc': 863, 'sgc_zero': 2, 'ngc': 33, 'sgw': 82, 'ngw': 15,
    'tram_paid': 59, 'tram_zero': 30,
}

GROUP_NAMES = {
    'sgc': 'standard-gauge locomotive-hauled carriage or mail van',
    'sgc_zero': 'zero-cost standard-gauge mail locker',
    'ngc': 'narrow-gauge carriage or mail van',
    'sgw': 'standard-gauge freight wagon or coaching freight van',
    'ngw': 'narrow-gauge freight wagon',
    'tram_paid': 'paid tram or light rail vehicle',
    'tram_zero': 'zero-cost articulated light rail section',
}


def rnd(x) -> int:
    """Round half up to an integer, matching dat_pass.parse_number."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def num(d: dict, key: str, default=0.0) -> float:
    text = str(d.get(key, '') or '').replace(',', '')
    m = re.search(r'-?\d+(?:\.\d+)?', text)
    return float(m.group(0)) if m else float(default)


def fnv1a_u(key: str) -> float:
    """Deterministic uniform value in [-1, +1] from a lower-cased ASCII key."""
    h = 2166136261
    for b in key.lower().encode('ascii', 'replace'):
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return ((h % 2001) - 1000) / 1000.0


def norm(s: str) -> str:
    """Normalised family key: lower case, no livery suffix, single separators."""
    return vf.normalise_name(s).casefold()


def stem(s: str) -> str:
    """Diagram stem shared by the sections and cargo fits of one physical vehicle."""
    s = norm(s)
    for _ in range(6):
        t = re.sub(r'-d\d+[a-z]?$', '', s)
        t = re.sub(r'-(?:' + '|'.join(SECTION_WORDS) + r')\d*$', '', t)
        t = re.sub(r'-\d+$', '', t)
        if t == s:
            break
        s = t
    return s


# ---------------------------------------------------------------------- load data
with BANDS_CSV.open(encoding='utf-8-sig', newline='') as fh:
    bands = list(csv.DictReader(fh))
if len(bands) != 932:
    raise SystemExit('expected 932 band rows, found %d' % len(bands))
if len({r['family'] for r in bands}) != 932:
    raise SystemExit('the band table has duplicate family keys')

registry = vf.read_registry(REGISTRY)
reg_by_name = {r['base_name']: r for r in registry}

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
if len(anchor_names) != 1084:
    raise SystemExit('expected 1,084 objects in the 2026-12-14 target set, found %d'
                     % len(anchor_names))
live = [d for d in live_all
        if not d['dat_file'].startswith('livery-trains/') and d['name'] in anchor_names]
if len(live) >= len(live_all):
    # Livery trains are excluded but still live; the scoped count must be smaller.
    raise SystemExit('unexpected live vehicle count: %d (all %d)' % (len(live), len(live_all)))
names = [d['name'] for d in live]
if len(names) != len(set(names)):
    raise SystemExit('duplicate live vehicle names')

adjustments = {}
with ADJUST.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        adjustments[row['match'].strip().casefold()] = float(row['maintenance'])

mu_files = {d['dat_file'] for d in live
            if (d['dat_file'].startswith('trains/')
                or d['dat_file'].startswith('london-underground/'))
            and num(d, 'power') > 0
            and (d.get('freight') or '').lower() in ('passagiere', 'post')}
GROUP_C = {'BR-491[TC]Front', 'BR-491[TC]Brake', 'BR-491[TC]Middle',
           'BR-491[TC]Buffet', 'BR-491[TC]Rear', 'BR-499[TLV]'}


def classify(d: dict) -> str | None:
    name = d['name']
    f = d['dat_file']
    waytype = (d.get('waytype') or '').lower()
    freight = (d.get('freight') or '').lower()
    power = num(d, 'power')
    engine_type = (d.get('engine_type') or '').lower()
    if waytype == 'track' and power == 0 and freight in ('passagiere', 'post'):
        if f in mu_files or name in GROUP_C or ed.is_multiple_unit(name):
            return None                     # multiple-unit stock belongs to script 2
        if name.lower().startswith('railway-mail-locker'):
            return 'sgc_zero'
        return 'sgc'
    if waytype == 'narrowgauge_track' and power == 0 and freight in ('passagiere', 'post'):
        return 'ngc'
    if waytype == 'track' and power == 0 and freight not in ('', 'none', 'passagiere', 'post'):
        return 'sgw'
    if waytype == 'narrowgauge_track' and power == 0 and freight not in ('', 'none', 'passagiere', 'post'):
        return 'ngw'
    if waytype == 'tram_track' and 'bio' not in engine_type:
        return 'tram_zero' if num(d, 'cost') == 0 else 'tram_paid'
    return None


category_of = {}
sections = defaultdict(list)
for d in live:
    cat = classify(d)
    if cat:
        category_of[d['name']] = cat
        sections[cat].append(d)
counts = {k: len(v) for k, v in sections.items()}
if counts != EXPECTED:
    raise SystemExit('scope counts %s do not match expected %s' % (counts, EXPECTED))


# ------------------------------------------------------------------- band mapping
def allowed(band: dict, cat: str) -> bool:
    wanted = ('carriage' if cat in ('sgc', 'sgc_zero', 'ngc') else
              'wagon' if cat in ('sgw', 'ngw') else 'tram')
    if band['category'] != wanted:
        return False
    is_ng = band['dat'].startswith('narrowgauge/')
    if cat in ('ngc', 'ngw'):
        return is_ng
    if cat == 'tram':
        return band['dat'].startswith('trams/')
    return not is_ng


band_exact = {}
band_stem = defaultdict(list)
band_dat = defaultdict(list)
for b in bands:
    band_exact[norm(b['family'])] = b
    band_stem[stem(b['family'])].append(b)
    band_dat[b['dat']].append(b)
for key, members in band_stem.items():
    members.sort(key=lambda b: b['family'])

mapping_methods = Counter()
band_of = {}


def map_band(d: dict) -> tuple[dict, str]:
    cat = category_of[d['name']]
    fam = reg_by_name[d['name']]['family']
    dat = d['dat_file']
    keys = [norm(fam), norm(d['name'])]
    for key in list(keys):
        for word in SECTION_WORDS:
            m = re.search(r'-' + word + r'\d*$', key)
            if m:
                base = key[:m.start()]
                keys.append(base)
                keys.extend(base + '-' + other for other in SECTION_WORDS)
    for key in keys:
        b = band_exact.get(key)
        if b and allowed(b, cat):
            return b, 'exact key'
    for key in keys:
        matching = [b for b in band_stem.get(stem(key), []) if allowed(b, cat)]
        if matching:
            return matching[0], 'family stem'
    tokens = stem(fam).split('-')
    for candidate_rows, label in ((band_dat.get(dat, []), 'same-file prefix'),
                                  (bands, 'table prefix')):
        best, best_len = None, 0
        for b in candidate_rows:
            if not allowed(b, cat):
                continue
            other = stem(b['family']).split('-')
            n = 0
            for a, c in zip(tokens, other):
                if a != c:
                    break
                n += 1
            if n > best_len:
                best, best_len = b, n
        if best is not None and best_len >= 2:
            return best, label
    # A handful of families were not listed separately by R4. Select the band of
    # the same category whose stated introduction year is nearest, with a stable
    # lexicographic tie break. It is still a row of the same companion table.
    year = num(d, 'intro_year')
    fallback = sorted((b for b in bands if allowed(b, cat)),
                      key=lambda b: (abs(num(b, 'intro') - year),
                                     bool(b['note'].strip()), b['family']))
    if fallback:
        return fallback[0], 'nearest intro year'
    raise SystemExit('no band row for %s' % d['name'])


for d in live:
    if d['name'] not in category_of:
        continue
    if category_of[d['name']] not in ('sgc_zero', 'tram_zero'):
        b, how = map_band(d)
        band_of[d['name']] = b
        mapping_methods[how] += 1


# --------------------------------------------------------- interval and variation
def adjustment_factor(name: str) -> tuple[float, str]:
    """Longest vehicle-adjustments.csv maintenance multiplier matching one tram."""
    key = norm(name)
    best = None
    for match, maintenance in adjustments.items():
        if match in key and (best is None or len(match) > len(best[0])):
            best = (match, maintenance)
    if best is None or best[1] == 1.0:
        return 1.0, ''
    return 1.0 / math.sqrt(best[1]), best[0]


# Band points the 2026-12-14 generator itself describes as measured: C5 as the measured
# 9-11 year Mk 1/2 renovation and W6 as the measured seven-year HAA General Repair. A
# measured point carries no residual, so a row of these two bands takes the band point
# exactly and its basis prints no seed string and no draw.
NO_RESIDUAL_BANDS = ('C5', 'W6')


def scaled_interval(b: dict, canon: dict, cat: str, seed: str, residual: bool) -> dict:
    """Return the interval that one factor produces on band row `b`.

    `seed` is the string the residual is keyed on and `residual` says whether a residual is
    drawn at all. Apply one factor to the years and to the kilometres. The clamp preserves
    each role/company modifier already present in the band row: when that row lies just
    outside the stated band, the modifier wins over the residual variation.
    """
    base_years = float(b['years'])
    base_km = float(b['interval_km'])
    band_lo = float(b['band_lo'])
    band_hi = float(b['band_hi'])
    if b['band'] == 'C5':
        h = 0.05                            # measured 9-11 year Mk 1/2 renovation
    elif b['band'] == 'W6':
        h = 0.04                            # measured seven-year HAA General Repair
    else:
        h = 0.08
    factor = 1.0 + h * fnv1a_u(seed) if residual else 1.0
    adj_factor, adj_key = (adjustment_factor(canon['name']) if cat == 'tram_paid'
                           else (1.0, ''))
    if adj_factor != 1.0:
        factor *= adj_factor
        factor = min(1.10, max(0.90, factor))
    lo_factor = min(band_lo, base_years) / base_years
    hi_factor = max(band_hi, base_years) / base_years
    clamped = min(hi_factor, max(lo_factor, factor))
    years = base_years * clamped
    interval_km = base_km * clamped
    return dict(h=h, factor=factor, clamped=clamped, years=years,
                interval_km=interval_km, mdo=rnd(interval_km / KM_FACTOR),
                months=rnd(years * 12), adj_factor=adj_factor, adj_key=adj_key)


# Name-evident variants of one design share one residual. `variant[name]` is the whole
# group, alphabetically ordered; a multi-member group is seeded with the seed string the
# 2026-12-14 generator already uses for its first member, and every other object keeps the
# seed string it had.
variant = name_variant_groups([d['name'] for d in live], 'carriage')
resid_seed_of = {name: stem(reg_by_name[variant[name][0]]['family'])
                 if len(variant[name]) > 1 else stem(reg_by_name[name]['family'])
                 for name in variant}
variant_groups = sorted({variant[name] for name in variant if len(variant[name]) > 1},
                        key=lambda group: group[0].lower())


# One coherence group per diagram stem and band signature. The band signature is
# part of the key because a four-wheel and a bogie narrow-gauge wagon, or a T2 and
# a T3 Glasgow tramcar, share a stem but not a duty/interval.
groups = defaultdict(list)
for name, d in ((d['name'], d) for d in live if d['name'] in band_of):
    cat = category_of[name]
    b = band_of[name]
    signature = (b['years'], b['interval_km'], b['band_lo'], b['band_hi'],
                 b['obm'], b['omt'], b['duty_km'])
    groups[(cat, stem(reg_by_name[name]['family']), signature)].append(d)

values = {}
group_detail = {}
for key in sorted(groups):
    cat, seed, _ = key
    members = sorted(groups[key], key=lambda d: d['name'])
    canon = members[0]
    b = band_of[canon['name']]
    # The anchored interval is the unchanged model evaluated on the object's own
    # 2026-12-14 seed string; it must reproduce the distance and months the anchor holds.
    anchored = scaled_interval(b, canon, cat, seed, residual=True)
    if (anchored['mdo'], anchored['months']) != (
            int(num(canon, 'max_distance_between_overhauls')),
            int(num(canon, 'max_months_between_overhauls'))):
        raise SystemExit('the 2026-12-14 model does not reproduce the anchored interval of '
                         + canon['name'])
    resid_seed = resid_seed_of[canon['name']]
    residual = b['band'] not in NO_RESIDUAL_BANDS
    iv = scaled_interval(b, canon, cat, resid_seed, residual)
    years = iv['years']
    interval_km = iv['interval_km']
    mdo = iv['mdo']
    months = iv['months']
    obm = int(b['obm'])
    omt = int(b['omt'])
    if obm < 1:
        raise SystemExit('overhauls_before_max_cost must be at least 1 when paid')

    old_years = anchored['years']
    old_init = num(canon, 'initial_overhaul_cost')
    old_max = num(canon, 'max_overhaul_cost')
    cost = num(canon, 'cost')
    old_mean = (old_init + old_max) / 2.0
    new_mean = old_mean * (years / old_years)
    if cat in ('sgw', 'ngw'):
        first_ratio, mean_ratio = 0.75, 0.875
    else:
        first_ratio, mean_ratio = 0.70, 0.85
    cap = rnd(0.40 * cost)
    if years == old_years:
        # The interval this run writes is the interval the anchored state holds, so the
        # annual provision is conserved and the anchored event cost is kept as it stands.
        init_raw, max_raw = int(old_init), int(old_max)
    else:
        max_raw = new_mean / mean_ratio
        init_raw = first_ratio * max_raw
        if max_raw > cap:
            max_raw = float(cap)
            init_raw = first_ratio * max_raw
        max_raw = max(1, rnd(max_raw))
        init_raw = max(1, rnd(init_raw))
        if max_raw < init_raw:
            max_raw = init_raw

    group_detail[key] = dict(
        canon=canon, band=b, h=iv['h'], seed=resid_seed, residual=residual,
        factor=iv['factor'], clamped=iv['clamped'],
        years=years, interval_km=interval_km, mdo=mdo, months=months,
        obm=obm, omt=omt, old_years=old_years, old_mean=old_mean,
        new_mean=new_mean, init=init_raw, max=max_raw, cap=cap,
        adj_factor=iv['adj_factor'], adj_key=iv['adj_key'],
    )
    for d in members:
        values[d['name']] = dict(
            max_distance_between_overhauls=mdo,
            max_months_between_overhauls=months,
            initial_overhaul_cost=init_raw,
            max_overhaul_cost=max_raw,
            overhauls_before_max_cost=obm,
            overhaul_month_tenths=omt,
        )

for d in sections['sgc_zero'] + sections['tram_zero']:
    values[d['name']] = dict(max_distance_between_overhauls=0,
                             max_months_between_overhauls=0)


# ---------------------------------------------------------------------- emit rows
def klass_of(cat: str, d: dict) -> str:
    if cat == 'tram_paid':
        return 'paid tram or light rail vehicle'
    if cat == 'tram_zero':
        return 'zero-price articulated light rail section'
    if cat in ('sgw', 'ngw'):
        return '%s freight wagon' % ('narrow-gauge' if cat == 'ngw' else 'standard-gauge')
    if cat in ('ngc',):
        return 'narrow-gauge carriage or mail van'
    if cat == 'sgc_zero':
        return 'zero-cost mail locker'
    freight = (d.get('freight') or '').lower()
    return ('locomotive-hauled postal carriage' if freight == 'post'
            else 'locomotive-hauled passenger carriage')


def cell(d: dict, field: str, value: int, grade: str, basis: str, source: str,
         conversion: str, method: str, confidence: str, anchor: str, years,
         comment: str, cat: str) -> dict:
    if re.search(r'\b(analogue|analogy|fleet average|spare ratio|type average)\b', basis, re.I):
        raise SystemExit('banned phrase in basis of %s %s' % (d['name'], field))
    if 'tiles' in basis.lower() or 'tiles' in conversion.lower() or 'tiles' in comment.lower():
        raise SystemExit('banned unit word in %s %s' % (d['name'], field))
    if grade == 'ESTIMATE' and not re.search(
            r'\b(formula|ratio|factor|scaled|band|interpolat|derived)\b', basis, re.I):
        raise SystemExit('ESTIMATE row lacks a differentiating formula: %s %s'
                         % (d['name'], field))
    return {
        'dat_file': d['dat_file'], 'base_name': d['name'], 'obj': 'vehicle',
        'field': field, 'value': str(value), 'grade': grade, 'basis': basis,
        'source': source, 'conversion': conversion, 'method': method,
        'confidence': confidence, 'anchor': anchor,
        'anchor_years': str(years) if years != '' else '',
        'comment': comment, 'class': klass_of(cat, d), 'class_scope': GROUP_NAMES[cat],
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': cat,
    }


rows = []
for d in live:
    cat = category_of.get(d['name'])
    if cat is None:
        continue
    name = d['name']
    v = values[name]
    year = int(num(d, 'intro_year')) or 1900
    if cat in ('sgc_zero', 'tram_zero'):
        zero_basis = (
            'direct: cost 0 and no running or overhaul charge, so the section owns '
            'no separate overhaul event; both triggers stay 0 game km and 0 game months'
        )
        for field in FIELDS_OF_ZERO:
            rows.append(cell(d, field, 0, 'DERIVED', zero_basis, ZERO_SOURCE,
                             CONV_KM if field.endswith('overhauls') and 'distance' in field
                             else CONV_MONTHS, 'derived', 'high', 'new', year,
                             '%s = 0; zero-cost section' % field, cat))
        continue

    key = (cat, stem(reg_by_name[name]['family']),
           (band_of[name]['years'], band_of[name]['interval_km'],
            band_of[name]['band_lo'], band_of[name]['band_hi'],
            band_of[name]['obm'], band_of[name]['omt'], band_of[name]['duty_km']))
    det = group_detail[key]
    b = det['band']
    band_label = '%s (%s)' % (b['band'], b['band_name'])
    seed_note = "'%s'" % det['seed']
    band_head = ('band %s %.2f yr x %.0f km/yr = %.0f km;'
                 % (band_label, float(b['years']), float(b['duty_km']),
                    float(b['interval_km'])))
    if det['residual']:
        factor_note = (
            'formula: %s seeded on diagram stem %s; factor = 1 + %.2f x FNV-1a_u(%s) = '
            '%.5f%s, clamped to %.5f; interval %.1f yr and %.0f km'
            % (band_head, det['seed'], det['h'], seed_note, det['factor'],
               (' x 1/sqrt(%.2f) from vehicle-adjustments.csv match %s'
                % (1.0 / (det['adj_factor'] ** 2), det['adj_key'])) if det['adj_key'] else '',
               det['clamped'], det['years'], det['interval_km'])
        )
    else:
        factor_note = (
            'formula: %s the generator treats this band point as measured, so the factor '
            'is exactly 1.00000 and no residual is drawn; interval %.1f yr and %.0f km'
            % (band_head, det['years'], det['interval_km'])
        )
    rows.append(cell(
        d, 'max_distance_between_overhauls', v['max_distance_between_overhauls'],
        'ESTIMATE', factor_note + '; %.0f km / 76.0917 = %d game km'
        % (det['interval_km'], v['max_distance_between_overhauls']),
        BAND_SOURCE, CONV_KM, 'derived', 'medium', 'mid-life', year,
        'band %s: %.0f km / 76.0917 = %d game km'
        % (b['band'], det['interval_km'], v['max_distance_between_overhauls']), cat))
    rows.append(cell(
        d, 'max_months_between_overhauls', v['max_months_between_overhauls'],
        'ESTIMATE', factor_note + '; %.1f yr x 12 = %d game months'
        % (det['years'], v['max_months_between_overhauls']),
        BAND_SOURCE, CONV_MONTHS, 'derived', 'medium', 'mid-life', year,
        'band %s: %.1f yr x 12 = %d game months'
        % (b['band'], det['years'], v['max_months_between_overhauls']), cat))
    if det['years'] == det['old_years']:
        cost_basis = (
            'formula: the interval %.4f yr is the interval the anchored 2026-12-14 state '
            'holds, so the annual provision P = (%.0f + %.0f)/2 / %.4f yr = %.1f raw/yr is '
            'unchanged and the event cost is unchanged at %d/%d raw; %s initial/max ratio '
            '%.2f, max = mean / %.3f, cap 40%% of cost %.0f = %d raw'
            % (det['years'], num(det['canon'], 'initial_overhaul_cost'),
               num(det['canon'], 'max_overhaul_cost'), det['old_years'],
               det['old_mean'] / det['old_years'], det['init'], det['max'],
               'wagon' if cat in ('sgw', 'ngw') else 'carriage/tram',
               0.75 if cat in ('sgw', 'ngw') else 0.70,
               0.875 if cat in ('sgw', 'ngw') else 0.85,
               num(det['canon'], 'cost'), det['cap'])
        )
    else:
        cost_basis = (
            'formula: provision P = (%.0f + %.0f)/2 / %.4f yr = %.1f raw/yr; '
            'new interval %.4f yr gives mean %.1f raw; %s initial/max ratio %.2f makes '
            'max = mean / %.3f = %.1f raw, capped at 40%% of cost %.0f = %d raw; '
            'initial = %.2f x max'
            % (num(det['canon'], 'initial_overhaul_cost'), num(det['canon'], 'max_overhaul_cost'),
               det['old_years'], det['old_mean'] / det['old_years'], det['years'],
               det['new_mean'],
               'wagon' if cat in ('sgw', 'ngw') else 'carriage/tram',
               0.75 if cat in ('sgw', 'ngw') else 0.70,
               0.875 if cat in ('sgw', 'ngw') else 0.85,
               det['new_mean'] / (0.875 if cat in ('sgw', 'ngw') else 0.85),
               num(det['canon'], 'cost'), det['cap'],
               0.75 if cat in ('sgw', 'ngw') else 0.70)
        )
    for field, value, anchor in (
            ('initial_overhaul_cost', v['initial_overhaul_cost'], 'mid-life'),
            ('max_overhaul_cost', v['max_overhaul_cost'], 'end-of-life')):
        rows.append(cell(d, field, value, 'DERIVED', cost_basis, COST_SOURCE,
                         CONV_COST, 'derived', 'medium', anchor, year,
                         '%s = %d raw; P conserved at %.1f raw/yr'
                         % (field, value, det['old_mean'] / det['old_years']), cat))
    rows.append(cell(
        d, 'overhauls_before_max_cost', v['overhauls_before_max_cost'], 'ESTIMATE',
        'formula: band %s assigns %d overhauls before the maximum-cost rung'
        % (b['band'], v['overhauls_before_max_cost']),
        BAND_SOURCE, CONV_DIR, 'derived', 'high', 'mid-life', year,
        'band %s: overhauls_before_max_cost = %d'
        % (b['band'], v['overhauls_before_max_cost']), cat))
    rows.append(cell(
        d, 'overhaul_month_tenths', v['overhaul_month_tenths'], 'ESTIMATE',
        'formula: band %s assigns %d tenths of a month of workshop time to one '
        'major overhaul' % (b['band'], v['overhaul_month_tenths']),
        BAND_SOURCE, CONV_DIR, 'derived', 'high', 'mid-life', year,
        'band %s: overhaul_month_tenths = %d'
        % (b['band'], v['overhaul_month_tenths']), cat))

if len({(r['dat_file'], r['base_name'], r['field']) for r in rows}) != len(rows):
    raise SystemExit('duplicate target rows')

# ---------------------------------------------------------------- in-memory gates
banned = re.compile(r'\b(analogue|analogy|fleet average|spare ratio|type average)\b', re.I)
differentiating = re.compile(
    r'\b(sqrt|ratio|factor|scaled|band|interpolat|inherited|extrapolat|formula|pro\s?rata)\b', re.I)
for r in rows:
    if set(r) != set(COLUMNS):
        raise SystemExit('column mismatch')
    if not all(r[c] for c in ('value', 'basis', 'source', 'conversion', 'comment', 'class')):
        raise SystemExit('empty required cell: %s %s' % (r['base_name'], r['field']))
    if banned.search(r['basis']):
        raise SystemExit('banned phrase: %s' % r['base_name'])
    if 'tiles' in (r['basis'] + r['conversion'] + r['comment']).lower():
        raise SystemExit('banned unit word: %s' % r['base_name'])
    if r['grade'] == 'ESTIMATE' and not differentiating.search(r['basis']):
        raise SystemExit('ESTIMATE without differentiation: %s' % r['base_name'])

# Asset-family equality, the check applied by validate_vehicle_families.py --targets.
family_members = defaultdict(list)
for d in live:
    name = d['name']
    if name in values and name in reg_by_name:
        family_members[reg_by_name[name]['family']].append(name)
family_defects = []
for family, members in family_members.items():
    if len(members) < 2:
        continue
    for field in ('initial_overhaul_cost', 'max_overhaul_cost',
                  'overhauls_before_max_cost', 'overhaul_month_tenths',
                  'max_distance_between_overhauls', 'max_months_between_overhauls'):
        if len({values[m][field] for m in members}) > 1:
            family_defects.append((family, field))
if family_defects:
    raise SystemExit('family defects: %s' % family_defects[:10])

# Front/rear and multi-section coherence: all members of one diagram stem with the
# same band signature must agree on every emitted overhaul field.
stem_defects = []
for key, members in groups.items():
    for field in FIELDS_OF_PAID:
        if len({values[m['name']][field] for m in members}) > 1:
            stem_defects.append((key[1], field))
if stem_defects:
    raise SystemExit('stem defects: %s' % stem_defects[:10])

# --------------------------------------------------------------------------- write
with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    w.writerows(rows)

before_md = {d['name']: int(num(d, 'max_distance_between_overhauls')) for d in live}
after_md = {n: v['max_distance_between_overhauls'] for n, v in values.items()}
by_field = Counter(r['field'] for r in rows)
print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
print('anchored %d applied values from %s' % (anchor_rows, ANCHOR_CSV.name))
print('sections: %d paid + %d zero = %d' % (
    sum(1 for d in live if category_of.get(d['name']) not in (None, 'sgc_zero', 'tram_zero')),
    len(sections['sgc_zero']) + len(sections['tram_zero']), len(values)))
print('counts: %s' % counts)
print('band mapping methods: %s' % dict(mapping_methods))
reseeded = [group for group in variant_groups
            if any(stem(reg_by_name[n]['family']) != resid_seed_of[n] for n in group)]
print('name-evident variant groups: %d (%d objects); %d groups whose paid members take '
      "the first member's seed string"
      % (len(variant_groups), sum(len(g) for g in variant_groups), len(reseeded)))
for group in reseeded:
    moved = [n for n in group if stem(reg_by_name[n]['family']) != resid_seed_of[n]]
    print('  %s -> seed %s (own seed replaced: %s)' % (', '.join(group),
                                                      resid_seed_of[group[0]],
                                                      ', '.join(moved)))
no_residual = {m['name'] for key, det in group_detail.items() if not det['residual']
                for m in groups[key]}
print('band rows with no residual (C5, W6): %d coherence groups, %d objects'
      % (sum(1 for det in group_detail.values() if not det['residual']), len(no_residual)))
before_md = {d['name']: int(num(d, 'max_distance_between_overhauls')) for d in live}
before_mm = {d['name']: int(num(d, 'max_months_between_overhauls')) for d in live}
moved_interval = sorted(n for n in values
                        if values[n]['max_distance_between_overhauls'] != before_md[n]
                        or values[n]['max_months_between_overhauls'] != before_mm[n])
print('objects whose distance or months change from the anchored 2026-12-14 value: %d'
      % len(moved_interval))
print('rows by field: %s' % dict(by_field))
before_values = sorted({before_md[n] for n in after_md if n in before_md})
after_values = sorted(set(after_md.values()))
print('distinct max_distance_between_overhauls before: %d values %s' %
      (len(before_values), before_values))
print('distinct max_distance_between_overhauls after:  %d values; first 12 %s; last 12 %s'
      % (len(after_values), after_values[:12], after_values[-12:]))
print('family defects=0; stem defects=0; duplicate rows=0')


def show(name: str) -> str:
    v = values[name]
    if 'initial_overhaul_cost' not in v:
        return ('%d game km / %d months (zero-cost section)'
                % (v['max_distance_between_overhauls'], v['max_months_between_overhauls']))
    return ('%d game km / %d months / obm %d / omt %d / init %d / max %d'
            % (v['max_distance_between_overhauls'], v['max_months_between_overhauls'],
               v['overhauls_before_max_cost'], v['overhaul_month_tenths'],
               v['initial_overhaul_cost'], v['max_overhaul_cost']))


print('\nWorked checks:')
for name in ('gwr-clerestory-brake-third-front', 'gwr-clerestory-brake-third-rear',
             'BR-Mk1-BFK-front', 'BR-Mk1-BFK-rear',
             'BR-Mk3-FO', 'Wagon Bulk Hopper(HAA)', 'wagon-ng-bulk',
             'wagon-ng-bulk-bogie', 'glasgow-coronation', 'Metrolink-T86(Front)',
             'Metrolink-T86(Rear)', 'railway-mail-locker'):
    if name in values:
        print('  %-40s %s' % (name, show(name)))
