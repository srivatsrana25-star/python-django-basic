# 4. Generate the first N Fibonacci numbers.

n = int(input("Enter how many Fibonacci numbers to generate: "))

if n <= 0:
    print("Please enter a positive integer.")
else:
    a, b = 0, 1
    series = []
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
    print(f"First {n} Fibonacci numbers:", series)
