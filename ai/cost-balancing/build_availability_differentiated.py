# -*- coding: utf-8 -*-
"""Build the per-object differentiated availability targets.

Output: New/ai/cost-balancing/availability-differentiated-targets.csv (full evidence schema,
one row per in-scope object and field). Method and class table:
availability-differentiation-research.md.

Per-object formula (stated in every row):
    budget classes:  value = 100 x A x r / (A x r + S x r + F - W)
    interp classes:  value = 100 x r / (r x (1 + s) + f),  s = phi x d, f = (1-phi) x d,
                     d = (100 - Vc) / Vc
where r = K_own / K_ref is the ratio of the object's own annual distance to the class
reference duty, S (or share phi) the distance-scaled downtime components, F the
calendar-fixed components, W the works overhaul netted out, and Vc the class value at
r = 1. The result is bounded by the class band.
"""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, r'New/ai/cost-balancing')
sys.path.insert(0, r'New/ai')

from build_availability_targets import (COLUMNS, INTERP_VALUES, as_float, as_int,
                                        classify, file_kinds, group_of, stem)
from build_wear_targets import first, sections
from availability_classes import BUDGETS, INTERP

OUT = Path(r'New/ai/cost-balancing/availability-differentiated-targets.csv')
MI = 1.609344

APPROVED = ('user, 2026-11-30: the interpolation/inheritance hierarchy was directed for the '
            'availability research (evidence-standards.md, Interpolation, extrapolation and '
            'inheritance) and the per-object estimate rule (Estimates are per object); the class '
            'values are those the user approved on 2026-11-30 and the new class values are '
            'proposed for parent review')
APPROVED_DATE = '2026-11-30'

# ---------------------------------------------------------------------------
# 1. Steam duty rows (wear-steam-availability-research.md section 3.6):
#    (days a year, hours in traffic a day, miles a year)
# ---------------------------------------------------------------------------
STEAM_DUTY = {
    ('express', 'pre1923'): (300, 9, 36000), ('express', '1923-48'): (300, 9, 55500),
    ('express', '1948-68'): (300, 9, 67500),
    ('mixed', 'pre1923'): (300, 8, 25500), ('mixed', '1923-48'): (300, 8, 31500),
    ('mixed', '1948-68'): (300, 8, 28500),
    ('freight', 'pre1923'): (300, 10, 19500), ('freight', '1923-48'): (300, 10, 22500),
    ('freight', '1948-68'): (300, 10, 25200),
    ('shunt', 'pre1923'): (300, 10, 9750), ('shunt', '1923-48'): (300, 10, 9750),
    ('shunt', '1948-68'): (300, 10, 9750),
    ('ng', 'pre1923'): (250, 8, 13125), ('ng', '1923-48'): (250, 8, 13125),
    ('ng', '1948-68'): (250, 8, 13125),
}
FAMILY_NAME = {'express': 'Express', 'mixed': 'Mixed-traffic', 'freight': 'Heavy freight',
               'shunt': 'Shunting and tank', 'ng': 'Industrial and narrow gauge'}

STEAM_NAMED = {
    'steam.A4': ('express', '1948-68', 67500), 'steam.castle': ('express', '1923-48', 55500),
    'steam.princess': ('express', '1923-48', 55500), 'steam.saint': ('express', 'pre1923', 36000),
    'steam.mn': ('express', '1948-68', 58500), 'steam.8p': ('express', '1948-68', 67500),
    'steam.hall': ('mixed', '1923-48', 31500), 'steam.black5': ('mixed', '1923-48', 31500),
    'steam.4300': ('mixed', 'pre1923', 25500), 'steam.5mt': ('mixed', '1948-68', 28500),
    'steam.28xx': ('freight', 'pre1923', 19500), 'steam.8f': ('freight', '1923-48', 22500),
    'steam.wd': ('freight', '1948-68', 25200), 'steam.9f': ('freight', '1948-68', 25200),
    'steam.850': ('shunt', 'pre1923', 9750), 'steam.jinty': ('shunt', '1923-48', 9750),
    'steam.pannier': ('shunt', '1923-48', 9750),
    'steam.hunslet': ('ng', 'pre1923', 13125), 'steam.fairlie': ('ng', 'pre1923', 13125),
    'steam.manning': ('ng', '1923-48', 13125), 'steam.garrett': ('ng', '1948-68', 13125),
}

# Component rules for the new steam classes (wear-steam-availability-research.md 3.1-3.5).
# Keyed by (regime group, era); 'shunt' and 'ng' take the tank/industrial washout regime.
WASHOUT = {
    ('main', 'pre1923'): (8, 14), ('main', '1923-48'): (10, 8), ('main', '1948-68'): (14, 6),
    ('shunt', 'pre1923'): (14, 10), ('shunt', '1923-48'): (14, 8), ('shunt', '1948-68'): (14, 6),
    ('ng', 'pre1923'): (14, 10), ('ng', '1923-48'): (14, 8), ('ng', '1948-68'): (14, 6),
}
PREP_H = {'pre1923': 3.5, '1923-48': 3.0, '1948-68': 2.5}
EXAM_H = {('main', 'pre1923'): 60, ('main', '1923-48'): 50, ('main', '1948-68'): 40,
          ('shunt', 'pre1923'): 40, ('shunt', '1923-48'): 35, ('shunt', '1948-68'): 35,
          ('ng', 'pre1923'): 40, ('ng', '1923-48'): 35, ('ng', '1948-68'): 35}
UNSCHED_PCT = {('main', 'pre1923'): 6.0, ('main', '1923-48'): 4.0, ('main', '1948-68'): 3.0,
               ('shunt', 'pre1923'): 5.0, ('shunt', '1923-48'): 3.5, ('shunt', '1948-68'): 3.0,
               ('ng', 'pre1923'): 5.0, ('ng', '1923-48'): 4.0, ('ng', '1948-68'): 3.0}
WAIT_K = {('express', 'pre1923'): 2.5, ('express', '1923-48'): 0.5, ('express', '1948-68'): 0.5,
          ('mixed', 'pre1923'): 2.5, ('mixed', '1923-48'): 1.2, ('mixed', '1948-68'): 0.5,
          ('freight', 'pre1923'): 2.5, ('freight', '1923-48'): 1.2, ('freight', '1948-68'): 0.5,
          ('shunt', 'pre1923'): 2.0, ('shunt', '1923-48'): 1.2, ('shunt', '1948-68'): 0.5,
          ('ng', 'pre1923'): 1.0, ('ng', '1923-48'): 0.8, ('ng', '1948-68'): 0.6}
BOILER_DAYS = 35.0
BOND_MEDIAN_MI = 78000


def steam_family(v) -> str:
    """Duty family from the object's own name, waytype, speed and weight (stated conversion).

    Before 1870 the named-class speed anchors do not separate duty (every named anchor is
    1870 or later), so the name alone sets the family and the mid family is the fallback.
    """
    low = (v.name + ' ' + v.dat_file).lower()
    if first(v, 'waytype').lower() == 'narrowgauge_track':
        return 'ng'
    if re.search(r'goods|freight|mineral|coal|cauliflower|dxgoods|ballast|express-goods', low):
        return 'freight'
    if re.search(r'tank|shunt|dock|pilot|pannier|saddle', low):
        return 'shunt'
    if as_int(first(v, 'intro_year')) < 1870:
        if re.search(r'single|passenger|express|mail', low):
            return 'express'
        return 'mixed'
    if first(v, 'freight') == 'Passagiere':
        return 'mixed'
    if re.search(r'metropolitan|^met-|metro', low):
        return 'mixed'
    sp = as_int(first(v, 'speed'))
    if sp >= 145:
        return 'express'
    if sp >= 112:
        return 'mixed'
    if sp >= 88:
        return 'freight' if (as_float(first(v, 'weight')) >= 55 or
                             as_float(first(v, 'power')) >= 300) else 'mixed'
    return 'shunt'


def steam_era(intro: int) -> str:
    if intro < 1870:
        return 'pre1870'
    if intro < 1923:
        return 'pre1923'
    if intro < 1948:
        return '1923-48'
    return '1948-68'


def steam_budget(family: str, era: str) -> dict:
    comp_era = 'pre1923' if era == 'pre1870' else era
    regime = 'ng' if family == 'ng' else ('shunt' if family == 'shunt' else 'main')
    days, hours_day, miles = STEAM_DUTY[(family, comp_era)]
    A = days * hours_day
    wi, wdur = WASHOUT[(regime, comp_era)]
    wash = 365.0 / wi * wdur
    prep = days * PREP_H[comp_era]
    exam = EXAM_H[(regime, comp_era)]
    unsched = UNSCHED_PCT[(regime, comp_era)] / 100.0 * 8760
    interval = BOND_MEDIAN_MI / miles
    overhaul = BOILER_DAYS * 0.6 * 24 / interval
    wait = WAIT_K[(family, comp_era)] * overhaul
    d_net = wash + prep + exam + unsched + wait
    return dict(A=A, wash=wash, prep=prep, exam=exam, unsched=unsched, overhaul=overhaul,
                wait=wait, d_net=d_net, value=100.0 * A / (A + d_net), days=days,
                hours_day=hours_day, miles=miles, interval=interval)


# ---------------------------------------------------------------------------
# 2. Distance tables
# ---------------------------------------------------------------------------
def carriage_km(intro: int):
    if intro < 1890:
        return 35000, 'rail carriages 1830-1889'
    if intro < 1923:
        return 36000, 'rail carriages 1890-1922'
    if intro < 1948:
        return 55000, 'rail carriages 1923-1947'
    if intro < 1975:
        return 88000, 'rail carriages 1948-1974'
    if intro < 2000:
        return 120000, 'rail carriages 1975-1999'
    return 113000, 'rail carriages 2000-2026'


WAGON_KM = 40000
VAN_SHORT = re.compile(r'minor|marina|maestro|escort|sherpa|15-?cwt|j4|\bld\b', re.I)
D1_SHUNT = re.compile(r'cl09|10800|baguely|drewery|funkey|hibberd|planet|shunt', re.I)

# ---------------------------------------------------------------------------
# 3. Numeric splits where the report states components and r can differ from 1.
#    A active, S distance-scaled downtime, F calendar-fixed downtime, W works (netted).
# ---------------------------------------------------------------------------
NUM_SPLIT = {
    'unpowered.mk12-main': dict(A=305.6, S=4.0, F=6.0, W=14.4, unit='d',
                                scaled='unscheduled repairs 4.0 d',
                                fixed='examinations 4.0 d and waiting 2.0 d'),
    'unpowered.mk12-sub': dict(A=295.6, S=4.0, F=6.0, W=14.4, unit='d',
                               scaled='unscheduled repairs 4.0 d',
                               fixed='examinations 4.0 d and waiting 2.0 d'),
    'unpowered.mk12-cat': dict(A=255.6, S=4.0, F=6.0, W=14.4, unit='d',
                               scaled='unscheduled repairs 4.0 d',
                               fixed='examinations 4.0 d and waiting 2.0 d'),
    'unpowered.gwr-main': dict(A=311.8, S=3.0, F=5.0, W=10.2, unit='d',
                               scaled='unscheduled repairs 3.0 d',
                               fixed='examinations 4.0 d and waiting 1.0 d'),
    'unpowered.mk34-main': dict(A=305.0, S=3.0, F=4.0, W=18.0, unit='d',
                                scaled='unscheduled repairs 3.0 d',
                                fixed='examinations 3.0 d and waiting 1.0 d'),
    'unpowered.wagon-steel': dict(A=340.5, S=0.0, F=24.5, W=0.0, unit='d',
                                  scaled='',
                                  fixed='the measured under-or-awaiting-repair share 24.5 d'),
    'traction.D1': dict(A=1250.0, S=0.0, F=249.4, W=20.8, unit='h', scaled='',
                        fixed='examinations 115.7 h on the Class 08/09 day ladder, repairs '
                              '120.0 h, waiting 13.7 h'),
    'road.london-bus': dict(A=320.0, S=35.7, F=2.5, W=0.0, unit='d',
                            scaled='unscheduled repair 16.9 d and preparation 18.8 d',
                            fixed='the overhaul allowance 2.5 d'),
    'road.brs-lorry': dict(A=300.0, S=46.2, F=0.0, W=0.0, unit='d',
                           scaled='off-the-road allowance 27.4 d and preparation 18.8 d',
                           fixed='none'),
    'road.rigid-pre45': dict(A=300.0, S=18.25, F=0.0, W=0.0, unit='d',
                             scaled='pre-1939 repair allowance 18.25 d', fixed='none'),
}

# Class reference annual distance: key -> (km, source note). 0 = no annual distance in the sources.
K_REF = {
    'traction.D1': (10000, 'wear-rail-traction-availability-research.md section 4.1 duty: 10,000 km '
                           'at 8 km/h, the Class 08/09 shunting duty'),
    'traction.D3': (81000, 'wear-rail-traction-availability-research.md section 4.1 duty: 81,000 km '
                           'at 70 km/h (TRB SR180)'),
    'traction.D4b': (113000, 'wear-rail-traction-availability-research.md section 4.1 duty: 113,000 '
                             'km at 80 km/h (TRB SR180), the measured Class 47 duty'),
    'traction.D5': (150000, 'wear-rail-traction-availability-research.md section 4.1 duty: 150,000 '
                            'km at 70 km/h'),
    'traction.EL3': (176000, 'wear-rail-traction-availability-research.md section 4.2 duty: 176,000 '
                             'km at 90 km/h (Class 86, SR180)'),
    'traction.EL4': (274000, 'wear-rail-traction-availability-research.md section 4.2 duty: 274,000 '
                             'km at 100 km/h (Class 87, SR180)'),
    'traction.MU1': (100000, 'wear-rail-traction-availability-research.md section 4.3 duty: 100,000 '
                             'km at 45 km/h; mean-annual-distance.md multiple units before 1960'),
    'traction.MU2': (131000, 'wear-rail-traction-availability-research.md section 4.3 duty: 131,000 '
                             'km, the measured revision in mean-annual-distance.md'),
    'traction.MU3': (161000, 'wear-rail-traction-availability-research.md section 4.3 duty: 161,000 '
                             'km (mean-annual-distance.md multiple units 2000-2026)'),
    'traction.MU4': (100000, 'as MU1'), 'traction.MU5': (131000, 'as MU2'),
    'traction.MU6': (161000, 'as MU3'),
    'traction.TR1': (30000, 'wear-rail-traction-availability-research.md section 4.4 duty: 30,000 '
                            'km at 12 km/h'),
    'traction.TR2': (48000, 'wear-rail-traction-availability-research.md section 4.4 duty: 48,000 '
                            'km; mean-annual-distance.md trams 1900-1989'),
    'traction.TR4': (90000, 'wear-rail-traction-availability-research.md section 4.4 duty: 90,000 '
                            'km; mean-annual-distance.md trams 1990-2026'),
    'tram.blackpool': (40900, 'wear-tram-1950-1989-availability-research.md duty: 40,900 km a '
                              'car-year at the 1959 Blackpool duty'),
    'unpowered.gwr-main': (55000, 'wear-rail-unpowered-availability-research.md section 5 duty: '
                                  '330 d x 12 h, 55,000 km; mean-annual-distance.md rail carriages '
                                  '1923-1947'),
    'unpowered.mk12-main': (88000, 'wear-rail-unpowered-availability-research.md section 5 duty: '
                                   '88,000 km; mean-annual-distance.md rail carriages 1948-1974'),
    'unpowered.mk12-sub': (88000, 'as Mk 1/2 main-line'), 'unpowered.mk12-cat': (88000, 'as Mk 1/2 main-line'),
    'unpowered.mk34-main': (120000, 'wear-rail-unpowered-availability-research.md section 5 duty: '
                                    '120,000 km; mean-annual-distance.md rail carriages 1975-1999'),
    'unpowered.wagon-steel': (40000, 'wear-rail-unpowered-availability-research.md section 5 duty: '
                                     '365 d x 10 h, 40,000 km; mean-annual-distance.md rail wagons'),
    'modern.class47': (113000, 'wear-diesel-availability-curves.md: the Class 47 duty; '
                               'mean-annual-distance.md rail locomotives 1961-1989'),
    'modern.class66': (88900, 'wear-diesel-availability-curves.md: the Class 66 freight duty, the '
                              'measured revision in mean-annual-distance.md'),
    'traction.EL1': (176000, 'the SR180 electric locomotive duty; the BR returns behind EL1 carry '
                             'no duty split'),
    'road.london-bus': (55000, 'wear-road-availability-research.md duty table: bus 320 d x 8.5 h, '
                               '55,000 km at 20.2 km/h'),
    'road.brs-lorry': (120000, 'wear-road-availability-research.md duty table: lorry 300 d x 8 h, '
                               '120,000 km at 50 km/h'),
    'road.rigid-pre45': (120000, 'as the BRS-type rigid lorry duty'),
    'bio.heavy': (0, 'none: an animal has no annual distance'),
    'bio.stage-coach': (0, 'none: an animal has no annual distance'),
    'bio.tram': (0, 'none: an animal has no annual distance'),
    'bio.canal': (0, 'none: an animal has no annual distance'),
    'bio.omnibus': (0, 'none: an animal has no annual distance'),
}
for _k, (_fam, _era, _mi) in STEAM_NAMED.items():
    K_REF[_k] = (int(_mi * MI), f'wear-steam-availability-research.md section 3.6 duty row '
                                f'{FAMILY_NAME[_fam].lower()} {_era}: {_mi:,} miles a year')
UG_REF = (120000, 'mean-annual-distance.md multiple units, tube and metro: 120,000 km a car-year '
                  '(London Underground measured)')
for _k in ('ug.U6', 'ug.U7', 'ug.U8', 'ug.U10', 'ug.U11', 'ug.U12', 'ug.S4', 'ug.S5'):
    K_REF[_k] = UG_REF
SHIP_REF = (115000, 'mean-annual-distance.md ships: 115,000 km, the five-year special-survey '
                    'assumption; one row for all eras')
for _k in BUDGETS:
    if _k.startswith('ship.'):
        K_REF[_k] = SHIP_REF
AIR_REF = (0, 'none: mean-annual-distance.md gives the C-check distance, not a vehicle-year; '
              'annual utilisation varies by route and is not stated')
for _k in ('air.piston', 'air.large-piston', 'air.turboprop', 'air.narrowbody-1',
           'air.narrowbody-modern', 'air.widebody'):
    K_REF[_k] = AIR_REF

# Interp class K_ref and per-object distance rule: name -> (km, source, rule)
INTERP_KREF = {
    'Victorian main-line carriage': (35000, 'mean-annual-distance.md rail carriages 1830-1889', 'carriage'),
    'Victorian suburban carriage': (35000, 'mean-annual-distance.md rail carriages 1830-1889', 'carriage'),
    'Victorian catering and sleeping carriage': (35000, 'mean-annual-distance.md rail carriages 1830-1889', 'carriage'),
    'Edwardian main-line carriage': (36000, 'mean-annual-distance.md rail carriages 1890-1922', 'carriage'),
    'Edwardian suburban carriage': (36000, 'mean-annual-distance.md rail carriages 1890-1922', 'carriage'),
    'Edwardian catering and sleeping carriage': (36000, 'mean-annual-distance.md rail carriages 1890-1922', 'carriage'),
    'Grouping suburban carriage': (55000, 'mean-annual-distance.md rail carriages 1923-1947', 'carriage'),
    'Grouping catering and sleeping carriage': (55000, 'mean-annual-distance.md rail carriages 1923-1947', 'carriage'),
    'Grouping main-line carriage': (55000, 'mean-annual-distance.md rail carriages 1923-1947', 'carriage'),
    'Mk 1/2 parcels carriage': (88000, 'mean-annual-distance.md rail carriages 1948-1974', 'carriage'),
    'Mk 3/4 suburban carriage': (120000, 'mean-annual-distance.md rail carriages 1975-1999', 'carriage'),
    'Mk 3/4 catering and sleeping carriage': (120000, 'mean-annual-distance.md rail carriages 1975-1999', 'carriage'),
    'Modern main-line carriage': (113000, 'mean-annual-distance.md rail carriages 2000-2026', 'carriage'),
    'Modern suburban carriage': (113000, 'mean-annual-distance.md rail carriages 2000-2026', 'carriage'),
    'Parcel and milk wagon': (35000, 'mean-annual-distance.md rail carriages 1830-1889', 'carriage'),
    'Wooden wagon': (40000, 'mean-annual-distance.md rail wagons 1900-2026', 'wagon'),
    'Container and flat wagon': (40000, 'mean-annual-distance.md rail wagons 1900-2026', 'wagon'),
    'Hopper wagon': (40000, 'mean-annual-distance.md rail wagons 1900-2026', 'wagon'),
    'Tank wagon': (40000, 'mean-annual-distance.md rail wagons 1900-2026', 'wagon'),
    'Livestock wagon': (40000, 'mean-annual-distance.md rail wagons 1900-2026', 'wagon'),
    'Brake van': (40000, 'mean-annual-distance.md rail wagons 1900-2026', 'wagon'),
    'D2 Type 2 diesel': (65000, 'mean-annual-distance.md rail locomotives 1948-1960', 'fixed'),
    'D4a pilot-scheme Type 4 diesel': (65000, 'mean-annual-distance.md rail locomotives 1948-1960', 'fixed'),
    'D6 Class 57': (150000, 'mean-annual-distance.md rail locomotives 1990-2026', 'fixed'),
    'D6 Class 67': (150000, 'mean-annual-distance.md rail locomotives 1990-2026', 'fixed'),
    'D7 Class 68': (150000, 'mean-annual-distance.md rail locomotives 1990-2026', 'fixed'),
    'D7 Class 70': (150000, 'mean-annual-distance.md rail locomotives 1990-2026', 'fixed'),
    'EL2 Underground electric locomotive': (120000, 'mean-annual-distance.md multiple units, tube and metro', 'fixed'),
    'MU7 tube and metro stock': (120000, 'mean-annual-distance.md multiple units, tube and metro', 'fixed'),
    'TR3 1950-1989 electric tram': (48000, 'mean-annual-distance.md trams 1900-1989', 'fixed'),
    'U1-U5 pre-1959 tube stock': (120000, 'mean-annual-distance.md multiple units, tube and metro', 'fixed'),
    'U9 1983 stock': (120000, 'mean-annual-distance.md multiple units, tube and metro', 'fixed'),
    'S1-S3 pre-1960 sub-surface stock': (120000, 'mean-annual-distance.md multiple units, tube and metro', 'fixed'),
    'M1 and M2 Metropolitan and District stock': (120000, 'mean-annual-distance.md multiple units, tube and metro', 'fixed'),
    'Fast craft': (115000, 'mean-annual-distance.md ships', 'fixed'),
    'Hovercraft': (115000, 'mean-annual-distance.md ships', 'fixed'),
    'Pre-1945 aircraft': (0, 'none: mean-annual-distance.md gives the C-check distance, not a vehicle-year', 'fixed'),
    'Light aircraft': (0, 'none: mean-annual-distance.md gives the C-check distance, not a vehicle-year', 'fixed'),
    'Airship': (0, 'none: mean-annual-distance.md gives the C-check distance, not a vehicle-year', 'fixed'),
    'Rail shunting horse': (0, 'none: an animal has no annual distance', 'fixed'),
    'Narrow-gauge line horse': (0, 'none: an animal has no annual distance', 'fixed'),
    'Pack horse': (0, 'none: an animal has no annual distance', 'fixed'),
    'Pony': (0, 'none: an animal has no annual distance', 'fixed'),
    'Post boy': (0, 'none: a person has no annual distance in the sources', 'fixed'),
    'Livestock drover': (0, 'none: a person has no annual distance in the sources', 'fixed'),
    'Skiff wherry': (0, 'none: a person has no annual distance in the sources', 'fixed'),
    'Bicycle': (0, 'none: a person has no annual distance in the sources', 'fixed'),
    'Provincial diesel double-deck bus': (55000, 'wear-road-availability-research.md duty table: bus 55,000 km', 'fixed'),
    'Provincial diesel single-deck bus': (55000, 'wear-road-availability-research.md duty table: bus 55,000 km', 'fixed'),
    'Early petrol double-deck bus': (55000, 'wear-road-availability-research.md duty table: bus 55,000 km', 'fixed'),
    'Early petrol single-deck bus': (55000, 'wear-road-availability-research.md duty table: bus 55,000 km', 'fixed'),
    'Modern double-deck bus': (55000, 'wear-road-availability-research.md duty table: bus 55,000 km', 'fixed'),
    'Modern single-deck bus': (55000, 'wear-road-availability-research.md duty table: bus 55,000 km', 'fixed'),
    'Coach': (55000, 'mean-annual-distance.md buses and coaches: 55,000 km', 'fixed'),
    'Trolleybus': (55000, 'wear-road-availability-research.md duty table: bus 55,000 km', 'fixed'),
    'Rigid lorry, 1961-2026': (120000, 'wear-road-availability-research.md duty table: lorry 120,000 km', 'fixed'),
    'Articulated lorry': (120000, 'wear-road-availability-research.md duty table: lorry 120,000 km', 'fixed'),
    'Steam road wagon': (120000, 'wear-road-availability-research.md duty table: lorry 120,000 km', 'fixed'),
    'Van': (40000, 'mean-annual-distance.md vans: 40,000 km (25,000 for short-duty vans)', 'van'),
    'Motor trailer': (0, 'none: wear-road-availability-research.md gives no duty figure for trailers', 'fixed'),
    'Horse-drawn cart': (0, 'none: wear-road-availability-research.md gives no duty figure for horse-drawn carts', 'fixed'),
    'Horse-drawn passenger vehicle': (0, 'none: wear-road-availability-research.md gives no duty figure', 'fixed'),
    'Horse-drawn vehicle (stage coach, hackney cab, wagon, narrowboat)': (0, 'none: wear-road-availability-research.md gives no duty figure', 'fixed'),
}

# Scaled-share (phi) of netted downtime, from the anchor budgets of each interp class.
INTERP_ANCHOR_PHI = {
    'unpowered.mk12-main': 0.4, 'unpowered.mk12-sub': 0.4, 'unpowered.mk12-cat': 0.4,
    'unpowered.gwr-main': 0.375, 'unpowered.mk34-main': 3.0 / 7.0, 'unpowered.wagon-steel': 0.0,
    'ug.U6': 235.0 / 482.3, 'ug.U12': 157.7 / 348.8,
    'road.london-bus': 35.7 / 38.2, 'road.brs-lorry': 35.7 / 38.2, 'road.rigid-pre45': 35.7 / 38.2,
}
AREA_DEFAULT = {
    'road': (35.7 / 38.2, 'the road reference budget (London diesel bus): scaled unscheduled '
                          'repair 16.9 d and preparation 18.8 d, calendar-fixed overhaul '
                          'allowance 2.5 d'),
    'traction': (116.2 / 236.2, 'the D3 ladder budget: scaled examinations 103.1 h and waiting '
                                '13.1 h, calendar-fixed repairs 120.0 h'),
    'unpowered': (0.4, 'the Mk 1/2 main-line components: scaled unscheduled repairs 4.0 d, '
                       'calendar-fixed examinations 4.0 d and waiting 2.0 d'),
    'ship': (0.0, 'the survey ladder: scaled unscheduled repairs, calendar-fixed refits, surveys, '
                  'docking and yard waiting'),
    'air': (1.0, 'the routine check budget: every component is flight-hour triggered'),
    'ug': (235.0 / 482.3, 'the U6 budget: scaled preparation 219.0 h and unscheduled repair 16.0 h, '
                          'calendar-fixed examinations 182.5 h, lift 39.9 h, waiting 24.9 h'),
    'bio': (0.0, 'the stud budget: farriery, illness and rest days, all calendar'),
}

NEW_GROUPING = dict(name='Grouping main-line carriage', area='unpowered', point=94.0,
                    low=91.3, high=94.5, anchors=('unpowered.gwr-main',), conf='low')

NEW_STEAM_PREFIX = 'steam.new.'


# ---------------------------------------------------------------------------
# 4. Extended classification
# ---------------------------------------------------------------------------
def classify2(v, kinds):
    """(class key, class scope, share group) | ('UNAVAILABLE', route, '') | ('', '', '') excluded."""
    got = classify(v, kinds)
    if got is not None:
        return got
    kind = kinds.get(v.dat_file, '')
    if v.dat_file.startswith('boats/holds/'):
        return ('', '', '')
    if kind == 'steam' and as_int(first(v, 'power')) > 0 and 'tender' not in v.name.lower():
        fam = steam_family(v)
        era = steam_era(as_int(first(v, 'intro_year')))
        return (NEW_STEAM_PREFIX + fam + '.' + era,
                f'engine_type=steam, no named class; duty family {FAMILY_NAME[fam]} from name, '
                f'waytype, speed {first(v, "speed")} km/h and weight {first(v, "weight")} t; era '
                f'{era} from intro_year', 'steam')
    if kind == 'carriage':
        return ('interp:Grouping main-line carriage',
                'main-line carriage blocks introduced 1923-1947, not in gwr-* files, not suburban '
                'or catering', 'carriage')
    if v.dat_file.startswith('london-underground/') and kind == 'electric-loco':
        if v.name.lower().endswith('trailer'):
            return ('interp:U1-U5 pre-1959 tube stock',
                    'the pre-1959 tube stock (the 1890 stock trailer car)', 'ug')
        return ('interp:EL2 Underground electric locomotive',
                'the London Underground electric locomotives: the 1890 and 1900 tube locos and '
                'the District and Metropolitan electric locos', 'traction-electric')
    if v.dat_file.startswith('maglev/'):
        return ('UNAVAILABLE', 'maglev waytype: no area report covers it and no maglev '
                'availability record was found; route: a maglev operator availability contract or '
                'a TRANSRAPID test record', '')
    if v.name == 'ner-tyne-petrol-electric-railcar':
        return ('UNAVAILABLE', 'petrol rail traction: no area report class covers it; route: the '
                'NER works history or maintenance record of the 1903 Tyne railcar', '')
    if v.name == 'Sheffield-Roberts':
        return ('UNAVAILABLE', 'wear-tram-1950-1989-availability-research.md records no time '
                'budget or fleet count; route: a Sheffield tramways fleet return or works record', '')
    if stem(v) in ('br-cl73', 'br-cl74'):
        return ('traction.EL1', 'ES1, EF1, EE1, EM1, EM2, SR CC, 71, 73 and the dual-powered '
                'BR-Class73 and BR-Class74 (the EL1 scope names 73; 74 is its pooled '
                'electro-diesel sister)', 'traction-electric')
    return ('', '', '')


# ---------------------------------------------------------------------------
# 5. Build
# ---------------------------------------------------------------------------
def clamp(x, lo, hi):
    if lo is not None and x < lo:
        return lo
    if hi is not None and x > hi:
        return hi
    return x


def build():
    vehs = [v for v in sections() if v.dat_file.split('/')[0] in
            {'air', 'boats', 'bus', 'london-underground', 'maglev', 'narrowgauge', 'trains', 'trams'}]
    kinds = file_kinds(vehs)

    assigned, unavailable, excluded = [], [], []
    for v in vehs:
        key, scope, grp = classify2(v, kinds)
        if key == 'UNAVAILABLE':
            unavailable.append((v, scope))
        elif not key:
            excluded.append(v)
        else:
            assigned.append((v, key, scope, grp))

    groups = Counter(group_of(v, kinds) for v in vehs)
    per_class = Counter(g[1] for g in assigned)
    member_groups: dict[str, Counter] = {}
    for v, key, scope, grp in assigned:
        member_groups.setdefault(key, Counter())[group_of(v, kinds)] += 1
    class_group = {k: c.most_common(1)[0][0] for k, c in member_groups.items()}

    # ---- class metadata ----
    meta: dict[str, dict] = {}

    def budget_meta(key, name, scope, value, lo, hi, grade, method, conf, anchor, anchor_years,
                    source, num=None, A=None, D=None, W=None, unit='h', split_s='', split_f='',
                    pair=None, note=''):
        k_ref, k_src = K_REF.get(key, (0, 'no duty reference recorded'))
        meta[key] = dict(kind='budget', key=key, name=name, scope=scope, value=value, lo=lo,
                         hi=hi, grade=grade, method=method, conf=conf, anchor=anchor,
                         anchor_years=anchor_years, source=source, num=num, A=A, D=D, W=W,
                         unit=unit, split_s=split_s, split_f=split_f, pair=pair, note=note,
                         k_ref=k_ref, k_src=k_src)

    AREA_SPLIT = {
        'steam': ('preparation and disposal per rostered day, and the retained waiting on the '
                  'distance-triggered works cycle',
                  'washouts, shed examinations and unscheduled repairs'),
        'traction': ('the running-hour examination ladder and the retained waiting',
                     'the annual repair count'),
        'unpowered': ('unscheduled repairs', 'examinations and waiting'),
        'ship': ('unscheduled repairs', 'refits, the annual survey, docking and yard waiting'),
        'air': ('the routine base checks, engine removals, unscheduled and AOG time',
                'none: every routine component is flight-hour triggered'),
        'ug': ('preparation per service day and unscheduled repairs',
               'the 14/28-day examinations and the annual programme lift'),
        'tram': ('unscheduled repairs', 'the annual examination and the bogie overhaul'),
        'road': ('unscheduled repair and preparation', 'the overhaul allowance'),
        'modern': ('', ''),
        'bio': ('', ''),
    }
    for key, b in BUDGETS.items():
        if key.startswith('interp:'):
            continue
        area = key.split('.')[0]
        num = NUM_SPLIT.get(key)
        if num:
            split_s = f'scaled with r: {num["scaled"]}' if num['scaled'] else \
                'no distance-scaled downtime component'
            split_f = f'calendar-fixed: {num["fixed"]}'
            unit = num['unit']
        else:
            split_s, split_f = AREA_SPLIT.get(area, ('the use-triggered maintenance',
                                                     'the calendar-triggered events'))
            split_s = f'scaled with r: {split_s}' if split_s else ''
            split_f = f'calendar-fixed: {split_f}' if split_f else ''
            unit = ('d' if area in ('ship', 'road') else ('working days' if area == 'bio' else 'h'))
        budget_meta(key, b.name, b.scope, b.value(), *b.band(), b.grade, b.method, b.confidence,
                    b.anchor, b.anchor_years, b.source, num=num,
                    A=b.active, D=b.downtime, W=b.works, unit=unit, split_s=split_s,
                    split_f=split_f, pair=b.pair, note=b.note)

    # new steam classes, composed from the report's component rules
    new_keys = sorted({key for _, key, _, _ in assigned if key.startswith(NEW_STEAM_PREFIX)})
    named_band = {}
    for nk, (fam, era, _mi) in STEAM_NAMED.items():
        b = BUDGETS[nk]
        lo, hi = b.band()
        named_band.setdefault((fam, 'pre1923' if era == 'pre1870' else era), []).append((lo, hi))
    for key in new_keys:
        fam, era = key.split('.')[2], key.split('.')[3]
        comp_era = 'pre1923' if era == 'pre1870' else era
        bud = steam_budget(fam, era)
        bands = named_band.get((fam, comp_era)) or named_band.get(('shunt', '1923-48'))
        lo = min(x[0] for x in bands if x[0] is not None)
        hi = max(x[1] for x in bands if x[1] is not None)
        days, hours_day, miles = STEAM_DUTY[(fam, comp_era)]
        K_REF[key] = (int(miles * MI),
                      f'wear-steam-availability-research.md section 3.6 duty row '
                      f'{FAMILY_NAME[fam].lower()} {comp_era}: {miles:,} miles a year')
        method = 'extrapolated' if era == 'pre1870' else 'derived'
        budget_meta(key,
                    f'Steam locomotive, {FAMILY_NAME[fam]} duty, {era} era (unnamed classes)',
                    f'engine_type=steam objects with no named class, duty family '
                    f'{FAMILY_NAME[fam]} and era {era}',
                    int(round(bud['value'])), lo, hi, 'ESTIMATE', method, 'very low', 'mid-life',
                    '', 'wear-steam-availability-research.md sections 3.1-3.6 (components and '
                        'duty); Bond Paper 520 Table IV (median 78,000-mile interval)',
                    num=dict(A=bud['A'], S=bud['prep'] + bud['wait'],
                             F=bud['wash'] + bud['exam'] + bud['unsched'], W=bud['overhaul'],
                             unit='h',
                             scaled='preparation and disposal '
                                    f'{bud["prep"]:,.0f} h and retained waiting {bud["wait"]:,.0f} h',
                             fixed=f'washouts {bud["wash"]:,.0f} h, examinations '
                                   f'{bud["exam"]:,.0f} h, unscheduled repairs '
                                   f'{bud["unsched"]:,.0f} h'),
                    A=bud['A'], D=bud['wash'] + bud['prep'] + bud['exam'] + bud['unsched'] +
                    bud['overhaul'] + bud['wait'], W=bud['overhaul'], unit='h',
                    split_s='', split_f='',
                    note=f'Bond median interval {bud["interval"]:.2f} years at {miles:,} miles a '
                         f'year; boiler days {BOILER_DAYS:g} (the transcribed named-class figure)')

    # interp classes
    interp_defs = {_name: (_cls, _area, _point, _low, _high, _anchors, _conf)
                   for _cls, _name, _area, _point, _low, _high, _anchors, _conf in INTERP}
    interp_defs[NEW_GROUPING['name']] = ('rail-carriage', 'unpowered', NEW_GROUPING['point'],
                                         NEW_GROUPING['low'], NEW_GROUPING['high'],
                                         NEW_GROUPING['anchors'], NEW_GROUPING['conf'])
    for name, (_cls, _area, _point, _low, _high, _anchors, _conf) in interp_defs.items():
        key = 'interp:' + name
        iv = INTERP_VALUES.get(name)
        if iv is None:
            deltas = [BUDGETS[a].delta() for a in _anchors if a in BUDGETS]
            d = int(round(sum(deltas) / len(deltas))) if deltas else 0
            iv = dict(value=int(round(_point + d)), low=int(round(_low + d)),
                      high=int(round(_high + d)), delta=d, method='interpolated',
                      confidence=_conf)
        phis = [INTERP_ANCHOR_PHI[a] for a in _anchors if a in INTERP_ANCHOR_PHI]
        if phis:
            phi = sum(phis) / len(phis)
            split = 'the anchor component split of ' + ', '.join(
                a for a in _anchors if a in INTERP_ANCHOR_PHI)
        else:
            phi, split = AREA_DEFAULT[_area]
        k_ref, k_src, rule = INTERP_KREF.get(name, (0, 'none: no duty figure', 'fixed'))
        meta[key] = dict(kind='interp', key=key, name=name, area=_area, value=iv['value'],
                         lo=iv['low'], hi=iv['high'], delta=iv['delta'], point=_point,
                         anchors=_anchors, conf=iv['confidence'], method=iv['method'],
                         phi=phi, split=split, k_ref=k_ref, k_src=k_src, rule=rule,
                         grade='ESTIMATE', anchor='mid-life', anchor_years='',
                         source='wear-availability-interpolations.csv', scope=_cls)

    # ---- rows ----
    rows = []
    moved = 0
    stats = Counter()
    for v, key, scope, grp in assigned:
        m = meta[key]
        group = class_group.get(key) or group_of(v, kinds)
        n = per_class[key]
        share = 100.0 * n / groups[group] if groups[group] else 0.0
        share_txt = f'Class {n} of {groups[group]} {group} sections ({share:.1f} per cent)'
        intro = as_int(first(v, 'intro_year'))
        k_ref, k_src = m['k_ref'], m['k_src']

        # -- the object's own annual distance --
        if key.startswith(NEW_STEAM_PREFIX):
            fam, era = key.split('.')[2], key.split('.')[3]
            comp_era = 'pre1923' if era == 'pre1870' else era
            miles = STEAM_DUTY[(fam, comp_era)][2]
            k_own = int(miles * MI)
            k_own_src = (f'wear-steam-availability-research.md section 3.6 duty row '
                         f'{FAMILY_NAME[fam].lower()} {comp_era}: {miles:,} miles a year')
            duty_desc = f'{FAMILY_NAME[fam]} duty, {era} era'
        elif key.startswith('steam.'):
            fam, era, own_mi = STEAM_NAMED[key]
            k_own = int(own_mi * MI)
            k_own_src = (f'wear-steam-availability-research.md section 3.6 duty row '
                         f'{FAMILY_NAME[fam].lower()} {era}: {own_mi:,} miles a year')
            duty_desc = f'{FAMILY_NAME[fam]} duty, {era} service era'
        elif key == 'traction.D1':
            if D1_SHUNT.search(v.name) or D1_SHUNT.search(stem(v)):
                k_own = k_ref
                k_own_src = 'the Class 08/09 shunting duty, equal to the class reference'
                duty_desc = 'shunting duty'
            else:
                k_own = 48600
                k_own_src = ('mean-annual-distance.md measured revision: rail locomotives '
                             '1948-1960, 48,600 km (Bond Table IV five-class mean; measured range '
                             '38,300-58,400)')
                duty_desc = 'light mixed-traffic duty'
        elif m['kind'] == 'interp':
            rule = m['rule']
            if rule == 'carriage':
                k_own, row_txt = carriage_km(intro)
                k_own_src = f'mean-annual-distance.md {row_txt}'
            elif rule == 'wagon':
                k_own, k_own_src = WAGON_KM, 'mean-annual-distance.md rail wagons 1900-2026'
            elif rule == 'van':
                if VAN_SHORT.search(v.name) or VAN_SHORT.search(v.dat_file):
                    k_own = 25000
                    k_own_src = ('mean-annual-distance.md vans: 25,000 km for short-duty vans '
                                 '(name list: Minor, Marina, Maestro, Escort, Sherpa, J4, LD, '
                                 '15-cwt)')
                else:
                    k_own = 40000
                    k_own_src = 'mean-annual-distance.md vans: 40,000 km a vehicle-year'
            else:
                k_own, k_own_src = k_ref, k_src
            duty_desc = f'introduced {intro}'
        elif key.startswith('unpowered.'):
            if 'wagon' in key:
                k_own, k_own_src = WAGON_KM, 'mean-annual-distance.md rail wagons 1900-2026'
            else:
                k_own, row_txt = carriage_km(intro)
                k_own_src = f'mean-annual-distance.md {row_txt}'
            duty_desc = f'introduced {intro}'
        elif key.startswith('road.'):
            k_own = 55000 if key == 'road.london-bus' else 120000
            k_own_src = ('wear-road-availability-research.md duty table: ' +
                         ('bus 55,000 km a vehicle-year' if key == 'road.london-bus'
                          else 'lorry 120,000 km a vehicle-year'))
            duty_desc = f'{m["name"]} duty'
        else:
            k_own, k_own_src = k_ref, k_src
            duty_desc = f'introduced {intro}'

        r = (k_own / k_ref) if (k_ref and k_own) else 1.0
        r_txt = (f'{k_own:,} km / {k_ref:,} km' if k_ref else 'not applicable')
        same = abs(r - 1.0) <= 0.005
        own_txt = (f'Object duty: {duty_desc}, {k_own:,} km a vehicle-year ({k_own_src})'
                   if k_own else f'Object duty: {duty_desc}; no annual distance applies '
                                 f'({k_own_src})')
        if not k_ref:
            ratio_txt = ('no annual distance applies, so the ratio is held at 1.00 and the '
                         'formula returns the class value')
        elif same:
            ratio_txt = ('ratio r = ' + r_txt + ' = 1.00: the object\'s own duty equals the class '
                         'reference, so the formula returns the class value')
        else:
            ratio_txt = (f'ratio r = {r_txt} = {r:.3f}; the scaled components move with r and the '
                         f'calendar-fixed components do not')

        # -- value --
        if m['kind'] == 'budget':
            grade, method, conf = m['grade'], m['method'], m['conf']
            anchor, anchor_years = m['anchor'], m['anchor_years']
            source = m['source']
            lo, hi = m['lo'], m['hi']
            if lo is not None:
                lo = max(1, min(100, lo))
            if hi is not None:
                hi = max(1, min(100, hi))
            if m['pair']:
                value, minimum = m['pair']
                formula = (f'the age-curve pair: starting {m["pair"][0]} at the cycle start, '
                           f'minimum {m["pair"][1]} at the overhaul interval')
                if key == 'modern.class47':
                    formula += (' (Class 47 curve A(age) = 75.82 - 0.274 x age fitted to the 1965 '
                                'fleet count and the EWS average)')
                else:
                    formula += (' (Class 66 curve A(age) = 95 - 0.12 x age fitted to the guarantee '
                                'and the 2023 headline)')
            elif m['num']:
                A, S, F, W = m['num']['A'], m['num']['S'], m['num']['F'], m['num']['W']
                raw = 100.0 * A * r / (A * r + S * r + F)
                formula = (f'value = 100 x {A:,.1f} x {r:.3f} / ({A:,.1f} x {r:.3f} + '
                           f'{S:,.1f} x {r:.3f} + {F:,.1f}) = {raw:.1f}')
                value = int(round(raw))
                value_c = clamp(value, lo, hi)
                if value_c != value:
                    formula += f', bounded by the class band {lo}-{hi} to {value_c}'
                value = value_c
            elif m['A']:
                raw = 100.0 * m['A'] / (m['A'] + m['D'] - m['W'])
                formula = (f'value = 100 x {m["A"]:,.1f} x {r:.3f} / ({m["A"]:,.1f} x {r:.3f} + '
                           f'scaled x {r:.3f} + fixed) = {raw:.1f}; at r = 1.00 the class '
                           f'arithmetic is 100 x {m["A"]:,.1f} / ({m["A"]:,.1f} + {m["D"]:,.1f} - '
                           f'{m["W"]:,.1f}) = {raw:.1f}')
                value = int(round(raw))
            else:
                raw = float(m['value'])
                formula = (f'class point {raw:g}; the report gives no component budget, so the '
                           f'point is the class value and the formula evaluates to it at r = 1.00')
                value = int(round(raw))
            if not m['pair']:
                minimum = value
            else:
                pass
            if not m['pair']:
                pass
            minimum = m['pair'][1] if m['pair'] else value
            if abs(r - 1.0) > 0.005:
                moved += 1
            # basis
            if m['num']:
                works_txt = (f'works overhaul {m["num"]["W"]:,.1f} {m["num"]["unit"]} netted out '
                             f'and carried by overhaul_month_tenths' if m['num']['W'] else
                             'works overhaul: none netted')
                budget_txt = (f'class time budget at the {k_ref:,} km a vehicle-year reference '
                              f'duty ({k_src}): active service {m["num"]["A"]:,.1f} '
                              f'{m["num"]["unit"]} a year, distance-scaled downtime '
                              f'{m["num"]["S"]:,.1f} {m["num"]["unit"]} ({m["num"]["scaled"] or "none"}), '
                              f'calendar-fixed downtime {m["num"]["F"]:,.1f} {m["num"]["unit"]} '
                              f'({m["num"]["fixed"]}), {works_txt}')
            elif m['A']:
                works_txt = (f', less the {m["W"]:,.1f} {m["unit"]} works overhaul carried by '
                             f'overhaul_month_tenths' if m['W'] else ', works overhaul: none netted')
                budget_txt = (f'class time budget at the {k_ref:,} km a vehicle-year reference '
                              f'duty ({k_src}): active service {m["A"]:,.1f} {m["unit"]} a year, '
                              f'downtime {m["D"]:,.1f} {m["unit"]} a year{works_txt}; '
                              f'{m["split_s"]}; {m["split_f"]}')
            else:
                budget_txt = (f'class value {m["value"]:g} from {m["source"]}; the report records '
                              f'no component time budget; the class reference duty is {k_src}')
            const_txt = ''
            if key == 'traction.D1':
                const_txt = (' The row names the sub-regime: the D1 class spans shunting and '
                             'light mixed-traffic duty and the values differ by sub-regime; '
                             'within this sub-regime no source distinguishes the members\' '
                             'annual distance, so the constant is the most plausible value.')
            elif n > 1 and same:
                const_txt = (' The members share the duty row, the era and the maintenance '
                             'regime; power and weight were checked as differentiators and no '
                             'source distinguishes the members\' annual distance, so the class '
                             'constant is the most plausible value.')
            basis = (f'{m["name"]} ({m["scope"]}). {budget_txt}. Per-object formula: value = 100 x '
                     f'A x r / (A x r + scaled x r + fixed), r the ratio of the object\'s own '
                     f'annual distance to the class reference. {own_txt}; {ratio_txt}. {formula}.'
                     f'{const_txt} {share_txt}.')
            if key.startswith(NEW_STEAM_PREFIX):
                fam, era = key.split('.')[2], key.split('.')[3]
                if era == 'pre1870':
                    basis += (f' Duty family assigned from the object\'s own name against the '
                              f'named classes of the section 4 class table; before 1870 the '
                              f'speed anchors do not separate duty, so the name sets the family '
                              f'and the mixed-traffic family is the fallback for an unnamed duty.')
                else:
                    basis += (f' Duty family assigned from the object\'s own name, waytype, speed '
                              f'{first(v, "speed")} km/h and weight {first(v, "weight")} t against '
                              f'the named classes of the section 4 class table.')
                if era == 'pre1870':
                    basis += (' Extrapolated below the 1870 component evidence; the monotonic '
                              'trend rule makes the 1870-1922 family value an upper bound and the '
                              'formula sits within the family band.')
            comment = f'availability: {method} {value}%; {m["name"]}; {conf} confidence'
        else:
            grade = 'ESTIMATE'
            method, conf = m['method'], m['conf']
            anchor, anchor_years = m['anchor'], m['anchor_years']
            source = m['source']
            lo, hi = m['lo'], m['hi']
            Vc = float(m['value'])
            d = (100.0 - Vc) / Vc if Vc < 100 else 0.0
            phi = m['phi']
            s, f = phi * d, (1.0 - phi) * d
            raw = 100.0 * r / (r * (1.0 + s) + f)
            formula = (f'value = 100 x {r:.3f} / ({r:.3f} x (1 + {s:.4f}) + {f:.4f}) = {raw:.1f}')
            value = int(round(raw))
            value_c = clamp(value, lo if lo else 1, hi if hi else 100)
            if value_c != value:
                formula += f', bounded by the class band {lo}-{hi} to {value_c}'
            value = value_c
            minimum = value
            if abs(r - 1.0) > 0.005:
                moved += 1
            anchor_names = ', '.join(m['anchors']) or 'the area range'
            const_txt = ''
            if n > 1 and same:
                const_txt = (' The members share the duty row, the era and the maintenance '
                             'regime; no source distinguishes the members\' annual distance, so '
                             'the class constant is the most plausible value.')
            basis = (f'{m["name"]}: interpolated class point {m["point"]:g} placed between '
                     f'{anchor_names}; applied class value {Vc:g} after the anchor netting shift '
                     f'{m["delta"]:+d}. Class time budget reference: {m["split"]}. Netted '
                     f'downtime ratio d = (100 - {Vc:g})/{Vc:g} = {d:.4f}, scaled share '
                     f'phi = {phi:.3f}, so s = {s:.4f} scaled and f = {f:.4f} calendar-fixed. '
                     f'Per-object formula: value = 100 x r / (r x (1 + s) + f). {own_txt}; '
                     f'{ratio_txt}. {formula}.{const_txt} {share_txt}.')
            comment = f'availability: {method} {value}%; {m["name"]}; {conf} confidence'

        ref_val = m['pair'][0] if m.get('pair') else int(round(float(m['value'])))
        if not same:
            stats['r_non1'] += 1
        if value != ref_val:
            stats['value_moved'] += 1
        for fld, val in (('starting_availability', value), ('minimum_availability', minimum)):
            rows.append({
                'dat_file': v.dat_file, 'base_name': v.name, 'obj': 'vehicle', 'field': fld,
                'value': str(val), 'grade': grade, 'basis': basis, 'source': source,
                'conversion': ('Service-day or service-hour equivalents: field = 100 x active / '
                               '(active + downtime), downtime excluding the works overhaul; the '
                               'per-object value scales the distance-dependent components by the '
                               'distance ratio r.'),
                'method': method, 'confidence': conf, 'anchor': anchor,
                'anchor_years': anchor_years, 'class': key, 'class_scope': scope,
                'class_share': f'{share:.1f}', 'status': 'proposed',
                'approved_by': APPROVED if grade == 'ESTIMATE' else '',
                'approved_date': APPROVED_DATE if grade == 'ESTIMATE' else '',
                'comment': comment,
                'value_low': '' if lo is None else str(lo),
                'value_high': '' if hi is None else str(hi),
            })

    rows.sort(key=lambda rr: (rr['dat_file'], rr['base_name'], rr['field']))
    with OUT.open('w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)

    # ---- summary ----
    print(f'objects in scope: {len(assigned)}  rows: {len(rows)}  classes: {len(per_class)}')
    print(f'UNAVAILABLE revenue objects: {len(unavailable)}  excluded (no own regime): {len(excluded)}')
    print('rows whose value moved (r != 1 or band bound):', moved)
    print('objects with r != 1:', stats['r_non1'], ' objects whose value differs from the class '
          'anchor value:', stats['value_moved'])
    for col in ('grade', 'method', 'confidence', 'anchor'):
        print(col, dict(Counter(r[col] for r in rows)))
    by_cls = Counter(r['class'] for r in rows)
    print('new steam classes:')
    for k in sorted(by_cls):
        if k.startswith(NEW_STEAM_PREFIX):
            mm = meta[k]
            print(f'  {k:32s} objs={by_cls[k] // 2:4d} value={mm["value"]:3d} '
                  f'band={mm["lo"]}-{mm["hi"]} ({mm["method"]}/{mm["conf"]})')
    for k in ('interp:Grouping main-line carriage', 'interp:EL2 Underground electric locomotive',
              'interp:U1-U5 pre-1959 tube stock'):
        print(f'  {k:58s} objs={by_cls.get(k, 0) // 2}')
    seen = set()
    for rr in rows:
        if rr['class'] in seen:
            continue
        seen.add(rr['class'])
        if float(rr['class_share']) > 25:
            print(f"  SHARE-OVER-QUARTER {rr['class']}: {rr['class_share']}%")
    print('UNAVAILABLE:')
    for v, route in unavailable:
        print(f'  {v.dat_file} | {v.name} | {route[:80]}')
    print('excluded by group:', dict(Counter(group_of(v, kinds) for v in excluded)))
    return meta


if __name__ == '__main__':
    build()
