# 2. Write a program to handle invalid integer input.

try:
    num = int(input("Enter an integer: "))
    print(f"You entered valid integer: {num}")
except ValueError:
    print("Error: Invalid input. Please enter a whole number (integer).")
