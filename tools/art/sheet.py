"""sheet.py OUT NAME ...: the scenes, twice as large, side by side, to look at."""
import importlib
import os
import sys

from PIL import Image

sys.dont_write_bytecode = True
MODULES = ('houses', 'bands', 'full')


def scenes():
    out = {}
    for m in MODULES:
        if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m + '.py')):
            out.update(importlib.import_module(m).SCENES)
    return out


if __name__ == '__main__':
    have = scenes()
    ims = [have[n]().im.resize((640, 512), 0) for n in sys.argv[2:]]
    cols = min(2, len(ims))
    out = Image.new('RGB', (650 * cols, 522 * ((len(ims) + 1) // cols if cols > 1 else 1)))
    for n, im in enumerate(ims):
        out.paste(im, (n % cols * 650, n // cols * 522))
    out.save(sys.argv[1])
