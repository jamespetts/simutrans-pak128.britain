---
status: draft
verified: New ex-15 working tree, 2026-12-01 (944 `max_running_cost` values written by
  `dat_pass.py`; the engine behaviour read at simutrans-extended 42524aebf0)
---
# Running-cost cap pass: a zero running cost takes a zero maximum

**Covers**: the target file [running-cost-cap-targets](running-cost-cap-targets.csv) and the
population audit [audit_zero_running_cost](audit_zero_running_cost.py). The rule is
`[USER-DIRECTION:2026-12-01]`: every vehicle section whose running cost is zero must carry a
maximum running cost of zero. The availability pass that exposed the defect is
[wear-residual-gradients](wear-residual-gradients.md).

## Terms

- **Running cost** (`runningcost`) is the per-kilometre charge at the start of a vehicle's overhaul
  cycle, in raw cost units per game kilometre. Fuel is charged separately.
- **Maximum running cost** (`max_running_cost`) is the per-kilometre charge at the end of that
  cycle. The engine charges a value between the two, on a smoothstep from
  `availability_decay_start_km` to whichever overhaul trigger the section carries
  (`vehicle_t::get_running_cost()`, `vehicle/vehicle.cc`).
- **Zero-cost section** is a vehicle section whose `runningcost` is 0 or absent. An absent field
  loads as 0.

## The defect

`max_running_cost` has a descriptor default of `0xFFFF`, which is 65,535 raw cost units a kilometre
(`descriptor/vehicle_desc.h`). A section that omits the field therefore ramps from its own rate to
65,535; a section whose own rate is 0 ramps from nothing to the highest rate in the pakset. The
pattern is systematic rather than accidental, because the zero-rate sections are exactly the ones
that carry no motive power or no interior: tenders, Garratt middle and rear units, unpowered
tram and rail vehicle halves, aircraft cargo variants and every ship hold. A steam locomotive at 21
raw a kilometre hauled a tender at 65,535 after 1,860 km; `GWR-Hall-Tender` had `runningcost=0`,
`max_distance_between_overhauls=1860` and no cap, while its engine `GWR-Hall` had `runningcost=21`
and `max_running_cost=27`.

## The population and the applied rule

| Folder | Zero-cost sections |
|---|---:|
| `boats` | 345 |
| `trains` | 294 |
| `air` | 230 |
| `bus` | 50 |
| `trams` | 36 |
| `narrowgauge` | 22 |
| `london-underground` | 4 |
| **Total** | **981** |

37 sections already carried `max_running_cost=0`: the 35 horses, which were capped when the
availability pass briefly gave them an overhaul distance, and 2 that already had it. The remaining
**944 sections took `max_running_cost=0`** across 563 `.dat` files. No section in the pakset had a
non-zero cap on a zero running cost, so every row is an insertion of a field that was absent, not a
value change.

The value needs no evidence band: it is the section's own base rate, and the engine selects its
no-increase branch whenever the cap does not exceed the base (`max_cost <= base_cost`). Each row
records the arithmetic, the section's overhaul triggers and the user direction. A section with no
overhaul trigger today also takes the cap, so that a trigger added later cannot reintroduce the
ramp.

## Application record

| Item | Value |
|---|---|
| Target rows | 944, all `max_running_cost` = 0 |
| `.dat` files changed | 563 |
| Grade | `DERIVED`, confidence `high` — the value is the base rate, not a measurement |
| Gate | `validate_evidence.py --require-differentiation`: 0 errors, 0 warnings |
| Dry run and write | `dat_pass.py --require-evidence`: 944 changed fields, no problems |
| Audit after | 0 zero-cost sections without a zero cap; 981 of 981 correct |
| Build | `New/mkpak.sh` to the debug pakset, 33 `.pak` files, 2026-12-01 |

## What the rule does not cover

Three sections carry a non-zero running cost and no cap, so they still ramp to 65,535:
`bus/livestock_driver.dat` `LivestockDrover` at 27 raw a kilometre, `bus/man_on_bicycle.dat`
`MailBike` at 3 and `bus/post-boy.dat` `post-boy` at 3. All three are human-powered classes with
`max_distance_between_overhauls=1051`. The 2026-12-01 direction covers zero-cost sections only, so
they are left for a decision. The candidate values are a cap equal to the base rate (no rise with
wear, which matches the animal and human-powered rule that the keep is a standing charge), or a
stated end-of-cycle rate.

The cap also does not make a zero-cost section a correctly costed one. **551 sections have both
`runningcost` and `fixed_cost` at 0**, so they cost nothing to keep at all: 287 of the 345 ship
sections (including the powered hulls), 223 of 2,003 train sections, 30 tram sections, 5
narrow-gauge, 4 London Underground and 2 road. For a carriage half or a tender that is expected,
because the cost is on the other half and on the locomotive. For a powered ship hull it is a gap:
`BlackwallFrigateHull` has `runningcost=0`, `fixed_cost=0` and `cost=67,189,657`, so the ship pays
only its purchase price. Whether a ship's keep should be a monthly standing charge, a per-kilometre
charge or both is a cost-coverage question for the vessel-cost work, not for this pass; the cap
records the value as it stands and removes the accidental ramp.

[audit_running_cost_cap](audit_running_cost_cap.py) lists every section with an overhaul trigger
and no cap, so the residue is always one command away.

## Open questions

1. **The three human-powered sections** above: cap at the base rate, or a stated end-of-cycle rate?
2. **The 551 sections with no running cost and no standing charge.** The largest block is 287 ship
   sections, powered hulls included. That is a vessel-cost question, not a cap question.
3. **Sections with a non-zero cap that is below the base rate.** The engine treats a cap at or
   below the base as no increase. A pass that sets an end-of-cycle rate must therefore exceed the
   base by at least one unit to have any effect; no such row exists today.
4. **The obsolescence multiplier.** `calc_running_cost()` multiplies both the base and the cap by
   the obsolescence factor, so both move together and the no-increase branch stays no-increase.

## Theory-of-mind audit

Performed. It found and corrected three faults: "zero-cost section" was used before it was defined,
including for the ship holds whose `runningcost` line is absent rather than 0; the section on what
the rule does not cover named the three human-powered sections without giving their base rates,
which are the whole point of the gap; and the paragraph on the 551 cost-free sections quoted the
count without saying which of them are expected (a carriage half) and which are a gap (a powered
ship hull).
