# -*- coding: utf-8 -*-
"""Design keys for the pseudo-random overhaul residual of road, bio and non-road objects.

The road and bio overhaul target pass multiplies a researched class point by a small
deterministic residual `1 + 0.06 x FNV-1a_u(key)`, where `key` identifies a vehicle design.
A residual may not be keyed on the object name, the family name or the fuel, and two
vehicles may not share a residual merely because their statistics are similar. This module
is the single definition of which objects share a design key.

Two objects share a design key only where their names differ by nothing but an explicit
variant token: split the lower-cased base name on `-` and `_`, drop every token in
`ROAD_VARIANT_TOKENS`, and join what is left to form the **canonical name**. Names that
share a canonical name form a **name-evident variant group**. The token set covers paid road
objects only; horses and human-powered sections are outside it and never join a group.

The key itself is a chassis stem from `vehicle-families.csv`: the registry `family` of the
group's alphabetically first member, lower-cased, with a trailing `-<number>` removed. A
group of one therefore takes the stem the 2026-12-14 generator used, and every member of a
multi-member group takes the same key, so the members carry the same residual.

The four non-road overhaul sectors of 2026-12-22 work the same way with their own token
lists. `name_variant_groups()` returns the name-evident variant group of every object of a
sector; each sector's generator then seeds every member of a multi-member group with the
seed string that generator already uses for the group's alphabetically first member, and
leaves every other object's seed unchanged. A **seed string** is the string that the
generator's residual hash, `fnv1a_u()`, is applied to. The token lists follow the
name-evidence analysis of 2026-12-22: a token is listed only where the object's own name
carries the evidence that the objects are one design in different fits or sections, and a
category that analysis called debatable (an engineering change, a series number, a class
designation, a model code, a role word) is not in any list.

Usage:
    from overhaul_design_key import design_keys, fnv1a_u
    keys = design_keys(names, registry)          # {name: (key, group_members)}
    from overhaul_design_key import name_variant_groups
    groups = name_variant_groups(names, 'steam')  # {name: group_members}
"""
from __future__ import annotations

import re
from collections import defaultdict
from typing import Iterable, Mapping

# Tokens that mark a cargo, body, engine-fuel or door-position variant of one design.
ROAD_VARIANT_TOKENS = frozenset({
    'diesel', 'petrol', 'mail', 'parcels', 'post', 'bulk', 'piece', 'long', 'fluid',
    'cool', 'livestock', 'food', 'liquid', 'oil', 'tanker', 'single', 'double', 'coach',
    'standee', 'pneumatic', 'front', 'rear',
})

_SPLIT_RE = re.compile(r'[-_]+')
_FAMILY_NUMBER_RE = re.compile(r'-\d+$')


def fnv1a_u(key: str) -> float:
    """Deterministic FNV-1a 32-bit hash of `key` mapped uniformly to [-1, +1]."""
    h = 2166136261
    for b in key.lower().encode('ascii', 'replace'):
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return ((h % 2001) - 1000) / 1000.0


def _registry_rows(registry):
    """Accept either a mapping of base name to registry row or the list of registry rows."""
    if isinstance(registry, Mapping):
        return registry
    return {row['base_name']: row for row in registry}


def family_stem(name: str, registry) -> str:
    """The chassis stem the residual is keyed on: `family` without a trailing `-<number>`."""
    rows = _registry_rows(registry)
    return _FAMILY_NUMBER_RE.sub('', rows[name]['family'].lower())


def canonical_name(name: str) -> str:
    """The base name with every explicit variant token removed."""
    low = name.strip().lower()
    kept = [tok for tok in _SPLIT_RE.split(low) if tok and tok not in ROAD_VARIANT_TOKENS]
    return '-'.join(kept) if kept else low


def design_keys(names: Iterable[str], registry):
    """Return `{name: (key, group_members)}` for every name in `names`.

    `registry` is `vehicle-families.csv` (the list of rows, or a mapping of base name to
    row). `names` is the set of objects that may join a group: the paid road objects,
    excluding horses and human-powered sections. A missing registry row raises `KeyError`.

    `group_members` is the whole name-evident variant group the object belongs to,
    alphabetically ordered and including the object itself.
    """
    rows = _registry_rows(registry)
    groups: dict[str, list[str]] = defaultdict(list)
    for name in names:
        groups[canonical_name(name)].append(name)
    out: dict[str, tuple[str, tuple[str, ...]]] = {}
    for members in groups.values():
        ordered = tuple(sorted(members, key=lambda s: (s.lower(), s)))
        key = family_stem(ordered[0], rows)
        for name in ordered:
            out[name] = (key, ordered)
    return out


# ------------------------------------------------------------- non-road sectors
#
# A token is on a sector's list only where the object's own name carries the evidence that
# the objects are one design in different fits or sections: a cargo or fit word, an engine
# fuel word that is a fit of one hull, or a section word of one vehicle. An engineering
# change, a series number, a class designation and a model code are not on any list, so two
# objects that differ by one of those stay two designs.

SECTOR_VARIANT_TOKENS = {
    # Steam locomotives and their zero-cost tenders and Garratt sections.
    'steam': frozenset({
        'goods', 'passenger', 'mixed', 'coal', 'front', 'rear', 'middle', 'standard',
    }),
    # Traction locomotives, multiple-unit sections and maglev sections.
    'traction': frozenset({
        'front', 'rear', 'middle', 'centre', 'parcel', 'parcels', 'twinset',
    }),
    # Carriages, mail vans, freight wagons and trams. `and` joins cargo words
    # (`fruit-and-milk`), so it goes with the cargo words it joins.
    'carriage': frozenset({
        'front', 'rear', 'middle', 'centre', 'mail', 'post', 'tpo', 'parcel', 'parcels',
        'bulk', 'cool', 'livestock', 'long', 'piece', 'food', 'fruit', 'milk', 'goods',
        'and',
    }),
    # Water vessels. `oil` is both a cargo word and the engine fit of one ship.
    'water': frozenset({
        'bulk', 'cool', 'livestock', 'long', 'oil', 'piece', 'mail', 'pax', 'passenger',
        'food', 'post', 'parcels', 'steam', 'diesel', 'covered', 'front', 'rear', 'middle',
    }),
    # Aircraft.
    'air': frozenset({
        'mail', 'post', 'cool', 'piece', 'cars', 'front', 'rear', 'middle',
    }),
}

# Fit words written as two tokens; both tokens go only where they stand together.
SECTOR_VARIANT_TOKEN_PAIRS = {
    'carriage': frozenset({('fast', 'freight')}),
    'air': frozenset({('high', 'density')}),
}

# Section words that may carry a trailing digit (`Bombardier-Flexity-2-middle1`); the
# section word and the digit that follows it are one marker.
SECTOR_DIGITED_SECTION_WORDS = {
    'carriage': frozenset({'front', 'rear', 'middle', 'centre'}),
}

# Names that reduce to one canonical name but which the name-evidence analysis of
# 2026-12-22 leaves as separate designs. Each entry is (fragment of the first design,
# fragment of the second design, the evidence). A canonical group that holds a member of
# both designs is split along the fragments; the fragments are matched against the
# lower-cased object name.
SECTOR_SEPARATE_DESIGNS = {
    'carriage': (
        ('coronation-brake-third-twin', 'coronation-rearbrake-third-twin',
         'the two LNER Coronation files are separate sets and `RearBrake` is a role word, '
         'not the `rear` section word'),
        ('lswr-6-wheel-30ft-brake', 'lswr-6-wheel-30ft-fruit-brake',
         'the one .dat file gives the passenger brake third (1886) and the fruit brake van '
         '(1887) different dates and different bodies'),
    ),
    'water': (
        ('dieselnarrowboat', 'steamnarrowboat',
         'the two .dat files name different hulls: the 25 t rated hull for the diesel and '
         'the 20 t rated hull for the steam, with different fuel consumption'),
    ),
}

_TOKEN_BOUNDARY_RE = re.compile(
    r'(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])|(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])')
_NON_ALNUM_RE = re.compile(r'[^A-Za-z0-9]+')


def name_tokens(name: str) -> tuple[str, ...]:
    """The lower-case tokens of a name.

    A token boundary lies at every separator or other non-alphanumeric character, at every
    camel-case boundary (including the end of an acronym, so `PSPremier` reads as `ps`,
    `premier`) and at every boundary between a letter and a digit. `CoolD32` therefore
    reads as `cool`, `d`, `32`.
    """
    joined = _TOKEN_BOUNDARY_RE.sub('-', name.strip())
    return tuple(tok.lower() for tok in _NON_ALNUM_RE.sub('-', joined).split('-') if tok)


def sector_canonical_name(name: str, sector: str) -> str:
    """The sector's canonical name: `name_tokens()` without the sector's variant tokens.

    A token pair of the sector goes only where both tokens stand together, and a digited
    section word takes the digit that follows it.
    """
    if sector not in SECTOR_VARIANT_TOKENS:
        raise KeyError('unknown sector %r' % (sector,))
    tokens = SECTOR_VARIANT_TOKENS[sector]
    pairs = SECTOR_VARIANT_TOKEN_PAIRS.get(sector, frozenset())
    digited = SECTOR_DIGITED_SECTION_WORDS.get(sector, frozenset())
    toks = name_tokens(name)
    kept: list[str] = []
    i = 0
    while i < len(toks):
        tok = toks[i]
        if pairs and i + 1 < len(toks) and (tok, toks[i + 1]) in pairs:
            i += 2
            continue
        if tok in tokens:
            if tok in digited and i + 1 < len(toks) and toks[i + 1].isdigit():
                i += 2
                continue
            i += 1
            continue
        kept.append(tok)
        i += 1
    return '-'.join(kept)


def name_variant_groups(names: Iterable[str], sector: str):
    """Return `{name: group_members}` for every name in `names`.

    `group_members` is the whole name-evident variant group of the object, ordered by
    lower-cased name and including the object itself; a name that matches no other name is
    its own group of one. A canonical group that holds members of both designs of an entry
    in `SECTOR_SEPARATE_DESIGNS` is split along that entry's fragments.
    """
    by_canonical: dict[str, list[str]] = defaultdict(list)
    for name in names:
        by_canonical[sector_canonical_name(name, sector)].append(name)
    out: dict[str, tuple[str, ...]] = {}
    for members in by_canonical.values():
        parts = [members]
        for first, second, _reason in SECTOR_SEPARATE_DESIGNS.get(sector, ()):
            split: list[list[str]] = []
            for part in parts:
                in_first = [n for n in part if first in n.lower()]
                in_second = [n for n in part if second in n.lower()]
                if in_first and in_second:
                    rest = [n for n in part if n not in in_first and n not in in_second]
                    split.extend(p for p in (in_first, in_second, rest) if p)
                else:
                    split.append(part)
            parts = split
        for part in parts:
            ordered = tuple(sorted(part, key=lambda s: (s.lower(), s)))
            for name in ordered:
                out[name] = ordered
    return out
