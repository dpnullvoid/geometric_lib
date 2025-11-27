"""
Unit tests for triangle module
"""

import unittest
from triangle import area, perimeter


class TriangleTestCase(unittest.TestCase):
    """Test cases for triangle functions"""
    
    def test_area_positive(self):
        """Test area with positive values"""
        res = area(4, 6)
        self.assertEqual(res, 12.0)
    
    def test_area_zero(self):
        """Test area with zero base"""
        res = area(0, 10)
        self.assertEqual(res, 0.0)
    
    def test_area_float(self):
        """Test area with float values"""
        res = area(4.5, 6.0)
        self.assertEqual(res, 13.5)
    
    def test_area_equal_sides(self):
        """Test area with equal sides"""
        res = area(8, 8)
        self.assertEqual(res, 32.0)
    
    def test_perimeter_positive(self):
        """Test perimeter with positive values"""
        res = perimeter(3, 4, 5)
        self.assertEqual(res, 12)
    
    def test_perimeter_zero(self):
        """Test perimeter with zero value"""
        res = perimeter(0, 4, 5)
        self.assertEqual(res, 9)
    
    def test_perimeter_equilateral(self):
        """Test perimeter with equal sides"""
        res = perimeter(5, 5, 5)
        self.assertEqual(res, 15)
    
    def test_perimeter_float(self):
        """Test perimeter with float values"""
        res = perimeter(3.5, 4.0, 5.5)
        self.assertEqual(res, 13.0)


if __name__ == '__main__':
    unittest.main()
