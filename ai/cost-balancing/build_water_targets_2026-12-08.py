# -*- coding: utf-8 -*-
"""Generate the 2026-12-08 water-vessel rebalance target CSV.

The script reads the live ``New/boats/**/*.dat`` sections, the 2026-12-07 water
targets, the two gross-tonnage registers, the asset-family registry and the
conversion constants. It writes one target row per object and field into
``water-rebalance-targets-2026-12-08.csv``. No ``.dat`` file, shared CSV or
document is written.

The pass fixes four defect classes:

  C  capital: published-price anchors and corrected vehicle-purchase-deflated
     gross-tonnage ladders replace the mixed general/stationery deflator
  M  maintenance: the audited routine-upkeep defects (hovercraft all-up weight,
     Handysize collapsed floor, DieselTug tonnage, FBM Hydrocat length, Clyde
     cargo steamer scale, canal tugs, towpath tractor and the two netters)
  O  overhaul: every paid vessel takes its own class reference kilometrage and
     survey interval, replacing the global 115,000 km a year provision
  H  the two towpath horse teams take the measured horse keep of the other
     horses in the pakset
  U  the three conversion upgrades take a measured share of the new build price

Conversion uses ``meters_per_tile=125`` and ``bits_per_month=22``. Every rounding
is half up, matching ``dat_pass.parse_number``.

Usage:
    py -3 New/ai/cost-balancing/build_water_targets_2026-12-08.py
"""
from __future__ import annotations

import csv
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

OUT = CB / 'water-rebalance-targets-2026-12-08.csv'
REGISTRY = CB / 'vehicle-families.csv'
TARGETS_07 = CB / 'water-rebalance-targets-2026-12-07.csv'
GT_MAIN = CB / 'water-gross-tonnage.csv'
GT_ADD = CB / 'water-gross-tonnage-additions.csv'

RAW_PER_GBP1900 = Decimal('2018.617')
FIXED_GBP_YR = Decimal('0.01188936')
RUN_GBP_KM = Decimal('0.00005208')
KM_FACTOR = Decimal('76.0917')

STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'
SHEET = 'water-rebalance-2026-12-08'

# Source documents. These are the measurements and the model definitions from
# which the formula rows are derived.
WATER_REPORT = 'New/ai/cost-balancing/research-water-absolute-maintenance-2026-12-07.md'
FERRY_REPORT = 'New/ai/cost-balancing/research-water-coastal-inland-ferry.md'
PRICE_REPORT = 'New/ai/cost-balancing/research-pricing-report-56.md'
CRANFIELD = ('Cranfield College of Aeronautics Memo No. 200 (August 1968), worked '
             'examples 1-2, https://dspace.lib.cranfield.ac.uk/server/api/core/'
             'bitstreams/22106e03-1f69-4b29-bbaa-7c2851cb198a/content')
UNCTAD = ('UNCTAD / Fearnley & Egers 1963 measured contract series, 20,000 dwt '
          'USD 3.20m / 2.80, deflated on vehicle purchase 1963 = 478')
HORSE_REPORT = 'New/ai/cost-balancing/research-pricing-report-28.md'
VEHICLE_MODEL = 'New/ai/vehicle-cost-model.md'
GT_SOURCES = 'New/ai/cost-balancing/water-gross-tonnage.csv; New/ai/cost-balancing/water-gross-tonnage-additions.csv'
DOVER_PHOTOS = 'Dover Ferry Photos, SR Invicta 1939 build cost GBP 276,434'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

CONV_CAPITAL = 'GBP1900 x 2018.617 = raw cost field'
CONV_FIXED = 'GBP1900 routine upkeep a year x fixed share / 0.01188936 = raw fixed_cost field'
CONV_RUN = '(GBP1900 routine upkeep a year x running share / reference km) / 0.00005208 = raw runningcost field'
CONV_OVERHAUL = 'GBP1900 x 2018.617 = raw overhaul cost field'
CONV_KM = 'historical km / 76.0917 = game overhaul-distance field'

CHECK_FIELDS = [
    'cost', 'fixed_cost', 'runningcost', 'initial_overhaul_cost', 'max_overhaul_cost',
    'max_distance_between_overhauls', 'overhauls_before_max_cost',
    'overhaul_month_tenths',
]


# --------------------------------------------------------------------------- helpers
def rnd(x) -> int:
    """Round half up to an integer, for a Decimal, float, int or numeric string."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def raw_of_gbp(gbp1900) -> int:
    return rnd(Decimal(str(gbp1900)) * RAW_PER_GBP1900)


def fixed_of(a_gbp_yr, share) -> int:
    """Convert a routine upkeep head to the raw fixed_cost field."""
    return rnd(Decimal(str(a_gbp_yr)) * Decimal(str(share)) / FIXED_GBP_YR)


def split_rc(target_rc, M):
    """Split a mean raw running charge into the low-wear and high-wear fields.

    Below five raw units the ramp is flat so that rounding cannot invert the two
    fields. Above it, ``M`` is the ratio of the high-wear field to the low-wear
    field.
    """
    target_rc = Decimal(str(target_rc))
    M = Decimal(str(M))
    if target_rc < 5:
        rc = max(0, rnd(target_rc))
        return rc, rc
    rc = rnd(target_rc * 2 / (1 + M))
    mrc = rnd(target_rc * 2 * M / (1 + M))
    return rc, (mrc if mrc >= rc else rc)


def run_of(a_gbp_yr, ref_km, M, fixed_share):
    run_share = Decimal('1') - Decimal(str(fixed_share))
    target = (Decimal(str(a_gbp_yr)) * run_share
              / Decimal(str(ref_km)) / RUN_GBP_KM)
    rc, mrc = split_rc(target, M)
    return rc, mrc, target


def mdbo_of(ref_km, years) -> int:
    return rnd(Decimal(str(years)) * Decimal(str(ref_km)) / KM_FACTOR)


# --------------------------------------------------------------------------- load
# vf.vehicles splits on the ``obj = vehicle`` key itself, so the files that use
# ``--`` instead of ``---`` as a separator (boats192/sr-invicta.dat and
# holds/clipper-holds.dat) still yield every section, including SRInvictaOil.
live = {d['name']: d for d in vf.vehicles(NEW)
        if d['dat_file'].startswith('boats/')
        and d.get('obj', '').lower() == 'vehicle' and d.get('name')}
if 'SRInvictaOil' not in live:
    raise SystemExit('SRInvictaOil was dropped while parsing New/boats/')
registry = vf.read_registry(REGISTRY)
by_name = {r['base_name']: r for r in registry}
paid = {n: d for n, d in live.items() if float(d.get('cost') or 0) > 0}
if len(paid) != 208:
    raise SystemExit('expected 208 paid water vessels, found %d' % len(paid))

prior: dict[str, dict[str, dict]] = defaultdict(dict)
with TARGETS_07.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        prior[row['base_name']][row['field']] = row

gt: dict[str, tuple[str, str]] = {}
for path in (GT_MAIN, GT_ADD):
    with path.open(encoding='utf-8-sig', newline='') as fh:
        for row in csv.DictReader(fh):
            value = (row.get('gross_tonnage') or '').strip()
            if value and value.lower() != 'n/a':
                gt[row['name']] = (value, row.get('gross_tonnage_definition', ''))


def prior_value(name, field, default=''):
    row = prior.get(name, {}).get(field)
    if row is not None:
        return row['value']
    return (live[name].get(field) or '').strip() or default


def prior_basis(name):
    for field in ('fixed_cost', 'runningcost', 'cost'):
        row = prior.get(name, {}).get(field)
        if row and row['basis']:
            return row['basis']
    return ''


def prior_class(name):
    for field in ('fixed_cost', 'runningcost', 'cost'):
        row = prior.get(name, {}).get(field)
        if row and row['class']:
            return row['class']
    return ''


def tonnage(name):
    """Historic gross tonnage, with the corrected overrides in ``GT_OVERRIDE``."""
    if name in GT_OVERRIDE:
        return Decimal(str(GT_OVERRIDE[name]))
    if name in gt:
        return Decimal(gt[name][0].replace(',', ''))
    raise SystemExit('no gross tonnage for ' + name)


# ------------------------------------------------------------------------ capital
# Published or individually measured build prices, bound directly in 1900 GBP.
CAPITAL_ANCHOR = {
    'SSGreatBritain': 144444,
    'SSGreatEastern': 465679,
    'TSSKingEdward': 37379,
    'TSSQueenMary': 49444,
    'MVBalmoral': 52816,
    'MerseyFerry': 51020,
    'POPride': 1061142,
    'SRInvicta': 206294,
    'SRInvictaOil': 206294,
    'PSIndustryCool': 3800,
    'PSIndustryMail': 3800,
    'PSIndustryPiece': 3800,
    'SR-N6-Winchester': 26690,
    'SR-N4-Mountbatten-Mk1': 285000,
    'SR-N4-Mountbatten-Mk3': 476500,
    'BHC-AP1-88_100': 48000,
    'BHC-AP1-88_400(Cool)': 64000,
    'BHC-AP1-88_400(Piece)': 64000,
    'BHT-130': 66000,
    'BHT-150(Piece)': 74000,
    'BHC-BHT-150_400(Cool)': 74000,
    'TowpathTractor': 400,
    'SeineNetterDiesel': 2240,
    'SeineNetterSteam': 4500,
}
for suffix in ('Bulk', 'Cars', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece'):
    CAPITAL_ANCHOR['Handysize' + suffix] = 239100

# The brief corrects the register figure where no named vessel could be tied to
# the row, or where the register bridge is known to overstate the hull.
GT_OVERRIDE = {
    'Island': 100,
    'FBM-Hydrocat': 35,
    'TyneFerry': 120,
    'ChannelPaddleSteamerHull': 750,
    'ChannelScrewSteamship': 900,
    'ClydeSteamer': 250,
    'ClydeCargoSteamerHull': 1300,
    'Dogger': 15,
    'WoodenPaddleTug': 50,
    'IronSteamTug': 80,
}

WATER_FERRY_RATE = Decimal('121.2')   # GBP1900 per GT^0.90
COASTER_RATE = Decimal('35.0')        # GBP1900 per GT
LARGE_CARGO_BASE = Decimal('35000')   # GBP1900 at 1,000 GT
LARGE_CARGO_EXP = Decimal('0.758')
SAILING_RATE = Decimal('18.9')        # GBP1900 per GT, unpowered hull only
TUG_RATE = Decimal('47.1')            # GBP1900 per GT

# Canal craft are priced from measured individual hulls, not from a tonnage
# bridge: a gross-register tonnage is not recorded for these types.
CANAL_CAPITAL = {}
for stem in ('WoodenHullUnpoweredNarrowboat', 'CompositeHullUnpoweredNarrowboat',
             'SteelHullUnpoweredNarrowboat'):
    for suffix in ('Bulk', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece'):
        CANAL_CAPITAL[stem + suffix] = 286
CANAL_CAPITAL.update({n: 286 for n in ('MarketNarrowboat', 'PacketBarge')
                      + tuple('Flyboat' + s for s in ('Cool', 'Mail', 'Pax', 'Piece'))})
CANAL_CAPITAL.update({n: 220 for n in
                      tuple('BoxBoat' + s for s in ('Bulk', 'Cool', 'Long', 'Piece'))
                      + ('MarketBarge',)})
CANAL_CAPITAL.update({'TubBoat' + s: 82 for s in ('Bulk', 'Cool', 'Long', 'Piece')})
CANAL_CAPITAL.update({'skiff-wherry-' + s: 30 for s in
                      ('bulk', 'cool', 'livestock', 'long', 'passenger', 'piece')})
CANAL_CAPITAL.update({'SteamNarrowboat' + s: 680 for s in
                      ('Bulk', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece')})
CANAL_CAPITAL.update({'SemiDieselNarrowboat' + s: 620 for s in
                      ('Bulk', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece')})
CANAL_CAPITAL.update({'DieselNarrowboat' + s: 650 for s in
                      ('Bulk', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece')})
CANAL_CAPITAL.update({stem + s: 910 for stem in
                      ('WoodenHullDumbBarge', 'SteelHullDumbBarge')
                      for s in ('Bulk', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece')})
CANAL_CAPITAL.update({'TugBarge' + s: 950 for s in
                      ('Bulk', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece')})
CANAL_CAPITAL.update({'DieselBarge' + s: 1350 for s in
                      ('Bulk', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece')})
CANAL_CAPITAL.update({'LightweightDieselBarge' + s: 1450 for s in
                      ('Bulk', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece')})

TUG_GT = {
    'WoodenPaddleTug': 50, 'IronSteamTug': 80, 'DieselTug': 94,
    'BantamPusher': 13, 'SteamNarrowboatTug': 13, 'SteamBargeTug': 32,
}
COASTER_NAMES = {'ClydePuffer' + s for s in
                 ('Bulk', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece')}
LARGE_CARGO_GT = {'ClydeCargoSteamerHull': 1300}
for suffix in ('Bulk', 'Cars', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece'):
    LARGE_CARGO_GT['ClanLineSteamer' + suffix] = 7168
SAILING_NAMES = {'BrigHull', 'SchoonerHull', 'BlackwallFrigateHull', 'ClipperHull',
                 'EastIndiamanHull', 'WindjammerHull', 'Dogger', 'Fifie'}
SAILING_NAMES.update('NorfolkWherry' + s for s in
                     ('Bulk', 'Cool', 'Livestock', 'Long', 'Mail', 'Passenger', 'Piece'))
SAILING_NAMES.update('ThamesSailingBarge' + s for s in
                     ('Bulk', 'Cool', 'Livestock', 'Long', 'Piece'))
SAILING_NAMES.update('HumberKeel' + s for s in
                     ('Bulk', 'Cool', 'Livestock', 'Long', 'Passenger', 'Piece'))
KEEP_CAPITAL = {'BoatHorsesSingle', 'BoatHorsesFly',
                'TubBoatBulk', 'TubBoatCool', 'TubBoatLong', 'TubBoatPiece'}


def capital_of(name):
    """Return (GBP1900, grade, method, confidence, basis, source, years, comment)."""
    if name in KEEP_CAPITAL:
        raw = int(prior_value(name, 'cost'))
        gbp = raw / RAW_PER_GBP1900
        if name.startswith('TubBoat'):
            basis = ('formula: the 82 GBP1900 tub-boat hull capital is retained at '
                     'its existing %d raw value rather than recomputed, so this '
                     'measured small open boat is not shifted by a rounding change'
                     % raw)
        else:
            basis = ('formula: measured pair-horse and single-horse capital retained '
                     'from the 2026-12-07 water pass; the horse keep, not the hull, '
                     'is corrected in this pass')
        return (gbp, 'MEASURED', 'measured', 'high', basis,
                HORSE_REPORT + '; ' + TARGETS_07.name, '',
                'retained %d raw' % raw)
    if name in CAPITAL_ANCHOR:
        gbp = CAPITAL_ANCHOR[name]
        grade, method, conf = 'MEASURED', 'measured', 'high'
        basis = ('formula: individually measured build price bound directly in 1900 '
                 'GBP on vehicle purchase; %s GBP1900 x 2018.617 = %s raw'
                 % (gbp, raw_of_gbp(gbp)))
        source = GT_SOURCES + '; ' + PRICE_REPORT
        years = ''
        comment = 'direct measured anchor %s GBP1900' % gbp
        if name in ('SRInvicta', 'SRInvictaOil'):
            basis = ('formula: measured 1939 build cost GBP 276,434 / vehicle purchase '
                     '1939 = 134 gives 2,062.94 GBP1900; rounded to 206,294 GBP1900 '
                     'for both fits of the hull')
            source = DOVER_PHOTOS + '; ' + PRICE_REPORT
            years = '1939'
        elif name == 'TSSQueenMary':
            basis = ('formula: 1933 measured build cost GBP 61,805 / vehicle purchase '
                     '1933 = 125 gives 494.44 GBP1900, correctly above the 1901 '
                     'TSSKingEdward (373.79 GBP1900)')
            years = '1933'
        elif name == 'MVBalmoral':
            basis = ('formula: 1949 measured build cost GBP 154,750 / vehicle purchase '
                     '1949 = 293 gives 528.16 GBP1900')
            years = '1949'
        elif name == 'MerseyFerry':
            basis = ('formula: 1958 measured Royal Daffodil II build cost GBP 225,000 '
                     '/ vehicle purchase 1958 = 441 gives 510.20 GBP1900')
            years = '1958'
        elif name == 'POPride':
            basis = ('formula: 1987 measured Pride of Dover build cost GBP 42,000,000 '
                     '/ vehicle purchase 1987 = 3,958 gives 10,611.42 GBP1900')
            years = '1987'
        elif name.startswith('Handysize'):
            basis = ('formula: UNCTAD / Fearnley & Egers 1963 measured contract series '
                     'interpolated at 20,000 dwt (USD 3.20m / 2.80) / vehicle purchase '
                     '1963 = 478 gives 239.10 GBP1900; all seven cargo fits of the '
                     '12,600 GT hull share one capital')
            source = UNCTAD + '; ' + GT_SOURCES
            years = '1963'
        elif name.startswith('SR-N4-Mountbatten-Mk3'):
            basis = ('formula: 285,000 GBP1900 Mk 1 scaled by (320/165)^0.775 and '
                     'bounded by the measured GBP 5.0m Mk 1 to Mk 3 stretch; '
                     '285,000 x (418/250) = 476,500 GBP1900 fixes the 320/165 = 1.33 '
                     'inversion')
            grade, method, conf = 'DERIVED', 'derived', 'medium'
            years = '1968-1976'
        elif name.startswith('SR-N4'):
            basis = ('formula: measured 1968-72 SR.N4 Mk 1 build cost GBP 1.75m to '
                     'GBP 2.0m bound directly at 285,000 GBP1900')
            years = '1968-1972'
        elif name.startswith('SR-N6'):
            basis = ('formula: measured 1968 SR.N6 Winchester build cost GBP 150,000 '
                     'bound directly at 26,690 GBP1900')
            years = '1968'
        elif name.startswith('BHC-AP1-88_100'):
            basis = ('formula: 47.6 t all-up-weight AP1-88 scaled from the 2007 '
                     'BHT-130 66,000 GBP1900 by (47.6/70)^0.85, corroborated by the '
                     '1986 NQEA Courier AUD 2.8m')
            grade, method, conf = 'ESTIMATE', 'derived', 'low'
            years = '1983'
        elif name.startswith('BHC-AP1-88_400'):
            basis = ('formula: 69 t all-up-weight AP1-88/400 scaled from the 2007 '
                     'BHT-130 66,000 GBP1900 by (69/70)^0.85; both cargo fits of the '
                     'same hull share one capital')
            grade, method, conf = 'ESTIMATE', 'derived', 'low'
            years = '1998'
        elif name == 'BHT-130':
            basis = ('formula: midpoint of the measured 2007 Alaska DOT USD 9m '
                     '(56.6 GBP1900 k) and 2007 Hovertravel Solent Express GBP 6m '
                     '(75.4 GBP1900 k) gives 66,000 GBP1900')
            years = '2007'
        elif name.startswith('BHT-150') or name.startswith('BHC-BHT-150'):
            basis = ('formula: 81 t all-up-weight BHT-150 scaled from BHT-130 66,000 '
                     'GBP1900 by (81/70)^0.80; both fits of the hull share one capital')
            grade, method, conf = 'ESTIMATE', 'derived', 'low'
            years = '2005'
        elif name == 'TowpathTractor':
            basis = ('formula: measured 1950 UK industrial diesel tractor/lorry '
                     'capital GBP 1,204 / (vehicle purchase 1950 / 100 = 3.01) gives 400 GBP1900, '
                     'replacing the 1882 steam-tug GBP 3,200 error')
            years = '1950'
        elif name == 'SeineNetterDiesel':
            basis = ('formula: 1930 Scottish motor drifter Gleanaway GBP 2,800 / '
                     '(vehicle purchase 1930 / 100 = 1.25) gives 2,240 GBP1900, replacing the '
                     'sailing-barge GBP 357 error')
            years = '1930'
        elif name == 'SeineNetterSteam':
            basis = ('formula: 1938 Hansard steam drifter GBP 10,000 / (vehicle '
                     'purchase 1938 / 100 = 1.30) gives 7,692 GBP1900, scaled for the smaller '
                     '1864 wooden/iron steam netter to 4,500 GBP1900')
            grade, method, conf = 'ESTIMATE', 'derived', 'low'
            years = '1864-1938'
        elif name.startswith('PSIndustry'):
            basis = ('formula: measured 1814 Industry hull GBP 3,800 GBP1900 bound '
                     'directly for all three cargo fits of the hull')
            years = '1814'
        elif name == 'SSGreatBritain':
            basis = ('formula: measured 1843 build cost GBP 117,000 bound directly '
                     'at 144,444 GBP1900')
            years = '1843'
        elif name == 'SSGreatEastern':
            basis = ('formula: measured 1858 build cost GBP 377,200 bound directly '
                     'at 465,679 GBP1900')
            years = '1858'
        elif name == 'TSSKingEdward':
            basis = ('formula: measured 1901 build cost GBP 33,267 bound directly '
                     'at 37,379 GBP1900')
            years = '1901'
        return (gbp, grade, method, conf, basis, source, years, comment)

    if name in CANAL_CAPITAL:
        gbp = CANAL_CAPITAL[name]
        grade = 'MEASURED' if gbp in (82, 30) else 'DERIVED'
        return (gbp, grade, 'measured' if grade == 'MEASURED' else 'derived',
                'medium' if grade == 'DERIVED' else 'high',
                'formula: measured canal hull price class %s GBP1900 applied to every '
                'cargo fit of the same hull; gross tonnage is not recorded for this '
                'type, so the hull price, not a capacity bridge, sets the capital'
                % gbp,
                GT_SOURCES + '; ' + WATER_REPORT, '',
                'canal hull class %s GBP1900' % gbp)
    if name in TUG_GT:
        t = Decimal(TUG_GT[name])
        gbp = rnd(TUG_RATE * t)
        return (gbp, 'ESTIMATE', 'derived', 'medium',
                'formula: harbour and canal tug rate 47.1 GBP1900 per GT from the '
                '1882 Tasmania, applied to the %s GRT hull; %s x 47.1 = %s GBP1900'
                % (t, t, gbp), GT_SOURCES + '; ' + PRICE_REPORT, '1882',
                'tug rate 47.1 x %s GT' % t)
    if name in COASTER_NAMES:
        t = tonnage(name)
        gbp = rnd(COASTER_RATE * t)
        return (gbp, 'ESTIMATE', 'derived', 'medium',
                'formula: small coaster rate 35.0 GBP1900 per GT on the %s GRT '
                'Clyde puffer hull, giving %s GBP1900' % (t, gbp),
                GT_SOURCES + '; ' + PRICE_REPORT, '1902',
                'coaster rate 35.0 x %s GT' % t)
    if name in LARGE_CARGO_GT:
        t = Decimal(LARGE_CARGO_GT[name])
        gbp = rnd(LARGE_CARGO_BASE * (t / 1000) ** LARGE_CARGO_EXP)
        return (gbp, 'ESTIMATE', 'derived', 'low',
                'formula: large cargo steamer curve 35,000 GBP1900 x '
                '(%s/1000)^0.758 = %s GBP1900, joining the 1,000 GT coaster to the '
                '12,600 GT Handysize contract price' % (t, gbp),
                GT_SOURCES + '; ' + UNCTAD, '',
                'cargo curve 35,000 x (%s/1000)^0.758' % t)
    if name in SAILING_NAMES:
        t = tonnage(name)
        gbp = rnd(SAILING_RATE * t)
        return (gbp, 'ESTIMATE', 'derived', 'medium',
                'formula: unpowered sailing and fishing rate 18.9 GBP1900 per GT '
                'from Cambria 1906 (GBP 1,895 / vehicle purchase 1906 = 92 / 109 GT), '
                'applied to the %s GT hull; steamer machinery at 35 GBP/GT is removed'
                % t, GT_SOURCES + '; ' + PRICE_REPORT, '1906',
                'sailing rate 18.9 x %s GT' % t)

    # Passenger ferries, Ro-Pax, fast craft and river steamers.
    t = tonnage(name)
    gbp = rnd(WATER_FERRY_RATE * t ** Decimal('0.90'))
    note = ''
    if name in GT_OVERRIDE:
        note = (' The register has no usable figure, so the %s GT bridge from the '
                'brief is used.' % t)
    return (gbp, 'ESTIMATE', 'derived', 'medium',
            'formula: vehicle-purchase-deflated ferry rate 121.2 GBP1900 x GT^0.90 '
            'on the %s GT hull = %s GBP1900, replacing the 84.1 general-deflated '
            'rate.%s' % (t, gbp, note),
            GT_SOURCES + '; ' + PRICE_REPORT, '',
            'ferry rate 121.2 x %s^0.90' % t)


# --------------------------------------------------------------------- maintenance
# Audited routine-upkeep defects, in 1900 GBP a year. The remaining vessels keep
# the clean 2026-12-07 upkeep. ``share`` is the fixed-cost share of the head.
MAINT_FIX = {}
for n, a in (('BHC-AP1-88_100', 7955), ('BHC-AP1-88_400(Cool)', 10304),
             ('BHC-AP1-88_400(Piece)', 10304), ('BHT-130', 10408),
             ('BHT-150(Piece)', 11528), ('BHC-BHT-150_400(Cool)', 11528)):
    MAINT_FIX[n] = (a, 126000, 1.09, '0.60', 'hovercraft',
                    'formula: Cranfield all-up-weight curve 5692 x (AUW/11)^0.70 x '
                    '0.50 for the %s GBP1900 craft-year on the 126,000 km cycle; '
                    '60%% fixed, 40%% running, wear multiple 1.09' % a, CRANFIELD)
for suffix in ('Bulk', 'Cars', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece'):
    MAINT_FIX['Handysize' + suffix] = (
        7846, 115000, 1.10, '0.60', 'deep-sea cargo or passenger liner',
        'formula: deep-sea cargo curve 3,200 GBP1900 x (12,600/3,500)^0.70 = '
        '7,846 GBP1900 a year, replacing the collapsed 884 GBP1900 floor; '
        '60% fixed, 40% running at 115,000 km, wear multiple 1.10',
        WATER_REPORT)
MAINT_FIX['DieselTug'] = (
    472, 45000, 1.08, '0.60', 'powered coastal steamer, coaster or tug',
    'formula: coastal tug curve 1,800 GBP1900 x (94/550)^0.70 x 0.90 diesel factor '
    '= 472 GBP1900 a year on the true 94 GRT hull (not 70 GT), above the 80 GT '
    'IronSteamTug at 467.6 GBP1900; wear multiple 1.08', WATER_REPORT)
MAINT_FIX['FBM-Hydrocat'] = (
    193.5, 90000, 1.09, '0.60', 'diesel ferry, Ro-Pax or fast craft',
    'formula: fast-ferry curve from River-Runner-150 (282.7 GBP1900 at 60 GT) '
    'scaled by (35/60)^0.70 = 193.5 GBP1900 a year on the true 35 GT hull (not '
    '60 GT), between ThameslineRiverbus at 22 GT and River-Runner-150 at 60 GT; '
    'wear multiple 1.09', FERRY_REPORT)
MAINT_FIX['ClydeCargoSteamerHull'] = (
    1599, 45000, 1.13, '0.60', 'powered coastal steamer, coaster or tug',
    'formula: deep-sea cargo curve 3,200 GBP1900 x (1,300/3,500)^0.70 = 1,599 '
    'GBP1900 a year on the corrected 1,300 GT hull, below the 7,168 GRT '
    'ClanLineSteamer at 5,279 GBP1900; 60% fixed, wear multiple 1.13', WATER_REPORT)
MAINT_FIX['BantamPusher'] = (
    14.4, 15000, 1.08, '0.60', 'inland motor canal craft',
    'formula: inland motor canal craft curve anchored on SteamNarrowboatTug '
    '(13 GRT) at 14.4 GBP1900 a year; 60% fixed, 40% running at 15,000 km, wear '
    'multiple 1.08', WATER_REPORT)
MAINT_FIX['SteamBargeTug'] = (
    27.1, 15000, 1.13, '0.60', 'inland motor canal craft',
    'formula: inland motor canal craft curve 14.4 GBP1900 x (32/13)^0.70 = 27.1 '
    'GBP1900 a year on the 32 GRT hull; 60% fixed, 40% running at 15,000 km, '
    'wear multiple 1.13', WATER_REPORT)
MAINT_FIX['TowpathTractor'] = (
    30.0, 15000, 1.15, '0.25', 'towpath tractor',
    'formula: 1950 land canal tractor at 15,000 km a year and 30.0 GBP1900 '
    'routine upkeep, split 25% fixed and 75% running at wear multiple 1.15 '
    '(fixed_cost 631 raw)', WATER_REPORT)
MAINT_FIX['SeineNetterSteam'] = (
    425, 25000, 1.13, '0.60', 'powered coastal steamer, coaster or tug',
    'formula: coastal fishing curve 1,800 GBP1900 x (70/550)^0.70 = 425 GBP1900 '
    'a year for the 1864 70 GT steam netter, 9.4% of the 4,500 GBP1900 capital; '
    '60% fixed, wear multiple 1.13', WATER_REPORT)
HORSE_FIX = {'BoatHorsesSingle': 3785, 'BoatHorsesFly': 7570}


def maintenance_of(name):
    """Return (fixed_cost, runningcost, max_running_cost, group) after the fixes."""
    if name in HORSE_FIX:
        return HORSE_FIX[name], 0, 0, 'horse'
    if name in MAINT_FIX:
        a, ref, M, share, _klass, basis, source = MAINT_FIX[name]
        fixed = fixed_of(a, share)
        rc, mrc, target = run_of(a, ref, M, share)
        return fixed, rc, mrc, 'maintenance'
    return (int(prior_value(name, 'fixed_cost', '0')),
            int(prior_value(name, 'runningcost', '0')),
            int(prior_value(name, 'max_running_cost', '0')), 'maintenance')


# ------------------------------------------------------------------------ overhaul
# Survey interval in years, reference kilometrage, initial/maximum overhaul shares
# and the overhaul count/duration fields, by 2026-12-07 class.
OVERHAUL_CLASS = {
    'deep-sea cargo or passenger liner': (5, 0.05, 0.15, 6, 4),
    'diesel ferry, Ro-Pax or fast craft': (1, 0.02, 0.02, 6, 4),
    'powered coastal steamer, coaster or tug': (5, 0.05, 0.15, 6, 4),
    'inland motor canal craft': (5, 0.05, 0.15, 6, 4),
    'unpowered canal craft': (5, 0.05, 0.15, 6, 4),
    'rowed skiff': (5, 0.05, 0.15, 3, 2),
    'deep-sea sailing hull': (5, 0.03, 0.10, 3, 8),
    'sailing inshore and fishing craft': (5, 0.03, 0.10, 3, 8),
    'towpath tractor': (1, 0.10, 0.30, 2, 3),
    'hovercraft': (1, 0.02, 0.02, 6, 4),
    '1814 coastal steamer hull': (5, 0.05, 0.15, 6, 4),
    'water dry-docking provision': (5, 0.05, 0.15, 6, 4),
    'coastal steamer docking': (5, 0.05, 0.15, 6, 4),
    'ferry annual docking': (1, 0.02, 0.02, 6, 4),
}
FAST_UNPOWERED = {'PacketBarge'} | {'Flyboat' + s for s in ('Cool', 'Mail', 'Pax', 'Piece')} \
    | {'TugBarge' + s for s in ('Bulk', 'Cool', 'Livestock', 'Long', 'Oil', 'Piece')}
GROUPED_REF = {
    'deep-sea cargo or passenger liner': 115000,
    'inland motor canal craft': 15000,
    'rowed skiff': 3500,
    'deep-sea sailing hull': 50000,
    'sailing inshore and fishing craft': 12000,
    'hovercraft': None,
}
GROUPED_MDBO = {
    'deep-sea cargo or passenger liner': 7557,
    'inland motor canal craft': 986,
    'rowed skiff': 230,
    'deep-sea sailing hull': 3286,
    'sailing inshore and fishing craft': 789,
    'unpowered canal craft': 657,
}


def ref_km_of(name, klass):
    if klass in ('towpath tractor',):
        return 80000
    if klass == 'unpowered canal craft':
        return 15000 if name in FAST_UNPOWERED else 10000
    if klass == 'deep-sea cargo or passenger liner':
        return 115000
    if klass == 'inland motor canal craft':
        return 15000
    if klass == 'rowed skiff':
        return 3500
    if klass == 'deep-sea sailing hull':
        return 50000
    if klass == 'sailing inshore and fishing craft':
        return 12000
    if name in MAINT_FIX:
        return MAINT_FIX[name][1]
    text = prior_basis(name)
    m = re.search(r'at\s+([\d,]+)\s+km a year', text)
    if m:
        return int(m.group(1).replace(',', ''))
    raise SystemExit('no reference kilometrage for %s (%s)' % (name, klass))


def overhaul_of(name, cost_raw):
    """Return (initial, maximum, mdbo, obm, omt, klass, ref, years, shares)."""
    if name in HORSE_FIX:
        # The horse death and replacement policy is unchanged in this pass.
        return (int(prior_value(name, 'initial_overhaul_cost', '0')),
                int(prior_value(name, 'max_overhaul_cost', '0')),
                int(prior_value(name, 'max_distance_between_overhauls', '0')),
                int(prior_value(name, 'overhauls_before_max_cost', '0')),
                int(prior_value(name, 'overhaul_month_tenths', '0')),
                'towpath horse replacement', 0, 0, ('0', '0'))
    klass = MAINT_FIX[name][4] if name in MAINT_FIX else prior_class(name)
    if name == 'TowpathTractor':
        klass = 'towpath tractor'
    if klass not in OVERHAUL_CLASS:
        raise SystemExit('no overhaul class for %s (%r)' % (name, klass))
    years, s_init, s_max, obm, omt = OVERHAUL_CLASS[klass]
    ref = ref_km_of(name, klass)
    mdbo = mdbo_of(ref, years)
    if klass in ('diesel ferry, Ro-Pax or fast craft', 'hovercraft', 'ferry annual docking'):
        # Keep 0.05 on a large non-hovercraft ferry whose existing event is 0.05.
        old_init = int(prior_value(name, 'initial_overhaul_cost', '0'))
        old_cost = int(prior_value(name, 'cost', '0'))
        if klass != 'hovercraft' and old_cost and old_init >= rnd(Decimal(old_cost) * Decimal('0.045')):
            s_init = s_max = Decimal('0.05')
    init = rnd(Decimal(s_init) * cost_raw)
    maximum = rnd(Decimal(s_max) * cost_raw)
    return init, maximum, mdbo, obm, omt, klass, ref, years, (s_init, s_max)


# ------------------------------------------------------------------------ upgrades
UPGRADE_FIX = {
    'SRInvictaOil': ('0.071', '7.1% oil-firing conversion estimate of the unified '
                              '1939 hull capital'),
    'ps-premier-covered': ('0.15', '15% deck-saloon covering estimate of the '
                                    '1846 hull capital'),
    'POSuperEuropeanMixed': ('0.20', '20% passenger-deck conversion estimate of the '
                                      '28138 GT Ro-Pax hull capital'),
}


# --------------------------------------------------------------------------- emit
rows: list[dict] = []
seen: set[tuple[str, str, str]] = set()
final: dict[tuple[str, str], str] = {}
changes: list[tuple[str, str, str, str]] = []


def emit(name, field, value, group, grade, method, confidence, basis, source,
         conversion, comment, klass, scope, anchor, years=''):
    d = live[name]
    key = (d['dat_file'], name, field)
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    seen.add(key)
    final[(name, field)] = str(value)
    before = (d.get(field) or '').strip()
    if before != str(value):
        changes.append((name, field, before or '0', str(value)))
    rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle', 'field': field,
        'value': str(value), 'grade': grade, 'basis': basis, 'source': source,
        'conversion': conversion, 'method': method, 'confidence': confidence,
        'anchor': anchor, 'anchor_years': years, 'comment': comment,
        'class': klass, 'class_scope': scope, 'class_share': '0',
        'status': STATUS, 'approved_by': APPROVED_BY, 'approved_date': APPROVED_DATE,
        'sheet': SHEET, 'group': group,
    })


for name in sorted(paid, key=str.lower):
    d = live[name]
    gbp, grade, method, conf, basis, source, years, comment = capital_of(name)
    cost_raw = raw_of_gbp(gbp)
    scope_capital = 'cargo fits of the %s hull' % by_name[name]['family']
    emit(name, 'cost', cost_raw, 'capital', grade, method, conf, basis, source,
         CONV_CAPITAL, comment, 'water vessel capital', scope_capital, 'new', years)

    fixed, rc, mrc, _group = maintenance_of(name)
    if name in HORSE_FIX:
        mbasis = ('formula: measured %s GBP1900 a year horse keep / 0.01188936 = '
                  '%s raw, matching the other horses in the pakset; the horse '
                  'death/replacement overhaul fields are unchanged'
                  % (45 if name.endswith('Single') else 90, fixed))
        msource = HORSE_REPORT + '; ' + TARGETS_07.name
        mgrade, mmethod, mconf = 'MEASURED', 'measured', 'high'
        mclass = 'towpath horse team'
    elif name in MAINT_FIX:
        _a, _ref, _M, _share, mclass, mbasis, msource = MAINT_FIX[name]
        mgrade, mmethod, mconf = 'ESTIMATE', 'derived', 'low'
    else:
        mbasis = ('formula: clean 2026-12-07 routine upkeep retained; %s raw fixed '
                  'and %s/%s raw running fields carried forward unchanged'
                  % (fixed, rc, mrc))
        msource = WATER_REPORT + '; ' + str(TARGETS_07.name)
        mgrade, mmethod, mconf = 'ESTIMATE', 'derived', 'low'
        mclass = prior_class(name) or 'water vessel routine upkeep'
    for field, value in (('fixed_cost', fixed), ('runningcost', rc),
                         ('max_running_cost', mrc)):
        conv = CONV_FIXED if field == 'fixed_cost' else CONV_RUN
        emit(name, field, value, 'maintenance' if name not in HORSE_FIX else 'horse',
             mgrade, mmethod, mconf, mbasis, msource, conv,
             'fixed=%d, running=%d/%d raw' % (fixed, rc, mrc), mclass,
             'routine upkeep of %s' % scope_capital, 'mid-life', years)

    init, maximum, mdbo, obm, omt, oclass, ref, years_o, shares = overhaul_of(name, cost_raw)
    if name in HORSE_FIX:
        obasis = ('formula: horse death and replacement policy from user direction '
                  '2026-12-01 retained unchanged: zero overhaul distance, '
                  'overhaul equal to the horse capital, with the existing '
                  'overhaul count and duration')
    else:
        obasis = ('formula: %s on a %s-year survey at %s reference km a year; '
                  'max_distance_between_overhauls %s x %s years / 76.0917 = %s; '
                  'overhaul events are %s and %s of the %d raw capital; '
                  '%s overhauls before maximum cost, %s tenths of a month'
                  % (oclass, years, ref, ref, years, mdbo, shares[0], shares[1],
                     cost_raw, obm, omt))
    osource = WATER_REPORT + '; ' + VEHICLE_MODEL
    for field, value, conv in (
            ('initial_overhaul_cost', init, CONV_OVERHAUL),
            ('max_overhaul_cost', maximum, CONV_OVERHAUL),
            ('max_distance_between_overhauls', mdbo, CONV_KM),
            ('overhauls_before_max_cost', obm, CONV_KM),
            ('overhaul_month_tenths', omt, CONV_KM)):
        emit(name, field, value, 'overhaul', 'DERIVED', 'derived', 'medium',
             obasis, osource, conv,
             'class %s, ref %s km, %s yr, mdo %d, %d/%d raw events'
             % (oclass, ref, years, mdbo, init, maximum), oclass,
             '%s survey class' % oclass, 'mid-life', years)

    if name in UPGRADE_FIX:
        share, why = UPGRADE_FIX[name]
        value = rnd(Decimal(share) * cost_raw)
        ubasis = ('formula: %s; %s x %d raw new-build capital = %d raw upgrade '
                  'price' % (why, share, cost_raw, value))
        emit(name, 'upgrade_price', value, 'upgrade', 'DERIVED', 'derived', 'medium',
             ubasis, PRICE_REPORT + '; ' + VEHICLE_MODEL, CONV_CAPITAL,
             'conversion upgrade %s x %d = %d raw' % (share, cost_raw, value),
             'ship conversion upgrade', 'converted fit of the same hull', 'mid-life', '')

# The two invisible mail lockers have no independent overhaul cycle.
for name in ('railway-mail-locker', 'railway-mail-locker-rear'):
    if name not in live:
        raise SystemExit('mail locker missing from live tree: ' + name)
    emit(name, 'max_distance_between_overhauls', 0, 'overhaul', 'DERIVED',
         'derived', 'medium',
         'formula: an invisible mail compartment inside a rail vehicle has no '
         'independent running distance, so its overhaul distance is zero',
         VEHICLE_MODEL, CONV_KM, 'mail locker mdo set to 0',
         'invisible mail compartment', 'mail lockers in boats/holds/', 'mid-life')


# ------------------------------------------------------------------- self-check
# A family must not carry two values for any field after the pass.
families = defaultdict(list)
for r in registry:
    families[r['family']].append(r['base_name'])
conflicts = []
for family, members in families.items():
    present = [n for n in members if (n, CHECK_FIELDS[0]) in final]
    if len(present) < 2:
        continue
    for field in CHECK_FIELDS:
        values = {final.get((n, field), (live[n].get(field) or '').strip())
                  for n in present}
        if len(values) > 1:
            conflicts.append((family, field, sorted(values)))
if conflicts:
    for family, field, values in conflicts:
        print('FAMILY CONFLICT %s %s %s' % (family, field, values))
    raise SystemExit('family unification check failed: %d conflicts' % len(conflicts))

# --------------------------------------------------------------------------- write
with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    w.writerows(rows)

print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
by_group = Counter(r['group'] for r in rows)
by_field = Counter(r['field'] for r in rows)
for group in ('capital', 'horse', 'maintenance', 'overhaul', 'upgrade'):
    print('  group %-12s %4d rows' % (group, by_group[group]))
print('  fields: ' + ', '.join('%s=%d' % (f, by_field[f]) for f in sorted(by_field)))
print('  objects touched: %d (paid vessels %d, mail lockers 2)'
      % (len(set((r['dat_file'], r['base_name']) for r in rows)), len(paid)))
print('  family conflicts: 0')

# ------------------------------------------------------------------- before/after
FIELDS_SHOW = ['cost', 'fixed_cost', 'runningcost', 'max_running_cost',
               'initial_overhaul_cost', 'max_overhaul_cost',
               'max_distance_between_overhauls', 'overhauls_before_max_cost',
               'overhaul_month_tenths', 'upgrade_price']
changed_names = sorted(set(n for n, _f, _b, _a in changes), key=str.lower)
print('\nbefore -> after for %d vessels with at least one changed field' % len(changed_names))
print('  %-42s %s' % ('object', '  '.join('%-9s' % f[:9] for f in FIELDS_SHOW)))
for name in changed_names:
    cells = []
    for field in FIELDS_SHOW:
        before = (live[name].get(field) or '').strip() or '-'
        after = final.get((name, field), before)
        if before == after:
            cells.append(' ' * 9)
        else:
            cells.append('%s>%s' % (before, after))
    print('  %-42s %s' % (name, '  '.join('%9s' % c for c in cells)))
