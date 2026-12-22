# 13. Delete a key-value pair from a dictionary.

students = {"Aarav": 88, "Priya": 94, "Rohan": 76, "Meera": 91}
print("Original dictionary:", students)

name = input("Enter student name to delete: ").strip()
if name in students:
    del students[name]
    print(f"Deleted '{name}'. Updated dictionary:", students)
else:
    print(f"Student '{name}' not found.")
