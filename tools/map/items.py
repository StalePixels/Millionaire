#!/usr/bin/env python3
"""Writes tools/map/map.json: every part of the original with its place in the file. The
lines of the BASIC program are items of their own, with what they do."""
import json
import os
import sys

sys.dont_write_bytecode = True
import basic  # noqa: E402

# From the first line of each part: its group and what it does
PARTS = [
    (1, 'title/ring', 'the sound of the telephone: machine code at 23760, for RANDOMIZE USR'), (4, 'title', 'the title, with three rings'),
    (50, 'quality', '20 points for four parts, and what they do to fame and fade'), (86, 'unused/e', 'no line comes here'),
    (92, 'unused/h', 'no line comes here'), (101, 'company', 'the screen of the company: the next month starts'),
    (300, 'news', 'the news'), (405, 'work', 'what to do this month'), (452, 'harry', 'Honest Harry'), (501, 'ideas', 'five ideas, each once'),
    (555, 'marketing', 'advertising and copies'), (605, 'loans', 'debts'), (700, 'chart', 'the sales of 12 months'),
    (2001, 'month', 'the order of a month, and the sales at its end'), (3502, 'score', 'the score'), (3520, 'phone', 'the telephone after a game'),
    (4000, 'million', 'the end of a player who wins'), (7005, 'house/terrace', 'below 25000'), (7055, 'house/avenue', 'from 25000'),
    (7205, 'house/manor', 'from 50000'), (7305, 'house/offices', 'from 100000'), (7405, 'house/park', 'from 250000'),
    (9001, 'start', 'the values at the start, and the UDGs'), (9300, 'start/questions', 'introduction, kind of program, first sale'),
    (9550, 'ask/yes', 'Y or N'), (9600, 'ask/enter', 'ENTER'), (9700, 'unused/input', 'no line comes here'), (9800, 'ask/digit', 'a digit from ln to hn'),
    (9850, 'harry/deal', 'the deal'), (9900, 'unused/loader', 'a loader of its own, from before this tape'), (9960, 'start/numbers', 'n0 to n10 and z0 to z10, which stand for 0 to 10'),
]


def main():
    d = basic.tape()
    items = []

    def add(id, kind, at, n, used, **more):
        items.append(dict(id=id, kind=kind, pieces=[dict(file=1, offset=at, length=n)], used_by=used, **more))

    add('tape/start', 'container', 0, 40, 'TZX header and a text of the tool that made it')
    at = 40
    names = ['loader-header', 'loader', 'screen-header', 'screen', 'letters-header', 'letters', 'program-header', 'program']
    for name in names:
        n = d[at + 3] | d[at + 4] << 8
        add(f'tape/{name}-start', 'container', at, 6, 'block header and flag')
        body = at + 6
        if name.endswith('header'):
            add(f'tape/{name}', 'header', body, n - 2, 'the ROM')
        elif name == 'loader':
            add('tape/loader', 'basic', body, n - 2, 'CLEAR, then LOAD for the other parts')
        elif name == 'screen':
            add('loading/screen', 'screen', body, 6912, 'the loader', address='0x4000')
        elif name == 'letters':
            for id, first, size, kind, used in (
                    ('unused/before-letters', 0xED00, 0x300, 'unknown', 'no line reads it'),
                    ('letters/head', 0xF000, 0x300, 'font', 'POKE 23607,239: headings, each letter in four parts'),
                    ('letters/gap1', 0xF300, 0x100, 'unknown', 'nothing'), ('letters/hand', 0xF400, 0x300, 'font', 'POKE 23607,243: Harry'),
                    ('letters/gap2', 0xF700, 0x100, 'unknown', 'nothing'), ('letters/bold', 0xF800, 0x300, 'font', 'POKE 23607,247'),
                    ('letters/gap3', 0xFB00, 0x100, 'unknown', 'nothing'), ('letters/round', 0xFC00, 0x300, 'font', 'POKE 23607,251'),
                    ('letters/gap4', 0xFF00, 0x58, 'unknown', 'nothing'), ('letters/udg', 0xFF58, 0xA8, 'udg', 'the UDGs. Line 9010 writes 20 of them again from its DATA')):
                add(id, kind, body + first - 0xED00, size, used, address=f'0x{first:04X}')
        else:
            lines = basic.lines(d)
            for k, (line, (a, text)) in enumerate(lines.items()):
                part = [p for p in PARTS if p[0] <= line][-1]
                add(f'{part[1]}/{line}', 'line', basic.PROGRAM + a - 4, len(text) + 4, part[2], line=line)
            end = a + len(text)
            if end < basic.PROGRAM_SIZE:
                add('tape/program-end', 'unknown', basic.PROGRAM + end, basic.PROGRAM_SIZE - end, 'after the last line')
        add(f'tape/{name}-sum', 'container', at + 5 + n - 1, 1, 'the checksum')
        at += 5 + n
    with open(os.path.join(basic.TOP, 'tools', 'map', 'map.json'), 'w') as f:
        f.write('[\n' + ',\n'.join(json.dumps(i) for i in items) + '\n]\n')
    print(len(items), 'items')


main()
