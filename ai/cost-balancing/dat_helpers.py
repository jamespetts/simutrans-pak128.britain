# -*- coding: utf-8 -*-
"""Small helpers for reading the pakset `.dat` tree in the cost-balancing scripts.

`read_sections()` returns every object section in `New/**/*.dat`, keyed by
`(relative file path, lower-cased Name= value)`, as a dict of the lower-cased keys
in that section. A section starts at an `Obj=` line and ends at a separator line of
three or more dashes or at the next `Obj=` line. `Name=` may appear before or after
`Obj=`, as it does in `ways/tunnels.dat`.
"""
from __future__ import annotations
import glob
import os
import re

NEW = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OBJ_SPLIT = re.compile(r"(?im)^\s*obj\s*=\s*")
KEY_RE = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_\[\]]*)\s*=\s*(.*?)\s*$")
SEP_RE = re.compile(r"^\s*-{3,}\s*$")


def iter_sections(path):
    """Yield (objtype, dict of keys) for every object section in one file."""
    text = open(path, encoding="utf-8", errors="replace").read()
    lines = text.splitlines()
    start = None
    obj = None
    for i, line in enumerate(lines):
        if OBJ_SPLIT.match(line):
            if start is not None:
                yield obj, _parse(lines[start:i])
            start = i
            obj = OBJ_SPLIT.sub("", line).strip().lower()
        elif SEP_RE.match(line):
            if start is not None:
                yield obj, _parse(lines[start:i])
            start = None
            obj = None
    if start is not None:
        yield obj, _parse(lines[start:])


def _parse(lines):
    d = {}
    for line in lines:
        line = line.split("#", 1)[0]
        m = KEY_RE.match(line)
        if m:
            d.setdefault(m.group(1).lower(), m.group(2).strip())
    return d


def read_sections(root=None):
    """{(file, lower name): section dict} for every .dat under New/."""
    root = root or NEW
    out = {}
    for path in sorted(glob.glob(os.path.join(root, "**", "*.dat"), recursive=True)):
        rel = os.path.relpath(path, root).replace("\\", "/")
        if rel.startswith("ai/") or rel.startswith("scenario/"):
            continue
        for obj, d in iter_sections(path):
            name = (d.get("name") or "").strip().lower()
            if name:
                out[(rel, name)] = d
    return out


def truck_stop_names(root=None):
    """The lorry park objects in stations/truck-stops.dat, in file order."""
    root = root or NEW
    names = []
    for obj, d in iter_sections(os.path.join(root, "stations", "truck-stops.dat")):
        names.append(d.get("name", ""))
    return names
