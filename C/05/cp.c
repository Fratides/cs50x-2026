#include <stdio.h>

typedef unsigned char BYTE;

int main(int argc, char *argv[])
{ // Check for proper usage
    FILE *src = fopen(argv[1], "rb");
    FILE *dst = fopen(argv[2], "wb");

    BYTE b;
    // Copy the contents of the source file to the destination file
    while (fread(&b, sizeof(b), 1, src) != 0)
    {
        fwrite(&b, sizeof(b), 1, dst);
    }

    fclose(dst);
    fclose(src);
}
