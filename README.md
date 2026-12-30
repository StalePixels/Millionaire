# Millionaire

Millionaire, the software house management game that John Hunt wrote for Incentive Software in 1984, on the ZX Spectrum Next. It is the same game with a new engine: each screen has a painted picture in up to 256 colours, the company moves from a terraced house to a park of its own, and Honest Harry has a face. It is made with [SPO/OGE](https://github.com/StalePixels/SPOOGE).

It plays your own copy of the original. The texts, the letters and the loading screen come from that file, and the game does nothing without it.

<img src="docs/screenshots/title.png" width="320" height="256" alt="The title: a red telephone rings between piles of money"> <img src="docs/screenshots/harry.png" width="320" height="256" alt="Honest Harry opens his coat, with tapes inside, and makes an offer"> <img src="docs/screenshots/manor.png" width="320" height="256" alt="Software Inc. in the old manor house">

## Get the game

The game is on SPUN, the Next's package manager: [Millionaire Enhancer](https://spun.nextbestnetwork.com/catalogue/uhtnd5). On a Next with SPUN:

```
.spun get uhtnd5
```

Or download the [zip](https://spun.nextbestnetwork.com/catalogue/uhtnd5/download) and copy its files to a folder on the SD card. The game's page is [www.stalepixels.com/dev/spooge/millionaire](https://www.stalepixels.com/dev/spooge/millionaire/).

## What you need

- A ZX Spectrum Next, with 1 MB or 2 MB.
- The original, `Millionaire (Currys).tzx`, 44166 bytes with CRC32 `BE2B7F62`, in the folder of `Millionaire.nex`. When it is not there and the Next has WiFi, the game downloads it at the first start.

## How to play

You have a program and 500 pounds. Each month you decide what to work on, how much to advertise and how many tapes to copy. Stay at 250000 pounds for three months and you are on your way to the million.

| Key | What it does |
|---|---|
| 0 to 9 | chooses an option, or gives points |
| Y, N | yes and no |
| ENTER | goes on |
| any key | ends the Stale Pixels splash, the telephone, the picture of the house and the bankrupt screen early |

To end a game, choose "Sell out" as the work of the month. The score comes after it.

## Build it

You need git, GNU make, Python 3.9 or later, and Docker with the image `z88dk/z88dk:latest`.

```
git submodule update --init
make release
```

The result is `build/release/Millionaire.nex`. The build does not need the original.

## Licence

The framework in the program, Git Init to Games Hit, is Copyright (c) 2026 Xalior/Stale Pixels, under the [MIT licence](https://github.com/StalePixels/gitinit2gameshit/blob/main/LICENSE).
