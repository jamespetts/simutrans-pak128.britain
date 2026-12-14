# -*- coding: utf-8 -*-
"""Generate the 2026-12-14 major-overhaul targets for road vehicles and bio objects.

Scope (the live tree loaded with ``vehicle_families.vehicles(NEW)``, excluding
``livery-trains/``): every section in ``New/bus/``, plus the 17 horses outside
``bus/`` (6 rail, 6 tram, 3 narrow-gauge, 2 boat). Together with the 18 road
horses in ``bus/`` this covers all 35 horses. Zero-cost consist parts receive no
rows, because a zero-price section must never trigger a paid overhaul.

The script writes ``overhaul-road-bio-targets-2026-12-14.csv``. It changes no
``.dat`` file, no shared CSV and no document.

Model
-----
``max_distance_between_overhauls`` is a game-kilometre field: a historical
distance divided by 76.0917. ``max_months_between_overhauls`` is the calendar
trigger, which is the primary trigger for road classes. Every road class takes
its researched class point (research-road-overhauls.md section 8.1), adjusted
by an in-class sub-duty factor, a qualitative reliability factor 1/sqrt(m) from
``vehicle-adjustments.csv``, and a deterministic seeded factor keyed on the
physical chassis stem from ``vehicle-families.csv``. The result is clamped
strictly inside the class band. The steam-wagon and horse-drawn classes use the
orchestrator's revised points. Horses take a breed-and-duty working life and
an event equal to the purchase price; three human-powered objects take fixed
points.

Overhaul cost is conserved: when the interval changes, the mean event is
rescaled by new_years/old_years and the existing initial/max ratio is kept,
with a ceiling of 0.40 times the raw capital. The special-body trailer floor
of ``validate_vehicle_families.py`` is enforced after the general bodies have
been priced.

Usage:
    py -3 New/ai/cost-balancing/build_overhaul_road_bio_2026-12-14.py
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

OUT = CB / 'overhaul-road-bio-targets-2026-12-14.csv'
REGISTRY = CB / 'vehicle-families.csv'
ADJUST = CB / 'vehicle-adjustments.csv'

KM_FACTOR = Decimal('76.0917')
STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-13'
APPROVED_DATE = '2026-12-14'
SHEET = 'overhaul-road-bio-2026-12-14'
SOURCE = ('New/ai/cost-balancing/research-road-overhauls.md sections 7-10; '
          'New/ai/cost-balancing/overhaul-redesign-pass-2026-12-14.md')
HORSE_SOURCE = (SOURCE + '; forum snippets #116/#186/#190 on horse renewal')

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

CONV_KM = 'historical km / 76.0917 = game overhaul-distance field (game km)'
CONV_MONTHS = 'direct: whole calendar game months'
CONV_COST = 'annual provision conserved: mean event x new_years / old_years = raw overhaul cost'
CONV_COUNT = 'direct: number of rungs in the overhaul escalation ladder'
CONV_TENTHS = 'direct: tenths of a game month of heavy-works layover'


def rnd(x) -> int:
    """Half-up round to an integer, matching dat_pass.parse_number."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def clamp(x, lo, hi):
    return max(lo, min(hi, x))


def fnv1a_u(key: str) -> float:
    """Deterministic FNV-1a 32-bit hash mapped uniformly to [-1, +1]."""
    h = 2166136261
    for b in key.lower().encode('ascii', 'replace'):
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return ((h % 2001) - 1000) / 1000.0


# The class membership is transcribed from research-road-overhauls.md section
# 12. A stem is the vehicle-families.csv family with a trailing -<number>
# removed, so every cargo and body variant of one chassis shares one value.
# Four live families spell "panther" twice; they are aliased to their class.
CLASS_STEMS = {
    'R01': (
        'heavyroadlocomotive',
        'lightroadlocomotive',
    ),
    'R02': (
        'fodencompound',
        'fodencompoundtanker',
        'leyland-class-b',
        'leyland-class-b-tanker',
        'leyland-class-f',
        'leyland-class-f-tanker',
        'leyland-class-f2',
        'leyland-class-f2-tanker',
        'leyland-class-h',
        'leyland-class-h-tanker',
        'sentinel-dg4-pneumatic',
        'sentinel-dg4-pneumatic-tanker',
        'sentinel-dg6',
        'sentinel-dg6-pneumatic',
        'sentinel-dg6-pneumatic-tanker',
        'sentinel-dg6-tanker',
        'sentinel-s6',
        'sentinel-s6-tanker',
        'sentinel-standard-6t',
        'sentinel-standard-6t-tanker',
        'sentineldg',
        'sentineldgtanker',
        'sentinels',
        'sentinelstandard',
        'sentinelstandardtanker',
        'sentinelstanker',
        'super-sentinel',
        'super-sentinel-pneumatic',
        'super-sentinel-pneumatic-tanker',
        'super-sentinel-tanker',
        'thornycroftsteamvan',
        'thornycroftwagon',
        'yorkshire-steam-wagon-wh',
        'yorkshire-steam-wagon-wh-tanker',
    ),
    'R03': (
        'adc',
        'adc-416a',
        'adc-416d',
        'aec',
        'aec-602-pneumatic',
        'aec-607-pneumatic',
        'aec-k-type-single',
        'aec-ns-type-double-covered',
        'aec-ns-type-double-pneumatic',
        'aecregalt',
        'aecregentst',
        'aecreliance',
        'aecrenownlt',
        'bradford-brown-trolleybus',
        'btypedouble',
        'btypesingle',
        'cedes-trolley-double',
        'daimler-cc-double',
        'daimler-cc-single',
        'daimler-cf6-single',
        'daimler-wagonette',
        'dennis-15cwt-omnibus',
        'dennis-30cwt-bus',
        'dennis-4t-bus',
        'dennis-4t-bus-pneumatic',
        'dennis-4t-bus-single',
        'dennis-4t-bus-single-pneumatic',
        'dennis-dart-original',
        'dennis-e-bus',
        'dennis-ev-bus',
        'dennis-f',
        'dennis-g',
        'dennis-gl',
        'dennis-h',
        'ee-a-type',
        'ee-e11',
        'guy-30cwt-minibus',
        'guy-bb',
        'guy-fbb',
        'guy-fc',
        'guy-fcx',
        'guy-ond',
        'karrier-e6',
        'ktypedouble',
        'leyland-leveret-la',
        'leyland-lion-lsc1',
        'leyland-lion-lsc3',
        'leyland-lion-lt1',
        'leyland-lioness-lc1',
        'leyland-tiger-ts1-comfort',
        'leyland-tiger-ts1-popular',
        'leyland-titan-td1',
        'lgoc-x-type-double',
        'milnes-daimler-double',
        'milnes-daimler-single',
        'nstypedouble',
        'ret-b10',
        'ret-f12',
        'ret-hurst-nelson',
        'ret-lf30',
        'straker-ll',
        'straker-squire-a-type-double',
        'straker-squire-trolleybus',
        'straker-squire-trolleybus-pneumatic',
        'stypedouble',
        'stypesingle',
        'tilling-stevens-ts3',
        'tilling-stevens-ts3-single',
        'tilling-stevens-ts3a',
        'tilling-stevens-ts7-double',
        'tilling-stevens-ts7-double-pneumatic',
        'tilling-stevens-ts7-single',
        'tilling-stevens-ts7-single-pneumatic',
        'tilling-stevens-tta1',
        'tilling-stevens-tta1-single',
        'tilling-stevens-tta2',
    ),
    'R04': (
        'adc-424-coach',
        'aec-reliance-coach',
        'daimler-cf6-coach',
    ),
    'R05': (
        'a1diddler',
        'aec-661t',
        'aec-662t',
        'aec-664t',
        'aec-q5',
        'aec-q6',
        'aec-regal-15t13',
        'aec-regent-rt',
        'aec-regent-stl',
        'aec-regent-stl-late',
        'aec-reliance-new',
        'aec-renown-lt-bluebird',
        'aec-renown-lt-bluebird-petrol',
        'aec-renown-lt-scooter',
        'aec-rmc',
        'aecq2',
        'aecq4',
        'bedford-ob',
        'bedford-wtb',
        'but-9611t',
        'but-9613t',
        'but-retb1',
        'daimler-ch6-double',
        'daimler-ch6-single',
        'daimler-clg5-double',
        'daimler-clg6-double',
        'daimler-cog5-double',
        'daimler-cog5-single',
        'daimler-cog6-double',
        'daimler-cp6-double',
        'daimler-cp6-single',
        'daimler-cva6-double',
        'daimler-cvg5-single',
        'daimler-cvg6-30-double',
        'daimler-cvg6-double',
        'daimler-cvg6lx-30-double',
        'daimler-cwa6-double',
        'daimler-fleetline',
        'dennis-ace',
        'dennis-fs',
        'dennis-lance',
        'dennis-lancet',
        'guy-arab',
        'guy-arab-mk2',
        'guy-bt',
        'guy-bt32',
        'guy-btx',
        'guy-btx-68',
        'guy-special',
        'guyarab',
        'karrier-e4',
        'karrier-e4-single',
        'karrier-e6a',
        'karrier-w4',
        'karrier-w4-r',
        'karrier-w4s',
        'karrier-w4s-r',
        'leyland-atlantean-pdr1-2-entrance',
        'leyland-cheetah-lz2',
        'leyland-cub',
        'leyland-cub-kpo2',
        'leyland-cub-kpz1',
        'leyland-cub-kpz1-diesel',
        'leyland-leopard-l1',
        'leyland-leopard-l2',
        'leyland-leopard-psu3',
        'leyland-leopard-psu3-bus',
        'leyland-lion-lt5a',
        'leyland-lion-lt7',
        'leyland-panther-panther-psur1-1-entrance',
        'leyland-panther-panther-psur1-2-entrance',
        'leyland-panther-psur1-1-entrance',
        'leyland-panther-psur1-2-entrance',
        'leyland-royal-tiger-psu1',
        'leyland-tb2',
        'leyland-tb3',
        'leyland-tb4',
        'leyland-tbd1',
        'leyland-tiger-cub-psuc1',
        'leyland-tiger-ps1',
        'leyland-tiger-ps2',
        'leyland-tiger-tf',
        'leyland-tiger-ts4',
        'leyland-tiger-ts6',
        'leyland-tiger-ts6t',
        'leyland-tiger-ts7',
        'leyland-tiger-ts7t',
        'leyland-titan-pd1',
        'leyland-titan-pd2',
        'leyland-titan-pd3',
        'leyland-titan-td2',
        'leyland-titan-td3',
        'leyland-titan-td4',
        'leyland-ttb2',
        'leyland-ttb3',
        'leyland-ttbd1',
        'leylandatlantean',
        'leylandk2',
        'mcwq1',
        'rf',
        'routemaster',
        'sunbeam-f4',
        'sunbeam-f4a',
        'sunbeam-f4s',
        'sunbeam-s7',
    ),
    'R06': (
        'aec-regal-coach-10t10',
        'aec-regal-coach-9t9',
        'aec-regal-t-coach',
        'daimler-ch6-coach',
        'daimler-cog5-coach',
        'daimler-cp6-coach',
        'daimler-cvd6-coach',
        'daimler-freeline-coach',
        'dennis-lancet-2-coach',
        'dennis-lancet-coach',
        'leyland-cheetah-lz2-coach',
        'leyland-tiger-ts4-coach',
        'leyland-tiger-ts6-coach',
        'leyland-tiger-ts6t-coach',
        'leyland-tiger-ts7-coach',
        'leyland-tiger-ts7t-coach',
        'rfcoach',
    ),
    'R07': (
        'aecswift',
        'daimler-fleetline-dms',
        'dennis-dart-9.8m-1-door',
        'dennis-dart-9.8m-2-door',
        'dennis-falcon',
        'dennisdart',
        'dennisdominator',
        'dennisdominatortrolley',
        'ford-transit-mk1-minibus',
        'leyland-atlantean-an68-1-entrance',
        'leyland-atlantean-an68-2-entrance',
        'leyland-atlantean-pdr2-1-entrance',
        'leyland-atlantean-pdr2-2-entrance',
        'leyland-leopard-psu3a',
        'leyland-leopard-psu3a-bus',
        'leyland-leopard-psu5',
        'leyland-national-11-lc',
        'leyland-national-11-lc-2-door',
        'leyland-national-2-1-door',
        'leyland-national-2-2-door',
        'leyland-national-2-standee',
        'leyland-national-b-1-door',
        'leyland-national-b-2-door',
        'leyland-national-lnc',
        'leyland-panther-panther-psur1a-1-entrance',
        'leyland-panther-panther-psur1a-2-entrance',
        'leyland-panther-psur1a-1-entrance',
        'leyland-panther-psur1a-2-entrance',
        'leyland-tiger-tr',
        'leylandlynx',
        'leylandolympian',
        'leylandolympian-1-door',
        'leylandtitanb15',
        'leylandtitanb15-1-door',
        'mcw-metrorider',
        'mcw-metrorider-short',
        'optare-delta',
        'optare-metrorider',
        'optare-metrorider-short',
        'routemastertrolleybus',
        'volvo-alisa-1-door',
        'volvo-alisa-2-door',
        'volvocitybus',
        'volvocitybus-1-door',
    ),
    'R09': (
        'leylandolympiancoach',
        'routemasterlongcoach',
    ),
    'R10': (
        'caetano-levante',
        'caetano-levante-2-axle',
        'caetano-levante-3-axle',
        'dennis-arrow-new',
        'dennis-arrow-new-2-door',
        'dennis-dart-slf-10.1m-1-door',
        'dennis-dart-slf-10.1m-2-door',
        'dennis-dart-slf-9.2m',
        'dennis-enviro-200-10.2m',
        'dennis-enviro200-8.9m',
        'dennis-enviro200-mmc-10.4m-1-door',
        'dennis-enviro200-mmc-10.4m-2-door',
        'dennis-enviro200-mmc-11.8m-1-door',
        'dennis-enviro200-mmc-11.8m-2-door',
        'dennis-enviro200-mmc-8.9m',
        'dennis-enviro350h-1-door',
        'dennis-enviro350h-2-door',
        'dennis-enviro400h-city-1-door',
        'dennis-enviro400h-city-2-door',
        'dennis-enviro400mmc-1-door',
        'dennis-enviro400mmc-2-door',
        'dennis-lance-new',
        'dennis-lance-slf-1-door',
        'dennis-lance-slf-2-door',
        'dennis-trident',
        'dennisenviro400',
        'dennisenviro400-1-door',
        'enviro300',
        'envrio200-10.8m-1-door',
        'envrio200-10.8m-2-door',
        'mercedes-citaro',
        'mercedescitarog-front',
        'mercedescitarog-rear',
        'mercedescitarok',
        'optare-excel',
        'optare-solo-sr',
        'optarealero',
        'optareexcel',
        'optaresolo',
        'optaretempo',
        'optaretemposr',
        'volvob7tl',
        'volvob7tl-1-door',
        'volvoolympian',
        'volvoolympian-1-door',
        'wrightelectrocity',
        'wrightstreetcar-front',
        'wrightstreetcar-rear',
    ),
    'R11': (
        'optare-solo-ev',
    ),
    'R12': (
        'volvo-b10m-coach',
        'volvo-b12m-coach',
    ),
    'R13': (
        'thornycroftqrigid',
    ),
    'R14': (
        'leylandcomet',
        'scammellrouteman',
        'thornycroftqc',
        'thornycroftstag',
    ),
    'R15': (
        'leylandg',
        'leylandroadrunner',
        'leylandt45constructor',
    ),
    'R16': (
        'leylandt45roadtrain',
        'scammellcrusader',
        'scammellhandyman',
        'scammellhighwayman',
        'scammellmechanicalhorse',
        'scammellscarab',
        'scammelltownsman',
        'thornycroftamazontractor',
        'thornycroftqartictractor',
    ),
    'R17': (
        'dafcfrigid',
        'daflf',
        'leylanddaf65',
        'leylanddaf85rigid',
    ),
    'R18': (
        'dafcfartic',
        'dafxfartic',
        'leylanddaf85artic',
        'leylanddaf95artic',
    ),
    'R19': (
        'dennis-15cwt-van',
        'dennis-30cwt-van',
        'dennis-30cwt-van-pneumatic',
        'maudslayvan',
        'thornycroftbt',
        'thornycroftbt1919',
        'thornycroftbtpost',
    ),
    'R20': (
        'morrisld',
    ),
    'R21': (
        'austinmorrisea',
        'ford-transit-mk1',
        'leylandsherpa',
        'morrisfg',
        'morrisfgk100',
        'morrisj4',
    ),
    'R22': (
        'fordtransit',
        'fordtransitconnect',
        'fordtransitconnectpost',
        'fordtransitpost',
        'leylanddaf200',
    ),
    'R23': (
        'austinseven',
        'morriseight',
        'morriseightpost',
    ),
    'R24': (
        'austinmaestro',
        'morrismarina',
        'morrisminor',
    ),
    'R25': (
        'fordescort',
        'fordescortpost',
    ),
    'R26': (
        'austintwelve-taxi',
    ),
    'R27': (
        'hackneycarriage',
        'hansom-cab',
        'mailcoach',
        'mailcoach-regency',
        'omnibus-double-knifeboard-later',
        'omnibus-single-small',
        'omnibusdoublegardenseat',
        'omnibusdoubleknifeboard',
        'omnibussingle',
        'short-stagecoach',
        'stagecoach',
        'stagecoach-besant',
        'stagecoach-georgian',
        'stagecoach-regency',
    ),
    'R28': (
        'cart',
        'cartmailnew',
        'parcelcoach',
        'stagewagon',
        'wagon',
    ),
    'R29': (
        'eagletrailer',
    ),
    'R30': (
        'lorry-trailer-5t',
        'lorry-trailer-early',
        'scammell1955trailer',
        'scammellcrusadertrailer',
        'scammellmechhorsetrailer',
        'thornycroftamazon',
        'thornycroftqartic',
    ),
    'R31': (
        'standardartictrailer',
    ),
    'R32': (
        'largeartictrailer',
    ),
}

STEM_TO_CLASS = {stem: klass for klass, stems in CLASS_STEMS.items() for stem in stems}

# Class points: class -> (months, historical km, months band, km band, tenths).
# R02, R03, R27 and R28 carry the orchestrator's revised points; every other
# row is table 8.1 of the research report.
CLASS_SPEC = {
    'R01': (36, 40000, (24, 60), (24000, 60000), 8),
    'R02': (24, 70000, (18, 36), (50000, 95000), 4),
    'R03': (15, 42000, (12, 24), (32000, 60000), 5),
    'R04': (15, 40000, (12, 24), (30000, 50000), 5),
    'R05': (30, 120000, (24, 42), (110000, 150000), 5),
    'R06': (36, 140000, (30, 48), (120000, 170000), 5),
    'R07': (48, 220000, (42, 60), (180000, 260000), 5),
    'R09': (60, 260000, (48, 72), (220000, 300000), 5),
    'R10': (84, 350000, (60, 96), (250000, 450000), 5),
    'R11': (84, 250000, (60, 144), (200000, 400000), 5),
    'R12': (96, 450000, (72, 120), (380000, 540000), 5),
    'R13': (24, 72000, (18, 36), (60000, 90000), 5),
    'R14': (24, 80000, (18, 30), (72000, 96000), 5),
    'R15': (48, 160000, (36, 60), (140000, 180000), 5),
    'R16': (30, 80000, (24, 60), (60000, 220000), 5),
    'R17': (72, 400000, (60, 84), (350000, 500000), 5),
    'R18': (72, 500000, (60, 96), (450000, 750000), 5),
    'R19': (24, 48000, (18, 36), (32000, 64000), 5),
    'R20': (36, 64000, (24, 48), (48000, 80000), 5),
    'R21': (60, 130000, (48, 72), (100000, 160000), 5),
    'R22': (96, 200000, (72, 120), (160000, 320000), 5),
    'R23': (18, 32000, (12, 24), (16000, 48000), 5),
    'R24': (36, 80000, (24, 48), (64000, 100000), 5),
    'R25': (60, 160000, (48, 84), (130000, 200000), 5),
    'R26': (18, 40000, (12, 24), (32000, 56000), 5),
    'R27': (36, 45000, (24, 48), (32000, 60000), 3),
    'R28': (48, 40000, (36, 60), (28000, 52000), 3),
    'R29': (60, 50000, (48, 84), (40000, 70000), 3),
    'R30': (60, 150000, (48, 84), (100000, 200000), 4),
    'R31': (96, 320000, (84, 120), (260000, 380000), 4),
    'R32': (132, 440000, (120, 144), (400000, 480000), 4),
}
# The later articulated tractors have the longer researched event.
R16_LONG = {'scammellhandyman', 'scammellhighwayman', 'scammelltownsman',
            'scammellcrusader', 'leylandt45roadtrain'}

BUS_CLASSES = {'R03', 'R05', 'R07', 'R10', 'R11'}
COACH_CLASSES = {'R04', 'R06', 'R09', 'R12'}
ARTIC_CLASSES = {'R16', 'R18'}
LORRY_CLASSES = {'R13', 'R14', 'R15', 'R17'}
TRAILER_CLASSES = {'R29', 'R30', 'R31', 'R32'}

# The applied ladder's historical reference annual distance, keyed by the
# live game-kilometre step. It turns the live distance into the old interval
# in years so that the annual overhaul provision can be conserved.
OLD_REF_KM_BY_MDBO = {
    460: 35000, 526: 13000, 657: 10000, 1051: 40000, 1446: 10000,
    1577: 60000, 2103: 40000, 2891: 55000, 5257: 80000, 5782: 44000,
}

# Petrol-electric and battery buses are electric in the .dat files but are
# not trolleybuses, so they do not take the trolleybus 1.25 scaling law.
NON_TROLLEY_ELECTRIC = {
    'tilling-stevens-ts3', 'tilling-stevens-ts3-single', 'tilling-stevens-ts3a',
    'tilling-stevens-ts7-double', 'tilling-stevens-ts7-double-pneumatic',
    'tilling-stevens-ts7-single', 'tilling-stevens-ts7-single-pneumatic',
    'tilling-stevens-tta1', 'tilling-stevens-tta1-single', 'tilling-stevens-tta2',
    'dennis-e-bus', 'dennis-ev-bus', 'aec-607-pneumatic', 'leylandk2',
}
MINIBUS_STEMS = {
    'guy-30cwt-minibus', 'ford-transit-mk1-minibus', 'mcw-metrorider',
    'mcw-metrorider-short', 'optare-metrorider', 'optare-metrorider-short',
    'optare-solo-sr', 'optare-solo-ev', 'optarealero', 'dennis-dart-original',
    'dennisdart', 'dennis-dart-9.8m-1-door', 'dennis-dart-9.8m-2-door',
    'dennis-dart-slf-9.2m', 'dennis-dart-slf-10.1m-1-door',
    'dennis-dart-slf-10.1m-2-door', 'optaretempo', 'optaretemposr',
}
FLATBED_STEMS = {'eagletrailer', 'lorry-trailer-early', 'lorry-trailer-5t'}

# Horse replacement intervals in months, by duty and breed. The road breeds
# are explicit; the rail, tram and narrow-gauge breeds vary by duty as well.
HORSE_MONTHS = {
    'road-horse-yorkshire-coach': 42,
    'road-horse-hackney': 48,
    'road-horse-cleveland-bay': 54,
    'road-horse-friesian': 60,
    'road-horse-irish-draught': 66,
    'road-horse-clydesdale': 72,
    'road-horse-shire': 78,
    'road-horse-pony': 96,
    'pack-horse': 96,
    'BoatHorsesFly': 60,
    'BoatHorsesSingle': 84,
    'tram-horse-clydesdale': 54,
    'tram-horse-irish-draught': 50,
    'tram-horse-shire': 60,
    'rail-horse-yorkshire-coach': 72,
    'rail-horse-cleveland-bay': 78,
    'rail-horse-friesian': 84,
    'rail-horse-irish-draught': 88,
    'rail-horse-clydesdale': 92,
    'rail-horse-shire': 96,
    'narrowgauge-horse-irish-draught': 62,
    'narrowgauge-horse-clydesdale': 66,
    'narrowgauge-horse-shire': 72,
}
HUMAN_SPEC = {
    'MailBike': (591, 60, 2),
    'post-boy': (0, 60, 2),
    'LivestockDrover': (0, 120, 2),
}

# --------------------------------------------------------------------- load
all_v = [d for d in vf.vehicles(NEW) if not d['dat_file'].startswith('livery-trains/')]
bus = {d['name']: d for d in all_v if d['dat_file'].startswith('bus/')}
nonroad_horses = {
    d['name']: d for d in all_v
    if not d['dat_file'].startswith('bus/')
    and (d.get('engine_type') or '').lower() == 'bio'
    and 'horse' in d['name'].lower()
}
if len(bus) != 716 or len(nonroad_horses) != 17:
    raise SystemExit('scope changed: bus=%d non-road horses=%d' % (len(bus), len(nonroad_horses)))
live = dict(bus)
live.update(nonroad_horses)

registry = vf.read_registry(REGISTRY)
by_name = {r['base_name']: r for r in registry}
for name in live:
    if name not in by_name:
        raise SystemExit('unregistered live section: ' + name)

adjust = {}
with ADJUST.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        key = (row.get('match') or '').strip().lower()
        if key:
            adjust[key] = Decimal(row['maintenance'])


def maintenance_of(stem: str, name: str):
    """Longest qualitative maintenance key contained in the stem or name."""
    low = stem.lower() + ' ' + name.lower()
    best = ''
    for key in adjust:
        if key in low and len(key) > len(best):
            best = key
    return adjust[best] if best else Decimal('1'), best


def family_stem(name: str) -> str:
    """The chassis stem from vehicle-families.csv."""
    fam = by_name[name]['family'].lower()
    return re.sub(r'-\d+$', '', fam)


def trailer_stem(name: str) -> str:
    """The family stem used by the special-body trailer floor check."""
    return re.sub(r'-\d+$', '', by_name[name]['family'])


def old_years_of(d) -> float:
    """Old interval in years, from the applied distance or calendar field."""
    months = int(float(d.get('max_months_between_overhauls') or 0))
    if months > 0:
        return months / 12.0
    mdbo = int(float(d.get('max_distance_between_overhauls') or 0))
    ref = OLD_REF_KM_BY_MDBO.get(mdbo)
    if ref is None:
        raise SystemExit('no old reference distance for %s (%d)' % (d['name'], mdbo))
    return mdbo * float(KM_FACTOR) / ref


def horse_key(name: str) -> str:
    """Look up the breed/duty working life for a horse section."""
    low = name.lower()
    for key in sorted(HORSE_MONTHS, key=len, reverse=True):
        if low.startswith(key.lower()):
            return HORSE_MONTHS[key]
    raise SystemExit('no horse duty key for ' + name)


rows: list[dict] = []
seen: set[tuple[str, str, str]] = set()
values: dict[str, dict[str, int]] = {}
class_of: dict[str, str] = {}
touched: set[str] = set()


def emit(name, field, value, *, grade, basis, conversion, comment, klass,
         anchor='mid-life', anchor_years='', method='derived', confidence='low',
         source=SOURCE):
    d = live[name]
    key = (d['dat_file'], name, field)
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    seen.add(key)
    share = 100.0 * sum(1 for n in touched if class_of.get(n) == klass) / max(1, len(bus))
    rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle', 'field': field,
        'value': str(value), 'grade': grade, 'basis': basis, 'source': source,
        'conversion': conversion, 'method': method, 'confidence': confidence,
        'anchor': anchor, 'anchor_years': anchor_years, 'comment': comment,
        'class': klass, 'class_scope': 'live sections of the physical chassis in New/bus/',
        'class_share': str(round(min(25.0, share), 2)),
        'status': STATUS, 'approved_by': APPROVED_BY, 'approved_date': APPROVED_DATE,
        'sheet': SHEET, 'group': klass,
    })


def rescale_cost(name: str, new_years: float, klass: str):
    """Conserve the annual provision, keeping the existing init/max ratio."""
    d = live[name]
    cost = int(float(d.get('cost') or 0))
    old_init = int(float(d.get('initial_overhaul_cost') or 0))
    old_max = int(float(d.get('max_overhaul_cost') or 0))
    old_mean = (old_init + old_max) / 2.0
    if old_max > 0:
        ratio = old_init / old_max
    else:
        ratio = 0.5
    new_mean = old_mean * new_years / old_years_of(d)
    n_init = rnd(2 * new_mean * ratio / (1 + ratio))
    n_max = rnd(2 * new_mean / (1 + ratio))
    cap = rnd(Decimal('0.40') * cost)
    capped = n_max > cap
    if capped:
        n_max = cap
        n_init = min(n_init, rnd(Decimal(str(n_max)) * Decimal(str(ratio))))
    n_init = max(1, min(n_init, n_max))
    basis = ('formula: annual provision conserved; old mean %d raw over %.3f years '
             '= %.3f raw/year; new mean %.3f raw over %.3f years; existing init/max '
             'ratio %.3f; cap 0.40 x %d raw%s'
             % (old_mean, old_years_of(d), old_mean / old_years_of(d), new_mean,
                new_years, ratio, cost, ' binds' if capped else ' does not bind'))
    return n_init, n_max, basis


# --------------------------------------------------------------- class points
for name in sorted(live, key=str.lower):
    d = live[name]
    cost = int(float(d.get('cost') or 0))
    if cost == 0:
        # A zero-price section is part of a coupled consist; it must never
        # pull its paid partner into the depot for a zero-price overhaul.
        continue
    stem = family_stem(name)
    if name in nonroad_horses or (d['dat_file'].startswith('bus/')
                                  and (d.get('engine_type') or '').lower() == 'bio'
                                  and 'horse' in name.lower()):
        klass = 'R33'
    elif name in HUMAN_SPEC:
        klass = 'R34'
    else:
        klass = STEM_TO_CLASS.get(stem)
        if klass is None:
            raise SystemExit('no overhaul class for %s (stem %s)' % (name, stem))
    if stem in R16_LONG and klass == 'R16':
        klass = 'R16-long'
    class_of[name] = klass
    touched.add(name)

    if klass == 'R33':
        months = horse_key(name)
        m, _key = maintenance_of(stem, name)
        vals = dict(max_distance_between_overhauls=0,
                    max_months_between_overhauls=months,
                    overhauls_before_max_cost=1, overhaul_month_tenths=1,
                    initial_overhaul_cost=cost, max_overhaul_cost=cost)
        values[name] = vals
        hbasis = ('formula: a horse is replaced, not rebuilt, so the overhaul event equals '
                  'the full %d raw purchase price; the working life is %d months by breed '
                  'and duty from the 1893 London horse accounts, the Leeds renewal charge '
                  'and the forum snippets #116/#186/#190; qualitative maintenance x%s '
                  'does not alter a measured replacement life'
                  % (cost, months, str(m)))
        for field, value in vals.items():
            comment = ('horse replacement: %d months, event = %d raw, zero distance'
                       % (months, cost))
            emit(name, field, value, grade='MEASURED' if field == 'initial_overhaul_cost'
                 else 'ESTIMATE',
                 basis=hbasis, conversion=(CONV_KM if field == 'max_distance_between_overhauls'
                                          else CONV_MONTHS if field == 'max_months_between_overhauls'
                                          else CONV_COST if 'overhaul_cost' in field
                                          else CONV_COUNT if field == 'overhauls_before_max_cost'
                                          else CONV_TENTHS),
                 comment=comment, klass=klass,
                 anchor_years='working life %d months' % months,
                 source=HORSE_SOURCE)
        continue

    if klass == 'R34':
        mdbo, months, omt = HUMAN_SPEC[name]
        obm = 1
        n_init, n_max, cbasis = rescale_cost(name, months / 12.0, klass)
        vals = dict(max_distance_between_overhauls=mdbo,
                    max_months_between_overhauls=months,
                    overhauls_before_max_cost=obm, overhaul_month_tenths=omt,
                    initial_overhaul_cost=n_init, max_overhaul_cost=n_max)
        values[name] = vals
        hb = ('formula: human-powered vehicle class point %d months (band for the type), '
              '%d game km and %d tenths; no measured bicycle or drover fleet schedule '
              'exists, so the in-class point is retained; %s'
              % (months, mdbo, omt, cbasis))
        for field, value in vals.items():
            emit(name, field, value, grade='ESTIMATE', basis=hb,
                 conversion=(CONV_KM if field == 'max_distance_between_overhauls'
                             else CONV_MONTHS if field == 'max_months_between_overhauls'
                             else CONV_COST if 'overhaul_cost' in field
                             else CONV_COUNT if field == 'overhauls_before_max_cost'
                             else CONV_TENTHS),
                 comment='%s: %d game km, %d months, %d/%d raw events'
                         % (name, mdbo, months, n_init, n_max),
                 klass=klass, anchor_years='type point')
        continue

    base_klass = 'R16' if klass == 'R16-long' else klass
    m_class, d_class, m_band, d_band, omt = CLASS_SPEC[base_klass]
    if klass == 'R16-long':
        m_class, d_class = 48, 180000
    if base_klass == 'R18':
        pass  # the articulated tractor point already carries the tractor duty
    f_sub = 1.0
    sub_label = 'no in-class sub-duty'
    if base_klass in BUS_CLASSES:
        if 'trolley' in stem or (d.get('engine_type') == 'electric'
                                 and stem not in NON_TROLLEY_ELECTRIC):
            m_class *= 1.25
            d_class *= 1.25
            m_band = (m_band[0] * 1.25, m_band[1] * 1.25)
            d_band = (d_band[0] * 1.25, d_band[1] * 1.25)
            sub_label = 'trolleybus 1.25 x era point, no further duty factor'
        elif stem in MINIBUS_STEMS:
            f_sub = 1.08
            sub_label = 'minibus in-class factor 1.08'
        elif 'double' in stem:
            f_sub = 0.93
            sub_label = 'double-deck in-class factor 0.93'
        else:
            f_sub = 1.00
            sub_label = 'single-deck in-class factor 1.00'
    elif base_klass in LORRY_CLASSES:
        weight = float(d.get('weight') or 0)
        if weight <= 7.5:
            f_sub, sub_label = 0.93, 'light rigid in-class factor 0.93'
        elif weight <= 18.0:
            f_sub, sub_label = 1.00, 'medium rigid in-class factor 1.00'
        else:
            f_sub, sub_label = 1.08, 'heavy rigid in-class factor 1.08'
    elif base_klass in TRAILER_CLASSES:
        body = by_name[name].get('body', 'general')
        if stem in FLATBED_STEMS and body == 'general':
            f_sub, sub_label = 1.05, 'flatbed trailer in-class factor 1.05'
        elif body != 'general':
            f_sub, sub_label = 0.92, 'specialist body in-class factor 0.92'
        else:
            f_sub, sub_label = 1.00, 'box or curtain body in-class factor 1.00'

    m, key = maintenance_of(stem, name)
    f_rel = clamp(1.0 / math.sqrt(float(m)), 0.90, 1.10)
    f_res = 1.0 + 0.06 * fnv1a_u(stem)
    f_all = f_sub * f_rel * f_res
    months = clamp(rnd(m_class * f_all), int(math.ceil(m_band[0])), int(math.floor(m_band[1])))
    d_hist = d_class * f_all
    game_lo = rnd(Decimal(str(d_band[0])) / KM_FACTOR)
    game_hi = rnd(Decimal(str(d_band[1])) / KM_FACTOR)
    mdbo = clamp(rnd(Decimal(str(d_hist)) / KM_FACTOR), game_lo, game_hi)
    obm = 1 if months < 24 else (2 if months < 60 else 3)
    n_init, n_max, cbasis = rescale_cost(name, months / 12.0, klass)
    vals = dict(max_distance_between_overhauls=mdbo,
                max_months_between_overhauls=months,
                overhauls_before_max_cost=obm, overhaul_month_tenths=omt,
                initial_overhaul_cost=n_init, max_overhaul_cost=n_max)
    values[name] = vals
    interval_basis = (
        'formula: class %s point %d months / %d historical km; %s; reliability factor '
        '1/sqrt(%s)=%.4f clamped to [0.90,1.10]; seeded factor 1+0.06*FNV1a_u(%s)=%.4f; '
        'combined %.4f gives %d months and %d game km; class band %g-%g months and '
        '%d-%d game km'
        % (base_klass, m_class, d_class, sub_label, str(m), f_rel, stem, f_res,
           f_all, months, mdbo, m_band[0], m_band[1], game_lo, game_hi))
    for field, value in vals.items():
        if 'overhaul_cost' in field:
            basis = cbasis
        else:
            basis = interval_basis
        emit(name, field, value, grade='ESTIMATE', basis=basis,
             conversion=(CONV_KM if field == 'max_distance_between_overhauls'
                         else CONV_MONTHS if field == 'max_months_between_overhauls'
                         else CONV_COST if 'overhaul_cost' in field
                         else CONV_COUNT if field == 'overhauls_before_max_cost'
                         else CONV_TENTHS),
             comment='%s: %d game km, %d months, %d rungs, %d tenths, %d/%d raw events'
                     % (base_klass, mdbo, months, obm, omt, n_init, n_max),
             klass=klass, anchor_years='%d-month class interval' % m_class)

# ---------------------------------------------------- special-body trailer floor
# Every special body on a trailer stem must cost at least as much as the
# highest general body on that stem, for both ends of the overhaul event.
# The new cost values replace the rows already emitted for those two fields;
# appending new rows here would leave duplicate (base_name, field) pairs.
row_by_pair = {(r['base_name'], r['field']): r for r in rows}
fl_groups = defaultdict(lambda: defaultdict(set))
for name in touched:
    if 'trailer' not in name.lower() or by_name[name].get('waytype') != 'road':
        continue
    fl_groups[trailer_stem(name)][by_name[name].get('body', '')].add(name)
floor_count = 0
for stem, groups in sorted(fl_groups.items()):
    general = groups.get('general', set())
    if not general:
        continue
    g_init = max(values[n]['initial_overhaul_cost'] for n in general)
    g_max = max(values[n]['max_overhaul_cost'] for n in general)
    for body, names in groups.items():
        if body == 'general':
            continue
        for name in names:
            vi, vm = values[name]['initial_overhaul_cost'], values[name]['max_overhaul_cost']
            if vi < g_init or vm < g_max:
                values[name]['initial_overhaul_cost'] = max(vi, g_init)
                values[name]['max_overhaul_cost'] = max(vm, g_max)
                floor_count += 1
                fbasis = ('formula: special-body trailer floor; the general-body siblings '
                          'on stem %s carry %d/%d raw, so the specialist body is raised to '
                          'at least that event; zero double count of the chassis refurbishment'
                          % (stem, g_init, g_max))
                for field in ('initial_overhaul_cost', 'max_overhaul_cost'):
                    row = row_by_pair[(name, field)]
                    row['value'] = str(values[name][field])
                    row['grade'] = 'DERIVED'
                    row['basis'] = fbasis
                    row['comment'] = 'special-body trailer floored at %d/%d raw' % (g_init, g_max)
                    row['anchor_years'] = 'general-body floor'

assert len(rows) == len({(r['base_name'], r['field']) for r in rows}), \
    'duplicate (base_name, field) rows in the road/bio target set'

# ------------------------------------------------------------------- assertions
for name in touched:
    d = live[name]
    v = values[name]
    cost = int(float(d.get('cost') or 0))
    if v['max_overhaul_cost'] < v['initial_overhaul_cost'] >= 0:
        raise SystemExit('inverted overhaul cost for ' + name)
    if v['max_distance_between_overhauls'] < 0 or v['max_months_between_overhauls'] < 0:
        raise SystemExit('negative interval for ' + name)
    if class_of[name] != 'R33' and v['max_overhaul_cost'] > rnd(Decimal('0.40') * cost) \
            and not any(r['base_name'] == name and r['field'] == 'max_overhaul_cost'
                        and 'floor' in r['comment'] for r in rows):
        raise SystemExit('overhaul cap breach for ' + name)

with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    w.writerows(rows)

by_class = Counter(class_of[n] for n in touched)
before = Counter((live[n].get('max_distance_between_overhauls') or '').strip() for n in touched)
after = Counter(str(values[n]['max_distance_between_overhauls']) for n in touched)
print('wrote %d rows for %d sections (%d classes) to %s'
      % (len(rows), len(touched), len(by_class), OUT.relative_to(NEW)))
print('sections by class: ' + ', '.join('%s=%d' % kv for kv in sorted(by_class.items())))
print('trailer specialist bodies floored: %d' % floor_count)
print('distinct max_distance_between_overhauls: %d before -> %d after'
      % (len(before), len(after)))
print('before: ' + ', '.join('%s(%d)' % kv for kv in before.most_common()))
print('after:  ' + ', '.join('%s(%d)' % kv for kv in after.most_common()))
for name in ('sentineldg', 'routemaster', 'leyland-national', 'dafxfartic',
             'RoadHorseShireDouble', 'MailBike'):
    if name in values:
        d = live[name]
        v = values[name]
        print('check %-24s mdbo %s->%d months %s->%d costs %s/%s->%d/%d'
              % (name, (d.get('max_distance_between_overhauls') or '0'),
                 v['max_distance_between_overhauls'],
                 (d.get('max_months_between_overhauls') or '0'),
                 v['max_months_between_overhauls'],
                 (d.get('initial_overhaul_cost') or '0'),
                 (d.get('max_overhaul_cost') or '0'),
                 v['initial_overhaul_cost'], v['max_overhaul_cost']))
