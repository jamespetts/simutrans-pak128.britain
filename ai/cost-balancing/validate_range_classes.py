# -*- coding: utf-8 -*-
"""Check the range class tables against the vehicle inventory.

For each sector table, apply its `matching_rule` to every vehicle in that sector and report:
- classes that match no vehicle;
- vehicles that match no class;
- vehicles that match more than one class;
- invalid grade, capacity unit, method or confidence;
- a water class with no `dwell_seconds`.

Usage:
    py -3 New/ai/cost-balancing/validate_range_classes.py
"""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dat_pass import DatFile  # noqa: E402
FOLDERS = ['air', 'air/air192', 'air/air256', 'boats', 'boats/boats192', 'boats/boats224',
           'boats/holds', 'bus', 'london-underground', 'maglev', 'narrowgauge', 'trains', 'trams']
# Owned by the concurrent bi-mode pass; excluded from the range coverage check until it finishes.
BIMODE_FILES = {'trains/br-800.dat', 'trains/br-801.dat', 'trains/br-cl73.dat',
                'trains/br-cl74.dat'}
SECTORS = {
    'road': ('range-road-classes.csv',
             lambda wt, et: wt == 'road' and et in ('diesel', 'petrol', 'steam', 'battery')),
    'rail-diesel': ('range-rail-diesel-classes.csv',
                    lambda wt, et: wt in ('track', 'narrowgauge_track') and et in ('diesel', 'petrol', 'battery')),
    'steam': ('range-steam-classes.csv',
              lambda wt, et: wt in ('track', 'narrowgauge_track') and et == 'steam'),
    'water': ('range-water-classes.csv',
              lambda wt, et: wt == 'water' and et in ('diesel', 'petrol', 'steam')),
    'bio': ('range-bio-classes.csv', lambda wt, et: et == 'bio'),
}
GRADES = {'MEASURED', 'STATED', 'DERIVED', 'ESTIMATE', 'UNAVAILABLE'}
UNITS = {'tonnes_coal', 'tonnes', 'tonnes_oil', 'litres', 'm3', 'uk_gallons', 'kwh', 'km',
         'kg_coal', 'kg_oil'}
METHODS = {'measured', 'derived', 'interpolated', 'inherited', 'extrapolated'}
CONFIDENCE = {'high', 'medium', 'low', 'very low'}


@dataclass
class V:
    dat_file: str
    name: str
    waytype: str
    engine_type: str
    intro_year: int
    fuel: float
    fields: dict


def load_vehicles() -> list[V]:
    out = []
    for folder in FOLDERS:
        for path in sorted((NEW / folder).glob('*.dat')):
            rel = str(path.relative_to(NEW)).replace('\\', '/')
            dat = DatFile.read(path)
            for sec in dat.sections:
                if sec.obj.strip().lower() != 'vehicle':
                    continue
                fields = {}
                for line in sec.lines:
                    m = re.match(r'^\s*([A-Za-z0-9_\[\]]+)\s*=\s*(.*?)\s*(?:#.*)?$', line)
                    if m:
                        fields.setdefault(m.group(1).lower(), m.group(2).strip())
                name = fields.get('name', '')
                if not name:
                    continue
                try:
                    year = int(fields.get('intro_year', '0'))
                except ValueError:
                    year = 0
                try:
                    text = str(fields.get('fuel_per_km', '0') or 0).strip()
                    if ',' in text:
                        text = text.split(',')[-1].strip()
                    fuel = float(text)
                except ValueError:
                    fuel = 0.0
                raw_et = fields.get('engine_type', '').lower()
                ets = [e.strip() for e in raw_et.split(',') if e.strip()]
                et = next((e for e in ets if e in ('diesel', 'petrol', 'battery', 'steam', 'bio')),
                          ets[0] if ets else '')
                out.append(V(rel, name, fields.get('waytype', '').lower(), et, year, fuel, fields))
    return out


def rule_score(rule: str) -> int:
    score = 0
    for part in rule.split(' and '):
        part = part.strip()
        if part.startswith(('file=', 'name=')):
            score += 4
        elif part.startswith(('name_regex=', 'file_regex=')):
            score += 2
    return score


def rule_predicate(rule: str):
    parts = [p.strip() for p in rule.split(' and ') if p.strip()]
    preds = []
    for part in parts:
        if part.startswith('intro_year>='):
            y = int(part.split('>=')[1])
            preds.append(lambda v, y=y: v.intro_year >= y)
        elif part.startswith('intro_year<='):
            y = int(part.split('<=')[1])
            preds.append(lambda v, y=y: v.intro_year <= y)
        elif '=' in part:
            key, value = part.split('=', 1)
            key, value = key.strip(), value.strip()
            if key == 'file':
                preds.append(lambda v, x=value: v.dat_file.lower() == x.lower())
            elif key == 'name':
                preds.append(lambda v, x=value: v.name.lower() == x.lower())
            elif key == 'name_regex':
                rx = re.compile(value, re.I)
                preds.append(lambda v, r=rx: bool(r.search(v.name)))
            elif key == 'file_regex':
                rx = re.compile(value, re.I)
                preds.append(lambda v, r=rx: bool(r.search(v.dat_file)))
            elif key == 'intro_year':
                y = int(value)
                preds.append(lambda v, y=y: v.intro_year == y)
            else:
                preds.append(lambda v: False)
        else:
            preds.append(lambda v: False)
    return lambda v: all(p(v) for p in preds)


def main() -> int:
    vehicles = load_vehicles()
    problems = 0
    for sector, (filename, selector) in SECTORS.items():
        path = NEW / 'ai' / 'cost-balancing' / filename
        if not path.exists():
            print(f'{sector}: {filename} missing')
            continue
        members = [v for v in vehicles if selector(v.waytype, v.engine_type)
                   and (v.engine_type == 'bio' or v.fuel > 0)
                   and v.dat_file not in BIMODE_FILES]
        # A vehicle that already carries a range does not need a class unless the pass replaces
        # that range (water, where the legacy service interval is replaced by the full bunker).
        def ranged(v):
            try:
                return float(v.fields.get('range', '0') or 0) > 0
            except ValueError:
                return False
        required = [v for v in members if v.waytype == 'water' or not ranged(v)]
        with path.open('r', encoding='utf-8-sig', newline='') as fh:
            rows = list(csv.DictReader(fh))
        print(f'\n=== {sector}: {len(rows)} classes, {len(members)} vehicles in the sector')
        matches = defaultdict(list)
        for row in rows:
            name = (row.get('class') or '').strip()
            rule = (row.get('matching_rule') or '').strip()
            grade = (row.get('grade') or '').strip().upper()
            unit = (row.get('capacity_unit') or '').strip()
            method = (row.get('method') or '').strip().lower()
            conf = (row.get('confidence') or '').strip().lower()
            if grade not in GRADES:
                print(f'  BAD GRADE {name}: {grade!r}'); problems += 1
            if grade != 'UNAVAILABLE' and unit and unit not in UNITS:
                print(f'  BAD UNIT {name}: {unit!r}'); problems += 1
            if method and method not in METHODS:
                print(f'  BAD METHOD {name}: {method!r}'); problems += 1
            if conf and conf not in CONFIDENCE:
                print(f'  BAD CONFIDENCE {name}: {conf!r}'); problems += 1
            if sector == 'water' and not (row.get('dwell_seconds') or '').strip():
                print(f'  NO DWELL {name}'); problems += 1
            if not rule:
                print(f'  NO RULE {name}'); problems += 1
                continue
            if any(f in rule for f in BIMODE_FILES):
                continue
            pred = rule_predicate(rule)
            hits = [v for v in members if pred(v)]
            if not hits:
                print(f'  NO MATCH {name}: {rule}'); problems += 1
            elif len(hits) > len(members) / 2:
                print(f'  WARN LARGE CLASS {name}: {len(hits)}/{len(members)} of the sector')
            for v in hits:
                matches[v.name].append((rule_score(rule), name))
        for v in required:
            got = matches.get(v.name, [])
            if not got:
                print(f'  UNCOVERED {v.dat_file} {v.name} ({v.waytype}/{v.engine_type})'); problems += 1
            else:
                best = max(score for score, _name in got)
                top = [name for score, name in got if score == best]
                if len(top) > 1:
                    print(f'  MULTI {v.name}: {top}'); problems += 1
        print(f'  covered={sum(1 for v in required if v.name in matches)}/{len(required)} '
              f'required ({len(members)} in the sector) problems={problems}')
    print(f'\nTOTAL PROBLEMS: {problems}')
    return 1 if problems else 0


if __name__ == '__main__':
    raise SystemExit(main())
