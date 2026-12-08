# -*- coding: utf-8 -*-
"""Build the player-vehicle comfort target CSV and its review preview.

This script is a dry-run generator. It reads the live `.dat` files under `New/`,
applies the per-category model approved on 2026-12-08, and writes two outputs:

  * `New/ai/comfort/player-comfort-targets-2026-12-08.csv`
  * `ai/temp/comfort_pass_preview.md`

It never writes to a `.dat` file. The `.dat` files are changed only by a later,
separate run of `New/ai/cost-balancing/dat_pass.py --require-evidence --write`.

Run from the workspace root:

    py -3 New/ai/comfort/build_player_comfort_targets_2026-12-08.py

The engine mechanics and published timetable anchors are recorded in
`New/ai/comfort/player-vehicles.md` and `New/ai/comfort-calibration.md`.
The exact approved category rules are the constants and the `classify()` function
in this script; the four model decisions made while applying them are listed in
the generated preview.
"""
from __future__ import annotations

import csv
import importlib.util
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]  # New/
ROOT = NEW.parent      # workspace root

sys.path.insert(0, str(NEW / 'ai' / 'cost-balancing'))
from dat_pass import DatFile, KEY_RE  # noqa: E402  (same parser as the write pass)

FOLDERS = ('air', 'boats', 'bus', 'london-underground', 'maglev',
           'narrowgauge', 'trains', 'trams')

# (points, seconds) breakpoints. `settings_t::cache_comfort_tables()` in
# `dataobj/settings.cc` builds the same integer table; `vehicle_desc.cc:881-882`
# converts seconds to uint16 tenths with (seconds + 3) / 6.
BREAKPOINTS = ((9, 0), (10, 300), (50, 3600), (125, 9000),
               (165, 21600), (249, 86400))

MAX_MINUTES = 6553  # 65,530 tenths; no row may exceed this
SOURCE = 'New/ai/comfort/player-vehicles.md; New/ai/comfort-calibration.md'
CONVERSION = 'direct: minutes in .dat (makeobj writes uint16 tenths)'
APPROVED_BY = 'user direction 2026-12-08'
APPROVED_DATE = '2026-12-08'

# Exact three comfort-point data fixes. Each key is (dat_file, name, class).
# The CSV was generated before these fixes, so the old value is asserted.
POINT_FIXES = {
    ('trains/br-196.dat', 'BR-196Rear-first', 3): (142, 120),
    ('trains/gwr-collett-autocoach.dat', 'gwr-collett-autotrailer-rear', 1): (70, 75),
    ('london-underground/met-mv-stock.dat', 'met-mv-stock-rear', 1): (74, 76),
}

# Category id -> (R, C, published timetable anchor). Categories that do not use
# the standard formula have R = C = None.
CATEGORIES = {
    'B1': (3.0, 105, 'A hansom cab hiring in London and a 1930s taxi run across London; 1.75 hours is the longest single hiring (New/ai/comfort/player-vehicles.md)'),
    'B2': (3.0, 150, 'The longest London bus route is about 1 hour 20 minutes; 2.5 hours is the outer limit for an urban or suburban bus (New/ai/comfort/player-vehicles.md)'),
    'B4': (5.7, 660, 'National Express London Victoria to Edinburgh 9 h 40 min and Megabus London to Glasgow 10 h 25 min (New/ai/comfort/player-vehicles.md)'),
    'B5': (None, None, '1837 London to Edinburgh mail 42 h 23 min, worked as legs with a coaching inn; horse line in New/ai/comfort-calibration.md'),
    'B6': (None, None, 'London to Birmingham 11 h 56 min in 1837, one coaching day; horse line in New/ai/comfort-calibration.md'),
    'B5s': (None, None, 'Suburban and regional stagecoach leg, shorter than a through mail; horse line in New/ai/comfort-calibration.md'),
    'T1': (2.0, 105, 'Croydon Tramlink New Addington to Wimbledon about 50 min and the original Metrolink Bury to Altrincham about 1 hour (New/ai/comfort/player-vehicles.md)'),
    'U1': (1.85, 120, 'Central line end to end about 1 h 20 min and a cross-London journey with changes about 1 h 40 min (New/ai/comfort/player-vehicles.md)'),
    'R1': (25.0, 300, 'Liverpool and Manchester 31 miles about 2 hours from 1830 and London and Birmingham 112 miles about 5 hours from 1838 (New/ai/comfort/player-vehicles.md)'),
    'R2': (5.0, 300, 'As R1: an enclosed early carriage was acceptable briefly and endured for a main-line journey (New/ai/comfort/player-vehicles.md)'),
    'R3': (2.3, 210, 'The longest London commuter run about 1 h 30 minutes; 3.5 hours is the outer limit for stock with no lavatory (New/ai/comfort/player-vehicles.md)'),
    'R4': (2.5, 480, 'A regional journey of 4 to 6 hours is normal and 8 hours is the extreme (New/ai/comfort/player-vehicles.md)'),
    'R5': (3.2, 1080, 'Aberdeen to Penzance about 13 hours, the longest domestic through journey; 18 hours covers it with margin (New/ai/comfort/player-vehicles.md)'),
    'R6': (2.5, 180, 'The Welsh Highland about 2 hours; 3 hours is the extreme for a heritage line (New/ai/comfort/player-vehicles.md)'),
    'S4': (None, None, 'A steamship Atlantic crossing took 9 to 11 days; 6,553 minutes is the engine ceiling (New/ai/comfort/player-vehicles.md)'),
    'S3': (3.0, 1080, 'Newcastle to Amsterdam 16 h 45 min and Hull to Rotterdam 11 h 30 min overnight (New/ai/comfort/player-vehicles.md)'),
    'S2': (3.0, 600, 'Clyde and coastal excursions of 2 to 6 hours and Liverpool to Douglas 2 h 45 min (New/ai/comfort/player-vehicles.md)'),
    'S1': (4.0, 360, 'London to Margate by Thames steamer 3 to 4 hours (New/ai/comfort/player-vehicles.md)'),
    'A4': (6.0, 4320, 'An airship Atlantic crossing took days; 72 hours covers a slow crossing (New/ai/comfort/player-vehicles.md)'),
    'A4e': (6.0, 720, 'Early DELAG passenger airship services of a few hours (New/ai/comfort/player-vehicles.md)'),
    'A3': (4.5, 1440, 'London to Singapore about 13 hours and London to Sydney about 22 hours (New/ai/comfort/player-vehicles.md)'),
    'A2': (3.0, 480, 'The longest scheduled narrowbody sector is about 6 hours; 8 hours is the extreme (New/ai/comfort/player-vehicles.md)'),
    'A1': (3.0, 480, 'Imperial Airways stages were 2 to 5 hours and a regional turboprop sector is 1 to 3 hours (New/ai/comfort/player-vehicles.md)'),
    'M1': (2.0, 600, 'A 430 to 525 km/h line covering the length of Britain takes about 4 hours; 10 hours is the extreme (New/ai/comfort/player-vehicles.md)'),
}

# Curated boat families, matched against the lower-case dat file basename.
BOAT_S4 = ('blackwall-frigate', 'brig-holds', 'clipper-holds', 'east-indiaman',
           'ss-great-britain', 'ss-great-western', 'ss-great-eastern')
BOAT_S3 = ('btc-lord-warden', 'hss-1500', 'incat-74m', 'incat-96m', 'incat-112m',
           'mdv-1200', 'sealink-horsa', 'sr-invicta', 'sr-isle-of-thanet',
           'po-pride', 'po-spirit', 'po-super-european-mixed',
           'channel-paddle-steamer', 'channel-screw-steamship', 'secr-queen',
           'sr-n4-mountbatten')
BOAT_S2 = ('ap1-88', 'bht-130', 'sr-n6-winchester', 'fbm-hydrocat', 'hsc-fastcat',
           'hsc-our-lady', 'hsc-wight-ryder', 'island', 'loch', 'superloch',
           'mv-balmoral', 'mv-lochfyne', 'ps-chevalier', 'ps-madge-wildfire',
           'ps-premier', 'ps-waverley2', 'rms-columba', 'tss-king-edward',
           'tss-queen-mary', 'clyde-steamer', 'iron-paddle-steamer',
           'wooden-paddle-steamer', 'schooner-holds', 'packet-barge',
           'unpowered-flyboat')
BOAT_S1 = ('skiff-wherry', 'humber-keel', 'norfolk-wherry', 'market-boat',
           'market-narrowboat', 'ps-comet', 'wooden-river-steamer',
           'iron-river-steamer', 'steel-river-steamer',
           'large-steel-river-steamer', 'mersey-ferry', 'tyne-ferry',
           'thamesline-riverbus', 'river-runner')

# Curated air families, matched against file basename plus object name.
AIR_A4 = ('zeppelin-lz127', 'zeppelin-lz-129')
AIR_A4E = ('zeppelin-lz6', 'zeppelin-lz10')
AIR_A3 = ('aerospatiale-bac-concorde', 'boeing-307', 'boeing-377', 'boeing-707',
          'boeing-747', 'boeing-787', 'bristol-britannia', 'convair-cv880',
          'convair-cv990', 'dh-91-albatross', 'dh-comet', 'douglas-dc-4',
          'douglas-dc-6', 'douglas-dc-7', 'douglas-dc7c', 'douglas-dc-8',
          'lockheed-l049', 'lockheed-l1049', 'lockheed-l1649',
          'lockheed-tristar', 'vickers-vc-10', 'vickers-super-vc10')
AIR_A2 = ('airbus-a318', 'airbus-a319', 'airbus-a320', 'airbus-a321',
          'airspeed-ambassador', 'bac-1-11', 'bae-146', 'boeing-727',
          'boeing-737', 'embraer-e-', 'erj-145', 'hs-trident',
          'lockheed-electra-l188', 'sud-aviation-', 'vickers-vanguard',
          'vickers-vc2-viscount')

# Train rules.
TRAIN_R5_WORDS = ('pullman', 'dining', 'buffet', 'kitchen', 'restaurant',
                  'coronation', 'silver-jubilee', 'super-saloon', 'express',
                  'corridor', 'cor-', '-cor', 'apt', 'pendolino', 'eurostar',
                  'hst')
TRAIN_R5_EXCLUDE = ('sub', 'suburban', 'epb', 'hal', 'bil', 'nol', 'lav-sub')
TRAIN_R5_MU_PREFIX = ('br-180', 'br-220', 'br-221', 'br-222', 'br-251',
                      'br-370', 'br-373', 'br-374', 'br-390', 'br-395',
                      'br-442', 'br-444', 'br-745', 'br-800', 'br-801',
                      'br-802', 'br-803', 'br-805', 'br-807', 'br-810',
                      'gwr-railcar')
TRAIN_R3_WORDS = ('sub', 'epb', 'nol', 'tyneside', 'lor-', 'mersey', 'msj',
                  'non-lav', 'pacer', 'railbus', 'autocoach', 'autotrailer',
                  'push-pull', 'br-139', 'br-141', 'br-142', 'br-143',
                  'br-144', 'br-302', 'br-304', 'br-306', 'br-307', 'br-313',
                  'br-314', 'br-315', 'br-345', 'br-376', 'br-378', 'br-415',
                  'br-455', 'br-456', 'br-483', 'br-485', 'br-501', 'br-506',
                  'br-507', 'br-508', 'br-707', 'br-710', 'br-717', 'br-172-0')

BUS_B1 = ('hansom-cab', 'hackneycarriage', 'austintwelve-taxi-')
BUS_STAGE_OUTSIDE = ('stagecoach', 'stagecoach-georgian', 'stagecoach-besant',
                     'stagecoach-regency')
BUS_STAGE_INSIDE = BUS_STAGE_OUTSIDE + ('mailcoach', 'mailcoach-regency')


@dataclass
class Obj:
    dat_file: str
    name: str
    folder: str
    file_base: str
    intro_year: int | None
    catering_level: int
    indexed: bool
    declared: int
    payload: dict[int, float] = field(default_factory=dict)
    points: dict[int, int] = field(default_factory=dict)  # original, pre-fix
    category: dict[int, str] = field(default_factory=dict)
    c0: dict[int, float] = field(default_factory=dict)
    c: dict[int, int] = field(default_factory=dict)
    t: dict[int, int] = field(default_factory=dict)

    @property
    def key(self) -> tuple[str, str]:
        return (self.dat_file, self.name)

    @property
    def classes(self) -> list[int]:
        return sorted(k for k, v in self.payload.items() if v > 0)

    @property
    def haystack(self) -> str:
        return (self.file_base + ' ' + self.name).lower()

    @property
    def low(self) -> int:
        return min(self.points.values())

    @property
    def high(self) -> int:
        return max(self.points.values())


def seconds_for_points(points: int) -> int:
    """Integer piecewise interpolation of the approved points-to-seconds table."""
    assert 10 <= points <= 249, f'comfort points {points} outside 10..249'
    for (p1, s1), (p2, s2) in zip(BREAKPOINTS, BREAKPOINTS[1:]):
        if p1 <= points <= p2:
            return s1 + (points - p1) * (s2 - s1) // (p2 - p1)
    raise AssertionError(f'no segment for comfort points {points}')


def derived_minutes(points: int) -> float:
    seconds = seconds_for_points(points)
    return ((seconds + 3) // 6) / 10.0


def rounded(value: float) -> int:
    """Round a non-negative minute value half up to a whole minute.

    Half-up tie breaking reproduces the approved worked values, including
    `HackneyCarriage` at 32.5 minutes becoming 33 minutes in the B1 category.
    """
    assert value >= 0, value
    return max(1, int(value + 0.5))


def compute(c0: float, category: str) -> tuple[float, float]:
    """Return the unrounded comfortable and tolerable times in minutes."""
    r, cap, _ = CATEGORIES[category]
    if category == 'B5':
        return c0, min(600, 240 + 4 * c0)
    if category == 'B6':
        return c0, min(720, 360 + 4 * c0)
    if category == 'B5s':
        return c0, min(360, 180 + 4 * c0)
    if category == 'S4':
        return min(max(3 * c0, 360), 2880), 6553
    assert r is not None and cap is not None, category
    c = min(c0, 0.8 * cap)
    t = max(c, min(r * c, cap))
    return c, t


def read_objects() -> dict[tuple[str, str], Obj]:
    objects: dict[tuple[str, str], Obj] = {}
    for folder in FOLDERS:
        for path in sorted((NEW / folder).rglob('*.dat')):
            dat = DatFile.read(path)
            rel = path.relative_to(NEW).as_posix()
            for section in dat.sections:
                if not section.obj or section.obj.strip().lower() != 'vehicle':
                    continue
                kv: dict[str, str] = {}
                for line in section.lines:
                    m = KEY_RE.match(line)
                    if m:
                        # makeobj tabfileobj_t::put() keeps the first value of a repeated key.
                        kv.setdefault(m.group('key').lower(), m.group('value').strip())
                if kv.get('freight', '') != 'Passagiere':
                    continue

                payload: dict[int, float] = {}
                indexed_payload = False
                for key, value in kv.items():
                    if key == 'payload':
                        payload[0] = float(value)
                    elif re.fullmatch(r'payload\[\d+\]', key):
                        indexed_payload = True
                        payload[int(key[8:-1])] = float(value)
                if not any(v > 0 for v in payload.values()):
                    continue

                # makeobj stops the class run at the first missing payload[i].
                if indexed_payload:
                    declared = 0
                    while f'payload[{declared}]' in kv:
                        declared += 1
                else:
                    declared = 1

                points: dict[int, int] = {}
                scalar_comfort = 'comfort' in kv
                indexed_comfort = any(re.fullmatch(r'comfort\[\d+\]', k) for k in kv)
                assert not (scalar_comfort and indexed_comfort), (
                    f'{rel}:{section.name}: mixes scalar and indexed comfort')
                for cls in sorted(k for k, v in payload.items() if v > 0):
                    key = 'comfort' if scalar_comfort else f'comfort[{cls}]'
                    assert key in kv, f'{rel}:{section.name}: missing {key}'
                    value = int(kv[key])
                    assert value != 0, f'{rel}:{section.name}: {key}=0 on a passenger class'
                    points[cls] = value

                intro = kv.get('intro_year', '')
                obj = Obj(
                    dat_file=rel,
                    name=section.name,
                    folder=folder,
                    file_base=path.stem.lower(),
                    intro_year=int(intro) if intro.strip().isdigit() else None,
                    catering_level=int(kv.get('catering_level', '0') or 0),
                    indexed=indexed_payload,
                    declared=declared,
                    payload=payload,
                    points=points,
                )
                assert obj.key not in objects, f'duplicate object {obj.key}'
                objects[obj.key] = obj
    return objects


def load_inventory() -> dict[tuple[str, str], dict[int, dict[str, str]]] | None:
    path = ROOT / 'ai' / 'temp' / 'inv_all_passenger_comfort.csv'
    if not path.exists():
        return None
    inv: dict[tuple[str, str], dict[int, dict[str, str]]] = defaultdict(dict)
    with path.open('r', encoding='utf-8-sig', newline='') as fh:
        for row in csv.DictReader(fh):
            key = (row['dat_file'], row['name'])
            cls = int(row['class_idx'])
            assert cls not in inv[key], f'duplicate inventory row {key} class {cls}'
            inv[key][cls] = row
    return inv


def has_r5_keyword(hay: str) -> bool:
    """Match the R5 word list without treating `non-cor` as corridor stock."""
    for token in TRAIN_R5_WORDS:
        for match in re.finditer(re.escape(token), hay):
            prefix = hay[max(0, match.start() - 4):match.start()]
            if prefix.endswith('non-') or prefix.endswith('non'):
                continue
            return True
    return False


def classify(obj: Obj) -> dict[int, str]:
    """Assign one category per passenger class of one object."""
    hay = obj.haystack
    name = obj.name.lower()
    result: dict[int, str] = {}
    assigned: str | None = None

    if obj.folder == 'trams':
        assigned = 'T1'
    elif obj.folder == 'london-underground':
        assigned = 'U1'
    elif obj.folder == 'maglev':
        assigned = 'M1'
    elif obj.folder == 'narrowgauge':
        assigned = 'R6'
    elif obj.folder == 'bus':
        assigned = None
        for cls in obj.classes:
            if any(t in name for t in BUS_B1):
                result[cls] = 'B1'
            elif 'short-stagecoach' in name and cls == 2:
                result[cls] = 'B5s'
            elif any(t in name for t in BUS_STAGE_OUTSIDE) and cls != 3:
                result[cls] = 'B5'
            elif any(t in name for t in BUS_STAGE_INSIDE) and cls == 3:
                result[cls] = 'B6'
        if result:
            return result
        if 'coach' in name or obj.high >= 60 or obj.catering_level > 0:
            assigned = 'B4'
        else:
            assigned = 'B2'
    elif obj.folder == 'boats':
        base = obj.file_base
        for token in BOAT_S4:
            if token in base:
                assigned = 'S4'
                break
        if assigned is None:
            for token in BOAT_S3:
                if token in base:
                    assigned = 'S3'
                    break
        if assigned is None:
            for token in BOAT_S2:
                if token in base:
                    assigned = 'S2'
                    break
        if assigned is None:
            for token in BOAT_S1:
                if token in base:
                    assigned = 'S1'
                    break
    elif obj.folder == 'air':
        for token in AIR_A4:
            if token in hay:
                assigned = 'A4'
                break
        if assigned is None:
            for token in AIR_A4E:
                if token in hay:
                    assigned = 'A4e'
                    break
        if assigned is None:
            for token in AIR_A3:
                if token in hay:
                    assigned = 'A3'
                    break
        if assigned is None:
            for token in AIR_A2:
                if token in hay:
                    assigned = 'A2'
                    break
        if assigned is None:
            assigned = 'A1'
    elif obj.folder == 'trains':
        if obj.intro_year is not None and obj.intro_year < 1875:
            for cls in obj.classes:
                if 'stagecoach-rail' in hay and cls == 3:
                    result[cls] = 'R2'
                elif obj.low < 40:
                    result[cls] = 'R1'
                else:
                    result[cls] = 'R2'
            return result

        # Whole-vehicle decision for post-1875 stock.
        excluded = any(t in hay for t in TRAIN_R5_EXCLUDE)
        keyword = (not excluded) and has_r5_keyword(hay)
        mu_prefix = any(obj.file_base.startswith(t) or name.startswith(t)
                        for t in TRAIN_R5_MU_PREFIX)
        # A powered multiple unit whose lowest class reaches 130 points is
        # regional unless it is one of the named intercity MU families.
        powered_mu = bool(re.search(r'br-\d{3}', hay)) and not mu_prefix
        by_points = obj.low >= 130 and not powered_mu
        if keyword or mu_prefix or by_points:
            assigned = 'R5'
        else:
            lav_unit = ('cig' in name or 'vep' in name
                        or ('hal' in name and 'rear' in name))
            suburban = any(t in hay for t in TRAIN_R3_WORDS)
            if suburban and not lav_unit and not ('lav' in name
                                                   or 'cig' in name
                                                   or 'vep' in name
                                                   or ('hal' in name and 'rear' in name)):
                assigned = 'R3'
            elif obj.high < 80 and not lav_unit:
                assigned = 'R3'
            else:
                assigned = 'R4'
    else:
        raise AssertionError(f'no category rule for folder {obj.folder}')

    assert assigned is not None, f'no category for {obj.key}'
    for cls in obj.classes:
        result[cls] = assigned
    return result


def basis_text(obj: Obj, cls: int, category: str, points: int) -> str:
    r, cap, anchor = CATEGORIES[category]
    if category in ('B5', 'B6', 'B5s'):
        formula = ('formula c=round(c0), t=min(cap, round(base+4*c0)); '
                   f'base={240 if category == "B5" else 360 if category == "B6" else 180}, '
                   f'cap={600 if category == "B5" else 720 if category == "B6" else 360}')
    elif category == 'S4':
        formula = 'formula c=min(max(3*c0,360),2880), t=6553'
    else:
        formula = ('formula c=min(c0, 0.8*C), t=max(c, min(R*c, C)); '
                   f'R={r}; C={cap}')
    return (f'{category}; {formula}; input comfort_pts={points}; '
            f'c0={obj.c0[cls]:.4g} minutes; published timetable anchor: {anchor}')


def comment_text(obj: Obj, cls: int, category: str) -> str:
    short = {
        'B1': 'B1 urban cab/taxi', 'B2': 'B2 urban bus', 'B4': 'B4 intercity coach',
        'B5': 'B5 coaching outside (240+4c, cap 600)',
        'B6': 'B6 coaching inside (360+4c, cap 720)',
        'B5s': 'B5s short stagecoach (180+4c, cap 360)',
        'T1': 'T1 tram/light rail', 'U1': 'U1 metro', 'R1': 'R1 early open rail',
        'R2': 'R2 early enclosed rail', 'R3': 'R3 commuter rail',
        'R4': 'R4 regional rail', 'R5': 'R5 intercity rail',
        'R6': 'R6 narrow gauge', 'S1': 'S1 inland waterway',
        'S2': 'S2 coastal steamer', 'S3': 'S3 short-sea ferry',
        'S4': 'S4 ocean passage (engine ceiling)', 'A1': 'A1 regional air',
        'A2': 'A2 short-haul air', 'A3': 'A3 long-haul air',
        'A4': 'A4 airship', 'A4e': 'A4e early airship', 'M1': 'M1 maglev',
    }[category]
    return f'comfort pass 2026-12-08: {short}'


def build_rows(objects: dict[tuple[str, str], Obj]
               ) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    rows: list[dict[str, str]] = []
    fix_rows: list[dict[str, str]] = []
    for key in sorted(objects):
        obj = objects[key]
        obj.category = classify(obj)
        for cls in obj.classes:
            points = obj.points[cls]
            fix = POINT_FIXES.get((obj.dat_file, obj.name, cls))
            if fix:
                new_points, old_points = fix
                assert points == old_points, (
                    f'{obj.dat_file}:{obj.name}: class {cls} has {points}, expected {old_points}')
                points = new_points
                fix_rows.append({
                    'dat_file': obj.dat_file,
                    'base_name': obj.name,
                    'obj': 'vehicle',
                    'field': f'comfort[{cls}]' if obj.indexed else 'comfort',
                    'value': str(new_points),
                    'grade': 'DERIVED',
                    'basis': (f'Data fix 2026-12-08: class {cls} comfort points '
                              f'changed from {old_points} to {new_points} to match its '
                              f'sibling car; the derived time rows use the corrected points; '
                              f'new_points={new_points}, input to c0 conversion'),
                    'source': SOURCE,
                    'conversion': CONVERSION,
                    'method': 'derived',
                    'confidence': 'high',
                    'anchor': 'new',
                    'anchor_years': '',
                    'class': str(cls),
                    'class_scope': f'passenger class {cls} of {len(obj.classes)}',
                    'class_share': '',
                    'status': 'approved',
                    'approved_by': APPROVED_BY,
                    'approved_date': APPROVED_DATE,
                    'comment': f'comfort pass 2026-12-08: correct class {cls} comfort points to {new_points}',
                })
            obj.c0[cls] = derived_minutes(points)
            c, t = compute(obj.c0[cls], obj.category[cls])
            obj.c[cls] = rounded(c)
            obj.t[cls] = rounded(t)
            assert 1 <= obj.c[cls] <= obj.t[cls] <= MAX_MINUTES, (
                f'{obj.key} class {cls}: {obj.c[cls]}/{obj.t[cls]}')
            suffix = f'[{cls}]' if obj.indexed else ''
            rows.append({
                'dat_file': obj.dat_file,
                'base_name': obj.name,
                'obj': 'vehicle',
                'field': f'maximum_comfortable_journey_minutes{suffix}',
                'value': str(obj.c[cls]),
                'grade': 'ESTIMATE',
                'basis': basis_text(obj, cls, obj.category[cls], points),
                'source': SOURCE,
                'conversion': CONVERSION,
                'method': 'derived',
                'confidence': 'medium',
                'anchor': 'new',
                'anchor_years': '',
                'class': str(cls),
                'class_scope': f'passenger class {cls} of {len(obj.classes)}',
                'class_share': '',
                'status': 'approved',
                'approved_by': APPROVED_BY,
                'approved_date': APPROVED_DATE,
                'comment': comment_text(obj, cls, obj.category[cls]),
            })
            rows.append({
                'dat_file': obj.dat_file,
                'base_name': obj.name,
                'obj': 'vehicle',
                'field': f'maximum_tolerable_journey_minutes{suffix}',
                'value': str(obj.t[cls]),
                'grade': 'ESTIMATE',
                'basis': basis_text(obj, cls, obj.category[cls], points),
                'source': SOURCE,
                'conversion': CONVERSION,
                'method': 'derived',
                'confidence': 'medium',
                'anchor': 'new',
                'anchor_years': '',
                'class': str(cls),
                'class_scope': f'passenger class {cls} of {len(obj.classes)}',
                'class_share': '',
                'status': 'approved',
                'approved_by': APPROVED_BY,
                'approved_date': APPROVED_DATE,
                'comment': comment_text(obj, cls, obj.category[cls]),
            })
    return rows, fix_rows


def validate_evidence(rows: list[dict[str, str]]) -> None:
    path = NEW / 'ai' / 'validate_evidence.py'
    spec = importlib.util.spec_from_file_location('validate_evidence', path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    errors = warnings = 0
    for i, row in enumerate(rows, 2):
        e, w = module.check_row(row, legacy=False, proposal=False,
                               require_differentiation=True)
        for message in e:
            print(f'row {i}: ERROR {message}', file=sys.stderr)
        for message in w:
            print(f'row {i}: WARN {message}', file=sys.stderr)
        errors += len(e)
        warnings += len(w)
    assert errors == 0 and warnings == 0, (
        f'evidence schema: {errors} errors, {warnings} warnings')


def assert_invariants(objects: dict[tuple[str, str], Obj],
                      inv: dict[tuple[str, str], dict[int, dict[str, str]]] | None,
                      rows: list[dict[str, str]],
                      fix_rows: list[dict[str, str]]) -> None:
    total_classes = sum(len(o.classes) for o in objects.values())
    assert len(objects) == 2130 and total_classes == 2469, (
        f'expected 2130 objects / 2469 classes, got {len(objects)} / {total_classes}')
    if inv is not None:
        # inv_all_passenger_comfort.csv predated the LSWR duplicate payload[1] fix (5 carriages).
        missing_in_objects = set(inv) - set(objects)
        assert not missing_in_objects, f'objects missing vs inventory: {missing_in_objects}'
    assert len(fix_rows) == 3
    inversions = 0
    for key, obj in objects.items():
        for cls in obj.classes:
            if inv is not None and key in inv and cls in inv[key]:
                row = inv[key][cls]
                assert obj.points[cls] == int(row['comfort_pts']), (
                    f'{key} class {cls}: comfort points differ from inventory')
                fix = POINT_FIXES.get((obj.dat_file, obj.name, cls))
                expected_c0 = derived_minutes(fix[1] if fix else obj.points[cls])
                assert abs(expected_c0 - float(row['comf_min'])) <= 0.15, (
                    f'{key} class {cls}: inventory comf_min differs from its comfort points')
            assert cls < obj.declared, f'{key}: class {cls} beyond declared {obj.declared}'
        previous_c = previous_t = -1
        for cls in obj.classes:
            if obj.c[cls] < previous_c or obj.t[cls] < previous_t:
                inversions += 1
            previous_c, previous_t = obj.c[cls], obj.t[cls]
    assert inversions == 0, f'{inversions} class inversions'
    assert len(rows) == 2 * total_classes, f'{len(rows)} time rows, expected {2 * total_classes}'
    # No row for a class whose final payload is not a passenger seat.
    for row in rows + fix_rows:
        obj = objects[(row['dat_file'], row['base_name'])]
        assert row['field'].endswith(']') == obj.indexed, (
            f'{obj.key}: wrong key form {row["field"]}')
    for row in fix_rows:
        assert row['grade'] == 'DERIVED' and row['confidence'] == 'high'
        assert row['status'] == 'approved'


def median(values: list[int]) -> float:
    s = sorted(values)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def preview(objects: dict[tuple[str, str], Obj],
            rows: list[dict[str, str]],
            fix_rows: list[dict[str, str]]) -> str:
    cat_classes: dict[str, list[int]] = defaultdict(list)
    cat_ts: dict[str, list[int]] = defaultdict(list)
    cat_objects: Counter[str] = Counter()
    clamped: list[tuple[str, str, int, str, float, int, int]] = []
    for key in sorted(objects):
        obj = objects[key]
        seen = set()
        for cls in obj.classes:
            category = obj.category[cls]
            cat_classes[category].append(obj.c[cls])
            cat_ts[category].append(obj.t[cls])
            seen.add(category)
            if obj.c[cls] < rounded(obj.c0[cls]):
                clamped.append((obj.dat_file, obj.name, cls, category,
                                obj.c0[cls], obj.c[cls], obj.t[cls]))
        for category in seen:
            cat_objects[category] += 1

    lines: list[str] = []
    add = lines.append
    add('# Player-vehicle comfort pass 2026-12-08: dry-run preview')
    add('')
    add('This document records the output of '
        '[build_player_comfort_targets_2026-12-08.py](../../New/ai/comfort/build_player_comfort_targets_2026-12-08.py). '
        'The script writes only the target CSV and this preview. It does not change a `.dat` file.')
    add('')
    add('## Definitions')
    add('')
    add('This section defines the terms used below so that the tables can be read without the session history.')
    add('')
    add('- **Comfort points** are the legacy per-class integer `comfort[i]` in a vehicle `.dat`. '
        'The engine converts them to a time in minutes through the integer table described in '
        '[research_player_comfort_model.md](research_player_comfort_model.md), section 2.2.')
    add('- **Derived comfortable time**, written `c0`, is that engine conversion, in minutes, '
        'before any category rule is applied.')
    add('- **Comfortable time**, written `c`, is the whole-minute value written to '
        '`maximum_comfortable_journey_minutes`; **tolerable time**, written `t`, is the '
        'whole-minute value written to `maximum_tolerable_journey_minutes`.')
    add('- **Category** is the curated role assigned to a vehicle: B for road, T for tram, '
        'U for metro, R for rail, S for sea, A for air and M for maglev. The exact applied '
        'rules are the constants and the `classify()` function in '
        '[build_player_comfort_targets_2026-12-08.py](../../New/ai/comfort/build_player_comfort_targets_2026-12-08.py). '
        '[research_player_comfort_model.md](research_player_comfort_model.md), section 5.3, '
        'records the earlier rule set and the published timetable anchors behind each cap.')
    add('- **Clamped row** is a passenger class whose written `c` is below `c0` rounded '
        'half up to a whole minute. The comfortable clamp `c = min(c0, 0.8 * C)` caused it.')
    add('')
    add('## Population and safety invariants')
    add('')
    add(f'- Passenger vehicle objects scanned: **{len(objects)}**.')
    add(f'- Passenger-carrying vehicle classes: **{sum(len(o.classes) for o in objects.values())}**.')
    add(f'- Comfort-time rows: **{len(rows)}**; comfort-point fix rows: **{len(fix_rows)}**.')
    add('- Every passenger class has non-zero comfort points and a positive `c0`.')
    add('- Every row satisfies `1 <= c <= t <= 6553`.')
    add('- Multi-class objects have zero inversions: for every pair of passenger classes '
        '`i < j`, `c[i] <= c[j]` and `t[i] <= t[j]`.')
    add('- Indexed `payload[i]` objects receive indexed time keys; scalar `payload` objects '
        'receive unindexed time keys.')
    add('- The evidence schema passes `validate_evidence.py --require-differentiation` with '
        '0 errors and 0 warnings.')
    add('')
    add('The object count of 2,130 (2,469 passenger classes) uses makeobj first-wins key semantics '
        '(`tabfileobj_t::put()`), including the five LSWR 48 ft suburban carriages in '
        '`trains/lswr-48ft-sub.dat` and `trains/lswr-48ft-arc-sub.dat` whose duplicate `payload[1]=0` '
        'typos were fixed to `payload[2]=0` / `payload[3]=0`.')
    add('')
    add('## Model decisions made while applying the approved rules')
    add('')
    add('- Minutes are rounded half up. The `rounded()` function in '
        '[build_player_comfort_targets_2026-12-08.py](../../New/ai/comfort/build_player_comfort_targets_2026-12-08.py) '
        'turns 32.5 minutes into 33 minutes; that gives `HackneyCarriage` 33 comfortable '
        'and 98 tolerable minutes from 32.5 and 97.5 unrounded minutes.')
    add('- A train name containing `non-cor` or `non-corridor` is not treated as corridor '
        'stock. The `cor-`, `-cor` and `corridor` R5 keywords match only where they do not '
        'follow `non`. Without this decision, non-corridor Victorian stock would be R5.')
    add('- A powered multiple unit named `br-<number>` stays R4 unless its file is one of '
        'the named intercity MU families, even when its lowest passenger class reaches 130 '
        'points. The R4 branch of `classify()` assigns `br-150` to `br-196` and '
        '`br-421[cig]` to R4.')
    add('- A pre-1875 composite carriage is assigned R1 or R2 from its lowest passenger '
        'class, so the classes of one object share the same ratio and cap. The `classify()` '
        'function treats class 3 of `stagecoach-rail` as enclosed and assigns R2.')
    add('')
    add('## Counts and ranges by category')
    add('')
    add('| Category | Objects | Classes | min c | median c | max c | min t | median t | max t |')
    add('| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |')
    for category in sorted(cat_classes):
        cs = cat_classes[category]
        ts = cat_ts[category]
        add(f'| {category} | {cat_objects[category]} | {len(cs)} | {min(cs)} | '
            f'{median(cs):g} | {max(cs)} | {min(ts)} | {median(ts):g} | {max(ts)} |')
    add('')
    add('## Clamped rows')
    add('')
    add(f'{len(clamped)} passenger classes have a written `c` below `round(c0)`.')
    add('')
    add('| `.dat` file | Object | Class | Category | `c0` (min) | `c` | `t` |')
    add('| --- | --- | ---: | --- | ---: | ---: | ---: |')
    for dat_file, name, cls, category, c0, c, t in clamped:
        add(f'| `{dat_file}` | `{name}` | {cls} | {category} | {c0:.1f} | {c} | {t} |')
    add('')
    add('## Comfort-point fixes and rows derived from the corrected points')
    add('')
    add('| `.dat` file | Object | Class | Old points | New points | `c0` (min) | `c` | `t` |')
    add('| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |')
    for (dat_file, name, cls), (new, old) in POINT_FIXES.items():
        obj = objects[(dat_file, name)]
        add(f'| `{dat_file}` | `{name}` | {cls} | {old} | {new} | '
            f'{obj.c0[cls]:.1f} | {obj.c[cls]} | {obj.t[cls]} |')
    add('')

    checks = [
        ('hansom-cab', 'bus/hansom-cab.dat'),
        ('StageCoach', 'bus/stagecoach.dat'),
        ('stagecoach-georgian', 'bus/stagecoach-georgian.dat'),
        ('stagecoach-besant', 'bus/stagecoach-besant.dat'),
        ('stagecoach-regency', 'bus/stagecoach-regency.dat'),
        ('short-stagecoach', 'bus/short-stagecoach.dat'),
        ('MailCoach', 'bus/mailcoach.dat'),
        ('mailcoach-regency', 'bus/mailcoach-regency.dat'),
        ('Routemaster', 'bus/routemaster.dat'),
        ('AustinTwelve-Taxi-1939', 'bus/austin-twelve-taxi.dat'),
        ('volvo-b10m-coach', 'bus/volvo-b10m-coach.dat'),
        ('volvo-b12m-coach', 'bus/volvo-b12m-coach.dat'),
        ('passenger-wagon', 'trains/wagon-passenger.dat'),
        ('l&s-open-carriage', 'trains/l&s-open-carriage.dat'),
        ('4wheel-stanhope', 'trains/4wheel-stanhope.dat'),
        ('stagecoach-rail', 'trains/stagecoach-rail.dat'),
        ('l&s-enclosed-carriage', 'trains/l&s-enclosed-carriage.dat'),
        ('BR-4EPB(front)', 'trains/br-4epb.dat'),
        ('BR-Mk1-Sub', 'trains/br-mk1-sub.dat'),
        ('BR-421[CIG]Front', 'trains/br-421[cig].dat'),
        ('MR-6Wheel-non-lav', 'trains/mr-6wheel-non-lav.dat'),
        ('BR-Mk1-TSO', 'trains/br-mk1-tso.dat'),
        ('BR-Mk3-TSO', 'trains/br-mk3-tso.dat'),
        ('BR-Mk3a-FO', 'trains/br-mk3-fo.dat'),
        ('BR-196Rear-first', 'trains/br-196.dat'),
        ('met-dreadnought-first', 'london-underground/met-dreadnought.dat'),
        ('2009TubeStockFrontDM', 'london-underground/2009-tube-stock.dat'),
        ('met-mv-stock-rear', 'london-underground/met-mv-stock.dat'),
        ('Toastrack', 'trams/toastrack.dat'),
        ('Croydon-Variobahn-front', 'trams/croydon-variobahn.dat'),
        ('quarrymens-carriage-open', 'narrowgauge/quarrymens-carriages.dat'),
        ('WHR-pullman', 'narrowgauge/whr-pullman.dat'),
        ('skiff-wherry-passenger', 'boats/skiff-wherry.dat'),
        ('PSWaverley2', 'boats/ps-waverley2.dat'),
        ('SealinkHorsa', 'boats/boats192/sealink-horsa.dat'),
        ('BrigAddPax', 'boats/holds/brig-holds.dat'),
        ('SSGreatEastern', 'boats/boats224/ss-great-eastern.dat'),
        ('Douglas_DC3', 'air/douglas-dc-3.dat'),
        ('airbus-a320', 'air/airbus-a320.dat'),
        ('boeing-747-8i', 'air/air256/boeing-747-8i.dat'),
        ('zeppelin-lz-129', 'air/air256/zeppelin-lz-129.dat'),
        ('zeppelin-lz6', 'air/air256/zeppelin-lz6.dat'),
        ('BR-Ultra-450(rear)', 'maglev/Ultra450.dat'),
        ('BR-Ultra-520DD(front)', 'maglev/Ultra520DD.dat'),
    ]
    add('## Spot checks')
    add('')
    add('| Category | `.dat` file | Object | Class | Points | `c0` (min) | `c` | `t` |')
    add('| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |')
    found = 0
    for name, dat_file in checks:
        matches = [(key, obj) for key, obj in objects.items()
                   if obj.name == name and obj.dat_file == dat_file]
        if not matches:
            matches = [(key, obj) for key, obj in objects.items() if obj.name == name]
        assert matches, f'spot check object not found: {name}'
        for _, obj in matches:
            for cls in obj.classes:
                points = POINT_FIXES.get((obj.dat_file, obj.name, cls),
                                         (obj.points[cls],))[0]
                add(f'| {obj.category[cls]} | `{obj.dat_file}` | `{obj.name}` | {cls} | '
                    f'{points} | {obj.c0[cls]:.1f} | {obj.c[cls]} | {obj.t[cls]} |')
                found += 1
    assert found >= len(checks), 'spot check table incomplete'
    add('')
    return '\n'.join(lines)


def main() -> int:
    objects = read_objects()
    inv = load_inventory()
    rows, fix_rows = build_rows(objects)
    assert_invariants(objects, inv, rows, fix_rows)
    validate_evidence(rows + fix_rows)

    csv_path = NEW / 'ai' / 'comfort' / 'player-comfort-targets-2026-12-08.csv'
    columns = ['dat_file', 'base_name', 'obj', 'field', 'value', 'grade', 'basis',
               'source', 'conversion', 'method', 'confidence', 'anchor',
               'anchor_years', 'class', 'class_scope', 'class_share', 'status',
               'approved_by', 'approved_date', 'comment']
    with csv_path.open('w', encoding='utf-8', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows + fix_rows)

    preview_path = ROOT / 'ai' / 'temp' / 'comfort_pass_preview.md'
    preview_path.write_text(preview(objects, rows, fix_rows), encoding='utf-8')
    print(f'objects={len(objects)} classes={sum(len(o.classes) for o in objects.values())}')
    print(f'rows={len(rows)} fix_rows={len(fix_rows)} csv={csv_path}')
    print(f'preview={preview_path}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
