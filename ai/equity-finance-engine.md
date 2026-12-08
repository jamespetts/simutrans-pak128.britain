---
status: draft
verified: none
---
# Equity finance: engine specification and pakset data

**Covers**: the implementation of the equity layer specified in
[equity-finance-design](equity-finance-design.md): the pakset data, the engine fields and
commands, the takeover rule, the administration and liquidation rules, and the acceptance tests.
Parent: [cost-of-capital](cost-of-capital.md). Model and rationale:
[equity-finance-design](equity-finance-design.md). Evidence:
[railway-founding-capital](railway-founding-capital.md),
[railway-finance-structure](railway-finance-structure.md), [borrowing-rates](borrowing-rates.md).

## 1. Pakset data

### 1.1 Founding capital

`starting_money` is a per-year series in nominal Simucents in `config/simuconf.tab`. The engine
interpolates linearly and does not apply `config/prices.tab` (commit `f230ac0e15`). The 1900
anchor is 2,500,000 Simucents = 25,000 Simucredits, the cost of the smallest viable business: one
road depot and two small lorries. The table is the series in Simucredits; multiply by 100 for the
value the engine stores.

| Year | `general` index | Simucredits | Rounded up |
|---:|---:|---:|---:|
| 1750 | 56 | 14,000 | 14,000 |
| 1825 | 132 | 33,000 | 33,000 |
| 1830 | 108 | 27,000 | 27,000 |
| 1845 | 101 | 25,250 | 25,300 |
| 1850 | 92 | 23,000 | 23,000 |
| 1870 | 103 | 25,750 | 25,800 |
| 1900 | 100 | 25,000 | 25,000 |
| 1914 | 107 | 26,750 | 26,800 |
| 1923 | 203 | 50,750 | 50,800 |
| 1939 | 188 | 47,000 | 47,000 |
| 1960 | 534 | 133,500 | 133,500 |
| 1980 | 2,866 | 716,500 | 716,500 |
| 2000 | 7,302 | 1,825,500 | 1,825,500 |
| 2050 | 27,224 | 6,806,000 | 6,806,000 |

The 1900 figure is 25,000 Simucredits, or £9,908 of 1900 money. The 2000 figure is about £723,500
of 2000 purchasing power. The road-depot and lorry prices that set the 1900 figure are in
section 1.2. The `general` index column is the derivation of the nominal series; the engine does
not apply it. The engine's `startingmoneyperyear` array holds ten entries, so the full
fourteen-point series needs the array enlarged, or a new series added, before all points can be
stored; `config/simuconf.tab` currently uses the three principal anchors (1750, 1900 and 2000)
until the array is enlarged.

### 1.2 The smallest road haulage business

| Item | `.dat` cost, Simucents | 1900 pounds |
|---|---:|---:|
| `OldRoadDepot` (1901) | 1,413,032 | 5,600 |
| Two small lorries (for example the 1900 Thornycroft piece, 438,040 each) | 876,080 | 3,472 |
| **Total** | **2,289,112** | **9,072** |
| Founding capital | 2,500,000 | 9,908 |
| Left for working capital | 210,888 | 836 |

One depot and two lorries is the smallest fleet that is a business rather than a single vehicle.
The founding capital leaves 9.2 per cent for fuel, wages and the first maintenance. Three lorries
exceed the founding capital by 227,152 Simucents, so the player must borrow or issue equity for a
larger fleet.

### 1.3 The default prior series

`share_list_prior[i]=year,value` in `config/simuconf.tab`. The engine interpolates linearly
between the points and clamps outside the range. The value is the ratio of the typical
transport company's share capital to the 2,500,000 founder's stake.

| Year | Prior | Base |
|---:|---:|---|
| 1750 | 14 | Canal and turnpike |
| 1825 | 49 | L&M 1826 subscription |
| 1830 | 56 | L&M share capital 57 times the stake |
| 1845 | 70 | Mania peak |
| 1850 | 56 | LT&SR 46 times the stake |
| 1870 | 42 | Provisional |
| 1914 | 35 | Provisional |
| 1923 | 28 | Provisional |
| 1939 | 21 | Provisional |
| 1960 | 14 | Provisional |
| 1980 | 7 | Provisional |
| 2000 | 4 | Provisional |
| 2050 | 3 | Provisional |

The GWR's 650.3m share capital is 260 times the stake; it is the upper tail, not the median. The
1914-2050 values are a construction, not evidence; the sample should extend the railway series
across 1840-1914 from the Board of Trade returns and the canal series across 1750-1830 from the
Acts and proprietors' lists. The existing `startingmoneyperyear` array holds ten entries, so
`share_list_prior` needs its own array and parser, supporting at least the thirteen anchors.

### 1.4 Required yields and rating parameters

| Item | Working value | Basis |
|---|---|---|
| Ordinary required yield | 8-10 per cent in the 1830s, 6-8 in the 1840s, 4-6 from the 1850s to 1900 | L&M 9-10 per cent; railway dividends 7 per cent in 1847 and 2.7 in 1850; LT&SR fixed 6 per cent |
| Debenture rate | Base rate + 25 basis points | Railway debenture yields 3-4.5 per cent, 1854-1914 |
| Equity premium over debt | 1.5-2 points in the 1850s, wider earlier | LT&SR 6 per cent against 4-5 per cent debentures; L&M 9 per cent against 4-5 per cent |
| Reserve floor | 3-12 months of fixed charges | The policy presets |
| Minimum payout target | 35 per cent | A game-design floor below the UK long-run average dividend payout ratio of 45-50 per cent, which equals the payout target when the company earns its required yield; it closes the zero-dividend policy |
| Maximum reserve floor | 15 months | A game-design cap above the 12-month Growth preset and the 3-12 month preset range |

The 45-50 per cent range is the long-run UK market payout ratio in KPMG's UK dividends study;
Armitage and Gallagher (2020) report a median regular payout ratio of 47-48 per cent.
| Rating penalty | 2 points of yield per point of rating | A construction, calibrated so that a rating of 50 doubles the required yield |
| Rating weights | 40/20/20/20 | Return, dividend record, asset condition, peer; provisional |
| Appetite coefficients | 20/10/50/10 | Return, dividend, failures, saturation; provisional |
| Equity multiple | 2 × credit asset value, varied by the asset pledged | A construction; two-thirds equity for rail. Set by the asset pledged, not the company's waytype. |

The ordinary required yield should become its own series, in the manner of `base rate` in
`config/prices.tab`, rather than a premium over the base rate. The base rate moves from 3 per
cent in 1900 to double figures in the 1970s, while railway dividend yields moved differently;
a premium over the base rate would misprice both ends.

The 1850s are a caution. Average ordinary dividends were 1.83 per cent in 1850, while
fixed-return instruments paying 4.6-5 per cent were taken up readily. The required yield on new
ordinary capital is not the average realised dividend: existing ordinary shares were distrusted,
and a new issue had to overcome that. The relative cost of ordinary and fixed-return capital
therefore has to vary by era; ordinary capital is not always the dearer layer.

## 2. Engine changes

The feature touches these files:

- `player/finance.h`, `player/finance.cc`: `dividend_policy_t`, `market_rating`,
  `market_appetite`, `ordinary_capital`, `book_dividend`, `update_market_rating`,
  `update_market_appetite`, `get_equity_terms`, `issue_equity`, and the policy waterfall in
  `new_month`.
- `player/loan.h`, `player/loan.cc`: extend `loan_type_t` with ordinary equity, or add a separate
  `equity_t`; the existing `loan_t` fields cover principal and rate, and the term is unused for
  equity.
- `dataobj/settings.h`, `dataobj/settings.cc`: `starting_money`, `share_list_prior`, the
  required-yield series or premium, the rating window and weights, the appetite coefficients, the
  equity multiple, the minimum equity limit, the policy presets, the statutory dividend cap and
  the dividend policy bounds (`minimum_dividend_payout_percent` and
  `maximum_dividend_reserve_floor_months`).
- `gui/loan_frame.h`, `gui/loan_frame.cc`: a policy selector, the rating and appetite display, and
  the equity facility alongside the term-debt facility.
- `simtool.cc`: an equity-issuance subcommand in `TOOL_CHANGE_PLAYER`, and a policy-change
  subcommand, so network peers stay in step.
- `script/api/api_player.cc`: read access to the policy, the rating, the appetite and the equity
  balances.
- Savegame: new fields under a new save revision. An older save loads with no outside equity,
  the default policy, a rating of 100 and an appetite of 100. `share_list_prior` and
  `starting_money` are saved like `startingmoneyperyear`, so a loaded game keeps the values it
  was created with. `minimum_dividend_payout_percent` and
  `maximum_dividend_reserve_floor_months` are saved from Extended save revision 36; an older
  save uses the values configured by the pakset and the user's settings file.

The equity instrument is not counted in `finance_t::get_total_secured_debt`, and its dividend is
not interest. The credit rating's leverage calculation already uses cash plus the credit asset
value less debt, which treats equity correctly.

## 3. Takeover

The outside equity is a residual claim on the company's net assets. A takeover buys it out; it
does not assume it.

Let A be the assets transferred (infrastructure at book value plus vehicles at sale value), C the
cash, D the secured debt, W = A + C − D the net wealth, F the founder's stake, E the outside
ordinary capital, and S the starting-capital refund that `player_t::calc_takeover_cost` already
adds.

- The outside holders are paid `W × E ÷ (E + F)`; their equity is extinguished.
- The founder is paid `W × F ÷ (E + F) + S`.
- The acquirer pays `A − D + S`; the seller keeps the cash C, so the seller side receives
  `A − D + S + C = W + S`, which settles the two shares.
- The existing `calc_takeover_cost` subtracts the target's cash but does not transfer it (the
  transfer is commented out), which under-pays the seller by C. Either remove the subtraction
  and leave the cash with the seller, or transfer the cash and keep the subtraction. The rule
  above assumes the cash stays with the seller and is not subtracted.
- The acquirer ends with 100 per cent of the company. The target's dividend policy, weighted
  required yield and outside equity disappear.

Two corrections to the existing engine:

- `player_t::calc_takeover_cost` adds `finance->get_financial_assets()` (vehicles) but not
  `finance->get_asset_value(TT_ALL)` (infrastructure). The infrastructure is most of a railway's
  value; the takeover price must add it, or the outside holders are paid for the vehicles only.
- `finance_t::assume_loans` must not copy equity. Only `loan_t` instruments transfer. The equity
  is settled from the price and the cash.

If the target is in liquidation, the outside equity is worthless: the assets go to the creditors,
the equity holders receive nothing, and no starting refund is added. The equity is removed with
the player.

## 4. Administration and liquidation

Equity cannot cause administration. `player_t::check_solvency` is driven by the cash balance
against the hard credit limit, which comes from `finance_t::calc_credit_limits`; a missed
dividend is not a default and the outside equity is not a creditor. No change to those functions
is needed.

The equity layer adds two conditionals:

1. `issue_equity` refuses while `player->check_solvency() != player_t::solvent`, for the same
   reason `issue_loan` refuses: a company in administration or liquidation cannot raise new
   capital.
2. The dividend waterfall pays no ordinary dividend while the company is not solvent. The
   reserve is preserved.

The existing administration and liquidation code does the rest:

- Months 1-12 insolvent: `in_administration`. New term debt and new equity are blocked, capital
  purchases are blocked by `allow_purchases_when_insolvent`, and the company operates its
  existing network.
- Months 13-24: `in_liquidation`. `begin_liquidation` locks the player, sends convoys to depots,
  lists vehicles on the second-hand market and opens the ways. At 24 months,
  `complete_liquidation` removes the assets and the player.
- The outside equity is written off with the company. There is no creditor waterfall and no
  residual distribution; neither the shareholders nor the creditors are simulated as agents, so
  the only statement the model makes is that the equity is worthless.

## 5. Acceptance tests

1. A new company starts with the founder's stake and no outside equity.
2. The player sets a policy; dividends are paid automatically each month without further input.
3. A policy that underpays lowers the rating; the next equity issue is smaller and dearer.
4. A loss year with no reserve does not lower the rating.
5. Debenture interest is paid before any ordinary dividend.
6. A statutory dividend cap forces retention in a good year.
7. A company in administration cannot issue equity or pay an ordinary dividend.
8. A takeover of a company with outside equity pays the outside holders their share and leaves
   the acquirer with 100 per cent.
9. An older save loads with no outside equity and the default policy.
10. A network game reproduces the same dividends from the same policy and the same history.

## 6. Open implementation questions

- Does the ordinary required yield become a series in `config/prices.tab`, or a premium over the
  base rate? The series is more faithful; the premium is cheaper.
- What are the weights of the four rating inputs, and how many years should each use?
- What are the appetite coefficients, and what sample size is required before the appetite
  updates?
- What gearing cap applies to road, air and water? The cap should follow the asset pledged, but
  the engine currently has a single global `maximum_secured_gearing`.
- Is the founder's stake paid a notional dividend that is ignored, or no dividend at all?
- Does the statutory dividend cap apply by era, and at what rates?
- Is the maintenance obligation enforced separately, or does the existing wear system suffice?
- Does the game model a lease or concession at all? If a finite-term lease is modelled, the
  handover condition and the catch-up cost need a rule.
- In what order are the engine changes implemented: the instrument, the policy, the rating, then
  the facility?
