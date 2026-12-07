---
status: record
verified: New working tree 2026-12-07; the 148-row detector scan of New/**/*.dat, 2026-12-07
---
# Recurring cost is not a share of capital

**Covers**: the derivation of every recurring-cost field in the pakset: a way's
`maintenance`, a building's `maintenance`, a vehicle's `fixed_cost` (and
`fixed_maintenance`), a way object's and a tunnel's `maintenance`. It states the field
quantities, the rule that each must be measured on its own physical driver, the
2026-11-25 to 2026-12-07 failure that violated the rule across the pakset, and the
automated detector that now refuses it.

Read this before deriving or changing any recurring-cost value, and before accepting a
research report that expresses one as a percentage of a capital value.

## The two quantities

- **Capital** (`cost` in a `.dat`) is a one-off amount: the construction or purchase
  price of the asset. It is paid once when the asset is created and again only when the
  asset is replaced.
- **Routine maintenance** (`maintenance`, and a vehicle's `fixed_cost`) is a recurring
  amount: the time-based upkeep that keeps an existing asset serviceable without
  replacing it. For a way it is inspection, patrol, drainage, fencing, vegetation
  control, patching and adjustment, per kilometre per month. For a building it is
  cleaning, repair and servicing, per object per month.

The engine charges replacement separately. A way is replaced by `weg_t::renew()` when
its `wear_capacity` is exhausted, at the way object's capital value; a vehicle's heavy
works are charged through the overhaul fields. Routine maintenance and replacement are
therefore **two different quantities charged by two different engine paths**, and a
value that includes replacement double-charges it.

## The rule

1. **Measure the recurring quantity on its own driver.** The drivers of routine upkeep
   are the extent of the asset (route kilometres, track kilometres, square metres of
   pavement, number of objects), the traffic it carries, the number of components that
   need attention (joints, drainage outfalls, fences, signals, lifts), and the
   maintenance regime of the era (manual length gangs, mechanised tamping, modern
   inspection and safety standards). Capital is not a driver of any of these.
2. **Write the value as a rate per driver-year**: pounds per route-kilometre-year,
   per track-kilometre-year, per square-metre-year, or per object-year. The `.dat`
   field holds that rate after the conversion in
   [conversion-chains](conversion-chains.md).
3. **A share of capital may be used only where the evidence establishes a scaling law
   for that specific asset type** — at least two observations of the same class in
   which capital changed and the recurring cost changed in proportion, with the other
   drivers held equal. A single observation of a ratio, or a band of ratios across
   different asset types, is not a scaling law and does not license the form.
   Where the evidence is missing, a scaling law may be **inferred** only after a
   thorough analysis of that specific asset type. The inference states what was
   examined, why the class is homogeneous in the driver, and what would overturn it;
   it is graded `ESTIMATE` and is not a measurement. It may not be used to generalise
   from one asset type to another.
   The one capital-proportional relationship that is a scaling law by construction is
   the replacement of a fraction of an asset — an overlay, a joint reseal, a component
   renewal — because the cost is the cost of replacing part of the asset's value. That
   is a **renewal provision** and belongs in the wear and replacement model, not in
   `maintenance`.
4. **No routine-maintenance field in this pakset currently meets rule 3.** The corpus
   contains no scaling law for routine upkeep of a way, a building, a tunnel or a
   guideway. Every existing ratio-based maintenance value is therefore an unverified
   estimate, not a derivation, until a measured per-driver rate replaces it.
5. **Where no measurement of the recurring quantity exists, the field is
   `UNAVAILABLE`.** The value is not manufactured by multiplying capital by a
   plausible-looking rate. The engine default applies and the gap is recorded.

## A ratio at a point is not a scaling law

An observation that "asset class X at company Y in year Z spent n per cent of its
capital on upkeep" establishes exactly one fact: the ratio at that observation. It does
**not** establish that upkeep rises in proportion when capital rises. Any pair of
numbers has a ratio; the ratio is therefore unfalsifiable at a single point and carries
no information about how upkeep responds to a change in capital.

To use capital as the driver of a recurring cost, the evidence must show **variation**:
at least two observations of the same class in which capital changed and upkeep changed
in proportion, with the other drivers (extent, traffic, components, regime) held equal.
A band of ratios across *different* asset types does not satisfy this, because the
variation is in the type, not in the capital.

The counterfactual to ask is: **if this asset cost 1.5 times as much to build and were
otherwise identical in extent, use, traffic and age, would its upkeep rise by 50 per
cent?** For routine upkeep the answer is no. For the replacement of a fraction of the
asset — an overlay, a joint reseal, a component renewal — the answer is yes, because
the cost is the cost of replacing part of the asset's value.

### The area bridge is an estimate, not a derivation

There is one relationship that looks like a licence and is not. If a class is
homogeneous in construction cost per unit of the real driver, then capital and upkeep
are both proportional to the driver, so the ratio is constant within the class:

```
upkeep = m x area      capital = k x area      therefore upkeep = (m/k) x capital
```

That algebra is correct, and it is still not a scaling law on capital: the driver is the
area, and the ratio only works while the object's capital per unit of area equals the
class value. It may therefore be used to reach a **class estimate** where nothing better
exists, provided the row names the driver, shows that the class is homogeneous in
capital per unit of the driver, and records the result as `ESTIMATE`, never as
`MEASURED` or `DERIVED`. It does not satisfy rule 3 and does not discharge the
obligation to find a measured per-driver rate.

### Differentiation follows the evidence's resolution

Two opposite errors are possible when a class has one measurement or a measured band.

- **Fabricated resolution.** Spreading the band across the members with a quantitative
  proxy the source does not contain — introduction year, capital value, an invented
  index — presents the band as if it were a measured series. It is not. A band is an
  uncertainty around one class value, not six values waiting to be assigned.
- **False uniformity.** Collapsing a heterogeneous class to one number asserts that the
  members are identical when they are not.

The correct treatment is a **small analytic adjustment** around the class central value,
justified by a named qualitative trait of the object. The trait must be real and its
direction physically defensible: a cast-iron plate way needs more joint attention than
a timber way; a tunnel is damper and harder to access than open air; granite setts need
constant re-setting where a tarred surface does not; a lightly trafficked branch needs
less attention than a heavy main line. The adjustment is small — the working limit is
±25 per cent, and each row states its factor and its reason — and the result stays
inside the measured band. The row is graded `ESTIMATE` where the trait, not a
measurement, does the differentiating.

The distinction is between *analytic inference from the object's own characteristics*
(admissible, small, stated) and *manufactured pseudo-data* (refused). A reader must be
able to see, on the row, which trait moved the value and by how much.

## The test

Ask of every recurring-cost value: **would this value change if the capital changed?**

- If yes, the value is not a measurement of maintenance. It is a rate applied to
  capital, and it is wrong whenever the capital is wrong, in the same direction and by
  the same proportion.
- If no, the value is a candidate measurement. It still has to name its driver, its
  source and its conversion.

A second question separates a level from a law: **does the evidence contain two
observations in which capital changed and upkeep changed in proportion?** If it does
not, capital is not an admissible driver, whatever the observed ratio.

The automated form is
[cost-balancing/audit_capital_proportional.py](cost-balancing/audit_capital_proportional.py).
It converts the raw maintenance field to its money rate, divides by the object's money
capital, and reports every row whose ratio is a round rate a designer would write down
(0.05, 0.1, 0.15, 0.2, 0.25, 0.5, 1, 1.5, 2, 5, 10, 15 per cent and the rest of the
list in the script). It exits 1 when it finds one. Run it after every pass that touches
capital or maintenance.

A pattern match is not proof of a capital share: a constant rate on a physical driver
coincides with a round percentage whenever the capital is the same class-ladder value.
The script therefore reads a reviewed register of explanations,
`cost-balancing/capital-share-explanations-2026-12-07.csv`, and reports every match as
either explained or unexplained; it exits 1 only while an unexplained match remains.
The register records, per row, whether the value is a constant rate per driver-unit-year,
an absolute measured rate, or an unverified per-kilometre estimate outside every pass.
It may not be used to silence a row nobody has looked at: a row the register does not
cover is reported as unexplained.

**The conversion hides the relationship.** The monthly maintenance factor is 24 times
the capital factor (0.00792622 against 0.00396311 for a way; 0.01188936 against
0.00049539 for a scaled building). A value that is 1.5 per cent of capital a year
therefore appears in the raw files as **0.0625 per cent of the capital column**. A
reader comparing the two columns by eye cannot see it, which is why the defect survived
several audits.

## The 2026 failure

Between 2026-11-25 and 2026-12-07 the cost-balancing programme derived the maintenance
of the road, air, tram and maglev families as a fixed percentage of each row's capital,
and derived the depot, station, signalbox, tunnel and roadsign maintenance the same way.
The method was stated as a principle in
[cost-balancing/research-pricing-report-58](cost-balancing/research-pricing-report-58.md)
§11.4:

> "The rate must be a percentage of the object's own capital, because that is the only
> form that survives a capital correction and preserves the ratio between the
> materials."

That sentence is exactly backwards. A rate on capital is the one form that **cannot**
survive a capital correction: it guarantees that the maintenance moves with the capital,
whether or not the physical upkeep has changed.

### What the way values actually are

Every road, air, tram and maglev maintenance value in `New/ways/` was a round share of
the row's class capital, measured in money per year:

| Object | `maintenance` raw | £1900/km-year | Class capital £1900/km | Share of capital |
|---|---:|---:|---:|---:|
| bridleway, both dirt roads | 32 | 3.04 | 100 | 3.04% |
| MacAdam road | 105 | 9.99 | 833 | 1.20% |
| cobblestone road | 1,262 | 120.03 | 6,000 | 2.00% |
| tarmac road | 515 | 48.98 | 1,072 | 4.57% |
| tarmac city road | 631 | 60.02 | 1,875 | 3.20% |
| concrete road | 620 | 58.97 | 23,766 | 0.25% |
| city road | 1,388 | 132.02 | 26,406 | 0.50% |
| hot-rolled asphalt and SMA roads (six rows) | 831 | 79.04 | 15,844 | 0.50% |
| motorway (two rows) | 1,388 | 132.02 | 26,377 | 0.50% |
| grass runway | 105 | 9.99 | 763 | 1.31% |
| grass taxiway | 74 | 7.04 | 575 | 1.22% |
| asphalt runway | 1,199 | 114.04 | 22,757 | 0.50% |
| asphalt taxiway | 904 | 85.98 | 17,161 | 0.50% |
| concrete runway | 2,586 | 245.97 | 98,440 | 0.25% |
| concrete taxiway | 1,325 | 126.03 | 50,314 | 0.25% |
| tram, 41 lb rail | 446 | 42.42 | 2,486 | 1.71% |
| tram, 98 lb rail | 526 | 50.03 | 3,100 | 1.61% |
| maglev guideway, at grade | 2,019 | 192.04 | 128,000 | 0.15% |

### The pakset-wide extent

The detector finds **148 recurring-cost rows** in `New/**/*.dat` that are round shares
of their object's capital:

| Object group | Rows | Share of capital |
|---|---:|---|
| Depots | 27 | 1.5% |
| Station buildings and extensions | 18 | 1.5%, 2%, 5%, 6% |
| Tunnels | 21 | 1.0% |
| Ways (road, air, tram, maglev, power) | 14 | 0.50% and 0.25% |
| Maglev ways | 6 | 0.15% |
| Roads and way objects | 34 roadsigns, 3 way objects | 10%, 12.5%, 15%; 2%, 3.5% |

## Why the checks passed

The band checks that were supposed to catch a wrong maintenance value compared the
applied value with a measured band. They passed, because the percentage had been chosen
to land on that band for the same capital value that the row carried:

- MacAdam: 1.2 per cent of £833 is £10.0, and the measured 1880 rural band's midpoint
  is £10.
- Hot-rolled asphalt: 0.5 per cent of £15,844 is £79, inside the measured band of £30-90.
- Motorway: 0.5 per cent of £26,377 is £132, the bottom of the 1982 age ladder of
  £125-310.

The agreement was therefore between the capital-derived value and a band that had been
used to choose the rate. It carried no independent information. This is the
**circular-check failure**: a check that re-derives the value from the same input it was
built from cannot detect an error in that input.

## Why the premise is false

The proposition that maintenance is proportional to capital is contradicted by the
measured evidence in four independent ways.

1. **Within a class, capital varies and maintenance does not.** A 55 lb/yard track
   costs about £1,278 a kilometre to install and a 95 lb/yard track about £1,750, a
   difference of 37 per cent. The measured routine upkeep of the class — North Eastern
   Railway, 1878, £29-60 a kilometre-year — is a single band for both. Routine upkeep is
   length-based, not weight-based.
2. **Across road classes, more capital goes with less upkeep.** A Victorian granite-sett
   street costs about £6,000 a kilometre to build and about £120 a kilometre-year to
   keep up, 2.0 per cent. A modern asphalt road costs about £15,844 and about £79 a
   kilometre-year, 0.5 per cent. The road that costs 2.6 times as much to build costs
   about a third less to maintain, because a sett surface needs constant re-setting and
   joint filling and an asphalt surface needs occasional patching.
3. **Concrete against asphalt is the same inversion.** Concrete pavement costs more to
   build, and needs joint resealing and occasional slab repair rather than frequent
   patching and resealing. Its absolute upkeep per square metre is lower, not higher in
   proportion to its price.
4. **The long series moves by a different multiple.** Railway way maintenance rose from
   about £45 a kilometre-year in 1878 to about £334 in 2015, roughly 7 times, while way
   capital rose about 15 times. The maintenance rise is explained by mechanised
   inspection, more lineside assets and the modern safety regime, not by the price of
   rail.

A fifth objection is internal to the engine: traffic-driven deterioration is already
charged through `wear_capacity` and `weg_t::renew()`. A capital-proportional maintenance
provision is a second charge for the same physical process.

## Why the error was not obvious

Five properties of the mistake made it hard to see, and each is worth stating because
each is a way the same mistake can recur.

1. **A ratio always fits at a single point.** For any observed upkeep M and capital K
   the value r = M/K exists and is correct at that observation. The value cannot be
   wrong until it is used to predict a *change*, and no change was tested. A level check
   can always pass; only a variation check can fail.
2. **The band check was circular.** The percentage was chosen from the band, and the
   band was then used to check the percentage. A check that re-derives the value from
   the same input cannot detect an error in that input.
3. **The conversion hid the ratio.** The monthly maintenance factor is 24 times the
   capital factor, so a value that is 1.5 per cent of capital a year appears in the raw
   files as 0.0625 per cent of the capital column. Reading the two columns side by side
   shows no relation.
4. **Professional practice lent it authority.** Building surveyors do budget upkeep as
   a percentage of reinstatement cost. That practice is a budgeting convention for a
   heterogeneous building stock, not a causal relationship, and it does not license the
   same form for a railway, a road or a canal.
5. **Nobody asked the counterfactual.** The question "if this cost 1.5 times as much to
   build and were otherwise identical, would its upkeep rise by half?" was never put.
   It would have exposed the premise immediately, because the measured comparisons
   answer it in the negative.

## What each family becomes under the rule

The classification below applies the two tests, not the earlier looser one. A family
that is already on an absolute per-driver rate is sound. A family that uses a class
ratio is sound only as the area bridge described above. A family that uses an invented
or unsuitable ratio is rebased.

| Family | Applied form | Verdict under rule 3 |
|---|---|---|
| Rail: £8.6, £44.5, £334 per km-year | absolute per route-kilometre-year, flat within class | **measured**, no capital relation: keep |
| Canal £33.9, power line £10.1 per km-year | absolute per kilometre-year | **measured**: keep |
| Signals and roadsigns | absolute per object-year: £5 semaphore, £15 incandescent, £1.10 LED | **measured**: keep (the ratio matches are coincidental: a £120 signal with £15 of upkeep is not a 12.5% relationship) |
| Station buildings and platforms | per passenger place-year and per platform-face metre-year | **repaired 2026-12-07**: a constant rate on the measured class ladder. [Pass](cost-balancing/recurring-cost-pass-2026-12-07.md) |
| Station extension buildings | per square-metre-year or per place-year | **repaired 2026-12-07**. [Pass](cost-balancing/recurring-cost-pass-2026-12-07.md) |
| Depots | per depot-year for one measured depot of a stated typical size | **single-point capital share, not a scaling law**: one observation for the class and no recorded driver, recorded plainly on every row as the weakest family in the 2026-12-07 pass. [Pass](cost-balancing/recurring-cost-pass-2026-12-07.md) |
| Tunnels | 1.5-2.5 times the plain-line rate of the same waytype and era band, by lining | **repaired 2026-12-07**, cross-checked against Network Rail's GBP 67.28 a metre-year aggregate. [Pass](cost-balancing/recurring-cost-pass-2026-12-07.md) |
| Electrification way objects | 2-3.5% of capital | **not a scaling law** and no measured per-track-kilometre series: `UNAVAILABLE`, audit item; the values are per-track-km component sums and are outside every pass |
| Maglev guideway | GBP 192 and 237 a track-km-year, from a published planning rate on the class structure capital | **estimate, repaired 2026-12-07**: a constant per track-km-year that does not move with the capital. [Pass](cost-balancing/recurring-cost-pass-2026-12-07.md) |
| Air pavements | 0.50% asphalt, 0.25% concrete of capital | **rebase** on the measured per-square-metre-year rates: asphalt 0.0034, concrete 0.0020, grass 0.0040 GBP1900/m²-year, overlay excluded |
| Tram permanent way | one class value from the measured band, GBP 47.50 a track-km-year | **repaired 2026-12-07**: the per-rail-weight ladder reproduced the capital slope and was withdrawn. [Pass](cost-balancing/recurring-cost-pass-2026-12-07.md) |
| Road pavements | 0.25-4.6% of capital, fitted to band midpoints | **rebase** on the measured rate per kilometre-year by class |
| Piers | the measured per-metre structure rate for the material, shared with the bridge of that material | **repaired 2026-12-07**: the capital is the structure, the upkeep is Cudworth's measured rate per metre-year, and neither is a share of the other. [objects/pier](objects/pier.md) |

Each class takes a measured rate per kilometre-year or per square-metre-year:

- **Rail.** Surrey Iron Railway 1820s £8.6; North Eastern Railway 1878 £29-60, midpoint
  £44.5; ORR 2015-16 £334, routine only. Cross-check: the British Railways 1958
  maintenance-of-way head gives about £348 a track-kilometre-year at 1900 prices. These
  are independent of capital and are flat within a class.
- **Road.** Unsurfaced £2-4; rural minor made road £5-8; rural main made road £5-15;
  tarred surface £45-65; urban street £60-150 routine; motorway £125-310 from the 1982
  age ladder. The modern asphalt and concrete classes have no direct routine rate in the
  corpus and are recorded as estimates, not as shares of capital.
- **Tram.** The Ministry of Transport 1930-31 return gives permanent-way maintenance and
  renewals out of revenue as 1.024d a car-mile, equivalent to £211.72 a track-kilometre
  year in 1930-31 money and £117.62 at 1900 prices. That is a combined charge; the
  routine component is the combined charge less the annualised renewal, and the renewal
  life is a stated assumption.
- **Air.** The only measured form is the overlay and joint-resealing cycle expressed
  against capital. No direct routine rate exists. The rows are therefore estimates and
  are labelled as such; they are not rescaled when a capital value is corrected.
- **Water.** Canal routine upkeep £62 a kilometre-year at 1938 prices, £33.9 at 1900.
- **Power lines.** About £650 a kilometre-year at 2015 prices, about £10.1 at 1900.

## Enforcement

- Project hard rule 21 in `AGENTS.md` binds every session.
- The detector `New/ai/cost-balancing/audit_capital_proportional.py` must report zero
  rows before a cost pass is applied.
- The field register in [evidence-standards](evidence-standards.md) defines
  `maintenance` as a rate on its own driver.
- A research report that proposes a percentage of capital as a maintenance value is
  refused, and the refusal is recorded in the pass document.

## Open questions

- Which road classes still lack a direct routine rate, and what measured source would
  close them? The modern asphalt and concrete classes are the two.
- Does a measured routine-only airfield maintenance series exist in any British airport
  account? The Valuation Office rates give pavement construction, not upkeep.
- Should the engine take a separate per-object renewal provision, so that overlay cycles
  are charged at the right event, rather than being folded into either maintenance or
  the way capital? This is an engine question, not a data question.
