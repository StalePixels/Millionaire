#!/usr/bin/env python3
"""Decodes every item of map.json from the player's file, to build/map/out, and names the
bytes that are in no item. It stops at an item outside the file or on another one, at a wrong
checksum, at a line of BASIC that does not end where the next one starts, and at a text or a
place in the source that is not in the item it should be in."""
import json
import os
import re
import struct
import sys
import zlib

sys.dont_write_bytecode = True
import basic  # noqa: E402

OUT = os.path.join(basic.TOP, 'build', 'map', 'out')


def bad(text):
    sys.exit('map: ' + text)


def png(name, w, h, bit):
    rows = b''.join(b'\0' + bytes(255 * bit(x, y) for x in range(w)) for y in range(h))
    chunk = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    with open(os.path.join(OUT, name + '.png'), 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 0, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(rows)) + chunk(b'IEND', b''))


def main():
    d = basic.tape()
    if len(d) != 44166 or zlib.crc32(d) != 0xBE2B7F62:
        bad('this is another file')
    with open(os.path.join(basic.TOP, 'tools', 'map', 'map.json')) as f:
        items = json.load(f)
    os.makedirs(OUT, exist_ok=True)
    owner = [None] * len(d)
    for it in items:
        p = it['pieces'][0]
        if p['length'] <= 0 or p['offset'] + p['length'] > len(d):
            bad(f"{it['id']} is outside the file")
        for k in range(p['offset'], p['offset'] + p['length']):
            if owner[k]:
                bad(f"{it['id']} and {owner[k]} share offset {k}")
            owner[k] = it['id']
    at = 40
    while at < len(d):
        n, total = d[at + 3] | d[at + 4] << 8, 0
        for v in d[at + 5:at + 5 + n]:
            total ^= v
        if d[at] != 0x10 or total:
            bad(f'the block at {at} is wrong')
        at += 5 + n
    texts, counts, udg = [], {}, {}
    for it in items:
        p, kind, name = it['pieces'][0], it['kind'], it['id'].replace('/', '-')
        b = d[p['offset']:p['offset'] + p['length']]
        counts[kind] = counts.get(kind, 0) + 1
        if kind == 'line':
            if (b[0] << 8 | b[1]) != it['line'] or (b[2] | b[3] << 8) != len(b) - 4 or b[-1] != 13:
                bad(f"{it['id']} is not one line")
            for k, (_, s) in enumerate(basic.strings(0, b[4:])):
                texts.append(f"{it['line']} {k}: {s.decode('latin1')!r}")
        elif kind in ('font', 'udg'):
            png(name, 256, 8 * -(-len(b) // 256), lambda x, y: b[min(len(b) - 1, (y // 8 * 32 + x // 8) * 8 + y % 8)] >> (7 - x % 8) & 1)
        elif kind == 'screen':
            png(name, 256, 192, lambda x, y: b[(y & 0xC0) << 5 | (y & 7) << 8 | (y & 0x38) << 2 | x >> 3] >> (7 - x % 8) & 1)
        elif kind == 'unknown' and any(b):
            texts.append(f"{it['id']}: not only zeros")
    with open(os.path.join(OUT, 'texts.txt'), 'w') as f:
        f.write('\n'.join(texts) + '\n')
    # the UDGs, as the DATA of the program has them
    lines = basic.lines(d)
    values = []
    for n in sorted(lines):
        if 9020 <= n <= 9055:
            for v in bytes(lines[n][1]).replace(b'\r', b'').split(b'\xE4')[1].split(b','):
                word = v.split(b'\x0e')[0].decode('latin1').strip().lower()
                values.append(int(word[1:]) if word.startswith('n') else int(word))
    if len(values) != 160:
        bad(f'{len(values)} bytes of UDGs')
    png('udg-data', 160, 8, lambda x, y: values[x // 8 * 8 + y] >> (7 - x % 8) & 1)
    # the places in the source
    with open(os.path.join(basic.TOP, 'src', 'texts.h')) as f:
        places = re.findall(r'#define T_(\w+) (\d+), (\d+)', f.read())
    for name, a, n in places:
        a, n = basic.PROGRAM + int(a), int(n)
        if len(set(owner[a - 1:a + n + 1])) != 1 or any(v < 32 or v > 127 for v in d[a:a + n]):
            bad(f'T_{name} is not a text of one line')
    with open(os.path.join(basic.TOP, 'src', 'sys.c')) as f:
        requests = re.findall(r'orig_read_t \w+ = \{ 0, (\d+), (\d+),', f.read())
    if [tuple(map(int, r)) for r in requests] != [(basic.PROGRAM, basic.PROGRAM_SIZE), (basic.CODE, basic.CODE_SIZE)]:
        bad('src/sys.c reads other places')
    print(', '.join(f'{n} {k}' for k, n in sorted(counts.items())), f'; {len(places)} texts')
    k = 0
    while k < len(d):
        if owner[k] is None:
            e = k
            while e < len(d) and owner[e] is None:
                e += 1
            print(f'{k}:{e - k} is in no item')
            k = e
        k += 1


main()
