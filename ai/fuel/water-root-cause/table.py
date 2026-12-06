"""One consistent table for the study document."""
import csv
import math

from hull_model import calibrate_K, G, RHO_SEA, NU, RHO_AIR, CD_AIR, FORM, FR_MAX

K0, _, _, _, _ = calibrate_K(700, 8.49, 1180, 0.55, 58.27, 9.76)

ENG = {r["name"]: r for r in csv.DictReader(open("engine-force-curve.csv", encoding="utf-8"))}
CEN = {r["name"]: r for r in csv.DictReader(open("boats-census.csv", encoding="utf-8"))}


def resistance(disp_t, L, B, cb, V, eta, s_scale=1.0):
    nabla = disp_t / 1.025
    S = 2.5 * math.sqrt(nabla * L) * s_scale
    Re = max(V * L / NU, 1e4)
    cf = 0.075 / (math.log10(Re) - 2.0) ** 2
    rf = 0.5 * RHO_SEA * S * V * V * cf * FORM
    fr = V / math.sqrt(G * L)
    K = K0 * (cb / 0.58) ** 2
    den = 1.0 - (fr / FR_MAX) ** 4
    if den < 0.05:
        den = 0.05
    rw = 0.5 * RHO_SEA * S * V * V * K * fr ** 3 / den
    ra = 0.5 * RHO_AIR * CD_AIR * (0.10 * L * B) * V * V
    R = rf + rw + ra
    return R, R * V / eta, fr


ROWS = [
    # name, disp, L, B, cb, coded km/h, note
    ("MVBalmoral", 700, 58.27, 9.76, 0.58, 35, "documented Lpp"),
    ("PSComet", 29, 13.3, 3.45, 0.60, 15, "documented LOA"),
    ("SeineNetterSteam", 95, 20.0, 5.0, 0.60, 25, "estimated L"),
    ("ClydeSteamer", 320, 42.4, 6.8, 0.55, 26, "estimated L"),
    ("PSPremier", 200, 36.3, 5.8, 0.55, 20, "estimated L"),
    ("PSIndustryPiece", 50, 22.8, 3.6, 0.55, 15, "estimated L"),
    ("ClydeCargoSteamerHull", 3500, 94.1, 15.1, 0.55, 20, "estimated L"),
    ("WoodenPaddleTug", 90, 23.3, 6.2, 0.60, 15, "estimated L"),
    ("PSWaverley2", 698, 71.63, 7.92, 0.50, 35, "documented L"),
    ("RMSColumba", 1116, 91.87, 8.26, 0.50, 39, "documented L"),
    ("TSSKingEdward", 650, 76.0, 9.0, 0.55, 38, "documented L approx"),
    ("TSSQueenMary", 1100, 90.0, 10.0, 0.55, 39, "documented L approx"),
    ("TyneFerry", 50, 24.0, 4.0, 0.60, 25, "estimated L"),
    ("SeineNetterDiesel", 95, 20.0, 5.0, 0.60, 30, "estimated L"),
]

print("%-24s %5s %6s %5s %8s %8s %8s %8s %6s" %
      ("object", "disp", "L", "Fr", "R_nom kN", "R_low kN", "F_avail", "P_nom kW", "F/P"))
for nm, d, L, B, cb, v, note in ROWS:
    V = v / 3.6
    R, P, fr = resistance(d, L, B, cb, V, 0.55)
    Rlo, Plo, _ = resistance(d, L, B, cb, V, 0.65, s_scale=0.8)
    e = ENG.get(nm)
    F = float(e["force_at_design_N"]) / 1e3 if e else d * 0 + float("nan")
    print("%-24s %5.0f %6.1f %5.2f %8.1f %8.1f %8.1f %8.0f %6.2f  %s"
          % (nm, d, L, fr, R / 1e3, Rlo / 1e3, F, P / 1e3, Rlo / 1e3 / F, note))

print()
print("At the documented speed for the three documented boats:")
for nm, d, L, B, cb, v in [("MVBalmoral", 700, 58.27, 9.76, 0.58, 30.6),
                           ("PSComet", 29, 13.3, 3.45, 0.60, 9.3),
                           ("SeineNetterSteam", 95, 20.0, 5.0, 0.60, 17.6)]:
    V = v / 3.6
    R, P, fr = resistance(d, L, B, cb, V, 0.55)
    print("  %-20s %5.1f km/h  Fr %.3f  R %6.1f kN  P_req %7.0f kW" % (nm, v, fr, R / 1e3, P / 1e3))
