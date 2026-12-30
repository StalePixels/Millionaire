"""The screens with a text: a picture of 80 lines, a plate for the heading, and a panel."""
import people
from kit import Canvas


def plate(k, w, main, light, dark, y=62):
    k.plate(160 - w // 2, y, w, 26, main, light, dark)


def cassette(k, x, y, main, label='777', light=None):
    k.round(x, y, 22, 14, main, 1)
    k.box(x + 2, y + 2, 18, 8, label)
    k.box(x + 2, y + 2, 18, 2, light or '700')
    k.box(x + 5, y + 5, 12, 4, '111')
    k.box(x + 6, y + 6, 2, 2, '777')
    k.box(x + 14, y + 6, 2, 2, '777')
    k.box(x + 6, y + 11, 10, 3, '222')


def computer(k, x, y):
    """A small black computer with grey keys and a stripe of colours"""
    k.poly([(x + 4, y), (x + 52, y), (x + 56, y + 14), (x, y + 14)], '111')
    k.box(x, y + 14, 57, 3, '000')
    k.line(x + 4, y, x + 52, y, '333')
    for r in range(4):
        for q in range(10):
            xx = x + 6 - r + q * 4 + (r & 1)
            k.box(xx, y + 2 + r * 3, 3, 2, '556')
            k.px(xx + 1, y + 2 + r * 3, '777')
    for n, s in enumerate(('700', '770', '070', '077')):
        k.line(x + 53 + n - 4, y + 13, x + 56 + n - 8, y + 5, s)


def bedroom():
    k = Canvas(fill='234')
    k.box(0, 0, 320, 70, '345')
    for x in range(0, 320, 16):                                 # wallpaper
        k.box(x, 0, 8, 70, '346')
        for y in range(4, 70, 14):
            k.box(x + 11, y, 3, 3, '457')
            k.px(x + 12, y + 1, '247')
    k.box(0, 66, 320, 4, '776')
    k.box(0, 70, 320, 186, '521')
    for y in range(72, 256, 7):
        k.box(0, y, 320, 1, '410')
    # the window, at night
    k.box(14, 6, 58, 44, '776')
    k.box(17, 9, 52, 38, '002')
    for x, y in ((22, 14), (34, 20), (60, 16), (52, 30), (27, 34), (64, 38), (44, 12)):
        k.px(x, y, '777')
    k.oval(46, 13, 12, 12, '775')
    k.oval(50, 11, 11, 11, '002')
    k.box(17, 39, 52, 8, '001')
    for x in (20, 30, 41, 56):
        k.poly([(x, 40), (x + 5, 35), (x + 10, 40)], '001')
        k.box(x + 4, 42, 2, 2, '760')
    k.box(42, 9, 2, 38, '776')
    k.box(17, 27, 52, 2, '776')
    for side in (8, 66):
        k.box(side, 4, 12, 52, '703')
        for x in range(side + 1, side + 12, 4):
            k.box(x, 4, 1, 52, '735')
            k.box(x + 2, 4, 1, 52, '402')
    k.box(4, 2, 78, 3, '530')
    k.box(4, 2, 78, 1, '752')
    # posters
    k.box(86, 6, 28, 38, '777')
    k.box(88, 8, 24, 34, '102')
    k.poly([(100, 11), (105, 24), (108, 34), (92, 34), (95, 24)], '666')
    k.poly([(100, 11), (105, 24), (108, 34), (100, 34)], '445')
    k.poly([(96, 34), (104, 34), (100, 41)], '760')
    k.box(98, 20, 4, 5, '047')
    # the desk: television, computer, tape recorder
    k.box(112, 56, 154, 5, '742')
    k.box(112, 56, 154, 1, '763')
    k.box(112, 60, 154, 2, '310')
    for x in (116, 256):
        k.box(x, 62, 6, 20, '531')
        k.box(x + 5, 62, 1, 20, '310')
    k.round(136, 14, 58, 42, '222', 3)
    k.round(138, 16, 54, 37, '444', 2)
    k.round(141, 19, 40, 31, '111', 3)
    k.round(143, 21, 36, 27, '777', 3)
    k.box(147, 25, 28, 19, '146')
    for y, w in ((27, 18), (30, 23), (33, 12), (36, 20), (39, 8)):
        k.box(149, y, w, 1, '777')
    k.box(158, 39, 3, 2, '770')
    for y in (22, 28, 34):
        k.oval(184, y, 5, 5, '111')
        k.px(185, y + 1, '666')
    k.line(160, 14, 146, 2, '555')
    k.line(168, 14, 182, 1, '555')
    computer(k, 196, 40)
    k.round(116, 44, 19, 12, '223', 1)
    k.box(118, 46, 15, 5, '555')
    k.box(120, 47, 3, 3, '111')
    k.box(128, 47, 3, 3, '111')
    for x in range(118, 133, 4):
        k.box(x, 53, 3, 2, '777')
    people.coder(k, 160, 20)
    # shelves of tapes
    k.box(206, 28, 108, 3, '742')
    k.box(206, 28, 108, 1, '763')
    k.box(206, 31, 108, 1, '233')
    r = k.r
    x = 209
    while x < 306:
        w, h = 3 + r.randrange(3), 14 + r.randrange(6)
        a, b = r.choice((('700', '744'), ('047', '377'), ('060', '373'), ('760', '775'), ('505', '737'), ('222', '555'), ('740', '763')))
        k.box(x, 28 - h, w, h, a)
        k.box(x, 28 - h, 1, h, b)
        k.box(x + 1, 28 - h + 3, w - 2, 4, '777')
        x += w + (1 if r.random() < .8 else 5)
    # the bed
    k.box(272, 44, 48, 30, '036')
    k.box(272, 44, 48, 2, '257')
    for x in range(276, 320, 8):
        k.box(x, 46, 4, 28, '047')
    k.round(276, 38, 34, 10, '777', 3)
    k.box(279, 46, 30, 2, '556')
    plate(k, 208, '013', '377', '001')
    k.panel(84, '012', '257', '001', '100', 166)
    return k


def shop():
    k = Canvas(fill='653')
    k.box(0, 0, 320, 82, '764')
    k.box(0, 0, 320, 8, '147')
    k.box(0, 8, 320, 1, '013')
    for x in range(0, 320, 20):
        k.box(x, 0, 10, 8, '777')
        k.oval(x, 4, 10, 8, '777')
        k.oval(x + 10, 4, 10, 8, '147')
    r = k.r
    for side in (4, 214):                                       # walls of games
        k.box(side, 16, 102, 64, '310')
        for y in (18, 34, 50, 66):
            k.box(side + 2, y, 98, 13, '521')
            x = side + 4
            while x < side + 92:
                a, b = r.choice((('700', '764'), ('036', '377'), ('050', '473'), ('760', '740'), ('505', '737'), ('222', '700'), ('740', '774'), ('077', '013')))
                k.box(x, y + 1, 9, 12, a)
                k.box(x, y + 1, 9, 1, '777')
                k.box(x + 1, y + 3, 7, 2, '777')
                q = r.randrange(3)
                if q == 0:
                    k.oval(x + 2, y + 6, 5, 5, b)
                elif q == 1:
                    k.poly([(x + 4, y + 6), (x + 7, y + 11), (x + 1, y + 11)], b)
                else:
                    k.box(x + 2, y + 7, 5, 3, b)
                k.box(x + 9, y + 2, 1, 11, '210')
                x += 11
            k.box(side, y + 13, 102, 2, '742')
            k.box(side, y + 13, 102, 1, '763')
    # the counter, the till and the man
    people.shopkeeper(k, 128, 10)
    k.box(112, 58, 96, 26, '531')
    k.box(108, 54, 104, 5, '776')
    k.box(108, 54, 104, 1, '777')
    k.box(108, 58, 104, 1, '321')
    for x in range(116, 206, 18):
        k.box(x, 62, 14, 20, '742')
        k.box(x, 62, 14, 1, '763')
        k.box(x + 13, 62, 1, 20, '420')
    k.box(186, 38, 22, 16, '555')
    k.poly([(188, 38), (206, 38), (203, 30), (191, 30)], '667')
    k.box(192, 31, 10, 5, '020')
    k.box(193, 32, 3, 3, '170')
    k.box(198, 32, 3, 3, '170')
    for x in range(188, 206, 5):
        for y in (40, 44, 48):
            k.box(x, y, 4, 3, '777')
    cassette(k, 110, 44, '222', '777', '700')
    k.box(108, 57, 26, 1, '321')
    plate(k, 192, '020', '473', '010')
    k.panel(84, '131', '473', '010', '321', 166)
    return k


def company():
    k = Canvas(fill='223')
    k.rows(0, 0, 320, '82:556')
    k.box(0, 0, 320, 5, '777')
    for x in range(20, 320, 70):
        k.box(x, 0, 34, 3, '775')
    # the window with the town
    k.box(94, 9, 132, 44, '333')
    k.rows(96, 11, 128, '10:257 10:367 10:467 10:577')
    for x, h in ((96, 18), (108, 26), (122, 14), (134, 22), (150, 30), (164, 17), (178, 24), (194, 12), (206, 20)):
        k.box(x, 51 - h, 13, h, '256')
        for y in range(54 - h, 50, 4):
            k.box(x + 2, y, 2, 2, '477')
            k.box(x + 7, y, 2, 2, '477')
    for x in (138, 181):
        k.box(x, 9, 3, 44, '333')
    for y in range(11, 26, 3):
        k.box(96, y, 128, 1, '777')
        k.box(96, y + 1, 128, 1, '667')
    k.box(90, 53, 140, 3, '777')
    # cabinets
    for x in (4, 34):
        k.box(x, 22, 28, 60, '344')
        k.box(x, 22, 28, 1, '677')
        k.box(x, 22, 1, 60, '566')
        k.box(x + 27, 22, 1, 60, '122')
        for y in range(25, 80, 14):
            k.frame(x + 2, y, 24, 12, '122')
            k.box(x + 3, y + 1, 22, 1, '566')
            k.box(x + 10, y + 3, 8, 3, '777')
            k.box(x + 9, y + 8, 10, 2, '677')
    k.box(8, 12, 16, 10, '631')                                 # a plant
    k.leaves(16, 8, 10, '020 130 241 463', 4)
    # the wall chart
    k.box(238, 8, 74, 40, '631')
    k.box(240, 10, 70, 36, '777')
    for y in range(14, 46, 6):
        k.box(240, y, 70, 1, '567')
    pts = [(244, 42), (254, 38), (263, 40), (273, 30), (283, 32), (293, 22), (305, 14)]
    for a, b in zip(pts, pts[1:]):
        k.line(*a, *b, '700', 2)
    # a desk with a computer
    k.box(230, 64, 90, 18, '742')
    k.box(226, 60, 94, 4, '763')
    k.box(226, 63, 94, 1, '420')
    k.round(262, 38, 34, 22, '776', 2)
    k.box(262, 57, 34, 3, '554')
    k.round(265, 41, 22, 14, '010', 2)
    for y, w in ((43, 12), (46, 16), (49, 8)):
        k.box(267, y, w, 1, '170')
    k.box(290, 42, 3, 2, '700')
    k.box(236, 54, 18, 6, '777')
    k.box(236, 56, 18, 1, '556')
    k.box(236, 58, 18, 1, '556')
    k.box(304, 53, 7, 7, '700')
    k.box(311, 55, 2, 3, '700')
    people.colleague(k, 88, 22, '253', '474', '030', 0)
    people.colleague(k, 190, 24, '505', '737', '303', 1)
    k.round(70, 46, 12, 36, '777', 1)                           # the water
    k.round(69, 26, 14, 21, '357', 3)
    k.box(71, 29, 2, 14, '677')
    k.box(74, 54, 4, 3, '036')
    plate(k, 212, '100', '763', '000')
    k.panel(84, '001', '763', '000', '112', 166)
    return k


def chart():
    k = company()
    k.panel(84, '000', '377', '012', '112', 166)
    k.box(76, 96, 212, 129, '001')
    for y in range(104, 224, 16):                               # a line for each number of the scale
        k.box(74, y, 214, 1, '123')
    k.box(75, 96, 1, 129, '377')
    k.box(75, 224, 213, 1, '377')
    plate(k, 240, '100', '763', '000')
    return k


def bank():
    k = Canvas(fill='357')
    k.rows(0, 0, 320, '14:247 14:357 14:367 60:467')
    k.cloud(20, 14, .8)
    k.cloud(262, 8, .9)
    k.box(0, 60, 40, 24, '445')
    k.box(280, 54, 40, 30, '445')
    for x in (4, 16, 28, 286, 298, 310):
        for y in (64, 73):
            k.box(x, y, 7, 6, '123')
    s, l, d = '665', '777', '443'
    k.box(40, 26, 240, 58, s)
    k.box(34, 18, 252, 9, '776')
    k.box(34, 18, 252, 1, '777')
    k.box(34, 26, 252, 1, '332')
    k.poly([(34, 18), (160, 0), (286, 18)], '776')
    k.poly([(56, 16), (160, 2), (264, 16)], '554')
    k.oval(150, 4, 20, 13, '763')
    k.oval(152, 5, 16, 11, '640')
    k.grid(157, 6, ['  XX  ', ' X  X ', ' X    ', 'XXXX  ', ' X    ', 'XXXXX '], {'X': '310'})
    k.box(40, 28, 240, 10, '554')
    k.box(40, 37, 240, 1, d)
    for n, letters in enumerate(range(3)):
        k.oval(70 + n * 86, 30, 6, 6, '763')
    for x in range(46, 276, 32):                                # columns
        k.box(x - 3, 38, 20, 4, l)
        k.box(x, 42, 14, 42, s)
        for q in range(0, 14, 3):
            k.box(x + q, 42, 1, 42, l if q < 7 else d)
        k.box(x + 12, 42, 2, 42, d)
    for x in range(64, 256, 32):
        if x in (128, 160):
            continue
        k.box(x, 44, 11, 26, '012')
        k.box(x + 1, 45, 9, 24, '135')
        k.box(x + 5, 44, 1, 26, '776')
        k.box(x, 56, 11, 1, '776')
    k.box(128, 44, 11, 40, '310')
    k.box(161, 44, 11, 40, '310')
    for x, coat, light, legs, hair, step, bag, dress in ((14, '444', '666', '222', '210', 1, '421', False), (44, '702', '735', '222', '740', 0, None, True),
                                                         (246, '036', '257', '112', '421', 1, None, False), (284, '253', '474', '223', '777', 0, '321', False)):
        people.walker(k, x, 84, coat, light, legs, hair, step, bag, dress)
    plate(k, 148, '310', '763', '100')
    k.panel(84, '013', '763', '000', '233', 166)
    return k


def newspaper():
    k = Canvas(fill='433')
    k.box(0, 0, 320, 84, '421')
    # the press: rollers, and the paper that runs through it
    k.box(0, 0, 320, 8, '223')
    for x in range(6, 320, 24):
        k.oval(x, 2, 4, 4, '556')
    for x in range(8, 320, 78):
        k.box(x, 8, 62, 66, '234')
        k.box(x, 8, 62, 2, '456')
        k.box(x, 8, 2, 66, '345')
        k.box(x + 60, 8, 2, 66, '112')
        for y in (14, 42):
            for xx in (x + 6, x + 34):
                k.oval(xx, y, 24, 24, '112')
                k.oval(xx + 1, y + 1, 21, 21, '445')
                k.oval(xx + 3, y + 3, 15, 15, '667')
                k.oval(xx + 8, y + 8, 7, 7, '223')
        k.box(x + 4, 69, 8, 3, '700')
        k.box(x + 15, 69, 8, 3, '060')
        k.box(x + 26, 69, 8, 3, '760')
    pts = []
    for x in range(0, 320):
        import math
        y = 39 + round(5 * math.sin(x / 12.4))
        k.box(x, y, 1, 11, '776')
        k.box(x, y, 1, 1, '777')
        k.box(x, y + 10, 1, 1, '443')
        if x % 26 < 20:
            k.box(x, y + 2, 1, 2, '111')
            for q in (5, 7):
                if x % 3:
                    k.px(x, y + q, '444')
    # bundles, tied with string
    for x, y in ((2, 60), (30, 66), (268, 58), (292, 66)):
        for n in range(6):
            k.box(x, y + n * 4, 40, 4, '776')
            k.box(x, y + n * 4 + 3, 40, 1, '443')
        k.box(x + 18, y, 2, 24, '631')
    plate(k, 148, '700', '776', '300')
    k.panel(84, '776', '777', '543', '211', 166)
    return k


def quiet():
    """The paper of a month with little news: a picture and columns that nobody can read"""
    k = newspaper()
    k.box(24, 146, 272, 1, '543')
    k.box(24, 148, 272, 1, '543')
    k.box(108, 153, 104, 78, '665')
    k.frame(108, 153, 104, 78, '431')
    k.rows(109, 154, 102, '14:775 16:774 12:764')
    for x, h in ((109, 24), (124, 34), (138, 20), (172, 30), (186, 22), (198, 38)):
        k.box(x, 204 - h, 13, h, '653')
        for yy in range(207 - h, 202, 6):
            k.box(x + 3, yy, 2, 3, '774')
            k.box(x + 8, yy, 2, 3, '774')
    k.box(109, 204, 102, 26, '542')
    k.box(109, 204, 102, 1, '764')
    k.clip(lambda q: people.newsboy(q, 124, 168), lambda m: m.rectangle((109, 154, 210, 229), fill=1))
    dice = k.r
    for x in (24, 65, 219, 260):
        k.box(x, 154, 34, 4, '431')
        k.box(x, 160, 24, 3, '431')
        for y in range(168, 230, 4):
            if y in (196,):
                continue
            k.box(x, y, 36 if (y // 4) % 5 else 14 + dice.randrange(16), 1, '654')
    return k


def work():
    k = Canvas(fill='531')
    k.box(0, 0, 320, 60, '134')
    for x in range(0, 320, 32):
        k.box(x, 0, 1, 60, '123')
    for x, y, s in ((8, 6, '775'), (30, 10, '577'), (12, 28, '757'), (278, 8, '775'), (298, 24, '757'), (276, 30, '577')):
        k.box(x + 1, y + 1, 16, 16, '012')                      # notes on the wall
        k.box(x, y, 16, 16, s)
        for q in (4, 7, 10):
            k.box(x + 2, y + q, 11 - q % 3 * 2, 1, '345')
        k.box(x + 7, y, 2, 2, '700')
    k.box(0, 58, 320, 28, '742')
    k.box(0, 58, 320, 2, '763')
    for y in (66, 73, 80):
        k.box(0, y, 320, 1, '631')
    # the screen
    k.round(116, 2, 88, 58, '776', 4)
    k.round(118, 4, 84, 54, '665', 3)
    k.round(123, 8, 66, 45, '222', 4)
    k.round(126, 11, 60, 39, '010', 4)
    r = k.r
    for y in range(15, 46, 4):
        x = 130 + (y // 4 % 3) * 4
        while x < 172:
            w = 3 + r.randrange(9)
            k.box(x, y, w, 2, r.choice(('170', '170', '473', '770')))
            x += w + 3
    k.box(140, 45, 4, 3, '777')
    for y in (12, 22, 32):
        k.oval(192, y, 7, 7, '443')
        k.px(194, y + 2, '777')
    k.box(192, 46, 6, 3, '700')
    k.poly([(108, 60), (212, 60), (220, 72), (100, 72)], '665')
    k.box(100, 72, 121, 3, '332')
    for q in range(3):
        for x in range(110 - q * 3, 206 + q * 3, 6):
            k.box(x, 61 + q * 4, 5, 3, '777')
            k.box(x, 63 + q * 4, 5, 1, '443')
    # the lamp
    k.box(46, 56, 28, 4, '700')
    k.box(46, 56, 28, 1, '744')
    k.line(60, 56, 48, 30, '555', 3)
    k.line(48, 30, 70, 12, '555', 3)
    k.poly([(62, 6), (76, 4), (90, 22), (66, 28)], '700')
    k.poly([(62, 6), (68, 5), (74, 26), (66, 28)], '744')
    k.poly([(66, 28), (90, 22), (108, 58), (62, 58)], '365')
    k.oval(72, 21, 12, 8, '775')
    k.box(62, 58, 47, 2, '775')
    # the mug, and paper
    k.box(234, 40, 18, 20, '077')
    k.box(234, 40, 4, 20, '477')
    k.box(249, 40, 3, 20, '044')
    k.oval(234, 37, 18, 6, '777')
    k.oval(236, 38, 14, 4, '310')
    k.ring(250, 44, 9, 11, '077', 2)
    for n in range(5):
        k.box(268 - n, 56 - n * 3, 46, 3, '777')
        k.box(268 - n, 58 - n * 3, 46, 1, '445')
    for y in (4, 12):
        pass
    cassette(k, 14, 46, '111', '777', '036')
    plate(k, 116, '102', '737', '000', 64)
    k.panel(86, '103', '737', '001', '420', 164)
    return k


def ideas():
    k = Canvas(fill='103')
    k.rows(0, 0, 320, '22:102 22:203 22:304 190:405')
    import math
    for n in range(24):                                         # rays
        a = n * math.pi / 12
        b = a + math.pi / 26
        s = '516' if n & 1 else '614'
        k.poly([(160, 34), (160 + 260 * math.cos(a), 34 + 260 * math.sin(a)), (160 + 260 * math.cos(b), 34 + 260 * math.sin(b))], s)
    for x, y, r in ((28, 26, 13), (74, 40, 10), (246, 40, 10), (292, 26, 13)):
        bulb(k, x, y, r, '445', '556', '667', '334')
    k.oval(116, -8, 88, 84, '740')
    k.oval(124, -2, 72, 70, '760')
    bulb(k, 160, 26, 22, '770', '775', '777', '640')
    plate(k, 116, '001', '770', '000', 64)
    k.panel(86, '102', '770', '000', '001', 164)
    return k


def bulb(k, x, y, r, glass, light, shine, edge):
    k.oval(x - r - 1, y - r - 1, 2 * r + 3, 2 * r + 3, edge)
    k.poly([(x - r * 3 // 4, y + r // 2), (x + r * 3 // 4, y + r // 2), (x + r // 2, y + r + r // 3), (x - r // 2, y + r + r // 3)], edge)
    k.oval(x - r, y - r, 2 * r + 1, 2 * r + 1, glass)
    k.poly([(x - r * 3 // 4 + 1, y + r // 2), (x + r * 3 // 4 - 1, y + r // 2), (x + r // 2 - 1, y + r + r // 3), (x - r // 2 + 1, y + r + r // 3)], glass)
    k.oval(x - r + 2, y - r + 2, r + r // 2, r + r // 2, light)
    k.oval(x - r // 2 - 2, y - r // 2 - 3, r // 2 + 1, r // 2 + 1, shine)
    k.line(x - r // 3, y + r, x - r // 3, y + 1, '620')
    k.line(x + r // 3, y + r, x + r // 3, y + 1, '620')
    k.line(x - r // 3, y + 1, x, y + 4, '620')
    k.line(x, y + 4, x + r // 3, y + 1, '620')
    w = r // 2
    for n in range(3):
        k.box(x - w, y + r + r // 3 + n * 3, 2 * w + 1, 2, '667')
        k.box(x - w, y + r + r // 3 + n * 3 + 2, 2 * w + 1, 1, '333')
        k.box(x - w, y + r + r // 3 + n * 3, 2, 2, '777')
    k.box(x - w // 2, y + r + r // 3 + 9, w + 1, 2, '222')


def market():
    k = Canvas(fill='325')
    k.rows(0, 0, 320, '16:113 16:214 16:315 34:426')
    for x, h in ((0, 34), (22, 50), (46, 30), (252, 46), (278, 30), (298, 54)):
        k.box(x, 84 - h, 24, h, '112')
        for y in range(88 - h, 80, 6):
            for xx in range(x + 3, x + 22, 6):
                k.box(xx, y, 3, 3, '760' if (xx * 7 + y) % 5 < 2 else '223')
    # the hoarding
    for x in (84, 230):
        k.box(x, 50, 6, 34, '333')
        k.box(x, 50, 2, 34, '555')
    k.box(68, 4, 184, 50, '222')
    k.box(68, 4, 184, 2, '667')
    k.box(72, 8, 176, 42, '760')
    k.poly([(72, 50), (120, 8), (160, 8), (112, 50)], '774')
    k.poly([(180, 50), (228, 8), (240, 8), (192, 50)], '774')
    # on it: a big tape that flies
    k.round(118, 14, 60, 32, '222', 2)
    k.round(119, 15, 58, 30, '111', 2)
    k.box(123, 18, 50, 18, '777')
    k.box(123, 18, 50, 4, '700')
    k.round(131, 24, 34, 10, '223', 2)
    for x in (134, 155):
        k.oval(x, 25, 8, 8, '777')
        k.oval(x + 2, 27, 4, 4, '223')
    k.box(144, 26, 8, 6, '631')
    k.poly([(130, 45), (166, 45), (162, 38), (134, 38)], '333')
    for y, x in ((18, 92), (26, 82), (34, 88), (42, 96)):
        k.box(x, y, 114 - x, 2, '700')
    k.poly([(198, 12), (204, 22), (216, 18), (210, 28), (222, 34), (208, 36), (208, 48), (198, 40), (188, 47), (189, 35), (178, 32), (190, 26)], '700')
    k.poly([(199, 18), (203, 26), (211, 23), (206, 30), (213, 34), (204, 35), (204, 42), (198, 37), (192, 41), (193, 34), (186, 32), (194, 28)], '777')
    for x in (92, 140, 188, 226):                               # lamps on top
        k.box(x, 0, 2, 5, '444')
        k.box(x - 3, 0, 8, 3, '775')
    # the belt of the duplicator
    k.box(0, 74, 320, 12, '222')
    k.box(0, 74, 320, 1, '666')
    for x in range(2, 320, 12):
        k.oval(x, 77, 8, 8, '555')
        k.oval(x + 2, 79, 4, 4, '222')
    for n, x in enumerate(range(6, 320, 30)):
        cassette(k, x, 60, ('222', '147', '702', '050')[n % 4], '777', ('700', '760', '036', '505')[n % 4])
    plate(k, 180, '201', '736', '100')
    k.panel(84, '202', '736', '100', '101', 166)
    return k


def prizes():
    k = Canvas(fill='301')
    for x in range(0, 320, 20):                                 # curtains
        for q, s in enumerate(('200', '300', '400', '501', '602', '501', '400', '300', '200', '200')):
            k.box(x + q * 2, 0, 2, 256, s)
    for x in range(-10, 320, 48):
        k.oval(x, -22, 58, 38, '640')
        k.oval(x + 1, -23, 56, 36, '602')
        k.oval(x + 5, -24, 48, 29, '501')
    k.poly([(160, 0), (100, 84), (220, 84)], '623')
    k.poly([(160, 0), (120, 84), (200, 84)], '734')
    # the cup
    for x in (128, 170):
        k.ring(x, 10, 22, 24, '640', 4)
        k.ring(x + 1, 11, 20, 22, '760', 2)
    k.poly([(136, 6), (184, 6), (180, 30), (168, 42), (152, 42), (140, 30)], '750')
    k.poly([(136, 6), (150, 6), (150, 38), (140, 30)], '774')
    k.poly([(174, 6), (184, 6), (180, 30), (168, 42), (166, 42)], '630')
    k.box(133, 4, 54, 3, '775')
    k.box(133, 6, 54, 1, '630')
    k.box(156, 42, 8, 10, '750')
    k.box(156, 42, 3, 10, '774')
    k.box(146, 52, 28, 4, '750')
    k.box(146, 52, 28, 1, '775')
    k.box(140, 56, 40, 10, '210')
    k.box(140, 56, 40, 1, '542')
    k.grid(155, 14, ['  XXXX  ', ' XX  XX ', ' XX     ', 'XXXXX   ', ' XX     ', ' XX     ', 'XXXXXXX '], {'X': '520'})
    for x, h, s in ((66, 26, '667'), (214, 20, '631')):
        k.oval(x, 58 - h, 40, 40, '333')
        k.oval(x + 1, 58 - h, 37, 37, s)
        k.oval(x + 5, 62 - h, 29, 29, '777' if s == '667' else '753')
        k.oval(x + 7, 64 - h, 25, 25, s)
    dice = k.r
    for _ in range(90):
        k.box(dice.randrange(318), dice.randrange(80), 3, 2, dice.choice(('770', '077', '737', '777', '070')))
    plate(k, 148, '001', '770', '000')
    k.panel(84, '100', '770', '000', '200', 166)
    return k


SCENES = {'bedroom': bedroom, 'shop': shop, 'company': company, 'chart': chart, 'bank': bank, 'news': newspaper, 'quiet': quiet,
          'work': work, 'ideas': ideas, 'market': market, 'prizes': prizes}
