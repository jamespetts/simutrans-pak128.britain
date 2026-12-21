"""Design regression tests for the 2026-12-20 coupling pass, run through the engine-rule oracle.

Each test states a formation as a list of (object name, reversed) in order from the
front of the train, with a locomotive and its tender at the head. The oracle decides
every adjacent pair exactly as `vehicle_desc_t::can_couple` does, and the two end
positions by the placement flags.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coupling_lib as cl  # noqa: E402

ROOT = cl.ROOT
A = cl.load_inventory(os.path.join(ROOT, "ai", "temp", "rail-inventory.csv"), classification=os.path.join(ROOT, "New", "ai", "coupling", "vehicle-classification.csv"))
META = {r["name"]: r for r in csv.DictReader(open(os.path.join(ROOT, "New", "ai", "coupling", "vehicle-classification.csv"), encoding="utf-8"))}


def find(**kw):
    out = []
    for name, r in META.items():
        if name not in A:
            continue
        if all(r[k] == v for k, v in kw.items()):
            out.append(name)
    return sorted(out)


def one(**kw):
    xs = find(**kw)
    assert xs, kw
    return xs[0]


def engine_pair(pred):
    """A locomotive and its tender, as the head of a formation."""
    for name in sorted(A):
        v = A[name]
        if META[name]["kind"] != "loco" or not pred(META[name]):
            continue
        for t in v.trailers:
            if t in A and META[t]["kind"] == "tender" and pred(META[t]) and not A[t].trailers:
                return [(name, False), (t, False)]
    raise AssertionError("no engine pair")


VAC_ENGINE = engine_pair(lambda r: r["systems"] == "vacuum" and r["front_cpl"] == "draw")
NO_BRAKE_ENGINE = engine_pair(lambda r: r["systems"] == "" and r["front_cpl"] == "draw" and A[r["name"]].intro[0] < 1860)
CHAIN_ENGINE = engine_pair(lambda r: "chain" in r["systems"] and r["front_cpl"] == "draw")
FITTED_VAC = one(role="fitted", systems="vacuum", kind="wagon", front_cpl="draw")
PIPED_VAC = one(role="piped")
UNFITTED = [n for n in find(role="unfitted", kind="wagon", front_cpl="draw") if A[n].prev_list == ["any"] and A[n].next_list == ["any"]][0]
BRAKE_VAN = one(role="unfitted", kind="wagon", guard="vehicle")
FITTED_AIR = one(role="fitted", systems="air", kind="wagon")
SIMPLE_VAC = one(role="fitted", systems="simple_vacuum", kind="coach")
VAC_COACH = one(role="fitted", systems="vacuum", kind="coach", guard="consist")
CHAIN_COACH = one(role="fitted", systems="chain", kind="coach")
CHAIN_BRAKE = one(role="fitted", systems="chain", kind="coach", guard="consist")
CHAIN_TAIL = [n for n in find(role="fitted", systems="chain", kind="coach") if cl.can_lead(A[n], None, False, False)][0]
VAC_TAIL = [n for n in find(role="fitted", systems="vacuum", kind="coach") if cl.can_lead(A[n], None, False, False) and not A[n].prev_list and not A[n].next_list][0]


def check(names):
    failures = []
    for i in range(len(names) - 1):
        (a, ra), (b, rb) = names[i], names[i + 1]
        if not cl.can_couple(A[a], A[b], ra, rb):
            lead = cl.can_lead(A[a], A[b], ra, rb)
            failures.append("%s->%s lead=%s follow=%s" % (a, b, lead, not lead))
    first, last = names[0], names[-1]
    if not cl.can_follow(A[first[0]], None, first[1], False):
        failures.append("head not allowed: " + first[0])
    if not cl.can_lead(A[last[0]], None, last[1], False):
        failures.append("tail not allowed: " + last[0])
    return failures


TESTS = [
    ("T1 partly braked freight train: engine, braked wagon, through-piped wagon, unbraked wagon, brake van",
     VAC_ENGINE + [(FITTED_VAC, False), (PIPED_VAC, False), (UNFITTED, False), (BRAKE_VAN, False)], True),
    ("T2 the pipe ends at a braked wagon",
     VAC_ENGINE + [(FITTED_VAC, False), (UNFITTED, False), (BRAKE_VAN, False)], True),
    ("T3 a braked wagon behind an unbraked wagon is refused",
     VAC_ENGINE + [(UNFITTED, False), (FITTED_VAC, False)], False),
    ("T4 a braked wagon behind an engine without its brake is refused",
     NO_BRAKE_ENGINE + [(FITTED_VAC, False)], False),
    ("T5 vacuum-braked and air-braked wagons do not stand together",
     VAC_ENGINE + [(FITTED_VAC, False), (FITTED_AIR, False)], False),
    ("T6 simple and automatic vacuum stock do not stand together",
     VAC_ENGINE + [(VAC_COACH, False), (SIMPLE_VAC, False)], False),
    ("T7 a chain-braked carriage stands behind a chain-fitted engine",
     CHAIN_ENGINE + [(CHAIN_BRAKE, False), (CHAIN_BRAKE, False)], True),
    ("T8 a chain-braked carriage is not coupled to a vacuum-braked engine and carriage",
     VAC_ENGINE + [(VAC_COACH, False), (CHAIN_COACH, False)], False),
    ("T9 the engine-side rule: a braked wagon turned round is tested against its neighbour on the other side",
     VAC_ENGINE + [(FITTED_VAC, True), (UNFITTED, False)], False),
    ("T10 through-piped wagon between two braked wagons",
     VAC_ENGINE + [(FITTED_VAC, False), (PIPED_VAC, False), (VAC_TAIL, False)], True),
    ("T11 unbraked train behind a braked engine",
     VAC_ENGINE + [(UNFITTED, False), (BRAKE_VAN, False)], True),
    ("T12 a braked engine hauls a fitted train",
     VAC_ENGINE + [(VAC_COACH, False), (VAC_COACH, False)], True),
]
fails = 0
for title, names, expected in TESTS:
    failures = check(names)
    got = not failures
    ok = got == expected
    fails += 0 if ok else 1
    print(("PASS " if ok else "FAIL ") + title + " -> " + ("valid" if got else "refused") + (" | " + "; ".join(failures) if failures else ""))
    if not ok or failures:
        print("      " + ", ".join(n for n, _ in names))

# Auxiliary and electro-pneumatic service checks: the categories are carried on the
# faces, the auxiliary services are provided capabilities only, and an EP fitted
# vehicle requires the control wires (with its air pipe) on its engine-side face.
EP_BIT = 1 << 12
STEAM_BIT = 1 << 14
ETS_BIT = 1 << 15
AUX_BITS = STEAM_BIT | ETS_BIT
mask_failures = []


def mask_check(condition, message):
    if not condition:
        mask_failures.append(message)


def face_has_aux(face):
    return (face[0] & AUX_BITS) != 0


def face_requires_aux(face):
    return (face[1] & AUX_BITS) != 0 or (face[2] & AUX_BITS) != 0


ep_fitted_name = "BR-499[TLV]"
ep_fitted = A[ep_fitted_name]
mask_check((ep_fitted.front[0] & EP_BIT) != 0 and (ep_fitted.front[1] & EP_BIT) != 0,
           ep_fitted_name + " front does not provide and require the electro-pneumatic wires")
mask_check((ep_fitted.rear[0] & EP_BIT) != 0 and (ep_fitted.rear[1] & EP_BIT) == 0,
           ep_fitted_name + " rear does not provide EP without requiring it")
ep_loco = A["BR-Class73"]
non_ep_loco = A["BR-Class66"]
mask_check((ep_loco.rear[0] & EP_BIT) != 0, "BR-Class73 does not provide the EP control wires")
mask_check((non_ep_loco.rear[0] & EP_BIT) == 0, "BR-Class66 unexpectedly provides EP")
mask_check(cl._unmet_requires(ep_fitted.front, ep_loco.rear) == 0 and cl._unmet_requires_any(ep_fitted.front, ep_loco.rear) == 0,
           "the EP + air requirements of BR-499[TLV] are not met by BR-Class73")
mask_check((cl._unmet_requires(ep_fitted.front, non_ep_loco.rear) & EP_BIT) == EP_BIT,
           "a non-EP air-braked locomotive does not leave the EP wire requirement unmet")
mask_check(cl._unmet_requires_any(ep_fitted.front, non_ep_loco.rear) == 0,
           "a non-EP air-braked locomotive is refused for its coupling category rather than EP")

for name in ("BR-Mk1-GUV", "BR-499[TLV]"):
    v = A[name]
    for label, face in (("front", v.front), ("rear", v.rear)):
        mask_check(face_has_aux(face), name + " " + label + " provides no auxiliary service")

guv = A["BR-Mk1-GUV"]
for label, face in (("front", guv.front), ("rear", guv.rear)):
    mask_check((face[0] & STEAM_BIT) != 0 and (face[0] & ETS_BIT) != 0,
               "BR-Mk1-GUV " + label + " does not provide both the through steam pipe and the through ETS wiring")
mask_check((guv.front[2] & AUX_BITS) == AUX_BITS,
           "BR-Mk1-GUV front does not require either heating service")
mask_check((guv.rear[1] & AUX_BITS) == 0 and (guv.rear[2] & AUX_BITS) == 0,
           "BR-Mk1-GUV rear should not require an auxiliary service on the non-engine side")
tlv = A["BR-499[TLV]"]
for label, face in (("front", tlv.front), ("rear", tlv.rear)):
    mask_check((face[0] & ETS_BIT) != 0, "BR-499[TLV] " + label + " does not provide the through ETS wiring")
mask_check((tlv.front[1] & ETS_BIT) != 0, "BR-499[TLV] front does not require ETS")
mask_check((tlv.rear[1] & AUX_BITS) == 0 and (tlv.rear[2] & AUX_BITS) == 0,
           "BR-499[TLV] rear should not require an auxiliary service")
steam_name = "gwr-bow-ended-corridor-third"
steam_vehicle = A[steam_name]
mask_check((steam_vehicle.front[0] & STEAM_BIT) != 0 and (steam_vehicle.rear[0] & STEAM_BIT) != 0,
           steam_name + " does not provide the steam-heating pipe on both faces")
mask_check((steam_vehicle.front[1] & STEAM_BIT) != 0,
           steam_name + " does not hard-require steam heat on its engine-side face")
mask_check((steam_vehicle.rear[1] & AUX_BITS) == 0 and (steam_vehicle.rear[2] & AUX_BITS) == 0,
           steam_name + " requires an auxiliary service on its non-engine-side face")
mask_check((A["BR-Class66"].front[0] & ETS_BIT) == 0, "BR-Class66 unexpectedly provides ETS")
mask_check((A["BR-Mk2-TSO"].front[1] & ETS_BIT) != 0, "BR-Mk2-TSO front does not hard-require ETS")

# Coaching-stock constraints (category 16), Mark 1 and earlier non-brake stock.
COACH_BIT = 1 << 16
ts = A["BR-Mk1-TSO"]
bsk = A["BR-Mk1-BSK-front"]
mask_check((ts.front[0] & COACH_BIT) != 0 and (ts.rear[0] & COACH_BIT) != 0,
           "BR-Mk1-TSO does not provide coaching_stock on both faces")
mask_check((ts.front[1] & COACH_BIT) != 0 and (ts.rear[1] & COACH_BIT) != 0,
           "BR-Mk1-TSO does not require coaching_stock on both faces")
mask_check((bsk.front[0] & COACH_BIT) != 0 and (bsk.rear[0] & COACH_BIT) != 0,
           "BR-Mk1-BSK-front does not provide coaching_stock on both faces")
mask_check((bsk.front[1] & COACH_BIT) == 0 and (bsk.rear[1] & COACH_BIT) == 0,
           "BR-Mk1-BSK-front should not require coaching_stock")
mk2 = A["BR-Mk2-TSO"]
mask_check((mk2.front[0] & COACH_BIT) != 0 and (mk2.rear[0] & COACH_BIT) != 0,
           "BR-Mk2-TSO does not provide coaching_stock on both faces")
mask_check((mk2.front[1] & COACH_BIT) == 0 and (mk2.rear[1] & COACH_BIT) == 0,
           "BR-Mk2-TSO should not require coaching_stock")
# Mark 1 ordinary coach cannot stand directly behind the steam engine and tender.
mask_check(not cl.can_couple(A["GWR-2800-Tender"], ts, False, False),
           "BR-Mk1-TSO is accepted directly behind GWR-2800-Tender")
mask_check(cl.can_couple(bsk, ts, False, False) and cl.can_couple(ts, bsk, False, False),
           "BR-Mk1-BSK and BR-Mk1-TSO do not couple")
mask_check(not cl.can_lead(ts, None, False, False) and not cl.can_lead(ts, None, True, False),
           "BR-Mk1-TSO can stand last in some orientation")

COACH_TESTS = [
    ("C1 Mark 1 ordinary coach directly behind the engine and tender is refused",
     [("GWR-2800", False), ("GWR-2800-Tender", False), ("BR-Mk1-TSO", False), ("BR-Mk1-BSK-front", False)], False),
    ("C2 Mark 1 brake carriage at both ends with an ordinary coach between is accepted",
     [("GWR-2800", False), ("GWR-2800-Tender", False), ("BR-Mk1-BSK-front", False), ("BR-Mk1-TSO", False), ("BR-Mk1-BSK-front", False)], True),
    ("C3 Mark 1 ordinary coach at the tail behind a brake carriage is refused",
     [("GWR-2800", False), ("GWR-2800-Tender", False), ("BR-Mk1-BSK-front", False), ("BR-Mk1-TSO", False)], False),
]
for title, names, expected in COACH_TESTS:
    failures = check(names)
    got = not failures
    ok = got == expected
    fails += 0 if ok else 1
    print(("PASS " if ok else "FAIL ") + title + " -> " + ("valid" if got else "refused") + (" | " + "; ".join(failures) if failures else ""))
    if not ok or failures:
        print("      " + ", ".join(n for n, _ in names))

VARIANT_TESTS = [
    ("V1 Class 47/0 steam-heat locomotive hauling a steam-heated vacuum coach", [("BR-Class47", False), ("gwr-bow-ended-corridor-brake-third-front", False)], True),
    ("V2 Class 47/4 ETS locomotive cannot haul a steam-only vacuum coach", [("BR-Class47-4", False), ("gwr-bow-ended-corridor-brake-third-front", False)], False),
    ("V3 Class 47/4 ETS locomotive hauling an ETS air-braked coach", [("BR-Class47-4", False), ("BR-Mk2-BSO", False)], True),
    ("V4 Class 47/3 no-heat locomotive cannot haul a steam-heated coach", [("BR-Class47-3", False), ("gwr-bow-ended-corridor-brake-third-front", False)], False),
    ("V5 Bulleid Raworth CC hauls Bulleid vacuum corridor carriages with brake carriages at both ends", [("SR-CC", False), ("SR-Bulleid-Express-Brake-front", False), ("SR-Bulleid-Express-Coach", False), ("SR-Bulleid-Express-Brake-rear", False)], True),
    ("V6 Bulleid Raworth CC double-headed by a second CC in the depot's default orientation", [("SR-CC", False), ("SR-CC", False)], True),
]
for title, names, expected in VARIANT_TESTS:
    failures = check(names)
    got = not failures
    ok = got == expected
    fails += 0 if ok else 1
    print(("PASS " if ok else "FAIL ") + title + " -> " + ("valid" if got else "refused") + (" | " + "; ".join(failures) if failures else ""))
    if not ok or failures:
        print("      " + ", ".join(n for n, _ in names))

# Wider closed-end audit: the bidirectional locomotives whose legacy
# Constraint[Prev][0]=none was removed, and the two fixed formations whose
# closed outer cab ends now name the unit's opposite cab before none.
DOUBLE_HEAD_LOCOMOTIVES = [
    "BR-Class09", "BR-Class45-1", "BR-Class52", "BR-Class55", "BR-Class62",
    "BR-Class69", "BR-Class71", "BR-Class81", "BR-Class83", "BR-Class85",
    "BR-Class88", "BR-Class93", "BR-Class99", "BR-Class10800",
    "LNER-ClassEM2", "NER-ClassEE1", "NER-ClassEF1", "NER-ClassES1",
]
closed_failures = []
for name in DOUBLE_HEAD_LOCOMOTIVES:
    r = A[name]
    if not (cl.can_couple(r, r, False, False) and cl.can_be_front(r) and cl.can_be_tail(r)):
        closed_failures.append(name + " cannot double-head with itself")
for rear, front, label in (
    ("BR-370RearCab", "BR-370FrontCab", "Class 370 APT"),
    ("BR-373RearCab", "BR-373FrontCab", "Class 373 Eurostar"),
):
    a, b = A[rear], A[front]
    if not cl.can_couple(a, b, False, False):
        closed_failures.append(label + " sets do not couple " + rear + "->" + front)
    if not cl.can_be_front(b):
        closed_failures.append(label + " front cab cannot lead")
    if not cl.can_be_tail(a):
        closed_failures.append(label + " rear cab cannot trail")
for name in ("gwr-collett-autotrailer", "gwr-hawksworth-autocoach", "MR-push-pull-front"):
    if cl.can_follow(A[name], A["BR-Class52"], False, False):
        closed_failures.append(name + " is no longer front-only")
if closed_failures:
    fails += 1
    print("FAIL wider closed-end audit | " + "; ".join(closed_failures))
else:
    print("PASS wider closed-end audit: %d locomotives double-head; APT and Eurostar sets couple; push-pull fronts stay front-only" % len(DOUBLE_HEAD_LOCOMOTIVES))

for title, ok in (
    ("the EP requirement is enforced against the air-and-EP locomotive and fails against the non-EP locomotive",
     not mask_failures),
):
    if not ok:
        fails += 1
        print("FAIL " + title + " | " + "; ".join(mask_failures))
    else:
        print("PASS " + title)

# Hard heating constraints through the pairing oracle: a steam-heated coach needs
# a steam-fitted engine-side neighbour; an ETS coach needs an ETS-fitted one; a
# through-pipe GUV carries the requirement back to the engine.
AUX_TESTS = [
    ("A1 a steam-heated coach behind a steam engine and its tender",
     [("GWR-2800", False), ("GWR-2800-Tender", False), ("gwr-bow-ended-corridor-brake-third-front", False)], True),
    ("A2 a steam-heated coach behind a non-steam vacuum locomotive",
     [("BR-Class20", False), ("gwr-bow-ended-corridor-brake-third-front", False)], False),
    ("A3 an ETS air-braked coach behind an ETS locomotive",
     [("BR-Class90", False), ("BR-Mk2-BSO", False)], True),
    ("A4 an ETS air-braked coach behind a non-ETS air locomotive",
     [("BR-Class66", False), ("BR-Mk2-BSO", False)], False),
    ("A5 a through-pipe GUV between a steam engine and a steam-heated coach",
     [("GWR-2800", False), ("GWR-2800-Tender", False), ("BR-Mk1-BSK-front", False), ("BR-Mk1-GUV", False), ("gwr-bow-ended-corridor-brake-third-front", False)], True),
    ("A6 a through-pipe GUV cannot bridge a non-heat engine to a heated coach",
     [("BR-Class20", False), ("BR-Mk1-GUV", False), ("gwr-bow-ended-corridor-brake-third-front", False)], False),
]
for title, names, expected in AUX_TESTS:
    failures = check(names)
    got = not failures
    ok = got == expected
    fails += 0 if ok else 1
    print(("PASS " if ok else "FAIL ") + title + " -> " + ("valid" if got else "refused") + (" | " + "; ".join(failures) if failures else ""))
    if not ok or failures:
        print("      " + ", ".join(n for n, _ in names))
print("failures:", fails)
