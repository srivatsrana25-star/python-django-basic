# 8. Write a program that takes two numbers and handles all possible errors.

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print(f"Addition:       {num1 + num2}")
    print(f"Subtraction:    {num1 - num2}")
    print(f"Multiplication: {num1 * num2}")
    print(f"Division:       {num1 / num2}")
except ValueError:
    print("Error: Invalid numeric input.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except OverflowError:
    print("Error: Number is too large to calculate.")
except KeyboardInterrupt:
    print("\nProgram interrupted by user.")
except Exception as err:
    print(f"Unexpected error occurred: {type(err).__name__}: {err}")
else:
    print("All operations completed without errors.")
