/* What the rules ask of the screens. On the Next, src/calls.c takes these to bank screens. In
 * test/rules, replay.c has them. */
#ifndef UI_H
#define UI_H

#include <stdint.h>

/* The screens. Each shows the state in rules.h. */
enum {
    SHOW_TITLE, SHOW_INTRO, SHOW_KIND, SHOW_KINDS, SHOW_QUALITY, SHOW_QUALITY_BAD, SHOW_SELL,
    SHOW_OFFERS, SHOW_HOUSE, SHOW_COMPANY, SHOW_CHART, SHOW_LOANS, SHOW_NO_LOAN, SHOW_NEWS,
    SHOW_WORK, SHOW_HARRY, SHOW_DEAL, SHOW_IDEAS, SHOW_ADVERTS, SHOW_PENCE, SHOW_COPIES,
    SHOW_BANKRUPT, SHOW_SCORE, SHOW_MILLION, SHOW_PHONE
};
void show(uint8_t what, uint8_t arg);

/* The questions. Each waits for a key that is an answer. */
uint8_t ask_digit(uint8_t least, uint8_t most);
uint8_t ask_yes(void);          /* Y or N */
uint8_t ask_idea(void);         /* 1 to 5, or 0 for ENTER */
void ask_enter(void);

/* show(SHOW_LOANS): the question under the amount */
#define LOANS_NONE      0
#define LOANS_PAY       1
#define LOANS_BORROW    2

#endif
