"""The five homes of the company, one for each size of it."""
from kit import Canvas


def road(k, y=214, pavement='556', kerb='667', tar='223', light='334', dark='112', line='776'):
    k.box(0, y - 10, 320, 7, pavement)
    for x in range(-6, 320, 22):
        k.box(x, y - 10, 1, 7, kerb)
    k.box(0, y - 10, 320, 1, kerb)
    k.box(0, y - 3, 320, 2, '777')
    k.box(0, y - 1, 320, 2, '334')
    k.box(0, y + 1, 320, 256 - y - 1, tar)
    r = k.r
    for _ in range(170):
        k.box(r.randrange(318), y + 3 + r.randrange(38), 1 + r.randrange(3), 1, light if r.random() < .5 else dark)
    for x in range(-10, 320, 44):
        k.box(x, y + 24, 24, 2, line)
        k.box(x, y + 26, 24, 1, dark)


def caption(k, x, y, w, main='013', light='256', dark='001'):
    k.plate(x, y, w, 28, main, light, dark)
    for xx in (x + 6, x + w - 8):
        k.box(xx, y + 13, 2, 2, '777')


def sash(k, x, y, w, h, glass='123', shine='346', frame='777', sill='665', curtain=None, bars=True):
    """A window with a stone lintel and a sill"""
    k.box(x - 2, y - 4, w + 4, 4, sill)
    k.box(x - 2, y - 1, w + 4, 1, '443')
    k.box(x - 1, y, w + 2, h, frame)
    k.box(x + 1, y + 1, w - 2, h - 2, glass)
    if curtain:
        k.box(x + 1, y + 1, 3, h - 2, curtain)
        k.box(x + w - 4, y + 1, 3, h - 2, curtain)
        k.box(x + 1, y + 1, w - 2, 2, curtain)
    for n in range(4):
        k.px(x + w // 2 + 3 - n, y + 3 + n, shine)
        k.px(x + w // 2 + 4 - n, y + 3 + n, shine)
    if bars:
        k.box(x + 1, y + h // 2, w - 2, 1, frame)
        k.box(x + w // 2, y + 1, 1, h - 2, frame)
    k.box(x - 3, y + h, w + 6, 2, '776')
    k.box(x - 3, y + h + 2, w + 6, 1, '221')


def door(k, x, y, w, h, main, light, dark, step=True):
    k.box(x - 3, y - 8, w + 6, h + 8, '665')
    k.box(x - 3, y - 8, 1, h + 8, '777')
    k.box(x + w + 2, y - 8, 1, h + 8, '443')
    k.box(x - 1, y - 6, w + 2, 5, '012')
    k.box(x - 1, y - 6, w + 2, 1, '777')
    k.box(x + w // 2, y - 6, 1, 5, '777')
    k.box(x, y, w, h, main)
    k.box(x, y, 1, h, light)
    k.box(x + w - 1, y, 1, h, dark)
    for yy, hh in ((y + 3, h // 2 - 6), (y + h // 2 + 3, h // 2 - 6)):
        for xx in (x + 3, x + w // 2 + 1):
            ww = w // 2 - 4
            k.box(xx, yy, ww, hh, dark)
            k.box(xx + 1, yy + 1, ww - 1, hh - 1, light)
            k.box(xx + 1, yy + 1, ww - 2, hh - 2, main)
    k.box(x + w // 2 - 2, y + h // 2 - 1, 5, 2, '763')
    if step:
        k.box(x - 4, y + h, w + 8, 3, '776')
        k.box(x - 4, y + h + 3, w + 8, 2, '443')


def terrace():
    k = Canvas(fill='456')
    k.rows(0, 0, 320, '14:234 14:345 14:346 14:456 14:457 30:567 160:667')
    # a town behind: mills and roofs
    for x, w, h in ((0, 34, 24), (52, 20, 34), (96, 30, 20), (150, 26, 30), (206, 34, 22), (262, 40, 32)):
        k.box(x, 98 - h, w, h + 10, '445')
        k.poly([(x - 3, 98 - h), (x + w // 2, 88 - h), (x + w + 3, 98 - h)], '334')
    for x, y in ((40, 34), (138, 24), (250, 30)):
        k.box(x, y, 7, 80, '434')
        k.box(x, y, 2, 80, '545')
        k.box(x - 1, y, 9, 3, '323')
    for ox, oy, r in ((46, 30, 5), (54, 25, 7), (65, 20, 9), (145, 20, 5), (153, 15, 7), (164, 11, 8), (257, 26, 5), (265, 21, 7), (276, 17, 9)):
        k.oval(ox - r, oy - r, 2 * r, 2 * r, '556')
        k.oval(ox - r, oy - r, 2 * r - 2, 2 * r - 3, '667')
    top, base = 92, 204
    k.tiles([(0, 68), (320, 68), (320, top), (0, top)], '445', '334', '223', 8, 4)
    k.box(0, 66, 320, 2, '556')
    k.bricks(0, top + 3, 320, base - top - 3, '520', '321', ('410', '531', '420'))
    k.box(0, top, 320, 3, '211')
    k.box(0, top, 320, 1, '655')
    k.box(0, 146, 320, 3, '643')
    k.box(0, 149, 320, 1, '310')
    k.box(0, base - 6, 320, 6, '433')
    k.box(0, base - 6, 320, 1, '554')
    doors = (('125', '247', '013'), ('151', '372', '030'), ('640', '762', '420'), ('504', '727', '302'), ('610', '743', '400'))
    curtains = ('663', '466', '744', '757', '565')
    for n in range(5):
        x = n * 66 - 4
        k.box(x + 62, top + 3, 2, base - top - 3, '333')        # a pipe
        k.box(x + 62, top + 3, 1, base - top - 3, '555')
        cx = x + 50                                             # a chimney
        k.bricks(cx, 46, 22, 24, '520', '321', ('410', '531'), 6, 4)
        k.box(cx - 2, 44, 26, 3, '433')
        k.box(cx - 2, 44, 26, 1, '655')
        for p in (3, 10, 16):
            k.box(cx + p, 36, 5, 8, '631')
            k.box(cx + p, 36, 1, 8, '753')
            k.box(cx + p - 1, 36, 7, 2, '420')
        sash(k, x + 10, 108, 17, 26, curtain=curtains[n])
        sash(k, x + 38, 108, 17, 26, curtain=curtains[n])
        sash(k, x + 8, 162, 22, 30, curtain=curtains[(n + 2) % 5])
        door(k, x + 40, 162, 15, 40, *doors[n])
    # a computer in the window of number 24
    k.box(77, 176, 13, 10, '222')
    k.box(78, 177, 11, 7, '357')
    k.box(79, 178, 6, 1, '777')
    k.box(79, 180, 8, 1, '777')
    k.box(76, 186, 15, 3, '111')
    road(k, 214, '443', '554', '222', '333', '111')
    for y in range(217, 256, 6):                                # cobbles
        for x in range(-4 if y % 12 < 6 else 0, 320, 9):
            k.round(x, y, 8, 5, '334', 1)
            k.box(x + 1, y, 6, 1, '445')
    lamp(k, 20, 210, 74)
    caption(k, 92, 8, 136)
    return k


def lamp(k, x, ground, h, glow='775'):
    k.box(x - 1, ground - h, 3, h, '122')
    k.box(x - 1, ground - h, 1, h, '344')
    k.box(x - 3, ground - 6, 7, 6, '122')
    k.box(x - 4, ground - h + 6, 9, 1, '122')
    k.poly([(x - 5, ground - h - 12), (x + 5, ground - h - 12), (x + 3, ground - h), (x - 3, ground - h)], '122')
    k.poly([(x - 3, ground - h - 11), (x + 3, ground - h - 11), (x + 2, ground - h - 1), (x - 2, ground - h - 1)], glow)
    k.poly([(x - 6, ground - h - 12), (x, ground - h - 18), (x + 6, ground - h - 12)], '122')


def avenue():
    k = Canvas(fill='357')
    k.rows(0, 0, 320, '20:247 20:257 20:357 20:367 24:467 24:567 160:677')
    k.hill([(0, 104), (70, 92), (150, 108), (230, 90), (320, 104)], '354', '465')
    k.hill([(0, 122), (90, 112), (180, 124), (320, 110)], '243', '354')
    for n, x in enumerate((8, 176)):
        semi(k, x, n)
    k.tree(166, 206, 96, 25, '020 130 240 351 462', seed=4)
    k.tree(0, 206, 118, 26, '020 130 240 351 462', seed=8)
    k.tree(318, 206, 88, 22, '020 130 240 351 462', seed=11)
    k.grass(0, 196, 320, 10, '241', '352', '130')
    for x in (70, 236):                                         # paths
        k.poly([(x, 196), (x + 18, 196), (x + 22, 206), (x - 4, 206)], '665')
    for x, w in ((0, 64), (94, 136), (262, 58)):
        k.hedge(x, 188, w, 16, '020 130 241 352', x + 2)
    for x in (64, 91, 230, 259):
        k.box(x, 184, 5, 21, '655')
        k.box(x, 184, 1, 21, '777')
        k.box(x + 4, 184, 1, 21, '433')
        k.box(x - 1, 182, 7, 3, '776')
    r = k.r
    for x in list(range(4, 60, 7)) + list(range(100, 226, 7)) + list(range(268, 316, 7)):
        k.box(x + r.randrange(4), 189 + r.randrange(8), 2, 2, r.choice(('703', '760', '777', '735')))
    road(k)
    caption(k, 88, 8, 144)
    return k


def bay(k, x, y, w, h, curtain):
    k.box(x - 2, y - 3, w + 4, 3, '765')
    k.box(x - 1, y, w + 2, h, '777')
    third = w // 4
    for xx, ww, g in ((x, third - 1, '012'), (x + third, w - 2 * third - 1, '124'), (x + w - third, third, '236')):
        k.box(xx, y + 1, ww, h - 2, g)
        k.box(xx, y + 7, ww, 1, '777')
    k.box(x + third + (w - 2 * third) // 2 - 1, y + 1, 1, h - 2, '777')
    k.box(x, y + 1, 2, h - 2, curtain)
    k.box(x + w - 2, y + 1, 2, h - 2, curtain)
    k.box(x + third, y + 1, 2, h - 2, curtain)
    k.box(x + w - third - 3, y + 1, 2, h - 2, curtain)
    for n in range(5):
        k.px(x + third + 8 - n, y + 9 + n, '467')
    k.box(x - 2, y + h, w + 4, 2, '776')
    k.box(x - 2, y + h + 2, w + 4, 1, '332')


def semi(k, x, n):
    """A pair of semi-detached houses, 136 wide"""
    wall, shade = ('776', '665') if n else ('765', '654')
    k.tiles([(x - 5, 112), (x + 22, 70), (x + 114, 70), (x + 141, 112)], '742', '620', '410', 7, 4)
    k.box(x + 22, 68, 92, 3, '731')
    k.box(x + 22, 68, 92, 1, '753')
    k.bricks(x + 58, 52, 20, 22, '620', '431', ('510', '731'), 6, 4)
    k.box(x + 56, 50, 24, 3, '655')
    for p in (3, 9, 15):
        k.box(x + 57 + p, 44, 4, 6, '741')
        k.box(x + 57 + p, 44, 1, 6, '763')
    k.box(x, 112, 136, 88, wall)
    k.box(x, 110, 136, 3, '777')
    k.box(x, 113, 136, 2, shade)
    k.box(x + 134, 113, 2, 87, shade)
    k.bricks(x, 168, 136, 32, '620', '431', ('510', '731', '610'))
    for side in (0, 1):
        ox = x + 4 if not side else x + 92
        cur = ('744', '466', '663', '757')[n * 2 + side]
        # the gable over the bay
        gx = ox - 2
        k.poly([(gx - 3, 104), (gx + 22, 80), (gx + 47, 104)], '777')
        k.poly([(gx + 2, 104), (gx + 22, 85), (gx + 42, 104)], '320')
        for p in range(6, 40, 6):
            t = 104 - min(p, 44 - p) * 19 // 22
            k.box(gx + p, max(86, t), 3, 104 - max(86, t), wall)
        k.box(gx + 1, 104, 42, 9, wall)
        bay(k, ox, 118, 40, 24, cur)
        k.box(ox - 2, 146, 44, 12, '731')
        for yy in range(146, 158, 3):
            k.box(ox - 2, yy, 44, 1, '510')
        bay(k, ox, 162, 40, 26, cur)
        dx = x + 50 if not side else x + 72
        k.box(dx, 124, 13, 18, '777')
        k.box(dx + 1, 125, 11, 16, '125')
        k.box(dx + 1, 132, 11, 1, '777')
        k.box(dx - 1, 142, 15, 2, '776')
        k.poly([(dx - 4, 160), (dx + 6, 153), (dx + 17, 160)], '731')
        k.box(dx - 4, 160, 21, 2, '777')
        a, b, d = (('036', '257', '013'), ('151', '373', '030'), ('602', '735', '401'), ('650', '772', '430'))[n * 2 + side]
        k.box(dx, 163, 13, 37, '777')
        k.box(dx + 1, 164, 11, 36, a)
        k.box(dx + 1, 164, 1, 36, b)
        k.box(dx + 11, 164, 1, 36, d)
        k.oval(dx + 3, 167, 7, 7, '775')
        k.box(dx + 6, 167, 1, 7, '640')
        k.box(dx + 3, 170, 7, 1, '640')
        k.box(dx + 9, 182, 2, 2, '774')


def manor():
    k = Canvas(fill='467')
    k.rows(0, 0, 320, '18:137 18:147 18:257 18:367 18:477 20:577 160:677')
    k.hill([(0, 112), (80, 96), (190, 116), (320, 94)], '255', '366')
    k.hill([(0, 130), (110, 120), (210, 132), (320, 118)], '143', '254')
    for x, h, r, s in ((14, 116, 24, 2), (300, 126, 27, 6), (270, 92, 20, 9), (46, 82, 18, 12)):
        k.tree(x, 196, h, r, '020 120 230 341 452', seed=s)
    s, sl, sd = '653', '775', '431'
    # the wings
    for x in (62, 208):
        k.tiles([(x - 4, 100), (x + 10, 78), (x + 40, 78), (x + 54, 100)], '456', '334', '223', 6, 4)
        k.box(x, 100, 50, 96, s)
    k.box(108, 92, 104, 104, s)
    k.tiles([(100, 92), (118, 66), (202, 66), (220, 92)], '456', '334', '223', 6, 4)
    for x in (112, 194):
        k.bricks(x, 42, 14, 30, '542', '321', ('431', '653'), 6, 4)
        k.box(x - 2, 40, 18, 3, sl)
        for p in (1, 6, 11):
            k.box(x + p - 1, 32, 4, 8, '631')
            k.box(x + p - 1, 32, 1, 8, '753')
    # stone: courses, and light corner stones
    r = k.r
    for x0, x1, y0 in ((62, 112, 100), (112, 208, 92), (208, 258, 100)):
        for y in range(y0 + 6, 196, 6):
            for _ in range(4):
                xx = x0 + r.randrange(max(1, x1 - x0 - 9))
                k.box(xx, y, 5 + r.randrange(5), 1, '542')
                k.box(xx + 2, y + 2, 5, 1, '764')
    for x in (62, 106, 208, 252):
        for n, y in enumerate(range(100, 194, 6)):
            w = 7 if n & 1 else 5
            k.box(x if x in (62, 208) else x + 6 - w, y, w, 5, sl)
            k.box(x if x in (62, 208) else x + 6 - w, y + 4, w, 1, sd)
    # gables
    for x in (62, 208):
        k.poly([(x + 5, 100), (x + 25, 74), (x + 45, 100)], sd)
        k.poly([(x + 7, 101), (x + 25, 77), (x + 43, 101)], s)
        k.line(x + 5, 100, x + 25, 74, sl, 2)
        k.line(x + 25, 74, x + 45, 100, sl, 2)
        k.oval(x + 20, 84, 11, 11, sl)
        k.oval(x + 22, 86, 7, 7, '012')
        k.box(x + 25, 86, 1, 7, sl)
        k.box(x + 22, 89, 7, 1, sl)
        mullion(k, x + 11, 108, 28, 26)
        mullion(k, x + 9, 150, 32, 32)
    for x in (118, 178):
        mullion(k, x, 102, 24, 26)
        mullion(k, x, 148, 24, 32)
    mullion(k, 149, 102, 22, 26)
    # the porch
    k.box(144, 140, 32, 56, sl)
    k.box(144, 140, 2, 56, '777')
    k.box(174, 140, 2, 56, sd)
    k.poly([(140, 141), (160, 128), (180, 141)], sl)
    k.poly([(146, 139), (160, 131), (174, 139)], s)
    k.box(140, 141, 40, 2, sd)
    k.oval(149, 146, 22, 22, '210')
    k.box(149, 157, 22, 39, '210')
    k.oval(151, 148, 18, 18, '531')
    k.box(151, 157, 18, 39, '531')
    for x in (155, 160, 165):
        k.box(x, 149, 1, 47, '310')
    k.box(166, 172, 2, 2, '774')
    k.box(140, 196, 40, 3, '776')
    k.box(136, 199, 48, 3, '554')
    # ivy on the left wing
    k.leaves(70, 178, 10, '120 230 341', 5)
    k.leaves(66, 160, 7, '120 230 341', 6)
    k.leaves(66, 146, 5, '120 230 341', 7)
    k.leaves(250, 180, 9, '120 230 341', 15)
    k.leaves(255, 166, 6, '120 230 341', 16)
    k.grass(0, 196, 320, 60, '251', '362', '140')
    k.box(136, 199, 48, 3, '554')
    k.box(140, 196, 40, 3, '776')
    # the drive
    k.poly([(140, 202), (180, 202), (236, 256), (84, 256)], '653')
    for _ in range(150):
        y = 203 + r.randrange(52)
        half = 20 + (y - 202) * 56 // 54
        k.box(160 - half + r.randrange(2 * half - 2), y, 2, 1, r.choice(('764', '542', '775')))
    k.line(140, 202, 84, 256, '140', 2)
    k.line(180, 202, 236, 256, '140', 2)
    for x, y, q in ((110, 208, 7), (210, 208, 7), (92, 224, 9), (228, 224, 9)):
        k.box(x - 4, y + q - 2, 9, 7, '644')
        k.box(x - 4, y + q - 2, 2, 7, '766')
        k.box(x - 5, y + q - 3, 11, 2, '776')
        k.leaves(x, y, q, '020 130 241 352', x)
    for x0, x1 in ((4, 76), (244, 316)):                        # flower beds
        k.hedge(x0, 226, x1 - x0, 12, '020 130 241 352', x0)
        for x in range(x0 + 2, x1 - 2, 5):
            k.box(x + r.randrange(3), 225 + r.randrange(6), 2, 2, r.choice(('704', '770', '777', '736', '740')))
    caption(k, 68, 6, 184)
    return k


def mullion(k, x, y, w, h):
    k.box(x - 2, y - 2, w + 4, h + 4, '775')
    k.box(x - 2, y + h + 1, w + 4, 1, '431')
    k.box(x, y, w, h, '012')
    for xx in range(x, x + w, 4):
        for yy in range(y, y + h, 5):
            k.box(xx, yy, 3, 4, '135' if (xx + yy) % 3 else '247')
    k.box(x + w // 2 - 1, y, 2, h, '775')
    k.box(x, y + h // 3, w, 2, '775')


def offices():
    k = Canvas(fill='357')
    k.rows(0, 0, 320, '20:036 20:047 20:157 20:267 20:377 24:477 160:577')
    for x, w, h in ((0, 26, 60), (30, 18, 84), (52, 30, 50), (228, 22, 70), (254, 34, 54), (292, 28, 88)):
        k.box(x, 200 - h - 40, w, h + 50, '367')
        for y in range(204 - h - 40, 200, 6):
            k.box(x + 2, y, w - 4, 2, '256')
    tower(k, 18, 74, 84, 130, '135', '246', '467', 7, 9)
    k.box(24, 176, 72, 28, '012')
    for x in range(26, 94, 14):
        k.box(x, 178, 12, 26, '146')
        k.poly([(x + 3, 203), (x + 11, 182), (x + 11, 203)], '256')
    k.box(20, 172, 80, 4, '776')
    tower(k, 112, 44, 92, 160, '024', '136', '357', 8, 10)
    # the low block
    k.box(214, 132, 106, 72, '665')
    k.box(214, 132, 106, 3, '777')
    k.box(214, 135, 106, 2, '443')
    for y in (142, 160, 178):
        k.box(218, y, 102, 11, '023')
        for x in range(218, 320, 13):
            k.box(x, y, 11, 11, '145')
            k.box(x, y, 11, 3, '367')
            k.poly([(x + 6, y + 10), (x + 10, y + 3), (x + 10, y + 10)], '256')
    # the door of the tower
    k.box(134, 172, 48, 32, '012')
    k.box(136, 174, 44, 30, '467')
    for x in (136, 147, 158, 169):
        k.box(x, 174, 10, 30, '135')
        k.box(x, 174, 10, 8, '246')
        k.poly([(x + 3, 203), (x + 9, 184), (x + 9, 203)], '246')
    k.box(126, 166, 64, 7, '776')
    k.box(126, 166, 64, 1, '777')
    k.box(126, 172, 64, 1, '332')
    for x in (130, 184):
        k.box(x, 173, 3, 31, '665')
        k.box(x, 173, 1, 31, '777')
    k.grass(0, 198, 126, 6, '251', '362', '140')
    k.grass(192, 198, 128, 6, '251', '362', '140')
    for x in (12, 108, 206, 246, 286):
        k.tree(x, 204, 34, 10, '020 130 241 462', seed=x)
    flag(k, 60, 74)
    road(k)
    caption(k, 68, 6, 184)
    return k


def flag(k, x, y):
    k.box(x, y - 26, 1, 26, '777')
    k.poly([(x + 1, y - 26), (x + 17, y - 23), (x + 17, y - 14), (x + 1, y - 16)], '760')
    k.poly([(x + 1, y - 22), (x + 17, y - 19), (x + 17, y - 17), (x + 1, y - 19)], '036')


def tower(k, x, y, w, h, dark, mid, light, cols, rows):
    k.box(x, y, w, h, '556')
    k.box(x, y, 3, h, '777')
    k.box(x + w - 4, y, 4, h, '334')
    k.box(x - 1, y - 4, w + 2, 5, '667')
    k.box(x - 1, y - 4, w + 2, 1, '777')
    k.box(x + w // 2 - 12, y - 12, 24, 8, '445')
    k.box(x + w // 2 - 12, y - 12, 24, 1, '667')
    cw, rh = (w - 8) // cols, (h - 34) // rows
    for r in range(rows):
        for q in range(cols):
            xx, yy = x + 5 + q * cw, y + 5 + r * rh
            # the sky in the glass: a slope of light across the whole front
            t = (q * 2 + r) % 9
            s = light if t in (2, 3) else mid if t in (1, 4, 5) else dark
            k.box(xx, yy, cw - 2, rh - 3, s)
            k.box(xx, yy, cw - 2, 1, light if s != light else '677')


def park():
    k = Canvas(fill='467')
    k.rows(0, 0, 320, '16:026 16:037 16:147 16:257 16:367 24:477 160:677')
    k.hill([(0, 104), (60, 82), (130, 106), (210, 78), (320, 100)], '256', '467')
    k.hill([(0, 124), (100, 110), (200, 126), (320, 108)], '144', '255')
    k.tree(16, 172, 88, 24, '010 120 231 342 463', seed=3)
    k.tree(304, 172, 100, 26, '010 120 231 342 463', seed=5)
    # the old hall
    k.tiles([(34, 104), (56, 72), (118, 72), (140, 104)], '743', '621', '410', 7, 4)
    k.box(56, 70, 62, 3, '753')
    k.bricks(66, 54, 14, 22, '620', '431', ('510',), 6, 4)
    k.box(64, 52, 18, 3, '776')
    k.box(38, 104, 98, 68, '775')
    k.box(38, 104, 98, 3, '664')
    k.box(38, 104, 2, 68, '777')
    k.box(133, 104, 3, 68, '553')
    for x in (47, 70, 93, 116):
        sash(k, x, 114, 13, 18, curtain='466')
    for x in (47, 70, 116):
        sash(k, x, 144, 13, 20, curtain='744')
    door(k, 92, 144, 15, 28, '036', '257', '013', False)
    k.poly([(84, 136), (99, 128), (115, 136)], '776')
    # the new glass wing
    k.box(142, 92, 142, 80, '556')
    k.box(138, 88, 150, 5, '777')
    k.box(138, 92, 150, 2, '334')
    for y in range(97, 168, 18):
        for n, x in enumerate(range(146, 280, 17)):
            t = (n * 2 + y // 18) % 7
            s = '677' if t == 2 else '467' if t in (1, 3) else '246' if t in (0, 4) else '135'
            k.box(x, y, 15, 15, s)
            k.box(x, y, 15, 1, '777')
            k.box(x, y + 14, 15, 1, '024')
    k.box(198, 151, 32, 21, '777')
    for x in (200, 215):
        k.box(x, 153, 13, 19, '024')
        k.poly([(x + 3, 171), (x + 11, 154), (x + 11, 171)], '246')
    k.oval(228, 60, 40, 9, '556')                               # a dish on the roof
    k.poly([(226, 60), (262, 46), (268, 58), (246, 76)], '777')
    k.poly([(232, 61), (260, 50), (264, 58), (246, 71)], '667')
    k.box(246, 74, 4, 14, '445')
    k.line(247, 61, 236, 50, '334')
    flag(k, 180, 88)
    k.grass(0, 172, 320, 84, '251', '362', '140')
    k.poly([(196, 172), (232, 172), (262, 214), (150, 214)], '665')
    for x in range(8):
        k.line(196 - x * 5, 172 + x * 6, 232 + x * 4, 172 + x * 6, '776')
    k.oval(18, 180, 116, 22, '143')                             # a pond, with a fountain
    k.oval(20, 181, 112, 19, '036')
    k.oval(28, 183, 92, 13, '147')
    for x, y, w in ((36, 188, 14), (90, 186, 18), (58, 194, 26)):
        k.box(x, y, w, 1, '477')
    for q in range(3):
        for side in (-1, 1):
            for t in range(24):
                x = 75 + side * t * (q + 2) // 4
                y = 186 - (q * 4 + 14) * (1 - ((t - 12) / 12) ** 2)
                k.box(x, round(y), 1, 2, '777' if t % 3 else '577')
    k.box(72, 184, 7, 5, '665')
    k.oval(54, 186, 44, 7, '477')
    for x in (4, 150, 280, 312):
        k.hedge(x - 10, 166, 24, 10, '020 130 241 352', x)
    # the fence, and the sign that the game prints on
    for y in (210, 226, 242):
        k.box(0, y, 320, 6, '776')
        k.box(0, y, 320, 1, '777')
        k.box(0, y + 5, 320, 1, '443')
    for x in range(10, 320, 50):
        k.box(x, 202, 8, 54, '776')
        k.box(x, 202, 2, 54, '777')
        k.box(x + 7, 202, 1, 54, '443')
        k.poly([(x, 202), (x + 4, 197), (x + 8, 202)], '777')
    k.round(82, 206, 156, 38, '000', 2)
    k.plate(84, 208, 152, 34, '012', '763', '540')
    return k


SCENES = {'terrace': terrace, 'avenue': avenue, 'manor': manor, 'offices': offices, 'park': park}
