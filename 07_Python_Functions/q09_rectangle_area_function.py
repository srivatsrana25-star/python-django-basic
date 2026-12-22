# 9. Function to find area of rectangle.


def rectangle_area(length: float, width: float) -> float:
    return length * width


if __name__ == "__main__":
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    print(f"Area of rectangle = {rectangle_area(length, width)}")
