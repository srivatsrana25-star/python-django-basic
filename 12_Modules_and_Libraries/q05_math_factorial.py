# 5. Use math module to find factorial of a number.

import math

num = int(input("Enter a non-negative integer: "))

if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print(f"Factorial of {num} = {math.factorial(num)}")
