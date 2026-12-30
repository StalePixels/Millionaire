"""The sprites: what moves. Patterns of 16x16 with 8-bit pixels, at most 64.

Each picture is cut into patterns from left to right, then down. An empty part has none."""
from full import handset
from kit import Canvas, c

KEY = '505'                     # what is not painted. No sprite has this colour


def wheel(k, x, y, r, tyre='111', rim='667'):
    k.oval(x - r, y - r, 2 * r + 1, 2 * r + 1, tyre)
    q = max(1, r - 2)
    k.oval(x - q, y - q, 2 * q + 1, 2 * q + 1, rim)
    k.oval(x - 1, y - 1, 3, 3, '333')


def bicycle():
    k = Canvas(64, 32, KEY)
    for x in (16, 44):
        k.ring(x - 9, 13, 19, 19, '111', 2)
        for a, b, p, q in ((0, -7, 0, 7), (-7, 0, 7, 0), (-5, -5, 5, 5), (-5, 5, 5, -5)):
            k.line(x + a, 22 + b, x + p, 22 + q, '445')
        k.box(x - 1, 21, 3, 3, '222')
    for a in ((16, 22, 24, 11), (24, 11, 40, 11), (24, 13, 30, 23), (30, 23, 40, 12), (16, 22, 30, 23), (39, 8, 44, 22)):
        k.line(*a, '700', 2)
    k.box(20, 9, 9, 2, '210')
    k.line(38, 8, 44, 7, '333', 2)
    k.box(5, 7, 14, 6, '642')                                   # the box with the tapes
    k.box(5, 7, 14, 1, '764')
    k.box(9, 4, 7, 3, '222')
    k.box(10, 5, 5, 1, '777')
    k.line(24, 10, 33, 17, '135', 5)
    k.line(24, 9, 33, 15, '357', 2)
    k.line(33, 17, 31, 25, '124', 4)
    k.line(32, 17, 30, 25, '246')
    k.box(29, 25, 7, 3, '777')
    k.poly([(20, 10), (22, 3), (26, 0), (34, 0), (33, 5), (29, 11)], '151')
    k.poly([(20, 10), (22, 3), (26, 0), (28, 0), (25, 5), (24, 10)], '373')
    k.poly([(30, 5), (33, 3), (30, 10), (28, 11)], '030')
    k.line(31, 3, 36, 8, '262', 3)
    k.line(36, 8, 40, 7, '753', 2)
    k.box(39, 6, 3, 3, '753')
    return k, 0


def rider():
    k = Canvas(16, 16, KEY)
    k.grid(1, 0, ['...hhhhhhh....', '..hHHHHhhhhh..', '.hHHHhhhhhhhh.', '.hHhhhhhhhhhh.', '.hhhhhsssshh..', '.hhhhssssssl..', '.hhhsskkssll..', '.hhdssswbssl..', '.hddssswbslll.',
                  '..ddsssssslll.', '...dsssrrssl..', '...ddsssmmm...', '....dddsssl...', '.....dddss....', '....ggggg.....', '...ggggggg....'],
           {'h': '421', 'H': '643', 's': '753', 'l': '764', 'd': '531', 'k': '310', 'w': '777', 'b': '012', 'r': '743', 'm': '520', 'g': '151'})
    return k, 0


def hatchback():
    k = Canvas(64, 32, KEY)
    k.poly([(4, 15), (10, 4), (13, 3), (38, 3), (49, 13), (60, 15), (62, 19), (62, 26), (2, 26), (2, 18)], '036')
    k.box(4, 15, 56, 2, '257')
    k.box(2, 24, 60, 3, '013')
    k.poly([(9, 14), (13, 6), (23, 6), (23, 14)], '024')
    k.poly([(26, 14), (26, 6), (37, 6), (45, 14)], '024')
    k.poly([(11, 13), (15, 7), (18, 7), (14, 13)], '467')
    k.poly([(29, 13), (32, 7), (35, 7), (32, 13)], '467')
    k.box(24, 15, 1, 11, '013')
    k.box(46, 15, 1, 9, '013')
    k.box(27, 17, 4, 1, '677')
    k.box(58, 17, 4, 4, '775')
    k.box(2, 18, 2, 4, '700')
    k.box(0, 24, 5, 2, '667')
    k.box(59, 24, 5, 2, '667')
    for x in (13, 50):
        k.oval(x - 7, 18, 15, 13, '013')
        wheel(k, x, 26, 5)
    return k, 0


def sports():
    k = Canvas(64, 32, KEY)
    k.poly([(1, 19), (6, 15), (20, 14), (28, 7), (38, 7), (46, 14), (58, 17), (63, 21), (63, 27), (1, 27)], '700')
    k.poly([(6, 15), (20, 14), (46, 14), (58, 17), (60, 18), (4, 17)], '733')
    k.box(1, 25, 62, 2, '300')
    k.poly([(23, 14), (29, 9), (33, 9), (33, 14)], '024')
    k.poly([(35, 14), (35, 9), (38, 9), (43, 14)], '024')
    k.line(26, 13, 30, 9, '467')
    k.box(1, 19, 2, 3, '760')
    k.box(60, 20, 3, 2, '775')
    k.box(2, 11, 12, 2, '700')
    k.box(5, 13, 2, 3, '400')
    k.box(10, 13, 2, 3, '400')
    k.box(18, 20, 10, 1, '400')
    k.box(34, 15, 1, 10, '400')
    for x in (13, 50):
        k.oval(x - 7, 19, 15, 12, '300')
        wheel(k, x, 26, 5, rim='763')
    return k, 0


def helicopter():
    k = Canvas(64, 32, KEY)
    k.poly([(2, 10), (6, 6), (9, 12), (34, 13), (34, 18), (8, 15)], '760')
    k.ring(0, 5, 11, 11, '445')
    k.oval(28, 8, 34, 19, '760')
    k.box(30, 19, 30, 3, '036')
    k.poly([(44, 10), (54, 10), (61, 17), (60, 19), (44, 19)], '146')
    k.poly([(47, 11), (51, 11), (49, 18), (46, 18)], '577')
    k.box(34, 11, 8, 7, '146')
    k.box(35, 12, 3, 5, '577')
    k.oval(30, 9, 26, 3, '775')
    k.box(43, 3, 4, 6, '334')
    k.line(36, 26, 33, 30, '445')
    k.line(52, 26, 55, 30, '445')
    k.box(26, 30, 37, 2, '334')
    return k, 0


def rotor():
    k = Canvas(64, 16, KEY)
    k.box(1, 7, 62, 2, '556')
    k.box(8, 7, 48, 1, '777')
    return k, 0


def dog(n):
    k = Canvas(32, 16, KEY)
    b, l, d = '631', '753', '420'
    k.poly([(7, 5), (22, 5), (24, 8), (22, 11), (7, 10)], b)
    k.box(9, 5, 12, 1, l)
    k.oval(20, 1, 9, 8, b)
    k.box(26, 4, 5, 4, b)
    k.box(30, 4, 2, 2, '111')
    k.box(26, 3, 1, 1, '000')
    k.box(20, 2, 3, 6, d)
    k.box(20, 8, 4, 1, '700')
    k.line(7, 6, 2, 2 if n else 4, b, 2)
    if n:
        for a in ((8, 10, 3, 14), (10, 10, 7, 15), (20, 10, 26, 14), (22, 10, 29, 12)):
            k.line(*a, d if a[0] in (10, 20) else b, 2)
    else:
        for a in ((8, 10, 11, 15), (10, 10, 14, 14), (20, 10, 17, 15), (22, 10, 20, 14)):
            k.line(*a, d if a[0] in (10, 20) else b, 2)
    return k, 0


def cloud():
    k = Canvas(48, 16, KEY)
    for x, y, r in ((8, 11, 6), (18, 8, 7), (30, 7, 7), (40, 11, 6)):
        k.oval(x - r, y - r, 2 * r + 1, 2 * r + 1, '667')
        k.oval(x - r, y - r, 2 * r, 2 * r - 2, '777')
    k.box(5, 12, 38, 4, '667')
    k.box(6, 9, 36, 4, '777')
    for x in range(48):
        for y in (15,):
            k.px(x, y, KEY)
    return k, 0


def hand():
    k = Canvas(112, 32, KEY)
    handset(k)
    return k, 1


def rain():
    k = Canvas(16, 16, KEY)
    for x, y in ((3, 0), (11, 6)):
        k.line(x + 2, y, x, y + 7, '357')
        k.px(x + 2, y, '245')
    return k, 0


def coins(n):
    k = Canvas(16, 16, KEY)
    w = (14, 10, 4)[n]
    k.oval(8 - w // 2, 1, w, 14, '530')
    k.oval(8 - w // 2, 1, w - 1 if w > 4 else w - 2, 14, '775')
    if w > 4:
        k.oval(9 - w // 2, 2, w - 2, 12, '760')
    if n == 0:
        k.grid(5, 4, ['  XX ', ' X  X', ' X   ', 'XXX  ', ' X   ', 'XXXXX'], {'X': '520'})
    elif w == 10:
        k.box(7, 4, 2, 8, '640')
    return k, 0


def spark():
    k = Canvas(16, 16, KEY)
    k.box(7, 1, 1, 13, '775')
    k.box(1, 7, 13, 1, '775')
    k.box(5, 5, 5, 5, '775')
    k.box(6, 6, 3, 3, '777')
    return k, 0


def blink():
    """One of Harry's eyelids"""
    k = Canvas(16, 16, KEY)
    k.box(0, 0, 11, 6, '642')
    k.box(0, 4, 11, 1, '321')
    k.box(0, 0, 11, 1, '753')
    return k, 0


def arc():
    """The noise of the bell"""
    k = Canvas(16, 16, KEY)
    k.ring(-14, -2, 20, 20, '760', 2)
    k.ring(-14, -8, 30, 32, '775', 2)
    return k, 0


PICTURES = [('BICYCLE', bicycle), ('RIDER', rider), ('HATCHBACK', hatchback), ('SPORTS', sports), ('HELICOPTER', helicopter), ('ROTOR', rotor),
            ('DOG0', lambda: dog(0)), ('DOG1', lambda: dog(1)), ('CLOUD', cloud), ('HANDSET', hand), ('RAIN', rain)] + \
           [(f'COIN{n}', lambda n=n: coins(n)) for n in range(3)] + [('SPARK', spark), ('BLINK', blink), ('ARC', arc)]

# The handset: 16 colours from 192 are red. The ones from 208 are green, with a palette offset of 1.
HAND = [('600', '151'), ('733', '474'), ('300', '030'), ('100', '010'), ('777', '777')]


def build():
    """(patterns, palette {index: colour text}, [(name, w, h, [pattern or 255, ...])])"""
    colours, patterns, table = {}, [], []
    palette = {}
    for n, (red, green) in enumerate(HAND):
        palette[192 + n], palette[208 + n] = red, green
    name_of = {c(''.join((a, b, d))): ''.join((a, b, d)) for a in '01234567' for b in '01234567' for d in '01234567'}
    for name, paint in PICTURES:
        k, special = paint()
        cells = []
        for y in range(0, k.h, 16):
            for x in range(0, k.w, 16):
                out = bytearray()
                for py in range(y, y + 16):
                    for px in range(x, x + 16):
                        s = name_of[k.im.getpixel((px, py))]
                        if s == KEY:
                            out.append(0xE3)
                        elif special:
                            out.append(192 + [a for a, _ in HAND].index(s))
                        else:
                            if s not in colours:
                                colours[s] = len(colours)
                                palette[colours[s]] = s
                            out.append(colours[s])
                if set(out) == {0xE3}:
                    cells.append(255)
                else:
                    cells.append(len(patterns))
                    patterns.append(bytes(out))
        table.append((name, k.w // 16, k.h // 16, cells))
    if len(patterns) > 64 or len(colours) > 192:
        raise SystemExit(f'{len(patterns)} patterns, {len(colours)} colours')
    return patterns, palette, table


SCENES = {}
