#!/usr/bin/env python3
"""Validate the fuel_duty series in New/config/prices.tab against the pakset matrix.

Checks:
  (a) every fuel_duty[engine,waytype] key names an engine and a waytype that the
      engine reader accepts;
  (b) every (engine, waytype) pair on a fuelled vehicle whose statutory duty is
      non-nil has a series, and every pair whose statutory duty is nil has none;
  (c) the series is annual over its covered range (so the engine never
      interpolates across a rate change), has no duplicate years, and the new
      series obey their intended direction and bounds;
  (d) the 2025 values match the research; the diesel-air series is identical to
      the marine series in every year; the rebated gas-oil steps, the kerosene
      duty steps and the avgas half rate match the statute.

Usage:
    py -3 New/ai/fuel/validate_duty_series.py [--prices PATH]

The engine reader is simworld.cc karte_t::fuel_duty_init(), which builds keys
from vehicle_desc_t::get_engine_type_string() and fuel_duty_waytype_name().
"""

import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NEW = os.path.normpath(os.path.join(HERE, "..", ".."))
DEFAULT_PRICES = os.path.join(NEW, "config", "prices.tab")

# vehicle_desc.h engine_t and get_engine_type_string().
ENGINES = ["steam", "diesel", "electric", "bio", "sail", "fuel_cell",
           "hydrogene", "battery", "petrol", "turbine"]
# simworld.cc fuel_duty_waytype_name().
WAYTYPES = ["road", "track", "water", "tram_track", "narrowgauge_track",
            "monorail_track", "maglev_track", "air"]

# Statutory position on a fuelled vehicle. Non-zero pairs must have a series.
NON_ZERO = {
    ("diesel", "road"), ("diesel", "track"), ("diesel", "narrowgauge_track"),
    ("diesel", "water"), ("diesel", "air"),
    ("petrol", "road"), ("petrol", "track"), ("petrol", "water"),
    ("petrol", "air"),
    ("turbine", "water"),
}
# Nil pairs: the default 0 is the correct statutory value, so no series.
NIL = {
    ("steam", "road"), ("steam", "track"), ("steam", "tram_track"),
    ("steam", "narrowgauge_track"), ("steam", "water"),
    ("sail", "water"),
    ("bio", "road"), ("bio", "track"), ("bio", "tram_track"),
    ("bio", "narrowgauge_track"), ("bio", "water"),
    ("electric", "road"), ("electric", "track"), ("electric", "tram_track"),
    ("electric", "maglev_track"),
    ("battery", "road"), ("battery", "track"),
    ("turbine", "air"),
}

# 2025 expected stored values (192 x ppl) and the ppl they represent.
EXPECTED_2025 = {
    ("petrol", "road"): 10166,
    ("diesel", "road"): 10166,
    ("diesel", "track"): 1955,
    ("diesel", "narrowgauge_track"): 1955,
    ("diesel", "water"): 1955,
    ("diesel", "air"): 1955,
    ("petrol", "air"): 6968,
    ("petrol", "track"): 10166,
    ("petrol", "water"): 10166,
    ("turbine", "water"): 0,
}

KEY_RE = re.compile(r"^fuel_duty\[([a-z_]+),([a-z_]+)\]=(.*)$")

# The avgas statutory rate and the light-oil rate it was half of. Before
# 9 March 1982 avgas paid the full light-oil rate; from 6 p.m. on 9 March 1982
# HODA 1979 s.6(3) (inserted by FA 1982 s.4(2)(b)) charged one half of the
# light-oil rate; from 1 November 2008 FA 2008 s.16 set a free-standing rate.
# The half-rate years 1982-1988 follow the light-oil rate; 1989-2007 use the
# HMRC "aviation gasoline" column, which is the same half rate rounded to the
# published penny.
AVGAS_HALF = {
    1982: 7.77, 1983: 8.15, 1984: 8.58, 1985: 8.97, 1986: 9.69, 1987: 9.69,
    1988: 10.22, 1989: 10.22, 1990: 11.24, 1991: 12.93, 1992: 13.90,
    1993: 15.29, 1994: 16.57, 1995: 18.07, 1996: 19.56, 1997: 22.55,
    1998: 24.63, 1999: 26.44, 2000: 27.34, 2001: 27.34, 2002: 27.34,
    2003: 27.34, 2004: 28.10, 2005: 28.10, 2006: 28.10, 2007: 28.84,
}
# Free-standing avgas rate, ppl: 30.03 until 31 October 2008 (half of the
# 60.07 light-oil rate) then 31.03; the 2009-2011 steps and the 2011 cut.
AVGAS_FREE = {2008: 30.03, 2009: 33.34, 2010: 38.35, 2011: 37.70, 2012: 37.70}

# Rebated gas oil, pence per gallon: 1d 1933-1946, nil 1947-1960, 2d 1961,
# 2.2d 1962-1968, 2.4d from 1969. 0.0916523 ppl per old penny per gallon.
GAS_OIL_PPG = [(1933, 1.0), (1947, 0.0), (1961, 2.0), (1967, 2.2), (1969, 2.4)]


def parse_prices(path):
    series = {}
    errors = []
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for lineno, line in enumerate(fh, 1):
            line = line.strip()
            m = KEY_RE.match(line)
            if not m:
                continue
            engine, waytype, payload = m.groups()
            if engine not in ENGINES:
                errors.append("%s:%d: unknown engine %r" % (path, lineno, engine))
                continue
            if waytype not in WAYTYPES:
                errors.append("%s:%d: unknown waytype %r" % (path, lineno, waytype))
                continue
            try:
                nums = [int(x.strip()) for x in payload.split(",")]
            except ValueError:
                errors.append("%s:%d: non-integer value in %s[%s,%s]" % (
                    path, lineno, "fuel_duty", engine, waytype))
                continue
            if len(nums) < 2 or len(nums) % 2:
                errors.append("%s:%d: %s[%s,%s] is not year,value pairs" % (
                    path, lineno, "fuel_duty", engine, waytype))
                continue
            points = list(zip(nums[0::2], nums[1::2]))
            years = [p[0] for p in points]
            if any(b <= a for a, b in zip(years, years[1:])):
                errors.append("%s:%d: %s[%s,%s] years are not strictly increasing" % (
                    path, lineno, "fuel_duty", engine, waytype))
            if any(v < 0 for _, v in points):
                errors.append("%s:%d: %s[%s,%s] has a negative value" % (
                    path, lineno, "fuel_duty", engine, waytype))
            series[(engine, waytype)] = points
    return series, errors


def dat_field(block, key):
    pat = re.compile(r"^" + re.escape(key) + r"\s*=\s*(.*)$")
    for line in block:
        m = pat.match(line)
        if m:
            return m.group(1).split("#")[0].strip()
    return None


def vehicle_objects():
    skip = {".git", "pak128.Britain-Ex", "Release", "Debug", "E."}
    for dirpath, dirnames, filenames in os.walk(NEW):
        dirnames[:] = [d for d in dirnames if d not in skip]
        for name in filenames:
            if not name.lower().endswith(".dat"):
                continue
            path = os.path.join(dirpath, name)
            block = []
            with open(path, "r", encoding="utf-8", errors="replace") as fh:
                for line in fh:
                    line = line.rstrip("\n")
                    if line.startswith("obj="):
                        if block:
                            yield path, block
                        block = [line]
                    elif block:
                        block.append(line)
            if block:
                yield path, block


def vehicle_matrix():
    matrix = {}
    for path, block in vehicle_objects():
        if dat_field(block, "obj") != "vehicle":
            continue
        engines = dat_field(block, "engine_type")
        waytype = dat_field(block, "waytype")
        if not engines or not waytype:
            continue
        fuelled = False
        for key in ("fuel_per_kwh", "fuel_per_km", "aux_fuel_per_hour"):
            value = dat_field(block, key)
            if value and any(x.strip() not in ("", "0") for x in value.split(",")):
                fuelled = True
        for engine in [e.strip() for e in engines.split(",")]:
            rec = matrix.setdefault((engine, waytype), {"objects": 0, "fuelled": 0,
                                                       "sample": os.path.relpath(path, NEW)})
            rec["objects"] += 1
            if fuelled:
                rec["fuelled"] += 1
    return matrix


def ppl(stored):
    return stored / 192.0


def effective(points, year):
    """The value karte_t::get_fuel_duty() returns for a year (month 0)."""
    i = 0
    while i < len(points) and year >= points[i][0]:
        i += 1
    if i == len(points):
        return points[-1][1]
    if i == 0:
        return points[0][1]
    y1, v1 = points[i - 1]
    y2, v2 = points[i]
    if y2 == y1:
        return v2
    return (v2 - v1) * (year - y1) // (y2 - y1) + v1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prices", default=DEFAULT_PRICES)
    args = ap.parse_args()

    series, errors = parse_prices(args.prices)
    matrix = vehicle_matrix()

    print("Duty matrix (objects / fuelled) and 2025 rate")
    print("%-9s %-18s %8s %8s %8s %8s  %s" % (
        "engine", "waytype", "objects", "fuelled", "series", "2025", "status"))
    for key in sorted(matrix):
        rec = matrix[key]
        pts = series.get(key)
        rate = ""
        if pts:
            rate = "%.2f" % ppl(pts[-1][1]) if pts[-1][0] <= 2025 else "?"
            for y, v in pts:
                if y == 2025:
                    rate = "%.2f" % ppl(v)
        status = "series" if key in NON_ZERO else ("nil" if key in NIL else "UNCLASSIFIED")
        print("%-9s %-18s %8d %8d %8s %8s  %s" % (
            key[0], key[1], rec["objects"], rec["fuelled"],
            "yes" if pts else "no", rate, status))

    # (a) key names are already checked by parse_prices.
    # (b) coverage of the statutory matrix.
    for key in sorted(NON_ZERO):
        if key not in series:
            errors.append("missing non-zero series fuel_duty[%s,%s]" % key)
    for key in sorted(NIL):
        if key in series:
            errors.append("nil pair fuel_duty[%s,%s] has a series" % key)
    for key in sorted(matrix):
        rec = matrix[key]
        if rec["fuelled"] and key not in NON_ZERO and key not in NIL:
            errors.append("fuelled pair fuel_duty[%s,%s] is unclassified" % key)
        if rec["fuelled"] and key in NIL and key in series:
            errors.append("fuelled nil pair has a series")

    # (c) annual coverage and intended direction. Coverage starts at the first
    # non-zero point: the diesel series has a 1750,0 anchor and then starts in
    # 1969, because the rebated gas-oil table starts there. Earlier dates are
    # clamped to 1969 by the engine; that boundary is recorded in the pass record.
    notes = []
    for key, pts in sorted(series.items()):
        years = [p[0] for p in pts]
        positive = [y for y, v in pts if v > 0]
        start = positive[0] if positive else years[0]
        have = set(years)
        missing = [y for y in range(start, years[-1] + 1) if y not in have]
        if missing:
            errors.append("fuel_duty[%s,%s] has %d missing years from %d: %s" % (
                key[0], key[1], len(missing), start, missing[:8]))
        if 2022 not in have:
            errors.append("fuel_duty[%s,%s] has no point in the 2022 cut year" % key)
    notes.append("rebated gas oil is 0 before 25 April 1933; 1d/gal (18 units) in 1933-1946; "
                 "nil in 1947-1960; 2d/gal (35 units) in 1961-1966 and 2.2d/gal (39 units) in "
                 "1967-1968; then 2.4d/gal (42 units) from 1969")
    notes.append("kerosene duty (fuel_duty[turbine,water]) matches the heavy-oil rate to 1978, "
                 "is 0.22 ppl (42 units) in 1979-1983 under HODA 1979 s.11(1)(a) as enacted, "
                 "and is nil from 13 March 1984 under Finance Act 1984 s.3(2)")

    # (c2) No multi-year gap between adjacent entries whose values differ. Such
    # a gap is the signature of the engine interpolating a step over several
    # years. Every statutory change needs the old value in the year before it.
    for key, pts in sorted(series.items()):
        for (y1, v1), (y2, v2) in zip(pts, pts[1:]):
            if y2 - y1 > 1 and v1 != v2:
                errors.append("fuel_duty[%s,%s] changes %d->%d over a %d-year gap "
                              "(%d->%d)" % (key[0], key[1], v1, v2, y2 - y1, y1, y2))
    gas_keys = [k for k in [("diesel", "track"), ("diesel", "narrowgauge_track"),
                            ("diesel", "water")] if k in series]
    diesel_road = dict(series.get(("diesel", "road"), []))
    for key in gas_keys:
        d = dict(series[key])
        for year in range(1969, 2026):
            if d.get(year, 0) > diesel_road.get(year, 0):
                errors.append("fuel_duty[%s,%s] exceeds road diesel in %d" % (
                    key[0], key[1], year))
        # Non-decreasing 1969-2011, then one cut in 2022.
        values = [d[y] for y in range(1969, 2012) if y in d]
        if any(b < a for a, b in zip(values, values[1:])):
            errors.append("fuel_duty[%s,%s] falls before 2011" % key)
        if d.get(2022, 0) >= d.get(2021, 0):
            errors.append("fuel_duty[%s,%s] has no 2022 cut" % key)
    # (c3) The gas-oil steps, and the diesel-air identity with the marine series.
    gas_track = series.get(("diesel", "track"), [])
    if gas_track:
        for year, ppg in GAS_OIL_PPG:
            expected = int(round(ppg * 0.0916523 * 192))
            got = effective(gas_track, year)
            if got != expected:
                errors.append("fuel_duty[diesel,track] %d is %r, expected %d (%.1fd/gal)" % (
                    year, got, expected, ppg))
    diesel_water = dict(series.get(("diesel", "water"), []))
    diesel_air = dict(series.get(("diesel", "air"), []))
    if set(diesel_water) != set(diesel_air):
        errors.append("fuel_duty[diesel,air] and fuel_duty[diesel,water] cover different years")
    for year in sorted(set(diesel_water) & set(diesel_air)):
        if diesel_water[year] != diesel_air[year]:
            errors.append("fuel_duty[diesel,air] %d is %d but fuel_duty[diesel,water] is %d" % (
                year, diesel_air[year], diesel_water[year]))
    avgas = dict(series.get(("petrol", "air"), []))
    petrol_road = dict(series.get(("petrol", "road"), []))
    for year in range(2009, 2026):
        if avgas.get(year, 0) > petrol_road.get(year, 0):
            errors.append("fuel_duty[petrol,air] exceeds road petrol in %d" % year)
    for year, rate in sorted(AVGAS_HALF.items()):
        expected = int(round(rate * 192))
        if avgas.get(year) != expected:
            errors.append("fuel_duty[petrol,air] %d is %r, expected %d (half-rate %.2f ppl)" % (
                year, avgas.get(year), expected, rate))
    for year, rate in sorted(AVGAS_FREE.items()):
        expected = int(round(rate * 192))
        if avgas.get(year) != expected:
            errors.append("fuel_duty[petrol,air] %d is %r, expected %d (%.2f ppl)" % (
                year, avgas.get(year), expected, rate))
    if avgas.get(2013) != 7238:
        errors.append("fuel_duty[petrol,air] 2013 is %r, expected 7238 (37.70 ppl)" % avgas.get(2013))
    if avgas.get(2021) != 7334:
        errors.append("fuel_duty[petrol,air] 2021 is %r, expected 7334 (38.20 ppl)" % avgas.get(2021))

    # (d) 2025 values and the LZ 129 years.
    for key, expected in sorted(EXPECTED_2025.items()):
        pts = dict(series.get(key, []))
        got = pts.get(2025)
        if got != expected:
            errors.append("fuel_duty[%s,%s] 2025 is %r, expected %d (%.2f ppl)" % (
                key[0], key[1], got, expected, ppl(expected)))
        else:
            print("2025 %-9s %-18s %6d = %6.2f ppl  OK" % (key[0], key[1], got, ppl(got)))
    for year, expected in [(1933, 18), (1936, 18), (1940, 18), (1946, 18), (1947, 0),
                           (1968, 39), (1969, 42)]:
        got = effective(series.get(("diesel", "air"), []), year)
        if got != expected:
            errors.append("fuel_duty[diesel,air] %d is %r, expected %d" % (
                year, got, expected))
    avgas_step = dict(series.get(("petrol", "air"), []))
    if avgas_step:
        for year, expected in [(2007, 5537), (2008, 5766), (2011, 7238)]:
            if avgas_step.get(year) != expected:
                errors.append("fuel_duty[petrol,air] %d is %r, expected %d" % (
                    year, avgas_step.get(year), expected))
    # (e) Kerosene duty for marine gas turbines: the heavy-oil rate before
    # HODA 1979, 0.22 ppl under HODA 1979 s.11(1)(a) as enacted, and nil from
    # 13 March 1984 under Finance Act 1984 s.3(2).
    turbine_water = dict(series.get(("turbine", "water"), []))
    if turbine_water:
        for year, expected in [(1965, 35), (1966, 35), (1967, 39), (1968, 39),
                               (1969, 42), (1976, 42), (1977, 106), (1978, 106),
                               (1979, 42), (1983, 42), (1984, 0), (2025, 0)]:
            if turbine_water.get(year) != expected:
                errors.append("fuel_duty[turbine,water] %d is %r, expected %d" % (
                    year, turbine_water.get(year), expected))

    print()
    for note in notes:
        print("NOTE:", note)
    if errors:
        print("RESULT: FAIL (%d)" % len(errors))
        for err in errors:
            print("  -", err)
        return 1
    print("RESULT: PASS (%d series, %d fuelled pairs)" % (
        len(series), sum(1 for r in matrix.values() if r["fuelled"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
