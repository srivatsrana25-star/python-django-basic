# 16. Count word frequency in a given string using a dictionary.

text = input("Enter a sentence: ").lower()
words = text.split()

frequency = {}
for word in words:
    cleaned = word.strip(".,!?;:\"'()")
    if cleaned:
        frequency[cleaned] = frequency.get(cleaned, 0) + 1

print("Word frequencies:")
for word, count in frequency.items():
    print(f"  {word}: {count}")
