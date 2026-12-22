# 17. Find the key with the maximum value in a dictionary.

students = {"Aarav": 88, "Priya": 94, "Rohan": 76, "Meera": 91}
top_student = max(students, key=students.get)

print("Students:", students)
print(f"Key with maximum value: '{top_student}' ({students[top_student]})")
