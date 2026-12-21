---
status: stub
verified: New working tree 2026-12-21; simutrans-extended ex-15 @ 3d9dac5b53
---
# Engine bugs

**Covers**: engine defects found during pakset work. This document records no engine defects. Engine defects and suspected engine defects are recorded in `simutrans-extended-sources/ai/known-bugs.md`, under hard rule 22 in [AGENTS.md](../../AGENTS.md). Pakset defects are recorded in [known-bugs](known-bugs.md).

Read this before investigating a discrepancy between a cost or distance that the engine reports and the value that `New/` data implies. The engine's registry is the authority on whether an engine defect is open.

## Pakset-facing engine decisions

- **Upgrade price indexing.** `vehicle_desc_t::get_upgrade_price()` (`descriptor/vehicle_desc.cc:26-29`) applies the `vehicle maintenance` price series, while `get_value_without_simplified_maintenance()` and `get_base_price()` apply `vehicle purchase`. An upgrade is capital spending, but the same field prices an overhaul, which is maintenance. `simutrans-extended-sources/ai/ex-15/depot-maintenance.md` records upgrade charges as revenue expenditure. The indexing is a deliberate engine decision: do not change the relative levels of the two series without deciding what should index an overhaul.
