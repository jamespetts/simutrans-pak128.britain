# -*- coding: utf-8 -*-
"""Build the range-and-replenishment `.dat` targets from the class research.

Each compiled powered vehicle section is matched to a class in `range_classes.py`. The class carries
the usable fuel capacity, its source and its grade; the builder computes

    range_km = usable_fuel_capacity / fuel_per_km

in the fuel's own unit and writes one target row per object and field for `dat_pass.py`. A class
with no measured capacity carries no range row and is recorded as `UNAVAILABLE`; its dwell row is
still written, so a later capacity fix completes the pair.

Usage:
    py -3 New/ai/cost-balancing/build_range_targets.py
    py -3 New/ai/cost-balancing/build_range_targets.py --out ai/temp/range-targets.csv
"""
from __future__ import annotations

import argparse
import csv
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from dat_pass import DatFile, NEW
from range_classes import CLASSES, USER, DATE, dwell_correction_rows

FOLDERS = ['air', 'air/air192', 'air/air256', 'boats', 'boats/boats192', 'boats/boats224',
           'boats/holds', 'bus', 'london-underground', 'maglev', 'narrowgauge', 'trains', 'trams']
POWERED = {'steam', 'diesel', 'petrol', 'turbine', 'bio', 'battery'}
# Bi-mode and electro-diesel files are being edited by another agent in this session (2026-11-30).
# Do not emit or apply range/availability rows for them until that work is finished.
BIMODE_FILES = {'trains/br-800.dat', 'trains/br-801.dat', 'trains/br-cl73.dat',
                'trains/br-cl74.dat'}


@dataclass
class Veh:
    dat_file: str
    name: str
    obj: str
    fields: dict[str, list[str]]
    intro_year: int = 0
    cls: object = None


def sections() -> list[Veh]:
    out: list[Veh] = []
    for folder in FOLDERS:
        base = NEW / folder
        if not base.exists():
            continue
        for path in sorted(base.glob('*.dat')):
            dat = DatFile.read(path)
            rel = str(path.relative_to(NEW)).replace('\\', '/')
            for sec in dat.sections:
                if sec.obj.strip().lower() != 'vehicle':
                    continue
                fields: dict[str, list[str]] = {}
                for line in sec.lines:
                    m = re.match(r'^[ \t]*([A-Za-z0-9_\[\]]+)[ \t]*=[ \t]*(.*?)[ \t]*(?:#.*)?$', line)
                    if m:
                        fields.setdefault(m.group(1).lower(), []).append(m.group(2).strip())
                name = (fields.get('name') or [''])[0]
                if not name:
                    continue
                try:
                    year = int((fields.get('intro_year') or ['0'])[0])
                except ValueError:
                    year = 0
                out.append(Veh(rel, name, sec.obj.strip().lower(), fields, year))
    return out


def first(v: Veh, key: str) -> str:
    return (v.fields.get(key) or [''])[0]


def num(value: str) -> float:
    """Parse a numeric field; a bi-mode list takes its last (diesel) element."""
    try:
        text = str(value).strip()
        if ',' in text:
            text = text.split(',')[-1].strip()
        return float(text)
    except (TypeError, ValueError):
        return 0.0


def engine_types(v: Veh) -> list[str]:
    return [x.strip().lower() for x in first(v, 'engine_type').split(',') if x.strip()]


def fuel_unit(v: Veh) -> str:
    ets = engine_types(v)
    if 'steam' in ets:
        return 'grammes of coal'
    if any(e in ('diesel', 'petrol') for e in ets):
        return 'millilitres of liquid fuel'
    if 'battery' in ets:
        return 'watt-hours'
    return ''


def capacity_in_fuel_units(capacity: float, unit: str) -> float:
    unit = unit.strip().lower()
    if unit in ('tonnes_coal', 'tonnes'):
        return capacity * 1_000_000.0
    if unit == 'tonnes_oil':
        return capacity * 1_000_000.0 / 0.835
    if unit == 'litres':
        return capacity * 1_000.0
    if unit == 'm3':
        return capacity * 1_000_000.0
    if unit == 'uk_gallons':
        return capacity * 4.54609 * 1_000.0
    if unit == 'kwh':
        return capacity * 1_000.0
    if unit == 'kg_coal':
        return capacity * 1_000.0
    if unit == 'kg_oil':
        return capacity * 1_000.0 / 0.835
    raise ValueError(f'unknown capacity unit {unit!r}')


def share_text(count: int, total: int) -> str:
    if not total:
        return 'share not computed'
    pct = 100.0 * count / total
    return f'{pct:.1f}% of the {total} objects in its waytype/traction type'


def rows_for(v: Veh, cls) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    fuel = num(first(v, 'fuel_per_km'))
    share = share_text(cls.count, cls.total)

    if cls.capacity is not None and cls.capacity_unit == 'km':
        rng = int(round(cls.capacity))
        basis = f'{cls.basis} Stage {rng} km. Class {share}.'
        out.append({
            'dat_file': v.dat_file, 'base_name': v.name, 'obj': v.obj,
            'field': 'range', 'value': str(rng), 'grade': cls.grade,
            'basis': basis, 'source': cls.source,
            'conversion': cls.conversion, 'method': cls.method,
            'confidence': cls.confidence, 'anchor': cls.anchor,
            'anchor_years': cls.anchor_years, 'comment': cls.comment,
            'class': cls.key, 'class_scope': cls.scope, 'class_share': f'{100.0 * cls.count / cls.total:.1f}',
            'status': cls.status, 'approved_by': cls.approved_by,
            'approved_date': cls.approved_date,
        })
    elif cls.capacity is not None and fuel > 0:
        capacity = capacity_in_fuel_units(cls.capacity, cls.capacity_unit)
        raw = capacity / fuel
        rng = max(1, min(65535, int(round(raw))))
        basis = (f'{cls.basis} Capacity {cls.capacity:g} {cls.capacity_unit} = '
                 f'{capacity:,.0f} {fuel_unit(v)}; fuel_per_km {first(v, "fuel_per_km")} '
                 f'{fuel_unit(v)}/km; {capacity:,.0f} / {fuel:g} = {raw:,.0f} km. Class {share}.')
        if raw > 65535:
            basis += (' The uncapped endurance is beyond the uint16 field maximum; the applied '
                      'value is capped at 65,535 km.')
        out.append({
            'dat_file': v.dat_file, 'base_name': v.name, 'obj': v.obj,
            'field': 'range', 'value': str(rng), 'grade': cls.grade,
            'basis': basis, 'source': cls.source,
            'conversion': cls.conversion, 'method': cls.method,
            'confidence': cls.confidence, 'anchor': cls.anchor,
            'anchor_years': cls.anchor_years, 'comment': cls.comment,
            'class': cls.key, 'class_scope': cls.scope, 'class_share': f'{100.0 * cls.count / cls.total:.1f}',
            'status': cls.status, 'approved_by': cls.approved_by,
            'approved_date': cls.approved_date,
        })

    if cls.dwell is not None:
        out.append({
            'dat_file': v.dat_file, 'base_name': v.name, 'obj': v.obj,
            'field': 'replenishment_seconds', 'value': str(cls.dwell),
            'grade': cls.dwell_grade, 'basis': cls.dwell_basis,
            'source': cls.dwell_source, 'conversion': cls.dwell_conversion,
            'method': cls.dwell_method, 'confidence': cls.dwell_confidence,
            'anchor': 'new', 'anchor_years': '',
            'comment': cls.dwell_comment, 'class': cls.key, 'class_scope': cls.scope,
            'class_share': f'{100.0 * cls.count / cls.total:.1f}', 'status': cls.status,
            'approved_by': cls.approved_by, 'approved_date': cls.approved_date,
        })
    return out


def has_range(v: Veh) -> bool:
    try:
        return float(first(v, 'range') or 0) > 0
    except ValueError:
        return False


def in_scope(v: Veh) -> bool:
    """A fuelled vehicle. Tenders, trailer cars and unpowered half-units carry no fuel_per_km."""
    ets = engine_types(v)
    if not any(e in POWERED for e in ets):
        return False
    if 'bio' in ets:
        return True
    return num(first(v, 'fuel_per_km')) > 0


def sail_rows(v: Veh) -> list[dict[str, str]]:
    """Clear the legacy range on sail vessels: no priced fuel, so no replenishment event."""
    out: list[dict[str, str]] = []
    if not has_range(v):
        return out
    out.append({
        'dat_file': v.dat_file, 'base_name': v.name, 'obj': v.obj, 'field': 'range',
        'value': '0', 'grade': 'DERIVED',
        'basis': ('Sail has no priced fuel and no fuel system: the range and replenishment fields '
                  'represent a fuel stop, so a sail vessel must not carry one. The legacy range '
                  'would force a pointless replenishment stop.'),
        'source': ('wear-report-replenishment.md section 3 and section 5; user direction '
                   '2026-11-30 excluding sail'),
        'conversion': 'no fuel event; range 0', 'method': 'derived', 'confidence': 'high',
        'anchor': 'new', 'anchor_years': '',
        'comment': 'range: sail excluded; legacy range cleared to 0',
        'class': 'sail-policy', 'class_scope': 'every sail vessel', 'class_share': '',
        'status': 'approved', 'approved_by': USER, 'approved_date': DATE,
    })
    if (first(v, 'replenishment_seconds') or '0') != '0':
        out.append({
            'dat_file': v.dat_file, 'base_name': v.name, 'obj': v.obj,
            'field': 'replenishment_seconds', 'value': '0', 'grade': 'DERIVED',
            'basis': 'Sail has no fuel event; the dwell is cleared with the legacy range.',
            'source': 'wear-report-replenishment.md section 3; user direction 2026-11-30',
            'conversion': 'direct', 'method': 'derived', 'confidence': 'high',
            'anchor': 'new', 'anchor_years': '', 'comment': 'replenishment: sail excluded',
            'class': 'sail-policy', 'class_scope': 'every sail vessel', 'class_share': '',
            'status': 'approved', 'approved_by': USER, 'approved_date': DATE,
        })
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path,
                    default=Path(__file__).resolve().parent / 'range-dat-targets.csv')
    ap.add_argument('--corrections', type=Path, default=None,
                    help='compare with this applied target and emit only rows whose value, grade '
                         'or comment changed; objects absent from the applied target are skipped')
    args = ap.parse_args()

    applied = {}
    if args.corrections:
        with args.corrections.open(encoding='utf-8-sig', newline='') as fh:
            for row in csv.DictReader(fh):
                applied[(row['dat_file'], row['base_name'], row['field'])] = row

    vehs = sections()
    by_type: Counter = Counter((first(v, 'waytype').lower(), first(v, 'engine_type').lower())
                               for v in vehs)
    classified = unmatched = emitted = bimode_skipped = 0
    rows: list[dict[str, str]] = []

    # Pass 1: classify every in-scope object and count class membership, including the objects
    # that already carry a range, so the class share is the share of the type, not of the gap.
    for v in vehs:
        wt = first(v, 'waytype').lower()
        et = first(v, 'engine_type').lower()
        ets = engine_types(v)
        if (not in_scope(v) or 'sail' in ets
                or all(e in ('electric', 'hydrogene') for e in ets)):
            continue
        v.cls = next((c for c in CLASSES if c.match(v)), None)
        if v.cls is None:
            # An object that already carries a range does not need a class in this pass; only
            # report the ones that still need a range.
            if not has_range(v):
                unmatched += 1
            continue
        v.cls.count += 1
        v.cls.total = by_type[(wt, et)]
        classified += 1

    # Pass 2: write the rows for the objects that have no range yet, and clear the sail legacy.
    for v in vehs:
        et = first(v, 'engine_type').lower()
        ets = engine_types(v)
        if v.dat_file in BIMODE_FILES:
            bimode_skipped += 1
            continue
        if all(e in ('electric', 'hydrogene') for e in ets):
            continue
        if 'sail' in ets:
            rows.extend(sail_rows(v))
            continue
        if v.cls is None or not in_scope(v):
            continue
        if has_range(v) and not v.cls.overwrite and not args.corrections:
            # The 499 existing non-water ranges are measured class values and stay. Ship ranges
            # are the legacy service intervals and are replaced by the full-bunker endurance.
            continue
        if args.corrections and not any((v.dat_file, v.name, f) in applied
                                        for f in ('range', 'replenishment_seconds')):
            # Do not add a row for an object the first pass deliberately left alone.
            continue
        rows.extend(rows_for(v, v.cls))
        emitted += 1

    rows.extend(dwell_correction_rows())

    if args.corrections:
        filtered = []
        for row in rows:
            key = (row['dat_file'], row['base_name'], row['field'])
            prev = applied.get(key)
            if prev is None:
                continue
            if (prev['value'] != row['value'] or prev['grade'] != row['grade']
                    or prev.get('comment', '') != row.get('comment', '')
                    or prev.get('basis', '') != row.get('basis', '')):
                filtered.append(row)
        rows = filtered

    with args.out.open('w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=[
            'dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis', 'source',
            'conversion', 'method', 'confidence', 'anchor', 'anchor_years', 'comment', 'class',
            'class_scope', 'class_share', 'status', 'approved_by', 'approved_date'])
        w.writeheader()
        w.writerows(rows)

    print(f'sections={len(vehs)} classified={classified} emitted={emitted} '
          f'unmatched={unmatched} bimode_skipped={bimode_skipped} rows={len(rows)}')
    print('fields:', dict(Counter(r['field'] for r in rows)))
    print('classes:', len({v.cls.key for v in vehs if v.cls is not None}))
    print('grades:', dict(Counter(r['grade'] for r in rows)))
    if unmatched:
        print('unmatched powered objects:')
        for v in vehs:
            wt = first(v, 'waytype').lower()
            et = first(v, 'engine_type').lower()
            if (v.cls is None and et in POWERED and et not in ('sail', 'electric', 'hydrogene')
                    and not has_range(v)):
                print(f'  {v.dat_file} {v.name} {wt}/{et}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
