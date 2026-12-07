# -*- coding: utf-8 -*-
"""Price one `Obj=roadsign` object the way the engine does, from its `.dat` value.

This is the regression test for the roadsign capital unit error. The chain is:

    authoring unit  `cost` in `.dat`          (whole Simucredits)
    roadsign_writer_t::write_obj              price = cost x 100        (Simucents)
    obj_desc_transport_related_t::set_scale   price = price x mpt / 1000 (Simucents)
    karte_t::get_inflation_adjusted_price     price = price x index / 100 (Simucents)
    display                                   Simucents / 100 = Simucredits

The engine uses integer arithmetic with round-half-up in `set_scale_generic` and truncation
in `get_inflation_adjusted_price`; both are reproduced here. The price series is read from
`New/config/prices.tab` with the engine's integer linear interpolation.

Before the 2026-12-07 correction the automatic semaphore carried `cost=191769`, which the
engine priced at 24,929.97 SC in 1910 - the figure in game issue 715. The corrected
`cost=1918` prices at 249.34 SC. Run `--self-test` to check both.

Usage:
    py -3 New/ai/cost-balancing/roadsign_price.py --self-test
    py -3 New/ai/cost-balancing/roadsign_price.py automatic-semaphore 1910
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW = HERE.parents[1]
PRICES = NEW / 'config' / 'prices.tab'


def series(name: str = 'infrastructure') -> dict[int, int]:
    for line in PRICES.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if line.startswith(name + '='):
            nums = [int(x) for x in line.split('=', 1)[1].split(',')]
            return dict(zip(nums[0::2], nums[1::2]))
    raise KeyError(name)


_SERIES = series()


def index_at(year: int) -> int:
    """Engine interpolation: linear, integer division, truncated."""
    ys = sorted(_SERIES)
    if year <= ys[0]:
        return _SERIES[ys[0]]
    if year >= ys[-1]:
        return _SERIES[ys[-1]]
    if year in _SERIES:
        return _SERIES[year]
    lo = max(y for y in ys if y < year)
    hi = min(y for y in ys if y > year)
    delta_index = _SERIES[hi] - _SERIES[lo]
    return (delta_index * (year - lo)) // (hi - lo) + _SERIES[lo]


def simucents(dat_cost: int, year: int, meters_per_tile: int = 125) -> int:
    base = dat_cost * 100
    price = (base * meters_per_tile + 500) // 1000
    return price * index_at(year) // 100


def simucredits(dat_cost: int, year: int, meters_per_tile: int = 125) -> float:
    return simucents(dat_cost, year, meters_per_tile) / 100.0


def read_cost(path: Path, name: str) -> int:
    text = path.read_text(encoding='utf-8-sig', errors='replace')
    for m in re.finditer(r'(?ims)^obj=.*?(?=^obj=|\Z)', text):
        sec = m.group(0)
        nm = re.search(r'(?im)^name\s*=\s*(.*)$', sec)
        if nm and nm.group(1).strip() == name:
            co = re.search(r'(?im)^cost\s*=\s*(\d+)', sec)
            if not co:
                raise KeyError('%s has no cost' % name)
            return int(co.group(1))
    raise KeyError(name)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--self-test', action='store_true')
    ap.add_argument('name', nargs='?')
    ap.add_argument('year', nargs='?', type=int)
    ap.add_argument('--file', type=Path, default=NEW / 'ways' / 'signals.dat')
    args = ap.parse_args()

    if args.self_test:
        # The issue's own observations must be reproduced from the pre-correction value,
        # and the corrected value must land on the intended class price.
        before = simucredits(191769, 1910)
        after = simucredits(1918, 1910)
        at1900 = simucredits(1918, 1900)
        gbp1900 = at1900 * 0.396311
        ok = (abs(before - 24929.97) < 0.02 and abs(after - 249.34) < 0.02
              and abs(at1900 - 239.75) < 0.02 and abs(gbp1900 - 95.0) < 0.1)
        print('automatic semaphore, cost=191769 at 1910: %.2f SC (issue 715: 24929.97)' % before)
        print('automatic semaphore, cost=1918   at 1910: %.2f SC' % after)
        print('colour light,       cost=1918   at 1900: %.2f SC = GBP %.2f'
              % (at1900, gbp1900))
        print('SELF-TEST %s' % ('PASS' if ok else 'FAIL'))
        return 0 if ok else 1

    if not args.name or args.year is None:
        ap.error('give an object name and a year, or --self-test')
    cost = read_cost(args.file, args.name)
    print('%s: cost=%d at %d -> %.2f SC'
          % (args.name, cost, args.year, simucredits(cost, args.year)))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
