"""Engine force-curve hand-check for every powered water object.

Reproduces the engine's geared force/power tables from descriptor/vehicle_desc.cc
(loaded(), lines 452-504) and reports, for each powered water object, the thrust
and power the engine can actually deliver at the object's coded speed, against
its rated power.

Engine model, as read from the checked-out code:
  power_force_ratio = power / tractive_effort            (m/s), or 10 if either is 0
  threshold         = round(power_force_ratio)           (integer m/s)
  g_power           = power_kW * gear                    (gear in 64ths, 64 = 1.0)
  g_force           = tractive_effort_kN * gear
  if g_force == 0: g_force = max(64, g_power / ratio)
  force_index[v]    = g_power / v   for v > threshold
                    = g_force       for v <= threshold
  power_index[v]    = g_power       for v > threshold
                    = g_force * v   for v <= threshold
  force_N           = force_index * global_force_factor_percent * 10 / 64
  power_W           = power_index * global_power_factor_percent * 10 / 64
with global factors 100 in the pakset's config/simuconf.tab.
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CENSUS = os.path.join(HERE, "boats-census.csv")
OUT = os.path.join(HERE, "engine-force-curve.csv")

GEAR_FACTOR = 64
GLOBAL_FORCE = 100
GLOBAL_POWER = 100
G = 9.80665

PASSENGER_KG = 70
FREIGHT_KG = 1000


def load():
    with open(CENSUS, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def num(row, key, default=0):
    v = row.get(key, "")
    if v in ("", None):
        return default
    try:
        return float(v)
    except ValueError:
        return default


def engine_curve(power_kw, tractive_kN, gear_pct, speed_kmh):
    """Return (force_N, power_W) at the coded speed, engine model."""
    gear = gear_pct * GEAR_FACTOR / 100.0
    if power_kw > 0 and tractive_kN > 0:
        ratio = power_kw / tractive_kN      # kW/kN == m/s
    else:
        ratio = 10.0
    threshold = int(ratio + 0.5)
    g_power = power_kw * gear
    g_force = tractive_kN * gear
    if g_power != 0 and g_force == 0:
        g_force = max(GEAR_FACTOR, g_power / ratio)
    elif g_power == 0 and g_force != 0:
        g_power = max(GEAR_FACTOR, g_force * ratio)
    v = speed_kmh / 3.6
    vi = int(v)                              # the code truncates to sint32 m/s
    if vi > threshold:
        f_index = g_power / vi
        p_index = g_power
    else:
        f_index = g_force
        p_index = g_force * vi
    force = f_index * GLOBAL_FORCE * 10.0 / GEAR_FACTOR
    power = p_index * GLOBAL_POWER * 10.0 / GEAR_FACTOR
    return force, power, threshold, ratio


rows = load()
out = []
for r in rows:
    power = num(r, "power")
    if power <= 0:
        continue
    speed = num(r, "speed")
    if speed <= 0:
        continue
    gear = num(r, "gear", 100)
    te = num(r, "tractive_effort")
    v = speed / 3.6
    force, delivered, threshold, ratio = engine_curve(power, te, gear, speed)
    ideal_force = power * 1000.0 / v
    hull_t = num(r, "weight")
    payload = num(r, "payload")
    pax = r["freight"] in ("Passagiere", "Post")
    load_t = payload * (PASSENGER_KG if pax else FREIGHT_KG) / 1000.0
    present_res = G * (hull_t + load_t) * 1000 * 0.002 + 25.0 * v * v
    present_power = present_res * v
    out.append({
        "name": r["name"],
        "file": r["file"],
        "engine_type": r["engine_type"],
        "power_kW": power,
        "speed_kmh": speed,
        "v_ms": round(v, 3),
        "weight_t": hull_t,
        "payload": payload,
        "loaded_t": round(hull_t + load_t, 1),
        "fuel_ref_weight": r["fuel_ref_weight"],
        "tractive_effort_kN": te,
        "ratio_threshold_m_s": round(ratio, 3),
        "threshold_m_s": threshold,
        "force_at_design_N": round(force, 1),
        "ideal_force_N": round(ideal_force, 1),
        "power_delivered_W": round(delivered, 1),
        "power_ratio": round(delivered / (power * 1000.0), 4),
        "present_resistance_N": round(present_res, 1),
        "present_power_W": round(present_power, 1),
        "present_power_over_rated": round(present_power / (power * 1000.0), 3),
        "present_force_over_delivered": round(present_res / force, 3) if force else "",
    })

cols = list(out[0].keys())
with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    for r in out:
        w.writerow(r)

print("powered objects analysed:", len(out))
under = [r for r in out if r["power_ratio"] < 0.95]
print("objects delivering <95% of rated power at coded speed:", len(under))
print("objects delivering <50%:", len([r for r in out if r["power_ratio"] < 0.5]))
print()
print("worst 12 by power_ratio:")
for r in sorted(out, key=lambda x: x["power_ratio"])[:12]:
    print("  %-26s P=%6.0f kW v=%5.1f km/h  delivered=%6.0f kW (%.0f%%)  present need=%6.0f kW (%.0f%%)"
          % (r["name"], r["power_kW"], r["speed_kmh"], r["power_delivered_W"] / 1000,
             100 * r["power_ratio"], r["present_power_W"] / 1000,
             100 * r["present_power_over_rated"]))
print()
print("objects where the present model's need exceeds rated power:")
for r in sorted(out, key=lambda x: -x["present_power_over_rated"]):
    if r["present_power_over_rated"] > 1.0:
        print("  %-26s present need %.0f%% of rated" % (r["name"], 100 * r["present_power_over_rated"]))
