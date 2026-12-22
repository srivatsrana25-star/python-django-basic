# 3. Compare two numbers and print the larger one.

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if num1 > num2:
    print(f"Larger number is {num1}")
elif num2 > num1:
    print(f"Larger number is {num2}")
else:
    print("Both numbers are equal.")
