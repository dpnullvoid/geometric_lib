"""
Unit tests for rectangle module
"""

import unittest
from rectangle import area, perimeter


class RectangleTestCase(unittest.TestCase):
    """Test cases for rectangle functions"""
    
    def test_area_positive(self):
        """Test area with positive values"""
        res = area(5, 3)
        self.assertEqual(res, 15)
    
    def test_area_zero(self):
        """Test area with zero value"""
        res = area(10, 0)
        self.assertEqual(res, 0)
    
    def test_area_square(self):
        """Test area when sides are equal (square)"""
        res = area(10, 10)
        self.assertEqual(res, 100)
    
    def test_area_float(self):
        """Test area with float values"""
        res = area(5.5, 2.0)
        self.assertEqual(res, 11.0)
    
    def test_perimeter_positive(self):
        """Test perimeter with positive values"""
        res = perimeter(5, 3)
        self.assertEqual(res, 16)
    
    def test_perimeter_zero(self):
        """Test perimeter with zero value"""
        res = perimeter(10, 0)
        self.assertEqual(res, 20)
    
    def test_perimeter_square(self):
        """Test perimeter when sides are equal"""
        res = perimeter(10, 10)
        self.assertEqual(res, 40)
    
    def test_perimeter_float(self):
        """Test perimeter with float values"""
        res = perimeter(5.5, 2.0)
        self.assertEqual(res, 15.0)


if __name__ == '__main__':
    unittest.main()
