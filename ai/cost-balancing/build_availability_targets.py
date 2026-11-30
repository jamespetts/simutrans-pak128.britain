# -*- coding: utf-8 -*-
"""Build the availability `.dat` targets from the class table.

The class table is `availability_classes.py`; the field definition, the class rule and the target
schema are in `New/ai/evidence-standards.md`; the class scopes are in the ten area reports.

The script parses every compiled vehicle section, assigns it to a class by the report's matching
rule, computes the class's share of its waytype and traction type, and writes one row per object and
field for `dat_pass.py`. An object whose class has no value is left at the engine default of 100 and
is listed as unmatched or unavailable.

Usage:
    py -3 New/ai/cost-balancing/build_availability_targets.py
    py -3 New/ai/cost-balancing/build_availability_targets.py --out ai/temp/availability.csv
"""
from __future__ import annotations

import argparse
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

from availability_classes import BUDGETS, INTERP
from dat_pass import NEW
from build_wear_targets import FOLDERS, Veh, first, sections

# Fields the target file carries, in the evidence-standards order.
COLUMNS = ['dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
           'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'class', 'class_scope',
           'class_share', 'status', 'approved_by', 'approved_date', 'comment', 'value_low',
           'value_high']

CATERING_RE = re.compile(r'sleep|dining|restaurant|buffet|kitchen|pullman|saloon|royal', re.I)
VAN_RE = re.compile(r'\bvan\b|van-|-van|transit|sherpa|maestro|minor|marina|\bj4\b|\bld\b|escort|'
                    r'15-?cwt|30-?cwt', re.I)
ARTIC_RE = re.compile(r'artic|tractor|crusader|handyman|highwayman|roadtrain', re.I)
BLACKPOOL = {'Blackpool-Balloon', 'Blackpool-Brush', 'Blackpool-Coronation',
             'Blackpool-ProgressTwin-Power', 'Blackpool-ProgressTwin-Trailer', 'Blackpool-Jubilee',
             'Blackpool-Centenary'}
# Files whose powered sections the pakset tags as mail rather than as a locomotive. The Class 43
# power car carries freight=Post and a 150-mail payload, so the freight field cannot separate it
# from a multiple unit; the rail-traction report lists 43 and 43Rear as Type 4 diesel locomotives.
LOCO_FILES = {'br-cl43'}


def stem(v: Veh) -> str:
    return Path(v.dat_file).stem.lower()


def as_int(text: str, default: int = 0) -> int:
    try:
        return int(float(str(text).strip()))
    except (TypeError, ValueError):
        return default


def as_float(text: str, default: float = 0.0) -> float:
    try:
        return float(str(text).strip())
    except (TypeError, ValueError):
        return default


# --- The interpolated values, shifted with their anchors -----------------------------------------

INTERP_VALUES: dict[str, dict] = {}
for _i, (_cls, _name, _area, _point, _low, _high, _anchors, _conf) in enumerate(INTERP):
    _deltas = [BUDGETS[a].delta() for a in _anchors if a in BUDGETS]
    _d = int(round(sum(_deltas) / len(_deltas))) if _deltas else 0
    INTERP_VALUES[_name] = {
        'key': f'interp:{_name}', 'name': _name, 'class': _cls, 'grade': 'ESTIMATE',
        'method': 'interpolated' if _i != 51 else 'derived', 'confidence': _conf,
        'anchor': 'mid-life', 'value': int(round(_point + _d)),
        'low': int(round(_low + _d)), 'high': int(round(_high + _d)), 'delta': _d,
        'source': 'wear-availability-interpolations.csv',
    }
INTERP_VALUES['Airship']['method'] = 'derived'


def interp(name: str, scope: str, anchor_note: str) -> tuple[str, str, str]:
    """Return the class key, scope and basis note for an interpolated class."""
    row = INTERP_VALUES[name]
    moved = '' if row['delta'] == 0 else f'; anchored at {row["delta"]:+d} for the netted overhaul'
    return row['key'], scope, (f'Interpolated value from wear-availability-interpolations.csv, '
                               f'method {row["method"]}{moved}. {anchor_note}')


# --- Classification ------------------------------------------------------------------------------

def classify(v: Veh, kinds: dict[str, str]) -> tuple[str, str, str] | None:
    """Return (class key, class scope, share group) for one section, or None if unmatched."""
    wt = first(v, 'waytype').lower()
    et = first(v, 'engine_type').lower()
    freight = first(v, 'freight')
    name = v.name
    low = (name + ' ' + v.dat_file).lower()
    intro = as_int(first(v, 'intro_year'))
    power = as_float(first(v, 'power'))
    kind = kinds.get(v.dat_file, '')
    passenger = freight in ('Passagiere', 'Post')

    if v.dat_file.startswith('boats/holds/'):
        return None

    # Bio: horses and human-powered vehicles, in every waytype.
    if et == 'bio':
        if re.search(r'boat.?horses', low):
            return 'bio.canal', 'BoatHorsesSingle, BoatHorsesFly', 'bio'
        if 'tram-horse' in low:
            return 'bio.tram', 'tram-horse-*', 'bio'
        if 'rail-horse' in low or ('horse' in low and wt in ('track', 'narrowgauge_track')):
            return interp('Rail shunting horse', 'rail-horse-*, waytype=track, engine_type=bio',
                          'Between the heavy draught horse and the tram horse.')
        if 'narrowgauge-horse' in low:
            return interp('Narrow-gauge line horse', 'narrowgauge-horse-*',
                          'Between the heavy draught horse and the tram horse.')
        if 'pack-horse' in low or 'packhorse' in low:
            return interp('Pack horse', 'pack-horse-*', 'Between the tram horse and the stage-coach horse.')
        if 'pony' in low:
            return interp('Pony', 'road-horse-pony-single, road-horse-pony-double',
                          'At the lower bound of the horse range, by the tram horse.')
        if re.search(r'coach|hackney|cleveland', low) and 'horse' in low:
            return 'bio.stage-coach', 'the four road-horse coach objects', 'bio'
        if re.search(r'bicycle|bike', low):
            return interp('Bicycle', 'MailBike', 'At the lower bound of the horse range; a human analogue.')
        if re.search(r'post-boy|postboy', low):
            return interp('Post boy', 'post-boy', 'At the lower bound of the horse range; a human analogue.')
        if re.search(r'drover|livestock_driver|livestock-driver', low):
            return interp('Livestock drover', 'LivestockDrover',
                          'At the lower bound of the horse range; a human analogue.')
        if re.search(r'skiff|wherry', low):
            return interp('Skiff wherry', 'skiff-wherry-*',
                          'At the lower bound of the horse range; a human analogue.')
        if re.search(r'shire|clydesdale|irish|freisian|friesian|draught|dray', low):
            return 'bio.heavy', 'Shire, Clydesdale, Irish Draught, Friesian double', 'bio'
        return None

    # Water.
    if wt == 'water':
        s = stem(v)
        if re.search(r'great-(western|britain|eastern)|rms-columba', s):
            return 'ship.passenger-liner', 'SSGreatWestern, SSGreatBritain, SSGreatEastern, RMSColumba and mail variants', 'ship'
        if 'clan-line' in s:
            key = 'ship.deep-sea-cargo-1914' if intro < 1945 else 'ship.deep-sea-cargo-1945'
            return key, 'ClanLineSteamer*', 'ship'
        if re.search(r'^ps-|^tss-|paddle-steamer|screw-steamship|clyde-steamer|secr-queen|'
                     r'sr-isle-of-thanet|sr-invicta|^stem-river|river-steamer', s):
            if re.search(r'river', s):
                return 'ship.river-steamer', 'the four river steamers', 'ship'
            key = 'ship.coastal-passenger-1850'
            if intro >= 1945:
                key = 'ship.coastal-passenger-1945'
            elif intro >= 1914:
                key = 'ship.coastal-passenger-1914'
            return key, 'the passenger steamers', 'ship'
        if re.search(r'puffer|cargo-steamer|seine-netter', s):
            key = 'ship.coastal-cargo-1850'
            if intro >= 1945:
                key = 'ship.coastal-cargo-1945'
            elif intro >= 1914:
                key = 'ship.coastal-cargo-1914'
            return key, 'ClydePuffer*, ClydeCargoSteamer, SeineNetterSteam', 'ship'
        if re.search(r'handysize|european-freight', s):
            key = 'ship.motor-cargo-1945' if intro < 1976 else 'ship.motor-cargo-1976'
            return key, 'Handysize*, TTEuropeanFreight, POSuperEuropeanFreight', 'ship'
        if re.search(r'ferry|island|^loch$|superloch|balmoral|lochfyne|btc-lord-warden|riverbus|'
                     r'river-runner|^pride|^spirit|mixed', s):
            key = 'ship.diesel-ferry-1945' if intro < 1976 else 'ship.diesel-ferry-1976'
            return key, 'the ferries', 'ship'
        if re.search(r'hsc-|incat|mdv-1200|hss-1500|hydrocat', s):
            return interp('Fast craft', 'HSC-*, Incat*, MDV-1200*, HSS-1500*, FBM-Hydrocat',
                          'Between the diesel ferry and the modern motor cargo ship.')
        if re.search(r'sr-n4|sr-n6|ap1-88|bht-|hover', s):
            return interp('Hovercraft', 'SR-N4-*, SR-N6-*, BHC-AP1-88*, BHT-*',
                          'At the lower bound of the diesel ferry range, for the skirt and water-jet burden.')
        if re.search(r'narrowboat', s):
            if et == 'steam':
                return 'ship.narrowboat-steam', 'SteamNarrowboat*, SteamNarrowboatTug', 'ship'
            if et in ('diesel', 'semi-diesel'):
                return 'ship.narrowboat-diesel', 'SemiDieselNarrowboat*, DieselNarrowboat*', 'ship'
            return 'ship.narrowboat-horse', 'the unpowered narrowboats and MarketNarrowboat', 'ship'
        if re.search(r'diesel-barge|light-barge', s):
            return 'ship.wide-barge-motor', 'DieselBarge*, LightweightDieselBarge*', 'ship'
        if re.search(r'sailing-barge', s):
            return 'ship.wide-barge-sail', 'ThamesSailingBarge*', 'ship'
        if 'keel' in s:
            return 'ship.keel', 'HumberKeel*', 'ship'
        if 'wherry' in s or 'skiff' in s:
            return 'ship.wherry', 'NorfolkWherry*, skiff-wherry-*', 'ship'
        if re.search(r'dumb-barge|tug-barges', s):
            return 'ship.dumb-barge-wide', 'WoodenHullDumbBarge*, SteelHullDumbBarge*, TugBarge*', 'ship'
        if re.search(r'box-boat|tub-boat|flyboat|market-barge|packet-barge', s):
            return 'ship.dumb-barge-canal', 'BoxBoat*, TubBoat*, Flyboat*, MarketBarge, PacketBarge', 'ship'
        if re.search(r'tug|pusher', s):
            return 'ship.tug', 'WoodenPaddleTug, IronSteamTug, SteamBargeTug, DieselTug, BantamPusher', 'ship'
        if et == 'sail':
            return 'ship.sailing-1750', 'the deep-sea sailing vessels', 'ship'
        return 'ship.dumb-barge-wide', 'unpowered wide hull', 'ship'

    # Air.
    if wt == 'air':
        s = stem(v)
        if 'zeppelin' in s:
            return interp('Airship', 'names containing zeppelin', 'A component budget, not an aircraft interpolation.')
        if re.search(r'dc-?2|dc-?3|dc-?4|c-54|l-?049|ambassador|bristol-type-170|viking|boeing-247|boeing-307',
                     s):
            return 'air.piston', 'DC-2/3/4, C-54, L-049, Ambassador, Bristol 170, Viking', 'air'
        if re.search(r'dc-?6|dc-?7|l-?1049|l-?1649|boeing-377', s):
            return 'air.large-piston', 'DC-6/6B, DC-7/7C, L-1049C/G, L-1649, Boeing 377', 'air'
        if re.search(r'viscount|fokker-f|bae-atp|atr-|vanguard|britannia|electra', s):
            return 'air.turboprop', 'Viscount, F27/F50, ATP, ATR 42/72, Vanguard, Britannia, Electra', 'air'
        if re.search(r'comet|caravelle|convair|boeing-727|trident|bac-1-11|dc-8', s):
            return 'air.narrowbody-1', 'Comet, Caravelle, Convair 880/990, 727, Trident, One-Eleven, DC-8', 'air'
        if re.search(r'airbus-a3|boeing-737|bae-146|embraer|erj-145', s):
            return 'air.narrowbody-modern', 'A318/A319/A320/A321, 737, BAE 146, Embraer', 'air'
        if re.search(r'boeing-707|boeing-747|boeing-787|tristar|vc-?10|concorde', s):
            return 'air.widebody', '707, 747, 787, Tristar, VC10, Concorde', 'air'
        if re.search(r'beechcraft|aero-commander|otter|do-228|metroliner|king-air', s):
            return interp('Light aircraft', 'Beechcraft 18/1900, Aero Commander, Otter, Do 228, Metro, King Air',
                          'Between the piston airliner and the turboprop.')
        if intro and intro < 1945:
            return interp('Pre-1945 aircraft', 'the remaining names introduced before 1945',
                          'At the lower bound of the piston range.')
        return interp('Light aircraft', 'the light and regional types', 'Between the piston and the turboprop.')

    # Road.
    if wt == 'road':
        if not et:
            if CATERING_RE.search(name) or re.search(r'cart|wagon|coach|omnibus|hackney|hansom', low):
                if re.search(r'omnibus', low):
                    return 'bio.omnibus', 'OmnibusSingle, omnibus-single-small, OmnibusDoubleGardenseat and the knifeboard pair', 'road-goods'
                if re.search(r'cart', low):
                    return interp('Horse-drawn cart', 'the horse-drawn carts', 'At the mid road range; no source.')
                if re.search(r'coach', low):
                    return interp('Horse-drawn passenger vehicle', 'the stage and mail coaches',
                                  'At the mid road range; no source.')
                return interp('Horse-drawn vehicle (stage coach, hackney cab, wagon, narrowboat)',
                              'the horse-drawn goods wagons', 'At the mid road range; no source.')
            if re.search(r'trailer|artic|amazon|eagle', low):
                return interp('Motor trailer', 'the unpowered motor trailers', 'At the upper road range; no engine.')
            return interp('Motor trailer', 'the unpowered trailers', 'At the upper road range; no engine.')
        if et == 'electric' and passenger:
            return interp('Trolleybus', 'engine_type=electric; passenger', 'Between the bus and the electric range.')
        if passenger:
            if 'coach' in low:
                return interp('Coach', 'passenger objects with coach in the name', 'Within the bus and lorry range.')
            livery = (v.fields.get('liverytype[0]') or [''])[0]
            london = livery.lower().startswith(('lt', 'london'))
            if et == 'diesel' and london and 1947 <= intro <= 1986:
                return 'road.london-bus', ('liverytype[0] begins LT or London; engine_type=diesel; '
                                           'freight=Passagiere; name without coach; introduced 1947-1986'), 'road-passenger'
            tall = first(v, 'is_tall') == '1'
            if et == 'diesel' and 1945 <= intro <= 1986:
                return interp('Provincial diesel double-deck bus' if tall else 'Provincial diesel single-deck bus',
                              'not London livery; diesel; is_tall=%d; introduced 1945-1986' % tall,
                              'Against the London diesel bus and the road range.')
            if et in ('petrol', 'steam') and intro < 1945:
                return interp('Early petrol double-deck bus' if tall else 'Early petrol single-deck bus',
                              'petrol; is_tall=%d; introduced before 1945' % tall,
                              'At the lower road bound, next to the BRS lorry.')
            if intro >= 1987:
                return interp('Modern double-deck bus' if tall else 'Modern single-deck bus',
                              'introduced 1987 or later; is_tall=%d; not coach' % tall,
                              'Against the London diesel bus and the modern curve.')
            return interp('Provincial diesel single-deck bus', 'the remaining passenger diesel vehicles',
                          'Against the London diesel bus and the road range.')
        # Goods.
        if et == 'steam':
            return interp('Steam road wagon', 'engine_type=steam on the road', 'At the lower road range.')
        if VAN_RE.search(low):
            return interp('Van', 'the van name list', 'Within the rigid lorry range and the modern curve.')
        if ARTIC_RE.search(low):
            return interp('Articulated lorry', 'goods; engine fitted; articulated', 'Within the rigid lorry range.')
        if 1945 <= intro <= 1960:
            return 'road.brs-lorry', 'goods; engine fitted; rigid; introduced 1945-1960', 'road-goods'
        if intro and intro < 1945:
            return 'road.rigid-pre45', 'goods; engine fitted; rigid; introduced before 1945', 'road-goods'
        if intro >= 1961:
            return interp('Rigid lorry, 1961-2026', 'goods; rigid; introduced 1961 or later',
                          'Between the BRS lorry and the pre-1945 lorry.')
        return interp('Rigid lorry, 1961-2026', 'goods; rigid', 'Between the BRS lorry and the pre-1945 lorry.')

    # Trams.
    if wt == 'tram_track':
        if name in BLACKPOOL:
            return 'tram.blackpool', 'the seven Blackpool traditional electric cars', 'tram'
        if et == 'steam':
            return 'traction.TR1', 'kitson-standard-1/2/3, merryweather-standard-1/2, wilkinson-engine', 'tram'
        if et == 'electric':
            if intro and intro < 1950:
                return 'traction.TR2', 'electric trams introduced before 1950', 'tram'
            if intro >= 1990:
                return 'traction.TR4', 'electric trams and LRVs introduced 1990 or later', 'tram'
            return None
        return None

    # Rail.
    if wt in ('track', 'narrowgauge_track', 'maglev_track'):
        if kind == 'steam':
            if power <= 0 or 'tender' in name.lower():
                return None
            s = stem(v)
            if 'lner-a4' in s:
                return 'steam.A4', 'lner-a4.dat and the livery duplicate', 'steam'
            if 'gwr-castle' in s:
                return 'steam.castle', 'gwr-castle.dat', 'steam'
            if 'lms-princess-royal' in s:
                return 'steam.princess', 'lms-princess-royal.dat', 'steam'
            if 'gwr-saint' in s:
                return 'steam.saint', 'gwr-saint.dat and the superheated variant', 'steam'
            if 'sr-mn-4-6-2' in s:
                return 'steam.mn', 'sr-mn-4-6-2.dat and the rebuilt variant', 'steam'
            if s == 'br-8p':
                return 'steam.8p', 'br-8p.dat', 'steam'
            if 'gwr-hall' in s:
                return 'steam.hall', 'gwr-hall.dat and the Modified Hall', 'steam'
            if 'lms-stanier-5mt' in s:
                return 'steam.black5', 'lms-stanier-5mt.dat', 'steam'
            if 'gwr-4300' in s:
                return 'steam.4300', 'gwr-4300.dat', 'steam'
            if s == 'br-5mt':
                return 'steam.5mt', 'br-5mt.dat', 'steam'
            if 'gwr-2800' in s:
                return 'steam.28xx', 'gwr-2800.dat and the superheated variant', 'steam'
            if 'lms-stanier-8f' in s:
                return 'steam.8f', 'lms-stanier-8f.dat', 'steam'
            if 'wd-austerity' in s:
                return 'steam.wd', 'wd-austerity-2-8-0.dat', 'steam'
            if s == 'br-9f':
                return 'steam.9f', 'br-9f.dat', 'steam'
            if 'gwr-850' in s:
                return 'steam.850', 'gwr-850.dat and the rebuilt variant', 'steam'
            if 'lms-jinty' in s:
                return 'steam.jinty', 'lms-jinty.dat', 'steam'
            if 'gwr-panniertank' in s:
                return 'steam.pannier', 'gwr-panniertank.dat', 'steam'
            if 'hunslet-' in s:
                return 'steam.hunslet', 'the five Hunslet industrial tanks', 'steam'
            if 'fairlie' in s:
                return 'steam.fairlie', 'double-fairlie.dat and the superheated variant', 'steam'
            if 'manning-wardle' in s:
                return 'steam.manning', 'manning-wardle-2-6-2t.dat and the superheated variant', 'steam'
            if 'garrett-ngg16' in s:
                return 'steam.garrett', 'garrett-ngg16.dat', 'steam'
            return None
        if kind == 'diesel-loco':
            s = stem(v)
            if s == 'br-cl47':
                return 'modern.class47', 'BR-Class47', 'traction-diesel'
            if s == 'br-cl66':
                return 'modern.class66', 'BR-Class66', 'traction-diesel'
            if power <= 746:
                return 'traction.D1', 'diesel locomotives at or below 746 kW', 'traction-diesel'
            if power <= 1118:
                return interp('D2 Type 2 diesel', 'diesel locomotives 747-1,118 kW',
                              'Between the Type 1 82 and the Type 3 81, at the lower bound.')
            if power <= 1491:
                return 'traction.D3', 'diesel locomotives 1,119-1,491 kW', 'traction-diesel'
            if power <= 2237 and intro and intro < 1960:
                return interp('D4a pilot-scheme Type 4 diesel', 'diesel locomotives 1,492-2,237 kW built before 1960',
                              'Between the Type 3 81 and the Type 4b 84, at the lower bound.')
            if intro and intro >= 1990:
                if s in ('br-cl57',):
                    return interp('D6 Class 57', 'BR-Class57', 'The rebuilt Class 47 at mid-life, less the rebuild penalty.')
                if s in ('br-cl67',):
                    return interp('D6 Class 67', 'BR-Class67', 'The Class 66 curve less 2 for the interface fault.')
                if s in ('br-cl68',):
                    return interp('D7 Class 68', 'BR-Class68', 'Between the Class 66 and the Class 59 anchor.')
                if s in ('br-cl70',):
                    return interp('D7 Class 70', 'BR-Class70', 'The Class 66 curve, at the lower bound.')
            if re.search(r'cl43|cl45|cl52|cl50', s):
                return 'traction.D4b', 'Classes 43, 43Rear, 45, 50 and 52', 'traction-diesel'
            if re.search(r'cl55|cl56|cl58|cl60|cl62', s):
                return 'traction.D5', 'Classes 55, 56, 58, 60 and 62', 'traction-diesel'
            return 'traction.D4b', 'the Type 4 main-line diesel locomotives', 'traction-diesel'
        if kind == 'electric-loco':
            s = stem(v)
            if 'london-underground' in v.dat_file:
                return None
            if re.search(r'ner-es1|ner-ef1|ner-ee1|lner-em1|lner-em2|sr-cc|cl71|cl73', s):
                return 'traction.EL1', 'ES1, EF1, EE1, EM1, EM2, SR CC, 71, 73', 'traction-electric'
            if re.search(r'cl8[1356]', s):
                return 'traction.EL3', 'Classes 81, 83, 85 and 86', 'traction-electric'
            if re.search(r'cl(87|88|89|90|91|92)', s):
                return 'traction.EL4', 'Classes 87, 88, 89, 90, 91 and 92', 'traction-electric'
            return 'traction.EL1', 'the DC electric locomotives', 'traction-electric'
        if kind == 'dmu':
            if intro and intro < 1960:
                return 'traction.MU1', 'diesel multiple units introduced before 1960', 'dmu'
            if intro and intro >= 2000:
                return 'traction.MU3', 'diesel multiple units introduced 2000 or later', 'dmu'
            return 'traction.MU2', 'diesel multiple units introduced 1960-1999', 'dmu'
        if kind == 'emu':
            if 'london-underground' in v.dat_file:
                s = stem(v)
                table = {
                    '1959-tube-stock': 'ug.U6', '1967-tube-stock': 'ug.U7', '1973-tube-stock': 'ug.U8',
                    '1992-tube-stock': 'ug.U10', '1992-tube-stock-lu': 'ug.U10', '1995-tube-stock': 'ug.U11', '2009-tube-stock': 'ug.U12',
                    'lul-a-stock': 'ug.S4', 'lul-c-stock': 'ug.S4', 'lul-d-stock': 'ug.S4',
                    'lul-s-stock': 'ug.S5',
                }
                if s in table:
                    key = table[s]
                    return key, BUDGETS[key].scope, 'ug'
                if s.startswith('district-') or s.startswith('met-') or s.startswith('lul-') or \
                        s.startswith('watford-'):
                    if s.startswith('district-'):
                        return interp('S1-S3 pre-1960 sub-surface stock', 'the District sub-surface stock',
                                      'At the A/C/D stock lower bound.')
                    if s.startswith('met-'):
                        return interp('M1 and M2 Metropolitan and District stock', 'the Metropolitan sub-surface stock',
                                      'Between the 1959 stock and the A/C/D stock.')
                    return interp('S1-S3 pre-1960 sub-surface stock', 'the O/P and R sub-surface stock',
                                  'At the A/C/D stock lower bound.')
                return interp('U1-U5 pre-1959 tube stock', 'the pre-1959 tube stock', 'At the 1959 stock lower bound.')
            if intro and intro < 1960:
                return 'traction.MU4', 'electric multiple units introduced before 1960 outside London Underground', 'emu'
            if intro and intro >= 2000:
                return 'traction.MU6', 'electric multiple units introduced 2000 or later', 'emu'
            return 'traction.MU5', 'electric multiple units introduced 1960-1999', 'emu'
        if kind in ('carriage', 'wagon'):
            return classify_unpowered(v, kind)
        return None

    return None


def classify_unpowered(v: Veh, kind: str) -> tuple[str, str, str] | None:
    name = v.name
    low = (name + ' ' + v.dat_file).lower()
    s = stem(v)
    intro = as_int(first(v, 'intro_year'))
    post = first(v, 'freight') == 'Post'
    sub = 'sub' in low
    cat = bool(CATERING_RE.search(name))

    if kind == 'wagon':
        if re.search(r'^wagon-(bulk-16t|long-20t|piece-16t|piece-bogie)$', s):
            return 'unpowered.wagon-steel', 'bulk-16t, long-20t, piece-16t, piece-bogie', 'wagon'
        if re.search(r'bulk|long|piece|cool|livestock|tanker|brake|hopper|haa|hta|tea|container|'
                     r'zsx|car-flat|autic|cartic|milk|parcel', s):
            if re.search(r'bulk-16t|long-20t|piece-16t|piece-bogie', s):
                return 'unpowered.wagon-steel', 'the four steel open wagon blocks', 'wagon'
            if re.search(r'cool', s):
                return interp('Tank wagon', 'the insulated wagons', 'Placed against the steel wagon.')
            if re.search(r'tanker|tta|tea', s):
                return interp('Tank wagon', 'wagon-tanker-rch, wagon-tta, wagon-tea', 'Placed against the steel wagon.')
            if re.search(r'livestock', s):
                return interp('Livestock wagon', 'wagon-livestock-*', 'Placed against the steel wagon.')
            if re.search(r'brake', s):
                return interp('Brake van', 'wagon-brake-*, brake-6w-15t', 'Between the steel wagon and the simpler body.')
            if re.search(r'hopper|haa|hta', s):
                return interp('Hopper wagon', 'wagon-haa, wagon-hta', 'Between the steel wagon and the HAA cycle.')
            if re.search(r'container|zsx|flat|autic|cartic', s):
                return interp('Container and flat wagon', 'wagon-piece-container, wagon-piece-zsx',
                              'The steel wagon plus the container body advantage.')
            if intro and intro < 1920:
                return interp('Wooden wagon', 'the wooden open wagons', 'The steel wagon less the wooden body penalty.')
            return interp('Tank wagon', 'the remaining wagons', 'Placed against the steel wagon.')
        if intro and intro < 1920:
            return interp('Wooden wagon', 'the wooden open wagons', 'The steel wagon less the wooden body penalty.')
        return interp('Tank wagon', 'the remaining wagons', 'Placed against the steel wagon.')

    if post:
        if intro and intro < 1900:
            return interp('Parcel and milk wagon', 'the pre-1900 parcel and mail vans', 'The steel wagon less the body penalty.')
        return interp('Parcel and milk wagon', 'the parcel and mail vans', 'The steel wagon less the body penalty.')
    if intro and intro < 1900:
        if sub:
            return interp('Victorian suburban carriage', 'carriage blocks introduced before 1900 with sub in the name or file',
                          'Between the Victorian works stay range and the Mk 1/2 92.6.')
        if cat:
            return interp('Victorian catering and sleeping carriage', 'carriage blocks introduced before 1900 with a catering name',
                          'Between the Victorian works stay range and the Mk 1/2 92.6.')
        return interp('Victorian main-line carriage', 'carriage blocks introduced before 1900',
                      'Between the Victorian works stay range and the Mk 1/2 92.6.')
    if intro and intro < 1923:
        if sub:
            return interp('Edwardian suburban carriage', 'carriage blocks introduced 1900-1922 with sub in the name or file',
                          'Between the Victorian and the Grouping values.')
        if cat:
            return interp('Edwardian catering and sleeping carriage', 'carriage blocks introduced 1900-1922 with a catering name',
                          'Between the Victorian and the Grouping values.')
        return interp('Edwardian main-line carriage', 'carriage blocks introduced 1900-1922',
                      'Between the Victorian and the Grouping values.')
    if intro and intro < 1948:
        if 'gwr-' in v.dat_file and not sub and not cat:
            return 'unpowered.gwr-main', 'main-line carriage blocks introduced 1923-1947 in gwr-* files', 'carriage'
        if sub:
            return interp('Grouping suburban carriage', 'grouping suburban carriage blocks', 'Below the Grouping GWR 94.5.')
        if cat:
            return interp('Grouping catering and sleeping carriage', 'grouping catering carriage blocks',
                          'Below the Grouping GWR 94.5.')
        return None
    if intro and intro < 1976:
        if sub:
            return 'unpowered.mk12-sub', 'suburban carriage blocks introduced 1948-1975', 'carriage'
        if cat:
            return 'unpowered.mk12-cat', 'catering and sleeping carriage blocks introduced 1948-1975', 'carriage'
        return 'unpowered.mk12-main', 'main-line carriage blocks introduced 1948-1975', 'carriage'
    if intro and intro < 2000:
        if cat:
            return interp('Mk 3/4 catering and sleeping carriage', 'catering carriage blocks introduced 1976-1999',
                          'Between the Mk 1/2 catering and the Mk 3/4 main-line.')
        if sub:
            return interp('Mk 3/4 suburban carriage', 'suburban carriage blocks introduced 1976-1999',
                          'The Mk 3/4 main-line value.')
        return 'unpowered.mk34-main', 'main-line carriage blocks introduced 1976-1999', 'carriage'
    if intro and intro >= 2000:
        if sub:
            return interp('Modern suburban carriage', 'suburban carriage blocks introduced 2000 or later',
                          'Between the Mk 3/4 and the modern IET overhaul.')
        return interp('Modern main-line carriage', 'main-line carriage blocks introduced 2000 or later',
                      'Between the Mk 3/4 and the modern IET overhaul.')
    return None


def group_of(v: Veh, kinds: dict[str, str]) -> str:
    """The waytype and traction type whose population a class share is measured against."""
    wt = first(v, 'waytype').lower()
    et = first(v, 'engine_type').lower()
    if v.dat_file.startswith('boats/holds/'):
        return 'hold'
    if et == 'bio':
        return 'bio'
    if wt == 'water':
        return 'ship'
    if wt == 'air':
        return 'air'
    if wt == 'road':
        return 'road-passenger' if first(v, 'freight') in ('Passagiere', 'Post') else 'road-goods'
    if wt == 'tram_track':
        return 'tram'
    if wt in ('track', 'narrowgauge_track', 'maglev_track'):
        kind = kinds.get(v.dat_file, '')
        if kind == 'steam' and (as_float(first(v, 'power')) <= 0 or 'tender' in v.name.lower()):
            return 'rail-tender'
        if kind == 'emu' and 'london-underground' in v.dat_file:
            return 'ug'
        return {'steam': 'steam', 'diesel-loco': 'traction-diesel',
                'electric-loco': 'traction-electric', 'dmu': 'dmu', 'emu': 'emu',
                'carriage': 'carriage', 'wagon': 'wagon'}.get(kind, 'rail-other')
    return 'other'


def file_kinds(vehs: list[Veh]) -> dict[str, str]:
    """Assign one waytype-and-traction kind to each `.dat` file.

    The reports classify a multiple-unit file as a whole, so a trailer section takes the kind of the
    powered sections beside it in the same file.
    """
    priority = ['emu', 'dmu', 'electric-loco', 'diesel-loco', 'steam', 'carriage', 'wagon']
    kinds: dict[str, str] = {}
    for v in vehs:
        wt = first(v, 'waytype').lower()
        if wt not in ('track', 'narrowgauge_track', 'maglev_track'):
            continue
        et = first(v, 'engine_type').lower()
        freight = first(v, 'freight')
        power = as_float(first(v, 'power'))
        passenger = freight in ('Passagiere', 'Post')
        if et == 'steam':
            kind = 'steam'
        elif et == 'diesel':
            kind = 'dmu' if passenger else ('diesel-loco' if power > 0 else 'dmu')
            if stem(v) in LOCO_FILES:
                kind = 'diesel-loco'
        elif et == 'electric':
            kind = 'emu' if passenger else ('electric-loco' if power > 0 else 'emu')
        elif not et:
            kind = 'carriage' if passenger else 'wagon'
        else:
            kind = 'other'
        prev = kinds.get(v.dat_file)
        if prev is None or (prev == 'other' and kind != 'other'):
            kinds[v.dat_file] = kind
        elif kind != 'other' and priority.index(kind) < priority.index(prev):
            kinds[v.dat_file] = kind
    return kinds


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, default=Path(__file__).resolve().parent /
                    'wear-availability-targets.csv')
    ap.add_argument('--write-missing', action='store_true',
                    help='also list the sections with no class value')
    ap.add_argument('--approved-by', default='',
                    help='record a user direction on every row and set status=approved')
    ap.add_argument('--approved-date', default='')
    args = ap.parse_args()

    vehs = [v for v in sections() if v.dat_file.split('/')[0] in
            {'air', 'boats', 'bus', 'london-underground', 'maglev', 'narrowgauge', 'trains', 'trams'}]
    kinds = file_kinds(vehs)

    assigned: list[tuple[Veh, str, str, str]] = []
    unmatched: list[Veh] = []
    for v in vehs:
        got = classify(v, kinds)
        if got is None:
            unmatched.append(v)
            continue
        assigned.append((v, *got))

    groups = Counter(group_of(v, kinds) for v in vehs)
    per_class: dict[str, int] = Counter(g[1] for g in assigned)
    class_group: dict[str, str] = {g[1]: group_of(g[0], kinds) for g in assigned}

    rows: list[dict[str, str]] = []
    problems: list[str] = []
    for v, key, scope, group in assigned:
        group = class_group[key]
        n = per_class[key]
        share = 100.0 * n / groups[group] if groups[group] else 0.0
        if key.startswith('interp:'):
            meta = INTERP_VALUES[key[7:]]
            value = meta['value']
            low, high = meta['low'], meta['high']
            grade, method, conf = meta['grade'], meta['method'], meta['confidence']
            anchor, anchor_years = meta['anchor'], ''
            source = meta['source']
            if method == 'derived':
                basis = (f'{meta["name"]}: a component budget of active-service days and downtime '
                         f'days, recorded in wear-availability-interpolations.csv. '
                         f'Class {n} of {groups[group]} {group} sections ({share:.1f} per cent).')
            else:
                basis = (f'{meta["name"]}: interpolated between the anchor classes, whose active '
                         f'service and downtime budgets are in the area reports; the value is the '
                         f'register point shifted {meta["delta"]:+d} for the netted works overhaul. '
                         f'Class {n} of {groups[group]} {group} sections ({share:.1f} per cent).')
            comment = f'availability: {method} {value}%; {meta["name"]}; {conf} confidence'
        else:
            b = BUDGETS[key]
            value, low, high = b.value(), *b.band()
            grade, method, conf = b.grade, b.method, b.confidence
            anchor, anchor_years = b.anchor, b.anchor_years
            source = b.source
            basis = b.basis(f'{n} of {groups[group]} {group} sections ({share:.1f} per cent)')
            comment = f'availability: {method} {value}%; {b.name}; {conf} confidence'
        if share > 50:
            problems.append(f'{key}: class share {share:.1f} per cent of {group} exceeds half')
        low = None if low is None else max(1, min(100, low))
        high = None if high is None else max(1, min(100, high))
        for fld, val in (('starting_availability', value), ('minimum_availability', b.minimum()
                         if not key.startswith('interp:') else value)):
            rows.append({
                'dat_file': v.dat_file, 'base_name': v.name, 'obj': 'vehicle', 'field': fld,
                'value': str(val), 'grade': grade, 'basis': basis, 'source': source,
                'conversion': 'Service-day equivalents: field = 100 x active / (active + downtime), '
                              'downtime excluding the works overhaul.' if fld else '',
                'method': method, 'confidence': conf, 'anchor': anchor,
                'anchor_years': anchor_years, 'class': key, 'class_scope': scope,
                'class_share': f'{share:.1f}', 'status': 'proposed', 'approved_by': '',
                'approved_date': '', 'comment': comment,
                'value_low': '' if low is None else str(low),
                'value_high': '' if high is None else str(high),
            })

    if args.approved_by:
        for row in rows:
            row['approved_by'] = args.approved_by
            row['approved_date'] = args.approved_date
            row['status'] = 'approved'

    with args.out.open('w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)

    print(f'sections={len(vehs)} assigned={len(assigned)} unmatched={len(unmatched)} rows={len(rows)}')
    print('class counts (classes with a value):')
    for key in sorted(per_class):
        n = per_class[key]
        group = class_group[key]
        print(f'  {key:56s} {n:5d}  {100.0 * n / groups[group]:5.1f}% of {group}')
    print('share groups:', dict(groups))
    print(f'unmatched sections: {len(unmatched)}')
    if args.write_missing:
        by_group = Counter(group_of(v, kinds) for v in unmatched)
        print('unmatched by group:', dict(by_group))
        for g in sorted(by_group):
            if g in ('traction-diesel', 'traction-electric', 'dmu', 'emu', 'ug', 'steam',
                     'road-passenger', 'road-goods', 'tram'):
                print(f'  -- {g}')
                for v in unmatched:
                    if group_of(v, kinds) == g:
                        print(f'    {v.dat_file} {v.name} ({first(v, "engine_type")}, '
                              f'{first(v, "power")} kW, {first(v, "intro_year")})')
    if problems:
        print(f'problems={len(problems)}')
        for p in problems:
            print('  ' + p)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
