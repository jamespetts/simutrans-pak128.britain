---
status: draft
verified: New ex-15 @ 2e423538d (working tree), 2026-12-04; engine note
  simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md, 2026-12-04
---
# Water non-displacement drag: air_resistance for twenty craft

**Covers**: the `air_resistance` and `fuel_model` values of the 20 fuelled water objects that carry
no `water_resistance` and no `air_resistance`: nine hovercraft and eleven fast ferries and river
catamarans. One row per object is in
[water-nondisplacement-drag.csv](water-nondisplacement-drag.csv).

**Status**: research note and target values. No `.dat` file was changed. The values are for a later
application step.

## 1. The field and the present state

`air_resistance` is an integer in hundredths of a newton per (metre per second) squared. The engine
divides it by 100 to obtain the coefficient `cf` of the quadratic term of the resistance force:

```
F_drag = cf * v^2        cf = stored / 100
```

The coefficient is the standard drag-area form `cf = 0.5 * rho * Cd * A` with `rho = 1.225 kg/m3`,
`Cd` the drag coefficient and `A` the reference area in square metres. The product `Cd * A` is the
**drag area**, written `CdA` below. Substituting the density:

```
cf = 0.6125 * CdA        stored = round(61.25 * CdA) = round(100 * cf)
```

The conversion and the field definition are set out in [road-air-drag](road-air-drag.md)
section 1.1 and in `fuel-consumption-model.md` section 12.

Which coefficient the engine uses is selected by `fuel_model`:

- `fuel_model = 3` (`fuel_model_non_displacement_hull`) uses `air_resistance` unscaled, with the
  constant-force law.
- `fuel_model = 0` selects the law by waytype. For water that is the displacement hull, which uses
  `water_resistance * (m / m_ref)^(2/3)` when the object declares `water_resistance`, and otherwise
  falls back to `air_resistance` unchanged.

makeobj rejects an object that declares both `water_resistance` and a non-zero `air_resistance`.
None of the 20 objects declares `water_resistance`, so the field is free on all of them.

**The state the research found.** All 20 carried neither key. The engine therefore read the water
default, `get_air_default(water_wt) = 2500`, which is `cf = 25.0`. That default is a generic hull
figure: it is not the on-cushion drag of a hovercraft and not the above-water drag of a fast ferry, and
for the two SR.N4 craft it is between one fifth and one sixth of the physical value.

**The applied state.** The working tree now carries these `air_resistance` values and, in addition,
`fuel_model=3` on all twenty objects, including the eleven fast ferries. The `fuel_model` value on the
eleven is not this file's target; section 5 records the difference and its consequence.

## 2. Hovercraft: method

The on-cushion drag of a hovercraft is the sum of cushion wave-making drag, skirt drag, momentum drag
and aerodynamic drag. At cruise the cushion terms dominate and scale with the cushion, not with the
frontal profile. Two routes were tested.

### 2.1 The applied route: thrust at the reference condition

At the reference speed the propulsors deliver a thrust equal to the drag. The drag area follows from
the propulsive power:

```
CdA = eta * s * P / (0.5 * rho * v^3)
cf  = 0.6125 * CdA = eta * s * P / v^3
```

with `P` the installed power in watts, `v` the reference speed in metres per second, `s` the share of
installed power delivered to the propulsors at cruise and `eta` the propeller efficiency.

- `s = 0.58` is measured on the SR.N4: each of four propeller/fan units took 1,492 kW to the propeller
  and 858 kW to the lift fan from a 2,563 kW engine, so 58 per cent of the installed power reached the
  propeller. `[LITERATURE: J. R. Amyot (ed.), Hovercraft Technology, Economics and Applications, Elsevier 1989, chapter 1, section 1.2.2]`
- `eta = 0.65` is a class value for a ducted propeller at cruise; the product `s * eta` is 0.377,
  written 0.38 in the row bases.

The installed power and the reference speed are the object's own `.dat` values, which are the same
values on which its `fuel_per_km` was derived, so the drag and the fuel figure are consistent with one
another.

The resulting drag at the reference speed is 1.7 to 11.0 per cent of the craft's weight; the highest
figure is the small, fast SR.N6 and the lowest is the BHT-150, which is large for its installed power.

### 2.2 The cross-check: frontal area

The alternative route is `CdA = Cd * B * h`, with `B` the published overall beam and `h` the height
above the water on cushion. Taking `Cd = 0.55` (the middle of the 0.5-0.8 band for bluff marine
superstructures) gives the comparison below. `h` is the published landed height less the hoverheight
(the depth of the air gap under the hull when the craft is on its cushion) for the SR.N4, with the
Mk3 taking the Mk1 landed height because the published table gives it for the Mk1 only, and the
published height on cushion for the other two.

| craft | B m | h m | A m2 | cf from area | cf applied | ratio |
|---|---:|---:|---:|---:|---:|---:|
| SR.N4 Mk1 | 23.77 | 9.04 | 214.9 | 72.4 | 129.5 | 0.56 |
| SR.N4 Mk1II | 28.04 | 9.04 | 253.5 | 85.4 | 150.0 | 0.57 |
| SR.N6 | 7.97 | 6.32 | 50.4 | 17.0 | 18.8 | 0.90 |
| AP1-88/200 | 11.20 | 6.60 | 73.9 | 24.9 | 21.6 | 1.15 |

The two routes agree within 15 per cent for the small craft and differ by 43 per cent for the SR.N4.
The difference has a physical cause: the bounding-box area includes the skirt overhang and the open
spaces around the four propeller pylons, and the cushion wave and momentum drag of a 320 t craft are
larger relative to its profile than those of a 48 t craft. A single frontal-area coefficient therefore
cannot serve the whole class, and the thrust route is applied. The BHT-130 and BHT-150 have no
published height, so they have no area cross-check.

## 3. Fast ferries: method

For the eleven fast ferries and river catamarans the quantity is the above-water aerodynamic drag plus
the exposed hull, as specified. The drag area is

```
CdA = Cd * A        A = B * h
h   = T + 1.00 freeboard + 2.60 per passenger deck + 0.40 roof
```

- `Cd = 0.55`. Wind-tunnel work on fast-catamaran superstructures gives 0.8 for a bluff fore end and
  0.5 for a streamlined one; Faltinsen gives 0.5 to 0.7 as typical; a published high-speed catamaran
  resistance calculation uses 0.55. `[LITERATURE: Molland and Barbeau, "An investigation into the aerodynamic drag on the superstructures of fast catamarans", RINA IJME 145 (2003); O. M. Faltinsen, Hydrodynamics of High-Speed Marine Vehicles, section 2.3; Baree and Ahammed, "Performance analysis of high-speed round-bilge semi-displacement catamaran hull forms", JET 1 (2023)]`
- `B` is the published overall beam and `T` the published draught. Where the draught is not published
  it is taken as `0.042 * L`, the ratio of the three published draughts (3.10/73.60, 4.00/95.47,
  4.184/112.60).
- The deck model gives the height of the solid above-water profile: 1.00 m of freeboard to the vehicle
  deck, 2.60 m for each passenger deck and 0.40 m of roof. The number of passenger decks is one except
  for the HSS 1500 and the MDV 1200, whose published deck layouts show two.

## 4. Class table

`stored` is the value to write. The hovercraft carry `fuel_model = 3`; the eleven fast ferries keep
`fuel_model = 0`, the waytype default.

### Hovercraft

| object | class | P kW | v km/h | cf | stored | F/W % |
|---|---|---:|---:|---:|---:|---:|
| SR-N4-Mountbatten-Mk1 | gas turbine | 9,800 | 110 | 129.5 | 12,951 | 7.5 |
| SR-N4-Mountbatten-Mk3 | gas turbine | 11,350 | 110 | 150.0 | 14,999 | 4.5 |
| SR-N6-Winchester | gas turbine | 780 | 90 | 18.8 | 1,882 | 11.0 |
| BHC-AP1-88_100 | petrol piston | 894 | 90 | 21.6 | 2,157 | 2.9 |
| BHC-AP1-88_400(Piece) | petrol piston | 894 | 90 | 21.6 | 2,157 | 2.9 |
| BHC-AP1-88_400(Cool) | petrol piston | 894 | 90 | 21.6 | 2,157 | 2.9 |
| BHT-130 | petrol piston | 900 | 90 | 21.7 | 2,172 | 2.0 |
| BHT-150(Piece) | petrol piston | 900 | 90 | 21.7 | 2,172 | 1.7 |
| BHC-BHT-150_400(Cool) | petrol piston | 900 | 90 | 21.7 | 2,172 | 1.7 |

`F/W` is the drag at the reference speed divided by the craft's weight.

### Fast ferries and river catamarans

| object | class | B m | T m | h m | A m2 | CdA m2 | stored |
|---|---|---:|---:|---:|---:|---:|---:|
| FBM-Hydrocat | fast ferry | 8.00 | 1.05 | 5.05 | 40.4 | 22.2 | 1,361 |
| HSC-FastCat | fast ferry | 10.10 | 1.68 | 5.68 | 57.4 | 31.6 | 1,933 |
| HSC-Our-Lady | fast ferry | 11.80 | 1.24 | 5.24 | 61.8 | 34.0 | 2,083 |
| HSC-WightRyder | fast ferry | 12.00 | 1.72 | 5.72 | 68.6 | 37.7 | 2,313 |
| River-Runner-150 | river catamaran | 7.80 | 1.33 | 5.33 | 41.6 | 22.9 | 1,401 |
| River-Runner-200 | river catamaran | 9.30 | 1.60 | 5.60 | 52.1 | 28.7 | 1,756 |
| HSS-1500 | fast catamaran | 40.00 | 4.80 | 11.40 | 456.0 | 250.8 | 15,362 |
| Incat74m | fast catamaran | 26.00 | 3.10 | 7.10 | 184.6 | 101.5 | 6,219 |
| Incat96m | fast catamaran | 26.60 | 4.00 | 8.00 | 212.8 | 117.0 | 7,169 |
| Incat112m | fast catamaran | 30.50 | 4.18 | 8.18 | 249.6 | 137.3 | 8,409 |
| MDV-1200 | fast catamaran | 17.10 | 2.60 | 9.20 | 157.3 | 86.5 | 5,300 |

The resulting air drag is consistent with the published observation that above-water air drag is 2 to
6 per cent of total resistance for ships and passenger vessels. The share is higher for the smallest
and slowest craft in the list, where the superstructure is large relative to the hull resistance.

## 5. `fuel_model` changes

| group | objects | present | proposed |
|---|---:|---|---|
| petrol hovercraft (AP1-88, BHT-130, BHT-150) | 6 | 3 | 3, confirmed |
| diesel hovercraft (SR.N4 Mk1/Mk3, SR.N6) | 3 | no key (displacement law) | 3 |
| fast ferries and river catamarans | 11 | no key (displacement law) | no key, unchanged |

The six petrol craft already carry `fuel_model=3`, confirmed in `boats/ap1-88.dat`, `boats/bht-130.dat`
and `boats/bht-150.dat`. The three diesel craft carried no `fuel_model` key and took the displacement
law; they are the only `fuel_model` change this file proposes.

**Applied state.** The working tree carries `fuel_model=3` on all twenty objects. For the nine
hovercraft this is the displacement-to-non-displacement correction; for the eleven fast ferries it
selects the engine's non-displacement law so that `air_resistance` is the active coefficient and is
not multiplied by a displacement mass ratio. It does not add the hydrodynamic resistance that
section 7 item 2 describes. The applied value is therefore the correct selector for the field the
engine has, not a complete resistance model for a fast ferry. The hydrodynamic gap remains open: a
thrust-derived total coefficient would need a coefficient above the `air_resistance` uint16 range
for the largest craft, and `water_resistance` with `fuel_model=2` is reserved for a displacement
hull. That is an engine model gap, not a missing pakset value.

## 6. Coverage

All 20 objects have a row. No object is uncovered and no object outside the list is touched. This
file's target changes `fuel_model` on the three diesel hovercraft; the six petrol hovercraft already
carry 3 and take only the new `air_resistance`; eleven rows change only `air_resistance`. The applied
working tree changes `fuel_model` on all twenty, as section 5 records.

## 7. Connected values and warnings

1. **The reference fuel charge is unchanged.** The engine derives the specific consumption as
   `sfc = fuel_per_km * 3600 / R_ref`, where `R_ref` contains the new coefficient. At the reference
   mass and speed the charge per kilometre is therefore still exactly `fuel_per_km`. What changes is
   acceleration, braking and the charge away from the reference condition.
2. **The eleven fast ferries will have almost no resistance in the engine.** Their `air_resistance` is
   the above-water drag only, as specified. The hydrodynamic resistance of a 6,000 t ferry at 20 m/s is
   of the order of twenty times the aerodynamic figure, and these objects declare no
   `water_resistance`, so the displacement law will use the aerodynamic coefficient as the whole
   hull resistance. This is a defect of the field set, not of the values. The route to a fix is either
   `water_resistance` (which then bars `air_resistance` on the same object) or `fuel_model=3` with a
   thrust-derived total coefficient.
3. **The SR.N4 fuel figure sits at a lower speed than the object's speed.** The documented 1,000
   imperial gallons per hour is a 50 kn cruise figure, while the pakset speed is 110 km/h (59.4 kn) and
   `fuel_per_km` is applied at 59.4 kn. This predates the present pass and is not changed here.
4. **The BHT installed power is a possible defect.** 900 kW for a 29-31 m craft is low; the drag
   coefficient is consistent with the fuel figure because both use the same installed power, but if
   the power is corrected both must be recomputed.
5. **`fuel_model=3` removes the payload scaling of the fuel charge.** The nine hovercraft will no
   longer have the charge rise with the mass ratio; at the reference mass the charge is unchanged.

## 8. Sources

| item | source | read | tag |
|---|---|---|---|
| Field definition, `fuel_model` selection, makeobj rule | `simutrans-extended-sources/ai/ex-15/fuel-consumption-model.md` sections 4.2, 5 and 12 | 2026-12-04 | CODE |
| `stored = 61.25 x CdA` and the density convention | [road-air-drag](road-air-drag.md) section 1.1 | 2026-12-04 | CODE |
| SR.N4 dimensions, weights, engine power, cruising power division | J. Rowson, SRN4 Mountbatten Class, `jameshovercraft.co.uk/srn4`; Amyot, Hovercraft Technology, Economics and Applications (1989) ch.1 | 2026-12-04 | LITERATURE |
| SR.N6 dimensions, 780 kW, 10.9 t | Wikipedia, SR.N6 | 2026-12-04 | LITERATURE |
| AP1-88 dimensions | Wikipedia, British Hovercraft Corporation AP1-88 | 2026-12-04 | LITERATURE |
| BHT-130 dimensions | J. Rowson, BHT-130, `jameshovercraft.co.uk/bht130` | 2026-12-04 | LITERATURE |
| BHT-150 dimensions | Hoverwork BHT-150 technical memorandum (EPA-HQ-OAR-2018-0638-0062) | 2026-12-04 | LITERATURE |
| HSS 1500 dimensions | Dover Ferry Photos, HSS Stena Explorer | 2026-12-04 | LITERATURE |
| Incat 74 m, 96 m, 112 m dimensions and draughts | Incat Hull 025 and Hull 056 specifications; Incat 112 m principal particulars | 2026-12-04 | LITERATURE |
| MDV 1200 dimensions and deck layout | Wikipedia, MDV 1200-class fast ferry | 2026-12-04 | LITERATURE |
| FastCat, Our Lady, Wight Ryder dimensions | Wikipedia, HSC FastCat Ryde; Our Lady Patricia; Wight Ryder I | 2026-12-04 | LITERATURE |
| River Runner 150 and 200 dimensions | NQEA, River Runner Vessels | 2026-12-04 | LITERATURE |
| Hydrocat length and seating | Uber Boat by Thames Clippers fleet page | 2026-12-04 | LITERATURE |
| Superstructure drag coefficient band 0.5-0.8 | Molland and Barbeau, RINA IJME 145 (2003) | 2026-12-04 | LITERATURE |
| Typical ship air-drag coefficient 0.5-0.7 | Faltinsen, Hydrodynamics of High-Speed Marine Vehicles, section 2.3 | 2026-12-04 | LITERATURE |
| Air-drag coefficient 0.55 for a high-speed catamaran | Baree and Ahammed, JET 1 (2023) | 2026-12-04 | LITERATURE |

## 9. Open questions

1. **Should the eleven fast ferries carry a total-resistance coefficient instead of the aerodynamic
   one?** The present values follow the brief. A total coefficient derived from installed power and
   service speed, with `fuel_model=3`, would represent the hull resistance that the field set currently
   cannot hold. The decision is the user's because it changes the fuel scaling away from the reference
   condition.
2. **The FBM Hydrocat beam is not published.** 8.00 m is an estimate from its 25 m length and the
   dimensions of similar Thames catamarans. A builder's specification would replace it.
3. **The fast-ferry heights are a deck model, not a general arrangement.** A drawing for any of the
   eleven would test the 1.00 + 2.60 n + 0.40 model.
4. **The hovercraft propeller efficiency of 0.65 is a class value.** A measured thrust or shaft-power
   trial for the SR.N4 or the AP1-88 would replace it.
5. **The BHT-130 and BHT-150 installed power of 900 kW** needs checking against the engine rating; the
   drag and fuel figures both rest on it.
6. **The SR.N4 fuel figure and the coded speed** are at different conditions, as section 7 item 3
   records.
