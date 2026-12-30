/* The interrupt, the time, and what loads at the start. */
#include <stdint.h>
#include <string.h>
#include <arch/zxn.h>
#include <intrinsic.h>

#include "file/file.h"
#include "irq/irq.h"
#include "game.h"

volatile uint16_t frames;
uint8_t sprite_bytes[SPRITES * 5];
uint8_t load_bad;

static volatile uint8_t ticks, sprites_ready;
static uint8_t vectors[64];
static uint8_t last_tick, sixth, hz60;
static uint8_t card[512];

/* The places in the original: docs/map.md */
static orig_read_t program = { 0, 12068, 32097, PAGE_PROGRAM, 0 };
static orig_read_t letters = { 0, 7173, 4864, PAGE_LETTERS, 0 };

/* data/scenes.bin is before the data of SPO/OGE in the NEX. */
void load_all(void)
{
    uint32_t left = SCENES_SIZE;
    uint16_t n;
    uint8_t page = PAGE_SCENES, *to = SP_PTR(WIN_B);

    load_bad = (uint8_t)(uint16_t)sp_far8_ptr(orig_read, &program, SPO_PAGE_DISK);
    load_bad |= (uint8_t)(uint16_t)sp_far8_ptr(orig_read, &letters, SPO_PAGE_DISK);
    load_bad |= sp_nex_data_seek(0 - left);
    while (left && !load_bad) {
        n = left > sizeof card ? sizeof card : (uint16_t)left;
        load_bad = sp_nex_data_read(card, n) != n;
        ZXN_WRITE_MMU3(page);
        memcpy(to, card, n);
        ZXN_WRITE_MMU3(11);
        to += n;
        if (to == SP_PTR(WIN_B + 0x2000)) {
            to = SP_PTR(WIN_B);
            ++page;
        }
        left -= n;
    }
}

static void sprites_send(void) __naked __preserves_regs(iyl,iyh)
{
__asm
    ld bc,0x303B
    xor a,a
    out (c),a
    ld hl,_sprite_bytes
    ld bc,0xC857                ; 200 bytes
    otir
    ret
__endasm;
}
/* The same in C:
static void sprites_send(void)
{
    uint8_t n;

    IO_SPRITE_SLOT = 0;
    for (n = 0; n != SPRITES * 5; ++n)
        IO_SPRITE_ATTRIBUTE = sprite_bytes[n];
}
 */

static void frame(void)
{
    if (sprites_ready) {
        sprites_send();
        sprites_ready = 0;
    }
    ++frames;
    if (hz60 && ++sixth == 6) {         /* 5 ticks in 6 frames */
        sixth = 0;
        return;
    }
    sound_frame();
    ++ticks;
}

void tick(void)
{
    while (sprites_ready)
        intrinsic_halt();
    CALL(VIEW, view_tick);
    sprites_ready = 1;
    while (last_tick == ticks)
        intrinsic_halt();
    last_tick = ticks;
}

void ticks_wait(uint16_t n)
{
    for (; n; --n)
        tick();
}

/* A key that is down at the start does not count. */
uint8_t ticks_or_key(uint16_t n)
{
    uint8_t up = 0;

    for (; n; --n) {
        tick();
        if (!key_now())
            up = 1;
        else if (up)
            return 1;
    }
    return 0;
}

static uint8_t refresh(void) __naked __preserves_regs(b,c,d,e,iyl,iyh)
{
__asm
    ld a,r
    ld l,a
    ret
__endasm;
}
/* C has no way to read R. */

uint16_t random_seed(void) { return frames ^ (uint16_t)refresh() << 8; }

void sys_start(void)
{
    uint8_t *table = vectors + (0x20 - ((uint8_t)(uint16_t)vectors & 0x1F));

    hz60 = sp_video_is_60hz();
    sound_start();
    sp_irq_im2_on(table, frame);
}
