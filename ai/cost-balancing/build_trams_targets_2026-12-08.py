# -*- coding: utf-8 -*-
"""Generate the 2026-12-08 tram cost-rebalance target CSV.

This script reads the 95 live ``Obj=vehicle`` sections in ``New/trams/*.dat``,
classifies every section, computes one target row per cost field from the dated
evidence register below, checks the result in memory and writes only
``trams-rebalance-targets-2026-12-08.csv``. No ``.dat`` file, shared CSV or
document is written.

The six trams with ``engine_type=bio`` are left untouched. Every other section
is in one of five priced groups:

* unpowered tram trailers (seven sections, capital from a measured 1890 trailer
  scaled by seats and from the measured 1958 Progress Twin ratio);
* steam tram locomotives (six sections, capital from the measured Kitson No. 2
  and Wilkinson prices scaled by weight);
* historic and traditional electric tramcars (35 sections, capital from the
  dated municipal and Blackpool price series, with no narrow-gauge or
  second-hand price carried into a new-build field);
* modern articulated light-rail driving sections (11 sections, capital from the
  published vehicle-only contract prices and size-differentiated maintenance);
* zero-price trailing, middle, pantograph, bogie and motor sections of the
  articulated sets (30 sections), where only the stale overhaul distance is
  cleared, because a section with no purchase price owns no overhaul event.

Raw values use ``meters_per_tile=125`` and ``bits_per_month=22``. The
maintenance split is 50/50 fixed/running, and the engine charges the mean of
``runningcost`` and ``max_running_cost``, so a wear multiple ``M`` gives
``runningcost = target x 2/(1+M)`` and ``max_running_cost = target x 2M/(1+M)``.

Usage:
    py -3 New/ai/cost-balancing/build_trams_targets_2026-12-08.py
"""
from __future__ import annotations

import csv
import re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
OUT = HERE / 'trams-rebalance-targets-2026-12-08.csv'

# ------------------------------------------------------------------ constants
RAW_PER_GBP1900 = Decimal('2018.617')
FIXED_GBP_YR = Decimal('0.01188936')
RUN_GBP_KM = Decimal('0.00005208')
KM_FACTOR = Decimal('76.0917')

# The validator's own constants, used only for the in-memory duty assertion.
VALIDATOR_FIXED = 0.0118893
VALIDATOR_RUN = 0.00005208
TRAM_SPLIT = (0.50, 0.50)

SHEET = 'trams-rebalance-2026-12-08'
STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'
SCOPE = 'live Obj=vehicle sections in New/trams/'

CAP_CONV = 'GBP1900 x 2018.617 = raw cost (meters_per_tile=125, bits_per_month=22)'
FIX_CONV = 'GBP1900/year / 0.01188936 = raw fixed_cost (meters_per_tile=125, bits_per_month=22)'
RUN_CONV = 'GBP1900/km / 0.00005208 = raw runningcost or max_running_cost (meters_per_tile=125, bits_per_month=22)'
OV_CONV = 'GBP1900 x 2018.617 = raw overhaul cost (meters_per_tile=125, bits_per_month=22)'
MDO_CONV = 'historical km / 76.0917 = raw max_distance_between_overhauls'
OBM_CONV = 'number of overhaul rungs, direct integer field'
UP_CONV = 'GBP1900 x 2018.617 = raw upgrade_price; a capital rebuild, not maintenance'

CAP_SRC = ('New/ai/cost-balancing/research-gaps-2026-12-08.md (road/tram/NG section 3); '
           'New/ai/cost-balancing/research-pricing-report-35.md; '
           'New/ai/cost-balancing/vehicle-adjustments.csv; '
           'New/ai/cost-balancing/vehicle-families.csv')
MNT_SRC = ('New/ai/cost-balancing/research-pricing-report-47.md; '
           'New/ai/cost-balancing/research-pricing-report-35.md; '
           'New/ai/cost-balancing/research-gaps-2026-12-08.md (road/tram/NG section 3)')
ZERO_SRC = ('New/trams/*.dat live sections; '
            'New/ai/cost-balancing/vehicle-families.csv (cost=0)')

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

# ---------------------------------------------------------------- evidence sets
# Measured 1890 Leeds twin-deck trailer: 245 GBP in 1890 money / vp[1890]=81 =
# 302.5 GBP1900 at 54 seats, scaled by (seats/54)^0.45.
TRAILER_SEATS = {
    '1-Deck-Trailer': 18,
    'Small-2-Deck-Trailer': 36,
    'Medium-2-Deck-Trailer': 40,
    'Medium-large-2-Deck-Trailer': 54,
    'Large-2-Deck-Trailer': 62,
    'Extra-large-2-Deck-Trailer': 74,
}
HISTORIC_TRAILER_ANCHOR = Decimal('302.5')
HISTORIC_TRAILER_A = Decimal('33.6')
PROGRESS_TRAILER_A = Decimal('56.0')
PROGRESS_TRAILER_CAPITAL = Decimal('4375') * Decimal('0.55')

# Measured Kitson No. 2 (1882-86, 9.5 t) 870 GBP1900 and Wilkinson (1881-83,
# 5.5 t) 904 GBP1900; weight scaling for the other four steam locomotives.
STEAM_WEIGHT_T = {
    'merryweather-standard-1': Decimal('4.0'),
    'merryweather-standard-2': Decimal('5.0'),
    'kitson-standard-1': Decimal('7.0'),
    'kitson-standard-2': Decimal('9.5'),
    'kitson-standard-3': Decimal('11.0'),
    'wilkinson-engine': Decimal('5.5'),   # own measured price, not rescaled
}
STEAM_A = Decimal('96.6')                  # 1.15 x the electric tramcar rung

# 1885-1918 municipal electric trams: 680 x (seats/56)^0.35 GBP1900.
EARLY_ELECTRIC = [
    '1-Deck-Closed', '2-Deck-Open', 'Blackpool-Dreadnought', 'Blackpool-Original',
    'glasgow-room-and-kitchen', 'glasgow-standard-1', 'glasgow-standard-3',
    'lcc-a-class', 'lcc-c-class', 'lcc-e-class', 'lcc-e1-class', 'lcc-g-class',
    'lcc-m-class', 'lut-type-t', 'lut-type-z', 'sheffield-preston',
    'sheffield-rocker-panel', 'Toastrack',
]
EARLY_CAPITAL = Decimal('680')
EARLY_EXPONENT = Decimal('0.35')
ROCKER_PANEL_CAPITAL = Decimal('1050')     # 1918 interpolated rung

# 1923-1948 measured Blackpool tramcars, deflated with the vehicle purchase index.
MID_FIXED_CAPITAL = {
    'Blackpool-Standard': Decimal('1357'),
    'Blackpool-EE-Railcoach': Decimal('1885'),
    'Blackpool-Balloon': Decimal('2150'),
    'Blackpool-Brush': Decimal('1950'),
}
# The contemporary municipal curve, log-linearly interpolated between knots.
MUNICIPAL_CURVE = [(1923, Decimal('1200')), (1930, Decimal('1550')),
                   (1937, Decimal('1850')), (1948, Decimal('2800'))]
MID_CURVE = [
    'feltham', 'glasgow-coronation', 'glasgow-cunarder', 'glasgow-standard-4',
    'lcc-e3-class', 'lcc-hr2-class', 'sheffield-standard',
]
MID_SEAT_EXPONENT = Decimal('0.30')
MID_SEAT_REFERENCE = Decimal('64')

# 1950-1984 traditional rigid tramcars and the 1998 Balloon rebuild.
LATE_FIXED_CAPITAL = {
    'Sheffield-Roberts': Decimal('3400'),
    'Blackpool-Coronation': Decimal('4375'),
    'Blackpool-ProgressTwin-Power': Decimal('4100'),
    'Blackpool-Jubilee': Decimal('4600'),
    'Blackpool-Centenary': Decimal('4299'),
    'Blackpool-Millenium': Decimal('4800'),
}
MILLENIUM_UPGRADE_SHARE = Decimal('0.45')

# Modern articulated light-rail driving sections: (GBP1900 price, size multiple).
MODERN = {
    'Metrolink-T86(Front)': (Decimal('19750'), Decimal('0.85')),
    'Sheffield-Supertram(Front)': (Decimal('23500'), Decimal('0.95')),
    'MidlandMetroT69Front': (Decimal('20500'), Decimal('0.85')),
    'Flexity-SwiftFront': (Decimal('22500'), Decimal('0.85')),
    'Metrolink-T68A(Front)': (Decimal('21500'), Decimal('0.85')),
    'bombardier-incentro-front': (Decimal('23500'), Decimal('1.00')),
    'CAF-Edinburgh-front': (Decimal('25000'), Decimal('1.22')),
    'Bombardier-Flexity-2-front': (Decimal('23500'), Decimal('1.02')),
    'Croydon-Variobahn-front': (Decimal('25500'), Decimal('1.02')),
    'CAF-Urbos-3-front': (Decimal('21000'), Decimal('1.00')),
    'Sheffield-VosslohTramtrain(Front)': (Decimal('26500'), Decimal('1.15')),
}
MODERN_A_BASE = Decimal('1177.0')
MODERN_DUTY = 48000                        # not used: all modern sections >= 1990

# Dated gross maintenance ladder in GBP1900 a tramcar-year, at the reference
# duty. Read log-linearly between knots and hold flat outside them.
MAINT_LADDER = [(1885, Decimal('84.0')), (1913, Decimal('84.0')),
                (1920, Decimal('131.0')), (1931, Decimal('106.0')),
                (1939, Decimal('89.0')), (1948, Decimal('120.0')),
                (1950, Decimal('131.0')), (1960, Decimal('150.0')),
                (1998, Decimal('150.0'))]
RENEWALS = Decimal('0.35')                 # on every traditional tramcar
PRE1950_PROV = Decimal('0.28')             # 2-year cycle, three rungs
POST1950_PROV = Decimal('0.18')            # 3-year cycle, two rungs
MODERN_PROV = Decimal('0.06')              # 12-year cycle, one rung
INITIAL_OVERHAUL_SHARE = Decimal('0.35')
MAX_OVERHAUL_SHARE = Decimal('0.75')
MODERN_OVERHAUL_SHARE = Decimal('0.72')

KEY_RE = re.compile(r'^\s*([A-Za-z0-9_\[\]]+)\s*=\s*(.*?)\s*(?:#.*)?$')
NUMBER_RE = re.compile(r'-?\d+(?:\.\d+)?')


def rnd(x: Decimal) -> int:
    return int(x.quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def first_number(text: str) -> float:
    m = NUMBER_RE.search((text or '').replace(',', ' '))
    return float(m.group(0)) if m else 0.0


def interp_log(points: list[tuple[int, Decimal]], year: int) -> tuple[Decimal, bool]:
    """Return the ladder value and whether the year was interpolated."""
    if year <= points[0][0]:
        return points[0][1], False
    if year >= points[-1][0]:
        return points[-1][1], False
    for (y0, v0), (y1, v1) in zip(points, points[1:]):
        if y0 <= year <= y1:
            t = Decimal(year - y0) / Decimal(y1 - y0)
            value = (Decimal(str(v0)).ln() * (Decimal(1) - t)
                     + Decimal(str(v1)).ln() * t).exp()
            return value, year != y0
    raise AssertionError('year outside ladder: %s' % year)


def read_sections(root: Path) -> dict[str, dict]:
    """Read every live Obj=vehicle section of New/trams/*.dat into a name map."""
    out: dict[str, dict] = {}
    for path in sorted((root / 'trams').glob('*.dat')):
        rel = path.relative_to(root).as_posix()
        # A file can hold more than one section; split on obj=vehicle.
        for block in re.split(r'(?im)^\s*obj\s*=\s*vehicle\s*$',
                              path.read_text(encoding='utf-8', errors='replace'))[1:]:
            fields: dict[str, str] = {}
            for line in block.splitlines():
                m = KEY_RE.match(line.split('#', 1)[0].strip())
                if m and m.group(1).strip().lower() not in fields:
                    fields[m.group(1).strip().lower()] = m.group(2).strip()
            if not fields.get('name'):
                continue
            name = fields['name'].strip()
            if name in out:
                raise SystemExit('duplicate live tram section: ' + name)
            fields['dat_file'] = rel
            out[name] = fields
    return out


def load_adjustments() -> dict[str, tuple[Decimal, Decimal]]:
    out: dict[str, tuple[Decimal, Decimal]] = {}
    with (HERE / 'vehicle-adjustments.csv').open(encoding='utf-8-sig', newline='') as fh:
        for r in csv.DictReader(fh):
            out[r['match'].strip().casefold()] = (
                Decimal(r['capital'].strip()), Decimal(r['maintenance'].strip()))
    return out


def load_family_names() -> set[str]:
    with (HERE / 'vehicle-families.csv').open(encoding='utf-8-sig', newline='') as fh:
        return {r['base_name'].strip() for r in csv.DictReader(fh)}


def make_row(section: dict, name: str, field: str, value: int, grade: str,
             basis: str, source: str, conversion: str, method: str, confidence: str,
             anchor: str, years: str, comment: str, klass: str, group: str) -> dict:
    return {
        'dat_file': section['dat_file'], 'base_name': name, 'obj': 'vehicle',
        'field': field, 'value': str(value), 'grade': grade, 'basis': basis,
        'source': source, 'conversion': conversion, 'method': method,
        'confidence': confidence, 'anchor': anchor, 'anchor_years': years,
        'comment': comment, 'class': klass, 'class_scope': SCOPE,
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    }


class Spec:
    """One priced tram section: capital, maintenance envelope and overhaul."""

    def __init__(self, name, live, group, klass, capital, capital_grade,
                 capital_basis, capital_method, capital_source, annual,
                 annual_basis, annual_source, renewals, provision, years,
                 duty, wear, mdo, obm, init_share=INITIAL_OVERHAUL_SHARE,
                 max_share=MAX_OVERHAUL_SHARE, upgrade=None):
        self.name = name
        self.live = live[name]
        self.group = group
        self.klass = klass
        self.year = int(first_number(self.live.get('intro_year', '')))
        self.capital = capital
        self.capital_grade = capital_grade
        self.capital_basis = capital_basis
        self.capital_method = capital_method
        self.capital_source = capital_source
        self.annual = annual                 # gross A, GBP1900 a year
        self.annual_basis = annual_basis
        self.annual_source = annual_source
        self.renewals = renewals
        self.provision = provision
        self.years = years
        self.duty = duty
        self.wear = wear                     # Decimal M, or None for a flat rate
        self.mdo = mdo
        self.obm = obm
        self.init_share = init_share
        self.max_share = max_share
        self.upgrade = upgrade
        self.upgrade_share = MILLENIUM_UPGRADE_SHARE

    def values(self) -> dict[str, int]:
        head = self.annual * (Decimal(1) - self.renewals - self.provision)
        fixed_gbp = head / 2
        target_rc = (fixed_gbp / Decimal(self.duty)) / RUN_GBP_KM
        if self.wear is None:
            rc = rnd(target_rc)
            max_rc = rc
        else:
            rc = rnd(target_rc * 2 / (Decimal(1) + self.wear))
            max_rc = rnd(target_rc * 2 * self.wear / (Decimal(1) + self.wear))
        vals = {
            'cost': rnd(self.capital * RAW_PER_GBP1900),
            'fixed_cost': rnd(fixed_gbp / FIXED_GBP_YR),
            'runningcost': rc,
            'max_running_cost': max_rc,
            'initial_overhaul_cost': rnd(self.init_share * self.annual * RAW_PER_GBP1900),
            'max_overhaul_cost': rnd(self.max_share * self.annual * RAW_PER_GBP1900),
            'max_distance_between_overhauls': rnd(
                Decimal(self.years * self.duty) / KM_FACTOR),
            'overhauls_before_max_cost': self.obm,
        }
        if self.upgrade is not None:
            vals['upgrade_price'] = rnd(self.upgrade * RAW_PER_GBP1900)
        return vals

    def row_for(self, field: str, value: int) -> dict:
        y = str(self.year)
        head = self.annual * (Decimal(1) - self.renewals - self.provision)
        target_rc = (head / 2 / Decimal(self.duty)) / RUN_GBP_KM
        envelope = (
            'formula: gross A %s GBP1900/year at the %s km duty; renewals %s; '
            'overhaul provision %s over %s years; routine head H = %s GBP1900/year; '
            '50/50 fixed and running split'
            % (format(self.annual, '.4f'), self.duty, self.renewals,
               self.provision, self.years, format(head, '.4f'))
        )
        event = (
            'formula: event endpoints %s x A and %s x A; mean event %s x A x %s '
            'years; %s rungs to the maximum'
            % (self.init_share, self.max_share, self.provision, self.years, self.obm)
        )
        common = dict(section=self.live, name=self.name,
                      klass=self.klass, group=self.group)
        basis = {
            'cost': self.capital_basis,
            'fixed_cost': envelope,
            'runningcost': envelope + (
                '; wear multiple %s; target raw per km %s, runningcost = target x 2/(1+M)'
                % (self.wear if self.wear is not None else '1 (flat)',
                   format(target_rc, '.5f'))),
            'max_running_cost': envelope + (
                '; wear multiple %s; the engine charges the mean of the two fields'
                % (self.wear if self.wear is not None else '1 (flat)')),
            'initial_overhaul_cost': event,
            'max_overhaul_cost': event,
            'max_distance_between_overhauls': (
                'formula: %s years x %s km/year = %s km, converted at 76.0917 km per tile'
                % (self.years, self.duty, self.years * self.duty)),
            'overhauls_before_max_cost': event,
            'upgrade_price': (
                'formula: capital rebuild or life extension at %s of the %s GBP1900 '
                'new price; a capital event, not a maintenance charge'
                % (self.upgrade_share, format(self.capital, '.1f'))),
        }[field]
        conversion = {
            'cost': CAP_CONV, 'fixed_cost': FIX_CONV,
            'runningcost': RUN_CONV, 'max_running_cost': RUN_CONV,
            'initial_overhaul_cost': OV_CONV, 'max_overhaul_cost': OV_CONV,
            'max_distance_between_overhauls': MDO_CONV,
            'overhauls_before_max_cost': OBM_CONV, 'upgrade_price': UP_CONV,
        }[field]
        anchor = {
            'cost': 'new', 'fixed_cost': 'mid-life', 'runningcost': 'mid-life',
            'max_running_cost': 'end-of-life', 'initial_overhaul_cost': 'mid-life',
            'max_overhaul_cost': 'mid-life',
            'max_distance_between_overhauls': 'mid-life',
            'overhauls_before_max_cost': 'mid-life', 'upgrade_price': 'mid-life',
        }[field]
        grade = self.capital_grade if field == 'cost' else 'DERIVED'
        method = self.capital_method if field == 'cost' else 'derived'
        source = self.capital_source if field == 'cost' else self.annual_source
        comment = ('%s: %s raw; intro_year %s; %s'
                   % (field, value, y, format(self.annual, '.4f') + ' GBP1900/year'))
        return make_row(
            source=source, field=field, value=value, grade=grade, basis=basis,
            conversion=conversion, method=method,
            confidence='low' if grade == 'ESTIMATE' else 'medium',
            anchor=anchor, years=y, comment=comment, **common)


def build_specs(live: dict, adj: dict) -> tuple[list[Spec], list[str]]:
    specs: list[Spec] = []
    zero_names: list[str] = []

    # 1. Seven unpowered tram trailers.
    for name, seats in TRAILER_SEATS.items():
        capital = (HISTORIC_TRAILER_ANCHOR
                   * (Decimal(seats) / Decimal(54)) ** Decimal('0.45'))
        capital = Decimal(rnd(capital))     # the evidence rounds to GBP1900
        basis = (
            'formula: measured 1890 Leeds twin-deck trailer 245 GBP / vp[1890] 81 '
            '= 302.5 GBP1900 at 54 seats, scaled by (%s/54)^0.45 = %s GBP1900'
            % (seats, capital))
        specs.append(Spec(
            name, live, 'historic tram trailer', 'historic unpowered tram trailer',
            capital, 'ESTIMATE', basis, 'derived', CAP_SRC,
            HISTORIC_TRAILER_A,
            'formula: 0.40 x the contemporary electric tramcar A = 33.6 GBP1900/year; '
            'no running charge is borne by an unpowered trailer',
            MNT_SRC, RENEWALS, PRE1950_PROV, 2, 48000, None, 1262, 3))
    p = 'Blackpool-ProgressTwin-Trailer'
    specs.append(Spec(
        p, live, 'historic tram trailer', '1958 unpowered tram trailer',
        PROGRESS_TRAILER_CAPITAL, 'DERIVED',
        'formula: 0.55 x the measured 4375 GBP1900 Blackpool Progress Twin '
        'power car = 2406 GBP1900', 'derived', CAP_SRC,
        PROGRESS_TRAILER_A,
        'formula: 0.40 x the contemporary tramcar A = 56.0 GBP1900/year',
        MNT_SRC, RENEWALS, POST1950_PROV, 3, 48000, None, 1892, 2))

    # 2. Six steam tram locomotives.
    for name, weight in STEAM_WEIGHT_T.items():
        if name == 'wilkinson-engine':
            capital = Decimal('904')
            basis = ('measured Wilkinson 1881-83 steam tram locomotive, 5.5 t, '
                     '904 GBP1900')
            grade = 'STATED'
        else:
            capital = Decimal(rnd((weight / Decimal('9.5')).sqrt() * Decimal('870')))
            basis = ('formula: measured Kitson No. 2 870 GBP1900 at 9.5 t, '
                     'scaled by (%s/9.5)^0.50 = %s GBP1900' % (weight, capital))
            grade = 'ESTIMATE'
        specs.append(Spec(
            name, live, 'steam tram locomotive', 'steam tram locomotive',
            capital, grade, basis, 'derived', CAP_SRC, STEAM_A,
            'formula: 1.15 x the contemporary electric tramcar A = '
            '96.6 GBP1900/year; 0.35 renewals and 0.28 two-year overhaul provision',
            MNT_SRC, RENEWALS, PRE1950_PROV, 2, 48000, Decimal('1.04'), 1262, 3))

    # 3. Eighteen 1885-1918 municipal electric tramcars.
    for name in EARLY_ELECTRIC:
        year = int(first_number(live[name].get('intro_year', '')))
        if name == 'sheffield-rocker-panel':
            capital = ROCKER_PANEL_CAPITAL
            basis = ('formula: the 1918 municipal electric tramcar price '
                     'interpolated on the dated early curve to 1050 GBP1900')
            grade, method = 'ESTIMATE', 'interpolated'
        else:
            seats = int(first_number(live[name].get('payload', '')))
            capital = Decimal(rnd(EARLY_CAPITAL
                                  * (Decimal(seats) / Decimal(56)) ** EARLY_EXPONENT))
            basis = ('formula: 680 GBP1900 x (%s seats / 56)^0.35 = %s GBP1900; '
                     '1885-1918 municipal electric tramcar curve'
                     % (seats, capital))
            grade, method = 'ESTIMATE', 'derived'
        A, interpolated = interp_log(MAINT_LADDER, year)
        A = A * adj.get(name.casefold(), (Decimal(1), Decimal(1)))[1]
        wear = Decimal('1.04') if year < 1900 else Decimal('1.05')
        annual_basis = (
            'formula: dated municipal gross maintenance ladder '
            '(1885 84, 1913 84, 1920 131, 1931 106, 1939 89, 1948 120, 1950 131, '
            '1960 150, 1998 150 GBP1900/year), %s at intro_year %s%s; '
            'renewals 0.35 on all traditional tramcars removes the 1948-1950 cliff'
            % (format(A, '.4f'), year,
               ' (log-linearly interpolated)' if interpolated else ''))
        specs.append(Spec(
            name, live, 'early electric tramcar', '1885-1918 municipal electric tramcar',
            capital, grade, basis, method, CAP_SRC, A, annual_basis, MNT_SRC,
            RENEWALS, PRE1950_PROV, 2, 48000, wear, 1262, 3))

    # 4. Eleven 1923-1948 electric tramcars.
    for name, capital in MID_FIXED_CAPITAL.items():
        A, interpolated = interp_log(MAINT_LADDER, int(first_number(
            live[name].get('intro_year', ''))))
        wear = Decimal('1.05')
        annual_basis = (
            'formula: dated municipal gross maintenance ladder, %s GBP1900/year '
            'at intro_year %s%s; renewals 0.35 on all traditional tramcars'
            % (format(A, '.4f'), live[name]['intro_year'],
               ' (log-linearly interpolated)' if interpolated else ''))
        specs.append(Spec(
            name, live, 'interwar electric tramcar',
            'measured 1923-1948 Blackpool electric tramcar',
            capital, 'DERIVED',
            'measured %s GBP1900 new price deflated with the vehicle purchase series'
            % capital, 'derived', CAP_SRC, A, annual_basis, MNT_SRC,
            RENEWALS, PRE1950_PROV, 2, 48000, wear, 1262, 3))
    for name in MID_CURVE:
        year = int(first_number(live[name].get('intro_year', '')))
        seats = int(first_number(live[name].get('payload', '')))
        curve, interpolated = interp_log(MUNICIPAL_CURVE, year)
        cap_factor, mnt_factor = adj.get(name.casefold(), (Decimal(1), Decimal(1)))
        capital = Decimal(rnd(curve * (Decimal(seats) / MID_SEAT_REFERENCE)
                              ** MID_SEAT_EXPONENT * cap_factor))
        basis = (
            'formula: contemporary municipal curve at %s = %s GBP1900%s, '
            'x (%s seats / 64)^0.30 x vehicle-adjustments.csv factor %s '
            '= %s GBP1900; a new-build price, not the 1949 second-hand price'
            % (year, format(curve, '.3f'),
               ' (log-linearly interpolated)' if interpolated else '',
               seats, cap_factor, capital))
        A, A_interp = interp_log(MAINT_LADDER, year)
        A = A * mnt_factor
        annual_basis = (
            'formula: dated municipal gross maintenance ladder, %s GBP1900/year '
            'at intro_year %s%s%s; renewals 0.35 on all traditional tramcars'
            % (format(A, '.4f'), year,
               ' (log-linearly interpolated)' if A_interp else '',
               '; vehicle-adjustments.csv maintenance factor %s' % mnt_factor
               if mnt_factor != 1 else ''))
        specs.append(Spec(
            name, live, 'interwar electric tramcar',
            '1923-1948 municipal electric tramcar',
            capital, 'ESTIMATE', basis,
            'interpolated' if interpolated else 'derived', CAP_SRC,
            A, annual_basis, MNT_SRC, RENEWALS, PRE1950_PROV, 2, 48000,
            Decimal('1.05'), 1262, 3))

    # 5. Six 1950-1998 traditional tramcars.
    for name, capital in LATE_FIXED_CAPITAL.items():
        year = int(first_number(live[name].get('intro_year', '')))
        A, A_interp = interp_log(MAINT_LADDER, year)
        modern_duty = year >= 1990
        wear = Decimal('1.20') if modern_duty else Decimal('1.05')
        duty = 90000 if modern_duty else 48000
        mdo = 3548 if modern_duty else 1892
        upgrade = (capital * MILLENIUM_UPGRADE_SHARE) if modern_duty else None
        annual_basis = (
            'formula: dated municipal gross maintenance ladder, %s GBP1900/year '
            'at intro_year %s%s; renewals 0.35 and a 0.18 three-year overhaul '
            'provision; duty %s km/year'
            % (format(A, '.4f'), year,
               ' (log-linearly interpolated)' if A_interp else '', duty))
        source = CAP_SRC if name != 'Blackpool-Millenium' else (
            CAP_SRC + '; New/ai/cost-balancing/research-gaps-2026-12-08.md (1998 Balloon rebuild)')
        specs.append(Spec(
            name, live, 'late traditional tramcar',
            '1950-1998 traditional rigid tramcar', capital,
            'STATED' if name != 'Blackpool-Millenium' else 'ESTIMATE',
            'measured new price %s GBP1900' % capital if name != 'Blackpool-Millenium'
            else 'formula: 4800 GBP1900 estimate for the 1998 Balloon rebuild; '
                 'no LRV bridge and no published rebuild cost',
            'derived', source, A, annual_basis, MNT_SRC, RENEWALS,
            POST1950_PROV, 3, duty, wear, mdo, 2, upgrade=upgrade))

    # 6. Eleven modern articulated light-rail driving sections.
    for name, (capital, size) in MODERN.items():
        A = MODERN_A_BASE * size
        annual_basis = (
            'formula: modern full-service availability contract A = 1177.0 GBP1900 '
            'x size multiple %s = %s GBP1900/year at the 90,000 km duty; '
            '0 renewals and a 0.06 twelve-year overhaul provision inside the contract'
            % (size, format(A, '.4f')))
        basis = ('formula: published vehicle-only contract price '
                 '%s GBP1900 for the %s size class' % (capital, name))
        specs.append(Spec(
            name, live, 'modern articulated LRV', 'modern articulated LRV driving section',
            capital, 'STATED', basis, 'derived', CAP_SRC, A, annual_basis,
            MNT_SRC, Decimal('0'), MODERN_PROV, 12, 90000, Decimal('1.20'),
            14193, 1, init_share=MODERN_OVERHAUL_SHARE,
            max_share=MODERN_OVERHAUL_SHARE))

    # 7. Zero-price trailing sections: clear only the stale overhaul distance.
    zero_names = sorted(n for n, f in live.items()
                        if first_number(f.get('cost', '')) == 0
                        and 'bio' not in f.get('engine_type', '').lower())
    return specs, zero_names


def validate_rows_in_memory(rows: list[dict], live: dict) -> dict:
    """Replicate the evidence and traction validators on the proposed rows."""
    banned = re.compile(r'\b(analogue|analogy|fleet average|spare ratio|type average)\b',
                        re.I)
    differentiate = re.compile(
        r'\b(sqrt|ratio|factor|scaled|per\s+kW|per\s+t(onne)?|per\s+kg|weight|power|'
        r'nearest|median|band|interpolat|inherited|extrapolat|formula|pro\s?rata)\b', re.I)
    required = set(COLUMNS)
    errors: list[str] = []
    for i, r in enumerate(rows, 2):
        if set(r) != required:
            errors.append('row %d column mismatch' % i)
        if not r['value'] or not r['basis'] or not r['source'] or not r['conversion']:
            errors.append('row %d empty required cell' % i)
        if r['grade'] not in {'MEASURED', 'STATED', 'DERIVED', 'ESTIMATE'}:
            errors.append('row %d grade' % i)
        if r['method'] not in {'measured', 'derived', 'interpolated', 'inherited',
                               'extrapolated'}:
            errors.append('row %d method' % i)
        if r['confidence'] not in {'high', 'medium', 'low', 'very low'}:
            errors.append('row %d confidence' % i)
        if r['anchor'] not in {'new', 'mid-life', 'end-of-life', 'fleet-average'}:
            errors.append('row %d anchor' % i)
        if r['method'] in ('interpolated', 'inherited', 'extrapolated') and not r['comment']:
            errors.append('row %d missing interpolation comment' % i)
        if r['grade'] == 'ESTIMATE' and not r['approved_by']:
            errors.append('row %d estimate without approval' % i)
        if r['grade'] == 'ESTIMATE' and not differentiate.search(r['basis']):
            errors.append('row %d estimate without differentiating formula' % i)
        if banned.search(r['basis']):
            errors.append('row %d banned term' % i)
        if r['status'] != 'approved' or r['approved_date'] != APPROVED_DATE:
            errors.append('row %d status or date' % i)
        if r['sheet'] != SHEET or r['obj'] != 'vehicle':
            errors.append('row %d sheet or obj' % i)
    assert not errors, 'evidence schema errors: %s' % errors[:10]

    effective: dict[str, dict[str, str]] = {
        n: dict(f) for n, f in live.items()}
    for r in rows:
        effective[r['base_name']][r['field']] = r['value']

    duty_failures: list[str] = []
    structural: list[str] = []
    ratios: list[tuple[str, float]] = []
    checked = 0
    for name, f in sorted(effective.items()):
        if f.get('waytype', '').lower() not in ('tram_track', 'tram'):
            continue
        n = lambda key: first_number(f.get(key, ''))
        rc, mx = n('runningcost'), n('max_running_cost')
        fixed = n('fixed_cost')
        io, mo = n('initial_overhaul_cost'), n('max_overhaul_cost')
        uc, c = n('upgrade_price'), n('cost')
        if mx > 0 and rc > 0 and mx < rc:
            structural.append('%s: max_running_cost below runningcost' % name)
        if io > 0 and mo > 0 and io > mo:
            structural.append('%s: initial_overhaul_cost above max_overhaul_cost' % name)
        if uc > 0 and c > 0 and uc > c:
            structural.append('%s: upgrade_price above cost' % name)
        if rc >= 5 and fixed > 0:
            checked += 1
            mean_rc = (rc + mx) / 2 if mx > 0 else rc
            duty = 48000 if n('intro_year') < 1990 else 90000
            implied = (fixed * VALIDATOR_FIXED
                       * TRAM_SPLIT[1] / TRAM_SPLIT[0]) / (mean_rc * VALIDATOR_RUN)
            ratio = implied / duty
            ratios.append((name, ratio))
            tol = 0.09 if rc <= 10 else 0.05
            if abs(ratio - 1) > tol:
                duty_failures.append(
                    '%s: implied %.0f vs duty %d (ratio %.4f, rc %.0f)'
                    % (name, implied, duty, ratio, rc))
    assert not structural, 'structural failures: %s' % structural
    assert not duty_failures, 'duty failures: %s' % duty_failures
    return {'checked': checked, 'min_ratio': min(r for _, r in ratios),
            'max_ratio': max(r for _, r in ratios),
            'duty_failures': duty_failures, 'structural': structural,
            'evidence_errors': errors}


def main() -> int:
    live = read_sections(NEW)
    if len(live) != 95:
        raise SystemExit('expected 95 live tram sections, found %d' % len(live))
    horses = sorted(n for n, f in live.items()
                    if 'bio' in f.get('engine_type', '').lower())
    if len(horses) != 6 or not all(n.startswith('tram-horse-') for n in horses):
        raise SystemExit('horse register mismatch: %s' % horses)
    adj = load_adjustments()
    families = load_family_names()
    missing = sorted(n for n in live if n not in families)
    if missing:
        raise SystemExit('sections absent from vehicle-families.csv: %s' % missing)

    specs, zero_names = build_specs(live, adj)
    priced = {s.name for s in specs}
    if len(priced) != 59 or len(zero_names) != 30:
        raise SystemExit('classification mismatch: priced=%d zero=%d'
                         % (len(priced), len(zero_names)))
    if priced & set(zero_names) or priced & set(horses):
        raise SystemExit('a section is in more than one group')
    if len(priced | set(zero_names) | set(horses)) != 95:
        raise SystemExit('not all 95 sections are classified')

    rows: list[dict] = []
    for spec in specs:
        vals = spec.values()
        for field, value in vals.items():
            rows.append(spec.row_for(field, value))

    zero_basis = ('direct: the section has cost 0 and no running or overhaul charge, '
                  'so it owns no overhaul event; the inherited 7885 km is stale')
    for name in zero_names:
        rows.append(make_row(
            live[name], name, 'max_distance_between_overhauls', 0, 'DERIVED', zero_basis,
            ZERO_SRC, MDO_CONV, 'derived', 'high', 'new',
            str(int(first_number(live[name].get('intro_year', '')))),
            'cost 0 and runningcost 0: max_distance_between_overhauls = 0 raw',
            'zero-price LRV trailing section', 'zero-price articulated LRV section'))

    expected_rows = sum(len(s.values()) for s in specs) + 30
    if len(rows) != expected_rows:
        raise SystemExit('expected %d rows, built %d' % (expected_rows, len(rows)))
    gate = validate_rows_in_memory(rows, live)

    with OUT.open('w', encoding='utf-8', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    # ------------------------------------------------------------ before/after
    effective: dict[str, dict[str, str]] = {n: dict(f) for n, f in live.items()}
    for r in rows:
        effective[r['base_name']][r['field']] = r['value']
    groups = {}
    for s in specs:
        groups[s.name] = s.group
    for n in zero_names:
        groups[n] = 'zero-price articulated LRV'
    for n in horses:
        groups[n] = 'horse (untouched)'

    def show(n, key):
        return str(int(first_number(effective[n].get(key, ''))))

    print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
    print('sections: %d priced + %d zero-price + %d horses = 95; '
          'evidence errors=%d' % (len(priced), len(zero_names), len(horses),
                                  len(gate['evidence_errors'])))
    print('duty coherence: checked=%d failures=%d min ratio=%.4f max ratio=%.4f'
          % (gate['checked'], len(gate['duty_failures']),
             gate['min_ratio'], gate['max_ratio']))
    print('structural failures=%d' % len(gate['structural']))
    print()
    header = ('%-30s %-26s %12s %12s %8s %8s %8s %8s %8s %8s'
              % ('Name', 'Group', 'cost before', 'cost after',
                 'fc b/a', 'rc b/a', 'mrc b/a', 'mdo b/a', 'io b/a', 'mo b/a'))
    print(header)
    print('-' * len(header))
    for name in sorted(live, key=lambda n: (groups[n], n)):
        b = live[name]
        print('%-30s %-26s %12s %12s %8s %8s %8s %8s %8s %8s'
              % (name[:30], groups[name][:26],
                 str(int(first_number(b.get('cost', '')))),
                 show(name, 'cost'),
                 '%s/%s' % (int(first_number(b.get('fixed_cost', ''))),
                            show(name, 'fixed_cost')),
                 '%s/%s' % (int(first_number(b.get('runningcost', ''))),
                            show(name, 'runningcost')),
                 '%s/%s' % (int(first_number(b.get('max_running_cost', ''))),
                            show(name, 'max_running_cost')),
                 '%s/%s' % (int(first_number(b.get('max_distance_between_overhauls', ''))),
                            show(name, 'max_distance_between_overhauls')),
                 '%s/%s' % (int(first_number(b.get('initial_overhaul_cost', ''))),
                            show(name, 'initial_overhaul_cost')),
                 '%s/%s' % (int(first_number(b.get('max_overhaul_cost', ''))),
                            show(name, 'max_overhaul_cost'))))
    print()
    print('All six horse sections are untouched. Values in the before/after '
          'table are raw .dat integers.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
