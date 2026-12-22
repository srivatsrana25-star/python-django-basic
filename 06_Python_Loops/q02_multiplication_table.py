# 2. Display multiplication table for a given number.

num = int(input("Enter a number: "))

print(f"\nMultiplication table of {num}:")
for i in range(1, 11):
    print(f"{num} x {i:2d} = {num * i}")
