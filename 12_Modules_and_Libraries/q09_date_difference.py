# 9. Write a program to calculate the difference between two dates.

from datetime import datetime

date1_str = input("Enter first date (YYYY-MM-DD): ").strip()
date2_str = input("Enter second date (YYYY-MM-DD): ").strip()

try:
    date1 = datetime.strptime(date1_str, "%Y-%m-%d").date()
    date2 = datetime.strptime(date2_str, "%Y-%m-%d").date()
    diff_days = abs((date2 - date1).days)
    print(f"Difference between {date1} and {date2}: {diff_days} day(s).")
except ValueError:
    print("Invalid date format. Please use YYYY-MM-DD.")
