---
status: draft
verified: New ex-15 working tree @ bf648f05b plus the 2026-12-06 signalbox fixed-variable pass, 2026-12-06
---
# Signalbox fixed and variable cost pass (2026-12-06)

**Covers**: the ten power and modern signalbox objects in `New/signalboxes/`, the `Signalboxes`
sheet of `New/cost-balancing-capital.xlsx`, `measured_infra.py`, `measured-infrastructure.csv`,
and [signalbox-fixed-variable-targets-2026-12-06.csv](signalbox-fixed-variable-targets-2026-12-06.csv).
It closes anomaly A42, the modern signalbox fixed share, of
[consistency-anomalies](../consistency-anomalies.md). It follows
[building-class-pass-2026-12-06](building-class-pass-2026-12-06.md), which applied a linear
`capacity x rate` model and recorded the fixed share as the open research item.

## Terms

- **Signalbox object**: one `Obj=building` section with `Type=signalbox`. It represents the
  building and the general signalling infrastructure — frame, locking, block instruments,
  interlocking, track circuits and control — for the signals it controls (object-scope decision of
  2026-11-24 in [infrastructure-cost-evidence](../infrastructure-cost-evidence.md) section 10).
- **Capacity**: the object's `capacity` field, the number of controlled posts or signal routes.
- **Field quantity `cost`**: the purchase and construction price of one signalbox object in real
  1900 GBP, excluding the lineside signal objects, the way and the staff. The engine applies the
  `buildings` price series to it.
- **Buildings series**: the index in `New/config/prices.tab` that the engine applies to a
  building's `cost`. It is 100 in 1900, 89 in 1909, 681 in 1965, 14,202 in 2013 and 22,040 in 2026.
  [prices-config](../prices-config.md) records the series and the engine route
  (`building_desc_t::get_price`).
- **Fixed term `a`**: the part of the object's cost that does not change with capacity. It is the
  minimum building needed for a signalling centre.
- **Marginal rate `b`**: the increase in cost for one more controlled post. It carries the
  incremental building area and the interlocking and control equipment.
- **Model**: `cost = a + b x capacity`.
- **Nominal at introduction**: the 1900 cost multiplied by the buildings index at the object's
  `intro_year`, which is the price the engine shows in that year.
- **All-in**: the whole signalling system per controlled signal — the lineside signal, track
  circuits, interlocking, control, civils and project management.
- **ROC (Route Operating Centre)**: a Network Rail regional signalling control centre that replaces
  many mechanical boxes. A ROC is much larger than any signalbox object in the pakset.
- **SEU (Signalling Equivalent Unit)**: the regulatory unit of signalling work, roughly one signal
  section. The audited per-SEU capital and maintenance rates are the source of the all-in figures.

## The defect

The 2026-12-06 building-class pass applied `cost = capacity x GBP 601.762` to the power and modern
rows. That is the special case `a = 0`: it assumes the fixed building and the 3,000-line telephone
exchange in the GBP 2,000,000 Euston power box are zero. The Euston total is a whole 488-route box
at 1965, so the fixed share is not zero.

The correction is not the earlier sensitivity table. That table varied the fixed share of the
*whole Euston total* and applied the same fixed amount to every box. At 25 per cent it gives
GBP 84,705 for a 25-post box. A 25-post box is not a 488-route Euston building with a 3,000-line
exchange. The fixed term must be the cost of a *small* building; the rest of the Euston building is
area that grows with the box and belongs in the marginal rate. The 25-per-cent fixed amount is
GBP 73,421 at 1900, which is 31.6 times the ROC per-box share of GBP 2,323.62 derived below. The
fixed term in this pass is GBP 5,824.57, 12.6 times smaller.

## The inference

No published split of the Euston account into building, exchange and equipment was found, and none
is needed. The fixed term is inferred from the only measured modern building rate in the record and
a stated small-centre floor area.

**Building rate.** The Basingstoke ROC cost GBP 30,000,000 for 13,600 m2 in 2013
([research-pricing-report-12](research-pricing-report-12.md) section 4.1). That is GBP 2,205.88 a
square metre at 2013. Deflated with the `buildings` index 14,202 it is **GBP 15.5322 a square metre
at 1900**. The Cardiff 2009 split — GBP 16,500,000 building plus GBP 3,800,000 control-room fit-out
— gives a consistent order: its building is GBP 121,404 at 1900, and at an assumed 7,500 m2 that is
GBP 16.19 a square metre, within 4 per cent of the Basingstoke rate.

**Floor area.** A small signalling centre needs a control room, a relay or equipment room, a
battery room, staff facilities, plant and circulation. The pass assumes **375 m2**, with a band of
250 to 500 m2. The game records no floor area: `dims` is a tile footprint, not a measured area, and
it is not used. The area is an estimate, labelled as one.

**Fixed term.** 375 m2 x GBP 15.5322 = **GBP 5,824.57 at 1900**.

**Marginal rate.** The Euston total is GBP 2,000,000 at 1965, which is **GBP 293,685.76 at 1900**
with the `buildings` index 681. Subtract the fixed term and divide by 488:

    b = (293,685.76 - 5,824.57) / 488 = GBP 589.879 a controlled post

The 488-route total is therefore preserved exactly: GBP 5,824.57 + 488 x GBP 589.879 =
GBP 293,685.76. The fixed term is 2.0 per cent of the Euston total. The rest of the Euston
building — the area above the 375 m2 minimum — is inside the marginal rate, together with the
interlocking, control and route equipment and the telephone exchange.

**Why the exchange is not a separate fixed term.** The Euston 3,000-line exchange served the whole
London area, not one 25-post box. A small centre has a small private branch exchange or none. The
exchange is therefore not a class fixed cost; it is carried in the marginal rate, which is spread
over the controlled posts of the class. This is a stated simplification, not a measured split.

**Mechanical rows.** The eleven mechanical rows are unchanged. The 1909 evidence is a whole
mechanical installation at GBP 28-30 a lever and a small box with its signals and instruments at
about GBP 300 ([infrastructure-cost-evidence](../infrastructure-cost-evidence.md) section 7). The
building is not separable from those figures without double counting: subtracting the frame and the
semaphores from the GBP 300 whole-box figure leaves a building share inside the measured band. The
applied GBP 33.708 a lever is the 1909 rate deflated to 1900 and is already at the top of that
band. A separate mechanical building term is recorded as an open residual, not applied.

## Applied values

The target file is
[signalbox-fixed-variable-targets-2026-12-06.csv](signalbox-fixed-variable-targets-2026-12-06.csv).
It supersedes the ten power and modern rows of
[signalbox-capacity-series-targets-2026-12-06.csv](signalbox-capacity-series-targets-2026-12-06.csv);
the eleven mechanical rows are unchanged and are carried through the new file for completeness.

| Object | Capacity | Old GBP 1900 | New GBP 1900 | Change | `.dat` `cost` | Nominal at introduction |
|---|---:|---:|---:|---:|---:|---:|
| `etrms-centre-large` | 175 | 105,308 | 109,053 | +3.6% | 220,137,178 | GBP 13,959,936 (2006) |
| `etrms-centre-small` | 25 | 15,044 | 20,572 | +36.7% | 41,526,095 | GBP 2,633,365 (2006) |
| `mini-signalling-centre` | 40 | 24,070 | 29,420 | +22.2% | 59,387,203 | GBP 2,235,313 (1990) |
| `retb-cabin` | 45 | 27,079 | 32,369 | +19.5% | 65,340,906 | GBP 1,554,367 (1984) |
| `seltrac-control-centre` | 80 | 48,141 | 53,015 | +10.1% | 107,016,825 | GBP 3,860,547 (1991) |
| `signalling-centre` | 75 | 45,132 | 50,066 | +10.9% | 101,063,122 | GBP 3,584,692 (1989) |
| `tvm-signalling-tower` | 65 | 39,115 | 44,167 | +12.9% | 89,155,717 | GBP 2,088,645 (1981) |
| `power-signalbox-deco` | 36 | 21,663 | 27,060 | +24.9% | 54,624,241 | GBP 52,767 (1924) |
| `power-signalbox-large` | 56 | 33,699 | 38,858 | +15.3% | 78,439,052 | GBP 231,593 (1960) |
| `power-signalgox-small` | 42 | 25,274 | 30,600 | +21.1% | 61,768,684 | GBP 182,373 (1959) |

The per-post cost falls from GBP 823 at 25 posts to GBP 623 at 175 posts, which is the fixed-share
effect: a small centre spreads its minimum building over fewer posts. The 1960 large power box is
GBP 694 a post, close to the Euston whole-box average of GBP 602 a post at 1900, because 56 posts
is already a substantial box. The 250-500 m2 building band gives a value band of GBP
18,531-22,613 for the 25-post box and GBP 106,416-111,691 for the 175-post box; the target rows
carry the corresponding `.dat` band.

## Cross-checks

- **Euston total.** GBP 5,824.57 + 488 x GBP 589.879 = GBP 293,685.76, the 1965 GBP 2,000,000
  deflated with the `buildings` index 681. The anchor is preserved exactly.
- **ROC per box displaced.** GBP 22,000,000 per ROC at 2015 for 800 boxes and 12 ROCs gives
  GBP 330,000 of ROC per box displaced ([research-pricing-report-12](research-pricing-report-12.md)
  section 4.3). At the 2013 `buildings` index 14,202 that is GBP 2,323.62 at 1900. The fixed term
  of GBP 5,824.57 is 2.5 times that share, the right order for a small centre whose fixed cost is
  higher per box than a share of a large ROC. The 25-per-cent illustration's GBP 73,421 is 31.6
  times the share and is not plausible.
- **All-in per signal.** The modern all-in capital is GBP 2,250-3,434 a signal controlled at 1900
  ([infrastructure-cost-synthesis](../infrastructure-cost-synthesis.md) section 3.6, from the
  audited per-SEU rates). The box is GBP 623-823 a route, 18-37 per cent of the all-in. The
  balance is the lineside signal object (GBP 95 at 1900) and the track circuits, cable,
  installation, civils and project management. That is consistent with the measured finding that
  the lineside hardware is a small share and the track circuits dominate
  ([research-pricing-report-12](research-pricing-report-12.md) sections 2.3 and 3).
- **Nominal at introduction.** The 2006 large centre is GBP 13.96m, the 2006 small centre GBP
  2.63m, the 1991 Seltrac centre GBP 3.86m, the 1984 RETB cabin GBP 1.55m, the 1960 large power
  box GBP 231,593 and the 1924 deco box GBP 52,767. Each is plausible for its era and role.
- **Mechanical boundary.** The eleven mechanical rows are unchanged; the reason is in "The
  inference" above. The check is a boundary, not an omission: the mechanical building share is
  inside the measured GBP 28-30 a lever band and cannot be separated without double counting.

## Gates

- `validate_evidence.py` on the target file: 0 errors, 0 warnings.
- `dat_pass.py --require-evidence --write`: 10 fields in 10 files changed; 11 rows unchanged.
- `validate_field_semantics.py`: 0 live errors, 0 live warnings.
- `make signalboxes`: built to the debug pakset.
- `Simutrans-Extended-debug.exe -generate_map`: `MAP-GEN: PASS`.
- `audit_applied.py`: 0 capital and 0 maintenance mismatches between
  `measured-infrastructure.csv` and the applied `.dat`.
- Maintenance is unchanged. The per-post maintenance is a measured per-SEU system rate that
  already includes the box fabric and apparatus; the fixed building is a capital decomposition, not
  a second maintenance head.

## Open questions

- The 375 m2 small-centre area is an estimate with a 250-500 m2 band. A measured small-centre
  floor area or a published small-centre price would replace it.
- The telephone exchange is not separated from the marginal rate. A measured exchange cost would
  move it to the fixed term for boxes that carry one.
- The modern rows still use the 1965 Euston equipment rate. The modern all-in per-signal rate is a
  whole-system rate and cannot replace it without a measured split of the track circuits and the
  lineside signal; that split is the next research step, not part of this pass.
- The box object is defined to carry the track circuits (object-scope decision of 2026-11-24 in
  [infrastructure-cost-evidence](../infrastructure-cost-evidence.md) section 10), while this pass's
  all-in cross-check treats the track circuits as outside the box. The scope of the box object is a
  separate open question, recorded here rather than changed silently.
- A36 (early power boxes take the mechanical rate) and A37 (mechanical maintenance is a flat
  whole-box figure) remain open in [consistency-anomalies](../consistency-anomalies.md).
