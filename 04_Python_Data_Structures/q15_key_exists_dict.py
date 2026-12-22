# 15. Check if a key exists in a dictionary.

students = {"Aarav": 88, "Priya": 94, "Rohan": 76}
key = input("Enter student name to search: ").strip()

if key in students:
    print(f"'{key}' exists with marks {students[key]}.")
else:
    print(f"'{key}' does not exist in the dictionary.")
