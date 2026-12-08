---
status: draft
verified: New working tree @ 2026-12-08; TyneFerry and SeineNetterDiesel documented particulars applied 2026-12-08
---
# Water data corrections for the post-engine session

**Covers**: the individual water-object data errors found by the water root-cause study
(`simutrans-extended-sources/ai/ex-15/water-physics-root-cause.md`), the fleet-wide gaps that must be
closed before a balance can be derived, and the order in which to correct them.

**Status 2026-12-04.** The definite corrections in section 1 are applied: `MVBalmoral` speed 32
km/h and reference mass 700 t; `PSComet` speed 9 km/h and 807 g/km; `SeineNetterSteam` speed 18
km/h and 4,886 g/km; `TSSKingEdward` power 2,610 kW and 66,357 g/km. The water hull coefficients
are in [water-resistance](water-resistance.md). The boundary cases in section 2, the speed
provenance audit and the mass-model questions in section 3 remain open.

The rule is the absolute rule in `AGENTS.md`: correct a measured value with a better measured or
published value and record the source. Do not change a value to make a check pass, and do not replace a
measured value with a derived one. Where the evidence is ambiguous, record an open question rather than
invent a figure.

## 1. Definite corrections

| Object | Field | Current | Correction | Basis | Source |
|---|---|---:|---:|---|---|
| `MVBalmoral` | `speed` | 35 km/h (18.9 kn) | 31.5 km/h (17 kn maximum; 12 kn service) | STATED | [National Historic Ships](https://www.nationalhistoricships.org.uk/register/128/balmoral), [The Balmoral specification](https://www.thebalmoral.org.uk/specification/) |
| `MVBalmoral` | `power` | 700 kW | 1,180 kW (2003 machinery) | STATED for the 2003 machinery; the 1949 rating is unresolved | [MAIB report](https://assets.publishing.service.gov.uk/media/547c70ab40f0b602440000bf/Balmoral.pdf) |
| `MVBalmoral` | `fuel_ref_weight` | 900 t | about 700 t | DERIVED, block coefficient 0.55 to 0.60 on 58.27 × 9.76 × 2.02 m, 78 t deadweight | dimensions above |
| `PSComet` | `speed` | 15 km/h (8.1 kn) | 9.3 km/h (5 kn) | STATED "about five knots"; one account gives almost 7 kn after the paddle change | [PS Comet](https://en.wikipedia.org/wiki/PS_Comet), [Grace's Guide](https://www.gracesguide.co.uk/PS_Comet) |
| `SeineNetterSteam` | `speed` | 25 km/h (13.5 kn) | 17 to 18.5 km/h (9 to 10 kn) | INFERRED from the type; no primary source found | `water-physics-root-cause.md` section 6.4 |
| `TSSKingEdward` | `power` | 1,827 kW (2,450 ihp) | 2,610 kW (3,500 ihp) | STATED | [TS King Edward](https://en.wikipedia.org/wiki/TS_King_Edward) |

The `MVBalmoral` power row needs a decision before it is written. The object serves 1949 to 1968, and
the 1,180 kW is the 2003 machinery. If the object is the 1949 ship, the 1949 rating must be used; if the
object is a 2003 refit, the service dates must move. Do not pair the 2003 power with a 1949 date and do
not pair the 1949 date with the 18.9 kn speed. The original Newbury Sirron rating is an open question.

`TSSKingEdward` also needs its fuel re-derived: the re-audit derived the burn from 2,450 ihp, so the
2,610 kW correction raises the burn by 30 per cent. The speed 38 km/h is 20.5 kn, which matches the
documented trial speed 20.48 kn, so it stays.

## 2. Boundary cases that need one more datum

These are not definite errors. The model passes them at the favourable assumption and fails them at the
nominal one, or the verdict depends on an estimated length.

| Object | What decides it | Needed |
|---|---|---|
| `PSWaverley2` | the ihp/nhp ratio of the compound diagonal engine (the re-audit assumes 3 to 4, the model suggests about 6) and the wetted surface | an indicator diagram or a lines plan |
| `RMSColumba` | the same two quantities | an indicator diagram or a lines plan |
| `ClydeSteamer` | the waterline length, now an estimate | documented length |
| `TSSQueenMary`, `PSPremier`, `PSIndustry` | the length estimate and the boundary | documented length or a measured trial |

`TyneFerry` (`22.86 m x 5.52 m`, `11.0 knots` -> `20 km/h`, `tynebuiltships.co.uk`) and
`SeineNetterDiesel` (`19.81 m x 5.67 m`, `20 km/h` hull speed, National Historic Ships #1603)
hold documented particulars in [issue179-physics-corrections-2026-12-08.csv](issue179-physics-corrections-2026-12-08.csv).

Do not change these objects' speed or power until the missing datum is found. A change made to move
them off the boundary would be a fabricated value.

## 3. Fleet-wide gaps

1. **`speed` has no provenance record anywhere in the pakset.** The water re-audit audited `power` and
   did not audit `speed`, which is the decisive datum for all three definite failures. Every water
   object needs a documented maximum speed and a source. The three failures were caused by a speed
   error of 11 to 62 per cent, and `C ∝ speed³` made the Admiralty screen read them as power errors.
2. **No waterline length.** The pakset `length` is a graphics and depot footprint, not a physical
   length. Every fuelled displacement hull needs a waterline length, or a documented estimate, for the
   hull-speed check and any wave term.
3. **The movement mass is not the displacement.** 37 of the 123 fuelled objects have a live mass below
   0.8 of `fuel_ref_weight`; the worst are `HandysizeCars` 0.10, `BantamPusher` and `SteamBargeTug`
   0.17, `HSS-1500` 0.18 and `ClanLineSteamer` 0.38. 117 water objects have `weight=0`; all are holds,
   so they contribute payload but no structural mass. The correction is a data-model pass: `weight` is
   light displacement, payload is deadweight, and a hold needs a structural mass or the consist mass
   must include the towed displacement.
4. **The 34 sail and bio objects carry a `power` stand-in.** These are model parameters, not installed
   power: the Blackwall frigate 1,450 kW, the East Indiaman 1,270 kW, the windjammer 1,200 kW, the
   clipper 800 kW, `BoatHorsesFly` 46 kW. Do not present them as measured power. Exclude them from the
   installed-power test and validate them against the design speed and hull resistance with a nominal
   force. No wind model is needed: a sailing hull can share the same constant-force abstraction as a
   horse boat or a paddle steamer. The nominal force is a model parameter; the design speed is the real
   cap.
5. **The six petrol hovercraft are on `fuel_model=3`.** The root-cause study finds the cruise exponent
   of an air-cushion vehicle is the displacement law (law 2, `V²`), not the non-displacement law (law 3,
   `V`); the three diesel hovercraft are on law 2. Set the six petrol craft to law 2, or add a
   hovercraft law once the engine defines one. This is a fuel-model correction, not a speed or power
   correction.
6. **The re-audit's power rule is inconsistent.** It corrected the Brunel ships to documented figures
   but left `TSSKingEdward` 30 per cent low. State the rule for when the pakset power is authoritative
   before the next pass, so the same object is not treated two ways.

## 4. Status and order

- The `speed` and `power` corrections above are independent of the engine work and can be prepared now.
- The `fuel_ref_weight`, waterline length, movement mass and water resistance values depend on the
  engine's mass and force model; apply them after the engine work defines those inputs.
- The balance derivation is after both. Correct the data first, then derive; do not use the derivation
  to choose the data.
- The census and the per-object calculations are in
  `simutrans-extended-sources/ai/temp/water-root-cause/`. Copy the relevant CSVs into `New/ai/fuel/`
  before the scratch area is cleared, or record their contents here, because the scratch is
  disposable.

## 5. Sources

All external sources are cited in `water-physics-root-cause.md` sections 6.2 to 6.6 and repeated in the
table above. The pakset values were read from the checked-out working tree on 2026-12-05; the `.dat`
line numbers are in the study.
