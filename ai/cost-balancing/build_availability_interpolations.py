# -*- coding: utf-8 -*-
"""Write the interpolated availability class rows as a durable register.

The values and their bases are in `wear-availability-synthesis.md`. This script makes the
interpolations machine-readable for the workbook and the target builder. Every row is an ESTIMATE
rung 5 with method `interpolated` (the airship is `derived`), a stated band and a named anchor.

Run:
    py -3 New/ai/cost-balancing/build_availability_interpolations.py
"""
from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "wear-availability-interpolations.csv"
FIELDS = [
    "area", "class", "subclass", "era_from", "era_to", "quantity",
    "value_low", "value_point", "value_high", "value_text", "unit", "grade",
    "basis", "source_title", "source_ref", "source_date", "kb_location", "rung",
    "what_would_move_it", "notes",
]

# area, class, subclass, era_from, era_to, point, low, high, between, anchor, confidence, method
ROWS = [
    ("road", "bus", "Provincial diesel double-deck bus", 1945, 1986, 88, 87, 94,
     "between the London diesel bus 89 and the BRS lorry 87 at the 1945-1986 era", "new to mid-life", "low", "interpolated"),
    ("road", "bus", "Provincial diesel single-deck bus", 1945, 1986, 89, 87, 94,
     "between the London diesel bus 89 and the BRS lorry 87 at the 1945-1986 era", "new to mid-life", "low", "interpolated"),
    ("road", "bus", "Early petrol double-deck bus", 1901, 1944, 87, 87, 94,
     "at the lower road bound, next to the BRS lorry 87", "new to mid-life", "low", "interpolated"),
    ("road", "bus", "Early petrol single-deck bus", 1901, 1944, 88, 87, 94,
     "between the BRS lorry 87 and the London diesel bus 89", "new to mid-life", "low", "interpolated"),
    ("road", "bus", "Modern double-deck bus", 1987, 2026, 92, 87, 94,
     "between the London diesel bus 89 and the modern upper road bound", "new to mid-life", "low", "interpolated"),
    ("road", "bus", "Modern single-deck bus", 1987, 2026, 93, 87, 94,
     "between the London diesel bus 89 and the modern upper road bound", "new to mid-life", "low", "interpolated"),
    ("road", "coach", "Coach", 1750, 2026, 90, 87, 94,
     "the bus and lorry road range", "new to mid-life", "low", "interpolated"),
    ("road", "bus", "Trolleybus", 1911, 1978, 90, 87, 94,
     "the bus and electric road range", "new to mid-life", "low", "interpolated"),
    ("road", "horse-vehicle", "Horse-drawn passenger vehicle", 1750, 1900, 90, 87, 94,
     "the road range", "mid-life", "very low", "interpolated"),
    ("road", "lorry", "Rigid lorry, 1961-2026", 1961, 2026, 91, 87, 94,
     "between the BRS lorry 87 and the pre-1945 lorry 94", "new to mid-life", "low", "interpolated"),
    ("road", "lorry", "Articulated lorry", 1924, 2026, 90, 87, 94,
     "the rigid lorry range", "new to mid-life", "low", "interpolated"),
    ("road", "van", "Van", 1900, 2026, 92, 87, 94,
     "between the rigid lorry range and the modern upper bound", "new to mid-life", "low", "interpolated"),
    ("road", "trailer", "Motor trailer", 1857, 1987, 94, 87, 94,
     "the upper road bound; no engine or fuel system", "mid-life", "very low", "interpolated"),
    ("road", "horse-vehicle", "Horse-drawn cart", 1700, 1883, 90, 87, 94,
     "the road range", "mid-life", "very low", "interpolated"),
    ("road", "steam-road", "Steam road wagon", 1857, 1933, 88, 87, 94,
     "the lower road bound", "mid-life", "very low", "interpolated"),
    ("rail", "rail-diesel-loco", "D2 Type 2 diesel", 1957, 1975, 81, 81, 87,
     "D1 Type 1 82 and D3 Type 3 81, at the lower bound for an older, less reliable class", "new to mid-life", "low", "interpolated"),
    ("rail", "rail-diesel-loco", "D4a pilot-scheme Type 4 diesel", 1958, 1962, 81, 81, 87,
     "D3 Type 3 81 and D4b Type 4 84, at the lower bound for the unreliable pilot diesels", "new", "low", "interpolated"),
    ("rail", "rail-diesel-loco", "D6 Class 57", 1997, 2007, 82, 81, 87,
     "the rebuilt Class 47 at mid-life: D4b 84 less the rebuild penalty", "mid-life", "low", "interpolated"),
    ("rail", "rail-diesel-loco", "D6 Class 67", 2000, 2026, 90, 81, 95,
     "the Class 66 92 less two for the 2023 interface fault", "new to mid-life", "low", "interpolated"),
    ("rail", "rail-diesel-loco", "D7 Class 68", 2014, 2026, 93, 81, 99,
     "Class 66 92 and Class 59 99.8", "new", "low", "interpolated"),
    ("rail", "rail-diesel-loco", "D7 Class 70", 2009, 2026, 92, 81, 99,
     "Class 66 92, at the lower bound for the early cooling problems", "new", "low", "interpolated"),
    ("rail", "rail-electric-loco", "EL1 DC electric locomotive", 1905, 1996, 87, 87, 90,
     "EL3 87 and EL4 90", "mid-life", "low", "interpolated"),
    ("rail", "rail-electric-loco", "EL2 Underground electric locomotive", 1890, 1938, 88, 88, 91,
     "the Underground U6-U12 range 88-91, at the lower bound", "mid-life", "low", "interpolated"),
    ("rail", "rail-mu", "MU7 tube and metro stock", 1898, 2026, 89, 88, 91,
     "the Underground U6-U12 range 88-91, central value", "mid-life", "low", "interpolated"),
    ("rail", "tram", "TR3 1950-1989 electric tram", 1950, 1989, 91, 88, 94,
     "the Blackpool traditional fleet 91, band 88-94", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Victorian main-line carriage", 1830, 1900, 92, 91.3, 94.5,
     "the Victorian works-stay range and the Mk 1/2 92.6", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Victorian suburban carriage", 1830, 1900, 92.5, 91.3, 94.5,
     "the Victorian works-stay range and the Mk 1/2 92.6", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Victorian catering and sleeping carriage", 1830, 1900, 92, 91.3, 94.5,
     "the Victorian works-stay range and the Mk 1/2 92.6", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Edwardian main-line carriage", 1900, 1922, 93, 91.3, 94.5,
     "the Victorian 92 and the Grouping 94.5", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Edwardian suburban carriage", 1900, 1922, 93.2, 91.3, 94.5,
     "the Victorian 92 and the Grouping 94.5", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Edwardian catering and sleeping carriage", 1900, 1922, 92.5, 91.3, 94.5,
     "the Victorian 92 and the Grouping 94.5", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Grouping suburban carriage", 1923, 1947, 94, 91.3, 94.5,
     "the Grouping GWR 94.5", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Grouping catering and sleeping carriage", 1923, 1947, 93.5, 91.3, 94.5,
     "the Grouping GWR 94.5", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Mk 1/2 parcels carriage", 1948, 1975, 92, 91.3, 94.5,
     "the Mk 1/2 main-line 92.6", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Mk 3/4 suburban carriage", 1976, 1999, 92.4, 91.3, 94.5,
     "the Mk 3/4 main-line 92.4", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Mk 3/4 catering and sleeping carriage", 1976, 1999, 91.5, 91.3, 94.5,
     "the Mk 1/2 catering 91.3 and the Mk 3/4 92.4", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Modern main-line carriage", 2000, 2026, 93, 91.3, 94.5,
     "the Mk 3/4 92.4 and the modern IET overhaul", "mid-life", "low", "interpolated"),
    ("rail", "rail-carriage", "Modern suburban carriage", 2000, 2026, 93.5, 91.3, 94.5,
     "the Mk 3/4 92.4 and the modern IET overhaul", "mid-life", "low", "interpolated"),
    ("rail", "rail-wagon", "Wooden wagon", 1830, 1920, 92, 91.3, 94.5,
     "the steel wagon 93.3, less the wooden-body penalty", "mid-life", "low", "interpolated"),
    ("rail", "rail-wagon", "Container and flat wagon", 1965, 2026, 94, 91.3, 94.5,
     "the steel wagon 93.3, plus the container-body advantage", "mid-life", "low", "interpolated"),
    ("rail", "rail-wagon", "Hopper wagon", 1965, 2026, 93.5, 91.3, 94.5,
     "the steel wagon 93.3 and the HAA cycle", "mid-life", "low", "interpolated"),
    ("rail", "rail-wagon", "Tank wagon", 1920, 2026, 93, 91.3, 94.5,
     "the steel wagon 93.3", "mid-life", "low", "interpolated"),
    ("rail", "rail-wagon", "Livestock wagon", 1830, 2026, 93, 91.3, 94.5,
     "the steel wagon 93.3", "mid-life", "low", "interpolated"),
    ("rail", "rail-wagon", "Brake van", 1830, 2026, 94, 91.3, 94.5,
     "the steel wagon 93.3 and the simpler body", "mid-life", "low", "interpolated"),
    ("rail", "rail-wagon", "Parcel and milk wagon", 1830, 2026, 93, 91.3, 94.5,
     "the steel wagon 93.3", "mid-life", "low", "interpolated"),
    ("ship", "ship", "Fast craft", 1986, 2026, 92, 87, 97,
     "the diesel ferry 89-92 and the motor cargo 97", "mid-life", "low", "interpolated"),
    ("ship", "ship", "Hovercraft", 1965, 2026, 90, 87, 97,
     "the diesel ferry 89-92, at the lower bound for the skirt and water-jet burden", "mid-life", "low", "interpolated"),
    ("air", "aircraft", "Pre-1945 aircraft", 1910, 1945, 88, 87.6, 97.2,
     "the piston airliner 90.8 and the lower piston band", "mid-life", "low", "interpolated"),
    ("air", "aircraft", "Light aircraft", 1937, 2026, 92, 87.6, 97.2,
     "the piston 90.8 and the turboprop 93.5", "mid-life", "low", "interpolated"),
    ("air", "aircraft", "Airship", 1909, 1940, 58, 45, 71,
     "the component budget 45-71; a derived component estimate, not an aircraft interpolation", "mid-life", "very low", "derived"),
    ("bio", "horse-animal", "Rail shunting horse", 1750, 1918, 96, 95.1, 96.5,
     "the heavy draught 96.4 and the tram horse 95.1", "mid-life", "low", "interpolated"),
    ("bio", "horse-animal", "Narrow-gauge line horse", 1750, 1918, 96, 95.1, 96.5,
     "the heavy draught 96.4 and the tram horse 95.1", "mid-life", "low", "interpolated"),
    ("bio", "horse-animal", "Pack horse", 1750, 1918, 95.5, 95.1, 96.5,
     "the tram horse 95.1 and the stage-coach 95.7", "mid-life", "low", "interpolated"),
    ("bio", "horse-animal", "Pony", 1750, 1918, 95.2, 95.1, 96.5,
     "the tram horse 95.1", "mid-life", "low", "interpolated"),
    ("bio", "human", "Post boy", 1750, 1918, 95, 95, 96.5,
     "the horse range lower bound; human analogue", "mid-life", "very low", "interpolated"),
    ("bio", "human", "Livestock drover", 1750, 1918, 95, 95, 96.5,
     "the horse range lower bound; human analogue", "mid-life", "very low", "interpolated"),
    ("bio", "human", "Skiff wherry", 1750, 1918, 95, 95, 96.5,
     "the horse range lower bound; human analogue", "mid-life", "very low", "interpolated"),
    ("bio", "human", "Bicycle", 1900, 2026, 95, 95, 96.5,
     "the horse range lower bound; human analogue", "mid-life", "very low", "interpolated"),
    ("bio", "horse-vehicle", "Horse-drawn vehicle (stage coach, hackney cab, cart, wagon, narrowboat)", 1750, 1930, 90, 87, 94,
     "the road range; the vehicle, not the horse", "mid-life", "very low", "interpolated"),
    ("underground", "rail-mu", "U1-U5 pre-1959 tube stock", 1890, 1959, 88, 88, 91,
     "U6 88 at the lower bound", "mid-life", "low", "interpolated"),
    ("underground", "rail-mu", "U9 1983 stock", 1983, 1998, 90, 88, 91,
     "U8 90 and U10 90", "mid-life", "low", "interpolated"),
    ("underground", "rail-mu", "S1-S3 pre-1960 sub-surface stock", 1900, 1960, 88.5, 88, 91,
     "S4 89", "mid-life", "low", "interpolated"),
    ("underground", "rail-mu", "M1 and M2 Metropolitan and District stock", 1900, 1960, 88, 88, 91,
     "U6 88 and S4 89", "mid-life", "low", "interpolated"),
    ("underground", "rail-electric-loco", "L1 locomotives", 1890, 1938, 88, 88, 91,
     "the Underground range lower bound", "mid-life", "low", "interpolated"),
]


def main() -> int:
    rows = []
    for (area, cls, subclass, era_from, era_to, point, low, high, between, anchor,
         confidence, method) in ROWS:
        rows.append({
            "area": "availability",
            "class": cls,
            "subclass": subclass,
            "era_from": era_from,
            "era_to": era_to,
            "quantity": "availability_start_pct",
            "value_low": low,
            "value_point": point,
            "value_high": high,
            "value_text": "",
            "unit": "%",
            "grade": "ESTIMATE",
            "basis": f"Interpolated {between}; anchor {anchor}",
            "source_title": "New/ai/cost-balancing/wear-availability-synthesis.md",
            "source_ref": "Interpolated values",
            "source_date": "2026-11-30",
            "kb_location": "new",
            "rung": "5",
            "what_would_move_it": "A measured availability return for the class",
            "notes": f"method={method}; confidence={confidence}; anchor={anchor}",
        })
    with OUT.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"rows={len(rows)} -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
