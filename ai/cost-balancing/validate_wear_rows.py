"""Validate the maintenance-and-wear evidence registers.

Checks the CSV schema, the controlled vocabularies, numeric ranges, source
completeness and duplicate rows. Writes a plain-text report to
ai/temp/wear/validation.txt and prints a summary.

Run before build_wear_workbook.py.
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
KB = BASE / "New" / "ai" / "cost-balancing"
REPORT = BASE / "ai" / "temp" / "wear" / "validation.txt"

FIELDS = [
    "area", "class", "subclass", "era_from", "era_to", "quantity",
    "value_low", "value_point", "value_high", "value_text", "unit", "grade",
    "basis", "source_title", "source_ref", "source_date", "kb_location", "rung",
    "what_would_move_it", "notes",
]

FILES = [
    "wear-rows-availability.csv",
    "wear-rows-wear.csv",
    "wear-rows-routine-maintenance.csv",
    "wear-rows-overhaul-duration.csv",
    "wear-rows-rail-locomotives.csv",
    "wear-rows-rail-mu-carriages-wagons.csv",
    "wear-rows-road-tram.csv",
    "wear-rows-ships-aircraft.csv",
    "wear-rows-aircraft-cycles.csv",
    "wear-rows-distance-trigger.csv",
    "wear-rows-replenishment.csv",
    "wear-rows-bunkering.csv",
]

AREAS = {
    "availability", "wear", "routine-maintenance", "overhaul-interval",
    "overhaul-duration", "mean-annual-distance", "trigger", "replenishment",
}
CLASSES = {
    "rail-steam-loco", "rail-diesel-loco", "rail-electric-loco", "rail-mu",
    "rail-carriage", "rail-wagon", "tram", "bus", "coach", "lorry", "van",
    "ship", "aircraft", "narrow-gauge", "horse", "maglev", "road-other",
}
QUANTITIES = {
    "availability_start_pct", "availability_min_pct",
    "availability_decay_start_km", "availability_decay_start_takeoffs",
    "running_cost_multiple_at_max_wear", "routine_interval_days",
    "routine_interval_months", "routine_interval_km",
    "overhaul_interval_years", "overhaul_interval_km",
    "overhaul_interval_takeoffs", "works_days", "works_months",
    "mean_annual_km", "replenishment_seconds", "trigger_basis", "event_sequence",
}
UNITS = {"%", "km", "years", "months", "days", "seconds", "takeoffs", "multiple", "text"}
GRADES = {"MEASURED", "STATED", "DERIVED", "ESTIMATE", "UNAVAILABLE"}


def number(value: str):
    if value == "":
        return None
    return float(value)


def main() -> None:
    lines: list[str] = []
    problems = 0
    all_rows: list[dict] = []

    for name in FILES:
        path = KB / name
        if not path.exists():
            lines.append(f"MISSING FILE: {name}")
            continue
        with path.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames != FIELDS:
                lines.append(f"HEADER MISMATCH: {name}")
                lines.append(f"  expected: {','.join(FIELDS)}")
                lines.append(f"  found:    {','.join(reader.fieldnames or [])}")
                problems += 1
            file_rows = 0
            for line_no, raw in enumerate(reader, start=2):
                row = {field: (raw.get(field) or "").strip() for field in FIELDS}
                if row["area"] == "example":
                    continue
                if not any(row[field] for field in FIELDS if field != "area") and not row["area"]:
                    continue
                if not any(row[field] for field in FIELDS if field != "area"):
                    continue
                file_rows += 1
                all_rows.append(row)
                where = f"{name}:{line_no}"
                if row["area"] not in AREAS:
                    lines.append(f"{where}: bad area {row['area']!r}")
                    problems += 1
                if row["class"] not in CLASSES:
                    lines.append(f"{where}: bad class {row['class']!r}")
                    problems += 1
                if row["quantity"] not in QUANTITIES:
                    lines.append(f"{where}: bad quantity {row['quantity']!r}")
                    problems += 1
                if row["unit"] not in UNITS:
                    lines.append(f"{where}: bad unit {row['unit']!r}")
                    problems += 1
                if row["grade"] not in GRADES:
                    lines.append(f"{where}: bad grade {row['grade']!r}")
                    problems += 1
                if not row["basis"]:
                    lines.append(f"{where}: empty basis")
                    problems += 1
                if not row["source_title"] and not row["source_ref"]:
                    lines.append(f"{where}: no source")
                    problems += 1
                low, point, high = (
                    number(row["value_low"]), number(row["value_point"]),
                    number(row["value_high"]),
                )
                for label, value in (("low", low), ("point", point), ("high", high)):
                    if row[f"value_{label}"] and value is None:
                        lines.append(f"{where}: non-numeric value_{label}")
                        problems += 1
                if low is not None and high is not None and low > high:
                    lines.append(f"{where}: value_low > value_high")
                    problems += 1
                if (
                    low is not None and point is not None and high is not None
                    and not (low <= point <= high)
                ):
                    lines.append(
                        f"{where}: point {point} outside range {low}-{high}"
                    )
                    problems += 1
                if row["grade"] == "UNAVAILABLE" and not row["what_would_move_it"]:
                    lines.append(f"{where}: UNAVAILABLE without a route")
                    problems += 1
            lines.append(f"{name}: {file_rows} rows")

    duplicates: dict[tuple, list[str]] = defaultdict(list)
    for row in all_rows:
        key = (
            row["area"], row["class"], row["subclass"], row["era_from"],
            row["era_to"], row["quantity"], row["value_point"],
        )
        duplicates[key].append(row["source_ref"])
    for key, refs in duplicates.items():
        if len(refs) > 1:
            lines.append(f"POSSIBLE DUPLICATE: {key} x{len(refs)}")
            problems += 1

    by_area = Counter(row["area"] for row in all_rows)
    by_grade = Counter(row["grade"] for row in all_rows)
    lines.append("")
    lines.append(f"Total rows: {len(all_rows)}")
    lines.append("By area: " + ", ".join(f"{k}={v}" for k, v in sorted(by_area.items())))
    lines.append("By grade: " + ", ".join(f"{k}={v}" for k, v in sorted(by_grade.items())))
    lines.append(f"Problems: {problems}")

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[-4:]))
    print(f"Report: {REPORT}")


if __name__ == "__main__":
    main()
