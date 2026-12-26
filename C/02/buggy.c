// make buggy + ./buggy

#include <cs50.h>
#include <stdio.h>

void print_column(int height);

int main (void)
{
    int h = get_int("Height: ");
    print_column(h);
}

void print_column(int height)
{
    for (int i = 0; i <= height; i++)
    {
        printf("#\n");
    }
}


//---------------------------------------------------------------------------------
//to use the name in the responses, you have to put %s + name.

// int main (void)
// {
//     string name = get_string("What's your name? ");
//     printf("hello, %s\n", name);
// }


//start the program
//debug50 ./buggy
