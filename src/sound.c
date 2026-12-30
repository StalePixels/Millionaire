/* The sounds, on the first AY. Each plays the notes of the original's BEEP lines, for the
 * same time, with a second voice and a fall in volume. The bell is the telephone of the
 * tape's machine code: 1901 Hz, for 19 frames. The interrupt plays them. */
#include <stdint.h>
#include <arch/zxn.h>
#include <intrinsic.h>

#include "game.h"

/* A note: ticks, the periods of the two voices (1750000 / 16 / Hz), the volume at the
 * start, and how many ticks it takes to lose one step of volume. 0 ticks: the end */
typedef struct {
    uint8_t ticks;
    uint16_t a, b;
    uint8_t volume, fall;
} note_t;

static const note_t key[] = { { 1, 57, 114, 12, 1 }, { 2, 57, 114, 8, 1 }, { 0, 0, 0, 0, 0 } };
/* -20 to 20 semitones from middle C, in steps of 4, 0.05 seconds each */
static const note_t month[] = {
    { 3, 1327, 885, 13, 2 }, { 2, 1054, 702, 13, 2 }, { 3, 836, 557, 13, 2 }, { 2, 664, 442, 13, 2 }, { 3, 527, 351, 13, 2 },
    { 2, 418, 279, 13, 2 }, { 3, 332, 221, 13, 2 }, { 2, 263, 176, 13, 2 }, { 3, 209, 139, 13, 2 }, { 2, 166, 111, 13, 2 },
    { 12, 132, 88, 13, 1 }, { 0, 0, 0, 0, 0 }
};
static const note_t wrong[] = { { 25, 836, 885, 14, 4 }, { 0, 0, 0, 0, 0 } };
/* 45 to 50 semitones */
static const note_t deal[] = {
    { 1, 31, 62, 13, 9 }, { 1, 29, 58, 13, 9 }, { 1, 28, 55, 13, 9 }, { 1, 26, 52, 13, 9 }, { 1, 25, 49, 13, 9 }, { 16, 23, 47, 13, 1 },
    { 0, 0, 0, 0, 0 }
};
#define RING { 1, 57, 72, 14, 9 }, { 1, 57, 68, 12, 9 }
static const note_t bell[] = { RING, RING, RING, RING, RING, RING, RING, RING, RING, { 12, 57, 72, 11, 1 }, { 0, 0, 0, 0, 0 } };
/* 0 to 56 semitones, in steps of 8, a second each */
static const note_t broke[] = {
    { 50, 418, 836, 14, 6 }, { 50, 263, 527, 14, 6 }, { 50, 166, 332, 14, 6 }, { 50, 105, 209, 14, 6 }, { 50, 66, 132, 14, 6 },
    { 50, 42, 83, 14, 6 }, { 50, 26, 52, 14, 6 }, { 50, 16, 33, 14, 6 }, { 0, 0, 0, 0, 0 }
};
static const note_t rich_1[] = { { 50, 418, 332, 14, 5 }, { 0, 0, 0, 0, 0 } };
static const note_t rich_2[] = { { 50, 209, 166, 14, 5 }, { 0, 0, 0, 0, 0 } };
static const note_t rich_3[] = { { 50, 105, 83, 14, 5 }, { 0, 0, 0, 0, 0 } };
static const note_t rich_4[] = { { 50, 41, 52, 14, 5 }, { 0, 0, 0, 0, 0 } };

static const note_t *const all[] = { key, month, wrong, deal, bell, broke, rich_1, rich_2, rich_3, rich_4 };

static const note_t *playing;           /* 0: silence */
static uint8_t left, volume, falling;

static void ay(uint8_t reg, uint8_t value)
{
    IO_FFFD = reg;
    IO_BFFD = value;
}

static void note_start(void)
{
    left = playing->ticks;
    if (!left) {
        playing = 0;
        ay(8, 0);
        ay(9, 0);
        return;
    }
    ay(0, (uint8_t)playing->a);
    ay(1, (uint8_t)(playing->a >> 8));
    ay(2, (uint8_t)playing->b);
    ay(3, (uint8_t)(playing->b >> 8));
    volume = playing->volume;
    falling = playing->fall;
    ay(8, volume);
    ay(9, volume > 3 ? volume - 3 : 0);
}

void sound_frame(void)
{
    if (!playing)
        return;
    if (!left) {
        note_start();
        if (!playing)
            return;
    } else if (!--falling && volume) {
        falling = playing->fall;
        --volume;
        ay(8, volume);
        ay(9, volume > 3 ? volume - 3 : 0);
    }
    if (!--left)
        ++playing;
}

void sound(uint8_t n)
{
    intrinsic_di();
    playing = all[n];
    left = 0;
    intrinsic_ei();
}

void sound_start(void)
{
    uint8_t n;

    IO_FFFD = 0xFF;                     /* the first AY, on both sides */
    for (n = 0; n != 14; ++n)
        ay(n, 0);
    ay(7, 0x3C);                        /* tones on voices A and B, no noise */
}
