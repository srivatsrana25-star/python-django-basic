# 1. Calculate the remainder of two numbers.

num1 = float(input("Enter dividend: "))
num2 = float(input("Enter divisor: "))

if num2 == 0:
    print("Cannot divide by zero.")
else:
    remainder = num1 % num2
    print(f"Remainder of {num1} divided by {num2} is {remainder}")
