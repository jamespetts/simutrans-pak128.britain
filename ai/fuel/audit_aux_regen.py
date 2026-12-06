"""Audit aux_fuel_per_hour and regen_braking_percent across all vehicle .dat files.

Compares the live .dat tree against the two auxiliary target CSVs and the
documented regen rule (35 on electric stock introduced >=1990 documented as
regenerative; 0 elsewhere).
"""
import csv
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.join('New')
FOLDERS = ['bus', 'trains', 'trams', 'narrowgauge', 'maglev',
           'london-underground', 'boats', 'air', 'livery-trains', 'citycars']

FIELD_RE = re.compile(r'^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$')


def parse_blocks(path):
    """Yield (lineno, dict-of-fields) per obj= block in a .dat file."""
    blocks = []
    cur = None
    with open(path, encoding='utf-8', errors='replace') as f:
        for lineno, line in enumerate(f, 1):
            line = line.split('#', 1)[0].strip()
            m = FIELD_RE.match(line) if line else None
            if not m:
                continue
            key, val = m.group(1).lower(), m.group(2).strip()
            if key == 'obj':
                cur = {'_obj': val.lower(), '_line': lineno}
                blocks.append(cur)
            elif cur is not None:
                cur[key] = val
    return blocks


def as_list(val):
    if val is None:
        return None
    return [v.strip() for v in val.split(',')]


def num_list(val):
    out = []
    for v in as_list(val) or []:
        try:
            out.append(float(v))
        except ValueError:
            out.append(None)
    return out


def main():
    vehicles = defaultdict(list)   # folder -> list of (relpath, block)
    for folder in FOLDERS:
        for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, folder)):
            for fn in filenames:
                if not fn.endswith('.dat'):
                    continue
                p = os.path.join(dirpath, fn)
                rel = os.path.relpath(p, ROOT).replace('\\', '/')
                for b in parse_blocks(p):
                    if b.get('_obj') == 'vehicle':
                        vehicles[folder].append((rel, b))

    # ---- load target csvs
    def load_targets(path):
        d = {}
        with open(path, encoding='utf-8') as f:
            for r in csv.DictReader(f):
                d[(r['dat_file'].replace('\\', '/'), r['base_name'],
                   r.get('field', 'aux_fuel_per_hour'))] = r
        return d

    land = load_targets(os.path.join(ROOT, 'ai/fuel/auxiliary-rates-land-targets.csv'))
    wa = load_targets(os.path.join(ROOT, 'ai/fuel/auxiliary-rates-water-air-targets.csv'))

    live_folders = ['bus', 'trains', 'trams', 'narrowgauge', 'maglev',
                    'london-underground']
    wa_folders = ['boats', 'air']

    def check_aux(targets, folders, label):
        seen = set()
        mismatch = []
        for folder in folders:
            for rel, b in vehicles[folder]:
                name = b.get('name', '')
                aux = b.get('aux_fuel_per_hour')
                key = (rel, name, 'aux_fuel_per_hour')
                # targets are one row per object (not per mode) for water/air;
                # land rows may repeat per field
                if key in targets:
                    seen.add(key)
                    want = targets[key]['value']
                    have = aux
                    if have is None:
                        mismatch.append((rel, name, 'MISSING', want))
                    else:
                        # compare all mode entries to the single target value
                        vals = num_list(have)
                        try:
                            w = float(want)
                        except ValueError:
                            w = None
                        if w is not None and any(v != w for v in vals):
                            mismatch.append((rel, name, have, want))
        missing_rows = [k for k in targets if k not in seen]
        print(f'== {label}: target rows {len(targets)}, matched in dat {len(seen)}, '
              f'value mismatches {len(mismatch)}, target rows not found as blocks '
              f'{len(missing_rows)}')
        for m in mismatch[:25]:
            print('   MISMATCH', m)
        for k in missing_rows[:25]:
            print('   NO-BLOCK', k)
        return mismatch, missing_rows

    check_aux(land, live_folders, 'LAND aux (targets vs dat)')
    check_aux(wa, wa_folders, 'WATER-AIR aux (targets vs dat)')

    # ---- coverage: which vehicle blocks SHOULD carry aux, do they?
    print('\n== aux coverage by folder (powered vehicle blocks) ==')
    for folder in FOLDERS:
        if folder == 'livery-trains':
            continue
        n = n_aux = n_nofuel = 0
        for rel, b in vehicles[folder]:
            n += 1
            et = (as_list(b.get('engine_type')) or [''])
            power = num_list(b.get('power')) or []
            powered = any(e not in ('', '0', 'none') for e in et) or \
                any(p and p > 0 for p in power)
            if b.get('aux_fuel_per_hour') is not None:
                n_aux += 1
            if powered and b.get('aux_fuel_per_hour') is None:
                n_nofuel += 1
                print(f'   POWERED-NO-AUX {rel}: {b.get("name","")} engine={et}')
        print(f'   [{folder}] blocks={n} with_aux={n_aux} powered_without_aux={n_nofuel}')

    # ---- regen inventory
    print('\n== regen inventory ==')
    regen_vals = Counter()
    regen35 = []
    elec_post90_zero = []
    for folder in FOLDERS:
        if folder == 'livery-trains':
            continue
        for rel, b in vehicles[folder]:
            rv = num_list(b.get('regen_braking_percent'))
            if rv is None:
                print(f'   NO-REGEN-FIELD {rel}: {b.get("name","")}')
                continue
            for v in rv:
                regen_vals[v] += 1
            et = [e.lower() for e in (as_list(b.get('engine_type')) or [])]
            try:
                intro = int(float(b.get('intro_year', 0)))
            except ValueError:
                intro = 0
            power = num_list(b.get('power')) or []
            electric = any(e in ('electric', 'battery', 'maglev', 'unknown') for e in et)
            if any(v == 35 for v in rv):
                regen35.append((rel, b.get('name', ''), ','.join(et), intro))
            if electric and intro >= 1990 and all((v or 0) == 0 for v in rv) \
                    and folder in ('bus', 'trains', 'trams', 'london-underground',
                                   'maglev', 'narrowgauge'):
                elec_post90_zero.append((rel, b.get('name', ''), ','.join(et), intro,
                                          ','.join(str(p) for p in power)))
    print('   regen value histogram (per mode):', dict(regen_vals))
    print(f'   modes set to 35: {len(regen35)} blocks')
    for t in regen35:
        print('   R35', t)
    print(f'   electric/battery/maglev intro>=1990 with regen=0 '
          f'(candidates to verify): {len(elec_post90_zero)}')
    for t in elec_post90_zero:
        print('   CAND', t)


if __name__ == '__main__':
    main()
