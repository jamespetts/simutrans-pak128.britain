# -*- coding: utf-8 -*-
"""Generate the 2026-12-08 maglev cost-rebalance target CSV.

The script reads the live ``New/maglev/*.dat`` sections, checks that the 22
``Obj=vehicle`` sections match the explicit equivalent-seat register below, and
writes six target rows per section into
``maglev-rebalance-targets-2026-12-08.csv``. No ``.dat`` file, shared CSV or
document is written.

The six fields are ``cost``, ``fixed_cost``, ``runningcost``,
``max_running_cost``, ``initial_overhaul_cost`` and ``max_overhaul_cost``.
"Equivalent seats" (S_eq) means the seat count of the reference passenger car
that incurs the same acquisition and maintenance cost as the object; the
per-object factors are listed in ``OBJECTS``. "Raw" means the integer unit
stored in a ``.dat`` field, not pounds sterling. Acquisition uses the 1087.5
GBP1900 per equivalent seat rate from the Shanghai Transrapid transaction
(``New/ai/vehicle-cost/maglev-costs.md`` and
``New/ai/cost-balancing/research-pricing-report-55.md``). Continuous maintenance
uses the 100% distance-driven Almujibah and Preston (2018) Table 6 rate of
0.00010257 GBP1900 per equivalent seat-km, so ``fixed_cost`` is zero on every
object. The overhaul is a single 8-year event at 15% of the annual total.

Conversion: ``raw = round_half_up(GBP1900 x 2018.617)`` at
``meters_per_tile=125`` and ``bits_per_month=22``, matching
``dat_pass.parse_number``.

Usage:
    py -3 New/ai/cost-balancing/build_maglev_targets_2026-12-08.py
"""
from __future__ import annotations

import csv
import re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
OUT = HERE / 'maglev-rebalance-targets-2026-12-08.csv'

# ---------------------------------------------------------------- constants
RAW_PER_GBP1900 = Decimal('2018.617')
RUN_GBP_KM = Decimal('0.00005208')
ACQ_GBP_SEAT = Decimal('1087.5')
MNT_GBP_SEAT_KM = Decimal('0.00010257')
REF_KM = Decimal('300000.0')
OVERHAUL_SHARE = Decimal('0.15')
OVERHAUL_YEARS = Decimal('8.0')
CONTINUOUS_HEAD = Decimal('0.85')       # 1 - overhaul share
WEAR_MULTIPLE = Decimal('1.13')         # max_running_cost / runningcost
MAX_INITIAL_RATIO = Decimal('0.70')     # initial overhaul as a share of max
MEAN_MAX_RATIO = Decimal('0.85')        # mean overhaul as a share of max

ACQ_SRC = ('New/ai/vehicle-cost/maglev-costs.md; '
           'New/ai/cost-balancing/research-pricing-report-55.md')
MNT_SRC = (ACQ_SRC +
           '; Almujibah and Preston (2018) Table 6, '
           'doi:10.17816/transsyst201843s1298-327')
CONV_CAP = 'GBP1900 x 2018.617 = raw (meters_per_tile=125, bits_per_month=22)'
CONV_RUN = ('GBP1900/km / 0.00005208 = raw runningcost unit '
            '(meters_per_tile=125, bits_per_month=22)')
CONV_FIX = 'direct zero: the rate is 100% distance-driven, so no fixed component exists'

SCOPE = 'maglev vehicles in New/maglev/'
SHEET = 'maglev-rebalance-2026-12-08'
STATUS = 'approved'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'

COLUMNS = [
    'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
    'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment',
    'class', 'class_scope', 'class_share', 'status', 'approved_by', 'approved_date',
    'sheet', 'group',
]

# --------------------------------------------------- equivalent-seat register
# (object name, equivalent seats, equivalent-seat basis, intro year, class, group)
OBJECTS = [
    # Ultra450: 2004, 430 km/h, 3400 kW, single-deck; open car base 60.0 seats.
    ('BR-Ultra-450(Open)', '60.00',
     'base 60.00 equivalent seats on the single-deck 2004 Ultra450 open car',
     2004, 'maglev passenger car', 'Ultra450'),
    ('BR-Ultra-450(Buffet)', '64.80',
     'factor 1.08 galley equipment on the same 60.00-seat propulsion car',
     2004, 'maglev passenger car with galley', 'Ultra450'),
    ('BR-Ultra-450(front)', '67.20',
     'factor 1.12 aerodynamic driving cab and ATC on the 60.00-seat base',
     2004, 'maglev driving cab', 'Ultra450'),
    ('BR-Ultra-450(rear)', '67.20',
     'factor 1.12 aerodynamic driving cab and ATC on the 60.00-seat base, symmetric with the front and including payload[3]=40',
     2004, 'maglev driving cab', 'Ultra450'),
    # Ultra520: 2012, 525 km/h, 5000 kW, single-deck; speed factor (525/430)^0.35 = 1.0724.
    ('BR-Ultra-520(Open)', '64.35',
     'base 64.35 equivalent seats = 60.00 x speed factor (525/430)^0.35',
     2012, 'maglev passenger car', 'Ultra520'),
    ('BR-Ultra-520(Buffet)', '69.50',
     'factor 1.08 galley equipment on the 64.35-seat base',
     2012, 'maglev passenger car with galley', 'Ultra520'),
    ('BR-Ultra-520(front)', '72.07',
     'factor 1.12 aerodynamic driving cab and ATC on the 64.35-seat base',
     2012, 'maglev driving cab', 'Ultra520'),
    ('BR-Ultra-520(rear)', '72.07',
     'factor 1.12 aerodynamic driving cab and ATC on the 64.35-seat base, symmetric with the front and including payload[3]=38',
     2012, 'maglev driving cab', 'Ultra520'),
    # Ultra520DD: 2022, 525 km/h, 5100 kW, double-deck; (288/204)^0.65 = 1.251.
    ('BR-Ultra-520DD(Open)', '80.50',
     'base 80.50 equivalent seats = 64.35 x double-deck factor (288/204)^0.65',
     2022, 'maglev double-deck passenger car', 'Ultra520DD'),
    ('BR-Ultra-520DD(Buffet)', '86.94',
     'factor 1.08 galley equipment on the 80.50-seat base, including payload[1]=32 plus payload[3]=18',
     2022, 'maglev double-deck car with galley', 'Ultra520DD'),
    ('BR-Ultra-520DD(front)', '90.16',
     'factor 1.12 aerodynamic driving cab and ATC on the 80.50-seat base, including payload[1]=30 plus payload[3]=30',
     2022, 'maglev double-deck driving cab', 'Ultra520DD'),
    ('BR-Ultra-520DD(rear)', '90.16',
     'factor 1.12 aerodynamic driving cab and ATC on the 80.50-seat base, symmetric with the front',
     2022, 'maglev double-deck driving cab', 'Ultra520DD'),
    # UltraMail: 2012, 450 km/h, 3400 kW; mail van body = 0.75 x Ultra450 car.
    ('BR-Ultra-Mail(Open)', '45.00',
     'base 45.00 equivalent seats = 0.75 mail van body factor on the 60.00-seat Ultra450 car',
     2012, 'maglev mail van', 'UltraMail'),
    ('BR-Ultra-Mail(front)', '50.40',
     'factor 1.12 aerodynamic driving cab and ATC on the 45.00-seat mail van body',
     2012, 'maglev mail driving cab', 'UltraMail'),
    ('BR-Ultra-Mail(rear)', '50.40',
     'factor 1.12 aerodynamic driving cab and ATC on the 45.00-seat mail van body, symmetric with the front',
     2012, 'maglev mail driving cab', 'UltraMail'),
    # Freight RMU: no seats in the source files; the equivalent-seat basis is the
    # 14 m / 54-seat reference car scaled by body, length and duty factors.
    ('BR-M-Class9000', '24.00',
     'factor 0.45 utility tractor basis for the 8 m, 180 km/h, 800 kW Class 9000 tractor relative to the 14 m / 54-seat reference car',
     2015, 'maglev utility tractor', 'RMU9000'),
    ('RMU-aerocab(front)', '34.00',
     'factor 0.63 driving-cab basis for the 10 m, 320 km/h, 500 kW aerocab relative to the 14 m / 54-seat reference car',
     2012, 'maglev freight driving cab', 'RMU-Aerocab'),
    ('RMU-aerocab(rear)', '34.00',
     'factor 0.63 driving-cab basis for the 10 m, 320 km/h, 500 kW aerocab, symmetric with the front',
     2012, 'maglev freight driving cab', 'RMU-Aerocab'),
    ('RMUbox(piece)', '37.71',
     'formula: 0.55 freight shell x 16/14 length factor x 60 reference seats = 37.71 equivalent seats',
     2012, 'maglev freight boxcar', 'RMUbox'),
    ('RMUbox(cooled)', '43.37',
     'formula: 37.71 equivalent seats x 1.15 refrigeration plant factor = 43.37 equivalent seats',
     2012, 'maglev refrigerated boxcar', 'RMUbox'),
    ('RMUflat(piece)', '26.40',
     'formula: 0.70 x 37.71 equivalent seats for the 16 m, 160 km/h, 800 kW low-speed flatcar = 26.40 equivalent seats',
     2012, 'maglev flatcar', 'RMUflat'),
    ('RMUflat(cooled)', '30.36',
     'formula: 26.40 equivalent seats x 1.15 refrigeration plant factor = 30.36 equivalent seats',
     2012, 'maglev refrigerated flatcar', 'RMUflat'),
]

FIELDS = [
    'cost', 'fixed_cost', 'runningcost', 'max_running_cost',
    'initial_overhaul_cost', 'max_overhaul_cost',
]


def rnd(x: Decimal) -> int:
    return int(x.quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def read_maglev_sections(root: Path) -> dict[str, dict]:
    """Read every Obj=vehicle section of New/maglev/*.dat into a name-keyed map."""
    out: dict[str, dict] = {}
    for path in sorted((root / 'maglev').glob('*.dat')):
        rel = path.relative_to(root).as_posix()
        current: dict[str, str] = {}
        with path.open(encoding='utf-8-sig', errors='replace') as fh:
            for line in fh:
                s = line.strip()
                if not s or s.startswith('#') or '=' not in s:
                    continue
                key, value = s.split('=', 1)
                key = key.strip().lower()
                value = value.split('#', 1)[0].strip()
                if key == 'obj':
                    if current.get('obj', '').lower() == 'vehicle' and current.get('name'):
                        name = current['name']
                        if name in out:
                            raise SystemExit('duplicate vehicle object in live tree: ' + name)
                        current['dat_file'] = rel
                        out[name] = current
                    current = {}
                current[key] = value
        if current.get('obj', '').lower() == 'vehicle' and current.get('name'):
            name = current['name']
            if name in out:
                raise SystemExit('duplicate vehicle object in live tree: ' + name)
            current['dat_file'] = rel
            out[name] = current
    return out


def fmt(x: Decimal, places: str = '.4f') -> str:
    return format(x, places)


def row(dat_file, name, field, value, grade, basis, source, conversion, method,
        confidence, anchor, years, comment, klass, group):
    return {
        'dat_file': dat_file, 'base_name': name, 'obj': 'vehicle',
        'field': field, 'value': str(value), 'grade': grade, 'basis': basis,
        'source': source, 'conversion': conversion, 'method': method,
        'confidence': confidence, 'anchor': anchor, 'anchor_years': years,
        'comment': comment, 'class': klass, 'class_scope': SCOPE,
        'class_share': '0', 'status': STATUS, 'approved_by': APPROVED_BY,
        'approved_date': APPROVED_DATE, 'sheet': SHEET, 'group': group,
    }


def main() -> int:
    live = read_maglev_sections(NEW)
    expected = [o[0] for o in OBJECTS]
    if len(expected) != 22:
        raise SystemExit('expected 22 objects, register has %d' % len(expected))
    missing = [n for n in expected if n not in live]
    extra = [n for n in live if n not in expected]
    if missing or extra:
        raise SystemExit('object register mismatch: missing=%s extra=%s' % (missing, extra))

    rows: list[dict] = []
    summary: list[dict] = []

    for name, seq_text, seat_basis, year, klass, group in OBJECTS:
        d = live[name]
        dat_file = d['dat_file']
        seq = Decimal(seq_text)
        years = str(year)

        # Capital cost.
        cost_gbp = seq * ACQ_GBP_SEAT
        cost_raw = rnd(cost_gbp * RAW_PER_GBP1900)

        # Continuous, wholly distance-driven maintenance.
        annual = MNT_GBP_SEAT_KM * seq * REF_KM
        head = CONTINUOUS_HEAD * annual
        target_rc = (head / REF_KM) / RUN_GBP_KM
        running_raw = rnd(target_rc * 2 / (1 + WEAR_MULTIPLE))
        max_running_raw = rnd(target_rc * 2 * WEAR_MULTIPLE / (1 + WEAR_MULTIPLE))

        # One 8-year overhaul event, initial = 0.70 x max, mean = 0.85 x max.
        mean_ov = OVERHAUL_SHARE * annual * OVERHAUL_YEARS
        max_ov_gbp = mean_ov / MEAN_MAX_RATIO
        initial_ov_gbp = MAX_INITIAL_RATIO * max_ov_gbp
        initial_raw = rnd(initial_ov_gbp * RAW_PER_GBP1900)
        max_raw = rnd(max_ov_gbp * RAW_PER_GBP1900)

        cost_basis = (
            'formula: S_eq %s x 1087.5 GBP1900 per equivalent seat '
            '(Shanghai imported Transrapid 2003 RMB 100m/car = 105129 GBP1900/car '
            'x 0.96 labour / 92.8 seats) = %s GBP1900; %s'
            % (seq_text, fmt(cost_gbp, '.3f'), seat_basis)
        )
        fix_basis = (
            'formula: Almujibah and Preston (2018) Table 6 EUR 0.011/seat-km '
            'converts to 0.00010257 GBP1900 per equivalent seat-km and is 100% '
            'distance-driven, so the fixed component is zero; fixed_cost = 0 removes '
            'the pre-2026 double charge of fixed_cost and runningcost'
        )
        run_basis = (
            'formula: annual distance-driven total A = 0.00010257 x S_eq %s x '
            '300000 km/yr = %s GBP1900/yr; continuous head H = 0.85 x A = %s '
            'GBP1900/yr; target_rc = (H / 300000) / 0.00005208 = %s'
            % (seq_text, fmt(annual), fmt(head), fmt(target_rc))
        )
        maxrun_basis = (
            'formula: target_rc %s x 2 x 1.13 / (1 + 1.13) = %s raw; the wear '
            'multiple 1.13 raises the continuous head H = %s GBP1900/yr to the '
            'end-of-life running cost'
            % (fmt(target_rc), max_running_raw, fmt(head))
        )
        init_basis = (
            'formula: 8-year overhaul mean = 0.15 x A x 8 = 1.20 x A = %s GBP1900; '
            'with initial = 0.70 x max the mean is 0.85 x max, so max = %s GBP1900 '
            'and initial = 0.70 x max = %s GBP1900 = %s raw'
            % (fmt(mean_ov), fmt(max_ov_gbp), fmt(initial_ov_gbp), initial_raw)
        )
        max_basis = (
            'formula: 8-year overhaul mean = 0.15 x A x 8 = 1.20 x A = %s GBP1900; '
            'with initial = 0.70 x max the mean is 0.85 x max, so max = %s GBP1900 '
            '= %s raw'
            % (fmt(mean_ov), fmt(max_ov_gbp), max_raw)
        )

        rows.append(row(
            dat_file, name, 'cost', cost_raw, 'ESTIMATE', cost_basis, ACQ_SRC,
            CONV_CAP, 'derived', 'low', 'new', years,
            'S_eq %s x 1087.5 GBP1900/seat = %s GBP1900; equals %s raw.'
            % (seq_text, fmt(cost_gbp, '.3f'), cost_raw), klass, group))
        rows.append(row(
            dat_file, name, 'fixed_cost', 0, 'DERIVED', fix_basis, MNT_SRC,
            CONV_FIX, 'derived', 'high', 'new', years,
            '100% distance-driven rate: fixed_cost = 0 raw.', klass, group))
        rows.append(row(
            dat_file, name, 'runningcost', running_raw, 'ESTIMATE', run_basis,
            MNT_SRC, CONV_RUN, 'derived', 'low', 'new', years,
            'target_rc %s x 2 / (1 + 1.13) = %s raw.'
            % (fmt(target_rc), running_raw), klass, group))
        rows.append(row(
            dat_file, name, 'max_running_cost', max_running_raw, 'ESTIMATE',
            maxrun_basis, MNT_SRC, CONV_RUN, 'derived', 'low', 'end-of-life',
            years, 'wear multiple 1.13: equals %s raw.' % max_running_raw,
            klass, group))
        rows.append(row(
            dat_file, name, 'initial_overhaul_cost', initial_raw, 'ESTIMATE',
            init_basis, MNT_SRC, CONV_CAP, 'derived', 'low', 'mid-life', years,
            'initial %s GBP1900; equals %s raw.'
            % (fmt(initial_ov_gbp), initial_raw), klass, group))
        rows.append(row(
            dat_file, name, 'max_overhaul_cost', max_raw, 'ESTIMATE',
            max_basis, MNT_SRC, CONV_CAP, 'derived', 'low', 'mid-life', years,
            'max %s GBP1900; equals %s raw.'
            % (fmt(max_ov_gbp), max_raw), klass, group))

        summary.append({
            'name': name, 'seq': seq_text, 'annual': annual, 'cost_gbp': cost_gbp,
            'cost_raw': cost_raw, 'running': running_raw,
            'max_running': max_running_raw, 'initial_gbp': initial_ov_gbp,
            'initial_raw': initial_raw, 'max_gbp': max_ov_gbp, 'max_raw': max_raw,
        })

    if len(rows) != 132:
        raise SystemExit('expected 132 rows, built %d' % len(rows))

    with OUT.open('w', encoding='utf-8', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    print('wrote %d rows to %s' % (len(rows), OUT.relative_to(NEW)))
    print('objects=%d fields_per_object=%d fixed_cost=0 on every object'
          % (len(summary), len(FIELDS)))
    print()
    header = ('%-26s %6s %10s %12s %12s %7s %8s %11s %12s %11s %12s'
              % ('Object', 'S_eq', 'A GBP/yr', 'cost GBP', 'cost raw',
                 'rc raw', 'maxrc raw', 'init GBP', 'init raw', 'max GBP',
                 'max raw'))
    print(header)
    print('-' * len(header))
    for s in summary:
        print('%-26s %6s %10.1f %12.1f %12d %7d %8d %11.1f %12d %11.1f %12d'
              % (s['name'], s['seq'], s['annual'], s['cost_gbp'], s['cost_raw'],
                 s['running'], s['max_running'], s['initial_gbp'], s['initial_raw'],
                 s['max_gbp'], s['max_raw']))
    print()
    print('all values are GBP1900 unless the column name ends in "raw"; '
          'fixed_cost is 0 raw on all 22 objects')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
