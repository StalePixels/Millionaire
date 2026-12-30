/* What happens in a month. The order of the random numbers is that of the original. */
#include <stdint.h>
#include <string.h>

#include "rules.h"

/* ---- random numbers: the ones of the Spectrum's ROM ---- */

static void random_next(void)
{
    uint32_t n = ((uint32_t)seed + 1) * 75;

    n = (n & 0xFFFF) - (n >> 16);           /* n mod 65537 */
    if (n & 0x80000000UL)
        n += 65537UL;
    seed = (uint16_t)(n - 1);
}

uint16_t random_below(uint16_t n)
{
    random_next();
    return (uint16_t)((uint32_t)seed * n >> 16);
}

/* ---- the start ---- */

void game_start(void)
{
    memset(&g, 0, sizeof g);
    g.year = 1984;
    g.programs = 1;
    g.cash = 500;
    g.fame = 10;
    g.rates = 80;
}

void appeal_set(uint8_t kind)
{
    static const uint8_t least[10] = { 24, 35, 26, 20, 15, 20, 17, 15, 17, 20 };

    random_next();
    g.appeal = ((uint32_t)least[kind] << 16) + (uint32_t)seed * (kind == 4 || kind == 7 ? 20 : 10);
}

void quality_count(void)
{
    uint8_t v = quality[QUALITY_WRITTEN];

    if (v < 3)
        --g.fame;
    if (v < 2)
        --g.fame;
    v = quality[QUALITY_SHOWN];
    if (v < 3)
        --g.fame;
    if (v < 2)
        --g.fame;
    for (v = QUALITY_IDEAS; v <= QUALITY_HOLDS; ++v) {
        if (quality[v] < 2) {
            g.fame -= 5;
            g.fade += 10;
        }
        if (quality[v] < 4) {
            g.fame -= 2;
            g.fade += 5;
        }
        if (quality[v] < 6) {
            g.fame -= 2;
            g.fade += 2;
        }
        if (quality[v] > 6)
            g.fade -= 6;
        if (quality[v] > 7)
            g.fade -= 4;
    }
}

/* ---- the first program, for sale ---- */

static int32_t offer(uint8_t least, uint8_t range, uint8_t halves)
{
    int32_t v = (int32_t)g.fame * (least + random_below(range)) * halves;

    return v < 0 ? 0 : v >> 1;
}

void offers_make(void)
{
    offers[1] = offer(5, 8, 10);
    offers[3] = offer(1, 10, 8);
    offers[2] = offer(3, 10, 6);
    offers[4] = offer(2, 10, 9);
    offers[5] = offer(4, 10, 7);
}

void offer_take(uint8_t n)
{
    g.cash += offers[n];
    --g.programs;
}

/* ---- the start of a month ---- */

uint8_t house_choose(void)
{
    if (g.cash >= 250000) {
        g.rates = 1500;
        ++g.rich;
        return HOUSE_PARK;
    }
    if (g.cash >= 100000) {
        g.rates = 1000;
        g.rich = 0;
        return HOUSE_OFFICES;
    }
    if (g.cash >= 50000) {
        g.rates = 400;
        return HOUSE_MANOR;
    }
    if (g.cash >= 25000) {
        g.rates = 200;
        return HOUSE_AVENUE;
    }
    return HOUSE_TERRACE;                   /* the rates stay as they were */
}

/* The next month. The screen of the company shows g after this. */
void month_start(void)
{
    if (++g.month > 12) {
        g.month = 1;
        ++g.year;
    }
    g.stock -= g.sold;
    g.programs_shown = g.programs;
}

void month_limits(void)
{
    if (g.fame < 3)
        g.fame = 3;
    if (g.fame > 17)
        g.fame = 17;
    if (g.enquiry)
        --g.enquiry;
}

void chart_add(void)
{
    if (g.chart_n >= 12) {
        g.chart_n = 0;
        g.sold_most = g.sold;
    }
    g.chart[g.chart_n++] = g.sold;
    if (g.sold_most <= g.sold) {
        if (g.sold < 1600)
            g.scale = 100;
        else if (g.sold < 3200)
            g.scale = 200;
        else if (g.sold < 6000)
            g.scale = 400;
        else
            g.scale = 600;
        if (g.sold > 9000)
            g.scale = 800;
        g.sold_most = g.sold;
    }
}

/* ---- the news ---- */

static void told(uint8_t n) { news[news_n++] = n; }

static void costs(uint8_t n, int32_t pounds)
{
    told(n);
    g.cash -= pounds;
}

/* Returns when one of them ends the news. */
static uint8_t news_first(void)
{
    if (g.year == 1985 && g.month == 6) {
        told(NEWS_PRICES);
        g.price_cut = 1;
        return 1;
    }
    if (g.year == 1986 && g.month == 6) {
        told(NEWS_BAD_TIMES);
        g.fade += 5;
        g.fame -= 4;
        return 1;
    }
    switch (g.crime) {
    case CRIME_STOLEN:
        costs(NEWS_STOLEN, 10000);
        g.fame -= 10;
        g.fade += 20;
        break;
    case CRIME_COPIES:
        costs(NEWS_COPIES, 5000);
        g.fame -= 3;
        g.programs -= 2;
        break;
    case CRIME_BOTH:
        costs(NEWS_BOTH, 50000);
        g.fame -= 15;
        g.fade += 20;
        g.programs -= 2;
        break;
    default:
        return 0;
    }
    g.crime = CRIME_NONE;
    return 1;
}

static uint8_t news_small(void)
{
    if (g.cash < 10000)
        return 0;
    switch (1 + random_below(30)) {
    case 3:
        costs(NEWS_COMPUTERS, 5000);
        return 1;
    case 25:
        costs(NEWS_FURNITURE, 2000);
        return 1;
    case 20:
        told(NEWS_BEST_PROGRAM);
        g.fame += 10;
        return 1;
    case 15:
        costs(NEWS_REPAIRS, 4000);
        return 1;
    }
    return 0;
}

/* Returns the number that it took. */
static uint8_t news_large(void)
{
    uint8_t n = 1 + (uint8_t)random_below(45);

    switch (n) {
    case 1:
        costs(NEWS_EQUIPMENT, 12000);
        break;
    case 2:
        if (g.manager_gone)
            break;
        g.manager_gone = 1;
        costs(NEWS_MANAGER, 25000);
        break;
    case 3:
        costs(NEWS_STAFF, 4000);
        break;
    case 4:
        costs(NEWS_WORKS, 6500);
        break;
    case 5:
        costs(NEWS_BUGS, 5000);
        g.fame -= 15;
        --g.programs;
        break;
    case 6:
        told(NEWS_PRAISE);
        g.fame += 10;
        break;
    case 7:
        costs(NEWS_OFFICE, 16500);
        break;
    case 8:
        told(NEWS_POLICY);
        g.programs >>= 1;
        g.fame += 5;
        break;
    case 9:
        costs(NEWS_HOST, 20000);
        g.fame += 10;
        break;
    }
    return n;
}

void news_make(void)
{
    uint8_t xmas = (uint8_t)random_below(3), fair = (uint8_t)random_below(3);
    uint8_t rare = 1 + (uint8_t)random_below(30), n = 0;

    random_next();                          /* the original takes one that it never uses */
    news_n = 0;
    if (news_first())
        return;
    if (g.month == 12) {
        told(NEWS_XMAS_GOOD + xmas);
        if (!xmas)
            g.fame += 4;
        else if (xmas == 1)
            g.fame -= 5;
    }
    if (g.month == 4 || g.month == 8) {
        told(NEWS_FAIR_POOR + fair);
        if (!fair)
            g.fame -= 4;
        else if (fair == 2)
            g.fame += 2;
    }
    if (g.fame > 17) {
        told(NEWS_MAGAZINE_GOOD);
        ++g.fame;
    } else if (g.fame < 6)
        told(NEWS_MAGAZINE_OFF);
    else if (g.fame > 13)
        told(NEWS_MAGAZINE_SMALL);
    if (news_small())
        return;
    if (g.cash >= 50000) {
        news_tax = 10000 + random_below(5000);
        if (random_below(50) == 9)
            costs(NEWS_TAX, news_tax);
    }
    if (rare == 8) {
        told(NEWS_RUMOURS);
        g.fame -= 8;
    }
    if (g.month <= 4 && rare == 5) {
        told(NEWS_WEATHER);
        g.fame -= 10;
    }
    if (g.cash >= 50000)
        n = news_large();
    if (g.cash < 100000 || g.enquiry)
        return;
    if (n == 20) {
        costs(NEWS_ENQUIRY, 39000);
        g.fame -= 7;
        g.enquiry = 12;
    }
    if (n == 25) {
        told(NEWS_RATES);
        g.rates += 250;
    }
}

/* ---- the work, Harry, the ideas ---- */

void work_do(uint8_t n)
{
    if (n == 1 || n == 4)
        ++g.programs;
    if (n == 3)
        g.fame += 3;
    if (n == 4)
        --g.fame;
}

uint8_t harry_offer(void) { return (uint8_t)random_below(4); }

void harry_deal(uint8_t offer)
{
    switch (offer) {
    case HARRY_TAPES:
        g.cash -= 750;
        g.stock += 5000;
        return;
    case HARRY_TWO:
        g.cash -= 350;
        g.programs += 2;
        g.fame += 8;
        break;
    default:
        g.cash -= 750;
        g.programs += 5;
        if (!random_below(4))
            g.crime = CRIME_COPIES;
    }
    if (!random_below(6))
        g.crime = CRIME_STOLEN;
}

void idea_use(uint8_t n)
{
    static const uint8_t fame[6] = { 0, 7, 8, 9, 3, 14 };
    /* WORKAROUND(z88dk i32-minus-i16-byte2): plain, prices above 0 and g.cash -= price[n].
     * That takes bits 16 to 23 of the cash from a flag. */
    static const int16_t cash[6] = { 0, -3000, 0, -4000, 0, -5000 };

    if (g.idea_used[n])
        return;
    g.idea_used[n] = 1;
    g.cash += cash[n];
    g.fame += fame[n];
}

/* ---- the marketing ---- */

void advert_buy(uint8_t n)
{
    static const int8_t fame[8] = { -5, -2, -1, 0, 2, 4, 8, 12 };
    /* WORKAROUND(z88dk i32-minus-i16-byte2): plain, prices above 0, as in idea_use */
    static const int16_t cash[8] = { 0, -100, -250, -500, -1000, -2500, -5000, -10000 };

    g.fame += fame[n];
    g.cash += cash[n];
}

/* Returns 0 when there are no copies this month. */
uint8_t copies_price(uint8_t n)
{
    static const uint8_t pence[5] = { 0, 50, 75, 100, 150 };

    if (!n)
        return 0;
    g.copy_price = pence[n];
    if (n == 1) {
        g.fame -= 2;
        ++g.fade;
    } else if (n == 2)
        --g.fame;
    else if (n == 4)
        --g.fade;
    return 1;
}

void copies_make(uint8_t n)
{
    static const uint16_t made[7] = { 0, 100, 250, 500, 1000, 2500, 5000 };

    g.made = made[n];
    g.cash = sum_copies(g.cash, made[n], g.copy_price);
    g.stock += made[n];
}

/* ---- the loans ---- */

void debts_pay(void)
{
    g.cash -= g.debt + g.interest;
    g.debt = g.interest = 0;
}

void debts_grow(void) { g.interest += g.debt / 10; }

/* A fault of the original: when the bank says no, the debt grows all the same. */
uint8_t debts_borrow(void)
{
    g.debt += 1000;
    g.interest += 100;
    if (g.debt - g.cash > 5000)
        return 0;
    g.cash += 1000;
    return 1;
}

/* ---- the end of a month ---- */

void month_sell(void)
{
    if (g.programs > 24)
        ++g.fade;
    if (g.fade > 60)
        g.fade = 60;
    if (g.fade < 0)
        g.fade = 0;
    if (g.month == 12 && g.year > 1985)
        g.fade += 2;
    g.appeal -= (uint32_t)sum_percent(g.appeal, (uint8_t)g.fade) << 16;
    if (g.programs_shown) {                 /* else g.sold stays: a fault of the original */
        if (g.fame > 20)
            g.fame = 20;
        if (g.fame < 1)
            g.fame = 1;
        if (!g.stock)
            g.sold = 0;
        else {
            g.sold = sum_sales((uint8_t)g.fame, g.appeal, g.programs);
            if (g.sold > g.stock) {
                g.sold = g.stock;
                g.short_of_tapes = 1;
            }
        }
        if (g.sold < 0)
            g.sold = 0;
        g.sold_all += g.sold;
        g.cash += sum_times(g.sold, g.price_cut ? 22 : 26);
    }
    g.cash -= g.rates;
}

uint8_t bankrupt(void) { return g.cash < -100 || g.debt + g.interest - g.cash > 10000; }

void programs_age(void)
{
    int16_t old;

    if (g.year == 1984)
        return;
    old = sum_part(g.programs, 12);
    if (!random_below(3))
        g.programs -= old;
}

/* ---- the end ---- */

void played_make(void)
{
    played = g.month + 12 * (int32_t)(g.year - 1984);
    played_half = sum_times(played, 15);
    played_whole = sum_times(played, 21);
}

void score_make(void)
{
    int32_t v;

    if (g.cash > 0) {
        random_next();
        selling_price = g.cash - 1 - sum_share(seed, g.cash);
    }
    if (g.fame <= 0)
        g.fame = 0;
    else if (g.fame > 20)
        g.fame = 20;
    v = sum_score(g.cash, g.fame);
    /* A fault of the original: a score of exactly 100 becomes 0. */
    score = v > 100 ? 100 : v > 0 && v < 100 ? (int16_t)v : 0;
}
