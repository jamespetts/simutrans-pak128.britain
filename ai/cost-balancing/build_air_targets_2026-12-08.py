# -*- coding: utf-8 -*-
"""Generate the 2026-12-08 aircraft capital and maintenance rebalance targets.

The script reads the live ``New/air/**/*.dat`` sections, the physical-airframe registry
``vehicle-families.csv`` and the applied aircraft targets of 2026-12-07. It writes one
target row per object and field to ``air-rebalance-targets-2026-12-08.csv``. It changes no
``.dat`` file, no shared CSV and no document.

Model
-----
One physical airframe has one economic profile. Every ``Obj=vehicle`` section of that
airframe — passenger, high-density, mail, piece, cool, cars or post — receives the same
purchase price, the same absolute annual maintenance cost, the same wear ramp and the same
overhaul ladder. The registry in ``vehicle-families.csv`` defines most airframes; the six
merges in ``FAMILY_MERGES`` join families that the registry separates on purchase price even
though they are one airframe. The passenger and freighter 747-400 remain separate airframes
with separate duties (5,000 and 4,500 flight hours a year).

Terms
-----
DMC (direct maintenance cost) is money spent maintaining one aircraft for one year,
excluding fuel, crew, insurance, landing fees, depreciation and engineering overhead. It is
an absolute quantity in 1900 pounds sterling (GBP1900); it is not a share of the purchase
price. The calendar share of DMC is charged through ``fixed_cost``, the usage share through
the ``runningcost`` / ``max_running_cost`` wear ramp, and the reserve share (resB) through
the overhaul event fields. ``eff_years`` is the calendar interval between heavy checks.
``D_hist`` is the historical distance travelled in one year by an aircraft at its class
duty; the pakset converts it to game kilometres by dividing by 76.0917. A raw field value is
the integer written in the ``.dat`` file.

Conversions
-----------
``raw = round_half_up(GBP1900 x 2018.617)`` for cost and overhaul events;
``fixed_cost = round_half_up(GBP1900_per_year x calendar_share / 0.01188936)``;
``target_rc = GBP1900_per_year x usage_share / (FH_yr x block_factor x speed) / 0.00005208``;
``game_km = round(eff_years x FH_yr x 700 / 76.0917)``. The 700 km/h block speed is the
pakset convention recorded in ``build_aircraft_overhaul_targets.py``.

Usage
-----
    py -3 New/ai/cost-balancing/build_air_targets_2026-12-08.py
"""
from __future__ import annotations

import csv
import re
import sys
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
CB = HERE
if str(CB) not in sys.path:
    sys.path.insert(0, str(CB))
import vehicle_families as vf  # noqa: E402

OUT = CB / 'air-rebalance-targets-2026-12-08.csv'
OLD = CB / 'aircraft-rebalance-targets-2026-12-07.csv'
REGISTRY = CB / 'vehicle-families.csv'

RAW_PER_GBP1900 = Decimal('2018.617')
FIXED_GBP_YR = Decimal('0.01188936')
RUN_GBP_KM = Decimal('0.00005208')
KM_FACTOR = Decimal('76.0917')


def rnd(x: Decimal) -> int:
    return int(x.quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def dec(x) -> Decimal:
    return Decimal(str(x))


def raw_of_gbp(gbp) -> int:
    return rnd(dec(gbp) * RAW_PER_GBP1900)


def split_rc(target: Decimal, multiple: Decimal) -> tuple[int, int]:
    """Return the start and end raw running costs of the wear ramp."""
    if target < 5:
        rc = max(1, rnd(target))
        return rc, rc
    return rnd(target * 2 / (1 + multiple)), rnd(target * 2 * multiple / (1 + multiple))

STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'
SHEET = 'air-rebalance-2026-12-08'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

REPORT = 'New/ai/cost-balancing/research-aircraft-absolute-maintenance-2026-12-07.md'
PRICE_REPORT = REPORT + ' section 8'
OLD_CSV = 'New/ai/cost-balancing/aircraft-rebalance-targets-2026-12-07.csv'
CONV_COST = 'GBP1900 purchase price x 2018.617 = raw cost; one price for every section of one airframe'
CONV_FIXED = 'GBP1900 per year x calendar share / 0.01188936 = raw fixed_cost'
CONV_RUN = 'GBP1900 per year x usage share / (FH_yr x block_factor x speed) / 0.00005208 = raw runningcost'
CONV_EVENT = 'absolute GBP1900 heavy-check event x 2018.617 = raw overhaul cost; not a share of capital'

# Registry families that are one physical airframe but carry different purchase prices.
FAMILY_MERGES = {
    'aero-commander-520': 'aero-commander-500',
    'zeppelin-lz10-2': 'zeppelin-lz10',
    'dh-91-albatross-2': 'dh-91-albatross',
    'lockheed-electra-l188-c': 'lockheed-electra-l188',
    'bae-146-300qt': 'bae-146-300',
    'fokker-f27-500-2': 'fokker-f27-500',
    'airbus-a319-2': 'airbus-a319',
}

# Purchase-price overrides in GBP1900. One value is converted once so that every section
# of the named family receives the identical integer.
CAPITAL_GBP = {
    'airspeed-ambassador': 52083,
    'zeppelin-lz6': 29500,
    'zeppelin-lz10': 34963,
    'zeppelin-lz10-2': 34963,
    'zeppelin-lz127': 270187,
    'zeppelin-lz-129': 390625,
    'boeing-787-8': 843500,
    'boeing-787-9': 993800,
    'boeing-787-10': 1149600,
    'boeing-737-700': 355000,
    'boeing-737-800': 392000,
    'boeing-737-900er': 435000,
    'boeing-737-max-7': 385000,
    'boeing-737-max-8': 425000,
    'boeing-737-max-9': 465000,
    'boeing-747-100': 1220000,
    'boeing-747-200': 1340000,
    'boeing-747-200f': 1340000,
    'boeing-747-400': 1460000,
    'boeing-747-400f': 1460000,
    'boeing-747-8i': 1680000,
    'boeing-747-8f': 1680000,
    'bae-146-100': 235000,
    'bae-146-300': 295000,
    'bae-146-300qt': 295000,
    'vickers-vc2-viscount-757': 74000,
    'vickers-vc2-viscount-802': 115801,
    'dh-91-albatross': 16500,
    'dh-91-albatross-2': 16500,
    'ju-52': 11500,
    'lockheed-l1049-c-super-constellation': 165000,
    'lockheed-l1049-g-super-constellation': 181586,
    'lockheed-l1649-starliner': 210000,
    'aero-commander-520': 4477,  # unified with aero-commander-500 (9036543 raw)
    'super-caravelle': 238000,
    'dh-comet-4': 257919,
    'boeing-707-320c': 420000,
    'lockheed-electra-l188': 185068,
    'lockheed-electra-l188-c': 185068,
    'fokker-f50': 129694,
    'fokker-f27-200': 68000,
    'fokker-f27-500': 76000,
    'fokker-f27-500-2': 76000,
    'boeing-737-100': 235000,
    'tristar-500': 985000,
    'dhc3-otter': 5409,
}
# The aero-commander-500/-520 pair keeps the exact measured 9036543 raw price; 4477 GBP1900
# rounds back to it. Every other override is defined in GBP1900 and converted here.
CAPITAL_RAW = {fam: rnd(dec(gbp) * RAW_PER_GBP1900) for fam, gbp in CAPITAL_GBP.items()}
CAPITAL_RAW['aero-commander-520'] = 9036543
CAPITAL_RAW['aero-commander-500'] = 9036543

# Explicit arithmetic behind the overrides whose GBP1900 figure is itself a calculation.
CAPITAL_BASIS = {
    'airspeed-ambassador': 'BEA 1948 order GBP 3,000,000 / 20 aircraft = GBP 150,000 each / vehicle purchase[1948]=288 = 52083 GBP1900; replaces the 1959 second-hand price of 15724 GBP1900',
    'zeppelin-lz6': 'gas-volume scaling from the 1911 LZ 10 price: 34963 GBP1900 x 15000/17800 = 29477, rounded to 29500 GBP1900',
    'zeppelin-lz10': '1911 650,000 Goldmarks / 20.43 / vehicle purchase[1911]=91 = 34963 GBP1900',
    'zeppelin-lz127': '1928 7,000,000 Reichsmarks / 20.4 / vehicle purchase[1928]=127 = 270187 GBP1900',
    'zeppelin-lz-129': '1936 GBP 500,000 / vehicle purchase[1936]=128 = 390625 GBP1900, corroborated by the Smithsonian USD 2.6m figure',
    'boeing-787-8': '2015 USD 224.6m x 0.58 net-delivered basis / 1.529 / vehicle purchase[2015]=10100 = 843500 GBP1900',
    'boeing-787-9': '2015 USD 264.6m x 0.58 net-delivered basis = 993800 GBP1900',
    'boeing-787-10': '2015 USD 306.1m x 0.58 net-delivered basis = 1149600 GBP1900, cleanly below the 747-400',
    'boeing-737-800': '2015 net-delivered basis = 392000 GBP1900, matching the A320 at 390126 GBP1900',
    'boeing-737-900er': '2015 net-delivered basis = 435000 GBP1900, cleanly below the A321 at 457228 GBP1900',
    'bae-146-300': 'measured BAe 146-300 price on the same basis as the -100 = 295000 GBP1900, below the A320 and E-190',
    'vickers-vc2-viscount-757': '1953 Lords debate midpoint GBP 275,000 / vehicle purchase[1953]=372 = 74000 GBP1900',
    'vickers-vc2-viscount-802': 'Flight 1961 GBP 535,000 / vehicle purchase[1961]=462 = 115801 GBP1900',
    'dh-91-albatross': 'short-haul piston airframe on the DC-3 basis = 16500 GBP1900',
    'ju-52': 'between the Boeing 247 (7388 GBP1900) and the DC-3 (14530 GBP1900) = 11500 GBP1900',
    'lockheed-l1049-g-super-constellation': 'Flight 1959 GBP 710,000 / vehicle purchase[1955]=391 = 181586 GBP1900',
    'lockheed-l1649-starliner': 'Flight 1959 GBP 870,000 / vehicle purchase[1956]=414 = 210000 GBP1900',
    'aero-commander-520': 'one airframe one price: 9036543 raw, the measured aero-commander-500 list price, = 4477 GBP1900',
    'super-caravelle': 'turbofan successor priced above the 1959 turbojet caravelle (214932 GBP1900) = 238000 GBP1900',
    'dh-comet-4': 'Flight 1959 GBP 1,140,000 / vehicle purchase[1959]=442 = 257919 GBP1900',
    'boeing-707-320c': 'Flight 1959 707-320 (400452 GBP1900) plus cargo door = 420000 GBP1900',
    'lockheed-electra-l188': 'Flight 1959 GBP 818,000 / vehicle purchase[1959]=442 = 185068 GBP1900',
    'fokker-f50': 'Forecast International 1998 USD 13.6m, aligned with the BAE ATP (141848 GBP1900) = 129694 GBP1900',
    'fokker-f27-200': '68000 GBP1900, below the ATR 42 (78367 GBP1900) and the Fokker 50 (129694 GBP1900)',
    'fokker-f27-500': '76000 GBP1900, below the ATR 42 (78367 GBP1900) and the Fokker 50 (129694 GBP1900)',
    'boeing-737-100': '235000 GBP1900, below the BAC 1-11 500 (255947 GBP1900) and the 737-200 (270481 GBP1900)',
    'tristar-500': '985000 GBP1900, above the TriStar 200 (953615 GBP1900)',
    'dhc3-otter': '10-seat hedonic price 5409 GBP1900, replacing the 19-seat mail conversion',
}
CAPITAL_DEFAULT_BASIS = ('one airframe one price: every section of the physical airframe carries '
                         'the purchase price established in the 2026-12-07 aircraft pass')

# Class rules. A None share or wear multiple is inherited from the 2026-12-07 row.
CLASS_RULES = {
    '1':  dict(cal=0.55, usg=0.30, resb=0.15, eff=4.0, m=1.12, label='1. Airship'),
    '2':  dict(cal=0.15, usg=0.70, resb=0.15, eff=2.0, m=1.12,
              label='2. Early/Light Piston (1910-1955)'),
    '3':  dict(cal=0.10, usg=0.75, resb=0.15, eff=2.0, m=1.17,
              label='3. Post-war Large Piston (1942-1957)'),
    '4a': dict(cal=0.10, usg=0.75, resb=0.15, eff=3.0, m=1.15,
              label='4a. Light Commuter Turboprop (<8t OEW)'),
    '4b': dict(cal=0.10, usg=0.75, resb=0.15, eff=2.0, m=1.19,
              label='4b. 1950s-60s Turboprop Airliner'),
    '4c': dict(cal=0.10, usg=0.78, resb=0.12, eff=6.0, m=1.19,
              label='4c. Modern Regional Turboprop (ATR/F50/ATP)'),
    '5':  dict(cal=None, usg=None, resb=None, eff=4.0, m=None,
              label='5. Early/First-Gen Jet (1952-1979)'),
    '6a': dict(cal=None, usg=None, resb=None, eff=4.0, m=None,
              label='6a. Regional Jet (BAe146/ERJ/E-Jet)'),
    '6b': dict(cal=None, usg=None, resb=None, eff=8.0, m=None,
              label='6b. Modern Narrowbody (A320/737Classic/NG/MAX)'),
    '7a': dict(cal=None, usg=None, resb=None, eff=6.0, m=None,
              label='7a. Early/Trijet Widebody (TriStar)'),
    '7b': dict(cal=None, usg=None, resb=None, eff=10.0, m=None,
              label='7b. Modern Twin Widebody (787)'),
    '7c': dict(cal=None, usg=None, resb=None, eff=6.0, m=None,
              label='7c. Four-Engine Widebody (747)'),
    '8':  dict(cal=None, usg=None, resb=None, eff=4.0, m=None,
              label='8. Supersonic (Concorde)'),
}
MODERN_JET_CLASSES = {'6a', '6b', '7a', '7b', '7c'}

AIRSHIP_DMC = {'zeppelin-lz6': 2700.0, 'zeppelin-lz10': 3200.0,
               'zeppelin-lz127': 13100.0, 'zeppelin-lz-129': 17500.0}
AIRSHIP_DUTY = {'zeppelin-lz6': (800, 0.80), 'zeppelin-lz10': (900, 0.80),
                'zeppelin-lz127': (1400, 0.85), 'zeppelin-lz-129': (1600, 0.85)}

# Cabin reconfiguration: GBP1900 per seat x the largest seat count in the family.
SEAT_GBP1900_PER_SEAT = Decimal('8.86')
P2F_GBP1900 = Decimal('26800')

DMC_RE = re.compile(r'DMC\s+([0-9.]+)')
CAL_RE = re.compile(r'x\s+([0-9.]+)\s+calendar share')
USG_RE = re.compile(r'x\s+([0-9.]+)\s+usage share')
FH_RE = re.compile(r'\((\d+)\s+FH')
BLK_RE = re.compile(r'FH\s+x\s+([0-9.]+)\s+x\s+speed')
M_RE = re.compile(r'wear ramp M=([0-9.]+)')


def rnd(x: Decimal) -> int:
    return int(x.quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def dec(x) -> Decimal:
    return Decimal(str(x))


def raw_of_gbp(gbp) -> int:
    return rnd(dec(gbp) * RAW_PER_GBP1900)


def split_rc(target: Decimal, multiple: Decimal) -> tuple[int, int]:
    """Return the start and end raw running costs of the wear ramp."""
    if target < 5:
        rc = max(1, rnd(target))
        return rc, rc
    return rnd(target * 2 / (1 + multiple)), rnd(target * 2 * multiple / (1 + multiple))


# -------------------------------------------------------------------------- load
old: dict[str, dict[str, dict]] = defaultdict(dict)
old_class: dict[str, str] = {}
with OLD.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        name = row['base_name']
        old[name][row['field']] = row
        old_class[name] = row['class']

registry = vf.read_registry(REGISTRY)
air_reg = [r for r in registry if r['waytype'] == 'air']
family_of = {r['base_name']: r['family'] for r in air_reg}
members: dict[str, list[str]] = defaultdict(list)
for r in air_reg:
    members[FAMILY_MERGES.get(r['family'], r['family'])].append(r['base_name'])
for key in members:
    members[key].sort()

sections = {d['name']: d for d in vf.vehicles(NEW) if d['dat_file'].startswith('air/')}
if set(sections) != set(old):
    missing = sorted(set(sections) ^ set(old))
    raise SystemExit('air section sets disagree: %s' % missing[:10])


def parsed(name: str) -> dict:
    """Recover the 2026-12-07 maintenance inputs from the applied conversion strings."""
    c_fixed = old[name]['fixed_cost']['conversion']
    c_run = old[name]['runningcost']['conversion']
    d = DMC_RE.search(c_fixed)
    cal = CAL_RE.search(c_fixed)
    usg = USG_RE.search(c_run)
    fh = FH_RE.search(c_run)
    blk = BLK_RE.search(c_run)
    m = M_RE.search(c_run)
    if not (d and cal and usg and fh and blk and m):
        raise SystemExit('cannot parse maintenance inputs for %s' % name)
    return dict(dmc=float(d.group(1)), cal=float(cal.group(1)), usg=float(usg.group(1)),
                fh=int(fh.group(1)), blk=float(blk.group(1)), m=float(m.group(1)))


def representative(key: str, names: list[str]) -> str:
    """The section whose physical descriptors define one airframe profile."""
    if key in names:
        return key
    for n in names:
        reg = next((r for r in air_reg if r['base_name'] == n), None)
        if reg and reg['kind'] == 'base':
            return n
    return names[0]


# -------------------------------------------------------------------- profiles
profiles: dict[str, dict] = {}
for key, names in sorted(members.items()):
    rep = representative(key, names)
    d = sections[rep]
    p = parsed(rep)
    klass = old_class[rep].split('.')[0]
    rule = CLASS_RULES[klass]
    cal = rule['cal'] if rule['cal'] is not None else p['cal']
    usg = rule['usg'] if rule['usg'] is not None else p['usg']
    resb_share = rule['resb'] if rule['resb'] is not None else 1.0 - cal - usg
    m = dec(rule['m'] if rule['m'] is not None else p['m'])
    eff = dec(rule['eff'])
    fh = p['fh']
    blk = p['blk']
    dmc = p['dmc']
    oew = float(d['weight'])
    intro = int(float(d.get('intro_year') or 0))
    speed = int(float(d['speed']))
    note = []

    if klass == '1':
        dmc = AIRSHIP_DMC[key]
        fh, blk = AIRSHIP_DUTY[key]
        note.append('airship operating-cost benchmark %.0f GBP1900 a year at %d FH' % (dmc, fh))
    elif klass == '2':
        if intro < 1925:
            fh = 900
        elif intro <= 1934:
            fh = 1200
        else:
            fh = 1500
        blk = 0.78
        dmc = 10493.75 * (oew / 18.7) ** 0.75 * (fh / 1867.0)
        note.append('DMC 10493.75 x (OEW %.1f / 18.7)^0.75 x (%d / 1867) = %.1f GBP1900 a year'
                    % (oew, fh, dmc))
    elif klass == '3':
        if key == 'lockheed-l049-constellation':
            dmc = dmc * (22.4 / oew) ** 0.65
            oew = 22.4
            note.append('L-049 empty weight corrected from %.1f t to the published 22.4 t; '
                        'DMC scaled by (22.4 / %.1f)^0.65 = %.1f GBP1900 a year'
                        % (float(d['weight']), float(d['weight']), dmc))
        note.append('all Class 3 airframes on a 2-year heavy-check cycle')
    elif klass == '4b':
        dmc = 9125.0 * (oew / 12.30) ** 0.65 * (2200.0 / 1867.0)
        note.append('BEA FY1956-57 9125 GBP1900 re-anchored at 12.30 t OEW and 1867 FH: '
                    '9125 x (OEW %.1f / 12.30)^0.65 x (2200 / 1867) = %.1f GBP1900 a year'
                    % (oew, dmc))
    elif klass == '4c':
        dmc = 7114.0 * (oew / 10.3) ** 0.65
        note.append('ATR 42 anchor 7114 GBP1900 at 10.3 t OEW: 7114 x (OEW %.1f / 10.3)^0.65 '
                    '= %.1f GBP1900 a year' % (oew, dmc))
    elif klass == '6b' and key == 'boeing-737-max-7':
        dmc = 0.92 * 18458.0
        note.append('737 MAX 7 at 0.92 x the measured 737-700 18458 = %.1f GBP1900 a year' % dmc)

    if key == 'boeing-747-400':
        fh = 5000  # measured passenger duty; the freighter family keeps 4500 FH

    dmc_d = dec(round(dmc, 4))
    resb = dmc_d * dec(resb_share)
    mean_ov = resb * eff
    if klass in MODERN_JET_CLASSES:
        lo, hi = Decimal('0.40'), Decimal('1.60')
        note.append('modern jet / widebody 0.40-1.60 overhaul ladder')
    else:
        lo, hi = Decimal('0.50'), Decimal('1.50')
        note.append('0.50-1.50 overhaul ladder')
    obm = 6
    if key == 'dh-comet-1':
        lo = hi = Decimal('1.0')
        obm = 1
        eff = Decimal('1.0')
        note.append('Comet 1 one-year fatigue check: a flat event, one rung')
        mean_ov = resb * eff
    init = mean_ov * lo
    mx = mean_ov * hi
    if abs(((init + mx) / 2) / eff - resb) / resb > Decimal('0.01'):
        raise SystemExit('overhaul reconciliation failed for %s' % key)
    if mx > dec(CAPITAL_RAW.get(key, 0)) / RAW_PER_GBP1900 * Decimal('0.35') and key in CAPITAL_RAW:
        raise SystemExit('max overhaul above 35 per cent of capital for %s' % key)

    cost_raw = CAPITAL_RAW.get(key, rnd(dec(old[rep]['cost']['value'])))
    d_hist = dec(fh) * dec(blk) * dec(speed)
    target_rc = (dmc_d * dec(usg) / d_hist) / RUN_GBP_KM
    rc, mrc = split_rc(target_rc, m)
    fixed_raw = rnd(dmc_d * dec(cal) / FIXED_GBP_YR)
    max_km = rnd(eff * d_hist / KM_FACTOR)
    max_months = rnd(eff * 12)
    init_raw = raw_of_gbp(init)
    max_raw = raw_of_gbp(mx)

    profiles[key] = dict(names=names, rep=rep, klass=klass, label=rule['label'], dmc=dmc_d,
                         cal=cal, usg=usg, resb=resb, eff=eff, m=m, fh=fh, blk=blk, speed=speed,
                         d_hist=d_hist, mrc=mrc, rc=rc, target_rc=target_rc, fixed=fixed_raw,
                         cost=cost_raw, init=init_raw, mx=max_raw, obm=obm, max_km=max_km,
                         max_months=max_months, note='; '.join(note))

# ---------------------------------------------------------------- upgrade prices
# A cabin reconfiguration pair is an upgrade link whose target is the high-density sibling.
# A Vanguard 952/953 link is a passenger-to-freighter conversion.
seat_pairs: dict[str, tuple[str, ...]] = {}
p2f_families: set[str] = set()
for d in sections.values():
    fam = FAMILY_MERGES.get(family_of[d['name']], family_of[d['name']])
    for k, target in d.items():
        if not re.fullmatch(r'upgrade\[\d+\]', k):
            continue
        if target not in sections:
            continue
        tfam = FAMILY_MERGES.get(family_of[target], family_of[target])
        if tfam == fam and target.endswith('-high-density'):
            seat_pairs[fam] = tuple(sorted({d['name'], target}))
        elif fam.startswith('vickers-vanguard-95'):
            p2f_families.add(fam)

upgrade_price: dict[str, int] = {}
for fam, pair in seat_pairs.items():
    seats = 0
    for n in pair:
        for k, v in sections[n].items():
            if k.startswith('payload') and v:
                seats = max(seats, int(float(v)))
    if seats <= 0:
        raise SystemExit('no seat count for %s' % fam)
    value = rnd(SEAT_GBP1900_PER_SEAT * dec(seats) * RAW_PER_GBP1900)
    for n in pair:
        upgrade_price[n] = value
    profiles[fam]['seats'] = seats
for fam in p2f_families:
    value = raw_of_gbp(P2F_GBP1900)
    for n in members[fam]:
        upgrade_price[n] = value
    profiles[fam]['p2f'] = True

# --------------------------------------------------------------------- emit rows
rows: list[dict] = []
seen: set[tuple] = set()


def emit(name: str, field: str, value, *, grade: str, basis: str, source: str,
         conversion: str, method: str = 'derived', confidence: str = 'medium',
         anchor: str = 'new', anchor_years: str = '', comment: str = '', klass: str = '',
         group: str = ''):
    d = sections[name]
    key = (d['dat_file'], name, field)
    if key in seen:
        raise SystemExit('duplicate target row: %s' % (key,))
    seen.add(key)
    rows.append({
        'dat_file': d['dat_file'], 'base_name': name, 'obj': 'vehicle', 'field': field,
        'value': str(value), 'grade': grade, 'basis': basis, 'source': source,
        'conversion': conversion, 'method': method, 'confidence': confidence,
        'anchor': anchor, 'anchor_years': anchor_years, 'comment': comment,
        'class': klass or group, 'class_scope': 'all live sections of the physical airframe',
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    })


for key, pr in sorted(profiles.items()):
    label = pr['label']
    klass = pr['klass']
    dmc = pr['dmc']
    anchor_years = '%d FH a year' % pr['fh']
    dmc_basis = ('formula: absolute DMC %.1f GBP1900 per aircraft-year; %s; %s'
                 % (float(dmc), pr['note'], REPORT))
    cap_basis = CAPITAL_BASIS.get(key, CAPITAL_DEFAULT_BASIS)
    for name in pr['names']:
        # Purchase price
        emit(name, 'cost', pr['cost'], grade='DERIVED' if key in CAPITAL_BASIS else 'STATED',
             basis=cap_basis, source=PRICE_REPORT, conversion=CONV_COST,
             comment='%s: unified capital %s raw' % (key, pr['cost']),
             anchor_years='list price', klass=label, group=key)
        # Calendar-driven absolute maintenance
        emit(name, 'fixed_cost', pr['fixed'], grade='ESTIMATE',
             basis=dmc_basis + '; calendar share %.4f' % pr['cal'],
             source=REPORT, conversion=CONV_FIXED, method='derived', confidence='low',
             anchor='fleet-average', anchor_years=anchor_years,
             comment='DMC %.1f x %.4f calendar share' % (float(dmc), pr['cal']),
             klass=label, group=key)
        # Usage-driven absolute maintenance and its wear ramp
        run_basis = (dmc_basis + '; usage share %.4f; block factor %.2f; speed %d km/h; '
                     'wear multiple M=%s' % (pr['usg'], pr['blk'],
                                             int(float(sections[pr['rep']]['speed'])), pr['m']))
        emit(name, 'runningcost', pr['rc'], grade='ESTIMATE', basis=run_basis,
             source=REPORT, conversion=CONV_RUN, method='derived', confidence='low',
             anchor='fleet-average', anchor_years=anchor_years,
             comment='target_rc %.2f; start of the wear ramp M=%s' % (float(pr['target_rc']), pr['m']),
             klass=label, group=key)
        emit(name, 'max_running_cost', pr['mrc'], grade='ESTIMATE', basis=run_basis,
             source=REPORT, conversion='life-average preserved: (runningcost + max_running_cost)/2 = target_rc',
             method='derived', confidence='low', anchor='fleet-average', anchor_years=anchor_years,
             comment='end of the wear ramp; mean equals target_rc %.2f' % float(pr['target_rc']),
             klass=label, group=key)
        # Overhaul ladder. The reserve share is written explicitly so the basis is reproducible.
        resb_share = 1.0 - pr['cal'] - pr['usg']
        ov_basis = ('formula: reserve resB = DMC %.1f x %.4f = %.1f GBP1900 a year; '
                    'mean heavy check = resB x %.1f years = %.1f GBP1900; %s'
                    % (float(dmc), resb_share, float(pr['resb']), float(pr['eff']),
                       float(pr['resb'] * pr['eff']), pr['note']))
        emit(name, 'initial_overhaul_cost', pr['init'], grade='ESTIMATE', basis=ov_basis,
             source=REPORT, conversion=CONV_EVENT, method='derived', confidence='low',
             anchor='mid-life', anchor_years=anchor_years,
             comment='initial heavy check %.1f GBP1900' % float(dec(pr['init']) / RAW_PER_GBP1900),
             klass=label, group=key)
        emit(name, 'max_overhaul_cost', pr['mx'], grade='ESTIMATE', basis=ov_basis,
             source=REPORT, conversion=CONV_EVENT, method='derived', confidence='low',
             anchor='end-of-life', anchor_years=anchor_years,
             comment='maximum heavy check %.1f GBP1900' % float(dec(pr['mx']) / RAW_PER_GBP1900),
             klass=label, group=key)
        emit(name, 'overhauls_before_max_cost', pr['obm'], grade='ESTIMATE', basis=ov_basis,
             source=REPORT, conversion='number of base-check rungs in the overhaul ladder',
             method='derived', confidence='low', anchor='mid-life',
             anchor_years=anchor_years, comment='%d rungs' % pr['obm'], klass=label, group=key)
        emit(name, 'max_distance_between_overhauls', pr['max_km'], grade='ESTIMATE',
             basis=('formula: %.1f years x %d FH a year x %.2f block x %d km/h = %.0f historical km; '
                    '/ 76.0917 = %d game km; %s'
                    % (float(pr['eff']), pr['fh'], pr['blk'], pr['speed'], float(pr['eff'] * pr['d_hist']),
                       pr['max_km'], pr['note'])),
             source=REPORT, conversion='historical km = eff_years x FH_yr x block_factor x speed; game km = historical km / 76.0917',
             method='derived', confidence='low', anchor='mid-life', anchor_years=anchor_years,
             comment='%d game km heavy-check distance' % pr['max_km'], klass=label, group=key)
        emit(name, 'max_months_between_overhauls', pr['max_months'], grade='ESTIMATE',
             basis='formula: %.1f years x 12 months = %d calendar months; %s'
                   % (float(pr['eff']), pr['max_months'], pr['note']),
             source=REPORT, conversion='eff_years x 12 months = game months',
             method='derived', confidence='low', anchor='mid-life', anchor_years=anchor_years,
             comment='%d game months' % pr['max_months'], klass=label, group=key)
        emit(name, 'overhaul_month_tenths', int(float(sections[pr['rep']].get('overhaul_month_tenths') or 8)),
             grade='ESTIMATE', basis='formula: one heavy works event keeps the 0.8-month '
                                     'out-of-service time of the 2026-12-07 aircraft pass',
             source=REPORT, conversion='direct: tenths of a game month', method='derived',
             confidence='low', anchor='mid-life', anchor_years=anchor_years,
             comment='unchanged heavy-check duration', klass=label, group=key)
        if key == 'lockheed-l049-constellation':
            emit(name, 'weight', '22.4', grade='MEASURED',
                 basis='published L-049 empty weight 49,392 lb = 22.4 t; replaces the impossible '
                       '36.1 t landing/gross weight in the .dat file',
                 source='Lockheed L-049 Constellation published empty weight, via '
                        + REPORT, conversion='direct: pounds to tonnes (49,392 / 2204.62)',
                 method='measured', confidence='high', anchor='new',
                 comment='weight: published OEW; fuel_ref_weight stays the separate fuel reference',
                 klass=label, group=key)

# Takeoff-cycle fixes
for name in members['bristol-type-170']:
    emit(name, 'max_takeoffs', 0, grade='ESTIMATE',
         basis='formula: no heavy structural cycle limit is stated for the Bristol Type 170 '
               'piston airframe, so the cycle trigger is 0 and the heavy check is distance- '
               'and calendar-driven',
         source=REPORT, conversion='direct: takeoffs between heavy works events',
         method='derived', confidence='low', anchor='mid-life',
         comment='cycle trigger removed for the piston Type 170',
         klass=CLASS_RULES['3']['label'], group='bristol-type-170')
for name in members['bae-atp']:
    emit(name, 'max_takeoffs', 36000, grade='ESTIMATE',
         basis='formula: the BAE ATP matches the 36,000-cycle heavy structural limit of all '
               'peer modern turboprops',
         source=REPORT, conversion='direct: takeoffs between heavy works events',
         method='derived', confidence='low', anchor='mid-life',
         comment='36,000 cycles, matching peer turboprops',
         klass=CLASS_RULES['4c']['label'], group='bae-atp')

# Cabin and passenger-to-freighter upgrade prices
for name in sorted(upgrade_price):
    fam = FAMILY_MERGES.get(family_of[name], family_of[name])
    if fam in p2f_families:
        basis = ('formula: passenger-to-freighter conversion at 12 per cent of new capital, '
                 '26800 GBP1900 anchored on the 737-800/A321 P2F conversions in '
                 'individual-price-rows.csv; identical across the Vanguard 952/953 family')
        comment = 'P2F conversion price 26800 GBP1900'
        klass = CLASS_RULES['4b']['label']
    else:
        seats = profiles[fam]['seats']
        basis = ('formula: 8.86 GBP1900 per seat x %d seats = %.1f GBP1900 (Aircraft Commerce '
                 'issue 68, Feb/Mar 2010: USD 197,000 / 1.546 / general[2010]=95.86); identical '
                 'across the airframe family' % (seats, float(seats * SEAT_GBP1900_PER_SEAT)))
        comment = 'cabin re-seating for %d seats' % seats
        klass = profiles[fam]['label']
    value = upgrade_price[name]
    if value > rnd(dec(old[name]['cost']['value'])):
        raise SystemExit('upgrade_price exceeds cost for %s' % name)
    emit(name, 'upgrade_price', value, grade='DERIVED', basis=basis,
         source='Aircraft Commerce issue 68 (Feb/Mar 2010); individual-price-rows.csv',
         conversion='GBP1900 upgrade price x 2018.617 = raw upgrade_price',
         method='derived', confidence='medium', anchor='new',
         comment=comment, klass=klass, group=fam)

# ------------------------------------------------------------------- assertions
CHECKED_FIELDS = ('cost', 'fixed_cost', 'runningcost', 'initial_overhaul_cost',
                  'max_overhaul_cost', 'upgrade_cost', 'max_distance_between_overhauls',
                  'overhauls_before_max_cost', 'overhaul_month_tenths')
by_name_field: dict[tuple[str, str], str] = {}
for row in rows:
    by_name_field[(row['base_name'], row['field'])] = row['value']
for fam, names in sorted(members.items()):
    for field in CHECKED_FIELDS:
        values = {by_name_field.get((n, field), sections[n].get(field, '')) for n in names}
        if len(values) > 1:
            raise SystemExit('family %s has unequal %s: %s' % (fam, field, sorted(values)))
for key, pr in profiles.items():
    if pr['max_km'] <= 0:
        raise SystemExit('non-positive overhaul distance for %s' % key)
    mean_gbp = (dec(pr['init']) + dec(pr['mx'])) / 2 / RAW_PER_GBP1900
    ratio = abs(mean_gbp / pr['eff'] - pr['resb']) / pr['resb']
    if ratio > Decimal('0.01'):
        raise SystemExit('annualised overhaul differs from resB for %s: %.3f' % (key, ratio))
    if dec(pr['mx']) / RAW_PER_GBP1900 > dec(pr['cost']) / RAW_PER_GBP1900 * Decimal('0.35'):
        raise SystemExit('max overhaul above 35 per cent of capital for %s' % key)

# ------------------------------------------------------------------------- write
with OUT.open('w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLUMNS)
    w.writeheader()
    w.writerows(rows)

# ------------------------------------------------------------------- print table
print('wrote %d rows for %d sections / %d airframe profiles to %s'
      % (len(rows), len(sections), len(profiles), OUT.relative_to(NEW)))
print('%-32s %10s %10s %8s %9s %9s %8s' % (
    'airframe', 'capital GBP', 'DMC GBP/yr', 'eff yr', 'mean ov GBP', 'resB GBP', 'ov/resB'))
print('%-32s %10s %10s %8s %9s %9s %8s' % ('-' * 32, '-' * 10, '-' * 10, '-' * 8,
                                           '-' * 9, '-' * 9, '-' * 8))
for key, pr in sorted(profiles.items()):
    old_cap = dec(old[pr['rep']]['cost']['value']) / RAW_PER_GBP1900
    old_dmc = dec(round(parsed(pr['rep'])['dmc'], 1))
    old_km = int(old[pr['rep']]['max_distance_between_overhauls']['value'])
    old_fh = parsed(pr['rep'])['fh']
    old_eff = dec(old_km) * KM_FACTOR / (pr['d_hist'] if pr['d_hist'] else Decimal('1'))
    old_mean = (dec(old[pr['rep']]['initial_overhaul_cost']['value'])
                + dec(old[pr['rep']]['max_overhaul_cost']['value'])) / 2 / RAW_PER_GBP1900
    old_annual = old_mean / old_eff if old_eff else Decimal('0')
    old_resb = old_dmc * dec(1 - parsed(pr['rep'])['cal'] - parsed(pr['rep'])['usg'])
    old_ratio = old_annual / old_resb if old_resb else Decimal('0')
    new_mean = (dec(pr['init']) + dec(pr['mx'])) / 2 / RAW_PER_GBP1900
    new_ratio = new_mean / pr['eff'] / pr['resb']
    print('%-32s %6.0f>%5.0f %7.0f>%6.0f %4.1f>%4.1f %9.0f %9.0f %7.2f' % (
        key[:32], float(old_cap), float(dec(pr['cost']) / RAW_PER_GBP1900),
        float(old_dmc), float(pr['dmc']), float(old_eff), float(pr['eff']),
        float(new_mean), float(pr['resb']), float(new_ratio)))
    if old_ratio != Decimal('0'):
        print('%-32s old annualised overhaul/resB = %.2f; new = %.2f; '
              'old overhaul interval %.1f yr -> %.1f yr'
              % ('', float(old_ratio), float(new_ratio), float(old_eff), float(pr['eff'])))
