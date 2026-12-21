/* SAFE counterpart to stack_lab.c. */
#include <stdio.h>
#include <string.h>

static int safe_copy(const char *input) {
    char name[16];
    size_t input_length = strlen(input);

    if (input_length >= sizeof name) {
        fprintf(stderr, "Rejected: input is too long (maximum %zu bytes).\n",
                sizeof name - 1);
        return 1;
    }

    /* snprintf always receives the destination capacity. */
    int written = snprintf(name, sizeof name, "%s", input);
    if (written < 0 || (size_t)written >= sizeof name) {
        fprintf(stderr, "Rejected: formatting failed or was truncated.\n");
        return 1;
    }

    printf("Name accepted: %s\n", name);
    return 0;
}

int main(int argc, char **argv) {
    if (argc != 2) {
        fprintf(stderr, "Usage: %s <short-name>\n", argv[0]);
        return 2;
    }
    return safe_copy(argv[1]);
}
