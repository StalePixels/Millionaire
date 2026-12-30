"""The scenes that fill the screen."""
import math

import people
from bands import cassette, computer, plate
from kit import Canvas

LETTERS = {
    'M': ['X...X', 'XX.XX', 'XXXXX', 'X.X.X', 'X...X', 'X...X', 'X...X'],
    'I': ['XXX', '.X.', '.X.', '.X.', '.X.', '.X.', 'XXX'],
    'L': ['X...', 'X...', 'X...', 'X...', 'X...', 'X...', 'XXXX'],
    'O': ['.XXX.', 'X...X', 'X...X', 'X...X', 'X...X', 'X...X', '.XXX.'],
    'N': ['X...X', 'XX..X', 'XX..X', 'X.X.X', 'X..XX', 'X..XX', 'X...X'],
    'A': ['.XXX.', 'X...X', 'X...X', 'XXXXX', 'X...X', 'X...X', 'X...X'],
    'R': ['XXXX.', 'X...X', 'X...X', 'XXXX.', 'X.X..', 'X..X.', 'X...X'],
    'E': ['XXXX', 'X...', 'X...', 'XXX.', 'X...', 'X...', 'XXXX'],
}


def word(k, text, x, y, cw, ch, ramp, light, dark, side, depth):
    """Letters of thick blocks, with a front in a ramp, a light edge and a dark side"""
    cells = set()
    cx = 0
    for a in text:
        rows = LETTERS[a]
        for j, row in enumerate(rows):
            for i, v in enumerate(row):
                if v == 'X':
                    cells.add((cx + i, j))
        cx += len(rows[0]) + 1
    on = set()
    for i, j in cells:
        for a in range(cw + 1):
            for b in range(ch + 1):
                on.add((x + i * cw + a, y + j * ch + b))
    for px, py in on:
        for q in range(-2, 3):
            for t in range(-2, 3):
                k.px(px + q, py + t, dark)
    for d in range(depth, 0, -1):
        for px, py in on:
            k.px(px + d, py + d, side)
            k.px(px + d + 1, py + d, dark) if (px + 1, py) not in on else None
            k.px(px + d, py + d + 1, dark) if (px, py + 1) not in on else None
    h = 7 * ch + 1
    ramp = ramp.split()
    for px, py in on:
        edge = (px - 1, py) not in on or (px, py - 1) not in on
        low = (px + 1, py) not in on or (px, py + 1) not in on
        k.px(px, py, light if edge else side if low else ramp[min(len(ramp) - 1, (py - y) * len(ramp) // h)])


def coin(k, x, y, w=14, h=6, face='760', light='775', dark='530', deep=3):
    k.oval(x, y + deep, w, h, dark)
    k.box(x, y + h // 2, w, deep, dark)
    for q in range(x + 1, x + w, 3):
        k.box(q, y + h - 2 + (0 if x + 2 < q < x + w - 3 else -1), 1, deep, '740')
    k.oval(x, y, w, h, light)
    k.oval(x + 1, y + 1, w - 2, h - 2, face)


def stack(k, x, y, n):
    """n coins, from the ground at y up"""
    for q in range(n):
        coin(k, x + (q * 7 % 3) - 1, y - 6 - q * 4)


def notes(k, x, y, n, w=44):
    """Bundles of banknotes"""
    for q in range(n):
        yy = y - 9 - q * 9
        xx = x + (q * 5 % 4) - 2
        k.poly([(xx, yy), (xx + 6, yy - 4), (xx + w + 6, yy - 4), (xx + w, yy)], '473')
        k.box(xx, yy, w, 9, '352')
        for t in range(0, 9, 2):
            k.box(xx, yy + t, w, 1, '241')
        k.box(xx, yy, w, 1, '574')
        k.box(xx + w // 2 - 5, yy, 10, 9, '776')
        k.box(xx + w // 2 - 5, yy + 8, 10, 1, '443')
        k.poly([(xx + w // 2 - 5, yy), (xx + w // 2 + 1, yy - 4), (xx + w // 2 + 11, yy - 4), (xx + w // 2 + 5, yy)], '777')
        k.box(xx, yy + 8, w, 1, '020')


# The telephone: 128 wide. The hand part is a sprite, HANDSET below, at (x + 8, y - 20).
def telephone(k, x, y, main='600', light='733', dark='300', deep='100'):
    k.poly([(x + 8, y + 74), (x + 120, y + 74), (x + 128, y + 80), (x, y + 80)], deep)
    k.poly([(x + 30, y + 6), (x + 98, y + 6), (x + 122, y + 66), (x + 122, y + 76), (x + 6, y + 76), (x + 6, y + 66)], main)
    k.poly([(x + 30, y + 6), (x + 38, y + 6), (x + 16, y + 66), (x + 16, y + 76), (x + 6, y + 76), (x + 6, y + 66)], light)
    k.poly([(x + 92, y + 6), (x + 98, y + 6), (x + 122, y + 66), (x + 122, y + 76), (x + 112, y + 76), (x + 112, y + 66)], dark)
    k.box(x + 6, y + 72, 116, 5, dark)
    k.box(x + 6, y + 76, 116, 2, deep)
    for xx in (x + 26, x + 88):                                 # the cradle
        k.box(xx, y - 2, 16, 10, dark)
        k.box(xx, y - 2, 16, 2, light)
        k.box(xx + 3, y - 8, 3, 7, '222')
        k.box(xx + 10, y - 8, 3, 7, '222')
    cx, cy = x + 64, y + 40
    k.oval(cx - 31, cy - 29, 62, 58, deep)
    k.oval(cx - 29, cy - 28, 58, 54, '776')
    k.oval(cx - 27, cy - 26, 54, 50, '554')
    k.oval(cx - 26, cy - 25, 52, 48, '667')
    for n in range(10):
        a = math.radians(-60 - n * 28)
        xx, yy = cx + 19 * math.cos(a), cy - 1 + 17.5 * math.sin(a)
        k.oval(round(xx - 5), round(yy - 5), 10, 10, '333')
        k.oval(round(xx - 4), round(yy - 4), 9, 9, '111')
        digit(k, round(xx - 1), round(yy - 2), (n + 1) % 10, '777')
    k.oval(cx - 10, cy - 10, 20, 18, '443')
    k.oval(cx - 9, cy - 9, 18, 16, '777')
    k.box(cx - 6, cy - 4, 12, 1, '700')
    k.box(cx - 6, cy - 1, 12, 1, '345')
    k.box(cx - 4, cy + 2, 8, 1, '345')
    k.line(cx + 20, cy + 14, cx + 30, cy + 20, '777', 3)
    k.line(cx + 20, cy + 16, cx + 30, cy + 22, '444')


DIGITS = ['XXXX.XX.XX.XXXX', '.X.XX..X..X.XXX', 'XXX..XXXXX..XXX', 'XXX..X.XX..XXXX', 'X.XX.XXXX..X..X',
          'XXXX..XXX..XXXX', 'X..X..XXXX.XXXX', 'XXX..X..X.X..X.', 'XXXX.XXXXX.XXXX', 'XXXX.XXXX..X..X']


def digit(k, x, y, n, s):
    for i, v in enumerate(DIGITS[n]):
        if v == 'X':
            k.px(x + i % 3, y + i // 3, s)


def handset(k, main='600', light='733', dark='300', deep='100'):
    """112 x 32"""
    k.poly([(10, 6), (102, 6), (106, 10), (106, 16), (98, 18), (14, 18), (6, 16), (6, 10)], main)
    k.box(12, 6, 88, 2, light)
    k.box(14, 15, 84, 3, dark)
    k.box(20, 9, 60, 1, light)
    for x in (2, 82):
        k.poly([(x + 5, 6), (x + 23, 6), (x + 27, 12), (x + 26, 25), (x + 1, 25), (x, 12)], main)
        k.poly([(x + 5, 6), (x + 9, 6), (x + 6, 25), (x + 1, 25), (x, 12)], light)
        k.poly([(x + 23, 6), (x + 27, 12), (x + 26, 25), (x + 22, 25)], dark)
        k.box(x + 1, 25, 26, 3, deep)
        k.box(x + 3, 28, 22, 1, deep)
        k.box(x + 9, 8, 9, 2, '777' if x == 2 else light)


def rays(k, cx, cy, n, a, b, r=420):
    for q in range(n):
        t = q * 2 * math.pi / n
        u = t + math.pi / n
        k.poly([(cx, cy), (cx + r * math.cos(t), cy + r * math.sin(t)), (cx + r * math.cos(u), cy + r * math.sin(u))], a if q & 1 else b)


def title():
    k = Canvas(fill='103')
    rays(k, 160, 150, 32, '103', '204')
    k.oval(70, 64, 180, 180, '305')
    k.oval(84, 78, 152, 152, '406')
    k.oval(98, 92, 124, 124, '517')
    k.rows(0, 196, 320, '2:763 12:642 10:531 12:421 24:310')
    for x in range(0, 320, 40):
        k.line(160 + (x - 160), 198, 160 + (x - 160) * 2, 256, '310')
    # money, to the left and to the right
    for x, n in ((2, 6), (46, 4)):
        notes(k, x, 214, n)
    for x, n in ((226, 3), (272, 7)):
        notes(k, x, 214, n)
    notes(k, 24, 228, 2)
    notes(k, 246, 230, 3)
    for x, n, y in ((78, 5, 226), (94, 3, 232), (70, 8, 238), (8, 5, 240), (24, 9, 244), (40, 4, 246), (56, 6, 248), (86, 2, 246),
                    (212, 6, 228), (228, 4, 238), (244, 8, 246), (212, 3, 244), (260, 5, 248), (276, 10, 246), (292, 6, 244), (304, 3, 250)):
        stack(k, x, y, n)
    # a bottle and a glass
    k.box(284, 100, 5, 14, '131')
    k.box(283, 98, 7, 10, '760')
    k.box(283, 98, 2, 10, '775')
    k.poly([(284, 112), (289, 112), (295, 124), (278, 124)], '131')
    k.box(278, 124, 17, 26, '131')
    k.box(280, 118, 2, 32, '373')
    k.box(279, 130, 15, 12, '776')
    k.box(281, 134, 11, 1, '640')
    k.box(281, 137, 8, 1, '640')
    k.poly([(14, 122), (30, 122), (25, 142), (19, 142)], '677')
    k.poly([(15, 128), (29, 128), (25, 141), (19, 141)], '774')
    k.box(21, 142, 2, 14, '677')
    k.box(16, 156, 12, 2, '677')
    for x, y in ((19, 131), (24, 134), (21, 138), (22, 126), (26, 124)):
        k.px(x, y, '777')
    telephone(k, 96, 130)
    word(k, 'MILLIONAIRE', 22, 12, 5, 6, '775 774 773 762 750 740 640', '777', '001', '520', 4)
    k.plate(80, 64, 160, 16, '001', '760', '000')
    k.plate(68, 238, 184, 16, '001', '760', '000')
    return k


def phone():
    k = Canvas(fill='245')
    for x in range(0, 320, 24):
        k.box(x, 0, 12, 176, '255')
        for y in range(6, 170, 24):
            k.oval(x + 14, y, 8, 8, '465')
            k.oval(x + 16, y + 2, 4, 4, '774')
            k.box(x + 17, y + 8, 2, 6, '142')
    k.box(0, 164, 320, 12, '776')
    k.box(0, 164, 320, 1, '777')
    k.box(0, 175, 320, 1, '443')
    k.box(0, 176, 320, 80, '742')
    k.box(0, 176, 320, 3, '763')
    for y in range(184, 256, 9):
        k.box(0, y, 320, 1, '631')
        for x in range((y * 7) % 60, 320, 86):
            k.box(x, y + 4, 34, 1, '753')
    k.oval(70, 182, 180, 26, '777')                             # a mat
    k.oval(74, 184, 172, 22, '757')
    k.oval(84, 187, 152, 16, '777')
    telephone(k, 96, 116, '151', '474', '030', '010')
    # the pad, and a pencil
    k.poly([(20, 196), (70, 190), (78, 226), (24, 234)], '443')
    k.poly([(18, 194), (68, 188), (76, 224), (22, 232)], '775')
    for n in range(5):
        k.line(24 + n, 202 + n * 6, 62 + n, 197 + n * 6, '356')
    for n in range(7):
        k.box(21 + n * 7, 192 - n, 2, 4, '222')
    k.line(60, 236, 98, 218, '760', 3)
    k.line(98, 218, 104, 215, '753', 3)
    k.px(105, 214, '000')
    k.line(56, 238, 60, 236, '733', 3)
    # a lamp on the right
    k.poly([(258, 86), (296, 86), (310, 130), (244, 130)], '763')
    k.poly([(258, 86), (268, 86), (260, 130), (244, 130)], '775')
    k.poly([(290, 86), (296, 86), (310, 130), (300, 130)], '641')
    k.box(274, 130, 6, 46, '640')
    k.box(274, 130, 2, 46, '775')
    k.oval(256, 176, 42, 14, '430')
    k.oval(256, 174, 42, 13, '640')
    k.oval(260, 175, 30, 8, '763')
    # a frame
    k.box(26, 40, 54, 66, '430')
    k.box(28, 42, 50, 62, '763')
    people.portrait(k, 32, 46)
    k.plate(68, 220 - 4, 184, 24, '131', '474', '010')
    return k


def harry():
    k = Canvas(fill='112')
    k.rows(0, 0, 320, '30:112 30:113 30:213 120:314')
    # the alley: walls on both sides, a street lamp, the moon
    k.oval(196, 36, 26, 26, '775')
    k.oval(200, 40, 6, 6, '664')
    k.oval(210, 48, 5, 5, '664')
    for x, h, w in ((118, 60, 34), (150, 84, 30), (226, 74, 36), (258, 50, 30)):
        k.box(x, 200 - h - 20, w, h + 20, '102')
        for y in range(186 - h, 196, 10):
            for xx in range(x + 4, x + w - 4, 8):
                k.box(xx, y, 4, 5, '760' if (xx + y * 3) % 7 < 2 else '213')
    k.bricks(0, 0, 118, 206, '312', '101', ('413', '212'), 10, 5)
    k.bricks(286, 0, 34, 206, '312', '101', ('413', '212'), 10, 5)
    k.box(118, 0, 3, 206, '101')
    k.box(284, 0, 2, 206, '101')
    k.box(0, 198, 320, 58, '223')
    k.box(0, 198, 320, 2, '445')
    for y in range(204, 256, 9):
        for x in range(-6 if y % 18 < 9 else 4, 320, 20):
            k.box(x, y, 19, 8, '233')
            k.box(x, y, 19, 1, '344')
    # posters on the wall
    for x, y, s, t in ((4, 38, '776', '700'), (88, 46, '774', '036')):
        k.box(x, y, 26, 34, s)
        k.box(x + 3, y + 4, 20, 6, t)
        for q in range(14, 30, 4):
            k.box(x + 3, y + q, 18 - q % 3 * 3, 1, '333')
        k.poly([(x + 26, y + 26), (x + 26, y + 34), (x + 18, y + 34)], '555')
    people.harry(k)
    for x, y, q in ((92, 170, '700'), (92, 188, '036'), (92, 212, '760'), (92, 229, '505')):
        cassette(k, x, y, '222', '777', q)
    # what he says
    k.poly([(122, 134), (86, 122), (122, 118)], '000')
    k.round(118, 92, 194, 82, '000', 4)
    k.round(120, 94, 190, 78, '777', 4)
    k.poly([(122, 132), (90, 122), (122, 120)], '777')
    # the table
    k.box(132, 214, 180, 5, '742')
    k.box(132, 214, 180, 1, '764')
    k.box(132, 219, 180, 37, '036')
    for x in range(132, 312, 12):
        k.box(x, 219, 5, 37, '147')
        k.box(x + 10, 219, 1, 37, '013')
    for n, x in enumerate(range(138, 300, 24)):
        cassette(k, x, 201, ('700', '222', '050', '505', '222', '740', '036')[n], '777', ('760', '700', '777', '077', '060', '000', '770')[n])
        if n in (1, 2, 4, 5):
            cassette(k, x + 9, 189, ('222', '036', '222', '702', '222', '050', '333')[n], '775', ('077', '700', '505', '060', '700', '036', '770')[n])
    k.plate(140, 175, 152, 14, '100', '763', '000')
    k.plate(56, 6, 208, 26, '100', '763', '000')
    return k


def bankrupt():
    k = Canvas(fill='112')
    k.rows(0, 0, 320, '40:001 40:112 40:113 60:123')
    for x, h, w in ((0, 60, 40), (36, 90, 30), (250, 80, 34), (280, 110, 40)):
        k.box(x, 200 - h - 40, w, h + 40, '012')
        for y in range(168 - h, 196, 11):
            for xx in range(x + 5, x + w - 4, 9):
                k.box(xx, y, 4, 6, '430' if (xx * 5 + y) % 11 < 1 else '123')
    # the empty shop
    k.bricks(56, 84, 208, 120, '312', '101', ('212', '413'), 9, 5)
    k.box(52, 80, 216, 6, '334')
    k.box(52, 80, 216, 1, '556')
    for x in (74, 142, 210):
        k.box(x - 2, 90, 40, 3, '445')
        k.box(x, 93, 36, 20, '001')
        k.box(x, 93, 36, 20, '012')
        k.line(x + 6, 93, x + 22, 113, '234')
        k.line(x + 18, 93, x + 12, 106, '234')
        k.box(x + 17, 93, 2, 20, '334')
        k.box(x - 3, 113, 42, 2, '445')
    k.box(62, 122, 196, 14, '122')
    k.box(62, 122, 196, 1, '344')
    for a, b in (((70, 158), 88), ((188, 158), 64)):            # boards over the windows
        x, y = a[0], 140
        k.box(x, y, b, 46, '001')
        for n in range(4):
            yy = y + 1 + n * 11
            t = (n * 5 % 3) - 1
            k.poly([(x, yy + t), (x + b - 1, yy - t), (x + b - 1, yy + 9 - t), (x, yy + 9 + t)], '532')
            k.line(x, yy + t, x + b - 1, yy - t, '643')
            k.line(x, yy + 9 + t, x + b - 1, yy + 9 - t, '210')
            for xx in (x + 3, x + b - 5):
                k.px(xx, yy + 4, '111')
    k.box(162, 138, 22, 64, '334')
    k.box(164, 140, 18, 62, '210')
    k.box(164, 140, 18, 1, '431')
    k.box(166, 143, 14, 24, '001')
    k.line(168, 144, 176, 165, '345')
    k.box(168, 172, 10, 2, '556')
    k.box(178, 168, 2, 3, '640')
    for x, y, w in ((78, 148, 36), (206, 156, 30)):             # bills
        k.box(x, y, w, 22, '776')
        k.box(x + 3, y + 3, w - 6, 5, '700')
        for q in (11, 14, 17):
            k.box(x + 3, y + q, w - 8 - q % 4 * 3, 1, '333')
    # the pavement and the wet road
    k.box(0, 200, 320, 9, '334')
    k.box(0, 200, 320, 1, '556')
    k.box(0, 208, 320, 2, '445')
    k.box(0, 210, 320, 46, '112')
    for x in range(0, 320, 26):
        k.box(x, 201, 1, 7, '223')
    for x, w in ((20, 60), (120, 90), (240, 56)):
        k.oval(x, 226, w, 12, '123')
        k.oval(x + 5, 228, w - 18, 7, '234')
    # the lamp post
    k.box(34, 104, 4, 100, '122')
    k.box(34, 104, 1, 100, '344')
    k.box(31, 194, 10, 8, '122')
    k.poly([(28, 88), (44, 88), (41, 104), (31, 104)], '122')
    k.poly([(30, 90), (42, 90), (39, 103), (33, 103)], '775')
    k.poly([(26, 88), (36, 80), (46, 88)], '122')
    # what is left: a box with a computer, a chair, a plant
    k.box(262, 176, 44, 28, '642')
    k.box(262, 176, 44, 2, '764')
    k.box(302, 176, 4, 28, '431')
    k.poly([(262, 176), (254, 168), (266, 170), (274, 176)], '753')
    k.poly([(306, 176), (316, 170), (302, 168), (296, 176)], '531')
    k.box(276, 188, 16, 3, '431')
    k.round(270, 156, 28, 20, '665', 2)
    k.round(273, 159, 18, 13, '010', 2)
    k.line(276, 160, 286, 170, '131')
    people.ruined(k, 206, 206)
    k.plate(84, 8, 152, 26, '200', '744', '000')
    k.plate(20, 44, 280, 24, '000', '445', '000')
    return k


def million():
    k = Canvas(fill='036')
    k.rows(0, 0, 320, '10:315 10:416 9:526 8:635 8:744 7:753 6:764')
    k.oval(228, 22, 40, 40, '775')
    k.oval(231, 25, 34, 34, '777')
    k.box(0, 56, 320, 200, '147')
    k.box(0, 56, 320, 1, '577')
    r = k.r
    for _ in range(80):
        y = 58 + r.randrange(26)
        k.box(r.randrange(310), y, 4 + r.randrange(12), 1, r.choice(('257', '036', '367')))
    for y in range(58, 84, 2):
        w = 34 - abs(y - 66)
        k.box(248 - w // 2 + (y * 5 % 7) - 3, y, w, 1, '775')
    # an island with palms
    k.oval(-34, 48, 110, 24, '763')
    k.oval(-34, 46, 96, 18, '775')
    for x, y, lean in ((18, 52, 6), (40, 54, -5)):
        for t in range(34):
            k.box(round(x + lean * (t / 34) ** 2 * 1.6), y - t, 3, 1, '420' if t % 4 else '631')
        tx, ty = round(x + lean * 1.6) + 1, y - 34
        for a in (-170, -140, -105, -70, -35, -5, 20, 160):
            for q in range(18):
                xx = tx + q * math.cos(math.radians(a))
                yy = ty + q * math.sin(math.radians(a)) + q * q * .035
                k.box(round(xx), round(yy), 3, 3 if q < 12 else 2, '020' if q % 3 == 0 else '141')
                k.box(round(xx), round(yy), 2, 1, '352')
    # the yacht
    k.poly([(92, 50), (226, 46), (212, 66), (108, 66)], '777')
    k.poly([(108, 66), (212, 66), (217, 60), (103, 60)], '556')
    k.poly([(104, 62), (215, 62), (212, 66), (108, 66)], '013')
    k.poly([(122, 50), (130, 38), (190, 38), (198, 48)], '777')
    k.poly([(138, 38), (144, 28), (174, 28), (180, 38)], '777')
    for x in range(132, 188, 9):
        k.box(x, 41, 6, 5, '024')
    for x in range(147, 172, 7):
        k.box(x, 31, 5, 4, '024')
    k.box(130, 38, 60, 1, '556')
    k.box(144, 28, 30, 1, '556')
    k.box(158, 12, 2, 16, '777')
    k.poly([(160, 12), (174, 15), (160, 19)], '760')
    for x in range(114, 210, 14):
        k.oval(x, 53, 4, 4, '024')
    k.line(96, 48, 122, 44, '777')
    k.box(90, 66, 132, 1, '777')
    k.box(84, 68, 40, 1, '777')
    k.box(196, 68, 40, 1, '777')
    plate(k, 204, '100', '775', '000')
    k.panel(84, '310', '775', '000', '013', 166)
    return k


SCENES = {'title': title, 'phone': phone, 'harry': harry, 'bankrupt': bankrupt, 'million': million}
