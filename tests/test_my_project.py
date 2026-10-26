import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from lab1 import process_triangle


class TestTriangleType(unittest.TestCase):

    def test_equilateral_triangle_returns_equilateral(self):
        kind, _ = process_triangle("3", "3", "3")
        self.assertEqual(kind, "равносторонний")

    def test_isosceles_triangle_returns_isosceles(self):
        kind, _ = process_triangle("5", "5", "3")
        self.assertEqual(kind, "равнобедренный")

    def test_scalene_triangle_returns_scalene(self):
        kind, _ = process_triangle("3", "4", "5")
        self.assertEqual(kind, "разносторонний")

    def test_degenerate_triangle_returns_not_triangle(self):
        # 1 + 2 = 3 — вырожденный
        kind, _ = process_triangle("1", "2", "3")
        self.assertEqual(kind, "не треугольник")

    def test_impossible_triangle_returns_not_triangle(self):
        kind, _ = process_triangle("1", "1", "10")
        self.assertEqual(kind, "не треугольник")

    def test_zero_side_returns_not_triangle(self):
        kind, vertices = process_triangle("0", "3", "3")
        self.assertEqual(kind, "не треугольник")
        self.assertEqual(vertices, [(-1, -1)] * 3)

    def test_negative_side_returns_not_triangle(self):
        kind, _ = process_triangle("-1", "3", "3")
        self.assertEqual(kind, "не треугольник")

    def test_non_numeric_input_returns_not_triangle(self):
        kind, vertices = process_triangle("abc", "3", "3")
        self.assertEqual(kind, "не треугольник")
        self.assertEqual(vertices, [(-2, -2)] * 3)

    def test_none_input_does_not_crash(self):
        # после фикса TypeError должен ловиться
        kind, _ = process_triangle(None, "3", "3")
        self.assertEqual(kind, "не треугольник")

    def test_float_sides_are_accepted(self):
        kind, _ = process_triangle("2.5", "2.5", "2.5")
        self.assertEqual(kind, "равносторонний")

    def test_infinity_returns_not_triangle(self):
        kind, _ = process_triangle("inf", "3", "3")
        self.assertEqual(kind, "не треугольник")


if __name__ == "__main__":
    unittest.main()