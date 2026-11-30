"""Build the maintenance-and-wear workbook from the subagent evidence registers.

Reads New/ai/cost-balancing/wear-rows-<area>.csv, writes:
  - New/ai/cost-balancing/wear-rows-all.csv  (concatenated register)
  - New/cost-balancing-wear.xlsx             (the spreadsheet series)

Run after the research agents have written their files. Missing area files are
reported and skipped, so a partial run still produces a usable workbook.
"""

from __future__ import annotations

import csv
import datetime as dt
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

BASE = Path(__file__).resolve().parents[3]
KB = BASE / "New" / "ai" / "cost-balancing"
OUT_XLSX = BASE / "New" / "cost-balancing-wear.xlsx"
OUT_ALL = KB / "wear-rows-all.csv"

FIELDS = [
    "area", "class", "subclass", "era_from", "era_to", "quantity",
    "value_low", "value_point", "value_high", "value_text", "unit", "grade",
    "basis", "source_title", "source_ref", "source_date", "kb_location", "rung",
    "what_would_move_it", "notes",
]

AREA_FILES = {
    "availability": "wear-rows-availability.csv",
    "availability-research": [
        "wear-steam-availability-rows.csv",
        "wear-road-availability-rows.csv",
        "wear-rail-traction-availability-rows.csv",
        "wear-rail-unpowered-availability-rows.csv",
        "wear-ship-availability-rows.csv",
        "wear-aircraft-availability-rows.csv",
        "wear-bio-availability-rows.csv",
        "wear-modern-diesel-availability-rows.csv",
        "wear-tram-1950-1989-availability-rows.csv",
        "wear-underground-availability-rows.csv",
        "wear-availability-interpolations.csv",
        "wear-road-bio-curves-rows.csv",
        "wear-rail-urban-curves-rows.csv",
        "wear-ship-aircraft-curves-rows.csv",
        "wear-steam-unpowered-curves-rows.csv",
        "wear-aircraft-age-escalation-rows.csv",
        "wear-electric-availability-rows.csv",
        "wear-electric-era-escalation-rows.csv",
    ],
    "wear": "wear-rows-wear.csv",
    "routine-maintenance": "wear-rows-routine-maintenance.csv",
    "overhaul-interval": [
        "wear-rows-rail-locomotives.csv",
        "wear-rows-rail-mu-carriages-wagons.csv",
        "wear-rows-road-tram.csv",
        "wear-rows-ships-aircraft.csv",
        "wear-rows-aircraft-cycles.csv",
    ],
    "overhaul-duration": "wear-rows-overhaul-duration.csv",
    "mean-annual-distance": "wear-rows-distance-trigger.csv",
    "replenishment": [
        "wear-rows-replenishment.csv",
        "wear-rows-bunkering.csv",
    ],
}

SHEETS = [
    ("Availability", ["availability"]),
    ("Wear", ["wear"]),
    ("Routine maintenance", ["routine-maintenance"]),
    ("Overhaul intervals", ["overhaul-interval"]),
    ("Overhaul duration", ["overhaul-duration"]),
    ("Mean annual distance", ["mean-annual-distance"]),
    ("Trigger", ["trigger"]),
    ("Replenishment", ["replenishment"]),
]

HEADER_FILL = PatternFill("solid", fgColor="1F3864")
HEADER_FONT = Font(color="FFFFFF", bold=True, size=10)
TITLE_FONT = Font(bold=True, size=14)
NOTE_FONT = Font(italic=True, size=9, color="555555")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
GRADE_FILLS = {
    "MEASURED": PatternFill("solid", fgColor="C6EFCE"),
    "STATED": PatternFill("solid", fgColor="E2EFDA"),
    "DERIVED": PatternFill("solid", fgColor="DDEBF7"),
    "ESTIMATE": PatternFill("solid", fgColor="FFEB9C"),
    "UNAVAILABLE": PatternFill("solid", fgColor="FFC7CE"),
}
WRAP_COLS = {
    "subclass", "basis", "source_title", "source_ref", "kb_location",
    "what_would_move_it", "notes", "value_text",
}
WIDTHS = {
    "area": 18, "class": 20, "subclass": 30, "era_from": 9, "era_to": 9,
    "quantity": 30, "value_low": 11, "value_point": 11, "value_high": 11,
    "value_text": 34, "unit": 10, "grade": 13, "basis": 55,
    "source_title": 50, "source_ref": 50, "source_date": 10,
    "kb_location": 34, "rung": 7, "what_would_move_it": 45, "notes": 45,
}


def merge_notes(first: str, second: str) -> str:
    """Join two notes fields without repeating the same sentence."""
    first = first.strip()
    second = second.strip()
    if not first:
        return second
    if not second or second in first:
        return first
    if first in second:
        return second
    return first + " | " + second


def dedupe(rows: list[dict]) -> list[dict]:
    """Collapse the same measurement recorded by two research areas.

    Held once, with the longer basis and notes, so the register does not show the
    same Calder duty row twice just because two agents read it.
    """
    seen: dict[tuple, dict] = {}
    for row in rows:
        key = (
            row["area"], row["class"], row["subclass"], row["era_from"],
            row["era_to"], row["quantity"], row["value_point"], row["unit"],
        )
        if key not in seen:
            seen[key] = row
            continue
        existing = seen[key]
        if len(row["basis"]) + len(row["notes"]) > len(existing["basis"]) + len(existing["notes"]):
            row["notes"] = merge_notes(row["notes"], existing["notes"])
            row["source_ref"] = merge_notes(row["source_ref"], existing["source_ref"])
            seen[key] = row
        else:
            existing["notes"] = merge_notes(existing["notes"], row["notes"])
            existing["source_ref"] = merge_notes(existing["source_ref"], row["source_ref"])
    return list(seen.values())


def read_rows() -> tuple[list[dict], list[str]]:
    rows: list[dict] = []
    missing: list[str] = []
    for area, spec in AREA_FILES.items():
        files = spec if isinstance(spec, list) else [spec]
        for name in files:
            path = KB / name
            if not path.exists():
                missing.append(name)
                continue
            with path.open(newline="", encoding="utf-8-sig") as handle:
                reader = csv.DictReader(handle)
                for row in reader:
                    if (row.get("area") or "").strip().lower() in ("", "example"):
                        continue
                    clean = {field: (row.get(field) or "").strip() for field in FIELDS}
                    if not any(clean[field] for field in FIELDS if field != "area"):
                        continue
                    if not clean["area"]:
                        clean["area"] = area
                    rows.append(clean)
    rows = dedupe(rows)
    rows.sort(key=lambda r: (
        r["area"], r["class"], r["era_from"], r["subclass"], r["quantity"],
    ))
    return rows, missing


def to_number(value: str):
    if value == "":
        return None
    try:
        number = float(value)
    except ValueError:
        return value
    if number.is_integer():
        return int(number)
    return number


def write_all_csv(rows: list[dict]) -> None:
    with OUT_ALL.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def style_header(ws, row: int = 1) -> None:
    for cell in ws[row]:
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        cell.border = BORDER
    ws.freeze_panes = f"A{row + 1}"
    ws.auto_filter.ref = ws.dimensions


def add_table_sheet(wb: Workbook, title: str, rows: list[dict]) -> None:
    ws = wb.create_sheet(title)
    ws.append(FIELDS)
    style_header(ws)
    for row in rows:
        ws.append([
            to_number(row[f]) if f.startswith("value_") or f == "rung" or f.startswith("era_") else row[f]
            for f in FIELDS
        ])
        excel_row = ws.max_row
        grade = row["grade"]
        for col_idx, field in enumerate(FIELDS, start=1):
            cell = ws.cell(excel_row, col_idx)
            cell.border = BORDER
            cell.alignment = Alignment(
                vertical="top",
                wrap_text=field in WRAP_COLS,
            )
            if field == "grade" and grade in GRADE_FILLS:
                cell.fill = GRADE_FILLS[grade]
        ws.row_dimensions[excel_row].height = 42
    for idx, field in enumerate(FIELDS, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = WIDTHS.get(field, 14)
    ws.freeze_panes = "A2"
    if ws.max_row > 1:
        ws.auto_filter.ref = f"A1:{get_column_letter(len(FIELDS))}{ws.max_row}"


def add_coverage(wb: Workbook, rows: list[dict], missing: list[str]) -> None:
    ws = wb.create_sheet("Coverage", 1)
    ws["A1"] = "Maintenance and wear evidence register - coverage"
    ws["A1"].font = TITLE_FONT
    ws["A3"] = f"Rows: {len(rows)}"
    ws["A4"] = f"Unique sources: {len({(r['source_title'], r['source_ref']) for r in rows})}"
    ws["A5"] = f"Generated: {dt.date.today().isoformat()}"
    ws["A6"] = "Missing area files: " + (", ".join(missing) if missing else "none")
    ws["A6"].font = NOTE_FONT

    def table(start_row: int, heading: str, key: str) -> int:
        ws.cell(start_row, 1, heading).font = Font(bold=True, size=11)
        ws.cell(start_row + 1, 1, key.replace("_", " ").title())
        ws.cell(start_row + 1, 2, "MEASURED")
        ws.cell(start_row + 1, 3, "STATED")
        ws.cell(start_row + 1, 4, "DERIVED")
        ws.cell(start_row + 1, 5, "ESTIMATE")
        ws.cell(start_row + 1, 6, "UNAVAILABLE")
        ws.cell(start_row + 1, 7, "Total")
        for cell in ws[start_row + 1]:
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
            cell.border = BORDER
        counts: dict[str, Counter] = defaultdict(Counter)
        for row in rows:
            counts[row[key]][row["grade"]] += 1
        r = start_row + 2
        for name in sorted(counts):
            ws.cell(r, 1, name)
            total = 0
            for col, grade in enumerate(
                ("MEASURED", "STATED", "DERIVED", "ESTIMATE", "UNAVAILABLE"), start=2
            ):
                value = counts[name][grade]
                ws.cell(r, col, value)
                total += value
            ws.cell(r, 7, total)
            for c in range(1, 8):
                ws.cell(r, c).border = BORDER
            r += 1
        return r + 1

    next_row = table(8, "By area", "area")
    table(next_row, "By class", "class")
    for col, width in enumerate([26, 12, 12, 12, 12, 14, 10], start=1):
        ws.column_dimensions[get_column_letter(col)].width = width


def add_sources(wb: Workbook, rows: list[dict]) -> None:
    ws = wb.create_sheet("Sources")
    headers = ["Source title", "Reference", "Date", "Rows", "Areas", "Classes"]
    ws.append(headers)
    style_header(ws)
    groups: dict[tuple[str, str, str], list[dict]] = defaultdict(list)
    for row in rows:
        groups[(row["source_title"], row["source_ref"], row["source_date"])].append(row)
    for (title, ref, date), group in sorted(groups.items()):
        ws.append([
            title, ref, date, len(group),
            ", ".join(sorted({r["area"] for r in group})),
            ", ".join(sorted({r["class"] for r in group})),
        ])
        for cell in ws[ws.max_row]:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = BORDER
        ws.row_dimensions[ws.max_row].height = 42
    for idx, width in enumerate([58, 58, 10, 7, 30, 40], start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width


def add_gaps(wb: Workbook, rows: list[dict]) -> None:
    ws = wb.create_sheet("Gaps")
    headers = [
        "Area", "Class", "Subclass", "Quantity", "Grade", "Basis",
        "What would move it", "Source checked",
    ]
    ws.append(headers)
    style_header(ws)
    gap_rows = [
        r for r in rows
        if r["grade"] == "UNAVAILABLE"
        or (r["grade"] == "ESTIMATE" and r["what_would_move_it"])
    ]
    for row in gap_rows:
        ws.append([
            row["area"], row["class"], row["subclass"], row["quantity"],
            row["grade"], row["basis"], row["what_would_move_it"],
            row["source_title"] or row["source_ref"],
        ])
        for cell in ws[ws.max_row]:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = BORDER
        ws.row_dimensions[ws.max_row].height = 48
    for idx, width in enumerate([18, 20, 30, 28, 13, 60, 50, 45], start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width


def add_optional_table(wb: Workbook, sheet: str, filename: str, widths: list[int]) -> None:
    path = KB / filename
    if not path.exists():
        return
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle)
        data = [row for row in reader if row and any(cell.strip() for cell in row)]
    if not data:
        return
    ws = wb.create_sheet(sheet)
    for row in data:
        ws.append(row)
    style_header(ws)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = BORDER
        ws.row_dimensions[row[0].row].height = 42
    for idx, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width


def add_applied_policy(wb: Workbook) -> None:
    ws = wb.create_sheet("Applied policy")
    ws["A1"] = "Current values - applied .dat and workbook targets (context only)"
    ws["A1"].font = TITLE_FONT
    ws["A2"] = (
        "These are the values in the .dat files and config after the 2026-11-29 cost pass, with "
        "the workbook targets identified separately. They are recorded so that a research row can "
        "be compared with what is live; they are not evidence and must not be used to derive a "
        "target. The applied-value checks in the area reports are the authority where they differ."
    )
    ws["A2"].font = NOTE_FONT
    ws["A2"].alignment = Alignment(wrap_text=True)
    ws.merge_cells("A2:F2")
    ws.row_dimensions[2].height = 48
    headers = ["Field", "Class", "Applied value", "Unit", "Basis / source", "Status"]
    ws.append([])
    ws.append(headers)
    header_row = ws.max_row
    for cell in ws[header_row]:
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.border = BORDER
    values = [
        ("maintenance_interval_months", "all vehicles", 12, "months", "config/simuconf.tab; no vehicle sets a distance", "global default"),
        ("extended_maintenance_interval_months", "all vehicles", 18, "months", "config/simuconf.tab", "global default"),
        ("maintenance_interval_km", "all vehicles", 0, "km", "no vehicle sets a non-zero value", "unset"),
        ("starting_availability", "all but 9 sections", 100, "%", "engine default; the 9 exceptions are 95 in 4wheel-1870s.dat and 65 in gnr-stirling-8foot.dat", "default"),
        ("minimum_availability", "all but 9 sections", 100, "%", "engine default; the 9 exceptions are 70 and 40", "default"),
        ("availability_decay_start_km", "all but 9 sections", 0, "km", "engine default; 0 starts the ramp at the overhaul when an overhaul interval is set, it does not switch decay off", "default"),
        ("max_running_cost", "all but 2 files", "3 x runningcost", "multiple", "engine default; two files set 110", "default"),
        ("overhaul_month_tenths", "whole fleet", "0/1/2/4/5/7/8/10/15", "tenths of a month", "the distribution in the .dat files: 5 on 2,189 objects, 15 on 471, 8 on 336, 4 on 223, 10 on 180, 7 on 45, 1 on 35, 2 on 21, 0 on 17; no object carries 3", "applied"),
        ("overhaul_month_tenths", "class targets", "steam 15, diesel/electric 8, carriage 5, wagon 2, MU 4, bus 5, lorry 3, van 1, tram 4/5/8, ship 4, aircraft 8", "tenths of a month", "workbook targets; not every target is present in the .dat files (the lorry 3 is absent)", "workbook target"),
        ("max_distance_between_overhauls", "diesel/electric locomotive", "7 years at class duty", "years", "Class 47 EWS cycle applied fleet-wide", "applied"),
        ("max_distance_between_overhauls", "multiple unit", "8 years at class duty", "years", "2023 Class 158/9 contract applied fleet-wide", "applied"),
        ("max_distance_between_overhauls", "rail carriage", "210,000 / 180,000 / 165,000 / 176,000 / 240,000 / 294,000", "km", "carriage era bands", "applied"),
        ("max_distance_between_overhauls", "rail wagon", "240,000", "km", "six years at 40,000 km a year", "applied"),
        ("max_distance_between_overhauls", "tram", "96,000 / 144,000 / 1,080,000", "km", "2 / 3 / 12 years", "applied"),
        ("max_distance_between_overhauls", "bus", "35,000 to 1929; 120,000 1930-1964; 220,000 1965+", "km", "the compiled object bands, not a single 220,000", "applied"),
        ("max_distance_between_overhauls", "lorry", "80,000 / 80,000 / 160,000 / 400,000", "km", "introduction-year bands", "applied"),
        ("max_distance_between_overhauls", "van", "80,000 to 1959; 160,000 1960-1984; 400,000 1985+", "km", "the compiled object bands; the 60,000 km rung is not present", "applied"),
        ("max_distance_between_overhauls", "ship", "575,000 km (5 years at 115,000 km a year)", "km", "special survey", "applied"),
        ("max_distance_between_overhauls", "aircraft", "4,200,000 km", "km", "C-check at 4,000-6,000 flight hours", "applied"),
    ]
    for record in values:
        ws.append(list(record))
        for cell in ws[ws.max_row]:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = BORDER
    for idx, width in enumerate([32, 28, 30, 18, 55, 16], start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width


def add_readme(wb: Workbook) -> None:
    ws = wb.create_sheet("README", 0)
    ws["A1"] = "Maintenance and wear - evidence register"
    ws["A1"].font = Font(bold=True, size=16)
    lines = [
        "",
        "Purpose",
        "This workbook records the evidence behind the vehicle maintenance, overhaul, availability",
        "and wear fields. It is a research register, not a cost pass: no .dat value is changed here.",
        "",
        "Source files",
        "New/ai/cost-balancing/wear-rows-<area>.csv, one file per research area, concatenated in",
        "the Register sheet and split by area on the area sheets.",
        "",
        "How to read a row",
        "One row is one measurement or stated interval. value_low / value_point / value_high are the",
        "range and central value in the stated unit. grade is MEASURED, STATED, DERIVED, ESTIMATE or",
        "UNAVAILABLE. basis states what the source says and what the figure includes. source_title and",
        "source_ref identify the document. what_would_move_it names the source that would replace an",
        "estimate. rung is the estimation-protocol rung (1 measured split to 5 analogical prior).",
        "",
        "The fields",
        "Routine maintenance interval: maintenance_interval_km, or the global maintenance_interval_months.",
        "Overhaul interval: max_distance_between_overhauls.",
        "Overhaul duration: overhaul_month_tenths.",
        "Availability: starting_availability, minimum_availability, availability_decay_start_km.",
        "Wear: max_running_cost.",
        "Replenishment time: replenishment_seconds.",
        "Mean annual distance: the factor that converts a year interval to kilometres.",
        "",
        "Status",
        "Draft research register, 2026-11-29. The reports are wear-report-<area>.md. The shared",
        "brief is New/ai/cost-balancing/wear-research-brief.md. The synthesis is",
        "New/ai/cost-balancing/wear-synthesis.md.",
        "",
        "Access limit",
        "The built-in web search and the Exa API were unavailable during the pass (no credits), so",
        "the agents used direct fetches, Wikipedia and Internet Archive APIs, and known documents.",
        "Rows that depend on a secondary source say so in basis or notes. Re-run the named routes",
        "when search credits return; the missing figures are listed in the Gaps sheet.",
    ]
    for offset, line in enumerate(lines, start=2):
        ws.cell(offset, 1, line)
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=1):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 110


def main() -> None:
    rows, missing = read_rows()
    write_all_csv(rows)
    wb = Workbook()
    wb.remove(wb.active)
    add_readme(wb)
    add_coverage(wb, rows, missing)
    for title, areas in SHEETS:
        add_table_sheet(wb, title, [r for r in rows if r["area"] in areas])
    add_sources(wb, rows)
    add_gaps(wb, rows)
    add_optional_table(
        wb, "Proposals", "wear-proposals.csv",
        [30, 24, 9, 9, 22, 16, 60, 12, 18, 50],
    )
    add_optional_table(
        wb, "Conflicts", "wear-conflicts.csv",
        [30, 24, 26, 26, 40, 40, 50],
    )
    add_optional_table(
        wb, "Conversion", "wear-conversion.csv",
        [30, 24, 9, 9, 14, 8, 9, 14, 8, 8, 8, 14, 18, 40, 60],
    )
    add_applied_policy(wb)
    # Register last so it is easy to reach.
    add_table_sheet(wb, "Register", rows)
    wb.save(OUT_XLSX)
    print(f"Rows: {len(rows)}")
    print(f"Missing: {', '.join(missing) if missing else 'none'}")
    print(f"Workbook: {OUT_XLSX}")
    print(f"Register: {OUT_ALL}")


if __name__ == "__main__":
    main()
