---
status: stub
verified: none
---
# Known bugs

**Covers**: open pakset bugs only, priority-ranked. Doc exempt from user review — never mark
`reviewed`.

Priority scale: 0 = critical showstopper (reserved); 1 = severe; 2 = significant; 3 = minor;
4 = cosmetic.

## Open bugs

- **Priority 2: vehicle-cost invariant failures.** The 237 multiple-unit and tube/metro duty rebases
  were applied on 2026-12-05 (`New/ai/cost-balancing/fleet-duty-targets.csv`, 474 rows). The coverage
  gaps that the duty identity cannot check (A26-A30) are recorded in the forensic report section 5.1.

## Engine bugs

Pakset bugs are listed above. Open engine defects and decisions that block pakset work are recorded
in [engine-bugs](engine-bugs.md), because their fixes are made in a different repository.

## Notes

- Before investigating a reported or suspected bug, check this list. After fixing a bug, delete
  its entry (and any dedicated bug doc) from here; fix history lives in `FIX:` commit messages.
  Only open bugs are listed.
- Add newly discovered open bugs here with a priority. Simple bugs are described inline; complex
  bugs get a dedicated doc linked from here.
