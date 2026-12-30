#!/usr/bin/env python3
"""Writes src/texts.h: where each text is in the BASIC program of the original. It has the
places and the lengths, and no text."""
import os
import sys

sys.dont_write_bytecode = True
import basic  # noqa: E402

# name: (line, which string of the line)
TEXTS = {
    'GAME': (11, 0), 'BY': (11, 1),
    'RECONSIDER': (51, 0), 'GOOD': (52, 0), 'POINTS': (52, 1), 'ALL': (52, 2), 'PART_A': (52, 3), 'PART_B': (55, 0), 'PART_C': (55, 1),
    'PART_D': (55, 2), 'ALLOCATED': (65, 0), 'MORE': (65, 1), 'LESS': (65, 2), 'THAN': (65, 3), 'AGAIN': (65, 4),
    'MONTH_1': (108, 0), 'MONTH_2': (108, 1), 'PROGRAMS': (109, 0), 'SALES': (109, 1), 'SALES_ALL': (109, 2), 'STOCK': (109, 3),
    'RATES': (109, 4), 'ASSETS': (109, 5), 'BORROWED': (109, 6), 'SHORT': (111, 0),
    'NEWS_PRICES': (302, 0), 'NEWS_BAD_1': (303, 0), 'NEWS_BAD_2': (303, 1), 'NEWS_STOLEN': (304, 0), 'NEWS_COPIES': (305, 0),
    'NEWS_BOTH': (306, 0), 'NEWS_XMAS': (309, 0), 'XMAS_GOOD': (309, 1), 'XMAS_POOR': (310, 1), 'XMAS_FAIR': (311, 1),
    'NEWS_FAIR': (314, 0), 'FAIR_POOR': (314, 1), 'FAIR_AVERAGE': (315, 1), 'FAIR_RECORD': (316, 1),
    'MAGAZINE_GOOD': (318, 0), 'MAGAZINE_OFF': (319, 0), 'MAGAZINE_SMALL': (320, 0), 'COMPUTERS': (322, 0), 'FURNITURE': (323, 0),
    'BEST_PROGRAM': (324, 0), 'REPAIRS': (325, 0), 'TAX_1': (329, 0), 'TAX_2': (329, 1), 'RUMOURS_1': (330, 0), 'RUMOURS_2': (330, 1),
    'WEATHER': (333, 0), 'EQUIPMENT': (336, 0), 'MANAGER_1': (337, 0), 'MANAGER_2': (337, 1), 'STAFF': (338, 0), 'WORKS': (339, 0),
    'BUGS_1': (340, 0), 'BUGS_2': (340, 1), 'PRAISE': (341, 0), 'OFFICE': (342, 0), 'POLICY': (343, 0), 'HOST': (344, 0),
    'ENQUIRY_1': (347, 0), 'ENQUIRY_2': (347, 1), 'RATES_UP': (348, 0),
    'DECIDE': (410, 0), 'WORK_1': (415, 0), 'WORK_2': (415, 1), 'WORK_3': (415, 2), 'WORK_4': (415, 3), 'WORK_5': (420, 0),
    'WORK_6': (420, 1), 'SELECT_6': (421, 0),
    'TAPES_1': (460, 0), 'TAPES_2': (460, 1), 'TAPES_3': (460, 2), 'TAPES_4': (460, 3), 'TAPES_5': (460, 4), 'TAPES_6': (460, 5),
    'TWO_1': (470, 0), 'TWO_2': (470, 1), 'TWO_3': (470, 2), 'TWO_4': (470, 3), 'TWO_5': (470, 4), 'TWO_6': (470, 5),
    'FIVE_1': (480, 0), 'FIVE_2': (480, 1), 'FIVE_3': (480, 2), 'FIVE_4': (480, 3), 'FIVE_5': (480, 4), 'FIVE_6': (480, 5), 'FIVE_7': (480, 6),
    'NONE_1': (490, 0), 'NONE_2': (490, 1), 'NONE_3': (490, 2), 'NONE_4': (490, 3), 'NONE_5': (490, 4),
    'ONCE': (504, 0), 'IDEA_1': (506, 0), 'IDEA_2': (508, 0), 'IDEA_2B': (508, 1), 'IDEA_3': (510, 0), 'IDEA_3B': (510, 1),
    'IDEA_4': (512, 0), 'IDEA_4B': (512, 1), 'IDEA_5': (514, 0), 'CHOOSE': (516, 0),
    'ADVERTISING': (557, 0), 'SPEND': (560, 0), 'SPEND_1': (560, 1), 'SPEND_2': (560, 2), 'SPEND_3': (560, 3), 'SELECT_07': (562, 0),
    'DUPLICATING': (574, 0), 'PENCE': (574, 1), 'PENCE_1': (574, 2), 'PENCE_2': (574, 3), 'PENCE_3': (574, 4), 'SELECT_04': (575, 0),
    'HOW_MANY': (582, 0), 'COPIES': (582, 1), 'COPIES_1': (582, 2), 'COPIES_2': (582, 3), 'SELECT_16': (583, 0),
    'LOAN_1': (610, 0), 'LOAN_2': (610, 1), 'LOAN_3': (610, 2), 'OWING': (612, 0), 'PAY': (614, 0), 'BORROW': (620, 0), 'NO_LOAN': (626, 0),
    'YEAR': (714, 0), 'MONTHS': (715, 0), 'S': (716, 0), 'A': (716, 1), 'L': (716, 2), 'E': (716, 3), 'S2': (716, 4),
    'SORRY': (2162, 2),
    'TOTAL': (3504, 0), 'PRICE': (3504, 1), 'TIME': (3505, 0), 'A_MONTH': (3505, 1), 'PLURAL': (3505, 2), 'POPULAR': (3505, 3),
    'PERCENT': (3505, 4), 'SCORE': (3508, 0), 'HOLD': (3528, 0),
    'WELL': (4010, 0), 'TAKEN': (4020, 0), 'QUARTER': (4020, 1), 'M_MONTHS': (4020, 2), 'HALF': (4030, 0), 'WHOLE': (4040, 0),
    'A_MILLION': (4050, 0), 'BETTER': (4050, 2),
    'STREET_1': (7045, 0), 'STREET_2': (7045, 1), 'AVENUE_1': (7097, 0), 'AVENUE_2': (7097, 1), 'MANOR_1': (7270, 0), 'MANOR_2': (7270, 1),
    'OFFICES_1': (7360, 0), 'OFFICES_2': (7360, 1),
    'ENTER': (9001, 1), 'INTRO_1': (9301, 0), 'INTRO_2': (9302, 0), 'INTRO_3': (9303, 0), 'LUCK': (9304, 0),
    'SPECIALIZE': (9320, 0), **{f'KIND_{n}': (9330, n - 1) for n in range(1, 10)}, 'SELECT_19': (9333, 0),
    'MARKET': (9400, 1), 'SELL': (9400, 2), 'OFFERS': (9417, 0), **{f'OFFER_{n}': (9417, n) for n in range(1, 6)},
    'OUTRIGHT': (9420, 0), 'NONE_OK': (9420, 1), 'SELECT_05': (9421, 0), 'YES_NO': (9552, 0),
}
# Headings in letters of two rows: the upper row, and the lower one is the next string
HEADS = {'MILLIONAIRE': (10, 1), 'COMPANY': (105, 1), 'NEWS': (300, 1), 'WORK': (405, 1), 'HARRY': (452, 0), 'IDEAS': (502, 0),
         'MARKETING': (555, 1), 'LOANS': (605, 1), 'CHART': (710, 1), 'BANKRUPT': (2162, 0), 'SCORE_HEAD': (3502, 0)}


def main():
    lines = basic.lines(basic.tape())
    out = []

    def find(line, n):
        return basic.strings(*lines[line])[n]

    for name, (line, n) in TEXTS.items():
        at, s = find(line, n)
        if any(v < 32 or v > 127 for v in s):
            sys.exit(f'{name} is not a text')
        if name.startswith('SELECT_'):          # these stand in the middle
            at, s = at + len(s) - len(s.lstrip()), s.strip()
        out.append((name, at, len(s)))
    # two that are a part of a string
    at, s = find(9300, 0)
    k = min(i for i in range(len(s)) if s[i:i + 5].isalpha())
    out.append(('INTRODUCTION', at + k, len(bytes(s[k:]).split(b'\x10')[0].split(b'\x8a')[0])))
    at, s = find(9400, 0)
    out.append(('SELL_HEAD', at + len(s) - len(s.lstrip()), len(s.strip())))
    at, s = next((a, v) for a, v in basic.strings(*lines[7445]) if v.strip().isascii() and len(v) == 15 and v.strip())
    out.append(('SIGN', at + 1, len(s) - 2))
    heads = []
    for name, (line, n) in HEADS.items():
        (at, s), (low, t) = find(line, n), find(line, n + 1)
        k, e = len(s) - len(s.lstrip()), len(s.rstrip())
        e += (e - k) & 1
        heads.append((name, at + k, low + k, e - k))
    path = os.path.join(basic.TOP, 'src', 'texts.h')
    with open(path, 'w') as f:
        f.write('/* Written by tools/map/texts.py: each text of the original, as its offset in the BASIC\n * program and its length. A heading has two rows: the offset of each, and the length. */\n')
        f.write('#ifndef TEXTS_H\n#define TEXTS_H\n\n')
        for name, at, n in out:
            f.write(f'#define T_{name} {at}, {n}\n')
        f.write('\n')
        for name, at, low, n in heads:
            f.write(f'#define H_{name} {at}, {low}, {n}\n')
        f.write('\n#endif\n')
    print(len(out), 'texts,', len(heads), 'headings; the longest', max(n for _, _, n in out))


if __name__ == '__main__':
    main()
