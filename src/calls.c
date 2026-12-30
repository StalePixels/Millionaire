/* From the rules to the screens. A bank cannot call another one. */
#include <stdint.h>

#include "game.h"
#include "rules/rules.h"
#include "rules/ui.h"

uint8_t show_what, show_arg;
uint8_t scene_shown;                    /* for the tests: 0x80 and the screen that is complete */
/* What moves: view/moving.c */
uint16_t scene_ticks;                   /* since the scene came */
uint8_t phone_ring, phone_up;

uint16_t seed_fixed;                    /* a test puts a seed here */

void show(uint8_t what, uint8_t arg)
{
    show_what = what;
    show_arg = arg;
    scene_shown = 0;
    if (what == SHOW_KIND)                  /* the original's RANDOMIZE */
        seed = seed_fixed ? seed_fixed : random_seed();
    CALL(VIEW, view_show);
}

/* The keys of a question, in ui.h's order. Other keys do nothing. */
static uint8_t answer(uint8_t least, uint8_t most)
{
    uint8_t k;

    for (;;) {
        k = key_wait();
        if (k >= least && k <= most)
            break;
    }
    sound(SOUND_KEY);
    return k;
}

uint8_t ask_digit(uint8_t least, uint8_t most) { return answer('0' + least, '0' + most) - '0'; }

uint8_t ask_yes(void)
{
    uint8_t k;

    do
        k = key_wait();
    while (k != 'Y' && k != 'N');
    sound(SOUND_KEY);
    return k == 'Y';
}

uint8_t ask_idea(void)
{
    uint8_t k;

    do
        k = key_wait();
    while (k != KEY_ENTER && (k < '1' || k > '5'));
    sound(SOUND_KEY);
    return k == KEY_ENTER ? 0 : k - '0';
}

void ask_enter(void)
{
    answer(KEY_ENTER, KEY_ENTER);
    while (show_what == SHOW_NEWS && CALL(VIEW, view_news_more))
        answer(KEY_ENTER, KEY_ENTER);
}
