#include <stdio.h>
#include <cs50.h>
#include <string.h>

int main(void)
{
    string s = get_string("s: ");
    string t = get_string("t: ");

    if (strcmp(s, t) == 0) // strcmp returns 0 if the strings are the same
    {
        printf("Same\n");
    }
    else
    {
        printf("Different\n");
    }
}
