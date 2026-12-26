// make cat + ./cat

#include <cs50.h>
#include <stdio.h>

int get_n(void);
void meow(int times);

int main (void)
{
    // Get a number from user
    int n = get_n();

    meow(n);
}

int get_n(void)
{
    int n;
    do
    {
        n = get_int("What's n?");
    }
    while (n < 0);
    return n;
}

//-----------------------------------------------------------------------------

//Prototype

// void meow(void);
// void meow(void)
// {
//     Printf("meow\n")
// }

// int main(void)
// {
//     for (int i = 0; i < 3; i++)
//     {
//         meow();
//     }
// }


//----------------------------------------------------------------------------

// This program prompts the user for a non-negative integer n and then prints "meow" n times.

// int main(void)
// {
//     int n = get_int("What's n? ");
//     do
//     {
//         n = get_int("What's n? ");
//     }
//     while (n < 0);

//     for (int i = 0; i < n; i++)

//     {
//         printf("meow\n");
//     }
// }
