#include <cs50.h>
#include <stdio.h>

int main(void)
{
    int height;
    do
    {
        height = get_int("Height: ");
    }
    while (height < 1 || height > 8);

    for (int row = 1; row <= height; row++)
    {
        // Espaços à esquerda da primeira pirâmide
        for (int space = 0; space < height - row; space++)
        {
            printf(" ");
        }

        // Blocos da pirâmide da esquerda
        for (int hash = 0; hash < row; hash++)
        {
            printf("#");
        }

        // Espaço central de 2 colunas
        printf("  ");

        // Blocos da pirâmide da direita
        for (int hash = 0; hash < row; hash++)
        {
            printf("#");
        }

        printf("\n");
    }
}
