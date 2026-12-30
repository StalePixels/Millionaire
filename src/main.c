/* The splash, the start-up, then the title, and one game after another. */
#include <stdint.h>
#include <arch/zxn.h>
#include <intrinsic.h>

#include "game.h"
#include "rules/rules.h"
#include "rules/ui.h"
#include "splash/splash.h"

int main(void)
{
    sp_far16(splash_show, SP_BANK16(BANK_SPLASH));
    intrinsic_di();
    ZXN_NEXTREG(REG_TURBO_MODE, 0x03);      /* 28 MHz */
    sp_far8(boot_run, SPO_PAGE_BOOT);
    load_all();
    CALL(VIEW, view_start);
    sys_start();
    show(SHOW_TITLE, 0);
    for (;;) {
        CALL(RULES, game_play);
        show(SHOW_PHONE, 0);
    }
}
