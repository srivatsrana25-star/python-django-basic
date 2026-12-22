# 4. Extract the first and last character of a string.

text = input("Enter a string: ")

if len(text) == 0:
    print("The string is empty.")
else:
    print(f"First character: {text[0]}")
    print(f"Last character:  {text[-1]}")
