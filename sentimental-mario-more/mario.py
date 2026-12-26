from cs50 import get_int

while True:
    height = get_int("Height: ")
    if 1 <= height <= 8:
        break

for row in range(1, height + 1):
    spaces = " " * (height - row)
    blocks = "#" * row
    print(f"{spaces}{blocks}  {blocks}")
