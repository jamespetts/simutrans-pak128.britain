---
status: draft
verified: New ex-15 working tree, 2026-12-22
---
# Staff hourly pay basis and working-hours pass, 2026-12-22

**Covers**: every salary point in `New/config/staff.tab` (22 grades, 1,167 values), the applied
annual-hours table [work-hours-applied.csv](../staff-wages/work-hours-applied.csv), the target
values [staff-hourly-targets-2026-12-22.csv](staff-hourly-targets-2026-12-22.csv), the hourly rule
in [work-hours](../staff-wages/work-hours.md), the research in
[work-hours-research](../staff-wages/work-hours-research.md), and the validator
`New/ai/cost-balancing/validate_staff_hours.py`.

## Symptom and cause

The pre-pass `staff.tab` stored annual pay ÷ 12 converted on the capital timescale (the corrected
per-employee monthly salary). That pays for one employee's shift-month, not for covering a post
manned longer than one shift. The game month is 6.4 game hours on the short timescale and
represents 487.0 active hours of a post; a worker's actual working year is much shorter than the
5,843.84 active hours used by the earlier conversion, so every non-headquarters post was
undercharged by its shift-cover factor and headquarters grades were also treated as if their
working year filled the whole active year.

The intended rule, now implemented for every grade, is:

- hourly wage \(H = W / A\), where \(W\) is nominal annual pay and \(A\) is the hours one employee
  is actually at work in a year under the grade's era working pattern;
- stored Simucents = \(H \times 6.4 \times 19{,}200 / 2 = \text{annual old pence} \times 256 / A\).

No new staff grades were introduced. Headquarters grades 14, 17, 18 and 21 use business-hours
patterns inside the same hourly model; they are not a separate monthly-salary model.

## Research

Four parallel research agents covered:

1. general UK working hours, 1750–2050: manual, workshop, clerical, managerial, statutes and
   actual/normal hours;
2. railway operational and office grades, 1830–2026;
3. road transport and maritime grades, 1750–2026;
4. civil aviation flight crew, cabin crew and maintenance staff, 1909–2026.

The applied annual hours, confidence and bases are recorded by grade and year in
[work-hours-applied.csv](../staff-wages/work-hours-applied.csv); the summary tables and sources
are in [work-hours-research](../staff-wages/work-hours-research.md). Headline applied values:
1907 train driver 3,340 h/year (cover factor 1.75), 2026 train driver 1,630 h/year (3.59), 2026
flight crew 1,400 h/year (4.17), 2026 cabin crew 1,350 h/year (4.33), 2026 station/office grade
14 1,680 h/year (3.48), 2026 senior manager grade 21 1,880 h/year (3.11). The range across all
points is 1,170 to 4,495 h/year.

## Applied change

All 1,167 stored values in `New/config/staff.tab` were rebuilt from the same annual pay series:

| Point | Prior capital stored | New stored | Applied A | Implied annual pay | Cover factor |
|---|---:|---:|---:|---:|---:|
| staff[0] 1907 | 1,093 | 1,913 | 3,340 | £103.99 | 1.75 |
| staff[0] 2026 | 776,680 | 2,784,536 | 1,630 | £73,873.60 | 3.59 |
| staff[10] 2026 | 1,015,854 | 4,240,352 | 1,400 | £96,622.60 | 4.17 |
| staff[11] 2026 | 317,145 | 1,372,847 | 1,350 | £30,165.10 | 4.33 |
| staff[14] 2026 | 336,877 | 1,171,818 | 1,680 | £32,041.90 | 3.48 |
| staff[21] 2026 | 1,833,484 | 5,699,253 | 1,880 | £174,391.21 | 3.11 |

The implied annual pay anchors are unchanged; only the derived game-month hourly charge changes.
The `staff.tab` header now states the hourly formula and points to the applied table and this
record.

## Verification

- New validator `New/ai/cost-balancing/validate_staff_hours.py`:
  - checks all 1,167 points have an applied A and close on integer annual old pence;
  - checks the published annual pay anchors (1907 driver £104; 2026 driver, pilot, cabin crew and
    senior manager) within 0.5 per cent;
  - checks the engine cover factor equals 5,843.84/A;
  - Gate 0 aircraft ratios after the pass: ATR-42-500 2026 annual crew/purchase **7.52%**,
    Airbus A320 **2.09%**, Junkers F 13 1920 monthly crew/purchase **11.03%**, against the
    one-shift-only values of 1.79%, 0.49% and 2.75% before it. The three ratios are about the
    applied cover factors above the one-shift values, as intended.
- The same validator fails on the pre-pass file because its stored values correspond to the
  5,843.84-hour single-shift assumption rather than the applied grade A.
- Existing checks: `validate_field_semantics.py` (0 live errors), `validate_traction_maintenance.py`
  (exit 0, failures=0 warnings=46). `audit_capital_proportional.py` retains the six pre-existing
  unrelated unexplained train `fixed_cost` rows.
- Debug pakset config copy updated to match `New/config/staff.tab`.

## Notes and limits

- The underlying wage research is unchanged; working-hour patterns are new evidence with
  confidence and basis in [work-hours-applied.csv](../staff-wages/work-hours-applied.csv).
- Pre-1870, early aviation/cabin crew, early van drivers and modern UK cabin crew are estimates;
  bands and sources are in [work-hours-research](../staff-wages/work-hours-research.md).
- Existing saves keep their serialised salary table until a new game or
  `pak_overrides_savegame_settings = 1`.
- The 2026-12-21 timescale pass is superseded for all grades by this hourly-basis pass.
