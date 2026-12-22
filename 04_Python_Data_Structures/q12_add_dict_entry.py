# 12. Add a new key-value pair to an existing dictionary.

students = {"Aarav": 88, "Priya": 94, "Rohan": 76}
print("Before adding:", students)

name = input("Enter new student name: ").strip()
marks = int(input("Enter marks: "))
students[name] = marks

print("After adding:", students)
