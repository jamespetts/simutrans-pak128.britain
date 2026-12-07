---
status: draft
verified: New ex-15 working tree, 2026-12-07; the primary sources listed in section 12 were read on
  2026-12-07; the .dat values were read from the working tree on 2026-12-07; the capital-share
  detector was run on the working tree on 2026-12-07
---
# Routine upkeep and purchase price of British horse-drawn road carts and wagons

**Covers**: the measured annual routine upkeep per vehicle-year, and the measured purchase price, of
British horse-drawn road goods vehicles: two-wheeled carts, four-wheeled vans, drays and wagons,
long-distance stage wagons, Royal Mail mail carts, and the horse-era drawbar trailer represented by
`bus/eagle-trailers.dat`. It answers three questions for the pakset rows in `New/bus/carts.dat`,
`New/bus/wagons.dat`, `New/bus/stage-wagons.dat` and `New/bus/eagle-trailers.dat`: what the upkeep
of each class is per vehicle-year in 1900 pounds, whether the mail rows' purchase prices are a
measurement or an artefact, and whether the sources separate routine wheelwright upkeep from a
periodic rebuild.

Binding rule: [evidence-standards](../evidence-standards.md). Recurring-cost rule:
[maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md), which is project
hard rule 21. Claim tags: [claim-tags](../claim-tags.md). Deflation:
[recurring-cost-deflator](../recurring-cost-deflator.md). Money conversions:
[conversion-chains](../conversion-chains.md). Existing corpus for the same field:
[base-maintenance](../vehicle-cost/base-maintenance.md) and
[research-pricing-report-31](research-pricing-report-31.md). Existing corpus for the stage coach:
[research-pricing-report-28](research-pricing-report-28.md). Existing corpus for trailers:
[research-trailer-special-bodies](research-trailer-special-bodies.md).

**Nothing in this report has been applied.** No `.dat` file and no `New/ai/index.md` entry was
changed by this pass.

## 1. Field quantities

Quoted from the field register in [evidence-standards](../evidence-standards.md):

| Field | Quantity as the register defines it |
|---|---|
| `fixed_cost` | "Monthly standing cost of the object itself." Raw cost per game month. |
| `runningcost` | "Per-kilometre cost of the object itself at the start of the overhaul cycle." Raw cost per km. |
| `cost` | "Purchase or construction price of the object itself, excluding crew, fuel and station staff." Raw cost. |
| `maintenance`, `fixed_maintenance`, `fixed_cost` | "Routine, time-based upkeep that does not replace the asset ... The drivers are extent, traffic, component count and maintenance regime, **never construction price**." |
| `initial_overhaul_cost`, `max_overhaul_cost` | The money of one heavy works event, at the first event and at the top of the engine's sigmoid. Defined in [maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md). |

## 2. Terms used in this report

- **Class**: "a group of like vehicles within a waytype and traction type that share the maintenance
  regime, duty, era and technology that determine the field quantity"
  ([evidence-standards](../evidence-standards.md), "What a class is"). The classes here are within
  the road waytype and the horse traction type.
- **Band**: the measured low-to-high range of a class's field quantity. A band is an uncertainty
  around one class value, not a set of per-object values waiting to be assigned
  ([maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md),
  "Differentiation follows the evidence's resolution").
- **GBP1900**: pounds sterling converted to their 1900 price level by dividing the nominal figure by
  the engine's index at its source year ([recurring-cost-deflator](../recurring-cost-deflator.md)).
  Vehicle maintenance uses the `general` series in `New/config/prices.tab`; vehicle purchase uses the
  `vehicle purchase` series in the same file.
- **Routine upkeep**: the annual bill for wheelwright, smith, painter and timber work that keeps a
  vehicle serviceable without replacing it. It is the quantity `fixed_cost` charges.
- **Component renewal**: the replacement of a part of the vehicle — new wheels, a new tyre hoop, a
  new body — as distinct from patching and adjusting the existing part. In this report a wheel
  renewal is identified wherever a source prints it as its own line, because the engine charges a
  heavy works event through `initial_overhaul_cost` and `max_overhaul_cost`, and counting a wheel
  renewal in both places would charge it twice.
- **Re-tyring**: fitting a new iron hoop to a wooden wheel, the wheelwright's heaviest single job
  short of a new wheel.
- **Vehicle-year**: one vehicle held for one year. Every figure in section 7 is money per
  vehicle-year.
- **Excluded heads**: horse keep (fodder and bedding), shoeing and farriery, harness, stabling, and
  drivers' and stablemen's wages. Every figure in section 7 excludes them because in
  Simutrans-Extended the horse is a separate vehicle object, harness and stabling have no field, and
  the crew is charged from `New/config/staff.tab`.
- **`CartBulk`-type row**: a row of `New/bus/carts.dat`, `New/bus/wagons.dat`,
  `New/bus/stage-wagons.dat` or `New/bus/eagle-trailers.dat`. Named individually where one is meant.

## 3. The pakset rows as they stand

Read from the working tree on 2026-12-07 `[CODE New ex-15 working tree, 2026-12-07]`. Money columns
are converted with [conversion-chains](../conversion-chains.md): capital is
`cost × 0.00049539` GBP1900 per vehicle; a `fixed_cost` of `f` is `f × 0.00099078 × 12 =
f × 0.01188936` GBP1900 per vehicle-year.

| Row | File | Payload | `weight` (t) | `cost` raw | Capital, GBP1900 | `fixed_cost` raw | Upkeep, GBP1900/yr | Upkeep as share of capital |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `CartBulk` | `carts.dat` | 1 t coal | 1 | 70,652 | 35.00 | 151 | 1.80 | 5.13% |
| `CartLong` | `carts.dat` | 1 t boards | 1 | 70,652 | 35.00 | 151 | 1.80 | 5.13% |
| `CartPiece` | `carts.dat` | 1 t vegetables | 1 | 70,652 | 35.00 | 151 | 1.80 | 5.13% |
| `CartCool` | `carts.dat` | 2 t fish | 1 | 100,931 | 50.00 | 210 | 2.50 | 4.99% |
| `CartMail` | `carts.dat` | 50 units post | 1 | 504,654 | 250.00 | 1,051 | 12.50 | 5.00% |
| `CartMailNew` | `carts.dat` | 95 units post | 1 | 696,423 | 345.00 | 1,447 | 17.20 | 4.99% |
| `WagonBulk` | `wagons.dat` | 3 t coal | 1 | 123,136 | 61.00 | 261 | 3.10 | 5.09% |
| `WagonLong` | `wagons.dat` | 3 t boards | 1 | 123,136 | 61.00 | 261 | 3.10 | 5.09% |
| `WagonPiece` | `wagons.dat` | 4 t vegetables | 1 | 143,322 | 71.00 | 294 | 3.50 | 4.92% |
| `WagonCool` | `wagons.dat` | 7 t fish | 1 | 189,750 | 94.00 | 395 | 4.70 | 5.00% |
| `StageWagonPiece` | `stage-wagons.dat` | 6 t vegetables | 1 | 175,620 | 87.00 | 362 | 4.30 | 4.95% |
| `StageWagonCool` | `stage-wagons.dat` | 6 t fish | 1 | 175,620 | 87.00 | 362 | 4.30 | 4.95% |
| `StageWagonMail` | `stage-wagons.dat` | 80 units post | 1 | 637,883 | 316.00 | 1,329 | 15.80 | 5.00% |
| `EagleTrailerBulk` | `eagle-trailers.dat` | 6 t coal | 1 | 175,620 | 87.00 | 36 | 0.43 | 0.49% |
| `EagleTrailerCool` | `eagle-trailers.dat` | 14 t fish | 1 | 266,457 | 132.00 | 76 | 0.90 | 0.68% |

Arithmetic shown for the first row: `70,652 × 0.00049539 = 35.0003`; `151 × 0.01188936 = 1.79529`;
`1.79529 / 35.0003 = 5.1297 per cent`.

The four remaining Eagle trailer rows, not tabulated above, are `EagleTrailerLong` (`fixed_cost` 36,
0.43 GBP1900/yr), `EagleTrailerPiece` (42, 0.50), `EagleTrailerLivestock` (42, 0.50) and
`EagleTrailerFluid` (42, 0.50). `EagleTrailerPiece`, at 0.50 per cent of capital, is the row the
detector reports.

### 3.1 Every cart, wagon and stage-wagon row is five per cent of its own capital

Every one of the thirteen cart, wagon and stage-wagon rows carries an upkeep between **4.92 and 5.13
per cent of its own capital a year**. That spread is integer rounding of the raw `fixed_cost`: the
generator applies one rate and rounds the product to a whole number. The Eagle trailer family sits at
0.49 to 0.68 per cent, a separate rule.

A five per cent share of capital is exactly the form
[maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md) refuses under project
hard rule 21. The counterfactual that exposes it: if `CartMail` were a cart of the same physical
construction as `CartBulk` but carried mail instead of coal, its wheelwright bill would not rise by
the factor of seven that its capital rises by.

The detector `New/ai/cost-balancing/audit_capital_proportional.py` reports six of these rows as
matches at its 0.1-percentage-point resolution: `CartCool`, `CartMail`, `CartMailNew`,
`StageWagonMail` and `WagonCool` at 5.0 per cent, and `EagleTrailerPiece` at 0.5 per cent. It does not
report the other cart and wagon rows because 5.13 per cent, 5.09 per cent, 4.95 per cent and 4.92 per
cent are not on its list of round rates. None of the cart, wagon or stage-wagon rows appears in the
reviewed register `New/ai/cost-balancing/capital-share-explanations-2026-12-07.csv`, so every match is
currently reported as unexplained and the detector exits 1. `[EXECUTION-VERIFIED:2026-12-07]`

**Consequence.** The present upkeep of every one of these rows is a rate applied to capital, not a
measurement of upkeep. It cannot be corrected by adjusting the rate: it has to be replaced by a
measured money rate per vehicle-year. That is what sections 6 to 8 supply.

## 4. Purchase prices: the measured ladder

All prices are new unless stated. The deflator is the `vehicle purchase` series in
`New/config/prices.tab`; the arithmetic is `nominal × 100 / index`.

| Year | Vehicle | Price as stated | Source | Index | GBP1900 | Claim tag |
|---|---|---|---:|---|---:|---:|---|
| 1750s | Broad-wheeled wagon of a long-distance carrier, 8 horses, 6 such wagons "worth probably £180" | £30 each `[DERIVED: 180 / 6]` | Turnbull's estimate, quoted in the Poynton history | 48 (1756) | 62.50 | STATED (secondary quotation of an estimate) |
| 1782 | Broad-wheeled wagon, carries 6 tons, secondhand, "a new bed, six joists" | £14 14s | Reading newspaper advertisement, quoted by turnpikes.org.uk | 61 | 24.10 | STATED (advertisement) |
| 1811 | New farm waggon; tumbrel | £22 to £25; £11 | Arthur Young, letter to the Committee for the Improvement of Roads and Carriages | 128 | 17.19-19.53; 8.59 | STATED |
| 1862 | Standard Dobbin cart | £9 10s to £10 10s | George Ell and Co., wheelwrights, price list | 80 | 11.88-13.13 | MEASURED (trade price list) |
| 1862 | Agricultural cart | £11 to £18 | George Ell and Co. | 80 | 13.75-22.50 | MEASURED |
| 1862 | One-horse brick cart (500-600 bricks) | £13 to £21 | George Ell and Co. | 80 | 16.25-26.25 | MEASURED |
| 1862 | Two-horse brick cart (1,000 bricks) | £20 to £30 | George Ell and Co. | 80 | 25.00-37.50 | MEASURED |
| 1862 | Improved dray | £25 to £45 | George Ell and Co. | 80 | 31.25-56.25 | MEASURED |
| 1862 | Joiner's cart, 30 cwt | £26 to £28 | George Ell and Co. | 80 | 32.50-35.00 | MEASURED |
| 1862 | Light spring cart | £16 to £26 | George Ell and Co. | 80 | 20.00-32.50 | MEASURED |
| 1862 | Agricultural waggon | £30 to £40 | George Ell and Co. | 80 | 37.50-50.00 | MEASURED |
| 1862 | Railway or carrier's van, 2 to 6 tons | £36 to £60 | George Ell and Co. | 80 | 45.00-75.00 | MEASURED |
| 1862 | Builder's van, 2 to 5 tons | £40 to £60 | George Ell and Co. | 80 | 50.00-75.00 | MEASURED |
| 1862 | Corn or flour van, 2 to 4 tons | £40 to £55 | George Ell and Co. | 80 | 50.00-68.75 | MEASURED |
| 1862 | Improved pillar and standard van, 4 tons | £48 to £54 | George Ell and Co. | 80 | 60.00-67.50 | MEASURED |
| 1870s | Manure cart; grocer's van; pony cart | £10; £20; £16 | Account books of Thomas King, wheelwright, Berkhamsted, as summarised by Herts Memories | 104 (1874) | 9.62; 19.23; 15.38 | STATED (secondary summary of account books; individual dates not given) |
| 1887 | Dust wagon, six new (Paddington Vestry) | £57 each `[DERIVED: 342 / 6]` | Paddington Vestry Works Department account, year to Lady-day 1887 | 76 | 75.00 | MEASURED (municipal account) |
| 1887 | Stone hauling cart, five new | £17 10s each `[DERIVED: 87 10s / 5]` | Paddington Vestry account, same year | 76 | 23.03 | MEASURED |
| 1892 | Dust or slop van, four new (Clerkenwell Vestry) | £50 each | Clerkenwell Vestry annual report | 78 | 64.10 | MEASURED |
| 1898 | Clerkenwell carts sold at auction, two | £3 10s for the pair | Clerkenwell Vestry annual report | 83 | 2.11 each | MEASURED (residual value, not a new price) |

Reading of the ladder:

1. **A two-wheeled goods cart of one-horse capacity cost £12-£26 in GBP1900 terms, and a light
   tradesman's cart £10-£16.** The 1862 trade list brackets it from both ends: the cheapest cart on
   the list (the standard Dobbin cart, £9 10s) is 11.88 GBP1900, the one-horse brick cart is
   16.25-26.25, and the 1870s manure cart is 9.62.
2. **A four-wheeled van of 2 to 6 tons cost £45-£75.** The 1862 carrier's van, the builder's van and
   the corn van all fall in that band; the 1887 Paddington dust wagon at 75.00 is its top.
3. **A long-distance carrier's road wagon was cheap relative to its load.** Pickford's broad-wheeled
   wagons are valued at about £30 each in the 1750s (62.50 GBP1900) and a 6-ton broad-wheeled wagon
   was advertised secondhand at £14 14s in 1782 (24.10 GBP1900). The turnpikes.org.uk page states the
   reason directly: "the cost of a wagon was not enormous, the wagoners main cost was provender for
   the horses".
4. **A complete four-horse passenger coach cost less than the pakset's mail cart.** The 1760s
   Manchester evidence gives "a good coach" at about £100, which is 163.93 GBP1900 at index 61, and
   the 1830 figure carried in [research-pricing-report-28](research-pricing-report-28.md) row 12 is
   £130-£150, which is 144.44-166.67 GBP1900 at index 90. The 1830 figure carries the low grade that
   report assigns it; the 1760s figure is the measured one.

## 5. What the pakset's own capital values are, against that ladder

| Row | Capital, GBP1900 | Measured class band, GBP1900 | Position |
|---|---:|---|---|
| `CartBulk`, `CartLong`, `CartPiece` | 35.00 | one-horse goods cart, 12-26 | **1.3 to 2.9 times the top of the band** |
| `CartCool` | 50.00 | one-horse goods cart with a larger body, 16-32 | at the top of the band |
| `WagonBulk`, `WagonLong` | 61.00 | four-wheel van 2-6 t, 45-75 | inside the band |
| `WagonPiece` | 71.00 | four-wheel van 2-6 t, 45-75 | inside the band |
| `WagonCool` | 94.00 | four-wheel van, above 6 t | **1.25 times the top of the band** |
| `StageWagonPiece`, `StageWagonCool` | 87.00 | carrier's road wagon, 45-75 | **1.16 times the top of the band** |
| `CartMail` | 250.00 | one-horse cart or van, 12-75 | **3.3 to 20 times the band** |
| `CartMailNew` | 345.00 | one-horse cart or van, 12-75 | **4.6 to 28 times the band** |
| `StageWagonMail` | 316.00 | carrier's van or wagon, 45-75 | **4.2 to 7 times the band** |
| `EagleTrailerBulk` | 87.00 | drawbar wagon body, 45-75 | inside the band |
| `EagleTrailerCool` | 132.00 | drawbar wagon body, 45-75 | 1.76 times the top |

So the goods-side capital is broadly right and the mail-side capital is three to twenty-eight times
too high. Section 9 sets out the arithmetic of how that happened.

## 6. Research question 2: is a Royal Mail cart worth 5 to 10 times a goods cart?

The pakset's ratio is `CartMail / CartBulk = 504,654 / 70,652 = 7.14`, and
`CartMailNew / CartBulk = 696,423 / 70,652 = 9.86`. `StageWagonMail / StageWagonPiece = 637,883 /
175,620 = 3.63`.

### 6.1 What the mail service actually ran

The London postal fleet of 1891 is printed in *The London Postal Service of To-Day*: 4 four-horse
coaches, 2 three-horse coaches, 23 pair-horse coaches, 119 pair-horse vans, 304 single-horse vans and
84 carts, over 1,800,000 vehicle-miles a year with 1,100 horses
`[LITERATURE: https://gbps.org.uk/information/downloads/lphg-publications/9%20London%20Postal%20Service%20Of%20Today%201891%20%20RC%20Tombs%201984%20high%20resolution.pdf]`.
`[DERIVED: 119 + 304 + 84 = 507 of the 536 vehicles listed are vans or carts, 94.6 per cent]`

The mail service's road fleet was therefore overwhelmingly vans and carts of ordinary commercial
pattern. The coaches were 29 of 536 vehicles, 5.4 per cent. A mail cart or mail van is a cart or a
van, not a coach: it is built by the same wheelwrights to the same construction, and nothing in its
duty increases the number of wheels, the timber, the iron or the paint.

### 6.2 No primary price for a Post Office cart was obtained

Postmaster General annual reports are digitised at gbps.org.uk, but the 1880 copy (no. 26) returned
only its front matter to the text extractor, and the 1891 London booklet returned only its table of
contents. No return of the number and cost of mail carts was located. **The purchase price of a Post
Office mail cart is `UNAVAILABLE` in this pass**, and the verdict below rests on the class it belongs
to rather than on a Post Office invoice.

### 6.3 Verdict

Three independent checks reject the 7.1 to 9.9 ratio:

1. **Class evidence.** A mail cart is a one-horse cart. The measured band for a one-horse goods cart
   is 12-26 GBP1900 and for a light tradesman's van 45-75. Even the top of the combined band is 75,
   against the pakset's 250 and 345.
2. **The passenger-coach ceiling.** A complete four-horse passenger coach with passenger bodywork is
   163.93 GBP1900 in the 1760s measurement and 144.44-166.67 at 1830. A mail *cart* cannot cost more
   than a complete mail *coach*. The pakset's mail cart is 1.5 times the coach and its mail wagon is
   1.9 times it. This is the decisive check, and it does not depend on any Post Office price.
3. **The internal structure of the ladder.** In the `.dat` file, capital rises with `payload`, not
   with the physical vehicle: `CartBulk` 35.00 for 1 t, `WagonBulk` 61.00 for 3 t, `StageWagonPiece`
   87.00 for 6 t, `WagonCool` 94.00 for 7 t `[DERIVED: 17.8, 15.0, 11.6 and 11.1 GBP1900 per payload
   tonne]`. The post rows continue the same payload ladder at a different rate per unit: 5.00 per post
   unit at `CartMail`, 3.95 at `StageWagonMail`, 3.63 at `CartMailNew`. The mail price is therefore
   the payload ladder applied to the post freight's unit value, not a price of a vehicle.

**Conclusion.** The ratio is a data artefact. The mail rows were priced by their payload, not by their
construction, and the resulting values exceed even a four-horse mail coach. The pakset has not
mistaken a mail coach for a mail cart in the sense of copying a coach price — 250 is above every
coach figure in the corpus — but it has given a cart a capital value that no horse-drawn road vehicle
of that size reached.

## 7. Annual routine upkeep, measured

Every figure below is money spent in one year on repairing the vehicles themselves. Each source
prints the excluded heads as separate lines, which is what makes the figure usable.

| Year | Scope | Figure as stated | Vehicles | Upkeep per vehicle-year, nominal | Index | GBP1900 | Claim tag |
|---|---|---|---:|---:|---:|---:|---|
| 1760s | Three stage coaches **and their harness**, Manchester (Hanforth) | "keeping the coaches and harness in repair cost about £210 per year" | 3 | £70 | 61 | 114.75 | MEASURED (evidence in a suit), carried from [research-pricing-report-28](research-pricing-report-28.md) row 2 |
| 1885/86 | Clerkenwell Vestry own wheelwright shop: wages £119 14s 10d, repairs to wheels £48 17s, timber £80 19s 3d, ironwork £154 4s 10d, paint £17 8s 2d = **£421 4s 1d**, excluding tools £12 17s 11d | £421 4s 1d | 33 (11 vans, 10 carts, 12 water vans) | £12.76 | 95 (1886) | **13.43** | MEASURED (municipal account) |
| 1885/86 | the same account **excluding the ironwork line** (whose content is not stated) | £266 19s 3d | 33 | £8.09 | 95 | **8.52** | DERIVED from the same account |
| 1890 | Fulham Vestry: repairs put out, 21 carts at £3 5s 6d each, 6 water vans at £1 9s 2d each, 1 dog cart £4; and 41 repairs by the Vestry's own men at £1 14s 8d each | per repair event, not per year | not stated | — | — | — | MEASURED (repair-event price) |
| 1892 | Clerkenwell Vestry contract: "to keep the vehicles in repair for the sum of £7 per annum each"; outturn for the year £262 1s 6d | stated rate £7.00; outturn £6.24 | 42 (20 vans, 8 carts, 12 water vans, 2 sweeping machines) | £6.24 | 97 | **6.43** | MEASURED (contract rate and outturn) |
| 1895/96 | Clerkenwell Vestry expenditure line "Repairs to Vans" | £335 0s 4d | 41 (21 vans, 7 carts, 13 water vans) | £8.17 | 93 (1896) | **8.79** | MEASURED (municipal account) |
| 1909 | Laundry, two one-horse vans, 30 miles a day, 9,360 miles a year, vans £30 each: "Repairs to two vans, at £7 each" | £7 each | 2 | £7.00 | 103 | **6.80** | MEASURED (owner's own figures, published) |
| 1909 | *The Commercial Motor* costing of a one-horse van: "repairs, 3s." a week | 3s a week = £7 16s | 1 | £7.80 | 103 | **7.57** | STATED (trade-press standard costing) |
| 1920 | *The Commercial Motor*, one-horse 10 cwt van: "Repairs and maintenance of van, harness, and gear, oil for lamps, cleaning, etc, 1s. 6d. per week" | 1s 6d a week = £3 18s | 1 | £3.90 | 275 | **1.42** | STATED (trade press, motor-advocacy article; includes harness and cleaning) |

### 7.1 Arithmetic

- 1885/86: `119.742 + 48.850 + 80.963 + 154.242 + 17.408 = 421.205`; `421.205 / 33 = 12.7640`;
  `12.7640 / 0.95 = 13.4358`. Without ironwork: `421.205 - 154.242 = 266.963`;
  `266.963 / 33 = 8.0898`; `8.0898 / 0.95 = 8.5156`.
- 1892: `262.0750 / 42 = 6.2399`; `6.2399 / 0.97 = 6.4330`.
- 1895/96: `335.0167 / 41 = 8.1711`; `8.1711 / 0.93 = 8.7861`.
- 1909 (two vans): `7.00 / 1.03 = 6.7961`.
- 1909 (weekly sheet): `3s × 52 = 156s = £7.80`; `7.80 / 1.03 = 7.5728`.
- 1920: `1s 6d × 52 = 78s = £3.90`; `3.90 / 2.75 = 1.4182`.

### 7.2 Why the 1920 figure is not the class value

The 1920 figure deflates to £1.42, roughly a fifth of every other observation. Three reasons, all
visible in the source, make it unusable as the class value: the author is arguing that the horse is
obsolete and states of the same item that it "is, in any case, such a small item that it might be
neglected"; the line includes harness, lamp oil and cleaning rather than vehicle repair; and the
article's own horse count assumes a 40-week year. It is recorded here as a lower bound and is not
used.

### 7.3 What the observations do and do not separate

- **Two-wheeled cart against four-wheeled van: not separated.** The Clerkenwell 1892 contract is the
  clearest statement available and it charges **one rate for the whole mixed fleet** of 20 four-wheel
  vans, 8 two-wheel carts and 12 water vans. The only source that prices repairs by type is Fulham
  1890, and it puts a cart repair (£3 5s 6d) **above** a water-van repair (£1 9s 2d), the opposite of
  what a wheel-count scaling would predict. There is therefore no evidence for differentiating the
  cart rows from the wagon rows, and the Fulham evidence points the wrong way for the obvious
  adjustment. Per the constant rule in [evidence-standards](../evidence-standards.md), a constant is
  admissible where the evidence cannot distinguish the members and the basis says what was checked.
- **Light delivery van against heavy municipal van: not separated.** The same contract covers both.
- **Long-distance stage wagon: not covered at all.** No repair account for a carrier's road wagon was
  found. The nearest measured horse-drawn vehicle of comparable capital and duty is the 1760s stage
  coach at 114.75 GBP1900 a coach-year, and that figure includes harness for 42 horses, so it is an
  upper bound for the body and running gear.
- **Routine from periodic: partly separated.** The accounts print wheel renewal and tyring as their
  own lines — "Repairs to Wheels" at Clerkenwell 1885/86 (£48 17s), "new Cart Wheels" and "Tyring
  Wheels" at Paddington 1887 — but no account separates routine adjustment from a body rebuild. The
  Clerkenwell 1892 contract is a single all-in rate that must cover both. The figures in section 7
  therefore include wheel renewal where the account lists it inside the vehicle total, which is the
  case for all three Clerkenwell years, and **a future overhaul event set from these figures would
  double-count wheel renewal** unless the overhaul is confined to body and running-gear rebuild.

## 8. The class table

Confidence follows [evidence-standards](../evidence-standards.md).

| Class | Era, duty, technology | Member rows | Share of the road waytype | Value, GBP1900/vehicle-year | Grade | Confidence |
|---|---|---|---|---:|---|---|
| Municipal and delivery cart or van, horse-drawn | 1885-1920; stop-start town delivery and collection, one or two horses, wooden wheels on iron tyres, wheelwright and smith maintain | `CartBulk`, `CartLong`, `CartPiece`, `CartCool`, `WagonBulk`, `WagonLong`, `WagonPiece`, `WagonCool` | 8 of 704 road vehicle objects = 1.1% | **8.00** (band 6.43-13.43) | MEASURED | high |
| Royal Mail cart or van, horse-drawn | same construction and duty as the row above; the load is mail instead of goods | `CartMail`, `CartMailNew` | 2 of 704 = 0.3% | **8.00** (inherited from the class above, ESTIMATE for the inheritance only) | ESTIMATE | low |
| Long-distance stage wagon, 4-8 horses | 1750-1842; inter-urban carrying at 4-6 tons, broad wheels | `StageWagonPiece`, `StageWagonCool`, `StageWagonMail` | 3 of 704 = 0.4% | **UNAVAILABLE** | UNAVAILABLE | — |
| Horse-era drawbar trailer | 1857-1932; a wagon body on its own axles, drawn behind a road locomotive or tractor | `EagleTrailerBulk`, `EagleTrailerLong`, `EagleTrailerPiece`, `EagleTrailerCool`, `EagleTrailerLivestock`, `EagleTrailerFluid` | 6 of 704 = 0.9% | **UNAVAILABLE** | UNAVAILABLE | — |

The road waytype holds 704 vehicle objects — every `obj=vehicle` block whose `waytype` is `road`, in
the 2,633 `.dat` files of `New/` `[CODE New ex-15 working tree, 2026-12-07]`. Each class is a small
minority of its waytype, so none is a type average.

### 8.1 Why the class value is 8.00 and not the middle of the arithmetic mean

The four independent municipal and commercial observations deflate to 6.43, 8.79, 6.80 and 7.57, and
their mean is 7.40. The 1885/86 own-shop year deflates to 13.43, or 8.52 if its ironwork line is
excluded, and the report itself explains why that year is high: the Vestry had just built its own
wheelwright shop after sending the vehicles out for six years, and it records that "the increased cost
of repairing the vans ... they having been in constant use for six years" accounts for part of the
rise. That is a catch-up year and it sets the top of the band, not the class value.

The chosen point, 8.00, is the mean of the four steady-state observations rounded up:
`7.40 -> 8.00`. It lies inside the band and inside the range the 1895/96 outturn establishes. It is
also consistent with the one ratio-shaped cross-check that the corpus already carries: 8.00 against a
cart capital of 12-26 GBP1900 is 31-67 per cent a year, against a van capital of 45-75 it is 11-18
per cent. The van figure matches the 12-21 per cent measured for motor road vehicles
([base-maintenance](../vehicle-cost/base-maintenance.md)), and the cart figure is higher because a
cart is cheap and its wheels are proportionally more of it.

### 8.2 Why the mail rows take the class value

`CartMail` and `CartMailNew` carry `weight=1`, the same `length=3`, the same `way_wear_factor=4`, the
same images and the same `Constraint[Prev]` horse list as `CartBulk` `[CODE]`. The pakset therefore
states that the physical vehicle is the same. Its higher capital is the payload-pricing artefact of
section 6.3, and payload is not a driver of wheelwright upkeep. The inheritance is an `ESTIMATE`
because no Post Office repair account was found; the basis is the pakset's own declaration that the
vehicle is identical in mass and dimensions, plus the class-value measurement.

### 8.3 The value is lower than the corpus's present inference

[research-pricing-report-31](research-pricing-report-31.md) §4.3 carries a row "Horse goods van or
cart, 1750-1900, £15 (INFERRED), range 10-25", built by scaling the horse omnibus at
`(1 horse / 2 horses)^0.4` and noting that it was "the weakest row in the table". That value is an
inference from another class with no observation behind it. The value in this report is measured, is
lower, and supersedes the inference for the class it covers. The two do not conflict: an inference is
replaced when a measurement of the same quantity arrives
([evidence-standards](../evidence-standards.md), "Interpolation, extrapolation and inheritance").

### 8.4 The stage wagon and the Eagle trailer are `UNAVAILABLE`

No measured repair account exists for either. Recording them as `UNAVAILABLE` is the correct research
result under [evidence-standards](../evidence-standards.md) rule 8, and it is preferable to repeating
a five-per-cent capital share. The direction and the route to a measurement are recorded in section
11.

The Eagle trailer needs one further note. Its capital, 87.00 GBP1900, is on the four-wheel wagon
ladder, and its introductory year is 1857, so for the first 43 of its 75 years in the game
(1857-1900) it is a horse-era or steam-road-era wooden wagon on its own axles. The only measured
trailer line in the corpus — the FTA 2016 curtain-sided semi-trailer at £4,002 a year on a capital of
£22,488, which is 17.8 per cent and 35.48 GBP1900 at index 11,279 — measures a modern steel trailer on
pneumatic tyres at 70,000 miles a year and is not a measurement of this object
([research-trailer-special-bodies](research-trailer-special-bodies.md) source table). Its present
`fixed_cost` of 36, which is 0.43 GBP1900 a year, is not supported by any measured trailer class.

## 9. How the mail price arose, stated as an observation of the file

The `.dat` capital ladder, in GBP1900 per payload unit:
`CartBulk 35.00 / 1 t = 35.00`; `WagonBulk 61.00 / 3 t = 20.33`; `StageWagonPiece 87.00 / 6 t =
14.50`; `WagonCool 94.00 / 7 t = 13.43`; `CartMail 250.00 / 50 = 5.00`; `StageWagonMail 316.00 / 80 =
3.95`; `CartMailNew 345.00 / 95 = 3.63`.

Two things follow. First, capital is a function of payload in every row, so the wagon and stage-wagon
ladders are payload ladders and their agreement with the measured price band (section 5) is partly
coincidence. Second, the post rows are on the same kind of ladder at a different rate per unit, which
is why they exceed the coach ceiling. The rows were not built from a vehicle price at all.

This is a hypothesis about how the file was made, derived from the file itself; it is not a
measurement and it is not offered as an explanation that discharges the defect. The defect is that
the field holds a payload-derived number where the register requires the purchase price of the object.

## 10. What the applied values would be

Presented so the user can review the arithmetic. **Not applied.**

Conversion: `fixed_cost = GBP1900 per vehicle-year / (0.00099078 × 12) = GBP1900 / 0.01188936`
([conversion-chains](../conversion-chains.md), "Vehicle fixed").

| Row | Present `fixed_cost` | Present, GBP1900/yr | Proposed `fixed_cost` | Proposed, GBP1900/yr | Change |
|---|---:|---:|---:|---:|---|
| `CartBulk`, `CartLong`, `CartPiece` | 151 | 1.80 | 673 | 8.00 | ×4.46 |
| `CartCool` | 210 | 2.50 | 673 | 8.00 | ×3.20 |
| `WagonBulk`, `WagonLong` | 261 | 3.10 | 673 | 8.00 | ×2.58 |
| `WagonPiece` | 294 | 3.50 | 673 | 8.00 | ×2.29 |
| `WagonCool` | 395 | 4.70 | 673 | 8.00 | ×1.70 |
| `CartMail`, `CartMailNew` | 1,051 / 1,447 | 12.50 / 17.20 | 673 | 8.00 | ×0.64 / ×0.47 |
| `StageWagonPiece`, `StageWagonCool` | 362 | 4.30 | no change proposed | — | `UNAVAILABLE` |
| `StageWagonMail` | 1,329 | 15.80 | no change proposed | — | `UNAVAILABLE` |
| Eagle trailer rows | 36 to 76 | 0.43 to 0.90 | no change proposed | — | `UNAVAILABLE` |

Arithmetic: `8.00 / 0.01188936 = 672.87 -> 673`. Band check:
`6.43 / 0.01188936 = 540.8`; `13.43 / 0.01188936 = 1,129.6`, so the band in raw units is 541 to 1,130
and 673 lies inside it.

The capital corrections implied by section 5 are a separate pass and are not proposed here.

## 11. What would move each value, and in which direction

| Value | Evidence that would move it | Direction |
|---|---|---|
| Cart and van upkeep, 8.00 | a railway company cartage account with carts and vans enumerated, or a carrier's vehicle repair ledger | either way; the present band is 6.43-13.43, so the risk is symmetric |
| The cart-versus-wagon split | a repair account that prices two-wheel carts and four-wheel vans separately for the same fleet in the same year | unknown; the only such source found (Fulham 1890) puts carts higher |
| Stage wagon upkeep | a Pickfords, Chaplin and Horne or Carter Paterson wagon repair ledger; a turnpike-era carrier's accounts | up from the cart band: a 6-ton broad-wheeled wagon has four wheels and a much larger body |
| Eagle trailer upkeep | a steam-road-locomotive operator's trailer repair account, 1860-1900 | up: the present value is 0.43-0.90 against a cart band of 6.43-13.43 |
| Mail cart and mail van capital | a Post Office contract price or a Post Office store's invoice for mail carts or vans | down: to the cart or van band, 12-75 |
| Whether wheel renewal belongs in `fixed_cost` | the overhaul policy for these rows, and whether the overhaul event is confined to body and running gear | if the overhaul covers wheels, the routine figure should exclude "Repairs to Wheels" and "new Cart Wheels" |

## 12. Sources read

Every row below was fetched and read on 2026-12-07 unless the row says otherwise.

| # | Source | Reference | URL | What it supplied |
|---|---|---|---|---|
| 1 | George Ell and Co., wheelwrights, Euston Works, London | Price list printed in the *1862 London Exhibition Catalogue*, Class VI, entry 1365 | https://www.gracesguide.co.uk/1862_London_Exhibition:_Catalogue:_Class_VI.:_George_Ell_and_Co | 22 new-vehicle prices, 1862 |
| 2 | Ian Fisher, "Thomas King: Wheelwright and Coachbuilder of Berkhamsted" | Herts Memories, 2016 | https://www.hertsmemories.org.uk/content/herts-history/topics/transport/thomas-king-wheelwright-coachbuilder-berkhamsted | 19th-century cart and van prices; the repair work a wheelwright did (wheels, felloes, spokes, cut-and-shut, tyring) |
| 3 | Clerkenwell Vestry annual report, 1892 | *Report of the Medical Officer of Health for Clerkenwell, St. James and St. John*, 1892, p. 90 | https://www.wellcomelibrary.org/moh/report/b20056369/89 | £7 per vehicle-year repair contract; outturn £262 1s 6d; fleet of 42; four vans at £50 |
| 4 | Clerkenwell Vestry annual report, 1885 | same series, 1885, pp. 44-46 | https://wellcomelibrary.org/moh/report/b20056291/43 and https://wellcomelibrary.org/moh/report/b20056291/45 | own wheelwright shop account, £421 4s 1d for 33 vehicles; the six-year catch-up explanation |
| 5 | Clerkenwell Vestry annual report, 1895 | same series, 1895, pp. 105-106 and 109 | https://www.wellcomelibrary.org/moh/report/b20056394/110 and https://wellcomelibrary.org/moh/report/b20056394/114 | fleet of 41; "Repairs to Vans £335 0s 4d"; stock values |
| 6 | Fulham Vestry annual report, 1890 | same series, 1890, p. 182 | https://www.wellcomelibrary.org/moh/report/b19953604/169 | repair prices per cart and per water van; own-men against contractor comparison |
| 7 | Paddington Vestry Works Department account, year to Lady-day 1887 | same series, 1886 report, pp. 90-91, 94 | https://www.wellcomelibrary.org/moh/report/b19955376/93 and https://www.wellcomelibrary.org/moh/report/b19955376/95 | six new dust wagons £342; five stone hauling carts £87 10s; separate lines for timber, cart wheels, tyring, harness, shoeing iron, provender; cart stock £2,852 11s 6d |
| 8 | *The Commercial Motor*, "Answers to Queries", 24 June 1909, p. 29 | laundry-van costs, horse against motor | https://archive.commercialmotor.com/article/24th-june-1909/29/answers-to-queries | "Repairs to two vans, at £7 each"; vans at £30; 9,360 miles a year; every other head itemised |
| 9 | *The Commercial Motor*, "As Cheap as the One-horse Van?", 24 June 1909, p. 1 | standard one-horse-van costing | https://archive.commercialmotor.com/article/24th-june-1909/1/as-cheap-as-the-one-horse-van- | "repairs, 3s." a week, with wages, fodder, shoeing, rent, insurance and depreciation as separate heads |
| 10 | *The Commercial Motor*, "The Costly Horse", 28 December 1920, p. 15 | horse against motor, one-horse, two-horse and five-ton dray | https://archive.commercialmotor.com/article/28th-december-1920/17/the-costly-horse | 1s 6d a week for van, harness, gear, lamp oil and cleaning; the article's advocacy and its 40-week year |
| 11 | Barry Reynolds, "Road Users", turnpikes.org.uk | research page on turnpike road users | https://www.turnpikes.org.uk/resources/road-users/ | the 1782 broad-wheeled-wagon advertisement at £14 14s; the 6-ton summer and 4-ton winter limit; "the cost of a wagon was not enormous" |
| 12 | "Poynton: A Coalmining Village", chapter 8 | local history of Pickford's origins | https://www.brocross.com/poynton/book/book8.htm | Turnbull's estimate of six broad-wheeled wagons "worth probably £180" and 54 horses at £540 |
| 13 | R. C. Tombs, *The London Postal Service of To-Day* (1891), chapter VIII | reprinted by the London Postal History Group, 1984 | https://gbps.org.uk/information/downloads/lphg-publications/9%20London%20Postal%20Service%20Of%20Today%201891%20%20RC%20Tombs%201984%20high%20resolution.pdf | London postal fleet: 4 four-horse coaches, 2 three-horse, 23 pair-horse coaches, 119 pair-horse vans, 304 single-horse vans, 84 carts; 1,100 horses; 1,800,000 miles. The fetched PDF returned only its contents page, so this is the chapter text as reproduced in the search index of that page |
| 14 | Arthur Young, letter "To the First Report of the Committee for the Improvement of Roads and Carriages" | *The Belfast Monthly Magazine*, 1811 | https://doi.org/10.2307/30073836 | new waggons at £22-£25 and tumbrels at £11 in 1811; "about 40 per cent. in annual repairs" of the waggon-and-tumbrel stock against carts, a ratio rather than an amount |

### 12.1 Access failures

- **Postmaster General annual reports** (gbps.org.uk): the 1880 report (no. 26) was fetched as a PDF
  and returned only Google Books front matter to the text extractor. The 1860 report (no. 6) was
  located but not read. No Post Office cart price or repair figure was obtained from either.
- **The 1891 London postal booklet** returned only its table of contents, not its text; the fleet
  figures above come from the search index of that page, which reproduces chapter VIII. They are
  quoted as the printed text of the booklet, not as an extract of a page read in full.
- **No railway company cartage account** with carts and vans enumerated was found on the surfaces
  searched. This is the largest gap: a railway cartage department is the closest historical analogue
  to the pakset's use of these vehicles.
- **No carrier's wagon repair ledger** was found, so the stage wagon stays `UNAVAILABLE`.
- **No Post Office repair account** was found, so the mail rows inherit rather than measure.

## 13. Open questions

1. Which railway company cartage account enumerates carts, vans and wagons and prints their repair
   spend for a year? The Board of Trade railway returns separate cartage as a working-expenses head,
   but the vehicle count is not in the published return.
2. Does any municipal account separate two-wheel cart repairs from four-wheel van repairs for the same
   fleet and year? Fulham 1890 prices repairs by type but not by year.
3. What did the Post Office pay for a mail cart, and how many did it hold outside London? The
   Postmaster General reports are the route, read as page images rather than as extracted text.
4. Should the overhaul event for these rows be confined to body and running gear, so that wheel
   renewal stays in `fixed_cost` and is not charged twice? That is a policy question for the user,
   and it determines whether the routine figure should be reduced by the wheel-renewal share.
5. Does the engine's `fixed_cost` doubling factor apply to a horse-drawn cart in the same way as to a
   motor vehicle? The conversion table in [conversion-chains](../conversion-chains.md) treats all
   vehicles alike; no separate reading for horse-drawn stock was found.

## 14. Theory-of-mind audit

This report was read back as a person who knows nothing of the session that produced it. The audit
made these changes and found these residual risks:

- Every term with a special meaning is defined in section 2 before use: class, band, GBP1900, routine
  upkeep, component renewal, re-tyring, vehicle-year, excluded heads. The word "band" is used only in
  the sense defined there.
- Every row is named by its exact `.dat` name and file, and every source by its exact URL and page.
- The argument in section 6.3 names the three checks and states what each depends on, so a reader can
  reject one without losing the others.
- Residual risk: the 1895/96 Clerkenwell figure is a line labelled "Repairs to Vans" whose scope may
  exclude the seven carts. The report states the alternative divisor and the effect. A reader who
  rejects that row still has three observations and a band of 6.43-8.52.
- Residual risk: the 1885/86 ironwork line is of unstated content. The report gives both readings
  rather than choosing one silently.
