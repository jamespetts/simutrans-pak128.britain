# -*- coding: utf-8 -*-
"""The availability class table: class values, component budgets and the overhaul netting.

Each class carries the component budget its report states, so the applied value is recomputed here
rather than copied: the value is `100 x A / (A + D - W)`, where `A` is active service, `D` the
downtime the report charges and `W` the scheduled works overhaul. The field excludes the works
overhaul because the engine charges it separately through `overhaul_month_tenths`; see the
convention in `New/ai/evidence-standards.md`.

The band is the report's low-high band shifted by the same number of points as the point value, so
that a band keeps its width when the overhaul is netted out.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class B:
    key: str
    name: str
    scope: str
    grade: str
    source: str
    # Budget, in the report's own unit. A is active service; D is the downtime the report charges.
    active: float | None = None
    downtime: float | None = None
    works: float = 0.0
    # The report's point value and band; flat when no band exists.
    point: float = 0.0
    low: float | None = None
    high: float | None = None
    method: str = 'derived'
    confidence: str = 'low'
    anchor: str = 'mid-life'
    anchor_years: str = ''
    conversion: str = 'Service-day equivalents: field = 100 x A / (A + D - W).'
    note: str = ''
    # Curve pairs, when the class has a fitted curve: (starting, minimum).
    pair: tuple[int, int] | None = None
    extra: dict = field(default_factory=dict)

    def value(self) -> int:
        if self.pair:
            return self.pair[0]
        if self.active and self.downtime is not None:
            return int(round(100.0 * self.active / (self.active + self.downtime - self.works)))
        return int(round(self.point))

    def minimum(self) -> int:
        if self.pair:
            return self.pair[1]
        return self.value()

    def delta(self) -> float:
        return self.value() - self.point

    def band(self) -> tuple[int | None, int | None]:
        d = self.delta()
        low = None if self.low is None else int(round(self.low + d))
        high = None if self.high is None else int(round(self.high + d))
        return low, high

    def basis(self, share: str) -> str:
        if self.pair:
            return self.note
        if self.active and self.downtime is not None:
            return (f'Active service {self.active:,.1f}; downtime {self.downtime:,.1f} less the '
                    f'{self.works:,.1f} works overhaul = '
                    f'{self.downtime - self.works:,.1f}. Field = 100 x {self.active:,.1f} / '
                    f'({self.active:,.1f} + {self.downtime - self.works:,.1f}) = {self.value()}. '
                    f'{self.note} Class {share}.')
        return f'{self.note} Class {share}.'


# --- Steam locomotives -------------------------------------------------------------------------
# wear-steam-availability-research.md section 5; A, D and W are hours a year, W is the overhaul
# column O of the report's table.
STEAM = [
    B('steam.A4', 'LNER A4', 'lner-a4.dat and the livery duplicate', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2700, 1685, 317, 61.6, 52.6, 70.9,
      note='21 classes cover 28 of the 364 steam sections; this is one of them.'),
    B('steam.castle', 'GWR Castle', 'gwr-castle.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2700, 1995, 268, 57.5, 48.1, 67.8),
    B('steam.princess', 'LMS Princess Royal', 'lms-princess-royal.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2700, 1910, 212, 58.6, 49.1, 68.8),
    B('steam.saint', 'GWR Saint', 'gwr-saint.dat and the superheated variant', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2700, 3358, 310, 44.6, 33.8, 58.3),
    B('steam.mn', 'SR Merchant Navy', 'sr-mn-4-6-2.dat and the rebuilt variant', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2700, 1551, 228, 63.5, 54.7, 72.6),
    B('steam.8p', 'BR Standard 8P', 'br-8p.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2700, 1512, 202, 64.1, 55.4, 73.1),
    B('steam.hall', 'GWR Hall', 'gwr-hall.dat and the Modified Hall', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2400, 1990, 181, 54.7, 44.7, 65.8),
    B('steam.black5', 'LMS Black Five', 'lms-stanier-5mt.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2400, 2205, 278, 52.1, 42.1, 63.6),
    B('steam.4300', 'GWR 4300', 'gwr-4300.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2400, 2862, 168, 45.6, 35.0, 58.9),
    B('steam.5mt', 'BR Standard 5MT', 'br-5mt.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2400, 1544, 223, 60.9, 51.9, 70.3),
    B('steam.28xx', 'GWR 28xx', 'gwr-2800.dat and the superheated variant', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 3000, 2704, 123, 52.6, 41.8, 65.3),
    B('steam.8f', 'LMS 8F', 'lms-stanier-8f.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 3000, 2158, 257, 58.2, 48.1, 69.1),
    B('steam.wd', 'WD Austerity 2-8-0', 'wd-austerity-2-8-0.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 3000, 1514, 203, 66.5, 57.9, 75.1),
    B('steam.9f', 'BR Standard 9F', 'br-9f.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 3000, 1753, 362, 63.1, 54.3, 72.2),
    B('steam.850', 'GWR 850', 'gwr-850.dat and the rebuilt variant', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 3000, 2409, 123, 55.5, 44.9, 67.3),
    B('steam.jinty', 'LMS Jinty 3F', 'lms-jinty.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 3000, 1767, 144, 62.9, 53.6, 72.7),
    B('steam.pannier', 'GWR Pannier Tank', 'gwr-panniertank.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 3000, 1767, 144, 62.9, 53.6, 72.7),
    B('steam.hunslet', 'Hunslet quarry tank', 'the five Hunslet industrial tanks', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2000, 1765, 76, 53.1, 43.5, 64.3),
    B('steam.fairlie', 'Ffestiniog Double Fairlie', 'double-fairlie.dat and the superheated variant',
      'ESTIMATE', 'wear-steam-availability-research.md section 5', 2000, 1787, 86, 52.8, 43.2, 64.1),
    B('steam.manning', 'Manning Wardle 2-6-2T', 'manning-wardle-2-6-2t.dat and the superheated variant',
      'ESTIMATE', 'wear-steam-availability-research.md section 5', 2000, 1499, 86, 57.2, 47.7, 67.8),
    B('steam.garrett', 'Garrett NGG16', 'garrett-ngg16.dat', 'ESTIMATE',
      'wear-steam-availability-research.md section 5', 2000, 1217, 86, 62.2, 53.1, 71.8),
]

# --- Rail traction -------------------------------------------------------------------------------
# wear-rail-traction-availability-research.md section 5.2; hours a year, W is the Works column.
TRACTION = [
    B('traction.D1', 'D1 Type 1 diesel, shunting and light mixed traffic',
      'diesel locomotives at or below 746 kW: Classes 09, 15, 16, 17, 20, 10800', 'DERIVED',
      'wear-rail-traction-availability-research.md section 5.2', 1250, 270.2, 20.8, 82.2, 75, 89),
    B('traction.D3', 'D3 Type 3 diesel, main-line mixed traffic',
      'diesel locomotives 1,119-1,491 kW: 10000, SR CC, 33, 35, 37, 40, 28-2', 'DERIVED',
      'wear-rail-traction-availability-research.md section 5.2', 1157, 264.3, 28.0, 81.4, 73, 89),
    B('traction.D4b', 'D4b Type 4 diesel, main-line express and mixed',
      'Classes 43, 43Rear, 45, 47, 50 and 52, except the Class 47 anchor', 'DERIVED',
      'wear-rail-traction-availability-research.md section 5.2', 1412, 278.3, 13.4, 83.5, 76, 91),
    B('traction.D5', 'D5 Type 5 diesel, heavy main-line',
      'Classes 55, 56, 58, 60 and 62', 'DERIVED',
      'wear-rail-traction-availability-research.md section 5.2', 2143, 329.5, 28.5, 86.7, 81, 92),
    B('traction.EL3', 'EL3 AC electric locomotive, tap-changer and mercury-arc',
      'Classes 81, 83, 85 and 86', 'DERIVED',
      'wear-rail-traction-availability-research.md section 5.2', 1956, 289.0, 47.3, 87.1, 83, 91),
    B('traction.EL4', 'EL4 AC electric locomotive, thyristor, express',
      'Classes 87, 88, 89, 90, 91 and 92', 'DERIVED',
      'wear-rail-traction-availability-research.md section 5.2', 2740, 319.6, 66.3, 89.6, 86, 93),
    B('traction.MU1', 'MU1 First-generation DMU', 'diesel multiple units introduced before 1960',
      'DERIVED', 'wear-rail-traction-availability-research.md section 5.2',
      2222, 323.5, 36.5, 87.3, 83, 92),
    B('traction.MU2', 'MU2 BR-era DMU', 'diesel multiple units introduced 1960-1999', 'DERIVED',
      'wear-rail-traction-availability-research.md section 5.2', 2382, 258.6, 24.5, 90.2, 85, 94),
    B('traction.MU3', 'MU3 Modern DMU and bi-mode',
      'diesel multiple units introduced 2000 or later', 'DERIVED',
      'wear-rail-traction-availability-research.md section 5.2', 2012, 297.1, 42.4, 87.1, 81, 89),
    B('traction.MU4', 'MU4 First-generation EMU',
      'electric multiple units introduced before 1960 outside London Underground', 'DERIVED',
      'wear-rail-traction-availability-research.md section 5.2', 2222, 263.5, 36.5, 89.4, 87, 94,
      note='The BR stock-and-under-repair returns give 92.5 over five dates 1959 to March 1961 '
           '(wear-electric-era-escalation.md); that measure includes the works overhaul and is a '
           'cross-check, not the applied value.'),
    B('traction.MU5', 'MU5 BR-era EMU',
      'electric multiple units introduced 1960-1999 outside London Underground', 'DERIVED',
      'wear-rail-traction-availability-research.md section 5.2', 2382, 208.6, 24.5, 91.9, 88, 95),
    B('traction.MU6', 'MU6 Modern EMU', 'electric multiple units introduced 2000 or later',
      'DERIVED', 'wear-rail-traction-availability-research.md section 5.2',
      1610, 259.4, 33.9, 86.1, 80, 88),
    B('traction.TR1', 'TR1 Steam tram', 'steam trams: Kitson standard 1-3, Merryweather 1-2, Wilkinson',
      'ESTIMATE', 'wear-rail-traction-availability-research.md section 5.2',
      2500, 1364.2, 44.5, 64.7, 60, 70),
    B('traction.TR2', 'TR2 Early electric tram, works-overhaul regime',
      'electric trams introduced before 1950', 'DERIVED',
      'wear-rail-traction-availability-research.md section 5.2', 3429, 167.6, 61.1, 95.3, 93, 97),
    B('traction.TR4', 'TR4 Modern light rail', 'electric trams and light rail vehicles introduced 1990 or later',
      'ESTIMATE', 'wear-rail-traction-availability-research.md section 5.2',
      3000, 380.9, 20.5, 88.7, 86, 91),
]

# --- Rail carriages and wagons -------------------------------------------------------------------
# wear-rail-unpowered-availability-research.md section 5; days a year. A is the active service days,
# that is worked days less the downtime, so that field = 100 x A / (A + D - W).
UNPOWERED = [
    B('unpowered.gwr-main', 'Grouping GWR main-line',
      'main-line carriage blocks introduced 1923-1947 in gwr-* files', 'ESTIMATE',
      'wear-rail-unpowered-availability-research.md section 5', 311.8, 18.2, 10.2, 94.5, 89.6, 96.9),
    B('unpowered.mk12-main', 'Mk 1/2 main-line',
      'main-line carriage blocks introduced 1948-1975', 'ESTIMATE',
      'wear-rail-unpowered-availability-research.md section 5', 305.6, 24.4, 14.4, 92.6, 85.1, 96.9),
    B('unpowered.mk12-sub', 'Mk 1/2 suburban',
      'suburban carriage blocks introduced 1948-1975', 'ESTIMATE',
      'wear-rail-unpowered-availability-research.md section 5', 295.6, 24.4, 14.4, 92.4, 84.6, 96.8),
    B('unpowered.mk12-cat', 'Mk 1/2 catering and sleeping',
      'catering and sleeping carriage blocks introduced 1948-1975', 'ESTIMATE',
      'wear-rail-unpowered-availability-research.md section 5', 255.6, 24.4, 14.4, 91.3, 82.4, 96.4),
    B('unpowered.mk34-main', 'Mk 3/4 main-line',
      'main-line carriage blocks introduced 1976-1999', 'ESTIMATE',
      'wear-rail-unpowered-availability-research.md section 5', 305.0, 25.0, 18.0, 92.4, 87.3, 95.5),
    B('unpowered.wagon-steel', 'Steel open and mineral wagon',
      'steel open wagons: bulk-16t, long-20t, piece-16t, piece-bogie', 'ESTIMATE',
      'wear-rail-unpowered-availability-research.md section 5', 340.5, 24.5, 0.0, 93.3, 92.9, 93.8,
      note='The wagon downtime is the measured 1951-55 stock under or awaiting repair; it carries '
           'no separate works term, so nothing is netted.'),
]

# --- Ships and canal craft -----------------------------------------------------------------------
# wear-ship-availability-research.md section 5; service days a year. W is the four-yearly special
# survey, which is the classification-society works event the engine charges as the overhaul. The
# annual refit, annual survey and docking are routine and stay in the field.
SHIPS = [
    B('ship.passenger-liner', 'Passenger liner', 'SSGreatWestern, SSGreatBritain, SSGreatEastern, RMSColumba and their mail variants',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 340, 49.0, 7.0, 87.4, 84, 92),
    B('ship.deep-sea-cargo-1914', 'Deep-sea cargo steamer, 1914-1945', 'ClanLineSteamer*',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 350, 24.0, 7.0, 93.6, 90, 96),
    B('ship.deep-sea-cargo-1945', 'Deep-sea cargo steamer, 1945-1961', 'ClanLineSteamer*',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 350, 24.25, 5.25, 93.5, 90, 96),
    B('ship.coastal-passenger-1850', 'Coastal passenger steamer, 1850-1914',
      'PSComet, IronPaddleSteamer, WoodenPaddleSteamer, PSPremier, PSIndustry, ChannelPaddleSteamer and the other passenger steamers',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 280, 25.7, 7.0, 91.6, 86, 95),
    B('ship.coastal-passenger-1914', 'Coastal passenger steamer, 1914-1945',
      'as 1850-1914', 'ESTIMATE', 'wear-ship-availability-research.md section 5',
      280, 24.7, 7.0, 91.9, 87, 95),
    B('ship.coastal-passenger-1945', 'Coastal passenger steamer, 1945-1976',
      'as 1850-1914', 'ESTIMATE', 'wear-ship-availability-research.md section 5',
      280, 25.25, 5.25, 91.7, 88, 95),
    B('ship.coastal-cargo-1850', 'Coastal cargo steamer, 1850-1914', 'ClydePuffer*, ClydeCargoSteamer, SeineNetterSteam',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 330, 27.7, 7.0, 92.3, 87, 95),
    B('ship.coastal-cargo-1914', 'Coastal cargo steamer, 1914-1945', 'as 1850-1914',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 330, 26.7, 7.0, 92.5, 88, 95),
    B('ship.coastal-cargo-1945', 'Coastal cargo steamer, 1945-1975', 'as 1850-1914',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 330, 27.25, 5.25, 92.4, 89, 95),
    B('ship.motor-cargo-1945', 'Motor cargo ship, 1945-1976', 'Handysize*, TTEuropeanFreight, POSuperEuropeanFreight',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 350, 25.25, 5.25, 93.3, 90, 96),
    B('ship.motor-cargo-1976', 'Motor cargo ship, 1976-2026', 'as 1945-1976', 'DERIVED',
      'wear-ship-availability-research.md section 5', 365, 10.3, 0.0, 97.2, 96, 98,
      note='Measured off-hire of 2.82 per cent of ownership days; the special survey is inside the '
           'measure and no split exists.'),
    B('ship.sailing-1750', 'Sailing vessel, deep-sea', 'BrigHull, SchoonerHull, ClipperHull, WindjammerHull, EastIndiamanHull, Dogger, Fifie',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 340, 28.25, 6.25, 92.3, 90, 95),
    B('ship.diesel-ferry-1945', 'Diesel ferry, 1945-1976',
      'MerseyFerry, Island, Loch, TyneFerry, SealinkHorsa, MVBalmoral and the other ferries',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 340, 40.25, 5.25, 89.4, 86, 92),
    B('ship.diesel-ferry-1976', 'Diesel ferry, 1976-2026', 'as 1945-1976', 'ESTIMATE',
      'wear-ship-availability-research.md section 5', 340, 30.2, 4.2, 91.8, 89, 95),
    B('ship.river-steamer', 'River steamer', 'IronRiverSteamer, SteelRiverSteamer, LargeSteelRiverSteamer, WoodenRiverSteamer',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 300, 25.7, 7.0, 92.1, 87, 95),
    B('ship.narrowboat-horse', 'Narrowboat, horse and butty',
      'WoodenHullUnpoweredNarrowboat*, CompositeHullUnpoweredNarrowboat*, SteelHullUnpoweredNarrowboat*, MarketNarrowboat',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 300, 19.0, 0.0, 94.0, 90, 97),
    B('ship.narrowboat-steam', 'Narrowboat, steam', 'SteamNarrowboat*, SteamNarrowboatTug',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 300, 26.0, 5.0, 92.0, 88, 95),
    B('ship.narrowboat-diesel', 'Narrowboat, diesel', 'SemiDieselNarrowboat*, DieselNarrowboat*',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 300, 22.6, 0.0, 93.0, 89, 96),
    B('ship.wide-barge-motor', 'Wide barge, motor', 'DieselBarge*, LightweightDieselBarge*',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 310, 23.3, 0.0, 93.0, 89, 96),
    B('ship.wide-barge-sail', 'Wide barge, sail', 'ThamesSailingBarge*',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 280, 21.0, 0.0, 93.0, 89, 96),
    B('ship.keel', 'Keel', 'HumberKeel*', 'ESTIMATE',
      'wear-ship-availability-research.md section 5', 280, 21.0, 0.0, 93.0, 89, 96),
    B('ship.wherry', 'Wherry', 'NorfolkWherry*, skiff-wherry-*', 'ESTIMATE',
      'wear-ship-availability-research.md section 5', 270, 21.0, 0.0, 92.8, 89, 96),
    B('ship.dumb-barge-wide', 'Dumb barge, wide', 'WoodenHullDumbBarge*, SteelHullDumbBarge*, TugBarge*',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 320, 19.3, 0.0, 94.3, 91, 97),
    B('ship.dumb-barge-canal', 'Dumb barge, canal', 'BoxBoat*, TubBoat*, Flyboat*, MarketBarge, PacketBarge',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 300, 21.0, 0.0, 93.5, 89, 96),
    B('ship.tug', 'Tug', 'WoodenPaddleTug, IronSteamTug, SteamBargeTug, DieselTug, BantamPusher',
      'ESTIMATE', 'wear-ship-availability-research.md section 5', 340, 23.7, 0.0, 93.5, 89, 96),
]

# --- Aircraft ------------------------------------------------------------------------------------
# wear-aircraft-availability-research.md sections 4 and 10 (revision of 2026-11-30). A is
# active-service hours a year and D is the ROUTINE downtime: the base (C or A) check stays in,
# because the user has directed that the overhaul field represents a MAJOR works event; the heavy
# check - the D or structural visit - is netted out and is zero for the piston classes, whose
# evidence shows no multi-year airframe visit. D = N routine days x hours per service day.
AIRCRAFT = [
    B('air.piston', 'Piston airliner', 'DC-2/3/4, C-54, L-049, Ambassador, Bristol 170, Viking',
      'ESTIMATE', 'wear-aircraft-availability-research.md sections 4 and 10',
      1710, 30.3 * 5.7, 0.0, 90.8, 86.1, 94.3),
    B('air.large-piston', 'Large piston', 'DC-6/6B, DC-7/7C, L-1049C/G, L-1649, Boeing 377',
      'ESTIMATE', 'wear-aircraft-availability-research.md sections 4 and 10',
      2790, 42.3 * 9.3, 0.0, 87.6, 82.2, 92.3),
    B('air.turboprop', 'Turboprop', 'Viscount, F27/F50, ATP, ATR 42/72, Vanguard, Britannia, Electra',
      'ESTIMATE', 'wear-aircraft-availability-research.md sections 4 and 10',
      2400, 17.2 * 8.0, 0.0, 94.6, 90.4, 96.4,
      note='The ATR structural check is netted; the Viscount-era members have no evidenced heavy '
           'visit and their value would be the un-netted 93.5.'),
    B('air.narrowbody-1', 'Narrow-body jet, first generation', 'Comet, Caravelle, Convair 880/990, 727, Trident, One-Eleven, DC-8',
      'ESTIMATE', 'wear-aircraft-availability-research.md sections 4 and 10',
      2250, 19.9 * 7.5, 0.0, 93.8, 90.2, 96.2),
    B('air.narrowbody-modern', 'Narrow-body jet, modern', 'A318/A319/A320/A321, 737, BAE 146, Embraer',
      'DERIVED', 'wear-aircraft-availability-research.md sections 4 and 10',
      2804, 6.77 * 7.9, 0.0, 98.1, 96.1, 98.8,
      confidence='medium',
      note='The Aircraft Commerce A320 budget states 355 operating days and 10 days of downtime a '
           'year; the C8/D heavy event, 30 days every 9 years, is netted. Medium confidence for the '
           'A320-family members, low for the 737, BAE 146 and Embraer members.'),
    B('air.widebody', 'Wide-body jet', '707, 747, 787, Tristar, VC10, Concorde',
      'ESTIMATE', 'wear-aircraft-availability-research.md sections 4 and 10',
      3840, 18.3 * 12.0, 0.0, 94.6, 91.1, 96.5),
]

# --- Horse and human-powered ---------------------------------------------------------------------
# wear-bio-availability-research.md. No works overhaul: the horse's downtime is farriery, lameness
# and illness, and the engine's overhaul for a horse is its replacement.
BIO = [
    B('bio.heavy', 'Heavy draught horse', 'Shire, Clydesdale, Irish Draught, Friesian double (7 objects)',
      'ESTIMATE', 'wear-bio-availability-research.md', None, None, 0, 96.4, 93.5, 97.9,
      method='derived', confidence='very low'),
    B('bio.stage-coach', 'Stage-coach horse', 'the four road-horse coach objects (4 objects)',
      'ESTIMATE', 'wear-bio-availability-research.md', None, None, 0, 95.7, 93.2, 96.9,
      method='derived', confidence='very low'),
    B('bio.tram', 'Tram horse', 'tram-horse-* (6 objects)', 'ESTIMATE',
      'wear-bio-availability-research.md', None, None, 0, 95.1, 93.0, 96.8,
      method='derived', confidence='very low'),
    B('bio.canal', 'Canal boat horse', 'BoatHorsesSingle, BoatHorsesFly (2 objects)', 'ESTIMATE',
      'wear-bio-availability-research.md', None, None, 0, 96.5, 93.5, 98.1,
      method='derived', confidence='very low'),
    B('bio.omnibus', 'Horse-drawn omnibus', 'OmnibusSingle, omnibus-single-small, OmnibusDoubleGardenseat and the knifeboard pair',
      'DERIVED', 'wear-bio-availability-research.md', None, None, 0, 80.0, None, None,
      method='derived', confidence='medium'),
]

# --- London Underground ---------------------------------------------------------------------------
# wear-underground-availability-research.md section 5.2; hours a year, W is the Heavy (lift and
# heavy overhaul) column.
UNDERGROUND = [
    B('ug.U6', 'U6 1959/62 stock', '1959-tube-stock', 'ESTIMATE',
      'wear-underground-availability-research.md section 5.2', 3636, 508.8, 26.5, 88, 83, 94),
    B('ug.U7', 'U7 1967 stock', '1967-tube-stock', 'ESTIMATE',
      'wear-underground-availability-research.md section 5.2', 3636, 428.3, 26.5, 89, 85, 94),
    B('ug.U8', 'U8 1973 stock', '1973-tube-stock', 'ESTIMATE',
      'wear-underground-availability-research.md section 5.2', 3636, 423.9, 26.5, 90, 85, 94),
    B('ug.U10', 'U10 1992 stock', '1992-tube-stock', 'ESTIMATE',
      'wear-underground-availability-research.md section 5.2', 3636, 401.7, 18.9, 90, 86, 95),
    B('ug.U11', 'U11 1995/96 stock', '1995-tube-stock', 'ESTIMATE',
      'wear-underground-availability-research.md section 5.2', 3636, 375.2, 18.9, 91, 87, 95),
    B('ug.U12', 'U12 2009 stock', '2009-tube-stock', 'ESTIMATE',
      'wear-underground-availability-research.md section 5.2', 3636, 379.6, 18.9, 91, 86, 95),
    B('ug.S4', 'S4 A, C and D stock', 'lul-a-stock, lul-c-stock, lul-d-stock', 'ESTIMATE',
      'wear-underground-availability-research.md section 5.2', 3429, 433.3, 25.0, 89, 84, 94),
    B('ug.S5', 'S5 S stock', 'lul-s-stock', 'ESTIMATE',
      'wear-underground-availability-research.md section 5.2', 3429, 374.8, 17.8, 90, 86, 95),
]

# --- Trams 1950-1989 ------------------------------------------------------------------------------
# wear-tram-1950-1989-availability-research.md section "Component budget"; hours a year, W is the
# body overhaul (40 h). The bogie overhaul (27 h) is a sub-assembly overhaul and stays.
TRAM = [
    B('tram.blackpool', 'Blackpool traditional electric fleet, 1950-1989',
      '2000-Blackpool-Balloon, Brush, Coronation, Progress Twin power and trailer, Jubilee, Centenary',
      'ESTIMATE', 'wear-tram-1950-1989-availability-research.md', 2100, 206, 40, 91, 88, 94),
]

# --- Road ----------------------------------------------------------------------------------------
# wear-road-availability-research.md "Recommended values". The road budgets already exclude the
# Aldenham overhaul, so nothing is netted.
ROAD = [
    B('road.london-bus', 'London-type diesel bus, 1947-1986',
      'liverytype[0] begins LT or London; diesel; passenger; name without coach; introduced 1947-1986',
      'ESTIMATE', 'wear-road-availability-research.md Recommended values', None, None, 0, 89, 87, 94,
      method='derived', confidence='low', anchor='fleet-average', anchor_years='1977'),
    B('road.brs-lorry', 'BRS-type rigid lorry, 1945-1960',
      'goods; engine fitted; rigid; introduced 1945-1960', 'ESTIMATE',
      'wear-road-availability-research.md Recommended values', None, None, 0, 87, 84, 92,
      method='derived', confidence='low', anchor='fleet-average', anchor_years='1956'),
    B('road.rigid-pre45', 'Rigid lorry, pre-1945', 'goods; engine fitted; rigid; introduced before 1945',
      'ESTIMATE', 'wear-road-availability-research.md Recommended values', None, None, 0, 94, None, None,
      method='derived', confidence='very low', anchor='fleet-average', anchor_years='pre-1939'),
]

# --- Measured anchors with a fitted curve ----------------------------------------------------------
# wear-diesel-availability-curves.md. The pair is the curve at the cycle start and at the overhaul
# interval; the overhaul is inside the fleet measure and is not netted, which double counts at most
# 0.4 per cent of time.
MODERN = [
    B('modern.class47', 'BR Class 47, main-line express and mixed (Class 47 curve)',
      'BR-Class47', 'DERIVED', 'wear-diesel-availability-curves.md',
      point=76, low=65, high=76, method='derived', confidence='low', anchor='new',
      pair=(76, 71),
      note='Class 47 curve A(age) = 75.82 - 0.274 x age, fitted to the 1965 fleet count (75 at age 3) '
           'and the EWS average (65 at age 39.5); 76 at the cycle start and 71 at the 7-year '
           'overhaul interval. The 0.8-month overhaul is inside the measure.'),
    B('modern.class66', 'BR Class 66, heavy freight (Class 66 curve)',
      'BR-Class66', 'STATED', 'wear-diesel-availability-curves.md',
      point=95, low=92, high=95, method='derived', confidence='low', anchor='new',
      pair=(95, 93),
      note='Class 66 curve A(age) = 95 - 0.12 x age, fitted to the guarantee (95) and the 2023 '
           'headline (92 at age 25); 95 at the cycle start and 93 at the 18-year overhaul interval '
           '(21,027 game km). The overhaul is inside the measure.'),
    B('traction.EL1', 'EL1 DC electric locomotive, heavy rail',
      'ES1, EF1, EE1, EM1, EM2, SR CC, 71, 73', 'DERIVED',
      'wear-electric-era-escalation.md', None, None, 0, 90.7, None, None,
      method='derived', confidence='medium', anchor='fleet-average', anchor_years='1956-1961',
      note='BR stock-and-under-repair returns at nine dates 1956 to March 1961, before the AC fleet '
           'existed, so the population is the DC class; the mean of 90.7 includes works overhauls '
           'and the overhaul is not netted.'),
]

# --- Interpolated rows ---------------------------------------------------------------------------
# wear-availability-interpolations.csv. The point and band are the register's, shifted by the mean
# movement of the anchors the row names, so that a value placed between two netted anchors moves
# with them.
INTERP = [
    ('bus', 'Provincial diesel double-deck bus', 'road', 88, 87, 94, (), 'low'),
    ('bus', 'Provincial diesel single-deck bus', 'road', 89, 87, 94, (), 'low'),
    ('bus', 'Early petrol double-deck bus', 'road', 87, 87, 94, (), 'low'),
    ('bus', 'Early petrol single-deck bus', 'road', 88, 87, 94, (), 'low'),
    ('bus', 'Modern double-deck bus', 'road', 92, 87, 94, (), 'low'),
    ('bus', 'Modern single-deck bus', 'road', 93, 87, 94, (), 'low'),
    ('coach', 'Coach', 'road', 90, 87, 94, (), 'low'),
    ('bus', 'Trolleybus', 'road', 90, 87, 94, (), 'low'),
    ('lorry', 'Rigid lorry, 1961-2026', 'road', 91, 87, 94, (), 'low'),
    ('lorry', 'Articulated lorry', 'road', 90, 87, 94, (), 'low'),
    ('van', 'Van', 'road', 92, 87, 94, (), 'low'),
    ('trailer', 'Motor trailer', 'road', 94, 87, 94, (), 'very low'),
    ('steam-road', 'Steam road wagon', 'road', 88, 87, 94, (), 'very low'),
    ('horse-vehicle', 'Horse-drawn passenger vehicle', 'road', 90, 87, 94, ('bio.omnibus',), 'very low'),
    ('horse-vehicle', 'Horse-drawn cart', 'road', 90, 87, 94, (), 'very low'),
    ('horse-vehicle', 'Horse-drawn vehicle (stage coach, hackney cab, wagon, narrowboat)', 'road',
     90, 87, 94, ('bio.omnibus',), 'very low'),
    ('rail-diesel-loco', 'D2 Type 2 diesel', 'traction', 81, 81, 87, ('traction.D1', 'traction.D3'), 'low'),
    ('rail-diesel-loco', 'D4a pilot-scheme Type 4 diesel', 'traction', 81, 81, 87,
     ('traction.D3', 'traction.D4b'), 'low'),
    ('rail-diesel-loco', 'D6 Class 57', 'traction', 82, 81, 87, ('traction.D4b',), 'low'),
    ('rail-diesel-loco', 'D6 Class 67', 'traction', 90, 81, 95, ('modern.class66',), 'low'),
    ('rail-diesel-loco', 'D7 Class 68', 'traction', 93, 81, 99, ('modern.class66',), 'low'),
    ('rail-diesel-loco', 'D7 Class 70', 'traction', 92, 81, 99, ('modern.class66',), 'low'),
    ('rail-electric-loco', 'EL2 Underground electric locomotive', 'traction', 88, 88, 91,
     ('ug.U6', 'ug.U12'), 'low'),
    ('rail-mu', 'MU7 tube and metro stock', 'traction', 89, 88, 91, ('ug.U6', 'ug.U12'), 'low'),
    ('tram', 'TR3 1950-1989 electric tram', 'traction', 91, 88, 94, ('traction.TR2', 'traction.TR4'), 'low'),
    ('rail-carriage', 'Victorian main-line carriage', 'unpowered', 92, 91.3, 94.5, ('unpowered.mk12-main',), 'low'),
    ('rail-carriage', 'Victorian suburban carriage', 'unpowered', 92.5, 91.3, 94.5, ('unpowered.mk12-sub',), 'low'),
    ('rail-carriage', 'Victorian catering and sleeping carriage', 'unpowered', 92, 91.3, 94.5,
     ('unpowered.mk12-main',), 'low'),
    ('rail-carriage', 'Edwardian main-line carriage', 'unpowered', 93, 91.3, 94.5,
     ('unpowered.gwr-main', 'unpowered.mk12-main'), 'low'),
    ('rail-carriage', 'Edwardian suburban carriage', 'unpowered', 93.2, 91.3, 94.5,
     ('unpowered.gwr-main', 'unpowered.mk12-sub'), 'low'),
    ('rail-carriage', 'Edwardian catering and sleeping carriage', 'unpowered', 92.5, 91.3, 94.5,
     ('unpowered.gwr-main', 'unpowered.mk12-cat'), 'low'),
    ('rail-carriage', 'Grouping suburban carriage', 'unpowered', 94, 91.3, 94.5,
     ('unpowered.gwr-main',), 'low'),
    ('rail-carriage', 'Grouping catering and sleeping carriage', 'unpowered', 93.5, 91.3, 94.5,
     ('unpowered.gwr-main',), 'low'),
    ('rail-carriage', 'Mk 1/2 parcels carriage', 'unpowered', 92, 91.3, 94.5,
     ('unpowered.mk12-main',), 'low'),
    ('rail-carriage', 'Mk 3/4 suburban carriage', 'unpowered', 92.4, 91.3, 94.5,
     ('unpowered.mk34-main',), 'low'),
    ('rail-carriage', 'Mk 3/4 catering and sleeping carriage', 'unpowered', 91.5, 91.3, 94.5,
     ('unpowered.mk12-cat', 'unpowered.mk34-main'), 'low'),
    ('rail-carriage', 'Modern main-line carriage', 'unpowered', 93, 91.3, 94.5,
     ('unpowered.mk34-main',), 'low'),
    ('rail-carriage', 'Modern suburban carriage', 'unpowered', 93.5, 91.3, 94.5,
     ('unpowered.mk34-main',), 'low'),
    ('rail-wagon', 'Wooden wagon', 'unpowered', 92, 91.3, 94.5, ('unpowered.wagon-steel',), 'low'),
    ('rail-wagon', 'Container and flat wagon', 'unpowered', 94, 91.3, 94.5, ('unpowered.wagon-steel',), 'low'),
    ('rail-wagon', 'Hopper wagon', 'unpowered', 93.5, 91.3, 94.5, ('unpowered.wagon-steel',), 'low'),
    ('rail-wagon', 'Tank wagon', 'unpowered', 93, 91.3, 94.5, ('unpowered.wagon-steel',), 'low'),
    ('rail-wagon', 'Livestock wagon', 'unpowered', 93, 91.3, 94.5, ('unpowered.wagon-steel',), 'low'),
    ('rail-wagon', 'Brake van', 'unpowered', 94, 91.3, 94.5, ('unpowered.wagon-steel',), 'low'),
    ('rail-wagon', 'Parcel and milk wagon', 'unpowered', 93, 91.3, 94.5, ('unpowered.wagon-steel',), 'low'),
    ('ship', 'Fast craft', 'ship', 92, 87, 97, ('ship.diesel-ferry-1976', 'ship.motor-cargo-1976'), 'low'),
    ('ship', 'Hovercraft', 'ship', 90, 87, 97, ('ship.diesel-ferry-1976',), 'low'),
    ('aircraft', 'Pre-1945 aircraft', 'air', 88, 87.6, 97.2, ('air.piston',), 'low'),
    ('aircraft', 'Light aircraft', 'air', 92, 87.6, 97.2, ('air.piston', 'air.turboprop'), 'low'),
    ('aircraft', 'Airship', 'air', 58, 45, 71, (), 'very low'),
    ('horse-animal', 'Rail shunting horse', 'bio', 96, 95.1, 96.5, ('bio.heavy', 'bio.tram'), 'low'),
    ('horse-animal', 'Narrow-gauge line horse', 'bio', 96, 95.1, 96.5, ('bio.heavy', 'bio.tram'), 'low'),
    ('horse-animal', 'Pack horse', 'bio', 95.5, 95.1, 96.5, ('bio.tram', 'bio.stage-coach'), 'low'),
    ('horse-animal', 'Pony', 'bio', 95.2, 95.1, 96.5, ('bio.tram',), 'low'),
    ('human', 'Post boy', 'bio', 95, 95, 96.5, ('bio.tram',), 'very low'),
    ('human', 'Livestock drover', 'bio', 95, 95, 96.5, ('bio.tram',), 'very low'),
    ('human', 'Skiff wherry', 'bio', 95, 95, 96.5, ('bio.tram',), 'very low'),
    ('human', 'Bicycle', 'bio', 95, 95, 96.5, ('bio.tram',), 'very low'),
    ('rail-mu', 'U1-U5 pre-1959 tube stock', 'ug', 88, 88, 91, ('ug.U6',), 'low'),
    ('rail-mu', 'U9 1983 stock', 'ug', 90, 88, 91, ('ug.U8', 'ug.U10'), 'low'),
    ('rail-mu', 'S1-S3 pre-1960 sub-surface stock', 'ug', 88.5, 88, 91, ('ug.S4',), 'low'),
    ('rail-mu', 'M1 and M2 Metropolitan and District stock', 'ug', 88, 88, 91, ('ug.U6', 'ug.S4'), 'low'),
    ('rail-electric-loco', 'L1 Underground electric locomotives', 'ug', 88, 88, 91, ('ug.U6',), 'low'),
]

BUDGETS = {b.key: b for b in STEAM + TRACTION + UNPOWERED + SHIPS + AIRCRAFT + BIO + UNDERGROUND
           + TRAM + ROAD + MODERN}
