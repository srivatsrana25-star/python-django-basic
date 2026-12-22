# 10. Write a program that validates an email format and raises an exception for invalid ones.

import re


class InvalidEmailError(ValueError):
    """Raised when an email address has an invalid format."""


def validate_email(email: str) -> str:
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    if not re.match(pattern, email):
        raise InvalidEmailError(f"'{email}' is not a valid email address.")
    return email


try:
    user_email = input("Enter email address: ").strip()
    valid = validate_email(user_email)
    print(f"Valid email address: {valid}")
except InvalidEmailError as err:
    print(f"Validation Error: {err}")
