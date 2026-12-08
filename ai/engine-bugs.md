---
status: draft
verified: simutrans-extended ex-15 working tree, 2026-12-08 (vehicle_desc.h, convoy.cc and
  physics_probe.cc read 2026-12-08)
---
# Engine bugs

**Covers**: open defects and decisions in the Simutrans-Extended engine, repository
`jamespetts/simutrans-extended`, that block pakset work. Fixed engine defects are removed from this
doc; their fix history is in the engine repository's `FIX:` commit messages and its `ai/` knowledge
base.

Pakset defects live in [known-bugs](known-bugs.md).

## Notes

- Read this before investigating a discrepancy between a cost or distance the engine reports
  and the value the `.dat` or `config/` file implies.
- The engine repository is a separate workspace. Do not edit it from this one.
- Each entry gives the function, the exact code as found, the intended behaviour, the history,
  the effect measured against the pakset's own settings, and a test that distinguishes the two
  behaviours. That is enough for an agent with no other context to act on.

## 1. Vehicle upgrade price follows the maintenance index, not the purchase index

Decision needed, not a confirmed defect. Recorded here because it changes what the
`vehicle purchase` and `vehicle maintenance` series in `config/prices.tab` control.

- `vehicle_desc_t::get_upgrade_price()` applies the `vehicle maintenance` price type.
  `vehicle_desc_t::get_value()` and `get_base_price()` apply `vehicle purchase`; `running_cost`,
  `max_running_cost`, `fixed_cost` and `upgrade_price` all apply `vehicle maintenance`.
  `[CODE simutrans-extended ex-15 @ 9fdefa153]`
- An upgrade is capital expenditure, so indexing it by maintenance is unexpected. The likely
  reason it is deliberate is that the same field also prices overhauls:
  `vehicle_t::` overhaul handling takes the cost from `get_upgrade_price()` when an upgrade is
  involved, and an overhaul is maintenance. Splitting the two uses would need a separate field.
  `[CODE simutrans-extended ex-15 @ 9fdefa153]`
- Consequence for balancing: any change to the relative level of the two series moves upgrade
  and overhaul costs with maintenance, not with purchase. Do not "correct" this without deciding
  what should index an overhaul.

## 2. Debug ASan build crashes in static initialisation (blocks the pakset load test)

Confirmed defect. Recorded 2026-12-02 when running the pakset's documented `-generate_map`
smoke test after installing the Class 69, Class 93 and Class 99 locomotives.

- Crash site: `settings_t::settings_t` (`dataobj/settings.cc:40`) during the dynamic
  initialiser for `env_t::default_settings` (`dataobj/environment.cc:101`), through
  `piecewise_linear_tpl<unsigned char, unsigned short, unsigned int>`'s constructor
  (`tpl/piecewise_linear_tpl.h:75`) into `vector_tpl`'s constructor (`tpl/vector_tpl.h:31`).
  `[CODE simutrans-extended ex-15 working tree, 2026-12-02]`
- As found: AddressSanitizer `global-buffer-overflow`, WRITE of size 8, located 8 bytes after
  the global `env_t::reverse_base_offsets` (`dataobj/settings.cc:35`, size 24). The binary is
  `Simutrans-Extended-debug.exe` built 2026-12-02 14:17 from the working tree, so the build is
  not stale. The crash happens at static initialisation, before any pakset file is read: it
  reproduces with any pakset or none, and is not data-triggered.
- Effect on the pakset: the documented smoke test
  (`-objects pak128.Britain-Ex -generate_map -map_size 64,64 -log -nomidi -nosound`, see
  [build-and-toolchain](build-and-toolchain.md)) cannot run on the ASan debug build. The same
  test on `Simutrans-Extended-ex-15-sdl3.exe` (built 2026-12-01 23:48) reports
  `MAP-GEN: PASS size=64x64`, so the pakset itself loads.
- Test that distinguishes the behaviours: run the debug exe with any working directory and no
  `-objects`; a correct build initialises settings and proceeds to argument parsing, the
  defective one dies with the ASan report above.

## 3. The full-power branch is taken while a consist brakes (closed 2026-12-03)

**Closed 2026-12-03 by the work-based charge.** The replacement charge in
`simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md` was implemented in commit
`95dcd9caa5`. A step in which `convoy_t::calc_move` sets its `is_braking` flag, and any step whose
`dW` is zero or negative, now charges no traction fuel for any vehicle; the auxiliary term
continues. The defect below is kept as the historical record of why the charge was replaced.

Confirmed defect. Recorded 2026-12-03 while auditing the fuel charge across every sector.

- `convoi_t::calc_acceleration` sets the member `convoi_t::akt_speed_soll` to the lower of the
  schedule speed, `convoi_t::get_min_top_speed()` and `convoi_t::max_signal_speed`, and passes it
  by value into `convoy_t::calc_move`. When the consist reaches its braking point, `calc_move`
  lowers only its local variable `vsoll`, sets its local `is_braking` flag, and reduces
  `akt_speed`. The member `akt_speed_soll` is unchanged, and `adverse.max_speed` still holds the
  current way's limit.
- `convoi_t::sync_step` then calls `vehicle_base_t::do_drive`, which calls
  `vehicle_t::update_bookkeeping` and so `vehicle_t::consume_fuel` and
  `vehicle_t::calc_fuel_consumption`. Because `akt_speed` is below
  `convoy_t::calc_effective_target_speed(akt_speed_soll)`, the first branch of the full-power test
  is true for the whole braking phase, so every vehicle is charged at the maximum-output rate down
  to the internal speed threshold of 30 in `vehicle_t::consume_fuel`.
- Effect: a stopping service pays maximum-output fuel while decelerating. The size of the
  overcharge depends on how long the consist brakes, so it is largest on stop-start services and
  on vehicles with low braking force.
- `[CODE simutrans-extended ex-15 working tree, 2026-12-03]`
- Not detected by the native fixture in `New/ai/fuel/calibration_probe.h`, because that fixture
  assigns `convoy->akt_speed_soll = kmh_to_speed(stopping ? 0 : speed_limit_kmh)` in its own
  movement loop, which suppresses the branch.
- Test that distinguishes the behaviours: hold a consist at line speed with a stop ahead, compare
  the fuel booked over the braking phase with the fuel booked over an equal distance at constant
  speed, and compare both with the change in kinetic energy. A correct charge books no traction
  fuel while braking.
- The replacement charge that removes this branch is specified in the engine repository at
  `simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md`.

## 4. Fuel specific consumption and movement gear use independent transmission assumptions

Confirmed data-model gap, recorded 2026-12-04 from the bimode forensic audit. It is not an
arithmetic error in the charge; it is the absence of one transmission quantity shared by
movement and fuel.

- Movement: `vehicle_desc_t::loaded` builds `g_power = power × gear × power_output_ratio / GEAR_FACTOR`
  and `g_force = tractive_effort × gear × force_output_ratio / GEAR_FACTOR`. The consist
  movement force and `fuel_step.work` use that effective power. `[CODE ex-15 working tree]`
- Fuel: `vehicle_t::calc_fuel_consumption` charges `fuel_per_kwh × positive work` where
  `fuel_step.work` is the work at the rail. `fuel_per_kwh` is defined per wheel/rail kWh. The
  pakset's 2026-12-03 derivation used `BSFC / density / transmission` with transmission 0.85
  for diesel-electric. `[CODE New working tree, 2026-12-03]`
- The engine does not know that the `fuel_per_kwh` derivation used a different transmission
  from `gear`. A pakset can write `gear=50` and `fuel_per_kwh=282`: the movement uses 50 per
  cent of the declared engine power, while the fuel figure assumes 85 per cent transmission.
  The charge is then internally consistent with `282 × rail work`, but the fuel per shaft kWh
  is wrong by the ratio 85/50.
- The engine note's single-source rule requires one owner for the transmission. The present
  field set has two: `gear` for movement and the implicit transmission inside
  `fuel_per_kwh` for fuel. The engine has no `transmission_efficiency` field that both read.
- Required decision: `[USER-DIRECTION:2026-12-04]` define `fuel_per_kwh` at the **engine or
  motor output** boundary, not the rail boundary. The engine converts the rail work to output
  work by dividing by the same `gear`/output ratio that the movement uses, then multiplies by
  the specific consumption. `gear` becomes the single transmission quantity shared by
  movement and fuel. The pakset fuel values are converted to the engine/motor boundary: the
  diesel 282 mL per rail kWh becomes 239.5 mL per engine kWh at 200 g/kWh and 0.835 kg/L,
  and the electric 1,316 Wh per rail kWh becomes the motor-boundary figure after removing the
  same transmission.
- This decision exposes the 50 per cent question rather than hiding it. If `gear=50` is the
  transmission, the engine will charge 239.5 / 0.50 = 479 mL per rail kWh, not 282. If the
  in-game acceleration proves that 50 per cent is the effective rail-power calibration, then
  the 50 per cent is a continuous-rating factor, not the transmission; it must be separated
  from the transmission field, and the real transmission (about 85 per cent) used for the
  fuel conversion. The two quantities cannot share one number unless they are the same
  physical quantity.
- Test that distinguishes the behaviours: a diesel locomotive with a known engine BSFC and a
  known rail power; measure the in-game acceleration to derive the movement transmission and
  the in-game fuel to derive the fuel transmission. If they differ, the gap is proved. The
  pakset protocol is `New/ai/verification-protocol.md` section 4.2.
- Engine specification: `simutrans-extended-sources/ai/ex-15/fuel-kwh-boundary.md`.

## 5. Smoke follows the convoy's traction mode, not the vehicle's, so a bi-mode's diesel smoke is reported in electric mode

Reported defect, recorded 2026-12-06. The code below is what was read in the working tree; the
reported symptom is not yet reproduced, so the entry separates the two.

- `vehicle_t::make_smoke()` (`vehicle/vehicle.cc:2362`) returns early when
  `cnv->is_using_electric_power()`, and otherwise emits `desc->get_smoke()` when the vehicle's
  `smoke` flag is set and either it is below seven-eighths of the convoy maximum speed with more
  than four route entries left, or `desc->get_engine_type() == vehicle_desc_t::steam`.
  `[CODE simutrans-extended ex-15 working tree, 2026-12-06]`
- `convoi_t::is_using_electric_power()` (`simconvoi.h:929`) is
  `traction_mode == vehicle_desc_t::electric`. `traction_mode` is one convoy-level value, chosen by
  `convoi_t::select_traction_mode_for_way()` (`simconvoi.cc:4149`). `[CODE]`
- `smoke` (`vehicle/vehicle.h:500`) and `vehicle_desc_t::get_smoke()`
  (`descriptor/vehicle_desc.h:565`, the child at index 3) are descriptor-level: one smoke sprite
  for the whole vehicle, with no traction-mode dimension. A bi-mode descriptor that carries
  `smoke=Diesel-light` cannot say "diesel mode only". `[CODE]`
- What the code implies: smoke is governed by the **convoy's** mode. In a convoy whose mode is
  diesel, every vehicle with a smoke sprite emits it, including a car whose own engine is not
  driving. In a convoy whose mode is electric, no vehicle emits smoke, even one whose diesel engine
  is running for auxiliary power. Neither follows the individual vehicle's state.
- Reported symptom (user, 2026-12-06): the Class 88's diesel smoke appears while the locomotive is
  running in electric mode. The code reading above does not explain that on an electrified way,
  because `select_traction_mode_for_way()` should set the convoy mode to electric; the first task is
  to reproduce it with `convoi_t::traction_mode` logged, on an electrified line, at low speed, with
  the consist empty and loaded, and with a mixed consist containing a diesel vehicle.
- Affected pakset objects: the multi-mode descriptors that carry `smoke=Diesel-light`:
  `trains/br-cl88.dat` (2 modes), `trains/br-cl93.dat` (3), `trains/br-cl99.dat` (2) and the six
  `electric, diesel` sections of `trains/br-800.dat`. No `br-801` section carries smoke.
- Intended behaviour: smoke should follow the vehicle's own active traction mode and the diesel
  engine's running state; a vehicle on electric traction alone emits no smoke. The clean fix is a
  per-mode smoke field, or a descriptor flag for "smoke only in modes whose engine type is diesel".
- Test that distinguishes the behaviours: a bi-mode locomotive alone on an electrified line in
  electric mode, observed below the speed threshold; and the same locomotive on a non-electrified
  line. A correct engine emits smoke only in the second case.
- Effect on the pakset: cosmetic. The smoke sprite is wrong; no cost, mass or performance value is
  affected.

## 6. Ways laid on bridges do not charge their own maintenance

Planned engine change, recorded 2026-12-07 under `[USER-DIRECTION:2026-12-07]`.

- Code path: `bridge_builder_t::build_bridge()` (`bauer/brueckenbauer.cc:1020`) calls
  `weg->stop_charging_own_maintenance()`, and `bruecke_t::finish_rd()` (`obj/bruecke.cc:264-268`)
  leaves the way's own maintenance suppressed so only `bridge_desc_t::get_maintenance_milli()` is
  booked on non-power bridge tiles. By contrast, a way laid on a pier (`pier_t`) or inside a
  tunnel (`tunnel_t`) continues to book its own maintenance alongside the structure.
  `[CODE simutrans-extended ex-15 working tree, 2026-12-07]`
- Intended behaviour: ways laid on bridges should charge full way maintenance in the normal way,
  matching piers and tunnels, while the bridge object charges structure upkeep alone.
- Effect on the pakset: all 32 live non-power bridges in `New/ways/*.dat` carry structure-only
  `maintenance` unified with deck-carrying piers (`New/ai/cost-balancing/bridges-targets-2026-12-07.csv`).
  Until the engine removes `stop_charging_own_maintenance()` on bridge tiles, bridge tiles
  undercharge maintenance by the amount of the way laid on top of them (most visibly on
  `Concrete_Maglev_Bridge` and motorway bridges).
- Test that distinguishes the behaviours: build one tile of `ConcreteViaductRoad` carrying
  `motorway`, read monthly infrastructure maintenance before and after; a fixed engine increases
  monthly maintenance by `ConcreteViaductRoad` plus `motorway`, rather than `ConcreteViaductRoad`
  alone.

## 7. `vehicle_desc_t::get_air_resistance()` replaces explicit `0` with `get_air_default(wtyp)`

Confirmed defect, recorded 2026-12-08 during the Issue #179 forensic audit.

- Code path: `vehicle_desc_t::get_air_resistance()` (`descriptor/vehicle_desc.h:1434-1442`) returns
  `air_resistance.is_zero() ? get_air_default(wtyp) * float32e8_t::centi : air_resistance`.
  `get_air_default(water_wt)` is `2500` (`25.0 N/(m/s)^2`). `[CODE simutrans-extended ex-15 working tree, 2026-12-08]`
- Why the guard is obsolete: the comment states that a zero value would divide by zero in the cubic
  solver in `convoy_t::calc_max_physical_speed()`. Commit `9ddb84f71d` replaced the cubic solver
  with a binary search over the resistance law that handles zero quadratic drag without dividing by
  `air_resistance`.
- Effect on the pakset: a separate cargo hold module (`New/boats/holds/*` or `*AddMail`) or a
  zero-length internal compartment (`mail-boot`, `railway-mail-locker`, `Garrett-*-middle`) cannot
  declare `air_resistance=0`. On `water_wt`, every hold attached to a displacement hull (`has_water_resistance == true`
  in `convoy.cc:221`) receives `25.0 N/(m/s)^2` per hold in `cf_all`. As a pakset workaround, all
  134 water hold modules and 5 zero-length land modules carry `air_resistance=1` (`0.01 N/(m/s)^2`),
  the smallest positive `uint16` value.
- Intended behaviour: distinguish omitted `air_resistance` (apply `get_air_default(wtyp)` in the
  reader/writer) from an explicit `air_resistance=0` (keep `0.0` at runtime), or allow `0` on
  unpowered cargo hold sections without substituting the waytype default.
- Test that distinguishes the behaviours: couple `ClipperHull` with three holds declaring
  `air_resistance=0`; a fixed engine computes `cf` equal to `ClipperHull` alone, whereas the current
  engine adds `75.0 N/(m/s)^2`.

## 8. `adverse_summary_t::add_vehicle()` scales displacement `water_resistance` by hull mass alone, excluding coupled hold cargo

Confirmed defect, recorded 2026-12-08 during the Issue #179 forensic audit.

- Code path: `adverse_summary_t::add_vehicle(const vehicle_t &v)` (`convoy.cc:116-119`) calls
  `active_drag_coefficient(*v.get_desc(), v.get_total_weight())` per vehicle. For
  `fuel_model_displacement_hull`, `active_drag_coefficient()` (`convoy.cc:81-95`) scales
  `water_resistance` by `(mass_kg / fuel_ref_weight_kg)^(2/3)` using only the hull object's own
  `v.get_total_weight()`. `[CODE simutrans-extended ex-15 working tree, 2026-12-08]`
- Effect on the pakset: for any ship that carries cargo in separate `New/boats/holds/*` objects
  (`BlackwallFrigateHull`, `BrigHull`, `ClipperHull`, `EastIndiamanHull`, `SchoonerHull`,
  `WindjammerHull`, `ClydeCargoSteamerHull`, `ChannelPaddleSteamerHull`, `BTCLordWarden`,
  `SealinkHorsa`, `TTEuropeanFreight`, `POPride`, `POSpirit`, `POSuperEuropean*`), cargo loaded into
  the holds leaves the hull object's own `v.get_total_weight()` unchanged, so displacement drag and
  work-based fuel consumption stay at the bare-hull displacement regardless of cargo weight.
- Intended behaviour: scale a displacement hull's `water_resistance` by the consist's total
  displacement (`mass_sum`, combining the hull and its internal hold modules) divided by
  `fuel_ref_weight_kg`.
- Test that distinguishes the behaviours: compare `adverse_summary_t::cf` for `SealinkHorsa` coupled
  to empty holds versus fully loaded holds; a fixed engine increases `cf` by
  `(m_loaded / m_empty)^(2/3)`, whereas the current engine reports identical `cf`.

## 9. `physics_probe.cc` overflows `char note[320]` on non-displacement `water-hovercraft` scenarios in MSVC debug/profile builds

Confirmed defect, recorded 2026-12-08 while running `-physics_probe` on
`Simutrans-Extended-debug-optimised.exe` and `Simutrans-Extended-Profile.exe`.

- Code path: `run_scenario()` (`physics_probe.cc:1383-1389`) declares `char note[320];` and calls
  `snprintf(note, sizeof(note), "coded %.1f km/h, model max %.1f km/h, model/coded %.3f. %s", ...)`
  with a 271-character fallback string when `physical_hull == false` (`water-hovercraft/loaded/accelerating/0`).
  The formatted output is 328 bytes plus NUL (`329 > 320`). `[CODE simutrans-extended ex-15 working tree, 2026-12-08]`
- Effect on the pakset: MSVC debug and profile builds map `snprintf` to `sprintf_s` and abort with
  `Unhandled exception 0x80000003` at scenario 100 of 132 (`water-hovercraft/loaded/accelerating/0`),
  preventing the final 33 scenarios (`water-hovercraft/loaded/*` and `air/*`) from executing.
- Intended behaviour: size `note` to at least `512` bytes (or use true truncating `snprintf`).
- Test that distinguishes the behaviours: run
  `Simutrans-Extended-debug-optimised.exe -objects pak128.Britain-Ex -generate_map -map_size 64,64 -physics_probe -nomidi -nosound`;
  a fixed binary completes all 132 scenarios and prints `PHYSICS-PROBE: exit status 0`.

## Checked and not defects

Recorded so that the same ground is not re-investigated.

- **The two-branch form of the rail fuel charge law was intentional; its braking consequence was
  not.** `vehicle_t::calc_fuel_consumption` charged `base x calibration_speed / v` while
  accelerating and `base x calibration_speed / vmax_phys` at cruise. Both branches arrived with
  the fuel system itself in `ce30792ba7` (2026-06-23), and the code comments state the intent: the
  first branch adjusts for speed "assuming maximum power output", the second "for power output if
  not accelerating". The two-branch form was therefore deliberate. The defect was that the first
  branch was also taken while the consist braked, which was item 3 above, and the further
  consequence that `vmax_phys` was not capped at the vehicle's `speed`, so the second branch made
  the charge depend on installed power. Both consequences left with the work-based charge in
  `95dcd9caa5`. The record is [fuel/rail-class-audit](fuel/rail-class-audit.md) and
  [fuel/rail-scope](fuel/rail-scope.md).
  `[CODE simutrans-extended ex-15 @ 95dcd9caa5, 2026-12-03]`
- The two vehicle price types are applied. `price_type::vehicle_purchase` and
  `price_type::vehicle_maintenance` appear in `descriptor/vehicle_desc.cc`, not only in the
  naming switch in `simworld.h` and the display in `prices/gui`. `[CODE simutrans-extended ex-15
  @ 9fdefa153]`
- The price interpolation is correct. `get_inflation_adjusted_price` compares a month index with
  the record's year field, and `price_record_t`'s constructor multiplies the parsed year by 12,
  so both sides are in months. `[CODE simutrans-extended ex-15 @ 9fdefa153]`
- Running costs are booked as negative amounts, consistently with the rest of the finance code.
  `convoi_t::add_running_cost` accumulates the negated per-vehicle running cost before booking
  it, and the toll calculation relies on that sign. `[CODE simutrans-extended ex-15 @ 9fdefa153]`

## Open questions

- Is `vmax_phys` meant to be capped at the vehicle's `speed`, or is the uncapped value part of the
  intended part-load proportional? Item 3 and the checked-not-defect entry above record what the
  checked-out code does; neither states what was intended.
- Should `increment_way_distance` receive the charged distance or the full accumulator?
- Should overhauls and upgrades share one price type, and if so which?
