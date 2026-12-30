/* The picture on Layer 2: scenes, letters and bars.
 *
 * Layer 2 has 320 x 256 pixels in columns: pixel x, y is at y of the 256 bytes x.
 * PAGE_CLEAN has the same scene with nothing on it, so a text can go away. */
#include <stdint.h>
#include <string.h>
#include <arch/zxn.h>
#include <compress/zx7.h>

#include "layer2/layer2.h"
#include "sprite/sprite.h"
#include "view.h"

BANK_ARRAY(uint8_t, colours, 512);

uint8_t scene_now;
uint16_t pen_x, pen_left;
uint8_t pen_y, pen_step;

static uint8_t *column(uint16_t x)
{
    ZXN_WRITE_MMU2(PAGE_L2 + (uint8_t)(x >> 5));
    return SP_PTR(WIN_A | (uint16_t)((uint8_t)x & 31) << 8);
}

static const uint8_t *clean(uint16_t x)
{
    ZXN_WRITE_MMU3(PAGE_CLEAN + (uint8_t)(x >> 5));
    return SP_PTR(WIN_B | (uint16_t)((uint8_t)x & 31) << 8);
}

/* A part of data/scenes.bin, in MMU3 */
static const uint8_t *part(uint16_t n)
{
    const uint8_t *p;

    ZXN_WRITE_MMU3(PAGE_SCENES);
    p = SP_PTR(WIN_B) + n * 3;
    n = p[1] | (uint16_t)p[2] << 8;
    ZXN_WRITE_MMU3(PAGE_SCENES + p[0]);
    return SP_PTR(WIN_B) + n;
}

/* ---- the light ---- */

/* The palette of the scene at quarter/4 of its brightness */
static void light(uint8_t quarter)
{
    uint8_t n = 0, a, r, g, b;
    const uint8_t *p = colours;

    ZXN_NEXTREG(REG_PALETTE_CONTROL, RPC_SELECT_LAYER_2_PALETTE_0);
    ZXN_NEXTREG(REG_PALETTE_INDEX, 0);
    do {
        a = *p++;
        b = *p++;
        if (quarter != 4) {
            r = (a >> 5) * quarter >> 2;
            g = (a >> 2 & 7) * quarter >> 2;
            b = ((a & 3) << 1 | b) * quarter >> 2;
            a = r << 5 | g << 2 | b >> 1;
            b &= 1;
        }
        ZXN_NEXTREGA(REG_PALETTE_VALUE_16, a);
        ZXN_NEXTREGA(REG_PALETTE_VALUE_16, b);
    } while (++n);
}

static void lights_off(void)
{
    uint8_t n;

    for (n = 4; n--; ) {
        light(n);
        ticks_wait(2);
    }
}

void lights_on(void)
{
    uint8_t n;

    for (n = 1; n != 5; ++n) {
        light(n);
        ticks_wait(2);
    }
    scene_ticks = 0;
    scene_shown = show_what | 0x80;
}

/* ---- the scenes ---- */

void scene_again(uint8_t y, uint8_t h)
{
    uint16_t x;

    for (x = 0; x != 320; ++x)
        memcpy(column(x) + y, clean(x) + y, h);
}

void scene(uint8_t n)
{
    uint8_t page;
    uint16_t first = (uint16_t)n * 11;

    move_start(MOVE_NOTHING, 0);
    lights_off();
    memcpy(colours, part(first), 512);
    for (page = 0; page != 10; ++page) {
        ZXN_WRITE_MMU2(PAGE_CLEAN + page);
        dzx7_standard((void *)part(first + 1 + page), SP_PTR(WIN_A));
    }
    for (page = 0; page != 10; ++page) {
        ZXN_WRITE_MMU2(PAGE_L2 + page);
        ZXN_WRITE_MMU3(PAGE_CLEAN + page);
        memcpy(SP_PTR(WIN_A), SP_PTR(WIN_B), 0x2000);
    }
    scene_now = n;
    pen_left = 32;
    pen_step = 9;
    letters(FONT_ROM, WHITE, 1);
}

#define ROM_LETTERS   0x3D00

void *view_start(void)
{
    uint16_t n;
    const uint8_t *p;

    ZXN_WRITE_MMU3(PAGE_LETTERS);
    p = SP_PTR(ROM_LETTERS);
    memcpy(SP_PTR(WIN_B + FONT_ROM), p, 768);
    memset(colours, 0, 512);
    light(4);
    sp_l2_mode_set(SP_L2_MODE_320, 0);
    sp_l2_320_clip_set(0, 319, 0, 255);
    sp_l2_show();
    ZXN_NEXTREG(REG_FALLBACK_COLOR, 0);
    /* the sprites: their colours, and all patterns */
    p = part(SCENE_SPRITES * 11);
    ZXN_NEXTREG(REG_PALETTE_CONTROL, RPC_SELECT_SPRITES_PALETTE_0);
    ZXN_NEXTREG(REG_PALETTE_INDEX, 0);
    for (n = 512; n; --n)
        ZXN_NEXTREGA(REG_PALETTE_VALUE_16, *p++);
    ZXN_WRITE_MMU2(PAGE_CLEAN);
    dzx7_standard((void *)part(SCENE_SPRITES * 11 + 1), SP_PTR(WIN_A));
    sp_spr_8bpp_pattern_upload(0, 32, SP_PTR(WIN_A));
    dzx7_standard((void *)part(SCENE_SPRITES * 11 + 2), SP_PTR(WIN_A));
    sp_spr_8bpp_pattern_upload(32, 32, SP_PTR(WIN_A));
    sp_spr_hide_all(0, 128);
    sp_spr_transparency_set(0xE3);
    sp_spr_layers_set(RSLS_SPRITES_VISIBLE | RSLS_SPRITES_OVER_BORDER | RSLS_LAYER_PRIORITY_SLU);
    return 0;
}

/* ---- letters ---- */

static uint16_t font;
static uint8_t ink, shadow;
BANK_ARRAY(uint8_t, glyph, 8);

void letters(uint16_t f, uint8_t i, uint8_t s)
{
    font = f;
    ink = i;
    shadow = s;
}

void pen(uint16_t x, uint8_t y)
{
    pen_x = x;
    pen_y = y;
}

static void glyph_take(char c)
{
    ZXN_WRITE_MMU3(PAGE_LETTERS);
    memcpy(glyph, SP_PTR(WIN_B) + font + ((uint16_t)(uint8_t)(c - ' ') << 3), 8);
}

/* A column of a letter over the scene, `rows` pixels high for each row of the letter. The
 * bits of `before` give the shadow. */
static void letter_column(uint16_t x, uint8_t y, uint8_t bit, uint8_t before, uint8_t rows)
{
    uint8_t k, r, *to = column(x) + y;

    memcpy(to, clean(x) + y, rows == 1 ? 8 : 16);
    for (k = 0; k != 8; ++k)
        for (r = rows; r; --r, ++to)
            if (glyph[k] & bit)
                *to = ink + k;
            else if (shadow && k && glyph[k - 1] & before)
                *to = DARK;
}

static void letter_put(uint16_t x, uint8_t y, char c, uint8_t wide, uint8_t rows)
{
    uint8_t bit = 128, before = 0;

    glyph_take(c);
    do {
        letter_column(x++, y, bit, before, rows);
        if (wide)
            letter_column(x++, y, bit, bit, rows);
        before = bit;
        bit >>= 1;
    } while (bit);
}

static uint8_t big;

void letter(char c)
{
    if (pen_x >= pen_left + 256) {
        pen_x = pen_left;
        pen_y += pen_step;
    }
    letter_put(pen_x, pen_y, c, big, big + 1);
    pen_x += big ? 16 : 8;
}

/* A letter of the BASIC program */
static char program(uint16_t place)
{
    ZXN_WRITE_MMU3(PAGE_PROGRAM + (uint8_t)(place >> 13));
    return *SP_PTR(WIN_B + (place & 0x1FFF));
}

void text(uint16_t place, uint8_t n)
{
    for (; n; --n)
        letter(program(place++));
}

void middle(uint16_t place, uint8_t n, uint8_t y)
{
    pen(160 - ((uint16_t)n << 2), y);
    text(place, n);
}

void tall(uint16_t place, uint8_t n, uint8_t y, uint8_t wide)
{
    uint16_t x = 160 - ((uint16_t)n << (wide ? 3 : 2));

    for (; n; --n) {
        letter_put(x, y, program(place++), wide, 2);
        x += wide ? 16 : 8;
    }
}

void heading(uint16_t upper, uint16_t lower, uint8_t n, uint8_t y)
{
    letters(FONT_HEAD, HEAD_UPPER, 1);
    middle(upper, n, y);
    letters(FONT_HEAD, HEAD_LOWER, 1);
    middle(lower, n, y + 8);
}

void number_big(int32_t v)
{
    big = 1;
    number_put(v);
    big = 0;
}

void number_put(int32_t v)
{
    char d[11];
    uint8_t k = 0;
    uint32_t u = v < 0 ? 0 - (uint32_t)v : (uint32_t)v;

    if (v < 0)
        letter('-');
    do {
        d[k++] = '0' + (uint8_t)(u % 10);
        u /= 10;
    } while (u);
    while (k)
        letter(d[--k]);
}

void bar(uint16_t x, uint8_t y, uint8_t w, uint8_t h, uint8_t index)
{
    if (h)
        for (; w; --w)
            memset(column(x++) + y, index, h);
}
