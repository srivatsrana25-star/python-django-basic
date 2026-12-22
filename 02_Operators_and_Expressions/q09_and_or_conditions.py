# 9. Write a program that uses 'and' & 'or' operators to check multiple conditions.

age = int(input("Enter age: "))
has_id = input("Do you have a valid ID? (yes/no): ").strip().lower() == "yes"
is_member = input("Are you a VIP member? (yes/no): ").strip().lower() == "yes"

if (age >= 18 and has_id) or is_member:
    print("Access granted.")
else:
    print("Access denied.")
