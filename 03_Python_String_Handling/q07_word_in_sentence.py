# 7. Check if a word is present in a sentence.

sentence = input("Enter a sentence: ")
word = input("Enter the word to search for: ")

if word.lower() in sentence.lower().split():
    print(f"'{word}' is present in the sentence.")
else:
    print(f"'{word}' is not present in the sentence.")
