#include <cs50.h>
#include <stdio.h>
#include <string.h>

typedef struct
{
    string name;
    string number;
} person;

int main(void)
{
    person people[3];

    people[0].name = "Kelly";
    people[0].number = "9122321732";

    people[1].name = "David";
    people[1].number = "1223213123";

    people[2].name = "John";
    people[2].number = "3123122123";

    string name = get_string("Name: ");
    for (int i = 0; i < 3; i++)
    {
        if (strcmp(people[i].name, name) == 0)
        {
            printf("Found %s\n",people[i].number);
            return 0;
        }
    }
    printf("Not Found\n");
    return 1;
}
    // string names[] = {"Kelly", "David", "John"};
    // string numbers[] = {"9122321732", "123213123", "312312213"};

    // string name = get_string("Name: ");
    // for (int i = 0; i < 3; i++)
    // {
    //     if (strcmp(names[i], name) == 0)
    //     {
    //         printf("Found %s\n", numbers[i]);
    //         return 0;
    //     }
    //     printf("Not Found\n");
    //     return 1;
