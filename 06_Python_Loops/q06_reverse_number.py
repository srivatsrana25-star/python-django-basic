# 6. Reverse a number (e.g., 123 -> 321).

num = int(input("Enter an integer: "))
sign = -1 if num < 0 else 1
temp = abs(num)
reversed_num = 0

while temp > 0:
    digit = temp % 10
    reversed_num = reversed_num * 10 + digit
    temp //= 10

reversed_num *= sign
print(f"Original: {num}, Reversed: {reversed_num}")
