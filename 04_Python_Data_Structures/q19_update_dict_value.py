# 19. Update the value for a specific key.

students = {"Aarav": 88, "Priya": 94, "Rohan": 76}
print("Before update:", students)

name = input("Enter student name to update: ").strip()
if name in students:
    new_marks = int(input(f"Enter new marks for {name}: "))
    students[name] = new_marks
    print("After update:", students)
else:
    print(f"'{name}' not found in the dictionary.")
