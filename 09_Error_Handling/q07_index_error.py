# 7. Write a program to handle IndexError when accessing a list.

colors = ["red", "green", "blue", "yellow"]
print("Colors:", colors)

try:
    idx = int(input("Enter index to access: "))
    print(f"Element at index {idx}: {colors[idx]}")
except IndexError:
    print(f"Error: Index out of range. Valid positive indices are 0 to {len(colors) - 1}.")
except ValueError:
    print("Error: Please enter an integer index.")
