import csv

with open("favorites.csv", "r") as file:
    reader = csv.DictReader(file) # skip the header row

    counts = {}

    for row in reader:
        favorite = row["language"]
        try:
            counts[favorite] += 1
        except KeyError:
            counts [favorite] = 1

    for favorite in sorted(counts):
        print(favorite, counts[favorite])

#------------------------------------------------------------------------
    # scratch, c, python = 0, 0, 0

    # for now in reader:       #added for loop to iterate through the rows of the CSV file

    #     favorite = now["language"]
    #     if favorite == "Scratch":
    #         scratch += 1
    #     elif favorite == "C": # added elif statement to count C
    #         c += 1
    #     elif favorite == "Python": # added elif statement to count Python
    #         python += 1

    #         #print(favorite) #alternatively

    # print(f"Scratch: {scratch}")
    # print(f"C: {c}")
    # print(f"Python: {python}")

#------------------------------------------------------------------------

# with open("favorites.csv", "r") as file:
#     reader = csv.reader(file)
#     next(reader)  # Skip the header row
#     for row in reader:
#         print(row[1])

# ----------------------------------------------------------------------

# sqlite3 shows.db;

# SELECT * FROM ratings LIMIT 10;
