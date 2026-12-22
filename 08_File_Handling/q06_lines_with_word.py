# 6. Write a program to read a file and print only lines containing a specific word.

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "sample.txt"

word = input("Enter word to search for: ").strip().lower()

print(f"\nLines containing '{word}':")
found = False
with open(file_path, "r", encoding="utf-8") as f:
    for line_no, line in enumerate(f, start=1):
        if word in line.lower():
            print(f"  Line {line_no}: {line.rstrip()}")
            found = True

if not found:
    print("  No matching lines found.")
