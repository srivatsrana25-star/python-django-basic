# 5. Ask the user for their birth year and calculate their current age.

from datetime import date

current_year = date.today().year
birth_year = int(input("Enter your birth year: "))

if birth_year > current_year or birth_year < 1900:
    print("Please enter a valid birth year.")
else:
    age = current_year - birth_year
    print(f"Your current age is {age} years (based on year {current_year}).")
