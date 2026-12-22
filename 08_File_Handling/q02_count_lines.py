# 2. Write a program to count the number of lines in a file.

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "sample.txt"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"Number of lines in {file_path.name}: {len(lines)}")
