# -*- coding: utf-8 -*-
"""Full-fleet physics equilibrium pre-gate for Pak128.Britain-Ex.

Evaluates equilibrium speed under the exact Simutrans-Extended ex-15 one-force
equations (convoy.cc::active_drag_coefficient, adverse_summary_t::finalize,
vehicle_desc_t::get_air_resistance, vehicle_desc_t::get_transmission_factor)
across standalone vehicles and representative coupled consists.

Run:
    py -3 New/ai/fuel/audit_fleet_equilibrium.py
Exit 0 only when zero critical stalls or coupled-consist regressions occur.
"""
from __future__ import annotations

import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NEW_ROOT = os.path.dirname(os.path.dirname(HERE))
G = 9.80665
OBJ_RE = re.compile(r"^\s*obj\s*=\s*vehicle\s*$", re.I)
KEY_RE = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)(?:\[([^\]]+)\])?\s*=\s*(.*?)\s*$")
DORMANT_DIRS = {"livery-trains"}

TRAILING_DRAG_PCT = {
    "track": 20.0,
    "road": 20.0,
    "tram_track": 20.0,
    "narrowgauge_track": 20.0,
    "maglev_track": 20.0,
    "monorail_track": 20.0,
}

# Exact engine defaults from vehicle_desc.h / simconst.h
ROLLING_DEFAULT = {
    "track": 10,
    "narrowgauge_track": 10,
    "tram_track": 15,
    "road": 15,
    "water": 10,
    "air": 10,
    "maglev_track": 0,
    "monorail_track": 10,
}
AIR_DEFAULT = {
    "track": 400,
    "narrowgauge_track": 400,
    "tram_track": 400,
    "road": 100,
    "water": 2500,
    "air": 100,
    "maglev_track": 400,
    "monorail_track": 400,
}
WAY_BASE_FRICTION = {
    "track": 0.001,
    "narrowgauge_track": 0.001,
    "tram_track": 0.001,
    "road": 0.004,
    "water": 0.001,
    "air": 0.0,
    "maglev_track": 0.0,
    "monorail_track": 0.001,
}


def load_goods_weights() -> dict[str, float]:
    weights: dict[str, float] = {}
    goods_dir = os.path.join(NEW_ROOT, "goods")
    if not os.path.isdir(goods_dir):
        return weights
    for fn in sorted(os.listdir(goods_dir)):
        if not fn.lower().endswith(".dat"):
            continue
        cur = {}
        for line in open(os.path.join(goods_dir, fn), "rb"):
            t = line.decode("utf-8", errors="replace").split("#", 1)[0].strip()
            if not t:
                continue
            if re.match(r"^-{2,}$", t) or t.lower() == "obj=good":
                if cur.get("name"):
                    weights[cur["name"].lower()] = float(cur.get("weight_per_unit", 1000))
                cur = {}
                continue
            if "=" in t:
                k, v = t.split("=", 1)
                cur[k.strip().lower()] = v.strip()
        if cur.get("name"):
            weights[cur["name"].lower()] = float(cur.get("weight_per_unit", 1000))
    return weights


def load_live_vehicles() -> dict[str, dict]:
    by_name: dict[str, dict] = {}
    for dp, dn, fs in os.walk(NEW_ROOT):
        if ".git" in dp:
            continue
        rel_dir = os.path.relpath(dp, NEW_ROOT).replace("\\", "/")
        top = rel_dir.split("/")[0]
        if top in DORMANT_DIRS:
            continue
        for f in sorted(fs):
            if not f.lower().endswith(".dat"):
                continue
            path = os.path.join(dp, f)
            rel = os.path.relpath(path, NEW_ROOT).replace("\\", "/")
            cur = None
            for line in open(path, "rb"):
                t = line.decode("utf-8", errors="replace").split("#", 1)[0].strip()
                if not t:
                    continue
                if re.match(r"^-{2,}$", t):
                    if cur and cur["_vals"].get("name"):
                        by_name[cur["_vals"]["name"][0]] = cur
                    cur = None
                    continue
                if OBJ_RE.match(t):
                    if cur and cur["_vals"].get("name"):
                        by_name[cur["_vals"]["name"][0]] = cur
                    cur = {"_file": rel, "_vals": {}, "_payloads": []}
                    continue
                m = KEY_RE.match(t)
                if m and cur is not None:
                    k = m.group(1).lower()
                    v = m.group(3).strip()
                    if k == "payload":
                        try:
                            cur["_payloads"].append(float(v))
                        except ValueError:
                            pass
                    cur["_vals"].setdefault(k, []).append(v)
            if cur and cur["_vals"].get("name"):
                by_name[cur["_vals"]["name"][0]] = cur
    return by_name


def gval(o, key, default=None):
    v = o["_vals"].get(key)
    return v[0] if v else default


def gnum(o, key, default=None):
    v = gval(o, key)
    if v is None:
        return default
    try:
        return float(v.split(",")[0].strip())
    except ValueError:
        return default


def gmode(o, key, mode=0, default=None):
    v = o["_vals"].get(key)
    if not v:
        return default
    parts = [p.strip() for chunk in v for p in chunk.split(",") if p.strip()]
    if not parts:
        return default
    raw = parts[0] if len(parts) == 1 else (parts[mode] if mode < len(parts) else parts[0])
    try:
        return float(raw)
    except ValueError:
        return default


def vehicle_mass_kg(o, loaded: bool, gw: dict[str, float]) -> float:
    w_t = gnum(o, "weight", 0.0) or 0.0
    m = w_t * 1000.0
    if loaded:
        cap = sum(o["_payloads"])
        if cap > 0:
            frt = (gval(o, "freight", "") or "").lower()
            m += cap * gw.get(frt, 1000.0)
    return m


def fuel_model_of(o) -> int:
    fm = int(gnum(o, "fuel_model", 0) or 0)
    if fm != 0:
        return fm
    wt = (gval(o, "waytype", "") or "").lower()
    if wt == "water":
        return 2
    if wt == "air":
        return 4
    return 1


def get_air_resistance(o) -> float:
    wt = (gval(o, "waytype", "") or "").lower()
    ar = gnum(o, "air_resistance")
    if ar is None or ar == 0:
        return AIR_DEFAULT.get(wt, 100) / 100.0
    return ar / 100.0


def get_rolling_resistance(o) -> float:
    wt = (gval(o, "waytype", "") or "").lower()
    rr = gnum(o, "rolling_resistance")
    if rr is None:
        return ROLLING_DEFAULT.get(wt, 10) / 10000.0
    return rr / 10000.0


def active_drag(o, mass_kg: float, gw: dict[str, float]) -> float:
    fm = fuel_model_of(o)
    if fm == 2:
        wr = (gnum(o, "water_resistance", 0.0) or 0.0) / 100.0
        if wr > 0:
            frw = gnum(o, "fuel_ref_weight", 0.0) or 0.0
            ref_kg = frw * 1000.0 if frw > 0 else vehicle_mass_kg(o, True, gw)
            if ref_kg > 0:
                return wr * ((mass_kg / ref_kg) ** (2.0 / 3.0))
            return wr
        return get_air_resistance(o)
    if fm == 4:
        frw = gnum(o, "fuel_ref_weight", 0.0) or 0.0
        ref_kg = frw * 1000.0 if frw > 0 else vehicle_mass_kg(o, True, gw)
        if ref_kg > 0:
            return get_air_resistance(o) * (mass_kg / ref_kg)
        return get_air_resistance(o)
    return get_air_resistance(o)


def solve_consist(consist: list[dict], loaded: bool, gw: dict[str, float], mode: int = 0) -> tuple[float, float]:
    wt = (gval(consist[0], "waytype", "") or "").lower()
    base_fr = WAY_BASE_FRICTION.get(wt, 0.001)
    max_speed_kmh = min(gmode(v, "speed", mode, 0.0) or 0.0 for v in consist)
    if max_speed_kmh <= 0:
        return 0.0, 0.0

    mass_sum = 0.0
    fr_num = 0.0
    cf_lead = 0.0
    cf_trail = 0.0
    cf_all = 0.0
    has_wr = False

    # Option-A vessel-grouped displacement scaling (convoy.cc::adverse_summary_t):
    # a displacement hull with water_resistance > 0 and reference mass > 0
    # scales its coefficient by (vessel_mass / fuel_ref_weight)^(2/3), where
    # vessel_mass sums the hull plus trailing vehicles up to the next hull.
    pending_open = False
    pending_water = 0.0
    pending_ref = 0.0
    pending_mass = 0.0

    def close_pending_hull() -> None:
        nonlocal pending_open, pending_mass, cf_all
        if pending_open:
            cf_all += pending_water * ((pending_mass / pending_ref) ** (2.0 / 3.0))
            pending_open = False
            pending_mass = 0.0

    for i, v in enumerate(consist):
        m = vehicle_mass_kg(v, loaded, gw)
        mass_sum += m
        fr_num += get_rolling_resistance(v) * m
        wr = (gnum(v, "water_resistance", 0.0) or 0.0) / 100.0
        fm = fuel_model_of(v)
        frw = gnum(v, "fuel_ref_weight", 0.0) or 0.0
        ref_kg = frw * 1000.0 if frw > 0 else vehicle_mass_kg(v, True, gw)
        if wr > 0:
            has_wr = True
        if fm == 2 and wr > 0 and ref_kg > 0:
            if pending_open:
                close_pending_hull()
            pending_open = True
            pending_water = wr
            pending_ref = ref_kg
            d = active_drag(v, m, gw)
        else:
            d = active_drag(v, m, gw)
            cf_all += d
        pending_mass += m
        if i == 0:
            cf_lead = d
        else:
            cf_trail += d
    close_pending_hull()

    if wt == "water":
        cf = cf_all if has_wr else cf_lead
    elif wt == "air":
        cf = cf_lead
    else:
        pct = TRAILING_DRAG_PCT.get(wt, 20.0) / 100.0
        cf = cf_lead + pct * cf_trail

    fr_total = (fr_num / mass_sum if mass_sum > 0 else 0.0) + base_fr
    f_roll = mass_sum * G * fr_total

    # Available tractive force at speed v_ms (exact match to vehicle_desc.cc:455-734)
    def f_drive(v_ms: float) -> float:
        total = 0.0
        for v in consist:
            p_kw = gmode(v, "power", mode, 0.0) or 0.0
            te_kn = gmode(v, "tractive_effort", mode, 0.0) or 0.0
            if p_kw <= 0 and te_kn <= 0:
                continue
            gear = (gmode(v, "gear", mode, 100.0) or 100.0) / 100.0
            por = (gmode(v, "power_output_ratio", mode, 100.0) or 100.0) / 100.0
            forr = (gmode(v, "force_output_ratio", mode, 100.0) or 100.0) / 100.0
            p_eff_w = p_kw * 1000.0 * gear * por
            f_eff_n = te_kn * 1000.0 * gear * forr
            et = (gval(v, "engine_type", "") or "").split(",")[0].strip().lower()
            v_wt = (gval(v, "waytype", "") or "").lower()
            v_des = (gmode(v, "speed", mode, 0.0) or 0.0) / 3.6

            if v_wt == "water":
                is_prop = (fuel_model_of(v) == 2 and p_kw > 0
                           and et not in ("sail", "bio", ""))
                if not is_prop:
                    # Non-propeller water craft (sail, bio, fuel_model 1 or 3): constant force
                    if f_eff_n <= 0:
                        f_eff_n = p_eff_w / max(v_des, 1.0)
                    total += f_eff_n
                else:
                    # Propeller water craft: bollard pull = 200% of P/v_des when te==0
                    if f_eff_n <= 0:
                        f_eff_n = p_eff_w * 2.0 / max(v_des, 1.0)
                    total += min(f_eff_n, p_eff_w / max(v_ms, 0.1))
            else:
                if f_eff_n <= 0:
                    if v_wt in ("track", "tram_track", "narrowgauge_track", "maglev_track", "monorail_track") and et == "steam" and v_des > 0:
                        f_eff_n = p_eff_w / (0.5 * v_des)
                    else:
                        f_eff_n = p_eff_w / 10.0
                if p_eff_w <= 0:
                    p_eff_w = f_eff_n * 10.0
                total += min(f_eff_n, p_eff_w / max(v_ms, 0.1))
        return total

    v_cap = max_speed_kmh / 3.6
    if f_drive(0.01) <= f_roll:
        return 0.0, max_speed_kmh
    if f_drive(v_cap) >= f_roll + cf * v_cap * v_cap:
        return max_speed_kmh, max_speed_kmh

    lo, hi = 0.01, v_cap
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if f_drive(mid) >= f_roll + cf * mid * mid:
            lo = mid
        else:
            hi = mid
    return lo * 3.6, max_speed_kmh


COUPLED_TESTS = [
    ("Issue #179: 3x Clydesdale + OmnibusDoubleGardenseat", ["road-horse-clydesdale-double", "road-horse-clydesdale-single", "OmnibusDoubleGardenseat"], 0.95),
    ("Hackney + HackneyCarriage", ["road-horse-hackney-single", "HackneyCarriage"], 0.95),
    ("Hackney + hansom-cab", ["road-horse-hackney-single", "hansom-cab"], 0.95),
    ("LivestockDrover solo", ["LivestockDrover"], 0.95),
    ("MailBike solo", ["MailBike"], 0.95),
    ("BoatHorsesFly + FlyboatMail", ["BoatHorsesFly", "FlyboatMail"], 0.95),
    ("TowpathTractor + SteelHullUnpoweredNarrowboatBulk", ["TowpathTractor", "SteelHullUnpoweredNarrowboatBulk"], 0.95),
    ("ThameslineRiverbus solo", ["ThameslineRiverbus"], 0.95),
    ("TyneFerry solo", ["TyneFerry"], 0.95),
    ("SeineNetterDiesel solo", ["SeineNetterDiesel"], 0.95),
    ("SSGreatEastern + SSGreatEasternAddMail", ["SSGreatEastern", "SSGreatEasternAddMail"], 0.95),
    ("ClipperHull + 3 holds", ["ClipperHull", "ClipperAddBulk", "ClipperAddPiece", "ClipperAddMail"], 0.95),
    ("BlackwallFrigateHull + Bulk hold", ["BlackwallFrigateHull", "BlackwallFrigateAddBulk"], 0.95),
    ("BrigHull + Bulk hold", ["BrigHull", "BrigAddBulk"], 0.95),
    ("SchoonerHull + Bulk hold", ["SchoonerHull", "SchoonerAddBulk"], 0.95),
    ("EastIndiamanHull + Bulk hold", ["EastIndiamanHull", "EastIndiamanAddBulk"], 0.95),
    ("WindjammerHull + Bulk hold", ["WindjammerHull", "WindjammerAddBulk"], 0.95),
    ("BTCLordWarden + Mail hold", ["BTCLordWarden", "BTCLordWardenAddMail"], 0.95),
    ("SealinkHorsa + Piece hold", ["SealinkHorsa", "SealinkHorsaAddPiece"], 0.95),
    ("RMU-aerocab + 2x RMUbox + rear", ["RMU-aerocab(front)", "RMUbox(piece)", "RMUbox(piece)", "RMU-aerocab(rear)"], 0.95),
    ("GWR-Gloucester-Railcar solo", ["GWR-Gloucester-Railcar"], 0.94),
    ("gwr-swindon-railcar solo", ["gwr-swindon-railcar"], 0.95),
    ("leyland-railbus solo", ["leyland-railbus"], 0.95),
    ("ThornycroftAmazonTractor + Bulk trailer", ["ThornycroftAmazonTractor", "ThornycroftAmazonBulk"], 0.85),
    ("ThornycroftQArticTractor + Bulk trailer", ["ThornycroftQArticTractor", "ThornycroftQArticBulk"], 0.85),
]


def main() -> int:
    gw = load_goods_weights()
    by_name = load_live_vehicles()
    fails = []
    stalls = []

    for label, names, min_ratio in COUPLED_TESTS:
        missing = [n for n in names if n not in by_name]
        if missing:
            fails.append(f"MISSING objects for {label}: {missing}")
            continue
        cons = [by_name[n] for n in names]
        e, ms = solve_consist(cons, False, gw)
        l, _ = solve_consist(cons, True, gw)
        if e < min_ratio * ms or l < min_ratio * ms:
            fails.append(f"{label}: E/L={e:.1f}/{l:.1f} vs {ms:.0f} km/h (min {min_ratio*100:.0f}%)")

    # Fleet-wide loaded zero-speed stall screen on every standalone powered vehicle
    for nm, o in sorted(by_name.items()):
        wt = (gval(o, "waytype", "") or "").lower()
        if wt == "air":
            continue
        p = gmode(o, "power", 0, 0.0) or 0.0
        spd = gmode(o, "speed", 0, 0.0) or 0.0
        if p <= 0 or spd <= 0:
            continue
        l, ms = solve_consist([o], True, gw)
        if l < 1.0:
            stalls.append(f"{o['_file']}: {nm} loaded speed={l:.1f} km/h (STALL)")

    # Water hold phantom-drag check: adding cargo holds to a hull must not add >= 1.0 N/(m/s)^2 per hold
    hold_pairs = [
        ("SSGreatEastern", ["SSGreatEasternAddMail"]),
        ("ClipperHull", ["ClipperAddBulk", "ClipperAddPiece", "ClipperAddMail"]),
        ("ClydeCargoSteamerHull", ["ClydeCargoSteamerAddBulk", "ClydeCargoSteamerAddPiece", "ClydeCargoSteamerAddMail"]),
    ]
    for hull_name, hold_names in hold_pairs:
        if hull_name not in by_name or any(h not in by_name for h in hold_names):
            continue
        hull = by_name[hull_name]
        hull_drag = active_drag(hull, vehicle_mass_kg(hull, False, gw), gw)
        extra_drag = sum(active_drag(by_name[h], vehicle_mass_kg(by_name[h], False, gw), gw) for h in hold_names)
        if extra_drag > 0.1 * len(hold_names):
            fails.append(f"Water hold phantom drag on {hull_name} + {len(hold_names)} holds: +{extra_drag:.2f} N/(m/s)^2 (hull={hull_drag:.2f})")

    print(f"Fleet equilibrium pre-gate: {len(by_name)} live vehicles, {len(COUPLED_TESTS)} consist checks")
    print(f"  coupled consist failures: {len(fails)}")
    print(f"  loaded zero-speed stalls: {len(stalls)}")
    for line in fails:
        print("  FAIL", line)
    for line in stalls:
        print("  STALL", line)
    return 1 if (fails or stalls) else 0


if __name__ == "__main__":
    raise SystemExit(main())
