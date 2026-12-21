---
status: draft
verified: New working tree, 2026-12-21 (closed-end audit applied; test and in-game checks pass)
---
# Closed ends and the legacy `Constraint[...][0]=none` audit (2026-12-21)

**Covers**: every rail object whose front or rear face had a sole `none` partner list at the
start of the audit, why the legacy line `Constraint[Prev][0]=none` is not a multiple-working
marker, which closed ends were opened, and which were retained as genuine placement rules.
Terms used here are defined in [engine mechanics](engine-mechanics.md#terms) and in
[objects/coupling-constraints](../objects/coupling-constraints.md).

## The two meanings that were confused

In Simutrans-Extended, `Constraint[Prev][0]=none` does not mean "no multiple working". It
makes makeobj set the `unconnectable` placement flag on the front face, so no vehicle at all,
including a second locomotive of the same class, may stand ahead of the vehicle. The field
that controls whether coupled powered vehicles share one driver is `multiple_working_type`:
a vehicle with no value, or 0, pays its own driver under `convoi_t::get_staff_count()`.

The pakset had historically written `Constraint[Prev][0]=none` beside the comment "No multiple
working" on a group of locomotives. The 2026-12-21 correction for `SR-CC` removed it there (see
[follow-up 2026-12-21](follow-up-2026-12-21.md)); this audit covers every remaining sole `none`
face in the five rail folders.

## Method and counts

`inventory_rail.py` lists the partner lists of all 2,494 rail objects. Before this audit 74
front faces and 60 rear faces carried a sole `none` list; after it 54 front faces and 58 rear
faces do. Twenty-two faces changed on twenty-two objects: eighteen locomotive front faces and
four cab-end faces of the Class 370 and Class 373 fixed formations.

## Changes applied

### Bidirectional locomotives with no multiple working

The front face of each was closed by `Constraint[Prev][0]=none`. The line is removed, so the
front face is decided by its coupling categories (it requires `drawhook`) and the locomotive
may follow another compatible locomotive. None has a `multiple_working_type`, so a
double-header pays two drivers. `SR-CC` was corrected earlier in the same day and is included
in the group of fifteen.

- `BR-Class09`
- `BR-Class45-1`
- `BR-Class52`
- `BR-Class55`
- `BR-Class62`
- `BR-Class71`
- `BR-Class81`
- `BR-Class83`
- `BR-Class85`
- `BR-Class10800`
- `LNER-ClassEM2`
- `NER-ClassEE1`
- `NER-ClassEF1`
- `NER-ClassES1`
- `SR-CC`

### Bidirectional locomotives fitted for multiple working

The same closed front face prevented these locomotives from being the trailing member of any
multiple-working formation, including two locomotives of their own class. The line is removed
so the category-decided face controls coupling. Two locomotives of the same class share one
driver through their common `multiple_working_type`; a pair of different classes with
different codes pays its own drivers.

- `BR-Class69` (code 77)
- `BR-Class88` (code 68)
- `BR-Class93` (code 76)
- `BR-Class99` (code 75)

### Fixed formations with closed outer cab ends

The two bidirectional units whose outer cab ends were closed with `none` now name the unit's
own opposite cab first and keep `none` second, so a unit may stand at the end of a consist and
two units may couple end-to-end. The pattern follows the fixed-unit correction recorded in
[multiple-working](../staff-wages/multiple-working.md).

| Unit | Front face | Rear face |
|---|---|---|
| Class 370 APT | `BR-370FrontCab`: `Constraint[Prev][0]=BR-370RearCab`, `Constraint[Prev][1]=none` | `BR-370RearCab`: `Constraint[Next][0]=BR-370FrontCab`, `Constraint[Next][1]=none` |
| Class 373 Eurostar | `BR-373FrontCab`: `Constraint[Prev][0]=BR-373RearCab`, `Constraint[Prev][1]=none` | `BR-373RearCab`: `Constraint[Next][0]=BR-373FrontCab`, `Constraint[Next][1]=none` |

Both formations carry a multiple-working code on their powered or driving vehicles (Class 370
`multiple_working_type=53` on the two power cars; Class 373 `multiple_working_type=54` on both
cab cars), so their closed outer ends had prevented the multiple working that the codes were
intended to pay for. The Class 370 and Class 373 outer couplers are the categories recorded in
the classification (`scharfenberg` for the Class 370 front cab and `dellner` for the Class 373
front cab; the matching opposite cab provides the same category); the explicit partner list
decides the face.

## Retained closed ends

These were audited and left unchanged because the closed end is a genuine placement rule or
falls under the retained partner-list regime.

| Objects | Closed face | Why retained |
|---|---|---|
| `gwr-collett-autotrailer`, `gwr-hawksworth-autocoach`, `MR-push-pull-front` | `Constraint[Prev][0]=none` | Driving ends of push-pull and auto-train sets; the driving cab must be at the front of the train and the opposite end names the engines that work the set. |
| `gwr-collett-autotrailer-rear`, `gwr-hawksworth-autocoach-rear`, `MR-push-pull-rear`, `LBSCR-balloon-push-pull`, `LMS-push-pull-brake`, `met-bogie-push-pull-rear` | `Constraint[Next][0]=none` | The tail end of a push-pull or trailer set; the cooperative end lists the engines or cars ahead. |
| `lms-coronation-btk`, `LNER-Coronation-Observation`, `stagecoach-rail` | `Constraint[Next][0]=none` | Tail vehicles of a named formation or train. |
| `1890TubeStockLoco` | `Constraint[Prev][0]=none` | A single-locomotive tube formation whose rear list names only `1890TubeStockTrailer`; its two ends have different coupling categories (`tube_auto` front, `semi` rear), and no double-heading evidence was found. Open question below. |
| `BR-M-Class9000` (RMU9000) | `Constraint[Prev][0]=none` | Fictional maglev stock under the retained `off_gauge` partner-list rule; its front is lead-only and its rear list names only the RMU flat cars. No evidence of multiple working. Open question below. |
| 49 tram front faces and 49 tram rear faces (34 cars have both ends closed; 15 have a front-only closed end and 15 a rear-only closed end) | `Constraint[Prev][0]=none` and/or `Constraint[Next][0]=none` | Trams use one coarse `off_gauge` category and keep partner lists to keep different undertakings' couplers apart. The solitary cars and the fixed articulated sets have closed outer ends; the steam and horse tram engines are front-only with their trailers naming them. The existing multiple pairs (Metrolink T86/T68A and Midland Metro T69) already name their own opposite cab before `none`. |

## Verification

- `verify_pass.py`: problems `{}` on 2,494 objects and 2,494 classification rows.
- `test_coupling_design.py`: failures 0. The wider closed-end block checks all 18 remaining
  bidirectional locomotives couple to themselves and can stand at either end, checks
  `BR-370RearCab` couples to `BR-370FrontCab` and `BR-373RearCab` to `BR-373FrontCab`, and
  checks the three push-pull fronts remain front-only.
- `run_in_game_check.py`: `COUPLING-INGAME PASS` on the rebuilt pak and engine. It checks the
  same 18 locomotives and the two fixed-formation cab pairs through the engine's own
  predicates, and assembles double-headed Class 52 (two drivers) and Class 69 (one driver)
  pairs in a depot; the earlier `SR-CC` double-head check reports two drivers.
- Build: `sh mkpak.sh` completed and installed the pak in
  `simutrans/pak128.Britain-Ex`.

## Files changed

- `New/trains/sr-cc.dat` and eighteen locomotive `.dat` files: removed
  `Constraint[Prev][0]=none`.
- `New/trains/br-370.dat`, `New/trains/br-373.dat`: closed outer cab ends now name the own
  opposite cab before `none`.
- `New/ai/coupling/tools/test_coupling_design.py` and `in_game_check.nut`: wider audit checks.
- `New/ai/coupling/closed-end-audit-2026-12-21.md`, `New/ai/coupling.md`,
  `New/ai/coupling/follow-up-2026-12-21.md` and `New/ai/coupling/tools.md`: this record and
  its links.

## Open questions

- Whether `1890TubeStockLoco` and `BR-M-Class9000` should be double-headable with two drivers.
  Their existing rear lists admit only their own trailers or flat cars, and the coupling
  categories at their ends differ, so changing them needs a decision about the coupling
  assumption rather than a placement correction.
- Whether any modern fixed tram set should couple to another set for rescue working; the
  tram research found few service multiple-working permissions and treated the outer couplers
  as emergency rescue couplers where they exist.
