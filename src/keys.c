/* The keyboard: digits, Y, N and ENTER, as INKEY$ gives them to the original. */
#include <stdint.h>
#include <z80.h>

#include "game.h"

/* The keys of a half row, from bit 0. 1 is a key that the game does not know. */
static const uint8_t rows[8][6] = {
    { 0xFE, 1, 1, 1, 1, 1 },
    { 0xFD, 1, 1, 1, 1, 1 },
    { 0xFB, 1, 1, 1, 1, 1 },
    { 0xF7, '1', '2', '3', '4', '5' },
    { 0xEF, '0', '9', '8', '7', '6' },
    { 0xDF, 1, 1, 1, 1, 'Y' },
    { 0xBF, KEY_ENTER, 1, 1, 1, 1 },
    { 0x7F, 1, 1, 1, 'N', 1 }
};

uint8_t key_now(void)
{
    uint8_t n, k, down, found = 0;

    for (n = 0; n != 8; ++n) {
        down = ~z80_inp((uint16_t)rows[n][0] << 8 | 0xFE) & 0x1F;
        for (k = 1; down; ++k, down >>= 1)
            if (down & 1) {
                if (found)
                    return 1;           /* two keys are none of them */
                found = rows[n][k];
            }
    }
    return found;
}

uint8_t key_wait(void)
{
    uint8_t k;

    while (key_now())
        tick();
    while (!(k = key_now()))
        tick();
    return k;
}
