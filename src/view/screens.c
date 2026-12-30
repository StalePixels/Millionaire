/* The screens. A text comes from the original by its place, and stands where the original
 * has it on its screen of 32 x 24 letters, moved to the panel of the scene. */
#include <stdint.h>
#include <arch/zxn.h>

#include "view.h"
#include "rules/rules.h"
#include "rules/ui.h"

/* WORKAROUND(z88dk const-sum-overflow-warning): without the cast, pen(32, ROW(4)) gives a
 * warning. */
#define ROW(n)        ((uint8_t)(96 + (n) * 8))        /* of a panel: 0 to 17 */
#define HEAD_Y        67                    /* of the plate over a panel */

static void row(uint8_t n) { pen(32, ROW(n)); }

static void line(uint8_t n, uint16_t place, uint8_t len)
{
    row(n);
    text(place, len);
}

/* One letter of a text */
static void part_of(uint16_t place, uint8_t len, uint8_t n)
{
    if (n < len)
        text(place + n, 1);
}

/* A text from line y on */
static void from(uint8_t y, uint16_t place, uint8_t len)
{
    pen(32, y);
    text(place, len);
}

static void prompt(uint16_t place, uint8_t len)
{
    letters(FONT_ROM, GOLD, 1);
    middle(place, len, 234);
}

static void amount(uint8_t n, uint16_t place, uint8_t len, int32_t v)
{
    letters(FONT_ROUND, WHITE, 1);
    line(n, place, len);
    letters(FONT_ROUND, GOLD, 1);
    number_put(v);
}

/* ---- the telephone ---- */

/* Three times two rings, as at the start of the original. A key ends it. */
static uint8_t rings(void)
{
    uint8_t n;

    for (n = 0; n != 6; ++n) {
        sound(SOUND_BELL);
        phone_ring = 1;
        if (ticks_or_key(19))
            break;
        phone_ring = 0;
        if (ticks_or_key(n & 1 ? 105 : 12))
            break;
    }
    phone_ring = 0;
    return n != 6;
}

static void title(void)
{
    scene(SCENE_TITLE);
    letters(FONT_ROUND, BLUE, 1);
    middle(T_GAME, 68);
    middle(T_BY, 242);
    phone_up = 0;
    move_start(MOVE_PHONE, 0);
    lights_on();
    rings();
}

static void phone(void)
{
    scene(SCENE_PHONE);
    phone_up = 0;
    move_start(MOVE_PHONE, 1);
    lights_on();
    rings();
    for (; phone_up != 32; phone_up += 2)
        tick();
    letters(FONT_BOLD, WHITE, 1);
    middle(T_HOLD, 224);
    ticks_or_key(100);
}

/* ---- before the first month ---- */

static void intro(void)
{
    scene(SCENE_BEDROOM);
    letters(FONT_ROUND, HEAD_UPPER, 1);
    tall(T_INTRODUCTION, HEAD_Y, 1);
    letters(FONT_ROUND, WHITE, 1);
    pen_step = 11;
    from(97, T_INTRO_1);
    from(119, T_INTRO_2);
    from(170, T_INTRO_3);
    letters(FONT_ROUND, GOLD, 1);
    from(218, T_LUCK);
    prompt(T_ENTER);
    lights_on();
}

static void kind(void)
{
    scene_again(62, 186);
    heading(H_MILLIONAIRE, HEAD_Y);
    letters(FONT_BOLD, WHITE, 1);
    pen_step = 12;
    from(144, T_SPECIALIZE);
    prompt(T_YES_NO);
}

static void kinds(void)
{
    scene_again(92, 156);
    letters(FONT_BOLD, WHITE, 1);
    from(98, T_KIND_1);
    from(112, T_KIND_2);
    from(126, T_KIND_3);
    from(140, T_KIND_4);
    from(154, T_KIND_5);
    from(168, T_KIND_6);
    from(182, T_KIND_7);
    from(196, T_KIND_8);
    from(210, T_KIND_9);
    prompt(T_SELECT_19);
}

static void quality_line(uint8_t n, uint8_t now)
{
    uint8_t y = 189 + n * 10;

    letters(FONT_ROM, n == now ? GOLD : quality[n] ? GREEN : WHITE, 1);
    pen(32, y);
    switch (n) {
    case 0: text(T_PART_A); break;
    case 1: text(T_PART_B); break;
    case 2: text(T_PART_C); break;
    default: text(T_PART_D);
    }
    if (quality[n]) {
        letters(FONT_BOLD, GOLD, 1);
        pen(280, y);
        letter('0' + quality[n]);
    }
}

/* done: how many of the four parts have their points */
static void quality_show(uint8_t done)
{
    uint8_t n, dark = scene_now != SCENE_BEDROOM;

    if (done) {
        quality_line(done - 1, 255);
        if (done != 4)
            quality_line(done, done);
        else
            ticks_wait(20);
        return;
    }
    if (dark) {
        scene(SCENE_BEDROOM);
        heading(H_MILLIONAIRE, HEAD_Y);
    } else
        scene_again(92, 156);
    letters(FONT_ROM, GOLD, 1);
    if (g.month == 12)
        from(93, T_RECONSIDER);
    letters(FONT_BOLD, BLUE, 1);
    from(103, T_GOOD);
    letters(FONT_ROM, WHITE, 1);
    pen_step = 9;
    from(114, T_POINTS);
    from(168, T_ALL);
    for (n = 0; n != 4; ++n)
        quality_line(n, 0);
    if (dark)
        lights_on();
}

static void quality_bad(uint8_t sum)
{
    letters(FONT_ROM, RED, 1);
    pen(32, 230);
    text(T_ALLOCATED);
    if (sum > 20)
        text(T_MORE);
    else
        text(T_LESS);
    text(T_THAN);
    pen(32, 239);
    text(T_AGAIN);
    sound(SOUND_WRONG);
    ticks_wait(110);
}

static void sell(void)
{
    scene(SCENE_SHOP);
    letters(FONT_BOLD, HEAD_UPPER, 1);
    tall(T_SELL_HEAD, HEAD_Y, 0);
    letters(FONT_ROUND, WHITE, 1);
    pen_step = 11;
    from(112, T_MARKET);
    letters(FONT_ROUND, GOLD, 1);
    line(10, T_SELL);
    prompt(T_YES_NO);
    lights_on();
}

static void offers_show(void)
{
    scene_again(62, 186);
    letters(FONT_BOLD, HEAD_UPPER, 1);
    tall(T_OFFERS, HEAD_Y, 1);
    amount(1, T_OFFER_1, offers[1]);
    amount(3, T_OFFER_2, offers[2]);
    amount(5, T_OFFER_3, offers[3]);
    amount(7, T_OFFER_4, offers[4]);
    amount(9, T_OFFER_5, offers[5]);
    letters(FONT_ROM, WHITE, 1);
    line(12, T_OUTRIGHT);
    line(14, T_NONE_OK);
    prompt(T_SELECT_05);
}

/* ---- a month ---- */

static void house(uint8_t n)
{
    scene(SCENE_TERRACE + n);
    letters(FONT_BOLD, GOLD, 1);
    switch (n) {
    case HOUSE_TERRACE: middle(T_STREET_1, 14); break;
    case HOUSE_AVENUE: middle(T_AVENUE_1, 14); break;
    case HOUSE_MANOR: middle(T_MANOR_1, 12); break;
    case HOUSE_OFFICES: middle(T_OFFICES_1, 12); break;
    default: tall(T_SIGN, 217, 0);
    }
    letters(FONT_ROUND, WHITE, 1);
    switch (n) {
    case HOUSE_TERRACE: middle(T_STREET_2, 24); break;
    case HOUSE_AVENUE: middle(T_AVENUE_2, 24); break;
    case HOUSE_MANOR: middle(T_MANOR_2, 22); break;
    case HOUSE_OFFICES: middle(T_OFFICES_2, 22);
    }
    move_start(MOVE_HOUSE, n);
    lights_on();
    ticks_or_key(200);
}

static void company(void)
{
    sound(SOUND_MONTH);
    scene(SCENE_COMPANY);
    heading(H_COMPANY, HEAD_Y);
    letters(FONT_ROUND, RED, 1);
    pen(232, ROW(0));
    text(T_MONTH_1);
    number_put(g.month);
    text(T_MONTH_2);
    number_put(g.year % 100);
    amount(2, T_PROGRAMS, g.programs);
    amount(4, T_SALES, g.sold);
    amount(6, T_SALES_ALL, g.sold_all);
    amount(8, T_STOCK, g.stock);
    amount(10, T_RATES, g.rates);
    amount(12, T_ASSETS, g.cash);
    amount(14, T_BORROWED, g.debt + g.interest);
    if (g.short_of_tapes) {
        letters(FONT_ROUND, RED, 1);
        line(16, T_SHORT);
    }
    prompt(T_ENTER);
    lights_on();
}

/* A month of the chart: 8 lines for each step of the scale, 16 steps at most */
static void chart_bar(uint8_t n, uint8_t h)
{
    uint16_t x = 80 + n * 17;
    uint8_t ink = n & 1 ? PINK : GREEN;

    bar(x, 224 - h, 2, h, ink);
    bar(x + 2, 224 - h, 6, h, ink + 3);
    bar(x + 8, 224 - h, 4, h, ink + 6);
    bar(x + 12, 224 - h, 1, h, DARK);
    if (h > 1)
        bar(x, 224 - h, 12, 1, WHITE);
}

static void chart_show(void)
{
    uint8_t n, k, h = 0;
    uint32_t v;

    scene(SCENE_CHART);
    heading(H_CHART, HEAD_Y);
    letters(FONT_ROUND, BLUE, 1);
    for (n = 1; n < 17; n += 2) {
        k = 1;
        for (v = (uint32_t)g.scale * n; v >= 10; v /= 10)
            ++k;
        pen(72 - k * 8, 220 - n * 8);
        number_put((int32_t)g.scale * n);
    }
    letters(FONT_ROUND, GOLD, 1);
    pen(20, 128); text(T_S);
    pen(20, 138); text(T_A);
    pen(20, 148); text(T_L);
    pen(20, 158); text(T_E);
    pen(20, 168); text(T_S2);
    /* the letters of the months, each under its bar */
    letters(FONT_ROUND, GREEN, 1);
    for (n = 0; n != 12; ++n) {
        pen(82 + n * 17, 226);
        part_of(T_MONTHS, n);
    }
    letters(FONT_ROUND, RED, 1);
    pen(24, 236);
    text(T_YEAR);
    letter(' ');
    number_put(g.year);
    letters(FONT_ROM, GOLD, 1);
    pen(140, 236);
    text(T_ENTER);
    for (n = 0; n != g.chart_n; ++n) {
        v = (uint32_t)g.chart[n] * 8 / g.scale;
        h = v > 128 ? 128 : (uint8_t)v;
        if (n != g.chart_n - 1)
            chart_bar(n, h);
    }
    lights_on();
    for (k = 0; k < h; k += 4) {            /* this month grows */
        chart_bar(n - 1, k);
        tick();
    }
    chart_bar(n - 1, h);
}

static void loans(uint8_t question)
{
    uint8_t dark = scene_now != SCENE_BANK;

    if (dark) {
        scene(SCENE_BANK);
        heading(H_LOANS, HEAD_Y);
        letters(FONT_ROM, WHITE, 1);
        line(1, T_LOAN_1);
        line(4, T_LOAN_2);
        line(7, T_LOAN_3);
    } else
        scene_again(ROW(12), 48);
    amount(12, T_OWING, g.interest + g.debt);
    letters(FONT_ROM, GREEN, 1);
    if (question == LOANS_PAY)
        line(15, T_PAY);
    else
        line(15, T_BORROW);
    prompt(T_YES_NO);
    if (dark)
        lights_on();
}

static void no_loan(void)
{
    scene_again(ROW(15), 24);
    letters(FONT_ROM, RED, 1);
    line(15, T_NO_LOAN);
    sound(SOUND_WRONG);
    ticks_wait(150);
}

/* ---- the news ---- */

/* The texts of each story, in the order of NEWS_*. The first is a headline when there are
 * two. */
typedef struct { uint16_t a; uint8_t an; uint16_t b; uint8_t bn; } story_t;
static const story_t stories[] = {
    { T_NEWS_PRICES, 0, 0 }, { T_NEWS_BAD_1, T_NEWS_BAD_2 }, { T_NEWS_STOLEN, 0, 0 }, { T_NEWS_COPIES, 0, 0 }, { T_NEWS_BOTH, 0, 0 },
    { T_NEWS_XMAS, T_XMAS_GOOD }, { T_NEWS_XMAS, T_XMAS_POOR }, { T_NEWS_XMAS, T_XMAS_FAIR },
    { T_NEWS_FAIR, T_FAIR_POOR }, { T_NEWS_FAIR, T_FAIR_AVERAGE }, { T_NEWS_FAIR, T_FAIR_RECORD },
    { T_MAGAZINE_GOOD, 0, 0 }, { T_MAGAZINE_OFF, 0, 0 }, { T_MAGAZINE_SMALL, 0, 0 },
    { T_COMPUTERS, 0, 0 }, { T_FURNITURE, 0, 0 }, { T_BEST_PROGRAM, 0, 0 }, { T_REPAIRS, 0, 0 },
    { T_TAX_1, T_TAX_2 }, { T_RUMOURS_1, T_RUMOURS_2 }, { T_WEATHER, 0, 0 },
    { T_EQUIPMENT, 0, 0 }, { T_MANAGER_1, T_MANAGER_2 }, { T_STAFF, 0, 0 }, { T_WORKS, 0, 0 }, { T_BUGS_1, T_BUGS_2 }, { T_PRAISE, 0, 0 },
    { T_OFFICE, 0, 0 }, { T_POLICY, 0, 0 }, { T_HOST, 0, 0 }, { T_ENQUIRY_1, T_ENQUIRY_2 }, { T_RATES_UP, 0, 0 }
};

static uint8_t told;                /* how many stories have been on the page */

/* The height of a text */
static uint8_t high(uint8_t n) { return ((uint8_t)(n + 31) >> 5) * 10; }

static void news_page(void)
{
    uint8_t y = 98, a, b, id;
    const story_t *s;

    pen_step = 10;
    while (told != news_n) {
        id = news[told];
        s = stories + id;
        a = high(s->an);
        b = high(s->bn);
        if (y + a + b > 232)
            break;
        if (y != 98)
            bar(32, y - 7, 255, 1, DEEP);
        letters(FONT_BOLD, b && id != NEWS_BAD_TIMES ? DEEP : DARK, 0);
        from(y, s->a, s->an);
        y += a;
        if (b) {
            letters(FONT_BOLD, DARK, 0);
            from(y, s->b, s->bn);
            if (id == NEWS_TAX)
                number_put(news_tax);
            y += b;
        }
        y += 12;
        ++told;
    }
    letters(FONT_ROM, DEEP, 0);
    middle(T_ENTER, 236);
}

static void news_show(void)
{
    uint8_t n, y = 98;

    for (n = 0; n != news_n && y < 150; ++n)
        y += high(stories[news[n]].an) + high(stories[news[n]].bn) + 12;
    scene(y < 150 ? SCENE_QUIET : SCENE_NEWS);      /* room for the picture */
    heading(H_NEWS, HEAD_Y);
    told = 0;
    news_page();
    lights_on();
}

void *view_news_more(void)
{
    if (told == news_n)
        return 0;
    scene_again(92, 156);
    news_page();
    return (void *)1;
}

/* ---- the work, Harry, the ideas ---- */

static void work(void)
{
    scene(SCENE_WORK);
    heading(H_WORK, 69);
    letters(FONT_ROM, BLUE, 1);
    line(0, T_DECIDE);
    letters(FONT_ROM, WHITE, 1);
    line(3, T_WORK_1);
    line(5, T_WORK_2);
    line(7, T_WORK_3);
    line(10, T_WORK_4);
    line(13, T_WORK_5);
    line(15, T_WORK_6);
    prompt(T_SELECT_6);
    lights_on();
}

static uint8_t says_y;
static void says(uint16_t place, uint8_t n)
{
    pen(130, says_y);
    text(place, n);
    says_y += 10;
}

static void harry(uint8_t offer)
{
    scene(SCENE_HARRY);
    heading(H_HARRY, 11);
    letters(FONT_HAND, DARK, 0);
    pen_left = 130;
    says_y = 101;
    switch (offer) {
    case HARRY_TAPES:
        says(T_TAPES_1); says(T_TAPES_2); says(T_TAPES_3); says(T_TAPES_4); says(T_TAPES_5); says(T_TAPES_6);
        break;
    case HARRY_TWO:
        says(T_TWO_1); says(T_TWO_2); says(T_TWO_3); says(T_TWO_4); says(T_TWO_5); says(T_TWO_6);
        break;
    case HARRY_FIVE:
        says_y = 97;
        says(T_FIVE_1); says(T_FIVE_2); says(T_FIVE_3); says(T_FIVE_4); says(T_FIVE_5); says(T_FIVE_6); says(T_FIVE_7);
        break;
    default:
        says(T_NONE_1); says(T_NONE_2); says(T_NONE_3); says(T_NONE_4); says(T_NONE_5);
    }
    letters(FONT_ROM, GOLD, 1);
    pen(offer == HARRY_NOTHING ? 148 : 192, 178);
    if (offer == HARRY_NOTHING)
        text(T_ENTER);
    else
        text(T_YES_NO);
    move_start(MOVE_HARRY, 0);
    lights_on();
}

static void deal(void)
{
    move_start(MOVE_DEAL, 0);
    sound(SOUND_DEAL);
    ticks_wait(75);
}

static void ideas_show(void)
{
    scene(SCENE_IDEAS);
    heading(H_IDEAS, 69);
    letters(FONT_ROUND, BLUE, 1);
    line(0, T_ONCE);
    letters(FONT_ROUND, WHITE, 1);
    if (!g.idea_used[1])
        line(3, T_IDEA_1);
    if (!g.idea_used[2]) {
        line(5, T_IDEA_2);
        line(6, T_IDEA_2B);
    }
    if (!g.idea_used[3]) {
        line(8, T_IDEA_3);
        line(9, T_IDEA_3B);
    }
    if (!g.idea_used[4]) {
        line(11, T_IDEA_4);
        line(12, T_IDEA_4B);
    }
    if (!g.idea_used[5])
        line(14, T_IDEA_5);
    letters(FONT_ROM, GOLD, 1);
    line(16, T_CHOOSE);
    lights_on();
}

/* ---- the marketing ---- */

static void adverts(void)
{
    scene(SCENE_MARKET);
    heading(H_MARKETING, HEAD_Y);
    letters(FONT_BOLD, GOLD, 1);
    from(95, T_ADVERTISING);
    letters(FONT_BOLD, WHITE, 1);
    from(106, T_SPEND);
    letters(FONT_BOLD, PINK, 1);
    from(127, T_SPEND_1);
    from(137, T_SPEND_2);
    from(147, T_SPEND_3);
    prompt(T_SELECT_07);
    lights_on();
}

static void pence(void)
{
    scene_again(160, 88);
    letters(FONT_BOLD, GOLD, 1);
    from(162, T_DUPLICATING);
    letters(FONT_BOLD, WHITE, 1);
    from(173, T_PENCE);
    letters(FONT_BOLD, PINK, 1);
    from(202, T_PENCE_1);
    from(212, T_PENCE_2);
    from(222, T_PENCE_3);
    prompt(T_SELECT_04);
}

static void copies(void)
{
    scene_again(92, 156);
    letters(FONT_BOLD, GOLD, 1);
    line(2, T_HOW_MANY);
    letters(FONT_BOLD, WHITE, 1);
    line(4, T_COPIES);
    letters(FONT_BOLD, PINK, 1);
    line(8, T_COPIES_1);
    line(10, T_COPIES_2);
    prompt(T_SELECT_16);
}

/* ---- the ends ---- */

static void bankrupt_show(void)
{
    static const uint8_t inks[8] = { DARK + 7, BLUE, RED, PINK, GREEN, BLUE, GOLD, WHITE };
    uint8_t n;

    scene(SCENE_BANKRUPT);
    heading(H_BANKRUPT, 13);
    move_start(MOVE_RAIN, 0);
    letters(FONT_HAND, BLUE, 1);
    middle(T_SORRY, 52);
    lights_on();
    sound(SOUND_BROKE);
    for (n = 0; n != 8; ++n) {
        letters(FONT_HAND, inks[n], 1);
        middle(T_SORRY, 52);
        if (ticks_or_key(50))
            break;
    }
    ticks_or_key(60);
}

static void score_show(void)
{
    scene(SCENE_PRIZES);
    heading(H_SCORE_HEAD, HEAD_Y);
    letters(FONT_BOLD, WHITE, 1);
    line(1, T_TOTAL);
    number_put(g.cash);
    if (g.cash > 0) {
        line(3, T_PRICE);
        number_put(selling_price);
    }
    line(5, T_TIME);
    number_put(played);
    text(T_A_MONTH);
    if (played > 1)
        text(T_PLURAL);
    line(7, T_POPULAR);
    number_put(g.fame * 5);
    text(T_PERCENT);
    letters(FONT_BOLD, GOLD, 1);
    line(12, T_SCORE);
    letters(FONT_BOLD, HEAD_UPPER, 1);
    pen(pen_x + 4, 187);
    number_big(score);
    prompt(T_ENTER);
    move_start(MOVE_COINS, 0);
    lights_on();
}

static void million_line(uint8_t y, uint8_t ink, uint16_t place, uint8_t len, int32_t v)
{
    letters(FONT_ROUND, ink, 1);
    from(y, place, len);
    number_put(v);
    text(T_M_MONTHS);
}

static void million(void)
{
    scene(SCENE_MILLION);
    heading(H_MILLIONAIRE, HEAD_Y);
    letters(FONT_ROUND, WHITE, 1);
    line(0, T_WELL);
    move_start(MOVE_COINS, 0);
    lights_on();
    letters(FONT_ROUND, GOLD, 1);
    from(136, T_TAKEN);
    sound(SOUND_RICH_1);
    ticks_wait(50);
    million_line(148, WHITE, T_QUARTER, played - 3);
    ticks_wait(100);
    sound(SOUND_RICH_2);
    ticks_wait(50);
    million_line(160, WHITE, T_HALF, played_half);
    ticks_wait(100);
    sound(SOUND_RICH_3);
    ticks_wait(50);
    million_line(172, WHITE, T_WHOLE, played_whole);
    ticks_wait(100);
    letters(FONT_ROUND, GOLD, 1);
    pen(72, 192);
    text(T_A_MILLION);
    number_put(played_whole);
    text(T_M_MONTHS);
    ticks_wait(100);
    letters(FONT_ROUND, WHITE, 1);
    from(210, T_BETTER);
    ticks_wait(100);
    sound(SOUND_RICH_4);
    ticks_wait(50);
    prompt(T_ENTER);
}

void *view_show(void)
{
    switch (show_what) {
    case SHOW_TITLE: title(); break;
    case SHOW_INTRO: intro(); break;
    case SHOW_KIND: kind(); break;
    case SHOW_KINDS: kinds(); break;
    case SHOW_QUALITY: quality_show(show_arg); break;
    case SHOW_QUALITY_BAD: quality_bad(show_arg); break;
    case SHOW_SELL: sell(); break;
    case SHOW_OFFERS: offers_show(); break;
    case SHOW_HOUSE: house(show_arg); break;
    case SHOW_COMPANY: company(); break;
    case SHOW_CHART: chart_show(); break;
    case SHOW_LOANS: loans(show_arg); break;
    case SHOW_NO_LOAN: no_loan(); break;
    case SHOW_NEWS: news_show(); break;
    case SHOW_WORK: work(); break;
    case SHOW_HARRY: harry(show_arg); break;
    case SHOW_DEAL: deal(); break;
    case SHOW_IDEAS: ideas_show(); break;
    case SHOW_ADVERTS: adverts(); break;
    case SHOW_PENCE: pence(); break;
    case SHOW_COPIES: copies(); break;
    case SHOW_BANKRUPT: bankrupt_show(); break;
    case SHOW_SCORE: score_show(); break;
    case SHOW_MILLION: million(); break;
    case SHOW_PHONE: phone();
    }
    scene_shown = show_what | 0x80;
    return 0;
}
