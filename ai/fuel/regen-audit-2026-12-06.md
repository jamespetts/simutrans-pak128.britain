---
status: draft
verified: New working tree (uncommitted) @ 2026-12-06, after the corrections below were
  applied and the engine load test passed (`MAP-GEN: PASS`, `Simutrans-Extended-debug.exe`)
---
# Regenerative-braking audit: 2026-12-06

**Covers**: the `regen_braking_percent` field of every vehicle in `New/trains/`,
`New/trams/`, `New/london-underground/`, `New/maglev/` and `New/bus/` (the live folders in
the [Makefile](../../Makefile)); the research file
[regen-research-2026-12-06.csv](regen-research-2026-12-06.csv); the applied target file
[regen-targets-2026-12-06.csv](regen-targets-2026-12-06.csv); and the auxiliary-fuel coverage
check that ran alongside.

## 1. Field and rule

`regen_braking_percent` (integer 0 to 100, default 0 if the key is absent, one value per
traction mode in `engine_type` order) is the share of the vehicle's braking work the engine
credits back — returned to the overhead line or third rail, or stored on board — so that the
fuel charged on a braking step is reduced by that share. It is defined in
[fuel-consumption](fuel-consumption.md) and charged by the engine's fuel model described in
[engine-one-force-handoff](engine-one-force-handoff.md). **Regenerative braking** means
braking in which the traction motors act as generators and the energy leaves the vehicle
usefully; **rheostatic braking** means the motors generate but the energy is burnt in onboard
resistor grids. A vehicle with both counts as regenerative.

The governing rule ([consumption-recalibration](consumption-recalibration.md) section 3.10):
`35` on post-1990 electric stock documented as regenerative, `0` on everything else, including
all resistor-controlled stock. `35` is the pakset's convention value for "regenerative fitted";
it is not a per-class measurement of the recovered share. The audit found the 2026-12-03 pass
had applied `35` to every post-1990 powered electric class without the class-by-class
documentation check the rule requires, had omitted the battery bus the rule named, and had left
the maglev fleet and the Class 93 battery mode at `0` although the vehicles' technology is
documented as regenerative.

## 2. Conventions this audit states and verified in the data

- The value goes on **powered modes only**: a block whose `power` is absent or 0 (trailers,
  unpowered driving cars) carries `0`, because it has no traction motors to regenerate. This
  was verified tree-wide: no block carries `35` on a mode without power.
- Multi-mode objects carry a comma-separated array in `engine_type` order, e.g. the bi-mode
  `BR-800MiddlePower` carries `engine_type=electric, diesel` and
  `regen_braking_percent=35,0`: the electric mode regenerates, the diesel mode cannot.
  Such arrays are the correct form, not a defect.
- Every vehicle block carries the key explicitly with the comment `regen: 35 where
  regenerative, else 0`; omission would mean the same `0` default.

## 3. Corrections applied (36 rows, 18 files)

Upward, to `35`:

| Objects | Evidence |
|---|---|
| All 22 powered vehicles in `New/maglev/` (`RMU9000`, `RMU_Aerocab`, `RMU_Boxcars`, `RMU_Flatcars`, `Ultra450`, `Ultra520`, `Ultra520DD`, `UltraMail`) | The pakset maglevs are Transrapid-technology vehicles (the same technology basis as their auxiliary load in [auxiliary-rates-land](auxiliary-rates-land.md) section 8). The Transrapid International technical sheet states the long-stator linear motor is used for both propulsion and braking and the braking energy can be fed back into the public network (https://www.ncl.ac.uk/media/wwwnclacuk/pressoffice/files/pressreleaseslegacy/TRI_Flug_Hoehe_e_5_021.pdf). |
| `bus/optare-solo-ev.dat` (battery bus, 2009) | Optare's own page: the batteries "receive additional charging through the use of regenerative braking" (https://www.optare.com/news/general/optare-showcases-its-leading-edge-ev-technology-at-coach-bus-live/). The rule already named battery buses; this was an application miss. |
| `trains/br-cl93.dat` battery mode (`35,0,0` → `35,35,0`) | The field quantity covers energy returned to a battery; the object's electric mode carries 35 and its battery mode recovers braking energy into its onboard storage by the same traction chain. |

Downward, to `0` (regenerative braking not documented for the class, or the class is
documented rheostatic-only):

| Object blocks | Evidence |
|---|---|
| `trains/br-365.dat` `BR-365Front`, `BR-365Rear` | Wikipedia design section: "Dynamic (rheostatic) braking on the two Driving Motor coaches was available in addition to disc brakes" (https://en.wikipedia.org/wiki/British_Rail_Class_365). |
| `trains/br-373.dat` `BR-373FrontCab`, `BR-373RearCab` | SREmG technical history: "At higher speeds the powered wheels use rheostatic braking" (https://sremg.org.uk/emu/class373.shtml); the RAIL21 type sheet states the dynamic brake is of the rheostatic type, 1,684 kW per motor bogie. One general project page claiming a regenerative mode is outvoted by two technical sources. |
| `trains/br-320.dat` `BR-320(pantograph)` | Infobox braking "Electro-pneumatic (disc)"; sister Class 321 as built disc and rheostatic only. |
| `trains/br-325.dat` `BR-325Power` | Infobox braking "Electro-pneumatic (disc)"; derived from the Class 319, itself not documented regenerative. |
| `trains/br-332.dat` `BR-332(front)`, `BR-332(rear)` | No braking-type statement in the located sources. |
| `trains/br-456.dat` `BR-456-DMSO` | Infobox braking "Air (Westcode)"; no electrical brake documented. |
| `trams/blackpool-millenium.dat` | Rebuilt Balloon cars: "Westinghouse air wheel, rheostatic 8 notches, hand-wheel" (enthusiast references; quality noted in the target row). |
| `trams/net-bombardier-incentro.dat` front and rear | "Braking: Dynamic, friction and magnetic" with the dynamic type unidentified. |

Every row carries its full provenance in
[regen-targets-2026-12-06.csv](regen-targets-2026-12-06.csv) (`status=applied`), and the
74-class research table, including the classes confirmed consistent at `35` and the pre-1990
review, is in [regen-research-2026-12-06.csv](regen-research-2026-12-06.csv). Scripts:
[audit_aux_regen.py](audit_aux_regen.py) (tree-vs-target audit) and
[make_regen_targets.py](make_regen_targets.py) (target generator).

## 4. Findings confirmed without change

- **Auxiliary fuel is complete.** All 1,543 live land rows and all 353 water and air rows of
  the target files [auxiliary-rates-land-targets.csv](auxiliary-rates-land-targets.csv) and
  [auxiliary-rates-water-air-targets.csv](auxiliary-rates-water-air-targets.csv) are present
  in the `.dat` files with no value mismatch. Objects with no rate: `power = 0` blocks, and
  the 36 `bio` and the `sail` water objects (no fuelled mode; fodder is charged through
  `fixed_cost` and wind costs nothing) — the exclusions
  [auxiliary-rates-land](auxiliary-rates-land.md) section 8 documents.
- **The pre-1990 boundary holds.** No pre-1990 British main-line electric locomotive or unit
  in the pakset is documented with regenerative braking (Classes 86, 87, 90, 91, 94-group,
  313, 317, 318, 319, 321: rheostatic as built or silent); deep-tube stock pre-1973 is
  documented rheostatic. The earliest documented classes are the Networkers (Class 465, 1991,
  "rheostatic or regenerative"), Class 323 (1994, regenerative primary) and Class 92 (1993,
  both modes). No value was extended before 1990.
- **Documented regenerative and kept at 35** (sample of the full CSV): Classes 323, 331, 333,
  334, 345, 350, 357 (retrofit certified 2006-07), 360, 374, 375, 376, 378, 379, 380, 385,
  387, 390, 397, 444, 450, 458, 460, 465, 700, 701, 710, 717, 720, 800, 801, 88, 92, 99; LU
  1992, 1995 and 2009 Stock and S Stock; DLR B92 and B07 (TfL FOI stock sheets); Sheffield
  Supertram M1000, Class 399 Citylink, Manchester T-68, Midland Metro T69, Croydon Flexity
  Swift, Blackpool Flexity 2, Edinburgh and West Midlands Urbos 3.
- **Platform-evidence retentions**: Classes 707 (Desiro City family, whose Class 700 is
  documented regenerative by the franchise specification) and 730 (Aventra family, whose
  Class 710 TfL stock sheet states regenerating capability) stay at 35 with the platform basis
  stated in their rows; no class-level statement was located for either.

## 5. Open questions

- **Class 395 modelled era.** HS1's 2022/23 Asset Management Statement records regenerative
  braking enabled fleet-wide from October 2022 (about 10 per cent fleet energy reduction);
  as built, the brake choppers dissipated. The file keeps `35` on its one powered vehicle;
  whether the object models the as-built or the enabled state is an owner decision.
- **Wright Electrocity** (`bus/wright-electrocity.dat`, 2002 diesel-electric series hybrid):
  its regenerative braking is documented (https://trid.trb.org/view/735027) but no published
  share of braking energy recovered was found, and the rule covers electric and battery
  vehicles, not diesel hybrids. Left at `0`; a measured recovery share would justify a value.
- **Does the engine apply `regen_braking_percent` to road-waytype vehicles?** The field is
  defined per mode; the road application was not tested. The Optare Solo EV row is
  nonetheless the correct measurement.
- **Class 720 power split**: the real driving motors are powered but `BR-720Front` models no
  power, so it carries `0` under the powered-mode convention. The power split of that vehicle
  belongs to the fleet physical register, not to this field.
- **Class 373**: an OEM statement of a regenerative mode would reverse the downward change;
  the two rheostatic sources are a preservation technical history and a type sheet.
