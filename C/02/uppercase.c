#include <cs50.h>
#include <ctype.h> //second way using (toupper)
#include <stdio.h>
#include <string.h>


int main(void)
{
    string s = get_string("before: ");
    printf("After:  ");
    for (int i = 0, n = strlen(s); i < n; i++)
    {
    printf("%c", toupper(s[i]));
    }
    printf("\n");
}

 //if s[i] is lowercase
        // if(s[i] >= 'a' && s[i] <= 'z')
        // {
        //     printf("%c", s[i] - 32);
        // }

        //Else if not lowercase

        // else
        // {
        //     printf("%c", s[i]);
        // }
