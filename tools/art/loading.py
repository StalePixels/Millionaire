"""Paints the loading screen over the original's: the same place and the same letters, in
256x192. Its houses and windows are where the original has them.

usage: tools/art/loading.py, then tools/masks.py palette loading art/loading/screen.png and
tools/masks.py make loading"""
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..', 'map')]

from PIL import Image  # noqa: E402

import basic  # noqa: E402
from kit import LEVEL, Canvas  # noqa: E402


def main():
    d = basic.tape()[basic.SCREEN:basic.SCREEN + 6912]

    def bit(x, y):
        return d[(y & 0xC0) << 5 | (y & 7) << 8 | (y & 0x38) << 2 | x >> 3] >> (7 - (x & 7)) & 1

    k = Canvas(256, 192, '467')
    k.rows(0, 0, 256, '12:036 12:047 12:147 12:257 12:267 14:367 14:467 40:577')
    k.hill([(0, 112), (12, 108), (44, 118), (108, 106), (180, 116), (246, 110), (256, 114)], '366', '477')
    k.cloud(196, 62, .8)
    k.cloud(8, 60, .7)
    # the brick house
    k.tiles([(16, 104), (24, 96), (44, 96), (44, 104)], '743', '621', '410', 6, 4)
    k.bricks(16, 104, 26, 23, '631', '321', ('520', '742'), 6, 3)
    k.tiles([(40, 88), (55, 72), (82, 72), (96, 88)], '743', '621', '410', 6, 4)
    k.box(55, 71, 27, 1, '764')
    k.bricks(40, 88, 56, 39, '631', '321', ('520', '742'), 6, 3)
    k.box(40, 88, 56, 1, '210')
    k.box(95, 88, 1, 39, '321')
    for x, y in ((24, 112), (48, 96), (64, 96), (80, 96), (48, 112), (64, 112)):
        k.box(x - 1, y - 1, 10, 10, '777')
        k.box(x, y, 8, 8, '124')
        k.box(x, y, 8, 2, '346')
        k.box(x + 3, y, 1, 8, '777')
        k.box(x, y + 3, 8, 1, '777')
        k.box(x - 1, y + 9, 10, 1, '443')
    k.box(79, 111, 10, 16, '777')
    k.box(80, 112, 8, 15, '036')
    k.box(80, 112, 1, 15, '257')
    k.box(82, 114, 4, 4, '467')
    k.box(82, 120, 4, 5, '013')
    k.box(86, 119, 1, 1, '775')
    # the white building, and the low one
    k.box(119, 72, 74, 55, '776')
    k.box(119, 72, 74, 2, '700')
    k.box(119, 74, 1, 13, '700')
    k.box(188, 74, 5, 53, '554')
    k.box(192, 103, 48, 24, '775')
    k.box(192, 103, 48, 1, '321')
    k.box(236, 104, 4, 23, '553')
    k.box(192, 73, 1, 54, '321')
    for x, y in [(a, b) for b in (81, 97, 113) for a in (129, 145, 161, 177) if (a, b) != (177, 113)] + [(201, 113), (209, 113)]:
        k.box(x, y, 6, 6, '013')
        k.box(x, y, 6, 1, '001')
        k.box(x, y + 4, 3, 2, '146')
        k.box(x + 1, y + 2, 2, 2, '257')
        k.box(x - 1, y + 7, 9, 1, '443')
    for x in (176, 224):
        k.box(x - 1, 111, 10, 16, '777')
        k.box(x, 112, 8, 15, '151')
        k.box(x, 112, 1, 15, '473')
        k.box(x + 2, 114, 4, 4, '467')
        k.box(x + 2, 120, 4, 5, '030')
        k.box(x + 6, 119, 1, 1, '775')
    # the field, the fence, the road
    k.grass(0, 127, 256, 49, '251', '362', '140')
    k.box(0, 127, 256, 1, '030')
    for y in (144, 160):
        k.box(0, y, 256, 8, '776')
        k.box(0, y, 256, 1, '777')
        k.box(0, y + 6, 256, 2, '443')
    for x in (16, 80, 144, 208):
        k.box(x, 136, 8, 40, '776')
        k.box(x, 136, 2, 40, '777')
        k.box(x + 6, 136, 2, 40, '443')
    k.rows(0, 176, 256, '1:777 5:665 1:443 9:223')
    for x in range(6, 256, 32):
        k.box(x, 186, 16, 1, '775')
    k.box(24, 144, 120, 24, '012')
    k.frame(24, 144, 120, 24, '763')
    k.box(25, 166, 118, 1, '540')
    # the letters of the original
    inside = [[0] * 256 for _ in range(66)]                     # 1: paper that is outside
    todo = [(0, 28), (128, 40)]                                # and in the O
    while todo:
        x, y = todo.pop()
        if 0 <= x < 256 and 28 <= y < 52 and not inside[y][x] and not bit(x, y):
            inside[y][x] = 1
            todo += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    gold = '775 775 774 774 763 763 762 752 750 750 740 740 640 640 630'.split()
    for y in range(4, 52):
        for x in range(256):
            if y < 28:
                if bit(x, y):
                    k.px(x, y, '777' if y < 24 else '760')
                    if not bit(x + 1, y + 1) and x < 255:
                        k.px(x + 1, y + 1, '012')
            elif bit(x, y):
                k.px(x, y, '101')
            elif not inside[y][x] and 32 <= y < 48:
                k.px(x, y, gold[y - 32])
    for y in range(152, 160):
        for x in range(28, 140):
            if bit(x, y):
                k.px(x, y, '775' if y < 156 else '763')
    # the palette PNG
    colours = sorted(set(k.im.getdata()))
    index = {s: n if n < 227 else n + 1 for n, s in enumerate(colours)}
    out = Image.new('P', (256, 192))
    flat = [0] * 768
    for s, n in index.items():
        flat[3 * n:3 * n + 3] = s
    flat[681:684] = [255, 0, 255]
    out.putpalette(flat)
    out.putdata([index[s] for s in k.im.getdata()])
    os.makedirs(os.path.join(HERE, '..', '..', 'art', 'loading'), exist_ok=True)
    out.save(os.path.join(HERE, '..', '..', 'art', 'loading', 'screen.png'))
    k.im.resize((768, 576), 0).save(os.path.join(HERE, '..', '..', 'build', 'art', 'loading.png'))


main()
