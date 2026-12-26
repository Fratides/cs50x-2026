#include <stdio.h>
#include <cs50.h>

void draw(int n); //For the code to work, it needs the prototype.

int main(void)
{
    int height = get_int("Height: ");

    draw(height); // proposito desenhar uma piramide
}

void draw(int n)
{
    // for each column of pyramid
    for (int i = 0; i < n; i++)
    {
        //for each column of pyramid
        for (int j = 0; j < i + 1; j++)
        {
            printf("#");
        }
        printf("\n");
    }
}
