"""Admiralty coefficient screen for every fuelled water object.

C = displacement^(2/3) * speed_knots^3 / power_ihp, with power_ihp = kW / 0.7457.
Displacement is fuel_ref_weight where set (the laden displacement the fuel
re-audit derived), otherwise hull weight + payload.

The bands are those stated in New/ai/fuel/water-reaudit.md section 1:
  280-420 screw cargo or passenger steamer 1840-1950
  300-500 paddle excursion steamer
  130-290 shallow-draught river steamer
  150-250 fast catamaran or surface-effect ship
They are the test the re-audit used, not a published standard.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CENSUS = os.path.join(HERE, "boats-census.csv")
OUT = os.path.join(HERE, "admiralty.csv")
KNOT = 1.852
KW_PER_IHP = 0.7457

BANDS = {
    "steam": (280.0, 500.0),
    "diesel": (280.0, 500.0),
    "petrol": (150.0, 250.0),
}

rows = list(csv.DictReader(open(CENSUS, encoding="utf-8")))
out = []
for r in rows:
    p = float(r["power"] or 0)
    v = float(r["speed"] or 0)
    if p <= 0 or v <= 0:
        continue
    if r["engine_type"] in ("sail", "bio", ""):
        continue
    w = float(r["weight"] or 0)
    payload = float(r["payload"] or 0)
    frw = float(r["fuel_ref_weight"] or 0)
    disp = frw if frw > 0 else w + payload / 1000.0
    kn = v / KNOT
    ihp = p / KW_PER_IHP
    C = disp ** (2.0 / 3.0) * kn ** 3 / ihp
    lo, hi = BANDS.get(r["engine_type"], (0, 1e9))
    out.append({
        "name": r["name"],
        "file": r["file"],
        "engine_type": r["engine_type"],
        "power_kW": p,
        "speed_kmh": v,
        "knots": round(kn, 2),
        "displacement_t": round(disp, 1),
        "fuel_ref_weight": frw,
        "hull_weight_t": w,
        "C": round(C, 0),
        "band_low": lo,
        "band_high": hi,
        "flag": "" if lo <= C <= hi else ("high" if C > hi else "low"),
    })

cols = list(out[0].keys())
with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    for r in out:
        w.writerow(r)

flagged = [r for r in out if r["flag"]]
print("fuelled objects screened:", len(out))
print("outside the stated band:", len(flagged))
print()
print("%-26s %-7s %7s %7s %8s %8s %4s" % ("name", "type", "kW", "km/h", "disp t", "C", "flag"))
for r in sorted(flagged, key=lambda x: -x["C"]):
    print("%-26s %-7s %7.0f %7.0f %8.0f %8.0f %4s"
          % (r["name"], r["engine_type"], r["power_kW"], r["speed_kmh"],
             r["displacement_t"], r["C"], r["flag"]))
