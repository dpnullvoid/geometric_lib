"""
Module for rectangle calculations
"""

def area(a, b):
    """
    Calculate the area of a rectangle.
    
    Args:
        a: length of the rectangle
        b: width of the rectangle
    
    Returns:
        float: area of the rectangle
    
    Example:
        >>> area(5, 3)
        15
    """
    return a * b


def perimeter(a, b):
    """
    Calculate the perimeter of a rectangle.
    
    Args:
        a: length of the rectangle
        b: width of the rectangle
    
    Returns:
        float: perimeter of the rectangle
    
    Example:
        >>> perimeter(5, 3)
        16
    """
    return 2 * (a + b)

