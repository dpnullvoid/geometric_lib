"""
Module for circle calculations
"""

import math

def area(r):
    """
    Calculate the area of a circle.
    
    Args:
        r: radius of the circle
    
    Returns:
        float: area of the circle
    
    Example:
        >>> area(3)
        28.274333882308138
    """
    return math.pi * r * r


def perimeter(r):
    """
    Calculate the perimeter (circumference) of a circle.
    
    Args:
        r: radius of the circle
    
    Returns:
        float: perimeter of the circle
    
    Example:
        >>> perimeter(3)
        18.84955592153876
    """
    return 2 * math.pi * r
