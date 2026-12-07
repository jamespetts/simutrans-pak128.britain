# -*- coding: utf-8 -*-
"""Read the roadsign data nodes out of a built pak and list their stored prices.

The pak is a pre-order sequence of nodes: [uint32 type][uint16 children][uint16 size]
followed by `size` payload bytes (an extended 0xFFFF size is followed by a uint32). The
roadsign writer emits a 61-byte payload whose uint64 at offset 45 is the stored `price` in
Simucents, which is `cost x 100` for every object. This verifies the writer path after a
roadsign capital pass.

Usage:
    py -3 New/ai/cost-balancing/pak_roadsign_prices.py <pak file>
"""
import struct
import sys
from collections import Counter
from pathlib import Path


def main() -> int:
    data = Path(sys.argv[1]).read_bytes()
    p = 0
    prices = Counter()
    nodes = 0
    while p + 8 <= len(data):
        typ, children, size16 = struct.unpack_from('<IHH', data, p)
        info = 8
        size = size16
        if size16 == 0xFFFF:
            if p + 12 > len(data):
                break
            size = struct.unpack_from('<I', data, p + 8)[0]
            info = 12
        start = p + info
        end = start + size
        if end > len(data):
            print('truncated node at', p, 'size', size)
            break
        if size == 61:
            payload = data[start:end]
            version = struct.unpack_from('<H', payload, 0)[0]
            if version & 0x8000:
                prices[struct.unpack_from('<Q', payload, 45)[0]] += 1
        nodes += 1
        p = end
    print('nodes %d, roadsign data nodes %d' % (nodes, sum(prices.values())))
    print('distinct stored prices:', len(prices))
    for price, n in sorted(prices.items()):
        print('  %8d Simucents (%8.2f .dat) x %d' % (price, price / 100.0, n))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
