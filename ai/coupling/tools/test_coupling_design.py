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
     CHAIN_ENGINE + [(CHAIN_COACH, False), (CHAIN_TAIL, False)], True),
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
print("failures:", fails)
