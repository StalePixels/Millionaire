#!/usr/bin/env python3
"""Compiles each C file of the game as the two builds do, and looks in the assembly for the
z88dk fault i32-minus-i16-byte2: a 32-bit subtraction with bits 16 to 23 from a flag."""
import concurrent.futures
import os
import re
import subprocess
import sys

TOP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = [os.path.join(d, f) for d in ('src', 'src/rules', 'src/view') for f in sorted(os.listdir(os.path.join(TOP, d))) if f.endswith('.c')]
# Here both numbers are below 65536, so the flag is right.
RIGHT = {'random_next'}
FAULT = re.compile(r'sbc\thl, ?\w\w\n\tsbc\ta, a\n\tld\t\w, ?a\n(?:\t.*\n){0,2}\tsbc\ta')


def one(job):
    name, deep = job
    out = os.path.join('build', 'art', f'{os.path.basename(name)}{deep}.asm')
    r = subprocess.run(['docker', 'run', '--rm', '-v', f'{TOP}:{TOP}', '-w', TOP, 'z88dk/z88dk:latest', 'zcc', '+zxn', '-vn', '-startup=1', '-clib=sdcc_iy',
                        '-SO3', '--opt-code-size', *(['--max-allocs-per-node200000'] if deep else []), '-Isrc', '-Ilib/gitinit2gameshit/src', '-a', name, '-o', out],
                       capture_output=True, text=True)
    if r.returncode:
        return [f'{name}: {r.stderr}']
    with open(os.path.join(TOP, out)) as f:
        text = f.read()
    where = [re.findall(r'\n_(\w+):', text[:m.start()])[-1] for m in FAULT.finditer(text)]
    return [f'{name} ({"release" if deep else "debug"}): in {w}' for w in where if w not in RIGHT]


os.makedirs(os.path.join(TOP, 'build', 'art'), exist_ok=True)
with concurrent.futures.ThreadPoolExecutor(6) as pool:
    found = sum(pool.map(one, [(f, d) for f in FILES for d in (0, 1)]), [])
print('\n'.join(found) or f'{len(FILES)} files: none')
sys.exit(bool(found))
