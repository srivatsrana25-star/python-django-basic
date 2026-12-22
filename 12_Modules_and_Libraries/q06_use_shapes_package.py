# 6. Create a package shapes with modules for circle and rectangle.

from shapes import circle, rectangle

r = 5
length, width = 10, 4

print(f"Circle (r={r}): area={circle.area(r):.2f}, circumference={circle.circumference(r):.2f}")
print(f"Rectangle ({length}x{width}): area={rectangle.area(length, width)}, perimeter={rectangle.perimeter(length, width)}")
