---
status: draft
verified: simutrans-extended working tree, 2026-12-20 (coupling constraints and per-consist staff implemented, uncommitted); New working tree, 2026-12-20
---
# Coupling constraints and per-consist staff: engine mechanics and `.dat` parameters

**Covers**: what the Simutrans-Extended engine does with the `coupling_constraint_*` and
`consist_staff[N]` keys, what happens when a key is omitted, which face decides a pairing,
and how per-consist staff are counted and charged. The categories themselves are in
[categories](categories.md). The engine's own notes are
`simutrans-extended-sources/ai/ex-15/coupling-and-crew.md`.

## Terms

- **Coupling face**: one end of a vehicle. The *front face* is the `Constraint[Prev]` side
  and the *rear face* is the `Constraint[Next]` side.
- **Partner list**: the vehicles named by `Constraint[Prev][N]` and `Constraint[Next][N]`.
- **Coupling category**: a number from 0 to 15 naming equipment or an interface that a face
  may offer or need. The pakset chooses the numbers and their meaning.
- **Provides**: the set of categories a face offers to the neighbouring face.
- **Requires**: the categories the neighbouring face must all have.
- **Requires any of**: the categories of which the neighbouring face must have at least one.
- **Meeting faces**: the two faces in contact between neighbouring vehicles.
- **Engine-side neighbour**: the vehicle on the side of a fitted vehicle towards the engine
  that works the train's brake.
- **Per-consist staff**: staff a consist needs once, at the largest number any one of its
  vehicles declares, rather than once per vehicle.

## The pairing rule

`coupling_constraints_t` (`dataobj/coupling_constraints.h`) holds three sixteen-bit masks
per face. Bit *n* names category *n*. `vehicle_desc_t` holds one set per face
(`descriptor/vehicle_desc.h`).

Two meeting faces may stand together only if each face accepts the other. A face accepts
another face when:

- every category in the first face's requires set is in the second face's provides set; and
- the first face's requires-any set is empty, or at least one member of it is in the second
  face's provides set.

There is no negation: a face states what it needs, and a face that provides nothing is
accepted only by a neighbour that requires nothing of it.

## Which face decides

- A face with a partner list decides by that list and by its placement flags alone. Its own
  categories do not veto a pairing; they are visible to the neighbour.
- A face without a partner list decides by the pairing rule against the neighbour's
  categories. A face with no list and no category imposes no condition on its neighbour.
- The end of a consist is decided by the placement flags of the face at that end, and never
  by categories. A fitted vehicle at the end of a train is not tested against a neighbour
  there.

`makeobj` counts `none` as a list of one null entry, so a face whose only entry is `none` is
a face with a partner list. A face whose only entry is `any`, and a face with no entry, has
no partner list.

## Meeting faces and orientation

`vehicle_desc_t::can_lead`, `can_follow` and `can_couple` read the face that is physically
in contact. A vehicle that stands turned round in a consist (`vehicle_t::is_reversed()`)
presents its other face to each neighbour; `set_reversed()` acts only on a bidirectional
vehicle, and `convoi_t::reverse()` flips the flag of every bidirectional vehicle when a
consist reverses. The callers that pass the saved orientation are `convoi_t::check_validity()`,
the consist-order helpers in `simconvoi.cc`, and the depot assembly and second-hand purchase
in `simtool.cc` and `simdepot.cc`. The depot's automatic assembly tries the candidate
vehicle in its current orientation first and then the other way round.

A consist is valid when the head may stand first, the tail may stand last, and every
adjacent pair couples; `convoi_t::check_validity()` tests the consist in that order.

## The `.dat` keys

```
coupling_constraint_provides[face][N]
coupling_constraint_requires[face][N]
coupling_constraint_requires_any[face][N]
```

- `face` is `front` or `rear`. Case is not significant.
- `N` is a slot number from 0 to 15. The slots of one mask need not be consecutive, and the
  order of the slots has no meaning; only the set of category numbers matters.
- The value is the category number, from 0 to 15. A value of 16 or more is reported as a
  warning by makeobj and ignored. A slot without a key is skipped.
- If a mask has no key, it is empty. An empty provides mask leaves the face offering
  nothing, so a neighbour that requires any category refuses it.
- A face that has a partner list still shows its categories in the depot, vehicle details
  and fleet windows, and its provides set is read by its neighbour.
- The keys are numeric. A trailing `#` comment on the key line is not read, and the project
  rule places such comments on their own `#` line.

## Per-consist staff

```
consist_staff[N]
```

- `N` is the staff type index from `config/staff.tab`; the value is a number of whole
  persons.
- The key writes a separate map from `staff[N]` and `staff_hundredths[N]`; a vehicle that
  declares the same type in both maps is charged for both.
- A comment on the key line is read by makeobj as part of the value. Comment lines go above
  the key.
- If the key is absent, the vehicle declares no per-consist staff.

`convoi_t::get_staff_count(type)` sums three parts:

| Part | Rule |
|---|---|
| Drivers | one driver per distinct non-zero `multiple_working_type` among the vehicles that declare drivers of that type, counted at the largest number a vehicle of that type declares; a vehicle whose multiple-working type is zero pays its own |
| Per-vehicle staff | `staff_hundredths` summed over the consist and rounded up once |
| Per-consist staff | the largest number any vehicle of the consist declares in `consist_staff` |

`convoi_t::get_vehicle_staff_count(index, type)` charges a driver or a per-consist person to
the first vehicle in order that holds the largest number in its group. That vehicle is also
the one whose cell carries the person in the consist details window; a guard who travelled
at the rear of a train appears on the first vehicle of the consist that carries a guard's
accommodation. The headcount does not depend on which vehicle that is.

The salary is the `staff.tab` rate for the month multiplied by the headcount, settled
monthly and whenever the vehicle set changes.

## Serialisation and compatibility

- A vehicle that declares a coupling category or per-consist staff is written with a tail
  for each: the coupling tail holds the six masks as sixteen-bit values (vehicle extended
  version 21), the staff tail a staff map in the encoding of the earlier staff maps (version
  22). Both tails follow the version 20 tail.
- A pak that contains either tail requires an engine and a makeobj built from source that
  reads and writes those versions. An engine that predates them rejects the pak at load.
- The six coupling masks are inputs to `vehicle_desc_t::calc_checksum()`; the staff maps are
  not. Network peers therefore need the same pakset after this pass.
- Neither mechanism adds simulation state: the pairing result and the headcount are
  functions of the descriptors and of the saved per-vehicle orientation, so the savegame
  format does not change.

## Windows

| Window | What it shows |
|---|---|
| Depot vehicle specification and the pickers that host it | three rows of coupling categories per face with category names; a note naming the category that fails when a vehicle cannot be appended or inserted in its saved orientation; "(per consist)" beside the count of a per-consist staff type |
| Depot consist summary | per staff type the consist headcount and the total |
| Vehicle details | a two-column table of coupling categories, columns Front and Rear, rows provides, requires and requires any of |
| Consist details | the per-consist note on the staff type row and the per-vehicle cells |
| Fleet Management | the coupling categories in the type's specification |
| Replace and the Consist Order editor | compatibility from the meeting faces in their saved orientations |
| Line Management | per staff type the line's headcount and monthly cost |

A category that has no `coupling_constraint_<n>_description` entry in the pakset's text is
shown by its number.

## Open questions

- The engine's own note asks whether a face with a partner list should also be able to veto
  a pairing with its own categories.
