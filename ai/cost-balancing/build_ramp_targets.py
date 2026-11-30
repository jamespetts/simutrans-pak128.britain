# -*- coding: utf-8 -*-
"""Apply the wear-ramp multiples to the vehicle `.dat` files.

The evidence is `wear-ramp-research.md` and `wear-ramp-multiples.csv`. For each vehicle the script
writes:

    runningcost     = round(old_runningcost x 2 / (1 + M))
    max_running_cost = round(old_runningcost x 2 x M / (1 + M))

so that the life-average charge under the engine's cubic smoothstep, `(runningcost +
max_running_cost) / 2`, stays at the calibrated per-kilometre charge and the end-of-cycle charge is
M times the base. Values below 5 are left flat (`max_running_cost = runningcost`) because the
integer resolution cannot represent a small multiple without changing the average by more than a
few per cent; the report records the same limit.

Usage:
    py -3 New/ai/cost-balancing/build_ramp_targets.py
    py -3 New/ai/cost-balancing/build_ramp_targets.py --write
"""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

from build_wear_targets import Veh, classify, first, head_fields, sections

HERE = Path(__file__).resolve().parent


def point(value: str) -> float | None:
    try:
        return float(str(value).strip())
    except (TypeError, ValueError):
        return None


def year(v: Veh) -> int:
    raw = first(v, 'intro_year')
    try:
        return int(float(raw))
    except (TypeError, ValueError):
        return 1900


def load_vehicle_overrides() -> dict[str, float]:
    """Read the per-vehicle rows from wear-ramp-multiples.csv.

    The CSV names one object, or a `file: name, name, name` list. The list form is expanded here.
    """
    out: dict[str, float] = {}
    path = HERE / 'wear-ramp-multiples.csv'
    with path.open('r', encoding='utf-8-sig', newline='') as fh:
        for row in csv.DictReader(fh):
            if (row.get('scope') or '').strip() != 'vehicle':
                continue
            m = point(row.get('multiple_point'))
            if m is None:
                continue
            raw = (row.get('vehicle') or '').strip()
            names = []
            if ':' in raw and ',' in raw:
                names = [n.strip() for n in raw.split(':', 1)[1].split(',') if n.strip()]
            else:
                names = [raw]
            for name in names:
                out[name] = m
    return out


def class_multiple(v: Veh) -> tuple[float, str]:
    """Return the class multiple and the class/subclass label it came from."""
    cls = v.cls
    intro = year(v)
    low = (v.name + ' ' + v.dat_file).lower()

    if cls == 'steam':
        return 1.26, 'rail-steam-loco (class point)'
    if cls == 'diesel':
        if first(v, 'engine_type').lower() == 'electric':
            return 1.15, 'rail-electric-loco'
        if intro < 1960:
            return 1.22, 'rail-diesel-loco pre-1960'
        if intro < 1990:
            return 1.23, 'rail-diesel-loco 1960-1990'
        return 1.15, 'rail-diesel-loco modern'
    if cls == 'mu':
        if intro < 1960:
            return 1.22, 'rail-mu first generation'
        if intro < 2000:
            return 1.17, 'rail-mu BR era'
        return 1.13, 'rail-mu modern'
    if cls == 'carriage':
        if intro < 1900:
            return 1.19, 'rail-carriage Victorian'
        if intro < 1923:
            return 1.16, 'rail-carriage Edwardian'
        if intro < 1948:
            return 1.09, 'rail-carriage grouping'
        if intro < 1975:
            return 1.05, 'rail-carriage Mk 1 and Mk 2'
        if intro < 1990:
            return 1.09, 'rail-carriage Mk 3 and later'
        return 1.04, 'rail-carriage modern'
    if cls == 'wagon':
        if intro < 1920:
            return 1.16, 'rail-wagon wooden'
        if intro < 1965:
            return 1.13, 'rail-wagon steel'
        if re.search(r'hop(per|e)|haa|coal', low):
            return 1.11, 'rail-wagon hopper'
        return 1.09, 'rail-wagon container and flat'
    if cls == 'tram':
        if intro < 1900:
            return 1.04, 'tram horse'
        if intro < 1990:
            return 1.05, 'tram early electric'
        return 1.20, 'tram modern light rail'
    if cls == 'bus':
        if intro < 1945:
            return 1.04, 'bus early petrol'
        if intro < 1990:
            return 1.09, 'bus diesel'
        return 1.18, 'bus modern'
    if cls == 'coach':
        return 1.13, 'coach'
    if cls == 'lorry':
        return (1.17 if re.search(r'artic|semi|tractor', low) else 1.15), 'lorry'
    if cls == 'van':
        return 1.13, 'van'
    if cls == 'trailer':
        if first(v, 'waytype').lower() == 'tram_track':
            return (1.04 if intro < 1900 else 1.05), 'tram trailer'
        return 1.19, 'horse-drawn trailer and cart'
    if cls == 'ship-sail':
        return 1.10, 'ship sailing vessel'
    if cls == 'ship':
        sub = v.subclass
        if sub == 'fast':
            return 1.09, 'ship fast craft and hovercraft'
        if sub == 'ferry':
            return 1.10, 'ship diesel ferry'
        if sub == 'coal-puffer':
            return 1.13, 'ship coastal steamer'
        if sub == 'inland':
            return 1.08, 'ship motor ship'
        if sub == 'passenger-steam':
            if re.search(r'tss-|rms-|clan-line|ss-great|sr-isle', low):
                return 1.10, 'ship deep-sea steamer'
            return 1.13, 'ship coastal steamer'
        if sub == 'cargo':
            if re.search(r'tss-|rms-|clan-line|ss-great|handysize|btc-lord', low):
                return 1.10, 'ship deep-sea steamer'
            return 1.13, 'ship coastal steamer'
        if first(v, 'engine_type').lower() == 'steam':
            return 1.10, 'ship deep-sea steamer'
        return 1.08, 'ship motor ship'
    if cls == 'aircraft':
        sub = v.subclass
        if sub == 'widebody':
            return 1.36, 'aircraft wide-body jet'
        if sub in ('a320', 'b737-200', 'b737-classic', 'b737ng', 'comet1', 'comet4',
                   'one-eleven', 'trident', 'caravelle', 'convair', 'bae146', 'embraer', 'jet'):
            return 1.23, 'aircraft narrow-body jet'
        if sub in ('atr', 'atp', 'britannia', 'vanguard', 'fokker', 'electra', 'turboprop'):
            return 1.19, 'aircraft turboprop'
        if sub in ('large-piston', 'piston'):
            return 1.17, 'aircraft piston airliner'
        return 1.12, 'aircraft pre-1945 and light'
    if cls == 'horse-animal':
        return 1.0, 'horse'
    return 1.0, 'no class row'


def ramp_value(old: int, m: float) -> tuple[int, int]:
    """Return (new runningcost, max_running_cost) preserving the life average."""
    if old <= 0:
        return 0, 0
    if old < 5:
        # Integer resolution cannot express the small multiple; a flat charge is closer to the
        # measured average than any available pair.
        return old, old
    avg_factor = 2.0 / (1.0 + m)
    new = max(1, int(old * avg_factor + 0.5))
    ceiling = max(new, int(old * avg_factor * m + 0.5))
    return new, ceiling


def original_runningcost(v: Veh, cache: dict[str, dict]) -> int:
    """The calibrated `runningcost` from HEAD, so a second run does not re-base it again."""
    if v.dat_file not in cache:
        cache[v.dat_file] = head_fields(v.dat_file)
    head = cache[v.dat_file].get(v.name)
    raw = ''
    if head is not None:
        raw = (head.get('runningcost') or [''])[0]
    if not raw:
        raw = first(v, 'runningcost')
    try:
        return int(float(raw))
    except (TypeError, ValueError):
        return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, default=HERE / 'wear-ramp-dat-targets.csv')
    ap.add_argument('--write', action='store_true', help='write the .dat files through dat_pass')
    args = ap.parse_args()

    overrides = load_vehicle_overrides()
    # The rear units share the class override of their front unit.
    overrides.setdefault('BR-Class43Rear', overrides.get('BR-Class43', 1.04))
    overrides.setdefault('Metrolink-T68A(Rear)', overrides.get('Metrolink-T68A(Front)', 1.20))
    vehs = sections()
    for v in vehs:
        classify(v)

    rows = []
    head_cache: dict[str, dict] = {}
    for v in vehs:
        if v.cls in ('hold', 'human', 'other'):
            continue
        old = original_runningcost(v, head_cache)
        current_max = first(v, 'max_running_cost')
        if old <= 0:
            # Clear a stale non-zero ceiling on a zero-running-cost section: the engine would
            # otherwise charge that ceiling at the overhaul distance.
            if current_max not in ('', '0'):
                rows.append({'dat_file': v.dat_file, 'base_name': v.name, 'obj': v.obj,
                             'field': 'max_running_cost', 'value': '0', 'sheet': 'wear-ramp',
                             'source': 'zero running cost; clears a stale ceiling',
                             'status': 'cleanup'})
            continue
        m = overrides.get(v.name)
        if m is not None:
            label = f'vehicle override {v.name}'
            status = 'vehicle'
        else:
            m, label = class_multiple(v)
            status = 'class'
        new, ceiling = ramp_value(old, m)
        if new != old:
            rows.append({'dat_file': v.dat_file, 'base_name': v.name, 'obj': v.obj,
                         'field': 'runningcost', 'value': str(new), 'sheet': 'wear-ramp',
                         'source': f'{label}: M={m:.2f}, old={old}', 'status': status})
        if current_max != str(ceiling):
            rows.append({'dat_file': v.dat_file, 'base_name': v.name, 'obj': v.obj,
                         'field': 'max_running_cost', 'value': str(ceiling), 'sheet': 'wear-ramp',
                         'source': f'{label}: M={m:.2f}, old={old}', 'status': status})

    with args.out.open('w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['dat_file', 'base_name', 'obj', 'field', 'value',
                                           'sheet', 'source', 'status'])
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    print(f'sections={len(vehs)} rows={len(rows)} files={len({r["dat_file"] for r in rows})}')
    print('status', Counter(r['status'] for r in rows))
    print('multiples', Counter(r['source'].split(': M=')[1].split(',')[0]
                               for r in rows if ': M=' in r['source']))
    if args.write:
        import subprocess
        import sys
        cmd = [sys.executable, str(HERE / 'dat_pass.py'), str(args.out), '--write']
        print('running', ' '.join(cmd))
        return subprocess.call(cmd)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
