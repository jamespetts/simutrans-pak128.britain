# -*- coding: utf-8 -*-
"""Generate the building maintenance targets for the 2026-12-07 recurring-cost pass.

Field quantity: a building's `maintenance` is routine, time-based upkeep of the
fabric and its fixed services, charged per object-month: cleaning, repair,
repainting, servicing, drainage and adjustment. It excludes renewal (a new roof
or a rebuild), and it excludes the building's own staff wages, which the engine
charges separately through `staff[N]` and `config/staff.tab`
(staff-wages/building-staff.md: "a building's staff is not part of the
maintenance array and must never be added to a `maintenance` field").

The driver is the quantity the object's capital was derived from, so the pair
share one driver and the maintenance does not move when the capital is corrected:

    passenger station building   per passenger place
    platform / stop tile         per metre of platform face (28.8 m a tile)
    goods, mail and service bldg per square metre of floor
    quay                         per metre of quay wall (125 m a tile)
    shelter, small roadside stop per object

The rate per driver-unit-year is the measured class capital per unit multiplied by
the class's annual fabric-repair share. The class capital is the measured ladder
(research report 59 section 5; infrastructure-cost-evidence section 6), and the
share is the measured brick band 0.8-1.5 per cent (LCC loan conditions and
municipal repair funds), the estimated concrete band 1.5-2.5 per cent and the
estimated timber band 4-8 per cent. This is the area bridge of
maintenance-not-a-share-of-capital.md: both legs are measurements of their own
quantity, the class is homogeneous in capital per unit of the driver, and the
result is graded ESTIMATE. Once written it is a constant rate per driver-unit-year
and cannot move with a capital correction.

Output: New/ai/cost-balancing/building-maintenance-targets-2026-12-07.csv
"""
from __future__ import annotations
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "building-maintenance-targets-2026-12-07.csv")

RAW_PER_GBP_YEAR = 1.0 / (0.00099078 * 12)      # 84.1087 raw per GBP1900 a year
PLATFORM_M = 28.8                               # platform face metres a tile
QUAY_M = 125.0                                  # metres of quay wall a tile

R_BRICK = 0.0115        # measured band 0.8-1.5%
R_CONCRETE = 0.02       # estimated band 1.5-2.5%
R_TIMBER = 0.06         # estimated band 4-8%

SOURCE = ("research report 59 section 5 (floor-area and per-place capital ladder); "
          "infrastructure-cost-evidence section 6 (platform, canopy, shelter and "
          "station examples); research report 16 section 3.4 and Seeley, Building "
          "Maintenance (1976) for the annual repair shares; Low Street 1861, GWR halt "
          "1906, Southend East 1932, Grays 1954, Brighton 1902-16, LT 1961, "
          "Sheringham 1955")
CONVERSION = ("GBP1900 a driver-unit-year x the driver quantity x 84.1087 = raw per "
              "object-month (buildings are charged per tile, monthly, doubled by "
              "calc_adjusted_monthly_figure)")

# ---------------------------------------------------------------- class ladder
# Passenger station building classes: measured capital per passenger place
# (STATION_CLASS_RATE in measured_infra.py, built from the measured whole-building
# prices) and the construction's repair share. (k per place, share, construction)
STATION_CLASSES = {
    "halt timber": (4.2, R_TIMBER, "timber halt"),
    "country brick": (10.0, R_BRICK, "brick country station"),
    "standard masonry": (16.4352, R_BRICK, "brick or stone standard station"),
    "standard concrete": (16.4352, R_CONCRETE, "concrete standard station"),
    "standard timber": (16.4352, R_TIMBER, "timber standard station"),
    "deco concrete": (20.0, R_CONCRETE, "concrete or steel deco station"),
    "modern concrete": (20.1097, R_CONCRETE, "concrete and glass modern station"),
}

# Terms of an air terminal: the measured terminal per-place ladder, interpolated
# on intro year as the safeguard against spreading a band by an invented index.
TERMINAL_PLACES = [(1935, 21.0), (1986, 55.0), (1991, 85.0)]

# Floor-area ladder, GBP1900 a square metre (report 59 section 5.2).
AREA_RATE = {
    "old goods shed timber": (2.50, R_TIMBER),
    "goods shed steel": (3.25, R_CONCRETE),
    "brick bulk store": (5.00, R_BRICK),
    "surfaced yard": (0.50, R_CONCRETE),
    "open timber pen": (1.50, R_TIMBER),
    "brick sorting office": (4.00, R_BRICK),
    "concrete sorting office": (4.50, R_CONCRETE),
}


def terminal_k(year):
    pts = TERMINAL_PLACES
    if year <= pts[0][0]:
        return pts[0][1]
    if year >= pts[-1][0]:
        return pts[-1][1]
    for (y0, v0), (y1, v1) in zip(pts, pts[1:]):
        if y0 <= year <= y1:
            import math
            t = (year - y0) / float(y1 - y0)
            return v0 * (v1 / v0) ** t
    raise AssertionError


def platform_rate(material, variant):
    """GBP per metre of platform face per year.

    Capital per metre: timber 3.00 (band 2-4), brick 6.00 (band 4-8), concrete 7.50
    (band 5-10). A `Building` variant adds a single-sided canopy at 19.50 a metre
    (band 9-30); an `Overall` variant adds an overall roof at 42.50 (band 25-60).
    """
    base = {"timber": 3.00, "brick": 6.00, "concrete": 7.50}[material]
    share = {"timber": R_TIMBER, "brick": R_BRICK, "concrete": R_CONCRETE}[material]
    add = {"open": 0.0, "building": 19.50, "overall": 42.50}[variant]
    return (base + add) * share, base, add, share


# ---------------------------------------------------------------- object map
# (name, dat_file, kind, argument, class, note)
#   kind 'place'    argument = passenger places (read back from capacity)
#   kind 'platform' argument = material, variant
#   kind 'area'     argument = (area m2, ladder key)
#   kind 'object'   argument = (class capital GBP, construction key)
#   kind 'quay'     argument = construction key
#   kind 'terminal' argument = None (intro year drives the ladder)
ROWS = [
    # --- passenger station buildings, per passenger place -------------------
    ("CountryStationBuilding", "stations/country-station-building.dat", "place", None,
     "country brick", None),
    ("StationStoneBuilding", "stations/stone-building.dat", "place", None,
     "standard masonry", None),
    ("StationWoodBuilding", "stations/wood-building.dat", "place", None,
     "standard timber", "timber building at the standard per-place capital"),
    ("Yerkes-station-building", "stations/yerkes-station-building.dat", "place", None,
     "standard masonry", None),
    ("ConcreteStationBuildingSmall", "stations/concrete-station-building-small.dat",
     "place", None, "standard concrete", None),
    ("DecoStationBuildingEntrance", "stations/deco-terminal.dat", "place", None,
     "deco concrete", None),
    ("art-deco-underground-station-building",
     "stations/art-deco-underground-station.dat", "place", None, "deco concrete", None),
    ("1950sStationBuilding", "stations/1950s-terminal-building.dat", "place", None,
     "modern concrete", None),
    ("1950sStationBuildingEntrance", "stations/1950s-terminal-building.dat", "place", None,
     "modern concrete", None),
    ("ModernStationBuilding", "stations/modern-station-building.dat", "place", None,
     "modern concrete", None),
    ("ModernStationBuildingEntrance", "stations/modern-station-building.dat", "place", None,
     "modern concrete", None),
    ("LargeInn", "stations/staging-inn.dat", "place", None, "standard masonry", None),
    # --- air terminal buildings, per passenger place ------------------------
    ("1950sTerminalBuilding", "stations/1950s-terminal-building.dat", "terminal", None,
     None, None),
    ("1950sTerminalBuildingEntrance", "stations/1950s-terminal-building.dat", "terminal",
     None, None, None),
    ("DecoTerminalBuildingEntrance", "stations/deco-terminal.dat", "terminal", None,
     None, None),
    ("TerminalModernBuilding", "stations/modern-terminal-building.dat", "terminal", None,
     None, None),
    ("TerminalModernBuildingEntrance", "stations/modern-terminal-building.dat", "terminal",
     None, None, None),
    # --- goods, mail and service buildings, per square metre ----------------
    ("GoodsWarehouseOld", "stations/extensions.dat", "area", (250, "old goods shed timber"),
     None, None),
    ("GoodsWarehouseModern", "stations/extensions.dat", "area", (400, "goods shed steel"),
     None, None),
    ("BulkGoodsBunker", "stations/extensions.dat", "area", (100, "brick bulk store"),
     None, None),
    ("CarYard", "stations/extensions.dat", "area", (1000, "surfaced yard"), None, None),
    ("LivestockPen", "stations/extensions.dat", "area", (150, "open timber pen"), None, None),
    ("OldPostOffice", "stations/extensions.dat", "area", (200, "brick sorting office"),
     None, None),
    ("ModernPostOffice", "stations/extensions.dat", "area", (400, "concrete sorting office"),
     None, None),
    ("FluidStorageStation", "stations/extensions.dat", "object", (750.0, "concrete"),
     None, "tank farm; no floor area is recorded, so the measured whole-building "
           "capital and the concrete share are used"),
    # --- quays, per metre of quay wall -------------------------------------
    ("OldPassengerQuay", "stations/water-stops.dat", "quay", "masonry", None, None),
    ("ModernPassengerQuay", "stations/water-stops.dat", "quay", "concrete", None, None),
    ("GoodsQuay", "stations/water-stops.dat", "quay", "masonry", None, None),
    # --- platforms, per metre of platform face -----------------------------
    ("BrickPlatformTrainStop", "stations/brick-platform.dat", "platform", ("brick", "open"),
     None, None),
    ("BrickPlatformBuildingTrainStop", "stations/brick-platform.dat", "platform",
     ("brick", "building"), None, None),
    ("BrickPlatformOverallTrainStop", "stations/brick-platform.dat", "platform",
     ("brick", "overall"), None, None),
    ("BrickPlatformTrainStopNarrow", "stations/brick-platform-narrow.dat", "platform",
     ("brick", "open"), None, None),
    ("BrickPlatformBuildingTrainStopNarrow", "stations/brick-platform-narrow.dat",
     "platform", ("brick", "building"), None, None),
    ("BrickPlatformOverallTrainStopNarrow", "stations/brick-platform-narrow.dat",
     "platform", ("brick", "overall"), None, None),
    ("ConcretePlatformTrainStop", "stations/concrete-platform.dat", "platform",
     ("concrete", "open"), None, None),
    ("ConcretePlatformBuildingTrainStop", "stations/concrete-platform.dat", "platform",
     ("concrete", "building"), None, None),
    ("ConcretePlatformOverallTrainStop", "stations/concrete-platform.dat", "platform",
     ("concrete", "overall"), None, None),
    ("ConcretePlatformMaglevStop", "stations/concrete-platform-maglev.dat", "platform",
     ("concrete", "open"), None, None),
    ("ConcretePlatformBuildingMaglevStop", "stations/concrete-platform-maglev.dat",
     "platform", ("concrete", "building"), None, None),
    ("ConcretePlatformOverallMaglevStop", "stations/concrete-platform-maglev.dat",
     "platform", ("concrete", "overall"), None, None),
    ("WoodenPlatformTrainStop", "stations/wooden-platform.dat", "platform",
     ("timber", "open"), None, None),
    ("woodenPlatformOverallTrainStop", "stations/wooden-platform.dat", "platform",
     ("timber", "overall"), None, None),
    # --- roadside stops and shelters, per object ---------------------------
    ("BusStop", "stations/bus-stops.dat", "object", (3.0, "steel sign"),
     None, "a stop flag and pole"),
    ("OldBusShelter", "stations/bus-stops.dat", "object", (67.0, "timber shelter"),
     None, "glazed timber shelter, 8.5 m2"),
    ("OldBusShelterWmail", "stations/bus-stopwithmail.dat", "object",
     (67.0, "timber shelter"), None, "glazed timber shelter, 8.5 m2"),
    ("OldBusShelterWmail1852", "stations/bus-stopwithmail.dat", "object",
     (67.0, "timber shelter"), None, "glazed timber shelter, 8.5 m2"),
    ("ModernBusShelter", "stations/bus-stops.dat", "object", (73.0, "concrete shelter"),
     None, "precast concrete shelter, 8.5 m2"),
    ("StagingPost", "stations/bus-stops.dat", "object", (164.0, "brick"),
     None, "staging post, brick"),
    ("LoadingBay1852", "stations/bus-stops.dat", "object", (205.0, "brick"),
     None, "loading bay, brick apron"),
    ("LoadingBay", "stations/bus-stops.dat", "object", (205.0, "brick"),
     None, "loading bay, brick apron"),
    ("LoadingBayCargo", "stations/bus-stops.dat", "object", (205.0, "brick"),
     None, "loading bay, brick apron"),
    ("OldBusTerminal", "stations/bus-stops.dat", "place", None, "standard masonry",
     "a brick terminal building"),
    ("ModernBusTerminal", "stations/bus-stops.dat", "place", None, "standard concrete",
     "a concrete terminal building"),
    ("StagingInn", "stations/staging-inn.dat", "place", None, "standard masonry", None),
    ("ControlTowerModern", "stations/airport.dat", "object", (82262.0, "concrete"),
     None, "a control tower: no passenger places and no recorded floor area, so the "
           "measured whole-building capital and the concrete share are used"),
    ("DecoTerminalBuildingTower", "stations/deco-terminal.dat", "object",
     (82262.0, "concrete"), None,
     "a control tower sharing the modern tower capital; concrete share"),
    # --- station stop tiles that share the brick-faced platform capital -----
    ("GoodsSidingNarrow", "stations/goods-narrow-stations.dat", "platform",
     ("brick", "open"), None, None),
    ("GoodsSidingCraneNarrow", "stations/goods-narrow-stations.dat", "platform",
     ("brick", "open"), None, None),
    ("GoodsShedOldNarrow", "stations/goods-narrow-stations.dat", "platform",
     ("brick", "open"), None, None),
    ("GoodsShedModernNarrow", "stations/goods-narrow-stations.dat", "platform",
     ("brick", "open"), None, None),
    ("BulkLoadingOldNarrow", "stations/goods-narrow-stations.dat", "platform",
     ("brick", "open"), None, None),
    ("BulkLoadingModernNarrow", "stations/goods-narrow-stations.dat", "platform",
     ("brick", "open"), None, None),
    ("GoodsPlatformMaglevStop", "stations/goods-platform-maglev.dat", "platform",
     ("brick", "open"), None, None),
    ("GoodsPlatformMaglevCrane", "stations/goods-platform-maglev.dat", "platform",
     ("brick", "open"), None, None),
    ("GoodsPlatformMaglevWarehouse", "stations/goods-platform-maglev.dat", "platform",
     ("brick", "open"), None, None),
    ("GoodsSiding", "stations/goods-rail-stations.dat", "platform", ("brick", "open"),
     None, None),
    ("GoodsSidingCrane", "stations/goods-rail-stations.dat", "platform",
     ("brick", "open"), None, None),
    ("GoodsShedOld", "stations/goods-rail-stations.dat", "platform", ("brick", "open"),
     None, None),
    ("GoodsShedModern", "stations/goods-rail-stations.dat", "platform", ("brick", "open"),
     None, None),
    ("BulkLoadingOld", "stations/goods-rail-stations.dat", "platform", ("brick", "open"),
     None, None),
    ("BulkLoadingModern", "stations/goods-rail-stations.dat", "platform",
     ("brick", "open"), None, None),
    ("staging-post-rail", "stations/staging-post-rail.dat", "platform", ("brick", "open"),
     None, None),
    ("TimingPoint", "stations/timing-point.dat", "platform", ("brick", "open"),
     None, "shares the platform capital; the capital itself is a separate defect"),
    ("LT_Station1_pc_1standard", "stations/station1-pc.dat", "platform",
     ("brick", "open"), None, None),
    ("LT_Station1_pc_2overpass", "stations/station1-pc.dat", "platform",
     ("brick", "open"), None, None),
    ("LT_Station1_pc_3levelpass", "stations/station1-pc.dat", "platform",
     ("brick", "open"), None, None),
    ("OldGoodsHarbour", "stations/harbour.dat", "platform", ("brick", "open"), None, None),
    ("ModernGoodsHarbour", "stations/harbour.dat", "platform", ("brick", "open"), None, None),
    ("HarbourPassengerOld", "stations/harbour.dat", "platform", ("brick", "open"), None, None),
    ("HarbourPassengerDeco", "stations/harbour.dat", "platform", ("brick", "open"), None, None),
    ("HarbourPassenger1950s", "stations/harbour.dat", "platform", ("brick", "open"), None, None),
    ("HarbourPassengerModern", "stations/harbour.dat", "platform", ("brick", "open"), None, None),
]

# Truck stops: twelve objects, one class, one value per object-year.
TRUCK_STOPS = "stations/truck-stops.dat"

FIELDS = ["dat_file", "base_name", "obj", "field", "value", "grade", "basis", "source",
          "conversion", "method", "confidence", "anchor", "anchor_years", "comment",
          "class", "class_scope", "class_share", "status", "approved_by", "approved_date",
          "sheet"]

import sys                                    # noqa: E402
sys.path.insert(0, HERE)
from dat_helpers import read_sections, truck_stop_names      # noqa: E402


def main():
    sections = read_sections()
    rows = []
    for name, dat_file, kind, arg, klass, note in ROWS:
        sec = sections.get((dat_file, name.lower()))
        if sec is None:
            raise SystemExit("missing section %s in %s" % (name, dat_file))
        capacity = int(sec.get("capacity") or 0)
        year = int(float(sec.get("intro_year") or 1900))
        if kind == "place":
            driver_n = capacity
            if driver_n <= 0:
                raise SystemExit("%s has no capacity for a per-place row" % name)
            k, share, construction = STATION_CLASSES[klass]
            rate = k * share
            gbp = rate * driver_n
            driver = "%d passenger places" % driver_n
            basis = ("%s class: measured capital GBP %.4f a passenger place x the %s annual "
                     "repair share %.2f per cent = GBP %.5f a place-year; x %d places"
                     % (klass, k, construction, share * 100, rate, driver_n))
        elif kind == "terminal":
            driver_n = capacity
            if driver_n <= 0:
                raise SystemExit("%s has no capacity for a terminal row" % name)
            k = terminal_k(year)
            rate = k * R_CONCRETE
            gbp = rate * driver_n
            construction = "concrete and steel terminal"
            driver = "%d passenger places" % driver_n
            basis = ("air terminal class: measured terminal capital GBP %.4f a place at the "
                     "intro year %d (Southend East 1932, Stansted 1991 terminal ladder) x the "
                     "concrete repair share %.2f per cent = GBP %.5f a place-year; x %d places"
                     % (k, year, R_CONCRETE * 100, rate, driver_n))
        elif kind == "platform":
            material, variant = arg
            rate, base, add, share = platform_rate(material, variant)
            gbp = rate * PLATFORM_M
            driver = "%.1f metres of platform face" % PLATFORM_M
            construction = "%s platform, %s" % (material, variant)
            basis = ("%s: measured platform capital GBP %.2f a metre %s x the %s repair "
                     "share %.2f per cent = GBP %.5f a metre-year; x %.1f metres a tile"
                     % (construction, base, ("plus a canopy at GBP %.2f a metre" % add)
                        if add else "", material, share * 100, rate, PLATFORM_M))
            klass = "platform, %s %s" % (material, variant)
        elif kind == "area":
            area, key = arg
            k, share = AREA_RATE[key]
            rate = k * share
            gbp = rate * area
            driver = "%d square metres of floor" % area
            construction = key
            basis = ("%s: measured capital GBP %.2f a square metre (report 59 floor-area "
                     "ladder) x the repair share %.2f per cent = GBP %.5f a square-metre-year; "
                     "x %d square metres" % (key, k, share * 100, rate, area))
            klass = key
        elif kind == "quay":
            k = 115.0
            share = R_BRICK
            rate = k * share
            gbp = rate * QUAY_M
            driver = "%.0f metres of quay wall" % QUAY_M
            construction = "%s quay wall" % arg
            basis = ("%s: measured quay wall GBP 100-131 a metre, midpoint %.2f (docks and "
                     "piers per metre) x the measured masonry repair share %.2f per cent = "
                     "GBP %.5f a metre-year; x %.0f metres a tile. A quay wall is a "
                     "masonry or concrete retaining structure, so the masonry band is used "
                     "rather than the building concrete band"
                     % (construction, k, share * 100, rate, QUAY_M))
            klass = "%s quay wall" % arg
        elif kind == "object":
            capital, construction = arg
            share = {"brick": R_BRICK, "concrete": R_CONCRETE, "steel": R_CONCRETE,
                     "timber shelter": R_TIMBER, "concrete shelter": R_CONCRETE,
                     "steel sign": R_CONCRETE}[construction]
            rate = capital * share
            gbp = rate
            driver = "one object"
            basis = ("measured whole-object capital GBP %.2f (report 59 section 5.2 and "
                     "infrastructure-cost-evidence section 6) x the %s repair share %.2f per "
                     "cent = GBP %.5f an object-year" % (capital, construction, share * 100, rate))
            klass = "%s, %s" % (name, construction)
        else:
            raise AssertionError(kind)
        raw = round(gbp * RAW_PER_GBP_YEAR)
        unit = {"place": "place-year", "terminal": "place-year",
                "platform": "metre-year", "area": "square-metre-year",
                "quay": "metre-year", "object": "object-year"}[kind]
        comment = ("maintenance %.4f GBP per %s; %s rate; driver %s; constant, not a "
                   "share of capital" % (gbp, unit, construction, driver))
        rows.append(dict(
            dat_file=dat_file, base_name=name, obj="building", field="maintenance",
            value=str(raw), grade="ESTIMATE",
            basis=(basis + ("; " + note if note else "")
                   + "; differentiating factor: the object's own " + driver),
            source=SOURCE, conversion=CONVERSION, method="derived",
            confidence="low" if kind in ("object", "quay") else "medium",
            anchor="mid-life", anchor_years="service life",
            comment=comment, **{"class": klass,
                                "class_scope": "the %s class" % klass,
                                "class_share": "0"},
            status="applied", approved_by="user direction 2026-12-07",
            approved_date="2026-12-07", sheet="recurring-cost pass 2026-12-07"))

    # truck stops
    for name in truck_stop_names():
        capital = 205.0
        rate = capital * R_BRICK
        gbp = rate
        rows.append(dict(
            dat_file=TRUCK_STOPS, base_name=name, obj="building", field="maintenance",
            value=str(round(gbp * RAW_PER_GBP_YEAR)), grade="ESTIMATE",
            basis=("brick lorry park and office: measured whole-object capital GBP 205.00 x "
                   "the brick repair share 1.15 per cent = GBP 2.3575 an object-year; "
                   "constant because the twelve objects are one measured class and the "
                   "pakset records no floor area or stand count to differentiate them"),
            source=SOURCE, conversion=CONVERSION, method="derived", confidence="low",
            anchor="mid-life", anchor_years="service life",
            comment="maintenance 2.3575 GBP an object-year; brick rate; driver one object",
            **{"class": "lorry park, brick", "class_scope": "the twelve lorry park objects",
               "class_share": "0"},
            status="applied", approved_by="user direction 2026-12-07",
            approved_date="2026-12-07", sheet="recurring-cost pass 2026-12-07"))

    with open(OUT, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print("written", OUT, len(rows), "rows")
    for r in rows:
        print("%-40s%-14s%8s" % (r["base_name"], r["value"],
                                 r["comment"].split(";")[0][:60]))


if __name__ == "__main__":
    main()
