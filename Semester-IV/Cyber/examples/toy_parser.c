/*
 * Bounded, local-only AFL++ teaching target.
 * Input file format: ASCII "MSG:" followed by 0-64 printable bytes.
 * This parser is intentionally conservative and should not be exposed as a service.
 */
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    unsigned char data[69]; /* 4-byte prefix + 64-byte body + 1-byte overflow probe */
    size_t length;
    FILE *input;

    if (argc != 2) {
        fprintf(stderr, "usage: %s <input-file>\n", argv[0]);
        return 2;
    }

    input = fopen(argv[1], "rb");
    if (input == NULL) {
        perror("fopen");
        return 2;
    }
    length = fread(data, 1, sizeof data, input);
    if (ferror(input)) {
        perror("fread");
        fclose(input);
        return 2;
    }
    if (fclose(input) != 0) {
        perror("fclose");
        return 2;
    }

    /* 69 bytes means the input is longer than the permitted 68-byte format. */
    if (length < 4 || length > 68 || memcmp(data, "MSG:", 4) != 0) {
        puts("REJECT: invalid header or length");
        return 1;
    }

    for (size_t i = 4; i < length; ++i) {
        if (!isprint((unsigned char)data[i])) {
            puts("REJECT: non-printable payload");
            return 1;
        }
    }

    printf("ACCEPT: payload length=%zu\n", length - 4);
    return 0;
}
