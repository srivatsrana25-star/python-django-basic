# 3. Use random module to generate 5 random integers.

import random

random_numbers = [random.randint(1, 100) for _ in range(5)]
print("5 random integers (1-100):", random_numbers)
