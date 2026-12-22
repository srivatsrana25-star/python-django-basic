# 7. Write a program to replace a specific word in a file and save changes.

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
source_path = BASE_DIR / "sample.txt"
target_path = BASE_DIR / "sample_replaced.txt"

# Ensure target file starts with sample content if it doesn't exist yet
if not target_path.exists():
    target_path.write_text(source_path.read_text(encoding="utf-8"), encoding="utf-8")

old_word = input("Enter word to replace: ")
new_word = input("Enter replacement word: ")

content = target_path.read_text(encoding="utf-8")
updated = content.replace(old_word, new_word)
target_path.write_text(updated, encoding="utf-8")

print(f"\nUpdated content saved to {target_path.name}:\n")
print(updated)
