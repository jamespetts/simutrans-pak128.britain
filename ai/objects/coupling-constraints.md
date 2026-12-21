---
status: draft
verified: New working tree, 2026-12-20 (coupling pass applied)
---
# Coupling constraints

**Covers**: which vehicles may stand next to which in a consist: the `Constraint[Prev]` and
`Constraint[Next]` partner lists, the `none` and `any` keywords, the placement flags, and the
coupling categories that decide a face without a partner list. Keyed from
[vehicle](vehicle.md).

Terms used here are defined in
[coupling/engine-mechanics](../coupling/engine-mechanics.md#terms): *coupling face*,
*partner list*, *meeting faces*.

## What decides a face

- A face with a partner list decides by that list and by its placement flags alone. Its own
  coupling categories are visible to its neighbour and do not veto a pairing.
- A face without a partner list decides by its coupling categories, against the categories
  of the neighbouring face. A face with no list and no category imposes no condition.
- The end of a consist is decided by placement flags.

## Partner-list syntax

- Each `Constraint[Prev][i]` names one vehicle that may sit ahead of this one; each
  `Constraint[Next][i]` names one vehicle that may sit behind it. Multiple indices are
  alternatives. makeobj resolves each name to a vehicle at compile time.
  `[CODE simutrans-extended master @ 7655609]`
- `none` as the single entry means the end is closed: `Constraint[Prev][0]=none` allows the
  vehicle only at the front of a consist, and `Constraint[Next][0]=none` disallows any
  followers. `[CODE simutrans-extended master @ 7655609]`
- `any` as the single entry means that end takes its neighbour from the categories and
  cannot stand at the end of a consist. It must not be combined with other entries.
  `[CODE simutrans-extended master @ 7655609]`
- With no entries at all, the end takes its neighbour from the categories and its placement
  flags follow from cabs, power and direction flags as below.
  `[CODE simutrans-extended master @ d09e920]`
- Objects in one file are separated by a line of two or more dashes. makeobj reads an object
  up to that line, so a new object added to a file starts after one.
  `[CODE simutrans-extended dataobj/tabfile.cc]`

## Placement flags

- At compile time makeobj derives per-end placement flags: `can_be_head` (may lead),
  `can_be_tail` (may trail), `unconnectable` (closed end that still allows the vehicle
  itself at that end position), and `intermediate_unique` (a single named neighbour,
  mid-consist only). Combined values give `only_at_front` and `only_at_end`.
  `[CODE simutrans-extended master @ 7655609]`
- A face with a list of two or more names and no `none` has no head or tail flag, so the
  vehicle can stand neither first nor last at that end. Replacing such a list with `any`
  keeps that placement.
- The game derives the same flags at load for old pak data through `fix_basic_constraint`,
  and the consist assembler enforces them when coupling.
  `[CODE simutrans-extended master @ 7655609]`

## Direction flags and cabs

- `bidirectional` marks vehicles that can operate in either direction; at compile time it
  grants tail placement on an open front end, and with power it grants head placement on an
  open rear end. `[CODE simutrans-extended master @ 7655609]`
- `can_lead_from_rear` marks vehicles that can lead a consist from its rear. It is obsolete
  and is folded into the rear placement flags; at load, a vehicle with it set but without
  `bidirectional` gains `bidirectional`. `[CODE simutrans-extended master @ 7655609]`
- `has_front_cab` and `has_rear_cab` grant head placement on the respective end. Left
  unspecified (255), they default from the other flags: an unpowered bidirectional vehicle
  without rear-lead loses head placement on an open rear end (the brake-van rule), and a
  non-bidirectional vehicle without rear-lead likewise cannot lead from that end.
  `[CODE simutrans-extended master @ 7655609]`

## Which lists the pakset keeps

The 2026-12-20 pass replaced the long enumerations of era stock on unpowered carriages,
vans and wagons with the category rule: a face with at least sixteen named partners across
at least three files becomes a face with no partner list or with `any`. The lists that
remain are these.

- **Fixed formations**: the parts of a multiple unit, an articulated set or a tender and its
  engine, and other lists whose partners are all in one file or fewer than sixteen.
- **Multiple working**: the unit ends that name the other units a class works with, and the
  push-pull sets whose coaches name the engines fitted to work them.
- **Categories coarser than the stock**: every list on a face whose coupler is a BSI,
  Tightlock, Dellner, Scharfenberg, fixed knuckle, Underground, semi-permanent or
  narrow-gauge, tram and maglev category.

The categories, the rule and the pass record are in [coupling](../coupling.md). The
`coaching_stock` category (16), added on 2026-12-21, provides the Mark 1 and earlier
brake-at-both-ends rule on category-decided faces; the remaining named lists stay decided
by their list.

## Open questions

- Which of the remaining lists could be replaced by a finer category if the category count
  were raised above seventeen.
