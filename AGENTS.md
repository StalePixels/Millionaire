# Millionaire

A NEX program for the ZX Spectrum Next, written in C for z88dk with zsdcc. It uses
the framework at `lib/gitinit2gameshit` (the `sp_` functions).

## Where to read

- The framework's `README.md`, then `docs/tools.md` and `docs/getting-started.md`.
- One doc per library folder in the framework's `docs/`. Read a folder's doc
  before you call its functions: it gives each function's arguments, the MMU
  slots and registers it changes, the library functions it calls, and where it
  may be linked.

## How this project is built

- `Makefile` is the hand-written build. It includes `banks.mk`.
- `banks.mk` belongs to `sp.py`. Do not edit it; run `sp.py` to change it.
- `src/main.lst` lists the files compiled into main memory. Each bank has
  `src/<bank>/<bank>.lst`. Paths in a `.lst` are relative to the `.lst`.
  A line `@path.lst` takes in another list; `sp.py lib add` writes one for a
  library function with a list of its own (the framework's docs/tools.md).
- `make` builds `build/debug/Millionaire.nex`. `make release` builds `build/release/Millionaire.nex`,
  with zsdcc's slower, deeper register allocator search. Each type builds only
  what changed in its own folder: change type without `make clean`.

## Use sp.py, not hand edits

`sp.py` is `lib/gitinit2gameshit/tools/sp.py`. Run it from this directory.

- `sp.py bank add NAME NUMBER` makes a 16K bank and adds it to `banks.mk`.
  `sp.py bank add NAME PAGE --page` makes an 8K page instead.
- `sp.py bank list` shows main memory and the banks, with their files.
- `sp.py lib add FUNCTION BANK` adds a library function, and every library
  function it calls, to a list. `BANK` is a bank name, a bank number, a page
  name, or `main`. Read its warnings: they quote the doc rules about where the
  function may be linked.
- `sp.py core set VERSION` states the core version the project requires, for
  example 3.03.03. A framework folder that needs a newer core stops the build.
- `sp.py check` compiles every framework file.
- `sp.py size` lists the bytes that each bank and page uses and has free, after
  a build. With a bank or page name, or `main`, it lists what is in it.
- `sp.py trk compile SONG.spm --out FILE` compiles a song for the music player,
  the framework's `tracker` folder (`docs/tracker.md`).

Your own `.c` files go in the `.lst` of the bank, or of main memory, where they
belong. Code in a bank runs at 0xC000; call it from main memory with `sp_far16`
or `sp_far16_ptr`. Code in a page runs at 0xC000 too; call it with `sp_far8` or
`sp_far8_ptr` (see the framework's `docs/mem.md`).

## The original game

The program reads its graphics and data from the original files on the SD card.

**Nothing of the original goes into git, the NEX or a release zip**: no code, no
data, no picture made from it. `.gitignore` covers the original files and the
finished PNGs. Masks and palettes are tracked.

- `game.cfg` has the original files, their size and CRC32, the server, the
  start-up screen's text and colours, and the place of the loading screen.
  `tools/config.py` checks it and writes `src/config.h`.
- A `.z80` file is unpacked to RAM at start-up, from its `page` in `game.cfg` on.
  A place in it is a place in the unpacked memory, in every table, tool and call.
  `tools/originals.py` gives the tools those bytes.
- `src/spooge.h` has the memory plan, the results and the start-up.
- `src/disk/disk.h` is the interface for the game: load a group of pictures and
  its data, load a palette, find a picture, read any bytes of an original file.
- `gfx/pictures.json` has the tables of the pictures and the data.
  `tools/pack.py` writes `src/disk/pics.h` and `src/disk/regions.h` from it.
  `gfx/README.md` describes the tables, the masks and `tools/masks.py`.
- `spooge.mk` has the build rules for all of these. The `Makefile` includes it.

Do not edit `src/config.h`, `src/disk/pics.h` or `src/disk/regions.h`: `make`
writes them. A change to the tables can change the numbers in them.

The pages `boot` (40) and `disk` (41) run at 0xC000. Main memory calls them with
`sp_far8` and `sp_far8_ptr`, and a request or a file name for them is in main
memory. The start-up runs with interrupts off. `src/boot/net.lst` has the
network functions, and `make` leaves it out when no file has an `nbn_path`.

RAM from page 48 up is the game's. `gfx/pictures.json` gives out the pages that
the original's data and pictures use, and `game.cfg` those of a `.z80`.
`src/spooge.h` has the ones below.

## This game

`docs/map.md` describes the original: its data, its rules and its faults. `tools/map/map.json` has every item. `tools/map/items.py` writes it, and `tools/map/check.py` decodes it.

| Place | What is there |
|---|---|
| `src/main.c` | the start, the title, then one game after another |
| `src/rules/` | bank 16: `game.c` the questions of a game in their order, `month.c` what each answer does, `sums.c` the sums of the Spectrum's ROM. `state.c` is in main memory |
| `src/rules/ui.h` | what the rules ask of the screens |
| `src/calls.c` | main memory: from the rules to the screens, and the questions |
| `src/view/` | bank 17: `screens.c` each screen, `draw.c` Layer 2 and letters, `moving.c` the sprites |
| `src/splash/` | bank 22: the Stale Pixels splash, the first thing that `main` calls. Its bank is free after it |
| `src/sys.c`, `keys.c`, `sound.c` | main memory: the interrupt and the time, the keyboard, the AY |

`src/game.h` has the table of pages.

- **Rules never draw.** They compile on any computer, and `test/rules` compares them with the original. Run it after each change of `src/rules`. The order of the random numbers is part of the rules.
- **A tick is 1/50 second.** `tick()` moves the sprites and waits. At 60 Hz the interrupt leaves out one in six.
- **Texts are not in the source.** `text(T_NAME)` prints a text of the original by its place. A new one goes in the table of `tools/map/texts.py`, which writes `src/texts.h`.
- **The tape is a constant.** The start-up checks its size and CRC32, so all places are fixed.
- **MMU2 and MMU3 are windows.** Each function that uses one maps it first. Before a read of the card, MMU3 has page 11.
- **A key counts once.** `key_wait` waits until the keyboard is free. The original takes a key that stays down for the next question too.

### The pictures

`tools/art/` paints everything from nothing: `houses.py`, `bands.py` (the screens with a panel), `full.py`, `people.py`, `sprites.py`, with `kit.py` as the brushes. `scenes.py` packs them to `data/scenes.bin` and writes `src/scenes.h` and `src/view/patterns.h`. `sheet.py OUT NAME ...` shows scenes side by side.

- Whole pixels, flat ramps, colours of the Next only. No dither and no smoothing.
- The first 80 indexes of each scene are the inks of the texts, 8 rows of a letter for each. `src/view/view.h` has their names.
- A scene has its texts drawn over it, and `PAGE_CLEAN` has it without them. `scene_again` takes the texts off.
- The loading screen is painted over the original's, with a mask: `tools/art/loading.py`, then the two commands in its first lines.

### The sound

`sound.c` has the notes of the original's BEEP lines and of its telephone, with a second voice, on the first AY.

### What is not as in the original

- News that does not fit goes on a second page. The original scrolls.
- The answers of the 20 points stand beside each part.
- The pictures stay for a moment, and a key ends them.
- BREAK does nothing.

### z88dk

An `int32_t` minus 16 bits, or minus an entry of a table, can lose bits 16 to 23, in the release only. Add a negative number instead. `test/asm.py` finds the places.
