# 6. Write a program to swap the values of two variables.

a = input("Enter value for a: ")
b = input("Enter value for b: ")

print(f"Before swapping: a = {a}, b = {b}")
a, b = b, a
print(f"After swapping:  a = {a}, b = {b}")
