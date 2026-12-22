# 5. Write a program to append a list of strings to an existing file.

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "append_demo.txt"

if not file_path.exists():
    file_path.write_text("Initial line in file.\n", encoding="utf-8")

new_lines = [
    "Appended line 1: Python is fun.",
    "Appended line 2: File appending preserves existing content.",
    "Appended line 3: Always close files using 'with'.",
]

with open(file_path, "a", encoding="utf-8") as f:
    for line in new_lines:
        f.write(line + "\n")

print(f"Appended {len(new_lines)} lines to {file_path.name}. Current contents:\n")
print(file_path.read_text(encoding="utf-8"))
