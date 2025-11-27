"""
Unit tests for square module
"""

import unittest
from square import area, perimeter


class SquareTestCase(unittest.TestCase):
    """Test cases for square functions"""
    
    def test_area_positive(self):
        """Test area with positive value"""
        res = area(4)
        self.assertEqual(res, 16)
    
    def test_area_zero(self):
        """Test area with zero value"""
        res = area(0)
        self.assertEqual(res, 0)
    
    def test_area_one(self):
        """Test area with side 1"""
        res = area(1)
        self.assertEqual(res, 1)
    
    def test_area_float(self):
        """Test area with float value"""
        res = area(2.5)
        self.assertEqual(res, 6.25)
    
    def test_perimeter_positive(self):
        """Test perimeter with positive value"""
        res = perimeter(4)
        self.assertEqual(res, 16)
    
    def test_perimeter_zero(self):
        """Test perimeter with zero value"""
        res = perimeter(0)
        self.assertEqual(res, 0)
    
    def test_perimeter_one(self):
        """Test perimeter with side 1"""
        res = perimeter(1)
        self.assertEqual(res, 4)
    
    def test_perimeter_float(self):
        """Test perimeter with float value"""
        res = perimeter(2.5)
        self.assertEqual(res, 10.0)


if __name__ == '__main__':
    unittest.main()
