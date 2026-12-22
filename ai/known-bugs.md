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

- **3 - blank lines in `New/text/en.tab` break two LBSCR C1 tender texts.** The translation
  table reader (`dataobj/translator.cc`, `load_language_file_body`) skips a line only when it
  begins with `#` and reads every other line as the key or the value of a consecutive pair, so
  a blank line is read as a key. The blank line after the `VWPoloMk6(Blue)` entry stores an
  entry with an empty key whose value is the following `#` comment line; pairing resumes at the
  next content line. The two blank lines around the `LBSCR-C1-tender` entries consume
  `LBSCR-C1-tender` and `LBSCR C1 Class tender (dual brake)` as values of the empty key and
  mis-pair the lines between them, so the keys `LBSCR-C1-tender` and `LBSCR-C1-tender-dual`
  (both defined in `New/trains/lbscr-c1.dat`) resolve to nothing and the two tenders display
  their raw `name=` values in game. Fix: delete the blank lines and re-walk the file by the
  procedure in [translations-and-text](translations-and-text.md). `[CODE New ex-15 @
  b42b8dc1c, 2026-12-22]`

The vehicle-cost duty-coherence validator reports zero failures; the sections outside its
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
