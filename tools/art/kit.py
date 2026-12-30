"""What the painters share. A colour is three digits, 0 to 7: red, green, blue, as the Next
has them. All edges are hard: no smoothing and no dither."""
import math
import random

from PIL import Image, ImageDraw

W, H = 320, 256
LEVEL = [0, 36, 73, 109, 146, 182, 219, 255]


def c(s):
    return tuple(LEVEL[int(k)] for k in s)


def cs(text):
    return [c(s) for s in text.split()]


class Canvas:
    def __init__(self, w=W, h=H, fill='000'):
        self.im = Image.new('RGB', (w, h), c(fill))
        self.d = ImageDraw.Draw(self.im)
        self.w, self.h = w, h
        self.r = random.Random(1984)

    def px(self, x, y, s):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.im.putpixel((int(x), int(y)), c(s))

    def box(self, x, y, w, h, s):
        if w > 0 and h > 0:
            self.d.rectangle((x, y, x + w - 1, y + h - 1), fill=c(s))

    def frame(self, x, y, w, h, s):
        self.d.rectangle((x, y, x + w - 1, y + h - 1), outline=c(s))

    def line(self, x1, y1, x2, y2, s, w=1):
        self.d.line((x1, y1, x2, y2), fill=c(s), width=w)

    def poly(self, points, s):
        self.d.polygon(points, fill=c(s))

    def oval(self, x, y, w, h, s):
        self.d.ellipse((x, y, x + w - 1, y + h - 1), fill=c(s))

    def ring(self, x, y, w, h, s, t=1):
        self.d.ellipse((x, y, x + w - 1, y + h - 1), outline=c(s), width=t)

    def rows(self, x, y, w, steps):
        """Bands from the top down: 'height:colour ...'"""
        for step in steps.split():
            n, s = step.split(':')
            self.box(x, y, w, int(n), s)
            y += int(n)
        return y

    def round(self, x, y, w, h, s, cut=2):
        for k in range(cut):
            n = cut - k
            self.box(x + n, y + k, w - 2 * n, 1, s)
            self.box(x + n, y + h - 1 - k, w - 2 * n, 1, s)
        self.box(x, y + cut, w, h - 2 * cut, s)

    def clip(self, draw, mask):
        """Draws draw(canvas) only where mask(draw on 'L' image) is set."""
        old = self.im.copy()
        draw(self)
        m = Image.new('1', (self.w, self.h))
        mask(ImageDraw.Draw(m))
        self.im.paste(Image.composite(self.im, old, m))
        self.d = ImageDraw.Draw(self.im)

    def bricks(self, x, y, w, h, main, mortar, other=(), bw=8, bh=4):
        """Rows of bricks. other: colours of some bricks, from the same dice each time."""
        self.box(x, y, w, h, mortar)
        r = random.Random(x * 7 + y)
        for n, yy in enumerate(range(y, y + h, bh)):
            for xx in range(x - (bw // 2 if n & 1 else 0), x + w, bw):
                s = r.choice(other) if other and r.random() < .3 else main
                a, b = max(xx, x), min(xx + bw - 1, x + w)
                self.box(a, yy, b - a, min(bh - 1, y + h - yy), s)

    def tiles(self, points, light, main, dark, bw=6, bh=4):
        """A roof: rows of tiles inside a polygon"""
        xs, ys = [p[0] for p in points], [p[1] for p in points]

        def paint(cv):
            for n, yy in enumerate(range(min(ys), max(ys) + 1, bh)):
                cv.box(min(xs), yy, max(xs) - min(xs) + 1, bh, main)
                cv.box(min(xs), yy, max(xs) - min(xs) + 1, 1, light)
                cv.box(min(xs), yy + bh - 1, max(xs) - min(xs) + 1, 1, dark)
                for xx in range(min(xs) - (bw // 2 if n & 1 else 0), max(xs) + 1, bw):
                    cv.box(xx, yy + 1, 1, bh - 1, dark)
        self.clip(paint, lambda m: m.polygon(points, fill=1))

    def leaves(self, x, y, r, ramp, seed=1, n=None):
        """A round crown of leaves, with the light from the top left. ramp: dark to light"""
        dice = random.Random(seed)
        ramp = ramp.split()
        blobs = []
        for _ in range(n or int(r * 2.2)):
            a, q = dice.random() * 6.283, math.sqrt(dice.random()) * r * .82
            blobs.append((x + q * math.cos(a), y + q * math.sin(a) * .85, r * (.2 + .16 * dice.random())))
        for k, s in enumerate(ramp):
            t = k / max(1, len(ramp) - 1)
            for bx, by, br in blobs:
                q = br * (1 - .62 * t)
                ox, oy = -br * .42 * t, -br * .5 * t
                lit = ((bx - x) * -.5 + (by - y) * -.8) / r
                if t > .55 + .5 * lit:
                    continue
                self.oval(round(bx + ox - q), round(by + oy - q), max(2, round(2 * q)), max(2, round(2 * q)), s)

    def tree(self, x, ground, height, r, ramp='120 230 341 452', trunk='210 321 432', seed=1):
        t = trunk.split()
        w = max(3, r // 5)
        top = ground - height + r
        self.box(x - w // 2, top, w, ground - top, t[1])
        self.box(x - w // 2, top, max(1, w // 3), ground - top, t[2])
        self.box(x - w // 2 + w - max(1, w // 3), top, max(1, w // 3), ground - top, t[0])
        self.leaves(x, top, r, ramp, seed)

    def hedge(self, x, y, w, h, ramp='120 230 341 452', seed=3):
        dice = random.Random(seed)
        ramp = ramp.split()
        self.box(x, y + 2, w, h - 2, ramp[0])
        for k in range(1, len(ramp)):
            for _ in range(w * h // (14 + 14 * k)):
                xx, yy = x + dice.randrange(w - 2), y + 1 + int(dice.random() ** (1 + .7 * k) * (h - 3))
                self.box(xx, yy, 2 + dice.randrange(2), 1, ramp[k])
        for xx in range(x, x + w):
            if dice.random() < .6:
                self.px(xx, y + 1, ramp[2])
            if dice.random() < .3:
                self.px(xx, y, ramp[2])

    def grass(self, x, y, w, h, main, light, dark, seed=5):
        self.box(x, y, w, h, main)
        dice = random.Random(seed)
        for _ in range(w * h // 38):
            xx, yy = x + dice.randrange(w - 3), y + dice.randrange(h)
            s = light if dice.random() < .5 else dark
            self.box(xx, yy, 2 + dice.randrange(2), 1, s)

    def cloud(self, x, y, k=1.0, white='777', shade='567'):
        for ox, oy, r in ((0, 6, 7), (10, 2, 10), (24, 0, 12), (38, 4, 9), (48, 8, 6)):
            self.oval(round(x + (ox - r) * k), round(y + (oy - r + 2) * k), round(2 * r * k), round(2 * r * k), shade)
        for ox, oy, r in ((0, 6, 6), (10, 2, 9), (24, 0, 11), (38, 4, 8), (48, 8, 5)):
            self.oval(round(x + (ox - r) * k), round(y + (oy - r) * k), round(2 * r * k), round(2 * r * k - 1), white)
        self.box(round(x - 8 * k), round(y + 12 * k), round(62 * k), round(10 * k), '000') if False else None

    def hill(self, points, s, top=None):
        """points: (x, y) of the ridge from left to right"""
        ridge = []
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            for x in range(x1, x2):
                t = (x - x1) / (x2 - x1)
                t = (1 - math.cos(t * math.pi)) / 2
                ridge.append((x, round(y1 + (y2 - y1) * t)))
        for x, y in ridge:
            self.box(x, y, 1, self.h - y, s)
            if top:
                self.box(x, y, 1, 2, top)

    def plate(self, x, y, w, h, main, light, dark, edge='000'):
        """A sign with a raised edge"""
        self.round(x, y, w, h, edge, 2)
        self.box(x + 1, y + 2, w - 2, h - 4, light)
        self.box(x + 2, y + 1, w - 4, h - 2, light)
        self.box(x + 3, y + 3, w - 4, h - 4, dark)
        self.box(x + 3, y + 3, w - 6, h - 6, main)

    def panel(self, y, paper, light, dark, back, h=None, x=12, w=296):
        """The board under a band, where the game prints. The first column of a text is at x=32."""
        h = h or self.h - y - 6
        self.round(x + 2, y + 3, w, h, back, 3)
        self.round(x, y, w, h, dark, 3)
        self.round(x + 1, y + 1, w - 2, h - 2, light, 3)
        self.round(x + 3, y + 3, w - 6, h - 6, dark, 2)
        self.round(x + 4, y + 4, w - 8, h - 8, paper, 2)

    def grid(self, x, y, rows, colours):
        """Pixels from rows of letters. A space shows what is behind."""
        for j, row in enumerate(rows):
            for i, k in enumerate(row):
                if k in colours:
                    self.px(x + i, y + j, colours[k])
