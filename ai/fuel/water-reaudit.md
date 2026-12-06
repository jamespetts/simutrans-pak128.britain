---
status: draft
verified: New working tree @ 2e423538d, 2026-12-03
---
# Water fuel re-audit

**Covers**: the 345 vehicle objects in `New/boats/`, `New/boats/holds/`, `New/boats/boats192/` and
`New/boats/boats224/`; the 76 model rows in [water-derivation](water-derivation.md); and the values to
write for the water charge in [consumption-recalibration](consumption-recalibration.md) section 6.
Companion output: `New/ai/fuel/water-values.csv`, which carries one row per object and field for the
proposed values.

**Status**: research note and target rows. No `.dat` file, `.tab` file or configuration file was
changed. The target rows are for a later application step to write.

## 1. Terms and field quantities

The definitions below apply throughout this note. The engine's charge is specified in the engine note
[`fuel-consumption-model.md`](../../../../simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md),
section 4.2.

- **`fuel_per_km`**: the cruise burn of a water vehicle in grammes of coal per kilometre for coal-fired
  steam, or millilitres of liquid fuel per kilometre for diesel, petrol and oil-fired steam, at the
  object's `speed` and at the mass `fuel_ref_weight`. The engine charges this figure scaled by
  `(m / fuel_ref_weight)^(2/3) * (v / speed)^2` for a displacement hull, and by
  `(m / fuel_ref_weight)^(2/3) * (v / speed)` for a non-displacement hull (`fuel_model = 3`).
- **`fuel_ref_weight`**: the mass in tonnes at which `fuel_per_km` holds. The engine's default is
  `get_max_loading_weight() / 1000`, which is the hull's own loading weight and cannot see the payload
  of a separate hold object. Every fuelled hull therefore needs an explicit value.
- **`power`**: the vehicle's installed power in kilowatts. It affects acceleration in the movement code;
  the water fuel charge does not read it.
- **Pakset**: the Simutrans data set held in `New/` and compiled by makeobj into `.pak` files.
- **Hold**: a separate `...Add*` vehicle object that carries payload for a hull and has
  `Constraint[Prev]` pointing at that hull. A hull and its holds form one convoy in service.
- **Laden displacement**: the mass of water displaced by the hull when loaded to its service deadweight,
  in tonnes.
- **Light displacement**: the mass displaced by the hull complete with machinery, stores and bunkers but
  without cargo, passengers or a full bunker.
- **Deadweight**: the mass of cargo, fuel, stores and passengers that brings the light displacement to
  the laden displacement.
- **Gross tonnage (GT)** and **gross register tonnage (GRT)**: measures of enclosed volume, not mass.
  Neither is a displacement, and neither is used here as one without a stated conversion.
- **Indicated horsepower (ihp)**: the power developed in the cylinders of a reciprocating steam engine,
  measured from the indicator diagram. The pakset convention converts ihp to kW at `0.7457`.
- **Nominal horsepower (nhp)**: a statutory formula based on cylinder dimensions and piston speed. For a
  compound engine, ihp is roughly three to four times nhp; the exact ratio depends on the engine.
- **Shaft horsepower (shp)**: power delivered to the propeller shaft.
- **Admiralty coefficient**: `C = displacement^(2/3) * speed^3 / power`, with displacement in tonnes,
  speed in knots and power in ihp. A high coefficient means an efficient hull for its speed. The bands
  used here are 280-420 for a screw cargo or passenger steamer of 1840-1950, 300-500 for a paddle
  excursion steamer, 130-290 for a shallow-draught river steamer, and 150-250 for a fast catamaran or
  surface-effect ship. These bands are stated as the test used in this note; they are not a published
  standard.
- **Block coefficient (`Cb`)**: the ratio of the submerged volume to `length * beam * draught`. The
  displacement derived from dimensions is `length * beam * draught * Cb * 1.025`, with 1.025 tonnes per
  cubic metre for sea water.

Evidence grades follow [claim-tags](../claim-tags.md): `MEASURED`, `STATED`, `DERIVED`, `ESTIMATE`.
Every row in the target CSV carries one of those grades and the arithmetic that produces it.

## 2. What the audit checked

1. **The model table against the checked-out data.** Every one of the 76 model rows in
   [water-derivation](water-derivation.md) section 2 was matched to its object or objects and its
   `fuel_per_km` and `speed` compared with the `.dat`. All 76 values match: no existing water
   `fuel_per_km` value differs from the derivation.
2. **The object count.** The checked-out tree holds 345 vehicle objects in the four water folders:
   123 fuelled (52 `steam`, 65 `diesel`, 6 `petrol`), 90 `sail`, 8 `bio` and 124 with no engine type.
   The 90 sail objects are 26 sailing hulls and 64 sail-rigged holds; the 8 bio objects are two horse
   teams and six rowed skiff wherries.
3. **The model count.** [consumption-recalibration](consumption-recalibration.md) section 6 and
   [water-derivation](water-derivation.md) say 75 models. The model table in that document has 76 rows,
   because `SRInvictaOil` was added as a separate diesel model after the count was written (the object
   is introduced in January 1946 and is reached by auto-upgrade from `SRInvicta`). This note covers
   all 76.
4. **Power against the derivation.** The audit compared each model's `.dat` `power` with the power used
   in its derivation. Twenty-four models differ. Twenty are the models named in
   [water-derivation](water-derivation.md) section 4.3; `ClydePuffer` is a twenty-first substitution
   that section 4.3 omits; and `SSGreatBritain`, `SSGreatWestern` and `SSGreatEastern` carry `.dat`
   values 0.91 to 1.81 times the documented figures. `SteamNarrowboat` differs only by the rounding of
   27 ihp to 20.1 kW and is not counted.
5. **Displacement.** Every fuelled hull was given a laden displacement from a documented figure, from
   dimensions and a stated block coefficient, or from the pakset hull mass plus its cargo.
6. **The auxiliary share.** No model in [water-derivation](water-derivation.md) used a separately
   measured hotel or auxiliary load. No `aux_fuel_per_hour` row is emitted; section 7 explains the
   engine's fixed five or ten per cent split.
7. **`calibration_speed`.** The 76 `calibration_speed` values are present in the `.dat` and equal the
   object's `speed`. The water law in the engine note reads `speed` as the reference speed, so
   `calibration_speed` is inert for water. It was not changed.

## 3. The three specified defects

### 3.1 The power defects

**Finding.** The `.dat` `power` field on twenty early steamers and one early diesel seiner is two to
thirteen times the power used in the derivation. The derivation used a physically credible indicated
horsepower and the `.dat` carries a figure that no engine of the type and date could develop.

**Which figure is right.** The twenty models listed in [water-derivation](water-derivation.md)
section 4.3 divide into two groups. For eighteen, the derivation's figure is the credible one: the
`.dat` is two to thirteen times a power the type and date can support, and the derivation's figure
passes the Admiralty test at the ship's displacement and speed. For example `ClydeCargoSteamerHull` at
6,101 ihp implies `C = 48`, which no cargo steamer of 1869 approaches, while the derivation's 700 ihp
implies `C = 415`. Two of the twenty need a third figure:

- `PSComet`: the engine is documented at 3 to 4 horsepower, so 4 hp (3 kW), not the derivation's 20 ihp
  and not the `.dat` 55 kW. Source: [PS Comet](https://en.wikipedia.org/wiki/PS_Comet), citing Spratt,
  *The Birth of the Steamboat* (1958), pages 87-88.
- `PSChevalier`: the launch report states "of 500 tons and 150 horsepower". The 150 is nominal
  horsepower; at three ihp per nhp it is 450 ihp (336 kW), between the derivation's 250 ihp and the
  `.dat` 804 ihp. Source: *Glasgow Herald*, 13 April 1866, quoted at
  [dalmadan.com/?p=1240](https://www.dalmadan.com/?p=1240).

`ClydePuffer` is a twenty-first substitution that section 4.3 omits; it takes its documented 100 ihp
from the puffer *Cretan* (1910). The three Brunel ships are a separate group with a different defect:
their `.dat` power is 0.91 to 1.81 times the documented ihp, and they take the documented figure.

**Correction applied in the target rows.** The `power` field is set to the derivation's kW for the
eighteen, to the documented figure for `PSComet`, `PSChevalier`, `ClydePuffer` and `PSIndustry`, and to
the documented ihp for `SSGreatBritain`, `SSGreatWestern` and `SSGreatEastern`. `PSIndustry`'s 10
nominal horsepower is documented by Andrew C. Whyte, *The Paddle Steamer Industry Engine* (2026), and
converts to the 30 ihp the derivation used. The table gives every value.

| Model | `.dat` kW | Derivation | New kW | `.dat` / new | `C` at new power | Grade |
|---|---:|---|---:|---:|---:|---|
| `ChannelPaddleSteamerHull` | 3,550 | 1,200 ihp | 895 | 3.97 | 218 | ESTIMATE |
| `ChannelScrewSteamship` | 3,550 | 1,500 ihp | 1,119 | 3.17 | 341 | ESTIMATE |
| `ClydeCargoSteamerHull` | 4,550 | 700 ihp | 522 | 8.72 | 415 | ESTIMATE |
| `ClydePuffer` | 200 | 100 ihp | 75 | 2.68 | 148 | STATED |
| `ClydeSteamer` | 1,000 | 300 ihp | 224 | 4.47 | 431 | ESTIMATE |
| `IronRiverSteamer` | 500 | 200 ihp | 149 | 3.35 | 153 | ESTIMATE |
| `SteelRiverSteamer` | 500 | 300 ihp | 224 | 2.24 | 231 | ESTIMATE |
| `LargeSteelRiverSteamer` | 500 | 300 ihp | 224 | 2.24 | 280 | ESTIMATE |
| `WoodenRiverSteamer` | 120 | 80 ihp | 60 | 2.01 | 143 | ESTIMATE |
| `WoodenPaddleSteamer` | 90 | 50 ihp | 37 | 2.41 | 134 | ESTIMATE |
| `PSChevalier` | 600 | 250 ihp | 336 | 3.22 | 344 | DERIVED |
| `PSComet` | 55 | 20 ihp | 3 | 3.69 | not meaningful | STATED |
| `PSIndustry` | 200 | 30 ihp | 22 | 8.94 | 240 | DERIVED |
| `PSPremier` | 200 | 120 ihp | 89 | 2.24 | 359 | ESTIMATE |
| `ps-premier-covered` | 200 | 120 ihp | 89 | 2.24 | 359 | ESTIMATE |
| `SeineNetterSteam` | 1,000 | 100 ihp | 75 | 13.41 | 512 | ESTIMATE |
| `SteamBargeTug` | 100 | 60 ihp | 45 | 2.24 | tug | ESTIMATE |
| `SteamNarrowboatTug` | 60 | 40 ihp | 30 | 2.01 | tug | ESTIMATE |
| `WoodenPaddleTug` | 100 | 50 ihp | 37 | 2.68 | 213 | ESTIMATE |
| `IronSteamTug` | 200 | 100 ihp | 75 | 2.68 | 253 | ESTIMATE |
| `SeineNetterDiesel` | 1,250 | 200 kW | 200 | 6.25 | 330 | ESTIMATE |
| `SSGreatBritain` | 1,350 | 1,000 ihp | 746 | 1.81 | 300 | STATED |
| `SSGreatWestern` | 850 | 750 hp | 559 | 1.52 | 293 | STATED |
| `SSGreatEastern` | 5,400 | 8,000 ihp | 5,966 | 0.91 | 350 | STATED |

The `C` column uses the laden displacement in section 5. A tug is sized by bollard pull, so the
Admiralty coefficient does not apply.

**Effect on fuel.** Only four models change their reference burn, because only those four change the
power on which the burn was calculated: `PSComet`, `PSChevalier`, `PSWaverley2` and `RMSColumba`.
The other twenty power corrections align the `.dat` with a burn that was already derived from the
corrected power.

### 3.2 `SSGreatEastern` weight

**Finding.** `boats224/ss-great-eastern.dat` carries `weight = 3000`. The ship's documented displacement
is 32,160 tons. Source: [SS Great Eastern](https://en.wikipedia.org/wiki/SS_Great_Eastern), whose
infobox gives 18,915 GRT and a displacement of 32,160 tons.

**Correction.** `weight = 32160`. The same source and the same test also expose two more hulls with a
`weight` far below their documented displacement, and the target rows correct them for consistency:

| Object | `.dat` weight (t) | Documented displacement (t) | Source |
|---|---:|---:|---|
| `SSGreatEastern` | 3,000 | 32,160 | [SS Great Eastern](https://en.wikipedia.org/wiki/SS_Great_Eastern) |
| `SSGreatBritain` | 750 | 3,674 | [SS Great Britain](https://en.wikipedia.org/wiki/SS_Great_Britain) |
| `SSGreatWestern` | 500 | 2,300 | [SS Great Western](https://en.wikipedia.org/wiki/SS_Great_Western) |

`weight` is read by the movement code for buoyancy and acceleration; the fuel charge reads
`fuel_ref_weight` instead when that field is set. The three rows are therefore listed again in
section 8 as physics changes for review. The other
hulls whose `weight` is below their displacement (for example `ClanLineSteamer` at 320 t and
`Handysize` at 500 t) are **not** corrected here: their fuel reference mass is supplied through
`fuel_ref_weight`, and correcting the movement mass of the whole fleet is a separate pass. Section 9
records that boundary.

### 3.3 `HSS-1500`, `PSWaverley2` and `RMSColumba`

The test is the Admiralty coefficient `C = displacement^(2/3) * speed^3 / power`, with the pakset
`speed` converted to knots. Each of the three has a coefficient outside the band for its hull type
when the checked-out data is used. The cause differs in each case.

| Vessel | Displacement (t) | Speed | Power | `C` | Band | Cause and repair |
|---|---:|---|---:|---:|---|---|
| `HSS-1500` | 1,000 (`.dat` weight) | 37.8 kn | 68,000 kW | 59 | 150-250 | The `.dat` weight is 1,000 t. The hull displaces about 6,000 t: two demihulls 126.6 m x 8 m x 4.8 m x `Cb` 0.60 x 1.025 = 5,977 t. With 6,000 t, `C = 196`, inside the band. The repair is `fuel_ref_weight = 6000`; the power and the burn stand. |
| `PSWaverley2` | 698 | 18.9 kn | 939 ihp | 566 | 300-500 | The 1899 Waverley's engine is documented as a compound diagonal of 37 in and 67 in bore by 66 in stroke rated 304 hp. Read as nominal horsepower and converted at four ihp per nhp, that is 1,216 ihp (907 kW), and `C = 437`. The repair is `power = 907` and a burn 1.295 times the old one. |
| `RMSColumba` | 1,116 | 21.06 kn | 872 ihp | 1,152 | 300-500 | The 1878 Columba is documented at 2,200 hp and 19 kn service. At the coded 39 km/h (21.06 kn), 2,200 ihp gives `C = 457`; the old 872 ihp gives 1,152. The repair is `power = 1641` and a burn 2.523 times the old one. |

Sources: [HSS 1500](https://en.wikipedia.org/wiki/HSS_1500) (19,638 GT, 126.6 x 40.0 x 4.8 m,
1,500 passengers) and [Stena Explorer](http://www.faktaomfartyg.se/stena_explorer_1996.htm)
(1,500 DWT, 78,000 kW, 40 kn); [PS Waverley (1899)](https://en.wikipedia.org/wiki/PS_Waverley_(1899))
and the [LNER Encyclopedia](https://www.lner.info/ships/NBR/waverley1899.php) (304 hp compound
diagonal, 19.73 kn trial); [PS Columba (I)](https://unofficialcalmac.smsm1.net/calmac_past_columba1.html)
(2,200 hp in 1878, 3,000 in 1903, 19 kn service, 91.87 x 8.26 x 2.87 m).

The HSS 1500's burn is the least reliable large figure in the set. Its derivation assumes a 0.65 load
factor on 68,000 kW; at that reference power the coefficient is 301, above the fast-craft band, while
at the 68,000 kW `.dat` power it is 196 and at the 78,000 kW installed power it is 170. No measured
fuel rate was found, so the note keeps the derived rate and records the load factor as the uncertainty
rather than inventing a measured figure.

## 4. The correction to `fuel_per_km`

`fuel_per_km` is recalculated only where a corrected power changes the reference burn. The method is
the derivation's: fuel per hour at the coded service speed divided by that speed, with the same load
factor and specific consumption. `SSGreatEastern`'s weight correction does not enter the burn, because
the burn was derived from power and speed, not from displacement.

| Model | Old `fuel_per_km` | New `fuel_per_km` | Ratio | Arithmetic |
|---|---:|---:|---:|---|
| `PSComet` | 2,419 | 484 | 0.200 | 2,419 x 4/20 |
| `PSChevalier` | 10,148 | 18,266 | 1.800 | 10,148 x 450/250 |
| `PSWaverley2` | 15,590 | 20,189 | 1.295 | 15,590 x 1,216/939 |
| `RMSColumba` | 16,358 | 41,268 | 2.523 | 16,358 x 2,200/872 |

The units are grammes of coal per kilometre in every row. The other 72 models keep their existing
`fuel_per_km`. Of those, 68 were already derived from the power now written to `power`; the four
remaining are the three Brunel ships and `ClydePuffer`, whose `.dat` power is corrected to the
documented power without changing the burn derived from that power.

## 5. Displacement basis for every model

The table gives the reference mass written to `fuel_ref_weight` and the arithmetic that produces it.
`L`, `B` and `T` are length, beam and draught in metres; `Cb` is the block coefficient defined in
section 1. Every object of a model takes the model's value, because the variants share one hull. The
AP1-88 appears twice because the 100-seat AP1-88/200 and the 400-seat AP1-88/400 are different hull
lengths with different all-up weights.

| Model | `fuel_ref_weight` (t) | Grade | Basis |
|---|---:|---|---|
| `ClanLineSteamer` | 13,870 | DERIVED | L 134.6 x B 17.45 x T 8.23 x Cb 0.70 x 1.025; cross-check light 3,700 + deadweight 10,170 |
| `ChannelPaddleSteamerHull` | 3,000 | ESTIMATE | pakset hull mass; the only displacement figure for the 1853 type |
| `ChannelScrewSteamship` | 3,000 | ESTIMATE | pakset hull mass; the only displacement figure for the 1886 type |
| `ClydeCargoSteamerHull` | 3,500 | ESTIMATE | light 2,000 + 1,500 deadweight (three 500 t `AddBulk` holds, hull length 10 / hold length 3) |
| `ClydePuffer` | 147 | DERIVED | L 20.10 x B 4.80 x T 2.40 x Cb 0.62 x 1.025 (Basuto) |
| `ClydeSteamer` | 320 | ESTIMATE | pakset hull mass |
| `IronPaddleSteamer` | 45 | ESTIMATE | pakset hull mass |
| `IronRiverSteamer` | 120 | ESTIMATE | pakset hull mass |
| `SteelRiverSteamer` | 150 | ESTIMATE | pakset hull mass |
| `LargeSteelRiverSteamer` | 200 | ESTIMATE | pakset hull mass |
| `WoodenRiverSteamer` | 100 | ESTIMATE | pakset hull mass |
| `WoodenPaddleSteamer` | 45 | ESTIMATE | pakset hull mass |
| `PSChevalier` | 500 | STATED | launch report: "of 500 tons"; dimensions corroborate 486 t |
| `PSComet` | 29 | DERIVED | 28 tons burthen + 1 t stores |
| `PSIndustry` | 50 | ESTIMATE | pakset hull mass |
| `PSMadgeWildfire` | 450 | ESTIMATE | pakset hull mass (220 GRT) |
| `PSPremier` | 200 | ESTIMATE | pakset hull mass (129 GRT) |
| `ps-premier-covered` | 200 | ESTIMATE | same hull as `PSPremier` |
| `PSWaverley2` | 698 | DERIVED | L 71.63 x B 7.92 x T 2.40 x Cb 0.50 x 1.025 |
| `RMSColumba` | 1,116 | DERIVED | L 91.87 x B 8.26 x T 2.87 x Cb 0.50 x 1.025 |
| `SECRQueen` | 2,270 | DERIVED | L 94.46 x B 12.19 x T 3.50 x Cb 0.55 x 1.025 |
| `SeineNetterSteam` | 95 | DERIVED | hull 40 + fish hold 55 |
| `SSGreatBritain` | 3,674 | STATED | documented displacement at load draught |
| `SSGreatWestern` | 2,300 | STATED | documented displacement |
| `SSGreatEastern` | 32,160 | STATED | documented displacement |
| `SRInvicta` | 4,810 | ESTIMATE | light 2,828 (0.67 t per GRT of 4,220 GRT) + 1,982 deadweight |
| `SRIsleOfThanet` | 3,510 | DERIVED | L 102.41 x B 15.24 x T 3.66 x Cb 0.60 x 1.025 |
| `SteamBargeTug` | 60 | DERIVED | tug 10 + one 50 t loaded barge |
| `SteamNarrowboatTug` | 50 | DERIVED | tug 10 + one 40 t loaded narrowboat |
| `SteamNarrowboat` | 30 | DERIVED | hull 10 + cargo 20 |
| `TSSKingEdward` | 650 | STATED | documented displacement |
| `TSSQueenMary` | 1,100 | ESTIMATE | light 700 + 400 passengers and stores |
| `WoodenPaddleTug` | 90 | DERIVED | tug 40 + one 50 t barge |
| `IronSteamTug` | 90 | DERIVED | tug 40 + one 50 t barge |
| `BTCLordWarden` | 5,000 | ESTIMATE | light 3,000 + 2,000 deadweight; 3,333 GRT hull |
| `BantamPusher` | 60 | DERIVED | pusher 10 + one 50 t loaded barge |
| `Handysize` | 25,500 | ESTIMATE | light 5,500 + 20,000 deadweight |
| `HSS-1500` | 6,000 | ESTIMATE | two demihulls 126.6 x 8 x 4.8 x Cb 0.60 x 1.025 = 5,977 |
| `Incat112m` | 2,650 | ESTIMATE | light 1,200 + 1,450 deadweight |
| `Incat74m` | 900 | ESTIMATE | light 600 + 300 deadweight |
| `Incat96m` | 1,600 | ESTIMATE | light 1,100 + 500 deadweight |
| `MDV-1200` | 1,200 | ESTIMATE | light 900 + 300 deadweight |
| `SealinkHorsa` | 6,180 | DERIVED | L 118.09 x B 19.84 x T 3.96 x Cb 0.65 x 1.025 |
| `TTEuropeanFreight` | 8,400 | DERIVED | L 137.16 x B 20.12 x T 4.57 x Cb 0.65 x 1.025 |
| `POPride` | 16,020 | ESTIMATE | light 11,400 + 4,621 deadweight |
| `POSpirit` | 29,540 | DERIVED | L 213.5 x B 31.0 x T 6.70 x Cb 0.65 x 1.025 |
| `POSuperEuropeanFreight` | 20,670 | DERIVED | L 179.7 x B 28.3 x T 6.10 x Cb 0.65 x 1.025 |
| `POSuperEuropeanMixed` | 20,670 | DERIVED | same hull as `POSuperEuropeanFreight` |
| `FBM-Hydrocat` | 80 | ESTIMATE | 25 m catamaran at 3.2 t per metre |
| `HSC-FastCat` | 250 | ESTIMATE | pakset hull mass (482 GT, 40 m) |
| `HSC-Our-Lady` | 200 | ESTIMATE | pakset hull mass (312 GT, 29.5 m) |
| `HSC-WightRyder` | 250 | ESTIMATE | 41 m catamaran at 6 t per metre |
| `Island` | 69 | ESTIMATE | pakset hull mass |
| `Loch` | 279 | DERIVED | L 30.2 x B 10.0 x T 1.50 x Cb 0.60 x 1.025 |
| `MerseyFerry` | 800 | ESTIMATE | 611 GT x 1.31 t per GT |
| `MVBalmoral` | 900 | ESTIMATE | 736 GT x 1.22 t per GT |
| `MVLochfyne` | 773 | DERIVED | L 65.53 x B 9.14 x T 2.29 x Cb 0.55 x 1.025 |
| `River-Runner-150` | 50 | ESTIMATE | pakset hull mass |
| `River-Runner-200` | 70 | ESTIMATE | pakset hull mass |
| `SeineNetterDiesel` | 95 | DERIVED | hull 40 + fish hold 55 |
| `SemiDieselNarrowboat` | 30 | DERIVED | hull 10 + cargo 20 |
| `SRInvictaOil` | 4,810 | ESTIMATE | as `SRInvicta` |
| `SR-N4-Mountbatten-Mk1` | 165 | STATED | gross weight |
| `SR-N4-Mountbatten-Mk3` | 320 | STATED | gross weight |
| `SR-N6-Winchester` | 10.9 | STATED | documented displacement |
| `Super-Loch` | 1,300 | ESTIMATE | 1,024 GT x 1.27 t per GT |
| `ThameslineRiverbus` | 20 | ESTIMATE | pakset hull mass |
| `TowpathTractor` | 10 | ESTIMATE | the tractor's own mass; it is not a vessel |
| `DieselTug` | 90 | DERIVED | tug 40 + one 50 t barge |
| `TyneFerry` | 50 | ESTIMATE | pakset hull mass |
| `DieselBarge` | 70 | DERIVED | hull 20 + cargo 50 |
| `LightweightDieselBarge` | 80 | DERIVED | hull 15 + cargo 65 |
| `DieselNarrowboat` | 35 | DERIVED | hull 10 + cargo 25 |
| `BHC-AP1-88` (100-seat) | 47.6 | STATED | all-up weight, AP1-88/200 |
| `BHC-AP1-88` (400-seat) | 69 | STATED | all-up weight, AP1-88/400 |
| `BHT-130` | 70 | STATED | all-up weight |
| `BHT-150` | 81 | ESTIMATE | 70 x 150/130 passenger ratio |

The `Cb` values are stated in the table's basis column for each derived row. They are 0.50 for a
paddle excursion hull, 0.55-0.60 for a screw passenger or river hull, 0.62 for a puffer, 0.65 for a
RoPax ferry and 0.70 for a cargo steamer. Each is a type value, not a measurement of the individual
hull; the resulting displacement is graded `DERIVED`, not `STATED`.

## 6. Target rows

`New/ai/fuel/water-values.csv` holds 169 rows covering 123 objects:

| Field | Rows | What is proposed |
|---|---:|---|
| `fuel_ref_weight` | 123 | one laden displacement on every fuelled object |
| `power` | 33 | 24 models, every object of a family |
| `fuel_model` | 6 | the six petrol hovercraft |
| `fuel_per_km` | 4 | the four models whose power correction changes the burn |
| `weight` | 3 | the three Brunel hulls |

The CSV uses the compact eight-column schema specified for this re-audit
(`dat_file,base_name,field,value,basis,source,grade,note`). The application step maps it to the full
target-row schema in [evidence-standards](../evidence-standards.md).

The six petrol hovercraft, with the exact `Name=` values from the `.dat` files, are:

- `BHC-AP1-88_100` and `BHC-AP1-88_400(Piece)` and `BHC-AP1-88_400(Cool)` in `boats/ap1-88.dat`;
- `BHT-130` in `boats/bht-130.dat`;
- `BHT-150(Piece)` and `BHC-BHT-150_400(Cool)` in `boats/bht-150.dat`.

Each takes `fuel_model = 3`, the non-displacement hull law, where resistance rises approximately
linearly with speed rather than with its square.

## 7. The auxiliary share

The engine's water law splits a fixed auxiliary share out of the reference burn: five per cent for a
freight hull and ten per cent for a passenger hull (`alpha` in engine note section 4.2). No model in
[water-derivation](water-derivation.md) used a separately measured hotel or boiler-standby rate; the
coal and diesel figures are total fuel at the engine, and the load factors already include the
average service condition. The target file therefore writes no `aux_fuel_per_hour` row, and the
engine's five or ten per cent split stands.

The consequence is an accepted approximation: for the coal steamers the split charges five per cent of
the reference burn as boiler standby, which is close to the standby share the derivation's total coal
figure already contains; for the diesel ferries the ten per cent passenger share is an engineering
estimate, not a measurement of the hotel load.

## 8. Physics changes for separate review

These rows change fields that the movement code reads, not only the fuel charge. They are listed here
so that the acceleration, buoyancy and timetable effects can be reviewed before application.

**`power` (33 objects of 24 models).** A lower `power` reduces acceleration. The largest reductions
are `SeineNetterSteam` (1,000 to 75 kW), `PSIndustry` (200 to 22 kW), `ClydeCargoSteamerHull`
(4,550 to 522 kW), `PSComet` (55 to 3 kW) and `SeineNetterDiesel` (1,250 to 200 kW). The three
Brunel ships also move: `SSGreatEastern` rises from 5,400 to 5,966 kW, while `SSGreatBritain` falls
from 1,350 to 746 kW and `SSGreatWestern` from 850 to 559 kW. A ship's coded `speed` caps its speed
independently of `power`, so these changes alter how quickly a vessel reaches its coded speed, not the
speed itself.

**`weight` (3 objects).** `SSGreatEastern` rises from 3,000 to 32,160 t, `SSGreatBritain` from 750 to
3,674 t and `SSGreatWestern` from 500 to 2,300 t. `weight` is read by the movement code for buoyancy
and acceleration; a tenfold increase in the Great Eastern's mass makes her acceleration and her
response to a gradient far slower, which is the physically correct direction. The same test would
change another dozen hulls (`ClanLineSteamer` 320 t, `Handysize` 500 t, `SRInvicta` 1,982 t,
`SRIsleOfThanet` 853 t, `SECRQueen` 800 t, `TSSQueenMary` 600 t and others). Those are **not**
changed in this re-audit: their fuel reference mass is supplied through `fuel_ref_weight`, and correcting
the movement mass of the whole fleet needs its own review. The boundary is: this re-audit corrects a
`weight` only where [consumption-recalibration](consumption-recalibration.md) section 6 names the object
or where the same documented displacement is already being written as its `fuel_ref_weight`.

## 9. Unresolved items and accepted approximations

1. **Three diesel-coded hovercraft do not take the non-displacement law.** `SR-N4-Mountbatten-Mk1`,
   `SR-N4-Mountbatten-Mk3` and `SR-N6-Winchester` are hovercraft, but they carry `engine_type=diesel`
   and [consumption-recalibration](consumption-recalibration.md) section 6 limits `fuel_model = 3` to
   the six petrol hovercraft. They keep the displacement-hull law, which understates their fuel at low
   speed and overstates it at high speed. Applying `fuel_model = 3` to them is the physically consistent
   action, but it is outside that scope and is recorded here for a user decision rather than written.
2. **`HSS-1500` has no measured fuel rate.** Its 172,891 mL/km rests on 68,000 kW at a 0.65 load
   factor and a 6,000 t displacement. At the 68,000 kW `.dat` power the coefficient is 196; at the
   reference power implied by the 0.65 load factor it is 301. The accounts recorded in
   [water-derivation](water-derivation.md) section 4.6 that put the class near 6.5 t/h could not be
   traced to a primary source. The figure is kept with `fuel_ref_weight = 6000`; the load factor is
   the item to replace if an operator figure is found.
3. **The early steamer powers remain estimates.** Seventeen of the twenty-four power corrections are
   `ESTIMATE` values anchored on the type and checked by the Admiralty coefficient. Lloyd's Register
   returns of nominal horsepower would replace about a dozen of them with measurements; that source
   was not read in this re-audit.
4. **The `PSWaverley2` and `PSChevalier` ihp/nhp ratios are estimates.** Both use a factor of three to
   four ihp per nhp for a compound or simple oscillating engine. A measured indicator diagram would
   settle each. The `RMSColumba` figure is documented horsepower and does not rest on the ratio.
5. **Forty-eight of the 123 reference masses are `ESTIMATE`, not derived from a documented
   displacement.** The largest are `ChannelPaddleSteamerHull` and `ChannelScrewSteamship` at 3,000 t,
   `BTCLordWarden` at 5,000 t and `Super-Loch` at 1,300 t. The smallest are the inland craft at 20-80 t,
   where an error of a few tonnes is immaterial to the two-thirds power scaling.
6. **`SSGreatEastern`'s 32,160 t is a displacement at load draught, not a deadweight breakdown.** The
   source gives no light displacement, so the cross-check against light plus deadweight cannot be made.
7. **The 90 sail objects and 8 bio objects carry no `fuel_ref_weight`.** They have no priced fuel and
   no `fuel_per_km` charge, so the field is inert on them. The gate in
   [consumption-recalibration](consumption-recalibration.md) section 10.3 should be read as applying to
   fuelled water vehicles; if it is applied literally to every water object, 98 rows would fail for a
   field that has no effect.
8. **`TowpathTractor` is not a vessel.** It is a diesel vehicle on the waterway and takes
   `fuel_ref_weight = 10`, its own mass. The water law then scales its burn by its own mass, which is
   the only mass the object has.
9. **`ClydePuffer` has no measured coal log.** Its 3,780 g/km rests on a documented 100 ihp engine and
   a 0.50 load factor; the folklore "ton of coal a day" is consistent but is not a measurement.
10. **`PSComet`'s 3-4 hp engine is documented, but her coal rate is not.** The 484 g/km uses the
    derivation's 8.00 lb/ihp-hour, which is an estimate for an 1812 engine. The direction of the
    correction (a fivefold reduction from the old 2,419 g/km) is certain; the absolute figure is not.

## 10. Provenance

| Item | Source | Read | Claim tag or grade |
|---|---|---|---|
| Engine water law, keys and defaults | `simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md` sections 4.2 and 5, checked-out tree | 2026-12-03 | CODE |
| Model table and per-model derivation | [water-derivation](water-derivation.md) sections 2 and 4 | 2026-12-03 | CODE |
| 345 object values | `New/boats/**.dat` | 2026-12-03 | CODE |
| Admiralty coefficient and block-coefficient method | Standard naval architecture; formula stated in section 1 | 2026-12-03 | DERIVED |
| `SSGreatEastern`, `SSGreatBritain`, `SSGreatWestern` displacement | [Great Eastern](https://en.wikipedia.org/wiki/SS_Great_Eastern), [Great Britain](https://en.wikipedia.org/wiki/SS_Great_Britain), [Great Western](https://en.wikipedia.org/wiki/SS_Great_Western) | 2026-12-03 | STATED |
| `ClanLineSteamer` deadweight and dimensions | [Empire Barrie](https://www.mastermariners.org.au/stories-from-the-past/4749-empire-barrie-1942) | 2026-12-03 | STATED |
| `PSComet` engine rating | [PS Comet](https://en.wikipedia.org/wiki/PS_Comet), citing Spratt (1958) | 2026-12-03 | STATED |
| `PSIndustry` nominal horsepower | A. C. Whyte, *The Paddle Steamer Industry Engine* (2026), `acwhyte.droppages.com` | 2026-12-03 | STATED |
| `PSChevalier` 500 tons and 150 hp | *Glasgow Herald*, 13 April 1866, quoted at [dalmadan.com](https://www.dalmadan.com/?p=1240) | 2026-12-03 | STATED |
| `PSWaverley2` engine and speed | [PS Waverley (1899)](https://en.wikipedia.org/wiki/PS_Waverley_(1899)); [LNER Encyclopedia](https://www.lner.info/ships/NBR/waverley1899.php) | 2026-12-03 | STATED |
| `RMSColumba` horsepower and dimensions | [PS Columba (I)](https://unofficialcalmac.smsm1.net/calmac_past_columba1.html) | 2026-12-03 | STATED |
| `HSS-1500` GT, dimensions and deadweight | [HSS 1500](https://en.wikipedia.org/wiki/HSS_1500); [Stena Explorer](http://www.faktaomfartyg.se/stena_explorer_1996.htm) | 2026-12-03 | STATED |
| `SealinkHorsa` dimensions and deadweight | [Horsa (1972)](https://faktaomfartyg.se/horsa_1972.htm) | 2026-12-03 | STATED |
| `TTEuropeanFreight` dimensions | [MS Europic Ferry](https://en.wikipedia.org/wiki/MS_Europic_Ferry) | 2026-12-03 | STATED |
| `POPride` deadweight | [Schichau-Seebeck database](http://www.schichau-seebeck-shipyard.com/cgi-bin/database/database.pl?c=33&f=NR&mark=all&t=info) | 2026-12-03 | STATED |
| `POSpirit` dimensions | [MS Oscar Wilde (2010)](https://en.wikipedia.org/wiki/MS_Oscar_Wilde_(2010)) | 2026-12-03 | STATED |
| `POSuperEuropeanFreight` and `POSuperEuropeanMixed` dimensions | [Pride of Burgundy](https://en.wikipedia.org/wiki/Pride_of_Burgundy) | 2026-12-03 | STATED |
| `MVLochfyne`, `Loch`, `MVBalmoral`, `MerseyFerry`, `Super-Loch`, `Island`, `TyneFerry` particulars | [water-gross-tonnage.csv](../cost-balancing/water-gross-tonnage.csv) and the vessel articles cited there | 2026-12-03 | STATED |
| Hovercraft all-up weights | [research-pricing-report-57](../cost-balancing/research-pricing-report-57.md) section 1.7; [SR.N4](https://en.wikipedia.org/wiki/SR.N4); [SR.N6](https://en.wikipedia.org/wiki/SR.N6); [AP1-88](https://en.wikipedia.org/wiki/British_Hovercraft_Corporation_AP1-88) | 2026-12-03 | STATED |
| `ClydePuffer` dimensions | [Basuto, National Historic Ships UK](https://www.nationalhistoricships.org.uk/register/11/basuto) | 2026-12-03 | STATED |
| `TSSKingEdward` displacement | [TS King Edward](https://en.wikipedia.org/wiki/TS_King_Edward) | 2026-12-03 | STATED |

The `.dat` values were read from the checked-out working tree, not from Git history. The working tree
already held unrelated uncommitted changes when this note was written; they do not touch the water
folders.

## 11. Open questions

1. **Should the three diesel-coded hovercraft take `fuel_model = 3`?** `SR-N4-Mountbatten-Mk1`,
   `SR-N4-Mountbatten-Mk3` and `SR-N6-Winchester` are non-displacement craft but the specified scope
   covers only the six petrol hovercraft. The physical law says they should take the linear speed
   exponent; the decision is the user's because it departs from the specified scope.
2. **Should the fleet-wide `weight` correction be made?** This re-audit corrects three Brunel hulls.
   About a dozen other hulls still carry a `weight` far below their displacement (`ClanLineSteamer`
   320 t, `Handysize` 500 t, `SRInvicta` 1,982 t, `SRIsleOfThanet` 853 t, `SECRQueen` 800 t,
   `TSSQueenMary` 600 t). Their fuel reference mass is correct through `fuel_ref_weight`; their
   buoyancy and acceleration are not. A separate physics pass is needed.
3. **Is the HSS 1500 load factor of 0.65 correct?** It sets a reference coefficient of 301, above the
   fast-craft band. A measured fuel rate from an operator would settle the figure.
4. **Should the seventeen `ESTIMATE` early steamer powers be replaced from Lloyd's Register
   nominal-horsepower returns?** That source would convert about a dozen rows from `ESTIMATE` to
   `STATED`.
5. **Should the forty-eight `ESTIMATE` reference masses be replaced with measured displacements?**
   The largest gaps are the generic Channel steamers at 3,000 t each, `BTCLordWarden` at 5,000 t and
   `Super-Loch` at 1,300 t.
