# 6. Check if a number lies within a given range.

num = float(input("Enter a number: "))
low = float(input("Enter lower bound: "))
high = float(input("Enter upper bound: "))

if low > high:
    low, high = high, low

if low <= num <= high:
    print(f"{num} lies within the range [{low}, {high}].")
else:
    print(f"{num} does not lie within the range [{low}, {high}].")
