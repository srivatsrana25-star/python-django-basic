# 6. Write a program to create a custom exception for invalid age (< 18).


class InvalidAgeError(Exception):
    """Raised when age is less than 18."""


def check_age(age: int) -> None:
    if age < 18:
        raise InvalidAgeError(f"Invalid age ({age}). Age must be 18 or older.")


try:
    user_age = int(input("Enter your age: "))
    check_age(user_age)
    print("Age verified! You are eligible.")
except InvalidAgeError as err:
    print(f"Custom Exception Caught: {err}")
except ValueError:
    print("Please enter a valid integer for age.")
