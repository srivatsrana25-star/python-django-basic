# 4. Write a program to write 5 user-entered sentences to a file.

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "user_sentences.txt"

print("Enter 5 sentences:")
sentences = [input(f"Sentence {i}: ") for i in range(1, 6)]

with open(file_path, "w", encoding="utf-8") as f:
    for sentence in sentences:
        f.write(sentence + "\n")

print(f"Saved 5 sentences to {file_path.name}.")
