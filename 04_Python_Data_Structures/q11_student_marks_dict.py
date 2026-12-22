# 11. Create a dictionary storing student names and marks.

students = {
    "Aarav": 88,
    "Priya": 94,
    "Rohan": 76,
    "Meera": 91,
    "Kabir": 83,
}

print("Student marks dictionary:")
for name, marks in students.items():
    print(f"  {name}: {marks}")
