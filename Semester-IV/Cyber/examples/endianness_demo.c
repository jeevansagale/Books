/* Small x86-64 endianness observation. Read only the object's bytes. */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>

int main(void) {
    const uint32_t value = UINT32_C(0x12345678);
    const unsigned char *bytes = (const unsigned char *)&value;

    printf("numeric: 0x%08" PRIx32 "\n", value);
    printf("memory:  %02x %02x %02x %02x\n",
           (unsigned)bytes[0], (unsigned)bytes[1],
           (unsigned)bytes[2], (unsigned)bytes[3]);
    return 0;
}
