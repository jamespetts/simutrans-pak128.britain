"""Shared model of the engine's vehicle pairing rule and the pakset's coupling categories.

Reimplements, from the Simutrans-Extended source, the parts that decide whether two
vehicles may stand next to each other:

* makeobj's derivation of the per-face placement flags and the partner lists
  (`descriptor/writer/vehicle_writer.cc`, lines 1010-1146);
* `vehicle_desc_t::can_lead`, `can_follow` and `can_couple`
  (`descriptor/vehicle_desc.h`, lines 868-969);
* `coupling_constraints_t` (`dataobj/coupling_constraints.h`).

Scratch tool while the pass is being built.
"""
import csv
import os

ROOT = r"C:\Users\James E. Petts\Documents\Development\Simutrans\PakBritain sources"
NEW = os.path.join(ROOT, "New")
INVENTORY = os.path.join(ROOT, "New", "ai", "coupling", "tools", "rail-inventory-2026-12-20.csv")
CURRENT_INVENTORY = os.path.join(ROOT, "ai", "temp", "rail-inventory.csv")
CLASSIFICATION = os.path.join(NEW, "ai", "coupling", "vehicle-classification.csv")

CAN_BE_HEAD = 1
CAN_BE_TAIL = 2
UNCONNECTABLE = 4
INTERMEDIATE_UNIQUE = 8

CATEGORIES = {
    # bit: (key, english name)
    0: ("drawhook", "Loose-link coupling"),
    1: ("knuckle", "Knuckle coupler"),
    2: ("bsi", "BSI Compact coupler"),
    3: ("tightlock", "Tightlock coupler (electric multiple-unit type)"),
    4: ("dellner", "Dellner coupler"),
    5: ("scharfenberg", "Scharfenberg coupler"),
    6: ("tube_auto", "Underground and early electric automatic coupler"),
    7: ("semi", "Semi-permanent coupler"),
    8: ("off_gauge", "Narrow-gauge, tram or maglev coupler"),
    9: ("vacuum", "Automatic vacuum brake pipe"),
    10: ("simple_vacuum", "Simple vacuum brake pipe"),
    11: ("air", "Automatic air brake pipe"),
    12: ("ep", "Electro-pneumatic brake control wires"),
    13: ("chain", "Clarke & Webb chain brake"),
    14: ("steam_heat", "Steam-heating pipe"),
    15: ("electric_supply", "Electric train supply"),
    16: ("coaching_stock", "Passenger coaching stock body"),
}
KEY_TO_BIT = {v[0]: k for k, v in CATEGORIES.items()}
COUPLING_KEYS = [CATEGORIES[i][0] for i in range(9)]
BRAKE_KEYS = [CATEGORIES[i][0] for i in range(9, 14)]
AUX_KEYS = [CATEGORIES[i][0] for i in range(14, 16)]
COACHING_KEY = "coaching_stock"


def mask(names):
    m = 0
    for n in names:
        n = n.strip()
        if not n:
            continue
        if n not in KEY_TO_BIT:
            raise KeyError("unknown coupling category %r" % n)
        m |= 1 << KEY_TO_BIT[n]
    return m


def mask_names(m):
    return [CATEGORIES[i][0] for i in range(len(CATEGORIES)) if m & (1 << i)]


def year_month(text):
    if not text or text == "-":
        return (2999, 1)
    parts = text.split("-")
    try:
        return (int(parts[0]), int(parts[1]) if len(parts) > 1 and parts[1] else 1)
    except (ValueError, IndexError):
        return (2999, 1)


class Vehicle:
    __slots__ = (
        "name", "file", "waytype", "intro", "retire", "brake_force", "staff",
        "bidirectional", "can_lead_from_rear", "has_front_cab", "has_rear_cab",
        "power", "prev_list", "next_list", "upgrades",
        "front", "rear",  # (provides, requires, requires_any)
        "flags", "leaders", "trailers",
    )

    def faces(self):
        return self.front, self.rear


def _int(text, default=0):
    try:
        return int(str(text).strip())
    except (TypeError, ValueError):
        return default


def split_list(text):
    return [x.strip() for x in (text or "").split(";") if x.strip()]


def derive(rec):
    """makeobj's partner lists and placement flags for one object."""
    def side(entries, front):
        count = 0
        partners = []
        has_none = False
        open_end = True
        for e in entries:
            low = e.lower()
            if low == "any":
                open_end = False
                break
            if low == "none":
                has_none = True
                partners.append(None)
            else:
                partners.append(e)
            count += 1
        flags = 0
        if open_end:
            if count == 0:
                flags |= CAN_BE_TAIL
                if front:
                    if rec.has_front_cab:
                        flags |= CAN_BE_HEAD
                else:
                    if rec.has_rear_cab:
                        flags |= CAN_BE_HEAD
            elif has_none:
                flags |= CAN_BE_TAIL
                cab = rec.has_front_cab if front else rec.has_rear_cab
                if (not rec.bidirectional) or rec.can_lead_from_rear or cab:
                    flags |= CAN_BE_HEAD
                if count == 1:
                    flags |= UNCONNECTABLE
            else:
                if count == 1:
                    flags |= INTERMEDIATE_UNIQUE
        return flags, count, partners

    prev_flags, leader_count, leaders = side(rec.prev_list, True)
    next_flags, trailer_count, trailers = side(rec.next_list, False)
    # Auto setting (support old .dat): front
    if rec.has_front_cab == 255:
        if (not rec.power) and rec.bidirectional and not rec.can_lead_from_rear:
            prev_flags &= ~CAN_BE_HEAD
    # Auto setting: rear
    if rec.has_rear_cab == 255 and (next_flags & CAN_BE_HEAD):
        if (rec.bidirectional and not rec.can_lead_from_rear and not rec.power) or (not rec.bidirectional):
            next_flags &= ~CAN_BE_HEAD
    rec.flags = (prev_flags, next_flags)
    rec.leaders = leaders
    rec.trailers = trailers
    return rec


def split_words(text):
    """Split a classification field, whose categories are separated by spaces or semicolons."""
    return [x for x in (text or "").replace(";", " ").split() if x]


def load_inventory(path=INVENTORY, classification=None):
    out = {}
    with open(path, encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            v = Vehicle()
            v.name = row["name"]
            v.file = row["file"]
            v.waytype = row["waytype"]
            v.intro = year_month(row["intro"])
            v.retire = year_month(row["retire"])
            v.brake_force = row["brake_force"]
            v.staff = row["staff"]
            v.bidirectional = bool(_int(row["bidirectional"]))
            v.can_lead_from_rear = bool(_int(row["can_lead_from_rear"]))
            v.has_front_cab = _int(row["has_front_cab"], 255)
            v.has_rear_cab = _int(row["has_rear_cab"], 255)
            v.power = _int(row.get("power", "0"))
            v.prev_list = split_list(row["prev_list"])
            v.next_list = split_list(row["next_list"])
            v.upgrades = split_list(row["upgrades"])
            v.front = (0, 0, 0)
            v.rear = (0, 0, 0)
            derive(v)
            out[v.name] = v
    if classification:
        with open(classification, encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                v = out.get(row["name"])
                if v is None:
                    continue
                v.front = tuple(mask(split_words(row[c])) for c in ("front_provides", "front_requires", "front_requires_any"))
                v.rear = tuple(mask(split_words(row[c])) for c in ("rear_provides", "rear_requires", "rear_requires_any"))
    return out


# ---------------------------------------------------------------- engine rule

def _unmet_requires(own, other):
    return own[1] & ~other[0]


def _unmet_requires_any(own, other):
    return 0 if (own[2] & other[0]) else own[2]


def can_lead(a, b, a_rev, b_rev):
    """a is ahead of b; tests a's trailing face against b's leading face."""
    own_face = a.front if a_rev else a.rear
    if b is None:
        flags = a.flags[0] if a_rev else a.flags[1]
        partners = a.leaders if a_rev else a.trailers
        return _by_partner_list(flags, partners, None)
    if a_rev:
        count = len(a.leaders)
    else:
        count = len(a.trailers)
    if count > 0:
        flags = a.flags[0] if a_rev else a.flags[1]
        partners = a.leaders if a_rev else a.trailers
        return _by_partner_list(flags, partners, b.name)
    other_face = b.rear if b_rev else b.front
    return not _unmet_requires(own_face, other_face) and not _unmet_requires_any(own_face, other_face)


def can_follow(b, a, b_rev, a_rev):
    """b is behind a; tests b's leading face against a's trailing face."""
    own_face = b.rear if b_rev else b.front
    if a is None:
        flags = b.flags[1] if b_rev else b.flags[0]
        partners = b.trailers if b_rev else b.leaders
        return _by_partner_list(flags, partners, None)
    count = len(b.trailers) if b_rev else len(b.leaders)
    if count > 0:
        flags = b.flags[1] if b_rev else b.flags[0]
        partners = b.trailers if b_rev else b.leaders
        return _by_partner_list(flags, partners, a.name)
    other_face = a.front if a_rev else a.rear
    return not _unmet_requires(own_face, other_face) and not _unmet_requires_any(own_face, other_face)


def _by_partner_list(flags, partners, other_name):
    if flags & UNCONNECTABLE and other_name is not None:
        return False
    if not partners:
        # list-less face at the end of a consist, or an end position
        if flags & CAN_BE_TAIL:
            return True
        return other_name is not None
    for p in partners:
        if p == other_name:
            return True
    return False


def can_couple(a, b, a_rev, b_rev):
    return can_lead(a, b, a_rev, b_rev) and can_follow(b, a, b_rev, a_rev)


def pair_status(a, b):
    """Return (accepted_now, accepted_if_flip_both, accepted_any).

    accepted_now  : both vehicles stand unreversed (a ahead of b)
    flip_both     : both vehicles stand reversed
    accepted_any  : some orientation of the two vehicles is accepted
    """
    now = can_couple(a, b, False, False)
    flip = can_couple(a, b, True, True)
    any_ = now or flip or can_couple(a, b, True, False) or can_couple(a, b, False, True)
    return now, flip, any_


def can_be_front(v, rev=False):
    return can_follow(v, None, rev, False)


def can_be_tail(v, rev=False):
    return can_lead(v, None, rev, False)
