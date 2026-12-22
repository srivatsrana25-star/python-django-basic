# 8. Write a program to check if a number is positive or negative.

num = float(input("Enter a number: "))

if num > 0:
    print(f"{num} is positive.")
elif num < 0:
    print(f"{num} is negative.")
else:
    print("The number is zero.")
