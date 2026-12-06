"""Fleet screen with a floor/ceiling band.

Floor  P_floor = R_f * V / eta_max, eta_max = 0.65, wave and air omitted,
       smooth ITTC-57 friction. If the installed power is below the floor the
       boat cannot reach its coded speed under any plausible displacement-hull
       model: a definite failure.
Ceiling P_ceil = (R_f + R_w + R_a) * V / eta_min, eta_min = 0.45, wave
       coefficient calibrated on MV Balmoral at 16.5 kn / 1,180 kW. If the
       installed power is above the ceiling the boat certainly reaches its
       coded speed: a definite pass.
Between the two the case is borderline and needs better data.
"""
import csv
import math
import os

from hull_model import (G, RHO_SEA, NU, RHO_AIR, CD_AIR, FORM, FR_MAX,
                        TYPES, classify, calibrate_K)

HERE = os.path.dirname(os.path.abspath(__file__))
CENSUS = os.path.join(HERE, "boats-census.csv")
OUT = os.path.join(HERE, "fleet-screen.csv")
ENGINE = os.path.join(HERE, "engine-force-curve.csv")

K0, _, _, _, _ = calibrate_K(700, 8.49, 1180, 0.55, 58.27, 9.76)

KNOT = 1.852


def s_wetted(nabla, L):
    return 2.5 * math.sqrt(nabla * L)


def cf_ittc(V, L):
    Re = max(V * L / NU, 1e4)
    return 0.075 / (math.log10(Re) - 2.0) ** 2


def screen(disp_t, V, L, B, cb, eta_min, eta_max):
    nabla = disp_t / 1.025
    S = s_wetted(nabla, L)
    cf = cf_ittc(V, L)
    rf = 0.5 * RHO_SEA * S * V * V * cf * FORM
    fr = V / math.sqrt(G * L)
    K = K0 * (cb / 0.58) ** 2
    denom = 1.0 - (fr / FR_MAX) ** 4
    if denom < 0.05:
        denom = 0.05
    rw = 0.5 * RHO_SEA * S * V * V * K * fr ** 3 / denom
    ra = 0.5 * RHO_AIR * CD_AIR * (0.10 * L * B) * V * V
    return {
        "L": L, "B": B, "S": S, "Cf": cf, "Fr": fr,
        "Rf": rf, "Rw": rw, "Ra": ra, "R": rf + rw + ra,
        "P_floor": rf * V / eta_max,
        "P_ceil": (rf + rw + ra) * V / eta_min,
    }


eng = {}
for r in csv.DictReader(open(ENGINE, encoding="utf-8")):
    eng[r["name"]] = r

rows = list(csv.DictReader(open(CENSUS, encoding="utf-8")))
out = []
for r in rows:
    p = float(r["power"] or 0)
    v_kmh = float(r["speed"] or 0)
    if p <= 0 or v_kmh <= 0:
        continue
    if r["engine_type"] in ("sail", "bio"):
        continue
    w = float(r["weight"] or 0)
    payload = float(r["payload"] or 0)
    frw = float(r["fuel_ref_weight"] or 0)
    disp = frw if frw > 0 else w + payload / 1000.0
    if disp <= 0:
        continue
    typ = classify(r["name"])
    if typ == "nondisp":
        continue
    k, cb, eta = TYPES[typ]
    V = v_kmh / 3.6
    nabla = disp / 1.025
    L = k * nabla ** (1.0 / 3.0)
    B = 0.16 * L
    s = screen(disp, V, L, B, cb, eta, 0.65)
    e = eng.get(r["name"])
    p_avail = float(e["power_delivered_W"]) if e else p * 1000.0
    f_avail = float(e["force_at_design_N"]) if e else ""
    f_floor = s["P_floor"] / V
    f_ceil = s["P_ceil"] / V
    # The force comparison is the exact one: calc_move subtracts a force from a
    # force, and the engine's force at the coded speed does not depend on the
    # truncated speed inside the constant-force band.
    if f_avail:
        if f_floor > f_avail:
            v_engine = "FAIL"
        elif f_ceil < f_avail:
            v_engine = "pass"
        else:
            v_engine = "borderline"
    else:
        v_engine = ""
    out.append({
        "name": r["name"], "file": r["file"], "type": typ,
        "engine_type": r["engine_type"],
        "power_kW": p, "speed_kmh": v_kmh, "knots": round(v_kmh / KNOT, 2),
        "disp_t": round(disp, 1), "L_m": round(s["L"], 1),
        "Fr": round(s["Fr"], 3),
        "Rf_kN": round(s["Rf"] / 1e3, 1), "Rw_kN": round(s["Rw"] / 1e3, 1),
        "Ra_kN": round(s["Ra"] / 1e3, 2), "R_kN": round(s["R"] / 1e3, 1),
        "P_floor_kW": round(s["P_floor"] / 1e3, 1),
        "P_ceil_kW": round(s["P_ceil"] / 1e3, 1),
        "P_avail_kW": round(p_avail / 1e3, 1),
        "F_floor_kN": round(f_floor / 1e3, 1),
        "F_ceil_kN": round(f_ceil / 1e3, 1),
        "F_avail_kN": round(float(f_avail) / 1e3, 1) if f_avail else "",
        "floor_over_installed": round(s["P_floor"] / (p * 1e3), 2),
        "ceil_over_installed": round(s["P_ceil"] / (p * 1e3), 2),
        "verdict": ("FAIL" if s["P_floor"] > p * 1e3 else
                    ("pass" if s["P_ceil"] < p * 1e3 else "borderline")),
        "verdict_engine": v_engine,
    })

cols = list(out[0].keys())
with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    for r in out:
        w.writerow(r)

fails = [r for r in out if r["verdict"] == "FAIL"]
border = [r for r in out if r["verdict"] == "borderline"]
print("K0 =", round(K0, 4))
print("screened:", len(out), "FAIL:", len(fails), "borderline:", len(border),
      "pass:", len(out) - len(fails) - len(border))
print()
print("%-26s %-7s %5s %6s %6s %6s %7s %7s %5s"
      % ("name", "type", "Fr", "P kW", "floor", "ceil", "disp", "avail", "verdict"))
for r in sorted(out, key=lambda x: -x["floor_over_installed"]):
    print("%-26s %-7s %5.2f %6.0f %6.0f %6.0f %7.0f %7.0f %5s"
          % (r["name"], r["type"], r["Fr"], r["power_kW"], r["P_floor_kW"],
             r["P_ceil_kW"], r["disp_t"], r["P_avail_kW"], r["verdict"]))
