#include <stdio.h>
#include <cs50.h>
#include <string.h> // second form using <strlen>

int main(void)
{
    string name = get_string("Name: ");

    //int n = strlen(name); //second way

    printf("%i\n", strlen(name)); //third way

}


    //first way:

    // string name = get_string("Name: ");

    // int n = 0 ;

    // while (name[n] != '\0')
    // {
    //     n++;
    // }

    // printf("%i\n", n);

    // return 0; //return is mandatory in the main
