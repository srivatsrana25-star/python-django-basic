# 6. Count how many times a letter appears in a string.

text = input("Enter a string: ")
letter = input("Enter a letter to count: ")

count = text.lower().count(letter.lower())
print(f"'{letter}' appears {count} time(s) in the string.")
