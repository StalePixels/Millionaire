/* Runs the original's BASIC in the ROM of a 48K Spectrum, with keys from a list, and
 * writes the state of the game at each question. replay.c does the same with our rules.
 *
 * original ROM TAPE SEED KEYS CASH    KEYS: Y, N, digits, and E for ENTER. At the end of the
 *                                 list the run stops. SEED: the ROM's, when a game starts.
 *                                 CASH: the money at the start, 500 in a real game.
 * original ROM TAPE sums          random sums, by the ROM's calculator */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "z80.h"

static z80_t z;
static uint8_t tape[65536];
static const char *keys;
static int seed;
#define W(a) (z.mem[a] | z.mem[(a) + 1] << 8)

static double fp(const uint8_t *p)
{
    double v;

    if (!p[0]) {
        v = p[2] | p[3] << 8;
        return p[1] ? v - 65536 : v;
    }
    v = ((uint32_t)(p[1] | 0x80) << 24 | (uint32_t)p[2] << 16 | p[3] << 8 | p[4]) * pow(2, p[0] - 160);
    return p[1] & 0x80 ? -v : v;
}

/* A number variable, by its name in lower case. 0 when BASIC does not have it yet. */
static double var(const char *name)
{
    uint8_t *p = z.mem + W(23627);
    int n = (int)strlen(name), k;

    while (*p != 0x80) {
        switch (*p >> 5) {
        case 3:
            if (n == 1 && (*p & 31) == (*name & 31))
                return fp(p + 1);
            p += 6;
            break;
        case 5:
            for (k = 1; !(p[k] & 0x80); ++k)
                ;
            if (k + 1 == n && (*p & 31) == (*name & 31)) {
                int i, same = 1;
                for (i = 1; i < n; ++i)
                    same &= (p[i] & 0x7F) == name[i];
                if (same)
                    return fp(p + n);
            }
            p += k + 6;
            break;
        case 7:
            if (n == 1 && (*p & 31) == (*name & 31))
                return fp(p + 1);
            p += 19;
            break;
        default:
            p += 3 + (p[1] | p[2] << 8);
        }
    }
    return 0;
}

static void state(const char *what, int key)
{
    static const char *names[] = { "ass", "st", "st1", "sale", "spec", "pc", "ms", "ts", "dup", "dp", "dup2", "ex", "prof",
        "bor2", "int2", "crime", "tx", "tag", "so", "mill", "bus", "art", "c2", "rev", "tv", "month", "year", "y", "gph", "msmm", 0 };
    int n;

    printf("%s %c seed=%d", what, key, W(23670));
    for (n = 0; names[n]; ++n)
        printf(" %s=%.5f", names[n], var(names[n]));
    printf("\n");
}

static void ret(void) { z.pc = W(z.sp); z.sp += 2; }

static void interrupt(void)
{
    z.sp -= 2;
    z.mem[z.sp] = z.pc & 255;
    z.mem[z.sp + 1] = z.pc >> 8;
    z.pc = 0x38;
}

/* Gives the variable ass a value. */
static void cash_set(uint32_t v)
{
    uint8_t *p = z.mem + W(23627);
    int e = 160;

    while (!(p[0] == 0xA1 && p[1] == 's' && p[2] == ('s' | 0x80)))
        ++p;
    while (!(v >> 31)) {
        v <<= 1;
        --e;
    }
    p[3] = e;
    p[4] = (v >> 24) & 0x7F;
    p[5] = v >> 16;
    p[6] = v >> 8;
    p[7] = v;
}

static int asked;
static uint32_t cash;

static void key_scan(void)
{
    int line = W(23621), want = 0, e;
    static int mill_shown;

    z.d = z.e = 0xFF;
    z.f |= 0x40;
    /* INKEY$ calls it from 0x2634 on. The interrupt gets no key. */
    if (W(z.sp) < 0x2600 || W(z.sp) > 0x2700) {
        ret();
        return;
    }
    (void)mill_shown;
    if (line == 518 || line == 9555 || line == 9600 || line == 9805) {
        if (!*keys) {
            state("end", '-');
            exit(0);
        }
        want = *keys++;
        state(line == 518 ? "idea" : line == 9555 ? "yes" : line == 9600 ? "enter" : "digit", want);
        ++asked;
        if (want == 'E')
            want = 13;
        for (e = 0; e < 39 && z.mem[0x205 + e] != want; ++e)
            ;
        z.e = e;
    }
    ret();
}

/* LD-BYTES: the next block of the tape. */
static long at = 40;
static void load(void)
{
    int n = tape[at + 3] | tape[at + 4] << 8, k;
    uint8_t *p = tape + at + 5;
    int want = z.d << 8 | z.e;

    if (p[0] == z.a) {
        for (k = 0; k < want && k < n - 2; ++k)
            z.mem[(uint16_t)((z.ix) + k)] = p[1 + k];
        z.ix += want;
        z.d = z.e = 0;
        z.f |= 1;
    } else
        z.f &= ~1;
    at += 5 + n;
    ret();
}

/* EDITOR: LOAD "" as if it had been typed. */
static void type_load(void)
{
    static const uint8_t line[] = { 0xEF, 0x22, 0x22, 0x0D, 0x80 };
    uint16_t e = W(23641);
    int a;

    memcpy(z.mem + e, line, 5);
    for (a = 23649; a != 23655; a += 2) {   /* WORKSP, STKBOT, STKEND */
        z.mem[a] = (e + 5) & 255;
        z.mem[a + 1] = (e + 5) >> 8;
    }
    ret();
}

static void run(void)
{
    long n;

    for (n = 1;; ++n) {
        switch (z.pc) {
        case 0x0556: load(); continue;
        case 0x0F2C: type_load(); continue;
        case 0x028E: key_scan(); continue;
        case 0x03B5: ret(); continue;                /* BEEPER */
        case 0x0C55: z.mem[23692] = 255; break;      /* no question before a scroll */
        case 0x1303:                                 /* a report: the program has stopped */
            printf("report %d line %d\n", z.mem[23610] + 1, W(23621));
            exit(1);
        }
        if (z.mem[z.pc] == 0x76) {
            ++z.pc;
            interrupt();
        } else if (!(n % 20000) && z.pc > 0x100 && (z.mem[0x5C00] || 1))
            interrupt();
        z80_step(&z);
        if (seed >= 0 && W(23621) == 9004) {
            z.mem[23670] = seed & 255;
            z.mem[23671] = seed >> 8;
            seed = -1;
            cash_set(cash);
        }
    }
}

/* ---- sums ---- */

static uint8_t negative;
static void put(uint8_t *p, uint8_t e, uint32_t m)
{
    p[0] = e;
    p[1] = ((m >> 24) & 0x7F) | negative;
    p[2] = m >> 16;
    p[3] = m >> 8;
    p[4] = m;
}

static uint32_t man(const uint8_t *p) { return (uint32_t)(p[1] | 0x80) << 24 | (uint32_t)p[2] << 16 | p[3] << 8 | p[4]; }

static void sum(uint8_t op, uint8_t ea, uint32_t a, uint8_t eb, uint32_t b)
{
    uint8_t *s = z.mem + 0x9000;

    put(s, ea, a);
    negative = op == 15 && (a & 2) ? 0x80 : 0;
    put(s + 5, eb, b);
    negative = 0;
    z.mem[23653] = 0x0A; z.mem[23654] = 0x90;       /* STKEND */
    z.mem[23656] = 0x92; z.mem[23657] = 0x5C;       /* MEM */
    z.mem[0x8000] = 0xEF; z.mem[0x8001] = op; z.mem[0x8002] = 0x38; z.mem[0x8003] = 0;
    z.pc = 0x8000;
    z.sp = 0xA000;
    z.iy = 0x5C3A;
    while (z.pc != 0x8003)
        z80_step(&z);
    printf("%d %u %u %u %u %u %u %u\n", op, ea, a, eb, b, s[0], man(s), s[1] >> 7);
}

static uint32_t any(void) { return (uint32_t)(rand() & 0xFFFF) << 16 | (rand() & 0xFFFF); }

int main(int argc, char **argv)
{
    FILE *f;
    int n;

    (void)argc;
    if (!(f = fopen(argv[1], "rb")) || fread(z.mem, 1, 16384, f) != 16384)
        return 2;
    fclose(f);
    if (!(f = fopen(argv[2], "rb")) || !fread(tape, 1, sizeof tape, f))
        return 2;
    fclose(f);
    if (!strcmp(argv[3], "sums")) {
        for (n = 0; n != 40000; ++n)
            sum(4 + (n & 1), 100 + rand() % 60, any() | 0x80000000u, 100 + rand() % 60, any() | 0x80000000u);
        for (n = 0; n != 40000; ++n) {              /* few bits, as in the game */
            uint32_t a = 1 + rand() % 5000, b = 1 + rand() % 300;
            uint8_t ea = 160, eb = 160;
            while (!(a >> 31)) a <<= 1, --ea;
            while (!(b >> 31)) b <<= 1, --eb;
            sum(4 + (n & 1), ea, a, eb, b);
        }
        for (n = 0; n != 40000; ++n)
            sum(15, 100 + rand() % 60, any() | 0x80000000u, 100 + rand() % 60, any() | 0x80000000u);
        return 0;
    }
    seed = atoi(argv[3]);
    keys = argv[4];
    cash = atoi(argv[5]);
    z.pc = 0;
    /* The boot, then LOAD "" as if it had been typed. */
    for (n = 0; n < 3000000; ++n) {
        if (z.pc == 0x028E) { z.d = z.e = 0xFF; z.f |= 0x40; ret(); continue; }
        if (z.pc == 0x0F2C)
            break;
        z80_step(&z);
        if (!(n % 20000) && n > 2500000)
            interrupt();
    }
    run();
    return 0;
}
