/* Inside bank view. */
#ifndef VIEW_H
#define VIEW_H

#include <stdint.h>
#include "game.h"

/* --- draw.c ----------------------------------------------------------------*/

/* Indexes of the inks, 8 rows of a letter each: tools/art/scenes.py */
#define WHITE         0
#define GOLD          8
#define RED           16
#define BLUE          24
#define DARK          32
#define GREEN         40
#define PINK          48
#define DEEP          56
#define HEAD_UPPER    64
#define HEAD_LOWER    72

/* The letters of the original, by what it writes to CHARS + 1 */
#define FONT_HEAD     0x0300        /* 239 */
#define FONT_HAND     0x0700        /* 243 */
#define FONT_BOLD     0x0B00        /* 247 */
#define FONT_ROUND    0x0F00        /* 251 */
#define FONT_ROM      0x1400        /* 60 */

void scene(uint8_t n);              /* the lights are off after it */
void lights_on(void);
void scene_again(uint8_t y, uint8_t h);     /* takes the texts off these lines */
extern uint8_t scene_now;

/* The letters: font, ink, and 1 for a shadow. The cursor counts pixels. A text goes on in
 * the next row after 32 letters, as on the original's screen. */
void letters(uint16_t font, uint8_t ink, uint8_t shadow);
extern uint16_t pen_x, pen_left;
extern uint8_t pen_y, pen_step;     /* pen_step: from one row to the next */
void pen(uint16_t x, uint8_t y);
void text(uint16_t place, uint8_t n);
void number_put(int32_t v);
void number_big(int32_t v);         /* 16 x 16 for each digit */
void letter(char c);
void tall(uint16_t place, uint8_t n, uint8_t y, uint8_t wide);  /* in the middle, 16 high */
void heading(uint16_t upper, uint16_t lower, uint8_t n, uint8_t y);
void middle(uint16_t place, uint8_t n, uint8_t y);
void bar(uint16_t x, uint8_t y, uint8_t w, uint8_t h, uint8_t index);

/* --- moving.c --------------------------------------------------------------*/

enum { MOVE_NOTHING, MOVE_HOUSE, MOVE_PHONE, MOVE_HARRY, MOVE_DEAL, MOVE_RAIN, MOVE_COINS };
void move_start(uint8_t what, uint8_t arg);

#endif
