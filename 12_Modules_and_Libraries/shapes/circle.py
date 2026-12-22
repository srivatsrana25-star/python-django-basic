"""Circle geometry calculations."""

import math


def area(radius: float) -> float:
    return math.pi * (radius ** 2)


def circumference(radius: float) -> float:
    return 2 * math.pi * radius
