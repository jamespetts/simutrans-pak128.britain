---
status: draft
verified: New ex-15 @ e5f6a6f84 + water-class and oil-fit pass (working tree), 2026-11-30
---
# Water coastal, inland motor and ferry/fast craft maintenance

**Covers**: the three water maintenance classes that remained `UNAVAILABLE` after
[research-water-maintenance-composition](research-water-maintenance-composition.md): powered coastal
(passenger steamer, cargo steamer/puffer, tug), inland motor (working narrowboat, wide barge, river
steamer) and ferry/fast craft (diesel ferry, fast craft, hovercraft). The field quantities are the
ones defined in [evidence-standards](../evidence-standards.md): `fixed_cost` is the monthly standing
cost, `runningcost` the per-kilometre cost at the start of the overhaul cycle, and
`initial_overhaul_cost` / `max_overhaul_cost` the heavy works event. **A** is the annual maintenance
total; **head** is the part of A charged continuously; **provision** is the mean event divided by the
interval in years.

The register is [research-water-coastal-inland-ferry-rows](research-water-coastal-inland-ferry-rows.csv),
using the 20-column schema of [wear-rows-availability](wear-rows-availability.csv).

## Access and method

Exa web search returned HTTP 402 (credit limit) on the first query. Discovery used DuckDuckGo HTML,
direct fetches, the `r.jina.ai` text proxy for PDFs and archive.org OCR texts. HathiTrust returned
403 direct and through the proxy; Google Books returned 429; the Belfast Telegraph and some
Commercial Motor pages are behind Cloudflare. Every figure below was read from a fetched page this
session unless the row says it is carried from a named knowledge-base document.

## Source table

| Year | Class / vessel | Figure as stated | Includes / excludes | Denominator | Source | Claim tag |
|---|---|---|---|---|---|---|
| 2018-19 | CalMac fleet, 35 vessels | Repairs and maintenance GBP 15.5m | Planned and unplanned repairs combined; routine/refit split unrecorded | Fleet-year | BBC News, 31 Jul 2024, FOI figures from Scottish Liberal Democrats: https://www.bbc.co.uk/news/articles/cpwdgxvxzl1o | STATED |
| 2022-23 | CalMac fleet | GBP 26.6m | as above | Fleet-year | as above | STATED |
| 2023-24 | CalMac fleet | GBP 41.2m | as above | Fleet-year | as above | STATED |
| 2018-24 | CalMac fleet | GBP 147.8m over five years | as above | Five fleet-years | as above | STATED |
| FY ending March 2023 | CalMac / David MacBrayne Ltd | GBP 36.5m on "maintenance and its annual overhaul programme", up from GBP 20m in 2017 | Routine maintenance and vessel overhaul are both inside the income-statement head; the policy note says so | Company-year | David MacBrayne Ltd annual report and accounts, KPMG-audited, https://www.david-macbrayne.co.uk/media/rzzfqvex/25-26-dml-annual-report.pdf ; CalMac corporate news, 9 Apr 2024 | STATED |
| 2023/24 winter | CalMac fleet | 668 vessel-days of annual overhaul across 35 vessels | Legally required dry-dock period for planned maintenance | Fleet-year | CalMac corporate news, 10 Nov 2023 | STATED |
| 2023-2026 | MV *Manxman*, Isle of Man Steam Packet | New-build GBP 78m (2023); July 2026 dry dock and repair estimate "in the region of GBP 5m" | Includes work found during the docking (propulsion shaft, liner and bearing wear); scheduled element is below GBP 2.5m | Per vessel per docking | Isle of Man Steam Packet statement, 5 Oct 2026; BBC/Shippax contract report | STATED |
| 2003 | HSS *Stena Explorer* | Annual refit GBP 2m at Belfast | Refit, dry dock | Per vessel-year | Maritime Journal, 1 May 2003 | STATED |
| 2007 | HSS *Stena Explorer* | Refit GBP 1.17m at Harland & Wolff | Refit, dry dock | Per vessel-year | North Wales Live / Daily Post, 28 Feb 2007 | STATED |
| 1977-78 | SR.N4 Mark III hovercraft | Rebuild "around GBP 5 million for each craft" | Rebuild event | Per craft | Wikipedia, SR.N4, citing the refit programme | STATED (secondary) |
| 1905-07 | London County Council steamboat service, 30 paddle steamers, 116-125 GRT | Boats "rather more than GBP 6,000 each"; three-year deficiency GBP 162,499 | Capital and operating deficiency; no repairs split | Per boat; three years | Frank Burtt, *Steamers of the Thames and Medway*, via Grace's Guide; *The Engineer*, 12 Sep 1924, p. 98, archive.org OCR | STATED |
| 1911 | P&A Campbell, Bristol Channel passenger fleet | Fleet acquired for GBP 35,000 | Fleet capital; boat count not stated | Fleet | Liverpool Journal of Commerce, 5 Dec 1911, via Grace's Guide | STATED |
| 1877 | *Earl of Essex* | Overhaul with new boilers GBP 1,100 against GBP 4,154 new = 26.5% | Overhaul event; interval unrecorded | Per event | carried from [research-water-maintenance-composition](research-water-maintenance-composition.md) | MEASURED |
| 1928 | FMC motor narrowboat *Owl*, Yarwoods, 30 built | Build cost GBP 720 | Capital only; "docked regularly, repainted and sign-written"; no repair spend | Per boat | narrowboatowl.com owner history | STATED (secondary) |

## Class table

### Ferry and fast craft

There is now measured fleet money, but the sources do not split routine repairs from the annual
refit. The CalMac FOI series and the audited accounts are different scopes (£26.6m FOI for 2022-23
against £36.5m accounts for FYE March 2023), so they are not averaged. The audited £36.5m over 35
vessels is the chosen anchor: **GBP 1.04m per vessel-year**. The FOI fleet-years span **GBP 0.45m to
1.45m per vessel-year**. The CalMac overhaul programme is **668 vessel-days / 35 = 19.1 days per
vessel-year**.

The diesel-ferry maintenance class therefore has a measured absolute **A band of GBP 0.45-1.45m per
vessel-year** at 2018-25 prices, anchor GBP 1.04m; the routine/refit split is `UNAVAILABLE`. The
overhaul event bound is **6.4% of new per annual docking** (MV *Manxman* GBP 5m against GBP 78m),
of which the scheduled element is below 3.2% and the found-repair element above it. Fast craft have
event prices of GBP 1.17-2m per annual refit, about 21 days, but no build price, so their share is
`UNAVAILABLE`. Hovercraft have a GBP 5m per-craft rebuild event (1977-78) and no build price, so
their share is `UNAVAILABLE`.

### Powered coastal

The routine head remains `UNAVAILABLE`. The only new figures are capital anchors: the LCC
steamers at about GBP 6,000 each (1905-07) and the P&A Campbell fleet at GBP 35,000 (1911). The
operating deficiency is not a maintenance figure. The overhaul event remains the *Earl of Essex*
**26.5% of new** at an unrecorded interval (the existing class estimate is 20-26% at 15-20 years);
the event includes boiler renewal. A coastal operator's repair account that separates running
repairs from surveys and overhauls is still the missing measurement.

### Inland motor

The historic class remains `UNAVAILABLE`. The FMC *Owl* build cost of GBP 720 (1928) is a capital
anchor, not a repair figure. The modern pleasure-craft budget of GBP 850 a year (GBP 600 general +
GBP 250 blacking, 2020) remains the only measured figure and is not a working-craft class value.
The Grand Union Canal Carrying Company accounts (Canal & River Trust BW58/3/1/7 and BW58/3/1/11)
and the Fellows Morton & Clayton docking book (BW118) remain the routes.

## Verdict

1. **Ferry/fast craft.** Use the measured absolute band **GBP 0.45-1.45m per vessel-year** at
   2018-25 prices, anchor **GBP 1.04m**, and the overhaul event bound **6.4% of new per annual
   docking** (scheduled element below 3.2%). The routine/refit split is `UNAVAILABLE`; do not
   present the absolute total as a share of 1900 capital until the ferry class's capital and the
   deflator are fixed. Fast craft and hovercraft event shares remain `UNAVAILABLE`.
2. **Powered coastal.** A remains `UNAVAILABLE`; the event stays the *Earl of Essex* 26.5% at an
   unrecorded interval. The LCC and P&A Campbell capital anchors are recorded for a later pass.
3. **Inland motor.** Historic A remains `UNAVAILABLE`; the modern pleasure-craft budget is not a
   class value. The FMC *Owl* capital anchor is recorded.

Confidence: low-medium on the ferry absolute money (one operator, scope unsplit); very low on the
coastal and inland levels. The measured figures are in the register; the asset-family pass applies
the 2 per cent placeholder share, and the `UNAVAILABLE` rows are carried in the register.

## Application

The asset-family pass applies the 2 per cent annual overhaul-and-refit provision as the class rate
for the three classes, with the events below. All three rows are `ESTIMATE`; the measured absolute
ferry money is recorded in this report and is not converted to a share. The interval is the class
years converted to game km at 76.0917 historical km per game km.

| Class | Rate | Event | Interval | Provision | Head | `max_distance_between_overhauls` |
|---|---:|---|---:|---:|---:|---:|
| Powered coastal | 2% of capital | 20% first, 26% maximum | 17.5 years | 1.314% | 0.686% | 26,450 |
| Inland motor | 2% of capital | 5% first, 15% maximum | 5 years | 2% | 0 | 7,557 |
| Ferry/fast craft | 2% of capital | 2% at each docking | 1 year | 2% | 0 | 1,511 |

The rules are `WATER_CLASS_RULES` in `recompute_families.py`; the applied `.dat` pass is
[dat-pass-2026-11-30-asset-families](dat-pass-2026-11-30-asset-families.md). The coastal event is
the *Earl of Essex* 26.5 per cent single event at an unrecorded interval, applied as the existing
20-26 per cent estimate over the 15-20 year midpoint. The inland event is the water provisioning
shape; no working-craft event is measured. The ferry event is the 2 per cent provision charged at
each annual docking, because the CalMac evidence is annual docking and the five-year cycle would
contradict it.

`SRInvictaOil` is the oil-cargo fit of the same hull as `SRInvicta` in
`boats/boats192/sr-invicta.dat`; both sections carry `cost=308,121,107`. The capital workbook carries
a same-hull `SRInvictaOil` row at the `SRInvicta` capital of 152,639.73 GBP at 1900, so the oil fit
takes the coastal rule and the same values as the dry-cargo fit. Every water vehicle is written,
including the oil fit.

The `UNAVAILABLE` items remain: the routine/refit split for all three classes; the ferry capital
denominator that would convert the measured GBP 0.45-1.45m per vessel-year band to a share; the
fast-craft and hovercraft event shares; and a working narrowboat or wide barge repair account. The
zero continuous head for inland and ferry is the arithmetic of charging the whole 2 per cent as the
provision; it records the routine level as `UNAVAILABLE`, not as a measured zero.

## What would move each value

| Value | Evidence that would move it | Direction |
|---|---|---|
| Ferry absolute A | CalMac or another operator's repair account split into routine and refit; CMAL fleet capital value | the split could move the head either way; the total is measured |
| Ferry overhaul event | a scheduled dry-dock invoice separated from found repairs | scheduled share below 3.2%; found work above it |
| Fast craft share | HSS 1500 build price or a fast-craft operator's capital | share unknown |
| Hovercraft share | SR.N4 new-build price | share unknown |
| Powered coastal A | a Clyde, Channel or Thames estuary operator's repair account splitting running repairs, surveys and overhauls | unknown; the GSN bills are unsplit |
| Inland motor A | GUCCCo/FMC working-boat repair and docking accounts | likely below the modern pleasure-craft figure in real terms |

## Open questions

- What is the routine/refit split inside the CalMac head? The accounts say both are charged in the
  year but do not separate them.
- What is the CalMac/CMAL fleet capital value, so the absolute ferry A can be expressed as a share
  of capital on the same 1900 basis as the rest of the water classes?
- What is the HSS 1500 or SR.N4 new-build price?
- What did a working narrowboat or wide barge spend on repairs and docking in a year?
- What did a coastal passenger steamer or puffer spend on running repairs, separate from its
  special survey and overhaul?
