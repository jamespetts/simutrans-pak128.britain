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

None. The vehicle-cost duty-coherence validator reports zero failures; the sections outside its
single-split check are recorded as `A26`, `A27` and `A30` in
[consistency-anomalies](consistency-anomalies.md).

## Engine bugs

Pakset bugs are listed above. Engine defects and suspected engine defects are recorded in
`simutrans-extended-sources/ai/known-bugs.md`, not in this knowledge base. Decision notes that
affect pakset data but are not defects are in [engine-bugs](engine-bugs.md).

## Notes

- Before investigating a reported or suspected bug, check this list. After fixing a bug, delete
  its entry (and any dedicated bug doc) from here; fix history lives in `FIX:` commit messages.
  Only open bugs are listed.
- Add newly discovered open bugs here with a priority. Simple bugs are described inline; complex
  bugs get a dedicated doc linked from here.
