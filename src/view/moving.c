/* What moves: hardware sprites, set anew for each tick. */
#include <stdint.h>
#include <arch/zxn.h>

#include "view.h"
#include "patterns.h"

static uint8_t what, which, used;
static uint8_t *out;

#define MIRROR 0x08

void move_start(uint8_t w, uint8_t arg)
{
    what = w;
    which = arg;
    scene_ticks = 0;
}

/* A picture at x, y. x can be outside the screen. bits: attribute byte 2 */
static void put(const uint8_t *cells, uint8_t w, uint8_t h, int16_t x, uint8_t y, uint8_t bits)
{
    uint8_t i, n;
    int16_t xx;

    for (; h; --h, y += 16)
        for (i = 0; i != w; ++i) {
            n = cells[bits & MIRROR ? w - 1 - i : i];
            if (i == w - 1)
                cells += w;
            xx = x + ((int16_t)i << 4);
            if (n == 255 || xx <= -16 || xx >= 320 || used == SPRITES)
                continue;
            *out++ = (uint8_t)xx;
            *out++ = y;
            *out++ = bits | ((uint16_t)xx >> 8 & 1);
            *out++ = 0xC0 | n;
            *out++ = 0;
            ++used;
        }
}

#define PUT(p, name, x, y, bits) put(p##_cells, name##_W, name##_H, x, y, bits)

static void clouds(uint8_t y)
{
    int16_t x = (int16_t)(scene_ticks >> 3);

    PUT(cloud, CLOUD, x - 20, y, 0);
    PUT(cloud, CLOUD, 262 + (x >> 1), y + 13, MIRROR);
}

/* In front of each of the five houses */
static void house(void)
{
    int16_t x = (int16_t)scene_ticks * 2 - 64;
    uint8_t shake = scene_ticks & 4 ? 1 : 0;

    switch (which) {
    case 0:
        x = (int16_t)(scene_ticks + (scene_ticks >> 1)) - 64;
        PUT(rider, RIDER, x + 23, 208 - shake, 0);
        PUT(bicycle, BICYCLE, x, 220, 0);
        break;
    case 1:
        clouds(38);
        PUT(hatchback, HATCHBACK, x, 218 - shake, 0);
        break;
    case 2:
        clouds(40);
        if (scene_ticks & 8)
            PUT(dog0, DOG0, x, 232, 0);
        else
            PUT(dog1, DOG1, x, 230, 0);
        break;
    case 3:
        clouds(36);
        PUT(sports, SPORTS, (int16_t)scene_ticks * 3 - 64, 218, 0);
        break;
    default:
        clouds(8);
        if (scene_ticks & 2)
            PUT(rotor, ROTOR, x + 13, 21 + shake, 0);
        PUT(helicopter, HELICOPTER, x, 26 + shake, 0);
    }
}

static void phone(void)
{
    uint8_t green = which ? 16 : 0, y = which ? 88 : 102, jump = 0;

    if (phone_ring && scene_ticks & 1)
        jump = 2;
    if (phone_ring) {
        PUT(arc, ARC, 218, y - 2, 0);
        PUT(arc, ARC, 86, y - 2, MIRROR);
        if (scene_ticks & 4) {
            PUT(arc, ARC, 226, y - 4, 0);
            PUT(arc, ARC, 78, y - 4, MIRROR);
        }
    }
    PUT(handset, HANDSET, 104, y - jump - phone_up, green);
}

static void rain(void)
{
    uint8_t n, y;
    uint16_t x;

    for (n = 0; n != 36; ++n) {
        y = (uint8_t)(scene_ticks * 9) + n * 53;
        x = (uint16_t)n * 37 + (n << 1) - (y >> 2);
        while (x >= 320)
            x -= 320;
        if (y < 240)
            PUT(rain, RAIN, (int16_t)x, y, 0);
    }
}

/* Coins that fall in front of all. They turn. */
static void coins(uint8_t many)
{
    uint8_t n, y;
    uint16_t x;

    for (n = 0; n != many; ++n) {
        y = (uint8_t)(scene_ticks * (2 + (n & 1))) + n * 41;
        x = (uint16_t)n * 67 + 5;
        while (x >= 304)
            x -= 304;
        if (y >= 240 || (what == MOVE_COINS && x > 16 && x < 288 && y > 60))
            continue;
        switch ((uint8_t)(scene_ticks + (n << 3)) >> 3 & 3) {
        case 0: PUT(coin0, COIN0, (int16_t)x, y, 0); break;
        case 2: PUT(coin2, COIN2, (int16_t)x, y, 0); break;
        case 1: PUT(coin1, COIN1, (int16_t)x, y, 0); break;
        default: PUT(coin1, COIN1, (int16_t)x, y, MIRROR);
        }
    }
    if (scene_ticks & 16)
        PUT(spark, SPARK, many == 12 ? 60 : 226, 20, 0);
}

void *view_tick(void)
{
    ++scene_ticks;
    out = sprite_bytes;
    used = 0;
    switch (what) {
    case MOVE_HOUSE:
        house();
        break;
    case MOVE_PHONE:
        phone();
        break;
    case MOVE_DEAL:
        coins(12);
        /* and he blinks */
    case MOVE_HARRY:
        if (scene_ticks % 150 > 143) {
            PUT(blink, BLINK, 42, 99, 0);
            PUT(blink, BLINK, 60, 99, 0);
        }
        break;
    case MOVE_RAIN:
        rain();
        break;
    case MOVE_COINS:
        coins(24);
    }
    for (; used != SPRITES; ++used) {
        out[3] = 0x40;                  /* hidden, with a fifth byte */
        out[4] = 0;
        out += 5;
    }
    return 0;
}
