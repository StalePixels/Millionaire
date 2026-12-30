/* A game: its questions, in their order, and the months. */
#include <stdint.h>

#include "rules.h"
#include "ui.h"

/* 20 points for the four parts of a good program */
static void allocate(void)
{
    uint8_t n, sum;

    for (;;) {
        for (n = 0; n != 4; ++n)
            quality[n] = 0;
        show(SHOW_QUALITY, 0);
        sum = 0;
        for (n = 0; n != 4; ++n) {
            quality[n] = ask_digit(1, 8);
            sum += quality[n];
            show(SHOW_QUALITY, n + 1);
        }
        if (sum == 20)
            break;
        show(SHOW_QUALITY_BAD, sum);
    }
    quality_count();
}

static void start(void)
{
    uint8_t n;

    game_start();
    show(SHOW_INTRO, 0);
    ask_enter();
    show(SHOW_KIND, 0);
    n = 0;
    if (ask_yes()) {
        show(SHOW_KINDS, 0);
        n = ask_digit(1, 9);
    }
    appeal_set(n);
    allocate();
    show(SHOW_SELL, 0);
    if (!ask_yes())
        return;
    offers_make();
    show(SHOW_OFFERS, 0);
    n = ask_digit(0, 5);
    if (n)
        offer_take(n);
}

/* Each part of a month returns 1 when the money is at its end. The original then goes
 * straight to the end of the month, and at exactly -100 the game goes on from there. */
#define BROKE() (g.cash <= -100)

static uint8_t loans(void)
{
    if (g.interest) {
        show(SHOW_LOANS, LOANS_PAY);
        if (ask_yes()) {
            debts_pay();
            return BROKE();
        }
        debts_grow();
    }
    show(SHOW_LOANS, LOANS_BORROW);
    if (ask_yes() && !debts_borrow())
        show(SHOW_NO_LOAN, 0);
    return 0;
}

static uint8_t harry(void)
{
    uint8_t offer = harry_offer();

    show(SHOW_HARRY, offer);
    if (offer == HARRY_NOTHING) {
        ask_enter();
        return 0;
    }
    if (!ask_yes())
        return 0;
    show(SHOW_DEAL, offer);
    harry_deal(offer);
    return BROKE();
}

static uint8_t ideas(void)
{
    uint8_t n;

    for (n = 1; n != 6 && g.idea_used[n]; ++n)
        ;
    if (n == 6)
        return 0;
    show(SHOW_IDEAS, 0);
    n = ask_idea();
    if (!n)
        return 0;
    idea_use(n);
    return BROKE();
}

static void marketing(void)
{
    show(SHOW_ADVERTS, 0);
    advert_buy(ask_digit(0, 7));
    show(SHOW_PENCE, 0);
    if (!copies_price(ask_digit(0, 4)))
        return;
    show(SHOW_COPIES, 0);
    copies_make(ask_digit(0, 6));
}

static uint8_t sold_out;            /* the player chose to sell the company */

static void month(void)
{
    uint8_t n;

    show(SHOW_HOUSE, house_choose());
    month_start();
    show(SHOW_COMPANY, 0);
    g.short_of_tapes = 0;
    ask_enter();
    month_limits();
    chart_add();
    show(SHOW_CHART, 0);
    ask_enter();
    if (g.debt && loans())
        return;
    news_make();
    show(SHOW_NEWS, 0);
    ask_enter();
    if (BROKE())
        return;
    show(SHOW_WORK, 0);
    n = ask_digit(1, 6);
    work_do(n);
    if (n == 2 && harry())
        return;
    if (n == 5 && loans())
        return;
    if (n == 6) {
        sold_out = 1;
        return;
    }
    if (ideas())
        return;
    if (g.programs_shown)
        marketing();
    if (g.month == 12)
        allocate();
    month_sell();
}

void *game_play(void)
{
    start();
    sold_out = 0;
    for (;;) {
        month();
        if (sold_out)
            break;
        if (bankrupt()) {
            show(SHOW_BANKRUPT, 0);
            break;
        }
        programs_age();
        if (g.rich > 2) {
            played_make();
            show(SHOW_MILLION, 0);
            ask_enter();
            return 0;
        }
    }
    score_make();
    played_make();
    show(SHOW_SCORE, 0);
    ask_enter();
    return 0;
}
