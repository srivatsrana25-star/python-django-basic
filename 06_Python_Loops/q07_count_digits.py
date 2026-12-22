# 7. Count digits in a number.

num = int(input("Enter an integer: "))
temp = abs(num)

if temp == 0:
    count = 1
else:
    count = 0
    while temp > 0:
        temp //= 10
        count += 1

print(f"Number of digits in {num}: {count}")
