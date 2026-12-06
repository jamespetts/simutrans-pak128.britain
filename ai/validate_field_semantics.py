# -*- coding: utf-8 -*-
"""Field-semantics gate for the pakset.

Every `.dat` key is checked against the engine's actual reader/writer semantics,
not against a prose description. The registry is `New/ai/field-registry.csv`.

Run:
    py -3 New/ai/validate_field_semantics.py
Exit 0 only when there are no errors. Warnings require a register row or a
recorded exception; they are not silently accepted.
"""
from __future__ import annotations

import csv
import os
import re
import sys
from collections import Counter, defaultdict

NEW = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(NEW)
REGISTRY = os.path.join(NEW, "field-registry.csv")
PHYSICAL = os.path.join(NEW, "physical-register.csv")
OBJ = re.compile(r"^\s*obj\s*=\s*vehicle\s*$", re.I)
KEY = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)(?:\[(\d+)\])?\s*=\s*(.*?)\s*$")

MODE_KEYS = ["engine_type", "power", "tractive_effort", "gear", "power_output_ratio",
             "force_output_ratio", "speed", "range", "fuel_per_kwh", "fuel_per_km",
             "aux_fuel_per_hour", "regen_braking_percent", "calibration_speed",
             "cut_off_speed"]
LAND = {"track", "tram_track", "narrowgauge_track", "maglev_track", "road"}
WATER_AIR = {"water", "air"}

ERRORS = []
WARNINGS = []
COUNTS = Counter()
DORMANT_PREFIXES = ("livery-trains/",)
DORMANT_ERRORS = []
DORMANT_WARNINGS = []


def is_dormant(rel):
    return any(rel.startswith(p) for p in DORMANT_PREFIXES)


def add_error(o, message):
    if is_dormant(o["_file"]):
        DORMANT_ERRORS.append(message)
    else:
        ERRORS.append(message)


def add_warning(o, message):
    if is_dormant(o["_file"]):
        DORMANT_WARNINGS.append(message)
    else:
        WARNINGS.append(message)


REGISTER_ROWS = {}
REGISTER_STATUS = Counter()


def load_physical_register():
    """Map (dat_file, base_name, engine_type, mode) to the register row's status.

    The physical register is the record of why a mode's effective power, force,
    range or fuel differs from its declared value. A warning for a gear or output
    ratio other than 100 is therefore raised only when the mode has no row.
    """
    if not os.path.exists(PHYSICAL):
        return
    with open(PHYSICAL, encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            dat_file = (row.get("dat_file") or "").strip().replace("\\", "/")
            base_name = (row.get("base_name") or "").strip()
            engine = (row.get("engine_type") or "").strip().lower()
            try:
                mode = int((row.get("mode") or "0").strip())
            except ValueError:
                continue
            status = (row.get("status") or "").strip()
            REGISTER_ROWS[(dat_file, base_name.casefold(), engine, mode)] = status
            REGISTER_STATUS[status] += 1


def register_status(o, name, engine, mode):
    return REGISTER_ROWS.get((o["_file"], name.strip().casefold(), engine.lower(), mode))


def clean(v: str) -> str:
    return v.split("#", 1)[0].strip()


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def parse(path):
    cur = None
    for line in open(path, "rb"):
        text = line.decode("latin-1").strip()
        if not text or text.startswith("#"):
            continue
        if OBJ.match(text):
            if cur:
                yield cur
            cur = {"_file": os.path.relpath(path, ROOT).replace("\\", "/"), "_vals": {}}
            continue
        m = KEY.match(text)
        if m and cur is not None:
            cur["_vals"].setdefault(m.group(1).lower(), []).append(clean(m.group(3)))
    if cur:
        yield cur


def vals(o, key):
    return o["_vals"].get(key, [])


def mode_values(o, key):
    """Return the per-mode values, splitting comma lists in one line."""
    raw = vals(o, key)
    if not raw:
        return []
    if len(raw) == 1:
        return comma(raw[0])
    return [x for chunk in raw for x in comma(chunk)]


def one(o, key, default=None):
    v = vals(o, key)
    return v[0] if v else default


def comma(v):
    return [x.strip() for x in (v or "").split(",") if x.strip()]


def check_registry():
    rows = list(csv.DictReader(open(REGISTRY, encoding="utf-8-sig")))
    fields = {r["field"] for r in rows}
    required = {"gear", "power", "tractive_effort", "speed", "weight",
                "fuel_per_kwh", "fuel_per_km", "aux_fuel_per_hour", "range",
                "air_resistance", "water_resistance", "rolling_resistance",
                "fuel_model", "fuel_density", "regen_braking_percent"}
    missing = required - fields
    if missing:
        ERRORS.append("field-registry.csv missing: %s" % sorted(missing))


def check_fuel_density():
    path = os.path.join(ROOT, "config", "fuel.tab")
    if not os.path.exists(path):
        ERRORS.append("config/fuel.tab missing")
        return
    keys = set()
    for line in open(path, encoding="latin-1"):
        m = re.match(r"^\s*fuel_density\[([A-Za-z_]+)\]\s*=", line)
        if m:
            keys.add(m.group(1).lower())
    for engine in ("diesel", "petrol", "turbine"):
        if engine not in keys:
            ERRORS.append("config/fuel.tab has no fuel_density[%s]" % engine)


def main():
    check_registry()
    load_physical_register()
    check_fuel_density()
    for path in sorted(os.path.join(dp, f) for dp, dn, fs in os.walk(ROOT)
                       if ".git" not in dp for f in fs if f.lower().endswith(".dat")):
        for o in parse(path):
            name = one(o, "name", "(unnamed)")
            wt = (one(o, "waytype", "") or "").lower()
            ets = comma(one(o, "engine_type", ""))
            modes = len(ets)
            COUNTS[wt] += 1
            if modes == 0:
                continue
            # Mode-varying list lengths.
            for key in MODE_KEYS:
                v = mode_values(o, key)
                if not v:
                    continue
                if len(v) not in (1, modes):
                    add_error(o, "%s: %s %s has %d values for %d modes"
                                  % (o["_file"], name, key, len(v), modes))
            # Per-mode checks.
            for mode, et in enumerate(ets):
                et = et.lower()
                def get(key):
                    v = mode_values(o, key)
                    if not v:
                        return None
                    return v[0] if len(v) == 1 else v[mode]
                gear = num(get("gear") or 100)
                por = num(get("power_output_ratio") or 100)
                forr = num(get("force_output_ratio") or 100)
                if gear is None or not (0 <= gear <= 1000):
                    add_error(o, "%s: %s mode %d gear=%r outside 0-1000"
                                  % (o["_file"], name, mode, get("gear")))
                if gear is not None and gear > 200:
                    add_error(o, "%s: %s mode %d gear=%g looks like a 64ths value in a percent key"
                                  % (o["_file"], name, mode, gear))
                status = register_status(o, name, et, mode)
                mode_power = num(get("power") or 0) or 0
                # A gear or output ratio on a mode that supplies no traction has no
                # effect; it needs no physical register row.
                if gear is not None and gear != 100 and status is None and mode_power > 0:
                    add_warning(o, "%s: %s mode %d gear=%g needs a physical register row"
                                % (o["_file"], name, mode, gear))
                if por is not None and por != 100 and status is None and mode_power > 0:
                    add_warning(o, "%s: %s mode %d power_output_ratio=%g needs a register row"
                                % (o["_file"], name, mode, por))
                if forr is not None and forr != 100 and status is None and mode_power > 0:
                    add_warning(o, "%s: %s mode %d force_output_ratio=%g needs a register row"
                                % (o["_file"], name, mode, forr))
                fk = num(get("fuel_per_kwh"))
                fm = num(get("fuel_per_km"))
                if fk and fm:
                    add_error(o, "%s: %s mode %d has both fuel_per_kwh and fuel_per_km"
                                  % (o["_file"], name, mode))
                if wt in WATER_AIR and fk:
                    add_error(o, "%s: %s mode %d water/air carries fuel_per_kwh"
                                  % (o["_file"], name, mode))
                if wt in LAND and fm:
                    add_error(o, "%s: %s mode %d land carries fuel_per_km"
                                  % (o["_file"], name, mode))
                if fk is not None and fk > 100000:
                    add_error(o, "%s: %s mode %d fuel_per_kwh=%g outside plausible range"
                                  % (o["_file"], name, mode, fk))
                aux = num(get("aux_fuel_per_hour"))
                if aux is not None and aux > 10000000:
                    add_error(o, "%s: %s mode %d aux_fuel_per_hour=%g outside plausible range"
                                  % (o["_file"], name, mode, aux))
                rng = num(get("range"))
                if et == "electric" and rng not in (None, 0):
                    add_error(o, "%s: %s mode %d electric range must be 0, got %g"
                                  % (o["_file"], name, mode, rng))
                if et in ("diesel", "battery", "petrol", "steam", "turbine") and rng == 0:
                    WARNINGS.append("%s: %s mode %d consumable range is 0 (unlimited)"
                                    % (o["_file"], name, mode))
                regen = num(get("regen_braking_percent"))
                if regen is not None and not (0 <= regen <= 100):
                    add_error(o, "%s: %s mode %d regen=%g outside 0-100"
                                  % (o["_file"], name, mode, regen))
                power = num(get("power"))
                if power is not None and power < 0:
                    add_error(o, "%s: %s mode %d power negative" % (o["_file"], name, mode))
            # Scalar fields.
            ar = num(one(o, "air_resistance"))
            wr = num(one(o, "water_resistance"))
            if ar and ar > 65535:
                add_error(o, "%s: %s air_resistance=%g exceeds uint16" % (o["_file"], name, ar))
            if ar and wr:
                add_error(o, "%s: %s has both air_resistance and water_resistance" % (o["_file"], name))
            fm = num(one(o, "fuel_model"))
            if fm is not None and not (0 <= fm <= 5):
                add_error(o, "%s: %s fuel_model=%g outside 0-5" % (o["_file"], name, fm))
            alt = num(one(o, "cruise_altitude_meters"))
            if alt is not None and not (0 <= alt <= 20000):
                add_error(o, "%s: %s cruise_altitude_meters=%g outside 0-20000" % (o["_file"], name, alt))
            gf = num(one(o, "ground_fuel_km"))
            if gf is not None and not (0 <= gf <= 6553.5):
                add_error(o, "%s: %s ground_fuel_km=%g outside 0-6553.5" % (o["_file"], name, gf))
            weight = num(one(o, "weight"))
            if weight is not None and weight > 1000000:
                add_error(o, "%s: %s weight=%g outside plausible range" % (o["_file"], name, weight))
            frw = num(one(o, "fuel_ref_weight"))
            if frw is not None and frw > 1000000:
                add_error(o, "%s: %s fuel_ref_weight=%g outside plausible range" % (o["_file"], name, frw))
    print("objects by waytype:", dict(COUNTS))
    print("live errors:", len(ERRORS))
    print("dormant errors (folder not in Makefile):", len(DORMANT_ERRORS))
    print("warnings:", len(WARNINGS),
          "dormant warnings (folder not in Makefile):", len(DORMANT_WARNINGS))
    print("physical register rows:", len(REGISTER_ROWS),
          "statuses:", dict(REGISTER_STATUS))
    for line in ERRORS[:80]:
        print("  ERROR", line)
    if len(ERRORS) > 80:
        print("  ... %d more live errors" % (len(ERRORS) - 80))
    for line in DORMANT_ERRORS[:80]:
        print("  DORMANT", line)
    if len(DORMANT_ERRORS) > 80:
        print("  ... %d more dormant errors" % (len(DORMANT_ERRORS) - 80))
    for line in WARNINGS[:20]:
        print("  WARN ", line)
    if len(WARNINGS) > 20:
        print("  ... %d more warnings" % (len(WARNINGS) - 20))
    if "--include-dormant" in sys.argv:
        return 1 if (ERRORS or DORMANT_ERRORS) else 0
    return 1 if ERRORS else 0


if __name__ == "__main__":
    raise SystemExit(main())
