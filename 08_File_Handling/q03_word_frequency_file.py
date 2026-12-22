# 3. Write a program to count how many times each word appears in a file.

from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "sample.txt"

with open(file_path, "r", encoding="utf-8") as f:
    text = f.read().lower()

words = [w.strip(".,!?;:\"'()") for w in text.split() if w.strip(".,!?;:\"'()")]
counts = Counter(words)

print(f"Word frequencies in {file_path.name}:")
for word, count in counts.most_common():
    print(f"  {word}: {count}")
