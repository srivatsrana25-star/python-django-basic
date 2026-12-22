# 8. Write a program to merge the contents of two text files into a third file.

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file1 = BASE_DIR / "sample.txt"
file2 = BASE_DIR / "sample2.txt"
merged_file = BASE_DIR / "merged_output.txt"

content1 = file1.read_text(encoding="utf-8")
content2 = file2.read_text(encoding="utf-8")

with open(merged_file, "w", encoding="utf-8") as f:
    f.write(content1.rstrip("\n") + "\n\n" + content2)

print(f"Merged {file1.name} and {file2.name} into {merged_file.name}:\n")
print(merged_file.read_text(encoding="utf-8"))
