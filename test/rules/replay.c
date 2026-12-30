/* Plays our rules with the keys of a list, and writes what original.c writes.
 * replay SEED KEYS CASH
 * replay SEED KEYS CASH shows   what test/next/play.py needs: each screen, and the state in
 *                          the memory of the Next at each question
 * replay SEED auto CASH N       a player that chooses at random plays, in the way N: it prints
 *                          the keys only */
#include <stdio.h>
#include <stdlib.h>
#include "../../src/rules/state.c"
#include "../../src/rules/ui.h"

#include <string.h>
static const char *keys;
static int automatic, way;
static long cash;
static int loans;
static int any(int n) { return rand() / 7 % n; }

/* Ways 0 to 3 are careless. The others want to be rich. */
static int choose(const char *what, int least, int most)
{
    int n;

    if (way == 3 && (g.debt < 7000 || any(3))) {   /* borrows all that he can */
        if (*what == 'y')
            return loans == LOANS_PAY && any(12) ? 'N' : 'Y';
        if (least == 1 && most == 6)
            return '5';
        if (*what == 'i')
            return 'E';
        if (least == 0)
            return '0';
    }
    if (way < 4) {
        if (*what == 'y')
            return any(2) ? 'Y' : 'N';
        if (*what == 'i')
            return any(3) ? '1' + any(5) : 'E';
        n = least + any(most - least + 1);
        if (most == 6 && least == 1 && n == 6 && any(4))
            n = 1;
        return '0' + n;
    }
    if (*what == 'y')
        return any(way + 4) ? 'Y' : 'N';
    if (*what == 'i')
        return g.cash > 6000 ? '1' + any(5) : any(2) ? '2' : '4';
    if (least == 1 && most == 6)
        return "111234"[any(6)];
    if (most == 7)
        return g.cash > 40000 ? '7' - any(3) : g.cash > 4000 ? '5' + any(2) : '0' + any(5);
    if (most == 4)
        return g.stock > 5000 + g.sold && any(4) ? '0' : '4' - any(way - 2 > 4 ? 4 : way - 2);
    if (least == 0 && most == 6)
        return g.cash > 7500 ? '6' : g.cash > 3000 ? '5' : '1' + any(4);
    return '0' + least + any(most - least + 1);
}


static void state(const char *what, int key)
{
    printf("%s %c seed=%d ass=%.5f st=%d.00000 st1=%d.00000 sale=%d.00000 spec=%.5f pc=%d.00000 ms=%d.00000 ts=%d.00000 dup=%d.00000 "
        "dp=%d.00000 dup2=%d.00000 ex=%d.00000 prof=%s bor2=%d.00000 int2=%d.00000 crime=%d.00000 tx=%d.00000 tag=%d.00000 so=%d.00000 "
        "mill=%d.00000 bus=%d.00000 art=%d.00000 c2=%d.00000 rev=%d.00000 tv=%d.00000 month=%d.00000 year=%d.00000 y=%d.00000 gph=%d.00000 msmm=%d.00000\n",
        what, key, seed, (double)g.cash, g.programs, g.programs_shown, g.fame, g.appeal / 65536.0, g.fade, g.sold, g.sold_all, g.made,
        g.copy_price, g.stock, g.rates, g.price_cut ? "2.20000" : "2.60000", g.debt, g.interest, g.crime, g.enquiry, g.manager_gone,
        g.short_of_tapes, g.rich, g.idea_used[1], g.idea_used[2], g.idea_used[3], g.idea_used[4], g.idea_used[5], g.month, g.year,
        g.chart_n, g.scale, g.sold_most);
}

static int shows;

static void hex(long v, int n) { for (; n; --n, v >>= 8) printf("%02x", (int)(v & 255)); }

/* game_t as the Next has it: no gaps, the low byte first */
static void memory(void)
{
    int n;

    hex(g.cash, 4); hex(g.made, 4); hex(g.stock, 4); hex(g.sold, 4); hex(g.sold_all, 4); hex(g.sold_most, 4); hex(g.debt, 4);
    hex(g.interest, 4); hex(g.rates, 4); hex(g.appeal, 4); hex(g.programs, 2); hex(g.programs_shown, 2); hex(g.fame, 2);
    hex(g.fade, 2); hex(g.rich, 2); hex(g.copy_price, 2); hex(g.scale, 2); hex(g.year, 2); hex(g.month, 1); hex(g.price_cut, 1);
    hex(g.crime, 1); hex(g.enquiry, 1); hex(g.manager_gone, 1); hex(g.short_of_tapes, 1);
    for (n = 0; n != 6; ++n)
        hex(g.idea_used[n], 1);
    hex(g.chart_n, 1);
    for (n = 0; n != 12; ++n)
        hex(g.chart[n], 4);
}

static int next(const char *what, int least, int most)
{
    static int asked, sum;
    int k;

    if (automatic) {
        if (++asked > 3000)
            exit(0);
        k = *what == 'e' ? 'E' : choose(what, least, most);
        if (most == 8) {                /* 20 points, most of the time */
            static int n;
            k = n == 3 ? 20 - sum : way & 1 ? 1 + any(8) : 3 + any(5);
            if (n == 3 && (k < 1 || k > 8))
                k = 1;
            sum = n == 3 ? 0 : sum + k;
            n = (n + 1) & 3;
            k += '0';
        }
        putchar(k);
        return k;
    }
    if (shows) {
        if (!*keys)
            exit(0);
        printf("ask %c ", *keys);
        hex(seed, 2);
        putchar(' ');
        memory();
        putchar('\n');
        return *keys++;
    }
    if (!*keys) {
        state("end", '-');
        exit(0);
    }
    state(what, *keys);
    return *keys++;
}

void show(uint8_t what, uint8_t arg)
{
    if (what == SHOW_LOANS)
        loans = arg;
    if (what == SHOW_INTRO)
        g.cash = cash;
    if (shows) {
        int n;

        printf("show %d %d", what, arg);
        if (what == SHOW_NEWS)
            for (n = 0; n != news_n; ++n)
                printf(" %d", news[n]);
        putchar('\n');
    }
}
uint8_t ask_digit(uint8_t least, uint8_t most)
{
    int k;

    do
        k = next("digit", least, most);
    while (k < '0' + least || k > '0' + most);
    return k - '0';
}
uint8_t ask_yes(void)
{
    int k;

    do
        k = next("yes", 0, 0);
    while (k != 'Y' && k != 'N');
    return k == 'Y';
}
uint8_t ask_idea(void)
{
    int k;

    do
        k = next("idea", 0, 0);
    while (k != 'E' && (k < '1' || k > '5'));
    return k == 'E' ? 0 : k - '0';
}
void ask_enter(void) { while (next("enter", 0, 0) != 'E') ; }

int main(int argc, char **argv)
{
    seed = atoi(argv[1]);
    keys = argv[2];
    cash = atol(argv[3]);
    if (!strcmp(keys, "auto")) {
        automatic = 1;
        way = atoi(argv[4]);
        srand(seed * 31 + way);
        game_play();
        return 0;
    }
    shows = argc > 4;
    game_play();
    if (shows)
        return 0;
    state("over", '-');
    return 0;
}
