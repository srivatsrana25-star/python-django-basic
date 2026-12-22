# 7. Create a program to calculate the area of a rectangle from user inputs.

length = float(input("Enter length of the rectangle: "))
width = float(input("Enter width of the rectangle: "))

if length < 0 or width < 0:
    print("Length and width must be non-negative.")
else:
    area = length * width
    print(f"Area of the rectangle = {area}")
