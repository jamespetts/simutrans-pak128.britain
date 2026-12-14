# -*- coding: utf-8 -*-
"""Validate a balancing target CSV against New/ai/evidence-standards.md.

A target row is the unit the `.dat` pass writes: one object, one field, one value. This script checks
that the row measures the field quantity, that it is not an unapproved analogue, that a class value
is not a type average, and that the provenance chain is complete.

Usage:
    py -3 New/ai/validate_evidence.py New/ai/cost-balancing/wear-dat-targets.csv
    py -3 New/ai/validate_evidence.py targets.csv --legacy

`--legacy` checks only the field register and any evidence columns that are present. The full schema
is required for a new pass; see evidence-standards.md, "Target-row schema".
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

# Fields in the evidence-standards field register.
REGISTER = {
    'starting_availability', 'minimum_availability', 'availability_decay_start_km',
    'availability_decay_start_takeoffs', 'maintenance_interval_km',
    'max_distance_between_overhauls', 'max_months_between_overhauls', 'max_takeoffs',
    'overhaul_month_tenths', 'max_running_cost', 'replenishment_seconds', 'range',
    'cost', 'fixed_cost', 'runningcost', 'fixed_maintenance', 'maintenance',
    'subsea_maintenance', 'subwaterline_maintenance', 'max_vehicles_under_maintenance',
    'wear_capacity', 'monthly_base_wear', 'max_weight', 'level', 'employment_capacity',
    'upgrade_cost', 'upgrade_price', 'initial_overhaul_cost', 'max_overhaul_cost',
    'overhauls_before_max_cost', 'way_only_cost', 'signal_upgrade_cost',
    'fuel_per_kwh', 'aux_fuel_per_hour', 'regen_braking_percent', 'fuel_ref_weight',
    'fuel_model', 'fuel_per_km', 'calibration_speed',
    'cut_off_speed', 'rolling_resistance', 'air_resistance', 'water_resistance',
    'cruise_altitude_meters', 'cruise_altitude_feet', 'ground_fuel_km',
    'power', 'speed', 'tractive_effort', 'weight',
    'gear', 'power_output_ratio', 'force_output_ratio',
    'payload', 'axle_load', 'way_wear_factor', 'comfort',
    'maximum_comfortable_journey_minutes', 'maximum_tolerable_journey_minutes',
}
AVAILABILITY = {'starting_availability', 'minimum_availability'}
# Facility and object flags that are not balancing values.
FLAGS = {'replenish_enable'}
GRADES = {'MEASURED', 'STATED', 'DERIVED', 'ESTIMATE'}
STATUSES = {'proposed', 'approved', 'applied', 'test'}
METHODS = {'measured', 'derived', 'interpolated', 'inherited', 'extrapolated'}
CONFIDENCE = {'high', 'medium', 'low', 'very low'}
ANCHORS = {'new', 'mid-life', 'end-of-life', 'fleet-average'}
FULL_COLUMNS = {'dat_file', 'base_name', 'field', 'value', 'grade', 'basis', 'source',
                'conversion', 'method', 'confidence', 'anchor', 'anchor_years',
                'class', 'class_scope', 'class_share', 'status'}
ANALOGUE_RE = re.compile(r'\b(analogue|analogy|fleet average|spare ratio|type average)\b', re.I)
TIME_BUDGET_RE = re.compile(
    r'\b(active service|downtime|down time|hours? a year|hours? per year|hours? per annum|'
    r'days? a year|days? per year|days? per annum|service hours?|service days?)\b', re.I)
DIFFERENTIATION_RE = re.compile(
    r'\b(sqrt|ratio|factor|scaled|per\s+kW|per\s+t(onne)?|per\s+kg|weight|power|nearest|'
    r'median|band|interpolat|inherited|extrapolat|formula|pro\s?rata)\b', re.I)
CONSTANT_RE = re.compile(
    r'\b(physically identical|no (evidence|source|time book) distinguishes|most plausible|'
    r'cannot distinguish|identical\b.*\bbecause|constant\b.*\bbecause|same\b.*\bbecause)\b', re.I)


def num(value: str) -> float | None:
    try:
        return float(str(value).strip().rstrip('%'))
    except (TypeError, ValueError):
        return None


def check_row(row: dict[str, str], legacy: bool, proposal: bool = False,
              require_differentiation: bool = False) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    field = (row.get('field') or '').strip().lower()
    base_field = re.sub(r'\[\d+\]$', '', field)
    is_staff_field = bool(re.fullmatch(r'staff(?:_hundredths)?\[\d+\]', field))
    if field not in REGISTER and base_field not in REGISTER and field not in FLAGS and not is_staff_field:
        warnings.append(f'field {field!r} is not in the evidence-standards register')
    if not (row.get('value') or '').strip():
        errors.append('empty value')
    if legacy:
        return errors, warnings

    if base_field == 'comfort':
        errors.append('legacy comfort/comfort[i] points are not used in Pak128.Britain-Ex; '
                      'use maximum_comfortable_journey_minutes and maximum_tolerable_journey_minutes directly')

    grade = (row.get('grade') or '').strip().upper()
    if grade not in GRADES:
        errors.append(f'grade {grade!r} is not one of {sorted(GRADES)}')
    method = (row.get('method') or '').strip().lower()
    confidence = (row.get('confidence') or '').strip().lower()
    if method not in METHODS:
        errors.append(f'method {method!r} is not one of {sorted(METHODS)}')
    if confidence not in CONFIDENCE:
        errors.append(f'confidence {confidence!r} is not one of {sorted(CONFIDENCE)}')
    if method in ('interpolated', 'inherited', 'extrapolated') and not (row.get('comment') or '').strip():
        errors.append('an interpolated, inherited or extrapolated value needs a .dat comment')
    anchor = (row.get('anchor') or '').strip().lower()
    anchor_years = (row.get('anchor_years') or '').strip()
    if anchor not in ANCHORS:
        errors.append(f'anchor {anchor!r} is not one of {sorted(ANCHORS)}')
    if anchor == 'fleet-average' and not anchor_years:
        errors.append('a fleet-average anchor needs anchor_years')
    if anchor == 'end-of-life' and (row.get('field') or '').strip().lower() == 'starting_availability':
        warnings.append('end-of-life anchor used for starting_availability; confirm it is not a new-build value')
    value_num = num(row.get('value', ''))
    low = num(row.get('value_low', ''))
    high = num(row.get('value_high', ''))
    if value_num is not None and low is not None and high is not None and not (low <= value_num <= high):
        errors.append(f'value {value_num:g} is outside the stated band {low:g}-{high:g}')
    basis = (row.get('basis') or '').strip()
    if (require_differentiation and grade == 'ESTIMATE' and basis
            and not (DIFFERENTIATION_RE.search(basis) or CONSTANT_RE.search(basis))):
        errors.append('ESTIMATE row has no differentiating formula or constant justification')
    source = (row.get('source') or '').strip()
    conversion = (row.get('conversion') or '').strip()
    status = (row.get('status') or '').strip().lower()
    approved = (row.get('approved_by') or '').strip()

    if not basis:
        errors.append('empty basis')
    if not source:
        errors.append('empty source')
    if not conversion:
        errors.append('empty conversion (use "direct" for a direct observation)')
    if status not in STATUSES:
        errors.append(f'status {status!r} is not one of {sorted(STATUSES)}')

    if ANALOGUE_RE.search(basis):
        if not approved:
            msg = 'analogue used without a recorded user direction in approved_by'
            (warnings if proposal else errors).append(msg)
        if grade != 'ESTIMATE':
            errors.append('an analogue must be graded ESTIMATE')
    if grade == 'ESTIMATE' and not approved:
        msg = 'ESTIMATE requires approved_by'
        (warnings if proposal else errors).append(msg)

    if field in AVAILABILITY:
        if not TIME_BUDGET_RE.search(basis) and not TIME_BUDGET_RE.search(conversion):
            errors.append('availability row does not state a time budget or a direct time measurement')
        klass = (row.get('class') or '').strip()
        scope = (row.get('class_scope') or '').strip()
        share = num(row.get('class_share', ''))
        if not klass:
            errors.append('availability row has no class')
        if not scope:
            errors.append('availability row has no class_scope')
        if share is None:
            errors.append('availability row has no numeric class_share')
        elif share > 50:
            errors.append(f'class_share {share:g}% is more than half the type: a type average, not a class')
        elif share > 25:
            warnings.append(f'class_share {share:g}% is more than a quarter of the type; check the regime')
    return errors, warnings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('targets', type=Path)
    ap.add_argument('--legacy', action='store_true',
                    help='check only the field register and any evidence columns present')
    ap.add_argument('--proposal', action='store_true',
                    help='allow ESTIMATE and analogue rows without approval; the write gate stays strict')
    ap.add_argument('--require-differentiation', action='store_true',
                    help='refuse an ESTIMATE row with no differentiating formula or constant justification')
    args = ap.parse_args()

    with args.targets.open('r', encoding='utf-8-sig', newline='') as fh:
        reader = csv.DictReader(fh)
        rows = list(reader)
    if not rows:
        print(f'{args.targets}: no rows')
        return 1
    columns = set(rows[0])
    missing = FULL_COLUMNS - columns
    if missing and not args.legacy:
        print(f'{args.targets}: missing evidence columns: {sorted(missing)}')
        print('A new pass uses the full schema; use --legacy only for a pre-schema file.')
        return 1

    error_count = 0
    warn_count = 0
    for i, row in enumerate(rows, 2):
        errors, warnings = check_row(row, args.legacy, args.proposal,
                                     args.require_differentiation)
        for msg in errors:
            print(f'{args.targets}:{i}: ERROR {msg}')
            error_count += 1
        for msg in warnings:
            print(f'{args.targets}:{i}: WARN {msg}')
            warn_count += 1
    print(f'rows={len(rows)} errors={error_count} warnings={warn_count}'
          f'{" (legacy mode)" if args.legacy else ""}')
    return 1 if error_count else 0


if __name__ == '__main__':
    raise SystemExit(main())
