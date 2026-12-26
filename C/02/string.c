#include <cs50.h>
#include <stdio.h>
#include <string.h>

int main(void)
{
    string s = get_string("Input:  ");
    printf("Output: ");

        //If you dnt'n want to inicialize any variable any variable, but two, you can do all this before the first semicolon
         for (int i = 0, n = strlen(s);i< n; i++)
    {
        printf("%c", s[i]);
    }
    printf("\n");
}

//first verify    second check if it's bolean
//for (int i = 0; i < strlen(s); i++)
