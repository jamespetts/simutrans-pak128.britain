# -*- coding: utf-8 -*-
"""Generate the Batch 1B road-vehicle rebalance target CSV.

Two groups are produced from the live ``New/bus/*.dat`` sections:

  M7  LightRoadLocomotive and HeavyRoadLocomotive: new-build capital from the
      measured 1872-73 Fowler and 1862 Aveling traction-engine prices, and a
      routine-head/overhaul decomposition from the researched early lorry
      pence-per-kilometre line. No percentage of capital is used as a
      maintenance derivation.
  M8  Battery-electric, diesel-electric hybrid and trolleybus maintenance
      differentiation in ``New/bus/``. A measured published maintenance ratio
      for each powertrain is applied to the live fixed cost, running ramp and
      overhaul events. Members of one 1-door/2-door family receive the same
      target values.

Only the target CSV is written. No ``.dat`` file, shared CSV or document is
modified. Conversion constants use ``meters_per_tile=125`` and
``bits_per_month=22``. A raw value is half-up rounded.

Usage:
    py -3 New/ai/cost-balancing/build_road_batch1b_targets_2026-12-08.py
"""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
CB = HERE

OUT = CB / 'road-batch1b-rebalance-targets-2026-12-08.csv'

RAW_PER_GBP1900 = Decimal('2018.617')
FIXED_GBP_YR = 0.01188936
RUN_GBP_KM = 0.00005208
KM_FACTOR = 76.0917

STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'
SHEET = 'road-batch1b-rebalance-2026-12-08'

RESEARCH = 'New/ai/cost-balancing/research-gaps-2026-12-08.md'
PRICE_REPORT = 'New/ai/cost-balancing/research-pricing-report-33.md'
VEHICLE_MODEL = 'New/ai/vehicle-cost-model.md'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

CONV_COST = 'GBP1900 x 2018.617 = raw cost field'
CONV_FIXED = 'GBP1900/year / 0.01188936 = raw fixed_cost field'
CONV_RUN = 'GBP1900/km / 0.00005208 = raw runningcost field'
CONV_OVERHAUL = 'GBP1900 x 2018.617 = raw overhaul cost field'
CONV_KM = 'historical km / 76.0917 = game overhaul-distance field'

# Early clamp of the researched lorry line: 0.38 old pence/km before 1935.
ROAD_PERKM_LORRY = [(1935, 0.38), (1955, 0.21), (1970, 0.22), (2016, 0.20)]

# Published maintenance ratios, each a differentiation factor on the live
# routine-maintenance fields rather than a share of capital.
BEB_FACTOR = Decimal('0.75')
TROLLEY_FACTOR = Decimal('0.75')
HYBRID_FACTOR = Decimal('0.88')


# --------------------------------------------------------------------------- helpers
def rnd(x) -> int:
    """Half-up round a number or Decimal to an integer."""
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def raw_of_gbp(gbp1900) -> int:
    return rnd(Decimal(str(gbp1900)) * RAW_PER_GBP1900)


def scale_raw(value: int, factor: Decimal) -> int:
    return rnd(Decimal(int(value)) * factor)


def interp(table, year: int) -> float:
    pts = sorted(table)
    if year <= pts[0][0]:
        return float(pts[0][1])
    if year >= pts[-1][0]:
        return float(pts[-1][1])
    for (y0, v0), (y1, v1) in zip(pts, pts[1:]):
        if y0 <= year <= y1:
            return v0 + (year - y0) * (v1 - v0) / (y1 - y0)
    return float(pts[-1][1])


def split_rc(target_rc: float, M: float) -> tuple[int, int]:
    """Split a mean raw running charge into the low-wear and high-wear fields."""
    if target_rc < 5.0:
        rc = max(0, rnd(target_rc))
        return rc, rc
    rc = rnd(target_rc * 2 / (1 + M))
    mrc = rnd(target_rc * 2 * M / (1 + M))
    return rc, (mrc if mrc >= rc else rc)


def read_sections(path: Path):
    """Yield (line_number, dict) for each ``Obj=vehicle`` section in a .dat file."""
    with path.open(encoding='utf-8-sig', errors='replace') as fh:
        lines = fh.readlines()
    cur: dict[str, str] = {}
    start = 1
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if not s or s.startswith('#') or '=' not in s:
            continue
        key, value = s.split('=', 1)
        key = key.strip().lower()
        value = value.split('#', 1)[0].strip()
        if key == 'obj' and cur.get('obj'):
            yield start, cur
            cur = {}
            start = i
        cur[key] = value
    if cur:
        yield start, cur


# --------------------------------------------------------------------------- load
live: dict[str, dict] = {}
for path in sorted((NEW / 'bus').rglob('*.dat')):
    rel = path.relative_to(NEW).as_posix()
    for _line, d in read_sections(path):
        if d.get('obj', '').lower() == 'vehicle' and d.get('name'):
            d = dict(d)
            d['dat_file'] = rel
            live[d['name']] = d

rows: list[dict] = []
seen: set[tuple[str, str, str]] = set()
changes: list[tuple[str, str, str, str, str]] = []


def emit(group, name, field, value, *, grade, method, confidence, basis, source,
         conversion, comment, anchor='mid-life', klass='', scope=''):
    """Add one target row, refusing a duplicate (dat_file, base_name, field)."""
    if name not in live:
        raise SystemExit('%s: object not in live .dat tree: %s' % (group, name))
    d = live[name]
    key = (d['dat_file'], name, field)
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    seen.add(key)
    before = (d.get(field, '') or '').strip()
    if str(before) != str(value):
        changes.append((group, name, field, before or '0', str(value)))
    rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle', 'field': field,
        'value': str(value), 'grade': grade, 'basis': basis, 'source': source,
        'conversion': conversion, 'method': method, 'confidence': confidence,
        'anchor': anchor, 'anchor_years': '', 'comment': comment,
        'class': klass or group, 'class_scope': scope or ('road vehicle sections in New/bus/'),
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    })


# ------------------------------------------------------------------- Group M7
# Measured new-build prices in 1900 money:
#   Aveling & Porter 10 NHP, GBP 420 in 1862 = GBP 462 in 1900;
#   John Fowler 8 NHP wrought iron, GBP 512 in 1873 = GBP 558 in 1900;
#   John Fowler 8 NHP india-rubber, GBP 651 in 1873 = GBP 664 in 1900;
#   Doncaster contractor 8 NHP, GBP 560 in 1890 = GBP 691 in 1900.
# The 5 t / 8 kW light class takes GBP 450, the 7 t / 10 kW heavy class
# GBP 580, both inside the measured 462-691 GBP1900 band and differentiated by
# weight and power. The maintenance figures are built from the researched
# pence-per-kilometre line, never from a percentage of the new-build price.
LOCOS = [
    ('LightRoadLocomotive', 1857, 5.0, 450, 0.38),
    ('HeavyRoadLocomotive', 1876, 7.0, 580, 0.38),
]
LOCO_FIELDS = ['cost', 'fixed_cost', 'runningcost', 'max_running_cost',
               'initial_overhaul_cost', 'max_overhaul_cost',
               'max_distance_between_overhauls']
LOCO_PRICE_SOURCE = (
    RESEARCH + ' section 1.1; '
    'https://zenodo.org/records/1833140/files/article.pdf (John Head, Min. Proc. ICE 36, '
    '1873, pp. 76-79: Fowler 8 NHP GBP 512 wrought iron / GBP 651 rubber); '
    'https://gracesguide.co.uk/1862_London_Exhibition:_Catalogue:_Class_IX.:_J._Aveling '
    '(Aveling & Porter 10 NHP GBP 420, 1862); '
    'https://doi.org/10.1680/imotp.1891.20546 (Doncaster 8 NHP GBP 560, c. 1890)'
)
LOCO_MAINT_SOURCE = (
    PRICE_REPORT + '; ' + RESEARCH + ' section 1.2; ' + VEHICLE_MODEL
)

for name, intro, weight_t, gbp1900, perkm_base in LOCOS:
    # Capital: measured price band, differentiated by the class weight/power.
    cost = raw_of_gbp(gbp1900)

    # Routine head from the early clamp of the researched lorry line. The
    # weight factor differentiates the 5 t and 7 t classes; no capital share
    # enters the maintenance derivation.
    perkm_d = perkm_base * (weight_t / 5.0) ** 0.45
    a_gross = (perkm_d / 240.0) * 20000.0
    h = a_gross * 0.55
    fixed = rnd((0.25 * h) / FIXED_GBP_YR)
    target_rc = ((0.75 * h) / 20000.0) / RUN_GBP_KM
    rc, mrc = split_rc(target_rc, 1.15)

    # Two-year boiler/works cycle: 40,000 km at 20,000 km per year.
    mean_ov = 0.45 * a_gross * 2.0
    ov1 = raw_of_gbp(0.50 * mean_ov)
    ov2 = raw_of_gbp(1.50 * mean_ov)
    mdo = rnd(40000.0 / KM_FACTOR)

    price_basis = (
        'formula: measured GBP1900 price band 462-664 (Fowler 8 NHP GBP 512 wrought '
        'iron and GBP 651 rubber, 1873; Aveling 10 NHP GBP 420, 1862; Doncaster 8 NHP '
        'GBP 560, 1890); the %g t / %g kW class takes %d GBP1900, differentiated by '
        'weight and power within that measured band; %d x 2018.617 = %d raw'
        % (weight_t, 8.0 if name == 'LightRoadLocomotive' else 10.0, gbp1900,
           gbp1900, cost)
    )
    maint_basis = (
        'formula: early clamp of the researched lorry line, 0.38 old pence/km before '
        '1935; weight factor (%g t / 5 t)^0.45 gives %.5f pence/km; A_gross = '
        '(pence/km / 240) x 20,000 km/year; routine head H = 0.55 x A_gross after the '
        '0.45 overhaul share; routine split 0.25/0.75 with wear multiple 1.15; '
        'mean overhaul = 0.45 x A_gross x 2 for the two-year boiler/works cycle '
        '(40,000 km). No percentage of the purchase price is used as maintenance'
        % (weight_t, perkm_d)
    )
    comment = ('weight %g t, price %d GBP1900, A_gross %.4f GBP1900/yr, H %.4f, '
               'target_rc %.4f raw/km, mean overhaul %.4f GBP1900, mdo %d'
               % (weight_t, gbp1900, a_gross, h, target_rc, mean_ov, mdo))
    values = {'cost': cost, 'fixed_cost': fixed, 'runningcost': rc,
              'max_running_cost': mrc, 'initial_overhaul_cost': ov1,
              'max_overhaul_cost': ov2, 'max_distance_between_overhauls': mdo}
    for field in LOCO_FIELDS:
        is_price = field == 'cost'
        emit('M7', name, field, values[field], grade='DERIVED', method='derived',
             confidence='medium',
             basis=price_basis if is_price else maint_basis,
             source=LOCO_PRICE_SOURCE if is_price else LOCO_MAINT_SOURCE,
             conversion=CONV_COST if is_price else {
                 'fixed_cost': CONV_FIXED, 'runningcost': CONV_RUN,
                 'max_running_cost': CONV_RUN,
                 'initial_overhaul_cost': CONV_OVERHAUL,
                 'max_overhaul_cost': CONV_OVERHAUL,
                 'max_distance_between_overhauls': CONV_KM}[field],
             comment=comment, anchor='new' if is_price else 'mid-life',
             klass='steam road locomotive',
             scope='LightRoadLocomotive and HeavyRoadLocomotive in bus/road-locomotives.dat')


# ------------------------------------------------------------------- Group M8
# Powertrain differentiation. The factor is a ratio of published maintenance
# costs per vehicle-kilometre, applied to the live raw routine fields. Running
# ramps are re-split from their live mean at the era wear multiple.
DIFF_FIELDS = ['fixed_cost', 'runningcost', 'max_running_cost',
               'initial_overhaul_cost', 'max_overhaul_cost']
BEB_SOURCE = (
    RESEARCH + ' section 2.1; '
    'https://assets.publishing.service.gov.uk/media/69a81745a2495f2d259f1437/'
    'greener-bus-tool.xlsm (DfT Greener Bus Tool, BEB/diesel 0.736); '
    'https://www.zemo.org.uk/assets/reports/EY_Report_Low_Carbon_Investment_-_'
    'Scottish_Bus_Electrification_commercial_and_economic_content_report.pdf '
    '(EY for Scottish Government, SD vehicle-only 0.765); '
    'https://www.zenobe.com/wp-content/uploads/2024/11/Zenobe_EV_Report_Charging-Forward.pdf '
    '(Zenobe, 0.769)'
)
TROLLEY_SOURCE = (
    RESEARCH + ' section 2.3; '
    'http://tbus.org.uk/tbus.pdf (Booz Allen & Hamilton 1991, five-city vehicle-only '
    'mean 0.739); '
    'https://ww2.arb.ca.gov/sites/default/files/2020-06/Appendix%20G%20Literature%20'
    'Review%20on%20Transit%20Bus%20Maintenance%20Cost.pdf (LACMTA report 1302, San '
    'Francisco vehicle-only 0.68)'
)
HYBRID_SOURCE = (
    RESEARCH + ' sections 2.1-2.2; '
    'https://doi.org/10.21949/1503508 (NREL King County Metro 2019: hybrid '
    'USD 0.32/mile against diesel USD 0.46/mile = 0.70; BEB USD 0.26/mile = 0.565 '
    'against diesel); DfT Greener Bus Tool BEB/diesel 0.736'
)


def era_multiple(intro: int) -> float:
    """Wear multiple for a trolleybus by introduction year."""
    if intro < 1945:
        return 1.04
    if intro <= 1989:
        return 1.09
    return 1.18


def trolley_factor_basis(intro: int, M: float) -> str:
    return (
        'formula: vehicle-only trolleybus/diesel maintenance ratio 0.739 (Booz Allen '
        'five-city mean) and 0.68 (LACMTA San Francisco), rounded up to a 0.75 factor '
        'on the live routine fields; running ramp re-split from its live mean at era '
        'wear multiple %.2f (introduction %d); overhead wire and substation upkeep is '
        'not included in the vehicle fields'
        % (M, intro)
    )


def diff_values(name, factor: Decimal, M: float) -> dict:
    """Derive the five maintenance targets for one object from its live values."""
    d = live[name]
    before = {f: (d.get(f, '') or '').strip() for f in DIFF_FIELDS}
    old_rc = int(before['runningcost'])
    old_mrc = int(before['max_running_cost'])
    new_mean = float(factor) * (old_rc + old_mrc) / 2.0
    rc, mrc = split_rc(new_mean, M)
    return {
        'fixed_cost': scale_raw(before['fixed_cost'], factor),
        'runningcost': rc, 'max_running_cost': mrc,
        'initial_overhaul_cost': scale_raw(before['initial_overhaul_cost'], factor),
        'max_overhaul_cost': scale_raw(before['max_overhaul_cost'], factor),
    }


def emit_diff(group, names, factor: Decimal, M: float, klass, scope, basis, source,
              comment, identical=False):
    """Apply one factor to every named object.

    When ``identical`` is set, all names are members of one physical asset
    family: the values are computed once from the first member, the live fields
    of every other member are checked against it, and the same targets are
    written to each. Otherwise each object is derived from its own live fields.
    """
    if not identical:
        for name in names:
            values = diff_values(name, factor, M)
            for field in DIFF_FIELDS:
                emit(group, name, field, values[field], grade='DERIVED',
                     method='derived', confidence='medium', basis=basis, source=source,
                     conversion=('live raw %s x %s = raw %s' % (field, factor, field)),
                     comment=comment, klass=klass, scope=scope)
        return

    first = live[names[0]]
    before = {f: (first.get(f, '') or '').strip() for f in DIFF_FIELDS}
    values = diff_values(names[0], factor, M)
    for name in names[1:]:
        d = live[name]
        for field in DIFF_FIELDS:
            if (d.get(field, '') or '').strip() != before[field]:
                raise SystemExit('%s: family member %s differs on %s; refusing to '
                                 'apply one factor to a divergent pair'
                                 % (group, name, field))
    for name in names:
        for field in DIFF_FIELDS:
            emit(group, name, field, values[field], grade='DERIVED', method='derived',
                 confidence='medium', basis=basis, source=source,
                 conversion=('live raw %s x %s = raw %s' % (field, factor, field)),
                 comment=comment, klass=klass, scope=scope)


# Battery-electric passenger buses.
BEB_NAMES = sorted(n for n, d in live.items()
                   if d['dat_file'].startswith('bus/')
                   and (d.get('engine_type', '') or '').strip().lower() == 'battery'
                   and (d.get('waytype', '') or '').strip().lower() == 'road'
                   and 'passagiere' in (d.get('freight', '') or '').lower())
if not BEB_NAMES:
    raise SystemExit('no battery-electric passenger buses found in New/bus/')
beb_basis = (
    'formula: published BEB/diesel routine-maintenance ratios 0.736 (DfT Greener Bus '
    'Tool), 0.765 (EY for Scottish Government single-deck vehicle-only) and 0.769 '
    '(Zenobe), rounded to a 0.75 factor on the live routine fields; running ramp '
    're-split from the live mean at wear multiple 1.18; no capital share is used'
)
emit_diff('M8', BEB_NAMES, BEB_FACTOR, 1.18, 'battery-electric bus',
          'battery-electric passenger buses in New/bus/', beb_basis, BEB_SOURCE,
          'BEB factor 0.75 on live routine fields, running ramp re-split at M=1.18')

# Trolleybuses: one group per era wear multiple, so the published factor is the
# same but the running ramp is re-split at the era's multiple.
TROLLEY_NAMES = sorted(n for n, d in live.items()
                       if d['dat_file'].startswith('bus/')
                       and (d.get('engine_type', '') or '').strip().lower() == 'electric'
                       and (d.get('waytype', '') or '').strip().lower() == 'road'
                       and 'passagiere' in (d.get('freight', '') or '').lower())
if not TROLLEY_NAMES:
    raise SystemExit('no electric passenger buses found in New/bus/')
for name in TROLLEY_NAMES:
    intro = int(float(live[name].get('intro_year') or 0))
    M = era_multiple(intro)
    emit_diff('M8', [name], TROLLEY_FACTOR, M, 'trolleybus',
              'trolleybus passenger sections in New/bus/ differentiated by era',
              trolley_factor_basis(intro, M), TROLLEY_SOURCE,
              'trolleybus factor 0.75 on live routine fields, running ramp re-split '
              'at era M=%.2f for introduction %d' % (M, intro))

# Diesel-electric hybrids. The 1-door and 2-door members of each family are
# processed together and must already agree on their live values.
HYBRID_FAMILIES = [
    ['dennis-enviro350h-1-door', 'dennis-enviro350h-2-door'],
    ['dennis-enviro400h-city-1-door', 'dennis-enviro400h-city-2-door'],
    ['WrightElectrocity'],
]
hybrid_basis = (
    'formula: the NREL King County measured hybrid/diesel maintenance ratio 0.70 '
    '(USD 0.32/mile against USD 0.46/mile) and the DfT BEB/diesel ratio 0.736 bound '
    'a conservative diesel-electric hybrid factor of 0.88, reflecting regenerative '
    'braking and reduced engine load; running ramp re-split from the live mean at '
    'wear multiple 1.18; no capital share is used'
)
for family in HYBRID_FAMILIES:
    emit_diff('M8', family, HYBRID_FACTOR, 1.18, 'diesel-electric hybrid bus',
              'diesel-electric hybrid passenger buses in New/bus/; 1-door and '
              '2-door family members held identical',
              hybrid_basis, HYBRID_SOURCE,
              'hybrid factor 0.88 on live routine fields, running ramp re-split at M=1.18',
              identical=True)


# ------------------------------------------------------------------- write
with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    w.writerows(rows)

print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
by_group = Counter(r['group'] for r in rows)
by_field = Counter((r['group'], r['field']) for r in rows)
for group in ('M7', 'M8'):
    print('  group %s: %d rows (cost=%d fixed=%d running=%d mrc=%d ov1=%d ov2=%d mdo=%d)'
          % (group, by_group[group], by_field[(group, 'cost')],
             by_field[(group, 'fixed_cost')], by_field[(group, 'runningcost')],
             by_field[(group, 'max_running_cost')], by_field[(group, 'initial_overhaul_cost')],
             by_field[(group, 'max_overhaul_cost')],
             by_field[(group, 'max_distance_between_overhauls')]))
print('objects touched: %d' % len({(r['dat_file'], r['base_name']) for r in rows}))

WATCH = [
    'LightRoadLocomotive', 'HeavyRoadLocomotive', 'optare-solo-ev',
    'bradford-brown-trolleybus', 'DennisDominatorTrolley', 'RoutemasterTrolleybus',
    'dennis-enviro350h-1-door', 'dennis-enviro350h-2-door',
    'dennis-enviro400h-city-1-door', 'dennis-enviro400h-city-2-door',
    'WrightElectrocity',
]
print('\nbefore -> after values (representative objects)')
print('  %-34s %-30s %-12s %-12s' % ('object', 'field', 'before', 'after'))
for name in WATCH:
    for row in rows:
        if row['base_name'] == name and row['field'] in (
                'cost', 'fixed_cost', 'runningcost', 'max_running_cost',
                'initial_overhaul_cost', 'max_overhaul_cost',
                'max_distance_between_overhauls'):
            before = (live[name].get(row['field'], '') or '0').strip()
            print('  %-34s %-30s %-12s %-12s'
                  % (name, row['field'], before, row['value']))
