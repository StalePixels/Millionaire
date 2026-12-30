# Tests

They need the original in `original/`.

| Variable | What it is |
|---|---|
| `MILL_ROM` | the 16K ROM of a 48K Spectrum |
| `MILL_TAPE` | the original, when it is not in `original/` |
| `MILL_ORIGINAL` | the same, for `leaks.py` |
| `HARNESS` | the folder of the pinesy harness |
| `MILL_BUILD` | `debug` or `release`, the build to test |

## The rules against the original

```
test/rules/run.sh 1 120
```

A player that chooses at random plays a game for each number. `rules/original.c` runs the original's BASIC in the Spectrum's ROM on this computer, and `rules/replay.c` plays the same keys with `src/rules`. They compare all variables and the random seed at each question. Half of the games start rich, to reach the late months. The script first compares the sums of `src/rules/sums.c` with the ROM's calculator.

## The program on the Next

```
python3 test/next/play.py 41 500 4
```

The arguments are the seed, the money at the start, and the way of the player. It plays a whole game with the NEX on the emulated Next, and compares the state in its memory with the rules at each question.

`test/next/run.sh NAME [SEED] [CASH]` runs a scenario of that folder: `tour` (seed 3) for all screens of a short game, `house`, `million` (400000), `sounds` (seed 2), and `splash`. `next/missing.scn` has no tape and no WiFi, and `next/nbn.scn` downloads the tape at real speed. Give these two to the harness with `MILL` as the folder of this project.

## The compiler

`test/asm.py` looks for a fault of z88dk in the code of each file: a 32-bit subtraction that takes bits 16 to 23 from a flag. The debug build can be right where the release is not, so test both.

## What others get

`test/leaks.py` looks for the original in the NEX and in every file that git would take.
