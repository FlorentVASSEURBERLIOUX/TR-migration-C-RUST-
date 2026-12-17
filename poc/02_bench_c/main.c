#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    //
    size_t n = 50000000;
    if (argc > 1) {
        char *end = NULL;
        unsigned long long val = strtoull(argv[1], &end, 10);
        if (end != argv[1] && *end == '\0' && val > 0) {
            n = (size_t)val;
        }
    }

    //
    uint64_t *buf = malloc(n * sizeof(uint64_t));
    if (!buf) {
        perror("malloc");
        return 1;
    }

    //
    for (size_t i = 0; i < n; i++) {
        buf[i] = (uint64_t)i * 12345678901234567890ULL;
    }

    //
    uint64_t acc = 0;
    for (size_t i = 0; i < n; i++) {
        acc ^= buf[i] + (i & 0xffULL);
    }

    printf("acc=%llu\n", (unsigned long long)acc);
    free(buf);
    return 0;
}
