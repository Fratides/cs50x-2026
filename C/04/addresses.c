#include <cs50.h>
#include <stdio.h>

int main(void)
{
    char *s = "Hi!";
    printf("%s\n", s);
    printf("%s\n", s + 1);
    printf("%s\n", s + 2);
}



    // char *s = "Hi!";
    // printf("%c\n", *s);
    // printf("%c\n", *(s + 1)); // prints the second character in the string
    // printf("%c\n", *(s + 2));

//-----------------------------------------------------------------------------
    // printf("%p\n", s); // prints the address of the first character in the string
    // printf("%p\n", &s[0]);
    // printf("%p\n", &s[1]);
    // printf("%p\n", &s[2]);
    // printf("%p\n", &s[3]);
//---------------------------------------------------------------------
    // int n = 50;
    // int *p = &n; //printf("%p\n", p); // prints the address of n
    // printf("%i\n", *p); //
