# -*- coding: utf-8 -*-
"""Recompute vehicle maintenance and overhaul values at the physical-asset level.

The unit of estimation is the asset family in `vehicle-families.csv`, not the
individual `Obj=vehicle` object. For each family the engine:

1. selects one capital figure from the asset-level evidence (measured price where
   one exists, the per-gross-ton or class value otherwise);
2. reads the class maintenance rate, overhaul shares and interval from the
   maintenance and overhaul workbooks;
3. recomputes A, the overhaul event, the provision and the continuous head;
4. checks that the family's members have the same capital and that the
   decomposition is possible (provision <= A); and
5. writes a target CSV with the same values for every member.

It never rescales an old derived value. It never carries an old provision share.
It refuses a family rather than clamping a negative head.

Usage:
    py -3 New/ai/cost-balancing/recompute_families.py --summary
    py -3 New/ai/cost-balancing/recompute_families.py --targets ai/temp/vehicle-family-targets.csv
"""
from __future__ import annotations

import argparse
import csv
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
REGISTRY = HERE / 'vehicle-families.csv'
CAP = NEW / 'cost-balancing-capital.xlsx'
MAINT = NEW / 'cost-balancing-maintenance.xlsx'

import sys
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import vehicle_families as vf


def lookup_name(name: str) -> str:
    """Key for a workbook row: remove the livery suffix and case-fold.

    The capital workbook has one row per base vehicle; a livery variant in the
    `.dat` tree carries `(cc)`, `(Silver)` and so on. The livery is not a cost
    difference, so both sides collapse to the same key.
    """
    return vf.LIVERY.sub('', name.lower()).strip().casefold()

# Engine constants from New/config/simuconf.tab and the cost workbook Params sheet.
RATE_CAPITAL = 0.396311
RATE_REVENUE = 0.005208
METERS_PER_TILE = 125
BITS_PER_MONTH = 22
BASE_METERS_PER_TILE = 1000
BASE_BITS_PER_MONTH = 18
FACTOR_SCALED = (METERS_PER_TILE / 1000.0) / 100.0          # 0.00125
FACTOR_MONTH = (2 ** (BITS_PER_MONTH - BASE_BITS_PER_MONTH)
                / int(BASE_METERS_PER_TILE / METERS_PER_TILE))  # 2
FACTOR_VEHICLE_MONTH = (METERS_PER_TILE / 1000.0) * FACTOR_MONTH * 12 * RATE_CAPITAL / 100.0
FACTOR_RUNNING = 0.01 * RATE_REVENUE
COST_FACTOR = 1.0 / (FACTOR_SCALED * RATE_CAPITAL)
FIXED_FACTOR = 1.0 / FACTOR_VEHICLE_MONTH
RUNNING_FACTOR = 1.0 / FACTOR_RUNNING

SHEETS = {
    'water': 'Water vehicles',
    'air': 'Air vehicles',
    'road': 'Road vehicles',
    'track': 'Rail vehicles',
    'narrowgauge_track': 'Narrow gauge vehicles',
    'tram_track': 'Tram vehicles',
    'maglev_track': 'Maglev vehicles',
}

# Reference duties and split rules already recorded in the pass history.
ROAD_REF_KM = 40000.0
ROAD_FIXED_SHARE = 0.25
TRAILER_YEARS = 11.0
TRAILER_EVENT_SHARE = 0.33
WATER_YEARS = 5.0
# The water overhaul rows were converted from historical km by the wear pass:
# 575,000 historical km (five years at the 115,000 km a year ship duty) = 7,557
# game km. One year is therefore 1,511.4 game km at the same duty.
WATER_GAME_KM_PER_YEAR = 7557.0 / 5.0
# The wear pass divided every historical interval by this factor to obtain game km.
HISTORICAL_KM_PER_GAME_KM = 76.0917
AIR_YEARS = 4200000.0 / (2800.0 * 857.0)   # 1.75029 years
AIR_RATE = 0.20
AIR_SHARES = (0.025, 0.05)

# The measured aircraft classes from research-aircraft-maintenance-rate.md. The rate
# is a share of the measured purchase price, not of the seat-based hedonic estimate.
# The overhaul event is the light C-check: initial 0.3%, maximum 2.5% narrow-body or
# 1.2% wide-body, reached over four or six events. Piston and turboprop are UNAVAILABLE.
AIR_CLASS_RULES = {
    'early-jet': dict(
        rate=0.145, first=0.003, maximum=0.025, rungs=4,
        grade='DERIVED', confidence='medium', anchor_years='1964-1973',
        source=('Hall 1974 via vc10.net (BOAC Standard VC10 1969/70, GBP 130 per '
                'flying hour against the measured 1964 new price); '
                'research-aircraft-maintenance-rate verdict 1'),
        basis=('early-jet maintenance 14.5% of measured capital (band 13-16%, mid-life '
               'age 5-6); light C-check 0.3%/2.5% over four events'),
    ),
    'narrow-body': dict(
        rate=0.055, first=0.003, maximum=0.025, rungs=4,
        grade='ESTIMATE', confidence='low', anchor_years='2006',
        source=('Aircraft Commerce Issue 44 (A320-family maintenance budget); '
                'research-aircraft-maintenance-rate verdict 1'),
        basis=('narrow-body turbofan maintenance 5.5% of measured capital (band 4-7%, '
               'provisional: numerator measured, price verified in the pakset capital '
               'sheet); light C-check 0.3%/2.5% over four events'),
    ),
    'wide-body': dict(
        rate=0.035, first=0.003, maximum=0.012, rungs=6,
        grade='DERIVED', confidence='low', anchor_years='2008',
        source=('Aircraft Commerce Issue 60 (777-200/-300 maintenance budget); '
                'research-aircraft-maintenance-rate verdict 1'),
        basis=('wide-body maintenance 3.5% of measured capital (band 2.3-4.7%); light '
               'C-check 0.3%/1.2% over six events'),
    ),
    'turboprop': dict(
        rate=0.22, first=0.075, maximum=0.15, rungs=4, distance_game_km=13799,
        years=0.815, grade='ESTIMATE', confidence='low', anchor_years='1956-1958',
        source=('BEA FY1956-57 maintenance 9.1 against depreciation 4.3 cents per '
                'a.t.m. (Flight, 22 Aug 1958, p. 56); Select Committee on Nationalised '
                'Industries, The Air Corporations (HMSO 1959); '
                'research-piston-turboprop-maintenance verdict 1'),
        basis=('turboprop airliner: A = 22% of measured original cost (BEA Viscount fleet '
               '22.7%, class band 20-25%). The measured total includes engine and '
               'component overhaul. The Check IV event is estimated at 7.5% first and '
               '15% maximum of capital (the lower bound of the research ceiling 15-36%; '
               'first 0.5 of max) at the 1,050,000 km interval, about 0.815 years at '
               '2,800 flight-hours a year and 460 km/h; provision 13.8%; head 8.2%.'),
    ),
    'piston': dict(
        rate=0.22, first=0.075, maximum=0.15, rungs=4, distance_game_km=13799,
        years=0.815, grade='ESTIMATE', confidence='low', anchor_years='1956-1958',
        source=('BOAC FY1956-58 maintenance 9.8-10.7d against obsolescence 2.7-2.8d per '
                'c.t.m. (Flight, 8 Aug 1958, p. 50), corrected by the Select Committee\'s '
                'measured "nearly twice PanAm" factor; research-piston-turboprop-maintenance '
                'verdict 1'),
        basis=('piston airliner: A = 22% of measured original cost (normal-efficiency band '
               '19-25%; the measured BOAC upper bound of 37.5-41% embeds its measured '
               'operator inefficiency). The measured total includes engine and component '
               'overhaul. The Check IV event is estimated at 7.5% first and 15% maximum of '
               'capital (the lower bound of the research ceiling 15-36%; first 0.5 of max) '
               'at the 1,050,000 km interval, about 0.815 years; provision 13.8%; head '
               '8.2%.'),
    ),
}


# The water classes from wear-ship-availability-research.md, mapped to the six
# maintenance-composition classes of research-water-maintenance-composition.md.
# A value is applied only where the research gives a class rate or a class event.
# Every class has a rule; a class with no rule returns UNAVAILABLE instead of
# inheriting a median of the per-fit estimates.
WATER_CLASS_RULES = {
    'deep-sea': dict(
        rate=0.05, first=0.05, maximum=0.15, years=5.0,
        grade='DERIVED', confidence='low', method='derived',
        anchor_years='1900-1962',
        source=('Martin 1924 p. 184 (repairs-only 5% of original investment, late life); '
                'Kirkaldy 1914 p. 211 (2% annual overhaul-and-refit); '
                'research-water-maintenance-composition verdict 3'),
        basis=('powered deep-sea: A = 5% of capital (band 2-5%); overhaul event 5%/15% '
               'of capital at five years (mean 10%, provision 2%); head 3%'),
    ),
    'sailing-inshore': dict(
        rate=0.02, first=0.05, maximum=0.15, years=5.0,
        grade='ESTIMATE', confidence='very low', method='derived',
        anchor_years='1900-1962',
        source=('Hull, rig and spar refit estimate from maintenance-decomposition; '
                'research-water-maintenance-composition verdict 3'),
        basis=('sailing inshore/coastal: A = 2% refit provision; overhaul event 5%/15% '
               'of capital at five years (mean 10%, provision 2%); routine head '
               'UNAVAILABLE'),
    ),
    'sailing-deep': dict(
        rate=0.013, first=0.03, maximum=0.10, years=5.0,
        grade='ESTIMATE', confidence='very low', method='derived',
        anchor_years='1900-1962',
        source=('Hull, rig and spar refit estimate from maintenance-decomposition; '
                'research-water-maintenance-composition verdict 3'),
        basis=('sailing deep-sea: A = 1.3% refit provision; overhaul event 3%/10% of '
               'capital at five years (mean 6.5%, provision 1.3%); routine head '
               'UNAVAILABLE'),
    ),
    'coastal': dict(
        rate=0.02, first=0.20, maximum=0.26, years=17.5,
        distance_game_km=int(round(WATER_GAME_KM_PER_YEAR * 17.5)),
        grade='ESTIMATE', confidence='very low', method='extrapolated',
        anchor_years='1877-1962',
        source=('Earl of Essex 1877 overhaul with new boilers GBP 1,100 against GBP 4,154 '
                'new = 26.5 per cent of new (research-water-maintenance-composition S7); '
                'research-water-coastal-inland-ferry verdict 2'),
        basis=('powered coastal: A = 2% of capital, the annual overhaul-and-refit '
               'provision carried across from the 1913 liner anchor (Kirkaldy 1914 '
               'p. 211); overhaul event 20% first and 26% maximum of capital at 17.5 '
               'years (mean 23%, provision 1.314% a year); head 0.686%. The event is '
               'the existing coastal class estimate from the Earl of Essex single '
               'event at an unrecorded interval; the routine level is UNAVAILABLE'),
    ),
    'inland': dict(
        rate=0.02, first=0.05, maximum=0.15, years=5.0,
        distance_game_km=int(round(WATER_GAME_KM_PER_YEAR * 5.0)),
        grade='ESTIMATE', confidence='very low', method='inherited',
        anchor_years='2020 modern reference; historic unmeasured',
        source=('research-water-maintenance-composition verdict 3 (historic working '
                'craft UNAVAILABLE); research-water-coastal-inland-ferry verdict 3 '
                '(the modern pleasure-craft budget is not a working-craft class value)'),
        basis=('inland motor: A = 2% of capital, the annual overhaul-and-refit '
               'provision; overhaul event 5% first and 15% maximum of capital at five '
               'years (mean 10%, provision 2% a year); head 0. The 5 per cent first and '
               '15 per cent maximum split is the existing water provisioning shape, not '
               'a measured inland-craft event; the routine level is UNAVAILABLE'),
    ),
    'ferry': dict(
        rate=0.02, first=0.02, maximum=0.02, years=1.0,
        distance_game_km=int(round(WATER_GAME_KM_PER_YEAR * 1.0)),
        grade='ESTIMATE', confidence='very low', method='extrapolated',
        anchor_years='2018-2026',
        source=('CalMac / David MacBrayne FY2022-23 repairs and overhaul GBP 36.5m over '
                '35 vessels (audited accounts); MV Manxman July 2026 docking about '
                'GBP 5m against GBP 78m new; research-water-coastal-inland-ferry '
                'verdict 1'),
        basis=('ferry/fast craft: A = 2% of capital, the annual overhaul-and-refit '
               'provision; the event is charged annually at 2% of capital (first = '
               'maximum = 2%, provision 2% a year); head 0. The research measures '
               'GBP 0.45-1.45m per vessel-year (anchor GBP 1.04m) but no capital '
               'denominator, and a 6.4% per-docking event of which the scheduled '
               'element is below 3.2%; the applied share is the placeholder provision, '
               'not a measured ferry share. The routine/refit split is UNAVAILABLE'),
    ),
}

WATER_CLASS_MEMBERS = {
    'deep-sea': [
        'ssgreatwestern', 'ssgreatbritain', 'ssgreateastern', 'rmscolumba',
        'clanlinesteamer', 'handysize', 'tteuropeanfreight', 'posupereuropeanfreight',
    ],
    'coastal': [
        'pscomet', 'ironpaddlesteamer', 'woodenpaddlesteamer', 'pspremier',
        'psindustry', 'channelpaddlesteamer', 'clydesteamer', 'pschevalier',
        'psmadgewildfire', 'pswaverley', 'secrqueen', 'channelscrewsteamship',
        'tsskingedward', 'tssqueenmary', 'srisleofthanet', 'srinvicta',
        'clydepuffer', 'clydecargosteamer', 'seinenetter', 'bantampusher',
        'dieseltug', 'ironsteamtug', 'steambargetug', 'woodenpaddletug',
    ],
    'sailing-deep': [
        'brighull', 'schoonerhull', 'clipperhull', 'windjammerhull',
        'eastindiamanhull', 'blackwallfrigatehull', 'dogger', 'fifie',
    ],
    'sailing-inshore': [
        'thamessailingbarge', 'humberkeel', 'norfolkwherry', 'skiff-wherry',
    ],
    'ferry': [
        'merseyferry', 'island', 'loch', 'super-loch', 'tyneferry', 'sealinkhorsa',
        'mvbalmoral', 'mvlochfyne', 'btclordwarden', 'thameslineriverbus',
        'river-runner', 'popride', 'pospirit', 'posupereuropeanmixed', 'hsc-',
        'incat', 'mdv-1200', 'hss-1500', 'fbm-hydrocat', 'sr-n', 'bhc-', 'bht-',
    ],
    'inland': [
        'ironriversteamer', 'steelriversteamer', 'largesteelriversteamer',
        'woodenriversteamer', 'narrowboat', 'dieselbarge', 'lightweightdieselbarge',
        'boxboat', 'tubboat', 'flyboat', 'marketbarge', 'packetbarge', 'dumbbarge',
        'tugbarge', 'marketnarrowboat',
    ],
}


def water_class(members):
    """Map a water family to the maintenance-composition class, or None to skip."""
    base = next((m for m in members if m.get('kind') == 'passenger'), members[0])
    name = base['base_name'].lower()
    if 'horse' in name:
        return None
    # Order matters: the narrowboat tug is an inland narrowboat, and the TugBarge is a
    # dumb barge, before the generic tug class.
    if 'narrowboat' in name or 'tugbarge' in name:
        return 'inland'
    for cls, tokens in WATER_CLASS_MEMBERS.items():
        if any(t in name for t in tokens):
            return cls
    # Generic fallbacks for the remaining named craft.
    if 'tug' in name:
        return 'coastal'
    if 'barge' in name or 'boat' in name:
        return 'inland'
    return None


def air_class(members):
    """Classify an aircraft family from the general vehicle-feature table."""
    import evidence_data as ev
    features = ev.vehicle_features()
    base = next((m for m in members if m.get('kind') == 'passenger'), members[0])
    name = base['base_name'].lower()
    d = features.get(name, {})
    etype = str(d.get('engine_type') or '').strip().lower()
    wide = str(d.get('wide_body') or '').strip().lower() in ('yes', 'y', 'true', '1')
    try:
        intro = int(float(base.get('intro_year') or 0))
    except ValueError:
        intro = 0
    if etype in ('piston', 'turboprop'):
        return etype
    if etype in ('turbofan', 'turbojet', 'turbine'):
        if wide:
            return 'wide-body'
        return 'early-jet' if intro and intro < 1980 else 'narrow-body'
    # Fallback from the .dat fields when the feature table has no row.
    if any(token in name for token in (
            '747', '767', '777', '787', 'a300', 'a310', 'a330', 'a340', 'a350',
            'a380', 'tristar', 'dc-10', 'md-11')):
        return 'wide-body'
    try:
        speed = float(base.get('speed') or 0)
    except ValueError:
        speed = 0.0
    if speed and speed < 750:
        return 'turboprop'
    return 'early-jet' if intro and intro < 1980 else 'narrow-body'


def num(value):
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip().replace(',', '')
    if not text:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def f2(x):
    if x is None:
        return ''
    if abs(x - round(x)) < 0.005:
        return format(int(round(x)), ',')
    return format(round(x, 2), ',')
def read_sheet_rows(ws):
    data = list(ws.iter_rows(values_only=True))
    header = None
    for i, row in enumerate(data[:8]):
        if any(str(v).strip() == 'Name (English)' for v in row if v is not None):
            header = i
            break
    if header is None:
        return []
    return [r for r in data[header + 1:] if r and r[1]]


def load_registry(path=REGISTRY):
    with path.open(encoding='utf-8-sig', newline='') as fh:
        return list(csv.DictReader(fh))


def load_capital():
    wb = openpyxl.load_workbook(CAP, data_only=True)
    idx = {int(r[0]): r[2] for r in wb['Index'].iter_rows(min_row=2, values_only=True)
           if r and isinstance(r[0], (int, float))}
    rows = {}
    for waytype, sheet in SHEETS.items():
        for r in read_sheet_rows(wb[sheet]):
            name = str(r[1]).strip()
            measured = None
            try:
                measured = float(r[15]) * 100.0 / idx[int(r[16])]
            except (TypeError, ValueError, KeyError, ZeroDivisionError):
                pass
            rows[lookup_name(name)] = dict(
                sheet=sheet, waytype=waytype, name=r[0],
                measured=measured, measured_year=r[16], class_price=r[21],
                class_basis=r[23] or '', cost_dat=r[19] or r[26],
                intro=r[4],
            )
    return rows


def load_maintenance():
    wb = openpyxl.load_workbook(MAINT, data_only=True)
    rows = {}
    for waytype, sheet in SHEETS.items():
        for r in read_sheet_rows(wb[sheet]):
            name = str(r[1]).strip()
            rows[lookup_name(name)] = dict(
                class_fixed=r[26], class_per_km=r[28], note=r[30] or '',
            )
    return rows


def load_overhauls():
    wb = openpyxl.load_workbook(CAP, data_only=True)
    rows = {}
    for r in read_sheet_rows(wb['Overhauls & upgrades']):
        name = str(r[1]).strip()
        rows[lookup_name(name)] = dict(
            capital=r[12], first=r[13], maximum=r[14], rungs=r[15], km=r[16],
            months=r[17], upgrade=r[18], note=r[23] or '',
        )
    return rows


def load_dat_values(root=NEW):
    """Read the fields the recomputation writes, keyed by `.dat` name."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('vehicle_families', HERE / 'vehicle_families.py')
    vf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vf)
    out = {}
    for d in vf.vehicles(root):
        out[d['name']] = d
    return out


def parse_rate(note, default=None):
    m = re.search(r'being\s+([\d.]+)\s+per cent of', note, re.I)
    if m:
        return float(m.group(1)) / 100.0
    m = re.search(r'([\d.]+)\s+per cent of capital a year', note, re.I)
    if m:
        return float(m.group(1)) / 100.0
    return default


def parse_shares(note):
    m = re.search(r'([\d.]+)%\s*->\s*([\d.]+)%', note)
    if m:
        return float(m.group(1)) / 100.0, float(m.group(2)) / 100.0
    return None


def parse_years(note, default):
    m = re.search(r'every\s+([\d.]+)\s+years', note, re.I)
    if m:
        return float(m.group(1))
    m = re.search(r'([\d.]+)\s+years', note, re.I)
    if m:
        return float(m.group(1))
    return default


def parse_event(note):
    m = re.search(r'works refurbishment is\s+([\d,.]+)\s+GBP every\s+([\d.]+)\s+years', note, re.I)
    if m:
        return float(m.group(1).replace(',', '')), float(m.group(2))
    return None, None


def parse_annual(note):
    m = re.search(r'Annual maintenance figure\s+([\d,.]+)\s+GBP', note, re.I)
    return float(m.group(1).replace(',', '')) if m else None


def parse_annual_km(note):
    """The row's stated annual distance, in km, or None."""
    m = re.search(r'at\s+([\d,.]+)\s+km a year', note, re.I)
    return float(m.group(1).replace(',', '')) if m else None


@dataclass
class FamilyValue:
    family: str
    waytype: str
    members: list
    write_members: list = field(default_factory=list)
    capital: float | None = None
    capital_source: str = ''
    rate: float | None = None
    share_first: float | None = None
    share_max: float | None = None
    years: float | None = None
    A: float | None = None
    first: float | None = None
    maximum: float | None = None
    provision: float | None = None
    head: float | None = None
    fixed: float | None = None
    per_km: float | None = None
    upgrade: float | None = None
    rungs: int | None = None
    km: float | None = None
    distance_game_km: float | None = None
    months: float | None = None
    basis: str = ''
    source: str = ''
    grade: str = 'DERIVED'
    method: str = 'derived'
    confidence: str = 'medium'
    anchor: str = 'fleet-average'
    anchor_years: str = ''
    status: str = 'FAIL'
    reason: str = ''
    share: float = 0.0
    copy_base: str = ''
    proposed: dict = field(default_factory=dict)


def family_capital(members, cap_rows, waytype):
    """Return the one asset capital and its source, or (None, reason).

    A measured purchase price is the capital where one exists (asset rule 1); the
    class estimate is the fallback. For water vehicles the measured price is the
    deflated transaction price already carried by the `.dat` `cost` field, while the
    class price is the per-gross-ton ladder. Four water rows have a measured price
    (Island, SS Great Britain, SS Great Eastern and TS King Edward) and all four
    `.dat` costs equal it, so preferring the class price would price their
    maintenance on a capital the object is not sold for.
    """
    values = []
    source = ''
    for m in members:
        c = cap_rows.get(lookup_name(m['base_name']))
        if not c:
            return None, 'no capital row for %s' % m['base_name']
        if waytype in ('air', 'water') and c.get('measured'):
            v = c['measured']
            source = 'measured %s price deflated to 1900' % c.get('measured_year', '')
        else:
            v = num(c.get('class_price'))
            source = 'class price @1900'
        if v is None or v <= 0:
            return None, 'no positive capital for %s' % m['base_name']
        values.append(v)
    low, high = min(values), max(values)
    if high > low * 1.005:
        return None, 'capital spread %.1f-%.1f across the family' % (low, high)
    return sum(values) / len(values), source


def compute_family(family, members, cap_rows, maint_rows, ovh_rows, dat_rows,
                   trailer_floor=None):
    waytype = members[0]['waytype']
    out = FamilyValue(family=family, waytype=waytype, members=[m['base_name'] for m in members])
    out.write_members = [m['base_name'] for m in members]

    capital, cap_source = family_capital(members, cap_rows, waytype)
    if capital is None:
        out.reason = cap_source
        return out
    out.capital = capital
    out.capital_source = cap_source

    anchor = members[0]['base_name']
    m_note = (maint_rows.get(lookup_name(anchor)) or {}).get('note', '')
    o_note = (ovh_rows.get(lookup_name(anchor)) or {}).get('note', '')
    o_row = ovh_rows.get(lookup_name(anchor)) or {}

    if waytype == 'water':
        cls = water_class(members)
        if cls is None:
            out.status = 'SKIP'
            out.reason = 'not a vessel maintenance class'
            return out
        rule = WATER_CLASS_RULES.get(cls)
        if rule is None:
            # A class with no rule must say so. Inheriting the per-fit split would
            # charge the 2 per cent provision twice.
            out.status = 'UNAVAILABLE'
            out.reason = ('water class %s has no maintenance rule; the class level and '
                          'the routine/refit split are UNAVAILABLE' % cls)
            out.source = ('research-water-maintenance-composition verdict 3: water class '
                          '%s maintenance level UNAVAILABLE' % cls)
            out.basis = ('Family %s (%d fits): the %s maintenance level and the '
                         'routine/refit split are UNAVAILABLE. No value is written; the '
                         'old per-fit split is not inherited.' % (family, len(members), cls))
            return out
        rate = rule['rate']
        shares = (rule['first'], rule['maximum'])
        years = rule.get('years', WATER_YEARS)
        out.rate, out.share_first, out.share_max, out.years = rate, shares[0], shares[1], years
        out.A = rate * capital
        out.first = shares[0] * capital
        out.maximum = shares[1] * capital
        out.provision = ((out.first + out.maximum) / 2.0) / years
        out.head = out.A - out.provision
        out.fixed = out.head
        out.per_km = 0.0
        out.distance_game_km = rule.get('distance_game_km')
        out.grade = rule['grade']
        out.confidence = rule['confidence']
        out.method = rule.get('method', 'derived')
        out.source = rule['source']
        out.anchor_years = rule.get('anchor_years', '1900-1962')
        out.basis = ('Family %s (%d fits): %s. capital %s GBP (%s).'
                     % (family, len(members), rule['basis'], f2(capital), cap_source))
        # The upgrade share is outside this pass. Keep the workbook value so the
        # maintenance correction does not also re-price the mid-life upgrade. A cargo
        # fit with no row of its own takes the stem's row (the same hull).
        out.upgrade = num(o_row.get('upgrade'))
        if out.upgrade is None:
            stem_row = ovh_rows.get(re.sub(r'-\d+$', '', family)) or {}
            out.upgrade = num(stem_row.get('upgrade'))
    elif waytype == 'air':
        cls = air_class(members)
        rule = AIR_CLASS_RULES[cls]
        rate = rule['rate']
        shares = (rule['first'], rule['maximum'])
        years = rule.get('years', AIR_YEARS)
        out.rate, out.share_first, out.share_max, out.years = rate, shares[0], shares[1], years
        out.A = rate * capital
        out.first = shares[0] * capital
        out.maximum = shares[1] * capital
        out.provision = ((out.first + out.maximum) / 2.0) / years
        out.head = out.A - out.provision
        out.fixed = out.head
        out.per_km = 0.0
        out.rungs = rule['rungs']
        out.distance_game_km = rule.get('distance_game_km')
        out.grade = rule['grade']
        out.confidence = rule['confidence']
        out.source = rule['source']
        out.anchor_years = rule['anchor_years']
        out.basis = ('Family %s (%d fits): %s. capital %s GBP (%s).'
                     % (family, len(members), rule['basis'], f2(capital), cap_source))
    elif waytype == 'road':
        # This pass corrects the trailer families. The overhaul profile of a rigid
        # lorry, bus or van is an engine/body event with its own evidence; the trailer
        # rule (0.33 of capital at eleven years) must not be applied to it.
        if not any('trailer' in m['base_name'].lower() or 'trailer' in family.lower()
                   for m in members):
            out.reason = 'not a trailer; the road-vehicle overhaul profile is outside this pass'
            out.status = 'SKIP'
            return out
        stem = re.sub(r'-\d+$', '', family)
        floor = (trailer_floor or {}).get(stem) or {}
        general = [m for m in members if m.get('body', '') == 'general']
        special = [m for m in members if m.get('body', '') != 'general']
        # main() groups road rows by (family, body), so a group is one body type. A
        # mixture would mean the caller bypassed that grouping; refuse it rather than
        # drop the special members silently.
        if general and special:
            out.status = 'UNAVAILABLE'
            out.reason = ('the family mixes general-freight and special bodies; the two '
                          'body groups are written separately')
            return out
        if general:
            As = []
            fallback = False
            for m in general:
                note = (maint_rows.get(lookup_name(m['base_name'])) or {}).get('note', '')
                a = parse_annual(note)
                if a is None:
                    a = num((maint_rows.get(lookup_name(m['base_name'])) or {}).get('class_fixed'))
                if a is not None and a > 0:
                    As.append(a)
                if '5 per cent of the purchase price' in note:
                    fallback = True
            if not As:
                out.reason = 'no road maintenance figure for the general-freight body'
                return out
            A = max(As)
            uses_class_line = bool(len(general) == 1 and len(members) == 1 and floor.get('A'))
            if uses_class_line:
                # A general-freight trailer whose own note carries the generic 5% fallback
                # takes the class line measured on its siblings, not the fallback.
                A = floor['A']
            # The motor-trailer class rule is the measured refurbishment at 0.33 of
            # capital every eleven years. The notes of a variant that fell back to the
            # generic 5% rule carry a different event; the class rule is the family value.
            event = TRAILER_EVENT_SHARE * capital
            years = TRAILER_YEARS
            out.write_members = [m['base_name'] for m in general]
            if fallback and not (uses_class_line and floor.get('measured')):
                out.grade = 'ESTIMATE'
                out.method = 'inherited'
                out.confidence = 'very low'
                out.source = ('legacy generator allowance of 5 per cent of the purchase '
                              'price a year; research-trailer-special-bodies verdict 1 '
                              'records that the 5-per-cent generator rule has no source')
            else:
                out.grade = 'MEASURED'
                out.method = 'measured'
                out.confidence = 'medium'
                out.source = ('FTA 2016 articulated-trailer maintenance line (5.72 p/mile '
                              'at 70,000 miles); research-trailer-wagon-body-maintenance '
                              'verdict 1')
            out.anchor_years = '2016'
        else:
            # The special body takes the general-freight line for the same stem as a
            # floor. The FTA line is measured for the general bodies; the body-specific
            # plant (refrigeration unit, tank, hydraulic decks, livestock pens) is
            # outside its scope and is UNAVAILABLE.
            if not floor.get('A'):
                out.status = 'UNAVAILABLE'
                out.reason = ('no general-freight trailer line for the stem %s; the '
                              'body-specific plant add-on is UNAVAILABLE' % stem)
                return out
            As = []
            events = []
            for m in special:
                row = maint_rows.get(lookup_name(m['base_name'])) or {}
                a = parse_annual(row.get('note', ''))
                if a is None:
                    a = num(row.get('class_fixed'))
                if a is not None and a > 0:
                    As.append(a)
                o = ovh_rows.get(lookup_name(m['base_name'])) or {}
                for key in ('first', 'maximum'):
                    v = num(o.get(key))
                    if v is not None:
                        events.append(v)
            A_existing = max(As) if As else 0.0
            event_existing = max(events) if events else 0.0
            A = max(A_existing, floor['A'])
            event = max(event_existing, floor.get('event') or 0.0)
            if event <= 0:
                out.status = 'UNAVAILABLE'
                out.reason = ('no general overhaul event for the stem %s; the event is '
                              'UNAVAILABLE' % stem)
                return out
            years = TRAILER_YEARS
            out.write_members = [m['base_name'] for m in special]
            out.grade = 'ESTIMATE'
            out.method = 'inherited'
            out.confidence = 'low' if floor.get('measured') else 'very low'
            out.source = ('FTA 2016 articulated-trailer maintenance line (5.72 p/mile at '
                          '70,000 miles); research-trailer-special-bodies verdicts 1-5')
            out.anchor_years = '2016-2026'
            floor_note = ('the measured FTA general-freight line'
                          if floor.get('measured')
                          else "the general sibling's legacy 5-per-cent allowance, not the "
                               "measured FTA line")
            out.basis = (
                'Family %s (%d fits): the general-freight line for the stem is A = %s '
                'GBP/yr (%s); the special body takes the higher of its existing figure '
                '(%s GBP/yr) and that floor, so A = %s GBP/yr. The overhaul event is the '
                'higher of the existing event (%s GBP) and the general sibling event '
                '(%s GBP) at %s years; provision = %s GBP/yr; head = %s GBP/yr; fixed = '
                '25%% of head; per-km = 75%% of head over %s km. The body-specific plant '
                'add-on is UNAVAILABLE with direction up; any excess of A above the '
                'floor is a legacy placeholder, not a measured body cost.'
                % (family, len(members), f2(floor['A']), floor_note, f2(A_existing),
                   f2(A), f2(event_existing), f2(event), f2(years),
                   f2(event / years), f2(A - event / years), f2(ROAD_REF_KM)))
        out.rate = A / capital if capital else None
        out.A = A
        out.first = event
        out.maximum = event
        out.provision = event / years
        out.head = A - out.provision
        out.fixed = ROAD_FIXED_SHARE * out.head
        out.per_km = (1.0 - ROAD_FIXED_SHARE) * out.head / ROAD_REF_KM
        out.years = years
        out.share_first = event / capital
        out.share_max = event / capital
        # The model interval is the class rule's years at the trailer's own annual
        # distance. The `.dat` trigger is kept when it already matches (the 40,000 km
        # trailers); the 10,000 km Eagle class is corrected from a five-year to the
        # eleven-year trigger so the provision and the trigger agree.
        annual_km = parse_annual_km(m_note) or ROAD_REF_KM
        expected_km = years * annual_km / HISTORICAL_KM_PER_GAME_KM
        current_km = num((dat_rows.get(out.write_members[0]) or {}).get(
            'max_distance_between_overhauls'))
        if current_km and abs(current_km / expected_km - 1.0) > 0.02:
            out.distance_game_km = expected_km
    else:
        out.reason = 'waytype %s is outside this pass' % waytype
        return out

    if out.rungs is None:
        out.rungs = int(o_row.get('rungs') or 0) or None
    out.km = num(o_row.get('km'))
    out.months = num(o_row.get('months'))
    if out.upgrade is None:
        out.upgrade = 0.50 * capital

    if out.head is None or out.head < -0.01:
        out.reason = ('provision %.2f exceeds A %.2f: the class rate and overhaul share '
                      'are inconsistent' % (out.provision or 0, out.A or 0))
        return out
    if out.head < 0:
        out.head = 0.0
        out.fixed = 0.0
        out.per_km = 0.0

    fixed_basis = ('head' if waytype != 'road'
                   else '25%% of head')
    per_km_basis = ('' if out.per_km is None or out.per_km == 0 else
                    '; per-km = 75%% of head over %s km = %.8f GBP/km'
                    % (f2(ROAD_REF_KM), out.per_km))
    if not out.basis:
        out.basis = (
            'Family %s (%d fits): capital %s GBP (%s); A = %.2f%% x capital = %s GBP/yr; '
            'overhaul %s%%/%s%% x capital = %s/%s GBP over %s years; provision = mean event / '
            'years = %s GBP/yr; head = A - provision = %s GBP/yr; fixed = %s%s.'
            % (family, len(members), f2(out.capital), cap_source,
               100.0 * (out.rate or 0), f2(out.A),
               f2(100.0 * (out.share_first or 0)), f2(100.0 * (out.share_max or 0)),
               f2(out.first), f2(out.maximum), f2(out.years), f2(out.provision),
               f2(out.head), fixed_basis, per_km_basis)
        )
    out.status = 'OK'
    return out


def dat_int(value):
    if value is None:
        return ''
    return str(int(value + 0.5) if value >= 0 else -int(-value + 0.5))


def proposed_values(fv: FamilyValue, dat_rows):
    """The fields the pass writes. The interval and duration keep the anchor's current
    `.dat` value: the workbook stores the historical interval, while the wear pass has
    already converted the `.dat` field to game km."""
    anchor = (fv.write_members[0] if fv.write_members
              else fv.members[0] if fv.members else '')
    current = current_values(dat_rows, anchor)
    if fv.copy_base:
        base = current_values(dat_rows, fv.copy_base)
        return {field: base.get(field, '') for field in (
            'fixed_cost', 'runningcost', 'initial_overhaul_cost', 'max_overhaul_cost',
            'upgrade_cost', 'overhauls_before_max_cost', 'max_distance_between_overhauls',
            'overhaul_month_tenths')}
    p = {
        'fixed_cost': dat_int(fv.fixed * FIXED_FACTOR) if fv.fixed is not None else '',
        'runningcost': dat_int(fv.per_km * RUNNING_FACTOR) if fv.per_km is not None else '',
        'initial_overhaul_cost': dat_int(fv.first * COST_FACTOR) if fv.first is not None else '',
        'max_overhaul_cost': dat_int(fv.maximum * COST_FACTOR) if fv.maximum is not None else '',
        'upgrade_cost': dat_int(fv.upgrade * COST_FACTOR) if fv.upgrade is not None else '',
        'overhauls_before_max_cost': (str(fv.rungs) if fv.rungs is not None
                                      else current.get('overhauls_before_max_cost', '')),
        'max_distance_between_overhauls': (dat_int(fv.distance_game_km)
                                           if fv.distance_game_km is not None
                                           else current.get('max_distance_between_overhauls', '')),
        'overhaul_month_tenths': current.get('overhaul_month_tenths', ''),
    }
    return p


def current_values(dat_rows, name):
    d = dat_rows.get(name, {})
    return {
        'fixed_cost': d.get('fixed_cost', ''),
        'runningcost': d.get('runningcost', ''),
        'initial_overhaul_cost': d.get('initial_overhaul_cost', ''),
        'max_overhaul_cost': d.get('max_overhaul_cost', ''),
        'upgrade_cost': d.get('upgrade_cost', ''),
        'overhauls_before_max_cost': d.get('overhauls_before_max_cost', ''),
        'max_distance_between_overhauls': d.get('max_distance_between_overhauls', ''),
        'overhaul_month_tenths': d.get('overhaul_month_tenths', ''),
    }


def write_summary(families, path, dat_rows):
    fields = ['family', 'waytype', 'members', 'capital', 'capital_source', 'rate',
              'share_first', 'share_max', 'years', 'A', 'first', 'maximum', 'provision',
              'head', 'fixed', 'per_km', 'proposed_fixed_dat', 'proposed_running_dat',
              'proposed_first_dat', 'proposed_max_dat', 'current_fixed', 'current_running',
              'current_first', 'current_max', 'status', 'reason']
    with path.open('w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for fv in families:
            p = fv.proposed or proposed_values(fv, dat_rows)
            cur = [current_values(dat_rows, m) for m in fv.members]
            w.writerow({
                'family': fv.family, 'waytype': fv.waytype, 'members': len(fv.members),
                'capital': fv.capital, 'capital_source': fv.capital_source,
                'rate': fv.rate, 'share_first': fv.share_first, 'share_max': fv.share_max,
                'years': fv.years, 'A': fv.A, 'first': fv.first, 'maximum': fv.maximum,
                'provision': fv.provision, 'head': fv.head, 'fixed': fv.fixed,
                'per_km': fv.per_km,
                'proposed_fixed_dat': p.get('fixed_cost', ''),
                'proposed_running_dat': p.get('runningcost', ''),
                'proposed_first_dat': p.get('initial_overhaul_cost', ''),
                'proposed_max_dat': p.get('max_overhaul_cost', ''),
                'current_fixed': '|'.join(sorted({str(c.get('fixed_cost', '')) for c in cur})),
                'current_running': '|'.join(sorted({str(c.get('runningcost', '')) for c in cur})),
                'current_first': '|'.join(sorted({str(c.get('initial_overhaul_cost', '')) for c in cur})),
                'current_max': '|'.join(sorted({str(c.get('max_overhaul_cost', '')) for c in cur})),
                'status': fv.status, 'reason': fv.reason,
            })


def write_workbooks(families, dat_rows):
    """Write the source GBP values into the two workbooks.

    The target CSV is the applied record; the workbook write keeps the source of truth
    in step so a later rebuild does not reintroduce the old per-fit values. The
    suggested `.dat` formula columns are left in place and recalculated by LibreOffice.
    """
    wc = openpyxl.load_workbook(CAP, data_only=False)
    wm = openpyxl.load_workbook(MAINT, data_only=False)
    ovh = {}
    for r in range(7, wc['Overhauls & upgrades'].max_row + 1):
        b = wc['Overhauls & upgrades'].cell(r, 2).value
        if b:
            ovh[lookup_name(str(b))] = r
    mnt = {}
    for sheet in set(SHEETS.values()):
        ws = wm[sheet]
        for r in range(7, ws.max_row + 1):
            b = ws.cell(r, 2).value
            if b:
                mnt[lookup_name(str(b))] = (sheet, r)

    def gbp(value, factor):
        try:
            return float(value) / factor
        except (TypeError, ValueError):
            return None

    changed = 0
    for fv in families:
        if fv.status != 'OK':
            continue
        if fv.copy_base:
            base = current_values(dat_rows, fv.copy_base)
            fixed = gbp(base.get('fixed_cost'), FIXED_FACTOR)
            per_km = gbp(base.get('runningcost'), RUNNING_FACTOR)
            first = gbp(base.get('initial_overhaul_cost'), COST_FACTOR)
            maximum = gbp(base.get('max_overhaul_cost'), COST_FACTOR)
            upgrade = gbp(base.get('upgrade_cost'), COST_FACTOR)
        else:
            fixed, per_km = fv.fixed, fv.per_km
            first, maximum, upgrade = fv.first, fv.maximum, fv.upgrade
        for name in fv.members:
            key = lookup_name(name)
            q = ovh.get(key)
            if q:
                wo = wc['Overhauls & upgrades']
                wo.cell(q, 13, round(fv.capital, 2))
                if first is not None:
                    wo.cell(q, 14, round(first, 1))
                if maximum is not None:
                    wo.cell(q, 15, round(maximum, 1))
                if upgrade is not None:
                    wo.cell(q, 19, round(upgrade, 1))
                if fv.distance_game_km is not None:
                    wo.cell(q, 17, round(fv.distance_game_km))
                    wo.cell(q, 22, round(fv.distance_game_km))
                note = str(wo.cell(q, 24).value or '')
                note = note.split(' | family recomputation:', 1)[0]
                extra = ''
                if fv.distance_game_km is not None:
                    if fv.waytype == 'air':
                        extra = (' The interval is game km: the historical Check IV '
                                 '1,050,000 km / 76.0917 = 13,799 game km.')
                    else:
                        extra = (' The interval is the class years at the row annual '
                                 'duty, converted to game km.')
                wo.cell(q, 24, note + ' | family recomputation: ' + fv.basis + extra)
                changed += 1
            loc = mnt.get(key)
            if loc:
                sheet, r = loc
                ws = wm[sheet]
                if fixed is not None:
                    ws.cell(r, 27, round(fixed, 2))
                if per_km is not None:
                    ws.cell(r, 29, round(per_km, 10) if per_km else None)
                note = str(ws.cell(r, 31).value or '')
                note = note.split(' | family recomputation:', 1)[0]
                ws.cell(r, 31, note + ' | family recomputation: ' + fv.basis)
                changed += 1
    wc.save(CAP)
    wm.save(MAINT)
    print('workbook rows updated: %d' % changed)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--summary', action='store_true', help='write the family summary CSV')
    ap.add_argument('--targets', type=Path, help='write the target CSV')
    ap.add_argument('--summary-path', type=Path,
                    default=NEW / 'ai' / 'temp' / 'family-summary.csv')
    ap.add_argument('--write-workbooks', action='store_true',
                    help='write the source GBP values into the two workbooks')
    ap.add_argument('--root', type=Path, default=NEW)
    args = ap.parse_args()

    registry = load_registry()
    cap_rows = load_capital()
    maint_rows = load_maintenance()
    ovh_rows = load_overhauls()
    dat_rows = load_dat_values(args.root)

    fam = defaultdict(list)
    for r in registry:
        # The body is part of the asset where it carries its own plant: a road trailer
        # sold with a refrigerated, tanker, car-carrier or livestock body is a different
        # physical asset from the general-freight trailer of the same chassis. Grouping
        # by (family, body) here matches the validator and means a family that mixes the
        # two bodies is computed as two groups, never with the special members dropped.
        body = r.get('body', '') if r['waytype'] == 'road' else ''
        fam[(r['family'], body)].append(r)

    waytype_counts = Counter(r['waytype'] for r in registry)
    # The measured trailer line is one class value per trailer stem. It is built from
    # the general-freight rows only: a special-body row's generic 5%-of-capital
    # fallback must not set the class line. The event floor is the general sibling's
    # 0.33 x capital at eleven years, and `measured` records whether the stem's general
    # line is the FTA measurement or the unsourced legacy 5% allowance.
    trailer_floor = {}
    for r in registry:
        if r['waytype'] != 'road' or 'trailer' not in r['base_name'].lower():
            continue
        if r.get('body', '') != 'general':
            continue
        note = (maint_rows.get(lookup_name(r['base_name'])) or {}).get('note', '')
        a = parse_annual(note)
        if a is None:
            continue
        stem = re.sub(r'-\d+$', '', r['family'])
        entry = trailer_floor.setdefault(
            stem, dict(A=0.0, event=0.0, measured=True))
        entry['A'] = max(entry['A'], a)
        c = cap_rows.get(lookup_name(r['base_name'])) or {}
        k = num(c.get('class_price'))
        if k:
            entry['event'] = max(entry['event'], TRAILER_EVENT_SHARE * k)
        if '5 per cent of the purchase price' in note:
            entry['measured'] = False

    families = []
    for (f, _body), members in sorted(fam.items()):
        if len(members) < 2:
            m0 = members[0]
            # A singleton is still an asset. It is processed when it is a road trailer
            # of any body (the special body needs the general-freight floor) or a water
            # family whose class has a rule or is explicitly unmapped (so the unmapped
            # class returns UNAVAILABLE, not a silent skip).
            if not ((m0['waytype'] == 'road'
                     and 'trailer' in m0['base_name'].lower())
                    or (m0['waytype'] == 'water' and water_class(members) is not None)):
                continue
        if all(m['kind'] in ('hold', 'zero') for m in members):
            continue
        fv = compute_family(f, members, cap_rows, maint_rows, ovh_rows, dat_rows,
                            trailer_floor)
        fv.share = 100.0 * len(members) / waytype_counts.get(fv.waytype, len(members))
        fv.proposed = proposed_values(fv, dat_rows) if fv.status == 'OK' else {}
        families.append(fv)

    ok = [f for f in families if f.status == 'OK']
    skip = [f for f in families if f.status == 'SKIP']
    bad = [f for f in families if f.status not in ('OK', 'SKIP')]
    print('families=%d ok=%d skipped=%d failed=%d' % (len(families), len(ok), len(skip), len(bad)))
    for fv in bad[:40]:
        print('  FAIL %-40s %s' % (fv.family, fv.reason))

    if args.write_workbooks:
        write_workbooks(families, dat_rows)

    if args.summary or args.targets:
        write_summary(families, args.summary_path, dat_rows)
        print('summary written to %s' % args.summary_path)

    if args.targets:
        # Build one row per member and field that the pass writes.
        fields = ['dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis',
                  'source', 'conversion', 'method', 'confidence', 'anchor', 'anchor_years',
                  'class', 'class_scope', 'class_share', 'status', 'approved_by',
                  'approved_date', 'comment', 'value_low', 'value_high']
        rows = []
        for fv in ok:
            p = fv.proposed
            for m in fv.write_members:
                dat = dat_rows.get(m, {})
                for field_name in ('fixed_cost', 'runningcost', 'initial_overhaul_cost',
                                   'max_overhaul_cost', 'upgrade_cost',
                                   'overhauls_before_max_cost',
                                   'max_distance_between_overhauls',
                                   'overhaul_month_tenths'):
                    value = p.get(field_name, '')
                    if value == '':
                        continue
                    # Every field the pass writes is a target row. The comment is the
                    # trailing `.dat` marker for the family that selected the value.
                    comment = 'family recomputation: %s' % fv.family
                    try:
                        vnum = float(value)
                        band = 0.20 if fv.confidence in ('low', 'very low') else 0.10
                        low = round(vnum * (1.0 - band), 2)
                        high = round(vnum * (1.0 + band), 2)
                    except ValueError:
                        low = high = ''
                    rows.append({
                        'dat_file': dat.get('dat_file', ''),
                        'base_name': m,
                        'obj': 'vehicle',
                        'field': field_name,
                        'value': value,
                        'grade': fv.grade,
                        'basis': fv.basis,
                        'source': fv.source,
                        'conversion': ('GBP/yr x %.3f = .dat fixed; GBP/km x %.3f = .dat '
                                       'runningcost; GBP x %.3f = .dat cost/overhaul/upgrade'
                                       % (FIXED_FACTOR, RUNNING_FACTOR, COST_FACTOR)),
                        'method': fv.method,
                        'confidence': fv.confidence,
                        'anchor': fv.anchor,
                        'anchor_years': fv.anchor_years,
                        'class': '%s-%s' % (fv.waytype, fv.family),
                        'class_scope': '; '.join(fv.members),
                        'class_share': '%.1f' % fv.share,
                        'status': 'proposed',
                        'approved_by': 'user',
                        'approved_date': '2026-11-30',
                        'comment': comment,
                        'value_low': low,
                        'value_high': high,
                    })
        args.targets.parent.mkdir(parents=True, exist_ok=True)
        with args.targets.open('w', encoding='utf-8', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        print('target rows written: %d to %s' % (len(rows), args.targets))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
