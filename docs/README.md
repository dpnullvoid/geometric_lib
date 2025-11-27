# Geometric Lib - Documentation

## General Description

Geometric Lib is a Python library for performing geometric calculations. 
It provides functions to calculate the area and perimeter of different geometric shapes 
such as rectangles, triangles, circles, and squares.

### Features
- Area calculations
- Perimeter calculations
- Simple and easy-to-use functions
- Well-documented code

---

## Function Description

### Rectangle (rectangle.py)

#### `area(a, b)`
Calculates the area of a rectangle.

**Parameters:**
- `a` (float): length of the rectangle
- `b` (float): width of the rectangle

**Returns:**
- float: area of the rectangle

**Example:**
cat > docs/README.md << 'EOF'
Geometric Lib - Documentation
General Description
Geometric Lib is a Python library for performing geometric calculations. 
It provides functions to calculate the area and perimeter of different geometric shapes 
such as rectangles, triangles, circles, and squares.
Features
Area calculations
Perimeter calculations
Simple and easy-to-use functions
Well-documented code
***Function Description
Rectangle (rectangle.py)
area(a, b)
Calculates the area of a rectangle.
Parameters:
a (float): length of the rectangle
b (float): width of the rectangle
Returns:
float: area of the rectangle
Example:
>>> from rectangle import area
>>> area(5, 3)
15
perimeter(a, b)
Calculates the perimeter of a rectangle.
Parameters:
a (float): length of the rectangle
b (float): width of the rectangle
Returns:
float: perimeter of the rectangle
Example:
>>> from rectangle import perimeter
>>> perimeter(5, 3)
16
***Triangle (triangle.py)
area(a, h)
Calculates the area of a triangle.
Parameters:
a (float): base of the triangle
h (float): height of the triangle
Returns:
float: area of the triangle
Example:
>>> from triangle import area
>>> area(4, 6)
12.0
perimeter(a, b, c)
Calculates the perimeter of a triangle.
Parameters:
a (float): first side of the triangle
b (float): second side of the triangle
c (float): third side of the triangle
Returns:
float: perimeter of the triangle
Example:
>>> from triangle import perimeter
>>> perimeter(3, 4, 5)
12
***Circle (circle.py)
area(r)
Calculates the area of a circle.
Parameters:
r (float): radius of the circle
Returns:
float: area of the circle
Example:
>>> from circle import area
>>> area(3)
28.274333882308138
perimeter(r)
Calculates the perimeter (circumference) of a circle.
Parameters:
r (float): radius of the circle
Returns:
float: perimeter of the circle
Example:
>>> from circle import perimeter
>>> perimeter(3)
18.84955592153876
***Square (square.py)
area(a)
Calculates the area of a square.
Parameters:
a (float): side length of the square
Returns:
float: area of the square
Example:
>>> from square import area
>>> area(4)
16
perimeter(a)
Calculates the perimeter of a square.
Parameters:
a (float): side length of the square
Returns:
float: perimeter of the square
Example:
>>> from square import perimeter
>>> perimeter(4)
16
***Change History
| Version | Description | Commit Hash |
|---------|-------------|-------------|
| 2.0 | Add docstrings to all modules | 44ee5bc |
| 1.0 | L-03: Circle and square added | 8ba9aeb |
| 0.0 | L-03: Docs added | d078c8d |
***Usage
To use the functions from Geometric Lib:
# Import functions
from rectangle import area as rect_area, perimeter as rect_perimeter
from triangle import area as tri_area, perimeter as tri_perimeter
from circle import area as circle_area, perimeter as circle_perimeter
from square import area as square_area, perimeter as square_perimeter
# Use functions
print(f"Rectangle area: {rect_area(5, 3)}")
print(f"Rectangle perimeter: {rect_perimeter(5, 3)}")
print(f"Triangle area: {tri_area(4, 6)}")
print(f"Triangle perimeter: {tri_perimeter(3, 4, 5)}")
print(f"Circle area: {circle_area(3)}")
print(f"Circle perimeter: {circle_perimeter(3)}")
print(f"Square area: {square_area(4)}")
print(f"Square perimeter: {square_perimeter(4)}")
***Notes
All functions accept numbers (int or float)
The result is always a number (int or float)
Input is not validated; assumes parameters are valid

---

## Testing

This project includes comprehensive unit tests to ensure code quality and correctness.

### Test Coverage
python -m unittest discover -v
- **test_rectangle.py**: 8 tests for rectangle functions
- **test_triangle.py**: 8 tests for triangle functions
- **test_circle.py**: 8 tests for circle functions
- **test_square.py**: 8 tests for square functions

**Total: 32 unit tests**

### Running Tests

To run all tests:
python -m unittest discover -v

To run specific test file:
python -m unittest test_rectangle.py -v

### Test Results

All tests pass successfully


Ran 32 tests in 0.005s

OK

