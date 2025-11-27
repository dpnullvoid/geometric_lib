"""
Unit tests for circle module
"""

import unittest
import math
from circle import area, perimeter


class CircleTestCase(unittest.TestCase):
    """Test cases for circle functions"""
    
    def test_area_positive(self):
        """Test area with positive radius"""
        res = area(3)
        expected = math.pi * 3 * 3
        self.assertAlmostEqual(res, expected, places=5)
    
    def test_area_zero(self):
        """Test area with zero radius"""
        res = area(0)
        self.assertEqual(res, 0.0)
    
    def test_area_one(self):
        """Test area with radius 1"""
        res = area(1)
        expected = math.pi
        self.assertAlmostEqual(res, expected, places=5)
    
    def test_area_float(self):
        """Test area with float radius"""
        res = area(2.5)
        expected = math.pi * 2.5 * 2.5
        self.assertAlmostEqual(res, expected, places=5)
    
    def test_perimeter_positive(self):
        """Test perimeter with positive radius"""
        res = perimeter(3)
        expected = 2 * math.pi * 3
        self.assertAlmostEqual(res, expected, places=5)
    
    def test_perimeter_zero(self):
        """Test perimeter with zero radius"""
        res = perimeter(0)
        self.assertEqual(res, 0.0)
    
    def test_perimeter_one(self):
        """Test perimeter with radius 1"""
        res = perimeter(1)
        expected = 2 * math.pi
        self.assertAlmostEqual(res, expected, places=5)
    
    def test_perimeter_float(self):
        """Test perimeter with float radius"""
        res = perimeter(2.5)
        expected = 2 * math.pi * 2.5
        self.assertAlmostEqual(res, expected, places=5)


if __name__ == '__main__':
    unittest.main()
