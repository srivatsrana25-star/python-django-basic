# 1. Write a program to read a file and display its contents.

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "sample.txt"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

print(f"Contents of {file_path.name}:\n")
print(content)
