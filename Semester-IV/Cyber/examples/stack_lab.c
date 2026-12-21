/* INTENTIONALLY VULNERABLE LOCAL LAB PROGRAM.
 * Never expose this binary as a network service.
 * Compile with AddressSanitizer to observe a bounds violation safely.
 */
#include <stdio.h>
#include <string.h>

static void vulnerable_copy(const char *input) {
    char name[16];
    /* Bug: strcpy has no destination-size argument. */
    strcpy(name, input);
    printf("Name copied: %s\n", name);
}

int main(int argc, char **argv) {
    if (argc != 2) {
        fprintf(stderr, "Usage: %s <short-name>\n", argv[0]);
        return 2;
    }
    vulnerable_copy(argv[1]);
    return 0;
}
