# The original

Millionaire, by John Hunt for Incentive Software, 1984, for a 48K Spectrum. This page says where its things are and how it plays. `tools/map/map.json` has every item with its place, and `tools/map/check.py` decodes them from the player's file.

## The file

`Millionaire (Currys).tzx` has blocks at the speed of the ROM. Nothing is packed or changed.

| What | Place | In the Spectrum |
|---|---|---|
| a loader in BASIC | `70:129` | |
| the loading screen | `230:6912` | 0x4000 |
| the letters and the UDGs | `7173:4864` | 0xED00 |
| the game, a BASIC program | `12068:32097` | |

The game is all BASIC. The one piece of machine code is in the REM of line 1. A text has a fixed place in the program, and `tools/map/texts.py` writes these places to `src/texts.h`.

There are four sets of letters. `POKE 23607` chooses one: 239 for the headings, where a letter has four parts, 243 for handwriting, 247 for bold and 251 for wide letters. 60 is the ROM's own. In all of them the character 96 is the pound sign. Line 9010 makes the UDGs from DATA, and the houses are printed with them.

The numbers 0 to 10 are the variables `n0` to `n10`, and `z0` to `z10`.

## Numbers

BASIC's numbers have 32 bits. The ROM rounds a product. It rounds a quotient only when the bits of the first number are not below those of the second. `src/rules/sums.c` does the same, because the game rounds down so often that the last bit can change a result.

`RND` is the ROM's: `seed = (seed + 1) * 75 mod 65537 - 1`, and the number is seed / 65536. The seed comes from the frame counter when a game starts. "Below n" on this page is `INT (RND * n)`.

## Variables

| Original | `game_t` | What it is |
|---|---|---|
| `ass` | `cash` | total assets, 500 at the start |
| `st`, `st1` | `programs`, `programs_shown` | programs for sale: now, and when the company screen showed. 1 at the start |
| `sale` | `fame` | popularity, 10 at the start |
| `spec` | `appeal` | sales for each program and each point of fame |
| `pc` | `fade` | percent that the appeal loses each month |
| `dup2`, `dup`, `dp` | `stock`, `made`, `copy_price` | tapes, the last order, pence for a copy |
| `ms`, `ts`, `msmm` | `sold`, `sold_all`, `sold_most` | sales |
| `ex` | `rates` | costs of a month, 80 at the start |
| `prof` | `price_cut` | 2.6 pounds for a tape, 2.2 after the cut |
| `bor2`, `int2` | `debt`, `interest` | |
| `crime`, `tx`, `mill` | `crime`, `enquiry`, `rich` | |

## Before the first month

1. The kind of program (line 9320) sets the appeal: a least value plus a random part, which has a fraction. Without a kind, 24 plus up to 10. Arcade 35, adventure 26, board, education and other 20, management and wargame 17, each plus up to 10. Business and utility 15 plus up to 20.
2. 20 points for four parts, from 1 to 8 each (line 50). With another sum, all four again.
   - Well written, and presentation: below 3 costs 1 fame, below 2 one more.
   - Ideas, and interest: below 2 costs 5 fame and adds 10 fade, below 4 costs 2 and adds 5, below 6 costs 2 and adds 2. These add up. Above 6 takes 6 from the fade, above 7 another 4.
3. Offers for the program (line 9400), from five companies. In the order of the random numbers: v is fame × (5 + below 8) × 5, z is fame × (1 + below 10) × 4, c is fame × (3 + below 10) × 3, b is fame × (2 + below 10) × 4.5, a is fame × (4 + below 10) × 3.5. The menu has them as v, c, z, b, a. A sale takes one program from the market.

## A month

In this order (line 2001):

1. The house and the rates, by the assets. From 250000 the park, 1500, and one more rich month. From 100000 the offices, 1000, and the count of rich months is 0 again. From 50000 the manor, 400. From 25000 the avenue, 200. Below that the terrace, and the rates stay as they were.
2. The company screen. The month goes on by one, and the sales of the last month leave the stock.
3. The fame gets limits of 3 and 17.
4. The chart. It has 12 months, then starts again. A row is 100 tapes, 200 from 1600 sales, 400 from 3200, 600 from 6000 and 800 above 9000. The scale changes only when the sales are not below the most so far.
5. The loans, when there is a debt.
6. The news.
7. The work.
8. The ideas that are left. Each works once. A number that is used ends the question too.
9. The marketing, when the company screen showed a program.
10. In December, 20 points again, with all their effects.
11. The sales.

When the assets are -100 or less after the loans, the news, a deal or an idea, the rest of the month does not happen.

### News

Four random numbers come first: Christmas, below 3. The fair, below 3. A rare event, 1 + below 30. One that the game never uses. Then the news in this order. "End" means that no other news comes.

- June 1985: the price cut. End. June 1986: fade +5, fame -4. End.
- A crime. End. Stolen goods: 10000, fame -10, fade +20. Copyright: 5000, fame -3, 2 programs. Both: 50000, but no line sets this one.
- December: good (fame +4), poor (-5) or average.
- April and August: a fair, poor (-4), average or record (+2).
- Fame above 17: good words in the magazines, fame +1. Below 6: no coverage. Above 13: a small article.
- Assets from 10000: 1 + below 30. 3 is computers for 5000, 25 furniture for 2000, 20 the best program (fame +10), 15 repairs for 4000. Each is an end.
- Assets from 50000: a tax of 10000 + below 5000, when below 50 gives 9.
- Rare event 8: rumours, fame -8. Rare event 5, from January to April: bad weather, fame -10.
- Assets from 50000: 1 + below 45. 1 equipment 12000. 2 the manager takes 25000, once. 3 staff 4000. 4 repairs 6500. 5 bugs, 5000, fame -15, one program. 6 praise, fame +10. 7 the office 16500. 8 half of the programs go, fame +5. 9 a fair of its own for 20000, fame +10.
- Assets from 100000, with no enquiry in the last 12 months, by the same number: 20 is a tax enquiry, 39000 and fame -7. 25 adds 250 to the rates.

### Work, Harry, ideas

Programming adds a program. The retailers add 3 fame. A conversion adds a program and takes 1 fame. The bank is as in step 5. Selling out ends the game.

Harry has one of four offers: 5000 tapes for 750, two programs for 350 (fame +8), five programs for 750, or nothing. After five programs, 1 in 4 is a copyright crime. After two or five programs, 1 in 6 is stolen goods. The news of the next month has the crime.

| Idea | Costs | Fame |
|---|---|---|
| booklet | 3000 | 7 |
| articles | 0 | 8 |
| second program | 4000 | 9 |
| reviews | 0 | 3 |
| television | 5000 | 14 |

### Marketing

Advertising for 0, 100, 250, 500, 1000, 2500, 5000 or 10000 changes the fame by -5, -2, -1, 0, 2, 4, 8 or 12. A copy costs 50 (fame -2, fade +1), 75 (fame -1), 100, or 150 pence (fade -1). Then 100, 250, 500, 1000, 2500 or 5000 copies. The cost is rounded up to a whole pound.

### Loans

1000 a month, plus 100 of interest. When the player does not pay, a tenth of the debt is added to the interest. Paying ends the visit.

### Sales

1. More than 24 programs: fade +1. The fade stays from 0 to 60. In December from 1986 on, +2 after that.
2. The appeal loses that percent, rounded down to a whole number.
3. When the company screen showed a program: the fame gets limits of 1 and 20. The sales are fame × appeal × programs, rounded down, and not more than the stock. The assets get 2.6 or 2.2 pounds for each.
4. The rates.
5. From 1985: with 1 in 3, a twelfth of the programs goes.

## The end

Bankrupt: assets below -100, or a debt with interest of more than 10000 above the assets. A win: more than two rich months. The game then guesses 1.5 times the months for 500000 and 2.1 times for a million.

The score is assets / 250000 × 80 + fame, rounded down, from 0 to 100.

## Faults

The new game has them too.

- A refused loan still adds to the debt and gives no money.
- With no program on the market, the sales of the month before stay, and leave the stock again.
- A score of exactly 100 shows as 0.
- The question for the number of copies names 1 to 6, and also takes 0.
- With assets of exactly -100 the month ends early and the game goes on.

## Sound

`BEEP` for each key (0.019 seconds, 34.5 semitones above middle C), 11 notes of 0.05 seconds from -20 to 20 for a new month, half a second at -12 for a wrong sum, 45 to 50 for a deal, one second each for 0, 8, 16 and so on to 56 when bankrupt, and one second each at 0, 12, 24 and 40 for the million.

The telephone is the code of line 1: 12 times two short tones of 1901 Hz, some 0.4 seconds. It rings twice, 0.24 seconds apart, waits 2.1 seconds, and does so three times.
