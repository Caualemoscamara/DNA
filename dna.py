import csv
import sys


def main():
    # Check for command-line usage
    if len(sys.argv) != 3:
        print("Usage: python dna.py (csv file) (txt dna sequence)")
        sys.exit(1)

    # Read database file into a variable
    with open(sys.argv[1]) as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        str_names = reader.fieldnames[1:]  # Exclude the "name" field

    # Read DNA sequence file into a variable
    with open(sys.argv[2], mode="r") as file:
        dna = file.read()

    # Find longest match of each STR in DNA sequence
    str_counts = [countPatterns(dna, str_name) for str_name in str_names]

    # Check database for matching profiles
    for row in rows:
        # Check if all STR counts match
        if all(int(row[str_name]) == str_count for str_name, str_count in zip(str_names, str_counts)):
            print(row["name"])
            return

    print("No match")


def countPatterns(word, pattern):
    count = 0
    max_count = 0
    i = 0

    while i <= len(word) - len(pattern):
        # Check if the pattern matches at the current position
        if word[i:i+len(pattern)] == pattern:
            count += 1
            i += len(pattern)  # Move the pointer to the end of the current match
        else:
            max_count = max(max_count, count)  # Update max_count if needed
            count = 0
            i += 1  # Move to the next character

    # Final check for the last sequence
    max_count = max(max_count, count)
    return max_count


main()
