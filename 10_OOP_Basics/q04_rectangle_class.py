# 4. Create a Rectangle class with methods to find area and perimeter.


class Rectangle:
    def __init__(self, length: float, width: float):
        self.length = length
        self.width = width

    def area(self) -> float:
        return self.length * self.width

    def perimeter(self) -> float:
        return 2 * (self.length + self.width)


if __name__ == "__main__":
    rect = Rectangle(10, 5)
    print(f"Length: {rect.length}, Width: {rect.width}")
    print(f"Area: {rect.area()}")
    print(f"Perimeter: {rect.perimeter()}")
