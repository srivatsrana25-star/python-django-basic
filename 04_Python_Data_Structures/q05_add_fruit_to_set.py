# 5. Add a new fruit to the set.

fruits = {"apple", "banana", "mango", "orange", "grape"}
new_fruit = input("Enter a new fruit to add: ").strip().lower()

if new_fruit:
    fruits.add(new_fruit)
print("Updated set:", fruits)
