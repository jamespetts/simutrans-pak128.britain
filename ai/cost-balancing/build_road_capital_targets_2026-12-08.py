# -*- coding: utf-8 -*-
"""Generate the A48 road-vehicle capital-cost rebalance target CSV.

The script reads the live ``New/bus/*.dat`` sections, the asset-family registry and the
2026-12-07 specialist-body multiplier table. It writes one target row per object and
field into ``road-capital-rebalance-targets-2026-12-08.csv``. No ``.dat`` file is written.

Groups A-E in the generated file:
  A  articulated tractor units and their mail-fit siblings
  B  drawbar and semi-trailers, every body, with the 0.33 refurbishment overhaul
  C  the 1971 Ford Transit Mk1 minibus
  D  post-1960 panel vans and medium rigid lorries, general and specialist bodies
  E  powered passenger vehicles introduced 1986 or later, unified seat-ladder cost

Conversion: ``raw = round(GBP1900 x 2018.617)`` at ``meters_per_tile=125`` and
``bits_per_month=22``. Rounding is half up, matching ``dat_pass.parse_number``.

Usage:
    py -3 New/ai/cost-balancing/build_road_capital_targets_2026-12-08.py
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

OUT = CB / 'road-capital-rebalance-targets-2026-12-08.csv'
REGISTRY = CB / 'vehicle-families.csv'
SPECIAL = CB / 'special-road-bodies-targets-2026-12-07.csv'
ADJUST = CB / 'vehicle-adjustments.csv'

RAW_PER_GBP1900 = Decimal('2018.617')
REFURB_SHARE = Decimal('0.33')
PRICE_REPORT = 'New/ai/cost-balancing/research-pricing-report-33.md'
BUS_REPORT = 'New/ai/cost-balancing/research-pricing-report-32.md'
SPECIAL_REPORT = 'New/ai/cost-balancing/research-special-bodies-reefer-tanker-2026-12-07.md'
LIVESTOCK_REPORT = 'New/ai/cost-balancing/research-special-bodies-livestock-carcarrier-2026-12-07.md'
SPECIAL_CSV = 'New/ai/cost-balancing/special-road-bodies-targets-2026-12-07.csv'
EVIDENCE = 'New/ai/evidence-standards.md'
VEHICLE_MODEL = 'New/ai/vehicle-cost-model.md'

STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'
SHEET = 'road-capital-rebalance-2026-12-08'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]


def rnd(x: Decimal) -> int:
    """Round a Decimal half up to an integer."""
    return int(x.quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def raw_of_gbp(gbp1900) -> int:
    return rnd(Decimal(str(gbp1900)) * RAW_PER_GBP1900)


def raw_of_raw_times(value: int, multiplier: str) -> int:
    return rnd(Decimal(value) * Decimal(multiplier))


# --------------------------------------------------------------------------- load
live = {d['name']: d for d in vf.vehicles(NEW)
        if d.get('obj', '').lower() == 'vehicle' and d.get('name')
        and d['dat_file'].startswith('bus/')}
registry = vf.read_registry(REGISTRY)
by_name = {r['base_name']: r for r in registry}

special_rows = {}
with SPECIAL.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        if row['field'] == 'cost':
            m = re.search(r'old cost\s+\d+\s+x\s+([0-9.]+)', row['basis'])
            if not m:
                raise SystemExit('special multiplier not parseable: ' + row['base_name'])
            special_rows[row['base_name']] = (Decimal(m.group(1)), row)

marque = {}
with ADJUST.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        if row['match'] == 'dennis':
            marque['dennis'] = Decimal(row['capital'])
if 'dennis' not in marque:
    raise SystemExit('dennis marque adjustment missing from vehicle-adjustments.csv')

rows: list[dict] = []
seen = set()


def emit(group, name, field, value, *, grade, method, confidence, basis, source,
         conversion, comment, anchor='new', anchor_years='', klass='', scope=''):
    if name not in live:
        raise SystemExit('%s: object not in live .dat tree: %s' % (group, name))
    d = live[name]
    key = (d['dat_file'], name, field)
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    seen.add(key)
    rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle', 'field': field,
        'value': str(value), 'grade': grade, 'basis': basis, 'source': source,
        'conversion': conversion, 'method': method, 'confidence': confidence,
        'anchor': anchor, 'anchor_years': anchor_years, 'comment': comment,
        'class': klass or group, 'class_scope': scope or ('road vehicles in New/bus/'),
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    })


CONV = 'GBP1900 / 0.00049539 = raw cost (GBP1900 x 2018.617)'

# ------------------------------------------------------------------- Group A
# (name, GBP1900, grade, method, confidence, anchor_years, basis, source, comment)
GROUP_A = [
    ('ThornycroftQArticTractor', 367, 'ESTIMATE', 'derived', 'low', '',
     'formula: 0.90 x ThornycroftQRigidBulk (408 GBP1900) for the same 1924 Q-chassis cab and fifth-wheel coupling without a cargo body',
     PRICE_REPORT,
     '1924 Q chassis with coupling: 408 x 0.90 = 367 GBP1900; equals 740,810 raw.'),
    ('ThornycroftAmazonTractor', 482, 'ESTIMATE', 'derived', 'low', '',
     'formula: 0.90 x ThornycroftStagBulk (535 GBP1900) for the heavy 6x4 petrol tractor chassis and coupling without a cargo body',
     PRICE_REPORT,
     '1933 Amazon heavy tractor: 535 x 0.90 = 482 GBP1900; equals 972,972 raw.'),
    ('ScammellMechanicalHorse', 240, 'MEASURED', 'measured', 'high', '1933',
     'Commercial Motor 2 Jun 1933 p.42: GBP 300 / 1.25 (vehicle purchase 1933 = 125)',
     PRICE_REPORT + '; individual-price-rows.csv S1',
     'Measured 1933 list: 300 / 1.25 = 240 GBP1900; equals 484,468 raw.'),
    ('ScammellScarab', 221, 'ESTIMATE', 'interpolated', 'low', '',
     'formula: interpolation on the 3-wheel mechanical-horse class between 1933 Mechanical Horse (240 GBP1900) and 1965 Townsman tractor (202 GBP1900)',
     PRICE_REPORT,
     '1948 Scarab interpolated between the 1933 and 1965 mechanical horses at 221 GBP1900.'),
    ('ScammellTownsman', 202, 'DERIVED', 'derived', 'medium', '1965',
     'Commercial Motor 11 Jun 1965 p.62: GBP 1,737 complete 3-ton outfit / 5.15 (vehicle purchase 1965 = 515) = 337.3 GBP1900 x 0.60 mechanical-horse tractor share (research-pricing-report-33.md s.3.2)',
     PRICE_REPORT + '; individual-price-rows.csv S6',
     '1967 Townsman: 337.3 x 0.60 = 202 GBP1900; equals 407,760 raw.'),
    ('ScammellHighwayman', 638, 'ESTIMATE', 'derived', 'low', '',
     'formula: physical GCW tractor 36.5 x 24^0.90 = 638 GBP1900 for a 24 t GCW heavy tractor (120 kW, 8 t tare), consistent with 1955 ScammellRoutemanBulk (665 GBP1900)',
     PRICE_REPORT,
     '1955 Highwayman: 36.5 x 24^0.90 = 638 GBP1900; equals 1,287,876 raw.'),
    ('ScammellHandyman', 686, 'ESTIMATE', 'derived', 'low', '',
     'formula: physical GCW tractor 36.5 x 26^0.90 = 686 GBP1900 for the uprated 145 kW cab-over tractor (8 t tare, 26-30 t GCW)',
     PRICE_REPORT,
     '1955 Handyman: 36.5 x 26^0.90 = 686 GBP1900; equals 1,384,731 raw.'),
]
for name, gbp, grade, method, conf, ayears, basis, source, comment in GROUP_A:
    emit('A', name, 'cost', raw_of_gbp(gbp), grade=grade, method=method,
         confidence=conf, basis=basis, source=source, conversion=CONV,
         comment=comment, anchor_years=ayears,
         klass='articulated tractor unit',
         scope='non-steam articulated tractor units in New/bus/')

GROUP_A_PAIRS = [
    ('LeylandT45Roadtrain', 'LeylandT45RoadtrainMail', 1007, 'MEASURED', '1980',
     'Commercial Motor 5 Jul 1980 p.118: GBP 25,495 as tested including fifth wheel / 25.31 (vehicle purchase 1980 = 2531)',
     '1980 T45 Roadtrain: 25,495 / 25.31 = 1007 GBP1900; equals 2,032,747 raw.'),
    ('LeylandDAF85Artic', 'LeylandDAF85ArticMail', 1068, 'MEASURED', '1993',
     'Commercial Motor 9 Sep 1993 p.36 (Leyland DAF FT85.360 4x2): GBP 61,080 basic chassis / 57.21 (vehicle purchase 1993 = 5721)',
     '1993 FT85.360: 61,080 / 57.21 = 1068 GBP1900; equals 2,155,881 raw.'),
    ('LeylandDAF95Artic', 'LeylandDAF95ArticMail', 1122, 'DERIVED', '1989',
     'Commercial Motor 12 Jan 1989 p.34 (Leyland DAF 95.310 6x2): GBP 46,000 / 45.90 = 1002 GBP1900 scaled by formula power ratio (282/225)^0.5 = 1.120 to the 282 kW flagship, bounded by the 1993 FT85.360 (1068) and 1997 DAF 95XF (1192)',
     '1989 95.310 1002 x (282/225)^0.5 = 1122 GBP1900; equals 2,264,487 raw.'),
    ('DAFCFArtic', 'DAFCFArticMail', 972, 'MEASURED', '1999',
     'Commercial Motor 23 Dec 1999 p.25 (DAF FT 85CF 340): GBP 62,360 / 64.14 (vehicle purchase 1999 = 6414)',
     '1999 FT 85CF 340: 62,360 / 64.14 = 972 GBP1900; equals 1,961,274 raw.'),
    ('DAFXFArtic', 'DAFXFArticMail', 1192, 'MEASURED', '1997',
     'Commercial Motor 23 Oct 1997 p.39 (DAF 95XF): GBP 72,790 basic chassis / 61.07 (vehicle purchase 1997 = 6107)',
     '1997 DAF 95XF: 72,790 / 61.07 = 1192 GBP1900; equals 2,405,791 raw.'),
]
for base, mail, gbp, grade, ayears, basis, comment in GROUP_A_PAIRS:
    for name in (base, mail):
        emit('A', name, 'cost', raw_of_gbp(gbp), grade=grade,
             method='measured' if grade == 'MEASURED' else 'derived',
             confidence='high' if grade == 'MEASURED' else 'medium',
             basis=basis, source=PRICE_REPORT + '; individual-price-rows.csv',
             conversion=CONV, comment=comment, anchor_years=ayears,
             klass='articulated tractor unit',
             scope='articulated tractor and its mail-fit sibling')
# ScammellCrusader stays at its measured 983 GBP1900 (1,984,237 raw); no row emitted.

# ------------------------------------------------------------------- Group B
# (dat file, trailer name prefix, GBP1900, grade, method, confidence, anchor_years,
#  basis, source, comment)
GROUP_B = [
    ('bus/lorry-trailers-early.dat', 'lorry-trailer-early-', 61, 'ESTIMATE', 'derived', 'low', '',
     'formula: drawbar wagon 50 x (3/2)^0.5 = 61 GBP1900, consistent with EagleTrailerBulk (6 t, 87 GBP1900)',
     PRICE_REPORT, '1900 3 t drawbar trailer: 50 x sqrt(1.5) = 61 GBP1900.'),
    ('bus/lorry-trailers-5t.dat', 'lorry-trailer-5t-', 79, 'ESTIMATE', 'derived', 'low', '',
     'formula: drawbar wagon 50 x (5/2)^0.5 = 79 GBP1900, monotonic between 3 t (61) and 6 t Eagle (87)',
     PRICE_REPORT, '1907 5 t drawbar trailer: 50 x sqrt(2.5) = 79 GBP1900.'),
    ('bus/thornycroft-q-artic.dat', 'ThornycroftQArtic', 198, 'ESTIMATE', 'derived', 'low', '',
     'formula: 35% combination share behind ThornycroftQArticTractor (367 x 0.35/0.65 = 198 GBP1900)',
     PRICE_REPORT, '1924 10 t semi-trailer: 367 x 0.35/0.65 = 198 GBP1900.'),
    ('bus/thornycroft-amazon.dat', 'ThornycroftAmazon', 260, 'ESTIMATE', 'derived', 'low', '',
     'formula: 35% combination share behind ThornycroftAmazonTractor (482 x 0.35/0.65 = 260 GBP1900)',
     PRICE_REPORT, '1933 14 t semi-trailer: 482 x 0.35/0.65 = 260 GBP1900.'),
    ('bus/scammell-mechanical-horse.dat', 'ScammellMechHorseTrailer', 148, 'DERIVED', 'derived', 'medium', '1939-1965',
     'formula: 40% combination share on the mechanical-horse family (221 x 0.40/0.60 = 147.3, rounded to 148 GBP1900); Townsman plus trailer equals 350 GBP1900 against the measured 1965 Townsman outfit of 337 GBP1900',
     PRICE_REPORT, '3-6 t mechanical-horse trailer: 221 x 0.40/0.60 = 148 GBP1900.'),
    ('bus/scammell-1955-artic.dat', 'Scammell1955Trailer', 345, 'MEASURED', 'measured', 'high', '1964',
     'Commercial Motor 31 Jul 1964 p.35: Scammell bogie semi-trailer GBP 1,695 / 4.91 (vehicle purchase 1964 = 491)',
     PRICE_REPORT + '; individual-price-rows.csv S5', '1964 20 t semi-trailer: 1695 / 4.91 = 345 GBP1900.'),
    ('bus/scammell-crusader.dat', 'ScammellCrusaderTrailer', 357, 'MEASURED', 'measured', 'high', '1969',
     'Commercial Motor 4 Jul 1969 p.62: York 32 ft semi-trailer GBP 2,094 / 5.87 (vehicle purchase 1969 = 587)',
     PRICE_REPORT + '; individual-price-rows.csv S7', '1969 35 t semi-trailer: 2094 / 5.87 = 357 GBP1900.'),
    ('bus/standard-artics.dat', 'StandardArticTrailer', 250, 'DERIVED', 'derived', 'medium', '1996-2026',
     'formula: 0.80 x three-axle LargeArticTrailer (313 GBP1900), placing the two-axle standard trailer at 20.5% of the DAF CF combination inside the measured 19-22% RHA/D-Tec band',
     PRICE_REPORT, '40 t two-axle semi-trailer: 313 x 0.80 = 250 GBP1900.'),
    ('bus/large-artics.dat', 'LargeArticTrailer', 313, 'MEASURED', 'measured', 'high', '1996',
     'Commercial Motor 5 Sep 1996 p.39: D-Tec spaceframe semi-trailer GBP 19,000 / 60.76 (vehicle purchase 1996 = 6076), 20.8% of the DAF XF combination',
     PRICE_REPORT + '; individual-price-rows.csv S13', '1996 48 t three-axle semi-trailer: 19000 / 60.76 = 313 GBP1900.'),
]

GENERAL_SUFFIXES = ('bulk', 'long', 'piece', 'mail', 'post')
SPECIAL_TOKENS = ('cool', 'fluid', 'livestock', 'cars')


def special_multiplier(name):
    if name in special_rows:
        return special_rows[name]
    return None


for dat_file, prefix, gbp, grade, method, conf, ayears, basis, source, comment in GROUP_B:
    base_raw = raw_of_gbp(gbp)
    members = sorted((d for n, d in live.items()
                      if d['dat_file'] == dat_file and n.startswith(prefix)),
                     key=lambda d: d['name'])
    if not members:
        raise SystemExit('no trailer members for %s %s' % (dat_file, prefix))
    for d in members:
        name = d['name']
        low = name.lower()
        multi = special_multiplier(name)
        if multi is not None and any(t in low for t in SPECIAL_TOKENS):
            m, srow = multi
            value = raw_of_raw_times(base_raw, str(m))
            sp_grade = srow['grade']
            sp_conf = srow['confidence']
            sp_comment = ('specialist body: %s x %s = %s raw on the general-freight floor %s raw; '
                          'refurbishment overhaul 0.33 x cost' % (base_raw, m, value, base_raw))
            sp_basis = re.sub(
                r'old cost\s+\d+\s+x\s+([0-9.]+)\s*=\s*\d+',
                'general-freight base cost %s x %s = %s' % (base_raw, m, value),
                srow['basis'],
            )
            emit('B', name, 'cost', value, grade=sp_grade, method='derived',
                 confidence=sp_conf, basis=sp_basis, source=srow['source'],
                 conversion=srow['conversion'], comment=sp_comment, anchor_years=ayears,
                 klass='semi-trailer specialist body',
                 scope='specialist bodies on %s' % prefix)
        elif any(low.endswith(s) for s in GENERAL_SUFFIXES):
            value = base_raw
            emit('B', name, 'cost', base_raw, grade=grade, method=method,
                 confidence=conf, basis=basis, source=source, conversion=CONV,
                 comment=comment, anchor_years=ayears,
                 klass='general-freight semi-trailer',
                 scope='general-freight bodies on %s' % prefix)
        else:
            continue  # powered tractor in the same file, handled in Group A
        overhaul = rnd(Decimal(value) * REFURB_SHARE)
        for field in ('initial_overhaul_cost', 'max_overhaul_cost'):
            emit('B', name, field, overhaul, grade='DERIVED', method='derived',
                 confidence='medium',
                 basis='formula: trailer refurbishment overhaul is 0.33 x the object cost, preserving the 2026-12-07 specialist-body floor',
                 source=SPECIAL_CSV + '; ' + VEHICLE_MODEL,
                 conversion='GBP1900 / 0.00049539 = raw overhaul (GBP1900 x 2018.617)',
                 comment='0.33 x %s raw = %s raw' % (value, overhaul),
                 anchor='mid-life', anchor_years=ayears,
                 klass='trailer refurbishment',
                 scope='every body of %s' % prefix)

# ------------------------------------------------------------------- Group C
emit('C', 'ford-transit-mk1-minibus', 'cost', raw_of_gbp(208),
     grade='MEASURED', method='measured', confidence='high', anchor_years='1971',
     basis='Commercial Motor 29 Jan 1971 p.30: Ford Transit LWB 15-seat standard bus GBP 1,325 plus Perkins 4.108 diesel option GBP 154 = GBP 1,479 / 7.10 (vehicle purchase 1971 = 710)',
     source=PRICE_REPORT + '; individual-price-rows.csv', conversion=CONV,
     comment='1971 Transit LWB minibus: 1479 / 7.10 = 208 GBP1900; equals 419,872 raw.',
     klass='van-derived minibus', scope='1971 Ford Transit Mk1 minibus')

# ------------------------------------------------------------------- Group D
# (dat file, general name prefix set, GBP1900, grade, method, confidence,
#  anchor_years, basis, source, comment)
GROUP_D = [
    ('bus/ford-transit-mk1.dat', ('ford-transit-mk1-',), 181, 'MEASURED', 'measured', 'high', '1971',
     'Commercial Motor 29 Jan 1971 p.30: Ford Transit 175 LWB van GBP 1,131 plus Perkins 4.108 diesel GBP 154 = GBP 1,285 / 7.10',
     '1971 Transit 175 LWB diesel: 1285 / 7.10 = 181 GBP1900; equals 365,370 raw.'),
    ('bus/austin-morris-ea.dat', ('AustinMorrisEA',), 160, 'ESTIMATE', 'interpolated', 'medium', '1959-1979',
     'formula: interpolation on the large-panel-van class between 1959 Morris LD petrol (165 GBP1900) and 1979 Ford Transit petrol (160 GBP1900); the 1968 Austin/Morris EA petrol large van takes 160 GBP1900',
     '1968 Austin/Morris EA: 160 GBP1900; equals 322,979 raw.'),
    ('bus/leyland-sherpa.dat', ('LeylandSherpa',), 185, 'ESTIMATE', 'interpolated', 'low', '1971-1985',
     'formula: interpolation between 1971 Transit LWB diesel (181 GBP1900) and 1985 Bedford Express diesel (179 GBP1900) / 1986 Transit 100L diesel (217 GBP1900)',
     '1976 Sherpa diesel: 185 GBP1900; equals 373,444 raw.'),
    ('bus/austin-maestro-van.dat', ('AustinMaestro',), 128, 'ESTIMATE', 'inherited', 'medium', '1986-1990',
     'formula: inherited from the contemporary small car-derived petrol van class anchored on 1986 Ford Escort 1.3 petrol (128 GBP1900) and 1990 Escort Popular (128.5 GBP1900)',
     '1984 Maestro van: 128 GBP1900; equals 258,383 raw.'),
    ('bus/ford-escort-van.dat', ('FordEscort',), 128, 'MEASURED', 'measured', 'high', '1986',
     'Commercial Motor 7 Jun 1986 p.23 (Ford Escort 1.3 petrol Combi GBP 4,682 / 36.58 = 128.0; corroborated by 26 Apr 1990 p.6 Escort Popular GBP 6,415 / 49.93 = 128.5)',
     '1986 Escort Combi: 4682 / 36.58 = 128 GBP1900; equals 258,383 raw.'),
    ('bus/ford-transit.dat', ('FordTransit',), 246, 'MEASURED', 'measured', 'high', '1991',
     'Commercial Motor 17 Oct 1991 p.10 (Ford Transit 150 Standard turbo-diesel GBP 13,280 ex-VAT / 53.91 = 246.3; spans 1986 Transit 100L 217, 1991 190 LWB 288 and 2026 Transit 350 322)',
     '1991 Transit 150 TD: 13280 / 53.91 = 246 GBP1900; equals 496,579 raw.'),
    ('bus/leyland-daf-200.dat', ('LeylandDAF200',), 225, 'ESTIMATE', 'interpolated', 'low', '1986-1991',
     'formula: interpolation between 1986 Ford Transit 100L diesel (217 GBP1900) and 1991 Ford Transit 150 TD (246 GBP1900)',
     '1989 Leyland DAF 200 van: 225 GBP1900; equals 454,189 raw.'),
    ('bus/ford-transit-connect.dat', ('FordTransitConnect',), 146, 'MEASURED', 'measured', 'high', '2003',
     'Commercial Motor 24 Jul 2003 p.26 (Ford Transit Connect 1.8 TDCi basic GBP 10,250 ex-VAT / 70.30 = 145.8)',
     '2003 Transit Connect 1.8 TDCi: 10250 / 70.30 = 146 GBP1900; equals 294,718 raw.'),
    ('bus/leyland-g.dat', ('LeylandG',), 390, 'ESTIMATE', 'interpolated', 'low', '1960-1984',
     'formula: interpolation between 1960 7-ton diesel complete (269 GBP1900) and 1984 Roadrunner complete (425 GBP1900)',
     '1975 Leyland G 6-ton rigid: 390 GBP1900; equals 787,261 raw.'),
    ('bus/leyland-roadrunner.dat', ('LeylandRoadrunner',), 425, 'DERIVED', 'derived', 'high', '1984',
     'Commercial Motor 29 Sep 1984 p.16 (Leyland Roadrunner 8.10 chassis GBP 11,650 ex-VAT / 32.10 = 362.9 x 1.17 standard body factor = 425 GBP1900; corroborated by the 2026 7.5 t Isuzu curtainsider band 373-438 GBP1900)',
     '1984 Roadrunner complete: 11650 / 32.10 x 1.17 = 425 GBP1900; equals 857,912 raw.'),
    ('bus/leyland-daf-65.dat', ('LeylandDAF65',), 540, 'ESTIMATE', 'interpolated', 'medium', '1984-2000',
     'formula: interpolation on the 15-18 t GVW medium rigid class between 1984 7.5 t Roadrunner (425 GBP1900) and 2000 18 t DAF 65CF basic (703 GBP1900), inside the 2024-26 18 t band 520-666 GBP1900',
     '1986 Leyland DAF 65: 540 GBP1900; equals 1,090,053 raw.'),
    ('bus/daf-lf.dat', ('DAFLF',), 560, 'DERIVED', 'derived', 'medium', '2000-2026',
     'formula: midpoint of the measured 2024-26 18 t band (Iveco 520, Mercedes 666, DAF 65CF 703; midpoint 560 GBP1900) for a 12-18 t GVW distribution rigid, monotonic above the 1986 Leyland DAF 65',
     '2002 DAF LF: 560 GBP1900; equals 1,130,425 raw.'),
]

GENERAL_ENDINGS = ('bulk', 'long', 'piece', 'post', 'mail')

for dat_file, prefixes, gbp, grade, method, conf, ayears, basis, comment in GROUP_D:
    base_raw = raw_of_gbp(gbp)
    members = sorted((d for n, d in live.items()
                      if d['dat_file'] == dat_file and n.startswith(prefixes)),
                     key=lambda d: d['name'])
    if not members:
        raise SystemExit('no members for %s %s' % (dat_file, prefixes))
    for d in members:
        name = d['name']
        low = name.lower()
        multi = special_multiplier(name)
        is_special = multi is not None and any(t in low for t in SPECIAL_TOKENS)
        is_general = any(low.endswith(s) for s in GENERAL_ENDINGS)
        if not (is_special or is_general):
            continue
        if is_special:
            m, srow = multi
            value = raw_of_raw_times(base_raw, str(m))
            sp_basis = re.sub(
                r'old cost\s+\d+\s+x\s+([0-9.]+)\s*=\s*\d+',
                'general-freight base cost %s x %s = %s' % (base_raw, m, value),
                srow['basis'],
            )
            emit('D', name, 'cost', value, grade=srow['grade'], method='derived',
                 confidence=srow['confidence'], basis=sp_basis,
                 source=srow['source'], conversion=srow['conversion'],
                 comment='specialist body: %s x %s = %s raw on the general-freight floor %s raw' % (
                     base_raw, m, value, base_raw),
                 anchor_years=ayears, klass='specialist-bodied rigid lorry or van',
                 scope='specialist bodies on %s' % dat_file)
        else:
            emit('D', name, 'cost', base_raw, grade=grade, method=method,
                 confidence=conf, basis=basis, source=BUS_REPORT + '; individual-price-rows.csv',
                 conversion=CONV, comment=comment, anchor_years=ayears,
                 klass='general-freight rigid lorry or van',
                 scope='general-freight bodies on %s' % dat_file)

# ------------------------------------------------------------------- Group E
BARE_CONST = 1240.0 * (1.17 / 1.085)  # 1337.142857142857
EFF_SEATS_OVERRIDE = {
    'mercedes-citaro': 45,
    'MercedesCitaroK': 38,
    'dennis-enviro-200-10.2m': 35,
    'WrightElectrocity': 42,
    'OptareTempoSR': 46,
    'MercedesCitaroG(Front)': 70,
    'WrightStreetcar(Front)': 65,
}
EXCLUDED = {
    'MercedesCitaroG(Rear)', 'WrightStreetcar(Rear)', 'ford-transit-mk1-minibus',
}
PAIRS = {
    # 2-door name: (1-door sibling name,)
    'dennis-arrow-new-2-door': ('dennis-arrow-new',),
    'dennis-dart-9.8m-2-door': ('dennis-dart-9.8m-1-door',),
    'dennis-dart-slf-10.1m-2-door': ('dennis-dart-slf-10.1m-1-door',),
    'Envrio200-10.8m-2-door': ('Envrio200-10.8m-1-door',),
    'dennis-enviro200-mmc-10.4m-2-door': ('dennis-enviro200-mmc-10.4m-1-door',),
    'dennis-enviro200-mmc-11.8m-2-door': ('dennis-enviro200-mmc-11.8m-1-door',),
    'dennis-enviro350h-2-door': ('dennis-enviro350h-1-door',),
    'dennis-enviro400mmc-2-door': ('dennis-enviro400mmc-1-door',),
    'dennis-enviro400h-city-2-door': ('dennis-enviro400h-city-1-door',),
    'dennis-lance-slf-2-door': ('dennis-lance-slf-1-door',),
    # The base name is the 2-door body; the '-1-door' sibling carries the larger payload.
    'VolvoB7TL': ('VolvoB7TL-1-door',),
    'VolvoOlympian': ('VolvoOlympian-1-door',),
    'DennisEnviro400': ('DennisEnviro400-1-door',),
}
ONE_DOOR_OF = {one: pair for pair, ones in PAIRS.items() for one in ones}

LOW_FLOOR_PREFIXES = ('dennis-lance-slf-', 'dennis-dart-slf-')
LOW_FLOOR_EXACT = {'OptareExcel'}
COACH_125 = {'volvo-b10m-coach'}
COACH_140 = {'volvo-b12m-coach', 'caetano-levante-2-axle', 'caetano-levante-3-axle'}
HYBRID_PREFIXES = ('dennis-enviro350h-', 'dennis-enviro400h-city-')
HYBRID_EXACT = {'WrightElectrocity'}
DIRECT = {
    'OptareAlero': (800, 'Metro Magazine 14 Sep 2000 launch GBP 50,000-55,000 (757-833 GBP1900) and 2005 East Lothian Council GBP 61,000 (819 GBP1900), midpoint 800 GBP1900', '2000-2005'),
    'optare-solo-ev': (2133, 'Bus & Coach Buyer 3 Apr 2014: Nottingham City Council 17 Optare Solo EVs for GBP 3.6m = GBP 211,765 each / 99.28 (vehicle purchase 2014 = 9928)', '2014'),
}


def payload_of(name):
    return float(live[name].get('payload') or 0)


def family_payload_max(name):
    reg = by_name.get(name)
    if not reg:
        return payload_of(name)
    vals = [float(r['payload']) for r in registry
            if r['family'] == reg['family'] and r['base_name'] in live
            and (r.get('payload') or '')]
    return max(vals) if vals else payload_of(name)


def eff_seats_of(name):
    if name in EFF_SEATS_OVERRIDE:
        return EFF_SEATS_OVERRIDE[name]
    if name in PAIRS:
        return family_payload_max(PAIRS[name][0])
    if name in ONE_DOOR_OF:
        return family_payload_max(name)
    return family_payload_max(name)


def modern_mult(year):
    return 1.0 + 0.01 * max(0, min(year, 2026) - 1990)


E_SEEN = set()
for name, d in sorted(live.items()):
    if name in EXCLUDED:
        continue
    try:
        year = int(float(d.get('intro_year') or 0))
    except ValueError:
        continue
    if year < 1986:
        continue
    if (d.get('freight') or '').lower() != 'passagiere':
        continue
    if int(float(d.get('cost') or 0)) <= 0:
        continue
    value = None
    if name in DIRECT:
        gbp, basis, ayears = DIRECT[name]
        value = raw_of_gbp(gbp)
        emit('E', name, 'cost', value, grade='MEASURED', method='measured',
             confidence='high', basis=basis,
             source=BUS_REPORT + '; individual-price-rows.csv',
             conversion=CONV,
             comment='direct measured override %s GBP1900; equals %s raw' % (gbp, value),
             anchor_years=ayears, klass='modern bus direct price',
             scope='directly measured modern passenger vehicle')
    else:
        eff = eff_seats_of(name)
        bare = BARE_CONST * (eff / 50.0) ** 0.67
        mm = modern_mult(year)
        mults = [('bare ladder', 1.0)]
        mults.append(('marque', float(marque['dennis']))
                     if name.lower().startswith('dennis') or 'dennis' in d['dat_file'].lower()
                     else ('marque', 1.0))
        lf = 1.03 if (any(name.startswith(p) for p in LOW_FLOOR_PREFIXES)
                      or name in LOW_FLOOR_EXACT) else 1.0
        coach = 1.25 if name in COACH_125 else (1.40 if name in COACH_140 else 1.0)
        hybrid = 1.25 if (any(name.startswith(p) for p in HYBRID_PREFIXES)
                          or name in HYBRID_EXACT) else 1.0
        gbp = bare * mm * mults[1][1] * lf * coach * hybrid
        value = raw_of_gbp(gbp)
        parts = ['bare=%.4f x (%.1f/50)^0.67 = %.3f' % (BARE_CONST, eff, bare),
                 'modern=%.3f' % mm]
        if mults[1][1] != 1.0:
            parts.append('marque dennis=0.98')
        if lf != 1.0:
            parts.append('low-floor transition=1.03')
        if coach != 1.0:
            parts.append('coach=%.2f' % coach)
        if hybrid != 1.0:
            parts.append('hybrid=1.25')
        basis = ('formula: unified bus ladder ' + '; '.join(parts) +
                 '; one cliff-free factor set replaces the stacked road_premiums')
        emit('E', name, 'cost', value, grade='ESTIMATE', method='derived',
             confidence='medium', basis=basis, source=BUS_REPORT,
             conversion=CONV,
             comment='eff_seats=%g, intro=%d, cost=%.3f GBP1900, %s raw' % (
                 eff, year, gbp, value),
             klass='modern powered passenger vehicle',
             scope='powered passenger vehicles introduced 1986 or later in New/bus/')
    E_SEEN.add(name)

# ------------------------------------------------------------------- write
# Keep every prose "equals N raw" token consistent with the emitted value.
RAW_TOKEN_RE = re.compile(r'equals [\d,]+ raw')
for row in rows:
    row['comment'] = RAW_TOKEN_RE.sub('equals %s raw' % row['value'], row['comment'])

with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    for row in rows:
        w.writerow(row)

by_group = Counter(r['group'] for r in rows)
by_field = Counter((r['group'], r['field']) for r in rows)
print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
for g in 'ABCDE':
    print('  group %s: %d rows (cost=%d, initial_overhaul_cost=%d, max_overhaul_cost=%d)' % (
        g, by_group[g], by_field[(g, 'cost')],
        by_field[(g, 'initial_overhaul_cost')], by_field[(g, 'max_overhaul_cost')]))
print('  group E objects=%d' % len(E_SEEN))
