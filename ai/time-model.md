---
status: draft
verified: New ex-15 working tree, 2026-12-21 (staff timescale correction)
---
# Time model

**Covers**: how the game and the pakset represent time — the length of a month, the active day,
the real-time mapping, and the factor the engine applies to monthly costs — and what those
things imply for any figure the pakset expresses per day, per month or per head. Read before
deriving a wage, a maintenance rate, a replenishment interval or any other quantity that depends
on how long a day or a month is.

## The compression

The game's time base is a **compression ratio of 76.0917**, recorded in the old calibration
workbook as 5,843.84 real active hours a year divided by 76.8 Simutrans active hours a year.

- A real year at 16 active hours a day is 16 × 365.24 = **5,843.84 active hours**.
- A Simutrans year is 12 months at 6.4 hours = **76.8 active hours**.
- 5,843.84 ÷ 76.8 = **76.09**. One hour of play represents 76.09 active hours of the world.

`[CODE New/Infrastructure balancing calibration-2.ods, "Capital to maintenance ratio";
infrastructure-base-costs](infrastructure-base-costs.md)`

The engine stores a date as a month count and takes `ticks_per_world_month = 1 << bits_per_month`
ticks for each month (`bits_per_month = 22` in `New/config/simuconf.tab`).
`[CODE New ex-15 working tree]`
- **The day has 16 active hours and no night.** The engine does not represent time of day at
  all: there is no night, no service pattern by hour, and no difference between a Tuesday
  morning and a Sunday night. The pakset's established convention is a 16-hour active day after
  8 hours of sleep or inactivity.
  `[FORUM:https://forum.simutrans.com/index.php/topic,21310.0.html]`
- Two consequences follow, and they bind every **labour** derivation:
  - A duty expressed **per day** is per 16 hours, not per 24.
  - A facility that is staffed for the whole active day is staffed **112 hours a week**
    (16 × 7), not 168. That is what a "continuously manned" post means here.

## What the active day does not apply to

The 16-hour day and the shift arithmetic are about **labour**, and only about labour. A staff
head has to be turned into shift cover, so the hours a post must be covered and the hours one
employee works both enter the figure.

Maintenance, fuel, capital and every other cost are **measured as whole costs and charged as
whole costs**. A published maintenance figure of so much a vehicle-mile, or a percentage of
capital a year, is what the operator actually spent, with the wages of the men who did the work
already inside it. It is not a labour quantity waiting to be multiplied by shift cover, and
applying the 16-hour day to it would inflate every maintenance value in the pakset by about
1.5 to 2.8 for no reason. The same holds for fuel, fares and purchase prices.

The rule, stated once: **decompose to hours where the quantity is labour; never where it is a
measured cost.**

## Real-time mapping

- A game month therefore passes in **6.4 hours** (6:24) and a game year in 76.8 hours. `[FORUM]`
  The speed setting only fast-forwards the whole simulation; it does not change the balance.
- The 6.4-hour figure matters for the few rates that are tuned to **real** time rather than to
  the simulated calendar. `job_replenishment_per_hundredths_of_months = 375` is 3.75 game
  months, which is 24 real hours at a 6:24 month, so jobs replenish daily in the player's
  experience. `[CODE New/config/simuconf.tab]`
- What it does mean for economics is that **the month is the short timescale**: six and a half
  hours of play carries a month of the world's activity, and every cost and revenue attached to
  that activity is the world's monthly figure. The revenue timescale in
  [conversion-chains](conversion-chains.md) carries the compression for per-kilometre flows: a
  vehicle covers about 1/76 of its real annual distance in a game year, so per-kilometre revenues
  and running costs take the revenue rate. The capital timescale applies to one-off purchases and
  to monthly charges, including monthly salaries: a salary is paid for the whole game month, and
  there are twelve game months in a game year. Wages are therefore on the capital timescale.

## The monthly normalisation

`karte_t::calc_adjusted_monthly_figure` rescales a monthly quantity whenever the pakset's
`bits_per_month` or `meters_per_tile` differs from the engine's reference values:

```
adjusted = nominal × 2^(bits_per_month − base_bits_per_month) × base_meters_per_tile / meters_per_tile
```

With the engine's defaults (`base_bits_per_month = 18`, `base_meters_per_tile = 1000`) and this
pakset's settings (`22` and `125`) the factor is 2^4 × 1000/125 = 16 / 8 = **×2**.
`[CODE simutrans-extended ex-15, simworld.h; dataobj/settings.cc]`

The factor is applied to monthly charges only — infrastructure and building maintenance, staff
wages, vehicle `fixed_cost` — and not to per-kilometre revenue and running costs or to one-off
capital prices. Those are held constant across scale settings by the `meters_per_tile`
normalisation instead. The full conversion table is in [conversion-chains](conversion-chains.md).

## What a head is

The wage is a **monthly** cost on the capital (long) timescale, alongside vehicle `fixed_cost` and
building maintenance. A game month is 6.4 hours of game time and represents a calendar month of
the simulated world. The monthly salary in `config/staff.tab` is the annual salary divided by 12,
stored at the capital conversion: annual old pence × 0.0438068, equivalently annual GBP × 10.5136
([conversion-chains](conversion-chains.md)). `[CODE conversion-chains; time-model, the compression
above]`

The engine charges one monthly salary per declared head per month
(`finance_t::get_staff_costs_with_bits`), or, for a vehicle, the in-service fraction of it
(`convoi_t::book_salaries`), applying the engine's ×2 monthly factor through
`calc_adjusted_monthly_figure` exactly as it does to other monthly charges.

Four consequences follow, and they are the ones to keep straight:

- **A head is one person at the post.** The game month is 6.4 hours, shorter than a single
  shift, so one person covers a post for the whole month. There is no rest-day relief and no
  multiplication by turns.
- **The declared headcount is the number of staff at work**, not the number employed over a
  week of turns. A box with one signalman on the frame declares one.
- **The wage is a monthly charge, not a per-kilometre amount.** The 6.4-hour month is the payment
  period, not a distance rate; the salary therefore uses the capital timescale, like `fixed_cost`
  and building maintenance. An hourly rate, if one is quoted from the monthly salary, is monthly
  salary divided by 6.4 and is a management figure only; it is not the engine storage basis.
- **`employment_capacity` follows the same convention.** It is the number of people at work in
  the building at any one time, not the number employed across a week of turns. The two fields
  count the same thing and are set equal on every player building.

A figure taken from a real staff return is therefore an **establishment**, and has to be divided
by the number of turns before it can be declared. Rowsley's 76 shed staff, or a head office's 180
clerks, are the number employed over the week; the number at work at any one moment is smaller by
the shift factor. Declaring the establishment directly overstates the wage bill by that factor,
which for a three-turn facility is about three.

## Vehicles are not on this basis

`convoi_t::book_salaries` charges a vehicle's crew for the fraction of the month the convoy is
in service, skipping layover, maintenance and overhaul. That is not hours worked and not a
whole-time equivalent: it equals the full-time cost only for a 5.7-hour daily duty, and
undercharges by 4.2 at any longer duty. Recorded with the arithmetic in
[staff-wages/building-staff](staff-wages/building-staff.md) known problem 4.

## Open questions

- Should the pakset express a nominal "working week" setting per era so that post-to-head
  conversions are table-driven rather than recorded in prose?
- The 16-hour day is a pakset convention sourced to the forum, not a simuconf setting. Should it
  be written into `simuconf.tab` as a comment so it is visible where the other time settings
  are?
