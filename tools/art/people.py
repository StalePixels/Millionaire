"""The people. Curved shapes with hard edges, and light from the left."""
from PIL import Image, ImageDraw

from kit import c


def curve(points, steps=8):
    """A closed smooth line through the points"""
    out, n = [], len(points)
    for i in range(n):
        p0, p1, p2, p3 = (points[(i + k) % n] for k in (-1, 0, 1, 2))
        for s in range(steps):
            t = s / steps
            out.append(tuple(round(.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3))
                             for a, b, d, e in zip(p0, p1, p2, p3)))
    return out


def shape(k, points, main, shades=(), outline=None, sharp=False):
    """A curved shape. shades: (points, colour, sharp), each cut to the inside of the shape"""
    line = points if sharp else curve(points)
    mask = Image.new('1', (k.w, k.h))
    ImageDraw.Draw(mask).polygon(line, fill=1, outline=1)
    inside = Image.new('RGB', (k.w, k.h), c(main))
    d = ImageDraw.Draw(inside)
    for s in shades:
        pts = s[0] if len(s) > 2 and s[2] else curve(s[0])
        d.polygon(pts, fill=c(s[1]), outline=c(s[1]))
    k.im.paste(inside, (0, 0), mask)
    if outline:
        k.d.line(line + [line[0]], fill=c(outline))


def stroke(k, points, s, w=1):
    """An open smooth line"""
    pts = [points[0]] + list(points) + [points[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1:i + 3]
        for q in range(8):
            t = q / 8
            out.append(tuple(round(.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3))
                             for a, b, d, e in zip(p0, p1, p2, p3)))
    out.append(points[-1])
    k.d.line(out, fill=c(s), width=w, joint='curve')


SKIN = {'l': '775', 'L': '764', 's': '753', 'd': '642', 'D': '531', 'X': '420'}


def fur(k, points, seed):
    """A collar of fur"""
    import random
    dice = random.Random(seed)
    shape(k, points, '321', outline='210')
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    m = Image.new('1', (k.w, k.h))
    ImageDraw.Draw(m).polygon(curve(points), fill=1)
    for n in range((max(xs) - min(xs)) * (max(ys) - min(ys)) // 5):
        x, y = dice.randrange(min(xs), max(xs)), dice.randrange(min(ys), max(ys))
        if m.getpixel((x, y)) and m.getpixel((min(x + 2, k.w - 1), min(y + 3, k.h - 1))):
            s = ('431', '542', '653', '210')[n & 3]
            k.line(x, y, x + 1, y + 2, s)


def harry(k):
    """Honest Harry, from the waist up, 120 wide, at the left edge"""
    # the coat
    shape(k, [(-6, 262), (0, 210), (3, 172), (14, 154), (34, 146), (56, 148), (78, 146), (97, 155), (106, 176), (108, 215), (112, 262)], '653', [
        ([(-10, 262), (-4, 170), (14, 152), (26, 150), (14, 176), (10, 220), (10, 262)], '764'),
        ([(70, 262), (78, 200), (88, 168), (92, 150), (120, 160), (118, 262)], '542'),
        ([(92, 262), (98, 205), (101, 174), (120, 170), (120, 262)], '431'),
    ], outline='210')
    stroke(k, [(22, 176), (24, 204), (20, 240)], '542', 2)      # the sleeve of the near arm
    stroke(k, [(25, 178), (27, 204), (23, 240)], '764')
    stroke(k, [(14, 186), (18, 194), (24, 196)], '542', 2)
    stroke(k, [(10, 210), (16, 216), (22, 214)], '542', 2)
    # shirt, tie and a waistcoat in checks
    shape(k, [(40, 140), (70, 140), (66, 180), (56, 214), (46, 180)], '677', [([(58, 138), (74, 138), (66, 190), (56, 216)], '456')], sharp=True)
    shape(k, [(38, 176), (54, 204), (72, 176), (74, 262), (38, 262)], '402', [([(58, 200), (74, 170), (80, 262), (60, 262)], '301', True)], sharp=True)
    for y in range(182, 256, 7):
        for x in range(36, 76, 7):
            if k.im.getpixel((x, y)) in (c('402'), c('301')):
                k.line(x - 2, y, x + 2, y, '740')
                k.line(x, y - 2, x, y + 2, '740')
    for y in (214, 228, 242):
        k.oval(53, y, 5, 5, '640')
        k.px(54, y + 1, '775')
    shape(k, [(50, 146), (60, 146), (59, 153), (63, 186), (56, 198), (49, 186), (52, 153)], '036', [([(56, 146), (64, 146), (64, 190), (57, 198)], '024', True)],
          outline='012', sharp=True)
    for y in range(158, 194, 7):
        k.line(51, y + 3, 60, y, '760', 2)
    shape(k, [(40, 138), (54, 148), (47, 158), (37, 146)], '777', sharp=True, outline='345')
    shape(k, [(71, 138), (57, 148), (64, 158), (74, 146)], '667', sharp=True, outline='345')
    # the lapels, with fur
    fur(k, [(36, 140), (24, 148), (20, 164), (30, 190), (50, 226), (46, 196), (39, 164)], 3)
    fur(k, [(74, 140), (88, 148), (92, 164), (82, 192), (60, 226), (64, 196), (72, 164)], 4)
    # the neck
    shape(k, [(44, 122), (68, 122), (70, 142), (56, 149), (42, 142)], '642', [([(40, 126), (72, 124), (70, 138), (56, 142), (44, 136)], '531'), ([(60, 124), (74, 124), (72, 146), (58, 150)], '420')], sharp=True)
    # ears
    shape(k, [(33, 98), (28, 97), (26, 103), (29, 112), (34, 114)], '753', [([(32, 101), (29, 102), (31, 110), (34, 110)], '531')], outline='420')
    shape(k, [(77, 97), (82, 96), (83, 103), (80, 112), (76, 113)], '642', [([(78, 101), (81, 101), (80, 109), (77, 109)], '420')], outline='310')
    # the head
    shape(k, [(36, 80), (33, 96), (34, 112), (38, 124), (46, 134), (56, 138), (66, 134), (73, 123), (77, 108), (77, 92), (74, 80)], '753', [
        ([(60, 78), (67, 96), (66, 114), (60, 126), (57, 140), (84, 138), (84, 78)], '642'),
        ([(72, 80), (73, 104), (70, 120), (60, 134), (58, 142), (86, 140), (86, 80)], '531'),
        ([(34, 94), (37, 90), (43, 104), (42, 116), (37, 112)], '764'),
        ([(36, 78), (76, 78), (77, 91), (66, 93), (56, 90), (44, 93), (34, 93)], '531'),     # the shadow of the hat
        ([(38, 118), (45, 120), (48, 129), (56, 131), (64, 128), (70, 116), (74, 118), (66, 142), (44, 140)], '542'),   # he did not shave
        ([(60, 128), (68, 120), (74, 114), (74, 126), (64, 142), (56, 142)], '431'),
        ([(50, 127), (56, 126), (62, 127), (60, 133), (56, 134), (52, 133)], '653'),
    ], outline='310')
    # hair at the sides
    shape(k, [(35, 80), (41, 82), (40, 92), (37, 102), (34, 98)], '222', [([(35, 82), (38, 82), (36, 96)], '445')], sharp=True)
    shape(k, [(72, 82), (77, 80), (77, 98), (74, 104), (71, 92)], '111', sharp=True)
    # the cheeks
    shape(k, [(38, 108), (44, 107), (47, 112), (42, 117), (38, 114)], '743', [([(39, 108), (43, 108), (43, 111), (39, 111)], '764')])
    shape(k, [(66, 108), (71, 107), (72, 112), (68, 116), (64, 112)], '632')
    # the eyes: sockets, whites, lids
    for x, y, s in ((41, 99, '642'), (60, 98, '531')):
        shape(k, [(x, y), (x + 6, y - 3), (x + 13, y), (x + 11, y + 6), (x + 3, y + 7)], s)
    for x, y in ((43, 100), (61, 99)):
        k.box(x + 1, y, 8, 1, '666')
        k.box(x, y + 1, 10, 3, '777')
        k.box(x + 2, y + 4, 6, 1, '667')
        k.box(x + 5, y, 4, 4, '253')
        k.box(x + 6, y + 1, 2, 3, '010')
        k.px(x + 6, y + 1, '777')
        k.line(x - 1, y + 1, x + 1, y - 1, '310')
        k.box(x + 1, y - 1, 8, 1, '310')
        k.px(x + 9, y, '310')
        k.px(x + 10, y + 1, '310')
        k.box(x + 1, y - 2, 8, 1, '753')
        k.line(x + 1, y + 6, x + 8, y + 6, '531')
    stroke(k, [(40, 97), (46, 93), (53, 96)], '111', 2)
    stroke(k, [(60, 93), (67, 89), (74, 93)], '111', 2)
    # the nose
    shape(k, [(55, 96), (58, 97), (60, 107), (63, 113), (60, 117), (54, 118), (49, 115), (50, 110), (54, 105)], '753', [
        ([(58, 98), (62, 108), (66, 114), (60, 119), (57, 112)], '531'),
        ([(49, 114), (56, 115), (63, 114), (60, 120), (50, 120)], '642'),
        ([(54, 98), (56, 98), (56, 108), (54, 108)], '764'),
        ([(52, 109), (56, 108), (57, 112), (53, 113)], '775'),
    ])
    k.box(51, 116, 2, 1, '310')
    k.box(58, 116, 3, 1, '310')
    # a thin moustache, a smile with a gold tooth
    shape(k, [(55, 119), (49, 119), (43, 123), (49, 122), (56, 121), (63, 121), (69, 121), (63, 118), (58, 119)], '111')
    shape(k, [(45, 124), (56, 124), (68, 121), (65, 127), (57, 130), (49, 128)], '300', [([(47, 124), (66, 122), (63, 126), (50, 126)], '777')], outline='310')
    k.box(58, 124, 3, 2, '760')
    for x in (50, 54, 62):
        k.px(x, 125, '556')
    stroke(k, [(50, 131), (57, 132), (63, 129)], '643')
    # the cigar, with its band
    k.line(66, 125, 88, 131, '310', 5)
    k.line(66, 124, 88, 130, '531', 3)
    k.line(66, 123, 88, 129, '642')
    k.line(72, 124, 73, 128, '760', 3)
    k.line(88, 128, 91, 134, '555', 4)
    k.line(88, 128, 90, 130, '777', 2)
    k.px(92, 131, '730')
    k.px(92, 133, '700')
    # the hat
    shape(k, [(33, 84), (33, 68), (38, 58), (47, 57), (54, 61), (62, 56), (72, 57), (78, 68), (79, 84)], '345', [
        ([(34, 86), (33, 70), (39, 57), (46, 57), (42, 68), (42, 86)], '567'),
        ([(66, 54), (84, 56), (84, 88), (68, 88), (70, 72)], '234'),
        ([(76, 60), (88, 60), (88, 88), (75, 88)], '123'),
        ([(48, 57), (54, 60), (61, 56), (58, 66), (55, 74), (52, 66)], '234'),
    ], outline='112')
    shape(k, [(33, 74), (56, 78), (79, 74), (80, 86), (56, 89), (32, 86)], '700', [([(68, 72), (84, 72), (84, 90), (69, 90)], '400', True), ([(33, 74), (40, 76), (40, 88), (32, 88)], '733', True)],
          sharp=True)
    shape(k, [(70, 76), (76, 70), (79, 76), (77, 84), (71, 84)], '500', outline='200')
    shape(k, [(12, 90), (30, 83), (56, 86), (82, 82), (100, 86), (94, 93), (76, 92), (56, 95), (34, 94)], '345', [
        ([(12, 89), (30, 83), (56, 86), (82, 82), (100, 86), (80, 87), (56, 90), (30, 88)], '567'),
        ([(30, 93), (56, 92), (80, 90), (96, 90), (80, 98), (34, 98)], '123'),
    ], outline='112')
    # the arm that holds the coat open, and what hangs in it
    shape(k, [(84, 170), (104, 152), (116, 152), (118, 180), (117, 238), (86, 250)], '501', [([(84, 170), (92, 164), (92, 250), (84, 252)], '300', True)], outline='200', sharp=True)
    for x, y in ((90, 164), (90, 206)):
        k.line(x, y, 116, y - 8, '702')
    shape(k, [(80, 168), (102, 150), (110, 146), (116, 152), (106, 157), (86, 174)], '764', [([(84, 172), (108, 154), (118, 152), (116, 160), (90, 178)], '542')], outline='210')
    shape(k, [(114, 152), (121, 160), (121, 238), (115, 244), (116, 190)], '653', [([(118, 152), (124, 160), (124, 246), (118, 246)], '431', True)], outline='210', sharp=True)
    # the hand
    shape(k, [(103, 146), (108, 141), (117, 141), (122, 146), (121, 155), (113, 158), (105, 154)], '753', [([(112, 150), (124, 146), (124, 160), (108, 160)], '642')], outline='310')
    for n in range(4):
        x = 107 + n * 4
        shape(k, [(x - 1, 149), (x + 1, 147), (x + 3, 149), (x + 3, 159), (x, 160)], '764' if n < 2 else '753', outline='420')
        k.px(x + 1, 158, '776')
    k.box(110, 152, 5, 2, '760')


HEAD = [
    '....hhhhhhhhhh......',
    '..hhHHHHHhhhhhhh....',
    '.hhHHHHHhhhhhhhhhh..',
    '.hHHHhhhhhhhhhhhhh..',
    'hhHhhLsssssssdhhhhh.',
    'hhhhLssssssssssdhhh.',
    'hhhLssssssssssssdhh.',
    'hhLsslsssssssssssdh.',
    'hhLkkkksssskkkksddh.',
    'hsLssdddsddddsssddhd',
    'ssLdkkkkssdkkkksddsd',
    'sdLwwbBwLsdwbBwdddDd',
    'sdLswbBsLsddbBssddDd',
    '.dLssssLlssDssssdDD.',
    '..LssssLlssDssssdD..',
    '..LrrssDssdDDsrrdD..',
    '..LrrrssDXXDsrrrdD..',
    '..LssssssssssssddD..',
    '...LssXmmmmmmXsdD...',
    '...LsssmwwwwmssdD...',
    '....LsssmmmmssdD....',
    '....LlssssssddDD....',
    '.....LsllsssdDD.....',
    '......LssssdDD......',
    '........dDDD........',
]


def head(k, x, y, hair='420', light='642', eye='036', lips='600', brow='310', rows=HEAD):
    colours = dict(SKIN, h=hair, H=light, k=brow, w='777', b=eye, B='001', m=lips, r='743')
    k.grid(x, y, rows, colours)


def shopkeeper(k, x, y):
    """From the chest up, 60 wide"""
    shape(k, [(x, y + 60), (x + 2, y + 42), (x + 12, y + 32), (x + 24, y + 28), (x + 38, y + 28), (x + 50, y + 32), (x + 58, y + 42), (x + 60, y + 60)], '356', [
        ([(x, y + 62), (x + 2, y + 40), (x + 14, y + 31), (x + 10, y + 46), (x + 10, y + 62)], '567'),
        ([(x + 44, y + 62), (x + 46, y + 44), (x + 48, y + 30), (x + 66, y + 36), (x + 64, y + 62)], '234'),
    ], outline='012')
    shape(k, [(x + 23, y + 28), (x + 39, y + 28), (x + 32, y + 52)], '777', [([(x + 32, y + 28), (x + 40, y + 28), (x + 32, y + 54)], '667', True)], sharp=True)
    shape(k, [(x + 25, y + 20), (x + 38, y + 20), (x + 38, y + 29), (x + 32, y + 34), (x + 25, y + 29)], '642', [([(x + 25, y + 22), (x + 40, y + 22), (x + 40, y + 34), (x + 30, y + 29)], '531', True)], sharp=True)
    shape(k, [(x + 29, y + 33), (x + 35, y + 33), (x + 34, y + 37), (x + 37, y + 50), (x + 32, y + 58), (x + 28, y + 50), (x + 30, y + 37)], '700', [([(x + 33, y + 33), (x + 38, y + 33), (x + 38, y + 58), (x + 32, y + 58)], '400', True)], sharp=True)
    for side in (((x + 23, y + 27), (x + 16, y + 34), (x + 24, y + 38), (x + 22, y + 44), (x + 32, y + 60)), ((x + 40, y + 27), (x + 47, y + 34), (x + 40, y + 38), (x + 42, y + 44), (x + 33, y + 60))):
        k.d.line(side, fill=c('012'), width=1)
    k.box(x + 43, y + 44, 9, 8, '245')                          # a pocket with pens
    k.box(x + 43, y + 44, 9, 1, '567')
    k.box(x + 45, y + 40, 1, 5, '700')
    k.box(x + 48, y + 40, 1, 5, '036')
    head(k, x + 22, y)
    for xx in (x + 25, x + 33):                                 # glasses
        k.frame(xx, y + 9, 7, 6, '001')
    k.box(x + 32, y + 11, 1, 1, '001')


LONG = ['....hhhhhhhhhh......', '..hhHHHHHHhhhhhh....', '.hhHHHHHHHhhhhhhhh..', 'hhHHHHHHhhhhhhhhhhh.'] + HEAD[4:]


def portrait(k, x, y):
    """A woman in a frame of 42x54, at x, y"""
    k.box(x, y, 42, 54, '356')
    k.rows(x, y, 42, '14:245 14:255 26:356')
    shape(k, [(x + 6, y + 16), (x + 12, y + 5), (x + 26, y + 4), (x + 34, y + 12), (x + 35, y + 32), (x + 32, y + 42), (x + 8, y + 42), (x + 5, y + 32)], '520', [
        ([(x + 6, y + 18), (x + 10, y + 8), (x + 15, y + 8), (x + 10, y + 24), (x + 11, y + 44), (x + 4, y + 42)], '741'),
        ([(x + 28, y + 6), (x + 40, y + 12), (x + 38, y + 44), (x + 29, y + 44)], '310')])
    shape(k, [(x, y + 54), (x + 3, y + 44), (x + 14, y + 38), (x + 27, y + 38), (x + 38, y + 44), (x + 42, y + 54)], '505', [
        ([(x, y + 54), (x + 3, y + 43), (x + 12, y + 40), (x + 8, y + 54)], '737'), ([(x + 30, y + 54), (x + 32, y + 40), (x + 44, y + 44), (x + 44, y + 56)], '303')], sharp=True)
    shape(k, [(x + 15, y + 30), (x + 26, y + 30), (x + 27, y + 40), (x + 20, y + 47), (x + 14, y + 40)], '642', [([(x + 14, y + 34), (x + 28, y + 32), (x + 24, y + 37), (x + 17, y + 38)], '531', True)], sharp=True)
    for n in range(7):
        k.oval(x + 13 + n * 2, y + 40 + (3 - abs(3 - n)), 3, 3, '777')
    head(k, x + 10, y + 8, '520', '741', '253', '702', '310', LONG)
    k.box(x, y + 54, 42, 1, '430')


def walker(k, x, ground, coat, light, legs, hair, step=0, bag=None, dress=False, skin=True):
    """Somebody in the street, 14 wide and 34 high"""
    y = ground - 34
    a, b = (-3, 3) if step else (-1, 1)
    if dress:
        shape(k, [(x + 3, y + 18), (x + 10, y + 18), (x + 13, y + 27), (x, y + 27)], coat, sharp=True)
        for q in (a, b):
            k.line(x + 6 + q // 2, y + 27, x + 6 + q, y + 32, '753', 2)
            k.box(x + 5 + q, y + 32, 4, 2, '200')
    else:
        for q, s in ((b, legs), (a, legs)):
            k.line(x + 6, y + 19, x + 6 + q, y + 31, s, 4)
            k.box(x + 4 + q, y + 32, 6, 2, '111')
    shape(k, [(x + 2, y + 9), (x + 7, y + 7), (x + 11, y + 9), (x + 12, y + 21), (x + 1, y + 21)], coat, [([(x + 1, y + 9), (x + 4, y + 8), (x + 4, y + 22), (x, y + 22)], light, True)], sharp=True)
    k.line(x + 8, y + 11, x + 9 - a, y + 20, light, 2)
    k.box(x + 8 - a, y + 20, 3, 2, '753')
    if bag:
        k.box(x + 5 - a, y + 23, 9, 7, bag)
        k.box(x + 5 - a, y + 23, 9, 1, '764')
        k.box(x + 8 - a, y + 22, 3, 1, '111')
    k.oval(x + 3, y - 1, 8, 9, '753')
    k.box(x + 9, y + 2, 1, 5, '642')
    k.box(x + 2, y - 2, 8, 3, hair)
    k.box(x + 2, y, 3, 5 if not dress else 9, hair)
    k.px(x + 8, y + 2, '012')
    k.px(x + 11, y + 3, '753')


def coder(k, x, y):
    """The player at the desk, from behind, 44 wide: y is the top of the hair"""
    shape(k, [(x, y + 60), (x + 2, y + 38), (x + 10, y + 28), (x + 22, y + 25), (x + 34, y + 28), (x + 42, y + 38), (x + 44, y + 60)], '700', [
        ([(x, y + 62), (x + 2, y + 36), (x + 12, y + 27), (x + 9, y + 44), (x + 10, y + 62)], '733'),
        ([(x + 32, y + 62), (x + 35, y + 44), (x + 34, y + 28), (x + 48, y + 36), (x + 48, y + 62)], '400')], outline='200')
    for q in (36, 42):
        stroke(k, [(x + 3, y + q + 6), (x + 22, y + q + 4), (x + 41, y + q + 6)], '777', 2)
    shape(k, [(x + 17, y + 18), (x + 27, y + 18), (x + 28, y + 27), (x + 22, y + 29), (x + 16, y + 27)], '642', [([(x + 23, y + 16), (x + 30, y + 16), (x + 30, y + 30), (x + 24, y + 30)], '531', True)], sharp=True)
    for xx, s in ((x + 8, '753'), (x + 32, '642')):
        k.oval(xx, y + 11, 5, 8, s)
    shape(k, [(x + 10, y + 14), (x + 11, y + 4), (x + 18, y - 1), (x + 27, y - 1), (x + 33, y + 5), (x + 34, y + 15), (x + 30, y + 22), (x + 22, y + 24), (x + 14, y + 22)], '421', [
        ([(x + 9, y + 14), (x + 11, y + 3), (x + 19, y - 2), (x + 17, y + 8), (x + 15, y + 20)], '632'),
        ([(x + 27, y - 2), (x + 38, y + 4), (x + 36, y + 24), (x + 26, y + 26), (x + 30, y + 12)], '210')], outline='100')
    stroke(k, [(x + 18, y + 3), (x + 16, y + 12), (x + 18, y + 20)], '532')
    stroke(k, [(x + 24, y + 2), (x + 24, y + 12), (x + 23, y + 21)], '310')


def ruined(k, x, ground):
    """A man who sits on a box with his head in his hands, 40 wide"""
    y = ground - 50
    k.box(x + 2, ground - 18, 30, 18, '642')
    k.box(x + 2, ground - 18, 30, 2, '764')
    k.box(x + 26, ground - 18, 6, 18, '431')
    k.box(x + 10, ground - 11, 12, 2, '431')
    shape(k, [(x + 6, y + 34), (x + 5, y + 22), (x + 10, y + 13), (x + 19, y + 11), (x + 27, y + 16), (x + 26, y + 34)], '345', [
        ([(x + 4, y + 34), (x + 4, y + 20), (x + 11, y + 12), (x + 11, y + 34)], '567'), ([(x + 20, y + 36), (x + 22, y + 22), (x + 32, y + 18), (x + 30, y + 36)], '123')], outline='011')
    k.line(x + 14, y + 33, x + 31, y + 31, '234', 7)            # the thighs, then the shins
    k.line(x + 14, y + 31, x + 31, y + 29, '345', 2)
    k.line(x + 31, y + 31, x + 32, y + 46, '234', 5)
    k.line(x + 29, y + 32, x + 30, y + 46, '345')
    k.box(x + 29, y + 46, 11, 4, '111')
    k.box(x + 29, y + 46, 8, 1, '333')
    k.line(x + 18, y + 18, x + 29, y + 28, '123', 5)            # the arm
    k.line(x + 18, y + 17, x + 28, y + 26, '456', 2)
    k.line(x + 30, y + 27, x + 29, y + 14, '123', 4)
    k.line(x + 29, y + 26, x + 28, y + 14, '456')
    k.oval(x + 18, y + 1, 13, 14, '753')                        # the head, bent down
    shape(k, [(x + 16, y + 8), (x + 17, y + 1), (x + 24, y - 2), (x + 31, y + 1), (x + 29, y + 5), (x + 23, y + 5), (x + 20, y + 11)], '210', [([(x + 17, y + 6), (x + 19, y), (x + 24, y - 1), (x + 21, y + 4)], '432')])
    k.oval(x + 26, y + 6, 7, 9, '764')
    for q in range(3):
        k.line(x + 27 + q * 2, y + 7, x + 27 + q * 2, y + 12, '642')


def colleague(k, x, y, coat, light, dark, woman):
    """Somebody in the office, 44 wide, seen to the chest"""
    if woman:
        shape(k, [(x + 6, y + 14), (x + 12, y + 1), (x + 28, y + 1), (x + 36, y + 12), (x + 37, y + 30), (x + 33, y + 38), (x + 9, y + 38), (x + 5, y + 30)], '740', [
            ([(x + 5, y + 16), (x + 10, y + 4), (x + 15, y + 4), (x + 11, y + 22), (x + 12, y + 40), (x + 3, y + 40)], '763'),
            ([(x + 29, y + 2), (x + 42, y + 10), (x + 40, y + 40), (x + 30, y + 40)], '520')])
    shape(k, [(x - 2, y + 64), (x, y + 40), (x + 10, y + 31), (x + 21, y + 28), (x + 32, y + 31), (x + 42, y + 40), (x + 44, y + 64)], coat, [
        ([(x - 2, y + 66), (x, y + 38), (x + 11, y + 30), (x + 8, y + 46), (x + 8, y + 66)], light),
        ([(x + 32, y + 66), (x + 34, y + 44), (x + 33, y + 30), (x + 50, y + 38), (x + 48, y + 66)], dark)], outline='112')
    shape(k, [(x + 15, y + 22), (x + 27, y + 22), (x + 28, y + 30), (x + 21, y + 38), (x + 14, y + 30)], '642', [([(x + 14, y + 25), (x + 30, y + 24), (x + 26, y + 30), (x + 17, y + 30)], '531', True)], sharp=True)
    if not woman:
        k.poly([(x + 13, y + 28), (x + 21, y + 38), (x + 16, y + 42)], '777')
        k.poly([(x + 29, y + 28), (x + 21, y + 38), (x + 26, y + 42)], '667')
        k.poly([(x + 19, y + 37), (x + 23, y + 37), (x + 24, y + 60), (x + 18, y + 60)], '740')
    head(k, x + 11, y + 1, *(('740', '763', '253', '702', '520', LONG) if woman else ('210', '432', '420', '521', '100')))


def newsboy(k, x, y):
    """In the brown ink of the paper, 70 wide and 78 high: a boy who shouts, with a paper up"""
    a, b, d, e, f = '210', '431', '542', '653', '764'
    # the legs and the bag
    shape(k, [(x + 24, y + 58), (x + 46, y + 58), (x + 47, y + 78), (x + 37, y + 78), (x + 35, y + 66), (x + 33, y + 78), (x + 23, y + 78)], b, [([(x + 38, y + 58), (x + 50, y + 58), (x + 50, y + 80), (x + 40, y + 80)], a, True)], outline=a, sharp=True)
    # the jacket
    shape(k, [(x + 22, y + 62), (x + 21, y + 44), (x + 26, y + 35), (x + 35, y + 32), (x + 44, y + 35), (x + 50, y + 46), (x + 49, y + 62)], d, [
        ([(x + 20, y + 64), (x + 20, y + 42), (x + 28, y + 34), (x + 28, y + 64)], e), ([(x + 42, y + 64), (x + 43, y + 36), (x + 56, y + 44), (x + 54, y + 64)], b)], outline=a)
    for q in range(4):
        k.box(x + 34, y + 42 + q * 5, 2, 2, a)
    k.poly([(x + 28, y + 33), (x + 35, y + 41), (x + 42, y + 33), (x + 35, y + 36)], '777')
    k.line(x + 26, y + 36, x + 46, y + 58, a, 2)
    # papers under one arm
    for q in range(4):
        k.poly([(x + 42, y + 48 + q * 3), (x + 66, y + 44 + q * 3), (x + 68, y + 47 + q * 3), (x + 44, y + 51 + q * 3)], '777')
        k.line(x + 44, y + 51 + q * 3, x + 68, y + 47 + q * 3, b)
    shape(k, [(x + 46, y + 38), (x + 53, y + 44), (x + 56, y + 58), (x + 50, y + 60), (x + 46, y + 50)], d, [([(x + 51, y + 40), (x + 60, y + 48), (x + 58, y + 62), (x + 53, y + 60)], b)], outline=a)
    # the arm that is up, and the paper
    shape(k, [(x + 22, y + 38), (x + 14, y + 28), (x + 13, y + 14), (x + 19, y + 13), (x + 21, y + 25), (x + 29, y + 36)], d, [([(x + 12, y + 30), (x + 13, y + 14), (x + 16, y + 13), (x + 17, y + 28), (x + 23, y + 38)], e)], outline=a)
    shape(k, [(x - 2, y - 8), (x + 26, y - 13), (x + 29, y + 9), (x + 1, y + 14)], '777', [([(x + 13, y - 11), (x + 30, y - 14), (x + 32, y + 10), (x + 16, y + 12)], '665', True)], outline=a, sharp=True)
    k.line(x + 1, y - 4, x + 24, y - 8, a, 3)
    for q in range(5):
        k.line(x + 2, y + 1 + q * 2, x + 11, y - 1 + q * 2, d)
        k.line(x + 16, y - 2 + q * 2, x + 25, y - 4 + q * 2, d)
    shape(k, [(x + 12, y + 10), (x + 19, y + 9), (x + 20, y + 15), (x + 13, y + 16)], f, outline=a)
    # the head: a wide open mouth, freckles, a flat cap
    shape(k, [(x + 26, y + 14), (x + 25, y + 24), (x + 29, y + 32), (x + 36, y + 35), (x + 43, y + 31), (x + 46, y + 23), (x + 45, y + 13)], f, [([(x + 40, y + 12), (x + 41, y + 26), (x + 36, y + 37), (x + 50, y + 34), (x + 50, y + 10)], e)], outline=a)
    k.oval(x + 44, y + 18, 5, 7, e)
    k.d.ellipse((x + 44, y + 18, x + 48, y + 24), outline=c(a))
    for xx in (x + 29, x + 37):
        k.box(xx, y + 18, 4, 3, '777')
        k.box(xx + 1, y + 18, 2, 3, a)
        k.line(xx - 1, y + 16, xx + 4, y + 15, a)
    k.box(x + 33, y + 20, 2, 3, d)
    k.oval(x + 30, y + 25, 10, 8, a)
    k.box(x + 32, y + 25, 6, 2, '777')
    k.box(x + 33, y + 30, 4, 2, d)
    for q, w in ((28, 23), (30, 22), (40, 22), (42, 23)):
        k.px(x + q, y + w, d)
    shape(k, [(x + 21, y + 13), (x + 24, y + 4), (x + 35, y + 1), (x + 47, y + 5), (x + 49, y + 13), (x + 36, y + 11)], d, [([(x + 21, y + 13), (x + 25, y + 4), (x + 34, y + 2), (x + 29, y + 11)], e), ([(x + 42, y + 2), (x + 54, y + 6), (x + 52, y + 16), (x + 43, y + 12)], b)], outline=a)
    shape(k, [(x + 19, y + 14), (x + 30, y + 10), (x + 42, y + 12), (x + 32, y + 15), (x + 22, y + 17)], b, outline=a)
