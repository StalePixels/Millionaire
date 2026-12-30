/* The rules of the game, with no hardware in them. test/rules compares them with the
 * original. docs/map.md has the rules in words. */
#ifndef RULES_H
#define RULES_H

#include <stdint.h>

typedef struct {
    int32_t cash;               /* total assets */
    int32_t made;               /* the last number of copies made */
    int32_t stock;              /* tapes, before the sales of the month */
    int32_t sold, sold_all;     /* tapes, this month and since the start */
    int32_t sold_most;          /* the most that the chart has seen */
    int32_t debt, interest;
    int32_t rates;              /* costs of each month */
    uint32_t appeal;            /* sales for each program and point of fame, in 1/65536 */
    int16_t programs, programs_shown;
    int16_t fame;               /* 1 to 20: the popularity */
    int16_t fade;               /* how fast the appeal gets less, in percent */
    int16_t rich;               /* months at 250000 or more */
    uint16_t copy_price;        /* pence */
    uint16_t scale;             /* of the chart: tapes for a row */
    uint16_t year;
    uint8_t month;
    uint8_t price_cut;          /* a tape makes 2.20 and not 2.60 */
    uint8_t crime;              /* CRIME_*, for the next news */
    uint8_t enquiry;            /* months until the next tax enquiry can come */
    uint8_t manager_gone, short_of_tapes;
    uint8_t idea_used[6];       /* 1 to 5 */
    uint8_t chart_n;            /* months in the chart */
    int32_t chart[12];
} game_t;

extern game_t g;
extern uint16_t seed;           /* of the random numbers */

enum { CRIME_NONE, CRIME_STOLEN, CRIME_COPIES, CRIME_BOTH };

/* The house of the month, by the assets */
enum { HOUSE_TERRACE, HOUSE_AVENUE, HOUSE_MANOR, HOUSE_OFFICES, HOUSE_PARK };

/* Harry's offers */
enum { HARRY_TAPES, HARRY_TWO, HARRY_FIVE, HARRY_NOTHING };

/* The news, in the order of the original's lines */
enum {
    NEWS_PRICES, NEWS_BAD_TIMES, NEWS_STOLEN, NEWS_COPIES, NEWS_BOTH,
    NEWS_XMAS_GOOD, NEWS_XMAS_POOR, NEWS_XMAS_FAIR,
    NEWS_FAIR_POOR, NEWS_FAIR_AVERAGE, NEWS_FAIR_RECORD,
    NEWS_MAGAZINE_GOOD, NEWS_MAGAZINE_OFF, NEWS_MAGAZINE_SMALL,
    NEWS_COMPUTERS, NEWS_FURNITURE, NEWS_BEST_PROGRAM, NEWS_REPAIRS,
    NEWS_TAX, NEWS_RUMOURS, NEWS_WEATHER,
    NEWS_EQUIPMENT, NEWS_MANAGER, NEWS_STAFF, NEWS_WORKS, NEWS_BUGS, NEWS_PRAISE,
    NEWS_OFFICE, NEWS_POLICY, NEWS_HOST, NEWS_ENQUIRY, NEWS_RATES
};
#define NEWS_MOST 8
extern uint8_t news[NEWS_MOST], news_n;
extern int32_t news_tax;

extern int32_t offers[6];       /* 1 to 5, for the first program */
extern int32_t selling_price;
extern int16_t score;
/* Months since the start, and the guesses for 500000 and 1000000 */
extern int32_t played, played_half, played_whole;

#define QUALITY_WRITTEN 0
#define QUALITY_SHOWN   1
#define QUALITY_IDEAS   2
#define QUALITY_HOLDS   3
extern uint8_t quality[4];

/* game.c: a game from its introduction to its end */
void *game_play(void);

/* month.c */
uint16_t random_below(uint16_t n);      /* INT(RND*n) */
void game_start(void);
void appeal_set(uint8_t kind);          /* 1 to 9, or 0 for no kind */
void quality_count(void);
void offers_make(void);
void offer_take(uint8_t n);
uint8_t house_choose(void);
void month_start(void);
void month_limits(void);
void chart_add(void);
void news_make(void);
void work_do(uint8_t n);
uint8_t harry_offer(void);
void harry_deal(uint8_t offer);
void idea_use(uint8_t n);
void advert_buy(uint8_t n);
uint8_t copies_price(uint8_t n);
void copies_make(uint8_t n);
void debts_pay(void);
void debts_grow(void);
uint8_t debts_borrow(void);             /* 0: no more */
void month_sell(void);
void programs_age(void);
uint8_t bankrupt(void);
void score_make(void);
void played_make(void);

/* sums.c: the sums of the Spectrum's ROM, with its rounding, rounded down to a whole
 * number. a and b are not negative. */
int32_t sum_times(int32_t a, uint8_t tenths);               /* a * tenths/10 */
int32_t sum_percent(uint32_t a16, uint8_t percent);         /* a/65536/100 * percent */
int32_t sum_sales(uint8_t fame, uint32_t a16, int16_t n);  /* fame * a/65536 * n */
int32_t sum_copies(int32_t cash, uint16_t made, uint16_t pence);
int32_t sum_score(int32_t cash, int16_t fame);              /* cash/250000*80 + fame */
int32_t sum_share(uint16_t r, int32_t cash);                /* r/65536 * cash / 4 */
int16_t sum_part(int16_t a, uint8_t b);                     /* a / b */

#endif
