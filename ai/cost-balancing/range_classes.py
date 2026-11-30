# -*- coding: utf-8 -*-
"""The range class table: fuel capacity, source and dwell for every powered vehicle class.

The class carries the evidence from the sector reports (`range-*-research.md`) and the dwell from
`wear-report-replenishment.md` and `wear-report-bunkering.md`. The builder recomputes the range from
the capacity and the object's own `fuel_per_km`, so a reader can reproduce every applied value.

A class with `capacity=None` has no measured capacity: it carries no range row (the field stays 0
and the object is recorded as UNAVAILABLE) and its dwell row is still written, so a later capacity
source completes the pair.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Callable

USER = '[USER-DIRECTION:2026-11-30] range-and-replenishment pass'
DATE = '2026-11-30'

# The dwell values and their evidence. The class dwell is the engine's replenishment event, not the
# whole depot visit: see wear-report-replenishment.md.
D_RAIL_STEAM = 5400
D_RAIL_STEAM_BASIS = ('Full shed turn-round: coal, water and the ashpit over the same visit. '
                      'wear-report-replenishment.md section 4.')
D_RAIL_STEAM_SRC = ('wear-report-replenishment.md section 4; BR handbook for railway steam '
                    'locomotive enginemen, archive.org/details/handbook-for-railway-steam-locomotive-enginemen p.20')
D_NG_STEAM = 1200
D_NG_STEAM_BASIS = ('Narrow-gauge steam takes the manual coaling case at a 1-3 ton bunker; '
                    'all narrow-gauge steam engines share the same manual-coaling operation and '
                    'no evidence distinguishes them, so this constant is the most plausible '
                    'value. wear-report-replenishment.md section 6.')
D_NG_STEAM_SRC = 'wear-report-replenishment.md section 6'
D_DIESEL_LOCO = 1500
D_DIESEL_LOCO_BASIS = ('A 3,000-4,500 litre locomotive tank at the 130 litre/minute pump rate, '
                       'plus coupling and paperwork; wear-report-replenishment.md section 5.')
D_DIESEL_LOCO_SRC = ('wear-report-replenishment.md section 5; Weights and Measures Act 1985 s.12 '
                     'certificate pump rate')
D_DIESEL_MU = 600
D_DIESEL_MU_BASIS = 'Diesel multiple unit fuel top-up; wear-report-replenishment.md section 5.'
D_DIESEL_MU_SRC = 'wear-report-replenishment.md section 5'
D_NG_DIESEL = 480
D_NG_DIESEL_BASIS = ('Narrow-gauge diesel at the 130 litre/minute rate; '
                     'wear-report-replenishment.md section 6.')
D_NG_DIESEL_SRC = 'wear-report-replenishment.md section 6'
D_BUS = 180
D_BUS_BASIS = 'Bus fuel only at the pump rate; wear-report-replenishment.md section 6.'
D_BUS_SRC = 'wear-report-replenishment.md section 6'
D_COACH = 240
D_COACH_BASIS = 'Coach fuel only at the pump rate; wear-report-replenishment.md section 6.'
D_COACH_SRC = 'wear-report-replenishment.md section 6'
D_LORRY = 300
D_LORRY_BASIS = 'Lorry fuel only at the pump rate; wear-report-replenishment.md section 6.'
D_LORRY_SRC = 'wear-report-replenishment.md section 6'
D_VAN = 90
D_VAN_BASIS = 'Van fuel only at the pump rate; wear-report-replenishment.md section 6.'
D_VAN_SRC = 'wear-report-replenishment.md section 6'
D_STEAM_WAGON = 1800
D_STEAM_WAGON_BASIS = ('Steam wagon coal and water top-up: the locomotive manual-coaling case '
                       '(2,400 s) is too long for a wagon bunker and the water-column case (180 s) '
                       'too short for the coal; 1,800 s is an ESTIMATE at rung 4. All steam wagons '
                       'share the same coal-and-water operation and no time book distinguishes the '
                       'models, so this constant is the most plausible value.')
D_STEAM_WAGON_SRC = ('wear-report-replenishment.md sections 4 and 6; no road-steam time book was '
                     'read')
D_HORSE = 5400
D_HORSE_BASIS = ('The full rest of the same horse: unharness, water, feed and cool. The engine '
                 'keeps the same tractive unit, so the 50-240 s change time is not the field. '
                 'The rest is the same period for every breed: the engine keeps the same animal, '
                 'and no source distinguishes the rest interval by breed, so this constant is the '
                 'most plausible value. wear-report-replenishment.md section 7.')
D_HORSE_SRC = ('wear-report-replenishment.md section 7; horse-rest interval is an ESTIMATE at '
               'rung 5, no measured rest interval found')
D_CANAL_HORSE = 32400
D_CANAL_HORSE_BASIS = ('Overnight rest of the canal boat horse; the rest is the same for every '
                       'canal horse and no source distinguishes it, so this constant is the most '
                       'plausible value. wear-report-replenishment.md section 7.')
D_CANAL_HORSE_SRC = 'wear-report-replenishment.md section 7'
D_DRAUGHT_ROAD = 2400
D_DRAUGHT_ROAD_BASIS = (
    'Midday water and feed: 40 minutes. A draught horse walks all day and is not given the coach '
    'horse\'s full 90-minute rest; the operation is the same for every road draught horse and no '
    'source distinguishes the stop, so this constant is the most plausible value. '
    'wear-report-replenishment.md section 7; ESTIMATE rung 4.')
D_DRAUGHT_ROAD_SRC = 'wear-report-replenishment.md section 7'
D_DRAUGHT_RAIL = 3600
D_DRAUGHT_RAIL_BASIS = (
    'One-hour water and feed on a rail day. The rail horse walks rather than trots, so the stop is '
    'a feed and water, not the coach rest; the same operation applies to every rail draught horse '
    'and no source distinguishes it. ESTIMATE rung 4; wear-report-replenishment.md section 7.')
D_DRAUGHT_RAIL_SRC = 'wear-report-replenishment.md section 7'
D_DRAUGHT_TRAM = 3600
D_DRAUGHT_TRAM_BASIS = (
    'One-hour water and feed on a tram shift. The tram horse walks between stops; the stop is a '
    'feed and water, not the coach rest; the same operation applies to every tram horse and no '
    'source distinguishes it. ESTIMATE rung 4; wear-report-replenishment.md section 7.')
D_DRAUGHT_TRAM_SRC = 'wear-report-replenishment.md section 7'
D_PACK = 2400
D_PACK_BASIS = (
    'Midday water and feed on a pack-horse march: 40 minutes. Pack horses walk all day and are not '
    'given the coach rest; the same operation applies to every pack horse and no source '
    'distinguishes it. ESTIMATE rung 4; wear-report-replenishment.md section 7.')
D_PACK_SRC = 'wear-report-replenishment.md section 7'


@dataclass
class C:
    key: str
    scope: str
    match: Callable
    capacity: float | None
    capacity_unit: str
    grade: str
    basis: str
    source: str
    conversion: str
    method: str
    confidence: str
    anchor: str = 'new'
    anchor_years: str = ''
    comment: str = ''
    dwell: int | None = None
    dwell_grade: str = 'DERIVED'
    dwell_basis: str = ''
    dwell_source: str = ''
    dwell_conversion: str = 'direct'
    dwell_method: str = 'derived'
    dwell_confidence: str = 'medium'
    dwell_comment: str = ''
    status: str = 'approved'
    approved_by: str = USER
    approved_date: str = DATE
    count: int = 0
    total: int = 0
    specificity: int = 10
    overwrite: bool = False

    def __post_init__(self) -> None:
        """Fill the dwell from the class family when the class does not state one."""
        if self.dwell is not None or self.key == 'human':
            return
        families = [
            ('road.steam', D_STEAM_WAGON, D_STEAM_WAGON_BASIS, D_STEAM_WAGON_SRC,
             'ESTIMATE', 'extrapolated', 'low', 'replenishment: 1800 s steam-wagon coal and water; ESTIMATE rung 4'),
            ('road.bus', D_BUS, D_BUS_BASIS, D_BUS_SRC,
             'DERIVED', 'derived', 'medium', 'replenishment: 180 s bus fuel; DERIVED'),
            ('road.coach', D_COACH, D_COACH_BASIS, D_COACH_SRC,
             'DERIVED', 'derived', 'medium', 'replenishment: 240 s coach fuel; DERIVED'),
            ('road.lorry', D_LORRY, D_LORRY_BASIS, D_LORRY_SRC,
             'DERIVED', 'derived', 'medium', 'replenishment: 300 s lorry fuel; DERIVED'),
            ('road.van', D_VAN, D_VAN_BASIS, D_VAN_SRC,
             'DERIVED', 'derived', 'medium', 'replenishment: 90 s van fuel; DERIVED'),
            ('rail.ng.diesel', D_NG_DIESEL, D_NG_DIESEL_BASIS, D_NG_DIESEL_SRC,
             'DERIVED', 'derived', 'medium', 'replenishment: 480 s narrow-gauge diesel; DERIVED'),
            ('rail.ng.steam', D_NG_STEAM, D_NG_STEAM_BASIS, D_NG_STEAM_SRC,
             'ESTIMATE', 'extrapolated', 'low', 'replenishment: 1200 s narrow-gauge steam; ESTIMATE rung 4'),
            ('rail.diesel.mu', D_DIESEL_MU, D_DIESEL_MU_BASIS, D_DIESEL_MU_SRC,
             'DERIVED', 'derived', 'medium', 'replenishment: 600 s diesel multiple unit; DERIVED'),
            ('rail.diesel.railcar', D_DIESEL_MU, D_DIESEL_MU_BASIS, D_DIESEL_MU_SRC,
             'DERIVED', 'derived', 'medium', 'replenishment: 600 s diesel railcar; DERIVED'),
            ('rail.diesel', D_DIESEL_LOCO, D_DIESEL_LOCO_BASIS, D_DIESEL_LOCO_SRC,
             'DERIVED', 'derived', 'medium', 'replenishment: 1500 s diesel locomotive; DERIVED'),
            ('rail.steam', D_RAIL_STEAM, D_RAIL_STEAM_BASIS, D_RAIL_STEAM_SRC,
             'DERIVED', 'derived', 'medium', 'replenishment: 5400 s steam locomotive; DERIVED'),
            ('steam.', D_RAIL_STEAM, D_RAIL_STEAM_BASIS, D_RAIL_STEAM_SRC,
             'DERIVED', 'derived', 'medium', 'replenishment: 5400 s steam locomotive; DERIVED'),
        ]
        for prefix, dwell, basis, source, grade, method, conf, comment in families:
            if self.key.startswith(prefix):
                self.dwell = dwell
                self.dwell_grade = grade
                self.dwell_basis = basis
                self.dwell_source = source
                self.dwell_method = method
                self.dwell_confidence = conf
                self.dwell_comment = comment
                return


def _f(needle: str):
    return lambda v: needle.lower() in v.dat_file.lower()


def _n(regex: str):
    return lambda v: bool(re.search(regex, v.name, re.I))


def _all(preds):
    return lambda v: all(p(v) for p in preds)


def _any(preds):
    return lambda v: any(p(v) for p in preds)


CLASSES: list[C] = []


def add(*rows: C) -> None:
    CLASSES.extend(rows)


# --- Bio vehicles: horses and human-powered -----------------------------------------------------
# The horse rows are stages between rests, not tank capacities: the field is the distance the same
# animal can work before it is fed and rested. A coach horse ran fast for 16-24 km and then needed
# the full 90-minute rest. A draught or pack horse walks all day, covers 32-40 km and needs only a
# midday water and feed; the two duties are separate classes, not one horse value.
add(
    # The installed coach/light breed values are retained unchanged. These rows exist so the class
    # table is complete and the builder does not fall back to a generic stage; they are not applied
    # (the objects already carry their ranges).
    C('horse.road.cleveland', 'road coach horse (Cleveland Bay), installed value',
      _all([lambda v: v.dat_file.startswith('bus/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'cleveland')]),
      24.0, 'km', 'STATED',
      'Installed pakset class value for the Cleveland Bay coach horse; retained unchanged. '
      'The coach stage is the Harper 10-15 mile band.',
      'New/bus/horse-cleveland-bay.dat installed value; wear-report-replenishment.md section 7',
      'installed class value', 'measured', 'medium',
      comment='range: 24 km Cleveland Bay coach stage; installed value retained',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full coach rest; ESTIMATE rung 5', specificity=20),
    C('horse.road.friesian', 'road coach horse (Friesian), installed value',
      _all([lambda v: v.dat_file.startswith('bus/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'freisian|friesian')]),
      30.0, 'km', 'STATED',
      'Installed pakset class value for the Friesian coach horse; retained unchanged.',
      'New/bus/horse-freisian.dat installed value; wear-report-replenishment.md section 7',
      'installed class value', 'measured', 'medium',
      comment='range: 30 km Friesian coach stage; installed value retained',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full coach rest; ESTIMATE rung 5', specificity=20),
    C('horse.road.hackney', 'road coach horse (Hackney), installed value',
      _all([lambda v: v.dat_file.startswith('bus/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'hackney')]),
      20.0, 'km', 'STATED',
      'Installed pakset class value for the Hackney coach horse; retained unchanged.',
      'New/bus/horse-hackney.dat installed value; wear-report-replenishment.md section 7',
      'installed class value', 'measured', 'medium',
      comment='range: 20 km Hackney coach stage; installed value retained',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full coach rest; ESTIMATE rung 5', specificity=20),
    C('horse.road.pony', 'road coach pony, installed value',
      _all([lambda v: v.dat_file.startswith('bus/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'pony')]),
      25.0, 'km', 'STATED',
      'Installed pakset class value for the coach pony; retained unchanged.',
      'New/bus/horse-pony.dat installed value; wear-report-replenishment.md section 7',
      'installed class value', 'measured', 'medium',
      comment='range: 25 km pony coach stage; installed value retained',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full coach rest; ESTIMATE rung 5', specificity=20),
    C('horse.road.yorkshire', 'road coach horse (Yorkshire coach), installed value',
      _all([lambda v: v.dat_file.startswith('bus/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'yorkshire-coach')]),
      19.0, 'km', 'STATED',
      'Installed pakset class value for the Yorkshire coach horse; retained unchanged.',
      'New/bus/horse-yorkshire-coach.dat installed value; wear-report-replenishment.md section 7',
      'installed class value', 'measured', 'medium',
      comment='range: 19 km Yorkshire coach stage; installed value retained',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full coach rest; ESTIMATE rung 5', specificity=20),
    C('horse.rail.cleveland', 'rail coach horse (Cleveland Bay), installed value',
      _all([lambda v: v.dat_file.startswith('trains/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'rail-horse-cleveland-bay')]),
      48.0, 'km', 'STATED',
      'Installed pakset class value for the rail Cleveland Bay; retained unchanged.',
      'New/trains/horse-clevelend-bay-rail.dat installed value',
      'installed class value', 'measured', 'medium',
      comment='range: 48 km rail Cleveland Bay; installed value retained',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full rest; ESTIMATE rung 5', specificity=20),
    C('horse.rail.friesian', 'rail coach horse (Friesian), installed value',
      _all([lambda v: v.dat_file.startswith('trains/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'rail-horse-friesian')]),
      60.0, 'km', 'STATED',
      'Installed pakset class value for the rail Friesian; retained unchanged.',
      'New/trains/horse-fresian-rail.dat installed value',
      'installed class value', 'measured', 'medium',
      comment='range: 60 km rail Friesian; installed value retained',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full rest; ESTIMATE rung 5', specificity=20),
    C('horse.rail.yorkshire', 'rail coach horse (Yorkshire coach), installed value',
      _all([lambda v: v.dat_file.startswith('trains/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'rail-horse-yorkshire-coach')]),
      38.0, 'km', 'STATED',
      'Installed pakset class value for the rail Yorkshire coach horse; retained unchanged.',
      'New/trains/horse-yorkshire-coach-rail.dat installed value',
      'installed class value', 'measured', 'medium',
      comment='range: 38 km rail Yorkshire; installed value retained',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full rest; ESTIMATE rung 5', specificity=20),
    C('horse.road.draught', 'road draught horse (Clydesdale, Irish Draught), 1750-1900',
      _all([lambda v: v.dat_file.startswith('bus/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'clydesdale|irish-draught')]),
      40.0, 'km', 'ESTIMATE',
      ('A heavy draught horse walks at 3-5 km/h and works a 10-hour day, 30-40 km, with a midday '
       'water and feed. 40 km is the top of the hard-worked day (15-25 miles) in the horse-stable '
       'source; the coach stage of 16-24 km is a faster, different duty. The breed weight and work '
       'set the class value; no measured draught stage was found; ESTIMATE rung 4.'),
      ('wear-report-replenishment.md section 7; horsesstables00fitzuoft para. 134 (15-25 miles a '
       'day)'),
      'walking day; no capacity arithmetic', 'extrapolated', 'low',
      comment='range: 40 km draught day; midday water/feed',
      dwell=D_DRAUGHT_ROAD, dwell_grade='ESTIMATE', dwell_basis=D_DRAUGHT_ROAD_BASIS,
      dwell_source=D_DRAUGHT_ROAD_SRC, dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 2400 s midday water/feed; ESTIMATE rung 4', specificity=20),
    C('horse.road.shire', 'road draught horse (Shire), 1750-1900',
      _all([lambda v: v.dat_file.startswith('bus/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'shire')]),
      36.0, 'km', 'ESTIMATE',
      ('The Shire is the heaviest draught breed; it walks a shorter day than the Clydesdale and '
       'Irish Draught, 36 km rather than 40 km, with the same midday water and feed. ESTIMATE '
       'rung 4; the difference is qualitative breed weight, not a measured stage.'),
      ('wear-report-replenishment.md section 7; horsesstables00fitzuoft para. 134'),
      'walking day; no capacity arithmetic', 'extrapolated', 'low',
      comment='range: 36 km Shire day; midday water/feed',
      dwell=D_DRAUGHT_ROAD, dwell_grade='ESTIMATE', dwell_basis=D_DRAUGHT_ROAD_BASIS,
      dwell_source=D_DRAUGHT_ROAD_SRC, dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 2400 s midday water/feed; ESTIMATE rung 4', specificity=20),
    C('horse.road.pack', 'pack horse, 1750-1900',
      _all([lambda v: v.dat_file.startswith('bus/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'pack-horse')]),
      32.0, 'km', 'ESTIMATE',
      ('A pack horse walks at 6-7 km/h and covers about 20 miles (32 km) in a day; the pack load '
       'and the horse weight, not the pace, are the limit. It takes a midday water and feed, not '
       'the coach rest. ESTIMATE rung 4.'),
      'wear-report-replenishment.md section 7; horsesstables00fitzuoft para. 134 (20 miles a day)',
      'walking day; no capacity arithmetic', 'extrapolated', 'low',
      comment='range: 32 km pack-horse day; midday water/feed',
      dwell=D_PACK, dwell_grade='ESTIMATE', dwell_basis=D_PACK_BASIS, dwell_source=D_PACK_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 2400 s pack-horse water/feed; ESTIMATE rung 4', specificity=20),
    C('horse.rail.draught', 'rail draught horse (Clydesdale, Irish Draught), 1750-1900',
      _all([lambda v: v.dat_file.startswith('trains/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'rail-horse-(clydesdale|irish-draught)')]),
      60.0, 'km', 'ESTIMATE',
      ('Rail haulage is low-friction and the horse walks; a draught horse can work 60 km in a day, '
       'the top of the existing pakset rail-horse band (38-60 km). The breed weight and work set '
       'the class value; it takes a one-hour water and feed, not the coach rest. ESTIMATE rung 4.'),
      ('wear-report-replenishment.md section 7; the pakset rail-horse class values 38-60 km'),
      'walking day; no capacity arithmetic', 'extrapolated', 'low',
      comment='range: 60 km rail draught day; one-hour water/feed',
      dwell=D_DRAUGHT_RAIL, dwell_grade='ESTIMATE', dwell_basis=D_DRAUGHT_RAIL_BASIS,
      dwell_source=D_DRAUGHT_RAIL_SRC, dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 3600 s rail water/feed; ESTIMATE rung 4', specificity=20),
    C('horse.rail.shire', 'rail draught horse (Shire), 1750-1900',
      _all([lambda v: v.dat_file.startswith('trains/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'rail-horse-shire')]),
      56.0, 'km', 'ESTIMATE',
      ('The Shire is the heaviest rail draught breed; 56 km rather than 60 km for the same '
       'one-hour water and feed. ESTIMATE rung 4; the difference is breed weight.'),
      ('wear-report-replenishment.md section 7; the pakset rail-horse class values 38-60 km'),
      'walking day; no capacity arithmetic', 'extrapolated', 'low',
      comment='range: 56 km rail Shire day; one-hour water/feed',
      dwell=D_DRAUGHT_RAIL, dwell_grade='ESTIMATE', dwell_basis=D_DRAUGHT_RAIL_BASIS,
      dwell_source=D_DRAUGHT_RAIL_SRC, dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 3600 s rail water/feed; ESTIMATE rung 4', specificity=20),
    C('horse.tram.draught', 'tram draught horse (Clydesdale, Irish Draught), 1860-1900',
      _all([lambda v: v.dat_file.startswith('trams/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'tram-horse-(clydesdale|irish-draught)')]),
      28.0, 'km', 'ESTIMATE',
      ('A street tram horse walks between stops; the shift is 28 km, inside the road draught day '
       'band but shorter than a road haul because of the stop-start duty. The breed weight and '
       'work set the value; it takes a one-hour water and feed. ESTIMATE rung 4.'),
      ('wear-report-replenishment.md section 7; the pakset road draught band 30-40 km'),
      'walking day; no capacity arithmetic', 'extrapolated', 'low',
      comment='range: 28 km tram shift; one-hour water/feed',
      dwell=D_DRAUGHT_TRAM, dwell_grade='ESTIMATE', dwell_basis=D_DRAUGHT_TRAM_BASIS,
      dwell_source=D_DRAUGHT_TRAM_SRC, dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 3600 s tram water/feed; ESTIMATE rung 4', specificity=20),
    C('horse.tram.shire', 'tram draught horse (Shire), 1860-1900',
      _all([lambda v: v.dat_file.startswith('trams/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'tram-horse-shire')]),
      26.0, 'km', 'ESTIMATE',
      ('The Shire is the heaviest tram horse; 26 km rather than 28 km for the same one-hour water '
       'and feed. ESTIMATE rung 4; the difference is breed weight.'),
      ('wear-report-replenishment.md section 7; the pakset road draught band 30-40 km'),
      'walking day; no capacity arithmetic', 'extrapolated', 'low',
      comment='range: 26 km tram Shire shift; one-hour water/feed',
      dwell=D_DRAUGHT_TRAM, dwell_grade='ESTIMATE', dwell_basis=D_DRAUGHT_TRAM_BASIS,
      dwell_source=D_DRAUGHT_TRAM_SRC, dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 3600 s tram water/feed; ESTIMATE rung 4', specificity=20),
    C('horse.ng.draught', 'narrow-gauge draught horse (Clydesdale, Irish Draught), 1836-1900',
      _all([lambda v: v.dat_file.startswith('narrowgauge/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'narrowgauge-horse-(clydesdale|irish-draught)')]),
      60.0, 'km', 'ESTIMATE',
      ('Narrow-gauge rail is low-friction and the horse walks; 60 km in a day, the top of the '
       'pakset rail-horse band. The breed weight and work set the value; it takes a one-hour water '
       'and feed. ESTIMATE rung 4.'),
      ('wear-report-replenishment.md section 7; the pakset rail-horse class values 38-60 km'),
      'walking day; no capacity arithmetic', 'extrapolated', 'low',
      comment='range: 60 km narrow-gauge draught day; one-hour water/feed',
      dwell=D_DRAUGHT_RAIL, dwell_grade='ESTIMATE', dwell_basis=D_DRAUGHT_RAIL_BASIS,
      dwell_source=D_DRAUGHT_RAIL_SRC, dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 3600 s narrow-gauge water/feed; ESTIMATE rung 4', specificity=20),
    C('horse.ng.shire', 'narrow-gauge draught horse (Shire), 1836-1900',
      _all([lambda v: v.dat_file.startswith('narrowgauge/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'narrowgauge-horse-shire')]),
      56.0, 'km', 'ESTIMATE',
      ('The Shire is the heaviest narrow-gauge draught breed; 56 km rather than 60 km for the same '
       'one-hour water and feed. ESTIMATE rung 4; the difference is breed weight.'),
      ('wear-report-replenishment.md section 7; the pakset rail-horse class values 38-60 km'),
      'walking day; no capacity arithmetic', 'extrapolated', 'low',
      comment='range: 56 km narrow-gauge Shire day; one-hour water/feed',
      dwell=D_DRAUGHT_RAIL, dwell_grade='ESTIMATE', dwell_basis=D_DRAUGHT_RAIL_BASIS,
      dwell_source=D_DRAUGHT_RAIL_SRC, dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 3600 s narrow-gauge water/feed; ESTIMATE rung 4', specificity=20),
)

add(
    C('horse.road', 'road horse, stage and draught, 1750-1900',
      _all([lambda v: v.dat_file.startswith('bus/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'^road-horse-|^pack-horse-')]),
      24.0, 'km',
      'STATED',
      ('Ordinary coach stages were "ten to fifteen miles or more" (Harper, stagecoach mail '
       'investigation, pp.160, 189); fresh horses were supplied every 10-15 miles (Postal Heritage). '
       '24 km is the top of that band (15 miles x 1.609344 = 24.1 km). The stage is the distance '
       'before the same horse must rest, not a daily distance.'),
      ('Harper, stagecoach mail investigation, pp.160, 189, '
       'archive.org/details/stagecoachmailin01harp; Postal Heritage mail-coach account, '
       'en.wikipedia.org/wiki/Mail_coach'),
      'stage miles x 1.609344 = km; 15 miles = 24 km',
      'measured', 'medium',
      comment='range: stage 24 km; horse rest; wear-report-replenishment.md section 7',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full rest; ESTIMATE rung 5'),
    C('horse.rail', 'rail horse, single, 1750-1900',
      _all([lambda v: v.dat_file.startswith('trains/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'^rail-horse-')]),
      48.0, 'km',
      'ESTIMATE',
      ('No source records a rail-horse stage. The pakset rail-horse classes carry 38 km '
       '(Yorkshire coach), 48 km (Cleveland Bay) and 60 km (Friesian); 48 km is their median and is '
       'the inherited class point. The road stage band is 24 km, so this is an upper estimate, not '
       'a measurement.'),
      ('New/trains/horse-clevelend-bay-rail.dat, horse-fresian-rail.dat and '
       'horse-yorkshire-coach-rail.dat existing class values; wear-report-replenishment.md section 7'),
      'inherited class point; no capacity arithmetic',
      'inherited', 'very low',
      comment='range: 48 km inherited from the pakset rail-horse classes; very low confidence',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full rest; ESTIMATE rung 5'),
    C('horse.tram', 'tram horse, single and double, 1860-1900',
      _all([lambda v: v.dat_file.startswith('trams/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'^tram-horse-')]),
      20.0, 'km',
      'ESTIMATE',
      ('Street tramway stage. Within the Harper 10-15 mile road stage band and consistent with the '
       'pakset road-horse Hackney class at 20 km; the tram rail reduces effort but the street '
       'stops and traffic do not extend the stage.'),
      ('wear-report-replenishment.md section 7; New/bus/horse-hackney.dat existing class value'),
      'inherited class point; no capacity arithmetic',
      'inherited', 'very low',
      comment='range: 20 km street-tram stage, inherited from the road Hackney class',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full rest; ESTIMATE rung 5'),
    C('horse.ng', 'narrow-gauge rail horse, 1836-1900',
      _all([lambda v: v.dat_file.startswith('narrowgauge/'),
            lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'horse')]),
      48.0, 'km',
      'ESTIMATE',
      ('Narrow-gauge rail haulage is the rail case at a lower load; the pakset rail-horse class '
       'point of 48 km is inherited. No narrow-gauge horse stage was found.'),
      ('New/ai/cost-balancing/range-steam-research.md and the pakset rail-horse class values'),
      'inherited class point; no capacity arithmetic',
      'inherited', 'very low',
      comment='range: 48 km inherited from the rail-horse class; very low confidence',
      dwell=D_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_HORSE_BASIS, dwell_source=D_HORSE_SRC,
      dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 5400 s full rest; ESTIMATE rung 5'),
    C('horse.canal', 'canal boat horse, 1750-1950',
      _all([_f('boats/boat-horse.dat'), _n(r'BoatHorses(Single|Fly)')]),
      24.0, 'km',
      'STATED',
      ('The canal boat horse works the same 10-15 mile stage as the road horse, at the towing-path '
       'walk of 3-4 km/h; 24 km is the top of the band. The existing BoatHorsesFly class carries '
       '24 km.'),
      ('wear-report-replenishment.md section 7; New/boats/boat-horse.dat existing class value'),
      'stage miles x 1.609344 = km; 15 miles = 24 km',
      'measured', 'medium',
      comment='range: 24 km canal stage; overnight rest',
      dwell=D_CANAL_HORSE, dwell_grade='ESTIMATE', dwell_basis=D_CANAL_HORSE_BASIS,
      dwell_source=D_CANAL_HORSE_SRC, dwell_method='extrapolated', dwell_confidence='low',
      dwell_comment='replenishment: 32400 s overnight rest; ESTIMATE rung 5'),
    C('human', 'human-powered vehicle, 1700-present',
      _all([lambda v: v.fields.get('engine_type', [''])[0].lower() == 'bio',
            _n(r'LivestockDrover|MailBike|post-boy|skiff-wherry')]),
      None, '', 'UNAVAILABLE',
      'No fuel event: the vehicle is moved by a person or animal that is not refuelled by the '
      'vehicle field. No range and no dwell are written.',
      'evidence-standards.md range convention, 2026-12-01',
      'none', 'measured', 'high',
      comment='out of scope: human-powered, no fuel event'),
)


# --- Corrections to values the 2026-11-30 pass wrote ---------------------------------------------
# The six steam tram engines carry a coal range but were given 0 seconds, because the `tram` class
# in `build_wear_targets.py` is the electric tram class. A steam tram takes coal and water, so the
# field must carry a dwell. The narrow-gauge steam case is the closest measured class: a 275-410 kg
# bunker is smaller than a narrow-gauge engine's 1-3 t, but the manual-coaling rate is the same.
STEAM_TRAM_NAMES = [
    ('trams/kitson-standard-1.dat', 'kitson-standard-1'),
    ('trams/kitson-standard-2.dat', 'kitson-standard-2'),
    ('trams/kitson-standard-3.dat', 'kitson-standard-3'),
    ('trams/merryweather-standard-1.dat', 'merryweather-standard-1'),
    ('trams/merryweather-standard-2.dat', 'merryweather-standard-2'),
    ('trams/wilkinson-engine.dat', 'wilkinson-engine'),
]
STEAM_TRAM_DWELL = 1200
STEAM_TRAM_BASIS = (
    'Steam tram coal and water top-up. The bunker is 275-410 kg (fuel/steam-tram.md); the '
    'narrow-gauge manual-coaling case is 1,200 s and the same rate applies to a smaller bunker. '
    'All six engines share the same bunker class and no evidence distinguishes them, so this '
    'constant is the most plausible value. The earlier pass wrote 0 because the `tram` class was '
    'the electric tram class. ESTIMATE at rung 4.')
STEAM_TRAM_SOURCE = (
    'fuel/steam-tram.md section 4 (bunker 275-410 kg); wear-report-replenishment.md section 6 '
    '(narrow-gauge manual coaling 1,200 s)')


def dwell_correction_rows() -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    for rel, name in STEAM_TRAM_NAMES:
        out.append({
            'dat_file': rel, 'base_name': name, 'obj': 'vehicle',
            'field': 'replenishment_seconds', 'value': str(STEAM_TRAM_DWELL),
            'grade': 'ESTIMATE', 'basis': STEAM_TRAM_BASIS, 'source': STEAM_TRAM_SOURCE,
            'conversion': 'direct', 'method': 'extrapolated', 'confidence': 'low',
            'anchor': 'new', 'anchor_years': '',
            'comment': 'replenishment: 1200 s steam-tram coal and water; ESTIMATE rung 4',
            'class': 'tram.steam', 'class_scope': 'steam tram engine', 'class_share': '100.0',
            'status': 'approved', 'approved_by': USER, 'approved_date': DATE,
        })
    return out


# --- Sector classes -----------------------------------------------------------------------------
# The road, rail-diesel, steam and water classes are loaded from the sector class tables when the
# research files are present. Each row carries its own evidence; the loader only applies the rule
# and the dwell family. The tables are the research record; this module is the applied form.

SECTOR_FILES = [
    ('road', 'range-road-classes.csv'),
    ('rail-diesel', 'range-rail-diesel-classes.csv'),
    ('steam', 'range-steam-classes.csv'),
    ('water', 'range-water-classes.csv'),
]




def _slug(text: str) -> str:
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


def _rule_predicate(rule: str):
    parts = [p.strip() for p in rule.split(' and ') if p.strip()]
    preds = []
    for part in parts:
        if '>=' in part and part.startswith('intro_year'):
            year = int(part.split('>=')[1])
            preds.append(lambda v, y=year: v.intro_year >= y)
        elif '<=' in part and part.startswith('intro_year'):
            year = int(part.split('<=')[1])
            preds.append(lambda v, y=year: v.intro_year <= y)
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
                year = int(value)
                preds.append(lambda v, y=year: v.intro_year == y)
            else:
                preds.append(lambda v: False)
        else:
            preds.append(lambda v: False)
    return lambda v: all(p(v) for p in preds)


def _specificity(rule: str) -> int:
    score = 0
    for part in rule.split(' and '):
        part = part.strip()
        if part.startswith(('file=', 'name=')):
            score += 4
        elif part.startswith(('name_regex=', 'file_regex=')):
            score += 2
    return score


def _family(sector: str, name: str, duty: str = '') -> str:
    low = (name + ' ' + duty).lower()
    d = duty.lower()
    if sector == 'road':
        if 'steam' in low or 'goods wagon' in d or 'road locomotive' in d or 'traction' in low:
            return 'road.steam'
        if 'coach' in low or d == 'coach':
            return 'road.coach'
        if 'bus' in d:
            return 'road.bus'
        if 'lorry' in d or 'tractor' in d or 'artic' in d or 'goods' in d:
            return 'road.lorry'
        if 'van' in d or 'van' in low:
            return 'road.van'
        if 'taxi' in d:
            return 'road.van'
        return 'road.bus'
    if sector == 'rail-diesel':
        if 'narrow' in low:
            return 'rail.ng.diesel'
        if 'multiple unit' in low or 'dmu' in low or 'railcar' in low or 'railbus' in low:
            return 'rail.diesel.mu'
        return 'rail.diesel'
    if sector == 'steam':
        return 'rail.ng.steam' if 'narrow' in low else 'steam'
    return 'water'


def load_sector_tables(folder) -> None:
    import csv
    for sector, filename in SECTOR_FILES:
        path = folder / filename
        if not path.exists():
            continue
        with path.open('r', encoding='utf-8-sig', newline='') as fh:
            for row in csv.DictReader(fh):
                name = (row.get('class') or '').strip()
                rule = (row.get('matching_rule') or '').strip()
                if not name or not rule:
                    continue
                grade = (row.get('grade') or 'UNAVAILABLE').strip().upper()
                value = (row.get('capacity_value') or '').strip()
                unit = (row.get('capacity_unit') or '').strip()
                capacity = None
                if value and grade != 'UNAVAILABLE':
                    try:
                        capacity = float(value)
                    except ValueError:
                        capacity = None
                family = _family(sector, name, row.get('duty', ''))
                dwell = None
                dwell_basis = dwell_source = ''
                if sector == 'water':
                    # The user directed full-bunker endurance for ships on 2026-11-30, so the
                    # dwell is the full-bunker time, not the earlier top-up. A class without a
                    # stated full-bunker time carries no dwell row rather than a wrong one.
                    raw_dwell = (row.get('dwell_seconds') or '').strip()
                    if raw_dwell:
                        try:
                            dwell = int(round(float(raw_dwell)))
                        except ValueError:
                            dwell = None
                    notes = (row.get('notes') or '').strip()
                    if dwell and capacity:
                        if unit == 'tonnes_coal' or unit == 'tonnes':
                            rate = capacity / (dwell / 3600.0)
                        elif unit == 'litres':
                            rate = (capacity * 0.835 / 1000.0) / (dwell / 3600.0)
                        elif unit == 'm3':
                            rate = capacity * 0.835 / (dwell / 3600.0)
                        else:
                            rate = 0.0
                        dwell_basis = (f'Full-bunker time: {capacity:g} {unit} at '
                                       f'{rate:.1f} t/h = {dwell} s. {notes}').strip()
                    else:
                        dwell_basis = notes or 'Full-bunker replenishment time; see the class basis.'
                    dwell_source = ((row.get('source') or '') + '; wear-report-bunkering.md').strip('; ')
                note = (row.get('notes') or '').strip()
                conversion = (row.get('conversion') or '').strip()
                if not conversion:
                    conversion = ('usable fuel capacity / fuel_per_km; see the class basis'
                                  if capacity is not None else 'none')
                method = (row.get('method') or '').strip().lower()
                if not method:
                    method = 'derived' if capacity is not None else 'inherited'
                confidence = (row.get('confidence') or '').strip().lower()
                if not confidence:
                    confidence = 'medium' if capacity is not None else 'very low'
                comment = (f'range: {name}; {method}; {confidence} confidence'
                           + (f'; {note}' if note else ''))
                add(C(
                    key=f'{family}.{_slug(name)}',
                    scope=f'{name}; {row.get("duty", "")}; {row.get("era", "")}'.strip('; '),
                    match=_rule_predicate(rule),
                    capacity=capacity,
                    capacity_unit=(row.get('capacity_unit') or '').strip(),
                    grade=grade,
                    basis=(row.get('basis') or note or name),
                    source=(row.get('source') or ''),
                    conversion=conversion,
                    method=method,
                    confidence=confidence,
                    anchor=(row.get('anchor') or 'new').strip().lower(),
                    anchor_years=(row.get('anchor_years') or '').strip(),
                    comment=comment,
                    dwell=dwell,
                    dwell_basis=dwell_basis,
                    dwell_source=dwell_source,
                    dwell_grade='DERIVED',
                    dwell_method='derived',
                    dwell_confidence='medium',
                    dwell_comment=(f'replenishment: {dwell} s full bunker; wear-report-bunkering.md'
                                   if dwell is not None else ''),
                    specificity=_specificity(rule),
                    overwrite=(sector == 'water'),
                ))


load_sector_tables(__import__('pathlib').Path(__file__).resolve().parent)
CLASSES.sort(key=lambda c: c.specificity, reverse=True)

