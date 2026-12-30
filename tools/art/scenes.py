#!/usr/bin/env python3
"""Paints all scenes and sprites, and writes data/scenes.bin, src/scenes.h and
src/view/patterns.h. z88dk's Docker image packs them with zx7.

data/scenes.bin has parts. None goes on from one 8K to the next, so each can be read
through one MMU slot. It starts with the place of each part: the 8K it is in (1 byte), and
the offset in that (2 bytes). A scene has 11 parts: its palette, 512 bytes as they are,
then the 10 pages of Layer 2 in 320x256, packed. Then come the palette of the sprites and
the two halves of their patterns, packed."""
import os
import struct
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
import sheet  # noqa: E402
import sprites  # noqa: E402

TOP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ORDER = ['title', 'phone', 'bedroom', 'shop', 'terrace', 'avenue', 'manor', 'offices', 'park', 'company', 'chart', 'bank', 'news', 'quiet',
         'work', 'harry', 'ideas', 'market', 'prizes', 'bankrupt', 'million']
FIRST = 80                      # the inks of the texts have the indexes before it

# The inks: 8 rows of a letter for each, from the top
INKS = [
    '777 777 777 777 667 667 567 567',      # white
    '776 775 774 763 762 751 750 740',      # gold
    '755 744 733 722 711 700 700 600',      # red
    '677 577 477 467 467 367 357 257',      # blue
    '001 001 001 001 012 012 012 013',      # dark
    '575 474 473 372 371 261 251 151',      # green
    '767 757 747 737 737 626 626 516',      # pink
    '700 700 600 600 500 500 400 400',      # deep red, for paper
    '777 777 776 776 775 775 774 773',      # a heading: the upper row
    '763 763 762 752 751 750 740 730',      # and the lower one
]


def entry(s):
    r, g, b = (int(v) for v in s)
    return bytes([r << 5 | g << 2 | b >> 1, b & 1])


def main():
    have, raw, plain = sheet.scenes(), [], []
    name_of = {sprites.c(f'{n:03o}'): f'{n:03o}' for n in range(512)}
    for name in ORDER:
        im = have[name]().im
        used = sorted(set(im.getdata()))
        index = {}
        for s in used:
            if name_of[s] in ('706', '707'):
                sys.exit(f'{name}: {name_of[s]} is transparent')
            n = FIRST + len(index)
            index[s] = n if n < 227 else n + 1
        if max(index.values()) > 255:
            sys.exit(f'{name}: {len(used)} colours')
        pal = [entry('000')] * 256
        for n, ink in enumerate(INKS):
            for q, s in enumerate(ink.split()):
                pal[n * 8 + q] = entry(s)
        for s, n in index.items():
            pal[n] = entry(name_of[s])
        plain.append(b''.join(pal))
        # columns, from the left
        data = bytes(index[s] for s in im.transpose(0).rotate(90, expand=True).getdata())
        if data[:256] != bytes(index[im.getpixel((0, y))] for y in range(256)):
            sys.exit('the columns are wrong')
        raw.append([data[p * 8192:p * 8192 + 8192] for p in range(10)])
    patterns, palette, table = sprites.build()
    plain.append(b''.join(entry(palette.get(n, '000')) for n in range(256)))
    bits = b''.join(patterns).ljust(16384, b'\xE3')
    raw.append([bits[:8192], bits[8192:]])
    parts = []
    with tempfile.TemporaryDirectory(dir=os.path.join(TOP, 'build')) as work:
        names = []
        for n, pages in enumerate(raw):
            for p, data in enumerate(pages):
                names.append(f'{n}_{p}')
                with open(os.path.join(work, names[-1]), 'wb') as f:
                    f.write(data)
        loop = f"echo {' '.join(names)} | tr ' ' '\\n' | xargs -P 8 -I@ z88dk-zx7 -f @ @.zx7 > /dev/null"
        subprocess.run(['docker', 'run', '--rm', '--user', f'{os.getuid()}:{os.getgid()}', '-v', f'{work}:/w', '-w', '/w',
                        'z88dk/z88dk:latest', 'sh', '-ec', loop], check=True)
        for n, pages in enumerate(raw):
            parts.append(plain[n])
            for p in range(len(pages)):
                with open(os.path.join(work, f'{n}_{p}.zx7'), 'rb') as f:
                    parts.append(f.read())
    # the largest parts first, each in the first 8K that has room
    room, place = [8192 - 3 * len(parts)], {}
    out = [bytearray(3 * len(parts))]
    for n in sorted(range(len(parts)), key=lambda n: -len(parts[n])):
        for page in range(len(room) + 1):
            if page == len(room):
                room.append(8192)
                out.append(bytearray())
            if room[page] >= len(parts[n]):
                place[n] = (page, len(out[page]))
                out[page] += parts[n]
                room[page] -= len(parts[n])
                break
    for n in range(len(parts)):
        out[0][3 * n:3 * n + 3] = struct.pack('<BH', *place[n])
    data = b''.join(bytes(p).ljust(8192, b'\0') for p in out[:-1]) + bytes(out[-1])
    with open(os.path.join(TOP, 'data', 'scenes.bin'), 'wb') as f:
        f.write(data)
    with open(os.path.join(TOP, 'src', 'scenes.h'), 'w') as f:
        f.write('/* Written by tools/art/scenes.py: the parts of data/scenes.bin */\n#ifndef SCENES_H\n#define SCENES_H\n\n')
        f.write(f'#define SCENES_SIZE {len(data)}UL\n#define SCENES_PAGES {len(out)}\n\nenum {{\n')
        f.write(''.join(f'    SCENE_{n.upper()},\n' for n in ORDER) + '    SCENE_SPRITES\n};\n\n#endif\n')
    with open(os.path.join(TOP, 'src', 'view', 'patterns.h'), 'w') as f:
        f.write('/* Written by tools/art/scenes.py: the patterns of each picture, from left to right,\n * then down. 255: none */\n')
        for name, w, h, cells in table:
            f.write(f'#define {name}_W {w}\n#define {name}_H {h}\nstatic const uint8_t {name.lower()}_cells[] = {{ {", ".join(map(str, cells))} }};\n')
    print(f'{len(data)} bytes, {len(out)} pages, {len(patterns)} patterns')


main()
