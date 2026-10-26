import sys
import os
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from Delivery import calculate_delivery_cost


class TestDelivery(unittest.TestCase):

    def test_weight_below_minimum_returns_error(self):
        cost, date = calculate_delivery_cost(0.05, 100, "обычный")
        self.assertEqual(cost, -1)
        self.assertEqual(date, "0000-00-00")

    def test_weight_above_maximum_returns_error(self):
        cost, _ = calculate_delivery_cost(51.0, 100, "обычный")
        self.assertEqual(cost, -1)

    def test_distance_below_minimum_returns_error(self):
        cost, _ = calculate_delivery_cost(1.0, 0, "обычный")
        self.assertEqual(cost, -1)

    def test_distance_above_maximum_returns_error(self):
        cost, _ = calculate_delivery_cost(1.0, 5001, "обычный")
        self.assertEqual(cost, -1)

    def test_invalid_package_type_returns_error(self):
        cost, _ = calculate_delivery_cost(1.0, 100, "стеклянный")
        self.assertEqual(cost, -1)

    def test_base_cost_small_weight_short_distance(self):
        # weight=1 (без коэф), distance=100 -> 200 + 500 = 700
        cost, _ = calculate_delivery_cost(1.0, 100, "обычный")
        self.assertEqual(cost, 700)

    def test_heavy_weight_applies_coefficient(self):
        # weight=25 (x1.5), distance=100 -> 700 * 1.5 = 1050
        cost, _ = calculate_delivery_cost(25.0, 100, "обычный")
        self.assertEqual(cost, 1050)

    def test_fragile_package_adds_300(self):
        # 700 + 300 = 1000
        cost, _ = calculate_delivery_cost(1.0, 100, "хрупкий")
        self.assertEqual(cost, 1000)

    def test_express_increases_cost(self):
        # ЭКСПРЕСС ДОЛЖЕН БЫТЬ ДОРОЖЕ
        cost_normal, _ = calculate_delivery_cost(1.0, 100, "обычный", False)
        cost_express, _ = calculate_delivery_cost(1.0, 100, "обычный", True)
        self.assertGreater(cost_express, cost_normal)

    def test_short_distance_takes_one_day(self):
        _, date = calculate_delivery_cost(1.0, 100, "обычный")
        self.assertEqual(date, "2026-09-04")


if __name__ == "__main__":
    unittest.main()