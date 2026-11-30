# -*- coding: utf-8 -*-
"""Build the wear-pass `.dat` targets from the maintenance-and-wear research.

The research record is `wear-synthesis.md`, `wear-proposals.csv`, the area reports and the
`wear-rows-*.csv` registers in this folder. This script maps each compiled vehicle section to a
class, applies the policy in the handoff (`ai/temp/handoff.md`, "The policy to apply"), and writes
one row per object and field for `dat_pass.py`.

The wear-ceiling field (`max_running_cost`) is not written here: its per-class multiples are the
subject of `wear-ramp-research.md` and are applied by the separate ramp step.

Usage:
    py -3 New/ai/cost-balancing/build_wear_targets.py
    py -3 New/ai/cost-balancing/build_wear_targets.py --out ai/temp/wear-targets.csv
"""
from __future__ import annotations

import argparse
import csv
import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

from dat_pass import DatFile, NEW

# The compiled vehicle folders from New/Makefile.
FOLDERS = ['air', 'air/air192', 'air/air256', 'boats', 'boats/boats192', 'boats/boats224',
           'boats/holds', 'bus', 'london-underground', 'maglev', 'narrowgauge', 'trains', 'trams']

# The time-model factor: real active year 5,843.84 h / game year 76.8 h.
KM_FACTOR = 76.0917

# Flat availability policy. The measured anchors and the analogue choices are in
# wear-report-availability.md §6 and the handoff §3.
AVAILABILITY = {
    'steam': 86,       # SECR 92.8 and LB&SCR 80.0, mean
    'diesel': 85,      # Class 22 85, Class 66 95, Class 17 60
    'mu': 88,          # LU C69/C77 87.7
    'carriage': 88,    # analogue: multiple unit; no carriage figure exists
    'wagon': 88,       # analogue: multiple unit; no wagon figure exists
    'tram': 90,        # analogue: bus; no tram figure exists
    'bus': 90,         # Leyland PD2/PD3 spare ratio 10% or less
    'coach': 90,       # bus analogue
    'lorry': 90,       # bus analogue
    'van': 90,         # bus analogue
    'trailer': 90,     # road analogue
    'ship': 98,        # 2020 Bulkers 96.6-98.3
    'ship-sail': 98,   # ship analogue
    'aircraft': 98,    # A380 98.5
}

# Replenishment dwell by class, in seconds. Sources: wear-report-replenishment.md and
# wear-report-bunkering.md; the field values are the range-stop top-ups, not full bunkers.
REPLENISH_RAIL = {'steam': 5400, 'diesel': 1500, 'mu': 600, 'tram': 0,
                  'carriage': 0, 'wagon': 0, 'trailer': 0}
REPLENISH_ROAD = {'bus': 180, 'coach': 240, 'lorry': 300, 'van': 90, 'trailer': 300}

# Aircraft subclasses. Each entry is (regex on the .dat path, subclass, months, takeoffs,
# replenishment seconds, status). The measured and estimated cycle values are from the handoff
# and wear-rows-aircraft-cycles.csv; unlisted jet types are marked `analogue` because the
# research register does not cover them.
AIRCRAFT = [
    (r'airbus-a31[89]|airbus-a32[01]', 'a320', 20, 4500, 2100, 'measured'),
    (r'atr-4[27]|atr-72', 'atr', 0, 36000, 1800, 'measured'),
    (r'boeing-737-(100|200)', 'b737-200', 0, 37500, 2100, 'measured'),
    (r'boeing-737-(300|400|500)', 'b737-classic', 15, 4000, 2100, 'measured'),
    (r'boeing-737-(600|700|800|900)|boeing-737-max', 'b737ng', 24, 3000, 2100, 'measured'),
    (r'dh-comet-1', 'comet1', 0, 1000, 2100, 'measured'),
    (r'dh-comet-4', 'comet4', 0, 2000, 2100, 'measured'),
    (r'bac-1-11', 'one-eleven', 0, 3500, 2100, 'measured'),
    (r'hs-trident', 'trident', 0, 3500, 2100, 'measured'),
    (r'sud-aviation', 'caravelle', 0, 3500, 2100, 'measured'),
    (r'convair-cv', 'convair', 0, 3500, 2100, 'measured'),
    (r'bae-146', 'bae146', 0, 3500, 2100, 'measured'),
    (r'bae-atp', 'atp', 0, 3500, 1800, 'measured'),
    (r'embraer|erj-145', 'embraer', 0, 3500, 2100, 'measured'),
    (r'bristol-britannia', 'britannia', 0, 25000, 1800, 'measured'),
    (r'vickers-vanguard', 'vanguard', 0, 25000, 1800, 'measured'),
    (r'fokker-f(27|50)', 'fokker', 0, 36000, 1800, 'measured'),
    (r'lockheed-electra-l188', 'electra', 0, 36000, 1800, 'analogue'),
    (r'vickers-vc2-viscount|bristol-type-170', 'turboprop', 0, 36000, 1800, 'analogue'),
    # Piston airliners: no cycle trigger, full turnaround.
    (r'douglas-dc-?6|douglas-dc-?7|douglas-dc7c|lockheed-l1649', 'large-piston', 0, 0, 3600, 'measured'),
    (r'douglas-(dc-2|dc-3|c54|dc-4)|lockheed-l049|lockheed-l10|lockheed-10-electra', 'piston', 0, 0, 2400, 'measured'),
    (r'boeing-377', 'large-piston', 0, 0, 3600, 'analogue'),
    (r'boeing-247|boeing-307|airspeed-ambassador', 'piston', 0, 0, 2400, 'measured'),
    # Pre-1945 and light types: no cycle trigger, short turn.
    (r'aero-commander|beechcraft|king-air|fairchild-metro|dornier-do-228|dhc3-otter|'
     r'twin-otter', 'light', 0, 0, 900, 'measured'),
    (r'dragon-rapide|ford-trimotor|handley-page|junkers|ju-52|lockheed-vega|lockheed-orion|'
     r'MailMonoPlane|vickers-vc1b-viking|dh-91-albatross|zeppelin', 'pre-1945', 0, 0, 900,
     'measured'),
    # Jet and wide-body types absent from the research register: early-jet C-check analogue.
    (r'boeing-747|boeing-787|lockheed-tristar', 'widebody', 0, 3500, 6300, 'analogue'),
    (r'boeing-707|boeing-727|douglas-dc-8|vickers-vc-10|vickers-super-vc10|'
     r'aerospatiale-bac-concorde', 'jet', 0, 3500, 2100, 'analogue'),
]

# Ship subclasses: (regex on the .dat path, subclass, replenishment seconds, status).
SHIPS = [
    (r'boats/holds/', 'hold', 0, 'excluded'),
    (r'clyde-puffer', 'coal-puffer', 900, 'measured'),
    (r'clyde-cargo-steamer|handysize|btc-lord-warden|po-super-european-freight|'
     r'po-super-european-mixed|diesel-barge|diesel-light-barge|diesel-narrowboat|'
     r'semi-diesel-narrowboat|steam-narrowboat|steam-barge-tug|towpath-tractor|'
     r'bantam-pusher|tug-barges', 'cargo', 1800, 'measured'),
    (r'channel-paddle-steamer|channel-screw-steamship|ps-|tss-|rms-|clan-line-steamer|'
     r'sr-isle-of-thanet|ss-great-|sr-invicta|clyde-steamer|secr-queen|wooden-paddle-steamer|'
     r'wooden-river-steamer|iron-river-steamer|steel-river-steamer|large-steel-river-steamer|'
     r'iron-paddle-steamer', 'passenger-steam', 2700, 'measured'),
    (r'mersey-ferry|loch|mv-lochfyne|mv-balmoral|tyne-ferry|island|po-pride|po-spirit|'
     r'sealink-horsa|tt-european', 'ferry', 900, 'measured'),
    (r'hsc-|hover|hydrocat|incat|hss-1500|mdv-1200|ap1-88|bht-|sr-n4-|sr-n6-', 'fast', 600, 'measured'),
    (r'river-runner|thamesline-riverbus', 'inland', 900, 'analogue'),
    (r'sail|brig|schooner|smack|ketch|yawl|cutter|barge|sloop|windjammer|clipper|'
     r'frigate|dogger|fifie|keel|wherry|packet|norfolk|thames', 'sail', 0, 'measured'),
]

HORSE_RE = re.compile(r'horse|hackney|clydesdale|shire|freisian|friesian|pony|cleveland|'
                      r'yorkshire|pack-horse|pack horse|dray|carthorse', re.I)
HUMAN_RE = re.compile(r'bicycle|post-boy|post boy|livestock.driver|skiff|wherry|handcart|'
                      r'barrow|porter', re.I)
WAGON_RE = re.compile(r'wagon|brake ?van|brakevan|plank|mineral|gondola|hop(per|e)|lowmac|'
                      r'conflat|bolster|cattle|sheep|box van|goods van|tank wagon|petrol|cement|'
                      r'silo|timber|grampus|seal|herring|catfish|\d+-ton|\d+ ton|four plank|'
                      r'five plank|six plank|seven plank|three plank|single plank|double plank|'
                      r'tar van|brake end|gunpowder|acid|van s|livestock', re.I)


@dataclass
class Veh:
    dat_file: str
    name: str
    obj: str
    fields: dict[str, list[str]]
    cls: str = ''
    subclass: str = ''
    status: str = ''
    old_distance: str = ''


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
                if name:
                    out.append(Veh(rel, name, sec.obj.strip().lower(), fields))
    return out


def first(v: Veh, key: str) -> str:
    return (v.fields.get(key) or [''])[0]


def head_fields(rel: str) -> dict[str, dict[str, list[str]]]:
    """Return the HEAD version's sections by name, for the pre-pass distance trigger.

    The distance conversion is not idempotent. Reading the committed value keeps a second run of
    this script from dividing an already converted distance again.
    """
    try:
        proc = subprocess.run(['git', 'show', f'HEAD:{rel}'], cwd=str(NEW),
                              capture_output=True, text=True, encoding='utf-8',
                              errors='surrogateescape')
    except OSError:
        return {}
    if proc.returncode != 0:
        return {}
    lines = proc.stdout.splitlines()
    ranges: list[tuple[int, int]] = []
    start = 0
    obj_seen = False
    for i, line in enumerate(lines):
        if re.match(r'^[ \t]*-{3,}[ \t]*$', line):
            ranges.append((start, i))
            start = i + 1
            obj_seen = False
        elif re.match(r'^[ \t]*obj[ \t]*=', line, re.I):
            if obj_seen:
                ranges.append((start, i))
                start = i
            obj_seen = True
    ranges.append((start, len(lines)))
    out: dict[str, dict[str, list[str]]] = {}
    for a, b in ranges:
        fields: dict[str, list[str]] = {}
        for line in lines[a:b]:
            m = re.match(r'^[ \t]*([A-Za-z0-9_\[\]]+)[ \t]*=[ \t]*(.*?)[ \t]*(?:#.*)?$', line)
            if m:
                fields.setdefault(m.group(1).lower(), []).append(m.group(2).strip())
        if (fields.get('obj') or [''])[0].lower() == 'vehicle':
            name = (fields.get('name') or [''])[0]
            if name:
                out[name] = fields
    return out


def attach_old_distances(vehs: list[Veh]) -> None:
    cache: dict[str, dict[str, dict[str, list[str]]]] = {}
    for v in vehs:
        if v.dat_file not in cache:
            cache[v.dat_file] = head_fields(v.dat_file)
        head = cache[v.dat_file].get(v.name)
        if head is not None:
            v.old_distance = (head.get('max_distance_between_overhauls') or [''])[0]
        else:
            # A section added after the last commit: the working-tree value may already have
            # been converted by this pass, so reverse it once before converting again.
            current = first(v, 'max_distance_between_overhauls')
            v.old_distance = current
            if current:
                try:
                    v.old_distance = str(int(round(float(current) * KM_FACTOR)))
                except ValueError:
                    pass
                v.status = (v.status + ' head-missing').strip()


def classify(v: Veh) -> None:
    wt = first(v, 'waytype').lower()
    et = first(v, 'engine_type').lower()
    fr = first(v, 'freight')
    low = (v.name + ' ' + v.dat_file).lower()
    passenger = fr in ('Passagiere', 'Post')

    if v.dat_file.startswith('boats/holds/'):
        v.cls, v.subclass, v.status = 'hold', 'hold', 'excluded'
        return

    if et == 'bio':
        if HORSE_RE.search(low) and not HUMAN_RE.search(low):
            v.cls, v.subclass = 'horse-animal', 'horse'
        else:
            v.cls, v.subclass = 'human', 'human'
        return

    if wt == 'air':
        v.cls = 'aircraft'
        for pat, sub, months, takeoffs, replenish, status in AIRCRAFT:
            if re.search(pat, v.dat_file, re.I):
                v.subclass = sub
                v.fields['__months'] = [str(months)]
                v.fields['__takeoffs'] = [str(takeoffs)]
                v.fields['__replenish'] = [str(replenish)]
                v.status = status
                return
        v.subclass, v.status = 'unknown', 'unmatched'
        return

    if wt == 'water':
        v.cls = 'ship-sail' if et == 'sail' else 'ship'
        for pat, sub, replenish, status in SHIPS:
            if re.search(pat, v.dat_file, re.I):
                v.subclass, v.status = sub, status
                v.fields['__replenish'] = [str(replenish)]
                if sub == 'sail':
                    v.cls = 'ship-sail'
                return
        v.subclass, v.status = 'cargo', 'analogue'
        v.fields['__replenish'] = ['1800']
        return

    if wt == 'road':
        if et == 'bio':
            if HORSE_RE.search(low) and not HUMAN_RE.search(low):
                v.cls, v.subclass = 'horse-animal', 'horse'
            else:
                v.cls, v.subclass = 'human', 'human'
            return
        if not et:
            v.cls, v.subclass = 'trailer', 'trailer'
            return
        if passenger:
            v.cls, v.subclass = ('coach' if 'coach' in low else 'bus'), 'road-passenger'
        elif re.search(r'\bvan\b|van-|-van', low):
            v.cls, v.subclass = 'van', 'van'
        else:
            v.cls, v.subclass = 'lorry', 'lorry'
        return

    if wt in ('track', 'narrowgauge_track', 'tram_track', 'maglev_track'):
        if et == 'bio':
            if HORSE_RE.search(low) and not HUMAN_RE.search(low):
                v.cls, v.subclass = 'horse-animal', 'horse'
            else:
                v.cls, v.subclass = 'human', 'human'
            return
        if wt == 'tram_track':
            v.cls, v.subclass = (('tram', 'tram') if et else ('trailer', 'tram-trailer'))
            return
        if wt == 'maglev_track':
            v.cls, v.subclass = 'mu', 'maglev'
            return
        if et in ('diesel', 'electric', 'petrol', 'hydrogene', 'battery'):
            if passenger and fr != 'None':
                v.cls, v.subclass = 'mu', 'mu'
            else:
                v.cls, v.subclass = 'diesel', 'loco'
            return
        if et == 'steam':
            v.cls, v.subclass = 'steam', 'loco'
            return
        if not et:
            v.cls = 'carriage' if passenger else 'wagon'
            v.subclass = 'carriage' if passenger else 'wagon'
            return
        v.cls, v.subclass = 'wagon', 'wagon'
        return

    v.cls, v.subclass, v.status = 'other', 'other', 'unmatched'


def replenish_seconds(v: Veh) -> int | None:
    wt = first(v, 'waytype').lower()
    et = first(v, 'engine_type').lower()
    if v.cls == 'hold' or v.cls == 'human':
        return None
    if v.cls == 'aircraft':
        val = first(v, '__replenish')
        return int(val) if val else None
    if v.cls in ('ship', 'ship-sail'):
        val = first(v, '__replenish')
        return int(val) if val else None
    if v.cls == 'horse-animal':
        return 32400 if 'boat-horse' in v.dat_file else 5400
    if v.cls in REPLENISH_ROAD:
        return REPLENISH_ROAD[v.cls]
    if wt == 'narrowgauge_track':
        if v.cls == 'steam':
            return 1200
        if v.cls == 'diesel':
            return 480
    if v.cls == 'mu':
        return 0 if et == 'electric' else 600
    if v.cls == 'diesel':
        return 0 if et == 'electric' else 1500
    return REPLENISH_RAIL.get(v.cls)


def rows_for(v: Veh) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    dist = first(v, 'max_distance_between_overhauls')
    months = first(v, 'max_months_between_overhauls')
    takeoffs = first(v, 'max_takeoffs')
    rng = first(v, 'range')

    def add(field_name: str, value, status: str, source: str) -> None:
        # The availability values produced by this pass are withdrawn: they were fleet counts,
        # spare ratios and analogues, not active-service time budgets. See evidence-standards.md.
        if field_name in ('starting_availability', 'minimum_availability',
                          'availability_decay_start_km'):
            status = 'withdrawn'
        out.append({
            'dat_file': v.dat_file, 'base_name': v.name, 'obj': v.obj,
            'field': field_name, 'value': str(value), 'sheet': f'wear-{v.cls}',
            'source': source, 'status': status,
        })

    # 1. Distance trigger: historical km / 76.0917. Horses lose the distance trigger.
    dist = v.old_distance or dist
    if dist:
        try:
            old = float(dist)
        except ValueError:
            old = 0
        if old > 0:
            if v.cls == 'horse-animal':
                add('max_distance_between_overhauls', 0, 'policy',
                    'horse replacement is a 84-month calendar event')
            else:
                new = max(1, int(round(old / KM_FACTOR)))
                add('max_distance_between_overhauls', new, 'converted',
                    f'{int(old)} / 76.0917 (time-model factor)')
    if v.cls == 'horse-animal':
        add('max_months_between_overhauls', 84, 'measured',
            'seven-year working life; handoff §1; wear-synthesis "Bio vehicles"')
    elif v.cls == 'aircraft':
        m = first(v, '__months')
        if m and m != '0':
            add('max_months_between_overhauls', m, v.status,
                'calendar limb of the C-check; handoff §1')
        t = first(v, '__takeoffs')
        if t and t != '0':
            add('max_takeoffs', t, v.status,
                'wear-rows-aircraft-cycles.csv and handoff §1')

    # 2. Availability: flat, minimum equals starting. Holds, horses and human-powered
    # vehicles are outside the measured class policy and keep the engine default.
    if v.cls in AVAILABILITY:
        pct = AVAILABILITY[v.cls]
        add('starting_availability', pct, 'policy', 'wear-proposals.csv; handoff §3')
        add('minimum_availability', pct, 'policy',
            'flat policy: minimum equals starting (handoff §3)')
        # The decay start is irrelevant once the minimum equals the starting value; clear the
        # nine unsourced non-zero values so no stale decay start remains.
        if first(v, 'availability_decay_start_km') not in ('', '0'):
            add('availability_decay_start_km', 0, 'policy',
                'flat policy; clears the unsourced pre-existing decay start')

    # 3. Replenishment: only vehicles with a range need the dwell.
    if rng:
        try:
            has_range = float(rng) > 0
        except ValueError:
            has_range = False
        if has_range:
            if v.cls == 'human':
                # "The other human-powered bio vehicles have no fuel event; where they have a
                # range, the horse rest value applies" (wear-report-replenishment.md §6).
                add('replenishment_seconds', 5400, 'analogue',
                    'human-powered vehicle with a range; horse rest analogue')
            else:
                secs = replenish_seconds(v)
                if secs is not None:
                    add('replenishment_seconds', secs, v.status or 'policy',
                        'wear-report-replenishment.md; wear-report-bunkering.md')
    return out


def building_targets() -> list[dict[str, str]]:
    """Set replenish_enable on the airport buildings (handoff §4)."""
    names = [
        ('stations/airport.dat', 'BasicApron'),
        ('stations/airport.dat', 'JetwayApron'),
        ('stations/1950s-terminal-building.dat', '1950sTerminalBuildingEntrance'),
        ('stations/1950s-terminal-building.dat', '1950sTerminalBuilding'),
        ('stations/deco-terminal.dat', 'DecoTerminalBuildingEntrance'),
        ('stations/deco-terminal.dat', 'DecoTerminalBuildingTower'),
        ('stations/modern-terminal-building.dat', 'TerminalModernBuildingEntrance'),
        ('stations/modern-terminal-building.dat', 'TerminalModernBuilding'),
    ]
    return [{
        'dat_file': f, 'base_name': n, 'obj': 'building', 'field': 'replenish_enable',
        'value': '1', 'sheet': 'wear-buildings', 'source': 'airport replenishment facility',
        'status': 'policy',
    } for f, n in names]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path,
                    default=Path(__file__).resolve().parent / 'wear-dat-targets.csv')
    ap.add_argument('--distance-from-head', action=argparse.BooleanOptionalAction, default=True,
                    help='read the historical distance from the committed HEAD version (default: '
                         'on, so a second run does not divide an already converted value)')
    args = ap.parse_args()

    vehs = sections()
    for v in vehs:
        classify(v)
    if args.distance_from_head:
        attach_old_distances(vehs)
    rows = []
    for v in vehs:
        rows.extend(rows_for(v))
    rows.extend(building_targets())

    with args.out.open('w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['dat_file', 'base_name', 'obj', 'field', 'value',
                                           'sheet', 'source', 'status'])
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    print(f'sections={len(vehs)} rows={len(rows)} files={len({r["dat_file"] for r in rows})}')
    print('classes:')
    for k, n in Counter(v.cls for v in vehs).most_common():
        print(f'  {k}: {n}')
    print('fields:')
    for k, n in Counter(r['field'] for r in rows).most_common():
        print(f'  {k}: {n}')
    print('statuses:')
    for k, n in Counter(r['status'] for r in rows).most_common():
        print(f'  {k}: {n}')
    unmatched = [v for v in vehs if v.status == 'unmatched']
    if unmatched:
        print(f'unmatched={len(unmatched)}')
        for v in unmatched[:30]:
            print(f'  {v.dat_file} {v.name} waytype={first(v, "waytype")} et={first(v, "engine_type")}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
