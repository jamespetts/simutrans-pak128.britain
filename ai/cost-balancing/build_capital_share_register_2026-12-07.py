# -*- coding: utf-8 -*-
"""Build the reviewed explanation register for the capital-share detector.

Every row the detector reports must be classified. This script writes the
register from three sources, in order of authority:

1. The target CSV of a completed pass. A row the pass wrote carries its driver and
   its arithmetic on the target row, so its classification is `driver-rate` and the
   detail names the driver. The register is therefore a projection of the evidence,
   not a second opinion about it.
2. A standing classification for a family whose applied value is an absolute
   measured rate (the signals and lineside boards, and the way families rebased on
   measured per-kilometre rates by the 2026-12-07 way pass).
3. A standing classification for a family recorded as unverified and outside a pass
   (electrification way objects).

Anything the detector reports that none of the three covers is left out of the
register, so the detector reports it as unexplained. That is the intended
behaviour: the register may not be used to silence a row nobody has looked at.

Output: New/ai/cost-balancing/capital-share-explanations-2026-12-07.csv
"""
from __future__ import annotations
import csv
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NEW = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, "capital-share-explanations-2026-12-07.csv")

TARGET_FILES = [
    ("tunnel-maintenance-targets-2026-12-07.csv", "maintenance"),
    ("building-maintenance-targets-2026-12-07.csv", "maintenance"),
    ("depot-maintenance-targets-2026-12-07.csv", "maintenance"),
    ("pier-cost-and-maintenance-targets-2026-12-07.csv", "maintenance"),
    ("small-family-targets-2026-12-07.csv", "maintenance"),
]

# Families already rebased on measured per-kilometre rates by the 2026-12-07 way
# pass, or measured per-object rates by the signals pass. The percentage match is
# arithmetic.
STANDING = {
    "measured-absolute": (
        "the applied value is an absolute measured rate taken from the source; the "
        "percentage match against capital is arithmetic, not a derivation"),
    "out-of-scope-per-km": (
        "a per-track-km component sum with no measured series behind it; recorded as "
        "UNAVAILABLE in spurious-linkage-audit-2026-12-07 section 5 and outside every "
        "pass by user direction 2026-12-07"),
}

WAY_FAMILIES = {
    "sma-road-heavy", "city_road-sma", "concrete_road", "tarmac-taxiway", "taxiway",
    "wrought_iron_fishbelly_heavy_track", "IronGirderElevated",
    "IronGirderElevatedNarrow",
}
ELECTRIFICATION = "ways/electrification.dat"
SIGNAL_FILES = ("ways/signals.dat", "ways/signals-narrow.dat")


def detector_rows():
    """Every row the detector reports, read from its JSON mode."""
    script = os.path.join(HERE, "audit_capital_proportional.py")
    out = subprocess.run([sys.executable, script, "--json", "--no-register"],
                         capture_output=True, text=True, check=False).stdout
    import json
    return json.loads(out)


def main():
    rows = detector_rows()
    target_classes = {}
    for fname, field in TARGET_FILES:
        path = os.path.join(HERE, fname)
        with open(path, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                if r["field"].strip().lower() != field:
                    continue
                key = (r["dat_file"].strip().replace("\\", "/"),
                       r["base_name"].strip().lower(), field)
                target_classes[key] = (fname, r.get("comment", "").strip())

    out_rows = []
    covered = set()
    for d in rows:
        key = (d["file"], d["name"].strip().lower(), "maintenance")
        if key in target_classes:
            fname, comment = target_classes[key]
            cls, detail = ("driver-rate",
                           "constant rate per physical driver-unit-year; %s. Evidence "
                           "and arithmetic on the target row in %s" % (comment, fname))
        elif d["file"] in SIGNAL_FILES:
            cls, detail = "measured-absolute", STANDING["measured-absolute"]
        elif d["file"] == ELECTRIFICATION:
            cls, detail = "out-of-scope-per-km", STANDING["out-of-scope-per-km"]
        elif d["name"] in WAY_FAMILIES:
            cls, detail = "measured-absolute", STANDING["measured-absolute"]
        else:
            continue
        covered.add((d["file"], d["name"].strip().lower(), "maintenance"))
        out_rows.append(dict(file=d["file"], name=d["name"], field="maintenance",
                             classification=cls, detail=detail))

    out_rows.sort(key=lambda r: (r["file"], r["name"].lower()))
    with open(OUT, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["file", "name", "field", "classification",
                                           "detail"])
        w.writeheader()
        for r in out_rows:
            w.writerow(r)

    untargeted = [d for d in rows
                  if (d["file"], d["name"].strip().lower(), "maintenance") not in covered]
    print("written %s: %d rows of %d detector rows" % (OUT, len(out_rows), len(rows)))
    print("left unexplained: %d" % len(untargeted))
    for d in untargeted:
        print("  %-42s %-34s maint=%-8s cost=%-10s pct=%s"
              % (d["file"], d["name"][:33], d["maintenance"], d["cost"], d["pct"]))
    return 1 if untargeted else 0


if __name__ == "__main__":
    sys.exit(main())
