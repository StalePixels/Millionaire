"""The BASIC program of the original: its lines and the strings in them."""
import glob
import os

TOP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROGRAM, PROGRAM_SIZE = 12068, 32097        # in the file
CODE, CODE_SIZE, CODE_ADDRESS = 7173, 4864, 60672
SCREEN = 230


def tape():
    with open(glob.glob(os.path.join(TOP, 'original', '*.tzx'))[0], 'rb') as f:
        return f.read()


def lines(data):
    """{number: (offset of the text in the program, its bytes)}. Some numbers are not in order."""
    out, at, p = {}, 0, data[PROGRAM:PROGRAM + PROGRAM_SIZE]
    while at < len(p):
        n, size = p[at] << 8 | p[at + 1], p[at + 2] | p[at + 3] << 8
        if n > 9999:                        # the variables
            break
        out[n] = (at + 4, p[at + 4:at + 4 + size])
        at += 4 + size
    return out


def strings(at, body):
    """[(offset in the program, bytes)] of a line"""
    out, i = [], 0
    while i < len(body):
        if body[i] == 0x0E:
            i += 6
        elif body[i] == 0xEA:               # REM
            break
        elif body[i] == 0x22:
            k = body.index(0x22, i + 1)
            out.append((at + i + 1, body[i + 1:k]))
            i = k + 1
        else:
            i += 1
    return out
