# -*- coding: utf-8 -*-
"""Fill the physical register's rows for the multi-mode objects' non-zero modes.

The 2026-12-05 cleanup removed rows whose mode index exceeded a mode count that
was computed before the object's name line was read. This rebuilds the missing
rows from the applied `.dat` values and the object's mode-0 register row.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]  # New/
REG = NEW / 'ai/physical-register.csv'
KEY = re.compile(r'^[ \t]*([A-Za-z0-9_]+)[ \t]*=[ \t]*(.*?)[ \t]*$')
SEP = re.compile(r'^[ \t]*-{3,}[ \t]*$')


def sections(path: Path):
    cur = {}
    seen = False
    for line in path.read_text(encoding='utf-8', errors='surrogateescape').splitlines():
        if SEP.match(line):
            if cur:
                yield cur
            cur, seen = {}, False
            continue
        m = KEY.match(line)
        if not m:
            continue
        key, value = m.group(1).lower(), m.group(2).strip()
        if key == 'obj':
            if seen:
                if cur:
                    yield cur
                cur = {}
            seen = True
        cur.setdefault(key, value)
    if cur:
        yield cur


def ints(value: str, modes: int):
    parts = [p.split('#')[0].strip() for p in (value or '').split(',')]
    out = []
    for p in parts:
        try:
            out.append(int(round(float(p))))
        except ValueError:
            out.append(0)
    if len(out) == 1:
        return out * modes
    return out


def main() -> int:
    rows = list(csv.DictReader(REG.open(encoding='utf-8-sig', newline='')))
    fields = list(rows[0].keys())
    existing = {(r['dat_file'], r['base_name'], r['engine_type'].lower(), int(r['mode'] or 0))
                for r in rows}
    object_rows = {}
    for r in rows:
        object_rows.setdefault((r['dat_file'], r['base_name']), r)
    added = []
    for path in sorted(NEW.rglob('*.dat')):
        rel = path.relative_to(NEW).as_posix()
        if rel.split('/')[0] == 'livery-trains':
            continue
        for sec in sections(path):
            if sec.get('obj', '').lower() != 'vehicle':
                continue
            name = sec.get('name', '')
            raw_engines = sec.get('engine_type', '').split('#')[0]
            engines = [e.strip().lower() for e in raw_engines.split(',') if e.strip()]
            if len(engines) < 2:
                continue
            base = object_rows.get((rel, name))
            if base is None:
                continue
            modes = len(engines)
            power = ints(sec.get('power', ''), modes)
            effort = ints(sec.get('tractive_effort', ''), modes)
            gear = ints(sec.get('gear', '') or '100', modes)
            por = ints(sec.get('power_output_ratio', '') or '100', modes)
            force = ints(sec.get('force_output_ratio', '') or '100', modes)
            for m in range(1, modes):
                key = (rel, name, engines[m], m)
                if key in existing:
                    continue
                kind = engines[m]
                if kind == 'diesel':
                    basis, literal = 'engine shaft', '85 (diesel-electric)'
                elif kind == 'battery':
                    basis, literal = 'battery/motor', '85-90 (battery-to-wheel)'
                elif kind == 'electric':
                    basis, literal = base['power_basis'], base['literal_transmission_pct']
                else:
                    basis, literal = base['power_basis'], base['literal_transmission_pct']
                r = {k: '' for k in fields}
                r.update(base)
                r['engine_type'] = engines[m]
                r['mode'] = str(m)
                r['power_kw'] = str(power[m])
                r['power_basis'] = basis
                r['gear_pct'] = str(gear[m])
                r['power_output_ratio_pct'] = str(por[m])
                r['force_output_ratio_pct'] = str(force[m])
                r['effective_power_kw'] = f'{power[m] * gear[m] / 100.0 * por[m] / 100.0:.1f}'
                r['effective_force_kn'] = f'{effort[m] * gear[m] / 100.0 * force[m] / 100.0:.1f}'
                r['published_at_rail_power_kw'] = (
                    f'{power[m] * (100 if basis in ("rail", "wheel") else gear[m] / 100.0):.1f}')
                r['literal_transmission_pct'] = literal
                r['status'] = 'approved'
                r['basis'] = ('Literal transmission of the power basis, reconstructed for the '
                              'multi-mode object from the applied .dat and its object row. '
                              + (base['basis'] or ''))
                r['test'] = 'multi_mode_row: reconstructed 2026-12-05'
                added.append(r)
    print(f'missing mode rows added: {len(added)}')
    for r in added:
        print(f"  {r['dat_file']} {r['base_name']} mode {r['mode']} ({r['engine_type']}) "
              f"gear {r['gear_pct']} por {r['power_output_ratio_pct']} eff {r['effective_power_kw']}")
    if '--write' in sys.argv:
        with REG.open('w', encoding='utf-8', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(rows + added)
        print('written', REG)
    return 0


if __name__ == '__main__':
    sys.exit(main())
