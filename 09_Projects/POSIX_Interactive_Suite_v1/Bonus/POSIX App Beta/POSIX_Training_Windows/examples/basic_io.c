#include <stdio.h>
#include <fcntl.h>
#include <unistd.h>

int main(void) {
    const char *msg = "Hello from C!\n";
    write(STDOUT_FILENO, msg, 14);
    return 0;
}
