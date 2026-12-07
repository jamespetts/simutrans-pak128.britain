---
status: current
verified: New working tree 2026-12-07; applied pass 2026-12-07
---
# Way and forge cost status

**Covers**: the status of every ground-level `Obj=way` `cost` and `maintenance` value in
`New/ways/*.dat` and every `forge_cost_<waytype>` setting in `New/config/simuconf.tab`.

**Status: RE-DERIVED AND APPLIED (2026-12-07).** The model, the per-waytype forge, the
capital and maintenance tables, the applied values and the residuals are in
[way-cost-and-maintenance-pass-2026-12-07](way-cost-and-maintenance-pass-2026-12-07.md).
The method is in [way-cost-method](way-cost-method.md). The recurring-cost rule is
[maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md).

## Terms

- **Way cost** (`cost`): the capital cost of the way alone — the full permanent way on
  an existing formation. It is charged when the way is renewed.
- **Renewal**: replacing the way object on an existing formation. It charges the way
  cost.
- **Forge cost** (`forge_cost_<waytype>`): the cost of creating the formation, charged
  once when a way is built on ground that does not already carry a way.
- **Construction**: way cost + forge cost + land purchase + tree clearance. On virgin
  ground the engine charges way cost + forge; the measured whole construction of an
  object, less the forge, is therefore its way cost.
- **Formation**: the prepared ground — clearing, drainage, levelling, capping and
  fencing. Bulk earthworks are land alteration (the raise/lower land tool), not the
  forge.
- **`way_only_cost`**: the way-alone component of an elevated way whose `cost` includes
  the structure. It is not a renewal share and it is not the forge.

## What the earlier correction got right and wrong

The 2026-12-07 correction was right that the then-current values were not evidence. It
was wrong in two ways, both now corrected on the record.

1. **It took the renewal-versus-creation residual as the forge.** A new build and a
   renewal differ in the ballast and in the handling of new materials as well as in the
   formation, so the residual is an upper bound on the formation, not a measurement of
   it. The measured formation line items are the correct anchor.
2. **It relied on the London, Tilbury and Southend Railway.** The 1876-81 permanent-way
   renewal of £22,524 against a 79-route-mile system is about £89 per track km if the
   system was double track, roughly 13 per cent of the measured relay cost of the same
   date. It is a capitalised fragment of a relay that was otherwise charged to revenue,
   not a full renewal, and it cannot yield a formation.

It was also right about the field scope of `way_only_cost`, which stands.

## What was applied

- Every ground-level way `cost` and `maintenance`: 134 fields in 50 files.
- Seven `forge_cost_<waytype>` settings and the track parallel-way percentage, in
  `New/config/simuconf.tab`.
- The values, the arithmetic and the residuals: the pass record above.

## What remains unverified

- **Elevated ways**: 19 sections. Their `cost` is a structure calibration and their
  `way_only_cost` is still the legacy amount. The forge is not charged on them.
- **Pre-1830 track**: no measured installed cost for a wooden, plate or cast-iron way.
- **Slab track**: no measured cost for the TGV or Channel Tunnel way; the ballasted ORR
  anchor is used as an estimate.
- **Modern-track era mismatch**: the ORR anchor is 2021 and the objects are 1968-1992.
- **Concrete road** maintenance has no measured band.
- **Power-line** maintenance is 70 raw against its own evidence of about 110.

## Open questions

- Is a per-object `forge_cost=` field authorised for the 15.x cycle? It would remove the
  one-forge-per-waytype compromise.
- Which measured source gives a modern plain-line formation cost, a pre-1830 installed
  permanent-way cost and a slab-track cost?
