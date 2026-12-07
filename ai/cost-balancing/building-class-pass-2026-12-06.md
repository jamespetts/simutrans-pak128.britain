---
status: draft
verified: New ex-15 working tree @ bf648f05b plus the 2026-12-06 building-class pass, the
  signalbox fixed-variable pass and the 2026-12-07 roadsign capital unit pass, 2026-12-07
---
# Building-class cost pass: signalling, stations and depots (2026-12-06)

**Covers**: the capital and maintenance corrections to the `Obj=building` and `Obj=roadsign` objects
that followed the examination of issues 177 and 178: signals and signalboxes, stations and bus
stops, depots, and the lineside maintenance rates. The pass writes `cost` and `maintenance` in 51
`.dat` files across `ways/`, `signalboxes/`, `stations/` and `depots/`, and the corresponding class
rows in `New/cost-balancing-capital.xlsx` and `New/cost-balancing-maintenance.xlsx`.

The research store is [measured-infrastructure.csv](measured-infrastructure.csv) and
`measured_infra.py`; the source reports are [research-pricing-report-9](research-pricing-report-9.md),
[research-pricing-report-12](research-pricing-report-12.md),
[research-pricing-report-14](research-pricing-report-14.md) and
[research-pricing-report-59](research-pricing-report-59.md). The field quantities and the claim tags
are in [../evidence-standards.md](../evidence-standards.md) and [../claim-tags.md](../claim-tags.md).

## Terms

- **Field quantity `cost`**: the purchase and construction price of the one object the `.dat`
  section represents, in real 1900 GBP. The engine scales it through the object's `set_scale` path
  and applies the price series that belongs to the object type.
- **Field quantity `maintenance`**: the annual upkeep of the object's fabric and fixed apparatus, in
  real 1900 GBP a year. The engine applies the same price series at the month change and the
  monthly factor 2.
- **Series**: the price index in `New/config/prices.tab` that the engine applies to the object.
  Ways, signals and roadsigns use `infrastructure`; buildings, including stations, signalboxes and
  depots, use `buildings` ([../prices-config.md](../prices-config.md)).
- **Scaled object**: an object whose descriptor is multiplied by `meters_per_tile / 1000` at load.
  At `meters_per_tile = 125` the factor is 0.125. Signals, signalboxes and station buildings are
  scaled. Depots are unscaled.
- **`.dat` conversion**: scaled object `cost = GBP 1900 x 2018.6167`; unscaled object
  `cost = GBP 1900 x 252.3`. The exact scaled factor is `1 / (0.396311 x 0.00125)`. An
  `Obj=roadsign` `cost` is in whole Simucredits, because `roadsign_writer_t::write_obj` stores it
  multiplied by 100, so a roadsign takes `GBP 1900 x 20.186`; see
  [roadsign-capital-unit-error-2026-12-06](roadsign-capital-unit-error-2026-12-06.md).

## The root causes

**Signals (issue 177) carried a unit error.** `roadsign_writer_t::write_obj` stores `cost` and
`signal_upgrade_cost` multiplied by 100, so a roadsign `.dat` price is in whole Simucredits. The
conversion used 2018.6167 `.dat` per GBP, the factor for a writer that stores the value unchanged,
so every lineside capital value was 100 times its target. The correction is the record in
[roadsign-capital-unit-error-2026-12-06](roadsign-capital-unit-error-2026-12-06.md); the `.dat`
and engine-price columns in the cross-check table below carry the corrected values. The GBP and
maintenance columns are unchanged.

**Signalboxes (issue 178) had two defects.** First, `measured_infra.signalbox_rate` treated the
whole GBP 2,000,000 Euston power box, 488 routes at 1965, as the price of every modern signalling
centre, although the objects control 25 to 175 posts. Second, every signalbox row was deflated with
the `infrastructure` series, while the engine applies `buildings` to a building's `cost`. The
capacity error relative to the linear model is 2.8 to 19.5 times; the series error is 13.6 per cent
on the 1909 rows and 7.2 per cent on the 1965 rows. The linear model is a first-order
normalisation, not a measured cost function: it assumes the fixed building and telecommunications
share of the Euston box is zero. The correct form is `fixed + variable x capacity`; the fixed share
is the open research item in
[../consistency-anomalies.md](../consistency-anomalies.md) A42.

**Stations and depots had the same series defect.** `measured_infra.to1900` defaulted to
`infrastructure`. The station rows with a modern source (bus stop 2010, shelters 1910 and 2010, bus
terminals 2001, truck stops 2014, control towers 2005) were deflated on the wrong series by factors
of 0.88 to 2.37. Two station class rates were also deflated on the wrong index year: the standard
rate used 1938 for a 1932 source and the modern rate used 1950 for a 1954 source. The eight goods
and mail extensions used a passenger-place rate for a goods or mail capacity. The depot family
rates were already 1900 values but three of them used the wrong index year: 1950 for 1954 and 1955,
and 1914 for 1915.

**Lineside maintenance had drifted from the applied capital.** A marker board of GBP 2 and a
beacon of GBP 20 carried the colour-light or semaphore apparatus maintenance, and a sign carried
GBP 0.03 a year against a stated GBP 3. The maintenance now follows the applied class capital:
GBP 5 a year for a semaphore, GBP 15 for an incandescent colour light, GBP 1.10 for an LED or a
passive balise, and 1.5 per cent of capital for an unpowered board or sign.

## The applied values

### Signalboxes

The capital is the era's rate times the controlled-post count, deflated with `buildings`:
GBP 33.708 a lever (GBP 30 at 1909, index 89) and GBP 601.762 a route (GBP 4,098 at 1965, index
681). The maintenance is GBP 19.46 a post-year for the power and modern rows (GBP 2,579 a SEU-year
at 2011-12, index 13,251) and GBP 6.43 a box-year for the mechanical rows (GBP 6.30 at 1901, index
98). The target rows are
[signalbox-capacity-series-targets-2026-12-06.csv](signalbox-capacity-series-targets-2026-12-06.csv)
and [signalbox-maintenance-targets-2026-12-06.csv](signalbox-maintenance-targets-2026-12-06.csv).

| Object | capacity | `cost` | `maintenance` |
|---|---:|---:|---:|
| `mechanical-signalbox-small` | 6 | 407,761 | 541 |
| `mechanical-signalbox-large` | 20 | 1,360,548 | 541 |
| `power-signalbox-large` | 56 | 68,025,364 | 91,671 |
| `signalling-centre` | 75 | 91,104,209 | 122,774 |
| `etrms-centre-large` | 175 | 212,576,487 | 286,572 |

#### Model limitation: the fixed share (closed 2026-12-06)

The values in this pass were the special case `fixed = 0`. The fixed building was the open research
item A42. It was closed on 2026-12-06 by
[signalbox-fixed-variable-2026-12-06](signalbox-fixed-variable-2026-12-06.md): the power and modern
rows now take GBP 5,824.57 fixed plus GBP 589.879 a controlled route, inferred from the Basingstoke
2013 building rate and a 375 m2 small-centre floor area, with the 488-route Euston total preserved.
The table above records the values this pass applied; the current applied values and the
cross-checks are in the new pass document.

### Stations and bus stops

The 23 rows whose source year is not 1900 now use `buildings`. The standard station rate is
GBP 16.4352 a place (Southend East 1932, GBP 17,040 / 640 places, index 162) and the modern rate
is GBP 20.1097 a place (Grays 1954, GBP 33,000 / 300 places, index 547). The eight goods and mail
extensions use the report 59 floor-area ladder. Every station object has a 1x1 footprint, so the
per-object class value is also the per-tile `.dat` value. The target rows are
[station-series-targets-2026-12-06.csv](station-series-targets-2026-12-06.csv) and
[station-goods-hangar-targets-2026-12-06.csv](station-goods-hangar-targets-2026-12-06.csv).

### Depots

The depot family values are now nominal source totals deflated with `buildings`: Barrow Hill 1870,
Monument Road 1955, Coventry 1954, Hyde Road 1915, the 1892 horse midpoint and the 1832 patent slip.
The hangars use the RAF 1938 and Luton 1968 points deflated with `buildings`. The target rows are
[depot-series-targets-2026-12-06.csv](depot-series-targets-2026-12-06.csv).

### Lineside maintenance

The 210 signal, board, sign, beacon and gate rows keep the measured apparatus rates for signals
(GBP 5 semaphore, GBP 15 incandescent colour light, GBP 1.10 LED). A passive balise takes the LED
rate as an upper bound, GBP 1.10 a year, because no per-balise maintenance is measured. An
unpowered board, sign or gate takes 1.5 per cent of its own capital. The target rows are
[signal-maintenance-targets-2026-12-06.csv](signal-maintenance-targets-2026-12-06.csv).

## Cross-check

The check reads the applied `.dat` values and converts them at 1900. The arithmetic is
`scaled: .dat x 0.125 / 100 x 0.396311 = GBP 1900`; `unscaled: .dat / 100 x 0.396311 = GBP 1900`.

| Object | `.dat` | in-game SC at 1900 | real GBP 1900 | GBP a unit | maintenance a year |
|---|---:|---:|---:|---:|---:|
| Semaphore signal | 464 | 58.00 | 23.00 | 23.00 | 5.01 |
| Automatic semaphore | 1,918 | 239.75 | 95.00 | 95.00 | 5.01 |
| Colour-light signal | 1,918 | 239.75 | 95.00 | 95.00 | 15.00 |
| ETCS beacon | 404 | 50.50 | 20.00 | 20.00 | 1.11 |
| Mechanical signalbox, 6 levers | 407,761 | 509.70 | 202.00 | 33.67 a post | 6.43 |
| Mechanical signalbox, 20 levers | 1,360,548 | 1,700.68 | 674.00 | 33.70 a post | 6.43 |
| Power signalbox, 56 routes | 68,025,364 | 85,031.71 | 33,699.00 | 601.77 a post | 1,089.91 |
| Signalling centre, 75 posts | 91,104,209 | 113,880.26 | 45,132.00 | 601.76 a post | 1,459.70 |
| ERTMS centre, 175 posts | 212,576,487 | 265,720.61 | 105,308.00 | 601.76 a post | 3,405.98 |
| Bus stop | 6,056 | 7.57 | 3.00 | 3.00 | 0.04 |
| 1950s station building, 115 places | 4,669,060 | 5,836.32 | 2,313.00 | 20.11 a place | 26.60 |
| Modern bus terminal, 100 places | 5,506,786 | 6,883.48 | 2,728.00 | 27.28 a place | 31.38 |
| Rail steam depot, 4 roads | 760,009 | 7,600.09 | 3,012.00 | 753.00 a road | 45.18 |
| Rail diesel depot, 6 roads | 830,661 | 8,306.61 | 3,292.00 | 548.67 a road | 49.36 |
| Road depot, 30 buses | 1,107,211 | 11,072.11 | 4,388.00 | 146.27 a bus | 65.82 |
| Tram depot, 20 cars | 2,083,717 | 20,837.17 | 8,258.00 | 412.90 a car | 123.84 |
| Stable, 10 horses | 586,913 | 5,869.13 | 2,326.00 | 232.60 a horse | 34.91 |
| Boatyard slip | 332,315 | 3,323.15 | 1,317.00 | 1,317.00 | 19.78 |

**Ratios.** A mechanical signalbox is 1.46 times the semaphore signal it controls; a power or
modern box is 6.56 to 8.66 times the colour-light signal after the fixed-variable correction, the
smaller box at the top of the range. The box carries the interlocking, control, track circuits and
power, so a ratio above one is required. A station place costs GBP 20.11 to 27.28, about 3 per cent
of a modern signal post. A road depot costs GBP 146 a bus space, 11.8 per cent of
the GBP 1,240 bus class price; a rail steam depot costs GBP 753 a road, 16 to 39 per cent of a
GBP 1,920-4,680 steam locomotive; a tram depot costs GBP 413 a car, 46 to 62 per cent of a tram
car. The
maintenance shares are 3.2 per cent of capital a year for signalboxes, 1.15 per cent for brick
stations, 1.5 per cent for depots, and 5.6 to 21.8 per cent for the signal apparatus, which is
renewed more often than the structures.

## Gates

- `validate_evidence.py` on the six target files: 0 errors, 0 warnings on each.
- `validate_field_semantics.py`: 0 live errors, 0 live warnings.
- `validate_traction_maintenance.py`: `duty_failures=0 structural_and_series_failures=0`.
- `make ways signalboxes stations depots`: exit 0.
- `Simutrans-Extended-debug.exe -generate_map`: `MAP-GEN: PASS`.
- `New/ai/cost-balancing/audit_applied.py`: 0 capital mismatches and 0 maintenance mismatches between
  `measured-infrastructure.csv` and the applied `.dat` for the signal, signalbox, station and depot
  rows (2 per cent capital tolerance for the rounded 2,018.6 CSV factor; 2 raw maintenance
  tolerance).

## Open questions and residuals

- **A36**: the Westinghouse early signalboxes and the 1905 TCB cabin are power boxes but take the
  mechanical lever rate; no measured pre-1951 power-box capital rate exists.
- **A37**: mechanical signalbox maintenance is one flat figure for every box, the Spetisbury
  9-lever whole-box figure.
- **Station place divisors**: the 640-place Southend East and 300-place Grays divisors are stated
  in the code comment but not in the source rows. The standard and modern rates are conditional on
  them.
- **Goods and mail extensions**: the floor areas are inferred from function; the eight values are
  `ESTIMATE` because no measured British goods-shed or sorting-office price exists.
- **Depot proxies**: the maglev depot, narrow-gauge depot, electric depots, steam-wagon shed and
  horse tram shed use a measured family rate as a stated proxy. The patent-slip nominal (GBP 1,304)
  and the stable nominal (GBP 200 a horse) are not source totals; they are recorded as ambiguous.
- **Signal maintenance**: the board and balise rates are estimates from the measured signal and LED
  rates; no per-board or per-balise maintenance was measured.
- **Terminal basis text**: the terminal ladder values are inside report 11's bands, but the code
  basis string cites the 1930s airport package cost rather than the terminal-only evidence. The
  values are unchanged; the text should be rewritten in a later documentation pass.
