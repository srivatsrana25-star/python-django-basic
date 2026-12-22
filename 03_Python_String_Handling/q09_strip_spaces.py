# 9. Remove extra spaces from the start and end of a string.

text = input("Enter a string with extra leading/trailing spaces: ")
trimmed = text.strip()
print(f"Original: '{text}'")
print(f"Trimmed:  '{trimmed}'")
