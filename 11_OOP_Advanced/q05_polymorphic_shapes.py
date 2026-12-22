# 5. Create a polymorphic function that works with different shapes.

import math


class Circle:
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2


class Rectangle:
    def __init__(self, length: float, width: float):
        self.length = length
        self.width = width

    def area(self) -> float:
        return self.length * self.width


class Triangle:
    def __init__(self, base: float, height: float):
        self.base = base
        self.height = height

    def area(self) -> float:
        return 0.5 * self.base * self.height


def print_area(shape) -> None:
    print(f"{shape.__class__.__name__} area = {shape.area():.2f}")


if __name__ == "__main__":
    for s in [Circle(5), Rectangle(4, 6), Triangle(8, 3)]:
        print_area(s)
