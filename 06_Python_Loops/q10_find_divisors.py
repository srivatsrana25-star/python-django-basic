# 10. Find all divisors of a number.

num = int(input("Enter a positive integer: "))

if num <= 0:
    print("Please enter a positive integer.")
else:
    divisors = [i for i in range(1, num + 1) if num % i == 0]
    print(f"Divisors of {num}: {divisors}")
