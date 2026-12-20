"""Differential analysis of the coupling pass by orientation.

For every ordered pair of vehicles on the same waytype and every orientation of the
two vehicles, compares the pairing rule on the current pakset (partner lists only)
with the rule after the categories are added (partner lists kept). Reports:

* canonical refusals: the pair stood with both vehicles unreversed before and cannot
  stand that way afterwards;
* irreversible refusals: some orientation was accepted before and none is accepted
  afterwards.
"""
import csv
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coupling_lib as cl  # noqa: E402

ROOT = cl.ROOT
CLASS = os.path.join(ROOT, "New", "ai", "coupling", "vehicle-classification.csv")
ORIENTS = ((False, False), (True, True), (True, False), (False, True))


def main():
    before = cl.load_inventory()
    after = cl.load_inventory(os.path.join(ROOT, "ai", "temp", "rail-inventory.csv"), classification=CLASS)
    meta = {}
    with open(CLASS, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["new_object"] == "1":
                continue
            meta[r["name"]] = r
    groups = defaultdict(list)
    for v in before.values():
        groups[v.waytype].append(v.name)
    canon = []
    irrev = Counter()
    canon_by_role = Counter()
    irrev_by_role = Counter()
    allowed = 0
    canon_allowed = 0
    for wt, names in groups.items():
        for a in names:
            A0, A1 = before[a], after[a]
            ma = meta[a]
            for b in names:
                B0, B1 = before[b], after[b]
                mb = meta[b]
                b_can = cl.can_couple(A0, B0, False, False)
                a_can = cl.can_couple(A1, B1, False, False)
                if b_can and not a_can:
                    canon_by_role[(ma["role"], mb["role"])] += 1
                    canon.append((a, b, ma, mb, A0, B0, A1, B1))
                elif a_can and not b_can:
                    canon_allowed += 1
                b_any = any(cl.can_couple(A0, B0, ra, rb) for ra, rb in ORIENTS)
                a_any = any(cl.can_couple(A1, B1, ra, rb) for ra, rb in ORIENTS)
                if b_any and not a_any:
                    irrev_by_role[(ma["role"], mb["role"])] += 1
                    irrev[(ma["front_cpl"], mb["front_cpl"], ma["role"], mb["role"])] += 1
                elif a_any and not b_any:
                    allowed += 1
    print("canonical-orientation refusals:", len(canon), "| irreversible:", sum(irrev_by_role.values()), "| newly allowed:", allowed)
    print("stood in the canonical orientation after, and did not stand that way before:", canon_allowed)
    print("canonical by role pair:")
    for k, v in canon_by_role.most_common(30):
        print("%8d %s" % (v, k))
    print("irreversible by role pair:")
    for k, v in irrev_by_role.most_common(30):
        print("%8d %s" % (v, k))
    # why: which face refused
    reasons = Counter()
    examples = defaultdict(list)
    for a, b, ma, mb, A0, B0, A1, B1 in canon:
        # which of the two checks fails in the canonical orientation
        lead = cl.can_lead(A1, B1, False, False)
        follow = cl.can_follow(B1, A1, False, False)
        a_declared = len(A1.trailers) > 0
        b_declared = len(B1.leaders) > 0
        if not lead and not follow:
            why = "both faces"
        elif not lead:
            why = "ahead vehicle's trailing face" + (" (list-less)" if not a_declared else " (list)")
        else:
            why = "behind vehicle's leading face" + (" (list-less)" if not b_declared else " (list)")
        reasons[why] += 1
        if len(examples[(ma["role"], mb["role"], why)]) < 3:
            examples[(ma["role"], mb["role"], why)].append((a, b, ma["systems"], mb["systems"], ma["front_cpl"], mb["front_cpl"], ma["rear_cpl"], mb["rear_cpl"]))
    print("reasons:", dict(reasons))
    for k in sorted(examples, key=lambda x: -canon_by_role[(x[0], x[1])]):
        for e in examples[k][:2]:
            print("  ", k, e)
    with open(os.path.join(ROOT, "ai", "temp", "canonical-refusals.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["ahead", "behind", "role_a", "role_b", "sys_a", "sys_b", "front_cpl_a", "rear_cpl_a", "front_cpl_b", "rear_cpl_b"])
        for a, b, ma, mb, A0, B0, A1, B1 in canon:
            w.writerow([a, b, ma["role"], mb["role"], ma["systems"], mb["systems"], ma["front_cpl"], ma["rear_cpl"], mb["front_cpl"], mb["rear_cpl"]])


if __name__ == "__main__":
    main()
