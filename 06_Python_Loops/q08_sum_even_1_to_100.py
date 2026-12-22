# 8. Find sum of even numbers between 1-100.

total = 0
for i in range(2, 101, 2):
    total += i

print(f"Sum of even numbers between 1 and 100 = {total}")
