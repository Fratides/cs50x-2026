#include <stdio.h>
#include <cs50.h>
#include <string.h> //for using string

int main(void)
{
    string strings[] = {"battlesship", "boot", "cannon", "iron", "thimble", "top handle"};

    string s = get_string("String: ");
    for (int i = 0; i < 6; i++)
    {
        if  (strcmp(strings[i], s) == 0)
        {
            printf("Found\n");
            return 0;
        }
    }

    printf("Not found\n");
    return 1;
}


    // int numbers[] = {20, 500, 10, 5, 100, 1, 50};

    // int n = get_int("numbers: ");
    // for (int i = 0; i < 7; i++)
    // {
    //     if (numbers[i] == n)
    //     {
    //         printf("Found\n");
    //         return 0;
    //     }
    // }
