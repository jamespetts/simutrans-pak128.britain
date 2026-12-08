# -*- coding: utf-8 -*-
"""Apply cost-balancing target values to pakset `.dat` files.

The pass reads a CSV of targets (one row per object and field), finds the matching
`Obj=` section by `Name=`, and replaces or inserts the key. It is dry-run by default;
pass --write to apply. It never touches a file whose section cannot be matched.

CSV columns:
    dat_file, base_name, obj, field, value, sheet, status

`dat_file` is relative to New/ (for example `trains/4wheel-1870s.dat`).
`base_name` is the `Name=` value. `field` is the `.dat` key. `value` is a number
or a string. A blank value is skipped. `status` is free text for the report.

Run:
    py -3 New/ai/cost-balancing/dat_pass.py targets.csv
    py -3 New/ai/cost-balancing/dat_pass.py targets.csv --write
"""
from __future__ import annotations

import argparse
import csv
import os
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

NEW = Path(__file__).resolve().parents[2]  # New/
KEY_RE = re.compile(r'^(?P<indent>[ \t]*)(?P<key>[A-Za-z0-9_\[\]]+)(?P<sep>[ \t]*=[ \t]*)(?P<value>.*?)(?P<tail>[ \t]*(?:#[^\r\n]*)?)(?P<eol>\r?\n)?$')
OBJ_RE = re.compile(r'^[ \t]*obj[ \t]*=', re.IGNORECASE)
SEP_RE = re.compile(r'^[ \t]*-{3,}[ \t]*(?:\r?\n)?$')
NAME_KEY = 'name'

# Preferred insertion anchors per field, in order. The pass inserts after the last
# matching line in the section; if none matches, after `name=`, then after `obj=`.
ANCHORS = {
    'cost': ['name', 'weight', 'payload[0]', 'freight', 'waytype'],
    'maintenance': ['cost', 'name'],
    'max_vehicles_under_maintenance': ['maintenance', 'cost', 'name'],
    'runningcost': ['cost', 'runningcost', 'fixed_cost', 'name'],
    'fixed_cost': ['runningcost', 'cost', 'name'],
    'fixed_maintenance': ['runningcost', 'cost', 'name'],
    'upgrade_cost': ['cost', 'upgrade_price', 'name'],
    'upgrade_price': ['cost', 'upgrade_cost', 'name'],
    'initial_overhaul_cost': ['fixed_cost', 'runningcost', 'cost', 'name'],
    'max_overhaul_cost': ['initial_overhaul_cost', 'fixed_cost', 'runningcost', 'cost', 'name'],
    'overhauls_before_max_cost': ['max_overhaul_cost', 'initial_overhaul_cost', 'fixed_cost', 'name'],
    'max_distance_between_overhauls': ['overhauls_before_max_cost', 'max_overhaul_cost', 'fixed_cost', 'name'],
    'max_months_between_overhauls': ['max_distance_between_overhauls', 'overhauls_before_max_cost', 'max_overhaul_cost', 'fixed_cost', 'name'],
    'max_takeoffs': ['max_distance_between_overhauls', 'max_months_between_overhauls', 'overhaul_month_tenths', 'fixed_cost', 'name'],
    'availability_decay_start_km': ['max_distance_between_overhauls', 'max_months_between_overhauls', 'max_takeoffs', 'max_overhaul_cost', 'fixed_cost', 'name'],
    'starting_availability': ['availability_decay_start_km', 'max_distance_between_overhauls', 'max_months_between_overhauls', 'fixed_cost', 'name'],
    'minimum_availability': ['starting_availability', 'availability_decay_start_km', 'max_distance_between_overhauls', 'fixed_cost', 'name'],
    'max_running_cost': ['minimum_availability', 'starting_availability', 'runningcost', 'fixed_cost', 'name'],
    'range': ['fuel_per_km', 'calibration_speed', 'power', 'speed', 'waytype', 'name'],
    'replenishment_seconds': ['range', 'speed', 'waytype', 'name'],
    'overhaul_month_tenths': ['max_distance_between_overhauls', 'max_months_between_overhauls', 'overhauls_before_max_cost', 'max_overhaul_cost', 'initial_overhaul_cost', 'fixed_cost', 'name'],
    'way_only_cost': ['cost', 'name'],
    'signal_upgrade_cost': ['cost', 'name'],
    'subsea_maintenance': ['subsea_cost', 'allow_subsea', 'maintenance', 'cost', 'name'],
    'subwaterline_maintenance': ['subwaterline_cost', 'subsea_maintenance', 'maintenance', 'cost', 'name'],
    'wear_capacity': ['max_weight', 'topspeed', 'maintenance', 'cost', 'name'],
    'monthly_base_wear': ['wear_capacity', 'max_weight', 'maintenance', 'cost', 'name'],
    'max_weight': ['topspeed', 'maintenance', 'cost', 'name'],
    'employment_capacity': ['population_and_visitor_demand_capacity', 'level', 'maintenance', 'cost', 'name'],
    'staff[4]': ['employment_capacity', 'level', 'maintenance', 'name'],
    'staff[12]': ['staff[4]', 'employment_capacity', 'name'],
    'staff[14]': ['staff[12]', 'staff[4]', 'employment_capacity', 'name'],
    'staff[17]': ['staff[14]', 'staff[12]', 'employment_capacity', 'name'],
    'staff[18]': ['staff[17]', 'staff[14]', 'employment_capacity', 'name'],
    'staff[21]': ['staff[18]', 'staff[17]', 'staff[14]', 'employment_capacity', 'name'],
    'payload': ['freight', 'waytype', 'name'],
    'payload[1]': ['payload[0]', 'freight', 'waytype', 'name'],
    'weight': ['payload', 'payload[0]', 'length', 'name'],
    'axle_load': ['weight', 'axles', 'speed', 'name'],
    'way_wear_factor': ['axle_load', 'axles', 'weight', 'name'],
    'water_resistance': ['aux_fuel_per_hour', 'fuel_ref_weight', 'name'],
    'fuel_ref_weight': ['water_resistance', 'aux_fuel_per_hour', 'name'],
    'fuel_per_km': ['power', 'speed', 'name'],
    'air_resistance': ['aux_fuel_per_hour', 'ground_fuel_km', 'weight', 'name'],
    'power': ['speed', 'engine_type', 'name'],
    'comfort': ['payload', 'payload[0]', 'speed', 'name'],
    'maximum_comfortable_journey_minutes': ['comfort', 'comfort[0]', 'payload', 'payload[0]', 'name'],
    'maximum_tolerable_journey_minutes': ['maximum_comfortable_journey_minutes', 'comfort', 'comfort[0]', 'payload', 'name'],
    'maximum_comfortable_journey_minutes[0]': ['comfort[0]', 'comfort', 'payload[0]', 'payload', 'name'],
    'maximum_tolerable_journey_minutes[0]': ['maximum_comfortable_journey_minutes[0]', 'comfort[0]', 'comfort', 'name'],
    'maximum_comfortable_journey_minutes[1]': ['comfort[1]', 'maximum_tolerable_journey_minutes[0]', 'comfort[0]', 'name'],
    'maximum_tolerable_journey_minutes[1]': ['maximum_comfortable_journey_minutes[1]', 'comfort[1]', 'name'],
    'maximum_comfortable_journey_minutes[2]': ['comfort[2]', 'maximum_tolerable_journey_minutes[1]', 'comfort[1]', 'name'],
    'maximum_tolerable_journey_minutes[2]': ['maximum_comfortable_journey_minutes[2]', 'comfort[2]', 'name'],
    'maximum_comfortable_journey_minutes[3]': ['comfort[3]', 'maximum_tolerable_journey_minutes[2]', 'comfort[2]', 'name'],
    'maximum_tolerable_journey_minutes[3]': ['maximum_comfortable_journey_minutes[3]', 'comfort[3]', 'name'],
    'maximum_comfortable_journey_minutes[4]': ['comfort[4]', 'maximum_tolerable_journey_minutes[3]', 'comfort[3]', 'name'],
    'maximum_tolerable_journey_minutes[4]': ['maximum_comfortable_journey_minutes[4]', 'comfort[4]', 'name'],
}

# Keys whose values are money and must be written as integers.
INTEGER_FIELDS = {
    'cost', 'maintenance', 'runningcost', 'fixed_cost', 'fixed_maintenance',
    'upgrade_cost', 'upgrade_price', 'initial_overhaul_cost', 'max_overhaul_cost',
    'overhauls_before_max_cost', 'max_distance_between_overhauls',
    'max_months_between_overhauls', 'max_takeoffs', 'availability_decay_start_km',
    'starting_availability', 'minimum_availability', 'max_running_cost',
    'replenishment_seconds', 'range', 'replenish_enable',
    'way_only_cost', 'signal_upgrade_cost', 'max_vehicles_under_maintenance',
    'subsea_maintenance', 'subwaterline_maintenance', 'wear_capacity',
    'monthly_base_wear', 'max_weight', 'employment_capacity',
    'staff[4]', 'staff[12]', 'staff[14]', 'staff[17]', 'staff[18]', 'staff[21]',
    'payload', 'payload[0]', 'payload[1]', 'payload[2]', 'payload[3]', 'payload[4]',
    'axle_load', 'way_wear_factor',
    'water_resistance', 'fuel_ref_weight', 'fuel_per_km', 'air_resistance', 'power',
    'comfort', 'comfort[0]', 'comfort[1]', 'comfort[2]', 'comfort[3]', 'comfort[4]',
    'maximum_comfortable_journey_minutes', 'maximum_tolerable_journey_minutes',
    'maximum_comfortable_journey_minutes[0]', 'maximum_tolerable_journey_minutes[0]',
    'maximum_comfortable_journey_minutes[1]', 'maximum_tolerable_journey_minutes[1]',
    'maximum_comfortable_journey_minutes[2]', 'maximum_tolerable_journey_minutes[2]',
    'maximum_comfortable_journey_minutes[3]', 'maximum_tolerable_journey_minutes[3]',
    'maximum_comfortable_journey_minutes[4]', 'maximum_tolerable_journey_minutes[4]',
}


def parse_number(value: str) -> str:
    """Return the value formatted for a `.dat` integer field, or '' to skip."""
    text = str(value).strip()
    if not text:
        return ''
    # A per-mode list keeps its separators; each member is rounded separately.
    if ',' in text:
        parts = [p.strip() for p in text.split(',')]
        if len(parts) > 1 and all(re.fullmatch(r'-?\d+(?:\.\d+)?', p) for p in parts if p):
            out = []
            for part in parts:
                if not part:
                    out.append('')
                    continue
                number = float(part)
                out.append(str(int(number + 0.5) if number >= 0 else -int(-number + 0.5)))
            return ','.join(out)
        # Accept thousands separators from a spreadsheet export.
        text = text.replace(',', '')
    try:
        number = float(text)
    except ValueError:
        return text
    if number != number:  # NaN
        return ''
    # The engine stores integers; round half up for positive values.
    return str(int(number + 0.5) if number >= 0 else -int(-number + 0.5))


@dataclass
class Section:
    start: int          # index of the first line of the section
    end: int            # index one past the last line of the section (before a separator)
    name: str           # Name= value, '' if absent
    obj: str            # Obj= value, '' if absent
    lines: list[str]    # slice of the file lines


@dataclass
class DatFile:
    path: Path
    lines: list[str]
    eol: str
    sections: list[Section] = field(default_factory=list)

    @classmethod
    def read(cls, path: Path) -> 'DatFile':
        data = path.read_bytes()
        text = data.decode('utf-8', errors='surrogateescape')
        lines = text.splitlines(keepends=True)
        eol = '\r\n' if '\r\n' in text[:4096] else '\n'
        obj = cls(path=path, lines=lines, eol=eol)
        obj._parse_sections()
        return obj

    def _parse_sections(self) -> None:
        """Split into object sections.

        A section ends at a line of three or more dashes, or at an `Obj=` line
        that follows an `Obj=` already seen in the current section. `Name=` may
        appear before or after `Obj=`, as in `ways/tunnels.dat`.
        """
        ranges: list[tuple[int, int]] = []
        start = 0
        obj_seen = False

        def add(end: int) -> None:
            nonlocal start
            if end > start and any(line.strip() for line in self.lines[start:end]):
                ranges.append((start, end))
            start = end

        for i, line in enumerate(self.lines):
            if SEP_RE.match(line):
                add(i)
                start = i + 1
                obj_seen = False
                continue
            if OBJ_RE.match(line):
                if obj_seen:
                    add(i)
                    start = i
                obj_seen = True
        if start < len(self.lines):
            add(len(self.lines))

        for begin, end in ranges:
            name = ''
            obj = ''
            for line in self.lines[begin:end]:
                m = KEY_RE.match(line)
                if not m:
                    continue
                key = m.group('key').lower()
                if key == NAME_KEY and not name:
                    name = m.group('value').strip()
                elif key == 'obj' and not obj:
                    obj = m.group('value').strip()
            self.sections.append(Section(begin, end, name, obj, self.lines[begin:end]))

    def find(self, base_name: str, obj: str | None = None) -> Section | None:
        wanted = base_name.strip().casefold()
        matches = [s for s in self.sections if s.name.strip().casefold() == wanted]
        if obj:
            matches = [s for s in matches if s.obj.strip().casefold() == obj.strip().casefold()]
        if len(matches) == 1:
            return matches[0]
        if len(matches) > 1:
            raise ValueError(f'{self.path}: duplicate Name={base_name!r} ({len(matches)} sections)')
        return None

    def set_field(self, section: Section, key: str, value: str, comment: str = '') -> bool:
        """Replace `key` in the section, or insert it. Never emits inline `#` comments.

        Makeobj does not strip inline `#` comments on string or cross-reference keys
        (`[USER-DIRECTION:2026-12-08]`). When `comment` is provided, it is placed on a
        standalone `#` line immediately above the `key=value` line instead.
        """
        key_l = key.lower()
        for i in range(section.start, section.end):
            m = KEY_RE.match(self.lines[i])
            if not m or m.group('key').lower() != key_l:
                continue
            newline = '' if not m.group('eol') else m.group('eol')
            eol = newline if newline else '\n'
            new_line = f"{m.group('indent')}{m.group('key')}{m.group('sep')}{value}{newline}"
            comment_line = f"{m.group('indent')}# {key}: {comment}{eol}" if comment else None
            changed = (new_line != self.lines[i])
            self.lines[i] = new_line
            if comment_line:
                if i > section.start and self.lines[i - 1].lstrip().startswith(f'# {key}: '):
                    if self.lines[i - 1] != comment_line:
                        self.lines[i - 1] = comment_line
                        changed = True
                else:
                    self.lines.insert(i, comment_line)
                    for s in self.sections:
                        if s.start > i:
                            s.start += 1
                        if s.end >= i:
                            s.end += 1
                    changed = True
            return changed

        # Insert after the last anchor line in the section.
        anchors = ANCHORS.get(key_l, ['name'])
        insert_at = None
        for anchor in anchors:
            for i in range(section.start, section.end):
                m = KEY_RE.match(self.lines[i])
                if m and m.group('key').lower() == anchor.lower():
                    insert_at = i + 1
                    break
            if insert_at is not None:
                break
        if insert_at is None:
            insert_at = section.start + 1
        eol = self.lines[insert_at - 1][-2:] if self.lines[insert_at - 1].endswith('\r\n') else '\n'
        inserted = []
        if comment:
            inserted.append(f'# {key}: {comment}{eol}')
        inserted.append(f'{key}={value}{eol}')
        for offset, ln in enumerate(inserted):
            self.lines.insert(insert_at + offset, ln)
        delta = len(inserted)
        # Keep section bounds consistent for any later field in the same section.
        for s in self.sections:
            if s.start >= insert_at:
                s.start += delta
            if s.end >= insert_at:
                s.end += delta
        return True

    def write(self) -> None:
        text = ''.join(self.lines)
        self.path.write_bytes(text.encode('utf-8', errors='surrogateescape'))


def load_targets(path: Path) -> list[dict[str, str]]:
    with path.open('r', encoding='utf-8-sig', newline='') as fh:
        rows = list(csv.DictReader(fh))
    required = {'dat_file', 'base_name', 'field', 'value'}
    if not rows:
        raise SystemExit(f'{path}: no rows')
    missing = required - set(rows[0])
    if missing:
        raise SystemExit(f'{path}: missing columns {sorted(missing)}')
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('targets', type=Path)
    ap.add_argument('--write', action='store_true', help='apply the changes; default is a dry run')
    ap.add_argument('--require-evidence', action='store_true',
                    help='run New/ai/validate_evidence.py first and refuse the file if it fails')
    ap.add_argument('--check-variants', action='store_true',
                    help='simulate the target and refuse it if it leaves two fits of one asset disagreeing')
    ap.add_argument('--skip-file', action='append', default=[],
                    help='skip every row in this dat_file (repeatable), for files another agent owns')
    ap.add_argument('--root', type=Path, default=NEW, help='pakset source root (default: New/)')
    args = ap.parse_args()

    if args.require_evidence:
        import subprocess
        validator = Path(__file__).resolve().parents[1] / 'validate_evidence.py'
        print(f'evidence gate: {validator}')
        result = subprocess.run([sys.executable, str(validator), str(args.targets),
                                 '--require-differentiation'])
        if result.returncode != 0:
            print('evidence gate failed; no .dat file was written')
            return result.returncode

    if args.check_variants:
        import subprocess
        validator = Path(__file__).resolve().parent / 'validate_vehicle_families.py'
        print(f'variant gate: {validator}')
        result = subprocess.run([sys.executable, str(validator),
                                 '--root', str(args.root),
                                 '--targets', str(args.targets)])
        if result.returncode != 0:
            print('variant gate failed; no .dat file was written')
            return result.returncode

    rows = load_targets(args.targets)
    by_file: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        by_file[row['dat_file'].strip()].append(row)

    stats = Counter()
    problems: list[str] = []
    changed_files = 0
    changed_fields = 0

    skip_files = {s.replace('\\', '/').strip() for s in args.skip_file}
    for rel, file_rows in sorted(by_file.items()):
        if rel.replace('\\', '/') in skip_files:
            stats['skipped_file'] += len(file_rows)
            continue
        path = (args.root / rel).resolve()
        if not path.exists():
            problems.append(f'missing file: {rel}')
            stats['missing_file'] += 1
            continue
        dat = DatFile.read(path)
        file_changed = False
        for row in file_rows:
            field_name = row['field'].strip()
            value = row['value'].strip()
            comment = (row.get('comment') or '').strip()
            if not field_name:
                problems.append(f'{rel}: empty field for {row.get("base_name", "")}')
                stats['empty_field'] += 1
                continue
            if value == '':
                stats['blank_value'] += 1
                continue
            status = (row.get('status') or '').strip().lower()
            if status in ('withdrawn', 'rejected', 'test'):
                stats[status] += 1
                continue
            if field_name.lower() in INTEGER_FIELDS:
                value = parse_number(value)
                if value == '':
                    stats['blank_value'] += 1
                    continue
            try:
                section = dat.find(row['base_name'], row.get('obj') or None)
            except ValueError as exc:
                problems.append(str(exc))
                stats['duplicate_name'] += 1
                continue
            if section is None:
                problems.append(f'{rel}: no section Name={row["base_name"]!r}')
                stats['missing_section'] += 1
                continue
            if dat.set_field(section, field_name, value, comment):
                file_changed = True
                changed_fields += 1
                stats['changed'] += 1
            else:
                stats['unchanged'] += 1
        if file_changed:
            changed_files += 1
            if args.write:
                dat.write()

    print(f'rows={len(rows)} files={len(by_file)} changed_files={changed_files} changed_fields={changed_fields}')
    for key, count in sorted(stats.items()):
        print(f'  {key}: {count}')
    if problems:
        print(f'problems={len(problems)}')
        for line in problems[:80]:
            print(f'  {line}')
        if len(problems) > 80:
            print(f'  ... {len(problems) - 80} more')
    return 0 if not problems else 1


if __name__ == '__main__':
    raise SystemExit(main())
