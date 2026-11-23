import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from triangle_service import TriangleService

class TestTriangleService(unittest.TestCase):
    def setUp(self):
        self.service = TriangleService()

    def test_equilateral(self):
        kind, err = self.service.calculate(3, 3, 3)
        self.assertEqual(kind, "равносторонний")
        self.assertIsNone(err)

    def test_isosceles(self):
        kind, _ = self.service.calculate(5, 5, 3)
        self.assertEqual(kind, "равнобедренный")

    def test_scalene(self):
        kind, _ = self.service.calculate(3, 4, 5)
        self.assertEqual(kind, "разносторонний")

    def test_impossible_triangle(self):
        kind, err = self.service.calculate(1, 1, 10)
        self.assertEqual(kind, "не треугольник")
        self.assertIsNotNone(err)

    def test_non_numeric(self):
        kind, err = self.service.calculate("abc", 1, 1)
        self.assertEqual(kind, "не треугольник")