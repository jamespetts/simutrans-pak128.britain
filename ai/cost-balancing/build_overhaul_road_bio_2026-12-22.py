# -*- coding: utf-8 -*-
"""Generate the 2026-12-22 major-overhaul targets for road vehicles and bio objects.

The script writes ``overhaul-road-bio-targets-2026-12-22.csv``. It replaces the model
of ``build_overhaul_road_bio_2026-12-14.py``, which it leaves untouched, and it changes
no ``.dat`` file, no shared CSV and no document.

Scope
-----
The live tree loaded with ``vehicle_families.vehicles(NEW)``, excluding
``livery-trains/``: every section in ``New/bus/``, plus the 17 horses outside ``bus/``
(6 rail, 6 tram, 3 narrow-gauge, 2 boat). Together with the 18 road horses in ``bus/``
this covers all 35 horses. Zero-cost consist parts receive no rows, because a zero-price
section must never trigger a paid overhaul.

Classes
-------
An object takes the overhaul class of its chassis stem as in the 2026-12-14 generator
(``CLASS_STEMS``, ``R16_LONG``) followed by its fuel: ``<class>-<fuel>``, where fuel is
the lower-cased ``engine_type`` of the section, or ``none`` where the section carries no
engine. Horses take ``R33-bio`` and the three human-powered sections ``R34-bio``. Petrol
and diesel objects are therefore in different classes. The two fuels take equal class
points except where a source gives a point for one fuel, and then only that fuel class
carries it.

Interval
--------
``max_distance_between_overhauls`` is a game-kilometre field: a historical distance
divided by 76.0917. ``max_months_between_overhauls`` is 0 on every object except the
horses and the two human specialists ``post-boy`` and ``LivestockDrover``, because
``research-road-calendar-overhaul-2026-12-22.md`` found no road-vehicle type with a
source-backed calendar overhaul limit that holds irrespective of use.

The class point is a historical distance taken from ``CLASS_SPEC``, the table of the
2026-12-14 generator, which is cited from ``overhaul-redesign-pass-2026-12-14.md``.
The class duty is the ``CLASS_SPEC`` kilometres over ``CLASS_SPEC`` months / 12.
``R16-long`` keeps its own 180,000 km point and takes the duty of the ``R16`` row.
Two class-and-fuel rows carry a point that the table does not hold:

* ``R05-diesel`` takes the body point 193,121 historical km (the Birkenhead Corporation
  full overhaul at 120,000 miles, 1948, row R08 of
  ``research-engine-share-overhaul-2026-12-22.md``) and the band 161,000-241,402 km
  (100,000 to 150,000 miles). The class duty stays 48,000 km a year, the 120,000 km of
  the ``CLASS_SPEC`` row at its 30 months.
* ``R21-petrol`` carries the engine point 80,467 historical km (two replacement petrol
  engines in a 100,000-mile van life, row R61 of
  ``research-petrol-diesel-engine-interval-2026-12-22.md``).

The event is ``base x f_res`` in historical kilometres:

* ``f_sub`` is the in-class sub-duty factor of the 2026-12-14 generator; the trolleybus
  factor 1.25 also multiplies the band by 1.25;
* ``f_rel = clamp(1/sqrt(m), 0.90, 1.10)`` is the qualitative reliability factor, with
  ``m`` the maintenance multiplier of ``vehicle-adjustments.csv`` for the object;
* where an engine point exists and is shorter than the body point,
  ``base = engine_km x f_sub x f_rel`` and ``f_res = 1 + 0.06 x u``; otherwise
  ``base = clamp(body_km x f_sub x f_rel, band_lo, band_hi)``,
  ``lo_f = max(0.94, band_lo / base)``, ``hi_f = min(1.06, band_hi / base)`` and
  ``f_res = lo_f + (u + 1) / 2 x (hi_f - lo_f)``;
* ``u = fnv1a_u(design_key)`` is the hashed residual position of the design key, a
  number in [-1, +1], where the design key and the name-evident variant group, both
  defined in ``overhaul_design_key.py``, come from
  ``overhaul_design_key.design_keys()``, so the members of a group share one key. The
  collision avoidance below may move that position away from the hash.

Every member of a name-evident group carries the same residual factor, which
``validate_road_overhaul.py`` requires. For a group of one, that factor is the formula
above. For a group of more than one member, the range ``[lo_f, hi_f]`` is the part of
the 0.94-1.06 range that every member's own class band allows, so that one factor keeps
every member's event inside its band.

The written distance is ``round_half_up(event / 76.0917)`` game km with no further
clamp. The interval in years is the written game kilometres times 76.0917 divided by the
class duty. The distance, calendar, rung and layover rows take the grade of the point
that governs the event: ESTIMATE, DERIVED for ``R05-diesel`` (a measured anchor with the
factors applied to it) and STATED where the ``R21-petrol`` engine point governs.

Collision avoidance
-------------------
Two objects of one class whose design keys differ may not share a written
``max_distance_between_overhauls``. Objects are processed in sorted name order. When an
object's written distance equals that of an object already accepted in the same class
under a different design key, the residual position of the object's design key moves
from its hashed value upward by the least amount that changes the rounded game kilometre,
and then by one whole game kilometre at a time until the new integer is free. If the top
of the allowed residual range (position +1) is reached, the search starts again at the
hashed position and moves downward in the same way. A position is taken only if the
written value of the object and of every already accepted object that shares its design
key lies inside that object's own class band and collides with no other design key, so a
design never splits; every object that shares the moved key moves with it. The interval
in years, the rung and both costs are computed from the final written distance, and the
interval rows state the move. If no position satisfies those conditions, the value is
left and the generator prints the object under "collisions left unresolved". An event
governed by an engine point has no band of its own, so only its residual range bounds
the search for it.

Cost
----
The mean event cost conserves the annual provision ``P`` of the applied 2026-12-14
values: ``P = ((initial + max) / 2) / old_years``, where ``old_years`` is the
``max_months_between_overhauls`` value of ``overhaul-road-bio-targets-2026-12-14.csv``
divided by 12, and the new mean is ``P x interval_years``. The applied values are read
from that CSV and not from the live tree, so a second run reproduces the first. The
initial-to-maximum ratio is kept and the maximum is capped at 0.40 times the purchase
cost. The special-body trailer floor of ``validate_vehicle_families.py`` is enforced
after the general bodies have been priced.

Usage:
    py -3 New/ai/cost-balancing/build_overhaul_road_bio_2026-12-22.py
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
from overhaul_design_key import design_keys, fnv1a_u  # noqa: E402

OUT = CB / 'overhaul-road-bio-targets-2026-12-22.csv'
ANCHOR_CSV = CB / 'overhaul-road-bio-targets-2026-12-14.csv'
REGISTRY = CB / 'vehicle-families.csv'
ADJUST = CB / 'vehicle-adjustments.csv'

KM_FACTOR = Decimal('76.0917')
STATUS = 'approved'
APPROVED_BY = '[USER-DIRECTION:2026-12-22] road overhaul fuel-class and calendar pass'
APPROVED_DATE = '2026-12-22'
SHEET = 'overhaul-road-bio-2026-12-22'

# The source column names these paths. The 2026 class report that the 2026-12-14 rows
# cite is absent from the repository, so the class points are cited from the pass record
# that transcribed them.
SOURCE_BASE = ('New/ai/cost-balancing/overhaul-redesign-pass-2026-12-14.md '
               '(class points; the 2026 class report it cites is absent from the repository)')
SOURCE_ENGINE = 'New/ai/cost-balancing/research-petrol-diesel-engine-interval-2026-12-22.md'
SOURCE_SHARE = 'New/ai/cost-balancing/research-engine-share-overhaul-2026-12-22.md'
SOURCE_CALENDAR = 'New/ai/cost-balancing/research-road-calendar-overhaul-2026-12-22.md'
SOURCE_REGISTER = 'New/ai/cost-balancing/road-overhaul-calendar-register.csv'
HORSE_SOURCE = ('New/ai/cost-balancing/overhaul-redesign-pass-2026-12-14.md '
                '(horse working lives; the 2026 class report it cites is absent from the '
                'repository); forum snippets #116/#186/#190 on horse renewal; '
                + SOURCE_REGISTER + '; ' + SOURCE_CALENDAR)
NO_CALENDAR_COMMENT = ('no calendar trigger: no road-vehicle type has a source-backed '
                       'calendar overhaul limit '
                       '(research-road-calendar-overhaul-2026-12-22)')
# The applied values the annual provision is measured from, read from ANCHOR_CSV.
APPLIED_FIELDS = ('initial_overhaul_cost', 'max_overhaul_cost',
                  'max_months_between_overhauls', 'max_distance_between_overhauls')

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
CONV_AVAILABILITY = 'direct: whole per cent of active service hours'


def rnd(x) -> int:
    """Half-up round to an integer, matching dat_pass.parse_number."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def clamp(x, lo, hi):
    return max(lo, min(hi, x))


# The class membership is transcribed from section 12 of the 2026 class report
# (research-road-overhauls.md), which is absent from the repository; the table is
# therefore cited from overhaul-redesign-pass-2026-12-14.md (see SOURCE_BASE).
# A stem is the vehicle-families.csv family with a trailing -<number>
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
# R02, R03, R27 and R28 carry the points revised in the 2026-12-14 pass; every other
# row is table 8.1 of the 2026 class report cited under SOURCE_BASE. The months and the
# months band are kept with the table; this pass writes months only for horses and the
# two human specialists.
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

# Class points that replace the ``CLASS_SPEC`` row for one fuel of one class. The class
# duty is not replaced: it stays that of the ``CLASS_SPEC`` row. The ``R05-diesel`` point
# is the Birkenhead Corporation full overhaul at 120,000 miles in 1948 (row R08 of
# ``research-engine-share-overhaul-2026-12-22.md``); 161,000 km is 100,000 miles and
# 241,402 km is 150,000 miles. The distance, calendar, rung and layover rows of that class
# are graded DERIVED: a measured anchor with the in-class factors and the residual
# applied to it.
POINT_OVERRIDES = {
    'R05-diesel': {'body_km': 193121, 'band': (161000, 241402), 'grade': 'DERIVED'},
}
# Engine intervals where a source gives an engine interval for that class and fuel. The
# ``R21-petrol`` point is the 1959 costing of a 10-cwt van: two replacement petrol
# engines in a 100,000-mile van life, 50,000 miles each (row R61 of
# ``research-petrol-diesel-engine-interval-2026-12-22.md``). The oil engine of that
# class outlasts the vehicle in the same source, so ``R21-diesel`` carries no engine
# point. The value is (historical km, grade).
ENGINE_POINTS = {
    'R21-petrol': (80467, 'STATED'),
}
# The applied availability pair of the battery bus is reinstated now that the object
# carries its distance estimate again. The value is (field, percentage).
AVAILABILITY_RESTORE = {
    'optare-solo-ev': ('minimum_availability', 90),
}

# Petrol-electric vehicles are electric in the .dat files but are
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
# Human-powered sections: name -> (game km, months, tenths of a game month).
HUMAN_SPEC = {
    'MailBike': (591, 60, 2),
    'post-boy': (0, 60, 2),
    'LivestockDrover': (0, 120, 2),
}
# The human specialists that keep the working-life months of the 2026-12-14 pass, graded
# ESTIMATE because no measured schedule exists. The other human-powered section writes 0
# months and keeps its distance trigger.
HUMAN_KEEP_MONTHS = {'post-boy', 'LivestockDrover'}

# --------------------------------------------------------------------- load

def is_horse(name: str, d: dict) -> bool:
    """The horse test of the 2026-12-14 generator: a ``bio`` section named for a horse."""
    return name in nonroad_horses or (
        d['dat_file'].startswith('bus/')
        and (d.get('engine_type') or '').lower() == 'bio'
        and 'horse' in name.lower())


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

# The applied interval and the applied overhaul event are read from the committed
# 2026-12-14 target CSV and not from the live tree. The live tree carries the values an
# earlier application of this pass wrote (calendar months 0 on every road object), and
# reading those back would make a second run differ from the first.
applied: dict[str, dict[str, str]] = {}
with ANCHOR_CSV.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        name = (row.get('base_name') or '').strip()
        field = (row.get('field') or '').strip()
        if name in live and field in APPLIED_FIELDS:
            applied.setdefault(name, {})[field] = (row.get('value') or '').strip()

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


def horse_key(name: str) -> int:
    """Look up the breed and duty working life in months for a horse section."""
    low = name.lower()
    for key in sorted(HORSE_MONTHS, key=len, reverse=True):
        if low.startswith(key.lower()):
            return HORSE_MONTHS[key]
    raise SystemExit('no horse duty key for ' + name)


def trim(x, nd=2) -> str:
    """A number printed without trailing zeros, so that it reads back as the same value."""
    s = '%.*f' % (nd, x)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s or '0'


def fuel_of(d: dict) -> str:
    """The fuel suffix of a class: the lower-cased ``engine_type``, or ``none``."""
    return (d.get('engine_type') or '').strip().lower() or 'none'


def base_class_of(name: str, d: dict, stem: str) -> str:
    """The overhaul class of a section before its fuel suffix."""
    if is_horse(name, d):
        return 'R33'
    if name in HUMAN_SPEC:
        return 'R34'
    klass = STEM_TO_CLASS.get(stem)
    if klass is None:
        raise SystemExit('no overhaul class for %s (stem %s)' % (name, stem))
    if stem in R16_LONG and klass == 'R16':
        klass = 'R16-long'
    return klass


def source_for(class_id: str, fuel: str) -> str:
    """The plain-path source list of a non-horse row."""
    parts = [SOURCE_BASE]
    if fuel in ('petrol', 'diesel'):
        parts.append(SOURCE_ENGINE)
    if class_id == 'R05-diesel':
        parts.append(SOURCE_SHARE)
    parts.append(SOURCE_CALENDAR)
    return '; '.join(parts)


def conversion_of(field: str) -> str:
    if field == 'max_distance_between_overhauls':
        return CONV_KM
    if field == 'max_months_between_overhauls':
        return CONV_MONTHS
    if 'overhaul_cost' in field:
        return CONV_COST
    if field == 'overhauls_before_max_cost':
        return CONV_COUNT
    if field == 'overhaul_month_tenths':
        return CONV_TENTHS
    return CONV_AVAILABILITY


def applied_months(name: str) -> int:
    """The applied 2026-12-14 calendar interval of a section, in months."""
    months = int(float(applied.get(name, {}).get('max_months_between_overhauls') or 0))
    if months <= 0:
        raise SystemExit('no applied 2026-12-14 calendar interval for ' + name)
    return months


def rescale_cost(name: str, interval_years: float):
    """Conserve the annual provision, keeping the existing initial-to-maximum ratio."""
    d = live[name]
    if name not in applied:
        raise SystemExit('no applied 2026-12-14 target for ' + name)
    cost = int(float(d.get('cost') or 0))
    old_init = int(float(applied[name].get('initial_overhaul_cost') or 0))
    old_max = int(float(applied[name].get('max_overhaul_cost') or 0))
    old_mean = (old_init + old_max) / 2.0
    old_years = applied_months(name) / 12.0
    if old_max > 0:
        ratio = old_init / old_max
    else:
        ratio = 0.5
    provision = old_mean / old_years
    new_mean = provision * interval_years
    n_init = rnd(2 * new_mean * ratio / (1 + ratio))
    n_max = rnd(2 * new_mean / (1 + ratio))
    cap = rnd(Decimal('0.40') * cost)
    capped = n_max > cap
    if capped:
        n_max = cap
        n_init = min(n_init, rnd(Decimal(str(n_max)) * Decimal(str(ratio))))
    n_init = max(1, min(n_init, n_max))
    basis = ('formula: annual provision conserved; P = old mean %s raw / %.4f years '
             '(the applied 2026-12-14 interval of %d months) = %.3f raw/year; new mean '
             'P x %.4f years = %.3f raw; existing init/max ratio %.3f; cap 0.40 x %d raw%s'
             % (trim(old_mean, 1), old_years, applied_months(name), provision,
                interval_years, new_mean, ratio, cost, ' binds' if capped else ' does not bind'))
    return n_init, n_max, basis


rows: list[dict] = []
seen: set[tuple[str, str, str]] = set()
values: dict[str, dict[str, int]] = {}
class_of: dict[str, str] = {}
base_of: dict[str, str] = {}
touched: list[str] = []


def emit(name, field, value, *, grade, basis, conversion, comment, klass, source,
         anchor='mid-life', anchor_years='', confidence='low'):
    d = live[name]
    key = (d['dat_file'], name, field)
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    seen.add(key)
    rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle', 'field': field,
        'value': str(value), 'grade': grade, 'basis': basis, 'source': source,
        'conversion': conversion, 'method': 'derived', 'confidence': confidence,
        'anchor': anchor, 'anchor_years': anchor_years, 'comment': comment,
        'class': klass, 'class_scope': 'live sections of the physical chassis in New/bus/',
        'class_share': '', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': klass,
    })


# ------------------------------------------------- classes, points and design keys
plans: dict[str, dict] = {}

for name in sorted(live, key=str.lower):
    d = live[name]
    cost = int(float(d.get('cost') or 0))
    if cost == 0:
        # A zero-price section is part of a coupled consist; it must never
        # pull its paid partner into the depot for a zero-price overhaul.
        continue
    stem = family_stem(name)
    base = base_class_of(name, d, stem)
    fuel = 'bio' if base in ('R33', 'R34') else fuel_of(d)
    class_id = '%s-%s' % (base, fuel)
    class_of[name] = class_id
    base_of[name] = base
    touched.append(name)
    if base in ('R33', 'R34'):
        continue

    spec_base = 'R16' if base == 'R16-long' else base
    _m_class, d_class, _m_band, d_band, omt = CLASS_SPEC[spec_base]
    if base == 'R16-long':
        # The later articulated tractors keep the longer researched event of the
        # 2026-12-14 generator; the class duty stays that of the R16 row.
        d_class = 180000
    body_km, band, point_grade = d_class, d_band, 'ESTIMATE'
    override = POINT_OVERRIDES.get(class_id)
    if override:
        body_km, band, point_grade = override['body_km'], override['band'], override['grade']
    engine_km, engine_grade = ENGINE_POINTS.get(class_id, (None, None))

    f_sub = 1.00
    sub_label = 'no in-class sub-duty'
    if spec_base in BUS_CLASSES:
        if 'trolley' in stem or (fuel == 'electric' and stem not in NON_TROLLEY_ELECTRIC):
            f_sub = 1.25
            band = (band[0] * 1.25, band[1] * 1.25)
            sub_label = 'trolleybus 1.25 x class point'
        elif stem in MINIBUS_STEMS:
            f_sub = 1.08
            sub_label = 'minibus in-class'
        elif 'double' in stem:
            f_sub = 0.93
            sub_label = 'double-deck in-class'
        else:
            f_sub = 1.00
            sub_label = 'single-deck in-class'
    elif spec_base in LORRY_CLASSES:
        weight = float(d.get('weight') or 0)
        if weight <= 7.5:
            f_sub, sub_label = 0.93, 'light rigid in-class'
        elif weight <= 18.0:
            f_sub, sub_label = 1.00, 'medium rigid in-class'
        else:
            f_sub, sub_label = 1.08, 'heavy rigid in-class'
    elif spec_base in TRAILER_CLASSES:
        body = by_name[name].get('body', 'general')
        if stem in FLATBED_STEMS and body == 'general':
            f_sub, sub_label = 1.05, 'flatbed trailer in-class'
        elif body != 'general':
            f_sub, sub_label = 0.92, 'specialist body trailer in-class'
        else:
            f_sub, sub_label = 1.00, 'box or curtain body trailer in-class'

    m, _key = maintenance_of(stem, name)
    f_rel = clamp(1.0 / math.sqrt(float(m)), 0.90, 1.10)
    engine_governs = engine_km is not None and engine_km < body_km
    if engine_governs:
        base_km = engine_km * f_sub * f_rel
        lo_f, hi_f = 0.94, 1.06
    else:
        base_km = clamp(body_km * f_sub * f_rel, band[0], band[1])
        lo_f = max(0.94, band[0] / base_km)
        hi_f = min(1.06, band[1] / base_km)
    plans[name] = {
        'spec_base': spec_base, 'body_km': body_km, 'band': band, 'point_grade': point_grade,
        'engine_km': engine_km, 'engine_grade': engine_grade, 'engine_governs': engine_governs,
        'f_sub': f_sub, 'sub_label': sub_label, 'm': m, 'f_rel': f_rel, 'base_km': base_km,
        'lo_f': lo_f, 'hi_f': hi_f, 'omt': omt,
    }

# The design key and the name-evident variant group of every paid road object come from
# the shared module; horses and human-powered sections never join a group.
design = design_keys(sorted(n for n in touched if n in plans), by_name)

# A name-evident variant group is one design, so every member of a group takes the same
# residual factor, which validate_road_overhaul.py requires. The residual range is
# [lo_f, hi_f], the part of the 0.94-1.06 range that keeps the event inside the class
# band. Two members of one group can have different class bands or different in-class
# factors, so the group takes the part of the range that every member's band allows.
design_range: dict[str, tuple[float, float]] = {}
narrowed_designs = []
for members in sorted({design[n][1] for n in plans}, key=lambda group: group[0].lower()):
    lo_f = max(plans[n]['lo_f'] for n in members)
    hi_f = min(plans[n]['hi_f'] for n in members)
    if lo_f > hi_f:
        raise SystemExit('no residual range shared by the design group %s'
                         % ', '.join(members))
    for n in members:
        design_range[n] = (lo_f, hi_f)
    if (lo_f, hi_f) != (0.94, 1.06):
        narrowed_designs.append((members, design[members[0]][0], lo_f, hi_f))


def factor_at(name: str, u: float) -> float:
    """The residual factor of an object at residual position ``u``."""
    lo_f, hi_f = design_range[name]
    return lo_f + (u + 1.0) / 2.0 * (hi_f - lo_f)


def position_at(name: str, factor: float) -> float:
    """The residual position in [-1, +1] that gives an object the residual ``factor``."""
    lo_f, hi_f = design_range[name]
    return -1.0 + 2.0 * (factor - lo_f) / (hi_f - lo_f)


def written_at(name: str, u: float) -> int:
    """The written game kilometres of an object at residual position ``u``."""
    return rnd(Decimal(str(plans[name]['base_km'] * factor_at(name, u))) / KM_FACTOR)


def inside_band(name: str, km: int) -> bool:
    """Whether written game kilometres lie inside the object's own class band.

    An event governed by an engine point carries no band of its own: the class band
    belongs to the chassis-and-body point, which does not govern that event.
    """
    plan = plans[name]
    if plan['engine_governs']:
        return True
    lo, hi = Decimal(str(plan['band'][0])), Decimal(str(plan['band'][1]))
    return lo <= Decimal(km) * KM_FACTOR <= hi


# ------------------------------------------------------------ collision avoidance
# The candidate position of a moved write sits this far inside the rounding threshold,
# so that the rounded value is not decided by floating-point noise at the threshold.
COLLISION_EPS = 1e-6   # game km
road_names = [n for n in touched if n in plans]
key_of = {n: design[n][0] for n in road_names}
hashed_position = {key: fnv1a_u(key) for key in set(key_of.values())}
final_position = dict(hashed_position)
accepted_by_key: dict[str, list[str]] = defaultdict(list)
keys_at_value: dict[tuple[str, int], set[str]] = defaultdict(set)
unresolved: list[tuple[str, str]] = []


def other_keys_at(name: str, km: int) -> set[str]:
    """The design keys already accepted at the class and written distance of ``name``."""
    return keys_at_value.get((class_of[name], km), set()) - {key_of[name]}


for name in road_names:
    key = key_of[name]
    km = written_at(name, final_position[key])
    if other_keys_at(name, km):
        start = written_at(name, hashed_position[key])
        candidates = []
        step = 1
        while True:
            target = start + step - 0.5 + COLLISION_EPS
            u = position_at(name, target * float(KM_FACTOR) / plans[name]['base_km'])
            if u > 1.0:
                break
            candidates.append(u)
            step += 1
        step = 1
        while True:
            target = start - step + 0.5 - COLLISION_EPS
            u = position_at(name, target * float(KM_FACTOR) / plans[name]['base_km'])
            if u < -1.0:
                break
            candidates.append(u)
            step += 1
        own_free = False
        chosen = None
        for u in candidates:
            km_u = written_at(name, u)
            if not inside_band(name, km_u) or other_keys_at(name, km_u):
                continue
            own_free = True
            mates_ok = True
            for mate in accepted_by_key[key]:
                km_mate = written_at(mate, u)
                if not inside_band(mate, km_mate) or other_keys_at(mate, km_mate):
                    mates_ok = False
                    break
            if mates_ok:
                chosen = u
                break
        if chosen is None:
            reason = ('no distinct integer inside the allowed residual range'
                      if not own_free else
                      'every distinct integer collides for another object of the same design')
            unresolved.append((name, reason))
        else:
            for mate in accepted_by_key[key]:
                keys_at_value[(class_of[mate],
                               written_at(mate, final_position[key]))].discard(key)
            final_position[key] = chosen
            for mate in accepted_by_key[key]:
                keys_at_value[(class_of[mate], written_at(mate, chosen))].add(key)
            km = written_at(name, chosen)
    keys_at_value[(class_of[name], km)].add(key)
    accepted_by_key[key].append(name)

# Every object of a moved design key moves with it. The pair is (hashed factor, final
# factor) of the object, which the interval rows state as the collision-avoidance clause.
moved_residual = {n: (factor_at(n, hashed_position[key_of[n]]),
                      factor_at(n, final_position[key_of[n]]))
                  for n in road_names
                  if final_position[key_of[n]] != hashed_position[key_of[n]]}
left_keys = {key_of[n] for n, _reason in unresolved}
for (klass, km), keys in keys_at_value.items():
    if len(keys) > 1 and not keys <= left_keys:
        raise SystemExit('unresolved collision between %s at %d game km in %s'
                         % (sorted(keys), km, klass))

# --------------------------------------------------------------- target rows
for name in touched:
    d = live[name]
    base = base_of[name]
    class_id = class_of[name]
    cost = int(float(d.get('cost') or 0))
    stem = family_stem(name)
    if base == 'R33':
        source = HORSE_SOURCE
    elif base == 'R34':
        source = source_for(class_id, 'bio')
        if name in HUMAN_KEEP_MONTHS:
            source = source + '; ' + SOURCE_REGISTER
    else:
        source = source_for(class_id, fuel_of(d))

    if base == 'R33':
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
                  'and the forum snippets #116/#186/#190; the register row is %s; '
                  'qualitative maintenance x%s does not alter a measured replacement life'
                  % (cost, months, SOURCE_REGISTER, str(m)))
        for field, value in vals.items():
            comment = ('horse replacement: %d months, event = %d raw, zero distance'
                       % (months, cost))
            emit(name, field, value, grade='MEASURED' if field == 'initial_overhaul_cost'
                 else 'ESTIMATE', basis=hbasis, conversion=conversion_of(field),
                 comment=comment, klass=class_id,
                 anchor_years='working life %d months' % months, source=source)
        continue

    if base == 'R34':
        mdbo, months, omt = HUMAN_SPEC[name]
        applied_interval_months = applied_months(name)
        if name not in HUMAN_KEEP_MONTHS:
            months = 0
        n_init = int(float(applied[name].get('initial_overhaul_cost') or 0))
        n_max = int(float(applied[name].get('max_overhaul_cost') or 0))
        vals = dict(max_distance_between_overhauls=mdbo,
                    max_months_between_overhauls=months,
                    overhauls_before_max_cost=1, overhaul_month_tenths=omt,
                    initial_overhaul_cost=n_init, max_overhaul_cost=n_max)
        values[name] = vals
        if months > 0:
            hbasis = ('formula: human-specialist working life in class %s (engine_type bio): '
                      '%d months and 0 game km, the in-class estimate of the 2026-12-14 '
                      'pass; no measured bicycle or drover fleet schedule exists, so the '
                      'field is estimated and not omitted ([USER-DIRECTION:2026-12-22]); '
                      'the register row is %s; the interval is unchanged, so the applied '
                      'event %d/%d raw is unchanged'
                      % (class_id, months, SOURCE_REGISTER, n_init, n_max))
            anchor_years = 'working-life estimate'
        else:
            hbasis = ('formula: human-powered class %s keeps the %d game km distance '
                      'trigger of the 2026-12-14 pass and writes 0 months, because no '
                      'road-vehicle type has a source-backed calendar overhaul limit '
                      '(research-road-calendar-overhaul-2026-12-22.md); no class duty '
                      'exists for a human-powered object, so the interval stays the '
                      'applied 2026-12-14 interval of %d months and the applied event '
                      '%d/%d raw is unchanged'
                      % (class_id, mdbo, applied_interval_months, n_init, n_max))
            anchor_years = 'applied 2026-12-14 interval'
        summary = ('%s: %d game km, %d months, %d rungs, %d tenths, %d/%d raw events'
                   % (class_id, mdbo, months, 1, omt, n_init, n_max))
        for field, value in vals.items():
            comment = NO_CALENDAR_COMMENT if (field == 'max_months_between_overhauls'
                                              and months == 0) else summary
            emit(name, field, value, grade='ESTIMATE', basis=hbasis,
                 conversion=conversion_of(field), comment=comment, klass=class_id,
                 anchor_years=anchor_years, source=source)
        continue

    plan = plans[name]
    spec_base = plan['spec_base']
    # The class duty is the class point of CLASS_SPEC over its months, taken from the
    # original row: a fuel override of the point does not change the duty the annual
    # provision is measured against, and R16-long takes the duty of the R16 row.
    duty = CLASS_SPEC[spec_base][1] / (CLASS_SPEC[spec_base][0] / 12.0)
    design_key, group_members = design[name]
    u = final_position[design_key]
    lo_f, hi_f = design_range[name]
    f_res = factor_at(name, u)
    event = plan['base_km'] * f_res
    mdbo = rnd(Decimal(str(event)) / KM_FACTOR)
    interval_years = mdbo * float(KM_FACTOR) / duty
    f_all = event / plan['body_km']
    band = plan['band']
    if plan['engine_governs']:
        governs = 'engine point %d km governs' % plan['engine_km']
        band_clause = ('the class band %g-%g km belongs to the chassis-and-body point and '
                       'not to this engine-governed event' % band)
        row_grade = plan['engine_grade']
    else:
        governs = 'chassis-and-body point governs'
        band_clause = 'class band %g-%g km' % band
        row_grade = plan['point_grade']
    if len(group_members) > 1:
        variant_clause = 'shared by name-evident variants ' + ', '.join(group_members)
    else:
        variant_clause = 'no name-evident variant'
    if name in moved_residual:
        move_clause = ('; collision-avoidance: residual moved from %.4f to %.4f'
                       % moved_residual[name])
    else:
        move_clause = ''
    interval_basis = (
        'formula: class %s point %d historical km at class duty %s km/yr; %s factor %.2f; '
        'reliability factor 1/sqrt(%s)=%.4f; residual on design key %s factor %.4f %s; '
        'combined %.4f; %s; gives %d game km and %.4f years; %s%s'
        % (class_id, plan['body_km'], trim(duty, 6), plan['sub_label'], plan['f_sub'],
           str(plan['m']), plan['f_rel'], design_key, f_res, variant_clause, f_all,
           governs, mdbo, interval_years, band_clause, move_clause))
    if (lo_f, hi_f) != (0.94, 1.06):
        range_note = ('; design residual range %.4f-%.4f, the part of the range that the '
                      'class band allows' % (lo_f, hi_f))
    else:
        range_note = ''
    obm = 1 if interval_years < 2 else (2 if interval_years < 5 else 3)
    n_init, n_max, cbasis = rescale_cost(name, interval_years)
    vals = dict(max_distance_between_overhauls=mdbo,
                max_months_between_overhauls=0,
                overhauls_before_max_cost=obm, overhaul_month_tenths=plan['omt'],
                initial_overhaul_cost=n_init, max_overhaul_cost=n_max)
    values[name] = vals
    summary = ('%s: %d game km, 0 months, %d rungs, %d tenths, %d/%d raw events%s'
               % (class_id, mdbo, obm, plan['omt'], n_init, n_max, range_note))
    for field, value in vals.items():
        if 'overhaul_cost' in field:
            basis, grade, comment = cbasis, 'ESTIMATE', summary
        else:
            basis, grade = interval_basis, row_grade
            comment = (NO_CALENDAR_COMMENT if field == 'max_months_between_overhauls'
                       else summary)
        emit(name, field, value, grade=grade, basis=basis, conversion=conversion_of(field),
             comment=comment, klass=class_id,
             anchor_years='class duty %s km/yr' % trim(duty, 6), source=source)

    if name in AVAILABILITY_RESTORE:
        field, value = AVAILABILITY_RESTORE[name]
        abasis = ('formula: the engine charges downtime against active service hours; the '
                  'applied starting and minimum availability pair was flattened only while '
                  'this object had no distance trigger, and the distance estimate is now '
                  'written, so the applied pair is reinstated with minimum availability %d'
                  % value)
        emit(name, field, value, grade='DERIVED', basis=abasis,
             conversion=CONV_AVAILABILITY,
             comment='applied availability pair reinstated with the distance estimate',
             klass=class_id, anchor='fleet-average', anchor_years='class cycle',
             source=source)

# ---------------------------------------------------- special-body trailer floor
# Every special body on a trailer stem must cost at least as much as the highest general
# body on that stem, for both ends of the overhaul event. The new cost values replace the
# rows already emitted for those two fields; appending new rows here would leave duplicate
# (base_name, field) pairs.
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

# The class share is the number of in-scope sections of the class over the bus sections.
class_counts = Counter(class_of[n] for n in touched)
for row in rows:
    share = 100.0 * class_counts[row['class']] / max(1, len(bus))
    row['class_share'] = str(round(min(25.0, share), 2))

# ------------------------------------------------------------------- assertions
for name in touched:
    d = live[name]
    v = values[name]
    cost = int(float(d.get('cost') or 0))
    if v['max_overhaul_cost'] < v['initial_overhaul_cost']:
        raise SystemExit('inverted overhaul cost for ' + name)
    if v['max_distance_between_overhauls'] < 0 or v['max_months_between_overhauls'] < 0:
        raise SystemExit('negative interval for ' + name)
    if base_of[name] not in ('R33', 'R34'):
        if v['max_months_between_overhauls'] != 0:
            raise SystemExit('calendar trigger on a road class object: ' + name)
        if v['max_distance_between_overhauls'] <= 0:
            raise SystemExit('no distance trigger on a road class object: ' + name)
    if base_of[name] != 'R33' and v['max_overhaul_cost'] > rnd(Decimal('0.40') * cost) \
            and not any(r['base_name'] == name and r['field'] == 'max_overhaul_cost'
                        and 'floor' in r['comment'] for r in rows):
        raise SystemExit('overhaul cap breach for ' + name)

with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    w.writerows(rows)

# ---------------------------------------------------------------------- summary
by_class = Counter(class_of[n] for n in touched)
before = Counter(applied[n].get('max_distance_between_overhauls', '') for n in touched)
after = Counter(str(values[n]['max_distance_between_overhauls']) for n in touched)
print('wrote %d rows for %d sections (%d classes) to %s'
      % (len(rows), len(touched), len(by_class), OUT.relative_to(NEW)))
print('sections by class: ' + ', '.join('%s=%d' % kv for kv in sorted(by_class.items())))
print('trailer specialist bodies floored: %d' % floor_count)
print('distinct max_distance_between_overhauls: %d in 2026-12-14 -> %d after'
      % (len(before), len(after)))
multi_groups = sorted({design[n][1] for n in design if len(design[n][1]) > 1},
                      key=lambda group: group[0].lower())
print('name-evident variant groups: %d' % len(multi_groups))
for group in multi_groups:
    print('  %s -> key %s' % (', '.join(group), design[group[0]][0]))
print('designs whose residual range is narrower than 0.94-1.06: %d' % len(narrowed_designs))
for members, key, lo_f, hi_f in narrowed_designs:
    print('  %s -> key %s, range %.4f-%.4f' % (', '.join(members), key, lo_f, hi_f))
# A member whose own class band would allow a wider range takes the narrower range of
# the group, so that every member of the group carries one residual factor.
narrowed_members = [n for n in sorted(design_range, key=str.lower)
                    if len(design[n][1]) > 1
                    and (plans[n]['lo_f'], plans[n]['hi_f']) != design_range[n]]
print('members of a variant group whose own residual range is wider than the group '
      'range: %d%s' % (len(narrowed_members),
                       (': ' + ', '.join(narrowed_members)) if narrowed_members else ''))

road_classes = sorted(k for k in by_class if not k.startswith(('R33', 'R34')))
r05_diesel = [n for n in touched if class_of[n] == 'R05-diesel']
print('R05-diesel: %d objects, %d distinct written distances'
      % (len(r05_diesel), len({values[n]['max_distance_between_overhauls'] for n in r05_diesel})))
shared_total = 0
shared_lines = []
for klass in road_classes:
    members = [n for n in touched if class_of[n] == klass]
    keys_by_km = defaultdict(set)
    for n in members:
        keys_by_km[values[n]['max_distance_between_overhauls']].add(design[n][0])
    count = sum(1 for n in members
                if len(keys_by_km[values[n]['max_distance_between_overhauls']]) > 1)
    if count:
        shared_lines.append('%s=%d' % (klass, count))
    shared_total += count
print('objects whose written distance equals that of another object of the same class '
      'with a different design key: %d (%s)' % (shared_total, ', '.join(shared_lines)))
moved_by_class = Counter(class_of[n] for n in moved_residual)
print('objects whose residual was moved by collision-avoidance: %d (%s)'
      % (len(moved_residual),
         ', '.join('%s=%d' % kv for kv in sorted(moved_by_class.items()))))
for n in sorted(moved_residual, key=str.lower):
    print('  moved %-30s %-16s %d -> %d game km, residual %.4f -> %.4f'
          % (n, class_of[n], written_at(n, hashed_position[key_of[n]]),
             values[n]['max_distance_between_overhauls'], moved_residual[n][0],
             moved_residual[n][1]))
print('collisions left unresolved: %d' % len(unresolved))
for n, reason in unresolved:
    print('  unresolved %-30s %-16s %d game km: %s'
          % (n, class_of[n], values[n]['max_distance_between_overhauls'], reason))

REPORT_NAMES = [
    'leyland-cub-kpz1', 'leyland-cub-kpz1-diesel', 'daimler-cp6-double',
    'daimler-cog5-double', 'DennisDominatorTrolley', 'optare-solo-ev', 'post-boy',
    'LivestockDrover', 'MailBike', 'MorrisJ4Cool', 'optare-solo-sr', 'volvo-b10m-coach',
]
for name in REPORT_NAMES:
    if name not in values:
        print('report %-26s not in scope' % name)
        continue
    d = live[name]
    v = values[name]
    a = applied.get(name, {})
    print('report %-24s %-16s live km %s months %s costs %s/%s | 2026-12-14 km %s months %s '
          'costs %s/%s | new km %d months %d rungs %d tenths %d costs %d/%d'
          % (name, class_of[name],
             (d.get('max_distance_between_overhauls') or '0'),
             (d.get('max_months_between_overhauls') or '0'),
             (d.get('initial_overhaul_cost') or '0'), (d.get('max_overhaul_cost') or '0'),
             a.get('max_distance_between_overhauls', ''),
             a.get('max_months_between_overhauls', ''),
             a.get('initial_overhaul_cost', ''), a.get('max_overhaul_cost', ''),
             v['max_distance_between_overhauls'], v['max_months_between_overhauls'],
             v['overhauls_before_max_cost'], v['overhaul_month_tenths'],
             v['initial_overhaul_cost'], v['max_overhaul_cost']))
