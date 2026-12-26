#include <cs50.h>
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h> // this is for malloc
#include <string.h>

//When using maloc, check if it returns null.

int main(void)
{
    char *s = get_string("s: ");
    char *t = malloc(strlen(s) +1); // +1 for null terminator

    strcpy(t, s);

    t[0] = toupper(t[0]); // capitalize first letter of t

    printf("s: %s\n", s);
    printf("t: %s\n", t);

}


    // char *s = get_string("s: ");
    // char *t = malloc(strlen(s) +1);  // +1 for null terminator

    // for (int i = 0, n= strlen(s); i <= n; i++)
    // {
    //     t[i] = s[i];
    // }

//----------------------------------------------------------------------
    // string s = get_string("s: ");
    // string t = s;

    // t[0] = toupper(t[0]); // capitalize first letter of t

    // printf("%s\n", s);
    // printf("%s\n", t);
