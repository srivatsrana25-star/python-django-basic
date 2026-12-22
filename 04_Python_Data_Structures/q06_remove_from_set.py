# 6. Remove an element from the set.

fruits = {"apple", "banana", "mango", "orange", "grape"}
print("Original set:", fruits)

to_remove = input("Enter a fruit to remove: ").strip().lower()
if to_remove in fruits:
    fruits.remove(to_remove)
    print(f"Removed '{to_remove}'. Updated set:", fruits)
else:
    print(f"'{to_remove}' not found in the set.")
