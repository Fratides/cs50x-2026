import csv
import sys


def main():


    if len(sys.argv) != 3:
        print("Usage: python dna.py data.csv sequence.txt")
        sys.exit(1)


    database = []
    with open(sys.argv[1], "r") as file:
        reader = csv.DictReader(file)
        subsequences = reader.fieldnames[1:]


        for row in reader:
            database.append(row)

    with open(sys.argv[2], "r") as file:
        dna_sequence = file.read()

    matches = {}
    for subseq in subsequences:
        matches[subseq] = longest_match(dna_sequence, subseq)

    for person in database:
        if all(int(person[subseq]) == matches[subseq] for subseq in subsequences):
            print(person["name"])
            return

    print("No match")


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    for i in range(sequence_length):
        count = 0

        while True:
            start = i + count * subsequence_length
            end = start + subsequence_length

            if sequence[start:end] == subsequence:
                count += 1

            else:
                break
        longest_run = max(longest_run, count)
    return longest_run


if __name__ == "__main__":
    main()
