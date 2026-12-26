#include <cs50.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct node
{
    int number;
    struct node *next;
} node;

int main(void)
{
    node *list = NULL;

    for (int = 0; i < 3; i++)  //fazer a lista 3 vezes
    {
        node *n = malloc(sizeof(node)); // forneça a memoria suficiente para um novo node
        if (n == NULL)
        {
            return 1;
        }
        n->number = get_int("Number: "); //insira seu numero
        n->next = NULL; //atualize para nulo por enquanto

        //Prepend node to list
        n->next = list
        list = n; //aqui devolvemos o number que estava em nulo
    }
    //print numbers
    node *ptr = list;
    while (ptr != Null)
    {
        printf("%i\n", ptr->number);
    }

    return 0;
}





//----------------------------------------------------------------------------


// int main(void)
// {               //maloc = It requests a piece of system memory.
//     int *list = malloc(3 * sizeof(int)); //Here we create a pointer called `list`, which stores the address where the data is located.
//     if (list == NULL)
//     {
//         return 1;
//     }

//     list[0] = 1;
//     list[1] = 2;
//     list[2] = 3;

//     // Time passes

//     int *tmp = realloc(list, 4 * sizeof(int)); //realoc =
//     if (list == NULL)
//     {
//         free(list);
//         return 1;
//     }

//     //copy old list into new list
//     for (int i = 0; i < 3; i++)
//     {
//         tmp[i] = list[i];
//     }
//     tmp[3] = 4;

//     //Free original list
//     free(list);

//     list = tmp;

//     for (int i = 0; i < 3; i++)
//     {
//         printf("%i\n", list[i]);
//     }
// }

    //----------------------------------------------------------------------------

    // int list[3];

    // list[0] = 1;
    // list[1] = 2;
    // list[2] = 3;

    // for (int i = 0; i < 3; i++)
    // {
    //     printf("%i\n", list[i]);
    // }
