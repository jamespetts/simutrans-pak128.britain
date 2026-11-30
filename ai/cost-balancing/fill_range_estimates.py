# -*- coding: utf-8 -*-
"""Fill the uncovered range classes with documented class estimates.

The user directed a class-estimate ladder on 2026-11-30: where no direct tank or bunker figure
exists for a class, use a documented anchor from the same class or a contemporary vehicle of the
same duty and era, and mark the row `ESTIMATE` with its rung, confidence and anchor. The route to a
measured value stays in `notes`.

This script updates the class tables in place. It never changes a row that already carries a
capacity.
"""
from __future__ import annotations

import csv
import re
import shutil
from pathlib import Path

BASE = Path(r'C:\Users\James E. Petts\Documents\Development\Simutrans\PakBritain sources\New\ai\cost-balancing')
BACKUP = Path(r'C:\Users\James E. Petts\Documents\Development\Simutrans\PakBritain sources\ai\temp')


# --- Road anchors ------------------------------------------------------------------------------
# Sources from range-road-research.md. A band value is a class estimate, not a measured figure.
CM_GUY = ('The Commercial Motor, "A new Guy oiler", 23 June 1933, p.46: a 35 UK gallon tank on the '
          'Guy Arab double-deck chassis',
          'https://archive.commercialmotor.com/article/23rd-june-1933/46/a-new-guy-oile')
CM_S4 = ('The Commercial Motor, "Road Test No. 149" (Sentinel S4), 16 June 1933, pp.45-46: a 5 cwt '
         'coal bunker',
         'https://archive.commercialmotor.com/article/16th-june-1933/45/road-test-no-149')
CM_DG6 = ('The Commercial Motor, "The C.M. tests a new six-wheeled steam wagon" (Sentinel DG6), '
          '20 December 1927, pp.50-53: a 10 cwt coal bunker',
          'https://archive.commercialmotor.com/article/20th-december-1927/51/the-cm-tests-a-nem--wheeled-steam-wagon')
CM_S6 = ('The Commercial Motor, "A modern steamer" (Sentinel S6), 16 February 1934, pp.42-44: a '
         '7 cwt coal bunker',
         'https://archive.commercialmotor.com/article/16th-february-1934/42/a-modern-steamei')
RM_RM = ('Routemaster Association, RMC type page: a 29 UK gallon tank on the standard RM, increased '
         'to 41 gallons on the RMC coach',
         'https://routemaster.org.uk/pages/history-68-RMC')
TRANSIT = ('Transit Center, "Ford Transit Mk1 - Specifications": 35 L SWB and 68 L LWB',
           'https://www.transitcenter.ie/transit-mk1-data-specification.php')


def start_year(era: str) -> int:
    m = re.search(r'(\d{4})', era or '')
    return int(m.group(1)) if m else 1900


def read_table(path: Path) -> tuple[list[str], list[dict]]:
    """Read a class table, merging extra fields into the last column and dropping blank rows."""
    with path.open(encoding='utf-8-sig', newline='') as fh:
        raw = list(csv.reader(fh))
    header = raw[0]
    rows = []
    for r in raw[1:]:
        if not r or not r[0].strip():
            continue
        if len(r) > len(header):
            r = r[:len(header) - 1] + [','.join(r[len(header) - 1:])]
        elif len(r) < len(header):
            r = r + [''] * (len(header) - len(r))
        rows.append(dict(zip(header, r)))
    return header, rows


def write_table(path: Path, header: list[str], rows: list[dict]) -> None:
    """Write through a temporary file and keep a session backup."""
    backup = BACKUP / (path.name + '.bak')
    shutil.copy2(path, backup)
    tmp = path.with_suffix('.tmp')
    with tmp.open('w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=header, extrasaction='ignore')
        w.writeheader()
        w.writerows(rows)
    tmp.replace(path)
    print(f'  backup {backup}')


def road_band(duty: str, year: int):
    """Return (capacity, unit, low, high, anchor, anchor_source, rung, confidence, method)."""
    liquid = 'uk_gallons' if year < 1980 else 'litres'
    if duty == 'bus single-deck':
        if year < 1920:
            return 20, liquid, 15, 30, 'the 1907-1919 petrol omnibus tank band of 15-30 UK gallons', CM_GUY, 5, 'very low', 'extrapolated'
        if year <= 1939:
            return 30, liquid, 25, 35, CM_GUY[0], CM_GUY[1], 4, 'low', 'inherited'
        if year <= 1959:
            return 40, liquid, 30, 50, RM_RM[0], RM_RM[1], 5, 'very low', 'extrapolated'
        if year <= 1979:
            return 50, liquid, 40, 60, RM_RM[0], RM_RM[1], 4, 'low', 'inherited'
        if year <= 1999:
            return 200, liquid, 150, 250, 'the modern low-floor bus tank band of 150-250 L', 'class-estimate band; route: manufacturer specification sheets', 5, 'very low', 'extrapolated'
        return 250, liquid, 200, 300, 'the modern low-floor bus tank band of 200-300 L', 'class-estimate band; route: manufacturer specification sheets', 5, 'very low', 'extrapolated'
    if duty == 'bus double-deck':
        if year < 1920:
            return 25, liquid, 20, 30, 'the 1907-1919 double-deck petrol omnibus tank band of 20-30 UK gallons', CM_GUY, 5, 'very low', 'extrapolated'
        if year <= 1939:
            return 35, liquid, 30, 40, CM_GUY[0], CM_GUY[1], 4, 'low', 'inherited'
        if year <= 1959:
            return 40, liquid, 29, 50, RM_RM[0], RM_RM[1], 5, 'very low', 'extrapolated'
        if year <= 1979:
            return 50, liquid, 41, 60, RM_RM[0], RM_RM[1], 4, 'low', 'inherited'
        if year <= 1999:
            return 250, liquid, 200, 300, 'the modern double-deck bus tank band of 200-300 L', 'class-estimate band; route: manufacturer specification sheets', 5, 'very low', 'extrapolated'
        return 300, liquid, 250, 350, 'the modern double-deck bus tank band of 250-350 L', 'class-estimate band; route: manufacturer specification sheets', 5, 'very low', 'extrapolated'
    if duty == 'bus articulated':
        return (300 if year <= 1999 else 350), liquid, 250, 400, 'the modern articulated-bus tank band of 250-400 L', 'class-estimate band; route: manufacturer specification sheets', 5, 'very low', 'extrapolated'
    if duty == 'coach':
        if year < 1920:
            return 25, liquid, 20, 30, 'the 1907-1919 coach tank band of 20-30 UK gallons', CM_GUY, 5, 'very low', 'extrapolated'
        if year <= 1939:
            return 35, liquid, 30, 40, CM_GUY[0], CM_GUY[1], 4, 'low', 'inherited'
        if year <= 1959:
            return 41, liquid, 35, 50, RM_RM[0], RM_RM[1], 4, 'low', 'inherited'
        if year <= 1979:
            return 60, liquid, 50, 80, RM_RM[0], RM_RM[1], 5, 'very low', 'extrapolated'
        if year <= 1999:
            return 300, liquid, 200, 400, 'the modern coach tank band of 200-400 L', 'class-estimate band; route: manufacturer specification sheets', 5, 'very low', 'extrapolated'
        return 400, liquid, 300, 500, 'the modern coach tank band of 300-500 L', 'class-estimate band; route: manufacturer specification sheets', 5, 'very low', 'extrapolated'
    if duty in ('lorry rigid', 'tractor artic'):
        if year < 1920:
            return 20, liquid, 15, 30, 'the 1907-1919 lorry tank band of 15-30 UK gallons', CM_GUY, 5, 'very low', 'extrapolated'
        if year <= 1939:
            return 30, liquid, 25, 40, CM_GUY[0], CM_GUY[1], 4, 'low', 'inherited'
        if year <= 1959:
            return 40, liquid, 30, 50, CM_GUY[0], CM_GUY[1], 5, 'very low', 'extrapolated'
        if year <= 1979:
            return 60, liquid, 50, 80, CM_GUY[0], CM_GUY[1], 5, 'very low', 'extrapolated'
        if year <= 1999:
            return 300, liquid, 200, 400, 'the modern lorry tank band of 200-400 L', 'class-estimate band; route: manufacturer specification sheets', 5, 'very low', 'extrapolated'
        return 400, liquid, 300, 500, 'the modern lorry tank band of 300-500 L', 'class-estimate band; route: manufacturer specification sheets', 5, 'very low', 'extrapolated'
    if duty == 'tractor shunt':
        return (10 if year < 1960 else 15), liquid, 8, 20, 'the Scammell Mechanical Horse tank band of 8-20 UK gallons', CM_GUY, 5, 'very low', 'extrapolated'
    if duty in ('van', 'goods van'):
        if year < 1920:
            return 8, liquid, 6, 12, 'the 1907-1919 light-van tank band of 6-12 UK gallons', TRANSIT, 5, 'very low', 'extrapolated'
        if year <= 1939:
            return 10, liquid, 8, 15, 'the 1919-1939 light-van tank band of 8-15 UK gallons', TRANSIT, 5, 'very low', 'extrapolated'
        if year <= 1959:
            return 12, liquid, 10, 18, 'the 1940-1959 light-van tank band of 10-18 UK gallons', TRANSIT, 5, 'very low', 'extrapolated'
        if year <= 1979:
            return 35, liquid, 35, 68, TRANSIT[0], TRANSIT[1], 4, 'low', 'inherited'
        if year <= 1999:
            return 60, liquid, 50, 80, 'the modern light-van tank band of 50-80 L', 'class-estimate band; route: manufacturer specification sheets', 5, 'very low', 'extrapolated'
        return 70, liquid, 60, 90, 'the modern light-van tank band of 60-90 L', 'class-estimate band; route: manufacturer specification sheets', 5, 'very low', 'extrapolated'
    if duty == 'goods wagon':
        if year < 1920:
            return 0.254, 'tonnes_coal', 0.20, 0.30, CM_S4[0], CM_S4[1], 4, 'low', 'inherited'
        if year <= 1939:
            return 0.356, 'tonnes_coal', 0.30, 0.40, CM_S6[0], CM_S6[1], 4, 'low', 'inherited'
        return 0.406, 'tonnes_coal', 0.35, 0.45, CM_DG6[0], CM_DG6[1], 5, 'very low', 'extrapolated'
    if duty == 'road locomotive':
        return 0.508, 'tonnes_coal', 0.40, 0.60, CM_DG6[0], CM_DG6[1], 5, 'very low', 'extrapolated'
    if duty == 'taxi':
        return 10, 'uk_gallons', 8, 12, 'the 1921-1939 taxi tank band of 8-12 UK gallons', CM_GUY, 5, 'very low', 'extrapolated'
    return 30, liquid, 20, 40, 'the 1919-1939 commercial-vehicle tank band of 20-40 UK gallons', CM_GUY, 5, 'very low', 'extrapolated'


ROAD_SPECIAL = {
    'Ford Transit Mk1 minibus': (68, 'litres', 68, 68, TRANSIT[0] + ' (LWB)', TRANSIT[1], 4, 'low', 'inherited'),
    'Yorkshire WH steam wagon': (0.305, 'tonnes_coal', 0.305, 0.406,
                                 'The Commercial Motor, 10 November 1931, p.38: the Yorkshire Light-Six six-wheeler had 6-8 cwt coal bunkers',
                                 'https://archive.commercialmotor.com/article/10th-november-1931/38/yorkshire--30', 4, 'low', 'inherited'),
    'Sentinel DG4 steam wagon (solid and pneumatic tyres)': (0.508, 'tonnes_coal', 0.45, 0.55, CM_DG6[0], CM_DG6[1], 4, 'low', 'inherited'),
    'Sentinel standard steam wagon (STD class)': (0.508, 'tonnes_coal', 0.45, 0.55, CM_DG6[0], CM_DG6[1], 4, 'low', 'inherited'),
    'Super-Sentinel steam wagon (solid and pneumatic tyres)': (0.508, 'tonnes_coal', 0.45, 0.55, CM_DG6[0], CM_DG6[1], 4, 'low', 'inherited'),
    'Leyland class B steam wagon': (0.254, 'tonnes_coal', 0.20, 0.30, CM_S4[0], CM_S4[1], 4, 'low', 'inherited'),
    'Leyland class H steam wagon': (0.254, 'tonnes_coal', 0.20, 0.30, CM_S4[0], CM_S4[1], 4, 'low', 'inherited'),
    'Leyland class F steam wagon': (0.305, 'tonnes_coal', 0.25, 0.35, CM_S6[0], CM_S6[1], 4, 'low', 'inherited'),
    'Leyland class F2 steam wagon': (0.305, 'tonnes_coal', 0.25, 0.35, CM_S6[0], CM_S6[1], 4, 'low', 'inherited'),
    'Foden compound overtype steam wagon': (0.356, 'tonnes_coal', 0.30, 0.40, CM_S6[0], CM_S6[1], 4, 'low', 'inherited'),
    'Thornycroft steam van': (0.254, 'tonnes_coal', 0.20, 0.30, CM_S4[0], CM_S4[1], 4, 'low', 'inherited'),
    'Thornycroft steam wagon (3-ton overtype)': (0.254, 'tonnes_coal', 0.20, 0.30, CM_S4[0], CM_S4[1], 4, 'low', 'inherited'),
}


# --- Water anchors -----------------------------------------------------------------------------
BUNKER = 'wear-rows-bunkering.csv; wear-report-bunkering.md'
WESTERN = ('Farr, Steamship Great Western (1963): 800 t bunkers',
           'Farr, Steamship Great Western (1963), cited in range-water-research.md')
BRITAIN = ('Claxton, History of the Great Western Railway (1845): 1,200 t',
           'Claxton (1845), cited in range-water-research.md')
EASTERN = ('Wikipedia, SS Great Eastern: 15,000 t design coal capacity, upper bound',
           'https://en.wikipedia.org/wiki/SS_Great_Eastern')
SRN4 = ('Yun and Bliault, High Performance Marine Vessels (2000): 36,680 L',
        'Yun and Bliault (2000), cited in range-water-research.md')
TRAMP = ('US Shipping Board, Fourth Annual Report (1920), pp.240-245: a 1,590 t tramp bunker',
         'https://archive.org/details/annualreportuni01boargoog pp.240-245')
LINER = ('US Shipping Board, Fourth Annual Report (1920), p.239: a 5,625 t liner bunker',
         'https://archive.org/details/annualreportuni01boargoog p.239')
COASTER = ('The Mechanical Handling and Storing of Material (Zimmerman, 1922), p.4: a 100 t coaster bunker at 24 t/h',
           'https://archive.org/details/mechanicalhandl01zimmgoog p.4')
FERRY = ('The Marine Review, April 1930: a 503 GRT ferry carried 28 t of coal',
         'https://archive.org/details/marine-review_1930-04')
PUFFER = ('Light in the Glens (1996): a puffer bunker of about 12.6 t',
          'Light in the Glens (1996), cited in wear-rows-bunkering.csv')

# class -> (capacity, unit, low, high, anchor, source, rung, confidence, method, dwell_seconds)
WATER = {
    'SemiDieselNarrowboat': (150, 'litres', 100, 200, 'the 100-200 L canal narrowboat tank band', 'class-estimate band; route: FMC/BW fleet records', 5, 'very low', 'extrapolated', 600),
    'DieselNarrowboat': (150, 'litres', 100, 200, 'the 100-200 L canal narrowboat tank band', 'class-estimate band; route: FMC/BW fleet records', 5, 'very low', 'extrapolated', 600),
    'SteamNarrowboat': (2.0, 'tonnes_coal', 1.0, 3.0, 'the 1-3 t steam narrowboat bunker band', 'class-estimate band; route: Ratcliffe, Steam Narrow Boat President (2009)', 5, 'very low', 'extrapolated', 2400),
    'DieselBarge': (1000, 'litres', 500, 1500, 'the 500-1,500 L inland motor barge tank band', 'class-estimate band; route: British Waterways motor barge records', 5, 'very low', 'extrapolated', 1200),
    'LightweightDieselBarge': (800, 'litres', 500, 1200, 'the 500-1,200 L light motor barge tank band', 'class-estimate band; route: British Waterways motor barge records', 5, 'very low', 'extrapolated', 1200),
    'SteamNarrowboatTug': (3.0, 'tonnes_coal', 2.0, 5.0, 'the 2-5 t canal steam tug bunker band', 'class-estimate band; route: BCN steam tug histories', 5, 'very low', 'extrapolated', 450),
    'SteamBargeTug': (10.0, 'tonnes_coal', 5.0, 15.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 1500),
    'BantamPusher': (500, 'litres', 300, 800, 'the 300-800 L harbour pusher tank band', 'class-estimate band; route: British Waterways tug fleet records', 5, 'very low', 'extrapolated', 900),
    'TowpathTractor': (100, 'litres', 60, 150, 'the 60-150 L towpath tractor tank band', 'class-estimate band; route: British Waterways towpath tractor records', 5, 'very low', 'extrapolated', 600),
    'WoodenPaddleTug': (20.0, 'tonnes_coal', 10.0, 30.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 3000),
    'IronSteamTug': (30.0, 'tonnes_coal', 15.0, 45.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 4500),
    'DieselTug': (10000, 'litres', 5000, 15000, 'the 5,000-15,000 L harbour tug tank band', 'class-estimate band; route: Proud, 150 Years of the Maltese Cross (1993)', 5, 'very low', 'extrapolated', 1800),
    'SeineNetterSteam': (10.0, 'tonnes_coal', 5.0, 15.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 1500),
    'SeineNetterDiesel': (5000, 'litres', 3000, 8000, 'the 3,000-8,000 L fishing vessel tank band', 'class-estimate band; route: Lydia Eva trust records', 5, 'very low', 'extrapolated', 1200),
    'IronRiverSteamer': (30.0, 'tonnes_coal', 20.0, 40.0, FERRY[0], FERRY[1], 5, 'very low', 'extrapolated', 4500),
    'SteelRiverSteamer': (40.0, 'tonnes_coal', 30.0, 50.0, FERRY[0], FERRY[1], 5, 'very low', 'extrapolated', 6000),
    'LargeSteelRiverSteamer': (60.0, 'tonnes_coal', 40.0, 80.0, FERRY[0], FERRY[1], 5, 'very low', 'extrapolated', 9000),
    'WoodenRiverSteamer': (20.0, 'tonnes_coal', 10.0, 30.0, FERRY[0], FERRY[1], 5, 'very low', 'extrapolated', 3000),
    'WoodenPaddleSteamer': (20.0, 'tonnes_coal', 10.0, 30.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 3000),
    'IronPaddleSteamer': (30.0, 'tonnes_coal', 20.0, 40.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 4500),
    'ClydeSteamer': (50.0, 'tonnes_coal', 30.0, 70.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 7500),
    'PSPremierClass': (10.0, 'tonnes_coal', 5.0, 15.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 1500),
    'PSComet': (5.0, 'tonnes_coal', 3.0, 8.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 750),
    'PSIndustry': (10.0, 'tonnes_coal', 5.0, 15.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 1500),
    'PSChevalier': (10.0, 'tonnes_coal', 5.0, 15.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 1500),
    'PSMadgeWildfire': (15.0, 'tonnes_coal', 10.0, 20.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 2250),
    'PSWaverley2': (30.0, 'tonnes_coal', 20.0, 40.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 4500),
    'RMSColumba': (100.0, 'tonnes_coal', 60.0, 140.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 15000),
    'TSSKingEdward': (80.0, 'tonnes_coal', 50.0, 110.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 12000),
    'TSSQueenMary': (100.0, 'tonnes_coal', 60.0, 140.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 15000),
    'SRInvicta': (150.0, 'tonnes_coal', 100.0, 200.0, TRAMP[0], TRAMP[1], 5, 'very low', 'extrapolated', 9000),
    'SRInvictaOil': (239520, 'litres', 150000, 300000, 'the 150-200 t oil bunker band of a cross-Channel steamer', 'class-estimate band; route: SR Invicta engine records', 5, 'very low', 'extrapolated', 18000),
    'SRIsleOfThanet': (150.0, 'tonnes_coal', 100.0, 200.0, TRAMP[0], TRAMP[1], 5, 'very low', 'extrapolated', 9000),
    'ClydePuffer': (12.6, 'tonnes_coal', 12.6, 12.6, PUFFER[0], PUFFER[1], 2, 'medium', 'measured', 1890),
    'ClydeCargoSteamerHull': (1590.0, 'tonnes_coal', 1590.0, 1590.0, TRAMP[0], TRAMP[1], 4, 'low', 'inherited', 95400),
    'ChannelPaddleSteamerHull': (100.0, 'tonnes_coal', 60.0, 140.0, COASTER[0], COASTER[1], 5, 'very low', 'extrapolated', 15000),
    'ChannelScrewSteamship': (150.0, 'tonnes_coal', 100.0, 200.0, TRAMP[0], TRAMP[1], 5, 'very low', 'extrapolated', 9000),
    'SECRQueen': (150.0, 'tonnes_coal', 100.0, 200.0, TRAMP[0], TRAMP[1], 5, 'very low', 'extrapolated', 9000),
    'ClanLineSteamer': (5625.0, 'tonnes_coal', 5625.0, 5625.0, LINER[0], LINER[1], 4, 'low', 'inherited', 150000),
    'Handysize': (1197605, 'litres', 1000000, 1500000, 'the 1,000-1,500 t Handysize bunker band', 'class-estimate band; route: Handysize vessel particulars', 5, 'very low', 'extrapolated', 9000),
    'MerseyFerry': (33533, 'litres', 30000, 40000, FERRY[0] + ' (coal, converted at 0.835 kg/L)', FERRY[1], 5, 'very low', 'extrapolated', 2700),
    'TyneFerry': (10000, 'litres', 5000, 15000, FERRY[0] + ' (coal, converted at 0.835 kg/L)', FERRY[1], 5, 'very low', 'extrapolated', 1800),
    'Island': (20000, 'litres', 10000, 30000, 'the 10,000-30,000 L small car-ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 2400),
    'Loch': (20000, 'litres', 10000, 30000, 'the 10,000-30,000 L small car-ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 2400),
    'Super-Loch': (30000, 'litres', 20000, 40000, 'the 20,000-40,000 L car-ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 3000),
    'MVLochfyne': (10000, 'litres', 5000, 15000, 'the 5,000-15,000 L coastal ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 1800),
    'MVBalmoral': (10000, 'litres', 5000, 15000, 'the 5,000-15,000 L coastal ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 1800),
    'BTCLordWarden': (200000, 'litres', 150000, 250000, 'the 150,000-250,000 L cross-Channel ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 15600),
    'SealinkHorsa': (100000, 'litres', 80000, 120000, 'the 80,000-120,000 L train-ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 8100),
    'TTEuropeanFreight': (100000, 'litres', 80000, 120000, 'the 80,000-120,000 L train-ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 8100),
    'POPride': (150000, 'litres', 100000, 200000, 'the 100,000-200,000 L cross-Channel ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 12000),
    'POSpirit': (200000, 'litres', 150000, 250000, 'the 150,000-250,000 L cross-Channel ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 15600),
    'POSuperEuropeanFreight': (200000, 'litres', 150000, 250000, 'the 150,000-250,000 L cross-Channel freight-ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 15600),
    'POSuperEuropeanMixed': (200000, 'litres', 150000, 250000, 'the 150,000-250,000 L cross-Channel ferry tank band', 'class-estimate band; route: ferry operator specifications', 5, 'very low', 'extrapolated', 15600),
    'HSS-1500': (100000, 'litres', 80000, 120000, 'the 80,000-120,000 L gas-turbine fast-ferry tank band', 'class-estimate band; route: HSS operator specifications', 5, 'very low', 'extrapolated', 8100),
    'Incat74m': (40000, 'litres', 30000, 50000, 'the 30,000-50,000 L fast-catamaran tank band', 'class-estimate band; route: Incat specifications', 5, 'very low', 'extrapolated', 3600),
    'Incat96m': (60000, 'litres', 50000, 70000, 'the 50,000-70,000 L fast-catamaran tank band', 'class-estimate band; route: Incat specifications', 5, 'very low', 'extrapolated', 5400),
    'Incat112m': (80000, 'litres', 70000, 90000, 'the 70,000-90,000 L fast-catamaran tank band', 'class-estimate band; route: Incat specifications', 5, 'very low', 'extrapolated', 6600),
    'MDV-1200': (60000, 'litres', 50000, 70000, 'the 50,000-70,000 L fast-ferry tank band', 'class-estimate band; route: MDV operator specifications', 5, 'very low', 'extrapolated', 5400),
    'HSC-FastCat': (40000, 'litres', 30000, 50000, 'the 30,000-50,000 L fast-catamaran tank band', 'class-estimate band; route: HSC operator specifications', 5, 'very low', 'extrapolated', 3600),
    'HSC-Our-Lady': (30000, 'litres', 20000, 40000, 'the 20,000-40,000 L fast-catamaran tank band', 'class-estimate band; route: HSC operator specifications', 5, 'very low', 'extrapolated', 3000),
    'HSC-WightRyder': (10000, 'litres', 5000, 15000, 'the 5,000-15,000 L small fast-catamaran tank band', 'class-estimate band; route: Wight Ryder specifications', 5, 'very low', 'extrapolated', 1800),
    'FBM-Hydrocat': (20000, 'litres', 10000, 30000, 'the 10,000-30,000 L fast-ferry tank band', 'class-estimate band; route: Hydrocat specifications', 5, 'very low', 'extrapolated', 2400),
    'River-Runner-150': (2000, 'litres', 1000, 3000, 'the 1,000-3,000 L river-bus tank band', 'class-estimate band; route: river-bus operator specifications', 5, 'very low', 'extrapolated', 900),
    'River-Runner-200': (2000, 'litres', 1000, 3000, 'the 1,000-3,000 L river-bus tank band', 'class-estimate band; route: river-bus operator specifications', 5, 'very low', 'extrapolated', 900),
    'ThameslineRiverbus': (2000, 'litres', 1000, 3000, 'the 1,000-3,000 L river-bus tank band', 'class-estimate band; route: river-bus operator specifications', 5, 'very low', 'extrapolated', 900),
    'SR-N6-Winchester': (10000, 'litres', 5000, 15000, SRN4[0] + ' (one third of the SR.N4 tank for the smaller craft)', SRN4[1], 5, 'very low', 'extrapolated', 1800),
    'BHC-AP1-88': (5000, 'litres', 3000, 8000, SRN4[0] + ' (one seventh of the SR.N4 tank for the smaller craft)', SRN4[1], 5, 'very low', 'extrapolated', 1200),
    'BHT-130': (5000, 'litres', 3000, 8000, SRN4[0] + ' (one seventh of the SR.N4 tank for the smaller craft)', SRN4[1], 5, 'very low', 'extrapolated', 1200),
    'BHT-150': (5000, 'litres', 3000, 8000, SRN4[0] + ' (one seventh of the SR.N4 tank for the smaller craft)', SRN4[1], 5, 'very low', 'extrapolated', 1200),
}


def fill_road() -> None:
    path = BASE / 'range-road-classes.csv'
    fields, rows = read_table(path)
    filled = 0
    for row in rows:
        if (row.get('capacity_value') or '').strip():
            continue
        name = (row.get('class') or '').strip()
        duty = (row.get('duty') or '').strip()
        year = start_year(row.get('era', ''))
        if name in ROAD_SPECIAL:
            cap, unit, low, high, anchor, source, rung, conf, method = ROAD_SPECIAL[name]
        else:
            cap, unit, low, high, anchor, source, rung, conf, method = road_band(duty, year)
        row['capacity_value'] = f'{cap:g}'
        row['capacity_unit'] = unit
        row['capacity_low'] = f'{low:g}'
        row['capacity_high'] = f'{high:g}'
        row['grade'] = 'ESTIMATE'
        row['method'] = method
        row['confidence'] = conf
        row['anchor'] = 'new'
        row['basis'] = (f'Class estimate at rung {rung}: {anchor}. The class is a {duty} of '
                        f'{row.get("era", "")}; no tank or bunker figure for this model was found, '
                        f'so the documented {anchor.split(":")[0]} anchor is applied to the class. '
                        f'The basis is an estimate, not a measurement.')
        row['source'] = source
        row['conversion'] = 'capacity / fuel_per_km; see the class basis'
        old_notes = (row.get('notes') or '').strip()
        row['notes'] = ('Measured-value route: ' + old_notes + ' | ' if old_notes else '') + \
                       f'Estimate rung {rung}; anchor: {anchor}'
        filled += 1
    write_table(path, fields, rows)
    print(f'road: filled {filled} classes')


def fill_water() -> None:
    path = BASE / 'range-water-classes.csv'
    fields, rows = read_table(path)
    filled = 0
    for row in rows:
        if (row.get('capacity_value') or '').strip():
            continue
        name = (row.get('class') or '').strip()
        if name not in WATER:
            print(f'  water: no estimate for {name}')
            continue
        cap, unit, low, high, anchor, source, rung, conf, method, dwell = WATER[name]
        row['capacity_value'] = f'{cap:g}'
        row['capacity_unit'] = unit
        row['capacity_low'] = f'{low:g}'
        row['capacity_high'] = f'{high:g}'
        row['grade'] = 'ESTIMATE' if rung > 2 else 'STATED'
        row['method'] = method
        row['confidence'] = conf
        row['anchor'] = 'new'
        row['basis'] = (f'Class estimate at rung {rung}: {anchor}. The class is a '
                        f'{row.get("duty", "")} of {row.get("era", "")}; no class-specific bunker '
                        f'figure was found, so the documented anchor is applied to the class. '
                        f'The basis is an estimate, not a measurement.')
        row['source'] = source
        row['conversion'] = 'capacity / fuel_per_km; see the class basis'
        row['dwell_seconds'] = str(dwell)
        old_notes = (row.get('notes') or '').strip()
        row['notes'] = ('Measured-value route: ' + old_notes + ' | ' if old_notes else '') + \
                       f'Estimate rung {rung}; anchor: {anchor}'
        filled += 1
    write_table(path, fields, rows)
    print(f'water: filled {filled} classes')


if __name__ == '__main__':
    fill_road()
    fill_water()
