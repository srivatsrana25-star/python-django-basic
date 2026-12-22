"""Custom math module with basic arithmetic helper functions."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def square(x: float) -> float:
    return x ** 2


def power(base: float, exp: float) -> float:
    return base ** exp
