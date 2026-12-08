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
KEY = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)(?:\[([^\]]+)\])?(?:\[(\d+)\])?\s*=\s*(.*?)\s*$")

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


STRING_XREF_KEYS = frozenset({
    "name", "freight", "engine_type", "waytype", "smoke", "sound",
    "constraint", "upgrade", "freightimagetype",
})


def parse(path):
    cur = None
    for line in open(path, "rb"):
        text = line.decode("latin-1").strip()
        if not text or text.startswith("#"):
            continue
        if OBJ.match(text):
            if cur:
                yield cur
            cur = {"_file": os.path.relpath(path, ROOT).replace("\\", "/"),
                   "_vals": {}, "_indexed": {}, "_inline_hash": []}
            continue
        m = KEY.match(text)
        if m and cur is not None:
            key_name = m.group(1).lower()
            sub1 = (m.group(2) or "").lower()
            raw_val = m.group(4)
            if "#" in raw_val and key_name in STRING_XREF_KEYS:
                cur["_inline_hash"].append((key_name, raw_val.strip()))
            val = clean(raw_val)
            if key_name == "constraint" and sub1 == "next":
                cur["_vals"].setdefault("constraint_next", []).append(val)
            else:
                cur["_vals"].setdefault(key_name, []).append(val)
                if key_name in ("payload", "comfort",
                                "maximum_comfortable_journey_minutes",
                                "maximum_tolerable_journey_minutes",
                                "maximum_comfortable_journey_tenths",
                                "maximum_tolerable_journey_tenths"):
                    idx = int(sub1) if sub1.isdigit() else 0
                    cur["_indexed"].setdefault(key_name, {})[idx] = val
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
                "fuel_model", "fuel_density", "regen_braking_percent",
                "payload", "axle_load", "way_wear_factor", "comfort",
                "maximum_comfortable_journey_minutes",
                "maximum_tolerable_journey_minutes"}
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
            for bad_key, bad_raw in o.get("_inline_hash", ()):
                add_error(o, "%s: %s string/xref key '%s' has inline '#' comment (%r); "
                              "makeobj preserves '#' in string values"
                              % (o["_file"], name, bad_key, bad_raw))
            wt = (one(o, "waytype", "") or "").lower()
            ets = comma(one(o, "engine_type", ""))
            modes = len(ets)
            COUNTS[wt] += 1
            if modes > 0:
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
                    fm_val = num(get("fuel_per_km"))
                    if fk and fm_val:
                        add_error(o, "%s: %s mode %d has both fuel_per_kwh and fuel_per_km"
                                      % (o["_file"], name, mode))
                    if wt in WATER_AIR and fk:
                        add_error(o, "%s: %s mode %d water/air carries fuel_per_kwh"
                                      % (o["_file"], name, mode))
                    if wt in LAND and fm_val:
                        add_error(o, "%s: %s mode %d land carries fuel_per_km"
                                      % (o["_file"], name, mode))
                    if fk is not None and fk > 100000:
                        add_error(o, "%s: %s mode %d fuel_per_kwh=%g outside plausible range"
                                      % (o["_file"], name, mode, fk))
                    if wt == "maglev_track" and et == "electric" and fk is not None and not (1000 <= fk <= 1500):
                        add_error(o, "%s: %s mode %d maglev electric fuel_per_kwh=%g outside linear-motor range 1000-1500"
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
            # Scalar fields (checked on ALL vehicles, including unpowered trailers, holds and carriages).
            ar = num(one(o, "air_resistance"))
            wr = num(one(o, "water_resistance"))
            rr = num(one(o, "rolling_resistance"))
            fm = num(one(o, "fuel_model"))
            length = num(one(o, "length"))
            weight = num(one(o, "weight"))
            spd = num(mode_values(o, "speed")[0]) if mode_values(o, "speed") else None
            iy = num(one(o, "intro_year"))
            wwf = num(one(o, "way_wear_factor"))
            et0 = ets[0].lower() if ets else ""

            if ar and ar > 65535:
                add_error(o, "%s: %s air_resistance=%g exceeds uint16" % (o["_file"], name, ar))
            if ar and wr:
                add_error(o, "%s: %s has both air_resistance and water_resistance" % (o["_file"], name))
            if rr is not None and not (0 <= rr <= 500):
                add_error(o, "%s: %s rolling_resistance=%g outside 0-500" % (o["_file"], name, rr))
            # Non-wheeled bio traction must not carry wheeled rolling resistance (Issue #179).
            if wt == "road" and et0 == "bio" and name != "MailBike":
                if rr != 0:
                    add_error(o, "%s: %s non-wheeled road bio vehicle has rolling_resistance=%r (must be 0)"
                                  % (o["_file"], name, one(o, "rolling_resistance")))
            if wt == "water" and (name.startswith("BoatHorses") or name == "TowpathTractor"):
                if wr and wr > 0:
                    add_error(o, "%s: %s towpath traction carries water_resistance=%g (not a vessel hull)"
                                  % (o["_file"], name, wr))
                if fm != 1:
                    add_error(o, "%s: %s towpath traction fuel_model=%r (must be 1)"
                                  % (o["_file"], name, one(o, "fuel_model")))
                if name.startswith("BoatHorses") and rr != 0:
                    add_error(o, "%s: %s towpath horse has rolling_resistance=%r (must be 0)"
                                  % (o["_file"], name, one(o, "rolling_resistance")))
            # Solid-tyred post-1927 steam wagons must not carry pneumatic rolling resistance.
            if (wt == "road" and iy is not None and iy >= 1928 and spd is not None and spd <= 20
                    and wwf is not None and wwf >= 5000 and rr is not None and rr <= 55):
                add_error(o, "%s: %s solid-tyre steam wagon (speed=%g, wwf=%g) carries pneumatic rolling_resistance=%g"
                              % (o["_file"], name, spd, wwf, rr))
            # Water hold modules must suppress the 25.0 N/(m/s)^2 water default and never carry water_resistance.
            is_water_hold = (wt == "water" and (o["_file"].startswith("boats/holds/")
                             or name.endswith("AddMail") or name.endswith("(AddMail)")))
            if is_water_hold:
                if wr and wr > 0:
                    add_error(o, "%s: %s water hold carries water_resistance=%g (must be absent)"
                                  % (o["_file"], name, wr))
                if ar != 1:
                    add_error(o, "%s: %s water hold has air_resistance=%r (must be 1 to suppress 25.0 default)"
                                  % (o["_file"], name, one(o, "air_resistance")))
            # Zero-length, zero-weight land modules must carry air_resistance=1.
            if (wt in ("road", "track", "narrowgauge_track") and length == 0
                    and (weight is None or weight == 0)):
                if ar != 1:
                    add_error(o, "%s: %s zero-length zero-weight land module has air_resistance=%r (must be 1)"
                                  % (o["_file"], name, one(o, "air_resistance")))
            # Water displacement resistance domain and ceiling.
            if wr and wr > 0:
                if wt != "water":
                    add_error(o, "%s: %s non-water vehicle carries water_resistance=%g" % (o["_file"], name, wr))
                if fm not in (None, 0, 2):
                    add_error(o, "%s: %s carries water_resistance=%g with fuel_model=%g"
                                  % (o["_file"], name, wr, fm))
                if wr > 500000:
                    add_error(o, "%s: %s water_resistance=%g exceeds plausible hull ceiling 500000 (check non-displacement or Froude blowup)"
                                  % (o["_file"], name, wr))
            # Unpowered road trailers with speed >= 20 must carry standalone drag (>= 150), not pre-20% increment values.
            if (wt == "road" and modes == 0 and (length is None or length > 0)
                    and spd is not None and spd >= 20 and (ar is None or ar < 150)):
                add_error(o, "%s: %s road trailer air_resistance=%r below standalone threshold 150"
                              % (o["_file"], name, one(o, "air_resistance")))
            if fm is not None and not (0 <= fm <= 5):
                add_error(o, "%s: %s fuel_model=%g outside 0-5" % (o["_file"], name, fm))
            alt = num(one(o, "cruise_altitude_meters"))
            if alt is not None and not (0 <= alt <= 20000):
                add_error(o, "%s: %s cruise_altitude_meters=%g outside 0-20000" % (o["_file"], name, alt))
            gf = num(one(o, "ground_fuel_km"))
            if gf is not None and not (0 <= gf <= 6553.5):
                add_error(o, "%s: %s ground_fuel_km=%g outside 0-6553.5" % (o["_file"], name, gf))
            if weight is not None and weight > 1000000:
                add_error(o, "%s: %s weight=%g outside plausible range" % (o["_file"], name, weight))
            frw = num(one(o, "fuel_ref_weight"))
            if frw is not None and frw > 1000000:
                add_error(o, "%s: %s fuel_ref_weight=%g outside plausible range" % (o["_file"], name, frw))
            # Vessel-grouped displacement scaling (convoy.cc Option-A water physics):
            # a zero-payload displacement hull that couples to cargo holds must declare
            # fuel_ref_weight equal to the whole vessel's laden displacement; omitting it
            # falls back to bare hull tare (get_max_loading_weight() / 1000).
            if wt == "water" and wr and wr > 0 and fm in (None, 0, 2):
                payloads = [num(v) or 0.0 for v in vals(o, "payload")]
                own_payload = sum(payloads)
                cnext = [v for v in vals(o, "constraint_next") if v.lower() not in ("none", "any", "")]
                if own_payload == 0 and cnext and (frw is None or frw <= 0):
                    add_error(o, "%s: %s zero-payload hull+holds vessel omits fuel_ref_weight (must declare whole-vessel laden displacement)"
                                  % (o["_file"], name))
            # Issue #179 follow-up Gate 2 invariants:
            # 1) Modern road vehicles (intro_year >= 1954) must not exceed 12 t single-axle load (UK legal max <= 11.5 t).
            axl = num(one(o, "axle_load"))
            if wt == "road" and iy is not None and iy >= 1954 and axl is not None and axl > 12:
                add_error(o, "%s: %s modern road axle_load=%g exceeds 12 t default road limit"
                              % (o["_file"], name, axl))
            # 2) Cargo aircraft piece/cooled implied mass must not exceed 1.25 x fuel_ref_weight.
            fr = (one(o, "freight", "") or "").lower()
            if wt == "air" and fr in ("bucher", "meat", "fish", "vegetables", "fruit") and frw and frw > 0:
                unit_kg = {"bucher": 810, "meat": 410, "fish": 410, "vegetables": 700, "fruit": 730}[fr]
                own_pay = sum(num(v) or 0.0 for v in vals(o, "payload"))
                cargo_t = own_pay * unit_kg / 1000.0
                if cargo_t > 0.55 * frw:
                    add_error(o, "%s: %s cargo aircraft implied load %.1f t exceeds 0.55 x fuel_ref_weight %.0f t"
                                  % (o["_file"], name, cargo_t, frw))
            # 3) Explicit comfort journey-time bounds (uint16 tenths <= 6553 min; comfortable <= tolerable)
            #    and passenger comfort monotonicity across classes.
            idx_map = o.get("_indexed", {})
            pay_by_c = {k: num(v) or 0.0 for k, v in idx_map.get("payload", {}).items()}
            comf_by_c = {k: num(v) or 0.0 for k, v in idx_map.get("comfort", {}).items()}
            mc_by_c = {k: num(v) for k, v in idx_map.get("maximum_comfortable_journey_minutes", {}).items()}
            mt_by_c = {k: num(v) for k, v in idx_map.get("maximum_tolerable_journey_minutes", {}).items()}
            for c_idx in sorted(set(mc_by_c) | set(mt_by_c)):
                mc_v = mc_by_c.get(c_idx)
                mt_v = mt_by_c.get(c_idx)
                if mc_v is not None and not (1 <= mc_v <= 6553):
                    add_error(o, "%s: %s class %d maximum_comfortable_journey_minutes=%g outside 1-6553"
                                  % (o["_file"], name, c_idx, mc_v))
                if mt_v is not None and not (1 <= mt_v <= 6553):
                    add_error(o, "%s: %s class %d maximum_tolerable_journey_minutes=%g outside 1-6553"
                                  % (o["_file"], name, c_idx, mt_v))
                if mc_v is not None and mt_v is not None and mc_v > mt_v:
                    add_error(o, "%s: %s class %d comfortable=%g > tolerable=%g (unsigned wrap hazard)"
                                  % (o["_file"], name, c_idx, mc_v, mt_v))
            if fr == "passagiere":
                active_c = sorted(k for k, p in pay_by_c.items() if p > 0)
                for a, b in zip(active_c, active_c[1:]):
                    ca, cb = comf_by_c.get(a, 0.0), comf_by_c.get(b, 0.0)
                    if ca > 0 and cb > 0 and ca > cb:
                        add_error(o, "%s: %s passenger comfort inversion class %d (%g) > class %d (%g)"
                                      % (o["_file"], name, a, ca, b, cb))
                    mca, mcb = mc_by_c.get(a), mc_by_c.get(b)
                    if mca is not None and mcb is not None and mca > mcb:
                        add_error(o, "%s: %s comfortable minutes inversion class %d (%g) > class %d (%g)"
                                      % (o["_file"], name, a, mca, b, mcb))
                    mta, mtb = mt_by_c.get(a), mt_by_c.get(b)
                    if mta is not None and mtb is not None and mta > mtb:
                        add_error(o, "%s: %s tolerable minutes inversion class %d (%g) > class %d (%g)"
                                      % (o["_file"], name, a, mta, b, mtb))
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
