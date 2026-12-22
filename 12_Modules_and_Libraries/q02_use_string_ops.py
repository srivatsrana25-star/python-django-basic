# 2. Create a module to perform string operations.

import string_ops

sample = "Madam"
sentence = "Python modules keep code organized"

print(f"Original: {sample}")
print(f"Uppercase: {string_ops.to_upper(sample)}")
print(f"Reversed: {string_ops.reverse_text(sample)}")
print(f"Is palindrome: {string_ops.is_palindrome(sample)}")
print(f"Vowel count in '{sentence}': {string_ops.count_vowels(sentence)}")
print(f"Word count in '{sentence}': {string_ops.word_count(sentence)}")
