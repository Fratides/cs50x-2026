from cs50 import get_string

while True:
    card = get_string("Number: ")
    if card.isdigit():
        break


def luhn_valid(number):
    total = 0
    reverse_digits = number[::-1]
    for i, char in enumerate(reverse_digits):
        digit = int(char)
        if i % 2 == 1:
            doubled = digit * 2
            total += doubled // 10 + doubled % 10
        else:
            total += digit
    return total % 10 == 0


length = len(card)
first_two = int(card[:2]) if length >= 2 else 0
first_one = int(card[0]) if length >= 1 else 0

if not luhn_valid(card):
    print("INVALID")
elif length == 15 and first_two in (34, 37):
    print("AMEX")
elif length == 16 and 51 <= first_two <= 55:
    print("MASTERCARD")
elif length in (13, 16) and first_one == 4:
    print("VISA")
else:
    print("INVALID")
