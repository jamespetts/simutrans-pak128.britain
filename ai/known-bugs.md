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

- **Priority 3 — power and fuel derived from different ratings on two electric objects.**
  `New/trains/br-cl88.dat` has `power=4700` but `fuel_per_km=14704`, which is the 2,980 kW
  rate; the evidence gives 2,980 kW (4,000 hp) for the class, and 4,700 kW is the Class 92
  rating. `New/trains/br-374.dat` has `power=2000` per power car but `fuel_per_km=7895`,
  which is the 3,200 kW rate; the evidence gives 16,000 kW over the 16-car unit, i.e.
  3,200 kW per power car. The fuel figures are consistent with the corrected powers, so the
  `power` fields are the defect. They are left unchanged because a power change alters
  acceleration and is outside a fuel pass. See
  [fuel/rail-derivation](fuel/rail-derivation.md#5-multi-mode-reconciliation-2026-12-02),
  "Power and fuel fields that disagree".

## Engine bugs

Pakset bugs are listed above. Open engine defects and decisions that block pakset work are recorded
in [engine-bugs](engine-bugs.md), because their fixes are made in a different repository.

## Notes

- Before investigating a reported or suspected bug, check this list. After fixing a bug, delete
  its entry (and any dedicated bug doc) from here; fix history lives in `FIX:` commit messages.
  Only open bugs are listed.
- Add newly discovered open bugs here with a priority. Simple bugs are described inline; complex
  bugs get a dedicated doc linked from here.
