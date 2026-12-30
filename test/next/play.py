#!/usr/bin/env python3
"""play.py SEED [CASH [WAY]]: a player that chooses at random plays a whole game with the
NEX on the emulated Next, and with the rules on this computer (test/rules/replay). The keys
are the same, and the state at each screen must be too.

HARNESS: the folder of the pinesy harness. MILL_BUILD: debug or release."""
import os
import re
import subprocess
import sys

TOP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOWS = ('TITLE INTRO KIND KINDS QUALITY QUALITY_BAD SELL OFFERS HOUSE COMPANY CHART LOANS NO_LOAN NEWS WORK HARRY DEAL IDEAS ADVERTS '
         'PENCE COPIES BANKRUPT SCORE MILLION PHONE').split()
HEAD = '''put $MILL/build/$MILL_BUILD/Millionaire.nex /MILL/MILL.NEX
put $MILL/build/next/tape.tzx /MILL/TAPE.TZX
autostart CD "/MILL"
autostart MOVE "TAPE.TZX" TO "Millionaire (Currys).tzx"
autostart .nexload MILL.NEX
no-network
mame -nothrottle
map $MILL/build/$MILL_BUILD/tmp/Millionaire.map
steps
limit 40
wait var _scene_shown 80
type {ENTER}
'''


def spaced(h):
    return ' '.join(h[k:k + 2] for k in range(0, len(h), 2))


def pages(news):
    """How many pages the stories take: news_page of src/view/screens.c"""
    with open(os.path.join(TOP, 'src', 'texts.h')) as f:
        size = {m[1]: int(m[2]) for m in re.finditer(r'#define T_(\w+) \d+, (\d+)', f.read())}
    with open(os.path.join(TOP, 'src', 'view', 'screens.c')) as f:
        table = f.read().split('stories[] = {')[1].split('};')[0]
    stories = [[size[t] for t in re.findall(r'T_(\w+)', v)] for v in re.findall(r'\{([^}]*)\}', table)]
    n, y = 1, 98
    for v in news:
        high = sum((k + 31) // 32 * 10 for k in stories[int(v)])
        if y + high > 232:
            n, y = n + 1, 98
        y += high + 12
    return n


def main():
    seed, cash, way = sys.argv[1], (sys.argv[2:] + ['500'])[0], (sys.argv[3:] + ['4'])[0]
    build = os.environ.get('MILL_BUILD', 'release')
    replay = os.path.join(TOP, 'build', 'test-rules', 'replay')
    keys = subprocess.run([replay, seed, 'auto', cash, way], capture_output=True, text=True, check=True).stdout[:400]
    lines = subprocess.run([replay, seed, keys, cash, 'shows'], capture_output=True, text=True, check=True).stdout.splitlines()
    out, asks = [HEAD], 0
    for line in lines:
        f = line.split()
        if f[0] == 'show':
            last = f[1:]
        else:
            # what the player sees when the program asks: the screen, the state, the random seed
            asks += 1
            shown = SHOWS[int(last[0])]
            out.append(f'wait var _scene_shown {int(last[0]) | 0x80:02x}\nready\ncheck var _g {spaced(f[3])}\n')
            if shown != 'INTRO':                # the program takes its seed after that screen
                out.append(f'check var _seed {spaced(f[2])}\n')
            key = {'E': '{ENTER}', 'Y': 'y', 'N': 'n'}.get(f[1], f[1])
            out.append('type ' + key * (pages(last[2:]) if shown == 'NEWS' else 1) + '\n')
    text = ''.join(out)
    name = f'play-{build}-{seed}-{cash}-{way}'
    path = os.path.join(TOP, 'build', 'next', name + '.scn')
    with open(path, 'w') as f:
        f.write(text)
    env = dict(os.environ, MILL=TOP, MILL_BUILD=build, MILL_SEED=seed, MILL_CASH=cash,
               MILL_MAP=os.path.join(TOP, 'build', build, 'tmp', 'Millionaire.map'),
               PINESY_HARNESS_PROBE=os.path.join(TOP, 'test', 'next', 'probe.lua'))
    r = subprocess.run([sys.executable, os.path.join(os.environ['HARNESS'], 'run.py'), path], capture_output=True, text=True, env=env)
    wrong = [v for v in (r.stdout + r.stderr).splitlines() if re.search('FAIL|^there|rror|needs', v)]
    print(f'{name}: {asks} questions, ' + ('the same' if r.returncode == 0 else 'NOT the same'))
    print('\n'.join(v[:600] for v in wrong[:6]), end='\n' if wrong else '')
    sys.exit(r.returncode)


main()
