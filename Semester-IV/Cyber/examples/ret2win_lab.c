/* Intentionally vulnerable RET2WIN CTF toy. Local console input only.
 * No shell, network listener, persistence, or privilege transition.
 * Compile using examples/build_ret2win.sh.
 */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

__attribute__((noinline)) static void win(void) {
    puts("CTF_LAB: ret2win reached");
    puts("CTF{local_ret2win}");
    fflush(stdout);
    _Exit(0);
}

__attribute__((noinline)) static void vulnerable(void) {
    char buffer[32];
    puts("Send your local lab input:");
    (void)read(STDIN_FILENO, buffer, 128); /* Deliberate stack overflow. */
    puts("Returning from vulnerable()...");
}

int main(void) {
    vulnerable();
    puts("Normal return from main");
    return 0;
}
