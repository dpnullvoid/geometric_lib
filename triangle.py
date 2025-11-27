"""
Module for triangle calculations
"""

def area(a, h):
    """
    Calculate the area of a triangle.
    
    Args:
        a: base of the triangle
        h: height of the triangle
    
    Returns:
        float: area of the triangle
    
    Example:
        >>> area(4, 6)
        12.0
    """
    return a * h / 2


def perimeter(a, b, c):
    """
    Calculate the perimeter of a triangle.
    
    Args:
        a: first side of the triangle
        b: second side of the triangle
        c: third side of the triangle
    
    Returns:
        float: perimeter of the triangle
    
    Example:
        >>> perimeter(3, 4, 5)
        12
    """
    return a + b + c
