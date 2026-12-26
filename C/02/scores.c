#include <stdio.h>
#include <cs50.h>

//ao criar a propria funcao que recebe um array como entrada, voce precisa receber como entrada o comprimento da matriz "length"
float average(int length, int numbers[])
    {
    int sum = 0;
    for (int i = 0; i < length; i++)
    {
    sum += numbers[i];
    }
    return (float) sum / length; // Retorna a media como float
    }

int main(void)
{
    const int n = 3;
    int scores[n];
    for (int i = 0; i < n; i++)
    {
        scores[i] = get_int("scores: ");
    }

    printf("Average: %f\n", average(n, scores));
    return 0;
    }

    // scores[0] = get_int ("Score: ");
    // scores[1] = get_int ("Score: ");
    // scores[2] = get_int ("Score: ");


    // int score1 = 72;
    // int score2 = 73;
    // int score3 = 33;

    //printf("Average: %f\n", (score[0] + score[1] + score[2]) / 3.0);

