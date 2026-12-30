/* What the parts of the program share: the pages, main memory, and the calls into the
 * banks. The rules are in rules/rules.h, and docs/map.md has the original. */
#ifndef GAME_H
#define GAME_H

#include <stdint.h>
#include <arch/zxn.h>

#include "mem/mem.h"
#include "spooge.h"
#include "bank.h"
#include "scenes.h"
#include "texts.h"

/* --- pages above 11 ---------------------------------------------------------
 *
 * 18 to 27     Layer 2, 320 x 256
 * 28, 29       SPO/OGE: where the files are on the card
 * 32, 33       bank rules (16)
 * 34, 35       bank view (17)
 * 40 to 42     SPO/OGE: pages boot and disk, and the index of the pictures
 * 44, 45       bank splash (22), until splash_show returns. Free after it
 * 48 to 51     the BASIC program of the original
 * 52           its letters, from its address 0xED00, and the ROM's
 * 54 to 63     the scene with nothing on it
 * 64 to 79     data/scenes.bin
 */
#define BANK_RULES    16
#define BANK_VIEW     17
#define BANK_SPLASH   22
#define PAGE_L2       18
#define PAGE_PROGRAM  48
#define PAGE_LETTERS  52
#define PAGE_CLEAN    54
#define PAGE_SCENES   64

#define VIEW          SP_BANK16(BANK_VIEW)
#define RULES         SP_BANK16(BANK_RULES)

/* The windows. Each function that uses one maps it first, and nothing expects to find it
 * as it was. Before a read of the card, MMU3 has page 11. */
#define WIN_A         0x4000        /* MMU2 */
#define WIN_B         0x6000        /* MMU3 */

/* --- main memory: sys.c ----------------------------------------------------
 * A tick is 1/50 second, at 60 Hz too. */
void load_all(void);                /* the original's data and the scenes, once */
extern uint8_t load_bad;
void sys_start(void);
void tick(void);                    /* moves the sprites, and waits for the next tick */
void ticks_wait(uint16_t n);
uint8_t ticks_or_key(uint16_t n);   /* 1: a key ended it */
extern volatile uint16_t frames;
uint16_t random_seed(void);

#define SPRITES       40
extern uint8_t sprite_bytes[SPRITES * 5];

/* --- main memory: keys.c ---------------------------------------------------*/
#define KEY_ENTER     13
uint8_t key_now(void);              /* '0' to '9', 'Y', 'N', KEY_ENTER, 1 for another key, or 0 */
uint8_t key_wait(void);             /* a new key: one that is held does not count again */

/* --- main memory: sound.c --------------------------------------------------*/
enum { SOUND_KEY, SOUND_MONTH, SOUND_WRONG, SOUND_DEAL, SOUND_BELL, SOUND_BROKE, SOUND_RICH_1, SOUND_RICH_2, SOUND_RICH_3, SOUND_RICH_4 };
void sound_start(void);
void sound(uint8_t n);
void sound_frame(void);             /* from the interrupt */

/* --- bank view -------------------------------------------------------------*/
void *view_start(void);
void *view_show(void);              /* what show_what and show_arg say: ui.h */
extern uint8_t show_what, show_arg, scene_shown;
extern uint16_t scene_ticks;
extern uint8_t phone_ring, phone_up;
void *view_tick(void);              /* fills sprite_bytes. tick calls it */
void *view_news_more(void);         /* the next page of the news. 0: that was all */

#define CALL(bank, f) sp_far16(f, bank)

#endif
