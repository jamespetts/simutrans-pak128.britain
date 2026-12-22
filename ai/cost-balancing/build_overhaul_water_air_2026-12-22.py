# -*- coding: utf-8 -*-
"""Generate the 2026-12-22 major-overhaul targets for water vessels and aircraft.

This script is ``build_overhaul_water_air_2026-12-14.py`` with a new output name and date
keys, a scope read from the committed 2026-12-14 target set, an anchor on that same file
and three model changes. It writes ``overhaul-water-air-targets-2026-12-22.csv`` and changes
no ``.dat`` file, shared CSV or document. Every class point, band, amplitude, speed factor,
clamp, ratio, cap and stated exception of the 2026-12-14 generator is unchanged.

Scope: the 437 objects of ``overhaul-water-air-targets-2026-12-14.csv``: the 206 paid
non-horse water sections in ``New/boats/`` (the two towpath horse teams and the zero-cost
holds are out of scope) and all 231 aircraft sections in ``New/air/``. The live tree holds
more sections than the 2026-12-14 pass covered, so the scope is the committed target set
and every object of that set must still be live.

Model
-----
On a ship the overhaul is the classification society's special survey; on an
aircraft it is the heavy (D or C8/C6) check. Both are calendar-gated events,
so ``max_months_between_overhauls`` is written on every vessel and aircraft.
The distance limb is the same event converted at the asset's own reference
annual distance divided by 76.0917. The takeoff limb on an aircraft is the
heavy structural cycle limit, never the routine C-check limit of 3,500.

Classed vessels take the statutory four-year (introduced before 2005) or
five-year (2005 onward) Lloyd's special-survey calendar. Unclassed craft take
a class point varied inside its band by a deterministic hash of the registry
family. Distances on all hulls are varied by speed and by the same family
hash, so one physical hull carries one profile across every cargo fit.
Aircraft points come from the heavy-check proposal of 2026-12-13; measured
families keep their exact points and unmeasured families take a light seeded
variation inside their class band. One physical airframe, defined by the
``FAMILY_MERGES`` table, carries one profile across all its sections.

Name-evident variants share one residual. Two objects whose names differ only by a clear
variant token of their part of this sector
(``overhaul_design_key.SECTOR_VARIANT_TOKENS['water']`` or ``['air']``) are variants of one
design. Every member of such a group is seeded with the registry family the 2026-12-14
generator already uses for the group's alphabetically first member; every other object
keeps the seed it had.

Evidence grades keep their values. A family whose flight-cycle evidence row in
``AIR_CYCLE_META`` is graded STATED or DERIVED takes its proposal point exactly: the 2026-12-14
generator varied 60 such families by a seeded draw because its ``MEASURED_PREFIXES`` test
is a name test and not an evidence test.

Basis text. A row to which no residual is applied prints no hash and no draw: the two
water classes whose distance is a fixed class constant, the aircraft families that keep
their measured point, and the aircraft families whose flight-cycle evidence is STATED or
DERIVED. A row to which a residual is applied prints the seed string, the draw and the
factor it produces.

Applied state. This generator reads no applied value from the live tree: every hull's
reference distance and old overhaul costs are found in the 2026-12-08 water rebalance
targets, the two Aero Commander rows are literals, and the judged class comes from the
class column of the 2026-12-07 water targets, so the fallback to a live section is never
taken. The anchor puts the committed 2026-12-14 values on the live sections of the scope,
so a second run made after the targets are applied reproduces the first run exactly.

The overhaul event cost is rescaled by new_years / old_years so that the
annual provision is conserved. Water keeps the researched 0.50/1.50 ratio
around the mean with a 0.30-of-capital ceiling; aircraft keep their existing
initial/max ratio with a 0.35-of-capital ceiling. The Comet 1 is the stated
exception at 67 per cent of capital with a flat event.

Usage:
    py -3 New/ai/cost-balancing/build_overhaul_water_air_2026-12-22.py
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

OUT = CB / 'overhaul-water-air-targets-2026-12-22.csv'
ANCHOR_CSV = CB / 'overhaul-water-air-targets-2026-12-14.csv'
REGISTRY = CB / 'vehicle-families.csv'
WATER_PRIOR = CB / 'water-rebalance-targets-2026-12-07.csv'
WATER_BASE = CB / 'water-rebalance-targets-2026-12-08.csv'
AIR_BASE = CB / 'air-rebalance-targets-2026-12-08.csv'

KM_FACTOR = Decimal('76.0917')
STATUS = 'approved'
APPROVED_BY = '[USER-DIRECTION:2026-12-22] road overhaul fuel-class and calendar pass'
APPROVED_DATE = '2026-12-22'
SHEET = 'overhaul-water-air-2026-12-22'
WATER_SOURCE = 'New/ai/cost-balancing/overhaul-redesign-pass-2026-12-14.md'
AIR_SOURCE = ('New/ai/cost-balancing/air-overhaul-proposal-2026-12-14.csv; '
              'New/ai/cost-balancing/overhaul-redesign-pass-2026-12-14.md; '
              'New/ai/cost-balancing/aircraft-cycles-review-2026-12-14.md')

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

CONV_KM = 'historical km / 76.0917 = game overhaul-distance field (game km)'
CONV_MONTHS = 'direct: whole calendar game months'
CONV_TAKEOFFS = 'historical heavy structural flight cycles / 76.0917 = game flight cycles'
CONV_ZERO_TAKEOFFS = 'direct: no flight-cycle overhaul trigger (0 disables cycle counter)'
CONV_COST = 'annual provision conserved: mean event x new_years / old_years = raw overhaul cost'
CONV_COUNT = 'direct: number of rungs in the overhaul escalation ladder'
CONV_TENTHS = 'direct: tenths of a game month of heavy-works layover'


def rnd(x) -> int:
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def clamp(x, lo, hi):
    return max(lo, min(hi, x))


def fnv1a_u(key: str) -> float:
    h = 2166136261
    for b in key.lower().encode('ascii', 'replace'):
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return ((h % 2001) - 1000) / 1000.0


# The seven registry families that are one physical airframe but carry
# different purchase prices, transcribed from build_air_targets_2026-12-08.py.
FAMILY_MERGES = {
    'aero-commander-520': 'aero-commander-500',
    'zeppelin-lz10-2': 'zeppelin-lz10',
    'dh-91-albatross-2': 'dh-91-albatross',
    'lockheed-electra-l188-c': 'lockheed-electra-l188',
    'bae-146-300qt': 'bae-146-300',
    'fokker-f27-500-2': 'fokker-f27-500',
    'airbus-a319-2': 'airbus-a319',
}

# Heavy-check points transcribed from
# New/ai/cost-balancing/air-overhaul-proposal-2026-12-14.csv (this file is the
# base heavy-check specification of 2026-12-13). Fields:
# class, historical km a year, years, months, takeoffs, tenths, game km, intro.
AIR_PROPOSAL = {
    'aero-commander-500': ('light piston', 381420, 4, 48, 0, 6, 20051, 1951),
    'aero-commander-520': ('light piston', 381420, 4, 48, 0, 6, 20051, 1951),
    'aero-commander-680': ('light piston', 432900, 4, 48, 0, 6, 22757, 1955),
    'aero-commander-681': ('light commuter turboprop', 603450, 4, 48, 8000, 6, 31722, 1969),
    'aerospatiale-bac-concorde': ('supersonic', 1442399, 15, 180, 3500, 60, 284341, 1973),
    'airbus-a318': ('modern narrowbody', 1854720, 9, 108, 18000, 10, 219373, 2003),
    'airbus-a319': ('modern narrowbody', 1854720, 9, 108, 18000, 10, 219373, 1999),
    'airbus-a319-2': ('modern narrowbody', 1854720, 9, 108, 18000, 10, 219373, 1999),
    'airbus-a320': ('modern narrowbody', 1854720, 9, 108, 18000, 10, 219373, 1988),
    'airbus-a321': ('modern narrowbody', 1854720, 9, 108, 18000, 10, 219373, 1994),
    'airspeed-ambassador': ('postwar large piston', 652080, 5, 60, 4500, 8, 42848, 1951),
    'atr-42-300f': ('modern regional turboprop', 675000, 12, 144, 36000, 10, 106451, 1985),
    'atr-42-320': ('modern regional turboprop', 675000, 12, 144, 36000, 10, 106451, 1987),
    'atr-42-500': ('modern regional turboprop', 675000, 12, 144, 36000, 10, 106451, 1994),
    'atr-42-500f': ('modern regional turboprop', 675000, 12, 144, 36000, 10, 106451, 1994),
    'atr-72-200': ('modern regional turboprop', 675000, 12, 144, 36000, 10, 106451, 1989),
    'atr-72-200f': ('modern regional turboprop', 675000, 12, 144, 36000, 10, 106451, 1989),
    'atr-72-500': ('modern regional turboprop', 690000, 12, 144, 36000, 10, 108816, 1997),
    'bac-1-11-200': ('early narrowbody jet', 1630000, 5, 60, 16500, 10, 107108, 1965),
    'bac-1-11-500': ('early narrowbody jet', 1484000, 5, 60, 16500, 10, 97514, 1968),
    'bae-146-100': ('regional jet', 1511250, 12, 144, 30000, 10, 238331, 1983),
    'bae-146-300': ('regional jet', 1511250, 12, 144, 30000, 10, 238331, 1988),
    'bae-146-300qt': ('regional jet', 1511250, 12, 144, 30000, 10, 238331, 1988),
    'bae-atp': ('modern regional turboprop', 655500, 8, 96, 21000, 10, 68917, 1988),
    'beechcraft-18': ('pre-1945 light/medium', 348660, 2, 24, 0, 6, 9164, 1937),
    'beechcraft-1900c': ('light commuter turboprop', 668250, 4, 48, 12000, 6, 35129, 1984),
    'beechcraft-1900d': ('light commuter turboprop', 719550, 4, 48, 12000, 6, 37825, 1991),
    'boeing-247': ('postwar large piston', 284544, 5, 60, 0, 8, 18697, 1933),
    'boeing-307-stratoliner': ('postwar large piston', 404820, 5, 60, 3500, 8, 26601, 1940),
    'boeing-377': ('postwar large piston', 753480, 5, 60, 3600, 8, 49511, 1949),
    'boeing-707-120': ('first-generation jet', 2124000, 6, 72, 6000, 10, 167482, 1958),
    'boeing-707-320c': ('first-generation jet', 2124000, 6, 72, 6000, 10, 167482, 1958),
    'boeing-707-420': ('first-generation jet', 2124000, 6, 72, 6000, 10, 167482, 1960),
    'boeing-727-100': ('early narrowbody jet', 1702000, 5, 60, 18000, 10, 111839, 1964),
    'boeing-727-200': ('early narrowbody jet', 1702000, 5, 60, 18000, 10, 111839, 1967),
    'boeing-727-200-advanced': ('early narrowbody jet', 1702000, 5, 60, 18000, 10, 111839, 1967),
    'boeing-727-200-advanced-2': ('early narrowbody jet', 1702000, 5, 60, 18000, 10, 111839, 1971),
    'boeing-737-100': ('modern narrowbody', 1556000, 8, 96, 19000, 10, 163592, 1967),
    'boeing-737-200': ('modern narrowbody', 1556000, 8, 96, 19000, 10, 163592, 1968),
    'boeing-737-300': ('modern narrowbody', 1588000, 7.25, 87, 24000, 10, 151304, 1984),
    'boeing-737-400': ('modern narrowbody', 1626000, 7.25, 87, 24000, 10, 154925, 1988),
    'boeing-737-700': ('modern narrowbody', 2199120, 10, 120, 36000, 10, 289009, 1997),
    'boeing-737-800': ('modern narrowbody', 2225520, 10, 120, 36000, 10, 292479, 1998),
    'boeing-737-900er': ('modern narrowbody', 2228160, 10, 120, 36000, 10, 292826, 1998),
    'boeing-737-max-7': ('modern narrowbody', 2214960, 10, 120, 36000, 10, 291091, 2017),
    'boeing-737-max-8': ('modern narrowbody', 2214960, 10, 120, 36000, 10, 291091, 2017),
    'boeing-737-max-9': ('modern narrowbody', 2214960, 10, 120, 36000, 10, 291091, 2017),
    'boeing-747-100': ('four-engine widebody', 3237990, 6, 72, 6000, 12, 255323, 1970),
    'boeing-747-200': ('four-engine widebody', 3237990, 6, 72, 6000, 12, 255323, 1971),
    'boeing-747-200f': ('four-engine widebody', 3237990, 6, 72, 6000, 12, 255323, 1972),
    'boeing-747-400': ('four-engine widebody', 3854750, 6, 72, 7200, 12, 303956, 1989),
    'boeing-747-400f': ('four-engine widebody', 3469275, 6, 72, 7200, 12, 273560, 1991),
    'boeing-747-8f': ('four-engine widebody', 3729120, 8, 96, 9200, 12, 392066, 2011),
    'boeing-747-8i': ('four-engine widebody', 3729120, 8, 96, 9200, 12, 392066, 2012),
    'boeing-787-10': ('modern widebody', 3549919, 12, 144, 24000, 12, 559838, 2017),
    'boeing-787-8': ('modern widebody', 3549919, 12, 144, 24000, 12, 559838, 2011),
    'boeing-787-9': ('modern widebody', 3549919, 12, 144, 24000, 12, 559838, 2014),
    'bristol-britannia': ('1950s turboprop', 986700, 4, 48, 5000, 8, 51869, 1957),
    'bristol-type-170': ('postwar large piston', 396240, 5, 60, 9000, 8, 26037, 1946),
    'caravelle': ('early narrowbody jet', 1482000, 5, 60, 8000, 10, 97383, 1959),
    'convair-cv880': ('early narrowbody jet', 2342400, 5, 60, 11000, 10, 153920, 1960),
    'convair-cv990': ('early narrowbody jet', 2148000, 5, 60, 11000, 10, 141145, 1961),
    'dh-91-albatross': ('pre-1945 light/medium', 395460, 2, 24, 0, 6, 10394, 1938),
    'dh-91-albatross-2': ('pre-1945 light/medium', 395460, 2, 24, 0, 6, 10394, 1938),
    'dh-comet-1': ('Comet 1 measured', 1737600, 1, 12, 1000, 8, 22836, 1952),
    'dh-comet-4': ('first-generation jet', 1932000, 5, 60, 6000, 10, 126952, 1958),
    'dh-comet-4b': ('first-generation jet', 2047200, 5, 60, 6000, 10, 134522, 1959),
    'dh-comet-4c': ('first-generation jet', 1932000, 5, 60, 6000, 10, 126952, 1960),
    'dhc3-otter': ('light piston', 228150, 4, 48, 0, 6, 11993, 1953),
    'dornier-do-228': ('light commuter turboprop', 500850, 4, 48, 0, 6, 26329, 1982),
    'douglas-c54': ('postwar large piston', 569400, 5, 60, 0, 8, 37415, 1942),
    'douglas-dc-4': ('postwar large piston', 569400, 5, 60, 0, 8, 37415, 1942),
    'douglas-dc-6': ('postwar large piston', 781560, 5, 60, 4500, 8, 51356, 1946),
    'douglas-dc-6a': ('postwar large piston', 790920, 5, 60, 4500, 8, 51972, 1952),
    'douglas-dc-6b': ('postwar large piston', 790920, 5, 60, 4500, 8, 51972, 1952),
    'douglas-dc-8-10': ('first-generation jet', 2148000, 6, 72, 8500, 10, 169375, 1959),
    'douglas-dc2': ('1930s-40s piston airliner', 280800, 6, 72, 0, 8, 22142, 1934),
    'douglas-dc3': ('1930s-40s piston airliner', 342810, 6, 72, 0, 8, 27031, 1936),
    'douglas-dc3a': ('1930s-40s piston airliner', 389610, 6, 72, 0, 8, 30722, 1939),
    'douglas-dc7': ('postwar large piston', 865800, 5, 60, 4000, 8, 56892, 1953),
    'douglas-dc7c': ('postwar large piston', 865800, 5, 60, 4000, 8, 56892, 1956),
    'dragon-rapide': ('pre-1945 light/medium', 200304, 2, 24, 0, 6, 5265, 1934),
    'dragon-rapide-2': ('pre-1945 light/medium', 200304, 2, 24, 0, 6, 5265, 1934),
    'embraer-e-175': ('regional jet', 1429818, 8, 96, 20000, 8, 150326, 2004),
    'embraer-e-190': ('regional jet', 1487226, 8, 96, 20000, 8, 156361, 2006),
    'erj-145': ('regional jet', 1624350, 8, 96, 16000, 8, 170778, 1997),
    'fairchild-metroliner': ('light commuter turboprop', 695250, 4, 48, 10500, 6, 36548, 1972),
    'fokker-f27-100': ('1950s turboprop', 749892, 5, 60, 16500, 8, 49276, 1958),
    'fokker-f27-200': ('1950s turboprop', 840840, 5, 60, 16500, 8, 55252, 1959),
    'fokker-f27-500': ('1950s turboprop', 840840, 5, 60, 16500, 8, 55252, 1967),
    'fokker-f27-500-2': ('1950s turboprop', 840840, 5, 60, 16500, 8, 55252, 1967),
    'fokker-f50': ('modern regional turboprop', 681000, 8, 96, 24000, 10, 71598, 1987),
    'ford-trimotor': ('pre-1945 light/medium', 185328, 2, 24, 0, 6, 4871, 1926),
    'fordtrimotormail': ('pre-1945 light/medium', 185328, 2, 24, 0, 6, 4871, 1926),
    'handleypageo400': ('pre-1945 light/medium', 91962, 2, 24, 0, 6, 2417, 1918),
    'handleypageo400-2': ('pre-1945 light/medium', 91962, 2, 24, 0, 6, 2417, 1918),
    'handleypagew8b': ('pre-1945 light/medium', 96174, 2, 24, 0, 6, 2528, 1921),
    'handleypagew8b-2': ('pre-1945 light/medium', 96174, 2, 24, 0, 6, 2528, 1921),
    'hs-trident-1c': ('early narrowbody jet', 1696000, 5, 60, 11500, 10, 111444, 1964),
    'hs-trident-2e': ('early narrowbody jet', 1696000, 5, 60, 11500, 10, 111444, 1968),
    'hs-trident-3b': ('early narrowbody jet', 1660000, 5, 60, 10000, 10, 109079, 1971),
    'ju-52': ('pre-1945 light/medium', 207792, 2, 24, 0, 6, 5462, 1931),
    'junkers-f13': ('pre-1945 light/medium', 112320, 2, 24, 0, 6, 2952, 1920),
    'junkers-w34': ('pre-1945 light/medium', 177840, 2, 24, 0, 6, 4674, 1926),
    'king-air-200': ('light commuter turboprop', 695250, 4, 48, 10000, 6, 36548, 1974),
    'lockheed-10-electra': ('pre-1945 light/medium', 358020, 2, 24, 0, 6, 9410, 1935),
    'lockheed-electra-l188': ('1950s turboprop', 1033032, 5, 60, 9000, 8, 67881, 1958),
    'lockheed-electra-l188-c': ('1950s turboprop', 1033032, 5, 60, 9000, 8, 67881, 1959),
    'lockheed-l049-constellation': ('postwar large piston', 784680, 5, 60, 4200, 8, 51561, 1943),
    'lockheed-l1049-c-super-constellation': ('postwar large piston', 762840, 5, 60, 3900, 8, 50126, 1951),
    'lockheed-l1049-g-super-constellation': ('postwar large piston', 853320, 5, 60, 3900, 8, 56072, 1952),
    'lockheed-l1649-starliner': ('postwar large piston', 728520, 5, 60, 3900, 8, 47871, 1957),
    'lockheed-orion': ('pre-1945 light/medium', 263952, 2, 24, 0, 6, 6938, 1931),
    'lockheed-vega': ('pre-1945 light/medium', 266760, 2, 24, 0, 6, 7012, 1928),
    'lockheed-vega-2': ('pre-1945 light/medium', 266760, 2, 24, 0, 6, 7012, 1928),
    'mailmonoplane': ('pre-1945 light/medium', 56160, 2, 24, 0, 6, 1476, 1910),
    'super-caravelle': ('early narrowbody jet', 1600000, 5, 60, 8000, 10, 105136, 1964),
    'tristar-1': ('early widebody', 2874700, 6, 72, 10000, 12, 226676, 1972),
    'tristar-200': ('early widebody', 2874700, 6, 72, 10000, 12, 226676, 1976),
    'tristar-500': ('early widebody', 2887620, 6, 72, 10000, 12, 227695, 1979),
    'twin-otter-300': ('light commuter turboprop', 375300, 4, 48, 0, 6, 19729, 1969),
    'vickers-super-vc10': ('first-generation jet', 2244000, 5, 60, 6500, 10, 147454, 1965),
    'vickers-vanguard-952': ('1950s turboprop', 1137708, 5, 60, 9500, 8, 74759, 1960),
    'vickers-vanguard-953': ('1950s turboprop', 1137708, 5, 60, 9500, 8, 74759, 1962),
    'vickers-vc10': ('first-generation jet', 2232000, 5, 60, 6500, 10, 146665, 1964),
    'vickers-vc1b-viking': ('postwar large piston', 527280, 5, 60, 0, 8, 34648, 1946),
    'vickers-vc2-viscount-757': ('1950s turboprop', 873444, 6, 72, 7000, 8, 68873, 1950),
    'vickers-vc2-viscount-802': ('1950s turboprop', 909480, 6, 72, 7000, 8, 71715, 1956),
    'zeppelin-lz-129': ('airship', 183600, 3, 36, 0, 10, 7239, 1936),
    'zeppelin-lz10': ('airship', 50400, 3, 36, 0, 10, 1987, 1911),
    'zeppelin-lz10-2': ('airship', 52560, 3, 36, 0, 10, 2072, 1911),
    'zeppelin-lz127': ('airship', 139230, 3, 36, 0, 10, 5489, 1928),
    'zeppelin-lz6': ('airship', 44800, 3, 36, 0, 10, 1766, 1909),
}

# Historical structural flight-cycle evidence, one tuple per family:

AIR_CYCLE_META = {
    'aero-commander-500': ('STATED', 'measured', 'high',
               'unpressurised piston models per FAA TCDS 6A1; flight-hour and calendar overhaul regime, no flight-cycle limit'),
    'aero-commander-520': ('STATED', 'measured', 'high',
               'unpressurised piston models per FAA TCDS 6A1; flight-hour and calendar overhaul regime, no flight-cycle limit'),
    'aero-commander-680': ('STATED', 'measured', 'high',
               'unpressurised Model 680 Super piston twin per FAA TCDS 2A4; flight-hour and calendar overhaul regime, no flight-cycle limit'),
    'aero-commander-681': ('ESTIMATE', 'derived', 'low',
               'formula: pressurised 4.2 psi turbine Commander (FAA TCDS 2A4); scaled 0.80 factor against King Air 200 10,000 FC anchor (~6,000 FH / 0.75 FH/cycle) = 8,000 FC (band 6,000-11,000 FC) / 76.0917 = 105 game takeoffs'),
    'aerospatiale-bac-concorde': ('STATED', 'measured', 'high',
               'formula: Mach 2 Issue 48 and Air France Annex 3 measured Major D-check at 12,000 FH and 3,500 supersonic flight cycles (G-BOAA April 1988) / 76.0917 = 46 game takeoffs'),
    'airbus-a318': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 44 shared A320 family MPD C8/D structural cycle multiple 18,000 FC (48,000 FC LOV) / 76.0917 = 237 game takeoffs'),
    'airbus-a319': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 44 shared A320 family MPD C8/D structural cycle multiple 18,000 FC (48,000 FC LOV) / 76.0917 = 237 game takeoffs'),
    'airbus-a319-2': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 44 shared A320 family MPD C8/D structural cycle multiple 18,000 FC (48,000 FC LOV) / 76.0917 = 237 game takeoffs'),
    'airbus-a320': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 44 shared A320 family MPD C8/D structural cycle multiple 18,000 FC (48,000 FC LOV) / 76.0917 = 237 game takeoffs'),
    'airbus-a321': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 44 shared A320 family MPD C8/D structural cycle multiple 18,000 FC (48,000 FC LOV) / 76.0917 = 237 game takeoffs'),
    'airspeed-ambassador': ('DERIVED', 'derived', 'low',
               'formula: BEA pressurised 4.2 psi cabin, matching contemporary 4.16 psi DC-6 rather than varying by sector length; 4,500 FC (band 2,500-6,667 FC) / 76.0917 = 59 game takeoffs'),
    'atr-42-300f': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 49 measured C8 heavy structural check 36,000 FC / 12 years / 76.0917 = 473 game takeoffs'),
    'atr-42-320': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 49 measured C8 heavy structural check 36,000 FC / 12 years / 76.0917 = 473 game takeoffs'),
    'atr-42-500': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 49 measured C8 heavy structural check 36,000 FC / 12 years / 76.0917 = 473 game takeoffs'),
    'atr-42-500f': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 49 measured C8 heavy structural check 36,000 FC / 12 years / 76.0917 = 473 game takeoffs'),
    'atr-72-200': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 49 measured C8 heavy structural check 36,000 FC / 12 years / 76.0917 = 473 game takeoffs'),
    'atr-72-200f': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 49 measured C8 heavy structural check 36,000 FC / 12 years / 76.0917 = 473 game takeoffs'),
    'atr-72-500': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 49 measured C8 heavy structural check 36,000 FC / 12 years / 76.0917 = 473 game takeoffs'),
    'bac-1-11-200': ('ESTIMATE', 'derived', 'medium',
               'formula: 14 CFR 121.1115 Table 2 shared 85,000 FC LOV across all BAC 1-11 models and 40,000-flight crack-free design aim (Bentley 1963); 0.194 ratio (band 12,000-20,000 FC) / 76.0917 = 217 game takeoffs'),
    'bac-1-11-500': ('ESTIMATE', 'derived', 'medium',
               'formula: 14 CFR 121.1115 Table 2 shared 85,000 FC LOV across all BAC 1-11 models and 40,000-flight crack-free design aim (Bentley 1963); 0.194 ratio (band 12,000-20,000 FC) / 76.0917 = 217 game takeoffs'),
    'bae-146-100': ('STATED', 'measured', 'high',
               'formula: BAE Systems PM 047 measured B5 6C heavy structural check = 6 x 5,000 FC = 30,000 FC / 76.0917 = 394 game takeoffs'),
    'bae-146-300': ('STATED', 'measured', 'high',
               'formula: BAE Systems PM 047 measured B5 6C heavy structural check = 6 x 5,000 FC = 30,000 FC / 76.0917 = 394 game takeoffs'),
    'bae-146-300qt': ('STATED', 'measured', 'high',
               'formula: BAE Systems PM 047 measured B5 6C heavy structural check = 6 x 5,000 FC = 30,000 FC / 76.0917 = 394 game takeoffs'),
    'bae-atp': ('ESTIMATE', 'derived', 'low',
               'formula: HS 748 derivative with FAA AD 2007-14134 / AMM 05-10-12 structural limits; 8.25-yr / 15,877 FH cycle at 0.76 FH/FC = 21,000 FC (band 16,000-26,000 FC) / 76.0917 = 276 game takeoffs'),
    'beechcraft-18': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'beechcraft-1900c': ('ESTIMATE', 'derived', 'low',
               'formula: shared FAR 23 Commuter Category derivative of King Air 200 (10,000 FC anchor x 1.20 commuter structural factor, 45,000 FH tail limit, band 9,500-15,000 FC) / 76.0917 = 158 game takeoffs'),
    'beechcraft-1900d': ('ESTIMATE', 'derived', 'low',
               'formula: shared FAR 23 Commuter Category derivative of King Air 200 (10,000 FC anchor x 1.20 commuter structural factor, 45,000 FH tail limit, band 9,500-15,000 FC) / 76.0917 = 158 game takeoffs'),
    'boeing-247': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'boeing-307-stratoliner': ('DERIVED', 'derived', 'low',
               'formula: first pressurised airliner (2.5 psi cabin); 7,615 FH complete airframe overhaul / 2.18 FH/cycle = 3,500 FC (band 2,500-5,000 FC) / 76.0917 = 46 game takeoffs'),
    'boeing-377': ('DERIVED', 'derived', 'low',
               'formula: 6.55 psi high-differential double-bubble cabin; 9,550 FH complete overhaul / 2.65 FH/cycle = 3,600 FC (band 2,500-5,500 FC) / 76.0917 = 47 game takeoffs'),
    'boeing-707-120': ('ESTIMATE', 'derived', 'medium',
               'formula: FAA Order 8300.13A App C and 14 CFR 121.1115 Table 2 shared 20,000 FC DSG across all 707 series x 0.30 heavy-check ratio (band 4,500-7,500 FC) / 76.0917 = 79 game takeoffs'),
    'boeing-707-320c': ('ESTIMATE', 'derived', 'medium',
               'formula: FAA Order 8300.13A App C and 14 CFR 121.1115 Table 2 shared 20,000 FC DSG across all 707 series x 0.30 heavy-check ratio (band 4,500-7,500 FC) / 76.0917 = 79 game takeoffs'),
    'boeing-707-420': ('ESTIMATE', 'derived', 'medium',
               'formula: FAA Order 8300.13A App C and 14 CFR 121.1115 Table 2 shared 20,000 FC DSG across all 707 series x 0.30 heavy-check ratio (band 4,500-7,500 FC) / 76.0917 = 79 game takeoffs'),
    'boeing-727-100': ('STATED', 'measured', 'high',
               'formula: FAA Order 8300.13A Appendices C-D stated 60,000 FC DSG and D-checks at 36,000/54,000/72,000 flights = 18,000 FC interval / 76.0917 = 237 game takeoffs'),
    'boeing-727-200': ('STATED', 'measured', 'high',
               'formula: FAA Order 8300.13A Appendices C-D stated 60,000 FC DSG and D-checks at 36,000/54,000/72,000 flights = 18,000 FC interval / 76.0917 = 237 game takeoffs'),
    'boeing-727-200-advanced': ('STATED', 'measured', 'high',
               'formula: FAA Order 8300.13A Appendices C-D stated 60,000 FC DSG and D-checks at 36,000/54,000/72,000 flights = 18,000 FC interval / 76.0917 = 237 game takeoffs'),
    'boeing-727-200-advanced-2': ('STATED', 'measured', 'high',
               'formula: FAA Order 8300.13A Appendices C-D stated 60,000 FC DSG and D-checks at 36,000/54,000/72,000 flights = 18,000 FC interval / 76.0917 = 237 game takeoffs'),
    'boeing-737-100': ('DERIVED', 'derived', 'high',
               'formula: Aircraft Commerce Issue 38 measured 20,000 FH D-check / 1.05 FH/cycle operator duty (NTSB AAR-89-03 Aloha Flight 243; 75,000 FC DSG) = 19,000 FC (band 15,000-30,000 FC) / 76.0917 = 250 game takeoffs'),
    'boeing-737-200': ('DERIVED', 'derived', 'high',
               'formula: Aircraft Commerce Issue 38 measured 20,000 FH D-check / 1.05 FH/cycle operator duty (NTSB AAR-89-03 Aloha Flight 243; 75,000 FC DSG) = 19,000 FC (band 15,000-30,000 FC) / 76.0917 = 250 game takeoffs'),
    'boeing-737-300': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 40 measured C6/D-check = 6 x 4,000 FC = 24,000 FC (75,000 FC DSG) / 76.0917 = 315 game takeoffs'),
    'boeing-737-400': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 40 measured C6/D-check = 6 x 4,000 FC = 24,000 FC (75,000 FC DSG) / 76.0917 = 315 game takeoffs'),
    'boeing-737-700': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 70 measured 737NG top structural group 36,000 FC / 10-12 years (75,000 FC LOV) / 76.0917 = 473 game takeoffs'),
    'boeing-737-800': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 70 measured 737NG top structural group 36,000 FC / 10-12 years (75,000 FC LOV) / 76.0917 = 473 game takeoffs'),
    'boeing-737-900er': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 70 measured 737NG top structural group 36,000 FC / 10-12 years (75,000 FC LOV) / 76.0917 = 473 game takeoffs'),
    'boeing-737-max-7': ('ESTIMATE', 'inherited', 'medium',
               'formula: 737NG-derived fuselage structure inherited from 737NG 36,000 FC structural group (band 30,000-36,000 FC) / 76.0917 = 473 game takeoffs'),
    'boeing-737-max-8': ('ESTIMATE', 'inherited', 'medium',
               'formula: 737NG-derived fuselage structure inherited from 737NG 36,000 FC structural group (band 30,000-36,000 FC) / 76.0917 = 473 game takeoffs'),
    'boeing-737-max-9': ('ESTIMATE', 'inherited', 'medium',
               'formula: 737NG-derived fuselage structure inherited from 737NG 36,000 FC structural group (band 30,000-36,000 FC) / 76.0917 = 473 game takeoffs'),
    'boeing-747-100': ('STATED', 'measured', 'high',
               'formula: FAA AD 2004-07-22 preamble (Boeing 747 SSID) stated D-check of approximately 6,000 FC shared across 747 Classic pressure fuselage / 76.0917 = 79 game takeoffs'),
    'boeing-747-200': ('STATED', 'measured', 'high',
               'formula: FAA AD 2004-07-22 preamble (Boeing 747 SSID) stated D-check of approximately 6,000 FC shared across 747 Classic pressure fuselage / 76.0917 = 79 game takeoffs'),
    'boeing-747-200f': ('STATED', 'measured', 'high',
               'formula: FAA AD 2004-07-22 preamble (Boeing 747 SSID) stated D-check of approximately 6,000 FC shared across 747 Classic pressure fuselage / 76.0917 = 79 game takeoffs'),
    'boeing-747-400': ('DERIVED', 'derived', 'high',
               'formula: Aircraft Commerce Issue 51 30,000 FH D-check / 25,000 FH Classic x 6,000 FC SSID = 7,200 FC shared across 747-400 pressure fuselage / 76.0917 = 95 game takeoffs'),
    'boeing-747-400f': ('DERIVED', 'derived', 'high',
               'formula: Aircraft Commerce Issue 51 30,000 FH D-check / 25,000 FH Classic x 6,000 FC SSID = 7,200 FC shared across 747-400 pressure fuselage / 76.0917 = 95 game takeoffs'),
    'boeing-747-8f': ('DERIVED', 'derived', 'medium',
               'formula: Boeing 747-8 8-year / 38,400 FH D-check / 30,000 FH 747-400 x 7,200 FC = 9,200 FC shared across 747-8 pressure fuselage / 76.0917 = 121 game takeoffs'),
    'boeing-747-8i': ('DERIVED', 'derived', 'medium',
               'formula: Boeing 747-8 8-year / 38,400 FH D-check / 30,000 FH 747-400 x 7,200 FC = 9,200 FC shared across 747-8 pressure fuselage / 76.0917 = 121 game takeoffs'),
    'boeing-787-10': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 92 shared 787 MPD 12-year / 24,000 FC heavy structural group (CFRP composite, 66,000 FC LOV) / 76.0917 = 315 game takeoffs'),
    'boeing-787-8': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 92 shared 787 MPD 12-year / 24,000 FC heavy structural group (CFRP composite, 66,000 FC LOV) / 76.0917 = 315 game takeoffs'),
    'boeing-787-9': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 92 shared 787 MPD 12-year / 24,000 FC heavy structural group (CFRP composite, 66,000 FC LOV) / 76.0917 = 315 game takeoffs'),
    'bristol-britannia': ('ESTIMATE', 'derived', 'low',
               'formula: long-range 8.3 psi pressurised turboprop; 0.50 ratio of 10,000 FC FAA Table 2 LOV and 8,827 FH / 1.77 FH/cycle = 5,000 FC (band 3,500-7,000 FC) / 76.0917 = 66 game takeoffs'),
    'bristol-type-170': ('STATED', 'measured', 'high',
               'formula: measured 9,000-landing safe-life wing-spar retirement (Australian DCA VH-TBB and ZK-AYH fatigue record) / 76.0917 = 118 game takeoffs'),
    'caravelle': ('DERIVED', 'derived', 'medium',
               'formula: shared Caravelle pressure cabin (Sud-Aviation 100,000-cycle tank test; Flight 1997 fleet avg 1.60 FH/cycle; 12,956 FH / 1.60 = 8,000 FC, band 6,500-10,500 FC) / 76.0917 = 105 game takeoffs'),
    'convair-cv880': ('ESTIMATE', 'derived', 'low',
               'formula: shared Convair narrowbody pressure fuselage; ~14,500 FH heavy overhaul / 1.32 FH/cycle = 11,000 FC (band 8,000-14,000 FC) / 76.0917 = 145 game takeoffs'),
    'convair-cv990': ('ESTIMATE', 'derived', 'low',
               'formula: shared Convair narrowbody pressure fuselage; ~14,500 FH heavy overhaul / 1.32 FH/cycle = 11,000 FC (band 8,000-14,000 FC) / 76.0917 = 145 game takeoffs'),
    'dh-91-albatross': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'dh-91-albatross-2': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'dh-comet-1': ('STATED', 'measured', 'high',
               'formula: CAP 127 Court of Inquiry measured 1,000 pressurisation-cycle structural fatigue limit / 76.0917 = 13 game takeoffs'),
    'dh-comet-4': ('ESTIMATE', 'derived', 'low',
               'formula: ARB 30,000 FH certified safe life (100,000 h tank test); all three Mk 4 variants share the same redesigned pressure cabin and stub wing (0.30 heavy-check ratio of 20,000 FC equivalent life, band 4,500-8,000 FC) / 76.0917 = 79 game takeoffs'),
    'dh-comet-4b': ('ESTIMATE', 'derived', 'low',
               'formula: ARB 30,000 FH certified safe life (100,000 h tank test); all three Mk 4 variants share the same redesigned pressure cabin and stub wing (0.30 heavy-check ratio of 20,000 FC equivalent life, band 4,500-8,000 FC) / 76.0917 = 79 game takeoffs'),
    'dh-comet-4c': ('ESTIMATE', 'derived', 'low',
               'formula: ARB 30,000 FH certified safe life (100,000 h tank test); all three Mk 4 variants share the same redesigned pressure cabin and stub wing (0.30 heavy-check ratio of 20,000 FC equivalent life, band 4,500-8,000 FC) / 76.0917 = 79 game takeoffs'),
    'dhc3-otter': ('STATED', 'measured', 'high',
               'unpressurised single-engine utility; flight-hour and calendar overhaul regime, no flight-cycle limit'),
    'dornier-do-228': ('STATED', 'measured', 'high',
               'unpressurised utility; 62,500 FC design life (Flight 1999) with flight-hour and calendar inspections, no cycle-limited major overhaul'),
    'douglas-c54': ('STATED', 'measured', 'high',
               'unpressurised; CASA AD/DC4/37 structural regime is flight-hour based, no flight-cycle limit'),
    'douglas-dc-4': ('STATED', 'measured', 'high',
               'unpressurised; CASA AD/DC4/37 structural regime is flight-hour based, no flight-cycle limit'),
    'douglas-dc-6': ('DERIVED', 'derived', 'low',
               'formula: shared 4.16 psi cabin per FAA AD 67-13-02; 4,500 FC (band 2,500-6,667 FC) / 76.0917 = 59 game takeoffs'),
    'douglas-dc-6a': ('DERIVED', 'derived', 'low',
               'formula: shared 4.16 psi cabin per FAA AD 67-13-02; 4,500 FC (band 2,500-6,667 FC) / 76.0917 = 59 game takeoffs'),
    'douglas-dc-6b': ('DERIVED', 'derived', 'low',
               'formula: shared 4.16 psi cabin per FAA AD 67-13-02; 4,500 FC (band 2,500-6,667 FC) / 76.0917 = 59 game takeoffs'),
    'douglas-dc-8-10': ('ESTIMATE', 'derived', 'medium',
               'formula: 14 CFR 121.1115 Table 1 50,000 FC default LOV (40,000 FC DSG, 56,000 FC Boeing LOV) x 0.21 ratio = 8,500 FC (band 6,500-11,000 FC) / 76.0917 = 112 game takeoffs'),
    'douglas-dc2': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'douglas-dc3': ('STATED', 'measured', 'high',
               'unpressurised; FAA AD 90-05-08 and SID L26-013 structural inspections are strictly flight-hour based, no flight-cycle limit'),
    'douglas-dc3a': ('STATED', 'measured', 'high',
               'unpressurised; FAA AD 90-05-08 and SID L26-013 structural inspections are strictly flight-hour based, no flight-cycle limit'),
    'douglas-dc7': ('DERIVED', 'derived', 'low',
               'formula: shared 5.46 psi cabin per FAA AD 67-13-02; 4,000 FC (band 2,500-6,500 FC) / 76.0917 = 53 game takeoffs'),
    'douglas-dc7c': ('DERIVED', 'derived', 'low',
               'formula: shared 5.46 psi cabin per FAA AD 67-13-02; 4,000 FC (band 2,500-6,500 FC) / 76.0917 = 53 game takeoffs'),
    'dragon-rapide': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'dragon-rapide-2': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'embraer-e-175': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 64 and Embraer MPD-4197 Rev 25 measured Bas-4 structural threshold 20,000 FC (80,000 FC DSG) / 76.0917 = 263 game takeoffs'),
    'embraer-e-190': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 64 and Embraer MPD-4197 Rev 25 measured Bas-4 structural threshold 20,000 FC (80,000 FC DSG) / 76.0917 = 263 game takeoffs'),
    'erj-145': ('STATED', 'measured', 'high',
               'formula: Aircraft Commerce Issue 61 measured C4 structural closure 16,000 FC (60,000 FC LOV) / 76.0917 = 210 game takeoffs'),
    'fairchild-metroliner': ('ESTIMATE', 'derived', 'low',
               'formula: 7.0 psi pressurised circular fuselage (US DOT/Volpe SID, 35,000 FH economic life); 0.30 heavy-check ratio (7,000 FH / 0.67 FH/cycle) = 10,500 FC (band 8,000-14,000 FC) / 76.0917 = 138 game takeoffs'),
    'fokker-f27-100': ('ESTIMATE', 'derived', 'low',
               'formula: shared Redux metal-bonded F27 structure (60,000 FC original design goal, extended to 90,000 FC across all marks); 0.275 ratio (band 12,000-22,000 FC) / 76.0917 = 217 game takeoffs'),
    'fokker-f27-200': ('ESTIMATE', 'derived', 'low',
               'formula: shared Redux metal-bonded F27 structure (60,000 FC original design goal, extended to 90,000 FC across all marks); 0.275 ratio (band 12,000-22,000 FC) / 76.0917 = 217 game takeoffs'),
    'fokker-f27-500': ('ESTIMATE', 'derived', 'low',
               'formula: shared Redux metal-bonded F27 structure (60,000 FC original design goal, extended to 90,000 FC across all marks); 0.275 ratio (band 12,000-22,000 FC) / 76.0917 = 217 game takeoffs'),
    'fokker-f27-500-2': ('ESTIMATE', 'derived', 'low',
               'formula: shared Redux metal-bonded F27 structure (60,000 FC original design goal, extended to 90,000 FC across all marks); 0.275 ratio (band 12,000-22,000 FC) / 76.0917 = 217 game takeoffs'),
    'fokker-f50': ('ESTIMATE', 'derived', 'medium',
               'formula: Fokker 50 90,000 FC max structural life x 0.27 heavy-check ratio for 8-yr / 15,710 FH major cycle (0.65 FH/FC) = 24,000 FC (band 18,000-30,000 FC) / 76.0917 = 315 game takeoffs'),
    'ford-trimotor': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'fordtrimotormail': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'handleypageo400': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'handleypageo400-2': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'handleypagew8b': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'handleypagew8b-2': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'hs-trident-1c': ('ESTIMATE', 'derived', 'low',
               'formula: 40,000-flight Hatfield water-tank test (Aircraft Engineering 1963); 0.29 ratio shared by 1C/2E airframes (band 8,000-14,000 FC) / 76.0917 = 151 game takeoffs'),
    'hs-trident-2e': ('ESTIMATE', 'derived', 'low',
               'formula: 40,000-flight Hatfield water-tank test (Aircraft Engineering 1963); 0.29 ratio shared by 1C/2E airframes (band 8,000-14,000 FC) / 76.0917 = 151 game takeoffs'),
    'hs-trident-3b': ('ESTIMATE', 'derived', 'low',
               'formula: stretched heavier Trident 3B with documented 1977 premature fatigue-crack modifications (Flight 1977); 0.25 ratio of 40,000-flight test = 10,000 FC (band 8,000-13,000 FC) / 76.0917 = 131 game takeoffs'),
    'ju-52': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'junkers-f13': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'junkers-w34': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'king-air-200': ('STATED', 'measured', 'medium',
               'formula: CASA AD/BEECH 200/67 Amdt 6 mandated 10,000 FC rear pressure bulkhead structural inspection threshold / 76.0917 = 131 game takeoffs'),
    'lockheed-10-electra': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'lockheed-electra-l188': ('DERIVED', 'derived', 'medium',
               'formula: 14 CFR 121.1115 Table 1 LOV 26,600 FC x 0.34 heavy-check ratio (11,000 FH / 1.22 FH/cycle) = 9,000 FC (band 7,000-11,000 FC) / 76.0917 = 118 game takeoffs'),
    'lockheed-electra-l188-c': ('DERIVED', 'derived', 'medium',
               'formula: 14 CFR 121.1115 Table 1 LOV 26,600 FC x 0.34 heavy-check ratio (11,000 FH / 1.22 FH/cycle) = 9,000 FC (band 7,000-11,000 FC) / 76.0917 = 118 game takeoffs'),
    'lockheed-l049-constellation': ('DERIVED', 'derived', 'low',
               'formula: lower 4.1 psi early Constellation cabin; 4,200 FC (band 2,500-6,500 FC) / 76.0917 = 55 game takeoffs'),
    'lockheed-l1049-c-super-constellation': ('DERIVED', 'derived', 'low',
               'formula: shared 5.5 psi stretched Super Constellation / Starliner pressure cabin; 3,900 FC (band 2,500-6,500 FC) / 76.0917 = 51 game takeoffs'),
    'lockheed-l1049-g-super-constellation': ('DERIVED', 'derived', 'low',
               'formula: shared 5.5 psi stretched Super Constellation / Starliner pressure cabin; 3,900 FC (band 2,500-6,500 FC) / 76.0917 = 51 game takeoffs'),
    'lockheed-l1649-starliner': ('DERIVED', 'derived', 'low',
               'formula: shared 5.5 psi stretched Super Constellation / Starliner pressure cabin; 3,900 FC (band 2,500-6,500 FC) / 76.0917 = 51 game takeoffs'),
    'lockheed-orion': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'lockheed-vega': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'lockheed-vega-2': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'mailmonoplane': ('STATED', 'measured', 'high',
               'unpressurised pre-1945 aircraft; calendar and flight-hour structural regime, no flight-cycle overhaul limit'),
    'super-caravelle': ('DERIVED', 'derived', 'medium',
               'formula: shared Caravelle pressure cabin (Sud-Aviation 100,000-cycle tank test; Flight 1997 fleet avg 1.60 FH/cycle; 12,956 FH / 1.60 = 8,000 FC, band 6,500-10,500 FC) / 76.0917 = 105 game takeoffs'),
    'tristar-1': ('DERIVED', 'derived', 'medium',
               'formula: 14 CFR 121.1115 Table 1 shared 36,000 FC LOV across all L-1011 series; 4C/D = 4 x 2,500 FC C-check cycle limb (0.28 ratio of LOV, band 8,000-12,000 FC) / 76.0917 = 131 game takeoffs'),
    'tristar-200': ('DERIVED', 'derived', 'medium',
               'formula: 14 CFR 121.1115 Table 1 shared 36,000 FC LOV across all L-1011 series; 4C/D = 4 x 2,500 FC C-check cycle limb (0.28 ratio of LOV, band 8,000-12,000 FC) / 76.0917 = 131 game takeoffs'),
    'tristar-500': ('DERIVED', 'derived', 'medium',
               'formula: 14 CFR 121.1115 Table 1 shared 36,000 FC LOV across all L-1011 series; 4C/D = 4 x 2,500 FC C-check cycle limb (0.28 ratio of LOV, band 8,000-12,000 FC) / 76.0917 = 131 game takeoffs'),
    'twin-otter-300': ('STATED', 'measured', 'high',
               'unpressurised utility; 50,000 FC design life (Flight 1999) with flight-hour and 5-year corrosion inspections, no cycle-limited major overhaul'),
    'vickers-super-vc10': ('ESTIMATE', 'derived', 'low',
               'formula: shared 1964 integrally machined VC10 pressure fuselage designed for hot-and-high multi-stop routes (band 5,000-8,500 FC, ~15,000 FH / 2.3 FH/cycle) / 76.0917 = 85 game takeoffs'),
    'vickers-vanguard-952': ('ESTIMATE', 'derived', 'low',
               'formula: shared Vanguard integrally machined fuselage (VC10/One-Eleven lineage); ~10,800 FH / 1.14 FH/cycle = 9,500 FC (band 7,500-12,500 FC) / 76.0917 = 125 game takeoffs'),
    'vickers-vanguard-953': ('ESTIMATE', 'derived', 'low',
               'formula: shared Vanguard integrally machined fuselage (VC10/One-Eleven lineage); ~10,800 FH / 1.14 FH/cycle = 9,500 FC (band 7,500-12,500 FC) / 76.0917 = 125 game takeoffs'),
    'vickers-vc10': ('ESTIMATE', 'derived', 'low',
               'formula: shared 1964 integrally machined VC10 pressure fuselage designed for hot-and-high multi-stop routes (band 5,000-8,500 FC, ~15,000 FH / 2.3 FH/cycle) / 76.0917 = 85 game takeoffs'),
    'vickers-vc1b-viking': ('STATED', 'measured', 'high',
               'unpressurised postwar twin; flight-hour and calendar overhaul regime, no flight-cycle limit'),
    'vickers-vc2-viscount-757': ('STATED', 'measured', 'high',
               'formula: measured 7,000-flight DTD 363 inner wing main-spar lower-boom safe-life renewal (ATSB 196800001) / 76.0917 = 92 game takeoffs'),
    'vickers-vc2-viscount-802': ('STATED', 'measured', 'medium',
               'formula: measured 7,000-flight DTD 363 inner wing main-spar lower-boom safe-life renewal (ATSB 196800001) / 76.0917 = 92 game takeoffs'),
    'zeppelin-lz-129': ('STATED', 'measured', 'high',
               'rigid airship; calendar envelope and gas-cell overhaul only, no flight-cycle structural limit'),
    'zeppelin-lz10': ('STATED', 'measured', 'high',
               'rigid airship; calendar envelope and gas-cell overhaul only, no flight-cycle structural limit'),
    'zeppelin-lz10-2': ('STATED', 'measured', 'high',
               'rigid airship; calendar envelope and gas-cell overhaul only, no flight-cycle structural limit'),
    'zeppelin-lz127': ('STATED', 'measured', 'high',
               'rigid airship; calendar envelope and gas-cell overhaul only, no flight-cycle structural limit'),
    'zeppelin-lz6': ('STATED', 'measured', 'high',
               'rigid airship; calendar envelope and gas-cell overhaul only, no flight-cycle structural limit'),
}

# --------------------------------------------------------------------- load
all_v = [d for d in vf.vehicles(NEW) if not d['dat_file'].startswith('livery-trains/')]
live_by_name = {d['name']: d for d in all_v}

# The scope is the object set of the committed 2026-12-14 pass. The anchor puts that pass's
# values on the live sections of the scope, so nothing this run reads from a section can be
# its own output once the targets are applied.
ANCHOR_FIELDS = ('max_distance_between_overhauls', 'max_months_between_overhauls',
                 'max_takeoffs', 'overhauls_before_max_cost', 'overhaul_month_tenths',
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
if len(anchor_names) != 437:
    raise SystemExit('expected 437 objects in the 2026-12-14 target set, found %d'
                     % len(anchor_names))
water_live = {d['name']: d for d in all_v if d['dat_file'].startswith('boats/')}
horse_names = {'BoatHorsesSingle', 'BoatHorsesFly'}
water = {n: d for n, d in water_live.items()
         if n in anchor_names and float(d.get('cost') or 0) > 0 and n not in horse_names}
air = {d['name']: d for d in all_v
       if d['dat_file'].startswith('air/') and d['name'] in anchor_names}
if len(water) != 206 or len(air) != 231:
    raise SystemExit('scope changed: water=%d air=%d' % (len(water), len(air)))

registry = vf.read_registry(REGISTRY)
by_name = {r['base_name']: r for r in registry}
for name in list(water) + list(air):
    if name not in by_name:
        raise SystemExit('unregistered live section: ' + name)

prior = defaultdict(dict)
with WATER_PRIOR.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        prior[row['base_name']][row['field']] = row

water_base = defaultdict(dict)
with WATER_BASE.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        water_base[row['base_name']][row['field']] = row['value']

air_base = defaultdict(dict)
with AIR_BASE.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        air_base[row['base_name']][row['field']] = row['value']


def prior_class(name):
    for f in ('fixed_cost', 'runningcost', 'cost'):
        row = prior.get(name, {}).get(f)
        if row and row.get('class'):
            return row['class']
    return ''


rows: list[dict] = []
seen: set[tuple[str, str, str]] = set()
values: dict[str, dict[str, int]] = {}
class_of: dict[str, str] = {}
member_of: dict[str, list[str]] = {'water': [], 'air': []}
air_family_of: dict[str, str] = {}


def emit(name, field, value, *, grade, basis, conversion, comment, klass, source,
         anchor='mid-life', anchor_years='', method='derived', confidence='low', share='0'):
    d = water_live[name] if name in water else air[name]
    key = (d['dat_file'], name, field)
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    seen.add(key)
    rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle', 'field': field,
        'value': str(value), 'grade': grade, 'basis': basis, 'source': source,
        'conversion': conversion, 'method': method, 'confidence': confidence,
        'anchor': anchor, 'anchor_years': anchor_years, 'comment': comment,
        'class': klass, 'class_scope': 'all live fits of the physical asset',
        'class_share': share, 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': klass,
    })


def emit_profile(name, source, klass, share):
    """Write the overhaul fields of a precomputed profile to one section."""
    v = values[name]
    for field, value in v.items():
        basis = profile_basis[name][field]
        grade = 'ESTIMATE' if klass not in ('classed water',) else 'DERIVED'
        method, confidence = 'derived', 'low'
        if field == 'max_distance_between_overhauls':
            conversion = CONV_KM
        elif field == 'max_months_between_overhauls':
            conversion = CONV_MONTHS
        elif field == 'max_takeoffs':
            conversion = CONV_ZERO_TAKEOFFS if value == 0 else CONV_TAKEOFFS
        elif 'overhaul_cost' in field:
            conversion = CONV_COST
        elif field == 'overhauls_before_max_cost':
            conversion = CONV_COUNT
        else:
            conversion = CONV_TENTHS
        if field == 'max_takeoffs':
            grade, method, confidence, basis = AIR_CYCLE_META[air_family_of[name]]
        emit(name, field, value, grade=grade, basis=basis, conversion=conversion,
             method=method, confidence=confidence,
             comment=profile_comment[name], klass=klass, source=source,
             anchor_years=profile_years[name], share=share)


profile_basis: dict[str, dict[str, str]] = {}
profile_comment: dict[str, str] = {}
profile_years: dict[str, str] = {}

# ------------------------------------------------------------------- water
ANNUAL_MDBO = {591, 1051, 1117, 1183, 1656, 2024}
WOODEN_DEEP_SAIL = {'blackwallfrigatehull', 'brighull', 'clipperhull',
                    'eastindiamanhull', 'schoonerhull'}
STEEL_INLAND_MARKERS = ('steel', 'dieselbarge', 'dieselnarrowboat', 'steamnarrowboat')
COMPOSITE_INLAND_MARKERS = ('composite', 'lightweight', 'semi')

# class key -> (base years, band lo, band hi, hash amplitude, obm, omt by power)
WATER_SPEC = {
    'classed deep-sea': (4, 4, 5, 0.0, 3, 12),
    'classed coastal': (4, 4, 5, 0.0, 3, 10),
    'classed ferry': (4, 4, 5, 0.0, 3, 10),
    'deep-sea wooden sail': (6, 5, 7, 0.10, 2, 8),
    'deep-sea iron sail': (4, 4, 4, 0.0, 2, 8),
    'inshore and fishing sail': (5, 4, 6, 0.10, 2, 5),
    'inland wooden motor': (4, 3.5, 4.5, 0.08, 3, 6),
    'inland steel motor': (4.5, 4, 5.5, 0.08, 3, 6),
    'inland wooden unpowered': (4, 3.5, 4.5, 0.08, 3, 5),
    'inland steel unpowered': (4.5, 4, 5.5, 0.08, 3, 5),
    'SR.N4 hovercraft': (9, 9, 9, 0.0, 2, 12),
    'modern hovercraft': (5, 4, 6, 0.08, 2, 10),
    'rowed skiff': (5, 5, 5, 0.0, 2, 2),
    'towpath tractor': (4, 4, 4, 0.0, 3, 4),
}


def water_key(name):
    fam = by_name[name]['family'].lower()
    klass = prior_class(name)
    if name == 'TowpathTractor':
        return 'towpath tractor'
    if klass == 'rowed skiff':
        return 'rowed skiff'
    if klass == 'deep-sea sailing hull':
        return 'deep-sea iron sail' if 'windjammer' in fam else 'deep-sea wooden sail'
    if klass == 'sailing inshore and fishing craft':
        return 'inshore and fishing sail'
    if klass == 'hovercraft':
        return 'SR.N4 hovercraft' if 'sr-n4' in fam else 'modern hovercraft'
    if klass == 'inland motor canal craft':
        if any(s in fam for s in STEEL_INLAND_MARKERS) and not any(
                s in fam for s in COMPOSITE_INLAND_MARKERS):
            return 'inland steel motor'
        return 'inland wooden motor'
    if klass == 'unpowered canal craft':
        if 'steel' in fam:
            return 'inland steel unpowered'
        return 'inland wooden unpowered'
    if klass == 'deep-sea cargo or passenger liner':
        return 'classed deep-sea'
    if klass == 'powered coastal steamer, coaster or tug':
        return 'classed coastal'
    if klass == 'diesel ferry, Ro-Pax or fast craft':
        return 'classed ferry'
    raise SystemExit('no water overhaul class for %s (%r)' % (name, klass))


water_families: dict[str, list[str]] = defaultdict(list)
for name in sorted(water):
    water_families[by_name[name]['family']].append(name)
for fam in water_families:
    water_families[fam].sort()

# Name-evident variants of one design share one residual. `water_variant[name]` is the
# whole group, alphabetically ordered; a multi-member group is seeded with the registry
# family the 2026-12-14 generator already uses for its first member, and every other object
# keeps its own registry family.
water_variant = name_variant_groups(sorted(water), 'water')
water_resid_seed = {name: by_name[water_variant[name][0]]['family']
                    if len(water_variant[name]) > 1 else by_name[name]['family']
                    for name in water_variant}
water_variant_groups = sorted({water_variant[name] for name in water_variant
                               if len(water_variant[name]) > 1},
                              key=lambda group: group[0].lower())
water_residual_applied: dict[str, bool] = {}

# One representative per hull defines its class, speed and reference distance.
water_rep = {fam: names[0] for fam, names in water_families.items()}
water_class = {fam: water_key(rep) for fam, rep in water_rep.items()}
class_speed = defaultdict(list)
for fam, rep in water_rep.items():
    class_speed[water_class[fam]].append(float(water[rep].get('speed') or 0))
class_median = {k: sorted(v)[len(v) // 2] for k, v in class_speed.items()}

for fam, names in sorted(water_families.items()):
    rep = water_rep[fam]
    key = water_class[fam]
    base_years, band_lo, band_hi, amp, obm, omt = WATER_SPEC[key]
    intro = int(float(water[rep].get('intro_year') or 0))
    wb = water_base.get(rep, {})
    mdbo_live = int(float(wb.get('max_distance_between_overhauls') or water[rep].get('max_distance_between_overhauls') or 0))
    old_years = 1 if mdbo_live in ANNUAL_MDBO else 5
    ref_km = mdbo_live * float(KM_FACTOR) / old_years
    seeds = {water_resid_seed[n] for n in names}
    if len(seeds) != 1:
        raise SystemExit('water family %s holds sections of more than one design: %s'
                         % (fam, sorted(seeds)))
    resid_seed = seeds.pop()
    # Two classes carry no residual at all: their calendar is the class point and their
    # distance is a fixed class constant.
    fixed_distance = key in ('rowed skiff', 'towpath tractor')
    residual = amp > 0 or not fixed_distance
    u = fnv1a_u(resid_seed)
    if amp:
        years = clamp(base_years * (1.0 + amp * u), band_lo, band_hi)
    else:
        years = base_years
    if key.startswith('classed'):
        years = 4 if intro < 2005 else 5
    months = rnd(years * 12)
    if key == 'rowed skiff':
        mdbo = 230
    elif key == 'towpath tractor':
        mdbo = 4205
    else:
        speed = float(water[rep].get('speed') or 0)
        median = class_median[key] or 1.0
        speed_factor = clamp((speed / median) ** 0.60, 0.75, 1.35)
        distance_factor = 1.0 + 0.06 * u
        mdbo = rnd(Decimal(str(years * ref_km * speed_factor * distance_factor)) / KM_FACTOR)
    omt = 4 if key == 'towpath tractor' else omt
    cost = int(float(water[rep].get('cost') or 0))
    old_init = int(float(wb.get('initial_overhaul_cost') or water[rep].get('initial_overhaul_cost') or 0))
    old_max = int(float(wb.get('max_overhaul_cost') or water[rep].get('max_overhaul_cost') or 0))
    old_mean = (old_init + old_max) / 2.0
    new_mean = old_mean * years / old_years
    if key == 'towpath tractor':
        n_init, n_max = rnd(Decimal('0.06') * cost), rnd(Decimal('0.18') * cost)
    else:
        n_init = rnd(Decimal('0.50') * Decimal(str(new_mean)))
        n_max = rnd(Decimal('1.50') * Decimal(str(new_mean)))
        cap = rnd(Decimal('0.30') * cost)
        if n_max > cap:
            n_max = cap
            n_init = min(n_init, n_max)
    n_init = max(1, min(n_init, n_max))
    cost_basis = (
        'formula: annual provision conserved; old mean %d raw over %d years = %.3f raw/year; '
        'new mean %.3f raw over %.3f years; water ladder init = 0.50 x mean, max = 1.50 x '
        'mean, capped at 0.30 x %d raw capital%s'
        % (old_mean, old_years, old_mean / old_years, new_mean, years, cost,
           '; towpath tractor uses the stated 3%/yr x 4 yr = 12% mean instead'
           if key == 'towpath tractor' else ''))
    if residual:
        interval_basis = (
            'formula: %s class point %.2f years (band %.2f-%.2f, seeded amplitude %.2f); '
            'family hash FNV1a_u(%s)=%.4f; classed calendar is the statutory Lloyd\'s '
            'special survey; reference %d historical km a year; speed/median factor '
            'clamped [0.75,1.35] and family distance factor 1+0.06*hash = %.4f give %d '
            'game km; %d months, %d rungs, %d tenths'
            % (key, base_years, band_lo, band_hi, amp, resid_seed, u, round(ref_km),
               distance_factor, mdbo, months, obm, omt))
    else:
        interval_basis = (
            'formula: %s class point %.2f years (band %.2f-%.2f); the calendar is the class '
            'point and the distance is the fixed class distance of %d game km, so no '
            'residual factor is applied; reference %d historical km a year; %d months, '
            '%d rungs, %d tenths'
            % (key, base_years, band_lo, band_hi, mdbo, round(ref_km), months, obm, omt))
    water_residual_applied[fam] = residual
    for name in names:
        class_of[name] = key
        values[name] = dict(max_distance_between_overhauls=mdbo,
                            max_months_between_overhauls=months,
                            overhauls_before_max_cost=obm, overhaul_month_tenths=omt,
                            initial_overhaul_cost=n_init, max_overhaul_cost=n_max)
        profile_basis[name] = {f: (cost_basis if 'overhaul_cost' in f else interval_basis)
                               for f in values[name]}
        profile_comment[name] = ('%s: %d game km, %d months, %.2f years, %d/%d raw events'
                                 % (key, mdbo, months, years, n_init, n_max))
        profile_years[name] = '%.2f-year survey' % years
        member_of['water'].append(name)

for name in member_of['water']:
    emit_profile(name, WATER_SOURCE, class_of[name],
                 str(round(min(25.0, 100.0 / len(water)) * 2, 2)))

# --------------------------------------------------------------------- air
MEASURED_PREFIXES = (
    'airbus-a', 'boeing-737', 'atr-', 'boeing-747', 'boeing-787',
    'erj-145', 'bae-146', 'dh-comet-1', 'aerospatiale-bac-concorde',
)
AIR_BAND = {
    'airship': (2, 4), 'pre-1945 light/medium': (1.5, 3),
    '1930s-40s piston airliner': (5, 6), 'postwar large piston': (4, 6),
    'light piston': (3, 5), '1950s turboprop': (4, 6),
    'modern regional turboprop': (8, 12), 'light commuter turboprop': (3, 5),
    'first-generation jet': (4, 6), 'early narrowbody jet': (4, 6),
    'early widebody': (6, 8), 'four-engine widebody': (6, 8),
    'modern narrowbody': (7, 12), 'regional jet': (8, 12),
    'modern widebody': (10, 12), 'supersonic': (12, 18),
    'Comet 1 measured': (1, 1),
}
AIR_OBM4 = {
    'first-generation jet', 'early narrowbody jet', 'early widebody',
    'four-engine widebody', 'modern narrowbody', 'modern widebody',
    'regional jet', 'modern regional turboprop',
}

air_families: dict[str, list[str]] = defaultdict(list)
for name in sorted(air):
    fam = FAMILY_MERGES.get(by_name[name]['family'], by_name[name]['family'])
    air_families[fam].append(name)
for fam in air_families:
    air_families[fam].sort()

# Name-evident variants of one design share one residual. `air_variant[name]` is the whole
# group, alphabetically ordered; a multi-member group is seeded with the merged registry
# family the 2026-12-14 generator already uses for its first member, and every other object
# keeps its own.
air_variant = name_variant_groups(sorted(air), 'air')


def air_own_seed(name: str) -> str:
    fam = by_name[name]['family']
    return FAMILY_MERGES.get(fam, fam)


air_resid_seed = {name: air_own_seed(air_variant[name][0])
                  if len(air_variant[name]) > 1 else air_own_seed(name)
                  for name in air_variant}
air_variant_groups = sorted({air_variant[name] for name in air_variant
                             if len(air_variant[name]) > 1},
                            key=lambda group: group[0].lower())
residual_applied: dict[str, bool] = {}

for fam, names in sorted(air_families.items()):
    prop = AIR_PROPOSAL.get(fam)
    if prop is None:
        # A proposal row named after an alias is folded into its merged key.
        alias = [row for pf, row in AIR_PROPOSAL.items()
                 if FAMILY_MERGES.get(pf, pf) == fam]
        if not alias:
            raise SystemExit('no heavy-check proposal for ' + fam)
        prop = alias[0]
    klass_p, d_yr, years0, months0, toff, omt0, mdbo0, intro = prop
    d_yr = float(d_yr)
    years0 = float(years0)
    hist_toff = int(toff)
    toff = max(1, rnd(Decimal(str(hist_toff)) / KM_FACTOR)) if hist_toff > 0 else 0
    omt = int(omt0)
    mdbo0 = int(mdbo0)
    seeds = {air_resid_seed[n] for n in names}
    if len(seeds) != 1:
        raise SystemExit('air family %s holds sections of more than one design: %s'
                         % (fam, sorted(seeds)))
    resid_seed = seeds.pop()
    measured = fam.startswith(MEASURED_PREFIXES)
    if fam not in AIR_CYCLE_META:
        raise SystemExit('no flight-cycle evidence row for: ' + fam)
    cycle_grade = AIR_CYCLE_META[fam][0]
    # A family whose flight-cycle evidence is STATED or DERIVED keeps its proposal point
    # exactly, as a measured family does.
    residual = not measured and cycle_grade not in ('STATED', 'DERIVED')
    u = fnv1a_u(resid_seed)
    lo, hi = AIR_BAND[klass_p]
    if fam == 'aerospatiale-bac-concorde':
        omt = 45  # the measured D check grounds the aircraft for 4.5 months
    if fam == 'dh-comet-1':
        years, months, mdbo, obm = 1.0, 12, 22836, 1
    elif measured:
        years, months, mdbo = years0, int(months0), mdbo0
        obm = 1 if fam == 'dh-comet-1' else (4 if klass_p in AIR_OBM4 else 3)
    else:
        factor = 1.0 + 0.05 * u if residual else 1.0
        years = clamp(years0 * factor, lo, hi)
        months = rnd(years * 12)
        mdbo = rnd(Decimal(str(years * d_yr)) / KM_FACTOR)
        obm = 4 if klass_p in AIR_OBM4 else 3
    rep = names[0]
    d = air[rep]
    ab = air_base.get(rep, {})
    if fam == 'aero-commander-680':
        # New 1955 Model 680 Super: Class 2 DMC 1576.7722 GBP1900/yr x 0.15 reserve x 2018.617 = 477434.23 raw/yr
        ab = {'initial_overhaul_cost': '477434', 'max_overhaul_cost': '1432303', 'max_months_between_overhauls': '24'}
    elif fam == 'aero-commander-681':
        # Separated 1969 Model 681 Hawk Commander: Class 4a DMC 2834.2012 GBP1900/yr x 0.15 reserve x 2018.617 = 858176.29 raw/yr
        ab = {'initial_overhaul_cost': '1287264', 'max_overhaul_cost': '3861793', 'max_months_between_overhauls': '36'}
    cost = int(float(d.get('cost') or 0))
    old_init = int(float(ab.get('initial_overhaul_cost') or d.get('initial_overhaul_cost') or 0))
    old_max = int(float(ab.get('max_overhaul_cost') or d.get('max_overhaul_cost') or 0))
    old_mean = (old_init + old_max) / 2.0
    old_months = int(float(ab.get('max_months_between_overhauls') or d.get('max_months_between_overhauls') or 0))
    old_years = old_months / 12.0 if old_months else 0.0
    if not old_years:
        old_years = int(float(ab.get('max_distance_between_overhauls') or d.get('max_distance_between_overhauls') or 0)) \
            * float(KM_FACTOR) / d_yr
    resb = old_mean / old_years
    new_mean = resb * years
    if fam == 'dh-comet-1':
        n_init = n_max = rnd(Decimal('0.67') * cost)
    else:
        ratio = old_init / old_max if old_max else 0.5
        n_init = rnd(2 * new_mean * ratio / (1 + ratio))
        n_max = rnd(2 * new_mean / (1 + ratio))
        cap = rnd(Decimal('0.35') * cost)
        if n_max > cap:
            n_max = cap
            n_init = min(n_init, rnd(Decimal(str(n_max)) * Decimal(str(ratio))))
    n_init = max(1, min(n_init, n_max))
    cost_basis = (
        'formula: annual reserve resB = old mean %d raw / %.3f years = %.3f raw/year; '
        'new mean = resB x %.3f years = %.3f raw; existing init/max ratio preserved; '
        'cap 0.35 x %d raw capital%s'
        % (old_mean, old_years, resb, years, new_mean, cost,
           '; Comet 1 is the stated 67%-of-capital flat-event exception'
           if fam == 'dh-comet-1' else ''))
    interval_tail = ('%d months, %d game km, %d historical structural cycles / 76.0917 = '
                     '%d game takeoffs, %d rungs, %d tenths'
                     % (months, mdbo, hist_toff, toff, obm, omt))
    if residual:
        interval_basis = (
            'formula: heavy-check proposal for %s (%s) point %.2f years varied inside the '
            '%.1f-%.1f year band by 1+0.05*hash; family hash FNV1a_u(%s)=%.4f, residual '
            'factor 1+0.05*hash = %.4f; ' % (fam, klass_p, years0, lo, hi, resid_seed, u,
                                             factor) + interval_tail)
    elif measured:
        interval_basis = (
            'formula: heavy-check proposal for %s (%s) point %.2f years (measured point '
            'retained); the proposal point is kept exactly, so no residual factor is '
            'applied; ' % (fam, klass_p, years0) + interval_tail)
    else:
        interval_basis = (
            'formula: heavy-check proposal for %s (%s) point %.2f years; the flight-cycle '
            'evidence of this family is graded %s, so the proposal point is kept exactly '
            'and no residual factor is applied; ' % (fam, klass_p, years0, cycle_grade)
            + interval_tail)
    residual_applied[fam] = residual
    for name in names:
        class_of[name] = klass_p
        air_family_of[name] = fam
        values[name] = dict(max_distance_between_overhauls=mdbo,
                            max_months_between_overhauls=months,
                            max_takeoffs=toff,
                            overhauls_before_max_cost=obm, overhaul_month_tenths=omt,
                            initial_overhaul_cost=n_init, max_overhaul_cost=n_max)
        profile_basis[name] = {f: (cost_basis if 'overhaul_cost' in f else interval_basis)
                               for f in values[name]}
        profile_comment[name] = ('%s: %d game km, %d months, %d takeoffs, %d rungs, '
                                 '%d tenths, %d/%d raw events'
                                 % (fam, mdbo, months, toff, obm, omt, n_init, n_max))
        profile_years[name] = '%.2f-year heavy check' % years
        member_of['air'].append(name)

for name in member_of['air']:
    emit_profile(name, AIR_SOURCE, class_of[name], '10')

# ------------------------------------------------------------------ assertions
missing_meta = [n for n in member_of['air'] if air_family_of[n] not in AIR_CYCLE_META]
if missing_meta:
    raise SystemExit('no flight-cycle evidence row for: ' + ', '.join(missing_meta))
if len(member_of['air']) != 231:
    raise SystemExit('air section count changed: %d' % len(member_of['air']))
positive_toff = [n for n in member_of['air'] if values[n]['max_takeoffs'] > 0]
zero_toff = [n for n in member_of['air'] if values[n]['max_takeoffs'] == 0]
if len(positive_toff) != 182 or len(zero_toff) != 49:
    raise SystemExit('air takeoff split changed: %d positive, %d zero'
                     % (len(positive_toff), len(zero_toff)))
distinct_toff = len({values[n]['max_takeoffs'] for n in positive_toff})
if distinct_toff < 22:
    raise SystemExit('too few distinct positive takeoff values: %d' % distinct_toff)
for banned in ('3500', '329'):
    hits = [r['base_name'] for r in rows
            if r['field'] == 'max_takeoffs' and r['value'] == banned]
    if hits:
        raise SystemExit('%s-cycle takeoff row remains: %s' % (banned, ', '.join(hits)))
for group in ('water', 'air'):
    for name in member_of[group]:
        v = values[name]
        cost = int(float((water_live[name] if group == 'water' else air[name]).get('cost') or 0))
        if v['max_overhaul_cost'] < v['initial_overhaul_cost']:
            raise SystemExit('inverted overhaul cost for ' + name)
        if v['max_distance_between_overhauls'] <= 0 or v['max_months_between_overhauls'] <= 0:
            raise SystemExit('non-positive overhaul interval for ' + name)
        if v['overhauls_before_max_cost'] < 1 and v['max_overhaul_cost'] > v['initial_overhaul_cost']:
            raise SystemExit('escalation ladder disabled for ' + name)

with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    w.writerows(rows)

before_w = Counter((water[n].get('max_distance_between_overhauls') or '').strip()
                   for n in member_of['water'])
after_w = Counter(str(values[n]['max_distance_between_overhauls']) for n in member_of['water'])
before_a = Counter((air[n].get('max_distance_between_overhauls') or '').strip()
                   for n in member_of['air'])
after_a = Counter(str(values[n]['max_distance_between_overhauls']) for n in member_of['air'])
print('wrote %d rows for %d sections (%d water, %d air) to %s'
      % (len(rows), len(member_of['water']) + len(member_of['air']),
         len(member_of['water']), len(member_of['air']), OUT.relative_to(NEW)))
print('anchored %d applied values from %s' % (anchor_rows, ANCHOR_CSV.name))
print('water classes: ' + ', '.join('%s=%d' % kv for kv in
      sorted(Counter(class_of[n] for n in member_of['water']).items())))
print('air families: %d; air classes: %d'
      % (len(air_families), len(set(class_of[n] for n in member_of['air']))))
w_reseeded = [group for group in water_variant_groups
              if any(by_name[n]['family'] != water_resid_seed[n] for n in group)]
a_reseeded = [group for group in air_variant_groups
              if any(air_own_seed(n) != air_resid_seed[n] for n in group)]
print('water name-evident variant groups: %d (%d objects); %d reseeded to their first '
      "member's registry family"
      % (len(water_variant_groups), sum(len(g) for g in water_variant_groups), len(w_reseeded)))
for group in w_reseeded:
    print('  %s -> seed %s' % (', '.join(group), water_resid_seed[group[0]]))
print('air name-evident variant groups: %d (%d objects); %d reseeded to their first '
      "member's family" % (len(air_variant_groups), sum(len(g) for g in air_variant_groups),
                           len(a_reseeded)))
for group in a_reseeded:
    print('  %s -> seed %s' % (', '.join(group), air_resid_seed[group[0]]))
print('water hulls with no residual: %d (%d objects)'
      % (sum(1 for v in water_residual_applied.values() if not v),
         sum(len(names) for fam, names in water_families.items()
             if not water_residual_applied[fam])))
print('air families with no residual (measured prefix, or STATED or DERIVED flight-cycle '
      'evidence): %d (%d objects)'
      % (sum(1 for v in residual_applied.values() if not v),
         sum(len(names) for fam, names in air_families.items() if not residual_applied[fam])))
moved_interval = sorted(
    n for n in values
    if values[n]['max_distance_between_overhauls'] != int(float(
        (water_live[n] if n in water else air[n]).get('max_distance_between_overhauls') or 0))
    or values[n]['max_months_between_overhauls'] != int(float(
        (water_live[n] if n in water else air[n]).get('max_months_between_overhauls') or 0)))
print('objects whose distance or months change from the anchored 2026-12-14 value: %d'
      % len(moved_interval))
print('water distinct mdbo: %d before -> %d after'
      % (len(before_w), len(after_w)))
print('air distinct mdbo: %d before -> %d after'
      % (len(before_a), len(after_a)))
print('air 3500-cycle sections before: %d; after: %d'
      % (sum(1 for n in air if (air[n].get('max_takeoffs') or '').strip() == '3500'), 0))
for name in ('MerseyFerry', 'TowpathTractor', 'skiff-wherry-passenger',
             'SR-N4-Mountbatten-Mk1', 'boeing-727-200', 'boeing-737-200',
             'dh-comet-1', 'aerospatiale-bac-concorde'):
    if name in values:
        print('check %-26s %s -> %s' % (name,
              {f: (water_live[name] if name in water else air[name]).get(f) or '0'
               for f in ('max_distance_between_overhauls', 'max_months_between_overhauls',
                         'max_takeoffs')},
              {f: values[name].get(f, '-') for f in ('max_distance_between_overhauls',
                                                    'max_months_between_overhauls',
                                                    'max_takeoffs')}))
