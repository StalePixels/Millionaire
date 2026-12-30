/* Compares the sums of src/rules/sums.c with those of the ROM: sums FILE, the output of
 * "original ROM TAPE sums". */
#include <stdio.h>
#include <stdlib.h>
#include "../../src/rules/sums.c"

int main(int argc, char **argv)
{
    FILE *f = fopen(argv[1], "r");
    unsigned op, ea, a, eb, b, e, m, neg;
    int n = 0, bad = 0;

    (void)argc;
    while (fscanf(f, "%u %u %u %u %u %u %u %u", &op, &ea, &a, &eb, &b, &e, &m, &neg) == 8) {
        x.m = a; x.e = (int16_t)ea; x.neg = 0;
        y.m = b; y.e = (int16_t)eb; y.neg = op == 15 && (a & 2);
        if (op == 4) { times(); x.e -= 128; }
        else if (op == 5) { over(); x.e += 128; }
        else plus();
        if (x.m != m || x.e != (int)e || x.neg != neg) {
            if (++bad < 5)
                printf("%u: %u %u, %u %u: %u %u %u, not %d %u %u\n", op, ea, a, eb, b, e, m, neg, x.e, x.m, x.neg);
        }
        ++n;
    }
    printf("%d sums, %d different\n", n, bad);
    return bad != 0;
}
