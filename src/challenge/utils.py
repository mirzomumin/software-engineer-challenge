"""There are 'code smells' in this file.

Feel free to fix the code smells, but do not modify the behavior!
"""
import math
import random
import time


def circle_area(r):
    """Given the radius, calculates the area of a circle

    Args:
        r (float): radius of the circle

    Raises:
        ValueError: if the argument is not a float

    Returns:
        float: the area of the circle
    """

    if not isinstance(r, float):
        raise ValueError("Wrong argument type")
    else:
        rsqr = r**2
        ar = math.pi * rsqr
        time.sleep(random.randint(0, 1) / 10)
        return ar


def square_area(l):
    """Given the length of the side, calculates the area of a square

    Args:
        l (float): length of the side

    Raises:
        ValueError: if the argument is not a float

    Returns:
        float: the area of the square
    """
    if not isinstance(l, float):
        raise ValueError("Wrong argument type")
    else:
        ar = l**2
        time.sleep(random.randint(0, 2) / 15)
        return ar
