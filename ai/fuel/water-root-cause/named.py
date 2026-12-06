"""Documented-ship checks: coded data against reality-based data."""
import math
from hull_model import model, calibrate_K, G, RHO_SEA, NU, RHO_AIR, CD_AIR, FORM

K0, _, _, _, _ = calibrate_K(700, 8.49, 1180, 0.55, 58.27, 9.76)

SHIPS = [
    # name, L, B, disp, eta, [(label, kn, kW), ...]
    ("MV Balmoral", 58.27, 9.76, 700, 0.55, [
        ("coded 35 km/h, 700 kW", 18.9, 700),
        ("documented max 16.5 kn, 1,180 kW", 16.5, 1180),
        ("documented service 12 kn", 12.0, 400),
    ]),
    ("PS Comet", 13.3, 3.45, 29, 0.50, [
        ("coded 15 km/h, 3 kW", 8.1, 3),
        ("documented 5 kn, 3 kW", 5.0, 3),
        ("documented 6 kn, 3 kW", 6.0, 3),
    ]),
    ("Seine netter (steam)", 20.0, 5.0, 95, 0.50, [
        ("coded 25 km/h, 75 kW", 13.5, 75),
        ("typical drifter 9.5 kn, 75 kW", 9.5, 75),
    ]),
    ("PS Waverley 1899", 71.63, 7.92, 698, 0.45, [
        ("trial 19.7 kn, 1,216 ihp", 19.7, 907),
        ("trial 19.7 kn, 1,800 ihp (implied)", 19.7, 1342),
    ]),
    ("RMS Columba 1878", 91.87, 8.26, 1116, 0.50, [
        ("coded 21.06 kn, 2,200 hp", 21.06, 1641),
        ("service 19 kn, 2,200 hp", 19.0, 1641),
    ]),
    ("SS Great Western", 71.6, 17.6, 2300, 0.50, [
        ("service 8.5 kn, 750 hp", 8.5, 559),
        ("best 9.5 kn, 750 hp", 9.5, 559),
    ]),
    ("SS Great Britain", 98.0, 15.4, 3674, 0.50, [
        ("12 kn, 1,000 ihp", 12.0, 746),
    ]),
    ("SS Great Eastern", 211.0, 25.3, 32160, 0.50, [
        ("14 kn, 8,000 ihp", 14.0, 5966),
    ]),
    ("Clyde puffer", 20.1, 4.8, 147, 0.45, [
        ("8.1 kn, 100 ihp", 8.1, 75),
    ]),
    ("Horse boat + box boat", 18.3, 2.1, 18.7, 1.00, [
        ("7 km/h, 1 kW", 3.78, 1.0),
        ("4 km/h (documented), 1 kW", 2.16, 1.0),
    ]),
    ("Fly boat, two horses", 15.0, 2.1, 26.4, 1.00, [
        ("18 km/h, 46 kW (coded)", 9.72, 46.0),
        ("18 km/h, 1.5 kW (two horses)", 9.72, 1.5),
        ("6 km/h, 1.5 kW", 3.24, 1.5),
    ]),
]

print("K0 = %.4f" % K0)
print()
for nm, L, B, d, eta, pts in SHIPS:
    print("%s  L=%.2f m  B=%.2f m  disp=%.0f t  eta=%.2f" % (nm, L, B, d, eta))
    for label, kn, p in pts:
        V = kn * 1.852 / 3.6
        m = model(d, V, L, B, K0, eta)
        ratio = m["P_req"] / (p * 1e3) if p else float("inf")
        print("   %-38s %5.2f kn  %7.1f kW  R=%7.1f kN  Fr=%.3f  P_req=%8.1f kW  ratio=%.2f"
              % (label, kn, p, m["R"] / 1e3, m["Fr"], m["P_req"] / 1e3, ratio))
    print()

# Speed reachable at the installed power: solve P_req(V) = P for V.
def speed_at_power(d, L, B, eta, P_kw, lo=0.3, hi=25.0):
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        m = model(d, mid, L, B, K0, eta)
        if m["P_req"] > P_kw * 1000.0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


print("Speed reachable at installed power (model, eta as stated):")
for nm, L, B, d, eta, p in [
    ("MV Balmoral 700 kW", 58.27, 9.76, 700, 0.55, 700),
    ("MV Balmoral 1,180 kW", 58.27, 9.76, 700, 0.55, 1180),
    ("PS Comet 3 kW", 13.3, 3.45, 29, 0.50, 3),
    ("Seine netter 75 kW", 20.0, 5.0, 95, 0.50, 75),
    ("Horse boat 1 kW", 18.3, 2.1, 18.7, 1.00, 1.0),
    ("Fly boat 1.5 kW", 15.0, 2.1, 26.4, 1.00, 1.5),
    ("Fly boat 46 kW", 15.0, 2.1, 26.4, 1.00, 46.0),
    ("PS Waverley 907 kW", 71.63, 7.92, 698, 0.45, 907),
    ("PS Waverley 1,342 kW", 71.63, 7.92, 698, 0.45, 1342),
]:
    v = speed_at_power(d, L, B, eta, p)
    print("   %-26s %.2f m/s = %.1f km/h = %.1f kn" % (nm, v, v * 3.6, v / 1.852))
