#include <cs50.h>
#include <stdbool.h>
#include <stdio.h>

bool luhn_valid(long number);
int count_digits(long number);
int get_first_two(long number, int digits);

int main(void)
{
    long card = get_long("Number: ");

    if (!luhn_valid(card))
    {
        printf("INVALID\n");
        return 0;
    }

    int digits = count_digits(card);
    int first_two = get_first_two(card, digits);
    int first_one = first_two / 10;

    if (digits == 15 && (first_two == 34 || first_two == 37))
    {
        printf("AMEX\n");
    }
    else if (digits == 16 && (first_two >= 51 && first_two <= 55))
    {
        printf("MASTERCARD\n");
    }
    else if ((digits == 13 || digits == 16) && first_one == 4)
    {
        printf("VISA\n");
    }
    else
    {
        printf("INVALID\n");
    }
}

// Aplica o algoritmo de Luhn percorrendo os dígitos da direita para a esquerda
bool luhn_valid(long number)
{
    int sum = 0;
    int position = 0;

    while (number > 0)
    {
        int digit = number % 10;

        if (position % 2 == 1)
        {
            int doubled = digit * 2;
            sum += (doubled / 10) + (doubled % 10);
        }
        else
        {
            sum += digit;
        }

        number /= 10;
        position++;
    }

    return (sum % 10) == 0;
}

// Conta o total de dígitos do número
int count_digits(long number)
{
    int count = 0;
    while (number > 0)
    {
        number /= 10;
        count++;
    }
    return count;
}

// Extrai os dois primeiros dígitos dividindo por 10 até restarem apenas 2 casas
int get_first_two(long number, int digits)
{
    while (digits > 2)
    {
        number /= 10;
        digits--;
    }
    return (int) number;
}
