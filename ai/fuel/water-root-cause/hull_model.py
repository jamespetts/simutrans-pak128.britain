"""Three-term displacement-hull resistance model, and the fleet screen.

Terms
  friction   ITTC-57 line, Cf = 0.075 / (log10(Re) - 2)^2, Re = V L / nu,
             form factor 1.20, wetted surface S = 2.5 * sqrt(nabla * L)
  wave       R_w = 0.5 * rho * S * V^2 * K * Fr^3 / (1 - (Fr/Fr_max)^4),
             Fr = V / sqrt(g L), Fr_max = 0.50, K calibrated on one
             documented ship (MV Balmoral at 16.5 kn on 1,180 kW)
  air        0.5 * rho_air * Cd * A * V^2, A = 0.10 L B, Cd = 0.8

Required shaft power = R_total * V / eta, with eta the propulsive coefficient
by hull type (stated assumption, sensitivity reported).

L is estimated as k * nabla^(1/3) by hull type because the pakset has no
physical waterline length. k is anchored on the validation ships.
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CENSUS = os.path.join(HERE, "boats-census.csv")
OUT = os.path.join(HERE, "hull-model.csv")

G = 9.80665
RHO_SEA = 1025.0
NU = 1.19e-6          # m2/s, sea water 15 C
RHO_AIR = 1.225
CD_AIR = 0.8
FORM = 1.20
FR_MAX = 0.50

# hull type: (k in L = k * nabla^(1/3), Cb, eta, air_area_factor)
TYPES = {
    "inland":  (6.0, 0.65, 0.45),
    "coastal": (5.2, 0.60, 0.50),
    "river":   (5.5, 0.55, 0.45),
    "ferry":   (6.5, 0.58, 0.55),
    "cargo":   (6.4, 0.65, 0.55),
    "steamer": (6.2, 0.55, 0.50),
    "fast":    (7.5, 0.50, 0.60),
}

INLAND = ("narrowboat", "barge", "tub", "box", "flyboat", "keel", "wherry",
          "packet", "market")
COASTAL = ("puffer", "tug")
RIVER = ("river", "bantam", "pusher")
FERRY = ("ferry", "balmoral", "lochfyne", "mersey", "island", "tyne", "loch",
         "super-loch", "sealinkhorsa", "tteuropean", "popride", "pospirit",
         "posupereuropean")
CARGO = ("clanline", "handysize")
NONDISP = ("incat", "hss", "hsc", "mdv", "river-runner", "thamesline",
           "hydrocat", "ap1", "bht", "sr-n")
NONHULL = ("towpath", "boathorses", "addmail")


def classify(name):
    n = name.lower()
    if any(k in n for k in NONHULL):
        return "nonhull"
    if any(k in n for k in NONDISP):
        return "nondisp"
    if any(k in n for k in INLAND):
        return "inland"
    if any(k in n for k in COASTAL):
        return "coastal"
    if any(k in n for k in RIVER):
        return "river"
    if any(k in n for k in CARGO):
        return "cargo"
    if any(k in n for k in FERRY):
        return "ferry"
    return "steamer"


def friction(V, L, S):
    Re = V * L / NU
    if Re < 1e4:
        Re = 1e4
    cf = 0.075 / (math.log10(Re) - 2.0) ** 2
    return 0.5 * RHO_SEA * S * V * V * cf * FORM, cf, Re


def wave(V, L, S, K):
    fr = V / math.sqrt(G * L)
    denom = 1.0 - (fr / FR_MAX) ** 4
    if denom < 0.05:
        denom = 0.05
    return 0.5 * RHO_SEA * S * V * V * K * fr ** 3 / denom, fr


def air(V, L, B):
    A = 0.10 * L * B
    return 0.5 * RHO_AIR * CD_AIR * A * V * V


def model(disp_t, V, L=None, B=None, K=0.030, eta=0.50):
    nabla = disp_t / 1.025
    if L is None:
        L = 6.0 * nabla ** (1.0 / 3.0)
    if B is None:
        B = 0.16 * L
    S = 2.5 * math.sqrt(nabla * L)
    rf, cf, re = friction(V, L, S)
    rw, fr = wave(V, L, S, K)
    ra = air(V, L, B)
    R = rf + rw + ra
    return {"L": L, "B": B, "S": S, "Fr": fr, "Cf": cf, "Re": re,
            "Rf": rf, "Rw": rw, "Ra": ra, "R": R,
            "P_req": R * V / eta}


def calibrate_K(disp_t, V, P_shaft, eta, L, B):
    """Return the K that makes the model reproduce a documented point."""
    nabla = disp_t / 1.025
    S = 2.5 * math.sqrt(nabla * L)
    rf, _, _ = friction(V, L, S)
    ra = air(V, L, B)
    total = eta * P_shaft * 1000.0 / V
    rw = total - rf - ra
    fr = V / math.sqrt(G * L)
    denom = 1.0 - (fr / FR_MAX) ** 4
    base = 0.5 * RHO_SEA * S * V * V * fr ** 3 / denom
    return rw / base, total, rf, ra, fr


if __name__ == "__main__":
    # Calibration point: MV Balmoral, 58.27 m Lpp, 9.76 m beam, ~700 t,
    # 1,180 kW shaft (2 x 800 hp Grenaa), 16.5 kn = 8.49 m/s.
    K, total, rf, ra, fr = calibrate_K(700, 8.49, 1180, 0.55, 58.27, 9.76)
    print("MV Balmoral calibration at 16.5 kn / 1,180 kW:")
    print("  Fr=%.3f total R=%.1f kN Rf=%.1f kN Ra=%.2f kN -> K=%.4f"
          % (fr, total / 1e3, rf / 1e3, ra / 1e3, K))

    # Validation points (documented or best-available figures).
    checks = [
        # name, disp t, V kn, P kW, L m, B m, eta
        ("SS Great Western", 2300, 8.5, 559, 71.6, 17.6, 0.50),
        ("SS Great Britain", 3674, 12.0, 746, 98.0, 15.4, 0.50),
        ("SS Great Eastern", 32160, 14.0, 5966, 211.0, 25.3, 0.50),
        ("PS Waverley 1899", 698, 19.7, 907, 71.63, 7.92, 0.45),
        ("RMS Columba 1878", 1116, 21.0, 1641, 91.87, 8.26, 0.50),
        ("Clyde puffer", 147, 8.1, 75, 20.1, 4.8, 0.45),
        ("MV Balmoral", 700, 16.5, 1180, 58.27, 9.76, 0.55),
        ("MV Balmoral coded", 900, 18.9, 700, 58.27, 9.76, 0.55),
    ]
    print()
    print("%-20s %5s %6s %7s %8s %8s %6s" %
          ("ship", "kn", "P kW", "P_req", "ratio", "Fr", "cf"))
    for nm, d, kn, p, L, B, eta in checks:
        V = kn * 1.852 / 3.6
        m = model(d, V, L, B, K, eta)
        print("%-20s %5.1f %6.0f %7.0f %8.2f %8.3f %6.4f"
              % (nm, kn, p, m["P_req"] / 1e3, m["P_req"] / (p * 1e3),
                 m["Fr"], m["Cf"]))
