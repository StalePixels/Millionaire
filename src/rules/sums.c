/* The numbers of BASIC have 32 bits and an exponent. Its products are rounded, and its
 * quotients only when the first number's bits are not below the second's: a fault of the
 * ROM. The game rounds down so often that a last bit can cost a pound. */
#include <stdint.h>

#include "rules.h"

typedef struct {
    uint32_t m;                 /* the top bit is set, or it is 0 */
    int16_t e;                  /* the value is m * 2^(e - 32) */
    uint8_t neg;
} real_t;

static real_t x, y;

static void real(real_t *r, int32_t v, uint8_t shift)
{
    r->neg = v < 0;
    r->m = v < 0 ? 0 - (uint32_t)v : (uint32_t)v;
    r->e = 32 - shift;
    if (!r->m)
        return;
    while (!(r->m & 0x80000000UL)) {
        r->m <<= 1;
        --r->e;
    }
}

static void round_up(void)
{
    if (!++x.m) {
        x.m = 0x80000000UL;
        ++x.e;
    }
}

/* x = x * y */
static void times(void)
{
    uint32_t high = 0, low = x.m;
    uint8_t n, carry, bit;

    if (!x.m || !y.m) {
        x.m = 0;
        return;
    }
    for (n = 32; n; --n) {
        carry = 0;
        if (low & 1) {
            high += y.m;
            carry = high < y.m;
        }
        low >>= 1;
        if (high & 1)
            low |= 0x80000000UL;
        high >>= 1;
        if (carry)
            high |= 0x80000000UL;
    }
    x.neg ^= y.neg;
    x.e += y.e;
    if (!(high & 0x80000000UL)) {
        high <<= 1;
        if (low & 0x80000000UL)
            high |= 1;
        low <<= 1;
        --x.e;
    }
    bit = (low & 0x80000000UL) != 0;
    x.m = high;
    if (bit)
        round_up();
}

/* x = x / y */
static void over(void)
{
    uint32_t rest = x.m, q = 0;
    uint8_t n, large, carry;

    if (!rest)
        return;
    x.neg ^= y.neg;
    x.e -= y.e;
    large = rest >= y.m;
    if (large) {
        ++x.e;
        rest -= y.m;
        q = 1;
        n = 31;
    } else
        n = 32;
    for (; n; --n) {
        carry = (rest & 0x80000000UL) != 0;
        rest <<= 1;
        q <<= 1;
        if (carry || rest >= y.m) {
            rest -= y.m;
            q |= 1;
        }
    }
    x.m = q;
    if (large) {                            /* the next bit */
        carry = (rest & 0x80000000UL) != 0;
        rest <<= 1;
        if (carry || rest >= y.m)
            round_up();
    }
}

/* x = x + y. The ROM moves the smaller number to the right, and rounds it there. */
static void plus(void)
{
    real_t t;
    uint8_t bit = 0, less = 0;
    int16_t n;

    if (!y.m)
        return;
    if (!x.m) {
        x = y;
        return;
    }
    if (x.e < y.e) {
        t = x;
        x = y;
        y = t;
    }
    n = x.e - y.e;
    if (n > 32)
        return;
    for (; n; --n) {
        less |= bit;
        bit = (uint8_t)y.m & 1;
        y.m >>= 1;
    }
    if (bit && (less || !y.neg || x.neg))   /* a half of a negative number goes down */
        ++y.m;
    if (x.neg == y.neg) {
        x.m += y.m;
        if (x.m < y.m) {
            bit = (uint8_t)x.m & 1;
            x.m = x.m >> 1 | 0x80000000UL;
            ++x.e;
            if (bit)
                round_up();
        }
        return;
    }
    if (x.m < y.m) {
        x.m = y.m - x.m;
        x.neg = y.neg;
    } else
        x.m -= y.m;
    if (x.m)
        while (!(x.m & 0x80000000UL)) {
            x.m <<= 1;
            --x.e;
        }
}

/* INT x */
static int32_t whole(void)
{
    uint32_t v = x.m, lost = 0;
    int16_t n = 32 - x.e;

    if (!v)
        return 0;
    for (; n > 0; --n) {
        lost |= v & 1;
        v >>= 1;
    }
    if (!x.neg)
        return (int32_t)v;
    /* WORKAROUND(z88dk i32-minus-i16-byte2): plain, -(int32_t)v - lost. ~v is -v - 1. */
    return (int32_t)(lost ? ~v : 0 - v);
}

/* The constants, as BASIC keeps them in the lines of the program */
static void tenths_real(uint8_t tenths)
{
    static const uint32_t bits[4] = { 0xA6666666UL, 0x8CCCCCCDUL, 0xC0000000UL, 0x86666666UL };

    y.neg = 0;
    y.e = tenths < 20 ? 1 : 2;
    y.m = bits[tenths == 26 ? 0 : tenths == 22 ? 1 : tenths == 15 ? 2 : 3];
}

int32_t sum_times(int32_t a, uint8_t tenths)
{
    real(&x, a, 0);
    tenths_real(tenths);
    times();
    return whole();
}

int32_t sum_percent(uint32_t a16, uint8_t percent)
{
    real(&x, (int32_t)a16, 16);
    real(&y, 100, 0);
    over();
    real(&y, percent, 0);
    times();
    return whole();
}

int32_t sum_sales(uint8_t fame, uint32_t a16, int16_t n)
{
    real(&x, fame, 0);
    real(&y, (int32_t)a16, 16);
    times();
    real(&y, n, 0);
    times();
    return whole();
}

int32_t sum_copies(int32_t cash, uint16_t made, uint16_t pence)
{
    uint32_t total = (uint32_t)made * pence;
    int32_t pounds;

    /* A price is a whole number of pounds, or a half or three quarters of one. */
    pounds = (int32_t)(total / 100);
    if (total % 100)
        ++pounds;
    return cash - pounds;
}

int32_t sum_score(int32_t cash, int16_t fame)
{
    real(&x, cash, 0);
    real(&y, 250000, 0);
    over();
    real(&y, 80, 0);
    times();
    real(&y, fame, 0);
    plus();
    return whole();
}

int32_t sum_share(uint16_t r, int32_t cash)
{
    real(&x, r, 16);
    real(&y, cash, 0);
    times();
    x.e -= 2;
    return whole();
}

int16_t sum_part(int16_t a, uint8_t b)
{
    real(&x, a, 0);
    real(&y, b, 0);
    over();
    return (int16_t)whole();
}
