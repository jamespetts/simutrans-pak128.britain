---
status: draft
verified: none
---
# Equity finance and dividend policy: design specification

**Covers**: the proposed equity layer of the company finance model: the founder's stake,
ordinary capital, the dividend policy, the market rating, the market appetite and the equity
facility. It states behaviour, not code; the engine changes, the pakset data and the tests are in
[equity-finance-engine](equity-finance-engine.md). Parent:
[cost-of-capital](cost-of-capital.md). Evidence: [railway-founding-capital](railway-founding-capital.md),
[railway-finance-structure](railway-finance-structure.md), [borrowing-rates](borrowing-rates.md).

## 1. Purpose and constraints

The model must make the cost of capital a real constraint without simulating a stock market, a
shareholder register or a board of directors that can be voted out. The player is the board.
The player sets a **policy** once and the game applies it; the player is not required to be
present at a year boundary, because long games are often unattended. The dividends actually
paid determine the terms on which new equity can be raised later. Withholding is permitted, but
it is priced.

The design has four claims:

1. Equity is not free. Outside capital charges a dividend.
2. Debt is not free. Interest is mandatory and ranks ahead of every dividend.
3. The board may retain profit, but retention is visible and affects future equity terms.
4. One class of ordinary capital carries the discretion; the fixed-return layer is debt, not a
   second equity class.

## 2. Terms

- **Founder's stake**: the player's own capital, granted at founding as `starting_money`. It is
  ordinary capital, not a free subsidy.
- **Ordinary capital**: outside equity with a residual claim; its dividend is set by the policy.
- **Market rating**: the company-level score that prices new equity, stored as an integer
  percentage from 0 to 100. It combines the long-run return on capital relative to the weighted
  average cost of capital, the dividend record, the asset condition and the peer comparison.
- **Market appetite**: the shared score that measures the market's willingness to fund transport
  companies, stored as an integer from 0 to 200 with 100 neutral. It is driven by the recent
  returns, dividends, failures and saturation of all transport companies, whatever their waytype.
- **Default prior**: the ratio of the typical company's share capital to the founder's stake,
  used as the scale before the market appetite has enough history. A year-value series for all
  transport companies, not per waytype.
- **Debenture**: in British usage, a debt instrument secured by a fixed or floating charge on the
  company's assets; in American usage, an unsecured bond. It is debt, not equity; the engine
  represents the long-term secured form as `LOAN_TYPE_BOND`.
- **Bond**: a debt instrument with a fixed interest and a maturity. In this document "bond" and
  "debenture" are used interchangeably for the long-term secured form; the distinction from a
  bank loan is the repayment structure.
- **Required yield**: the annual return the outside shareholders require on their ordinary
  capital, as a percentage of the capital contributed. It is the cost of equity, not a return on
  total capital, and it is paid per year.
- **Weighted required yield**: the capital-weighted average of the required yields of the ordinary
  capital issues. The payout target is a percentage of it.
- **Payout target**: the dividend the policy aims to pay, as a percentage of the weighted
  required yield.
- **Reserve floor**: the minimum reserve the company keeps, in months of fixed charges
  (debenture interest).
- **Distributable profit**: retained earnings plus the current period's profit after interest
  and tax. A dividend may not exceed it.
- **Avoidable shortfall**: the amount by which the actual ordinary dividend falls below the
  lower of the payout target and the amount the company could have paid.
- **Dividend record**: a trailing measure of actual dividends against the weighted required yield,
  excluding unavoidable shortfalls.
- **Equity facility**: the standing amount of new equity the company may issue, and its terms.
- **Term-debt facility**: the equivalent standing limit for debentures (`finance_t::get_term_debt_limit`).
- **Capital structure**: the proportions of debentures and ordinary capital.

Equity and debt are distinguished by the claim, not by the label. A debenture holder is a
creditor: interest is mandatory and non-payment is a default. A shareholder is a member: the
dividend is declared and non-payment is not a default. In this design the fixed-return layer is
debt (the debenture), and the residual layer is one class of ordinary capital.

## 3. Instruments and ranking

| Rank | Instrument | Return | Mandatory? | Maturity | Engine representation |
|---|---|---|---|---|---|
| 1 | Debenture | Fixed interest | Yes | 1-25 years | `LOAN_TYPE_BOND` |
| 2 | Ordinary capital | Policy dividend | Discretionary | None | New equity type |
| 3 | Founder's stake | None paid to the player | No | None | Part of ordinary capital |

Debenture interest is charged monthly by `finance_t::book_loans_monthly` and is not affected by
profit. Ordinary dividends are paid from distributable profit only.

The founder's stake is the player's own money. A dividend on it would be a transfer from the
company to the player, and the game has no personal account separate from the company, so no
dividend is paid on the founder's stake. Its cost is the opportunity cost of the player's
capital, which the game does not charge. The explicit cost of capital therefore comes from the
outside layers: debenture interest and ordinary dividends.

## 4. Starting position and borrowing limits

- `starting_money` is a per-year series in nominal Simucents. The engine interpolates linearly
  and does not apply `config/prices.tab` (engine commit `f230ac0e15`, "Stop indexing starting
  money through prices.tab"). The 1900 anchor is 2,500,000 Simucents = 25,000 Simucredits =
  £9,908 of 1900 money, the cost of the smallest viable business: one road depot and two small
  lorries, with a little working capital.

The series values in Simucredits are 14,000 in 1750, 33,000 in 1825, 27,000 in 1830, 25,300 in
1845, 23,000 in 1850, 25,800 in 1870, 25,000 in 1900, 26,800 in 1914, 50,800 in 1923, 47,000 in
1939, 133,500 in 1960, 716,500 in 1980, 1,825,500 in 2000 and 6,806,000 in 2050, rounded up to
the next 100 Simucredits. They are the 1900 anchor scaled by the `general` index; because the
series is nominal, the values must be written into the pakset rather than computed by the engine.
The `startingmoneyperyear` array holds ten entries; the full series needs it enlarged, so
`config/simuconf.tab` currently uses the 1750, 1900 and 2000 anchors.

- There is no standard business: a player may run a canal, a coach, a bus company, a haulage
  firm, a railway, a shipping line or an airline, in any year from 1750 to 2050. The facilities
  are sized from the company's assets, earnings and prospects, not from a route length.
- The term-debt limit is `max(minimum_loan_limit, gearing × credit asset value)`. The gearing cap
  is the collateral constraint; the credit rating and debt-service cover are the cash-flow
  constraint. A player who borrows more than the business can service pays more and may fail.
- `minimum_loan_limit` is a small universal floor that lets a new company borrow for its first
  vehicle or works before it has assets; it must not be sized from a route. A working value is the
  cost of the first vehicle or depot, or 1,000,000 Simucents if a single number is required.
- The historical one-third cap is a railway statutory rule, not a universal capital structure.
  Road, water and air carried more debt through hire purchase, ship mortgages and aircraft-secured
  lending. The gearing cap should follow the asset pledged, not the company's waytype, because a
  mixed network can pledge different assets on different terms. Open question.

### 4.1 The initial equity facility

At inception the company has no assets or earnings, so the asset-based facility cannot size the
first raise. The historical mechanism was the **share list**: the promoters subscribed their own
stake and sold the rest to outside subscribers, abstracted as a multiple of the founder's stake.

`initial equity facility = founder's stake × default prior × market appetite ÷ 100`

The **default prior** is the ratio of the typical company's share capital to the founder's stake in
the company's founding year. It is one series for all transport companies, not per waytype. The
series lives in `config/simuconf.tab` as year-value pairs and is linearly interpolated by the
engine:

`prior(founding_year) = prior[i] + (prior[i+1] − prior[i]) × (founding_year − year[i]) ÷
(year[i+1] − year[i])`, clamped to the first or last value outside the range.

The working anchors are 1750:14, 1825:49, 1830:56, 1845:70 (the mania), 1850:56, 1870:42,
1914:35, 1923:28, 1939:21, 1960:14, 1980:7, 2000:4, 2050:3. They are the old share-list multiples
rebased to the 2,500,000 founder's stake: the L&M's 143.6m share capital is 57 times it, the
GWR's 650.3m is 260. The shape — the mania peak, the interwar decline and the gradual narrowing
of the private shareholder base — is what the evidence supports. There is no nationalisation
break: the game's companies remain private.

The **market appetite** is measured in the game, not indexed to history, and it is shared by every
transport company whatever its waytype. It starts at 100 and moves with the recent return on
capital, dividend record, failures and equity saturation of all transport companies in the game.
It is clamped to 0-200: above 100 is a boom, below 100 a slump. Section 6.1 gives the formula.

The prior sets the scale; the appetite sets the variation. The historical data calibrate the
series for all transport companies, and the game generates the variation. That is
what makes the mania and the bust possible.

The facility is available before the first asset. Once assets exist, the limit becomes
`max(initial facility, 2 × credit asset value) × R × A ÷ 10000`, where R is the company rating
(0-100) and A the market appetite (0-200). Both start at 100 for a new company.

The player **issues** ordinary capital in an amount of their choosing, up to the facility ceiling.
Each issue credits the cash immediately, carries its issue yield and starts the dividend on that
amount. The company may hold the cash; it is not matched to an asset. The partly-paid share and
call system of the historical companies is not modelled: every issue is fully paid. Over-issuing
is disciplined by the dividend and the company rating, not by a cash restriction.

The default prior is a starting scale, not a judgement about the project. A game that wants a
project-specific judgement can add a project declaration and adjust the prior by the planned
traffic potential; that is a later refinement, not a requirement for the first implementation.

## 5. The dividend policy

The player sets three parameters as a standing instruction; the game applies them every month.

| Parameter | Meaning | Range |
|---|---|---|
| Payout target | Percentage of the weighted required yield the policy aims to pay on ordinary capital | Configured minimum to 150; the pakset sets 35 |
| Reserve floor | Months of fixed charges kept before any ordinary dividend | 0 to configured maximum; the pakset sets 15 |
| Shortfall rule | Draw on the reserve first, or cut the dividend first | Two values |

The minimum payout target prevents a zero-dividend policy, which would let a company use
outside capital without paying for it. For a company earning its required yield, the payout
target equals the dividend payout ratio; 35 per cent is below the UK long-run average dividend
payout ratio of 45-50 per cent. The maximum reserve floor limits how much cash the
draw-on-reserve rule can hold back from the dividend. Both bounds are set in
`config/simuconf.tab` as `minimum_dividend_payout_percent` and
`maximum_dividend_reserve_floor_months`; the pakset uses
35 per cent and 15 months, the same values as the engine defaults.

Three presets make this a single choice:

| Preset | Payout target | Reserve floor | Shortfall rule |
|---|---:|---:|---|
| Growth | 60 per cent | 12 months | Cut first |
| Balanced | 100 per cent | 6 months | Draw on reserve |
| Income | 120 per cent | 3 months | Draw on reserve |

Draw on reserve spends the reserve above the floor to hold the dividend; cut first preserves the
reserve and cuts the dividend. Growth cuts first; Income draws, on a small reserve.

The waterfall, applied each month:

1. Pay debenture interest. Mandatory.
2. Pay the ordinary dividend up to the payout target, from profit and, under the draw rule, from
   the reserve down to the floor.
3. Retain the remainder.

Hard limits on the waterfall:

- The ordinary dividend may not exceed distributable profit; no dividend out of capital.
- No ordinary dividend while in administration or liquidation; the reserve is preserved.
- A statutory dividend cap may apply in early eras, for example the Liverpool and Manchester's
  10 per cent. The cap is a maximum, so in a very good year it forces retention.
- Deferred maintenance is not a substitute for a dividend cut; the work remains due.

## 6. The market rating

The market rating is the company-level number that prices new equity. It is calculated once a
year, after the accounts are closed, as the weighted average of four inputs, each from 0 to 100:

1. **Return on capital** relative to the weighted average cost of capital. Operating profit over
   the last five years divided by average capital employed (including cash), divided by the WACC.
   A company earning exactly the WACC scores 100; one earning half of it scores 50.
2. **Dividend record**: the proportion of the expected dividend actually paid, excluding
   unavoidable shortfalls. The computation is below.
3. **Asset condition**: the proportion of the fleet and infrastructure within its expected
   maintenance interval. A company that has deferred work scores below 100 even if its accounts
   look healthy, which closes the "earn by not spending" loophole.
4. **Peer comparison**: the company's return on capital relative to the average of the other
   transport companies in the game, scaled to 0-100. When there are too few peers for a stable
   average, the input takes the neutral value 100 and is given zero weight.

The rating is the weighted average, 0 to 100: 100 means the company earns its cost of capital,
pays its expected dividend and keeps its assets in good order; 50 means it does half as well;
below 50 new equity is unavailable.

The **dividend record** is one input and is computed as:

- **Payable** = profit after interest, plus any reserve above the floor.
- **Expected** = the lower of the payout target and the payable amount.
- **Avoidable shortfall** = expected minus actual, when positive.
- **Unavoidable shortfall** = the amount by which the payable amount falls below the payout
  target. It does not reduce the record.

The record is a trailing five-year average of `actual / expected`, weighted by the ordinary
capital in each year, with unavoidable shortfalls excluded.

The five-year windows span a trade cycle and make a policy change take time to work through. The
rating and its four inputs are shown in the finance window, so the player can see the consequence
of the policy before changing it.

### 6.1 The market appetite

The company rating is individual. The market appetite is shared by every transport company in the
game, whatever its waytype, and it is the part of the market that can produce a mania or a slump.
It is calculated once a year from all the transport companies actually operating in the game:

- **Return**: the average return on capital of all transport companies over the last five years,
  divided by the era's required return on capital, the benchmark WACC, as a percentage (100 = the
  benchmark).
- **Dividends**: the average dividend record of all transport companies, 0 to 100.
- **Failures**: the number of insolvencies or liquidations among transport companies over the last
  five years, as a percentage of the companies in the game.
- **Saturation**: the new equity raised by all transport companies over the last five years, as a
  percentage of their capital.

The appetite is `clamp(100 + (20 × (return_ratio − 100) + 10 × (dividend_record − 50) −
50 × failure_rate − 10 × saturation) ÷ 100, 0, 200)`. The coefficients are a calibration, not a
research result; a sustained excess return moves the appetite by tenths of a point, and a wave of
failures moves it down sharply.

The appetite updates only when at least three transport companies operate in the game. With
fewer, it stays at 100, so the first company's own results do not feed directly back into its own
cost of capital.

## 7. The equity facility

The player may issue new ordinary capital at any time, as with a term loan. The cost of new
equity is `base required yield × (300 − 2R) ÷ A`, where R is the company rating (0-100) and A the
market appetite (0-200, 100 neutral): R = 100 pays the base yield, R = 50 pays double, below 50
is not open; a high A makes it cheaper. Each issue carries its yield, and the weighted
required yield is their capital-weighted average. The amount available is
`max(initial facility, 2 × credit asset value) × R × A ÷ 10000`, floored at zero, where the
initial facility is defined in section 4.1. The issue is perpetual; there is no repayment
schedule.

The player chooses the amount. The capital-structure decision is how much to raise as equity and
how much as debt: more equity shares the upside with outside holders and costs a dividend; more
debt is cheaper but ranks first and must be serviced whether or not there is profit.

### 7.1 The fixed-return guarantee and the lease

The London, Tilbury and Southend Railway was leased to its contractors, Peto, Brassey and Betts,
for 21 years from 1854 at 6 per cent on the share capital plus the debenture interest plus half
of any surplus. The company's revenue did not bear the 6 per cent; the lessees paid it from their
own resources and bore the shortfall. A fixed-return layer therefore needs a party that bears the
shortfall, not a charge on capital; in the game the player is that party and the rating falls if
the dividend is not paid. A finite term also creates an endgame: capital expenditure ceased from
mid-1867 and the catch-up cost was 29 per cent of the capital raised. A finite-term instrument
needs a handover condition; a perpetual instrument avoids the endgame.

## 8. Calibration

The required yields, rating weights, appetite coefficients and equity multiple are in
[equity-finance-engine](equity-finance-engine.md) §1.4; they are provisional.

## 9. Implementation

The engine specification, data, takeover, administration and tests are in
[equity-finance-engine](equity-finance-engine.md). Its known gaps — the ten-entry
`starting_money` array, the takeover cash and infrastructure errors, the global gearing cap, the
missing `share_list_prior` parser and the provisional rating parameters — are recorded there.
