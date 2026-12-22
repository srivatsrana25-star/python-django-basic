# 4. Write a program to demonstrate multiple exception blocks.

data = [10, 20, 30]

try:
    index = int(input("Enter list index (0-2): "))
    divisor = int(input("Enter a divisor: "))
    result = data[index] / divisor
    print(f"Result: {result}")
except ValueError:
    print("ValueError: Please enter valid integers.")
except IndexError:
    print("IndexError: Index is out of range for the list.")
except ZeroDivisionError:
    print("ZeroDivisionError: Divisor cannot be zero.")
